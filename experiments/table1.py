"""Reproduce Table 1 (except the c=3 row, see thr_3_exact.txt): for each (c, N) solve M(N,c) and M(N+1,c)
with CaDiCaL, verify and save the witness for N, and log everything."""
import time
from sat_ratio import build, decode, check
for cn, cd, N in ((1, 1, 8), (9, 8, 9), (5, 4, 17), (4, 3, 17), (3, 2, 34), (5, 3, 51), (2, 1, 84), (5, 2, 134)):
    for n in (N, N + 1):
        t = time.time(); S, a, o = build(n, cn, cd); r = S.solve()
        if r:
            col, orders = decode(n, S.get_model(), a, o); check(n, col, orders, cn, cd)
            open(f"witness_{cn}_{cd}_{n}.txt", "w").write(col + "\n" + repr(orders) + "\n")
        S.delete()
        print(f"c={cn}/{cd} n={n} sat={r} witness_checked={bool(r)} {time.time()-t:.1f}s", flush=True)
