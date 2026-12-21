"""Combinatorial fact used in Corollary 6.16: for which k is there a set M of residues mod k, with no two
cyclically adjacent elements, that meets every translate j + {1, 3, ..., h-1}, h = 2*floor(k/2)?
(If no such M exists, a k-invariant solution needs adjacent runs of almost equal length infinitely often.)"""
from itertools import combinations
for k in range(2, 19):
    h = 2 * (k // 2); odd = list(range(1, h, 2)); found = None
    for size in range(1, k // 2 + 1):
        for M in combinations(range(k), size):
            Ms = set(M)
            if any((i + 1) % k in Ms for i in M): continue
            if all(any((j + i) % k in Ms for i in odd) for j in range(k)):
                found = M; break
        if found: break
    print(f"k={k:2d} h={h:2d}: admissible M:", found)
