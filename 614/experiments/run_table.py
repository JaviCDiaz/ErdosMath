import sys, time
from exact_ex import solve
m = int(sys.argv[1]); ns = range(int(sys.argv[2]), int(sys.argv[3]) + 1); tl = float(sys.argv[4])
for n in ns:
    t = time.time(); val, edges, opt = solve(m, n, time_limit=tl, workers=16)
    print(f"m={m} n={n} ex={val} {'OPT' if opt else 'LB-ONLY'} t={time.time()-t:.1f}s edges={edges}", flush=True)
