"""Macroscopic test (limit Z/scale -> 0) of the forbidden configurations of Theorems 6.3 / 6.9 on log-periodic
run colourings.  Links between runs of one class: (alpha/beta) dist < max(lengths); (gamma/delta) some u in I,
v in I' with v+d, v+2d (or u-d, u-2d) inside one run of the class (d = v-u).  Components = connected
components of the link graph.  Forbidden:
  W   : y, 2y interior points of the class with comp(y) == comp(2y)                      (Theorem 6.3)
  C123: y, 2y, 3y interior points of the class with comp(2y) == comp(3y)                (Cor. 6.10(a))
  C1234: y, 2y, 3y, 4y interior points of the class with comp(3y) == comp(4y)           (Cor. 6.10(b))
Reads patterns ('k=.. P=.. widths=w1,w2,..') from stdin; prints which configuration (if any) each has."""
import sys, math, bisect

def boundaries(widths, octaves=11.0):
    P = sum(widths); periods = int(math.ceil(octaves / P)) + 2
    bs = [0.0]
    for n in range(periods):
        for w in widths: bs.append(bs[-1] + w)
    return [2.0 ** t for t in bs]

def classify(widths, G=9, grid=400, marg=0.03):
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
        par = {i: i for i in idx}
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        for ii, i in enumerate(idx):
            a, b = pos[i], pos[i + 1]
            for j in idx[ii + 1:]:
                a2, b2 = pos[j], pos[j + 1]
                if a2 > 3 * b: break
                if find(i) == find(j): continue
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
                if linked: par[find(i)] = find(j)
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
    import collections
    cnt = collections.Counter(); n = 0
    for line in sys.stdin:
        line = line.strip()
        if not line.startswith("k="): continue
        ws = [float(t) for t in line.split("widths=")[1].split(",")]
        f = classify(ws); n += 1
        key = "none" if not f else "+".join(sorted(f))
        cnt[key] += 1
        if not f: print("  no forbidden configuration:", line)
    print("patterns:", n, dict(cnt))
