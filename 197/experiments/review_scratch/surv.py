import sys
sys.path.insert(0, "..")
from twocol import positions, two_colour, verify
from sweep_heights import make_key
for q, K1, rho in ((2,16,8),(2,32,8),(4,4,4),(4,16,3),(8,4,2),(8,32,2),(16,4,1.5),(16,32,8)):
    cuts = []; k = float(K1)
    while k <= 3000: cuts.append(int(k)); k *= rho
    key = make_key(cuts, q); pos, order = positions(3000, key); col, ne = two_colour(3000, pos)
    print(q, K1, rho, "n=3000 2-colourable:", col is not None, "verified:", col is not None and verify(3000, col, order) is None, "a(3000)=", len(cuts)/q, flush=True)
