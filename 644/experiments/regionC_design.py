"""Two blocks, very heavy region.  Test explicit patterns.
Sets 0,1,2 = L (a Fano line l0), sets 3..6 = R (its complement Q).
Pattern Dstar: {l0} + the six complements of the other lines (two L's + a pair of R's) + the four R-triples.
Mirror pattern: swap the roles of the blocks and of L and R (three R's, four L's)."""
import sys, itertools
import numpy as np
from regionC_patterns import sample, lp_feasible

LINES = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
mask = lambda S: sum(1 << i for i in S)
FANO6 = [mask(set(range(7)) - set(L)) for L in LINES[1:]]
TRI = [mask(T) for T in itertools.combinations(range(3, 7), 3)]
DSTAR = (3, tuple(sorted([mask((0, 1, 2))] + FANO6 + TRI)))


def mirror_feasible(pattern, p):
    u1, u2, g1, g2 = p
    return lp_feasible_swapped(pattern, (u2, u1, g2, g1))


def lp_feasible_swapped(pattern, p):
    # in the swapped world the "L" sets of the pattern play the role of R: profiles swap coordinates
    from scipy.optimize import linprog
    nL, types = pattern
    u = (p[0], p[1])
    l2 = p[1] - p[3]; r1 = p[0] - p[2]
    L = (1 - l2, l2); R = (r1, 1 - r1)
    nT = len(types); A = []; b = []
    for j in range(2):
        row = np.zeros(2 * nT); row[j * nT:(j + 1) * nT] = 1; A.append(row); b.append(u[j])
        for i in range(7):
            row = np.zeros(2 * nT)
            for t, D in enumerate(types):
                if D >> i & 1: row[j * nT + t] = -1
            A.append(row); b.append(-(L if i < nL else R)[j])
    res = linprog(np.zeros(2 * nT), A_ub=np.array(A), b_ub=np.array(b) + 1e-9, bounds=[(0, None)] * (2 * nT), method="highs")
    return res.status == 0


if __name__ == "__main__":
    N = int(sys.argv[1]); rng = np.random.default_rng(11)
    pts = [sample(rng) for _ in range(N)]
    a = np.array([lp_feasible(DSTAR, p) for p in pts])
    b = np.array([mirror_feasible(DSTAR, p) for p in pts])
    print("Dstar feasible:", int(a.sum()), " mirror:", int(b.sum()), " either:", int((a | b).sum()), "of", N)
    # closed-form prediction
    def B(p):
        u1, u2, g1, g2 = p
        return 3 - 3 * u2 + 3 * g2 + 2 * u1 <= 8 * g1 + 1e-9 and 2 - 2 * u1 + 2 * g1 <= 3 * g2 + 1e-9
    pred = np.array([B(p) for p in pts])
    print("closed form (B1 and B2) agrees with LP on Dstar:", int((pred == a).sum()), "of", N)
    for p, x, y in zip(pts, a, b):
        if not (x or y):
            print("  uncovered: u1=%.3f u2=%.3f g1=%.3f g2=%.3f   g1/u1=%.3f g2/u2=%.3f" % (*p, p[2] / p[0], p[3] / p[1]))
            break
