"""Two blocks, both very heavy.  Collect type-supports of bad sevens found by the MILP at random parameter points,
then find a small set of supports ("patterns") whose LP is feasible at every sampled point (greedy cover).
Parameters: u1,u2 and the miss sizes g2 = u2 - l2 (of L in block 2), g1 = u1 - r1 (of R in block 1):
   max(0,u_j-1) <= g_j < u_j/3 ,  g1 + g2 > 3/4.
"""
import sys, pickle, time
import numpy as np
from scipy.optimize import linprog
from general_check import general_bad_seven


def sample(rng):
    while True:
        u1, u2 = rng.uniform(0.75, 1.5, 2)
        lo1, lo2 = max(0, u1 - 1), max(0, u2 - 1)
        if lo1 >= u1 / 3 or lo2 >= u2 / 3: continue
        g1 = rng.uniform(lo1, u1 / 3); g2 = rng.uniform(lo2, u2 / 3)
        if g1 + g2 <= 0.75: continue
        return u1, u2, g1, g2


def profiles(p):
    u1, u2, g1, g2 = p
    l2 = u2 - g2; r1 = u1 - g1
    return (1 - l2, l2), (r1, 1 - r1)


def lp_feasible(pattern, p, tol=1e-9):
    nL, types = pattern            # sets 0..nL-1 are L, the rest R ; types = tuple of masks
    u = (p[0], p[1]); L, R = profiles(p)
    nT = len(types)
    # variables mu[j][t]
    A = []; b = []
    for j in range(2):
        row = np.zeros(2 * nT); row[j * nT:(j + 1) * nT] = 1; A.append(row); b.append(u[j])
        for i in range(7):
            row = np.zeros(2 * nT)
            for t, D in enumerate(types):
                if D >> i & 1: row[j * nT + t] = -1
            need = (L if i < nL else R)[j]
            A.append(row); b.append(-need)
    res = linprog(np.zeros(2 * nT), A_ub=np.array(A), b_ub=np.array(b) + tol, bounds=[(0, None)] * (2 * nT), method="highs")
    return res.status == 0


def canon(sev, types):
    """relabel sets so that L sets come first; return (nL, sorted maximal types)."""
    order = [i for i in range(7) if sev[i] == 0] + [i for i in range(7) if sev[i] == 1]
    pos = {old: new for new, old in enumerate(order)}
    ms = set()
    for D, _ in types:
        ms.add(sum(1 << pos[i] for i in range(7) if D >> i & 1))
    # keep maximal types only, then close downward implicitly (LP uses >= so maximal types suffice)
    mx = [D for D in ms if not any(E != D and (D & E) == D for E in ms)]
    return (sev.count(0), tuple(sorted(mx)))


if __name__ == "__main__":
    N = int(sys.argv[1]); rng = np.random.default_rng(5)
    pts = [sample(rng) for _ in range(N)]
    pats = {}
    t0 = time.time()
    for p in pts[: int(sys.argv[2]) if len(sys.argv) > 2 else 80]:
        sev, types = general_bad_seven(list(profiles(p)), 1, [p[0], p[1]], time_limit=120)
        if sev is None:
            print("NO BAD SEVEN at", p); continue
        pats[canon(sev, types)] = 1
    pats = list(pats)
    print("distinct patterns:", len(pats), "time %.0fs" % (time.time() - t0), flush=True)
    cover = np.array([[lp_feasible(pt, p) for p in pts] for pt in pats])
    print("coverage per pattern (top):", sorted(cover.sum(axis=1), reverse=True)[:10], "of", N)
    left = np.ones(N, bool); chosen = []
    while left.any():
        gains = (cover & left).sum(axis=1)
        k = int(gains.argmax())
        if gains[k] == 0:
            print("uncovered points:", int(left.sum())); break
        chosen.append(k); left &= ~cover[k]
        print("pattern", k, "nL", pats[k][0], "types", [format(D, "07b")[::-1] for D in pats[k][1]], "new", int(gains[k]), "left", int(left.sum()), flush=True)
    pickle.dump((pts, pats, chosen), open("regionC_patterns.pkl", "wb"))
