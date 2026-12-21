"""Referee round 2: (a) cross-seed duplicates among the orders used by the author's check_prog_lemma.py
(seeds 1,2,3; the script deduplicates only inside one run); (b) how many of the 15 trials of
check_second_order.py (seed 1) produce an order, and which."""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from sat_fixed import solve_class
tests = [([(100, 118), (131, 150), (200, 263), (275, 290), (310, 330)], (200, 263), 2),
         ([(60, 75), (90, 121), (140, 149), (160, 170), (181, 189)], (90, 121), 1),
         ([(40, 52), (70, 78), (100, 163), (170, 176), (190, 200), (215, 221)], (100, 163), 2)]
allorders = {}
for seed in (1, 2, 3):
    rnd = random.Random(seed); seen = set()
    for ti, (runs, _, D) in enumerate(tests):
        S = [v for a, b in runs for v in range(a, b + 1)]
        for trial in range(6):
            forced = set()
            for _ in range(trial * 3 + 1):
                u, v = rnd.sample(S, 2); forced.add((u, v))
            order = solve_class(S, lambda u, v: (u, v) in forced)
            if order is None or tuple(order) in seen: continue
            seen.add(tuple(order)); allorders.setdefault(tuple(order), []).append((seed, ti, trial))
    print(f"seed {seed}: distinct orders {len(seen)}")
print("orders over the three seeds:", sum(len(v) for v in allorders.values()), " distinct overall:", len(allorders))
for o, v in allorders.items():
    if len(v) > 1: print("   repeated:", v)
# (b)
rnd = random.Random(1)
tests2 = [([(1, 4), (100, 163), (196, 300)], (100, 163), 2, [1, 2, 3, 4]),
          ([(1, 2), (60, 91), (110, 190)], (60, 91), 1, [1, 2]),
          ([(3, 6), (80, 143), (150, 170), (180, 260)], (80, 143), 2, [3, 4, 5, 6])]
for runs, (ia, ib), D, X in tests2:
    S = [v for a, b in runs for v in range(a, b + 1)]
    for trial in range(5):
        y0 = rnd.randrange(ia, ib - 8); Y = set(range(y0, y0 + 8)) if trial else set()
        order = solve_class(S, lambda u, v: u in X and v in Y)
        print(f"   second-order test I=({ia},{ib}) trial {trial} forced window {'none' if not Y else (y0, y0 + 7)}: order found = {order is not None}")
