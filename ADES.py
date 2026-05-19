EP_TABLE = (
    64,  1,  2,  3,  4,  5,  4,  5,
     6,  7,  8,  9,  8,  9, 10, 11,
    12, 13, 12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21, 20, 21,
    22, 23, 24, 25, 24, 25, 26, 27,
    28, 29, 28, 29, 30, 31, 32, 33,
    32, 33, 34, 35, 36, 37, 36, 37,
    38, 39, 40, 41, 40, 41, 42, 43,
    44, 45, 44, 45, 46, 47, 48, 49,
    48, 49, 50, 51, 52, 53, 52, 53,
    54, 55, 56, 57, 56, 57, 58, 59,
    60, 61, 60, 61, 62, 63, 64,  1,
)

PC1_C = (
    127, 119, 111, 103,  95,  87,  79,  71,
     63,  55,  47,  39,  31,  23,  15,   7,
    125, 117, 109, 101,  93,  85,  77,  69,
     61,  53,  45,  37,  29,  21,  13,   5,
    123, 115, 107,  99,  91,  83,  75,  67,
     59,  51,  43,  35,  27,  19,  11,   3,
    121, 113, 105,  97,  89,  81,  73,  65,
     57,  49,  41,  33,  25,  17,   9,   1,
)

PC1_D = (
    128, 120, 112, 104,  96,  88,  80,  72,
     64,  56,  48,  40,  32,  24,  16,   8,
    126, 118, 110, 102,  94,  86,  78,  70,
     62,  54,  46,  38,  30,  22,  14,   6,
    124, 116, 108, 100,  92,  84,  76,  68,
     60,  52,  44,  36,  28,  20,  12,   4,
    122, 114, 106,  98,  90,  82,  74,  66,
     58,  50,  42,  34,  26,  18,  10,   2,
)

PC2A_TABLE = []
for _i in range(32):
    PC2A_TABLE.append(65 + _i)
    PC2A_TABLE.append( 1 + _i)
PC2A_TABLE = tuple(PC2A_TABLE)

PC2B_TABLE = []
for _i in range(32):
    PC2B_TABLE.append(97 + _i)
    PC2B_TABLE.append(33 + _i)
PC2B_TABLE = tuple(PC2B_TABLE)

SHIFT_SCHEDULE = (1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1)

S1 = (
    (14,  4, 13,  1,  2, 15, 11,  8,  3, 10,  6, 12,  5,  9,  0,  7),
    ( 0, 15,  7,  4, 14,  2, 13,  1, 10,  6, 12, 11,  9,  5,  3,  8),
    ( 4,  1, 14,  8, 13,  6,  2, 11, 15, 12,  9,  7,  3, 10,  5,  0),
    (15, 12,  8,  2,  4,  9,  1,  7,  5, 11,  3, 14, 10,  0,  6, 13),
)
S2 = (
    (15,  1,  8, 14,  6, 11,  3,  4,  9,  7,  2, 13, 12,  0,  5, 10),
    ( 3, 13,  4,  7, 15,  2,  8, 14, 12,  0,  1, 10,  6,  9, 11,  5),
    ( 0, 14,  7, 11, 10,  4, 13,  1,  5,  8, 12,  6,  9,  3,  2, 15),
    (13,  8, 10,  1,  3, 15,  4,  2, 11,  6,  7, 12,  0,  5, 14,  9),
)
S3 = (
    (10,  0,  9, 14,  6,  3, 15,  5,  1, 13, 12,  7, 11,  4,  2,  8),
    (13,  7,  0,  9,  3,  4,  6, 10,  2,  8,  5, 14, 12, 11, 15,  1),
    (13,  6,  4,  9,  8, 15,  3,  0, 11,  1,  2, 12,  5, 10, 14,  7),
    ( 1, 10, 13,  0,  6,  9,  8,  7,  4, 15, 14,  3, 11,  5,  2, 12),
)
S4 = (
    ( 7, 13, 14,  3,  0,  6,  9, 10,  1,  2,  8,  5, 11, 12,  4, 15),
    (13,  8, 11,  5,  6, 15,  0,  3,  4,  7,  2, 12,  1, 10, 14,  9),
    (10,  6,  9,  0, 12, 11,  7, 13, 15,  1,  3, 14,  5,  2,  8,  4),
    ( 3, 15,  0,  6, 10,  1, 13,  8,  9,  4,  5, 11, 12,  7,  2, 14),
)
S5 = (
    ( 2, 12,  4,  1,  7, 10, 11,  6,  8,  5,  3, 15, 13,  0, 14,  9),
    (14, 11,  2, 12,  4,  7, 13,  1,  5,  0, 15, 10,  3,  9,  8,  6),
    ( 4,  2,  1, 11, 10, 13,  7,  8, 15,  9, 12,  5,  6,  3,  0, 14),
    (11,  8, 12,  7,  1, 14,  2, 13,  6, 15,  0,  9, 10,  4,  5,  3),
)
S6 = (
    (12,  1, 10, 15,  9,  2,  6,  8,  0, 13,  3,  4, 14,  7,  5, 11),
    (10, 15,  4,  2,  7, 12,  9,  5,  6,  1, 13, 14,  0, 11,  3,  8),
    ( 9, 14, 15,  5,  2,  8, 12,  3,  7,  0,  4, 10,  1, 13, 11,  6),
    ( 4,  3,  2, 12,  9,  5, 15, 10, 11, 14,  1,  7,  6,  0,  8, 13),
)
S7 = (
    ( 4, 11,  2, 14, 15,  0,  8, 13,  3, 12,  9,  7,  5, 10,  6,  1),
    (13,  0, 11,  7,  4,  9,  1, 10, 14,  3,  5, 12,  2, 15,  8,  6),
    ( 1,  4, 11, 13, 12,  3,  7, 14, 10, 15,  6,  8,  0,  5,  9,  2),
    ( 6, 11, 13,  8,  1,  4, 10,  7,  9,  5,  0, 15, 14,  2,  3, 12),
)
S8 = (
    (13,  2,  8,  4,  6, 15, 11,  1, 10,  9,  3, 14,  5,  0, 12,  7),
    ( 1, 15, 13,  8, 10,  3,  7,  4, 12,  5,  6, 11,  0, 14,  9,  2),
    ( 7, 11,  4,  1,  9, 12, 14,  2,  0,  6, 10, 13, 15,  3,  5,  8),
    ( 2,  1, 14,  7,  4, 10,  8, 13, 15, 12,  9,  0,  3,  5,  6, 11),
)
S_BOXES = (S1, S2, S3, S4, S5, S6, S7, S8)

ROUND_CONSTANTS = (
    0x428A2F98D728AE22,
    0x7137449123EF65CD,
    0xB5C0FBCFEC4D3B2F,
    0xE9B5DBA58189DBBC,
    0x3956C25BF348B538,
    0x59F111F1B605D019,
    0x923F82A4AF194F9B,
    0xAB1C5ED5DA6D8118,
    0xD807AA98A3030242,
    0x12835B0145706FBE,
    0x243185BE4EE4B28C,
    0x550C7DC3D5FFB4E2,
    0x72BE5D74F27B896F,
    0x80DEB1FE3B1696B1,
    0x9BDC06A725C71235,
    0xC19BF174CF692694,
    0xE49B69C19EF14AD2,
)

MASK_32  = 0xFFFFFFFF
MASK_64  = 0xFFFFFFFFFFFFFFFF
MASK_96  = (1 << 96)  - 1
MASK_128 = (1 << 128) - 1


def permute(value, table, in_bits):
    out_bits = len(table)
    output = 0
    for out_pos, src_bit in enumerate(table, start=1):
        bit = (value >> (in_bits - src_bit)) & 1
        output |= bit << (out_bits - out_pos)
    return output


def rotl_64(x, n):
    n = n & 63
    x = x & MASK_64
    if n == 0:
        return x
    return ((x << n) | (x >> (64 - n))) & MASK_64


def xtime(a):
    a &= 0xFF
    if a & 0x80:
        return ((a << 1) ^ 0x1B) & 0xFF
    return (a << 1) & 0xFF


def gmul(a, b):
    result = 0
    a &= 0xFF
    b &= 0xFF
    for _ in range(8):
        if b & 1:
            result ^= a
        a = xtime(a)
        b >>= 1
    return result & 0xFF


def mixcolumns_4(four_bytes):
    a0, a1, a2, a3 = four_bytes
    a0_x2 = xtime(a0); a0_x3 = a0_x2 ^ a0
    a1_x2 = xtime(a1); a1_x3 = a1_x2 ^ a1
    a2_x2 = xtime(a2); a2_x3 = a2_x2 ^ a2
    a3_x2 = xtime(a3); a3_x3 = a3_x2 ^ a3
    b0 = a0_x2 ^ a1_x3 ^ a2    ^ a3
    b1 = a0    ^ a1_x2 ^ a2_x3 ^ a3
    b2 = a0    ^ a1    ^ a2_x2 ^ a3_x3
    b3 = a0_x3 ^ a1    ^ a2    ^ a3_x2
    return (b0, b1, b2, b3)


def mds_diffusion_64(value_64):
    bytes_in = [(value_64 >> (56 - 8 * i)) & 0xFF for i in range(8)]
    v1_out = mixcolumns_4(bytes_in[0:4])
    v2_out = mixcolumns_4(bytes_in[4:8])
    bytes_out = list(v1_out) + list(v2_out)
    out = 0
    for i, b in enumerate(bytes_out):
        out |= b << (56 - 8 * i)
    return out


def sbox_substitution(value_96):
    output = 0
    for i in range(16):
        six_bit = (value_96 >> (90 - 6 * i)) & 0x3F
        row = ((six_bit >> 5) & 1) * 2 + (six_bit & 1)
        col = (six_bit >> 1) & 0xF
        sbox = S_BOXES[i % 8]
        four_bit = sbox[row][col]
        output |= four_bit << (60 - 4 * i)
    return output


def pc1_split(master_key_128):
    if not (0 <= master_key_128 <= MASK_128):
        raise ValueError("master key must fit in 128 bits")
    C0 = permute(master_key_128, PC1_C, 128)
    D0 = permute(master_key_128, PC1_D, 128)
    return C0, D0


def extract_subkeys(C, D):
    K1 = permute(C ^ D, EP_TABLE, 64)
    combined = ((C & MASK_64) << 64) | (D & MASK_64)
    K2 = permute(combined, PC2A_TABLE, 128)
    K3 = permute(combined, PC2B_TABLE, 128)
    return K1, K2, K3


def key_schedule(master_key_128):
    C, D = pc1_split(master_key_128)
    subkeys = []
    for round_idx in range(16):
        shift = SHIFT_SCHEDULE[round_idx]
        C = rotl_64(C, shift)
        D = rotl_64(D, shift)
        subkeys.append(extract_subkeys(C, D))
    return subkeys


def f_function(R, K1, K2, K3, round_index):
    t1 = permute(R, EP_TABLE, 64)
    t2 = t1 ^ K1
    t3 = sbox_substitution(t2)
    t4 = t3 ^ K2
    t5 = mds_diffusion_64(t4)
    K1_lo64 = K1 & MASK_64
    KM = K1_lo64 ^ ROUND_CONSTANTS[round_index]
    t6 = t5 ^ KM
    t7 = (t6 + K3) & MASK_64
    K4 = (K1_lo64 ^ ROUND_CONSTANTS[round_index + 1]) & 0x3F
    t8 = rotl_64(t7, K4)
    return t8


def encrypt_block(plaintext_128, master_key_128):
    subkeys = key_schedule(master_key_128)
    L = (plaintext_128 >> 64) & MASK_64
    R =  plaintext_128        & MASK_64
    for i in range(16):
        K1, K2, K3 = subkeys[i]
        f_out = f_function(R, K1, K2, K3, i)
        L, R = R, (L ^ f_out) & MASK_64
    return ((R << 64) | L) & MASK_128


def decrypt_block(ciphertext_128, master_key_128):
    subkeys = key_schedule(master_key_128)
    L = (ciphertext_128 >> 64) & MASK_64
    R =  ciphertext_128        & MASK_64
    for i in range(15, -1, -1):
        K1, K2, K3 = subkeys[i]
        f_out = f_function(R, K1, K2, K3, i)
        L, R = R, (L ^ f_out) & MASK_64
    return ((R << 64) | L) & MASK_128


def test_roundtrip(num_trials=100):
    import secrets
    for _ in range(num_trials):
        P = secrets.randbits(128)
        K = secrets.randbits(128)
        assert decrypt_block(encrypt_block(P, K), K) == P
    print(f"Round-trip OK for {num_trials} random (P, K) pairs.")


def test_avalanche(num_trials=1000):
    import secrets
    import math
    counts = []
    for _ in range(num_trials):
        P = secrets.randbits(128)
        K = secrets.randbits(128)
        bit = secrets.randbits(7)
        P2 = P ^ (1 << bit)
        diff = encrypt_block(P, K) ^ encrypt_block(P2, K)
        counts.append(bin(diff).count('1'))
    mean = sum(counts) / len(counts)
    variance = sum((c - mean) ** 2 for c in counts) / len(counts)
    stddev = math.sqrt(variance)
    print(f"Avalanche — mean: {mean:.2f} / 128 bits flipped  (stddev: {stddev:.2f})")


def test_entropy(num_blocks=100000):
    import math
    key = 0x0123456789ABCDEFFEDCBA9876543210
    freq = [0] * 256
    for i in range(num_blocks):
        ct = encrypt_block(i, key)
        for b in range(16):
            freq[(ct >> (8 * b)) & 0xFF] += 1
    total = sum(freq)
    H = -sum((f / total) * math.log2(f / total) for f in freq if f > 0)
    print(f"Per-byte Shannon entropy: {H:.4f} bits  (ideal ≈ 8.0000)")


def _self_test():
    assert gmul(0x57, 0x13) == 0xFE
    assert mixcolumns_4((0, 0, 0, 0)) == (0, 0, 0, 0)
    a = (0xDB, 0x13, 0x53, 0x45)
    b = (0xF2, 0x0A, 0x22, 0x5C)
    a_xor_b = tuple(x ^ y for x, y in zip(a, b))
    Ma = mixcolumns_4(a)
    Mb = mixcolumns_4(b)
    Mab = mixcolumns_4(a_xor_b)
    assert tuple(x ^ y for x, y in zip(Ma, Mb)) == Mab
    identity_64 = tuple(range(1, 65))
    assert permute(0xDEADBEEFCAFEBABE, identity_64, 64) == 0xDEADBEEFCAFEBABE
    assert rotl_64(0x123456789ABCDEF0, 0)  == 0x123456789ABCDEF0
    assert rotl_64(0x123456789ABCDEF0, 64) == 0x123456789ABCDEF0
    assert rotl_64(0x123456789ABCDEF0, 4)  == 0x23456789ABCDEF01
    sks = key_schedule(0x0123456789ABCDEFFEDCBA9876543210)
    assert len(sks) == 16
    assert len(set(k[0] for k in sks)) == 16

_self_test()


if __name__ == "__main__":
    sample_key   = 0x0123456789ABCDEFFEDCBA9876543210
    sample_plain = 0x00112233445566778899AABBCCDDEEFF

    ciphertext = encrypt_block(sample_plain, sample_key)
    decrypted  = decrypt_block(ciphertext,   sample_key)

    print(f"Plaintext : {sample_plain:032X}")
    print(f"Key       : {sample_key:032X}")
    print(f"Ciphertext: {ciphertext:032X}")
    print(f"Decrypted : {decrypted:032X}")
    print(f"Round-trip OK: {decrypted == sample_plain}\n")

    sks = key_schedule(sample_key)
    print(f"{'Round':>5}  {'K1 (96-bit)':<26}  {'K2 (64-bit)':<18}  {'K3 (64-bit)':<18}")
    print("-" * 76)
    for i, (K1, K2, K3) in enumerate(sks):
        print(f"{i:>5}  {K1:024X}  {K2:016X}  {K3:016X}")

    print()
    test_roundtrip()
    test_avalanche()
    test_entropy()