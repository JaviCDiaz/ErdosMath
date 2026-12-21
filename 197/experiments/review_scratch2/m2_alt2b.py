"""m=2 family, second alternative of (ii) only.  X={1,2,3,4}; I1=[a,b]; Y=U1=top Z of I1; gap g; I2=[b+g+1, 2b-1]; V2=bottom Z of I2.
usage: python m2_alt2b.py Z g a b [keep]   (keep = only top `keep` elements of I1 and I2 cut ... -> sub-instance)"""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class
from lazy import check
Z,g,a,b = (int(t) for t in sys.argv[1:5])
X=[1,2,3,4]
I1=list(range(a,b+1)); Y=I1[-Z:]; U1=I1[-Z:]; I2=list(range(b+g+1,2*b)); V2=I2[:Z]
alt1 = len(V2)>=Z and len(U1)>=Z and 2*max(V2)-min(U1) <= max(I2)
alt2 = len(V2)>=Z and len(U1)>=Z and 2*min(U1)-max(V2) >= min(I1)
iii = len(Y)>=Z and max(X)<min(Y) and {x%4 for x in X}=={0,1,2,3} and all(I2[0]<=2*y-x<=I2[-1] for y in Y for x in X)
lens = len(I1)>=Z and len(I2)>=Z
S1 = I1 if len(sys.argv)<=5 else I1[-int(sys.argv[5]):]
S=X+S1+I2; forced=[(x,y) for x in X for y in Y if y in set(S1)]; fs=set(forced)
t=time.time(); r=solve_class(S,lambda u,v:(u,v) in fs)
if r is not None: check(r,S,forced)
print(f"Z={Z} g={g} I1=[{a},{b}] I2=[{I2[0]},{I2[-1]}] lens={lens} alt1={alt1} alt2={alt2} (iii)={iii} consts={Z>=240} kept_I1={len(S1)} |S|={len(S)} orderable={r is not None} {time.time()-t:.1f}s",flush=True)
