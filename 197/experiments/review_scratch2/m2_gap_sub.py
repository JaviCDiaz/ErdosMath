"""Sub-instances of the at-constants (Z=240, D=2, m=2) gap instance G(g):
  S* = {1,2,3,4} u I1 u I2,  I1=Y=[P,P+239], P=g+244, I2=[P+240+g, P+2g+958], forced x before y (x in X, y in I1).
  (hypotheses of Thm 6.3 all hold: checked below.)
Sub-instance: keep X, the top z elements of I1, and I2 cut at b.  UNSAT sub-instance => S* not orderable.
usage: python m2_gap_sub.py g z b|full"""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class
from lazy import check
g, z = int(sys.argv[1]), int(sys.argv[2])
Z=240; P=g+Z+4
X=[1,2,3,4]; I1=list(range(P,P+Z)); I2=list(range(P+Z+g, P+2*g+4*Z-2+1)); V2=I2[:Z]
assert len(I1)>=Z and len(I2)>=Z and I1[-1]<I2[0] and I2[0]-I1[-1]-1==g
assert 2*max(V2)-min(I1)<=max(I2)                       # (ii), first alternative, U1=I1
assert max(X)<min(I1) and {x%4 for x in X}=={0,1,2,3} and all(I2[0]<=2*y-x<=I2[-1] for y in I1 for x in X)  # (iii)
assert Z>=15*4**2 and 2**2>=2*2
b = I2[-1] if sys.argv[3]=="full" else int(sys.argv[3]); assert b<=I2[-1]
Ysub=I1[-z:]; I2sub=[v for v in I2 if v<=b]
S=X+Ysub+I2sub; forced=[(x,y) for x in X for y in Ysub]; fs=set(forced)
print(f"G({g}): I1=[{I1[0]},{I1[-1]}] I2=[{I2[0]},{I2[-1]}] |S*|={4+len(I1)+len(I2)}; sub: Y'=[{Ysub[0]},{Ysub[-1]}] I2'=[{I2sub[0]},{I2sub[-1]}] |S'|={len(S)}",flush=True)
t=time.time(); r=solve_class(S,lambda u,v:(u,v) in fs)
if r is not None: check(r,S,forced)
print(f"   orderable(sub)={r is not None} {time.time()-t:.1f}s",flush=True)
