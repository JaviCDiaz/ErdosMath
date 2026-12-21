"""Direct check of Lemma 6.11 (alternation along a progression) and Lemma 6.12 (progression link) on
3-AP-free orders produced by SAT.
For each test set S (a long interval L plus other runs) and several random families of forced precedences,
take an order of S without monotone 3-APs and
  (1) check Lemma 6.11 on every progression of >= 3 terms contained in S;
  (2) compute, from the order itself, the tree order <_L and the exception set Bad(L) of the interval L
      (depth D), and check Lemma 6.12 for every pair t < v of S and every s with |s| <= SMAX for which the
      progression x_k = t + k(v - t) lies in S between the pairs (x_0,x_1) and (x_s,x_{s+1}), with
      x_s, x_{s+1} in L:   t before v  <=>  res(t) <_L res(v)   whenever the witness is not in Bad(L).
Orders are deduplicated; counts are split into s = 0 (which is Lemma 6.2(A)), |s| in {1,2} (Lemma 6.8) and
|s| >= 3 (new).
usage: python check_prog_lemma.py [seed]"""
import sys, random
from sat_fixed import solve_class
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rnd = random.Random(seed); SMAX = 8

def tree_data(L, pos, D):
    """early child and exceptions of every block of L, levels 0..D-1 (Lemma 6.1 with |Exc| <= 7)."""
    early, bad = {}, set()
    for i in range(D):
        for r in range(2 ** i):
            ch = [[a for a in L if a % 2 ** (i + 1) == r + e * 2 ** i] for e in (0, 1)]
            best = None
            for e in (0, 1):
                last_other_first = min(pos[b] for b in ch[1 - e])
                exc = [a for a in ch[e] if pos[a] > last_other_first]
                if best is None or len(exc) < len(best[1]): best = (e, exc)
            assert len(best[1]) <= 7, ("Lemma 6.1 violated", i, r, len(best[1]))
            early[(i, r)] = r + best[0] * 2 ** i; bad |= set(best[1])
    def less(a, b):                      # res(a) <_L res(b); a, b residues mod 2^D, a != b
        i = 0
        while (a - b) % 2 ** (i + 1) == 0: i += 1
        return a % 2 ** (i + 1) == early[(i, a % 2 ** i)]
    return less, bad

def main():
    global by_s
    seen = set()
    tests = [  # (runs, L, D)
        ([(100, 118), (131, 150), (200, 263), (275, 290), (310, 330)], (200, 263), 2),
        ([(60, 75), (90, 121), (140, 149), (160, 170), (181, 189)], (90, 121), 1),
        ([(40, 52), (70, 78), (100, 163), (170, 176), (190, 200), (215, 221)], (100, 163), 2),
    ]
    tot11 = tot12 = orders = 0; by_s = {}
    for runs, (la, lb), D in tests:
        S = [v for a, b in runs for v in range(a, b + 1)]; Sset = set(S); L = list(range(la, lb + 1)); N = 2 ** D
        assert len(L) >= 15 * N
        for trial in range(6):
            forced = set()
            for _ in range(trial * 3 + 1):
                u, v = rnd.sample(S, 2); forced.add((u, v))
            order = solve_class(S, lambda u, v: (u, v) in forced)
            if order is None or tuple(order) in seen: continue
            seen.add(tuple(order)); orders += 1; pos = {v: i for i, v in enumerate(order)}
            # (1) alternation
            for i, a in enumerate(S):
                for b in S[i + 1:]:
                    d = b - a; k = 1
                    while a + (k + 1) * d in Sset:
                        x, y = a + k * d, a + (k + 1) * d
                        assert (pos[x] < pos[y]) == ((pos[a] < pos[b]) == (k % 2 == 0)), ("6.11", a, b, k)
                        tot11 += 1; k += 1
            # (2) progression links into L
            less, bad = tree_data(L, pos, D)
            for i, t in enumerate(S):
                for v in S[i + 1:]:
                    d = v - t
                    if d % N == 0: continue
                    for s in range(-SMAX, SMAX + 1):
                        lo, hi = min(0, s), max(1, s + 1)
                        if not all(t + k * d in Sset for k in range(lo, hi + 1)): continue
                        xs, xs1 = t + s * d, t + (s + 1) * d
                        if not (la <= xs <= lb and la <= xs1 <= lb): continue
                        tv = less(t % N, v % N)
                        kappa = (s if s % 2 == 0 else s + 1) if tv else (s + 1 if s % 2 == 0 else s)
                        if t + kappa * d in bad: continue
                        assert (pos[t] < pos[v]) == tv, ("6.12", t, v, s)
                        tot12 += 1; by_s[s] = by_s.get(s, 0) + 1
    c0 = by_s.get(0, 0); c12 = sum(v for k, v in by_s.items() if 1 <= abs(k) <= 2); c3 = sum(v for k, v in by_s.items() if abs(k) >= 3)
    print(f"seed {seed}: distinct orders {orders}; 6.12 checks with s=0: {c0}; |s| in (1,2): {c12}; |s|>=3: {c3}")
    print(f"seed {seed}: orders {orders}; Lemma 6.11 checks {tot11}; Lemma 6.12 checks {tot12}; by order s: {dict(sorted(by_s.items()))}")
    print("no violations")

if __name__ == "__main__":
    main()
