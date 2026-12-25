# Weight-3 binary codes correcting one adjacent transposition: exact values for lengths 13 and 14

**Cyrus White (whiteshade15)**, December 2026

## Results

Let T(n,k) be the largest number of binary words of length n and weight k such that no two of them can become the same word when each undergoes at most one swap of two adjacent symbols. Let T°(n,k) be the same maximum when the first and last symbols also count as adjacent. T(n,k) is the packing number of the k-token graph of the path P_n, and T°(n,k) that of the cycle C_n.

| n | T(n,3) | previously published | T°(n,3) | previously published |
|---|---|---|---|---|
| 12 | 41 | 41 [1] | **40** | none found |
| 13 | **52** | 50 to 54 [1] | **47** | none found |
| 14 | **64** | 63 to 67 [1] | at least 58 | none found |

Values in bold are, to our knowledge, new. The value T(12,3) = 41 is due to Ndjatchi et al. [1]; we only give a second, solver-independent proof. They ask for the exact value of T(n,3) for n > 12, and the table answers this for n = 13 and n = 14.

We also give explicit codes that improve the published lower bounds of [1] for n = 15 to 18. These codes are not proved optimal.

| n | our code | lower bound in [1] | upper bound in [1] |
|---|---|---|---|
| 15 | 78 | 75 | 82 |
| 16 | 95 | 91 | 136 |
| 17 | 113 | 109 | 163 |
| 18 | 134 | 127 | 190 |

**Remark.** For n = 6 to 14, T(n,3) equals the sum of round(i²/16) for i = 1 to n (OEIS A177189). This is not a formula for all n: at n = 16 the sum is 94, and we have a code of size 95.

## Length 12, other weights

These explicit codes give lower bounds for the first unknown terms of OEIS A057608 and A057657. By symmetry, weight k and weight 12 − k have the same maximum.

| weight | 0 | 1 | 2 | 3 | 4 | 5 | 6 | total, weights 0 to 12 |
|---|---|---|---|---|---|---|---|---|
| without end-around swap | 1 | 4 | 15 | 41 | ≥ 78 | ≥ 115 | ≥ 132 | **≥ 640** |
| with end-around swap | 1 | 4 | 13 | 40 | ≥ 70 | ≥ 102 | ≥ 120 | **≥ 580** |

The values for weight 2 were already known [2, 3]. A strengthened Lovász theta bound, computed in floating point, suggests that the totals are at most 675 and 629. We do not claim these upper bounds as proved.

## How the exact values are proved

*Lower bounds.* The codes are listed in `codes/`, one word per line. The checker computes, for each word, the set of words reachable by at most one swap, and confirms that these sets are pairwise disjoint.

*Upper bounds.* Each certificate is a finite case tree. An inner node picks a word x and splits into "x is in the code" (every word in conflict with x is removed) and "x is not in the code". A leaf gives nonnegative integer weights, over a common denominator D, to sets of pairwise conflicting words. A code contains at most one word of each such set. So if every remaining word has total weight at least D, the code has at most (words already chosen) + (sum of the weights)/D words. At every leaf this number is strictly less than the claimed maximum plus one.

| case | leaves |
|---|---|
| T(12,3) ≤ 41 | 41 |
| T°(12,3) ≤ 40 | 1 |
| T(13,3) ≤ 52 | 142 |
| T°(13,3) ≤ 47 | 1031 |
| T(14,3) ≤ 64 | 3527 |

The trees were found with a floating-point linear programming solver (HiGHS), but the proof does not depend on it: `check.py` is a short program that uses only the Python standard library and integer arithmetic.

```
python3 check.py certificates/cert_n13_k3_lin.json.gz codes/code_n13_k3_lin.txt
python3 check_codes.py codes/*.txt
```

As a test, the same method returns the values in OEIS for weight 3 at n = 10 and n = 11 (24 and 32, and 21 and 28 with the end-around swap).

## Files

- `check.py`: certificate checker. `check_codes.py`: checker for codes alone.
- `certificates/`, `codes/`: the data. `lin` means without the end-around swap, `cyc` with it.
- `search/`: the programs that found the codes and the trees. They are not needed to verify the results.

## Use of AI

The programs, the computations and this text were produced with Claude (Anthropic), under the direction of the author.

## References

1. C. Ndjatchi, J. A. Escareno Fernández, L. M. Ríos-Castro, T. Ibarra-Pérez, H. C. Correa-Aguado, H. Pineda Martínez, *On the packing number of 3-token graph of the path graph P_n*, AIMS Mathematics 9(5) (2024), 11644–11659. doi:10.3934/math.2024571
2. J. M. Gómez Soto, J. Leaños, L. M. Ríos-Castro, L. M. Rivera, *The packing number of the double vertex graph of the path graph*, arXiv:1711.03682
3. L. M. Rivera, *An improved lower bound for the packing number of the 2-token graph of the cycle*, arXiv:2609.31991
4. OEIS, sequences A057608, A057657, A085684, A085685, A177189
