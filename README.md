# Constant-Weight Ranker 4096
Constant-Weight Ranker 4096 provides a 1-bit compression gain on fixed-weight 4096-bit data. In datasets where entropy is highest—specifically around 2048 ones and values near it—it guarantees a precise 1-bit reduction using fixed weights. This represents a small step toward overcoming the limitations imposed by the second law of thermodynamics.

# 🧮 Constant-Weight Bitstring Entropy Encoder  
*A combinatorial ranking–based encoding system for 4096-bit fixed-weight sequences.*

This project implements a high-efficiency, lossless encoding system for **4096‑bit constant‑weight binary strings**, using:

- **Combinatorial ranking & unranking**
- **5‑bit prefix weight encoding**
- **Fixed 4095‑bit deterministic frames**
- **Shannon‑near‑optimal entropy efficiency**

---

# 📌 Overview

The encoder generates 4096‑bit binary strings that contain exactly **k ones**, where:

```
2033 ≤ k ≤ 2064
```

This range is centered near 2048 (half of 4096), which corresponds to the **maximum entropy region** of constant‑weight combinations.

Each bitstring is mapped to an integer **rank**, padded to a fixed length (4090 bits), and stored with a **5‑bit prefix** representing `k`.

Final encoded frame:

```
[prefix: 5 bits] + [rank: 4090 bits] = 4095 bits
```

---

# 🧠 Mathematical Background

## ✔ 1. Constant‑Weight Combination Count

A 4096‑bit binary string with exactly **k ones** belongs to a set of size:

$$
|\Omega_k| = \binom{4096}{k}
$$

The Shannon entropy of a uniformly selected constant‑weight sequence is:

$$
H = \log_2\!\left(\binom{4096}{k}\right)
$$

For values near \(k = 2048\):

$$
H \approx 4089.6 \text{ bits}
$$

This is extremely close to the maximum entropy attainable for a 4096‑bit structure.

---

## ✔ 2. Combinatorial Ranking

The encoder computes a unique integer `rank` for each bitstring based on the positions of the ones.

For each bit position \(i\):

- If the bit is **1**, we **add** the number of remaining combinations.
- If the bit is **0**, we **skip** those combinations.

Formally:

$$
\mathrm{rank} = \sum_{i=0}^{4095} c_i
$$


Rank always satisfies:

$$
0 \le \text{rank} < \binom{4096}{k}
$$

---

## ✔ 3. Fixed‑Length Encoding Layout

To ensure deterministic output, the encoder:

1. Converts rank → binary  
2. Pads it to **exactly 4090 bits**
3. Prepends a **5‑bit prefix** encoding the value of `k`

Final representation:

$$
\text{encoded} = 
\text{prefix}_{5\text{ bits}}
\;\Vert\;
\text{rank}_{4090\text{ bits}}
$$

Total:

$$
5 + 4090 = 4095 \text{ bits}
$$

---

## ✔ 4. Decoding & Unranking

Decoding reverses the process:

1. Read first 5 bits → recover `k`
2. Read next 4090 bits → integer rank
3. Rebuild bitstring using **combinatorial unranking**

Unranking logic per position \(i\):

- If:

$$
\text{rank} < \binom{4096 - i - 1}{k}
$$

then:

```
bit[i] = 0
```

- Otherwise:

```
bit[i] = 1
rank = rank - binom(4096 - i - 1, k)
k = k - 1
```

This guarantees:

$$
\text{decode(encode(bits))} = \text{bits}
$$

—full mathematical reversibility.

---

# 📊 Entropy Efficiency

### Theoretical entropy required:

$$
4089.6\ \text{bits (rank)} + 5\ \text{bits (prefix)} = 4094.6\ \text{bits}
$$

### Actual encoded size:

$$
4095\ \text{bits}
$$

### Overhead:

$$
4095 - 4094.6 = 0.4\ \text{bits}
$$

The encoder operates **within ~0.4 bits of the Shannon limit**, which is exceptionally efficient for a fixed‑length representation.

---

# 🛠 How to Use

## Encode

```
python crec_encode.py 10
```

Outputs:

- `orjinal.txt`
- `encode.txt`
- `report.txt`

## Decode

```
python crec_decode.py
```

Outputs:

- `decode.txt`
- `decode_report.txt`

Decoder verifies:

```
Success rate: 100.00%
```

---

# 📘 Conclusion

This system demonstrates:

- High‑entropy combinatorial encoding  
- Lossless rank/unrank transformation  
- Deterministic fixed‑length data frames  
- Near‑optimal entropy utilization  
- Fully reversible encode/decode pipeline  

COPYRIGHT (( M.E.) (PIYXU 2025))
https://github.com/piyxu/CWR-4096

