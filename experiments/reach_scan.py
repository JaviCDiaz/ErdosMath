"""Macroscopic test of the necessary condition given by the chain theorem (Corollary 6.5, limit Z/scale -> 0)
for log-periodic run colourings.

A pattern is a list of arc widths w_1..w_k (in log2 units) of total P; boundaries at 2^(t_i + nP);
colours alternate along the whole line (so if k is odd the colour pattern has period 2P).
Runs of one class: I ~ I' ('reach') iff dist(I,I') < max(|I|,|I'|).
Doubling window from I=[a,b) to I'=[a',b') iff (2a,2b) meets (a',b') in positive length.
The chain theorem forbids a doubling window between two runs in the same connected component of the reach
graph (any path length, since run lengths -> infinity).  'survives' = no forbidden window in either class."""
import sys, random, math

def survives(widths, periods=None, verbose=False):
    k = len(widths); P = sum(widths)
    if periods is None: periods = int(math.ceil(9.0 / P)) + 2     # cover at least 9 octaves
    # boundaries over `periods` periods
    bs = [0.0]
    for n in range(periods):
        for w in widths: bs.append(bs[-1] + w)
    pos = [2.0 ** t for t in bs]
    runs = [(pos[i], pos[i + 1], i % 2) for i in range(len(pos) - 1)]
    for c in (0, 1):
        R = [(a, b) for a, b, col in runs if col == c]
        n = len(R); par = list(range(n))
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        for i in range(n):
            for j in range(i + 1, n):
                d = R[j][0] - R[i][1]
                if d < max(R[i][1] - R[i][0], R[j][1] - R[j][0]) * (1 - 1e-9):
                    par[find(i)] = find(j)
        # only test windows whose source run lies in the middle periods (edge effects)
        for i in range(n):
            a, b = R[i]
            if not (a >= 8.0 and 2 * b <= pos[-1] / 8.0): continue        # skip edge effects (3 octaves each side)
            for j in range(i, n):
                a2, b2 = R[j]
                if min(2 * b, b2) - max(2 * a, a2) > 1e-9 * a and find(i) == find(j):
                    if verbose: print("class", c, "window", (a, b), "->", (a2, b2))
                    return False
    return True

if __name__ == "__main__":
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    # sanity: geometric runs
    for rho in (1.19, 1.3, 1.5, 2 ** 0.5, 2.0, 2 ** (1 / 3), 3.0):
        print("geometric rho=%.4f survives:" % rho, survives([math.log2(rho)]))
    found = {}
    for k in range(1, 9):
        cnt = 0; ex = None
        for _ in range(trials):
            P = random.uniform(0.3, 4.0)
            cuts = sorted(random.uniform(0, P) for _ in range(k - 1))
            ws = [b - a for a, b in zip([0.0] + cuts, cuts + [P])]
            if min(ws) < 0.02: continue
            if survives(ws):
                cnt += 1
                if ex is None: ex = (P, ws)
        print(f"k={k}: survivors {cnt}/{trials}", ("example P=%.3f widths=%s" % (ex[0], [round(w, 3) for w in ex[1]])) if ex else "", flush=True)
