"""
tests/test_ades.py
Full pytest test suite for the ADES block cipher.
"""

import secrets
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from ades import (
    encrypt_block, decrypt_block, key_schedule,
    gmul, mixcolumns_4, mds_diffusion_64,
    sbox_substitution, permute, rotl_64,
    pc1_split, extract_subkeys,
    MASK_64, MASK_128,
)


# ── Primitive unit tests ───────────────────────────────────────────────────────

class TestGFMul:
    def test_known_product(self):
        assert gmul(0x57, 0x13) == 0xFE

    def test_identity(self):
        for x in [0x00, 0x01, 0xFF, 0xAB]:
            assert gmul(x, 0x01) == x

    def test_zero(self):
        for x in range(256):
            assert gmul(x, 0x00) == 0

    def test_commutativity(self):
        assert gmul(0x57, 0x13) == gmul(0x13, 0x57)


class TestMixColumns:
    def test_zero_input(self):
        assert mixcolumns_4((0, 0, 0, 0)) == (0, 0, 0, 0)

    def test_linearity_xor(self):
        """MixColumns must be GF(2^8)-linear: M(a XOR b) == M(a) XOR M(b)."""
        a = (0xDB, 0x13, 0x53, 0x45)
        b = (0xF2, 0x0A, 0x22, 0x5C)
        ab = tuple(x ^ y for x, y in zip(a, b))
        Ma  = mixcolumns_4(a)
        Mb  = mixcolumns_4(b)
        Mab = mixcolumns_4(ab)
        assert tuple(x ^ y for x, y in zip(Ma, Mb)) == Mab

    def test_known_aes_vector(self):
        """AES test vector: {db,13,53,45} → {8e,4d,a1,bc}."""
        result = mixcolumns_4((0xDB, 0x13, 0x53, 0x45))
        assert result == (0x8E, 0x4D, 0xA1, 0xBC)


class TestPermute:
    def test_identity_permutation(self):
        identity = tuple(range(1, 65))
        assert permute(0xDEADBEEFCAFEBABE, identity, 64) == 0xDEADBEEFCAFEBABE

    def test_output_width(self):
        # 32-entry table selecting the first 32 bits of a 64-bit value
        table = tuple(range(1, 33))
        result = permute(0xDEADBEEFCAFEBABE, table, 64)
        assert result.bit_length() <= 32


class TestRotl64:
    def test_zero_rotation(self):
        assert rotl_64(0x123456789ABCDEF0, 0)  == 0x123456789ABCDEF0

    def test_full_rotation(self):
        assert rotl_64(0x123456789ABCDEF0, 64) == 0x123456789ABCDEF0

    def test_known_rotation(self):
        assert rotl_64(0x123456789ABCDEF0, 4)  == 0x23456789ABCDEF01

    def test_mask(self):
        assert rotl_64(MASK_64, 37) == MASK_64


# ── Key schedule tests ─────────────────────────────────────────────────────────

class TestKeySchedule:
    SAMPLE_KEY = 0x0123456789ABCDEFFEDCBA9876543210

    def test_produces_16_rounds(self):
        sks = key_schedule(self.SAMPLE_KEY)
        assert len(sks) == 16

    def test_each_round_has_three_subkeys(self):
        for k1, k2, k3 in key_schedule(self.SAMPLE_KEY):
            assert k1 is not None
            assert k2 is not None
            assert k3 is not None

    def test_k1_all_distinct(self):
        """All 16 K1 subkeys must be distinct (no round repetition)."""
        sks = key_schedule(self.SAMPLE_KEY)
        k1s = [k[0] for k in sks]
        assert len(set(k1s)) == 16

    def test_zero_key_schedule(self):
        """Zero master key must still produce a valid 16-round schedule."""
        sks = key_schedule(0)
        assert len(sks) == 16

    def test_all_ones_key_schedule(self):
        sks = key_schedule(MASK_128)
        assert len(sks) == 16

    def test_key_out_of_range(self):
        import pytest
        with pytest.raises(ValueError):
            key_schedule(MASK_128 + 1)


# ── Encrypt / Decrypt tests ────────────────────────────────────────────────────

class TestRoundTrip:
    def test_sample_vector(self):
        key   = 0x0123456789ABCDEFFEDCBA9876543210
        plain = 0x00112233445566778899AABBCCDDEEFF
        ct    = encrypt_block(plain, key)
        assert decrypt_block(ct, key) == plain

    def test_zero_plaintext(self):
        key = secrets.randbits(128)
        ct  = encrypt_block(0, key)
        assert decrypt_block(ct, key) == 0

    def test_zero_key(self):
        plain = secrets.randbits(128)
        ct    = encrypt_block(plain, 0)
        assert decrypt_block(ct, 0) == plain

    def test_all_ones(self):
        ct = encrypt_block(MASK_128, MASK_128)
        assert decrypt_block(ct, MASK_128) == MASK_128

    def test_random_pairs(self):
        for _ in range(200):
            P = secrets.randbits(128)
            K = secrets.randbits(128)
            assert decrypt_block(encrypt_block(P, K), K) == P

    def test_ciphertext_differs_from_plaintext(self):
        """Encrypt must not be the identity for common inputs."""
        key   = 0x0123456789ABCDEFFEDCBA9876543210
        plain = 0x00112233445566778899AABBCCDDEEFF
        assert encrypt_block(plain, key) != plain

    def test_different_keys_give_different_ciphertexts(self):
        plain = secrets.randbits(128)
        k1    = secrets.randbits(128)
        k2    = secrets.randbits(128)
        if k1 != k2:
            assert encrypt_block(plain, k1) != encrypt_block(plain, k2)

    def test_different_plaintexts_give_different_ciphertexts(self):
        key = secrets.randbits(128)
        p1  = secrets.randbits(128)
        p2  = secrets.randbits(128)
        if p1 != p2:
            assert encrypt_block(p1, key) != encrypt_block(p2, key)

    def test_output_fits_128_bits(self):
        for _ in range(50):
            P = secrets.randbits(128)
            K = secrets.randbits(128)
            ct = encrypt_block(P, K)
            assert 0 <= ct <= MASK_128


# ── Avalanche tests ────────────────────────────────────────────────────────────

class TestAvalanche:
    def test_single_bit_flip_changes_many_bits(self):
        """Flipping 1 plaintext bit should flip roughly 64 ciphertext bits."""
        key = 0x0123456789ABCDEFFEDCBA9876543210
        counts = []
        for _ in range(500):
            P   = secrets.randbits(128)
            bit = secrets.randbelow(128)
            P2  = P ^ (1 << bit)
            diff = encrypt_block(P, key) ^ encrypt_block(P2, key)
            counts.append(bin(diff).count("1"))
        mean = sum(counts) / len(counts)
        # Ideal is 64; allow generous margin for a non-AES cipher
        assert 40 <= mean <= 88, f"Avalanche mean out of range: {mean:.2f}"

    def test_single_key_bit_flip_changes_ciphertext(self):
        """Flipping 1 key bit must change the ciphertext."""
        P   = secrets.randbits(128)
        K   = secrets.randbits(128)
        bit = secrets.randbelow(128)
        K2  = K ^ (1 << bit)
        assert encrypt_block(P, K) != encrypt_block(P, K2)


# ── Entropy smoke test ─────────────────────────────────────────────────────────

class TestEntropy:
    def test_byte_distribution_not_degenerate(self):
        """No byte value should dominate the output distribution."""
        import math
        key  = 0x0123456789ABCDEFFEDCBA9876543210
        freq = [0] * 256
        for i in range(10_000):
            ct = encrypt_block(i, key)
            for b in range(16):
                freq[(ct >> (8 * b)) & 0xFF] += 1
        total = sum(freq)
        H = -sum((f / total) * math.log2(f / total) for f in freq if f > 0)
        assert H >= 7.9, f"Per-byte entropy too low: {H:.4f}"
