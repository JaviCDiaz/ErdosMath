"""Test of a REPAIRED route to Theorem 1 that also covers 0 in S / k in S (referee's suggestion):
  cost' = cost with the terms that correspond to no transversal removed (min S = 0 -> drop u1 - min X; max S = k -> drop
  u2 - 1 + max X);  tau <= k*cost' + 2 always.  Apply the construction of Section 3.2 to (u1 - 10/k, u2 - 10/k, X)
  (hypothesis cost' > 3/4, needs n_j >= 10) and round masses UP: totals <= n_j, rooms >= k*need.  Needs tau > 3k/4 + 22.
Everything is checked in exact integer arithmetic; plus an explicit set-level check for small instances."""
import sys, time, random, math
from fractions import Fraction as Fr
from finite_common import *
from note_construct import construct
from common import FULL, cost_feasible

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
budget = float(sys.argv[2]) if len(sys.argv) > 2 else 100
CONST = 22
T0 = time.time(); stats = {}; fails = []; n = 0

def tau_formula(n1, n2, k, S):
    S = sorted(S); opts = []
    if S[0] >= 1: opts.append(n1 - S[0] + 1)
    if S[-1] <= k - 1: opts.append(n2 - k + S[-1] + 1)
    for p, q in zip(S, S[1:]): opts.append(n1 + n2 - k + 2 - (q - p))
    return min(opts)

while time.time() - T0 < budget:
    k = rng.choice([rng.randint(60, 200), rng.randint(200, 2000)])
    n1 = rng.randint(0, 9 * k // 4); n2 = rng.randint(0, 9 * k // 4)
    lo, hi = max(0, k - n2), min(k, n1)
    if lo > hi: continue
    r = rng.random()
    if r < 0.3:
        S = set(rng.sample(range(lo, hi + 1), min(hi - lo + 1, rng.randint(1, 4))))
    else:
        step = rng.choice([1, 2, 3, rng.randint(1, max(1, (hi - lo) // 3))])
        S = set(range(lo + rng.randint(0, step - 1), hi + 1, step))
        if hi - lo > 4:
            a = rng.randint(lo, hi); b = rng.randint(a, min(hi, a + rng.randint(1, max(1, (hi - lo) // 2))))
            S -= set(range(a, b + 1))
    if rng.random() < 0.5 and lo == 0: S.add(0)
    if rng.random() < 0.5 and hi == k: S.add(k)
    S = sorted(S)
    if not S or not valid(n1, n2, k, S): continue
    tv = tau_formula(n1, n2, k, S)
    if 4 * tv <= 3 * k + 4 * CONST: continue
    deg = (S[0] == 0 or S[-1] == k)
    n += 1
    if n1 < 10 or n2 < 10:
        # small block: V_j is a transversal unless the other block carries a complete family
        if n2 < 10:
            assert S[-1] == k and n1 - k + 1 >= tv - n2 and 4 * n1 >= 7 * k + 21      # complete K^{(k)}_{n1} inside F, uniform Fano fits
        else:
            assert S[0] == 0 and n2 - k + 1 >= tv - n1 and 4 * n2 >= 7 * k + 21
        stats["small block"] = stats.get("small block", 0) + 1
        continue
    eta = Fr(10, k)
    u1, u2 = Fr(n1, k) - eta, Fr(n2, k) - eta
    X = [Fr(a, k) for a in S]
    try:
        assert cost_feasible(u1, u2, X) > Fr(3, 4)
        case, prof, m1, m2 = construct(u1, u2, X, require=False)
        d1 = {D: math.ceil(v * k) for D, v in m1.items() if v > 0}
        d2 = {D: math.ceil(v * k) for D, v in m2.items() if v > 0}
        assert len(d1) <= 10 and len(d2) <= 10
        assert sum(d1.values()) <= n1 and sum(d2.values()) <= n2
        av = [int(x * k) for x in prof]
        for i in range(7):
            assert av[i] in S
            assert sum(c for D, c in d1.items() if D >> i & 1) >= av[i]
            assert sum(c for D, c in d2.items() if D >> i & 1) >= k - av[i]
        used = set(d1) | set(d2)
        assert all((D | E) != FULL for D in used for E in used)
        key = case + (" deg" if deg else "")
        stats[key] = stats.get(key, 0) + 1
    except AssertionError as ex:
        fails.append((n1, n2, k, S[:8], tv, deg))
print("repaired route, tau > 3k/4 + %d: %d families, outcomes %s, failures %d %s, time %.0fs" % (CONST, n, stats, len(fails), fails[:5], time.time() - T0))
