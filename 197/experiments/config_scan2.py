"""Macroscopic test with *derived links* (3-AP closure), cf. Theorem 6.11 of the note.
Direct links between runs of one class:
  base   : (alpha/beta) dist(I,I') < max(|I|,|I'|);  (gamma/delta) 4-AP into a single run (grid sampling)
  derived: if (I,J) is a direct link and K is a run of the class with  (2J - I) ∩ K  or  (2I - J) ∩ K  of
           positive length, then (K,J), resp. (K,I), is a direct link     [iterate to a fixed point]
Components = connected components of the direct-link graph; forbidden configurations W, C123, C1234 as in
config_scan.py.  Reads patterns from stdin."""
import sys, math, bisect, collections
from config_scan import boundaries

def classify2(widths, G=9, grid=3000, marg=0.002, closure=True):
    pos = boundaries(widths); nruns = len(pos) - 1
    found = set()
    for c in (0, 1):
        idx = [i for i in range(nruns) if i % 2 == c]
        def run_of(x):
            i = bisect.bisect_right(pos, x) - 1
            return i if 0 <= i < nruns and i % 2 == c else None
        def inside(x):
            r = run_of(x)
            if r is None: return None
            a, b = pos[r], pos[r + 1]
            return r if (x - a >= marg * (b - a) and b - x >= marg * (b - a)) else None
        links = set()
        for ii, i in enumerate(idx):
            a, b = pos[i], pos[i + 1]
            for j in idx[ii + 1:]:
                a2, b2 = pos[j], pos[j + 1]
                if a2 > 3 * b: break
                linked = (a2 - b) < max(b - a, b2 - a2)
                if not linked:
                    for gu in range(G):
                        u = a + (b - a) * (gu + 0.5) / G
                        for gv in range(G):
                            v = a2 + (b2 - a2) * (gv + 0.5) / G
                            d = v - u
                            for x1, x2 in ((v + d, v + 2 * d), (u - d, u - 2 * d)):
                                if min(x1, x2) <= pos[1] or max(x1, x2) >= pos[-2]: continue
                                r1, r2 = inside(x1), inside(x2)
                                if r1 is not None and r1 == r2: linked = True
                            if linked: break
                        if linked: break
                if linked: links.add((i, j))
        if closure:
            changed = True
            while changed:
                changed = False
                for (i, j) in list(links):
                    for (p, q) in ((i, j), (j, i)):          # reflect run p through run q
                        lo = 2 * pos[q] - pos[p + 1]; hi = 2 * pos[q + 1] - pos[p]
                        k0 = bisect.bisect_right(pos, lo) - 1
                        for k in range(max(k0, 0), nruns):
                            if pos[k] >= hi: break
                            if k % 2 != c or k == p or k == q: continue
                            ov = min(hi, pos[k + 1]) - max(lo, pos[k])
                            if ov > 0.02 * (pos[k + 1] - pos[k]):
                                e = (min(k, q), max(k, q))
                                if e not in links: links.add(e); changed = True
        par = {i: i for i in idx}
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        for i, j in links: par[find(i)] = find(j)
        span = 2.0 ** (2 * sum(widths)); y0 = 64.0
        for k in range(grid):
            y = y0 * span ** (k / grid)
            r1, r2, r3, r4 = inside(y), inside(2 * y), inside(3 * y), inside(4 * y)
            if r1 is not None and r2 is not None:
                if find(r1) == find(r2): found.add("W")
                if r3 is not None:
                    if find(r2) == find(r3): found.add("C123")
                    if r4 is not None and find(r3) == find(r4): found.add("C1234")
    return found

if __name__ == "__main__":
    cnt0 = collections.Counter(); cnt1 = collections.Counter(); n = 0; rem = []
    for line in sys.stdin:
        line = line.strip()
        if not line.startswith("k="): continue
        ws = [float(t) for t in line.split("widths=")[1].split(",")]
        f0 = classify2(ws, closure=False); f1 = classify2(ws, closure=True); n += 1
        cnt0["none" if not f0 else "some"] += 1; cnt1["none" if not f1 else "some"] += 1
        if not f1: rem.append(line)
    print("patterns:", n, "| without closure:", dict(cnt0), "| with 3-AP closure:", dict(cnt1))
    for r in rem: print("  not excluded:", r)
