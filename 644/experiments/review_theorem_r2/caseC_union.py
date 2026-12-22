"""Round 2, Remark: 'the sevens built in Case C have union larger than 11k/6'.  Build the literal sevens of
Section 4 for finite families that land in Case C and measure the union of A_0..A_6; also check that the true
family (block sizes n_j, not the shrunk ones) has no Fano-type seven on {L,R} iff both densities exceed 2/3."""
import sys, time, random, math
from fractions import Fraction as Fr
from construct_v2 import construct, cost
from finite_common import literal_bad
rng = random.Random(3); T0 = time.time()
n = 0; minexc = None; le = 0; dens_fail = 0; ex = None
while time.time() - T0 < 60:
    k = rng.randint(89, 400)
    n1 = rng.randint(k, 3 * k // 2 + 12); n2 = rng.randint(k, 3 * k // 2 + 12)
    aL = rng.randint(0, k // 2); aR = rng.randint(k // 2, k)
    if aL > n1 or aR > n1 or k - aL > n2 or k - aR > n2 or aL == aR: continue
    S = [aL, aR]
    opts = []
    if aL >= 1: opts.append(n1 - aL + 1)
    if aR <= k - 1: opts.append(n2 - k + aR + 1)
    opts.append(n1 + n2 - k + 2 - (aR - aL))
    if 4 * min(opts) <= 3 * k + 88: continue
    up = (max(Fr(n1 - 10, k), Fr(0)), max(Fr(n2 - 10, k), Fr(0))); X = [Fr(aL, k), Fr(aR, k)]
    case, prof, m1, m2 = construct(up[0], up[1], X)
    if case not in ("C", "C'"): continue
    n += 1
    a = [int(x * k) for x in prof]
    pts = []
    for j, (m, nn) in enumerate(((m1, n1), (m2, n2))):
        blk = [D for D, v in m.items() if v > 0 for _ in range(math.ceil(v * k))]
        assert len(blk) <= nn
        pts += [(j, D) for D in blk] + [(j, 0)] * (nn - len(blk))
    A = []
    for i in range(7):
        c1 = [x for x, (b, D) in enumerate(pts) if b == 0 and D >> i & 1]
        c2 = [x for x, (b, D) in enumerate(pts) if b == 1 and D >> i & 1]
        A.append(set(c1[:a[i]]) | set(c2[:k - a[i]]))
    union = len(set().union(*A))
    exc = Fr(union) - Fr(11 * k, 6)
    if minexc is None or exc < minexc: minexc = exc; ex = (n1, n2, k, S, union)
    le += exc <= 0
    # density > 2/3 in the TRUE blocks?  (Case C was decided for the shrunk blocks)
    if not (3 * (k - aL) > 2 * n2 and 3 * aR > 2 * n1): dens_fail += 1
print("Case C finite families: %d ; union <= 11k/6 in %d ; smallest union - 11k/6 = %s at %s ; "
      "families where Case C holds for the shrunk blocks but a density is <= 2/3 in the true blocks: %d" % (n, le, float(minexc), ex, dens_fail))
