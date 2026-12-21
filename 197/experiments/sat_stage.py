"""Stage scheme with free colouring: cuts K_1<K_2<...; u precedes v whenever stage(u)<stage(v)
(stage i = (K_{i-1}, K_i]).  usage: python sat_stage.py n K1,K2,... [--show]"""
import sys, time, bisect
from sat_w import build, check
from sat_ratio import decode
n = int(sys.argv[1]); cuts = [int(t) for t in sys.argv[2].split(",")]
stage = lambda v: bisect.bisect_left(cuts, v)
look = lambda i, j: stage(i) < stage(j)
t = time.time(); S, a, o = build(n, look); r = S.solve()
print(f"cuts={cuts} n={n} sat={r} time={time.time()-t:.1f}s", flush=True)
if r:
    col, orders = decode(n, S.get_model(), a, o); check(n, col, orders, look)
    print(col)
    if "--show" in sys.argv: print("A:", orders["A"]); print("B:", orders["B"])
