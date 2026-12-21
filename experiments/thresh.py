import sys, time
from sat_ratio import build
cn, cd = int(sys.argv[1]), int(sys.argv[2])
lo, hi = int(sys.argv[3]), int(sys.argv[4])   # assume SAT at lo; search first UNSAT <= hi
def sat(n):
    t=time.time(); S,a,o=build(n,cn,cd); r=S.solve(); S.delete()
    print(f"  n={n} sat={r} {time.time()-t:.1f}s", flush=True); return r
if sat(hi): print("SAT at hi"); sys.exit()
while hi-lo>1:
    mid=(lo+hi)//2
    if sat(mid): lo=mid
    else: hi=mid
print(f"c={cn}/{cd}: largest SAT n={lo}, first UNSAT n={hi}")
