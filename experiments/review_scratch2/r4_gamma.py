"""Round 4: reduced-scale test of Theorem 6.9 / Cor 6.10(a) with a type-(gamma) link only.
X={1,2,3,4} forced before Y0 ONLY.  Y0=[y,y+l-1];  J2 = 2Y0-X exactly (plays J_m);  J1 = [3y-8, 3(y+l-1)-2+e] (contains 3Y0-2X, plays J_1).
gamma link (U,V,L): U = top du elements of J2, V = top e elements of J1 (above 3Y0-2X), L = [min(2V-U), max(3V-2U)] cut by `Lcut`.
With L complete the configuration of 6.10(a) (m=2, link gamma) is present (at reduced scale).  Controls: no L; L truncated.
usage: python r4_gamma.py y l e du mode   mode in full|none|low|high|shift"""
import sys, time
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class, check_class
y,l,e,du = (int(t) for t in sys.argv[1:5]); mode=sys.argv[5]
X=[1,2,3,4]; Y0=list(range(y,y+l))
J2=list(range(2*y-4, 2*(y+l-1)-1+1))
J1=list(range(3*y-8, 3*(y+l-1)-2+e+1))
U=J2[-du:]; V=J1[-e:]
A=[2*v-t for t in U for v in V]; B=[3*v-2*t for t in U for v in V]
Lfull=list(range(min(A),max(B)+1))
if mode=="full": L=Lfull
elif mode=="none": L=[]
elif mode=="low": L=list(range(min(A),max(A)+1))          # only the 2v-t part
elif mode=="high": L=list(range(min(B),max(B)+1))         # only the 3v-2t part
elif mode=="shift": L=[x+ (max(B)-min(A))//2 for x in Lfull]   # same length, displaced upward: no gamma link
S=sorted(set(X+Y0+J2+J1+L)); Sset=set(S)
assert max(J2)<min(J1) and (not L or max(J1)<min(L))
gap=min(J1)-max(J2)-1
info=dict(ok2=all(2*u-a in set(J2) for u in Y0 for a in X), ok3=all(3*u-2*a in set(J1) for u in Y0 for a in X),
          no_alpha_beta = gap>=max(len(J1),len(J2)),
          gamma_link = bool(L) and all(2*v-t in set(L) and 3*v-2*t in set(L) for t in U for v in V),
          s_in_S = any(4*u-3*a in Sset for u in Y0 for a in X))
Xs=set(X); Ys=set(Y0); look=lambda p,q: p in Xs and q in Ys
t0=time.time(); r=solve_class(S,look)
if r is not None: check_class(r,look)
print(f"{mode}: Y0=[{Y0[0]},{Y0[-1]}] J2=[{J2[0]},{J2[-1]}]({len(J2)}) J1=[{J1[0]},{J1[-1]}]({len(J1)}) gap={gap} U=[{U[0]},{U[-1]}] V=[{V[0]},{V[-1]}] "
      f"L={'['+str(L[0])+','+str(L[-1])+']('+str(len(L))+')' if L else '-'} {info} |S|={len(S)} orderable={r is not None} {time.time()-t0:.1f}s",flush=True)
