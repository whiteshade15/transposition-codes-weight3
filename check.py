#!/usr/bin/env python3
"""Checks a certificate with integer arithmetic only (standard library, no solver).
Usage: python3 check.py cert.json[.gz] code.txt
Claim: the largest set of binary words of length n and weight k whose "balls"
(the word plus all words reached by swapping two adjacent symbols; the first and
last symbols count as adjacent if "cyclic") are pairwise disjoint has exactly
the size of the code listed in code.txt.

Tree node {"v":x,"in":T1,"out":T2}: x is in the code (T1) or not (T2).
Leaf {"w":[[S,a],...]}: each S is a set of pairwise conflicting words, a>=0 its
integer weight over D. If every still-allowed word gets total weight >= D, the
code has at most (#chosen) + sum(a)/D words."""
import gzip, json, sys
from itertools import product, combinations
def need(ok, msg):
    if not ok: sys.exit("REJECTED: " + msg)
c = json.load((gzip.open if sys.argv[1].endswith(".gz") else open)(sys.argv[1], "rt")); n, D, bound = c["n"], c["D"], c["bound"]
code = open(sys.argv[2]).read().split()
W = ["".join(p) for p in product("01", repeat=n) if p.count("1") == c["weight"]]
def ball(x):
    r = {x} | {x[:i] + x[i+1] + x[i] + x[i+2:] for i in range(n-1)}
    if c["cyclic"]: r.add(x[-1] + x[1:-1] + x[0])
    return r
B = {x: ball(x) for x in W}
conf = {x: {y for y in W if B[x] & B[y]} for x in W}     # includes x itself
need(isinstance(D, int) and D > 0, "D")
stack, leaves = [(c["tree"], frozenset(W), 0)], 0
while stack:
    t, free, k = stack.pop()
    if "v" in t:
        x = t["v"]; need(x in free, "branch word")
        stack.append((t["in"], free - conf[x], k + 1)); stack.append((t["out"], free - {x}, k)); continue
    cover = dict.fromkeys(W, 0); total = 0
    for S, a in t["w"]:
        need(type(a) is int and a >= 0 and len(set(S)) == len(S), "weight")
        need(all(y in conf[x] for x, y in combinations(S, 2)), "not a clique")
        total += a
        for x in S: cover[x] += a
    need(all(cover[x] >= D for x in free), "uncovered word")
    need(k * D + total < (bound + 1) * D, "leaf bound")
    leaves += 1
need(len(set(code)) == len(code) and set(code) <= set(W), "code words")
need(all(not B[x] & B[y] for x, y in combinations(code, 2)), "code conflict")
print(f"n={n} weight={c['weight']} cyclic={bool(c['cyclic'])}: code of size {len(code)}, upper bound {bound} ({leaves} leaves)",
      "=> EXACT" if len(code) == bound else "=> bracket")
