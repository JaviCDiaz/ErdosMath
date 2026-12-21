"""Perturbed dyadic layers with separate early thresholds.
usage: python pd.py n  w-list  e-list [--show]
 xi_0=1, xi_{k+1}=2 xi_k - w_k ; colour(L_k)=k mod 2 ; forced: x precedes y if x<=e_j, x<xi_j<=y, same class.
 lists are comma separated; last value repeats."""
import sys, time
from sat_fixed import solve_class, check_class, layers
n = int(sys.argv[1]); w = [int(t) for t in sys.argv[2].split(",")]; e = [int(t) for t in sys.argv[3].split(",")]
xi = layers(n, w)
print("xi:", xi)
col = {}
for k in range(len(xi) - 1):
    for v in range(xi[k], min(xi[k + 1], n + 1)):
        col[v] = k % 2
ek = lambda j: e[j] if j < len(e) else e[-1]
def look(x, y):
    if x >= y: return False
    for j in range(len(xi) - 1):
        if x <= ek(j) and x < xi[j] <= y: return True
    return False
for c in (0, 1):
    S = [v for v in range(1, n + 1) if col[v] == c]
    t = time.time(); order = solve_class(S, look)
    print(f"class {c}: size={len(S)} sat={order is not None} time={time.time()-t:.1f}s", flush=True)
    if order:
        check_class(order, look)
        if "--show" in sys.argv: print("  order:", order)
