"""Referee: the 'Alcance' paragraph of 6.D says that for k >= 6 the condition of Cor. 6.15 can hold with strict
inequalities.  Check for which k there is a set M (mod k) with no two cyclically adjacent elements (strict local
maxima of the lengths) meeting every translate j + {1,3,...,h-1}, h = 2*floor(k/2).
Then, for k = 7, verify on random generic 7-arc patterns (exact arithmetic) that a literal configuration of
Theorem 6.3 (m = 4, D = 3, Z = 960) exists at every large scale, built exactly as in the proof of Cor. 6.15."""
import random, bisect
from fractions import Fraction as F

def strict_sets(k):
    h = 2 * (k // 2); out = []
    odd = [i for i in range(1, h, 2)]
    for mask in range(1 << k):
        if mask & ((mask << 1) | (mask >> (k - 1))) & ((1 << k) - 1): continue      # adjacent elements
        if all(any(mask >> ((j + i) % k) & 1 for i in odd) for j in range(k)): out.append(mask)
    return out

for k in range(1, 19):
    s = strict_sets(k)
    ex = [i for i in range(k) if s[0] >> i & 1] if s else None
    print(f"k={k:2d}: admissible sets of strict local maxima: {len(s):5d}  example: {ex}")

def cei(x): return -((-x.numerator) // x.denominator)
rnd = random.Random(7)
Z = 960; D = 3; N = 8; k = 7; h = 6; m = 4
ok = 0
for trial in range(200):
    b0 = F(rnd.randint(1000, 1999), 1000)
    cuts = sorted(rnd.sample(range(1, 10 ** 6), k - 1))
    betas = [b0] + [b0 * (1 + F(c, 10 ** 6)) for c in cuts]
    lam = [betas[r + 1] - betas[r] for r in range(k - 1)] + [2 * b0 - betas[-1]]
    if min(abs(lam[r] - lam[(r + 1) % k] * (2 if r == k - 1 else 1)) for r in range(k)) < F(1, 2000): continue
    if min(lam) < F(1, 100): continue
    a = [cei(F(2) ** i * b) for i in range(8, 40) for b in betas]
    assert all(a[j] < a[j + 1] for j in range(len(a) - 1))
    l = [a[j + 1] - a[j] for j in range(len(a) - 1)]
    Xc = {}
    for c in (0, 1):
        X = {}
        for j in range(c, len(l), 2):
            for v in range(max(a[j], 2 * Z + 2), a[j + 1]): X.setdefault(v % N, v)
            if len(X) == N: break
        Xc[c] = sorted(X.values())
    K = max(Xc[0] + Xc[1])
    j0 = max([i + 1 for i in range(len(l)) if l[i] < 2 * K + Z]) + 1
    js = [j for j in range(j0, len(a) - 3 * k) if a[j] > K + Z]
    hits = []
    for j in js:
        gaps_ok = all(l[j + 2 * q + 1] <= max(l[j + 2 * q], l[j + 2 * q + 2]) - 3 * Z for q in range(m - 1))
        if not gaps_ok: continue
        X = Xc[j % 2]; I = [(a[j + 2 * q], a[j + 2 * q + 1] - 1) for q in range(m)]
        Y = range(a[j], a[j] + Z)                                    # k odd: situation (inf) of 6.6b
        assert Y[-1] <= I[0][1] and max(X) < Y[0] - Z and min(X) >= 2 * Z + 2
        assert all(I[-1][0] <= 2 * y - x <= I[-1][1] for y in (Y[0], Y[-1]) for x in X)
        for q in range(m - 1):
            minU = I[q][1] - Z + 1; maxV = I[q + 1][0] + Z - 1
            assert 2 * maxV - minU <= I[q + 1][1] or 2 * minU - maxV >= I[q][0]
        assert all(e - s + 1 >= Z for s, e in I) and 2 ** D >= 2 * m and Z >= 15 * 4 ** D
        hits.append(j)
    # one hit in every window of 7 consecutive large j (far enough that length differences exceed 3Z)
    far = [j for j in js if min(abs(l[i] - l[i + 1]) for i in range(j, j + k + 6)) >= 3 * Z]
    assert far, "no far range"
    hs = set(hits)
    assert all(any(j + r in hs for r in range(k)) for j in far if j + k - 1 <= js[-1]), (trial, hits[:5])
    ok += 1
print(f"k=7: {ok} generic 7-arc patterns; in each, a literal Thm 6.3 configuration (m=4, D=3, Z=960) in every window"
      " of 7 consecutive large j  => by Thm 6.3 none of them is a solution")
