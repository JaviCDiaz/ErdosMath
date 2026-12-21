"""Referee's own from-scratch encoding of M(n,c) (per-class orders), solved with a chosen solver."""
import sys, itertools, time
from pysat.solvers import Solver
n, cn, cd, name = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
cnt = itertools.count(1)
col = {i: next(cnt) for i in range(1, n + 1)}
bef = {(i, j): next(cnt) for i in range(1, n + 1) for j in range(i + 1, n + 1)}
B = lambda u, v: bef[u, v] if u < v else -bef[v, u]
S = Solver(name=name)
S.add_clause([col[1]])
for sign in (1, -1):
    for u in range(1, n + 1):
        for v in range(1, n + 1):
            if cd * v > cn * u:            # lag, guarded by "same class" (unlike the note's unguarded units)
                S.add_clause([-sign * col[u], -sign * col[v], B(u, v)])
    for x, y, z in itertools.combinations(range(1, n + 1), 3):
        mono = [-sign * col[x], -sign * col[y], -sign * col[z]]
        S.add_clause(mono + [-B(x, y), -B(y, z), -B(z, x)])
        S.add_clause(mono + [-B(y, x), -B(z, y), -B(x, z)])
        if x + z == 2 * y:
            S.add_clause(mono + [-B(x, y), -B(y, z)])
            S.add_clause(mono + [-B(z, y), -B(y, x)])
t = time.time(); r = S.solve()
print(f"referee encoding, {name}: n={n} c={cn}/{cd} -> {'SAT' if r else 'UNSAT'} ({time.time()-t:.1f}s)", flush=True)
