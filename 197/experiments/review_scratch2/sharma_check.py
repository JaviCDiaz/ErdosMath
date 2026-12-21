"""Referee check of Sharma Cor 2.7.2 / Lemma 6.1.
For 3-free permutations of [n]: c(perm) = number of elements with the parity of the first entry
that come AFTER the first entry of the other parity.  Sharma's corollary <=> c <= 6 (start even, or n even),
c <= 7 (start odd, n odd).  Lemma 6.1 needs c <= 7 always.
SAT: is there a 3-free permutation with first entry of parity p0 and c >= k ?"""
import sys, itertools, time
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType

def build(n):
    vid = itertools.count(1)
    o = {}
    for i in range(1, n+1):
        for j in range(i+1, n+1):
            o[(i,j)] = next(vid)
    def before(a,b):
        return o[(a,b)] if a<b else -o[(b,a)]
    cl = []
    for x in range(1,n+1):
        for y in range(x+1,n+1):
            z = 2*y-x
            if z<=n:
                # y not between x and z:  (x<y) xor (y<z)
                cl.append([before(x,y), before(y,z)])
                cl.append([-before(x,y), -before(y,z)])
    for i in range(1,n+1):
        for j in range(i+1,n+1):
            for k in range(j+1,n+1):
                cl.append([-o[(i,j)], -o[(j,k)], o[(i,k)]])
                cl.append([o[(i,j)], o[(j,k)], -o[(i,k)]])
    return o, before, cl, next(vid)

def test(n, p0, k):
    o, before, cl, top = build(n)
    A = [v for v in range(1,n+1) if v%2==p0]
    B = [v for v in range(1,n+1) if v%2!=p0]
    if len(A) < k or not B: return None
    nv = top
    # first entry in A: selector f_a
    f = {}
    for a in A:
        f[a] = nv; nv += 1
        for b in B: cl.append([-f[a], before(a,b)])
    cl.append([f[a] for a in A])
    y = {}
    for a in A:
        y[a] = nv; nv += 1
        cl.append([-y[a]] + [before(b,a) for b in B])
    card = CardEnc.atleast(lits=[y[a] for a in A], bound=k, top_id=nv-1, encoding=EncType.seqcounter)
    s = Solver(name="cadical153", bootstrap_with=cl + card.clauses)
    r = s.solve()
    if not r: return None
    mod = set(l for l in s.get_model() if l>0)
    key = {v:0 for v in range(1,n+1)}
    for (i,j),v in o.items():
        if v in mod: key[j]+=1
        else: key[i]+=1
    return sorted(range(1,n+1), key=lambda v:key[v])

def is3free(perm):
    pos = {v:i for i,v in enumerate(perm)}
    n = len(perm)
    for x in perm:
        for y in perm:
            if x<y:
                z=2*y-x
                if z in pos and (pos[x]<pos[y]<pos[z] or pos[x]>pos[y]>pos[z]): return False
    return True

def cstat(perm):
    p0 = perm[0]%2
    i = next((i for i,v in enumerate(perm) if v%2!=p0), len(perm))
    return sum(1 for v in perm[i:] if v%2==p0)

if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    ks = [int(t) for t in sys.argv[3].split(",")]
    for n in range(lo, hi+1):
        out = []
        for p0 in (1,0):
            for k in ks:
                t=time.time(); r = test(n,p0,k)
                if r is not None:
                    assert is3free(r) and r[0]%2==p0 and cstat(r)>=k, (n,p0,k,r)
                out.append(f"p0={p0} k>={k}: {'SAT' if r else 'unsat'} ({time.time()-t:.1f}s)")
        print(n, " | ".join(out), flush=True)
