"""
Erdos #197 -- bounded-lookahead model, global-order encoding.

Reformulation: N splits into two sets with omega-type 3-AP-free orders  iff
there is a permutation of N (type omega) and a 2-colouring of N such that no
monochromatic 3-AP is monotone in the permutation (interleave the two orders).

Model G(n, c): a linear order < on [1,n] and a 2-colouring such that
  (AP)   for every monochromatic 3-AP x<y<z, y is not between x and z in <;
  (LOOK) u < v (in the order) whenever v > c*u.
(WLOG for lookahead-c solutions: the union of the two class orders and the
lookahead relation is acyclic, so a common linear extension exists.)

usage: python sat_global.py n c_num c_den [--col STRING] [--seed S]
"""
import sys, time, itertools
from pysat.solvers import Solver


class G:
    def __init__(self, n, cn, cd, colouring=None, solver_name="cadical153"):
        self.n = n
        vid = itertools.count(1)
        a = self.a = [None] + [next(vid) for _ in range(n)]
        o = self.o = {}
        TRUE = self.TRUE = next(vid)
        S = self.S = Solver(name=solver_name)
        S.add_clause([TRUE])
        S.add_clause([a[1]])
        fixed = lambda i, j: cd * j > cn * i
        for i in range(1, n + 1):
            for j in range(i + 1, n + 1):
                o[(i, j)] = TRUE if fixed(i, j) else next(vid)
        if colouring:
            for i, ch in enumerate(colouring, start=1):
                if i <= n and ch in "AB":
                    S.add_clause([a[i] if ch == "A" else -a[i]])
        nc = 0
        for x in range(1, n + 1):
            for d in range(1, (n - x) // 2 + 1):
                y, z = x + d, x + 2 * d
                oxy, oyz = o[(x, y)], o[(y, z)]
                for s in (1, -1):
                    g = [-s * a[x], -s * a[y], -s * a[z]]
                    if oxy == TRUE and oyz == TRUE:
                        S.add_clause(g)
                    elif oxy == TRUE:
                        S.add_clause(g + [-oyz])
                    elif oyz == TRUE:
                        S.add_clause(g + [-oxy])
                    else:
                        S.add_clause(g + [oxy, oyz])
                        S.add_clause(g + [-oxy, -oyz])
                    nc += 2
        for i in range(1, n + 1):
            for j in range(i + 1, n + 1):
                oij = o[(i, j)]
                if oij == TRUE:
                    break  # then o_ik is TRUE for all larger k as well, and o_ij TRUE kills both clauses
                for k in range(j + 1, n + 1):
                    ojk = o[(j, k)]
                    if ojk == TRUE:
                        break
                    oik = o[(i, k)]
                    if oik == TRUE:
                        S.add_clause([oij, ojk])
                    else:
                        S.add_clause([-oij, -ojk, oik])
                        S.add_clause([oij, ojk, -oik])
                    nc += 2
        self.nclauses = nc

    def solve(self):
        if not self.S.solve():
            return None
        m = set(l for l in self.S.get_model() if l > 0)
        n, a, o = self.n, self.a, self.o
        col = "".join("A" if a[i] in m else "B" for i in range(1, n + 1))
        before = lambda u, v: (o[(u, v)] in m) if u < v else (o[(v, u)] not in m)
        key = {v: sum(1 for u in range(1, n + 1) if u != v and before(u, v)) for v in range(1, n + 1)}
        order = sorted(range(1, n + 1), key=lambda v: key[v])
        assert sorted(key.values()) == list(range(n)), "not a linear order"
        return col, order


def check(col, order, cn, cd):
    n = len(order)
    pos = {v: i for i, v in enumerate(order)}
    for x in range(1, n + 1):
        for y in range(x + 1, n + 1):
            if cd * y > cn * x:
                assert pos[x] < pos[y], ("look", x, y)
            z = 2 * y - x
            if z <= n and col[x - 1] == col[y - 1] == col[z - 1]:
                assert not (pos[x] < pos[y] < pos[z] or pos[x] > pos[y] > pos[z]), ("ap", x, y, z)
    return True


def runs(colstr):
    out, i = [], 0
    while i < len(colstr):
        j = i
        while j < len(colstr) and colstr[j] == colstr[i]:
            j += 1
        out.append((colstr[i], i + 1, j))
        i = j
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    n, cn, cd = int(args[0]), int(args[1]), int(args[2])
    colouring = args[args.index("--col") + 1] if "--col" in args else None
    t = time.time()
    M = G(n, cn, cd, colouring)
    tb = time.time() - t
    r = M.solve()
    print(f"n={n} c={cn}/{cd} sat={r is not None} build={tb:.1f}s total={time.time()-t:.1f}s clauses={M.nclauses}", flush=True)
    if r:
        col, order = r
        check(col, order, cn, cd)
        print(col)
        print("runs:", " ".join(f"{c}[{s},{e}]" for c, s, e in runs(col)))
        print("order:", order)
