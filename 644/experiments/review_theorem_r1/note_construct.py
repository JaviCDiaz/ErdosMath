"""My own transcription of the construction in Section 3.2 of the note (written from the text, not from the
authors' code), with every intermediate claim asserted exactly.  Used to test the claimed inequalities at
boundary instances where floating point cannot be trusted."""
from fractions import Fraction as Fr
import itertools
from common import FULL, cost

LINES = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
bm = lambda s: sum(1 << i for i in s)
COMPL = [FULL ^ bm(l) for l in LINES]            # COMPL[0] = Q
L0 = bm(LINES[0])
Q = FULL ^ L0
TRI = [bm(t) for t in itertools.combinations((3, 4, 5, 6), 3)]
DF = set(COMPL)
DSTAR = {L0} | set(COMPL[1:]) | set(TRI)
assert all((a | b) != FULL for a in DF for b in DF)
assert all((a | b) != FULL for a in DSTAR for b in DSTAR)
# the incidence counts used in (R1)-(R3)
for i in range(7):
    n_c = sum(1 for c in COMPL[1:] if c >> i & 1)
    n_t = sum(1 for t in TRI if t >> i & 1)
    assert (n_c, n_t, Q >> i & 1) == ((4, 0, 0) if i < 3 else (3, 3, 1))
    assert sum(1 for c in COMPL if c >> i & 1) == 4


def R1(u, t):
    m = {c: t for c in COMPL[1:]}
    m[Q] = u - 6 * t
    return m


def swap(prof):
    return [1 - x for x in prof]


def construct(u1, u2, X, require=True, log=None):
    """returns (case, profiles x_0..x_6, masses block 1, masses block 2); asserts each claim of the proof.
    require=False: do not insist on cost > 3/4 (used for the 'degenerate' variant)."""
    X = sorted(set(X))
    if require:
        assert cost(u1, u2, X) > Fr(3, 4)
    U = u1 + u2
    s = U - Fr(7, 4)
    assert s > 0, "claim s > 0"
    lo, hi = 1 - 4 * u2 / 7, 4 * u1 / 7
    assert hi - lo == 4 * s / 7
    mid = [x for x in X if lo <= x <= hi]
    if mid:
        x = mid[0]
        return "S1", [x] * 7, {c: u1 / 7 for c in COMPL}, {c: u2 / 7 for c in COMPL}
    below = [x for x in X if x < lo]
    above = [x for x in X if x > hi]
    assert below, "claim: a point of X below M"
    assert above, "claim: a point of X above M"
    xL, xR = max(below), min(above)
    assert xR - xL < s, "claim (H3) for the neighbours"
    l1, l2, r1, r2 = xL, 1 - xL, xR, 1 - xR
    g2, g1 = u2 - l2, u1 - r1
    assert l1 >= 0 and r2 >= 0
    assert 7 * g2 < 3 * u2 and 7 * g1 < 3 * u1                     # (a)
    assert g1 + g2 > Fr(3, 4)                                      # (b)
    assert l1 == 1 - u2 + g2 and r2 == 1 - u1 + g1 and 7 * l1 < 4 * u1 and 7 * r2 < 4 * u2   # (c)

    def F1(u1, u2, l1, l2, r1, r2, g1, g2):
        # block 1
        assert u1 - 3 * l1 / 2 >= 0
        assert 3 * l1 < 3 - 4 * g2 < 4 * g1
        assert u1 - 3 * l1 / 4 >= r1
        # block 2
        assert u2 - 3 * l2 / 2 >= 0
        assert 4 * r2 < 4 - 16 * g1 / 3 < 16 * g2 / 3 < u2 + 3 * g2
        assert u2 - 3 * l2 / 4 >= r2
        return R1(u1, l1 / 4), R1(u2, l2 / 4)

    if 3 * l2 <= 2 * u2:
        m1, m2 = F1(u1, u2, l1, l2, r1, r2, g1, g2)
        return "F1", [xL] * 3 + [xR] * 4, m1, m2
    if 3 * r1 <= 2 * u1:
        # exchanged data: u1'=u2, u2'=u1, L' = (r2, r1), R' = (l2, l1), g1' = u1' - r1' = u2 - l2 = g2, g2' = g1
        m1x, m2x = F1(u2, u1, r2, r1, l2, l1, g2, g1)
        return "F2", [xR] * 3 + [xL] * 4, m2x, m1x
    # Case C
    assert 3 * g2 < u2 and 3 * g1 < u1
    assert u2 < Fr(3, 2) and u1 < Fr(3, 2) and g1 > Fr(1, 4) and g2 > Fr(1, 4)
    assert 2 * r2 < 2 - 4 * g1 <= 3 * g2, "(B2)"
    assert 2 * l1 < 2 - 4 * g2 <= 3 * g1, "(B2')"
    B1 = l1 / 2 + 4 * r1 / 3 <= u1
    B1p = r2 / 2 + 4 * l2 / 3 <= u2
    assert B1 == (2 * u1 - 3 * u2 <= 8 * g1 - 3 * g2 - 3)
    assert B1p == (2 * u2 - 3 * u1 <= 8 * g2 - 3 * g1 - 3)
    assert B1 or B1p, "(B1) or (B1')"
    assert U > Fr(9, 4)

    def C(u1, u2, l1, l2, r1, r2, g1, g2):
        beta = r2 / 3; alpha = l2 - 4 * r2 / 3
        assert alpha >= 0 and beta >= 0 and alpha + 6 * beta <= u2
        m2 = {c: beta for c in COMPL[1:]}; m2[L0] = alpha
        bp = l1 / 4; gp = r1 / 3 - l1 / 4
        assert bp >= 0 and gp >= 0 and 6 * bp + 4 * gp <= u1
        assert 9 * l1 < 2 * u1
        m1 = {c: bp for c in COMPL[1:]}
        for t in TRI:
            m1[t] = gp
        return m1, m2

    if log is not None:
        log.append((B1, B1p))
    if B1:
        m1, m2 = C(u1, u2, l1, l2, r1, r2, g1, g2)
        return "C", [xL] * 3 + [xR] * 4, m1, m2
    m1x, m2x = C(u2, u1, r2, r1, l2, l1, g2, g1)
    return "C'", [xR] * 3 + [xL] * 4, m2x, m1x


def verify31(u1, u2, X, prof, m1, m2, maxtypes=10):
    assert len(prof) == 7 and all(x in X for x in prof)
    used = set()
    for u, m, need in ((u1, m1, prof), (u2, m2, [1 - x for x in prof])):
        assert all(v >= 0 for v in m.values()), "negative mass"
        assert sum(m.values()) <= u, "total mass"
        for i in range(7):
            assert sum(v for D, v in m.items() if D >> i & 1) >= need[i], "room"
        pos = {D for D, v in m.items() if v > 0}
        assert len(pos) <= maxtypes
        used |= pos
    assert all(0 < D < FULL for D in used)
    assert all((D | E) != FULL for D in used for E in used), "covering pair"
    return True
