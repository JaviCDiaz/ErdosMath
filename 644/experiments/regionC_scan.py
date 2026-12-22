"""Two blocks, both profiles very heavy (l2 > 2u2/3, r1 > 2u1/3): does a bad seven using only L and R exist?
Random parameter points; general MILP (any types).  Prints the points where none is found."""
import sys, time
import numpy as np
from general_check import general_bad_seven
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
N = int(sys.argv[1]); cnt = 0; bad = []; shapes = {}; t0 = time.time()
while cnt < N:
    u1, u2 = rng.uniform(0.75, 1.5, 2)
    s = u1 + u2 - 1.75
    if s <= 0: continue
    if 2 * u2 / 21 >= 3 * s / 7 or 2 * u1 / 21 >= 3 * s / 7: continue
    a = rng.uniform(2 * u2 / 21, 3 * s / 7)
    b = rng.uniform(2 * u1 / 21, 3 * s / 7)
    if a + b >= 3 * s / 7: continue
    l2 = 4 * u2 / 7 + a; r1 = 4 * u1 / 7 + b
    if l2 > 1 or r1 > 1: continue
    cnt += 1
    sev, types = general_bad_seven([(1 - l2, l2), (r1, 1 - r1)], 1, [u1, u2], time_limit=120)
    if sev is None:
        bad.append((u1, u2, a, b)); print("NONE", (round(u1, 4), round(u2, 4), round(a, 4), round(b, 4)), flush=True)
    else:
        k = sev.count(0); shapes[k] = shapes.get(k, 0) + 1
print("points", cnt, "without bad seven:", len(bad), "shapes (#L sets):", dict(sorted(shapes.items())), "time %.0fs" % (time.time() - t0))
