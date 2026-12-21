"""Referee check (own SAT encoding, independent of sat_fixed.py): Lemma 6.11 / 6.12 on SAT-generated orders with
the hypotheses of the note: |L| >= 15*2^D, early child and Exc as in Lemma 6.1 with |Exc| <= 7 (all valid choices
of early child are tried when both children qualify).  Diversity: random phases + random forced precedences,
several solvers.  Orders are re-verified by a direct checker before use.
usage: python r7_sat_612.py seed"""
import sys, random, itertools
from pysat.solvers import Solver

def order_sat(S, rnd, nforced, solver="glucose4"):
    S = sorted(S); m = len(S); ix = {v: i for i, v in enumerate(S)}
    var = {}
    c = 0
    for i in range(m):
        for j in range(i + 1, m):
            c += 1; var[(i, j)] = c
    def lit(i, j):            # literal for "S[i] before S[j]"
        return var[(i, j)] if i < j else -var[(j, i)]
    sol = Solver(name=solver)
    for i in range(m):
        for j in range(i + 1, m):
            k2 = 2 * S[j] - S[i]
            if k2 in ix:
                k = ix[k2]
                # middle S[j] must be first or last of the triple
                sol.add_clause([-lit(i, j), -lit(j, k)])
                sol.add_clause([-lit(k, j), -lit(j, i)])
    for i, j, k in itertools.combinations(range(m), 3):
        sol.add_clause([-lit(i, j), -lit(j, k), lit(i, k)])
        sol.add_clause([-lit(k, j), -lit(j, i), lit(k, i)])
    for _ in range(nforced):
        a, b = rnd.sample(range(m), 2)
        sol.add_clause([lit(a, b)])
    try:
        sol.set_phases([v if rnd.random() < 0.5 else -v for v in range(1, c + 1)])
    except Exception:
        pass
    if not sol.solve(): return None
    model = sol.get_model(); sol.delete()
    before = [0] * m
    for (i, j), v in var.items():
        if model[v - 1] > 0: before[j] += 1
        else: before[i] += 1
    order = [S[i] for i in sorted(range(m), key=lambda i: before[i])]
    pos = {v: i for i, v in enumerate(order)}
    assert sorted(before) == list(range(m))
    Sset = set(S)
    for x in S:
        for y in S:
            if x < y and 2 * y - x in Sset:
                z = 2 * y - x
                assert not (pos[x] < pos[y] < pos[z] or pos[x] > pos[y] > pos[z])
    return pos

def lemma61_data(L, pos, D):
    """for each node the list of valid (eps, Exc) with |Exc| <= 7"""
    out = {}
    for i in range(D):
        for r in range(2 ** i):
            opts = []
            for e in (0, 1):
                early = [a for a in L if a % 2 ** (i + 1) == r + e * 2 ** i]
                late = [a for a in L if a % 2 ** (i + 1) == r + (1 - e) * 2 ** i]
                assert len(early) + len(late) >= 14
                fo = min(pos[b] for b in late)
                exc = frozenset(a for a in early if pos[a] > fo)
                if len(exc) <= 7: opts.append((e, exc))
            assert opts, ("Lemma 6.1 fails", i, r)
            out[(i, r)] = opts
    return out

def check(S, pos, L, D, SMAX):
    Sset = set(S); N = 2 ** D; la, lb = L[0], L[-1]
    n11 = n12 = 0; bys = {}
    S = sorted(S)
    # 6.11
    for a in S:
        for b in S:
            if b <= a or a - (b - a) in Sset: continue
            d = b - a; xs = [a, b]
            while xs[-1] + d in Sset: xs.append(xs[-1] + d)
            if len(xs) < 3: continue
            up0 = pos[xs[0]] < pos[xs[1]]
            for j in range(1, len(xs) - 1):
                assert (pos[xs[j]] < pos[xs[j + 1]]) == (up0 if j % 2 == 0 else not up0), ("6.11", xs)
                n11 += 1
    data = lemma61_data(L, pos, D); nodes = sorted(data)
    nchoices = 0
    for choice in itertools.product(*[data[nd] for nd in nodes]):
        nchoices += 1
        eps = {nd: ch[0] for nd, ch in zip(nodes, choice)}
        bad = set().union(*[ch[1] for ch in choice])
        assert len(bad) <= 7 * (N - 1)
        def less(a, b):
            i = 0
            while (a - b) % 2 ** (i + 1) == 0: i += 1
            r = a % 2 ** i
            return a % 2 ** (i + 1) == r + eps[(i, r)] * 2 ** i
        for t in S:
            for v in S:
                if v <= t or (v - t) % N == 0: continue
                d = v - t
                for s in range(-SMAX, SMAX + 1):
                    xs, xs1 = t + s * d, t + (s + 1) * d
                    if not (la <= xs <= lb and la <= xs1 <= lb): continue
                    if not all(t + k * d in Sset for k in range(min(0, s), max(1, s + 1) + 1)): continue
                    tv = less(t % N, v % N)
                    kap = [k for k in (s, s + 1) if k % 2 == (0 if tv else 1)][0]
                    if t + kap * d in bad: continue
                    assert (pos[t] < pos[v]) == tv, ("6.12", t, v, s)
                    n12 += 1; bys[s] = bys.get(s, 0) + 1
    return n11, n12, bys, nchoices

def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    rnd = random.Random(seed)
    tests = [   # runs (inclusive), L, D  -- different from the author's sets
        ([(1, 6), (20, 29), (41, 72), (80, 88), (97, 104), (118, 131)], (41, 72), 1),
        ([(3, 9), (30, 37), (50, 59), (66, 127), (140, 150), (171, 183)], (66, 127), 2),
        ([(1, 4), (11, 16), (25, 56), (60, 64), (70, 77), (86, 92), (101, 111)], (25, 56), 1),
        ([(10, 14), (33, 39), (47, 53), (61, 122), (128, 134), (140, 146), (160, 170)], (61, 122), 2),
        ([(5, 8), (20, 25), (40, 161), (170, 175), (182, 186)], (40, 161), 3),
    ]
    T11 = T12 = no = 0; BY = {}; solvers = ["glucose4", "minisat22", "cadical153"]
    for runs, (la, lb), D in tests:
        S = [v for a, b in runs for v in range(a, b + 1)]; L = list(range(la, lb + 1))
        assert len(L) >= 15 * 2 ** D
        for trial in range(5):
            pos = order_sat(S, rnd, nforced=rnd.choice([0, 2, 4, 8]), solver=solvers[trial % 3])
            if pos is None: continue
            no += 1
            a, b, bys, nch = check(S, pos, L, D, SMAX=10)
            T11 += a; T12 += b
            for k, v in bys.items(): BY[k] = BY.get(k, 0) + v
        print(f"runs {runs} L=({la},{lb}) D={D} done; orders so far {no}", flush=True)
    print(f"seed {seed}: orders {no}; 6.11 checks {T11}; 6.12 checks {T12}; by s: {dict(sorted(BY.items()))}")
    print("no violations")

if __name__ == "__main__":
    main()
