"""
Erdos #197 -- weak "early set" model W(K, F, n), per-class order encoding.

W(K,F,n): colour [1,n] in two classes, give each class a linear order with
  (AP)    no monochromatic 3-AP x<y<z has y between x and z;
  (EARLY) u precedes v whenever u <= K and v > F (same class).
Any genuine omega-type solution yields, for every K, some F=F(K) such that
W(K,F,n) is satisfiable for all n.  Hence
   (exists K)(for all F)(exists n) W(K,F,n) UNSAT   ==>  answer to #197 is NO.

usage: python sat_w.py K F n [--col STRING]
"""
import sys, time, itertools
from pysat.solvers import Solver
from sat_ratio import decode

def build(n, look, colouring=None, solver_name="cadical153"):
    vid = itertools.count(1)
    a = [None] + [next(vid) for _ in range(n)]
    o = {}
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            o[(i, j)] = next(vid)
    S = Solver(name=solver_name)
    S.add_clause([a[1]])
    if colouring:
        for i, ch in enumerate(colouring, start=1):
            if i <= n and ch in "AB":
                S.add_clause([a[i] if ch == "A" else -a[i]])
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            if look(i, j):
                S.add_clause([o[(i, j)]])
    for x in range(1, n + 1):
        for d in range(1, (n - x) // 2 + 1):
            y, z = x + d, x + 2 * d
            for s in (1, -1):
                g = [-s * a[x], -s * a[y], -s * a[z]]
                S.add_clause(g + [o[(x, y)], o[(y, z)]])
                S.add_clause(g + [-o[(x, y)], -o[(y, z)]])
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            for k in range(j + 1, n + 1):
                for s in (1, -1):
                    g = [-s * a[i], -s * a[j], -s * a[k]]
                    S.add_clause(g + [-o[(i, j)], -o[(j, k)], o[(i, k)]])
                    S.add_clause(g + [o[(i, j)], o[(j, k)], -o[(i, k)]])
    return S, a, o

def check(n, col, orders, look):
    for c in "AB":
        seq = orders[c]
        pos = {v: i for i, v in enumerate(seq)}
        for x in seq:
            for y in seq:
                if y > x:
                    z = 2 * y - x
                    if z in pos:
                        assert not (pos[x] < pos[y] < pos[z] or pos[x] > pos[y] > pos[z]), (x, y, z)
                    if look(x, y):
                        assert pos[x] < pos[y], (x, y)
    return True

if __name__ == "__main__":
    K, F, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    colouring = sys.argv[sys.argv.index("--col") + 1] if "--col" in sys.argv else None
    look = lambda i, j: i <= K and j > F
    t = time.time()
    S, a, o = build(n, look, colouring)
    r = S.solve()
    print(f"W(K={K},F={F},n={n}) sat={r} time={time.time()-t:.1f}s", flush=True)
    if r:
        col, orders = decode(n, S.get_model(), a, o)
        check(n, col, orders, look)
        print(col)
        print("A:", orders["A"])
        print("B:", orders["B"])
