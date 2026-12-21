"""Scaled version of hole_test2: S=[150k,200k) u [200k+h, 340k], relations 2y-a before y (a in {0,1}).
Find by bisection the largest h for which S is NOT orderable (assuming monotone). usage: python hole_scale.py k"""
import sys, time
from lazy import solve_lazy, check
k = int(sys.argv[1])
def orderable(h):
    S = [v for v in range(150*k, 340*k+1) if not (200*k <= v < 200*k+h)]
    Ss = set(S)
    forced = [(2*y-a, y) for y in S for a in (0,1) if 2*y-a in Ss]
    t=time.time(); r = solve_lazy(S, forced)
    if r is not None: check(r, S, forced)
    print(f"  k={k} h={h} upper_len={340*k-200*k-h+1} |S|={len(S)} orderable={r is not None} {time.time()-t:.1f}s", flush=True)
    return r is not None
lo, hi = 20*k, 80*k   # expect not orderable at lo, orderable at hi
assert not orderable(lo) and orderable(hi)
while hi-lo>1:
    mid=(lo+hi)//2
    if orderable(mid): hi=mid
    else: lo=mid
print(f"k={k}: largest non-orderable h (bisection) = {lo}; ratio hole/upper at threshold = {lo/(140*k-lo+1):.3f}", flush=True)
