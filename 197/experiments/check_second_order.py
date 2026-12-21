"""Direct check of the point-wise step of Corollary 6.17 (second-order inversions) on 3-AP-free orders
produced by SAT:  if a < u < z = 2u - a lie in S with a before u; u, t lie in an interval I of S with
res(u) <_I res(t), u not in Bad(I); t < z and mu = 2z - t in S;  then z is before mu.
(<_I and Bad(I) are computed from the order itself, as in check_prog_lemma.py.)
Note: with these test sets every trial that forces a window (X before Y) has no order, so the orders
actually checked are the ones without forced precedences, and only pairs 'a before u' that occur by chance
are exercised.
usage: python check_second_order.py [seed]"""
import sys, random
from sat_fixed import solve_class
from check_prog_lemma import tree_data
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rnd = random.Random(seed)
tests = [  # (runs, I, D, early elements forced before I)
    ([(1, 4), (100, 163), (196, 300)], (100, 163), 2, [1, 2, 3, 4]),
    ([(1, 2), (60, 91), (110, 190)], (60, 91), 1, [1, 2]),
    ([(3, 6), (80, 143), (150, 170), (180, 260)], (80, 143), 2, [3, 4, 5, 6]),
]
tot = orders = 0
for runs, (ia, ib), D, X in tests:
    S = [v for a, b in runs for v in range(a, b + 1)]; Sset = set(S); I = list(range(ia, ib + 1)); N = 2 ** D
    for trial in range(5):
        y0 = rnd.randrange(ia, ib - 8); Y = set(range(y0, y0 + 8)) if trial else set()
        order = solve_class(S, lambda u, v: u in X and v in Y)
        if order is None: continue
        orders += 1; pos = {v: i for i, v in enumerate(order)}
        less, bad = tree_data(I, pos, D)
        for u in I:
            if u in bad: continue
            for a in S:
                if a >= u or pos[a] > pos[u]: continue
                z = 2 * u - a
                if z not in Sset: continue
                assert pos[z] < pos[u]
                for t in I:
                    if t % N == u % N or not less(u % N, t % N) or t >= z: continue
                    mu = 2 * z - t
                    if mu not in Sset: continue
                    assert pos[z] < pos[mu], ("6.17", a, u, t, z, mu)
                    tot += 1
print(f"seed {seed}: orders {orders}; second-order checks {tot}; no violations")
