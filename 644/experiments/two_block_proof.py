"""Erdos 644, two-block profile families: the proof as an algorithm, checked in exact rational arithmetic.

Model.  Blocks of sizes u1,u2 >= 0 (units of k).  A profile is (x, 1-x), x in X (finite, 0 <= x <= 1).
cost(X) = min of:  u1 - min X (only if min X > 0),  u2 - 1 + max X (only if max X < 1),
                   u1+u2-1-(q-p) over consecutive p<q in X.
THEOREM (model).  If cost(X) > 3/4 there are seven profiles from X, a non-covering family of types
D subset {0..6} and masses mu_j(D) >= 0 with  sum_D mu_j(D) <= u_j  and  sum_{D ni i} mu_j(D) >= (profile i)_j.

construct(u1,u2,X) follows the proof and returns (case, profiles, masses); verify() checks everything exactly.
"""
import itertools, random, sys
from fractions import Fraction as Fr

LINES = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
mask = lambda S: sum(1 << i for i in S)
FULL = 127
COMP = [FULL ^ mask(L) for L in LINES]           # complement of each line: the type of points labelled by that line
L0 = mask(LINES[0])                               # the line {0,1,2} itself, as a type
TRIPLES = [mask(T) for T in itertools.combinations(range(3, 7), 3)]


def cost(u1, u2, X):
    """asymptotic transversal cost.  The term u1 - min X (a transversal inside block 1) is only available when
    min X > 0, and u2 - 1 + max X (a transversal inside block 2) only when max X < 1: a member lying entirely in
    one block cannot be hit from the other block."""
    X = sorted(set(X))
    terms = []
    if X[0] > 0: terms.append(u1 - X[0])
    if X[-1] < 1: terms.append(u2 - 1 + X[-1])
    for p, q in zip(X, X[1:]):
        terms.append(u1 + u2 - 1 - (q - p))
    return min(terms)


def fano_line(u, on_line, off_line):
    """Fano weights with need `on_line` for sets 0,1,2 and `off_line` for sets 3..6: t on the six other lines,
    u - 6t on the line {0,1,2}.  Rooms: 4t on the line, u - 3t off it."""
    t = on_line / 4
    lam0 = u - 6 * t
    assert lam0 >= 0 and u - 3 * t >= off_line
    m = {COMP[0]: lam0}
    for c in COMP[1:]:
        m[c] = t
    return m


def dstar(uL, uR, lL, lR, rL, rR):
    """pattern D*: sets 0,1,2 have profile (lR, lL) = (light part, heavy part); sets 3..6 profile (rR, rL).
    Block 'heavy for L' has size uL (needs lL for sets 0-2 and rL for sets 3-6);
    block 'heavy for R' has size uR (needs lR for sets 0-2 and rR for sets 3-6).  Returns masses for both blocks."""
    # block heavy for L: beta = rL/3 on the six Fano types, alpha = lL - 4 rL/3 on the type {0,1,2}
    beta = rL / 3; alpha = lL - 4 * beta
    assert alpha >= 0 and beta >= 0 and alpha + 6 * beta <= uL
    mL = {L0: alpha}
    for c in COMP[1:]:
        mL[c] = beta
    # block heavy for R: beta' = lR/4 on the six Fano types, gamma' = rR/3 - lR/4 on the four R-triples
    betap = lR / 4; gammap = rR / 3 - betap
    assert betap >= 0 and gammap >= 0 and 6 * betap + 4 * gammap <= uR
    mR = {c: betap for c in COMP[1:]}
    for T in TRIPLES:
        mR[T] = gammap
    return mL, mR


def construct(u1, u2, X):
    X = sorted(set(X))
    assert u1 >= 0 and u2 >= 0 and all(0 <= x <= 1 for x in X) and cost(u1, u2, X) > Fr(3, 4)
    lo, hi = 1 - 4 * u2 / 7, 4 * u1 / 7
    mid = [x for x in X if lo <= x <= hi]
    if mid:                                              # Step 1: uniform Fano, one profile
        x = mid[0]
        return "uniform", [(x, 1 - x)] * 7, ({c: u1 / 7 for c in COMP}, {c: u2 / 7 for c in COMP})
    xL = max(x for x in X if x < lo)                     # exist by the proof
    xR = min(x for x in X if x > hi)
    l1, l2, r1, r2 = xL, 1 - xL, xR, 1 - xR
    if 3 * l2 <= 2 * u2:                                 # F1: three L on a line, four R
        prof = [(l1, l2)] * 3 + [(r1, r2)] * 4
        return "F1", prof, (fano_line(u1, l1, r1), fano_line(u2, l2, r2))
    if 3 * r1 <= 2 * u1:                                 # F2: three R on a line, four L
        prof = [(r1, r2)] * 3 + [(l1, l2)] * 4
        return "F2", prof, (fano_line(u1, r1, l1), fano_line(u2, r2, l2))
    # both very heavy
    B1 = l1 / 2 + 4 * r1 / 3 <= u1                       # then D* with sets 0-2 = L
    if B1:
        mL, mR = dstar(u2, u1, l2, l1, r2, r1)
        return "C", [(l1, l2)] * 3 + [(r1, r2)] * 4, (mR, mL)
    mL, mR = dstar(u1, u2, r1, r2, l1, l2)               # mirror: sets 0-2 = R
    return "C'", [(r1, r2)] * 3 + [(l1, l2)] * 4, (mL, mR)


def verify(u1, u2, X, prof, masses):
    u = (u1, u2)
    assert len(prof) == 7 and all(p[0] in X and p[0] + p[1] == 1 for p in prof)
    types = set()
    for j in range(2):
        assert all(v >= 0 for v in masses[j].values())
        assert sum(masses[j].values()) <= u[j]
        for i in range(7):
            assert sum(v for D, v in masses[j].items() if D >> i & 1) >= prof[i][j]
        types |= {D for D, v in masses[j].items() if v > 0}
    assert all(0 <= D < FULL for D in types)
    assert all(D | E != FULL for D in types for E in types)     # no two points cover the seven sets
    return True


def random_instance(rng, den):
    while True:
        u1 = Fr(rng.randint(0, 3 * den), den); u2 = Fr(rng.randint(0, 3 * den), den)
        n = rng.randint(1, 12)
        X = sorted({Fr(rng.randint(0, den), den) for _ in range(n)})
        if rng.random() < 0.5: X = sorted(set(X) | {Fr(rng.choice([0, 1]))})
        if rng.random() < 0.2: X = sorted(set(X) | {Fr(0), Fr(1)})
        if rng.random() < 0.5: X = [x for x in X if x <= u1 and 1 - x <= u2]
        if X and cost(u1, u2, X) > Fr(3, 4):
            return u1, u2, X


if __name__ == "__main__":
    # the combinatorial facts used: Fano types and D* are non-covering
    fano = set(COMP)
    assert all(D | E != FULL for D in fano for E in fano)
    ds = {L0} | set(COMP[1:]) | set(TRIPLES)
    assert all(D | E != FULL for D in ds for E in ds)
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    cases = {}
    for den in (12, 40, 97, 360, 1009):
        for _ in range(N // 5):
            u1, u2, X = random_instance(rng, den)
            case, prof, masses = construct(u1, u2, X)
            verify(u1, u2, X, prof, masses)
            cases[case] = cases.get(case, 0) + 1
    print("random instances verified exactly:", sum(cases.values()), cases)


def targeted_instance(rng, den):
    """instances with no profile in the middle interval: X = fine chain minus an interval containing the middle."""
    while True:
        u1 = Fr(rng.randint(den // 2, 7 * den // 4), den); u2 = Fr(rng.randint(den // 2, 7 * den // 4), den)
        s = u1 + u2 - Fr(7, 4)
        if s <= 0: continue
        lo, hi = 1 - 4 * u2 / 7, 4 * u1 / 7
        left, right = max(Fr(0), 1 - u2), min(Fr(1), u1)
        # xL < lo, xR > hi, xR - xL < s
        room = s - (hi - lo)
        a = Fr(rng.randint(1, 10 ** 6), 10 ** 6) * room
        b = Fr(rng.randint(1, 10 ** 6), 10 ** 6) * (room - a)
        if a <= 0 or b <= 0: continue
        xL, xR = lo - a, hi + b
        if xL < left or xR > right: continue
        step = s * Fr(rng.randint(1, 9), 10)
        X = {xL, xR}
        x = xL
        while x - step >= left:
            x -= step; X.add(x)
        X.add(left)
        x = xR
        while x + step <= right:
            x += step; X.add(x)
        X.add(right)
        X = sorted(X)
        if cost(u1, u2, X) > Fr(3, 4):
            return u1, u2, X


if __name__ == "__main__":
    cases = {}
    for den in (20, 84, 1000):
        for _ in range(N // 3):
            u1, u2, X = targeted_instance(rng, den)
            case, prof, masses = construct(u1, u2, X)
            verify(u1, u2, X, prof, masses)
            cases[case] = cases.get(case, 0) + 1
    print("targeted instances verified exactly:", sum(cases.values()), cases)
