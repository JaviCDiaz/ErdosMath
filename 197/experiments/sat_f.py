"""Lookahead model with a general lookahead function f: u precedes v whenever v > f(u) (same class).
usage: python sat_f.py n "<python expr in u>"   e.g.  python sat_f.py 200 "u*u" """
import sys, time
from sat_w import build, check
from sat_ratio import decode
n = int(sys.argv[1]); expr = sys.argv[2]
f = eval("lambda u: " + expr)
look = lambda i, j: j > f(i)
t = time.time()
S, a, o = build(n, look)
r = S.solve()
print(f"f(u)={expr} n={n} sat={r} time={time.time()-t:.1f}s", flush=True)
if r:
    col, orders = decode(n, S.get_model(), a, o)
    check(n, col, orders, look)
    print(col); print("A:", orders["A"]); print("B:", orders["B"])
