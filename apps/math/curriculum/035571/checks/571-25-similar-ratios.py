"""Checks for lesson 25 (571-25-similar-ratios.md).
Run: python3 -I 571-25-similar-ratios.py

Every numeric answer in the lesson is recomputed with exact values and asserted.
Every similarity, area ratio and "express with S" answer is checked on a coordinate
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


def foot(P, X, Y):
    """Foot of the perpendicular from P to the line XY."""
    return meet(P, 1j * (Y - X), X, Y - X)


def on_circle(c, r, *pts):
    return all(near(d(c, X), r) for X in pts)


# ---------------------------------------------------------------- explanation
# Parts 2-3: heights ratio = k, areas ratio = k^2, on an instance with k = 3/2.
A, B, C = complex(1, 4), 0j, complex(6, 0)
k = 1.5
rot = cmath.exp(0.7j)
D, E, F = [complex(3, -2) + rot * (X / k) for X in (A, B, C)]
ok("expl: instance is similar with ratio 3/2", similar((A, B, C), (D, E, F)) and near(d(A, B) / d(D, E), k))
H, G = foot(A, B, C), foot(D, E, F)
ok("expl 2: ABH ~ DEG", similar((A, B, H), (D, E, G)))
ok("expl 2: heights ratio equals k", near(d(A, H) / d(D, G), k))
ok("expl 3: areas ratio equals k^2", near(area(A, B, C) / area(D, E, F), k ** 2))
ok("expl 3: area 16 times larger -> sides 4 times larger", sp.sqrt(16) == 4)

# Part 4: common height.
A, B, C = complex(2, 5), 0j, complex(8, 0)
D = complex(3, 0)
ok("expl 4: common height, areas ratio = bases ratio",
   near(area(A, B, D) / area(A, D, C), d(B, D) / d(D, C)))

# Part 5: trapezoid, AB/CD = k.
A, B, Dp, Cp = complex(1, 3), complex(4, 3), 0j, complex(7.5, 0)
k = d(A, B) / d(Cp, Dp)
O = meet(A, Cp - A, B, Dp - B)
S = area(A, O, B)
ok("expl 5: AOB ~ COD", similar((A, O, B), (Cp, O, Dp)))
ok("expl 5: S_COD = S/k^2", near(area(Cp, O, Dp), S / k ** 2))
ok("expl 5: S_AOD = S/k", near(area(A, O, Dp), S / k))
ok("expl 5: S_BOC = S/k", near(area(B, O, Cp), S / k))

# ---------------------------------------------------------------- examples
# Example 1
k = R(6, 4)
ok("ex1: k = 3/2", k == R(3, 2))
ok("ex1: area ABC = 45", 20 * k ** 2 == 45)
ok("ex1: height = 7.5", 5 * k == R(15, 2))

# Example 2
ok("ex2: area ratio 9/25", R(18, 50) == R(9, 25))
ok("ex2: similarity ratio 3/5", sp.sqrt(R(9, 25)) == R(3, 5))
x = sp.symbols('x', positive=True)
ok("ex2: side = 15", sp.solve(sp.Eq(9 / x, R(3, 5)), x) == [15])

# Example 3
ok("ex3: AD/AB = 2/5", R(2, 2 + 3) == R(2, 5))
ok("ex3: S_ADE = 8", 50 * R(2, 5) ** 2 == 8)
ok("ex3: trapezoid 42", 50 - 8 == 42)
A, B, C = complex(0, 10), 0j, complex(10, 0)
D, E = A + 0.4 * (B - A), A + 0.4 * (C - A)
ok("ex3: instance area 50, AD/DB = 2/3, DE || BC",
   near(area(A, B, C), 50) and near(d(A, D) / d(D, B), 2 / 3) and parallel(E - D, C - B))
ok("ex3: instance S_ADE = 8", near(area(A, D, E), 8))

# Example 4
ok("ex4: ratio 2/3", R(4, 6) == R(2, 3))
ok("ex4: S_COD = 18", 8 * R(9, 4) == 18)
ok("ex4: S_AOD = 12", 8 / R(2, 3) == 12)
ok("ex4: trapezoid 50", 8 + 18 + 12 + 12 == 50)
# instance: AB = 4, CD = 6, height h with S_AOB = 8 -> distance from O to AB is 4, to CD is 6
A, B, Dp, Cp = complex(1, 10), complex(5, 10), 0j, complex(6, 0)
O = meet(A, Cp - A, B, Dp - B)
ok("ex4: instance S_AOB = 8", near(area(A, O, B), 8))
ok("ex4: instance areas 18, 12, 12",
   near(area(Cp, O, Dp), 18) and near(area(A, O, Dp), 12) and near(area(B, O, Cp), 12))
ok("ex4: instance trapezoid area 50", near((4 + 6) * 10 / 2, 50))

# Example 5: summer 2022 B, question 4.  a = DE = 1.
a = 1.0
D, A = 0j, complex(2 * a, 0)
B, C = complex(2 * a, -a * math.sqrt(2)), complex(0, -a * math.sqrt(2))
E = complex(a, 0)
F = meet(C, E - C, B, D - B)
ok("ex5: ABCD is a rectangle", near(ang(D, A, B), 90) and near(ang(A, B, C), 90) and near(ang(B, C, D), 90))
ok("ex5: F between C,E and between B,D", between(C, F, E) and between(B, F, D))
ok("ex5: EABF is cyclic (opposite angles sum to 180)",
   near(ang(E, A, B) + ang(E, F, B), 180) and near(ang(A, E, F) + ang(A, B, F), 180))
ok("ex5 a: angle EFB = 90, angle BFC = 90", near(ang(E, F, B), 90) and near(ang(B, F, C), 90))
ok("ex5 a: angle ADB = angle FBC", near(ang(A, D, B), ang(F, B, C)))
ok("ex5 a: DAB ~ BFC", similar((D, A, B), (B, F, C)))
ok("ex5 b: DFE ~ BFC", similar((D, F, E), (B, F, C)))
ok("ex5 b: EF/FC = 1/2", near(d(E, F) / d(F, C), 0.5))
S = area(D, E, F)
ok("ex5 c: S_DFC = 2S", near(area(D, F, C), 2 * S))
ok("ex5 c: S_BFC = 4S", near(area(B, F, C), 4 * S))
ok("ex5 d: S_DAB = 6S", near(area(D, A, B), 6 * S))
ok("ex5 d: sqrt(3/2) = sqrt(6)/2", sp.simplify(sp.sqrt(R(3, 2)) - sp.sqrt(6) / 2) == 0)
ok("ex5 d: similarity ratio sqrt(6)/2", near(d(D, A) / d(B, F), math.sqrt(6) / 2)
   and near(d(D, B) / d(B, C), math.sqrt(6) / 2))
ok("ex5 e1: BD = a sqrt(6)", near(d(B, D), a * math.sqrt(6)))
ok("ex5 e1: AB^2 = 2a^2", near(d(A, B) ** 2, 2 * a ** 2))
M = (E + B) / 2
ok("ex5 e2: E, A, B, F on the circle with diameter EB", on_circle(M, d(E, B) / 2, E, A, B, F))
ok("ex5 e2: diameter = a sqrt(3)", near(d(E, B), a * math.sqrt(3)))
# the cyclic condition forces AB = a*sqrt(2): with another height the quadrilateral is not cyclic
B2, C2 = complex(2, -1), complex(0, -1)
F2 = meet(C2, E - C2, B2, D - B2)
ok("ex5: with AB = a the angle EFB is not 90 (the condition matters)", not near(ang(E, F2, B2), 90))

# ---------------------------------------------------------------- practice
ok("A1: 12", 75 * R(2, 5) ** 2 == 12)
ok("A2: ratio 2/3, height 9", sp.sqrt(R(16, 36)) == R(2, 3) and 6 / R(2, 3) == 9)
ok("A3: 20", 12 / R(3, 5) == 20)
ok("A4: 6", 54 * R(3, 9) ** 2 == 6)

# B1
ok("B1: S_ABC = 36, ratio 2/3", sp.sqrt(R(16, 36)) == R(2, 3))
ok("B1: AD/DB = 2", R(2, 3 - 2) == 2)
A, B, C = complex(0, 9), 0j, complex(8, 0)
D, E = A + (2 / 3) * (B - A), A + (2 / 3) * (C - A)
ok("B1: instance areas 16 and 20", near(area(A, D, E), 16) and near(area(A, B, C) - area(A, D, E), 20))
ok("B1: instance AD/DB = 2", near(d(A, D) / d(D, B), 2))

# B2
ok("B2 a: 3/5", sp.sqrt(R(9, 25)) == R(3, 5))
ok("B2 b: side triangles 15", 9 / R(3, 5) == 15)
ok("B2 b: trapezoid 64", 9 + 25 + 15 + 15 == 64)
A, B, Dp, Cp = complex(1, 16), complex(4, 16), 0j, complex(5, 0)
O = meet(A, Cp - A, B, Dp - B)
ok("B2: instance S_AOB = 9, S_COD = 25", near(area(A, O, B), 9) and near(area(Cp, O, Dp), 25))
ok("B2: instance side triangles 15", near(area(A, O, Dp), 15) and near(area(B, O, Cp), 15))
ok("B2: instance trapezoid 64", near((3 + 5) * 16 / 2, 64))

# B3
A, B, C = complex(3, 7), 0j, complex(9, 0)
D, E = (A + B) / 2, (A + C) / 2
S = area(A, B, C)
ok("B3: S_ADE = S/4", near(area(A, D, E), S / 4))
ok("B3: trapezoid 3S/4", near(S - area(A, D, E), 3 * S / 4))

# B4: winter 2022, question 1a.  AB = 4, DC = 8, height 6.
A, B, Dp, Cp = complex(1, 6), complex(5, 6), 0j, complex(8, 0)
ok("B4: instance S_ADC = 24, S_ADB = 12", near(area(A, Dp, Cp), 24) and near(area(A, Dp, B), 12))
ok("B4 (1): DC/AB = 2", near(d(Dp, Cp) / d(A, B), 2) and R(24, 12) == 2)
ok("B4 (2): S_ABC = S_ADB", near(area(A, B, Cp), area(A, Dp, B)))
ok("B4 (2): trapezoid 36", near((4 + 8) * 6 / 2, 36) and 24 + 12 == 36)

# C1: AD = 4, DB = 5, AC = 6.
ok("C1: AC = 6", sp.sqrt(4 * 9) == 6)
A, B = 0j, complex(9, 0)
D = complex(4, 0)
C = 6 * cmath.exp(1j * math.radians(50))
ok("C1: instance angle ACD = angle ABC", near(ang(A, C, D), ang(A, B, C)))
ok("C1: ACD ~ ABC", similar((A, C, D), (A, B, C)))
S = area(A, B, C)
ok("C1: S_ACD = 4S/9", near(area(A, C, D), 4 * S / 9))
ok("C1: S_BCD = 5S/9", near(area(B, C, D), 5 * S / 9))
ok("C1: (2/3)^2 = 4/9", R(2, 3) ** 2 == R(4, 9))

# C2: summer 2026 B, question 4d.  Equilateral ABC, side 1, CD = 2/3.
A, B, C = pt(90), pt(210), pt(330)
side = d(B, C)
D = C + (2 / 3) * (C - B)
E = second(A, D - A, 0j, 1.0)
ok("C2: E between A and D, on the circle", between(A, E, D) and near(abs(E), 1))
ok("C2: AEB ~ CED", similar((A, E, B), (C, E, D)))
T = area(C, E, D)
ok("C2: S_AEB = 2.25 T", near(area(A, E, B), 2.25 * T))
ok("C2: sqrt(2.25) = 3/2", sp.sqrt(R(9, 4)) == R(3, 2))
ok("C2: AB/CD = 3/2, BD/CD = 5/2", near(d(A, B) / d(C, D), 1.5) and near(d(B, D) / d(C, D), 2.5))
ok("C2: S_EBD = 2.5 T", near(area(E, B, D), 2.5 * T))
ok("C2: S_ABD = 4.75 T", near(area(A, B, D), 4.75 * T))
ok("C2: 2.25 + 2.5 = 4.75", R(9, 4) + R(5, 2) == R(19, 4))

# C3: summer 2026 A, question 4c-d.
O = 0j
A, B, C = pt(200), pt(20), pt(-20)
K = 0.6 * C
E = 0.6 * B
M = meet(A, K - A, O, 1 + 0j)
ok("C3: AC horizontal, AB diameter", near(A.imag, C.imag) and near(A + B, 0))
ok("C3: EMKO is a kite", near(d(M, K), d(M, E)) and near(d(O, K), d(O, E)))
ok("C3: K between A and M, K on OC, E on OB", between(A, K, M) and between(O, K, C) and between(O, E, B))
ok("C3: BC || EK and OM || AC", parallel(C - B, K - E) and parallel(M - O, C - A))
ok("C3: BC/EK = 5/3", near(d(B, C) / d(E, K), 5 / 3))
ok("C3 c: OEK ~ OBC", similar((O, E, K), (O, B, C)))
ok("C3 c: OK/KC = 3/2", near(d(O, K) / d(K, C), 1.5))
ok("C3 c: OKM ~ CKA", similar((O, K, M), (C, K, A)))
ok("C3 c: OM/AC = 3/2", near(d(O, M) / d(A, C), 1.5))
S = area(O, E, M) + area(O, K, M)
ok("C3 d: S_OKM = S/2", near(area(O, K, M), S / 2))
ok("C3 d: S_CKA = 2S/9", near(area(C, K, A), 2 * S / 9))
ok("C3 d: S_AOK = S/3", near(area(A, O, K), S / 3))
ok("C3 d: S_AOC = 5S/9", near(area(A, O, C), 5 * S / 9))
ok("C3 d: 1/3 + 2/9 = 5/9", R(1, 3) + R(2, 9) == R(5, 9))

# C4: summer 2025 B, question 4.  Radius 4.8, AC = 8.
r = 4.8
O = 0j
A = pt(200, r)
B = -A
C = pt(200 - 2 * math.degrees(math.asin(8 / (2 * r))), r)
K = O + (r / 8) * (A - C)
ok("C4: C, K on the circle, AC = 8", on_circle(O, r, C, K) and near(d(A, C), 8))
E = meet(C, K - C, A, O - A)
ok("C4: E between A and O, and between C and K", between(A, E, O) and between(C, E, K))
ok("C4: given angle EKO = angle ABK", near(ang(E, K, O), ang(A, B, K)))
ok("C4 a: angle ACK = angle ABK", near(ang(A, C, K), ang(A, B, K)))
ok("C4 a: ACE ~ OKE", similar((A, C, E), (O, K, E)))
P = meet(K, O - K, C, B - C)
ok("C4 b1: AC || KO", parallel(C - A, O - K))
ok("C4 b1: P between C and B, O between K and P", between(C, P, B) and between(K, O, P))
ok("C4 b1: P is the midpoint of CB", near(d(C, P), d(P, B)))
ok("C4: PO = 4", near(d(P, O), 4))
ok("C4 b2: AC = 2 PO", near(d(A, C), 2 * d(P, O)))
ok("C4 b2: 8/4.8 = 5/3", R(8) / R(48, 10) == R(5, 3))
ok("C4 b2: t = 0.6, EO = 1.8", R(48, 10) / 8 == R(3, 5) and 3 * R(3, 5) == R(9, 5))
ok("C4 b2: instance EO = 1.8, AE = 3", near(d(E, O), 1.8) and near(d(A, E), 3))
T = area(O, K, E)
ok("C4 c: S_ACE = 25T/9", near(area(A, C, E), 25 * T / 9))
ok("C4 c: S_AEK = 5T/3", near(area(A, E, K), 5 * T / 3))
ok("C4 c: S_AOK = 8T/3", near(area(A, O, K), 8 * T / 3))
ok("C4 c: ratio 25/24", near(area(A, C, E) / area(A, O, K), 25 / 24) and R(25, 9) / R(8, 3) == R(25, 24))

# ---------------------------------------------------------------- self-check
ok("self1: 9 and 3", 3 ** 2 == 9)
ok("self2: 1.5^2 = 2.25", R(3, 2) ** 2 == R(9, 4))
ok("self3: 1/4", R(1, 1 + 3) == R(1, 4))
A, B, Dp, Cp = complex(1, 3), complex(3, 3), 0j, complex(4, 0)
O = meet(A, Cp - A, B, Dp - B)
S = area(A, O, B)
ok("self4: 4S and 2S", near(area(Cp, O, Dp), 4 * S) and near(area(A, O, Dp), 2 * S))
ok("self5: same base, apexes on a parallel line -> equal areas",
   near(area(0j, complex(5, 0), complex(1, 3)), area(0j, complex(5, 0), complex(-7, 3))))
ok("self6: quarter", R(1, 2) ** 2 == R(1, 4))

print(f"\n{count} checks passed")
