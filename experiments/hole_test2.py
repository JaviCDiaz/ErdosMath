"""S = [M, p) U [p+h, T]; relations 2y-a before y (a in {0,1}) whenever y and 2y-a are both in S.
usage: python hole_test2.py M p h T"""
import sys, time
from sat_fixed import solve_class, check_class
M, p, h, T = (int(t) for t in sys.argv[1:5])
S = [v for v in range(M, T + 1) if not (p <= v < p + h)]
Sset = set(S)
forced = {(2 * y - a, y) for y in S for a in (0, 1) if 2 * y - a in Sset}
look = lambda u, v: (u, v) in forced
t = time.time(); r = solve_class(S, look)
if r is not None: check_class(r, look)
print(f"M={M} runs=[{M},{p}) U [{p+h},{T}] lens=({p-M},{T-p-h+1}) hole={h} relations={len(forced)}: orderable={r is not None} {time.time()-t:.1f}s", flush=True)
