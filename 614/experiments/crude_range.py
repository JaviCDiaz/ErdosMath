"""Erdos #614.  Range of the rigorous "stuck lemma" argument (see NOTA_614.md, Teorema A).
For a delta>=2 F_m-free graph on n=m+r vertices: delete safe vertices until stuck at c*=n-j>=m+1 (j<=r-1);
excess <= phi(c*) + sum_{i<j} (n-i-2), phi(c) = max_{0<=u<=c/2} (c/2 - 3u/2 + C(u,2)).
Theorem holds for (m,n) when this bound is <= X = C(m-2,2)-1 for every admissible j."""
from math import comb
def phi(c):
    return max(c / 2 - 1.5 * u + comb(u, 2) for u in range(0, c // 2 + 1))
def ok(m, r):
    n = m + r; X = comb(m - 2, 2) - 1
    for j in range(0, r):
        cs = n - j
        if cs < m + 1: break
        if phi(cs) + sum(n - i - 2 for i in range(j)) > X: return False
    return True
for m in list(range(6, 31)) + [40, 60, 100, 200, 1000]:
    r = 0
    while r + 1 <= m - 4 and ok(m, r + 1): r += 1
    print(f"m={m}: exact formula proven for n <= m+{r} (window n <= {2*m-4}),  r/m={r/m:.3f}")
