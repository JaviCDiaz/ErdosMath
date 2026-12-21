"""Gap-tolerant interval gadget (exploration).
S = [M, 2M+6] minus a hole [p, p+h).  Early elements 0,1 (not in S) force: 2y-a precedes y whenever
y, 2y-a are both in S (a in {0,1}).  Is there a 3-AP-free linear order of S with all these relations?
Prints, for each hole length h, the hole positions p for which an order exists."""
import sys
from sat_fixed import solve_class, check_class
M = int(sys.argv[1]); hs = [int(t) for t in sys.argv[2].split(",")]
top = 2 * M + 6
for h in hs:
    sat_p = []
    for p in range(M + 1, top - h + 1):
        S = [v for v in range(M, top + 1) if not (p <= v < p + h)]
        Sset = set(S)
        forced = {(2 * y - a, y) for y in S for a in (0, 1) if 2 * y - a in Sset}
        look = lambda u, v: (u, v) in forced
        r = solve_class(S, look)
        if r is not None:
            check_class(r, look); sat_p.append(p)
    print(f"M={M} h={h}: orderable for hole starts p in {sat_p}", flush=True)
