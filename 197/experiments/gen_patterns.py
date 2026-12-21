"""Generates results/random_patterns.txt (seed 2026): 4000 log-periodic run patterns.
Sampling: k uniform in {2,...,8}; pattern period P uniform in [0.4, 3.0] octaves; k-1 cut points uniform in
[0,P]; the pattern is rejected (and resampled) if some arc is shorter than 0.05 octaves -- so the accepted
sample is NOT uniform in k (small k is accepted more often).  Colours alternate along the line, hence for odd k
the colouring has period 2P."""
import random
random.seed(2026)
n = 0
while n < 4000:
    k = random.choice([2, 3, 4, 5, 6, 7, 8])
    P = random.uniform(0.4, 3.0)
    cuts = sorted(random.uniform(0, P) for _ in range(k - 1))
    ws = [b - a for a, b in zip([0.0] + cuts, cuts + [P])]
    if min(ws) < 0.05: continue
    n += 1
    print("k=%d P=%.3f widths=%s" % (k, P, ",".join("%.4f" % w for w in ws)))
