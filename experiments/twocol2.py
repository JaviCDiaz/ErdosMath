"""
Erdos #197 -- two fixed keys (one per class), search the 2-colouring.

Class A is listed in the order of key kA, class B in the order of key kB.  A colouring of [1,n] is
admissible iff no 3-AP monotone for kA is entirely A and no 3-AP monotone for kB is entirely B.
(Only negative results transfer to the problem, exactly as for twocol.py; positive results on [1,n]
are candidates.)  With kA == kB this is twocol.py.

API: two_colour2(n, posA, posB, force1=True) -> (colouring or None, #edgesA, #edgesB)
     first_unsat2(keyA, keyB, nmax)
"""
import numpy as np
from pysat.solvers import Solver
from twocol import positions, monotone_aps, phi_int, BITS, runs


def two_colour2(n, posA, posB, fixed=None, solver_name="cadical153"):
    XA, YA, ZA = monotone_aps(n, posA)
    XB, YB, ZB = monotone_aps(n, posB)
    S = Solver(name=solver_name)
    if fixed:
        for v, c in fixed.items():
            S.add_clause([v if c == "A" else -v])
    for x, y, z in zip(XA.tolist(), YA.tolist(), ZA.tolist()):
        S.add_clause([-x, -y, -z])          # not all A
    for x, y, z in zip(XB.tolist(), YB.tolist(), ZB.tolist()):
        S.add_clause([x, y, z])             # not all B
    if not S.solve():
        return None, len(XA), len(XB)
    pos_lits = set(l for l in S.get_model() if l > 0)
    return "".join("A" if v in pos_lits else "B" for v in range(1, n + 1)), len(XA), len(XB)


def verify2(n, col, orderA, orderB):
    """independent check of a colouring: class lists are the key orders restricted to the classes"""
    for c, order in (("A", orderA), ("B", orderB)):
        pos = {v: i for i, v in enumerate(order)}
        cls = [v for v in range(1, n + 1) if col[v - 1] == c]
        cs = set(cls)
        for x in cls:
            for y in cls:
                if x < y:
                    z = 2 * y - x
                    if z in cs and (pos[x] < pos[y] < pos[z] or pos[x] > pos[y] > pos[z]):
                        return (c, x, y, z)
    return None


def first_unsat2(keyA, keyB, nmax, lo=3, nontrivial=None):
    def ok(n):
        pA, _ = positions(n, keyA); pB, _ = positions(n, keyB)
        return two_colour2(n, pA, pB, nontrivial)[0] is not None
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
