"""Referee round 3: the k = 6 example of 'Alcance', lambda = (1.5, 1, 1.2, 1.6, 1.1, 1.3) (exact arithmetic).
beta_0 = sum(lambda) = 7.7, a_{6i+r} = ceil(2^i beta_r).  Check (D), the set M of Cor. 6.16 (Z = 960), that
|l_i - l_{i+1}| >= 3Z for all large i, and that for every large j one of j+1, j+3, j+5 is in M."""
from fractions import Fraction as F
lam = [F(15, 10), F(1), F(12, 10), F(16, 10), F(11, 10), F(13, 10)]; k = 6; Z = 960
b = [sum(lam)]
for x in lam[:-1]: b.append(b[-1] + x)
assert b[0] >= 1 and b[-1] < 2 * b[0] and 2 * b[0] - b[-1] == lam[-1]
cei = lambda x: -((-x.numerator) // x.denominator)
a = [cei(F(2) ** i * x) for i in range(0, 40) for x in b]
assert all(a[j] < a[j + 1] for j in range(len(a) - 1)) and all(2 * a[j] - 1 <= a[j + k] <= 2 * a[j] for j in range(len(a) - k))
l = [a[j + 1] - a[j] for j in range(len(a) - 1)]
M = {i for i in range(1, len(l) - 1) if l[i] > max(l[i - 1], l[i + 1]) - 3 * Z}
i0 = max(i for i in range(len(l) - 1) if abs(l[i] - l[i + 1]) < 3 * Z) + 1
print("betas:", [str(x) for x in b], " |l_i - l_{i+1}| >= 3Z for all i >=", i0, "(octave", i0 // k, ")")
big = [i for i in range(i0 + 1, len(l) - 8)]
print("residues mod 6 of M beyond that point:", sorted({i % k for i in big if i in M}))
assert all(any(j + s in M for s in (1, 3, 5)) for j in big)
assert not any(i in M and i + 1 in M for i in big)
print("condition of Cor. 6.15 (some odd s in {1,3,5} with j+s in M) holds for every j in", (big[0], big[-1]), "with no two adjacent elements of M")
