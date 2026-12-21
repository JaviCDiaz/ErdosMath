"""Heuristic macroscopic inference engine for log-periodic run colourings (guide only, not a proof).

Per class c (set P_c = union of its runs, as real intervals):
  facts      : 2y < y  ("2y is listed before y") whenever y and 2y are interior points of P_c      [window]
  reflection : from a < b (a before b) and c = 2b - a in P_c:  c < b ;  and c' = 2a - b in P_c:  a < c'
  components : runs linked by reach / alternation along APs (as in reach_scan2), elements of one component
               can be ordered either way by choosing residues
  contradiction (heuristic): a derived relation between two points of the same component ('loop'),
               or a directed cycle among components ('cycle').
Returns the minimal reflection depth at which a contradiction appears for some class, or None."""
import sys, math, bisect, random

def boundaries(widths, octaves=11.0):
    P = sum(widths); periods = int(math.ceil(octaves / P)) + 2
    bs = [0.0]
    for n in range(periods):
        for w in widths: bs.append(bs[-1] + w)
    return [2.0 ** t for t in bs]

def components(pos, c, G=7):
    nruns = len(pos) - 1
    idx = [i for i in range(nruns) if i % 2 == c]
    def run_of(x):
        i = bisect.bisect_right(pos, x) - 1
        return i if 0 <= i < nruns and i % 2 == c else None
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
                        for sgn in (1, -1):
                            prev = v if sgn == 1 else u
                            for _ in range(6):
                                x1 = prev + sgn * d; x2 = prev + 2 * sgn * d
                                if min(x1, x2) <= pos[1] or max(x1, x2) >= pos[-2]: break
                                r1, r2 = run_of(x1), run_of(x2)
                                if r1 is None or r2 is None: break
                                if r1 == r2: linked = True; break
                                prev = x2
                            if linked: break
                        if linked: break
                    if linked: break
            if linked: par[find(i)] = find(j)
    return run_of, find

def analyse(widths, maxdepth=3, grid=160, verbose=False):
    pos = boundaries(widths)
    lo, hi = 16.0, pos[-1] / 16.0
    best = None
    for c in (0, 1):
        run_of, find = components(pos, c)
        def inside(x, marg=0.02):
            r = run_of(x)
            if r is None: return None
            a, b = pos[r], pos[r + 1]
            if x - a < marg * (b - a) or b - x < marg * (b - a): return None
            return r
        rel = set()
        # base window of one colour period worth of y's (pattern is scale invariant)
        span = 2.0 ** (2 * sum(widths))
        y0 = lo * 4
        for k in range(grid):
            y = y0 * span ** (k / grid)
            if inside(y) is not None and inside(2 * y) is not None:
                rel.add((2 * y, y))
        def check(rel):
            edges = set()
            for a, b in rel:
                ca, cb = find(run_of(a)), find(run_of(b))
                if ca == cb: return "loop", (a, b)
                edges.add((ca, cb))
            # cycle detection in component graph
            adj = {}
            for a, b in edges: adj.setdefault(a, set()).add(b)
            color = {}
            def dfs(u):
                color[u] = 1
                for w in adj.get(u, ()):
                    if color.get(w) == 1: return True
                    if w not in color and dfs(w): return True
                color[u] = 2; return False
            for u in list(adj):
                if u not in color and dfs(u): return "cycle", None
            return None
        depth = 0
        r = check(rel)
        frontier = set(rel)
        while r is None and depth < maxdepth:
            depth += 1
            new = set()
            for a, b in frontier:
                c1 = 2 * b - a
                if lo < c1 < hi and inside(c1) is not None: new.add((c1, b))
                c2 = 2 * a - b
                if lo < c2 < hi and inside(c2) is not None: new.add((a, c2))
            new -= rel
            if not new: break
            rel |= new; frontier = new
            r = check(rel)
        if r is not None:
            if verbose: print("class", c, "depth", depth, r)
            if best is None or depth < best[0]: best = (depth, r[0], c)
    return best

if __name__ == "__main__":
    for line in sys.stdin:
        line = line.strip()
        if not line.startswith("k="): continue
        ws = [float(t) for t in line.split("widths=")[1].split(",")]
        print(line, "->", analyse(ws), flush=True)
