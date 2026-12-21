"""
Erdos #197 -- fixed colouring: search for an order of ONE colour class.

Given a finite set S (one colour class inside [1,n]) and a list of forced
precedences, decide whether S has a linear order such that
  (AP)   no 3-AP x<y<z in S has y between x and z;
  (LOOK) u precedes v for every forced pair (u,v).
The two classes of a colouring are independent problems.

Library use:  solve_class(S, look) -> order list or None
CLI:  python sat_fixed.py n  w0,w1,w2,...      (perturbed dyadic layers)
      layers L_k=[xi_k, xi_{k+1}), xi_0=1, xi_{k+1}=2*xi_k-w_k, colour(L_k)=k mod 2,
      forced: x precedes y whenever x<=w_j, x<xi_j<=y (same class), any j.
"""
import sys, time, itertools
from pysat.solvers import Solver


def solve_class(S, look, solver_name="cadical153", want_core=False):
    S = sorted(S)
    idx = {v: i for i, v in enumerate(S)}
    m = len(S)
    vid = itertools.count(1)
    o = {}
    for i in range(m):
        for j in range(i + 1, m):
            o[(i, j)] = next(vid)
    sol = Solver(name=solver_name)
    for i in range(m):
        for j in range(i + 1, m):
            if look(S[i], S[j]):
                sol.add_clause([o[(i, j)]])
            elif look(S[j], S[i]):
                sol.add_clause([-o[(i, j)]])
    Sset = set(S)
    for i in range(m):
        x = S[i]
        for j in range(i + 1, m):
            y = S[j]
            z = 2 * y - x
            if z in Sset:
                k = idx[z]
                sol.add_clause([o[(i, j)], o[(j, k)]])
                sol.add_clause([-o[(i, j)], -o[(j, k)]])
    for i in range(m):
        for j in range(i + 1, m):
            for k in range(j + 1, m):
                sol.add_clause([-o[(i, j)], -o[(j, k)], o[(i, k)]])
                sol.add_clause([o[(i, j)], o[(j, k)], -o[(i, k)]])
    if not sol.solve():
        return None
    mod = set(l for l in sol.get_model() if l > 0)
    key = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if o[(i, j)] in mod:
                key[j] += 1
            else:
                key[i] += 1
    order = [S[i] for i in sorted(range(m), key=lambda i: key[i])]
    return order


def check_class(order, look):
    pos = {v: i for i, v in enumerate(order)}
    for x in order:
        for y in order:
            if x < y:
                z = 2 * y - x
                if z in pos:
                    assert not (pos[x] < pos[y] < pos[z] or pos[x] > pos[y] > pos[z]), (x, y, z)
            if x != y and look(x, y):
                assert pos[x] < pos[y], (x, y)
    return True


def layers(n, w):
    xi = [1]
    k = 0
    while xi[-1] <= n:
        wk = w[k] if k < len(w) else w[-1]
        nxt = 2 * xi[-1] - wk
        if nxt <= xi[-1]:
            nxt = xi[-1] + 1
        xi.append(nxt)
        k += 1
    return xi


if __name__ == "__main__":
    n = int(sys.argv[1])
    w = [int(t) for t in sys.argv[2].split(",")]
    xi = layers(n, w)
    print("xi:", xi)
    col = {}
    for k in range(len(xi) - 1):
        for v in range(xi[k], min(xi[k + 1], n + 1)):
            col[v] = k % 2
    wk = lambda j: w[j] if j < len(w) else w[-1]

    def look(x, y):
        if x >= y:
            return False
        for j in range(len(xi) - 1):
            if x <= wk(j) and x < xi[j] <= y:
                return True
        return False

    for c in (0, 1):
        S = [v for v in range(1, n + 1) if col[v] == c]
        t = time.time()
        order = solve_class(S, look)
        print(f"class {c}: size={len(S)} sat={order is not None} time={time.time()-t:.1f}s", flush=True)
        if order:
            check_class(order, look)
            print("  order:", order)
