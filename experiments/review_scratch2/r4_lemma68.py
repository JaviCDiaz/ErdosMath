"""Round 4: test Lemma 6.8 (all four link types, both columns of the witness table) on SAT-generated 3-AP-free orders.
For each type build U<V and L (D=2, |L|>=60) satisfying the definition for ALL t in U, v in V; S = U u V u L (+ a few extra points).
Bad(L): valid choice per Lemma 6.1 (eps = child of first element of block, Exc = elements of that child after the first of the other).
Check: for all t,v with res(t)!=res(v) and g(t,v) not in Bad(L):  (t before v) <=> res(t) <_L res(v).
Also counts how often the conclusion FAILS when g is in Bad(L) (to see that the witness condition is the relevant one)."""
import sys, random, itertools
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class, check_class
D=2; N=2**D
def setup(typ):
    U=list(range(100,112)); V=list(range(130,142))
    if typ=="alpha": pts=[v for v in V]+[2*v-t for t in U for v in V]
    if typ=="beta":  pts=[t for t in U]+[2*t-v for t in U for v in V]
    if typ=="gamma": pts=[2*v-t for t in U for v in V]+[3*v-2*t for t in U for v in V]
    if typ=="delta": pts=[2*t-v for t in U for v in V]+[3*t-2*v for t in U for v in V]
    lo,hi=min(pts),max(pts)
    while hi-lo+1<15*N+8: hi+=1
    L=list(range(lo,hi+1))
    return U,V,L
def witness(typ,t,v,tlt):
    return {"alpha":(2*v-t, v),"beta":(t,2*t-v),"gamma":(2*v-t,3*v-2*t),"delta":(3*t-2*v,2*t-v)}[typ][0 if tlt else 1]
random.seed(int(sys.argv[1])); nsamp=int(sys.argv[2])
for typ in ("alpha","beta","gamma","delta"):
    U,V,L=setup(typ); Lset=set(L)
    S=sorted(set(U)|set(V)|Lset)
    # definition of link
    for t in U:
        for v in V:
            if typ=="alpha": assert v in Lset and 2*v-t in Lset
            if typ=="beta": assert t in Lset and 2*t-v in Lset
            if typ=="gamma": assert 2*v-t in Lset and 3*v-2*t in Lset
            if typ=="delta": assert 2*t-v in Lset and 3*t-2*v in Lset
    done=0; checks=0; col=[0,0]; maxexc=0; badfail=0; badtot=0; tries=0
    while done<nsamp:
        tries+=1
        pairs=set()
        for _ in range(random.choice([0,1,2,3,5,8])):
            a,b=random.sample(S,2)
            if (b,a) not in pairs: pairs.add((a,b))
        look=lambda a,b:(a,b) in pairs
        order=solve_class(S,look)
        if order is None: continue
        check_class(order,look); done+=1
        pos={x:i for i,x in enumerate(order)}
        early={}; Bad=set()
        for i in range(D):
            for r in range(2**i):
                Q=[x for x in L if x%(2**i)==r]; assert len(Q)>=14
                first=min(Q,key=lambda x:pos[x]); ec=first%(2**(i+1))
                child=[x for x in Q if x%(2**(i+1))==ec]; other=[x for x in Q if x%(2**(i+1))!=ec]
                fo=min(pos[x] for x in other); exc=[x for x in child if pos[x]>fo]
                assert len(exc)<=7; maxexc=max(maxexc,len(exc)); early[(r,i)]=ec; Bad|=set(exc)
        def less(p,q):
            i=0
            while (p-q)%(2**(i+1))==0: i+=1
            return early[(p%(2**i),i)]==p%(2**(i+1))
        for t in U:
            for v in V:
                if t%N==v%N: continue
                tlt=less(t%N,v%N); g=witness(typ,t,v,tlt); assert g in Lset
                ok = (pos[t]<pos[v])==tlt
                if g in Bad:
                    badtot+=1; badfail+= (not ok)
                else:
                    assert ok,(typ,t,v,g,order); checks+=1; col[0 if tlt else 1]+=1
    print(f"{typ}: U=[{U[0]},{U[-1]}] V=[{V[0]},{V[-1]}] L=[{L[0]},{L[-1]}] |S|={len(S)} samples={done} (tries {tries}) max|Exc|={maxexc} "
          f"checks passed={checks} (col1 {col[0]}, col2 {col[1]}); with g in Bad: {badtot} cases, conclusion false in {badfail}",flush=True)
