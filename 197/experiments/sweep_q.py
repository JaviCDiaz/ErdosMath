import sys, bisect
from twocol import *
from sweep_heights import make_key
n = int(sys.argv[1])
for q, K1, rho in ((8,4,1.25),(8,8,1.25),(16,4,1.25),(16,8,1.25),(16,4,1.15),(32,4,1.12),(32,4,1.08),(64,4,1.05)):
    cuts = []; k = float(K1)
    while k <= n:
        if not cuts or int(k) > cuts[-1]: cuts.append(int(k))
        k *= rho
    key = make_key(cuts, q)
    lo, hi = first_unsat(lambda m: key, n)
    ncut = bisect.bisect_right(cuts, lo)
    print(f"q={q} K1={K1} rho={rho}: largest 2-colourable n={lo}" + ("" if hi else " (>=nmax)") + f"; cuts below: {ncut} (a={ncut/q:.2f}); total cuts {len(cuts)} (a_max={len(cuts)/q:.2f})", flush=True)
