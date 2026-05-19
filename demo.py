"""
examples/demo.py
Demonstrates ADES encrypt/decrypt, key schedule inspection,
and the three built-in statistical tests.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from ades import (
    encrypt_block, decrypt_block, key_schedule,
    test_roundtrip, test_avalanche, test_entropy,
)

SEPARATOR = "─" * 72

# ── 1. Basic encrypt / decrypt ─────────────────────────────────────────────────
print(SEPARATOR)
print("ADES — Basic Encrypt / Decrypt Demo")
print(SEPARATOR)

key   = 0x0123456789ABCDEFFEDCBA9876543210
plain = 0x00112233445566778899AABBCCDDEEFF

ct = encrypt_block(plain, key)
pt = decrypt_block(ct, key)

print(f"  Plaintext : {plain:032X}")
print(f"  Key       : {key:032X}")
print(f"  Ciphertext: {ct:032X}")
print(f"  Decrypted : {pt:032X}")
print(f"  Round-trip: {'✓ OK' if pt == plain else '✗ FAIL'}")

# ── 2. Key schedule inspection ─────────────────────────────────────────────────
print()
print(SEPARATOR)
print("Key Schedule — 16 rounds × (K1, K2, K3)")
print(SEPARATOR)
print(f"  {'Round':>5}  {'K1 (96-bit)':>24}  {'K2 (64-bit)':>16}  {'K3 (64-bit)':>16}")
print("  " + "─" * 70)
for i, (K1, K2, K3) in enumerate(key_schedule(key)):
    print(f"  {i:>5}  {K1:024X}  {K2:016X}  {K3:016X}")

# ── 3. Statistical tests ───────────────────────────────────────────────────────
print()
print(SEPARATOR)
print("Statistical Tests")
print(SEPARATOR)
test_roundtrip(num_trials=200)
test_avalanche(num_trials=1000)
test_entropy(num_blocks=50_000)
print(SEPARATOR)
