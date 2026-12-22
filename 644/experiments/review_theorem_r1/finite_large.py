"""Finite level at larger k with the exact ILP (independent of the note's proof).
modes:
  deg62    : degenerate families (0 in S or k in S) with tau > 3k/4+62 for which the note's inequality
             cost >= (tau-2)/k is FALSE (so the proof of Theorem 1 does not apply); is there a bad seven?
  nondeg62 : non-degenerate families with tau > 3k/4+62
  plus     : any family with tau >= 3k/4 + c (c = argv[4], default 3), minimal block sizes; is there a bad seven?
usage: python -B finite_large.py mode seed budget [c]"""
import sys, time, random, math
from fractions import Fraction as Fr
from finite_common import *

mode = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
cplus = int(sys.argv[4]) if len(sys.argv) > 4 else 3
rng = random.Random(seed)
T0 = time.time()


def tau_formula(n1, n2, k, S):
    """transversal number with the infeasible options removed (validated against tau_sym below)."""
    S = sorted(S)
    opts = []
    if S[0] >= 1: opts.append(n1 - S[0] + 1)
    if S[-1] <= k - 1: opts.append(n2 - k + S[-1] + 1)
    for p, q in zip(S, S[1:]): opts.append(n1 + n2 - k + 2 - (q - p))
    return min(opts)


def rand_S(k, lo, hi):
    """structured random profile set inside [lo,hi]: chains with random step, with a hole, or few points."""
    r = rng.random()
    if r < 0.3:
        return set(rng.sample(range(lo, hi + 1), min(hi - lo + 1, rng.randint(1, 4))))
    step = rng.choice([1, 1, 2, 3, rng.randint(1, max(1, (hi - lo) // 3))])
    S = set(range(lo + rng.randint(0, step - 1), hi + 1, step))
    if r < 0.8 and hi - lo > 4:
        a = rng.randint(lo, hi); b = rng.randint(a, min(hi, a + rng.randint(1, max(1, (hi - lo) // 2))))
        S -= set(range(a, b + 1))
    return S


def gen():
    while True:
        if mode in ("deg62", "nondeg62"):
            k = rng.randint(280, 520)
            thr = 3 * k // 4 + 63                      # tau >= thr  <=>  tau > 3k/4 + 62
            if mode == "deg62":
                n2 = rng.randint(0, 3 * k // 4 + 60)
                lo = max(0, k - n2)
                S = rand_S(k, lo, k) | {k}
                if rng.random() < 0.2 and n2 >= k: S |= {0}
                S = sorted(S)
                # minimal n1 with tau >= thr
                n1 = max(S)
                while tau_formula(n1, n2, k, S) < thr and n1 < 3 * k:
                    n1 += 1
                n1 += rng.choice([0, 0, 1, 5])
                if n1 >= 7 * k // 4 and rng.random() < 0.9:      # prefer families whose complete part alone is (7,2)
                    continue
                if rng.random() < 0.5:                 # mirror
                    S = sorted(k - a for a in S); n1, n2 = n2, n1
            else:
                n1 = rng.randint(3 * k // 4 + 64, 7 * k // 4); n2 = rng.randint(3 * k // 4 + 64, 7 * k // 4)
                lo, hi = max(1, k - n2), min(k - 1, n1)
                S = sorted(rand_S(k, lo, hi))
            if not S or not valid(n1, n2, k, S): continue
            tv = tau_formula(n1, n2, k, S)
            if tv < thr: continue
            if mode == "deg62" and kcost(n1, n2, k, S) + 2 >= tv: continue       # only where (2.1) fails
            return n1, n2, k, S, tv
        else:
            k = rng.choice([16, 20, 24, 28, 32, 40, 48, 60, 80, 100])
            thr = math.ceil(Fr(3 * k, 4) + cplus)
            lo = rng.randint(0, k // 2); hi = rng.randint(k // 2, k)
            S = sorted(rand_S(k, lo, hi))
            if not S: continue
            # a minimal (n1,n2) with tau >= thr
            S0, S1 = S[0], S[-1]
            al = S1; be = k - S0
            if S0 >= 1: al = max(al, thr - 1 + S0)
            if S1 <= k - 1: be = max(be, thr - 1 + k - S1)
            ga = al + be
            if len(S) >= 2: ga = max(ga, thr - 2 + k + max(q - p for p, q in zip(S, S[1:])))
            n1 = rng.randint(al, ga - be); n2 = ga - n1
            tv = tau_formula(n1, n2, k, S)
            assert tv >= thr and valid(n1, n2, k, S)
            return n1, n2, k, S, tv


stats = {"yes": 0, "no": 0, "unknown": 0}; notes = []; n = 0; cases = {"n<9k/4": 0, "n>=9k/4": 0}
maxt = 0.0
while time.time() - T0 < budget:
    n1, n2, k, S, tv = gen()
    if n1 + n2 <= 400:
        assert tau_sym(n1, n2, k, S) == tv
    t = time.time()
    r = bad_seven(n1, n2, k, S, 40, 2)
    maxt = max(maxt, time.time() - t)
    stats[r[0]] += 1; n += 1
    cases["n<9k/4" if 4 * (n1 + n2) < 9 * k else "n>=9k/4"] += 1
    if r[0] != "yes":
        notes.append((r[0], n1, n2, k, S if len(S) <= 12 else (S[:6], "...", S[-6:], len(S)), tv, tv - 0.75 * k, kcost(n1, n2, k, S)))
print("mode %s seed %d: %d families, bad seven: %s, sizes %s, max ILP time %.1fs, total %.0fs" % (mode, seed, n, stats, cases, maxt, time.time() - T0))
for x in notes[:20]:
    print("  NOT-YES:", x)
