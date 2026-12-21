"""Referee checks for 6.D (exact integer / rational arithmetic, no floats in the tested inequalities).
 (A) example a_{ki+r} = ceil(2^i beta_r): (D), strict monotonicity (from which i on), 2l-1 <= l_{j+k} <= 2l+1,
     |l_{ki+r} - 2^i lambda_r| bounded.
 (B) random k-invariant structures (free choice a_{j+k} in {2a_j-1, 2a_j}): every inclusion used in the proof of
     Cor. 6.15 (k even: 2Y - X inside R_{j+k};  k odd: (inf) of 6.6b with I^m = R_{j+k-1}), for all admissible j,
     with X an arbitrary subset of [2Z+2, K]; also hypotheses (i),(ii)-via-Observation,(iii) of Thm 6.3 are
     checked literally (U,V as in the Observation) whenever the gap condition holds.
 (C) the case analysis of Cor. 6.16(b) by brute force over all subsets M, and the k=6 example of 'Alcance'.
 (D) Cor 6.16(a): for k in {2,3} structures, existence (at every large scale) of j with j+1 not in M, and then
     a literal Thm 6.3 configuration with D=2, Z=240.
"""
import random, itertools
from fractions import Fraction as F
from math import ceil

rnd = random.Random(20261221)

def cei(x):  # exact ceiling of a Fraction
    return -((-x.numerator) // x.denominator)

def pattern_starts(betas, imax):
    k = len(betas)
    return [cei(F(2) ** i * b) for i in range(imax) for b in betas]

def rand_betas(k):
    while True:
        b0 = F(rnd.randint(1000, 5000), 1000)
        cuts = sorted(F(rnd.randint(1, 999999), 10 ** 6) for _ in range(k - 1))
        bs = [b0] + [b0 * (1 + c) for c in cuts]
        if len(set(bs)) == k: return bs

def testA():
    n = 0
    special = [[F(1)], [F(3, 2)], [F(1), F(3, 2)], [F(1), F(5, 4), F(3, 2)], [F(7, 3), F(10, 3), F(4)],
               [F(1), F(9, 8), F(5, 4), F(3, 2), F(7, 4)]]
    for trial in range(400):
        betas = special[trial] if trial < len(special) else rand_betas(rnd.randint(1, 7))
        k = len(betas); assert all(betas[r] < betas[r + 1] for r in range(k - 1)) and betas[-1] < 2 * betas[0] and betas[0] >= 1
        a = pattern_starts(betas, 40)
        # (D) holds for every index (even before strict monotonicity)
        for j in range(len(a) - k):
            assert 2 * a[j] - 1 <= a[j + k] <= 2 * a[j], ("D", betas, j)
        # first index from which strictly increasing forever (within range)
        j1 = max([j + 1 for j in range(len(a) - 1) if a[j] >= a[j + 1]] + [0])
        assert j1 < len(a) // 2
        lam = [betas[r + 1] - betas[r] for r in range(k - 1)] + [2 * betas[0] - betas[-1]]
        for j in range(j1, len(a) - k - 1):
            l, l2 = a[j + 1] - a[j], a[j + k + 1] - a[j + k]
            assert 2 * l - 1 <= l2 <= 2 * l + 1
            i, r = divmod(j, k)
            assert abs(l - F(2) ** i * lam[r]) < 1, ("O(1)", betas, j)
            n += 1
    print("(A) example a_{ki+r}=ceil(2^i beta_r): (D) for all j, eventual strict monotonicity, length bounds: ok,", n, "indices")

def rand_structure(k, length):
    while True:
        a0 = rnd.randint(2, 60)
        a = sorted(rnd.sample(range(a0, 2 * a0 + 40), k)) if k > 1 else [a0]
        if len(a) == k and (k == 1 or a[-1] < 2 * a[0] - 1): break
    while len(a) < length:
        a.append(2 * a[len(a) - k] - rnd.randint(0, 1))
    assert all(a[j] < a[j + 1] for j in range(len(a) - 1))
    return a

def run_index(a, x):
    import bisect
    return bisect.bisect_right(a, x) - 1

def testB():
    nconf = nthm = 0
    for trial in range(3000):
        k = rnd.randint(1, 9)
        a = rand_structure(k, 14 * k + 20)
        l = [a[j + 1] - a[j] for j in range(len(a) - 1)]
        for j in range(len(a) - k - 1):
            assert 2 * a[j] - 1 <= a[j + k] <= 2 * a[j]
            if j + k < len(l): assert 2 * l[j] - 1 <= l[j + k] <= 2 * l[j] + 1
        h = 2 * (k // 2); m = h // 2 + 1
        Z = rnd.randint(1, 12); K = 2 * Z + 2 + rnd.randint(0, 15)
        Xall = list(range(2 * Z + 2, K + 1))
        # admissible j as in the proof: l_i >= 2K+Z for all i >= j-1, a_j > K+Z   (lengths need not be monotone,
        # so take the suffix condition literally within the generated range)
        ok_from = max([i + 1 for i in range(len(l)) if l[i] < 2 * K + Z] + [0]) + 1
        for j in range(max(ok_from, 1), len(a) - k - 3):
            if a[j] <= K + Z: continue
            if k % 2 == 0:
                Y = range(a[j] + K, a[j] + K + Z)
                assert Y[-1] <= a[j + 1] - 1
                for y in (Y[0], Y[-1]):
                    for x in (Xall[0], Xall[-1]):
                        assert run_index(a, 2 * y - x) == j + k, ("even", a, j)
                assert a[j + k] <= 2 * Y[0] - K and 2 * Y[-1] - (2 * Z + 2) <= a[j + k + 1] - 1
            else:
                Y = range(a[j], a[j] + Z)
                assert Y[-1] <= a[j + 1] - 1
                assert a[j + k - 1] <= 2 * a[j] - K and 2 * a[j] - 4 <= a[j + k] - 1, ("odd", a, j)
                for y in (Y[0], Y[-1]):
                    for x in (Xall[0], Xall[-1]):
                        assert run_index(a, 2 * y - x) == j + k - 1
            assert K < Y[0] or k % 2 == 1
            if k % 2 == 1: assert a[j] > K + Z
            nconf += 1
            # Observation: if every gap R_{j+2kap-1} <= max(neighbours) - 3Z then (ii) literally
            I = [(a[j + 2 * q], a[j + 2 * q + 1] - 1) for q in range(m)]
            assert I[-1][0] == a[j + h]
            good = all(l[j + 2 * q + 1] <= max(l[j + 2 * q], l[j + 2 * q + 2]) - 3 * Z for q in range(m - 1))
            if good and m >= 2:
                for q in range(m - 1):
                    minU = I[q][1] - Z + 1; maxV = I[q + 1][0] + Z - 1
                    assert minU >= I[q][0] and maxV <= I[q + 1][1]
                    assert 2 * maxV - minU <= I[q + 1][1] or 2 * minU - maxV >= I[q][0]
                nthm += 1
    print(f"(B) proof inclusions of 6.15 on random k-invariant structures (k=1..9): ok, {nconf} (structure,j) cases;"
          f" Thm 6.3 (ii) literal in {nthm} cases with all gaps short")

def testC():
    # 6.16(b): M subset of {j+1..j+5}; hypothesis for j'=j,j+1,j+2: (j'+1 in M) or (j'+3 in M)
    bad = 0
    for bits in itertools.product((0, 1), repeat=5):
        M = {i + 1 for i in range(5) if bits[i]}
        if all((jp + 1 in M) or (jp + 3 in M) for jp in (0, 1, 2)):
            if not any(i in M and i + 1 in M for i in (1, 2, 3, 4)): bad += 1
    print("(C) case analysis of 6.16(b): counterexamples among 32 subsets:", bad)
    # general k: is 'for all j some odd i<=h-1 with j+i in M' satisfiable by a set M with no two adjacent elements
    # (periodic mod k, strict local maxima of a doubling-twisted cyclic sequence cannot be adjacent)?
    for k in range(2, 11):
        h = 2 * (k // 2); sat = []
        for bits in itertools.product((0, 1), repeat=k):
            M = {i for i in range(k) if bits[i]}
            if any(i in M and (i + 1) % k in M for i in range(k)): continue
            if all(any((j + i) % k in M for i in range(1, h, 2)) for j in range(k)): sat.append(sorted(M))
        print(f"    k={k}: periodic M (mod k) without adjacent elements satisfying the 6.15 condition: {len(sat)}",
              sat[:4])
    # can such an M really be the set of local maxima of lengths?  k=6, maxima at residues 0 and 3
    lam = [F(5), F(3), F(3, 1) + F(1, 2), F(5), F(4), F(7, 2)]
    seq = lam + [2 * x for x in lam] + [4 * x for x in lam]
    locmax = [i % 6 for i in range(6, 12) if seq[i] > seq[i - 1] and seq[i] > seq[i + 1]]
    print("    k=6 example lambda =", [str(x) for x in lam], "local maxima residues:", sorted(locmax))

def testD():
    Z = 240; D = 2; N = 4
    done = 0
    for trial in range(300):
        k = rnd.choice([2, 3])
        if trial % 2 == 0:
            betas = rand_betas(k); a = pattern_starts(betas, 26)
            j1 = max([j + 1 for j in range(len(a) - 1) if a[j] >= a[j + 1]] + [0]); a = a[j1:]
        else:
            a = rand_structure(k, 26 * k)
        l = [a[j + 1] - a[j] for j in range(len(a) - 1)]
        col = lambda j: j % 2
        # X_c: representatives mod 4 with min >= 2Z+2 inside class c
        Xc = {}
        for c in (0, 1):
            X = {}
            for j in range(len(l)):
                if col(j) != c: continue
                for v in range(max(a[j], 2 * Z + 2), a[j + 1]):
                    X.setdefault(v % N, v)
                if len(X) == N: break
            assert len(X) == N; Xc[c] = sorted(X.values())
        K = max(max(Xc[0]), max(Xc[1]))
        ok_from = max([i + 1 for i in range(len(l)) if l[i] < 2 * K + Z] + [0]) + 1
        # count j (large) where the gap condition of the Observation holds -> literal Thm 6.3 configuration
        found = 0; total = 0
        for j in range(ok_from, len(a) - k - 3):
            if a[j] <= K + Z: continue
            total += 1
            if l[j + 1] <= max(l[j], l[j + 2]) - 3 * Z:
                found += 1
                X = Xc[col(j)]
                I1 = (a[j], a[j + 1] - 1); I2 = (a[j + 2], a[j + 3] - 1)
                Y = range(a[j] + K, a[j] + K + Z) if k == 2 else range(a[j], a[j] + Z)
                assert I1[0] <= Y[0] and Y[-1] <= I1[1] and max(X) < Y[0] and min(X) >= 2 * Z + 2
                assert all(I2[0] <= 2 * y - x <= I2[1] for y in Y for x in X)          # (iii), all pairs
                assert I1[1] - I1[0] + 1 >= Z and I2[1] - I2[0] + 1 >= Z                 # (i)
                minU = I1[1] - Z + 1; maxV = I2[0] + Z - 1
                assert 2 * maxV - minU <= I2[1] or 2 * minU - maxV >= I1[0]              # (ii)
                assert 2 ** D >= 2 * 2 and Z >= 15 * 4 ** D
        # 6.16(a) says: it cannot be that the gap condition fails for all large j; check at least one j in every
        # window of k consecutive admissible j
        js = [j for j in range(ok_from, len(a) - k - 3) if a[j] > K + Z]
        # windows far enough that lengths exceed 3kZ+1
        far = [j for j in js if l[j] >= 3 * k * Z + 1]
        for j in far:
            if j + k - 1 > js[-1]: break
            assert any(l[q + 1] <= max(l[q], l[q + 2]) - 3 * Z for q in range(j, j + k)), ("6.16a", a[:8], j)
        assert far and found > 0
        done += 1
    print(f"(D) k=2,3: literal Thm 6.3 configurations (D=2, Z=240, m=2) found and verified in all {done} structures;"
          " one in every window of k consecutive large j")

testA(); testB(); testC(); testD()
