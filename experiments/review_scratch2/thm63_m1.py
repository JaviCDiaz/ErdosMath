"""Referee test of Theorem 6.3 with m=1, D=1, Z=60 (stated constants).
S = X u I, X has both parities, max X < min Y, Y interval of length Z in I, 2Y-X in I, x before y for x in X, y in Y.
Theorem => no 3-AP-free order.  usage: python thm63_m1.py  (runs a list of instances)"""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class, check_class

def run(X, Y, I, extra=(), label=""):
    X=sorted(X); Y=list(Y); I=list(I)
    Z=60
    S = sorted(set(X)|set(I)|set(extra))
    Sset=set(S)
    # hypothesis checks
    assert I==list(range(I[0],I[-1]+1)) and len(I)>=Z
    assert Y==list(range(Y[0],Y[-1]+1)) and len(Y)>=Z and set(Y)<=set(I)
    assert max(X)<min(Y) and {x%2 for x in X}=={0,1}
    assert all(I[0]<=2*y-x<=I[-1] for y in Y for x in X)
    Xs=set(X); Ys=set(Y)
    look=lambda u,v: u in Xs and v in Ys
    t=time.time(); r=solve_class(S,look)
    if r is not None: check_class(r,look)
    print(f"{label}: X={X} Y=[{Y[0]},{Y[-1]}] I=[{I[0]},{I[-1]}] extra={len(extra)} |S|={len(S)} orderable={r is not None} {time.time()-t:.1f}s",flush=True)
    return r

Z=60
# 1. X={1,2}, P=3: S=[1,123]
run({1,2}, range(3,63), range(3,2*62-1+1), label="A P=3")
# 2. X={1,2}, P=50
P=50; run({1,2}, range(P,P+Z), range(P,2*(P+Z-1)-1+1), label="B P=50")
# 3. X far below and non adjacent, X={1,4}
P=40; run({1,4}, range(P,P+Z), range(P,2*(P+Z-1)-1+1), label="C X={1,4}")
# 4. X inside I, just below Y
P=30; run({P,P+1}, range(P+2,P+2+Z), range(P,2*(P+2+Z-1)-P+1), label="D X in I")
# 5. Y at the top-most possible position: I=[a,b], Y=[b',...] with 2maxY - minX = b ; I extends far below
P=70; run({1,2}, range(P,P+Z), range(20,2*(P+Z-1)-1+1), label="E I extends below")
# 6. larger X, with extra elements of S outside (gaps) 
P=45; run({1,2,5,8}, range(P,P+Z), range(P,2*(P+Z-1)-1+1), extra=[10,12,14,20,300,301,305,400], label="F extras")
# 7. negative control: Y shortened to violate nothing but drop precedence -> should be orderable
