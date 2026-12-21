"""m=2 family with a real gap.  X={1,2,3,4}; I1=Y=U1=[P,P+Z-1]; gap of g missing integers; I2=[P+Z+g, T].
P = g+Z+4 (so 2Y-X starts exactly at min I2).  T = P+2g+4Z-2+slack  (slack=0 <=> first alternative of (ii) holds with equality,
V2 = bottom Z of I2).  Hypotheses of Thm 6.3 hold iff slack>=0 (and constants iff Z>=240).
usage: python m2_gap.py Z g slack [lazy]"""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class
from lazy import solve_lazy, check
Z,g,slack = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
P = g+Z+4
X=[1,2,3,4]; I1=list(range(P,P+Z)); lo2=P+Z+g; T=P+2*g+4*Z-2+slack
T=max(T, 2*(P+Z-1)-1)   # keep 2Y-X inside I2
I2=list(range(lo2,T+1)); V2=I2[:Z]
ii = len(V2)>=Z and 2*max(V2)-min(I1)<=max(I2)
iii = all(I2[0]<=2*y-x<=I2[-1] for y in I1 for x in X) and {x%4 for x in X}=={0,1,2,3} and max(X)<min(I1)
S=X+I1+I2; forced=[(x,y) for x in X for y in I1]; fs=set(forced)
t=time.time()
if len(sys.argv)>4 and sys.argv[4]=="lazy": r=solve_lazy(S,forced)
else: r=solve_class(S,lambda u,v:(u,v) in fs)
if r is not None: check(r,S,forced)
print(f"Z={Z} g={g} slack={slack} I1=[{I1[0]},{I1[-1]}] I2=[{I2[0]},{I2[-1]}] |I2|={len(I2)} (ii)={ii} (iii)={iii} lens>=Z={len(I2)>=Z} consts={Z>=240} |S|={len(S)} orderable={r is not None} {time.time()-t:.1f}s",flush=True)
