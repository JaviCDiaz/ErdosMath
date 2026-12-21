"""Separate cuts for the two classes (free colouring, free per-class orders).
A cut X of class S: every element of S below or equal X precedes every element of S above X.
usage: python sat_cuts.py nmax  XA1,XA2,..  XB1,XB2,..      (use '-' for no cuts)
Reports the largest satisfiable n <= nmax (binary search; SAT is monotone in n)."""
import sys, itertools, bisect
from pysat.solvers import Solver
def build(n, cutsA, cutsB):
    vid = itertools.count(1)
    a = [None] + [next(vid) for _ in range(n)]
    o = {(i, j): next(vid) for i in range(1, n + 1) for j in range(i + 1, n + 1)}
    S = Solver(name="cadical153")
    if cutsA == cutsB: S.add_clause([a[1]])   # symmetry breaking is valid only when the two cut sets coincide
    stA = lambda v: bisect.bisect_left(cutsA, v); stB = lambda v: bisect.bisect_left(cutsB, v)
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            if stA(i) < stA(j): S.add_clause([-a[i], -a[j], o[(i, j)]])
            if stB(i) < stB(j): S.add_clause([a[i], a[j], o[(i, j)]])
    for x in range(1, n + 1):
        for d in range(1, (n - x) // 2 + 1):
            y, z = x + d, x + 2 * d
            for s in (1, -1):
                g = [-s * a[x], -s * a[y], -s * a[z]]
                S.add_clause(g + [o[(x, y)], o[(y, z)]]); S.add_clause(g + [-o[(x, y)], -o[(y, z)]])
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            for k in range(j + 1, n + 1):
                for s in (1, -1):
                    g = [-s * a[i], -s * a[j], -s * a[k]]
                    S.add_clause(g + [-o[(i, j)], -o[(j, k)], o[(i, k)]]); S.add_clause(g + [o[(i, j)], o[(j, k)], -o[(i, k)]])
    return S, a, o
if __name__ == "__main__":
    nmax = int(sys.argv[1])
    cA = [] if sys.argv[2] == "-" else [int(t) for t in sys.argv[2].split(",")]
    cB = [] if sys.argv[3] == "-" else [int(t) for t in sys.argv[3].split(",")]
    def sat(n):
        S, a, o = build(n, cA, cB); r = S.solve()
        if r:   # verify the model independently of the solver
            m = set(l for l in S.get_model() if l > 0)
            for cls, cuts in ((True, cA), (False, cB)):
                els = [v for v in range(1, n + 1) if (a[v] in m) == cls]
                before = lambda u, v: (o[(u, v)] in m) if u < v else (o[(v, u)] not in m)
                rank = {v: sum(before(u, v) for u in els if u != v) for v in els}
                assert sorted(rank.values()) == list(range(len(els))), "not a linear order"
                st = lambda v: bisect.bisect_left(cuts, v)
                for x in els:
                    for y in els:
                        if x < y:
                            if st(x) < st(y): assert rank[x] < rank[y], ("cut", x, y)
                            z = 2 * y - x
                            if z in rank: assert not (rank[x] < rank[y] < rank[z] or rank[x] > rank[y] > rank[z]), ("ap", x, y, z)
        S.delete(); return r
    if sat(nmax): print(f"A-cuts={cA} B-cuts={cB}: SAT at n={nmax}", flush=True); sys.exit()
    lo, hi = max(cA + cB + [3]), nmax
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if sat(mid): lo = mid
        else: hi = mid
    print(f"A-cuts={cA} B-cuts={cB}: largest SAT n={lo}, first UNSAT n={hi}", flush=True)
