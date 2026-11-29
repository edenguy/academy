"""Checks for lesson 24 (571-24-similarity-theorems.md).
Run: python3 -I 571-24-similarity-theorems.py

Every numeric answer in the lesson is recomputed with exact values and asserted.
Every similarity (and congruence) claimed in a solution is checked on a coordinate
instance: equal corresponding angles and proportional corresponding sides. Circle
configurations use points given as complex numbers (floating point, tolerance 1e-9).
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


def congruent(T1, T2):
    (A, B, C), (D, E, F) = T1, T2
    return similar(T1, T2) and near(d(A, B), d(D, E))


def tri(ab, ac, bc):
    """Triangle with given sides: A at the origin, B on the x-axis."""
    x = (ab**2 + ac**2 - bc**2) / (2 * ab)
    return 0j, complex(ab, 0), complex(x, math.sqrt(ac**2 - x**2))


# ---------- Explanation ----------
A, B, C = tri(10, 7, 9)
for t in (0.25, 0.4, 0.7):
    D, E = A + t * (B - A), A + t * (C - A)
    ok(f"expl t={t}: DE parallel BC gives ADE ~ ABC", similar((A, D, E), (A, B, C)))
    ok(f"expl t={t}: DE/BC = AD/AB", near(d(D, E) / d(B, C), d(A, D) / d(A, B)))
    ok(f"expl t={t}: DE/BC is not AD/DB", not near(d(D, E) / d(B, C), d(A, D) / d(D, B)))
# trapezoid diagonals
A, B, Cc, Dd = complex(1, 4), complex(6, 4), complex(9, 0), complex(-1, 0)
O = meet(A, Cc - A, B, Dd - B)
ok("expl: trapezoid, AOB ~ COD", similar((A, O, B), (Cc, O, Dd)))
ok("expl: trapezoid, AO/OC = BO/OD = AB/CD",
   near(d(A, O) / d(O, Cc), d(A, B) / d(Cc, Dd)) and near(d(B, O) / d(O, Dd), d(A, B) / d(Cc, Dd)))
# altitude to the hypotenuse
A, B, C = 0j, complex(3, 0), complex(0, 5)
D = meet(B, C - B, A, 1j * (C - B))
ok("expl: altitude, ABD ~ CBA", similar((A, B, D), (C, B, A)))
ok("expl: altitude, AB^2 = BD*BC", near(d(A, B) ** 2, d(B, D) * d(B, C)))
ok("expl: congruent triangles have ratio 1", congruent(tri(5, 6, 7), tri(5, 6, 7)))
# s.s.a. is not a similarity criterion: two different triangles with AB = 8, AC = 5, angle B = 30
xs = sp.solve(sp.Eq(sp.symbols("x") ** 2 + 64 - 16 * sp.symbols("x") * sp.cos(sp.pi / 6), 25), sp.symbols("x"))
ok("mistake 2: s.s.a. gives two different triangles", len(xs) == 2 and all(v > 0 for v in xs) and xs[0] != xs[1])

# ---------- Examples ----------
ok("ex1: DE = 6", R(15) * R(4, 10) == 6)
A, B, C = tri(10, 8, 15)
D, E = A + 0.4 * (B - A), A + 0.4 * (C - A)
ok("ex1: instance DE = 6", near(d(D, E), 6) and parallel(E - D, C - B))

A, B, C = tri(12, 8, 10)
D, E = A + (4 / 12) * (B - A), A + (6 / 8) * (C - A)
ok("ex2: ratios 4/8 = 6/12 = 1/2", R(4, 8) == R(6, 12) == R(1, 2))
ok("ex2: ADE ~ ACB", similar((A, D, E), (A, C, B)))
ok("ex2: DE = 5", near(d(D, E), 5))
ok("ex2: DE not parallel to BC", not parallel(E - D, C - B) and R(4, 12) != R(6, 8))

ok("ex3: ratios all 2/3", R(4, 6) == R(6, 9) == R(8, 12) == R(2, 3))
ok("ex3: instance similar", similar(tri(4, 6, 8), tri(6, 9, 12)))
ok("ex3: triangles exist", 4 + 6 > 8 and 6 + 9 > 12)

ok("ex4: AB = 6", sp.sqrt(4 * 9) == 6)
ok("ex4: AD = 2*sqrt(5)", sp.sqrt(6**2 - 4**2) == 2 * sp.sqrt(5))
A, B, C = 0j, complex(6, 0), complex(0, math.sqrt(45))
D = meet(B, C - B, A, 1j * (C - B))
ok("ex4: instance BD = 4, DC = 5", near(d(B, D), 4) and near(d(D, C), 5))
ok("ex4: instance AD", near(d(A, D), 2 * math.sqrt(5)))
ok("ex4: ABD ~ CBA", similar((A, B, D), (C, B, A)))

ok("ex5: AO = 4.5, OC = 7.5", (R(3, 8) * 12, R(5, 8) * 12) == (R(9, 2), R(15, 2)))
Dd, Cc = 0j, complex(10, 0)
# choose A, B at height h with AB = 6 and AC = 12
h = 5.0
ax = 10 - math.sqrt(144 - h * h)
A, B = complex(ax, h), complex(ax + 6, h)
O = meet(A, Cc - A, B, Dd - B)
ok("ex5: instance AC = 12", near(d(A, Cc), 12))
ok("ex5: instance AO = 4.5", near(d(A, O), 4.5))
ok("ex5: instance OC = 7.5", near(d(O, Cc), 7.5))
ok("ex5: AOB ~ COD", similar((A, O, B), (Cc, O, Dd)))

# Example 6: Bagrut summer 2026 B, question 4 a-c (equilateral triangle in a circle)
A, B, C = pt(90), pt(210), pt(330)
side = d(B, C)
for cd in (2 / 3, 0.4, 1.7):
    D = C + cd * side * (C - B) / side
    E = second(A, D - A, 0j, 1.0)
    ok(f"ex6 CD={cd:.2f}: E between A and D", between(A, E, D))
    ok(f"ex6 CD={cd:.2f}: angle AEB = 60", near(ang(A, E, B), 60))
    ok(f"ex6 CD={cd:.2f}: angle BEC = 60", near(ang(B, E, C), 60))
    ok(f"ex6 CD={cd:.2f}: angle CED = 60", near(ang(C, E, D), 60))
    ok(f"ex6 CD={cd:.2f}: angle EAB = angle ECD", near(ang(E, A, B), ang(E, C, D)))
    ok(f"ex6 CD={cd:.2f}: AEB ~ CED", similar((A, E, B), (C, E, D)))
    ok(f"ex6 CD={cd:.2f}: AE/CE = BC/CD", near(d(A, E) / d(C, E), d(B, C) / d(C, D)))

# ---------- Practice ----------
ok("A1: DE = 4", R(12) * R(3, 9) == 4)
ok("A2: third angle 70", 180 - 50 - 60 == 70)
ok("A3: 5/10 = 6/12 but 7/15 differs", R(5, 10) == R(6, 12) and R(7, 15) != R(1, 2))
ok("A3: not similar on the instance", not similar(tri(5, 6, 7), tri(10, 12, 15)))
ok("A4: EF = 9, DF = 12", (6 / R(2, 3), 8 / R(2, 3)) == (9, 12))
ok("A4: instance", similar(tri(4, 8, 6), tri(6, 12, 9)))

O = 0j
A, C = complex(3, 0), complex(0, 4)          # OA = 3, OC = 4, AC = 5
B, Dd = complex(-8, 0), complex(0, -6)       # OB = 8 on line AO, OD = 6 on line CO
ok("B1: AC = 5 and O between A, B and between C, D",
   near(d(A, C), 5) and between(A, O, B) and between(C, O, Dd))
ok("B1a: OAC ~ ODB", similar((O, A, C), (O, Dd, B)))
ok("B1b: DB = 10", near(d(Dd, B), 10))

ok("B2: AB = 15", sp.sqrt(9 * 25) == 15)
ok("B2: AC = 20", sp.sqrt(25**2 - 15**2) == 20)
ok("B2: AD = 12", sp.sqrt(15**2 - 9**2) == 12)
A, B, C = 0j, complex(15, 0), complex(0, 20)
D = meet(B, C - B, A, 1j * (C - B))
ok("B2: instance BD = 9, DC = 16, AD = 12", near(d(B, D), 9) and near(d(D, C), 16) and near(d(A, D), 12))
ok("B2: ABD ~ CBA", similar((A, B, D), (C, B, A)))

A, B = 0j, complex(2, 5)
Dd = complex(9, 0)
C = B + Dd - A                               # parallelogram ABCD
C = C * (20 / abs(C))                        # scale so AC = 20 (A is the origin)
B, Dd = B * (20 / abs(complex(11, 5))), Dd * (20 / abs(complex(11, 5)))
E = A + (Dd - A) / 3
F = meet(A, C - A, B, E - B)
ok("B3: parallelogram, AC = 20", near(d(A, C), 20) and near(abs(B + Dd - C), 0))
ok("B3a: AFE ~ CFB", similar((A, F, E), (C, F, B)))
ok("B3b: AF = 5", near(d(A, F), 5))

# B4: Bagrut summer 2025 A, question 1 b
A, C, B, Dd = complex(0, 3), complex(0, -4), complex(3, 0), complex(-4, 0)
O = 0j
ok("B4: AB parallel CD", parallel(B - A, C - Dd))
ok("B4: O is the intersection of the diagonals", between(A, O, C) and between(B, O, Dd))
ok("B4: given angle BAO = angle CDO", near(ang(B, A, O), ang(C, Dd, O)))
ok("B4(1): OA = OB and OC = OD", near(d(O, A), d(O, B)) and near(d(O, C), d(O, Dd)))
ok("B4(1): AOD congruent BOC", congruent((A, O, Dd), (B, O, C)))
ok("B4(1): AD = BC", near(d(A, Dd), d(B, C)))
F = meet(O, C - Dd, B, C - B)
ok("B4(2): F on side BC", between(B, F, C))
ok("B4(2): CD = 4*sqrt(2)", near(d(C, Dd), 4 * math.sqrt(2)) and sp.sqrt(32) == 4 * sp.sqrt(2))
ok("B4(2): BOF ~ BDC", similar((B, O, F), (B, Dd, C)))
ok("B4(2): OF = 12*sqrt(2)/7", near(d(O, F), 12 * math.sqrt(2) / 7))
ok("B4(2): exact value", R(3, 7) * 4 * sp.sqrt(2) == 12 * sp.sqrt(2) / 7)
# general (non-perpendicular) isosceles instance for part (1)
A, B, C, Dd = complex(-2, 3), complex(2, 3), complex(5, 0), complex(-5, 0)
O = meet(A, C - A, B, Dd - B)
ok("B4(1): general instance has angle BAO = angle CDO and AD = BC",
   near(ang(B, A, O), ang(C, Dd, O)) and near(d(A, Dd), d(B, C)))
# a non-isosceles trapezoid does not satisfy the given
A2 = complex(-1, 3)
O2 = meet(A2, C - A2, B, Dd - B)
ok("B4(1): non-isosceles trapezoid fails the given", not near(ang(B, A2, O2), ang(C, Dd, O2)))

A, B, C = tri(9, 6, 7.5)
D = A + (4 / 9) * (B - A)
ok("C1: instance has angle ACD = angle ABC", near(ang(A, C, D), ang(A, B, C)))
ok("C1a: ACD ~ ABC", similar((A, C, D), (A, B, C)))
ok("C1a: AC^2 = AD*AB", near(d(A, C) ** 2, d(A, D) * d(A, B)))
ok("C1b: AC = 6", sp.sqrt(4 * 9) == 6)
ok("C1b: CD = 5", R(2, 3) * R(15, 2) == 5 and near(d(C, D), 5))

# C2: Bagrut winter 2023, question 4 a, b, c(1)
O1, O2, rr = complex(-1, 0), complex(1, 0), math.sqrt(5)
A, B, C, E = complex(0, 2), complex(0, -2), complex(-2, -2), complex(2, -2)
D = second(A, C - A, O2, rr)
F = second(A, E - A, O1, rr)
ok("C2: points on the circles",
   all(near(d(X, O1), rr) for X in (A, B, C, F)) and all(near(d(X, O2), rr) for X in (A, B, D, E)))
ok("C2: D on segment AC, F on segment AE, B on segment CE",
   between(A, D, C) and between(A, F, E) and between(C, B, E))
ok("C2a: angle CDB = angle AEB", near(ang(C, D, B), ang(A, E, B)))
ok("C2a: ACE ~ BCD", similar((A, C, E), (B, C, D)))
ok("C2: given DC = FE holds on the instance", near(d(D, C), d(F, E)))
ok("C2b: angle EFB = angle ACB", near(ang(E, F, B), ang(A, C, B)))
ok("C2b: BFE congruent BCD", congruent((B, F, E), (B, C, D)))
ok("C2c1: BD = BE", near(d(B, D), d(B, E)))
ok("C2c1: AC*BE = AE*BC", near(d(A, C) * d(B, E), d(A, E) * d(B, C)))
# part a does not need DC = FE: unequal circles, generic C
O1, r1, O2, r2 = complex(-1, 0), math.sqrt(5), complex(2, 0), math.sqrt(8)
A, B = complex(0, 2), complex(0, -2)
C = pt(215, r1, O1)
E = second(B, B - C, O2, r2)
D = second(A, C - A, O2, r2)
F = second(A, E - A, O1, r1)
ok("C2a: generic instance, B between C and E, D between A and C",
   between(C, B, E) and between(A, D, C) and between(A, F, E))
ok("C2a: generic instance, ACE ~ BCD", similar((A, C, E), (B, C, D)))
ok("C2b: generic instance, angles of BFE and BCD agree (similar, not congruent)",
   similar((B, F, E), (B, C, D)) and not near(d(D, C), d(F, E)))

# C3: Bagrut winter 2026, question 4
for th in (50, 35, 62):
    B = pt(90)
    A, C = pt(90 + th), pt(90 - th)
    K = 2 * B - A
    F = second(C, C - K, 0j, 1.0)
    tag = f"C3 th={th}"
    ok(f"{tag}: obtuse angle at B, angle BAC = angle BCA",
       ang(A, B, C) > 90 and near(ang(B, A, C), ang(B, C, A)))
    ok(f"{tag}: order K, C, F", between(K, C, F))
    ok(f"{tag} a: BC = BA = BK", near(d(B, C), d(B, A)) and near(d(B, K), d(B, A)))
    ok(f"{tag} a: angle ACK = 90", near(ang(A, C, K), 90))
    ok(f"{tag} a: AF is a diameter", near(A + F, 0))
    D = meet(B, F - B, A, C - A)
    ok(f"{tag}: D on both chords", between(B, D, F) and between(A, D, C))
    ok(f"{tag} b: angle ABF = 90", near(ang(A, B, F), 90))
    ok(f"{tag} b: DA = DK", near(d(D, A), d(D, K)))
    ok(f"{tag} c1: angle DBK + angle DCK = 180", near(ang(D, B, K) + ang(D, C, K), 180))
    M = (D + K) / 2
    ok(f"{tag} c1: B, D, C, K on one circle", near(d(M, B), d(M, D)) and near(d(M, C), d(M, D)))
    ok(f"{tag} c2: angle DKC = angle DBC = angle FAC",
       near(ang(D, K, C), ang(D, B, C)) and near(ang(D, K, C), ang(F, A, C)))
    ok(f"{tag} d: ACF ~ KCD", similar((A, C, F), (K, C, D)))
    ok(f"{tag} d: AC*AD = KC*AF", near(d(A, C) * d(A, D), d(K, C) * d(A, F)))

# ---------- Self-check ----------
ok("self3: DE = 4", R(10) * R(2, 5) == 4)
ok("self6: leg = 4", sp.sqrt(2 * 8) == 4)
A, B, C = 0j, complex(4, 0), complex(0, math.sqrt(48))
D = meet(B, C - B, A, 1j * (C - B))
ok("self6: instance, segments 2 and 6", near(d(B, D), 2) and near(d(D, C), 6))

print(f"\n{count} checks passed")
