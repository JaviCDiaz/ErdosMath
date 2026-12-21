"""Round 2: the instances cited in the SAT paragraph (a): S={1,2} u [a,2a+117], Y=[a,a+59], 1,2 before all of Y."""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class, check_class
for a in (100, 200, 333):
    X=[1,2]; Y=list(range(a,a+60)); I=list(range(a,2*a+118))
    assert all(I[0]<=2*y-x<=I[-1] for y in Y for x in X) and max(X)<min(Y) and len(Y)>=60
    assert 2*max(Y)-min(X)==I[-1]
    Xs=set(X); Ys=set(Y); look=lambda u,v: u in Xs and v in Ys
    t=time.time(); r=solve_class(X+I,look)
    if r is not None: check_class(r,look)
    print(f"a={a} |S|={len(I)+2} orderable={r is not None} {time.time()-t:.1f}s",flush=True)
