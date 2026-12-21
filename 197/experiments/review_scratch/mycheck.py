"""Independent witness checker for M(n,c): reads output of sat_ratio.py (colour string, A: list, B: list)."""
import sys, ast
from fractions import Fraction
lines = [l.strip() for l in open(sys.argv[1]) if l.strip()]
c = Fraction(sys.argv[2])
hdr = lines[0]; col = lines[1]; A = ast.literal_eval(lines[2][2:].strip()); B = ast.literal_eval(lines[3][2:].strip())
n = len(col)
assert sorted(A + B) == list(range(1, n + 1)), "not a partition of [1,n]"
assert all(col[v - 1] == "A" for v in A) and all(col[v - 1] == "B" for v in B)
bad = 0
for L in (A, B):
    S = set(L)
    # definition-level check: scan triples of positions i<j<k for monotone AP
    for j, y in enumerate(L):
        before = set(L[:j]); after = S - before - {y}
        for x in before:
            z = 2 * y - x
            if z in after: bad += 1; print("monotone AP", x, y, z)
    for i, u in enumerate(L):
        for v in L[:i]:
            if v > c * u: bad += 1; print("lag violation: ", v, "before", u)
print(hdr, "| n =", n, "| |A|,|B| =", len(A), len(B), "| violations:", bad)
