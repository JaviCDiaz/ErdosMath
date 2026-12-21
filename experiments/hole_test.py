"""S = [M, 2M+6] minus a hole [p, p+h); relations 2y-a before y (a=0,1) whenever both in S.  One instance."""
import sys, time
from sat_fixed import solve_class, check_class
M, p, h = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
S = [v for v in range(M, 2 * M + 7) if not (p <= v < p + h)]
Sset = set(S)
forced = {(2 * y - a, y) for y in S for a in (0, 1) if 2 * y - a in Sset}
look = lambda u, v: (u, v) in forced
t = time.time(); r = solve_class(S, look)
if r is not None: check_class(r, look)
print(f"M={M} hole=[{p},{p+h}) |S|={len(S)}: orderable={r is not None} {time.time()-t:.1f}s", flush=True)
