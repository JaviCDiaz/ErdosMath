"""Referee test: which lag rows are *necessary* (i.e. in every core) for UNSAT of M(85,2)?  Own encoding."""
import sys, itertools
from pysat.solvers import Solver
n, cn, cd = 85, 2, 1
cnt = itertools.count(1)
col = {i: next(cnt) for i in range(1, n + 1)}
bef = {}
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i < j: bef[i, j] = next(cnt)
def B(u, v):  # literal for "u before v"
    return bef[u, v] if u < v else -bef[v, u]
S = Solver(name="glucose4")
S.add_clause([col[1]])
sel = {}
for u in range(1, n + 1):
    big = [v for v in range(1, n + 1) if cd * v > cn * u]
    if big:
        sel[u] = next(cnt)
        for v in big: S.add_clause([-sel[u], B(u, v)])
for sign in (1, -1):
    for x, y, z in itertools.combinations(range(1, n + 1), 3):
        mono = [-sign * col[x], -sign * col[y], -sign * col[z]]
        # linear order inside the class: forbid both 3-cycles
        S.add_clause(mono + [-B(x, y), -B(y, z), -B(z, x)])
        S.add_clause(mono + [-B(y, x), -B(z, y), -B(x, z)])
        if x + z == 2 * y:
            S.add_clause(mono + [-B(x, y), -B(y, z)])
            S.add_clause(mono + [-B(z, y), -B(y, x)])
rows = sorted(sel)
print("rows available:", rows[0], "..", rows[-1])
def test(R, label):
    r = S.solve(assumptions=[sel[u] for u in R])
    print(f"{label}: {'SAT' if r else 'UNSAT'}", flush=True)
    return r
test(rows, "all rows")
core = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,18,19,20,21,24,25,26,29,30,32,34,36,42]
test(core, "note's core")
for u in core:
    r = test([w for w in rows if w != u], f"all rows except {u}")
for k in (15, 21, 26, 30, 36, 41):
    test([u for u in rows if u <= k], f"rows 1..{k}")
