"""Erdos #614.  Faster certificate for Conjecture W, using the cut of NOTA_614 Lemma 3.3:
a delta>=2 F_m-free graph on c <= 2m-4 vertices with excess >= C(m-2,2) has >= m-1 vertices of degree >= 3
(with degrees sorted non-increasingly: deg[m-2] >= 3).  Expect INFEASIBLE.
usage: python window_check2.py m cmin cmax [timelimit]"""
import sys, itertools, time
from math import comb
from ortools.sat.python import cp_model

def check(m, c, tl):
    mdl = cp_model.CpModel(); V = range(c); x = {}
    for u, v in itertools.combinations(V, 2):
        x[u, v] = x[v, u] = mdl.NewBoolVar("")
    deg = [sum(x[u, v] for u in V if u != v) for v in V]
    for v in V: mdl.Add(deg[v] >= 2)
    for v in range(c - 1): mdl.Add(deg[v] >= deg[v + 1])
    mdl.Add(deg[m - 2] >= 3)
    for S in itertools.combinations(V, m):
        ys = []
        for v in S:
            y = mdl.NewBoolVar(""); mdl.Add(sum(x[u, v] for u in S if u != v) <= 1).OnlyEnforceIf(y); ys.append(y)
        mdl.AddBoolOr(ys)
    mdl.Add(sum(x[u, v] for u, v in itertools.combinations(V, 2)) >= c + comb(m - 2, 2))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 16
    return s.StatusName(s.Solve(mdl))

if __name__ == "__main__":
    m, lo, hi = map(int, sys.argv[1:4]); tl = float(sys.argv[4]) if len(sys.argv) > 4 else 7200
    for c in range(lo, hi + 1):
        t = time.time(); st = check(m, c, tl)
        print(f"m={m} c={c} excess>={comb(m-2,2)} (cut deg[m-2]>=3): {st}  t={time.time()-t:.1f}s", flush=True)
