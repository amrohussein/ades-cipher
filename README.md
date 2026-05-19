# ADES — Advanced Data Encryption Standard

> A modernized 128-bit Feistel block cipher designed as an academic successor to DES.  
> **University of Jordan · Cryptography · May 2026**  
> Authors: Amro Khaled Hussein · Abdulelah Mareai

---

## Overview

ADES addresses the four principal weaknesses of legacy DES:

| Parameter | DES | ADES |
|---|---|---|
| Block size | 64-bit | **128-bit** |
| Key size | 56-bit | **128-bit** |
| Rounds | 16 | 16 |
| EP output | 48-bit | **96-bit** |
| Subkeys / round | 1 × 48b | **K1 (96b) + K2 + K3 (64b each)** |
| Diffusion | P-box | **AES MixColumns (MDS, branch 5)** |
| Nonlinear layer | S-boxes | **S-boxes + ARX** |
| Slide resistance | None | **RC[i] per round** |
| Brute-force work | 2⁵⁶ | **2¹²⁸** |

---

## Architecture

### Feistel Network
16-round Feistel structure. Each round:
```
Li = Ri-1
Ri = Li-1 ⊕ F(Ri-1, Ki)
```
Decryption runs the same network with subkeys reversed — F need not be invertible.

### F-Function Pipeline (8 stages)

```
Ri-1 (64-bit)
    │
    ▼
[1] EP          64 → 96 bits (fixed expansion, 32 bits duplicated)
    │
    ▼
[2] ⊕ K1        96-bit XOR with subkey K1(i)
    │
    ▼
[3] S-boxes     16 × (6-bit → 4-bit), 96 → 64 bits  ← primary nonlinearity
    │
    ▼
[4] ⊕ K2        64-bit key injection before diffusion
    │
    ▼
[5] MixColumns  AES MDS matrix, branch number 5 (applied to each 32-bit half)
    │
    ▼
[6] ⊕ KM(i)    KM = lo64(K1) ⊕ RC[i]  ← slide-attack prevention
    │
    ▼
[7] ⊞ K3        Modular addition mod 2⁶⁴  ← ARX nonlinearity
    │
    ▼
[8] RotL(K4)    K4 = (lo64(K1) ⊕ RC[i+1]) & 0x3F  ← key-dependent rotation
    │
    ▼
F output (64-bit)
```

### Key Schedule
- **PC-1**: Lossless 128-bit split — odd-indexed bits → C₀, even-indexed → D₀ (no bits discarded, unlike DES).
- **Circular shifts**: DES shift schedule applied to 64-bit registers (1 or 2 bits per round).
- **PC-2 extraction** produces three independent subkeys per round:
  - `K1 = EP(Ci ⊕ Di)` — 96-bit, feeds the S-box layer
  - `K2 = PC2A(Ci ∥ Di)` — 64-bit, matrix pre-mask
  - `K3 = PC2B(Ci ∥ Di)` — 64-bit, ARX addition key

---

## Security Properties

| Attack | Complexity / Status |
|---|---|
| Brute-force | 2¹²⁸ operations |
| Differential cryptanalysis | ≥ 2⁸⁸ chosen plaintexts |
| Linear cryptanalysis | Bias ≈ 2⁻¹⁶¹ (not exploitable) |
| Slide attacks | Prevented by unique RC[i] per round |
| Birthday bound | 2⁶⁴ (128-bit block) |

---

## Usage

**Requirements:** Python 3.8+, no external dependencies.

```python
from ades import encrypt_block, decrypt_block, key_schedule

key        = 0x0123456789ABCDEFFEDCBA9876543210
plaintext  = 0x00112233445566778899AABBCCDDEEFF

ciphertext = encrypt_block(plaintext, key)
recovered  = decrypt_block(ciphertext, key)

assert recovered == plaintext
```

Run the built-in test suite:

```bash
python ades.py
```

Expected output:
```
Plaintext : 00112233445566778899AABBCCDDEEFF
Key       : 0123456789ABCDEFFEDCBA9876543210
Ciphertext: <hex>
Decrypted : 00112233445566778899AABBCCDDEEFF
Round-trip OK: True

Round-trip OK for 100 random (P, K) pairs.
Avalanche — mean: ~64.xx / 128 bits flipped  (stddev: ~x.xx)
Per-byte Shannon entropy: ~7.9xxx bits  (ideal ≈ 8.0000)
```

---

## Repository Structure

```
ades-cipher/
├── ades.py                  # Core cipher implementation
├── tests/
│   └── test_ades.py         # pytest test suite
├── examples/
│   └── demo.py              # Usage examples
├── docs/
│   ├── FINAL_REPORT.pdf     # Full technical report
│   └── CRYPTO_PRESENTATION.pdf  # Presentation slides
└── README.md
```

---

## Running Tests

```bash
pip install pytest
pytest tests/ -v
```

---

## Academic Context

This cipher was developed as a course project for the Cryptography course at the University of Jordan, under the supervision of **Dr. Oraib Abualganam**. It is intended for educational purposes — it has not undergone third-party cryptanalysis and should not be used in production systems.

---

## References

1. NIST, *Data Encryption Standard (DES)*, FIPS PUB 46-3, 1999.  
2. W. Stallings, *Cryptography and Network Security*, 8th ed., Pearson, 2020.  
3. J. Daemen & V. Rijmen, *The Design of Rijndael: AES*, Springer, 2002.  
4. NIST, *Secure Hash Standard (SHS)*, FIPS PUB 180-4, 2015.  
5. D. J. Bernstein, *ChaCha, a variant of Salsa20*, SASC, 2008.  
6. E. Biham & A. Shamir, *Differential Cryptanalysis of DES*, Springer, 1993.  
7. M. Matsui, *Linear Cryptanalysis Method for DES Cipher*, EUROCRYPT 1993.
