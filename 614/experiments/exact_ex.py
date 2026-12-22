"""Erdos #614.  Exact ex(n, F_m) with CP-SAT, where F_m = graphs on exactly m vertices with min degree >= 2.

f(n,k) = C(n,2) - ex(n, F_{k+2})   (complement: H = complement of G; a (k+2)-set induces max degree >= k
in G  iff  some vertex has H-degree <= 1 inside the set).

Encoding: x_uv edge variables.  For every m-set S and v in S, y_{S,v} => deg_S(v) <= 1; at least one y per S.
Symmetry breaking: degrees non-increasing in the vertex label.
usage: python exact_ex.py m n1 n2 ...      (prints ex and an extremal graph)
"""
import sys, itertools
from ortools.sat.python import cp_model


def solve(m, n, time_limit=600, workers=16, verbose=False):
    if n < m:
        return n * (n - 1) // 2, None, True
    mdl = cp_model.CpModel()
    V = range(n)
    x = {}
    for u, v in itertools.combinations(V, 2):
        x[u, v] = x[v, u] = mdl.NewBoolVar(f"x{u}_{v}")
    E = [x[u, v] for u, v in itertools.combinations(V, 2)]
    for S in itertools.combinations(V, m):
        ys = []
        for v in S:
            y = mdl.NewBoolVar("")
            mdl.Add(sum(x[u, v] for u in S if u != v) <= 1).OnlyEnforceIf(y)
            ys.append(y)
        mdl.AddBoolOr(ys)
    deg = [sum(x[u, v] for u in V if u != v) for v in V]
    for v in range(n - 1):
        mdl.Add(deg[v] >= deg[v + 1])
    mdl.Maximize(sum(E))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = time_limit
    s.parameters.num_workers = workers
    st = s.Solve(mdl)
    opt = st == cp_model.OPTIMAL
    edges = [(u, v) for u, v in itertools.combinations(V, 2) if s.Value(x[u, v])]
    return int(s.ObjectiveValue()), edges, opt


if __name__ == "__main__":
    m = int(sys.argv[1])
    for n in map(int, sys.argv[2:]):
        val, edges, opt = solve(m, n)
        print(f"m={m} n={n} ex={val} {'OPT' if opt else 'NOT PROVEN'} edges={edges}", flush=True)
