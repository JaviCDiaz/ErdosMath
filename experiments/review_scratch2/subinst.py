"""Sub-instances of the at-constants m=2 instance  S* = {1,2,3,4} u [245,484] u [486,1205], forced x<y (x in X, y in [245,484]).
Shape(e,z,b): {1,2,3,4} u [e-z+1, e] u [e+2, b], forced x before y for y in [e-z+1,e].
For e=484, z<=240, b<=1205 this is a subset of S* with a subset of its forced pairs, so UNSAT here => S* not orderable.
usage: python subinst.py e z [b] [lazy]"""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class, check_class
from lazy import solve_lazy, check
e, z = int(sys.argv[1]), int(sys.argv[2])
b = int(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3]!="-" else 2*e-1
X=[1,2,3,4]; Y=list(range(e-z+1,e+1)); I2=list(range(e+2,b+1))
S=X+Y+I2; forced=[(x,y) for x in X for y in Y]; fs=set(forced)
t=time.time()
if len(sys.argv)>4 and sys.argv[4]=="lazy":
    r=solve_lazy(S,forced,verbose=True)
else:
    r=solve_class(S,lambda u,v:(u,v) in fs)
if r is not None: check(r,S,forced)
print(f"e={e} z={z} b={b} |S|={len(S)} orderable={r is not None} {time.time()-t:.1f}s",flush=True)
