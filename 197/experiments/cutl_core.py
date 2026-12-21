"""Greedy minimal unorderable subset of the 'cutL' control of prog_link_test.py (scale 1, ylen 4):
S = {1,2,3,4} u [100,139] u [196,237] u [253,262] u [310,325], with 1..4 forced before [100,103].
Elements are deleted from the top down while the set stays without a 3-AP-free order."""
from sat_fixed import solve_class
X = [1, 2, 3, 4]; Y = set(range(100, 104))
look = lambda u, v: u in X and v in Y
S = sorted(set(X) | set(range(100, 140)) | set(range(196, 238)) | set(range(253, 263)) | set(range(310, 326)))
assert solve_class(S, look) is None
keep = list(S)
for v in sorted(S, reverse=True):
    trial = [x for x in keep if x != v]
    if solve_class(trial, look) is None: keep = trial
runs = []
for v in keep:
    if runs and runs[-1][1] == v - 1: runs[-1][1] = v
    else: runs.append([v, v])
print("minimal unorderable subset (greedy, top-down):", len(keep), "elements")
print([tuple(r) for r in runs])
