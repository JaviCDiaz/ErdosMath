"""Referee utilities (independent of the authors' code)."""
from fractions import Fraction as Fr
import itertools

FULL = (1 << 7) - 1
TYPES = list(range(1, FULL))                      # nonempty proper subsets of {0..6} as bitmasks
COVER_PAIRS = [(D, E) for D in TYPES for E in TYPES if D < E and (D | E) == FULL]


def cost(u1, u2, X):
    """cost of the note, all three terms."""
    X = sorted(set(X))
    c = min(u1 - X[0], u2 - 1 + X[-1])
    for p, q in zip(X, X[1:]):
        c = min(c, u1 + u2 - 1 - (q - p))
    return c


def cost_feasible(u1, u2, X):
    """cost with the terms that correspond to no real transversal removed (0 in X / 1 in X)."""
    X = sorted(set(X))
    terms = []
    if X[0] > 0:
        terms.append(u1 - X[0])
    if X[-1] < 1:
        terms.append(u2 - 1 + X[-1])
    for p, q in zip(X, X[1:]):
        terms.append(u1 + u2 - 1 - (q - p))
    return min(terms)


def exact_lp_feasible(A_le, b_le, A_ge, b_ge):
    """Exact (Fraction) feasibility of  x >= 0, A_le x <= b_le, A_ge x >= b_ge  (all b >= 0).
    Phase-1 simplex with Bland's rule.  Returns a feasible x (list of Fractions) or None."""
    nv = len(A_le[0]) if A_le else len(A_ge[0])
    m1, m2 = len(A_le), len(A_ge)
    m = m1 + m2
    # columns: x (nv) | slack for le (m1) | surplus for ge (m2) | artificial for ge (m2) | rhs
    ncol = nv + m1 + m2 + m2
    T = []
    for r in range(m1):
        assert b_le[r] >= 0
        row = [Fr(v) for v in A_le[r]] + [Fr(0)] * (m1 + 2 * m2) + [Fr(b_le[r])]
        row[nv + r] = Fr(1)
        T.append(row)
    for r in range(m2):
        assert b_ge[r] >= 0
        row = [Fr(v) for v in A_ge[r]] + [Fr(0)] * (m1 + 2 * m2) + [Fr(b_ge[r])]
        row[nv + m1 + r] = Fr(-1)
        row[nv + m1 + m2 + r] = Fr(1)
        T.append(row)
    basis = [nv + r for r in range(m1)] + [nv + m1 + m2 + r for r in range(m2)]
    art0 = nv + m1 + m2
    # objective: minimise sum of artificials -> reduced cost row
    obj = [Fr(0)] * (ncol + 1)
    for r in range(m1, m):
        for c in range(ncol + 1):
            obj[c] -= T[r][c]
    for c in range(art0, ncol):
        obj[c] = Fr(0)
    while True:
        enter = next((c for c in range(art0) if obj[c] < 0), None)
        if enter is None:
            break
        best = None
        for r in range(m):
            if T[r][enter] > 0:
                ratio = T[r][-1] / T[r][enter]
                if best is None or ratio < best[0] or (ratio == best[0] and basis[r] < basis[best[1]]):
                    best = (ratio, r)
        assert best is not None, "unbounded phase 1 (impossible)"
        r = best[1]
        piv = T[r][enter]
        T[r] = [v / piv for v in T[r]]
        for rr in range(m):
            if rr != r and T[rr][enter] != 0:
                f = T[rr][enter]
                T[rr] = [a - f * b for a, b in zip(T[rr], T[r])]
        f = obj[enter]
        obj = [a - f * b for a, b in zip(obj, T[r])]
        basis[r] = enter
    if -obj[-1] != 0:          # minimal sum of artificials > 0
        return None
    x = [Fr(0)] * nv
    for r in range(m):
        if basis[r] < nv:
            x[basis[r]] = T[r][-1]
    return x


def exact_model_check(u1, u2, prof, family):
    """prof: list of 7 Fractions x_i.  family: list of type bitmasks (must be non-covering).
    Decide exactly whether masses satisfying (3.1) exist on this family.  Returns masses or None."""
    fam = sorted(set(family))
    assert all(0 < D < FULL for D in fam)
    assert all((D | E) != FULL for D in fam for E in fam), "family is covering"
    nf = len(fam)
    nv = 2 * nf
    A_le = [[1] * nf + [0] * nf, [0] * nf + [1] * nf]
    b_le = [u1, u2]
    A_ge, b_ge = [], []
    for i in range(7):
        A_ge.append([1 if D >> i & 1 else 0 for D in fam] + [0] * nf); b_ge.append(prof[i])
        A_ge.append([0] * nf + [1 if D >> i & 1 else 0 for D in fam]); b_ge.append(1 - prof[i])
    x = exact_lp_feasible(A_le, b_le, A_ge, b_ge)
    if x is None:
        return None
    m1 = {D: x[t] for t, D in enumerate(fam)}
    m2 = {D: x[nf + t] for t, D in enumerate(fam)}
    # independent re-verification of (3.1)
    assert all(v >= 0 for v in m1.values()) and all(v >= 0 for v in m2.values())
    assert sum(m1.values()) <= u1 and sum(m2.values()) <= u2
    for i in range(7):
        assert sum(v for D, v in m1.items() if D >> i & 1) >= prof[i]
        assert sum(v for D, v in m2.items() if D >> i & 1) >= 1 - prof[i]
    return m1, m2
