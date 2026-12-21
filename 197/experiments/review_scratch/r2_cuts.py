"""Referee's own encoding of the 'separate cuts' model, WITHOUT symmetry breaking, with witness extraction and
an independent witness check.  Class T (col true) has cuts C1, class F has cuts C2.
A cut X of a class S: every element of S that is <= X precedes every element of S that is > X."""
import sys, itertools, time
from pysat.solvers import Solver
n = int(sys.argv[1])
C1 = [int(t) for t in sys.argv[2].split(",")] if sys.argv[2] != "-" else []
C2 = [int(t) for t in sys.argv[3].split(",")] if sys.argv[3] != "-" else []
force1 = sys.argv[4] if len(sys.argv) > 4 else None      # 'T' or 'F': force the class of 1
cnt = itertools.count(1)
col = {i: next(cnt) for i in range(1, n + 1)}
bef = {(i, j): next(cnt) for i in range(1, n + 1) for j in range(i + 1, n + 1)}
B = lambda u, v: bef[u, v] if u < v else -bef[v, u]
S = Solver(name="cadical153")
if force1: S.add_clause([col[1] if force1 == "T" else -col[1]])
for sign, C in ((1, C1), (-1, C2)):
    for X in C:
        for u in range(1, min(X, n) + 1):
            for v in range(X + 1, n + 1):
                S.add_clause([-sign * col[u], -sign * col[v], B(u, v)])
for sign in (1, -1):
    for x, y, z in itertools.combinations(range(1, n + 1), 3):
        mono = [-sign * col[x], -sign * col[y], -sign * col[z]]
        S.add_clause(mono + [-B(x, y), -B(y, z), -B(z, x)])
        S.add_clause(mono + [-B(y, x), -B(z, y), -B(x, z)])
        if x + z == 2 * y:
            S.add_clause(mono + [-B(x, y), -B(y, z)])
            S.add_clause(mono + [-B(z, y), -B(y, x)])
t = time.time(); r = S.solve()
print(f"n={n} T-cuts={C1} F-cuts={C2} force1={force1}: {'SAT' if r else 'UNSAT'} ({time.time()-t:.1f}s)", flush=True)
if r:
    m = set(l for l in S.get_model() if l > 0)
    cls = {True: [v for v in range(1, n + 1) if col[v] in m], False: [v for v in range(1, n + 1) if col[v] not in m]}
    for lab, C in ((True, C1), (False, C2)):
        els = cls[lab]
        rank = {v: sum(1 for u in els if u != v and ((B(u, v) in m) if B(u, v) > 0 else (-B(u, v) not in m))) for v in els}
        order = sorted(els, key=lambda v: rank[v])
        assert sorted(rank.values()) == list(range(len(els))), "not a linear order"
        pos = {v: i for i, v in enumerate(order)}
        # independent check
        for y in order:
            for x in order:
                if x < y and 2 * y - x in pos:
                    z = 2 * y - x
                    assert not (pos[x] < pos[y] < pos[z] or pos[z] < pos[y] < pos[x]), (x, y, z)
        for X in C:
            lowmax = max([pos[u] for u in order if u <= X], default=-1)
            highmin = min([pos[v] for v in order if v > X], default=10**9)
            assert lowmax < highmin, ("cut violated", X)
        print(f"  class with cuts {C}: {len(els)} elements, contains 1: {1 in pos}; witness verified (no monotone 3-AP, all cuts respected)")
