"""Round 6: numeric check of the arithmetic of Case B (Cor 6.4): rho^q = 2, q odd.
a_j = ceil(rho^(j+theta)); check 2a_j-1 <= a_{j+q} <= 2a_j, and for X = one representative of each residue mod 2^D taken from a run
of the class above 2Z+2, Y=[a_j, a_j+Z-1], that 2y-x lies in R_{j+q-1} for all y,x once r_{j+q-1} >= K and r_j >= Z."""
import math, itertools
def run_start(q, theta, j): return math.ceil(2.0 ** ((j + theta) / q) - 1e-9)
bad = 0; tested = 0
for q in (1, 3, 5, 7):
    m = (q + 1) // 2; D = max(1, math.ceil(math.log2(2 * m))); Z = 15 * 4 ** D; N = 2 ** D
    for theta in (0.0, 0.123, 0.4, 0.585, 0.77, 0.999):
        a = lambda j: run_start(q, theta, j)
        for par in (0, 1):
            # X: first run of parity par with start >= 2Z+2 and length >= N
            j0 = next(j for j in itertools.count(0) if j % 2 == par and a(j) >= 2 * Z + 2 and a(j + 1) - a(j) >= N)
            X = list(range(a(j0), a(j0) + N)); K = max(X)
            for j in range(j0 + 2, j0 + 2 + 12 * q, 2):
                assert 2 * a(j) - 1 <= a(j + q) <= 2 * a(j), (q, theta, j)
                rj = a(j + 1) - a(j); rtop = a(j + q) - a(j + q - 1)
                if rj < Z or rtop < K or a(j) <= K: continue
                lo, hi = a(j + q - 1), a(j + q) - 1
                tested += 1
                for y in (a(j), a(j) + Z - 1):
                    for x in (X[0], X[-1]):
                        if not (lo <= 2 * y - x <= hi): bad += 1
print("configurations tested:", tested, "violations:", bad)
