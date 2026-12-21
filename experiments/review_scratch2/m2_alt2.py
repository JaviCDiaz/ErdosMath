"""m=2 family using ONLY the second alternative of (ii) ("I^1 reaches up").
X={1,2,3,4}; I1=[5,b], b=g+3Z+3+extra1; U1=top Z of I1; Y=top Z of I1; gap g; I2=[b+g+1, 2b-1]; V2=bottom Z of I2.
Checks hypotheses programmatically.  usage: python m2_alt2.py Z g extra1 [wsub]   (wsub: keep only top wsub elements of I1 -> sub-instance)"""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class
from lazy import check
Z,g,extra1 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
X=[1,2,3,4]; a=5; b=g+3*Z+3+extra1
I1=list(range(a,b+1)); Y=I1[-Z:]; U1=I1[-Z:]; I2=list(range(b+g+1,2*b)); V2=I2[:Z]
alt1 = any(False for _ in ())  # placeholder
best_alt1 = 2*max(V2)-min(U1) <= max(I2)          # best possible choice for alternative 1
alt2 = 2*min(U1)-max(V2) >= min(I1)
iii = len(Y)>=Z and max(X)<min(Y) and {x%4 for x in X}=={0,1,2,3} and all(I2[0]<=2*y-x<=I2[-1] for y in Y for x in X)
lens = len(I1)>=Z and len(I2)>=Z and len(V2)>=Z
S1 = I1 if len(sys.argv)<=4 else I1[-int(sys.argv[4]):]
S=X+S1+I2; forced=[(x,y) for x in X for y in Y if y in set(S1)]; fs=set(forced)
t=time.time(); r=solve_class(S,lambda u,v:(u,v) in fs)
if r is not None: check(r,S,forced)
print(f"Z={Z} g={g} I1=[{a},{b}] I2=[{I2[0]},{I2[-1]}] lens={lens} alt1(best)={best_alt1} alt2={alt2} (iii)={iii} consts={Z>=240} kept_I1={len(S1)} |S|={len(S)} orderable={r is not None} {time.time()-t:.1f}s",flush=True)
