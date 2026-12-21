"""Independent check of the SAT encoding of M(n,c) against a brute-force search that shares no code with it.

Brute force: for every 2-colouring of [1,n] (1 in class A), each class is tested separately by a
memoised search over 'placed sets': the next listed element v must satisfy
  (reflection rule) for every placed p of the class, 2v-p in class  ==>  2v-p already placed;
  (lag)             no unplaced u of the class has v > c*u.
A list built this way has no monotone 3-AP and lag ratio <= c, and every such list arises this way.
"""
import sys, itertools, functools
from sat_ratio import build

def class_ok(S, cn, cd):
    S = sorted(S); m = len(S); idx = {v: i for i, v in enumerate(S)}
    full = (1 << m) - 1
    @functools.lru_cache(maxsize=None)
    def go(mask):
        if mask == full: return True
        for i in range(m):
            if mask >> i & 1: continue
            v = S[i]; ok = True
            for j in range(m):
                if j == i: continue
                if mask >> j & 1:
                    w = 2 * v - S[j]
                    if w in idx and not (mask >> idx[w] & 1): ok = False; break
                else:
                    if cd * v > cn * S[j]: ok = False; break
            if ok and go(mask | (1 << i)): return True
        return False
    return go(0)

def brute(n, cn, cd):
    for bits in range(1 << (n - 1)):
        A = [1] + [v for v in range(2, n + 1) if bits >> (v - 2) & 1]
        B = [v for v in range(2, n + 1) if not (bits >> (v - 2) & 1)]
        if class_ok(tuple(A), cn, cd) and class_ok(tuple(B), cn, cd): return True
    return False

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    bad = 0
    for cn, cd in ((1, 1), (9, 8), (5, 4), (4, 3), (3, 2)):
        for n in range(3, nmax + 1):
            b = brute(n, cn, cd)
            S, a, o = build(n, cn, cd); s = S.solve(); S.delete()
            flag = "" if b == s else "   <-- MISMATCH"
            bad += b != s
            print(f"c={cn}/{cd} n={n}: brute={b} sat={s}{flag}", flush=True)
            if not b and not s: break
    print("mismatches:", bad)
