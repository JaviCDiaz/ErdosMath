"""Referee: consistency between Cor. 6.16 and the author's macroscopic scan (config_scan3.classify3) on
EXACT one-octave patterns: every k<=3 pattern should be flagged (6.16(a)); for k=4,5,7 every pattern with
lambda_r far from lambda_{r+1} should be flagged (6.16(b) and its k=7 analogue); k=6 patterns with local maxima
of length at residues 0 and 3 are NOT excluded by 6.15 alone (what does the scan say with |s|<=1, n=1?)."""
import sys, os, random, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import config_scan3 as cs
rnd = random.Random(99)
def rand_widths(k, minw=0.03):
    while True:
        cuts = sorted(rnd.random() for _ in range(k - 1))
        ws = [b - a for a, b in zip([0.0] + cuts, cuts + [1.0])]
        if min(ws) >= minw: return ws
def lam(ws):
    b = [2 ** sum(ws[:r]) for r in range(len(ws) + 1)]
    return [b[r + 1] - b[r] for r in range(len(ws))]
for k, ntr in ((1, 1), (2, 300), (3, 300), (4, 300), (5, 300), (7, 200), (6, 200), (8, 100)):
    res = {}
    for _ in range(ntr):
        ws = rand_widths(k) if k > 1 else [1.0]
        l = lam(ws); l2 = l + [2 * l[0]]
        if min(abs(l2[r] - l2[r + 1]) / max(l2[r], l2[r + 1]) for r in range(k)) < 0.05: continue   # generic only
        for tag, (smax, nmax, useB) in (("s<=1,n=1,B", (1, 1, True)), ("s<=6,n<=6,B", (6, 6, True))):
            f = cs.classify3(ws, smax, nmax, useB)
            key = (tag, "excluded" if f else "none")
            res[key] = res.get(key, 0) + 1
            if not f and k in (2, 3) : print("   NOT FLAGGED:", k, ws)
    print(f"k={k}: ", dict(sorted(res.items())))
