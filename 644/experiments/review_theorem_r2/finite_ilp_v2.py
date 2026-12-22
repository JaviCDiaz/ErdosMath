"""Round 2: independent truth test of Theorem 1 (constant 22) with the exact type-count ILP (no use of the proof).
usage: python -B finite_ilp_v2.py seed budget c kmin kmax     (families with tau >= floor(3k/4 + c) + 1, i.e. tau > 3k/4 + c)"""
import sys, time, random, math
from finite_common import *
rng = random.Random(int(sys.argv[1])); budget = float(sys.argv[2]); c = int(sys.argv[3]); kmin, kmax = int(sys.argv[4]), int(sys.argv[5])
T0 = time.time()

def tau_formula(n1, n2, k, S):
    S = sorted(S); opts = []
    if S[0] >= 1: opts.append(n1 - S[0] + 1)
    if S[-1] <= k - 1: opts.append(n2 - k + S[-1] + 1)
    for p, q in zip(S, S[1:]): opts.append(n1 + n2 - k + 2 - (q - p))
    return min(opts)

stats = {"yes": 0, "no": 0, "unknown": 0}; notyes = []
cnt = {"0 or k in S": 0, "|S|=1": 0, "some n_j=0": 0, "some 0<n_j<10": 0, "minimal point": 0}
while time.time() - T0 < budget:
    k = rng.randint(kmin, kmax)
    thr = (3 * k + 4 * c) // 4 + 1
    r = rng.random()
    if r < 0.25: S = {rng.choice([0, k, rng.randint(0, k), rng.randint(0, k)])}
    elif r < 0.5: S = set(rng.sample(range(k + 1), min(k + 1, rng.randint(2, 4))))
    else:
        lo, hi = sorted((rng.randint(0, k), rng.randint(0, k)))
        step = rng.choice([1, 1, 2, 3, max(1, (hi - lo) // rng.randint(1, 6))])
        S = set(range(lo, hi + 1, step))
        if hi - lo > 3 and rng.random() < 0.7:
            x = rng.randint(lo, hi); y = rng.randint(x, hi); S -= set(range(x, y + 1))
    e = rng.random() if r >= 0.25 else 1.0
    if e < 0.3: S.add(0)
    elif e < 0.6: S.add(k)
    elif e < 0.75: S |= {0, k}
    if not S: continue
    S = sorted(S)
    al = S[-1]; be = k - S[0]
    if S[0] >= 1: al = max(al, thr - 1 + S[0])
    if S[-1] <= k - 1: be = max(be, thr - 1 + k - S[-1])
    ga = al + be
    if len(S) >= 2: ga = max(ga, thr - 2 + k + max(q - p for p, q in zip(S, S[1:])))
    n1 = rng.choice([al, ga - be, rng.randint(al, ga - be)]); n2 = ga - n1          # a minimal point of {tau >= thr}
    assert valid(n1, n2, k, S) and tau_formula(n1, n2, k, S) >= thr
    if (n1 + 1) * (n2 + 1) <= 20000: assert tau_sym(n1, n2, k, S) == tau_formula(n1, n2, k, S)
    cnt["0 or k in S"] += (S[0] == 0 or S[-1] == k); cnt["|S|=1"] += len(S) == 1
    cnt["some n_j=0"] += (n1 == 0 or n2 == 0); cnt["some 0<n_j<10"] += (0 < n1 < 10 or 0 < n2 < 10); cnt["minimal point"] += 1
    res = bad_seven(n1, n2, k, S, 40, 2)
    stats[res[0]] += 1
    if res[0] != "yes": notyes.append((res[0], n1, n2, k, S[:10], tau_formula(n1, n2, k, S)))
print("tau > 3k/4 + %d, k in [%d,%d], seed %s: bad seven %s  %s  %.0fs" % (c, kmin, kmax, sys.argv[1], stats, cnt, time.time() - T0))
for x in notyes[:10]: print("  NOT-YES", x)
