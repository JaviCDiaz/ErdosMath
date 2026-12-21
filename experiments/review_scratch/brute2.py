"""Independent exhaustive (non-SAT) decision of M(n,c): backtrack over colourings of 1..n in increasing
order, pruning as soon as the class of the newly coloured element (restricted to [1,m]) has no valid list.
Class test: DFS over placed-sets (frozenset) with memo; next element v is admissible iff
 (i) every unplaced u of the class has v <= c*u  [lag], and
 (ii) for every placed p, 2v-p in class => 2v-p placed [midpoint/reflection rule]."""
import sys
from fractions import Fraction
sys.setrecursionlimit(100000)

def class_ok(cls, c, cache={}):
    key = (cls, c)
    if key in cache: return cache[key]
    S = set(cls); seen = set()
    def go(placed):
        if len(placed) == len(cls): return True
        if placed in seen: return False
        seen.add(placed)
        rest = [u for u in cls if u not in placed]
        lim = c * rest[0]           # smallest unplaced element bounds what may be placed next
        for v in rest:
            if v > lim: break
            ok = True
            for p in placed:
                w = 2 * v - p
                if w in S and w not in placed: ok = False; break
            if ok and go(placed | {v}): return True
        return False
    r = go(frozenset())
    if len(cache) < 2_000_000: cache[key] = r
    return r

def decide(n, c):
    nodes = 0
    def rec(m, A, B):
        nonlocal nodes
        nodes += 1
        if m > n: return True
        if class_ok(A + (m,), c) and rec(m + 1, A + (m,), B): return True
        if B or True:
            if class_ok(B + (m,), c) and rec(m + 1, A, B + (m,)): return True
        return False
    r = rec(2, (1,), ())
    return r, nodes

if __name__ == "__main__":
    c = Fraction(sys.argv[1]); n = int(sys.argv[2])
    import time; t = time.time()
    r, nodes = decide(n, c)
    print(f"c={c} n={n}: {'SAT' if r else 'UNSAT'} (exhaustive, {nodes} nodes, {time.time()-t:.1f}s)", flush=True)
