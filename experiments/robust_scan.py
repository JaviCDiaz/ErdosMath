"""Find log-periodic run patterns that survive the (generalized) chain-theorem test ROBUSTLY:
all arcs >= WMIN, and the pattern still survives when every run of the tested class is inflated by
a factor (1+SLACK) on each side for the purpose of deciding links (so links are easier to form).
Then SAT-test the robust survivors at size n with a weak early constraint (elements <= E before >= F)."""
import sys, random, math, bisect, time

def boundaries(widths, octaves=10.0):
    P = sum(widths); periods = int(math.ceil(octaves / P)) + 2
    bs = [0.0]
    for n in range(periods):
        for w in widths: bs.append(bs[-1] + w)
    return [2.0 ** t for t in bs]

def survives_robust(widths, slack=0.15, G=7):
    pos = boundaries(widths); nruns = len(pos) - 1
    for c in (0, 1):
        idx = [i for i in range(nruns) if i % 2 == c]
        # inflated runs of class c
        infl = {i: (pos[i] - slack * (pos[i + 1] - pos[i]), pos[i + 1] + slack * (pos[i + 1] - pos[i])) for i in idx}
        starts = [infl[i][0] for i in idx]
        def run_of(x):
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
            if a < 4.0 or b > pos[-1] / 4.0: continue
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
        for ii, i in enumerate(idx):
            a, b = pos[i], pos[i + 1]
            if a < 8.0 or 2 * b > pos[-1] / 8.0: continue
            for j in idx[ii:]:
                a2, b2 = pos[j], pos[j + 1]
                if a2 >= 2 * b * (1 + slack): break
                # window (with slack: near-misses count as windows)
                if min(2 * b, b2) - max(2 * a, a2) > -slack * min(b - a, b2 - a2) and find(i) == find(j):
                    return False
    return True

if __name__ == "__main__":
    seed, trials, wmin, slack = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
    random.seed(seed); found = []
    tot = 0
    for _ in range(trials):
        k = random.choice([3, 4, 5, 6, 7, 8])
        P = random.uniform(0.4, 3.0)
        cuts = sorted(random.uniform(0, P) for _ in range(k - 1))
        ws = [b - a for a, b in zip([0.0] + cuts, cuts + [P])]
        if min(ws) < wmin: continue
        tot += 1
        if survives_robust(ws, slack): found.append((k, P, ws))
    print(f"patterns with all arcs >= {wmin}: {tot}; robust survivors (slack {slack}): {len(found)}")
    for k, P, ws in found[:40]:
        print("k=%d P=%.3f widths=%s" % (k, P, ",".join("%.4f" % w for w in ws)))
