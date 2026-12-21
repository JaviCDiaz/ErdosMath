"""
Erdos #197 -- finite "bounded-lookahead" model.

Model M(n, c):  colour [1,n] with two colours and give each colour class a
linear order such that
  (AP)    for every 3-AP x<y<z inside one class, y is not between x and z;
  (LOOK)  u precedes v whenever v > c*u  (same class).
If M(n,c) is satisfiable for every n (fixed c), compactness gives a partition
of N into two sets with omega-type AP-free orders.  Restricting a genuine
solution with "lookahead ratio" c to [1,n] gives a model of M(n,c).

usage: python sat_ratio.py n c_num c_den [fixed-colouring-string]
"""
import sys, time, itertools
from pysat.solvers import Solver


def build(n, cn, cd, colouring=None, solver_name="cadical153"):
    # variables: a[i] colour of i (True = class A); o[i][j] (i<j): i precedes j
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
            if i <= n:
                S.add_clause([a[i] if ch == "A" else -a[i]])
    # LOOK
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            if cd * j > cn * i:
                S.add_clause([o[(i, j)]])
    # AP: same class => o_xy != o_yz
    for x in range(1, n + 1):
        for d in range(1, (n - x) // 2 + 1):
            y, z = x + d, x + 2 * d
            for s in (1, -1):
                g = [-s * a[x], -s * a[y], -s * a[z]]
                S.add_clause(g + [o[(x, y)], o[(y, z)]])
                S.add_clause(g + [-o[(x, y)], -o[(y, z)]])
    # transitivity (no 3-cycles) inside a class
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            for k in range(j + 1, n + 1):
                for s in (1, -1):
                    g = [-s * a[i], -s * a[j], -s * a[k]]
                    # cycle i<j<k<i : o_ij, o_jk, not o_ik
                    S.add_clause(g + [-o[(i, j)], -o[(j, k)], o[(i, k)]])
                    S.add_clause(g + [o[(i, j)], o[(j, k)], -o[(i, k)]])
    return S, a, o


def decode(n, model, a, o):
    m = set(l for l in model if l > 0)
    col = ["A" if a[i] in m else "B" for i in range(1, n + 1)]
    orders = {}
    for c in "AB":
        els = [i for i in range(1, n + 1) if col[i - 1] == c]
        # count predecessors
        key = {}
        for v in els:
            key[v] = sum(
                1 for u in els if u != v and ((o[(u, v)] in m) if u < v else (o[(v, u)] not in m))
            )
        orders[c] = sorted(els, key=lambda v: key[v])
    return "".join(col), orders


def check(n, col, orders, cn, cd):
    for c in "AB":
        seq = orders[c]
        pos = {v: i for i, v in enumerate(seq)}
        for x in seq:
            for y in seq:
                if y > x:
                    z = 2 * y - x
                    if z in pos:
                        assert not (pos[x] < pos[y] < pos[z] or pos[x] > pos[y] > pos[z]), (x, y, z)
                    if cd * y > cn * x:
                        assert pos[x] < pos[y], (x, y)
    return True


if __name__ == "__main__":
    n = int(sys.argv[1]); cn = int(sys.argv[2]); cd = int(sys.argv[3])
    colouring = sys.argv[4] if len(sys.argv) > 4 else None
    t = time.time()
    S, a, o = build(n, cn, cd, colouring)
    r = S.solve()
    print(f"n={n} c={cn}/{cd} sat={r} time={time.time()-t:.1f}s")
    if r:
        col, orders = decode(n, S.get_model(), a, o)
        check(n, col, orders, cn, cd)
        print(col)
        print("A:", orders["A"])
        print("B:", orders["B"])
