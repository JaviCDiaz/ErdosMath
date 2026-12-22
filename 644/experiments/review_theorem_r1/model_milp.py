"""Model level: decide over ALL type families whether data satisfying (3.1) exist.
MILP (HiGHS, floating point) picks profiles + a non-covering support; an exact Fraction LP then certifies."""
import sys, time, random
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
from common import *

NT = len(TYPES)
TIDX = {D: t for t, D in enumerate(TYPES)}


def solve_model(u1, u2, X, time_limit=60.0):
    """returns ('feasible', prof, (m1,m2)) with exact certificate, ('infeasible',) or ('unknown', msg)."""
    X = sorted(set(X))
    nx = len(X)
    # variables: z[i][x] (7*nx) | y[D] (NT) | mu1[D] (NT) | mu2[D] (NT)
    oz, oy, o1, o2 = 0, 7 * nx, 7 * nx + NT, 7 * nx + 2 * NT
    nv = 7 * nx + 3 * NT
    rows = []
    lo, hi = [], []

    def add(coefs, l, h):
        rows.append(coefs); lo.append(l); hi.append(h)

    fu1, fu2 = float(u1), float(u2)
    fx = [float(x) for x in X]
    for i in range(7):
        add({oz + i * nx + a: 1.0 for a in range(nx)}, 1.0, 1.0)
        c = {o1 + TIDX[D]: 1.0 for D in TYPES if D >> i & 1}
        for a in range(nx):
            c[oz + i * nx + a] = -fx[a]
        add(c, 0.0, np.inf)
        c = {o2 + TIDX[D]: 1.0 for D in TYPES if D >> i & 1}
        for a in range(nx):
            c[oz + i * nx + a] = -(1.0 - fx[a])
        add(c, 0.0, np.inf)
    for i in range(6):                                   # symmetry: profiles non-decreasing
        c = {}
        for a in range(nx):
            c[oz + i * nx + a] = fx[a]
            c[oz + (i + 1) * nx + a] = -fx[a]
        add(c, -np.inf, 0.0)
    add({o1 + t: 1.0 for t in range(NT)}, -np.inf, fu1)
    add({o2 + t: 1.0 for t in range(NT)}, -np.inf, fu2)
    for t in range(NT):
        add({o1 + t: 1.0, oy + t: -max(fu1, 0.0)}, -np.inf, 0.0)
        add({o2 + t: 1.0, oy + t: -max(fu2, 0.0)}, -np.inf, 0.0)
    for D, E in COVER_PAIRS:
        add({oy + TIDX[D]: 1.0, oy + TIDX[E]: 1.0}, -np.inf, 1.0)
    A = lil_matrix((len(rows), nv))
    for r, c in enumerate(rows):
        for j, v in c.items():
            A[r, j] = v
    integrality = np.zeros(nv); integrality[:oy + NT] = 1
    lb = np.zeros(nv); ub = np.ones(nv); ub[o1:] = np.inf
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A.tocsr(), lo, hi), integrality=integrality,
               bounds=Bounds(lb, ub), options={"time_limit": time_limit})
    if res.status == 2:
        return ("infeasible",)
    if res.x is None:
        return ("unknown", res.message)
    xs = res.x
    prof = [X[int(np.argmax(xs[oz + i * nx: oz + (i + 1) * nx]))] for i in range(7)]
    fam = [D for D in TYPES if xs[oy + TIDX[D]] > 0.5]
    cert = exact_model_check(u1, u2, prof, fam)
    if cert is None:
        return ("unknown", "MILP float solution not certified exactly; profiles=%s fam=%s" % (prof, fam))
    return ("feasible", prof, cert)


if __name__ == "__main__":
    # smoke tests / negative controls
    t = time.time()
    print(solve_model(Fr(18, 10), Fr(5), [Fr(1)])[0], "expected feasible (complete family on 1.8k points)")
    print(solve_model(Fr(174, 100), Fr(5), [Fr(1)], 120)[0], "expected infeasible (complete family on 1.74k points)", time.time() - t)
