"""Macroscopic necessary condition with generalized links (alternation along APs).
Runs I, I' of one class are linked if for some u in I, v in I' (d = v-u):
  the AP u, v, v+d, v+2d, ... stays in the class until two consecutive terms a_{2j+1}, a_{2j+2}
  (j >= 0; a_1=u, a_2=v) lie in one run of the class            [j=0 means I = I' -- not used],
  or the same going downward (u-d, u-2d, ...).
(For j=1 upward with the pair inside I' this is the plain 'reach' of Theorem 6.3.)
Forbidden: a doubling window between two runs in the same component.  Sampling-based (grid G x G)."""
import sys, random, math, bisect

def build(widths, octaves=9.0):
    P = sum(widths); periods = int(math.ceil(octaves / P)) + 2
    bs = [0.0]
    for n in range(periods):
        for w in widths: bs.append(bs[-1] + w)
    pos = [2.0 ** t for t in bs]
    return pos

def survives2(widths, G=9, verbose=False):
    pos = build(widths)
    nruns = len(pos) - 1
    def run_of(x):
        i = bisect.bisect_right(pos, x) - 1
        return i if 0 <= i < nruns else None
    for c in (0, 1):
        idx = [i for i in range(nruns) if i % 2 == c]
        par = {i: i for i in idx}
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        lo, hi = 4.0, pos[-1] / 4.0
        for ii, i in enumerate(idx):
            a, b = pos[i], pos[i + 1]
            if a < lo or b > hi: continue
            for j in idx[ii + 1:]:
                a2, b2 = pos[j], pos[j + 1]
                if a2 > 3 * b: break
                if find(i) == find(j): continue
                linked = False
                for gu in range(G):
                    u = a + (b - a) * (gu + 0.5) / G
                    for gv in range(G):
                        v = a2 + (b2 - a2) * (gv + 0.5) / G
                        d = v - u
                        for sgn in (1, -1):
                            prev = v if sgn == 1 else u
                            steps = 0
                            while True:
                                x1 = prev + sgn * d; x2 = prev + 2 * sgn * d
                                if x1 <= pos[0] or x2 <= pos[0] or x1 >= pos[-1] or x2 >= pos[-1]: break
                                r1, r2 = run_of(x1), run_of(x2)
                                if r1 is None or r2 is None or r1 % 2 != c or r2 % 2 != c: break
                                if r1 == r2: linked = True; break
                                prev = x2; steps += 1
                                if steps > 6: break
                            if linked: break
                        if linked: break
                    if linked: break
                if linked: par[find(i)] = find(j)
        for ii, i in enumerate(idx):
            a, b = pos[i], pos[i + 1]
            if a < 8.0 or 2 * b > pos[-1] / 8.0: continue
            for j in idx[ii:]:
                a2, b2 = pos[j], pos[j + 1]
                if a2 >= 2 * b: break
                if min(2 * b, b2) - max(2 * a, a2) > 1e-9 * a and find(i) == find(j):
                    if verbose: print("class", c, "window", (a, b), "->", (a2, b2))
                    return False
    return True

if __name__ == "__main__":
    from reach_scan import survives
    random.seed(int(sys.argv[1])); trials = int(sys.argv[2])
    tot = 0; s1 = 0; s2 = 0; ex = []
    for _ in range(trials):
        k = random.choice([3, 5, 6, 7, 8, 9, 10])
        P = random.uniform(0.3, 3.0)
        cuts = sorted(random.uniform(0, P) for _ in range(k - 1))
        ws = [b - a for a, b in zip([0.0] + cuts, cuts + [P])]
        if min(ws) < 0.03: continue
        tot += 1
        if survives(ws):
            s1 += 1
            if survives2(ws):
                s2 += 1; ex.append((k, P, ws))
    print(f"patterns {tot}: survive plain reach {s1}; survive generalized links {s2}")
    for k, P, ws in ex[:10]:
        print("  k=%d P=%.3f widths=%s" % (k, P, ",".join("%.4f" % w for w in ws)))
