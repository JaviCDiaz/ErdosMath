"""Re-run the UNSAT/SAT boundary instances of M(n,c) with other SAT solvers (same CNF, different engines)."""
import sys, time
from sat_ratio import build, decode, check
cases = [(84, 2, 1, True), (85, 2, 1, False), (134, 5, 2, True), (135, 5, 2, False)]
if len(sys.argv) > 1:
    cases = [(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4] == "sat")]
for name in ("glucose4", "minisat22", "maplechrono"):
    for n, cn, cd, expect in cases:
        t = time.time()
        S, a, o = build(n, cn, cd, None, name)
        r = S.solve()
        if r:
            col, orders = decode(n, S.get_model(), a, o); check(n, col, orders, cn, cd)
        S.delete()
        print(f"{name}: n={n} c={cn}/{cd} sat={r} (expected {expect}) {time.time()-t:.1f}s" + ("" if r == expect else "  <-- DISAGREE"), flush=True)
