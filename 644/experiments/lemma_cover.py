"""Erdos 644, b blocks: do three lemmas suffice on a grid?

Lemmas (model, any number of blocks; all valid when cost(P) > 3/4):
 (U)  a profile alpha <= 4u/7 in every block                    -> bad seven (uniform Fano)
 (T)  a profile alpha <= 2u/3 in every block                    -> bad seven (three copies on a line + survivors)
 (FL) profiles L,R with  l_h <= 2u_h/3  and  3 l_h/4 + r_h <= u_h  for all h   -> bad seven (3 L on a line, 4 R)
 (D)  profiles L,R with  l_h + 2 r_h/3 <= u_h  and  l_h/2 + 4 r_h/3 <= u_h  for all h  -> bad seven (pattern D*)
 (K3) three profiles (repeats allowed) with sum <= u in every block -> three pairwise disjoint members
Master: choose P on the grid with cost(P) > target avoiding every profile of type (U)/(T) and every pair of type
(FL)/(D) (in either order, L = R allowed).  INFEASIBLE means: on this grid the lemmas alone prove the bound.
usage: python lemma_cover.py g b lo hi [target]
"""
import sys, itertools, time
from fractions import Fraction as Fr
from ortools.sat.python import cp_model
from profile_search import profiles, threshold_vectors, survives, tau


def run(g, u, target, use_D=True, use_FL=True, use_K3=True):
    b = len(u); G = profiles(g, u); C = threshold_vectors(g, u, target)
    ug = [x * g for x in u]                       # block sizes in grid units (fractions)
    unit = lambda a: all(3 * a[h] <= 2 * ug[h] for h in range(b))            # (T) (contains (U))
    def FL(L, R): return all(3 * L[h] <= 2 * ug[h] and Fr(3 * L[h], 4) + R[h] <= ug[h] for h in range(b))
    def D(L, R): return all(L[h] + Fr(2 * R[h], 3) <= ug[h] and Fr(L[h], 2) + Fr(4 * R[h], 3) <= ug[h] for h in range(b))
    alive = [i for i, a in enumerate(G) if not unit(a)]
    m = cp_model.CpModel(); y = {i: m.NewBoolVar("y%d" % i) for i in alive}
    for c in C:
        surv = [y[i] for i in alive if survives(G[i], c)]
        if not surv: return "INFEASIBLE", None
        m.AddBoolOr(surv)
    for i in alive:
        for j in alive:
            if (use_FL and FL(G[i], G[j])) or (use_D and D(G[i], G[j])):
                if i == j: m.Add(y[i] == 0)
                else: m.AddBoolOr([y[i].Not(), y[j].Not()])
    if use_K3:                                    # (K3) three profiles (repeats allowed) with sum <= u: disjoint members
        al = alive
        for x in range(len(al)):
            for yy in range(x, len(al)):
                for z in range(yy, len(al)):
                    i, j, l = al[x], al[yy], al[z]
                    if all(G[i][h] + G[j][h] + G[l][h] <= ug[h] for h in range(b)):
                        m.AddBoolOr([y[t].Not() for t in {i, j, l}])
    m.Minimize(sum(y.values()))
    s = cp_model.CpSolver(); s.parameters.num_workers = 8; s.parameters.max_time_in_seconds = 120
    st = s.Solve(m)
    if st == cp_model.INFEASIBLE: return "INFEASIBLE", None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return "ESCAPES", [G[i] for i in alive if s.Value(y[i])]
    return "UNKNOWN", None


if __name__ == "__main__":
    g, b, lo, hi = map(int, sys.argv[1:5]); target = Fr(sys.argv[5]) if len(sys.argv) > 5 else Fr(3, 4)
    res = {}; t0 = time.time(); shown = 0
    for us in itertools.combinations_with_replacement(range(lo, hi + 1), b):
        u = [Fr(x, g) for x in us]
        if sum(u) <= Fr(7, 4): continue
        st, P = run(g, u, target)
        res[st] = res.get(st, 0) + 1
        if st != "INFEASIBLE" and shown < 6:
            shown += 1; print("  ", us, st, P, "tau", tau(P, g, u) if P else None, flush=True)
    print("g", g, "b", b, "u in [%d,%d]/%d" % (lo, hi, g), "target", target, res, "time %.0fs" % (time.time() - t0))
