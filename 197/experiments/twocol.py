"""
Erdos #197 -- fix the permutation, search the 2-colouring.

Reformulation: #197 <=> there is a permutation of N (order type omega) whose
*monotone 3-AP hypergraph* (triples x<y<z in AP whose positions are monotone)
is 2-colourable.  For a permutation given by a sort key, 2-colourability of
the hypergraph restricted to [1,n] is a small SAT problem (n variables).

API:
  phi(n)                      bit-reversal fraction (as exact integer over 2^BITS)
  monotone_aps(pos)           -> arrays (x,y,z) of monotone APs, pos[v] = rank of v
  two_colour(n, pos)          -> colouring string or None
"""
import sys, time
import numpy as np
from pysat.solvers import Solver

BITS = 40


def phi_int(v, bits=BITS):
    """bit reversal of v within `bits` bits (order-isomorphic to phi(v)=sum b_i 2^{-i-1})"""
    r = 0
    for i in range(bits):
        if (v >> i) & 1:
            r |= 1 << (bits - 1 - i)
    return r


def positions(n, key):
    """pos[v] for v in 1..n given key(v) (any sortable); pos[0] unused"""
    order = sorted(range(1, n + 1), key=key)
    pos = np.zeros(n + 1, dtype=np.int64)
    for i, v in enumerate(order):
        pos[v] = i
    return pos, order


def monotone_aps(n, pos):
    xs, ys, zs = [], [], []
    for d in range(1, (n - 1) // 2 + 1):
        x = np.arange(1, n - 2 * d + 1)
        px, py, pz = pos[x], pos[x + d], pos[x + 2 * d]
        m = ((px < py) & (py < pz)) | ((px > py) & (py > pz))
        if m.any():
            xm = x[m]
            xs.append(xm); ys.append(xm + d); zs.append(xm + 2 * d)
    if not xs:
        return np.array([], dtype=np.int64), np.array([], dtype=np.int64), np.array([], dtype=np.int64)
    return np.concatenate(xs), np.concatenate(ys), np.concatenate(zs)


def two_colour(n, pos, fixed=None, solver_name="cadical153", return_solver=False):
    X, Y, Z = monotone_aps(n, pos)
    S = Solver(name=solver_name)
    S.add_clause([1])
    if fixed:
        for v, c in fixed.items():
            S.add_clause([v if c == "A" else -v])
    for x, y, z in zip(X.tolist(), Y.tolist(), Z.tolist()):
        S.add_clause([x, y, z])
        S.add_clause([-x, -y, -z])
    r = S.solve()
    if not r:
        return (None, len(X))
    pos_lits = set(l for l in S.get_model() if l > 0)
    col = "".join("A" if v in pos_lits else "B" for v in range(1, n + 1))
    return (col, len(X))


def verify(n, col, order):
    """independent check: no monochromatic monotone 3-AP in the sequence `order` restricted to each class"""
    pos = {v: i for i, v in enumerate(order)}
    for x in range(1, n + 1):
        for d in range(1, (n - x) // 2 + 1):
            y, z = x + d, x + 2 * d
            if col[x - 1] == col[y - 1] == col[z - 1]:
                if pos[x] < pos[y] < pos[z] or pos[x] > pos[y] > pos[z]:
                    return (x, y, z)
    return None


def runs(colstr):
    out, i = [], 0
    while i < len(colstr):
        j = i
        while j < len(colstr) and colstr[j] == colstr[i]:
            j += 1
        out.append((colstr[i], i + 1, j))
        i = j
    return out


def first_unsat(key_factory, nmax, lo=3):
    """largest n<=nmax for which the hypergraph on [1,n] is 2-colourable (binary search; monotone in n
    only if the key restricted to [1,n] does not depend on n)"""
    def ok(n):
        pos, _ = positions(n, key_factory(n))
        return two_colour(n, pos)[0] is not None
    if ok(nmax):
        return nmax, None
    hi = nmax
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ok(mid):
            lo = mid
        else:
            hi = mid
    return lo, hi


if __name__ == "__main__":
    # demo: stage + phi with geometric cuts
    import bisect
    n = int(sys.argv[1]); cuts = [int(t) for t in sys.argv[2].split(",")]
    key = lambda v: (bisect.bisect_left(cuts, v), phi_int(v))
    t = time.time()
    pos, order = positions(n, key)
    col, ne = two_colour(n, pos)
    print(f"n={n} cuts={cuts} edges={ne} 2-colourable={col is not None} time={time.time()-t:.1f}s")
    if col:
        assert verify(min(n, 400), col[:400], [v for v in order if v <= 400]) is None
        print(col[:400])
