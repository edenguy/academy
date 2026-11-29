"""Checks for lesson 02 (02-linear-combination.md). Run: python3 -I 02-linear-combination.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Named vectors (u, v, w) are free symbols, so an identity that holds here holds for every figure.
Points are position vectors from the origin named in each item.
"""
import sympy as sp

u, v, w, k = sp.symbols("u v w k")
R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(x, y):
    return sp.expand(x - y) == 0


def mid(p, q):
    return (p + q) / 2


# ---------- Explanation ----------
# section 2: point dividing a segment, AP:PB = 2:3  ->  AP = (2/5) AB
ok("expl AP:PB = 2:3 gives AP = (2/5)AB", R(2, 2 + 3) == R(2, 5))
# section 3: centre of parallelogram and a point of the plane
A, B, C = 0, u, v
ok("expl midpoint of BC: AM = u/2 + v/2", same(mid(B, C) - A, u / 2 + v / 2))

# ---------- Solved examples ----------
# Ex 1: triangle ABC, AB=u, AC=v, D on BC with BD = BC/3, E midpoint of AD
A, B, C = 0, u, v
D = B + (C - B) / 3
E = mid(A, D)
ok("ex1 AD = (2/3)u + (1/3)v", same(D - A, R(2, 3) * u + R(1, 3) * v))
ok("ex1 AE = (1/3)u + (1/6)v", same(E - A, R(1, 3) * u + R(1, 6) * v))
ok("ex1 BE = -(2/3)u + (1/6)v", same(E - B, -R(2, 3) * u + R(1, 6) * v))
ok("ex1 CE = (1/3)u - (5/6)v", same(E - C, R(1, 3) * u - R(5, 6) * v))

# Ex 2: midsegment. M midpoint of AB, N midpoint of AC
M, N = mid(A, B), mid(A, C)
ok("ex2 MN = (1/2)BC", same(N - M, (C - B) / 2))

# Ex 3: parallelogram ABCD, AB=u, AD=v, P on AC with AP = AC/3, M midpoint of AB
A, B, D = 0, u, v
C = u + v
P = A + (C - A) / 3
M = mid(A, B)
ok("ex3 DP = (1/3)u - (2/3)v", same(P - D, u / 3 - R(2, 3) * v))
ok("ex3 DM = (1/2)u - v", same(M - D, u / 2 - v))
ok("ex3 DP = (2/3)DM", same(P - D, R(2, 3) * (M - D)))
ok("ex3 PM = (1/3)DM, so DP:PM = 2:1", same(M - P, R(1, 3) * (M - D)) and R(2, 3) / R(1, 3) == 2)

# Ex 4: box ABCDA'B'C'D', AB=u, AD=v, AA'=w; E midpoint of BB', F midpoint of DD'
A, B, D, A1 = 0, u, v, w
C, B1, D1, C1 = u + v, u + w, v + w, u + v + w
E, F = mid(B, B1), mid(D, D1)
ok("ex4 AE = u + w/2", same(E - A, u + w / 2))
ok("ex4 AF = v + w/2", same(F - A, v + w / 2))
ok("ex4 AC' = AE + AF", same(C1 - A, (E - A) + (F - A)))
ok("ex4 AE = FC' and AF = EC' (AEC'F is a parallelogram)", same(E - A, C1 - F) and same(F - A, C1 - E))

# Ex 5 [Bagrut summer 2026 moed A, q2 a-b]: box, AD=u, AB=v, AA'=w, E midpoint of BB'
A, D, B, A1 = 0, u, v, w
C, B1 = u + v, v + w
E = mid(B, B1)
ok("ex5 EA = -v - w/2", same(A - E, -v - w / 2))
ok("ex5 EC = u - w/2", same(C - E, u - w / 2))
M = B + R(1, 6) * u - R(2, 3) * v + R(1, 12) * w
ok("ex5 EM = (1/6)u - (2/3)v - (5/12)w", same(M - E, R(1, 6) * u - R(2, 3) * v - R(5, 12) * w))
ok("ex5 -1/2 + 1/12 = -5/12", -R(1, 2) + R(1, 12) == -R(5, 12))

# Ex 6: 2 hours at velocity u (300 km/h east), 3 hours at velocity v (200 km/h north)
d = 2 * sp.Matrix([300, 0]) + 3 * sp.Matrix([0, 200])
ok("ex6 displacement 2u+3v = 600 east + 600 north", d == sp.Matrix([600, 600]))
ok("ex6 |2u+3v| = 600*sqrt(2) ~ 848.5 km", sp.simplify(d.norm() - 600 * sp.sqrt(2)) == 0
   and abs(sp.N(d.norm()) - 848.5) < 0.05)
ok("ex6 direction 45 deg", sp.atan2(d[1], d[0]) == sp.pi / 4)
ok("ex6 path length 1200 km", 2 * 300 + 3 * 200 == 1200)

# ---------- Practice, level A ----------
p = 2 * u - v
q = u + 3 * v
ok("A1.1 3p - 2q = 4u - 9v", same(3 * p - 2 * q, 4 * u - 9 * v))
ok("A1.2 p + q = 3u + 2v", same(p + q, 3 * u + 2 * v))
ok("A1.3 u = (3p+q)/7", same((3 * p + q) / 7, u))
ok("A1.3 v = (2q-p)/7", same((2 * q - p) / 7, v))

# A2: line through A, B with AB=u. M midpoint, AP = AB/4, Q beyond B with BQ = AB
A, B = 0, u
M, P, Q = u / 2, u / 4, 2 * u
ok("A2 AM = u/2", same(M - A, u / 2))
ok("A2 AQ = 2u", same(Q - A, 2 * u))
ok("A2 PB = (3/4)u", same(B - P, R(3, 4) * u))
ok("A2 QM = -(3/2)u", same(M - Q, -R(3, 2) * u))
ok("A2 QP = -(7/4)u", same(P - Q, -R(7, 4) * u))
ok("A2 PM = (1/4)u", same(M - P, u / 4))

# A3: lengths from scalar multiples, |AB| = 4
ok("A3 |-3 AB| = 12", abs(-3) * 4 == 12)
ok("A3 |(1/2) AB| = 2", R(1, 2) * 4 == 2)

# A4: parallelogram ABCD, AB=u, AD=v, M midpoint of CD, N on BC with BN = BC/3
A, B, D = 0, u, v
C = u + v
M = mid(C, D)
N = B + (C - B) / 3
ok("A4 AM = u/2 + v", same(M - A, u / 2 + v))
ok("A4 AN = u + v/3", same(N - A, u + v / 3))
ok("A4 MN = u/2 - (2/3)v", same(N - M, u / 2 - R(2, 3) * v))

# A5 [Bagrut summer 2025 moed A, q2 a]: pyramid SABCD, base parallelogram, AB=u, AD=v, AS=w
A, B, D, S = 0, u, v, w
C = u + v
M = mid(B, D)
ok("A5 SM = u/2 + v/2 - w", same(M - S, u / 2 + v / 2 - w))
ok("A5 M is also the midpoint of AC", same(M, mid(A, C)))

# ---------- Practice, level B ----------
# B1: triangle ABC, AB=u, AC=v, AD = (2/3)AB, AE = (2/3)AC
A, B, C = 0, u, v
D, E = R(2, 3) * u, R(2, 3) * v
ok("B1 DE = (2/3)BC", same(E - D, R(2, 3) * (C - B)))

# B2: AP = 2u - v
P = 2 * u - v
ok("B2 BP = u - v = -BC", same(P - B, u - v) and same(P - B, -(C - B)))
ok("B2 B is the midpoint of PC", same(mid(P, C), B))

# B3 [Bagrut summer 2024 moed B, q2 a]: SE=u, SF=v, SB=w; E centre of square ABCD, F midpoint of BC
S, E, F, B = 0, u, v, w
C = 2 * F - B          # F midpoint of BC
D = 2 * E - B          # E midpoint of BD
A = 2 * E - C          # E midpoint of AC
ok("B3 BC = 2v - 2w", same(C - B, 2 * v - 2 * w))
ok("B3 DC = 2v - 2u", same(C - D, 2 * v - 2 * u))
ok("B3 ABCD is a parallelogram in this model (AB = DC)", same(B - A, C - D))
# numeric instance: square base, apex anywhere
Sn = sp.Matrix([1, 2, 5])
An, Bn, Cn, Dn = sp.Matrix([0, 0, 0]), sp.Matrix([4, 0, 0]), sp.Matrix([4, 4, 0]), sp.Matrix([0, 4, 0])
En, Fn = (An + Cn) / 2, (Bn + Cn) / 2
un, vn, wn = En - Sn, Fn - Sn, Bn - Sn
ok("B3 numeric: BC = 2v-2w, DC = 2v-2u", Cn - Bn == 2 * vn - 2 * wn and Cn - Dn == 2 * vn - 2 * un)

# B4: tetrahedron ABCD, AB=u, AC=v, AD=w, AP = u/6 + v/3 + w/2
A, B, C, D = 0, u, v, w
P = u / 6 + v / 3 + w / 2
ok("B4 BP = -(5/6)u + v/3 + w/2", same(P - B, -R(5, 6) * u + v / 3 + w / 2))
ok("B4 BP = (1/3)BC + (1/2)BD", same(P - B, (C - B) / 3 + (D - B) / 2))
ok("B4 coefficients 1/6 + 1/3 + 1/2 = 1", R(1, 6) + R(1, 3) + R(1, 2) == 1)

# B5: boat b = 10 km/h north, current c = 5 km/h east; 2 h under power, 1 h drifting
bn_, cn_ = sp.Matrix([0, 10]), sp.Matrix([5, 0])
d = 2 * (bn_ + cn_) + 1 * cn_
ok("B5 displacement = 2b + 3c", d == 2 * bn_ + 3 * cn_)
ok("B5 |2b+3c| = 25 km", d.norm() == 25)
ok("B5 direction: 36.87 deg east of north", abs(sp.N(sp.deg(sp.atan(R(15, 20)))) - 36.87) < 0.005)

# ---------- Practice, level C ----------
# C1 [Bagrut summer 2026 moed B, q2 a]: SABCD, AD=u, AB=v, AS=w, SE = (3/4)SD, SN = k*SC
A, D, B, S = 0, u, v, w
C = u + v
E = S + R(3, 4) * (D - S)
N = S + k * (C - S)
ok("C1 SD = u - w, SC = u + v - w", same(D - S, u - w) and same(C - S, u + v - w))
ok("C1 EN = (k-3/4)u + k*v + (3/4-k)w", same(N - E, (k - R(3, 4)) * u + k * v + (R(3, 4) - k) * w))

# C2 [Bagrut summer 2025 moed B, q2 a]: prism AOBA'O'B', OA=u, OB=v, OO'=w
O, A, B, O1 = 0, u, v, w
K = mid(A, B)
E = O1 + (B - O1) / 3
N = A + R(3, 4) * (E - A)
ok("C2 O'B = v - w", same(B - O1, v - w))
ok("C2 AE = -u + v/3 + (2/3)w", same(E - A, -u + v / 3 + R(2, 3) * w))
ok("C2 AN = -(3/4)u + v/4 + w/2", same(N - A, -R(3, 4) * u + v / 4 + w / 2))
ok("C2 O'N = u/4 + v/4 - w/2", same(N - O1, u / 4 + v / 4 - w / 2))
ok("C2 O'K = u/2 + v/2 - w", same(K - O1, u / 2 + v / 2 - w))
ok("C2 O'K = 2*O'N, ratio 2:1", same(K - O1, 2 * (N - O1)))
# numeric instance from the same paper's data: O(0,0,0), A(4,0,0), E(0,1,6)  ->  B(0,3,0), O'(0,0,9)
On, An, Bn, O1n = sp.Matrix([0, 0, 0]), sp.Matrix([4, 0, 0]), sp.Matrix([0, 3, 0]), sp.Matrix([0, 0, 9])
En = O1n + (Bn - O1n) / 3
Nn = An + R(3, 4) * (En - An)
Kn = (An + Bn) / 2
ok("C2 numeric: E = (0,1,6) as in the paper", En == sp.Matrix([0, 1, 6]))
ok("C2 numeric: O'K = 2*O'N", Kn - O1n == 2 * (Nn - O1n))

# C3: tetrahedron ABCD, AB=u, AC=v, AD=w; M, N midpoints of AB, CD; P, Q midpoints of AC, BD
A, B, C, D = 0, u, v, w
M, N, P, Q = mid(A, B), mid(C, D), mid(A, C), mid(B, D)
ok("C3 MP = (v-u)/2 = BC/2", same(P - M, (v - u) / 2) and same(P - M, (C - B) / 2))
ok("C3 QN = (v-u)/2", same(N - Q, (v - u) / 2))
ok("C3 MN = -u/2 + v/2 + w/2", same(N - M, -u / 2 + v / 2 + w / 2))
ok("C3 PQ = u/2 - v/2 + w/2", same(Q - P, u / 2 - v / 2 + w / 2))
ok("C3 midpoints of MN and PQ coincide: AG = (u+v+w)/4", same(mid(M, N), (u + v + w) / 4) and same(mid(P, Q), (u + v + w) / 4))

# ---------- Comprehension check ----------
ok("Q2 PQ = -2AB: |PQ| = 2|AB|", abs(-2) == 2)
A, B, C = 0, u, v
ok("Q3 AM = AB/2 + AC/2 for M midpoint of BC", same(mid(B, C), u / 2 + v / 2))
ok("Q4 AP = 3AB - 2AC: BP = -2BC", same((3 * u - 2 * v) - B, -2 * (C - B)))
ok("Q5 3(u+2v) - 2(u-v) = u + 8v", same(3 * (u + 2 * v) - 2 * (u - v), u + 8 * v))

print(f"\n{count} checks passed")
