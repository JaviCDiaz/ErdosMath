"""Round 6: Case B of Cor 6.4 / Cor 6.6b at the stated constants with m=1 (D=1, Z=60), X={128,129} (min X >= 2Z+2=122, K=129).
(inf)  rho=2, theta=0: run R=[512,1023]; Y=[512,571]; 2y-x in [2a-K, 2a-4]=[895,1020] inside R.   S'={128,129} u [512,1023], X before Y.
(sup)  a=400: Y=[340,399], 2y-x in [2a-2Z-K, 2a-2Z-4]=[551,676]; I=[340,676].                    S'={128,129} u [340,676], X before Y.
Both are sub-instances of any ordered set containing them, so UNSAT here => no valid list."""
import sys, time
sys.path.insert(0, r"E:\PROYECTOS\ERDOS_MATH\experiments")
from sat_fixed import solve_class, check_class
X=[128,129]; Z=60; K=max(X); assert min(X)>=2*Z+2
for name,a,Y,I in (("inf",512,list(range(512,572)),list(range(512,1024))), ("sup",400,list(range(340,400)),list(range(340,677)))):
    lo=min(2*y-x for y in Y for x in X); hi=max(2*y-x for y in Y for x in X)
    exp=(2*a-K,2*a-4) if name=="inf" else (2*a-2*Z-K,2*a-2*Z-4)
    assert exp[0]<=lo and hi<=exp[1] and I[0]<=lo and hi<=I[-1] and a>K+Z and max(X)<min(Y), (lo,hi,exp)
    Xs=set(X); Ys=set(Y); look=lambda p,q: p in Xs and q in Ys
    t=time.time(); r=solve_class(X+I,look)
    if r is not None: check_class(r,look)
    print(f"({name}) a={a} Y=[{Y[0]},{Y[-1]}] 2Y-X=[{lo},{hi}] I=[{I[0]},{I[-1]}] |S'|={len(I)+2} orderable={r is not None} {time.time()-t:.1f}s",flush=True)
