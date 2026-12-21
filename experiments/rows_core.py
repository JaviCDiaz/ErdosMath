"""Which lookahead rows are needed?  Model: free colouring, per-class orders on [1,n];
row(u): 'u precedes every v > c*u (same class)'.  Deletion-minimise the set of rows keeping UNSAT."""
import sys, itertools
from pysat.solvers import Solver
n, cn, cd = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
vid = itertools.count(1)
a = [None] + [next(vid) for _ in range(n)]
o = {(i, j): next(vid) for i in range(1, n + 1) for j in range(i + 1, n + 1)}
S = Solver(name="cadical153"); S.add_clause([a[1]])
sel = {}
for i in range(1, n + 1):
    vs = [j for j in range(i + 1, n + 1) if cd * j > cn * i]
    if vs:
        s = next(vid); sel[i] = s
        for j in vs: S.add_clause([-s, o[(i, j)]])
for x in range(1, n + 1):
    for d in range(1, (n - x) // 2 + 1):
        y, z = x + d, x + 2 * d
        for sg in (1, -1):
            g = [-sg * a[x], -sg * a[y], -sg * a[z]]
            S.add_clause(g + [o[(x, y)], o[(y, z)]]); S.add_clause(g + [-o[(x, y)], -o[(y, z)]])
for i in range(1, n + 1):
    for j in range(i + 1, n + 1):
        for k in range(j + 1, n + 1):
            for sg in (1, -1):
                g = [-sg * a[i], -sg * a[j], -sg * a[k]]
                S.add_clause(g + [-o[(i, j)], -o[(j, k)], o[(i, k)]]); S.add_clause(g + [o[(i, j)], o[(j, k)], -o[(i, k)]])
rows = sorted(sel)
assert not S.solve(assumptions=[sel[u] for u in rows])
core = set(S.get_core()); rows = [u for u in rows if sel[u] in core]
# try removing from the top (largest u) first, then the bottom
for u in sorted(rows, reverse=True):
    trial = [w for w in rows if w != u]
    if not S.solve(assumptions=[sel[w] for w in trial]):
        core = set(S.get_core()); rows = [w for w in trial if sel[w] in core]
print(f"n={n} c={cn}/{cd}: minimal row set ({len(rows)}):", rows)
