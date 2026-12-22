"""Erdos #614.  g(m,c) = max edges of an F_m-free graph on c vertices with minimum degree >= 2 (a 'core').
ex(n,F_m) = n + max_{c<=n} (g(m,c) - c)   (non-core vertices carry exactly one edge each).
usage: python core_ex.py m c1 c2 ...  [--tl seconds]"""
import sys, itertools, time
from ortools.sat.python import cp_model

def solve(m, c, tl=600):
    mdl = cp_model.CpModel(); V = range(c); x = {}
    for u, v in itertools.combinations(V, 2):
        x[u, v] = x[v, u] = mdl.NewBoolVar("")
    deg = [sum(x[u, v] for u in V if u != v) for v in V]
    for v in V: mdl.Add(deg[v] >= 2)
    for v in range(c - 1): mdl.Add(deg[v] >= deg[v + 1])
    if c >= m:
        for S in itertools.combinations(V, m):
            ys = []
            for v in S:
                y = mdl.NewBoolVar(""); mdl.Add(sum(x[u, v] for u in S if u != v) <= 1).OnlyEnforceIf(y); ys.append(y)
            mdl.AddBoolOr(ys)
    mdl.Maximize(sum(x[u, v] for u, v in itertools.combinations(V, 2)))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 16
    st = s.Solve(mdl)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None, None, st == cp_model.INFEASIBLE
    E = [(u, v) for u, v in itertools.combinations(V, 2) if s.Value(x[u, v])]
    return int(s.ObjectiveValue()), E, st == cp_model.OPTIMAL

if __name__ == "__main__":
    m = int(sys.argv[1])
    for c in map(int, sys.argv[2:]):
        t = time.time(); val, E, opt = solve(m, c)
        print(f"m={m} c={c} g={val} {'OPT' if opt else '??'} t={time.time()-t:.1f}s E={E}", flush=True)
