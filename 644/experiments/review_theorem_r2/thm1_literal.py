"""Round 2: Section 4 of the rewritten note followed LITERALLY (my own code), every claim asserted exactly:
(2.1); cost >= (tau-2)/k > 3/4 + 20/k; each cost term drops by <= 20/k under u -> u' = max(u - 10/k, 0);
cost(u') > 3/4; Theorem 2 on (u', X); masses rounded UP; 'if u'_j = 0 nothing to choose, otherwise sum <= n_j';
rooms; membership; and (for small ground sets) the explicit sets tested on all pairs of points.
usage: python -B thm1_literal.py small kmin kmax cap | rand seed budget"""
import sys, time, random, math, itertools
from fractions import Fraction as Fr
from finite_common import tau_sym, literal_bad, valid
from construct_v2 import construct, verify31, cost, cost_terms
from common import FULL

T0 = time.time()
stats = {}; fails = []; cnt = {"families": 0, "explicit sets": 0, "0 or k in S": 0, "|S|=1": 0, "some n_j=0": 0, "some 0<n_j<10": 0,
                               "some u'_j=0": 0, "tau_sym checked": 0}


def tau_formula(n1, n2, k, S):
    S = sorted(S); opts = []
    if S[0] >= 1: opts.append(n1 - S[0] + 1)
    if S[-1] <= k - 1: opts.append(n2 - k + S[-1] + 1)
    for p, q in zip(S, S[1:]): opts.append(n1 + n2 - k + 2 - (q - p))
    return min(opts)


def literal(n1, n2, k, S):
    S = sorted(S)
    tv = tau_formula(n1, n2, k, S)
    if 4 * tv <= 3 * k + 88:
        return False
    if (n1 + 1) * (n2 + 1) <= 3000:
        assert tau_sym(n1, n2, k, S) == tv, "tau"; cnt["tau_sym checked"] += 1
    cnt["families"] += 1; cnt["0 or k in S"] += (S[0] == 0 or S[-1] == k); cnt["|S|=1"] += len(S) == 1
    cnt["some n_j=0"] += (n1 == 0 or n2 == 0); cnt["some 0<n_j<10"] += (0 < n1 < 10 or 0 < n2 < 10)
    u = (Fr(n1, k), Fr(n2, k)); X = [Fr(a, k) for a in S]
    c = cost(u[0], u[1], X)
    assert k * c + 1 <= tv <= k * c + 2, "(2.1)"
    assert c >= Fr(tv - 2, k) > Fr(3, 4) + Fr(20, k), "cost >= (tau-2)/k > 3/4+20/k"
    up = tuple(max(x - Fr(10, k), Fr(0)) for x in u)
    cnt["some u'_j=0"] += (up[0] == 0 or up[1] == 0)
    t0, t1 = cost_terms(u[0], u[1], X), cost_terms(up[0], up[1], X)
    assert [a for a, _ in t0] == [a for a, _ in t1]
    assert all(0 <= v0 - v1 <= Fr(20, k) for (_, v0), (_, v1) in zip(t0, t1)), "terms drop by at most 20/k"
    assert cost(up[0], up[1], X) > Fr(3, 4), "cost(u') > 3/4"
    case, prof, m1, m2 = construct(up[0], up[1], X)
    verify31(up[0], up[1], X, prof, m1, m2)
    a = [x * k for x in prof]
    assert all(v.denominator == 1 and int(v) in S for v in a)
    a = [int(v) for v in a]
    counts = []
    for j, (m, n) in enumerate(((m1, n1), (m2, n2))):
        pos = {D: math.ceil(v * k) for D, v in m.items() if v > 0}
        assert len(pos) <= 10
        if up[j] == 0:
            assert not pos, "u'_j = 0 but something to choose"
        else:
            assert sum(pos.values()) <= k * up[j] + 10 == n, "sum of ceilings <= n_j"
        for i in range(7):
            need = a[i] if j == 0 else k - a[i]
            assert sum(cc for D, cc in pos.items() if D >> i & 1) >= need, "room"
        counts.append(pos)
    used = set(counts[0]) | set(counts[1])
    assert all((D | E) != FULL for D in used for E in used)
    if n1 + n2 <= 260:
        pts = []                                   # (block, type) for each point; unused points get type 0
        for j, n in ((0, n1), (1, n2)):
            blk = [D for D, cc in counts[j].items() for _ in range(cc)]
            assert len(blk) <= n
            pts += [(j, D) for D in blk] + [(j, 0)] * (n - len(blk))
        A = []
        for i in range(7):
            c1 = [x for x, (b, D) in enumerate(pts) if b == 0 and D >> i & 1]
            c2 = [x for x, (b, D) in enumerate(pts) if b == 1 and D >> i & 1]
            A.append(set(c1[:a[i]]) | set(c2[:k - a[i]]))
        assert literal_bad(n1, n2, k, set(S), A), "explicit sets are not a bad seven"
        cnt["explicit sets"] += 1
    stats[case] = stats.get(case, 0) + 1
    return True


def run(n1, n2, k, S):
    try:
        literal(n1, n2, k, S)
    except AssertionError as ex:
        fails.append((n1, n2, k, list(S)[:10], repr(ex)))


if sys.argv[1] == "small":
    kmin, kmax, cap = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    for k in range(kmin, kmax + 1):
        for n1 in range(cap, -1, -1):
            if time.time() - T0 > 160:
                print("TIME GUARD: stopped at k=%d before n1=%d (n1 runs downwards from %d)" % (k, n1, cap)); break
            for n2 in range(0, cap + 1):
                vals = [a for a in range(k + 1) if a <= n1 and k - a <= n2]
                for r in range(1, len(vals) + 1):
                    for S in itertools.combinations(vals, r):
                        run(n1, n2, k, S)
    label = "exhaustive k=%d..%d, n_j<=%d" % (kmin, kmax, cap)
else:
    rng = random.Random(int(sys.argv[2])); budget = float(sys.argv[3])
    while time.time() - T0 < budget:
        k = rng.choice([rng.randint(1, 12), rng.randint(13, 100), rng.randint(100, 6000)])
        thr = (3 * k + 88) // 4 + 1
        mode = rng.random()
        # profile set
        r = rng.random()
        if r < 0.25:
            S = {rng.randint(0, k)}
        elif r < 0.5:
            S = set(rng.sample(range(k + 1), min(k + 1, rng.randint(2, 4))))
        else:
            lo, hi = sorted((rng.randint(0, k), rng.randint(0, k)))
            step = rng.choice([1, 1, 2, 3, max(1, (hi - lo) // rng.randint(1, 6))])
            S = set(range(lo, hi + 1, step))
            if hi - lo > 3 and rng.random() < 0.7:
                x = rng.randint(lo, hi); y = rng.randint(x, hi); S -= set(range(x, y + 1))
        e = rng.random()
        if e < 0.3: S.add(0)
        elif e < 0.6: S.add(k)
        elif e < 0.75: S |= {0, k}
        if not S: continue
        S = sorted(S)
        # block sizes: a minimal point of {tau >= thr}, or small blocks, or random
        al = S[-1]; be = k - S[0]
        if S[0] >= 1: al = max(al, thr - 1 + S[0])
        if S[-1] <= k - 1: be = max(be, thr - 1 + k - S[-1])
        ga = al + be
        if len(S) >= 2: ga = max(ga, thr - 2 + k + max(q - p for p, q in zip(S, S[1:])))
        if mode < 0.6:
            n1 = rng.choice([al, ga - be, rng.randint(al, ga - be)]); n2 = ga - n1
            n1 += rng.choice([0, 0, 0, 1, rng.randint(0, 30)]); n2 += rng.choice([0, 0, 0, 1, rng.randint(0, 30)])
        else:
            n1 = max(al if rng.random() < 0.5 else S[-1], rng.choice([0, rng.randint(0, 12), rng.randint(0, 3 * k + 60)]))
            n2 = max(be if rng.random() < 0.5 else k - S[0], rng.choice([0, rng.randint(0, 12), rng.randint(0, 3 * k + 60)]))
        if not valid(n1, n2, k, S): continue
        run(n1, n2, k, S)
    label = "random seed %s" % sys.argv[2]
print(label, ":", cnt, "cases", stats, "FAILURES", len(fails), fails[:6], "%.0fs" % (time.time() - T0))
