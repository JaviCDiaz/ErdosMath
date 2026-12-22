"""Erdos 644, two blocks.  Reduced situation after the "middle gap" argument:
block sizes u1,u2, s = u1+u2-7/4 > 0, and two profiles
   L = (l1, l2), l2 = 4u2/7 + a, l1 = 1 - l2      (heavy in block 2, excess a > 0)
   R = (r1, r2), r1 = 4u1/7 + b, r2 = 1 - r1      (heavy in block 1, excess b > 0)
with a + b < 3s/7.   Question: is there always a bad seven using only L and R ?
For each Fano 2-colouring (subset Lam of the 7 points carrying profile L) solve the two block LPs.
Reports, on a parameter grid, which colourings work, and the points where no Fano colouring works.
"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog

LINES = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
MBAR = np.array([[0 if i in L else 1 for L in LINES] for i in range(7)], float)   # rooms = MBAR @ lam


def min_mass(need):
    res = linprog(np.ones(7), A_ub=-MBAR, b_ub=-np.array(need), bounds=[(0, None)] * 7, method="highs")
    return res.fun


def classes():
    """representatives of subsets of Fano points up to automorphism, described by an invariant."""
    reps = {}
    for mask in range(128):
        S = [i for i in range(7) if mask >> i & 1]
        nl = sum(1 for L in LINES if all(i in S for i in L))          # lines inside S
        nc = sum(1 for L in LINES if all(i not in S for i in L))      # lines inside complement
        key = (len(S), nl, nc)
        reps.setdefault(key, S)
    return reps


def fano_ok(u1, u2, a, b, S, tol=1e-9):
    l2 = 4 * u2 / 7 + a; l1 = 1 - l2
    r1 = 4 * u1 / 7 + b; r2 = 1 - r1
    if min(l1, l2, r1, r2) < -tol:
        return None
    n1 = [l1 if i in S else r1 for i in range(7)]
    n2 = [l2 if i in S else r2 for i in range(7)]
    return min_mass(n1) <= u1 + tol and min_mass(n2) <= u2 + tol


if __name__ == "__main__":
    reps = classes()
    print("classes (|S|, lines in S, lines in complement):", sorted(reps))
    rng = np.random.default_rng(1)
    stats = {}; none = []
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    cnt = 0
    while cnt < N:
        u1, u2 = rng.uniform(0.3, 1.75, 2)
        s = u1 + u2 - 1.75
        if s <= 0: continue
        a, b = rng.uniform(0, 3 * s / 7, 2)
        if a + b >= 3 * s / 7: continue
        ok = {k: fano_ok(u1, u2, a, b, S) for k, S in reps.items()}
        if any(v is None for v in ok.values()): continue
        cnt += 1
        good = tuple(sorted(k for k, v in ok.items() if v))
        stats[good] = stats.get(good, 0) + 1
        if not good:
            none.append((u1, u2, a, b))
    for k, v in sorted(stats.items(), key=lambda t: -t[1])[:12]:
        print(v, k)
    print("points with no Fano colouring:", len(none))
    for p in none[:8]:
        u1, u2, a, b = p
        print("  u1=%.3f u2=%.3f a=%.3f b=%.3f  l2/u2=%.3f r1/u1=%.3f" % (u1, u2, a, b, (4*u2/7+a)/u2, (4*u1/7+b)/u1))
