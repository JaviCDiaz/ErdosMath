"""first n with UNSAT for a staircase model with free colouring.
usage: python stage_thresh.py nmax K1:F1,K2:F2,...   ([1,Ki] precede (Fi, n])"""
import sys, time
from sat_w import build
nmax = int(sys.argv[1]); steps = [tuple(int(t) for t in s.split(":")) for s in sys.argv[2].split(",")]
look = lambda i, j: any(i <= K and j > F for K, F in steps)
def sat(n):
    S, a, o = build(n, look); r = S.solve(); S.delete(); return r
lo = max(F for K, F in steps); hi = nmax
if sat(hi):
    print(f"steps={steps}: SAT at n={hi}"); sys.exit()
while hi - lo > 1:
    mid = (lo + hi) // 2
    if sat(mid): lo = mid
    else: hi = mid
print(f"steps={steps}: largest SAT n={lo}, first UNSAT n={hi}", flush=True)
