"""Sanity check of the chain theorem on geometric run colourings chi(n) = floor(log_rho n) mod 2.
For each class S (restricted to [1,n]) ask for a 3-AP-free linear order in which every element <= E
precedes every element >= F.  (A genuine solution would give such orders for suitable E << F.)
usage: python geo_runs.py rho n E F"""
import sys, math, time
from sat_fixed import solve_class, check_class
rho, n, E, F = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
layer = lambda v: int(math.floor(math.log(v) / math.log(rho) + 1e-12))
look = lambda u, v: u <= E and v >= F
bounds = sorted(set(min(v for v in range(1, n + 1) if layer(v) == k) for k in set(layer(v) for v in range(1, n + 1))))
print("rho", rho, "run starts:", bounds)
for c in (0, 1):
    S = [v for v in range(1, n + 1) if layer(v) % 2 == c]
    t = time.time(); r = solve_class(S, look)
    if r is not None: check_class(r, look)
    print(f"  class {c}: |S|={len(S)} orderable={r is not None} {time.time()-t:.1f}s", flush=True)
