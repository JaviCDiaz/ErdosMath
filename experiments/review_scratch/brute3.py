"""Faster independent exhaustive (non-SAT) decision of M(n,c).  Same logic as brute2.py, bitmask states.
Backtrack over colourings of 1..n (1 in class A); prune when the class that just received m has no valid list
on [1,m].  Valid list <=> elements can be placed one by one so that the placed element v satisfies
 lag: every unplaced u of the class has cd*v <= cn*u ; reflection: p placed and 2v-p in class => 2v-p placed."""
import sys, time
sys.setrecursionlimit(100000)
cn, cd, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
cache = {}
def class_ok(mask):                      # mask: bit v set <=> v in class (bit 0 unused)
    r = cache.get(mask)
    if r is not None: return r
    els = [v for v in range(1, mask.bit_length()) if mask >> v & 1]
    # for each v: list of (bit p, bit w) with p, w = 2v-p in class, p != v
    refl = {}
    for v in els:
        L = []
        for p in els:
            w = 2 * v - p
            if p != v and w > 0 and mask >> w & 1: L.append((1 << p, 1 << w))
        refl[v] = L
    seen = set()
    stack = [0]
    full = mask
    ok = False
    while stack:
        placed = stack.pop()
        if placed == full: ok = True; break
        if placed in seen: continue
        seen.add(placed)
        rest = full & ~placed
        lowest = (rest & -rest).bit_length() - 1
        lim = cn * lowest                # v allowed iff cd*v <= cn*lowest
        for v in els:
            if cd * v > lim: break
            if placed >> v & 1: continue
            good = True
            for bp, bw in refl[v]:
                if placed & bp and not placed & bw: good = False; break
            if good: stack.append(placed | (1 << v))
    if len(cache) < 3_000_000: cache[mask] = ok
    return ok
nodes = 0
def rec(m, A, B):
    global nodes
    nodes += 1
    if m > n: return True
    b = 1 << m
    if class_ok(A | b) and rec(m + 1, A | b, B): return True
    if class_ok(B | b) and rec(m + 1, A, B | b): return True
    return False
t = time.time()
r = rec(2, 2, 0)
print(f"c={cn}/{cd} n={n}: {'SAT' if r else 'UNSAT'} (exhaustive bitmask, {nodes} nodes, {time.time()-t:.1f}s)", flush=True)
