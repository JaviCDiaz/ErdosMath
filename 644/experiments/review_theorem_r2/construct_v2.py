"""Round 2: my transcription of Section 3.2 of the REWRITTEN note (u_j >= 0, cost with conditional terms),
every sentence of the proof asserted in exact arithmetic, in the order of the text."""
from fractions import Fraction as Fr
import itertools
from common import FULL

LINES = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
bm = lambda s: sum(1 << i for i in s)
COMPL = [FULL ^ bm(l) for l in LINES]
L0 = bm(LINES[0]); Q = FULL ^ L0
TRI = [bm(t) for t in itertools.combinations((3, 4, 5, 6), 3)]
DF = set(COMPL); DSTAR = {L0} | set(COMPL[1:]) | set(TRI)
assert all((a | b) != FULL for a in DF for b in DF) and all((a | b) != FULL for a in DSTAR for b in DSTAR)


def cost_terms(u1, u2, X):
    X = sorted(set(X)); t = []
    if X[0] > 0: t.append(("V1", u1 - X[0]))
    if X[-1] < 1: t.append(("V2", u2 - 1 + X[-1]))
    for p, q in zip(X, X[1:]): t.append(("mix", u1 + u2 - 1 - (q - p)))
    assert t, "at least one term is present"
    return t


def cost(u1, u2, X):
    return min(v for _, v in cost_terms(u1, u2, X))


def R1(u, t):
    m = {c: t for c in COMPL[1:]}; m[Q] = u - 6 * t
    return m


def construct(u1, u2, X):
    X = sorted(set(X))
    assert u1 >= 0 and u2 >= 0 and all(0 <= x <= 1 for x in X)
    assert cost(u1, u2, X) > Fr(3, 4)
    U = u1 + u2; s = U - Fr(7, 4)
    # (H1)-(H3) as stated
    if X[0] > 0: assert X[0] < u1 - Fr(3, 4)
    if X[-1] < 1: assert X[-1] > Fr(7, 4) - u2
    assert all(q - p < s for p, q in zip(X, X[1:]))
    lo, hi = 1 - 4 * u2 / 7, 4 * u1 / 7
    mid = [x for x in X if lo <= x <= hi]
    if mid:
        x = mid[0]
        return "S1", [x] * 7, {c: u1 / 7 for c in COMPL}, {c: u2 / 7 for c in COMPL}
    assert all(x < lo or x > hi for x in X)
    assert any(x < lo for x in X), "some point is below"
    assert any(x > hi for x in X), "some point is above"
    assert len(X) >= 2, "|X| >= 2"
    assert s > 0 and hi - lo == 4 * s / 7 and lo < hi
    xL = max(x for x in X if x < lo); xR = min(x for x in X if x > hi)
    assert xL < xR and X.index(xR) == X.index(xL) + 1 and xR - xL < s
    l1, l2, r1, r2 = xL, 1 - xL, xR, 1 - xR
    g2, g1 = u2 - l2, u1 - r1
    assert l1 >= 0 and r2 >= 0 and l2 <= 1 and r1 <= 1
    assert 7 * l2 > 4 * u2 and 7 * r1 > 4 * u1 and 7 * g2 < 3 * u2 and 7 * g1 < 3 * u1          # (a)
    assert g1 + g2 > Fr(3, 4)                                                                    # (b)
    assert l1 == 1 - u2 + g2 and r2 == 1 - u1 + g1 and 7 * l1 < 4 * u1 and 7 * r2 < 4 * u2       # (c)
    assert u1 > 0 and u2 > 0

    def F1(u1, u2, l1, l2, r1, r2, g1, g2):
        assert u1 - 3 * l1 / 2 >= 0 and 3 * l1 < 3 - 4 * g2 < 4 * g1 and u1 - 3 * l1 / 4 >= r1
        assert 3 * u1 > 7 * g1 and 3 * u2 > 7 * g2
        assert u2 - 3 * l2 / 2 >= 0 and 4 * r2 < 4 - 16 * g1 / 3 < 16 * g2 / 3 < u2 + 3 * g2 and u2 - 3 * l2 / 4 >= r2
        return R1(u1, l1 / 4), R1(u2, l2 / 4)

    if 3 * l2 <= 2 * u2:
        m1, m2 = F1(u1, u2, l1, l2, r1, r2, g1, g2)
        return "F1", [xL] * 3 + [xR] * 4, m1, m2
    if 3 * r1 <= 2 * u1:
        m1x, m2x = F1(u2, u1, r2, r1, l2, l1, g2, g1)
        return "F2", [xR] * 3 + [xL] * 4, m2x, m1x
    assert 3 * g2 < u2 and 3 * g1 < u1 and u1 < Fr(3, 2) and u2 < Fr(3, 2)
    assert g1 > Fr(3, 4) - g2 > Fr(3, 4) - u2 / 3 > Fr(1, 4)
    assert g2 > Fr(3, 4) - g1 > Fr(3, 4) - u1 / 3 > Fr(1, 4)
    assert 2 * r2 < 2 - 4 * g1 < 3 * g2 and 2 * l1 < 2 - 4 * g2 < 3 * g1                         # (B2), (B2')
    B1 = l1 / 2 + 4 * r1 / 3 <= u1; B1p = r2 / 2 + 4 * l2 / 3 <= u2
    assert B1 == (2 * u1 - 3 * u2 <= 8 * g1 - 3 * g2 - 3) and B1p == (2 * u2 - 3 * u1 <= 8 * g2 - 3 * g1 - 3)
    assert B1 or B1p
    assert U > 3 * g1 + 3 * g2 > Fr(9, 4)

    def C(u1, u2, l1, l2, r1, r2, g1, g2):
        beta = r2 / 3; alpha = l2 - 4 * r2 / 3
        assert 2 * r2 <= 3 * g2 and 3 * g2 < u2 and alpha >= 0 and beta >= 0 and alpha + 6 * beta <= u2
        m2 = {c: beta for c in COMPL[1:]}; m2[L0] = alpha
        bp = l1 / 4; gp = r1 / 3 - l1 / 4
        assert l1 / 2 <= u1 - 4 * r1 / 3 < u1 / 9 and 9 * l1 < 2 * u1 < 12 * r1
        assert bp >= 0 and gp >= 0 and 6 * bp + 4 * gp <= u1
        m1 = {c: bp for c in COMPL[1:]}
        for t in TRI: m1[t] = gp
        # total mass of the seven (Remark)
        assert alpha + 6 * beta + 6 * bp + 4 * gp == Fr(7, 6) + l2 / 2 + 2 * r1 / 3 > Fr(7, 6) + (u1 + u2) / 3 > Fr(23, 12)
        return m1, m2

    if B1:
        m1, m2 = C(u1, u2, l1, l2, r1, r2, g1, g2)
        return "C", [xL] * 3 + [xR] * 4, m1, m2
    m1x, m2x = C(u2, u1, r2, r1, l2, l1, g2, g1)
    return "C'", [xR] * 3 + [xL] * 4, m2x, m1x


def verify31(u1, u2, X, prof, m1, m2):
    assert len(prof) == 7 and all(x in X for x in prof)
    used = set()
    for u, m, need in ((u1, m1, prof), (u2, m2, [1 - x for x in prof])):
        assert all(v >= 0 for v in m.values()) and sum(m.values()) <= u
        for i in range(7):
            assert sum(v for D, v in m.items() if D >> i & 1) >= need[i]
        pos = {D for D, v in m.items() if v > 0}
        assert len(pos) <= 10
        used |= pos
    assert all(0 < D < FULL for D in used) and all((D | E) != FULL for D in used for E in used)
    return True
