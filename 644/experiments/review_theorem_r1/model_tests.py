"""Batteries of model-level instances.  For each: (1) my transcription of the proof with all claims asserted
exactly; (2) independent MILP over all type families + exact LP certificate.
usage: python -B model_tests.py <battery> <seed> <count> [nomilp]"""
import sys, time, random
from fractions import Fraction as Fr
from common import cost, cost_feasible
from note_construct import construct, verify31
from model_milp import solve_model

battery = sys.argv[1]; seed = int(sys.argv[2]); count = int(sys.argv[3])
use_milp = not (len(sys.argv) > 4 and sys.argv[4] == "nomilp")
rng = random.Random(seed)
T0 = time.time()


def rnd(den, lo, hi):
    return Fr(rng.randint(int(lo * den), int(hi * den)), den)


def gen_random():
    """random u1,u2 in (0,3], random X in [0,1] (NO filtering x<=u1, 1-x<=u2), cost > 3/4."""
    while True:
        den = rng.choice([7, 12, 40, 97, 360, 1009, 10 ** 6])
        u1 = rnd(den, 0.05, 3); u2 = rnd(den, 0.05, 3)
        X = sorted({rnd(den, 0, 1) for _ in range(rng.randint(1, 6))})
        if u1 > 0 and u2 > 0 and cost(u1, u2, X) > Fr(3, 4):
            return u1, u2, X


def gen_twopoint():
    """X = {xL, xR} around an empty middle interval (the hard case of the proof)."""
    while True:
        den = rng.choice([24, 84, 420, 10 ** 4, 10 ** 6])
        u1 = rnd(den, 0.75, 1.75); u2 = rnd(den, 0.75, 1.75)
        s = u1 + u2 - Fr(7, 4)
        if s <= 0:
            continue
        lo, hi = 1 - 4 * u2 / 7, 4 * u1 / 7
        xL = rnd(den, 0, 1); xR = rnd(den, 0, 1)
        if not (xL < lo and xR > hi):
            continue
        X = [xL, xR]
        if cost(u1, u2, X) > Fr(3, 4):
            return u1, u2, X


def gen_caseC_tight():
    """Case C with every inequality nearly tight: g1+g2 = 3/4+d, u_j = 3 g_j + d_j."""
    while True:
        e = Fr(1, rng.choice([10, 100, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]))
        a = Fr(rng.randint(251, 499), 1000)
        d, d1, d2 = (e * rng.randint(1, 9) for _ in range(3))
        g1 = a; g2 = Fr(3, 4) - a + d
        u1 = 3 * g1 + d1; u2 = 3 * g2 + d2
        l2 = u2 - g2; r1 = u1 - g1
        xL, xR = 1 - l2, r1
        if not (0 <= xL < xR <= 1):
            continue
        X = [xL, xR]
        if cost(u1, u2, X) > Fr(3, 4):
            return u1, u2, X


def gen_boundary():
    """instances sitting on / next to every boundary used in the proof."""
    e = Fr(1, rng.choice([10 ** 3, 10 ** 5, 10 ** 6, 10 ** 9]))
    while True:
        kind = rng.randint(0, 9)
        den = rng.choice([28, 84, 840])
        u1 = rnd(den, 0.76, 1.74); u2 = rnd(den, 0.76, 1.74)
        if kind == 6:
            u1 = Fr(3, 4) + e * rng.randint(1, 5)
        if kind == 7:
            u2 = Fr(7, 4) + rng.choice([-1, 1]) * e
        if kind == 8:
            u1 = Fr(7, 4) + rng.choice([0, 1, 300]) * e + rng.choice([0, Fr(1, 2)])
        s = u1 + u2 - Fr(7, 4)
        if s <= 0:
            continue
        lo, hi = 1 - 4 * u2 / 7, 4 * u1 / 7
        if kind == 0:      # x exactly at an end of M, single extra points far away
            X = [rng.choice([lo, hi])]
        elif kind == 1:    # x just outside M on each side
            X = [lo - e, hi + e]
        elif kind == 2:    # l2 = 2u2/3 (+-e)
            l2 = 2 * u2 / 3 + rng.choice([-1, 0, 1]) * e
            X = [1 - l2, hi + rng.choice([e, s / 3])]
        elif kind == 3:    # r1 = 2u1/3 (+-e)
            r1 = 2 * u1 / 3 + rng.choice([-1, 0, 1]) * e
            X = [lo - rng.choice([e, s / 3]), r1]
        elif kind == 4:    # g1+g2 just above 3/4: xR - xL = s - e
            xL = lo - rnd(10 ** 4, 0, 1) * (s - 4 * s / 7)
            X = [xL, xL + s - e]
        elif kind == 5:    # |X| = 1 next to (H1)/(H2)
            X = [rng.choice([u1 - Fr(3, 4) - e, Fr(7, 4) - u2 + e])]
        elif kind in (6, 7, 8):
            X = [rnd(den, 0, 1) for _ in range(rng.randint(1, 3))]
        else:              # profiles 0 and 1 present (non-degenerate cost still > 3/4)
            X = [Fr(0), Fr(1)] + [rnd(den, 0, 1) for _ in range(rng.randint(0, 3))]
        X = sorted(set(X))
        if all(0 <= x <= 1 for x in X) and cost(u1, u2, X) > Fr(3, 4):
            return u1, u2, X


def gen_degenerate():
    """0 in X or 1 in X, u_j >= 0, 'feasible' cost > 3/4 but the note's cost <= 3/4 (formula (2.1) fails here)."""
    while True:
        den = rng.choice([20, 84, 1000])
        u1 = rnd(den, 0, 2.2); u2 = rnd(den, 0, 2.2)
        X = {rnd(den, 0, 1) for _ in range(rng.randint(0, 3))}
        X |= set(rng.choice([[Fr(0)], [Fr(1)], [Fr(0), Fr(1)]]))
        X = sorted(x for x in X if x <= u1 and 1 - x <= u2)
        if not X or (X[0] > 0 and X[-1] < 1):
            continue
        if cost_feasible(u1, u2, X) > Fr(3, 4) and cost(u1, u2, X) <= Fr(3, 4):
            return u1, u2, X


def gen_degenerate2():
    """degenerate, forced into Step 2: X = {xL, 1} (or mirrored {0, xR}, or {0,1} plus far points), middle interval empty."""
    while True:
        den = rng.choice([40, 420, 10 ** 4])
        mode = rng.randint(0, 2)
        if mode == 2:
            u1 = rnd(den, 1, 1.74); u2 = rnd(den, 1, 1.74)
            X = [Fr(0), Fr(1)]
        else:
            u1 = rnd(den, 1, 1.74); u2 = rnd(den, 0, 0.75)
            X = [rnd(den, 0, 1), Fr(1)]
            if mode == 1:
                u1, u2 = u2, u1
                X = [1 - x for x in X]
        X = sorted(set(X))
        if any(x > u1 or 1 - x > u2 for x in X):
            continue
        lo, hi = 1 - 4 * u2 / 7, 4 * u1 / 7
        if any(lo <= x <= hi for x in X):
            continue
        if cost_feasible(u1, u2, X) > Fr(3, 4) and cost(u1, u2, X) <= Fr(3, 4):
            return u1, u2, X


GEN = {"degenerate2": gen_degenerate2, "random": gen_random, "twopoint": gen_twopoint, "ctight": gen_caseC_tight, "boundary": gen_boundary,
       "degenerate": gen_degenerate}[battery]
cases = {}; milp_res = {}; bad = []
for it in range(count):
    if time.time() - T0 > 150:
        break
    u1, u2, X = GEN()
    try:
        case, prof, m1, m2 = construct(u1, u2, X, require=(not battery.startswith("degenerate")))
        verify31(u1, u2, X, prof, m1, m2)
        cases[case] = cases.get(case, 0) + 1
    except AssertionError as ex:
        cases["PROOF-FAIL"] = cases.get("PROOF-FAIL", 0) + 1
        bad.append(("proof", str(ex), u1, u2, X))
    if use_milp:
        r = solve_model(u1, u2, X, 30)
        milp_res[r[0]] = milp_res.get(r[0], 0) + 1
        if r[0] != "feasible":
            bad.append(("milp", r, u1, u2, X))
print(battery, "seed", seed, "instances", sum(cases.values()), "proof cases", cases, "MILP", milp_res,
      "time %.0fs" % (time.time() - T0))
for b in bad[:10]:
    print("  ANOMALY", b)
