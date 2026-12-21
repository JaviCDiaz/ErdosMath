"""
Erdos #197 -- bounded-lookahead model M(n,c) with lazy transitivity (CEGAR).

Same model as sat_ratio.py, but transitivity clauses are added only for
3-cycles that actually appear in candidate models.  Optional restrictions:
  --col STRING   fix the colouring (A/B string, may be shorter than n; '?' free)
usage: python sat_lazy.py n c_num c_den [--col STRING] [--quiet]
"""
import sys, time, itertools
import numpy as np
from pysat.solvers import Solver


class Model:
    def __init__(self, n, cn, cd, colouring=None, solver_name="cadical153"):
        self.n, self.cn, self.cd = n, cn, cd
        vid = itertools.count(1)
        self.a = [None] + [next(vid) for _ in range(n)]
        self.o = np.zeros((n + 1, n + 1), dtype=np.int64)
        for i in range(1, n + 1):
            for j in range(i + 1, n + 1):
                v = next(vid)
                self.o[i, j] = v
                self.o[j, i] = -v
        self.nv = next(vid) - 1
        S = self.S = Solver(name=solver_name)
        a, o = self.a, self.o
        S.add_clause([a[1]])
        if colouring:
            for i, ch in enumerate(colouring, start=1):
                if i <= n and ch in "AB":
                    S.add_clause([a[i] if ch == "A" else -a[i]])
        for i in range(1, n + 1):
            for j in range(i + 1, n + 1):
                if cd * j > cn * i:
                    S.add_clause([int(o[i, j])])
        for x in range(1, n + 1):
            for d in range(1, (n - x) // 2 + 1):
                y, z = x + d, x + 2 * d
                for s in (1, -1):
                    g = [-s * a[x], -s * a[y], -s * a[z]]
                    S.add_clause(g + [int(o[x, y]), int(o[y, z])])
                    S.add_clause(g + [-int(o[x, y]), -int(o[y, z])])
        self.ntrans = 0

    def lit(self, i, j):
        """literal for 'i precedes j'"""
        return int(self.o[i, j])

    def solve(self, max_iter=100000, verbose=False, batch=30000):
        n, a = self.n, self.a
        it = 0
        while True:
            it += 1
            if not self.S.solve():
                return None
            m = self.S.get_model()
            val = np.zeros(self.nv + 1, dtype=bool)
            for l in m:
                if l > 0 and l <= self.nv:
                    val[l] = True
            col = np.array([False] + [val[a[i]] for i in range(1, n + 1)])
            added = 0
            for cls in (True, False):
                els = np.array([i for i in range(1, n + 1) if col[i] == cls])
                if len(els) < 3:
                    continue
                sub = self.o[np.ix_(els, els)]
                T = np.where(sub > 0, val[np.abs(sub)], ~val[np.abs(sub)])
                np.fill_diagonal(T, False)
                Ti = T.astype(np.int32)
                P = (Ti @ Ti) > 0  # P[i,k]: exists j, i->j->k
                bad = P & T.T      # k->i closes a 3-cycle
                I, K = np.nonzero(bad)
                if len(I) == 0:
                    continue
                if len(I) > batch:
                    sel = np.random.choice(len(I), batch, replace=False)
                    I, K = I[sel], K[sel]
                s = 1 if cls else -1
                for i, k in zip(I, K):
                    js = np.nonzero(T[i] & T[:, k])[0]
                    j = js[np.random.randint(len(js))]
                    u, v, w = int(els[i]), int(els[j]), int(els[k])
                    g = [-s * a[u], -s * a[v], -s * a[w]]
                    self.S.add_clause(g + [-self.lit(u, v), -self.lit(v, w), -self.lit(w, u)])
                    added += 1
            self.ntrans += added
            if verbose:
                print(f"   iter {it}: added {added} (total {self.ntrans})", flush=True)
            if added == 0:
                return self.decode(col, val)
            if it >= max_iter:
                raise RuntimeError("max_iter")

    def decode(self, col, val):
        n = self.n
        colstr = "".join("A" if col[i] else "B" for i in range(1, n + 1))
        orders = {}
        for c, cls in (("A", True), ("B", False)):
            els = [i for i in range(1, n + 1) if col[i] == cls]
            key = {}
            for v in els:
                cnt = 0
                for u in els:
                    if u != v:
                        l = self.lit(u, v)
                        if (l > 0 and val[l]) or (l < 0 and not val[-l]):
                            cnt += 1
                key[v] = cnt
            orders[c] = sorted(els, key=lambda v: key[v])
        return colstr, orders


def check(orders, cn, cd):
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


def runs(colstr):
    out = []
    i = 0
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
    colouring = None
    if "--col" in args:
        colouring = args[args.index("--col") + 1]
    quiet = "--quiet" in args
    t = time.time()
    M = Model(n, cn, cd, colouring)
    r = M.solve(verbose=not quiet)
    print(f"n={n} c={cn}/{cd} sat={r is not None} time={time.time()-t:.1f}s trans={M.ntrans}")
    if r:
        col, orders = r
        check(orders, cn, cd)
        print(col)
        print("runs:", " ".join(f"{c}[{s},{e}]" for c, s, e in runs(col)))
        print("A:", orders["A"])
        print("B:", orders["B"])
