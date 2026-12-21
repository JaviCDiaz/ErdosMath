import sys, time
from sat_ratio import build
name = sys.argv[1]; n = int(sys.argv[2])
t = time.time(); S, a, o = build(n, 3, 1, None, name); r = S.solve(); S.delete()
print(f"{name}: n={n} c=3/1 sat={r} {time.time()-t:.1f}s", flush=True)
