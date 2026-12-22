"""Remarks of Section 5.
(1) In Case C no Fano-type seven on the two profiles L,R exists: exact LP, fixed Fano plane, all 2^7 assignments
    of L/R to the seven indices (a Fano-type seven has every type inside the complement of a line; enlarging
    types only helps the LP, so the family of the seven complements decides).
(2) Sevens supported on D* have union >= 11k/6: exact LP bound + dual certificate.
(3) finite check with the exact ILP restricted to Fano types."""
import sys, time, random, itertools
from fractions import Fraction as Fr
from common import *
from note_construct import construct, COMPL, L0, TRI, DSTAR, DF, LINES
from finite_common import bad_seven

T0 = time.time()
rng = random.Random(5)

# (2) dual certificate: weights y_i with y(D) <= 1 for every D in D*  =>  total mass >= sum y_i = 11/6
y = [Fr(1, 6)] * 3 + [Fr(1, 3)] * 4
assert all(sum(y[i] for i in range(7) if D >> i & 1) <= 1 for D in DSTAR)
print("dual certificate for D*: sum y =", sum(y), " (so any seven sets of size >= k with types in D* have union >= 11k/6)")
fam = sorted(DSTAR)
rows = [[1 if D >> i & 1 else 0 for D in fam] for i in range(7)]
print("  primal: total 11/6 feasible:", exact_lp_feasible([[1] * len(fam)], [Fr(11, 6)], rows, [1] * 7) is not None,
      "; total 11/6 - 1e-9 feasible:", exact_lp_feasible([[1] * len(fam)], [Fr(11, 6) - Fr(1, 10 ** 9)], rows, [1] * 7) is not None)
yF = [Fr(1, 4)] * 7
assert all(sum(yF[i] for i in range(7) if D >> i & 1) <= 1 for D in DF)
print("  Fano family D_F: dual bound", sum(yF))


def fano_two_profile_feasible(u1, u2, xL, xR):
    fam = sorted(DF)
    for bits in range(128):
        prof = [xR if bits >> i & 1 else xL for i in range(7)]
        if exact_model_check(u1, u2, prof, fam) is not None:
            return prof
    return None


def gen_C():
    while True:
        mode = rng.randint(0, 1)
        if mode == 0:
            e = Fr(1, rng.choice([10, 100, 10 ** 4]))
            a = Fr(rng.randint(251, 499), 1000)
            d, d1, d2 = (e * rng.randint(1, 9) for _ in range(3))
            g1 = a; g2 = Fr(3, 4) - a + d
            u1 = 3 * g1 + d1; u2 = 3 * g2 + d2
            xL, xR = 1 - (u2 - g2), u1 - g1
        else:
            den = 420
            u1 = Fr(rng.randint(315, 630), den); u2 = Fr(rng.randint(315, 630), den)
            xL = Fr(rng.randint(0, den), den); xR = Fr(rng.randint(0, den), den)
        if not (0 <= xL < xR <= 1):
            continue
        if cost(u1, u2, [xL, xR]) <= Fr(3, 4):
            continue
        if not (3 * (1 - xL) > 2 * u2 and 3 * xR > 2 * u1):
            continue
        return u1, u2, xL, xR


n = 0; viol = 0
while time.time() - T0 < 100 and n < 400:
    u1, u2, xL, xR = gen_C()
    case = construct(u1, u2, [xL, xR])[0]
    assert case in ("C", "C'")
    n += 1
    if fano_two_profile_feasible(u1, u2, xL, xR) is not None:
        viol += 1
        print("  REMARK VIOLATED:", u1, u2, xL, xR)
print("Case C model instances tested: %d ; with a Fano-type seven on {L,R}: %d" % (n, viol))

# negative control: in F1 instances the Fano LP must be feasible
u1, u2, xL, xR = Fr(5, 4), Fr(6, 4), Fr(0), Fr(3, 4)
print("control (an F1 instance) Fano LP feasible:", fano_two_profile_feasible(u1, u2, xL, xR) is not None,
      construct(u1, u2, [xL, xR])[0])

# (3) finite level: Fano-type sevens = types inside complements of lines of a fixed plane
FANO_TYPES = {D for D in TYPES if any(D & c == D for c in COMPL)}
for (n1, n2, k, S) in [(12, 13, 9, [0, 9]), (25, 22, 18, [3, 18]), (144, 144, 120, [22, 98]), (1440, 1440, 1200, [228, 972])]:
    rf = bad_seven(n1, n2, k, S, 60, 8, allowed=FANO_TYPES)
    ra = bad_seven(n1, n2, k, S, 60, 8)
    print("finite Case C family n1=%d n2=%d k=%d S=%s: Fano-type seven: %s ; any bad seven: %s" % (n1, n2, k, S, rf[0], ra[0]), flush=True)
