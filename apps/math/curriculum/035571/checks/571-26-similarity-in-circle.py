"""Checks for lesson 26 (571-26-similarity-in-circle.md).
Run: python3 -I 571-26-similarity-in-circle.py

Every numeric answer in the lesson is recomputed with exact values and asserted.
Every similarity and every relation between segments is checked on a coordinate
instance of the configuration. Points are complex numbers (floating point,
tolerance 1e-9).
"""
import cmath
import math

import sympy as sp

count = 0
R = sp.Rational
EPS = 1e-9


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def near(a, b):
    return abs(a - b) < EPS


def pt(deg, r=1.0, c=0j):
    return c + r * cmath.exp(1j * math.radians(deg))


def d(X, Y):
    return abs(X - Y)


def ang(X, V, Y):
    """Angle XVY in degrees (0..180)."""
    return abs(math.degrees(cmath.phase((X - V) / (Y - V))))


def meet(X, u, Y, v):
    """Intersection of the lines X + t u and Y + s v."""
    den = (u.conjugate() * v).imag
    t = ((Y - X).conjugate() * v).imag / den
    return X + t * u


def second(X, u, c, r):
    """Second intersection of the line X + t u with the circle (c, r), X on the circle."""
    t = -2 * ((X - c).conjugate() * u).real / abs(u) ** 2
    return X + t * u


def on_line(X, Y, Z):
    return near(((Y - X).conjugate() * (Z - X)).imag, 0)


def between(X, M, Y):
    return on_line(X, M, Y) and near(d(X, M) + d(M, Y), d(X, Y))


def parallel(u, v):
    return near((u.conjugate() * v).imag, 0)


def similar(T1, T2):
    """Triangles with vertices in corresponding order: equal angles, proportional sides."""
    (A, B, C), (D, E, F) = T1, T2
    k = d(A, B) / d(D, E)
    return (near(ang(B, A, C), ang(E, D, F)) and near(ang(A, B, C), ang(D, E, F))
            and near(ang(A, C, B), ang(D, F, E))
            and near(d(B, C) / d(E, F), k) and near(d(A, C) / d(D, F), k))


def area(X, Y, Z):
    return abs(((Y - X).conjugate() * (Z - X)).imag) / 2


def on_circle(c, r, *pts):
    return all(near(d(c, X), r) for X in pts)


def circum(X, Y, Z):
    """Circumcentre of the triangle XYZ."""
    return meet((X + Y) / 2, 1j * (Y - X), (X + Z) / 2, 1j * (Z - X))


def tangent_point(P, c, r, sign=1):
    """A tangency point of a tangent from P to the circle (c, r)."""
    w = P - c
    L = abs(w)
    return c + (r * r / w.conjugate()) * (1 + sign * 1j * math.sqrt(L * L - r * r) / r)


# ---------------------------------------------------------------- explanation
# Part 2: intersecting chords, generic instance on the unit circle.
A, B, C, D = pt(160), pt(-30), pt(80), pt(250)
P = meet(A, B - A, C, D - C)
ok("expl 2: P inside both chords", between(A, P, B) and between(C, P, D))
ok("expl 2: angle CAB = angle CDB", near(ang(C, A, B), ang(C, D, B)))
ok("expl 2: APC ~ DPB", similar((A, P, C), (D, P, B)))
ok("expl 2: PA*PB = PC*PD", near(d(P, A) * d(P, B), d(P, C) * d(P, D)))

# Part 3: tangent and secant.
P = complex(-2.4, 0.6)
A, B = complex(-0.8, 0.6), complex(0.8, 0.6)
T = tangent_point(P, 0j, 1.0)
ok("expl 3: A, B, T on the circle, PT tangent",
   on_circle(0j, 1.0, A, B, T) and near(ang(P, T, 0j), 90))
ok("expl 3: angle PTA = angle PBT", near(ang(P, T, A), ang(P, B, T)))
ok("expl 3: PTA ~ PBT", similar((P, T, A), (P, B, T)))
ok("expl 3: PT^2 = PA*PB", near(d(P, T) ** 2, d(P, A) * d(P, B)))
ok("expl 3: TA/BT = PT/PB", near(d(T, A) / d(B, T), d(P, T) / d(P, B)))

# Part 4: two secants.
P = complex(3, 0.5)
A = pt(20)
B = second(A, A - P, 0j, 1.0)
C = pt(-40)
D = second(C, C - P, 0j, 1.0)
ok("expl 4: A between P,B and C between P,D", between(P, A, B) and between(P, C, D))
ok("expl 4: opposite angles of ABDC sum to 180", near(ang(A, C, D) + ang(A, B, D), 180))
ok("expl 4: angle PCA = angle PBD", near(ang(P, C, A), ang(P, B, D)))
ok("expl 4: PAC ~ PDB", similar((P, A, C), (P, D, B)))
ok("expl 4: PA*PB = PC*PD", near(d(P, A) * d(P, B), d(P, C) * d(P, D)))

# ---------------------------------------------------------------- examples
x = sp.symbols('x', positive=True)
# Example 1: PA=3, PB=8, PC=4, AC=5 -> right angle at P.
ok("ex1: PD = 6", sp.solve(sp.Eq(R(3) / x, R(4, 8)), x) == [6])
ok("ex1: BD = 10", sp.solve(sp.Eq(R(4, 8), 5 / x), x) == [10])
P = 0j
A, B, C, D = complex(-3, 0), complex(8, 0), complex(0, 4), complex(0, -6)
O = circum(A, B, C)
ok("ex1: instance, four points on one circle", on_circle(O, d(O, A), A, B, C, D))
ok("ex1: instance AC = 5, APC ~ DPB, BD = 10",
   near(d(A, C), 5) and similar((A, P, C), (D, P, B)) and near(d(B, D), 10))

# Example 2: PA=2, AB=6, TA=3.
ok("ex2: PT = 4", sp.sqrt(2 * 8) == 4)
ok("ex2: TB = 6", sp.solve(sp.Eq(R(4, 8), 3 / x), x) == [6])
P, A, B = 0j, complex(2, 0), complex(8, 0)
T = 4 * cmath.exp(1j * math.acos(11 / 16))
ok("ex2: instance PT = 4, TA = 3", near(d(P, T), 4) and near(d(T, A), 3))
O = circum(A, B, T)
ok("ex2: instance, PT tangent to the circle through A, B, T", near(ang(P, T, O), 90))
ok("ex2: instance PTA ~ PBT, TB = 6", similar((P, T, A), (P, B, T)) and near(d(T, B), 6))

# Example 3: PA=4, AB=6, PC=5.
ok("ex3: PD = 8, CD = 3", sp.solve(sp.Eq(R(4) / x, R(5, 10)), x) == [8] and 8 - 5 == 3)
ok("ex3: products agree", 4 * 10 == 5 * 8)

# Example 4: midpoint of an arc.
A, B, M, C = pt(200), pt(-20), pt(90), pt(-70)
D = meet(M, C - M, A, B - A)
ok("ex4: M is the midpoint of arc AB, D between A,B and M,C",
   near(d(M, A), d(M, B)) and between(A, D, B) and between(M, D, C))
ok("ex4: angle MAB = angle MCA", near(ang(M, A, B), ang(M, C, A)))
ok("ex4: MAD ~ MCA", similar((M, A, D), (M, C, A)))
ok("ex4: MA^2 = MD*MC", near(d(M, A) ** 2, d(M, D) * d(M, C)))
C2 = pt(-110)
D2 = meet(M, C2 - M, A, B - A)
ok("ex4: also for another C", near(d(M, A) ** 2, d(M, D2) * d(M, C2)))

# Example 5: summer 2022 A, question 4 b-d.
Rs = sp.symbols('R', positive=True)
sol = sp.solve(sp.Eq(64, Rs * 3 * Rs), Rs)
ok("ex5 c: R = 8/sqrt(3) = 8 sqrt(3)/3", sol == [8 * sp.sqrt(3) / 3] and sp.simplify(8 / sp.sqrt(3) - sol[0]) == 0)
r = 8 / math.sqrt(3)
O = 0j
A, C, D = complex(-2 * r, 0), complex(-r, 0), complex(r, 0)
B = tangent_point(A, O, r)
G = meet(D, B - D, A, 1j)
ok("ex5: AB tangent at B, B between D and G, AG perpendicular to AD",
   near(ang(A, B, O), 90) and between(D, B, G) and near(ang(G, A, D), 90))
alpha = ang(A, D, B)
ok("ex5 (part a, given): angles ABG = AGB = 90 - alpha, AB = AG",
   near(ang(A, B, G), 90 - alpha) and near(ang(A, G, B), 90 - alpha) and near(d(A, B), d(A, G)))
ok("ex5: AG = 8 and AC = DC/2", near(d(A, G), 8) and near(d(A, C), d(D, C) / 2))
ok("ex5 b: angle ABC = angle ADB", near(ang(A, B, C), ang(A, D, B)))
ok("ex5 b: ABC ~ ADB", similar((A, B, C), (A, D, B)))
ok("ex5 b: AB/AC = DB/BC", near(d(A, B) / d(A, C), d(D, B) / d(B, C)))
ok("ex5 c: AB^2 = AC*AD, AD = 3R", near(d(A, B) ** 2, d(A, C) * d(A, D)) and near(d(A, D), 3 * r))
ok("ex5 d1: angle DBC = 90, ADG ~ BDC", near(ang(D, B, C), 90) and similar((A, D, G), (B, D, C)))
ok("ex5 d2: BC = R, DB = R sqrt(3)", near(d(B, C), r) and near(d(D, B), r * math.sqrt(3)))
ok("ex5 d2: AD/BD = sqrt(3)", near(d(A, D) / d(B, D), math.sqrt(3))
   and sp.simplify(3 / sp.sqrt(3) - sp.sqrt(3)) == 0)
ok("ex5 d2: S_ADG = 3 S_BDC", near(area(A, D, G), 3 * area(B, D, C)))

# ---------------------------------------------------------------- practice
ok("A1: PD = 6", sp.solve(sp.Eq(2 * 9, 3 * x), x) == [6])
ok("A2: PB = 9, AB = 5", sp.solve(sp.Eq(36, 4 * x), x) == [9] and 9 - 4 == 5)
ok("A3: PD = 6, CD = 2", sp.solve(sp.Eq(3 * 8, 4 * x), x) == [6] and 6 - 4 == 2)
ok("A4: PA = 6, AB = 12", sp.solve(sp.Eq(x ** 2, 4 * 9), x) == [6])

# B1: diameter 10, P at distance 3 from the centre.
ok("B1: half chord 4, chord 8", sp.solve(sp.Eq(x ** 2, 2 * 8), x) == [4])
E, F, P = complex(-5, 0), complex(5, 0), complex(-3, 0)
A, B = complex(-3, 4), complex(-3, -4)
ok("B1: instance on the circle, PE = 2, PF = 8", on_circle(0j, 5, A, B) and near(d(P, E), 2) and near(d(P, F), 8))
ok("B1: instance APE ~ FPB, AB = 8", similar((A, P, E), (F, P, B)) and near(d(A, B), 8))

# B2
rr = sp.symbols('r', positive=True)
ok("B2: r = 5", sp.solve(sp.Eq(144, 8 * (8 + 2 * rr)), rr) == [5])
P = complex(-13, 0)
T = tangent_point(P, 0j, 5)
ok("B2: instance PT = 12, PA = 8", near(d(P, T), 12) and near(d(P, complex(-5, 0)), 8))

# B3
ok("B3 a: PD = 8", sp.solve(sp.Eq(4 * 6, 3 * x), x) == [8])
ok("B3 b: 1/4", R(4, 8) ** 2 == R(1, 4) and R(3, 6) == R(4, 8))
P = 0j
A, B = complex(-4, 0), complex(6, 0)
u = cmath.exp(1j * math.radians(70))
C, D = 3 * u, -8 * u
O = circum(A, B, C)
ok("B3: instance, four points on one circle", on_circle(O, d(O, A), A, B, C, D))
ok("B3: instance APC ~ DPB, area ratio 1/4",
   similar((A, P, C), (D, P, B)) and near(area(A, P, C) / area(D, P, B), 0.25))

# B4: PA=4, AB=8, PC=6, AC=3.
ok("B4 a: PD = 8", sp.solve(sp.Eq(R(4) / x, R(6, 12)), x) == [8])
ok("B4 a: BD = 6", sp.solve(sp.Eq(R(6, 12), 3 / x), x) == [6])
P = 0j
A, B = complex(4, 0), complex(12, 0)
th = math.acos((16 + 36 - 9) / (2 * 4 * 6))
C, D = 6 * cmath.exp(1j * th), 8 * cmath.exp(1j * th)
O = circum(A, B, C)
ok("B4: instance AC = 3, four points on one circle", near(d(A, C), 3) and on_circle(O, d(O, A), A, B, C, D))
ok("B4: instance PAC ~ PDB, BD = 6", similar((P, A, C), (P, D, B)) and near(d(B, D), 6))
S = area(P, A, C)
ok("B4 b: S_PDB = 4S, quadrilateral 3S", near(area(P, D, B), 4 * S)
   and near(area(A, B, D) + area(A, D, C), 3 * S))

# C1: PA = AB.
P = complex(-2.4, 0.6)
A, B = complex(-0.8, 0.6), complex(0.8, 0.6)
ok("C1: instance PA = AB", near(d(P, A), d(A, B)))
for sign in (1, -1):
    T = tangent_point(P, 0j, 1.0, sign)
    ok(f"C1 a ({sign}): PTA ~ PBT", similar((P, T, A), (P, B, T)))
    ok(f"C1 b ({sign}): PT/PA = sqrt(2)", near(d(P, T) / d(P, A), math.sqrt(2)))
    ok(f"C1 c ({sign}): TB/TA = sqrt(2)", near(d(T, B) / d(T, A), math.sqrt(2)))
    ok(f"C1 d ({sign}): S_TAB = S_PTA, S_PBT = 2S",
       near(area(T, A, B), area(P, T, A)) and near(area(P, B, T), 2 * area(P, T, A)))
ok("C1 c: 2/sqrt(2) = sqrt(2)", sp.simplify(2 / sp.sqrt(2) - sp.sqrt(2)) == 0)

# C2: summer 2023 B, question 4.
q = math.sqrt(2)
K = 0j
E, A = complex(-1.5 * q, -1.5 * q), complex(1.5 * q, -1.5 * q)
D, C = complex(2 * q, 2 * q), complex(-2 * q, 2 * q)
O = circum(C, D, E)
rad = d(O, C)
ok("C2: A, C, D, E on one circle", on_circle(O, rad, A, C, D, E))
ok("C2: CD || EA, K is the meeting point of ED and AC",
   parallel(D - C, A - E) and between(E, K, D) and between(A, K, C))
B = meet(C, 1j * (C - O), E, A - E)
ok("C2: BC tangent, order B, E, A", near(ang(B, C, O), 90) and between(B, E, A))
ok("C2: given AK = 3, ED = 7", near(d(A, K), 3) and near(d(E, D), 7))
ok("C2: given BC = 35/sqrt(32)", near(d(B, C), 35 / math.sqrt(32)))
ok("C2: given angle CAE = 45", near(ang(C, A, E), 45))
ok("C2 a: angle BCE = angle CDE, angle CEB = angle DCE",
   near(ang(B, C, E), ang(C, D, E)) and near(ang(C, E, B), ang(D, C, E)))
ok("C2 a: CEB ~ DCE", similar((C, E, B), (D, C, E)))
ok("C2 b: angle KEA = angle KAE, KE = 3, KD = 4",
   near(ang(K, E, A), ang(K, A, E)) and near(d(K, E), 3) and near(d(K, D), 4))
S = area(C, E, K)
ok("C2 b: S_CKD = 4S/3", near(area(C, K, D), 4 * S / 3))
ok("C2 c: S_DCE = 7S/3", near(area(D, C, E), 7 * S / 3))
ok("C2 c: ratio 5/sqrt(32), squared 25/32",
   sp.simplify((35 / sp.sqrt(32)) / 7 - 5 / sp.sqrt(32)) == 0 and (5 / sp.sqrt(32)) ** 2 == R(25, 32))
ok("C2 c: 25/32 * 7/3 = 175/96", R(25, 32) * R(7, 3) == R(175, 96))
ok("C2 c: S_CEB = 175S/96", near(area(C, E, B), 175 * S / 96))
ok("C2 d: angle COE = 2 angle CAE = angle CKE",
   near(ang(C, O, E), 2 * ang(C, A, E)) and near(ang(C, O, E), ang(C, K, E)))
ok("C2 e: both angles are 90", near(ang(C, O, E), 90) and near(ang(C, K, E), 90))
M = (C + E) / 2
ok("C2 e: E, C, O, K on the circle with diameter CE", on_circle(M, d(C, E) / 2, E, C, O, K))

# ---------------------------------------------------------------- self-check
ok("self1: PD = 4", sp.solve(sp.Eq(2 * 6, 3 * x), x) == [4])
ok("self2: PB = 20, AB = 15", R(100, 5) == 20 and 20 - 5 == 15)
ok("self5: PD = 8", sp.solve(sp.Eq(2 * 12, 3 * x), x) == [8])

print(f"\n{count} checks passed")
