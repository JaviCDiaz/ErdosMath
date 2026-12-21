import re
rows = []
for line in open("../results/scan_twocuts.txt"):
    if line.startswith("#") or not line.strip(): continue
    t = line.split()
    K1, K2 = int(t[0]), int(t[1])
    nmax = None if t[2] == "inf" else int(t[2])
    if nmax is not None:
        assert int(t[3]) == nmax - (3 * K2 - 2 * K1 + 6), line
    rows.append((K1, K2, nmax))
assert len(set((r[0], r[1]) for r in rows)) == len(rows)
assert set((r[0], r[1]) for r in rows) == {(a, b) for b in range(3, 41) for a in range(2, b)}
dev = lambda r: r[2] - (3 * r[1] - 2 * r[0] + 6)
fin = [r for r in rows if r[2] is not None]
inf = [r for r in rows if r[2] is None]
reg = [r for r in fin if r[1] >= 2 * r[0]]; irr = [r for r in fin if r[1] < 2 * r[0]]
print("pairs", len(rows), "never failing", len(inf), "failing", len(fin))
print("never failing:", [(r[0], r[1]) for r in inf])
print("K2>=2K1 failing:", len(reg), "|dev|<=7:", sum(abs(dev(r)) <= 7 for r in reg), "range", min(map(dev, reg)), max(map(dev, reg)))
print("   exceptions:", [(r[0], r[1], r[2], dev(r)) for r in reg if abs(dev(r)) > 7])
print("K2<2K1 failing:", len(irr), "|dev|<=7:", sum(abs(dev(r)) <= 7 for r in irr), "range", min(map(dev, irr)), max(map(dev, irr)))
print("K2>=2K1 never failing:", [(r[0], r[1]) for r in inf if r[1] >= 2 * r[0]], " K2<2K1 never failing:", len([r for r in inf if r[1] < 2 * r[0]]))
print("total K2>=2K1 pairs:", sum(1 for r in rows if r[1] >= 2 * r[0]))
