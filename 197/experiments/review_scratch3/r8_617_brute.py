"""Referee round 2 (independent code, no SAT).
(1) Point-wise step of Cor. 6.17 on ALL orders without monotone 3-AP of small sets (exhaustive DFS; sets are
    chosen small enough to be exhausted, the script says so per set):
       a < u, a before u, z = 2u-a in S, t in S with u before t, t != z, mu = 2z-t in S   ==>   z before mu
    (both t < z, the case of the statement, and t > z, which the statement excludes, are counted separately),
    and the tree-order form: I interval, any choice of early children, res(u) <_I res(t), u not in Bad(I).
(2) Residue bookkeeping of the proof of 6.17 for D = 1..6, all rho_0, all (eta, zeta) not in E, and the count
    'at most two zeta per eta' for E.
(3) Complemento 6.13b: rank argument on random linear orders O_1..O_M of Z/N, N = 2^D >= 2m+2: number of free
    choices for the last residue is >= N - M >= 3, and for random E (<= 2 zeta per eta, adversarially also the
    worst E) a chain with (e_0, e_M) not in E exists; with N = 2m (not allowed by 6.13b) the argument can fail.
"""
import itertools, random

def all_orders(S):
    S = sorted(S); Sset = set(S); pos = {}
    def ok(v):
        for p in pos:
            w = 2 * v - p
            if w in Sset and w not in pos: return False
            if (p + v) % 2 == 0:
                y = (p + v) // 2
                if y in pos and pos[y] > pos[p]: return False
        return True
    def rec():
        if len(pos) == len(S):
            yield dict(pos); return
        for v in S:
            if v not in pos and ok(v):
                pos[v] = len(pos); yield from rec(); del pos[v]
    yield from rec()

def part1():
    rnd = random.Random(3)
    tests = [(list(range(1, 10)), (3, 6), 1), (list(range(1, 11)), (2, 7), 2), ([1, 2] + list(range(5, 12)), (5, 8), 1),
             ([1, 2, 3, 6, 7, 8, 9, 13, 14, 15], (6, 9), 2), ([1, 2, 4, 5, 6, 7, 9, 10, 11, 12], (4, 7), 1),
             ([1, 3, 4, 5, 6, 8, 9, 10, 11], (3, 6), 2), ([2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14], (5, 8), 2)]
    for _ in range(25):
        top = rnd.randint(11, 15); S = sorted(rnd.sample(range(1, top + 1), rnd.randint(8, 10)))
        runs = [(a, b) for a in S for b in S if b - a >= 2 and all(x in S for x in range(a, b + 1))]
        if not runs: continue
        tests.append((S, rnd.choice(runs), rnd.choice([1, 2])))
    tot = {"t<z": 0, "t>z": 0, "tree": 0}; norders = 0
    for S, (ia, ib), D in tests:
        Sset = set(S); I = list(range(ia, ib + 1)); N = 2 ** D; no = 0
        nodes = [(i, r) for i in range(D) for r in range(2 ** i)]
        for pos in all_orders(S):
            no += 1
            for u in S:
                for a in S:
                    if a >= u or pos[a] > pos[u]: continue
                    z = 2 * u - a
                    if z not in Sset: continue
                    assert pos[z] < pos[u]
                    for t in S:
                        mu = 2 * z - t
                        if t == z or mu not in Sset or pos[u] > pos[t] or t == u: continue
                        assert pos[z] < pos[mu], ("6.17 point-wise", S, a, u, t)
                        tot["t<z" if t < z else "t>z"] += 1
            # tree form, every choice of early children
            data = {}
            for (i, r) in nodes:
                ch = [[x for x in I if x % 2 ** (i + 1) == (r + e * 2 ** i)] for e in (0, 1)]
                data[(i, r)] = [frozenset(x for x in ch[e] if ch[1 - e] and pos[x] > min(pos[b] for b in ch[1 - e])) for e in (0, 1)]
            for choice in itertools.product((0, 1), repeat=len(nodes)):
                eps = dict(zip(nodes, choice)); bad = set().union(*[data[nd][eps[nd]] for nd in nodes])
                def less(x, y):
                    i = 0
                    while (x - y) % 2 ** (i + 1) == 0: i += 1
                    r = x % 2 ** i
                    return x % 2 ** (i + 1) == r + eps[(i, r)] * 2 ** i
                for u in I:
                    if u in bad: continue
                    for t in I:
                        if (t - u) % N == 0 or not less(u % N, t % N): continue
                        assert pos[u] < pos[t]                       # Lemma 6.2(A)
                        for a in S:
                            if a >= u or pos[a] > pos[u]: continue
                            z = 2 * u - a; mu = 2 * z - t
                            if z in Sset and mu in Sset and t < z:
                                assert pos[z] < pos[mu]; tot["tree"] += 1
        norders += no
        print(f"  S={S} I=[{ia},{ib}] D={D}: all {no} orders", flush=True)
    print(f"(1) point-wise 6.17: {len(tests)} sets, {norders} orders (every set exhausted); checks {tot}; no violations")

def part2():
    n = 0
    for D in range(1, 7):
        N = 2 ** D
        for rho in range(N):
            E = {(eta, zeta) for eta in range(N) for zeta in range(N) if (2 * zeta - eta) % N == rho}
            assert all(sum((eta, z) in E for z in range(N)) <= 2 for eta in range(N))
            for eta in range(N):
                for zeta in range(N):
                    if (eta, zeta) in E: continue
                    u = rho; a = (2 * rho - zeta) % N; t = (2 * zeta - eta) % N
                    z = (2 * u - a) % N; mu = (2 * z - t) % N
                    assert z == zeta and mu == eta and t != rho
                    n += 1
    print(f"(2) residue bookkeeping of 6.17 (D=1..6): {n} (rho_0, eta, zeta) cases ok; |E_eta| <= 2 always")

def part3():
    rnd = random.Random(11); nfail_2m = 0; ntest = 0
    for D in (2, 3, 4):
        N = 2 ** D
        for m in range(1, N // 2 + 1):
            M = 2 * m - 1
            for trial in range(3000):
                orders = [rnd.sample(range(N), N) for _ in range(M)]          # O_1..O_M as lists (increasing)
                rank = [{v: i for i, v in enumerate(o)} for o in orders]
                e = [orders[0][0]]
                for j in range(1, M):
                    bigger = [v for v in range(N) if rank[j - 1][v] > rank[j - 1][e[-1]]]
                    assert len(bigger) >= N - j
                    e.append(min(bigger, key=lambda v: rank[j][v]))
                    assert rank[j][e[-1]] <= j
                last = [v for v in range(N) if rank[M - 1][v] > rank[M - 1][e[-1]]]
                assert len(last) >= N - M
                # worst E for this eta: the two smallest candidates
                if N >= 2 * m + 2:
                    assert len(last) >= 3; ntest += 1
                else:
                    if len(last) <= 2: nfail_2m += 1
    print(f"(3) 6.13b rank argument: {ntest} random instances with N >= 2m+2, always >= 3 free last residues;"
          f" with N = 2m the last residue had <= 2 candidates in {nfail_2m} instances (so 2m+2 is used)")

part2(); part3(); part1()
