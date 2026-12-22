"""Erdos 644 (r = 7).  Asymptotic search for "profile families" beating 3k/4.

Model.  Ground set split into b blocks V_1..V_b, |V_j| = u_j k.  A profile is a vector a = (a_1..a_b) >= 0 with
sum 1 and a_j <= u_j.  Given a set P of profiles, F(P) = all k-sets A with (|A n V_j|/k)_j in P.

Transversal number (in units of k, k -> infinity):  a transversal chooses thresholds c_j (or none) and leaves
fewer than c_j k points of V_j untouched; it kills profile a iff a_j >= c_j for some chosen j.
tau(P) = min sum_{j chosen} (u_j - c_j) over threshold vectors killing every profile.

Bad seven of Fano type: seven members A_0..A_6 with profiles p_0..p_6 in P and, in every block j, weights
lam_j(l) >= 0 on the 7 Fano lines with sum <= u_j such that the room of point i,
  room_j(i) = sum_{l not containing i} lam_j(l),  is >= p_i[j].
(Points of block j labelled l lie in exactly the sets A_i with i not on l; two points always miss a common set,
so the seven sets have no 2-point transversal.)  Existence of such data is sufficient for failing (7,2).

The search: profiles on the grid (1/g)Z^b.  CP-SAT master chooses P such that tau(P) > target (every threshold
vector of cost <= target leaves a surviving profile) and avoiding all learned bad sevens; a MILP looks for a
Fano bad seven inside P; the profiles used are forbidden together; repeat.
If no Fano bad seven exists, general_check.py looks for a bad seven of any type.
Every bad seven used as a learned clause is re-verified in exact integer arithmetic (exact_verify.py).
Outcome "INFEASIBLE" = every profile family on this grid whose asymptotic cost min_c sum(u_j - c_j) is > target
contains a bad seven for all k divisible by a suitable integer (exact, given CP-SAT's UNSAT answer for the master).
Note: the exact finite value is tau = min_c (k*cost(c) + number of chosen blocks), so families of cost exactly
`target` have tau > target*k but are NOT examined; run with a smaller target to include them.
"CANDIDATE" is not exact (floating-point MILP infeasibility, time limits, denominators): it only flags a family
for a separate exact study.  Outcome "CANDIDATE" = a family with tau > target and no bad seven at all in the model.

usage: python profile_search.py g target u1 u2 [u3 ...]      (u_j as fractions like 9/10)
"""
import sys, itertools, time
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from ortools.sat.python import cp_model

LINES = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]


def profiles(g, u):
    b = len(u)
    out = []
    def rec(j, left, cur):
        if j == b - 1:
            if Fr(left, g) <= u[j]:
                out.append(tuple(cur + [left]))
            return
        for x in range(0, left + 1):
            if Fr(x, g) <= u[j]:
                rec(j + 1, left - x, cur + [x])
    rec(0, g, [])
    return out          # integer vectors, sum g


def threshold_vectors(g, u, target):
    """all threshold vectors c (entries 1..g in grid units, or None) of cost <= target.
    Returns list of tuples; only the cost-maximal ones matter but we keep all minimal-survivor ones."""
    b = len(u)
    opts = []
    for j in range(b):
        o = [None]
        for c in range(1, g + 1):
            if Fr(c, g) <= u[j]:
                o.append(c)
        opts.append(o)
    res = []
    for c in itertools.product(*opts):
        cost = sum((u[j] - Fr(c[j], g)) for j in range(b) if c[j] is not None)
        if cost <= target:
            res.append(c)
    # keep only maximal-strength ones: c dominated by c' if c' kills more (c'_j <= c_j whenever ... )
    def stronger(c1, c2):   # c1 kills at least everything c2 kills
        return all((c2[j] is None) or (c1[j] is not None and c1[j] <= c2[j]) for j in range(b))
    keep = []
    for c in res:
        if not any(d != c and stronger(d, c) for d in res):
            keep.append(c)
    return keep


def survives(a, c):
    return all(c[j] is None or a[j] < c[j] for j in range(len(a)))


def tau(P, g, u):
    """exact tau of the profile family P (in units of k)."""
    b = len(u)
    best = None
    opts = []
    for j in range(b):
        vals = sorted({a[j] for a in P if a[j] > 0})
        opts.append([None] + vals)
    for c in itertools.product(*opts):
        if all(not survives(a, c) for a in P):
            cost = sum((u[j] - Fr(c[j], g)) for j in range(b) if c[j] is not None)
            if best is None or cost < best:
                best = cost
    return best


def fano_bad_seven(P, g, u, time_limit=60):
    """MILP: is there a Fano bad seven with profiles from P ?  returns list of 7 profile indices or None."""
    b, m = len(u), len(P)
    nl = 7 * b
    ns = 7 * m
    n = nl + ns
    A = []; lo = []; hi = []
    for j in range(b):                       # mass
        row = np.zeros(n); row[7 * j:7 * j + 7] = 1
        A.append(row); lo.append(-np.inf); hi.append(float(u[j]))
    for i in range(7):                       # one profile per point
        row = np.zeros(n); row[nl + i * m: nl + (i + 1) * m] = 1
        A.append(row); lo.append(1); hi.append(1)
    for i in range(7):                       # rooms
        for j in range(b):
            row = np.zeros(n)
            for l, L in enumerate(LINES):
                if i not in L:
                    row[7 * j + l] = 1
            for p in range(m):
                row[nl + i * m + p] = -P[p][j] / g
            A.append(row); lo.append(0); hi.append(np.inf)
    integrality = np.concatenate([np.zeros(nl), np.ones(ns)])
    bounds = Bounds(np.zeros(n), np.concatenate([np.full(nl, max(float(x) for x in u)), np.ones(ns)]))
    res = milp(c=np.zeros(n), constraints=LinearConstraint(np.array(A), lo, hi), integrality=integrality,
               bounds=bounds, options={"time_limit": time_limit})
    if res.status == 0 and res.x is not None:
        s = res.x[nl:].reshape(7, m)
        return [int(np.argmax(s[i])) for i in range(7)]
    if res.status == 2:        # infeasible
        return None
    raise RuntimeError("MILP status %s: %s" % (res.status, res.message))


stats = {}


def search(g, target, u, verbose=True, max_iter=200000):
    G = profiles(g, u)
    C = threshold_vectors(g, u, target)
    mdl = cp_model.CpModel()
    y = [mdl.NewBoolVar("y%d" % i) for i in range(len(G))]
    for c in C:
        surv = [y[i] for i, a in enumerate(G) if survives(a, c)]
        if not surv:
            return "INFEASIBLE", 0, None      # some cheap transversal kills everything
        mdl.AddBoolOr(surv)
    mdl.Minimize(sum(y))                      # small families: fewer bad sevens
    solver = cp_model.CpSolver(); solver.parameters.num_workers = 8
    it = 0
    while it < max_iter:
        st = solver.Solve(mdl)
        if st == cp_model.INFEASIBLE:
            return "INFEASIBLE", it, None
        assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE), st
        idx = [i for i in range(len(G)) if solver.Value(y[i])]
        P = [G[i] for i in idx]
        from exact_verify import exact_bad_seven
        sev = fano_bad_seven(P, g, u)
        if sev is not None and not exact_bad_seven([P[p] for p in sev], g, u):
            stats["fano_unverified"] = stats.get("fano_unverified", 0) + 1
            sev = None
        if sev is None:
            from general_check import general_bad_seven
            sev, _ = general_bad_seven(P, g, u)
            stats["general"] = stats.get("general", 0) + 1
            if sev is not None and not exact_bad_seven([P[p] for p in sev], g, u):
                stats["general_unverified"] = stats.get("general_unverified", 0) + 1
                sev = None
            if sev is None:
                return "CANDIDATE", it, P
        stats["verified"] = stats.get("verified", 0) + 1
        used = sorted({idx[p] for p in sev})
        mdl.AddBoolOr([y[i].Not() for i in used])
        it += 1
        if verbose and it % 200 == 0:
            print("   iter", it, "|P|", len(P), "clause size", len(used), flush=True)
    return "UNFINISHED", it, None


if __name__ == "__main__":
    g = int(sys.argv[1]); target = Fr(sys.argv[2]); u = [Fr(x) for x in sys.argv[3:]]
    t0 = time.time()
    st, it, P = search(g, target, u)
    print("g", g, "target", target, "u", [str(x) for x in u], "U", str(sum(u)), "->", st, "iters", it,
          "time %.1fs" % (time.time() - t0))
    if P:
        print("  family:", P, "tau =", tau(P, g, u))
