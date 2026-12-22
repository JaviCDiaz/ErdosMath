"""Erdos 644.  General (not only Fano) bad-seven test for profile families.

Seven members with profiles p_0..p_6.  Every point x of block j has a type D(x) = {i : x in A_i}, a subset of
{0..6}.  The seven sets have no 2-point transversal iff no two occurring types have union {0..6} (and no type is
the full set).  MILP: z_D in {0,1} (type D allowed), z_D + z_D' <= 1 if D u D' = full; masses mu_j(D) <= u_j z_D,
sum_D mu_j(D) <= u_j;  sum_{D containing i} mu_j(D) >= p_i[j]  (types may be shrunk, so >= suffices).
Returns the list of 7 profile indices of a bad seven, or None if none exists (in the k -> infinity model).
"""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

FULL = 127
TYPES = list(range(1, 127))


def general_bad_seven(P, g, u, time_limit=600):
    b, m = len(u), len(P)
    nT = len(TYPES)
    tix = {D: t for t, D in enumerate(TYPES)}
    nz, nmu, ns = nT, nT * b, 7 * m
    n = nz + nmu + ns
    rows = []; lo = []; hi = []
    def add(coefs, l, h):
        rows.append(coefs); lo.append(l); hi.append(h)
    for D in TYPES:                                   # non-covering
        comp = FULL ^ D
        # D' must contain comp ; enumerate supersets of comp with D' > D to avoid duplicates
        sub = D
        while True:
            Dp = comp | sub
            if Dp != FULL and Dp > D:
                add({tix[D]: 1, tix[Dp]: 1}, -np.inf, 1)
            if sub == 0: break
            sub = (sub - 1) & D
    for j in range(b):
        add({nz + j * nT + t: 1 for t in range(nT)}, -np.inf, float(u[j]))
        for t in range(nT):
            add({nz + j * nT + t: 1, t: -float(u[j])}, -np.inf, 0)
    for i in range(7):
        add({nz + nmu + i * m + p: 1 for p in range(m)}, 1, 1)
        for j in range(b):
            co = {nz + j * nT + tix[D]: 1 for D in TYPES if D >> i & 1}
            for p in range(m):
                if P[p][j]:
                    co[nz + nmu + i * m + p] = -P[p][j] / g
            add(co, 0, np.inf)
    for i in range(6):                                # symmetry: profile indices nondecreasing
        co = {}
        for p in range(m):
            co[nz + nmu + i * m + p] = co.get(nz + nmu + i * m + p, 0) + p
            co[nz + nmu + (i + 1) * m + p] = co.get(nz + nmu + (i + 1) * m + p, 0) - p
        add(co, -np.inf, 0)
    A = lil_matrix((len(rows), n))
    for r, co in enumerate(rows):
        for c, v in co.items():
            A[r, c] = v
    integrality = np.concatenate([np.ones(nz), np.zeros(nmu), np.ones(ns)])
    ub = np.concatenate([np.ones(nz), np.repeat([float(x) for x in u], nT), np.ones(ns)])
    res = milp(c=np.zeros(n), constraints=LinearConstraint(A.tocsr(), lo, hi), integrality=integrality,
               bounds=Bounds(np.zeros(n), ub), options={"time_limit": time_limit})
    if res.status == 0 and res.x is not None:
        s = res.x[nz + nmu:].reshape(7, m)
        types = [(TYPES[t], [round(res.x[nz + j * nT + t], 4) for j in range(b)]) for t in range(nT)
                 if any(res.x[nz + j * nT + t] > 1e-7 for j in range(b))]
        return [int(np.argmax(s[i])) for i in range(7)], types
    if res.status == 2:
        return None, None
    raise RuntimeError("MILP status %s: %s" % (res.status, res.message))


if __name__ == "__main__":
    from fractions import Fraction as Fr
    g = 12; u = [Fr(16, 12), Fr(16, 12)]; P = [(1, 11), (11, 1)]
    sev, types = general_bad_seven(P, g, u)
    print("bad seven:", sev)
    if types:
        for D, ms in types:
            print("  type", format(D, "07b"), "masses", ms)
