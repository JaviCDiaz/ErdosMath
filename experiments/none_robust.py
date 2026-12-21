"""For patterns with no forbidden configuration, test robustness: recompute with runs inflated by SLACK
(relative to their length) when deciding links and 'inside' (so links/configurations are easier to form)."""
import sys, math, bisect
import config_scan as cs

def classify_slack(widths, slack, G=9, grid=400):
    pos = cs.boundaries(widths); nruns = len(pos) - 1
    found = set()
    for c in (0, 1):
        idx = [i for i in range(nruns) if i % 2 == c]
        infl = {i: (pos[i] - slack * (pos[i + 1] - pos[i]), pos[i + 1] + slack * (pos[i + 1] - pos[i])) for i in idx}
        starts = [infl[i][0] for i in idx]
        def inside(x):
            k = bisect.bisect_right(starts, x) - 1
            for kk in (k, k - 1):
                if 0 <= kk < len(idx) and infl[idx[kk]][0] <= x <= infl[idx[kk]][1]: return idx[kk]
            return None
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
                linked = (a2 - b) < (1 + 2 * slack) * max(b - a, b2 - a2)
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

for line in sys.stdin:
    if "no forbidden" not in line: continue
    ws = [float(t) for t in line.split("widths=")[1].split(",")]
    res = [("%.2f" % s, "+".join(sorted(classify_slack(ws, s))) or "none") for s in (0.02, 0.05, 0.10)]
    P = sum(ws)
    print("k=%d P=%.3f ratios=%s" % (len(ws), P, ",".join("%.3f" % 2 ** w for w in ws)), res)
