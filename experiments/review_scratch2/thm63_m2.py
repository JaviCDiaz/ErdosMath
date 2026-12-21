"""Referee test of Theorem 6.3 with m=2 (D=2 needs Z>=240).  Instance family, scale Z:
X={1,2,3,4}; I1=Y=U1=[P,P+Z-1]; one missing integer; I2=[P+Z+1, T]; V2 = bottom Z of I2;
alternative 1 of (ii): 2 max V2 - min U1 <= max I2.   usage: python thm63_m2.py Z [P] [T] [eager]"""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from lazy import solve_lazy, check
Z = int(sys.argv[1])
P = int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2]!="-" else Z+5
X = [1,2,3,4]
I1 = list(range(P, P+Z)); Y = I1; U1 = I1
lo2 = P+Z+1
V2 = list(range(lo2, lo2+Z))
Tmin = max(2*max(V2)-min(U1), 2*max(Y)-min(X))
T = int(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3]!="-" else Tmin
I2 = list(range(lo2, T+1))
# hypotheses of Theorem 6.3 (m=2):
hyp = dict(
  i_len = len(I1)>=Z and len(I2)>=Z and max(I1)<min(I2),
  ii = set(U1)<=set(I1) and set(V2)<=set(I2) and len(U1)>=Z and len(V2)>=Z and 2*max(V2)-min(U1)<=max(I2),
  iii = len(Y)>=Z and max(X)<min(Y) and {x%4 for x in X}=={0,1,2,3} and all(min(I2)<=2*y-x<=max(I2) for y in Y for x in X),
  consts = Z>=15*4**2)
print("Z",Z,"P",P,"I1",(I1[0],I1[-1]),"I2",(I2[0],I2[-1]),"hyp",hyp, flush=True)
S = sorted(set(X)|set(I1)|set(I2))
forced = [(x,y) for x in X for y in Y]
t=time.time()
if len(sys.argv)>4 and sys.argv[4]=="eager":
    from sat_fixed import solve_class
    fs=set(forced); r = solve_class(S, lambda u,v:(u,v) in fs)
else:
    r = solve_lazy(S, forced, verbose=True)
if r is not None: check(r,S,forced)
print(f"|S|={len(S)} orderable={r is not None} all_hyp={all(hyp.values())} {time.time()-t:.1f}s", flush=True)
