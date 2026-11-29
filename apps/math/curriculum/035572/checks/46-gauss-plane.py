"""Check script for lesson 46 (Gauss plane, absolute value, conjugate).

Recomputes every numeric or algebraic answer in lessons/46-gauss-plane.md.
Run from the course folder:  python3 -I checks/46-gauss-plane.py
"""
import sympy as sp

I = sp.I
R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert cond, f"FAILED: {label}"
    count += 1
    print(f"ok  {label}")


def same(x, y):
    return sp.simplify(sp.expand(x - y)) == 0


def ab(z):
    return sp.sqrt(sp.re(sp.expand(z)) ** 2 + sp.im(sp.expand(z)) ** 2)


cj = sp.conjugate

# ---------------- Explanation: general identities ----------------
a, b, c, d = sp.symbols("a b c d", real=True)
z = a + b * I
w = c + d * I
ok("z + conj z = 2a", same(z + cj(z), 2 * a))
ok("z - conj z = 2bi", same(z - cj(z), 2 * b * I))
ok("z conj z = a^2+b^2", same(z * cj(z), a**2 + b**2))
ok("conj of sum", same(cj(z + w), cj(z) + cj(w)))
ok("conj of difference", same(cj(z - w), cj(z) - cj(w)))
ok("conj of product", same(cj(z * w), cj(z) * cj(w)))
ok("iz = -b + ai", same(I * z, -b + a * I))
ok("|iz|^2 = |z|^2", same(sp.expand(I * z * cj(I * z)), a**2 + b**2))
ok("|z1 z2|^2 = |z1|^2|z2|^2",
   same(sp.expand((z * w) * cj(z * w)), sp.expand((a**2 + b**2) * (c**2 + d**2))))
ok("parallelogram law identity",
   same(sp.expand((z + w) * cj(z + w) + (z - w) * cj(z - w)),
        2 * (a**2 + b**2) + 2 * (c**2 + d**2)))
ok("|z1+z2|^2 expansion",
   same(sp.expand((z + w) * cj(z + w)),
        (a**2 + b**2) + (c**2 + d**2) + z * cj(w) + cj(z) * w))
ok("fourth vertex: midpoints coincide",
   same((z + (c + d * I)) / 2, (w + (z + (c + d * I) - w)) / 2))
ok("centroid on median 2:1",
   same(z + R(2, 3) * ((w + 1) / 2 - z), (z + w + 1) / 3 - (z + w + 1) / 3 + z / 3 + (w + 1) / 3))

# ---------------- Solved examples ----------------
z1, z2 = 3 + 4 * I, -1 + 2 * I
ok("ex1 sum", z1 + z2 == 2 + 6 * I)
ok("ex1 diff", z1 - z2 == 4 + 2 * I)
ok("ex1 |z1|", ab(z1) == 5)
ok("ex1 |z2|", ab(z2) == sp.sqrt(5))
ok("ex1 conj", cj(z1) == 3 - 4 * I)
ok("ex1 distance", ab(z1 - z2) == 2 * sp.sqrt(5))
ok("ex1 distance formula", sp.sqrt((3 + 1) ** 2 + (4 - 2) ** 2) == sp.sqrt(20))

A, B, C = 1 + I, 5 + I, 6 + 4 * I
D = A + C - B
ok("ex2 D", D == 2 + 4 * I)
ok("ex2 centre AC", (A + C) / 2 == R(7, 2) + R(5, 2) * I)
ok("ex2 centre BD", (B + D) / 2 == (A + C) / 2)
ok("ex2 AB", ab(B - A) == 4)
ok("ex2 D-A", D - A == 1 + 3 * I)
ok("ex2 AD", ab(D - A) == sp.sqrt(10))
ok("ex2 AC^2", ab(C - A) ** 2 == 34)
ok("ex2 BD^2", ab(D - B) ** 2 == 18)
ok("ex2 sum diagonals", ab(C - A) ** 2 + ab(D - B) ** 2 == 52)
ok("ex2 sum sides", 2 * 16 + 2 * 10 == 52)

t = 1 + 2 * I
ok("ex3 (1+2i)^2", sp.expand(t**2) == -3 + 4 * I)
ok("ex3 (1+2i)^3", sp.expand(t**3) == -11 - 2 * I)
ok("ex3 conj cube", cj(sp.expand(t**3)) == -11 + 2 * I)
ok("ex3 (1-2i)^2", sp.expand(cj(t) ** 2) == -3 - 4 * I)
ok("ex3 (1-2i)^3", sp.expand(cj(t) ** 3) == -11 + 2 * I)
ok("ex3 product 125", sp.expand(t**3 * cj(t) ** 3) == 125)
ok("ex3 (-11-2i)(-11+2i)", sp.expand((-11 - 2 * I) * (-11 + 2 * I)) == 125)

ok("ex4 item1 numeric", cj(z1 - z2) == cj(z1) - cj(z2))
ok("ex4 item2 numeric", sp.expand(z1 + cj(z1)) == 6)
ok("ex4 item3 numeric", ab(z1) == ab(cj(z1)))
ok("ex4 item7 counterexample sqrt2", ab(1 + I) == sp.sqrt(2))
ok("ex4 item7 counterexample 1+1", ab(1 + I) != 1 + 1)

ok("ex4 item4: conj conj z = z, so claim holds only for z=0",
   same(cj(cj(z)), z) and sp.solve([2 * a, 2 * b], [a, b], dict=True) == [{a: 0, b: 0}])
ok("ex4 item4 counterexample z=1", cj(cj(sp.Integer(1))) == 1 != -1)
ok("ex4 single-bar variant: conj z = -z iff a=0", same(cj(z) + z, 2 * a))
ok("approximations sqrt20, sqrt2",
   abs(float(sp.sqrt(20)) - 4.47) < 0.005 and abs(float(sp.sqrt(2)) - 1.41) < 0.005)
ok("1/z = conj z / |z|^2", same(z * cj(z) / (a**2 + b**2), 1))
ok("|tz|^2 = t^2 |z|^2", same(sp.expand(c * z * cj(c * z)), c**2 * (a**2 + b**2)))
ok("iz perpendicular to z (dot product)", sp.expand(a * (-b) + b * a) == 0)

# general rhombus BD = m*AC with A=z in quadrant 1 (example 6: m=2, exercise C2: m=3)
ap, bp = sp.symbols("ap bp", positive=True)
zg = ap + bp * I
for m in (2, 3):
    Bg, Cg, Dg = sp.expand(m * I * zg), -zg, sp.expand(-m * I * zg)
    ok(f"rhombus m={m}: B in quadrant 2", sp.re(Bg).is_negative and sp.im(Bg).is_positive)
    ok(f"rhombus m={m}: BD^2 = m^2 AC^2",
       same(sp.expand((Bg - Dg) * cj(Bg - Dg)), m**2 * sp.expand((zg - Cg) * cj(zg - Cg))))
    sides = [sp.expand((P - Q) * cj(P - Q)) for P, Q in [(zg, Bg), (Bg, Cg), (Cg, Dg), (Dg, zg)]]
    ok(f"rhombus m={m}: four equal sides", all(same(x_, sides[0]) for x_ in sides))
    ok(f"rhombus m={m}: diagonals meet at O", Bg + Dg == 0 and zg + Cg == 0)

# ex5: triangle inequality numerically on a grid, plus equality and the third part
import itertools
pts = [x + y * I for x, y in itertools.product(range(-3, 4), repeat=2)]
all_tri = all(ab(p + q) <= ab(p) + ab(q) for p in pts for q in pts)
ok("ex5 |z1+z2| <= |z1|+|z2| on grid", all_tri)
ok("ex5 |z1|-|z2| <= |z1+z2| on grid", all(ab(p) - ab(q) <= ab(p + q) for p in pts for q in pts))
ok("ex5 |z1-z2| <= |z1|+|z2| on grid", all(ab(p - q) <= ab(p) + ab(q) for p in pts for q in pts))
ok("ex5 equality z1=1,z2=-1", ab(1 - (-1)) == 2 == ab(1) + ab(-1))
ok("ex5 strict z1=1,z2=i", ab(1 - I) == sp.sqrt(2) and sp.sqrt(2) < 2)

# ex6 Bagrut rhombus
zz = 3 + 2 * I
iz = sp.expand(I * zz)
Bz, Cz, Dz = sp.expand(2 * iz), -zz, sp.expand(-2 * iz)
ok("ex6 iz", iz == -2 + 3 * I)
ok("ex6 B", Bz == -4 + 6 * I)
ok("ex6 C", Cz == -3 - 2 * I)
ok("ex6 D", Dz == 4 - 6 * I)
ok("ex6 AC", ab(zz - Cz) == 2 * sp.sqrt(13))
ok("ex6 BD", ab(Bz - Dz) == 4 * sp.sqrt(13))
ok("ex6 BD = 2AC", ab(Bz - Dz) == 2 * ab(zz - Cz))
ok("ex6 sides all sqrt65",
   {sp.simplify(ab(P - Q)) for P, Q in [(zz, Bz), (Bz, Cz), (Cz, Dz), (Dz, zz)]} == {sp.sqrt(65)})
ok("ex6 AB = |-7+4i|", zz - Bz == 7 - 4 * I)
ok("ex6 diagonals perpendicular", sp.re(sp.expand((zz - Cz) * cj(Bz - Dz))) == 0)
ok("ex6 B in quadrant 2", sp.re(Bz) < 0 < sp.im(Bz))
ok("ex6 -2iz in quadrant 4", sp.re(-Bz) > 0 > sp.im(-Bz))
ok("ex6 O midpoint of both", (zz + Cz) / 2 == 0 and (Bz + Dz) / 2 == 0)

# ---------------- Practice A ----------------
p1, p2 = 2 + 3 * I, 4 - I
ok("A1 sum", p1 + p2 == 6 + 2 * I)
ok("A1 diff", p1 - p2 == -2 + 4 * I)
ok("A1 reverse", p2 - p1 == 2 - 4 * I)
ok("A1 2z1-z2", sp.expand(2 * p1 - p2) == 7 * I)
ok("A2 |3-4i|", ab(3 - 4 * I) == 5)
ok("A2 |-5+12i|", ab(-5 + 12 * I) == 13)
ok("A2 |7i|", ab(7 * I) == 7)
ok("A2 |-6|", ab(sp.Integer(-6)) == 6)
ok("A2 |1+i|", ab(1 + I) == sp.sqrt(2))
ok("A3 (1)", ab((-2 + I) - (4 - 7 * I)) == 10)
ok("A3 (2)", ab((1 + 2 * I) - (1 + 9 * I)) == 7)
ok("A3 (3)", ab(3 - (-4 * I)) == 5)
zA = 3 - 2 * I
ok("A4 conj", cj(zA) == 3 + 2 * I)
ok("A4 sum", sp.expand(zA + cj(zA)) == 6)
ok("A4 diff", sp.expand(zA - cj(zA)) == -4 * I)
ok("A4 product", sp.expand(zA * cj(zA)) == 13)
ok("A4 |z|^2", ab(zA) ** 2 == 13)
ok("A4 conj -5i", cj(-5 * I) == 5 * I)
ok("A4 conj 7", cj(sp.Integer(7)) == 7)
ok("A4 quadrants", sp.re(zA) > 0 > sp.im(zA) and sp.re(cj(zA)) > 0 < sp.im(cj(zA)))
k = sp.symbols("k", real=True)
zk = sp.expand((k + 2 * I) * (3 - I))
ok("A5 form", same(zk, (3 * k + 2) + (6 - k) * I))
ok("A5 real k=6", sp.im(zk.subs(k, 6)) == 0)
ok("A5 real value 20", zk.subs(k, 6) == 20)
ok("A5 k via solve", sp.solve(sp.im(zk), k) == [6])
ok("A5 pure imaginary k", sp.solve(sp.re(zk), k) == [R(-2, 3)])
ok("A5 pure imaginary value", sp.simplify(zk.subs(k, R(-2, 3))) == R(20, 3) * I)
ok("A5 conj check k=6", sp.expand(cj(6 + 2 * I) * cj(3 - I)) == 20)

# ---------------- Practice B ----------------
A1, B1, C1 = -1 + 2 * I, 3 + I, 2 + 5 * I
D1 = A1 + C1 - B1
ok("B1 D", D1 == -2 + 6 * I)
ok("B1 centre AC", (A1 + C1) / 2 == R(1, 2) + R(7, 2) * I)
ok("B1 centre BD", (B1 + D1) / 2 == R(1, 2) + R(7, 2) * I)
ok("B1 AB vector", B1 - A1 == 4 - I)
ok("B1 AD vector", D1 - A1 == -1 + 4 * I)
ok("B1 |AB|", ab(B1 - A1) == sp.sqrt(17))
ok("B1 |AD|", ab(D1 - A1) == sp.sqrt(17))
A2, B2, C2 = 1 + I, 7 + I, 4 + 5 * I
ok("B2 AB", ab(B2 - A2) == 6)
ok("B2 AC", ab(C2 - A2) == 5)
ok("B2 BC", ab(C2 - B2) == 5)
ok("B2 perimeter", 6 + 5 + 5 == 16)
ok("B2 area", R(1, 2) * 6 * (sp.im(C2) - sp.im(A2)) == 12)
x, y = sp.symbols("x y", real=True)
sol = sp.solve([sp.re(sp.expand((x + y * I) + 2 * (x - y * I))) - 6,
                sp.im(sp.expand((x + y * I) + 2 * (x - y * I))) + 5], [x, y], dict=True)
ok("B3(1)", sol == [{x: 2, y: 5}])
ok("B3(1) check", sp.expand((2 + 5 * I) + 2 * (2 - 5 * I)) == 6 - 5 * I)
ok("B3(2) a", sp.solve(2 * x - 2, x) == [1])
ok("B3(2) b", sorted(sp.solve(1 + y**2 - 5, y)) == [-2, 2])
ok("B3(2) result", sp.expand((1 - 2 * I) * (1 + 2 * I)) == 5 and (1 - 2 * I) + (1 + 2 * I) == 2)
q1, q2 = 3 + 4 * I, -5 + 12 * I
ok("B4 |z1|", ab(q1) == 5)
ok("B4 |z2|", ab(q2) == 13)
ok("B4 sum", q1 + q2 == -2 + 16 * I)
ok("B4 |sum|", ab(q1 + q2) == sp.sqrt(260))
ok("B4 |sum| approx", abs(float(sp.sqrt(260)) - 16.12) < 0.005)
ok("B4 diff", q1 - q2 == 8 - 8 * I)
ok("B4 |diff|", ab(q1 - q2) == 8 * sp.sqrt(2))
ok("B4 |diff| approx", abs(float(8 * sp.sqrt(2)) - 11.31) < 0.005)
ok("B4 ineq 1", ab(q1 + q2) <= 18)
ok("B4 ineq 2", 5 - 13 == -8 and -8 <= ab(q1 + q2))
ok("B4 ineq 3", ab(q1 - q2) <= 18)
e1, e2 = 1 + 2 * I, 3 + 6 * I
ok("B4 equality", e2 == 3 * e1 and ab(e1 + e2) == 4 * sp.sqrt(5) == ab(e1) + ab(e2))
s = 4 + 3 * I
ok("B5 iz", sp.expand(I * s) == -3 + 4 * I)
ok("B5 -z", -s == -4 - 3 * I)
ok("B5 -iz", sp.expand(-I * s) == 3 - 4 * I)
ok("B5 moduli", {ab(v) for v in [s, I * s, -s, -I * s]} == {5})
ok("B5 diagonal", ab(2 * s) == 10 and ab(2 * I * s) == 10)
ok("B5 perpendicular", sp.re(sp.expand(s * cj(I * s))) == 0)
ok("B5 side", ab(sp.expand(I * s - s)) == 5 * sp.sqrt(2))
ok("B5 side vector", sp.expand(I * s - s) == -7 + I)
ok("B5 area", ab(sp.expand(I * s - s)) ** 2 == 50 == R(10**2, 2))

# ---------------- Practice C ----------------
ok("C1 numeric instance", ab(3 + 4 * I + (1 - 2 * I)) ** 2 + ab(3 + 4 * I - (1 - 2 * I)) ** 2
   == 2 * ab(3 + 4 * I) ** 2 + 2 * ab(1 - 2 * I) ** 2)
ok("C1 example 2 value", 34 + 18 == 52)
zc = 2 + I
iz2 = sp.expand(I * zc)
B3, C3, D3 = sp.expand(3 * iz2), -zc, sp.expand(-3 * iz2)
ok("C2 iz", iz2 == -1 + 2 * I)
ok("C2 B", B3 == -3 + 6 * I)
ok("C2 C", C3 == -2 - I)
ok("C2 D", D3 == 3 - 6 * I)
ok("C2 B quadrant 2", sp.re(B3) < 0 < sp.im(B3))
ok("C2 AC", ab(zc - C3) == 2 * sp.sqrt(5))
ok("C2 BD", ab(B3 - D3) == 6 * sp.sqrt(5))
ok("C2 BD=3AC", ab(B3 - D3) == 3 * ab(zc - C3))
ok("C2 area", R(1, 2) * ab(zc - C3) * ab(B3 - D3) == 30)
ok("C2 BD vector", B3 - D3 == -6 + 12 * I and ab(6 - 12 * I) == sp.sqrt(180) == 6 * sp.sqrt(5))
g1, g2, g3 = 1 + 2 * I, 7 - 4 * I, -2 + 5 * I
G = (g1 + g2 + g3) / 3
M = (g2 + g3) / 2
ok("C3 sum", g1 + g2 + g3 == 6 + 3 * I)
ok("C3 G", G == 2 + I)
ok("C3 M", M == R(5, 2) + R(1, 2) * I)
ok("C3 M - z1", M - g1 == R(3, 2) - R(3, 2) * I)
ok("C3 on median", g1 + R(2, 3) * (M - g1) == G)
ok("C3 ratio 2:1", ab(G - g1) == 2 * ab(M - G))
ok("C3 other medians", g2 + R(2, 3) * ((g1 + g3) / 2 - g2) == G
   and g3 + R(2, 3) * ((g1 + g2) / 2 - g3) == G)
ok("C3 point 1:2 on z1z2", g1 + R(1, 3) * (g2 - g1) == 3)
Z1s, Z2s, Z3s = sp.symbols("Z1 Z2 Z3")
ok("C3 general", same(Z1s + R(2, 3) * ((Z2s + Z3s) / 2 - Z1s), (Z1s + Z2s + Z3s) / 3))

# ---------------- Comprehension check ----------------
ok("Q1 quadrant 4", sp.re(3 - 4 * I) > 0 > sp.im(3 - 4 * I))
ok("Q1 |z|", ab(3 - 4 * I) == 5)
ok("Q1 conj", cj(3 - 4 * I) == 3 + 4 * I)
ok("Q2 vector", (2 + 3 * I) - (1 + I) == 1 + 2 * I)
ok("Q2 distance", ab(1 + 2 * I) == sp.sqrt(5))
ok("Q3 counterexample", ab(1 + I) == sp.sqrt(2) and sp.sqrt(2) < 2)
zq = -2 + I
ok("Q4 z conj z", sp.expand(zq * cj(zq)) == 5)
ok("Q4 z^2", sp.expand(zq**2) == 3 - 4 * I)
ok("Q5 a", sp.solve(2 * x - 10, x) == [5])
ok("Q5 b", sorted(sp.solve(25 + y**2 - 29, y)) == [-2, 2])
ok("Q5 result", sp.expand((5 + 2 * I) * (5 - 2 * I)) == 29)
ok("Q6 midpoint", ((-1 + 4 * I) + 5) / 2 == 2 + 2 * I)
ok("Q7 |3i|>|2i|", ab(3 * I) > ab(2 * I))

print(f"\n{count} checks passed")
