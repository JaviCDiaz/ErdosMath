"""Independent (no SAT, no numpy, no shared code) 2-colourability check for stage+phi orders."""
import sys
from fractions import Fraction
sys.setrecursionlimit(100000)

def phi(v):
    # sum b_i 2^{-i-1}
    f = Fraction(0); i = 0
    while v:
        if v & 1: f += Fraction(1, 2 ** (i + 1))
        v >>= 1; i += 1
    return f

def stage(v, cuts):
    return sum(1 for K in cuts if K < v)

def edges(n, cuts):
    key = {v: (stage(v, cuts), phi(v)) for v in range(1, n + 1)}
    E = []
    for x in range(1, n + 1):
        for y in range(x + 1, n + 1):
            z = 2 * y - x
            if z > n: break
            if key[x] < key[y] < key[z] or key[x] > key[y] > key[z]:
                E.append((x, y, z))
    return E

def two_colourable(n, E):
    """DPLL-ish backtracking with unit propagation, written from scratch."""
    inc = [[] for _ in range(n + 1)]
    for e in E:
        for v in e: inc[v].append(e)
    col = [0] * (n + 1)   # 0 unassigned, 1, 2
    def assign(v, c, trail):
        stack = [(v, c)]
        while stack:
            v, c = stack.pop()
            if col[v]:
                if col[v] != c: return False
                continue
            col[v] = c; trail.append(v)
            for e in inc[v]:
                cs = [col[w] for w in e]
                if cs[0] == cs[1] == cs[2] != 0: return False
                un = [w for w in e if col[w] == 0]
                if len(un) == 1:
                    oth = [col[w] for w in e if col[w]]
                    if oth[0] == oth[1]:
                        stack.append((un[0], 3 - oth[0]))
        return True
    def rec():
        # choose unassigned vertex with most incident edges
        best = None; bd = -1
        for v in range(1, n + 1):
            if not col[v] and len(inc[v]) > bd:
                best, bd = v, len(inc[v])
        if best is None: return True
        if bd == 0:
            return True
        for c in (1, 2):
            trail = []
            if assign(best, c, trail) and rec(): return True
            for w in trail: col[w] = 0
        return False
    tr = []
    # symmetry: vertex 1 colour 1
    if not assign(1, 1, tr): return None
    ok = rec()
    if not ok: return None
    for v in range(1, n + 1):
        if not col[v]: col[v] = 1
    # verify
    for (x, y, z) in E:
        assert not (col[x] == col[y] == col[z])
    return col[1:]

if __name__ == "__main__":
    n = int(sys.argv[1]); cuts = [int(t) for t in sys.argv[2].split(",")]
    E = edges(n, cuts)
    r = two_colourable(n, E)
    print(f"n={n} cuts={cuts} edges={len(E)} 2-colourable={r is not None}")
