"""Referee: check_prog_lemma.py's trial 0 uses no forced pair, and solve_class is deterministic, so the same
three orders are counted once per seed.  Count the checks those orders contribute (using the referee's checker)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from sat_fixed import solve_class
from r7_sat_612 import check
tests = [([(100, 118), (131, 150), (200, 263), (275, 290), (310, 330)], (200, 263), 2),
         ([(60, 75), (90, 121), (140, 149), (160, 170), (181, 189)], (90, 121), 1),
         ([(40, 52), (70, 78), (100, 163), (170, 176), (190, 200), (215, 221)], (100, 163), 2)]
t11 = t12 = 0
for runs, (la, lb), D in tests:
    S = [v for a, b in runs for v in range(a, b + 1)]
    o1 = solve_class(S, lambda u, v: False); o2 = solve_class(S, lambda u, v: False)
    assert o1 == o2
    pos = {v: i for i, v in enumerate(o1)}
    a, b, bys, nch = check(S, pos, list(range(la, lb + 1)), D, SMAX=8)
    print(f"set L=({la},{lb}): deterministic order; 6.11-type checks {a}; 6.12 checks {b} (valid early-child choices: {nch})")
    t11 += a; t12 += b
print("per seed (trial 0 of the three sets):", t11, t12)
