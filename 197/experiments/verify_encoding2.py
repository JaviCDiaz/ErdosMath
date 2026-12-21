"""Independent (non-SAT) computation of N(c) for small c by colour-by-colour backtracking with pruning,
compared with the SAT thresholds of sat_ratio.py.  A class that is not orderable on [1,m] stays
non-orderable on any extension (restriction of a valid list is valid), which justifies the pruning."""
import sys, functools
from sat_ratio import build
sys.setrecursionlimit(10000)

def orderable(S, cn, cd):
    m = len(S); idx = {v: i for i, v in enumerate(S)}; full = (1 << m) - 1
    seen = set()
    def go(mask):
        if mask == full: return True
        if mask in seen: return False
        seen.add(mask)
        for i in range(m):
            if mask >> i & 1: continue
            v = S[i]; ok = True
            for j in range(m):
                if j == i: continue
                if mask >> j & 1:
                    w = 2 * v - S[j]
                    if w in idx and not (mask >> idx[w] & 1): ok = False; break
                elif cd * v > cn * S[j]: ok = False; break
            if ok and go(mask | (1 << i)): return True
        return False
    return go(0)

def brute_exists(n, cn, cd):
    def ext(v, A, B):
        if v > n: return True
        A2 = A + (v,)
        if orderable(A2, cn, cd) and ext(v + 1, A2, B): return True
        B2 = B + (v,)
        if orderable(B2, cn, cd) and ext(v + 1, A, B2): return True
        return False
    return ext(2, (1,), ())

bad = 0
for cn, cd, nmax in ((1, 1, 12), (9, 8, 12), (5, 4, 20), (4, 3, 20), (3, 2, 37)):
    for n in range(3, nmax + 1):
        b = brute_exists(n, cn, cd)
        S, a, o = build(n, cn, cd); s = S.solve(); S.delete()
        bad += b != s
        if not b or not s or n == nmax: print(f"c={cn}/{cd} n={n}: brute={b} sat={s}" + ("" if b == s else "  <-- MISMATCH"), flush=True)
        if not b and not s and n >= 3:
            last = n
    print(f"c={cn}/{cd}: checked n=3..{nmax}", flush=True)
print("mismatches:", bad)
