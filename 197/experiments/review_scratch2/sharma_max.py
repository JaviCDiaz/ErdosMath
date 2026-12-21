import sys, time
from sharma_check import test, is3free, cstat
lo, hi = int(sys.argv[1]), int(sys.argv[2])
for n in range(lo, hi+1):
    res = []
    t=time.time()
    for p0 in (1,0):
        mx = 0
        for k in range(1, 9):
            r = test(n,p0,k)
            if r is None: break
            assert is3free(r) and r[0]%2==p0 and cstat(r)>=k
            mx = k
        res.append(mx)
    print(f"n={n} max_c(start odd)={res[0]} max_c(start even)={res[1]}  ({time.time()-t:.1f}s)", flush=True)
