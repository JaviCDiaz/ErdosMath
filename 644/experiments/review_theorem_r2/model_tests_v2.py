"""Round 2: Theorem 2 as restated (u_j >= 0, conditional cost).  Exact transcription of the proof + (optionally)
MILP over all type families with exact LP certificate.
usage: python -B model_tests_v2.py battery seed budget [milp]"""
import sys, time, random
from fractions import Fraction as Fr
from construct_v2 import construct, verify31, cost
from model_milp import solve_model

battery = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
use_milp = len(sys.argv) > 4 and sys.argv[4] == "milp"
rng = random.Random(seed); T0 = time.time()
rnd = lambda den, lo, hi: Fr(rng.randint(int(lo * den), int(hi * den)), den)
ok = lambda u1, u2, X: X and all(0 <= x <= 1 for x in X) and u1 >= 0 and u2 >= 0 and cost(u1, u2, X) > Fr(3, 4)


def gen_wide():
    while True:
        den = rng.choice([4, 7, 12, 40, 97, 360, 1009, 10 ** 6])
        u = []
        for _ in range(2):
            r = rng.random()
            u.append(Fr(0) if r < 0.15 else Fr(rng.randint(1, 9), 10 ** rng.randint(1, 6)) if r < 0.3 else rnd(den, 0, 3))
        X = {rnd(den, 0, 1) for _ in range(rng.randint(0, 5))}
        r = rng.random()
        if r < 0.3: X.add(Fr(0))
        elif r < 0.6: X.add(Fr(1))
        elif r < 0.75: X |= {Fr(0), Fr(1)}
        if rng.random() < 0.25: X = set(list(X)[:1])
        if rng.random() < 0.5: X = {x for x in X if x <= u[0] and 1 - x <= u[1]}
        X = sorted(X)
        if ok(u[0], u[1], X): return u[0], u[1], X


def gen_hole():
    """empty middle interval; includes 0/1 endpoints and blocks below 3/4."""
    while True:
        den = rng.choice([24, 84, 420, 10 ** 4, 10 ** 6])
        u1 = rnd(den, 0, 1.75); u2 = rnd(den, 0, 1.75)
        lo, hi = 1 - 4 * u2 / 7, 4 * u1 / 7
        r = rng.random()
        xL = Fr(0) if r < 0.2 else rnd(den, 0, 1); xR = Fr(1) if rng.random() < 0.2 else rnd(den, 0, 1)
        X = {xL, xR}
        if rng.random() < 0.3: X |= {rnd(den, 0, 1) for _ in range(3)}
        X = sorted(x for x in X if not (lo <= x <= hi))
        if ok(u1, u2, X): return u1, u2, X


def gen_ctight():
    while True:
        e = Fr(1, rng.choice([10, 100, 10 ** 3, 10 ** 5, 10 ** 7, 10 ** 9]))
        a = Fr(rng.randint(250, 500), 1000)
        d, d1, d2 = (e * rng.randint(1, 9) for _ in range(3))
        g1 = a; g2 = Fr(3, 4) - a + d
        u1 = 3 * g1 + d1; u2 = 3 * g2 + d2
        xL, xR = 1 - (u2 - g2), u1 - g1
        X = [xL, xR]
        if xL < xR and ok(u1, u2, X): return u1, u2, X


def gen_edge():
    """boundaries of the new statement: (H1)/(H2) barely true or absent, u_j = 0, x at lo/hi, l2 = 2u2/3, single profile."""
    e = Fr(1, rng.choice([10 ** 3, 10 ** 6, 10 ** 9]))
    while True:
        kind = rng.randint(0, 7)
        den = rng.choice([28, 84, 840])
        u1 = rnd(den, 0, 2.5); u2 = rnd(den, 0, 2.5)
        lo, hi = 1 - 4 * u2 / 7, 4 * u1 / 7
        s = u1 + u2 - Fr(7, 4)
        if kind == 0: u2 = Fr(0); X = [Fr(1)] + [rnd(den, 0, 1) for _ in range(rng.randint(0, 2))]
        elif kind == 1: u1 = Fr(0); X = [Fr(0)] + [rnd(den, 0, 1) for _ in range(rng.randint(0, 2))]
        elif kind == 2: X = [rng.choice([lo, hi, lo - e, hi + e])] + [rng.choice([Fr(0), Fr(1)])]
        elif kind == 3: X = [1 - (2 * u2 / 3 + rng.choice([-e, 0, e])), rng.choice([Fr(1), hi + e])]
        elif kind == 4: X = [rng.choice([Fr(0), lo - e]), 2 * u1 / 3 + rng.choice([-e, 0, e])]
        elif kind == 5: X = [rng.choice([u1 - Fr(3, 4) - e, Fr(7, 4) - u2 + e, Fr(0), Fr(1)])]
        elif kind == 6: xL = rng.choice([Fr(0), lo - e, rnd(den, 0, 1)]); X = [xL, xL + s - e]
        else: u2 = e * rng.randint(0, 3); X = [Fr(1), 1 - u2, rnd(den, 0, 1)]
        X = sorted(set(X))
        if ok(u1, u2, X): return u1, u2, X


GEN = {"wide": gen_wide, "hole": gen_hole, "ctight": gen_ctight, "edge": gen_edge}[battery]
cases = {}; milp = {}; bad = []; n = 0; feat = {"0 in X": 0, "1 in X": 0, "|X|=1": 0, "some u_j=0": 0, "some u_j<3/4": 0}
while time.time() - T0 < budget:
    u1, u2, X = GEN(); n += 1
    feat["0 in X"] += X[0] == 0; feat["1 in X"] += X[-1] == 1; feat["|X|=1"] += len(X) == 1
    feat["some u_j=0"] += (u1 == 0 or u2 == 0); feat["some u_j<3/4"] += (u1 < Fr(3, 4) or u2 < Fr(3, 4))
    try:
        case, prof, m1, m2 = construct(u1, u2, X); verify31(u1, u2, X, prof, m1, m2)
        cases[case] = cases.get(case, 0) + 1
    except AssertionError as ex:
        cases["PROOF-FAIL"] = cases.get("PROOF-FAIL", 0) + 1; bad.append(("proof", repr(ex), u1, u2, X))
    if use_milp:
        r = solve_model(u1, u2, X, 30); milp[r[0]] = milp.get(r[0], 0) + 1
        if r[0] == "infeasible": bad.append(("milp-infeasible", u1, u2, X))
print(battery, "seed", seed, "n", n, "cases", cases, "MILP", milp, feat, "%.0fs" % (time.time() - T0))
for b in bad[:8]: print("  ANOMALY", b)
