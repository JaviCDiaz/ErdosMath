"""Referee: is the drop 33 -> 12 (|s|<=1, only C1, no B) between config_scan.py and config_scan3.py 'due to the
interior margin' as the note says?  Re-run config_scan3's classify3 on the 33 patterns with marg = 0.03."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import config_scan3 as cs
orig = cs.components
for marg in (0.002, 0.01, 0.03):
    cs.components = lambda pos, SMAX, G=11, marg=marg: orig(pos, SMAX, G, marg)
    none = 0; tot = 0
    for line in open(os.path.join(os.path.dirname(__file__), "..", "results", "none33.txt")):
        if not line.startswith("k="): continue
        ws = [float(t) for t in line.split("widths=")[1].split(",")]
        f = cs.classify3(ws, 1, 1, False); tot += 1; none += (not f)
    print(f"marg={marg}: SMAX=1 NMAX=1 noB: patterns {tot}, none {none}")
# same with the coarse y-grid of config_scan.py (400 points instead of 3000)
for marg, grid in ((0.03, 400), (0.002, 400)):
    cs.components = lambda pos, SMAX, G=11, marg=marg: orig(pos, SMAX, G, marg)
    none = 0; tot = 0
    for line in open(os.path.join(os.path.dirname(__file__), "..", "results", "none33.txt")):
        if not line.startswith("k="): continue
        ws = [float(t) for t in line.split("widths=")[1].split(",")]
        f = cs.classify3(ws, 1, 1, False, grid=grid); tot += 1; none += (not f)
    print(f"marg={marg} grid={grid}: SMAX=1 NMAX=1 noB: patterns {tot}, none {none}")
# the surviving pattern: components and run shift under doubling
import bisect
ws = [0.1355, 0.1951, 0.2060]
cs.components = orig
pos = cs.boundaries(ws); inside, find = cs.components(pos, 6)
comps = {}
for i in range(len(pos) - 1): comps.setdefault(find(i), []).append(i)
print("components (run indices) for the surviving pattern, SMAX=6:", sorted(comps.values())[:14])
shifts = {}
for i in range(12, 40):
    for f in (0.001, 0.25, 0.5, 0.75, 0.999):
        y = pos[i] + f * (pos[i + 1] - pos[i]); j = bisect.bisect_right(pos, 2 * y) - 1
        shifts[j - i] = shifts.get(j - i, 0) + 1
print("run-index shift under doubling (sampled points):", shifts, " 1/P*3 =", 3 / sum(ws))
