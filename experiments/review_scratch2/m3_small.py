"""Reduced-scale m=3 chain (qualitative check, NOT at the theorem's constants).
X={1,2,3,4}; I1=Y=[P,P+19]; gap g; I2 of length L2; gap g; I3=[2P-9, 2P+42] (52 long, contains 2Y-X).
Link 1 can only work through 'I2 reaches down', link 2 only through 'I2 reaches up' (I1, I3 shorter than the gaps).
usage: python m3_small.py g L2"""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class
from lazy import check
g, L2 = int(sys.argv[1]), int(sys.argv[2])
P = L2 + 2*g + 29
X=[1,2,3,4]; I1=list(range(P,P+20)); I2=list(range(P+20+g, P+20+g+L2)); I3=list(range(2*P-9, 2*P+43))
assert I2[-1]+g+1==I3[0] and all(I3[0]<=2*y-x<=I3[-1] for y in I1 for x in X)
S=X+I1+I2+I3; forced=[(x,y) for x in X for y in I1]; fs=set(forced)
t=time.time(); r=solve_class(S,lambda u,v:(u,v) in fs)
if r is not None: check(r,S,forced)
print(f"g={g} |I1|=20 |I2|={L2} |I3|={len(I3)} I1=[{I1[0]},{I1[-1]}] I2=[{I2[0]},{I2[-1]}] I3=[{I3[0]},{I3[-1]}] |S|={len(S)} orderable={r is not None} {time.time()-t:.1f}s",flush=True)
