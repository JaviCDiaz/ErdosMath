"""Which runs are needed?  For one class of a log-periodic pattern on [1,n] with the constraint
'elements <= E precede elements >= F', greedily delete whole runs while the class stays non-orderable."""
import sys, bisect
from sat_fixed import solve_class
n, E, F = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
ws = [float(t) for t in sys.argv[4].split(",")]; phase = float(sys.argv[5]); cls = int(sys.argv[6])
bs = [phase]; i = 0
while 2.0 ** bs[-1] <= n + 1:
    bs.append(bs[-1] + ws[i % len(ws)]); i += 1
pos = [2.0 ** t for t in bs]
col = lambda v: (bisect.bisect_right(pos, v) - 1) % 2 if v >= pos[0] else 1
S = [v for v in range(1, n + 1) if col(v) == cls]
runs = []
for v in S:
    if runs and runs[-1][1] == v - 1: runs[-1][1] = v
    else: runs.append([v, v])
look = lambda u, v: u <= E and v >= F
def orderable(rs):
    els = [v for a, b in rs for v in range(a, b + 1)]
    return solve_class(els, look) is not None
assert not orderable(runs)
keep = list(runs)
for r in sorted(runs, key=lambda r: r[0]):          # try deleting from the bottom up
    if r[0] <= E: continue                           # keep the early block
    trial = [x for x in keep if x != r]
    if not orderable(trial): keep = trial
print("all runs :", [tuple(r) for r in runs])
print("needed   :", [tuple(r) for r in keep])
# try shrinking the early block: which early elements are needed
early = [v for v in range(1, E + 1) if any(a <= v <= b for a, b in keep)]
print("early elements present:", early)
