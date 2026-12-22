"""Erdos #614.  Certificate for the window conjecture: no F_m-free graph with min degree >= 2 on c vertices,
m+1 <= c <= 2m-4, has excess e-c >= C(m-2,2)  (=> ex(n,F_m) = C(m-1,2)+n-m+1 for m-1 <= n <= 2m-4).
Checks infeasibility with CP-SAT.  usage: python window_check.py m [cmin cmax]"""
import sys, itertools, time
from math import comb
from ortools.sat.python import cp_model

def feasible(m, c, emin, tl=3600):
    mdl = cp_model.CpModel(); V = range(c); x = {}
    for u, v in itertools.combinations(V, 2):
        x[u, v] = x[v, u] = mdl.NewBoolVar("")
    deg = [sum(x[u, v] for u in V if u != v) for v in V]
    for v in V: mdl.Add(deg[v] >= 2)
    for v in range(c - 1): mdl.Add(deg[v] >= deg[v + 1])
    for S in itertools.combinations(V, m):
        ys = []
        for v in S:
            y = mdl.NewBoolVar(""); mdl.Add(sum(x[u, v] for u in S if u != v) <= 1).OnlyEnforceIf(y); ys.append(y)
        mdl.AddBoolOr(ys)
    mdl.Add(sum(x[u, v] for u, v in itertools.combinations(V, 2)) >= emin)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 16
    st = s.Solve(mdl)
    return s.StatusName(st)

if __name__ == "__main__":
    m = int(sys.argv[1]); lo = int(sys.argv[2]) if len(sys.argv) > 2 else m + 1; hi = int(sys.argv[3]) if len(sys.argv) > 3 else 2 * m - 4
    for c in range(lo, hi + 1):
        t = time.time(); st = feasible(m, c, c + comb(m - 2, 2))
        print(f"m={m} c={c} excess>={comb(m-2,2)}: {st}  t={time.time()-t:.1f}s", flush=True)
