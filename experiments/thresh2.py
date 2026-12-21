import sys, time
from sat_ratio import build, decode, check
cn, cd, lo, hi = (int(t) for t in sys.argv[1:5])   # SAT known at lo, UNSAT known at hi
while hi - lo > 1:
    mid = (lo + hi) // 2
    t = time.time(); S, a, o = build(mid, cn, cd); r = S.solve()
    if r:
        col, orders = decode(mid, S.get_model(), a, o); check(mid, col, orders, cn, cd)
        open(f"witness_{cn}_{cd}_{mid}.txt", "w").write(col + "\n" + repr(orders) + "\n")
    S.delete()
    print(f"  n={mid} sat={r} {time.time()-t:.1f}s", flush=True)
    if r: lo = mid
    else: hi = mid
print(f"c={cn}/{cd}: largest SAT n={lo}, first UNSAT n={hi}", flush=True)
