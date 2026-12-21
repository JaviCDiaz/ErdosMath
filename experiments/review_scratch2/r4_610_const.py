"""Round 4: Cor 6.10 (a),(b) with m=1 at the stated constants (D=1, Z=16*8=128), via UNSAT sub-instances.
Full instance (a): X={1,2}, Y0=[y,y+127], J=[2y-2, 3(y+127)-2] (one interval containing 2u-a and 3u-2a).
Full instance (b): X={1,2}, Y0=[y,y+127], J2=2Y0-X=[2y-2,2(y+127)-1], J=[3y-4, 4(y+127)-3] (contains 3u-2a and 4u-2a-a').
Sub-instance: keep only the first z elements of Y0 and the corresponding initial parts; forced pairs are a subset."""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class, check_class
y=int(sys.argv[1]); z=int(sys.argv[2]); X=[1,2]; Zc=128
Y0=list(range(y,y+Zc)); Ys=Y0[:z]
# (a)
J=list(range(2*y-2, 3*(y+Zc-1)-2+1))
assert max(Y0)<min(J) and all(2*u-a in set(J) and 3*u-2*a in set(J) for u in Y0 for a in X) and len(J)>=Zc
Js=[x for x in J if x<=3*max(Ys)-2]
S=X+Ys+Js; Xs=set(X); Yset=set(Ys); look=lambda p,q: p in Xs and q in Yset
t=time.time(); r=solve_class(S,look)
print(f"(a) full: Y0=[{Y0[0]},{Y0[-1]}] J=[{J[0]},{J[-1]}] |S*|={2+len(Y0)+len(J)}; sub: Y'=[{Ys[0]},{Ys[-1]}] J'=[{Js[0]},{Js[-1]}] |S'|={len(S)} orderable(sub)={r is not None} {time.time()-t:.1f}s",flush=True)
# (b)
J2=list(range(2*y-2, 2*(y+Zc-1)-1+1)); J=list(range(3*y-4, 4*(y+Zc-1)-3+1))
assert max(Y0)<min(J2) and max(J2)<min(J), "need disjoint pieces"
assert all(2*u-a in set(J2) and 3*u-2*a in set(J) and 4*u-2*a-a1 in set(J) for u in Y0 for a in X for a1 in X)
J2s=[x for x in J2 if x<=2*max(Ys)-1]; Js=[x for x in J if x<=4*max(Ys)-3]
S=X+Ys+J2s+Js; late=set(Ys)|set(J2s); look=lambda p,q: p in Xs and q in late
t=time.time(); r=solve_class(S,look)
print(f"(b) full: Y0=[{Y0[0]},{Y0[-1]}] J2=[{J2[0]},{J2[-1]}] J=[{J[0]},{J[-1]}] |S*|={2+len(Y0)+len(J2)+len(J)}; sub: Y'=[{Ys[0]},{Ys[-1]}] J2'=[{J2s[0]},{J2s[-1]}] J'=[{Js[0]},{Js[-1]}] |S'|={len(S)} orderable(sub)={r is not None} {time.time()-t:.1f}s",flush=True)
