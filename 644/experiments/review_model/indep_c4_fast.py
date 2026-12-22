"""Vectorised version of indep_c4.run (same logic) for larger grids.  Certificates are kept in a pickle so the
scan can be run in short chunks.   usage: python indep_c4_fast.py g lo hi target_num target_den budget_seconds"""
import sys, time, itertools, pickle, os
from fractions import Fraction as Fr
import numpy as np
from indep_c4 import find_bad_seven, verify_explicit

g, lo, hi, tn, td, budget = map(int, sys.argv[1:7])
target = Fr(tn, td) * g
step = int(os.environ.get("STEP", "1"))
state_file = "state_g%d_%d_%d_t%d_%d_s%d.pkl" % (g, lo, hi, tn, td, step)
state = pickle.load(open(state_file, "rb")) if os.path.exists(state_file) else {"certs": [], "done": {}, "fails": []}
t0 = time.time()
cfgs = [(a, b) for a, b in itertools.combinations_with_replacement(range(lo, hi + 1), 2) if Fr(a + b, g) > Fr(7, 4)]
for (N1, N2) in cfgs:
    if (N1, N2) in state["done"]: continue
    if time.time() - t0 > budget: break
    xs = [x for x in range(0, g + 1, step) if x <= N1 and g - x <= N2]; m = len(xs)
    masks = set()
    for m1 in range(0, N1 + 1):
        for m2 in range(0, N2 + 1):
            cost = (N1 - m1 - 1 if m1 < N1 else 0) + (N2 - m2 - 1 if m2 < N2 else 0)
            if cost <= target:
                masks.add(sum(1 << t for t, x in enumerate(xs) if x <= m1 and g - x <= m2))
    if 0 in masks:
        state["done"][(N1, N2)] = (0, 0); continue
    masks = [a for a in masks if not any(b_ != a and (b_ & a) == b_ for b_ in masks)]
    allP = np.arange(1, 1 << m, dtype=np.int64)
    ok = np.ones(len(allP), dtype=bool)
    for a in masks: ok &= (allP & a) != 0
    good = allP[ok]
    pc = np.zeros(len(good), dtype=np.int64)
    for t in range(m): pc += (good >> t) & 1
    good = good[np.argsort(pc, kind="stable")]
    covered = np.zeros(len(good), dtype=bool)
    for (c1, c2, S, kk) in state["certs"]:
        if c1 <= N1 and c2 <= N2 and all(x in xs for x in S):
            a = sum(1 << xs.index(x) for x in S); covered |= (good & a) == a
    ncall = 0
    while not covered.all():
        Pm = int(good[np.argmin(covered)])
        profs = [(xs[t], g - xs[t]) for t in range(m) if Pm >> t & 1]
        found = False
        for mult in (1, 2, 3, 4, 5, 6):
            r = find_bad_seven(profs, [N1 * mult, N2 * mult], g * mult, g); ncall += 1
            if r not in (None, "unknown"):
                sp = [profs[p] for p in r[0]]
                verify_explicit(sp, set(profs), [N1 * mult, N2 * mult], g * mult, g, r[1])
                S = frozenset(p[0] for p in sp); state["certs"].append((N1, N2, S, g * mult))
                a = sum(1 << xs.index(x) for x in S); covered |= (good & a) == a
                found = True; break
        if not found:
            state["fails"].append(((N1, N2), profs)); print("  !! NO BAD SEVEN FOUND", (N1, N2), profs, flush=True)
            covered[np.argmin(covered)] = True
    state["done"][(N1, N2)] = (len(good), ncall)
    pickle.dump(state, open(state_file, "wb"))
pickle.dump(state, open(state_file, "wb"))
ks = {}
for c in state["certs"]: ks[c[3]] = ks.get(c[3], 0) + 1
print("configs done %d / %d ; with no admissible P: %d ; admissible families (all subsets): %d ; certificates %d by k %s ; failures %d ; chunk time %.0fs"
      % (len(state["done"]), len(cfgs), sum(1 for v in state["done"].values() if v[0] == 0), sum(v[0] for v in state["done"].values()),
         len(state["certs"]), ks, len(state["fails"]), time.time() - t0))
