"""Try to reproduce the counts quoted in Section 6 of the note (175 block-size configurations, 751 040 families on the 1/12 grid)."""
import itertools
from finite_common import kcost
k = 12
def nfam(n1, n2, strict=True):
    lo, hi = max(0, k - n2), min(k, n1)
    if lo > hi: return 0
    cnt = 0
    r = list(range(lo, hi + 1))
    for mask in range(1, 1 << len(r)):
        S = [r[i] for i in range(len(r)) if mask >> i & 1]
        kc = kcost(n1, n2, k, S)
        if kc > 9: cnt += 1
    return cnt
cache = {}
def f(n1, n2):
    if (n1, n2) not in cache: cache[(n1, n2)] = nfam(n1, n2)
    return cache[(n1, n2)]
for lo in range(1, 13):
    for hi in range(12, 31):
        pairs = [(a, b) for a in range(lo, hi + 1) for b in range(a, hi + 1) if a + b > 21]
        if len(pairs) == 175:
            tot = sum(f(a, b) for a, b in pairs)
            tot_ordered = sum(f(a, b) * (1 if a == b else 2) for a, b in pairs)
            print("u in [%d,%d]/12: 175 configurations; families with cost>3/4: unordered %d, ordered %d" % (lo, hi, tot, tot_ordered))

def variants(n1, n2):
    lo, hi = max(0, k - n2), min(k, n1)
    out = [0, 0, 0, 0]
    if lo > hi: return out
    r = list(range(lo, hi + 1))
    for mask in range(1, 1 << len(r)):
        S = [r[i] for i in range(len(r)) if mask >> i & 1]
        terms = []
        if S[0] >= 1: terms.append(n1 - S[0])
        if S[-1] <= k - 1: terms.append(n2 - k + S[-1])
        for p, q in zip(S, S[1:]): terms.append(n1 + n2 - k - (q - p))
        cf = min(terms)
        tau = min([t + 1 for t in terms[:(S[0] >= 1) + (S[-1] <= k - 1)]] + [t + 2 for t in terms[(S[0] >= 1) + (S[-1] <= k - 1):]])
        out[0] += cf > 9; out[1] += tau > 9; out[2] += tau > 10; out[3] += tau > 11
    return out
pairs = [(a, b) for a in range(4, 25) for b in range(a, 25) if a + b > 21]
tot = [0, 0, 0, 0]
for a, b in pairs:
    v = variants(a, b)
    tot = [x + y for x, y in zip(tot, v)]
print("variants over the 175 configurations: feasible-cost>3/4: %d ; tau>9: %d ; tau>10: %d ; tau>11: %d" % tuple(tot))
