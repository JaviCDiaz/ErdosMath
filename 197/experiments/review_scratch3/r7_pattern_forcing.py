"""Referee: does the unorderability reported by pattern_sat.py (n=700, pattern 0.1355,0.1951,0.2060) depend on the
strength of the forced precedences (<=E before >=F)?  Full-transitivity encoding (satisfiable cases expected).
usage: python r7_pattern_forcing.py n E F widths class"""
import sys, time
from r7_orders import orderable
n, E, F = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
ws = [float(t) for t in sys.argv[4].split(",")]; c = int(sys.argv[5])
cuts = [0.0]; i = 0
while 2.0 ** cuts[-1] <= n + 1:
    cuts.append(cuts[-1] + ws[i % len(ws)]); i += 1
pts = [2.0 ** x for x in cuts]
S = [v for v in range(1, n + 1) if (sum(1 for p in pts if p <= v) - 1) % 2 == c]
t = time.time(); r = orderable(S, lambda u, v: u <= E and v >= F, full=True)
print(f"n={n} E={E} F={F} widths={ws} class {c}: |S|={len(S)} orderable={r is not None} {time.time()-t:.0f}s", flush=True)
