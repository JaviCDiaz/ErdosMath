"""Separate keys per class: kA = (stageA(v), sA*phi(v)), kB = (stageB(v), sB*phi(v)); staggered geometric cuts."""
import sys, bisect
from twocol2 import *
n = int(sys.argv[1])
def mk(cuts, s):
    return lambda v: (bisect.bisect_left(cuts, v), s * phi_int(v))
def geo(K, r, off, n):
    out = []; k = K * r ** off
    while k <= n: out.append(int(round(k))); k *= r * r
    return out
for K in (4, 8, 16):
    for r in (1.5, 2, 3, 4):
        cA = geo(K, r, 0, n); cB = geo(K, r, 1, n)
        for sA, sB in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            lo, hi = first_unsat2(mk(cA, sA), mk(cB, sB), n)
            print(f"K={K} r={r} sA={sA:+d} sB={sB:+d} cutsA={cA[:4]}.. cutsB={cB[:4]}..: largest OK n={lo}" + ("" if hi else " (>=nmax)"), flush=True)
