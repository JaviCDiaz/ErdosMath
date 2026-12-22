"""Erdos 644: Theorem 1 of TWO_BLOCK_THEOREM.md at finite k, following the proof literally.
 (1) tau_exact (the three kinds of transversals, with their feasibility conditions) against brute force;
 (2) F(n1,n2,k,S) with tau > 3k/4 + 22  ->  explicit point counts per type realising a bad seven; integer checks.
"""
import itertools, random, sys
from fractions import Fraction as Fr
from two_block_proof import construct, cost, FULL


def tau_exact(n1, n2, k, S):
    S = sorted(S)
    opts = []
    if S[0] >= 1: opts.append(n1 - S[0] + 1)             # transversal inside V1 (impossible if 0 in S)
    if S[-1] <= k - 1: opts.append(n2 - k + S[-1] + 1)   # transversal inside V2 (impossible if k in S)
    for p, q in zip(S, S[1:]):
        opts.append((n1 - q + 1) + (n2 - k + p + 1))
    return min(opts)


def tau_brute(n1, n2, k, S):
    """a set T with t1 points of V1 and t2 of V2 is a transversal iff every a in S has a > n1-t1 or k-a > n2-t2."""
    best = None
    for t1 in range(n1 + 1):
        for t2 in range(n2 + 1):
            if all(a > n1 - t1 or k - a > n2 - t2 for a in S):
                if best is None or t1 + t2 < best: best = t1 + t2
    return best


def realise(n1, n2, k, S):
    assert S and all(0 <= a <= k and a <= n1 and k - a <= n2 for a in S)
    t = tau_exact(n1, n2, k, S)
    assert 4 * t > 3 * k + 88                                    # tau > 3k/4 + 22
    d = Fr(10, k)
    up = tuple(max(Fr(n, k) - d, Fr(0)) for n in (n1, n2))
    X = sorted(Fr(a, k) for a in S)
    assert cost(up[0], up[1], X) > Fr(3, 4)                      # as claimed in the proof
    case, prof, masses = construct(up[0], up[1], X)
    a7 = [int(p[0] * k) for p in prof]
    assert all(a in S for a in a7)
    counts = []
    for j in range(2):
        cj = {D: -((-v * k).__floor__()) for D, v in masses[j].items() if v > 0}     # ceil(k * mu_j(D))
        assert len(cj) <= 10
        assert sum(cj.values()) <= (n1, n2)[j]
        for i in range(7):
            need = a7[i] if j == 0 else k - a7[i]
            assert sum(c for D, c in cj.items() if D >> i & 1) >= need
        counts.append(cj)
    types = {D for cj in counts for D in cj}
    assert all(D | E != FULL for D in types for E in types)
    return case


if __name__ == "__main__":
    # (1) the transversal formula, all families with k <= 6 and blocks up to 2k+2
    bad = tot = 0
    for k in range(1, 7):
        for n1 in range(0, 2 * k + 3):
            for n2 in range(0, 2 * k + 3):
                vals = [a for a in range(k + 1) if a <= n1 and k - a <= n2]
                for r in range(1, len(vals) + 1):
                    for S in itertools.combinations(vals, r):
                        tot += 1
                        if tau_exact(n1, n2, k, S) != tau_brute(n1, n2, k, S): bad += 1
    print("tau formula vs brute force: families", tot, "mismatches", bad)
    # (2) realisation
    rng = random.Random(11); N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    cases = {}; deg = 0; tried = 0
    while sum(cases.values()) < N:
        tried += 1
        k = rng.randint(100, 6000)
        n1 = rng.randint(0, 5 * k // 2); n2 = rng.randint(0, 5 * k // 2)
        mode = rng.random()
        if mode < 0.5:
            s = n1 + n2 - 7 * k // 4
            if s <= 30: continue
            lo, hi = k - 4 * n2 // 7, 4 * n1 // 7
            xL = lo - rng.randint(1, max(1, s // 3)); xR = hi + rng.randint(1, max(1, s // 3))
            step = rng.randint(1, max(1, s // 3))
            S = set(range(xL, -1, -step)) | set(range(xR, k + 1, step)) | {max(0, k - n2), min(k, n1)}
        else:
            S = {rng.randint(0, k) for _ in range(rng.randint(1, 8))}
            if rng.random() < 0.6: S.add(rng.choice([0, k]))
            if rng.random() < 0.2: S |= {0, k}
        S = {a for a in S if 0 <= a <= k and a <= n1 and k - a <= n2}
        if not S or 4 * tau_exact(n1, n2, k, S) <= 3 * k + 88: continue
        c = realise(n1, n2, k, S); cases[c] = cases.get(c, 0) + 1
        deg += (0 in S or k in S)
    print("finite instances with tau > 3k/4+22 realised and checked:", sum(cases.values()), cases,
          "degenerate (0 or k in S):", deg, "(tried %d)" % tried)
