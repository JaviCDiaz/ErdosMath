"""Sanity check of the cited 'Theorem I' (Lopez): for M>=8 no monotone-3-AP-free linear order of [M,2M+6]
has 2(M+j)-a before M+j for j=0..3, a=0,1."""
import itertools, sys
from pysat.solvers import Solver
def run(M, top=None):
    lo, hi = M, (2 * M + 6 if top is None else top)
    cnt = itertools.count(1); bef = {}
    V = range(lo, hi + 1)
    for i in V:
        for j in V:
            if i < j: bef[i, j] = next(cnt)
    B = lambda u, v: bef[u, v] if u < v else -bef[v, u]
    S = Solver(name="cadical153")
    for x, y, z in itertools.combinations(V, 3):
        S.add_clause([-B(x, y), -B(y, z), -B(z, x)]); S.add_clause([-B(y, x), -B(z, y), -B(x, z)])
        if x + z == 2 * y:
            S.add_clause([-B(x, y), -B(y, z)]); S.add_clause([-B(z, y), -B(y, x)])
    for j in range(4):
        for a in (0, 1):
            u, v = 2 * (M + j) - a, M + j
            if u != v and lo <= u <= hi: S.add_clause([B(u, v)])
    r = S.solve(); S.delete(); return r
for M in range(1, int(sys.argv[1]) + 1):
    print(M, "SAT" if run(M) else "UNSAT", " | on [M,2M+5]:", "SAT" if run(M, 2 * M + 5) else "UNSAT", flush=True)
