"""End-to-end test of the definitions in 'Datos de un intervalo' and Lemma 6.2 on SAT-generated 3-AP-free orders.
S=[1,n]; I=[lo,hi] with |I|>=15*2^D.  For each sample order: build early children / Exc (minimal choice with eps = child of first element),
assert |Exc|<=7, build <_I, and check (A),(B1),(B2) exhaustively."""
import sys, random, itertools
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))
from sat_fixed import solve_class, check_class
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 0)
n, lo, hi, D = 200, 41, 160, 3
N = 2**D
S = list(range(1,n+1)); I = list(range(lo,hi+1)); Iset=set(I)
assert len(I) >= 15*N
nsamp=0; maxexc=0; cntA=cntB1=cntB2=0
while nsamp < int(sys.argv[2]) if len(sys.argv)>2 else 10:
    pairs=set()
    for _ in range(random.choice([1,2,3,4])):
        u,v=random.sample(S,2); pairs.add((u,v))
    look=lambda u,v:(u,v) in pairs
    order=solve_class(S,look)
    if order is None: continue
    check_class(order,look); nsamp+=1
    pos={v:i for i,v in enumerate(order)}
    early={}; Bad=set()
    for i in range(D):
        for r in range(2**i):
            Q=[v for v in I if v%(2**i)==r]
            assert len(Q)>=14
            first=min(Q,key=lambda v:pos[v]); ec=first%(2**(i+1))
            child=[v for v in Q if v%(2**(i+1))==ec]; other=[v for v in Q if v%(2**(i+1))!=ec]
            fo=min(pos[v] for v in other)
            exc=[v for v in child if pos[v]>fo]
            assert len(exc)<=7,(i,r,len(exc)); maxexc=max(maxexc,len(exc))
            early[(r,i)]=ec; Bad|=set(exc)
    assert len(Bad)<=7*(N-1)
    def less(p,q):   # p <_I q for residues mod N
        assert p!=q
        i=0
        while (p-q)%(2**(i+1))==0: i+=1
        return early[(p%(2**i),i)]==p%(2**(i+1))
    # linear order check
    for p,q,s in itertools.permutations(range(N),3):
        if less(p,q) and less(q,s): assert less(p,s)
    for p,q in itertools.combinations(range(N),2): assert less(p,q)!=less(q,p)
    for a in I:
        for b in I:
            if a%N!=b%N and less(a%N,b%N) and a not in Bad:
                assert pos[a]<pos[b]; cntA+=1
    for t in S:
        if t in Iset: continue
        for v in I:
            u=2*v-t
            if t%N==v%N or u not in Iset: continue
            if less(t%N,v%N) and u not in Bad: assert pos[t]<pos[v]; cntB1+=1
            if less(v%N,t%N) and v not in Bad: assert pos[v]<pos[t]; cntB2+=1
print(f"samples={nsamp} max|Exc|={maxexc} checks: A={cntA} B1={cntB1} B2={cntB2}  all passed")
