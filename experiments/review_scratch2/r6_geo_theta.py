"""Round 6: geometric run colourings with a phase: chi(n) = parity of floor(log_rho n - theta), rho = 2^(1/q).
For each class restricted to [1,n]: is there a 3-AP-free order with all elements <= E before all elements >= F ?
usage: python r6_geo_theta.py q theta n E F"""
import sys, math, time
sys.path.insert(0, r"E:\PROYECTOS\ERDOS_MATH\experiments")
from sat_fixed import solve_class, check_class
q, theta, n, E, F = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
layer = lambda v: math.floor(q*math.log2(v) - theta + 1e-12)
starts = sorted({min(v for v in range(1,n+1) if layer(v)==k) for k in {layer(v) for v in range(1,n+1)}})
print(f"rho=2^(1/{q}) theta={theta} run starts: {starts}")
look = lambda u,v: u<=E and v>=F
for c in (0,1):
    S=[v for v in range(1,n+1) if layer(v)%2==c]
    t=time.time(); r=solve_class(S,look)
    if r is not None: check_class(r,look)
    print(f"  class {c}: |S|={len(S)} early={[v for v in S if v<=E][-6:]} orderable={r is not None} {time.time()-t:.1f}s",flush=True)
