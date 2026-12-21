"""Referee: own re-run of the pattern SAT tests quoted in 6.C / 6.D (own colouring construction + own lazy
encoding).  usage: python r7_pattern.py n E F w1,w2,...   -> orderability of each class with (<=E) before (>=F)"""
import sys, time
from r7_orders import orderable
n, E, F = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
ws = [float(t) for t in sys.argv[4].split(",")]
# colour(v) = parity of (number of cut points 2^(c_j) <= v) - 1, cut points c_0=0, c_{j+1}=c_j+w_{j mod k}
cuts = [0.0]; i = 0
while 2.0 ** cuts[-1] <= n + 1:
    cuts.append(cuts[-1] + ws[i % len(ws)]); i += 1
pts = [2.0 ** c for c in cuts]
col = {v: (sum(1 for p in pts if p <= v) - 1) % 2 for v in range(1, n + 1)}
starts = [v for v in range(1, n + 1) if v == 1 or col[v] != col[v - 1]]
print(f"n={n} E={E} F={F} widths={ws} sum={sum(ws):.4f}")
print("  run starts:", starts)
for c in (0, 1):
    S = [v for v in range(1, n + 1) if col[v] == c]; t = time.time()
    r = orderable(S, lambda u, v: u <= E and v >= F)
    print(f"  class {c}: |S|={len(S)} orderable={r is not None} {time.time()-t:.1f}s", flush=True)
