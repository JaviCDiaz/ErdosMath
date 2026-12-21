"""Referee check (independent code, no SAT): exhaustive enumeration of ALL orders without monotone 3-AP of small
sets S, and check of
  Lemma 6.11: along every increasing AP (x_k) in S, x_j<x_{j+1} (in the order) alternates with the parity of j.
  Lemma 6.12 in a formally STRONGER form: for an interval L of S and depth D, for EVERY choice of 'early child'
     eps at every node (r,i), i<D, with Exc(r,i) := {q in early child : q does not precede all of the other child}
     (so that 'early child minus Exc precedes the other child' holds by construction; |Exc|<=7 and |L|>=15*2^D
     are NOT imposed -- the proof of 6.12 never uses them), for all t<v in S, all s with (P1),(P2) point-wise,
     res(t)!=res(v), witness not in Bad(L):   t before v  <=>  res(t) <_L res(v).
"""
import sys, itertools, random

def all_orders(S, limit=None, rnd=None):
    """yield all sequences (as position dicts) of S without monotone 3-AP, by DFS on prefixes."""
    S = sorted(S); Sset = set(S)
    pos = {}
    cnt = [0]
    def ok_append(v):
        # v becomes last. (1) v middle: p placed, w=2v-p in S must be placed.
        for p in pos:
            w = 2 * v - p
            if w in Sset and w not in pos: return False
        # (2) v end, other end p placed, midpoint y in S: y must not be placed after p
        for p in pos:
            if (p + v) % 2 == 0:
                y = (p + v) // 2
                if y in pos and pos[y] > pos[p]: return False
        return True
    def rec():
        if len(pos) == len(S):
            cnt[0] += 1
            yield dict(pos); return
        cand = [v for v in S if v not in pos]
        if rnd: rnd.shuffle(cand)
        for v in cand:
            if ok_append(v):
                pos[v] = len(pos)
                yield from rec()
                del pos[v]
                if limit and cnt[0] >= limit: return
    yield from rec()

def full_check(S, pos):
    S = sorted(S)
    for x in S:
        for y in S:
            if x < y and 2 * y - x in pos:
                z = 2 * y - x
                assert not (pos[x] < pos[y] < pos[z] or pos[x] > pos[y] > pos[z])

def check611(S, pos):
    S = sorted(S); Sset = set(S); n = 0
    for a in S:
        for b in S:
            if b <= a: continue
            d = b - a
            if a - d in Sset: continue            # start maximal APs only at their first term
            xs = [a, b]
            while xs[-1] + d in Sset: xs.append(xs[-1] + d)
            if len(xs) < 3: continue
            up = [pos[xs[j]] < pos[xs[j + 1]] for j in range(len(xs) - 1)]
            for j in range(len(up)):
                for k in range(len(up)):
                    if (j - k) % 2 == 0: assert up[j] == up[k], ("6.11", xs, j, k)
                    else: assert up[j] != up[k], ("6.11", xs, j, k)
                    n += 1
    return n

def check612(S, pos, L, D, SMAX=12):
    S = sorted(S); Sset = set(S); Lset = set(L); N = 2 ** D; n = 0
    nodes = [(i, r) for i in range(D) for r in range(2 ** i)]
    data = {}
    for (i, r) in nodes:
        ch = [[a for a in L if a % 2 ** (i + 1) == (r + e * 2 ** i) % 2 ** (i + 1)] for e in (0, 1)]
        opts = []
        for e in (0, 1):
            if ch[1 - e]:
                first_other = min(pos[b] for b in ch[1 - e])
                exc = frozenset(a for a in ch[e] if pos[a] > first_other)
            else: exc = frozenset()
            opts.append(exc)
        data[(i, r)] = opts
    for choice in itertools.product((0, 1), repeat=len(nodes)):
        eps = dict(zip(nodes, choice))
        bad = set()
        for nd in nodes: bad |= data[nd][eps[nd]]
        def less(a, b):
            i = 0
            while (a - b) % 2 ** (i + 1) == 0: i += 1
            r = a % 2 ** i
            return (a % 2 ** (i + 1)) == (r + eps[(i, r)] * 2 ** i) % 2 ** (i + 1)
        for t in S:
            for v in S:
                if v <= t or (v - t) % N == 0: continue
                d = v - t
                for s in range(-SMAX, SMAX + 1):
                    lo, hi = min(0, s), max(1, s + 1)
                    if not all(t + k * d in Sset for k in range(lo, hi + 1)): continue
                    if t + s * d not in Lset or t + (s + 1) * d not in Lset: continue
                    tv = less(t % N, v % N)
                    ev = s if s % 2 == 0 else s + 1
                    od = s + 1 if s % 2 == 0 else s
                    kappa = ev if tv else od
                    if t + kappa * d in bad: continue
                    assert (pos[t] < pos[v]) == tv, ("6.12", S, L, D, t, v, s, eps)
                    n += 1
    return n

def main():
    rnd = random.Random(7)
    tests = []
    # (S, L, D): small sets, all orders enumerated
    tests.append((list(range(1, 10)), list(range(1, 10)), 1))
    tests.append((list(range(1, 10)), list(range(1, 10)), 2))
    tests.append((list(range(1, 11)), list(range(3, 9)), 1))
    tests.append((list(range(1, 11)), list(range(3, 9)), 2))
    tests.append(([1, 2, 3] + list(range(5, 11)), list(range(5, 11)), 1))
    tests.append(([1, 3] + list(range(5, 12)), list(range(5, 12)), 2))
    tests.append(([1, 2] + list(range(6, 9)) + list(range(10, 15)), list(range(10, 15)), 2))
    tests.append((list(range(1, 5)) + list(range(7, 10)) + list(range(12, 16)), list(range(1, 5)), 2))
    tests.append((list(range(1, 4)) + list(range(6, 9)) + list(range(11, 16)), list(range(11, 16)), 1))
    tests.append(([2, 3, 4, 7, 8, 12, 13, 14, 17, 18, 19], [12, 13, 14], 1))
    tests.append(([1, 2, 5, 6, 9, 10, 11, 12, 13, 14, 17, 18], [9, 10, 11, 12, 13, 14], 2))
    for _ in range(40):                      # random small sets
        m = rnd.randint(8, 11); top = rnd.randint(12, 22)
        la = rnd.randint(1, top - 4); lb = la + rnd.randint(3, 6)
        L = list(range(la, min(lb, top) + 1))
        rest = [x for x in range(1, top + 1) if x not in L]
        S = sorted(set(L) | set(rnd.sample(rest, min(len(rest), max(0, m - len(L))))))
        tests.append((S, L, rnd.choice([1, 2, 3])))
    t11 = t12 = tot_orders = 0; CAP = 6000
    for S, L, D in tests:
        no = 0; exhaustive = True
        for pos in all_orders(S, limit=CAP):
            if no < 3: full_check(S, pos)
            no += 1
            t11 += check611(S, pos); t12 += check612(S, pos, L, D)
        if no >= CAP:                         # too many orders: add random restarts instead of exhausting
            exhaustive = False
            for rs in range(60):
                k = 0
                for pos in all_orders(S, limit=50, rnd=random.Random(1000 + rs)):
                    if k == 0: full_check(S, pos)
                    k += 1; no += 1
                    t11 += check611(S, pos); t12 += check612(S, pos, L, D)
        tot_orders += no
        print(f"S={S} L=[{L[0]},{L[-1]}] D={D}: orders {no} {'(ALL)' if exhaustive else '(sample)'}", flush=True)
    print(f"TOTAL orders {tot_orders}; 6.11 checks {t11}; 6.12 checks {t12}; no violations")

if __name__ == "__main__":
    main()
