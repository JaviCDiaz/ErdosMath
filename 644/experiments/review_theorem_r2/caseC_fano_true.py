"""Round 2, Remark nuance: when Section 4 lands in Case C for the SHRUNK blocks u' = u - 10/k, can the true family
still contain a Fano-type seven on the two profiles L,R?  Exact ILP restricted to Fano types (fixed plane)."""
import random, time, math
from fractions import Fraction as Fr
from construct_v2 import construct, COMPL
from finite_common import bad_seven
from common import TYPES
FANO_TYPES = {D for D in TYPES if any(D & c == D for c in COMPL)}
rng = random.Random(9); T0 = time.time(); res = {"dens<=2/3 & Fano seven exists": 0, "dens<=2/3 & none": 0, "dens>2/3 & Fano seven exists": 0, "dens>2/3 & none": 0}
ex = None
while time.time() - T0 < 60:
    k = rng.randint(89, 200)
    n1 = rng.randint(k, 3 * k // 2 + 12); n2 = rng.randint(k, 3 * k // 2 + 12)
    aL = rng.randint(0, k // 2); aR = rng.randint(k // 2, k)
    if aL > n1 or aR > n1 or k - aL > n2 or k - aR > n2 or aL == aR: continue
    opts = [n1 + n2 - k + 2 - (aR - aL)]
    if aL >= 1: opts.append(n1 - aL + 1)
    if aR <= k - 1: opts.append(n2 - k + aR + 1)
    if 4 * min(opts) <= 3 * k + 88: continue
    case = construct(Fr(n1 - 10, k), Fr(n2 - 10, k), [Fr(aL, k), Fr(aR, k)])[0]
    if case not in ("C", "C'"): continue
    dens = (3 * (k - aL) > 2 * n2 and 3 * aR > 2 * n1)
    r = bad_seven(n1, n2, k, [aL, aR], 30, 2, allowed=FANO_TYPES)[0]
    key = ("dens>2/3" if dens else "dens<=2/3") + (" & Fano seven exists" if r == "yes" else " & none" if r == "no" else " & unknown")
    res[key] = res.get(key, 0) + 1
    if not dens and r == "yes" and ex is None: ex = (n1, n2, k, [aL, aR], min(opts))
print(res, "example:", ex)
