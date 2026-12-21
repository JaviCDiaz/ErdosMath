"""Brute-force enumeration of 3-free permutations of [n]; counts theta(n) and max c statistic; tests Lemma 6.1."""
import sys
from sharma_check import cstat
def enum(n):
    pos = [-1]*(n+2)
    perm = []
    def rec():
        if len(perm)==n:
            yield list(perm); return
        k = len(perm)
        for v in range(1,n+1):
            if pos[v]>=0: continue
            ok = True
            for j,b in enumerate(perm):
                a = 2*b - v
                if 1<=a<=n and 0<=pos[a]<j:
                    ok=False;break
            if not ok: continue
            pos[v]=k; perm.append(v)
            yield from rec()
            perm.pop(); pos[v]=-1
    yield from rec()
for n in range(1,int(sys.argv[1])+1):
    cnt=0; mx={0:0,1:0}; worst=0
    for p in enum(n):
        cnt+=1
        c=cstat(p); mx[p[0]%2]=max(mx[p[0]%2],c)
        # Sharma: first floor(n/2)-6 entries same parity
        m0=n//2-6
        if m0>=2: assert len(set(v%2 for v in p[:m0]))==1,(n,p)
        # Lemma 6.1 conclusion with eps = parity of first entry
        worst=max(worst,c)
    print(f"n={n} theta={cnt} max_c odd-start={mx[1]} even-start={mx[0]}",flush=True)
