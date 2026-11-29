"""Checks for lesson 27 (571-27-geometry-combined.md).
Run: python3 -I 571-27-geometry-combined.py

Every numeric answer in the lesson is recomputed with exact values and asserted.
Every proof step (equal angles, similarity, congruence, parallel lines) is
checked on a coordinate instance of the configuration that satisfies the given
data. Points are complex numbers (floating point, tolerance 1e-9).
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


def side(X, Y, Z):
    """Sign of the side of the line XY on which Z lies."""
    return ((Y - X).conjugate() * (Z - X)).imag


def triangle(b, c, a):
    """A=0, B=(c,0), C with AC=b, BC=a (above the x axis)."""
    cosA = (b * b + c * c - a * a) / (2 * b * c)
    return 0j, complex(c, 0), b * cmath.exp(1j * math.acos(cosA))


x = sp.symbols('x', positive=True)

# ---------------------------------------------------------------- explanation
ok("expl 4: 15 + 1 = 16", 15 + 1 == 16)

# ---------------------------------------------------------------- example 1
ok("ex1 b: AB = 6", sp.solve(sp.Eq(x ** 2, 4 * 9), x) == [6])
ok("ex1 c: 5/4, and 9/4 - 1 = 5/4", R(5, 4) == R(9, 6) ** 2 - 1)
A, B = complex(-3, 0), complex(3, 0)
# C on the circle with AC = 4: angle at A has cos = 4/6.
C = A + 4 * cmath.exp(1j * math.acos(4 / 6))
D = meet(A, C - A, B, 1j)
ok("ex1: C on the circle, AC = 4, CD = 5, order A, C, D",
   on_circle(0j, 3, C) and near(d(A, C), 4) and near(d(C, D), 5) and between(A, C, D))
ok("ex1 a: angle ACB = angle ABD = 90", near(ang(A, C, B), 90) and near(ang(A, B, D), 90))
ok("ex1 a: ABC ~ ADB", similar((A, B, C), (A, D, B)))
ok("ex1 c: S_BCD = 5S/4, S_ADB = 9S/4",
   near(area(B, C, D), 1.25 * area(A, B, C)) and near(area(A, D, B), 2.25 * area(A, B, C)))

# ---------------------------------------------------------------- example 2
# Summer 2023 A, question 4. Instance: AB = 4, AC = 9, BC = 13/sqrt(3).
ok("ex2 b: AC = 9", (3 * sp.sqrt(6)) ** 2 / 6 == 9)
ok("ex2 d: BG = 2, AB = 4", sp.solve(sp.Eq(2 * x + x, 6), x) == [2])
ok("ex2 e: 4/9", R(4, 9) == R(4) / 9)
A, B, C = triangle(9, 4, 13 / math.sqrt(3))
O = circum(A, B, C)
rad = d(O, A)
bis = cmath.exp(1j * ang(B, A, C) / 2 * math.pi / 180)
E = second(A, bis, O, rad)
ok("ex2: E on the circle, EB = EC (midpoint of the arc BC)",
   on_circle(O, rad, E) and near(d(E, B), d(E, C)))
ok("ex2: E and A on opposite sides of BC", side(B, C, E) * side(B, C, A) < 0)
G = meet(E, 1j * (E - O), A, B - A)
F = meet(A, E - A, B, C - B)
ok("ex2: GE tangent, G beyond B, F inside both chords",
   near(ang(G, E, O), 90) and between(A, B, G) and between(A, F, E) and between(B, F, C))
ok("ex2: given AG = 6, AE = 3 sqrt(6)", near(d(A, G), 6) and near(d(A, E), 3 * math.sqrt(6)))
ok("ex2: given S_ABF = 2 S_BFE", near(area(A, B, F), 2 * area(B, F, E)))
ok("ex2 a: angle CAE = angle EAG, angle AEG = angle ACE",
   near(ang(C, A, E), ang(E, A, G)) and near(ang(A, E, G), ang(A, C, E)))
ok("ex2 a: ACE ~ AEG", similar((A, C, E), (A, E, G)))
ok("ex2 b: AC = AE^2/AG = 9", near(d(A, C), d(A, E) ** 2 / d(A, G)) and near(d(A, C), 9))
ok("ex2 c: angle GEB = angle EAB = angle EAC = angle EBC",
   near(ang(G, E, B), ang(E, A, B)) and near(ang(E, A, C), ang(E, B, C))
   and near(ang(G, E, B), ang(E, B, C)))
ok("ex2 c: G and C on opposite sides of BE", side(B, E, G) * side(B, E, C) < 0)
ok("ex2 c: BC || GE", parallel(C - B, E - G))
ok("ex2 d: AF/FE = 2 = AB/BG, AB = 4",
   near(d(A, F) / d(F, E), 2) and near(d(A, B) / d(B, G), 2) and near(d(A, B), 4))
ok("ex2 e: S_ABF/S_AFC = BF/FC = AB/AC = 4/9",
   near(area(A, B, F) / area(A, F, C), 4 / 9) and near(d(B, F) / d(F, C), 4 / 9))

# ---------------------------------------------------------------- example 3
# Winter 2022, question 4. Instance with R = 1.
Rs = sp.symbols('R', positive=True)
ok("ex3 c: sqrt(16) = 4, GA = 2R/4 = R/2", sp.sqrt(16) == 4 and sp.simplify(2 * Rs / 4 - Rs / 2) == 0)
AB2 = (2 * Rs) ** 2 - (Rs / 2) ** 2
ok("ex3 d: AB^2 = 15R^2/4", sp.simplify(AB2 - 15 * Rs ** 2 / 4) == 0)
ok("ex3 d: (BC/AB)^2 = 16/15", sp.simplify((2 * Rs) ** 2 / AB2) == R(16, 15))
r = 1.0
B, C, O = complex(-r, 0), complex(r, 0), 0j
A = C + (r / 2) * cmath.exp(1j * (math.pi - math.acos((r / 2) / (2 * r))))
ok("ex3: A on the circle, AC = R/2", on_circle(O, r, A) and near(d(A, C), r / 2))
G = 2 * A - C
D = second(B, G - B, O, r)
E = meet(C, 1j, B, A - B)
ok("ex3: GA = AC, D between G and B, E beyond A on BA",
   near(d(G, A), d(A, C)) and between(G, D, B) and between(B, A, E))
ok("ex3 a: angle BAC = 90", near(ang(B, A, C), 90))
ok("ex3 a: BAG congruent to BAC, GB = BC",
   near(d(B, G), d(B, C)) and near(ang(B, A, G), 90))
ok("ex3 a: AB bisects angle GBC", near(ang(G, B, A), ang(C, B, A)))
ok("ex3 b: angle DAC + angle DBC = 180", near(ang(D, A, C) + ang(D, B, C), 180))
ok("ex3 b: angle GAD = angle GBC", near(ang(G, A, D), ang(G, B, C)))
ok("ex3 b: GBC ~ GAD", similar((G, B, C), (G, A, D)))
ok("ex3: given ratio quadrilateral DBCA / triangle GAD = 15",
   near((area(G, B, C) - area(G, A, D)) / area(G, A, D), 15))
ok("ex3 c: S_GBC = 16 S_GAD, GB/GA = 4", near(area(G, B, C), 16 * area(G, A, D)) and near(d(G, B) / d(G, A), 4))
ok("ex3 d: angle BCE = 90, ABC ~ CBE", near(ang(B, C, E), 90) and similar((A, B, C), (C, B, E)))
ok("ex3 d: S_CBE = 16/15 S_ABC", near(area(C, B, E), 16 / 15 * area(A, B, C)))
# The same with another radius.
ok("ex3 c: AC = R/2 is the only solution of the area condition",
   sp.solve(sp.Eq(((2 * Rs) / x) ** 2, 16), x) == [Rs / 2])

# ---------------------------------------------------------------- practice A
ok("A1: 65", R(180 - 50, 2) == 65)
P = complex(1 / math.cos(math.radians(65)), 0)   # tangents from P to the unit circle
T, S_ = pt(65), pt(-65)
ok("A1: instance PT, PS tangent, angle TPS = 50",
   near(ang(P, T, 0j), 90) and near(ang(P, S_, 0j), 90) and near(ang(T, P, S_), 50))
ok("A1: PT = PS, angle PTS = 65", near(d(P, T), d(P, S_)) and near(ang(P, T, S_), 65))
for deg in (120, 180, 250):
    ok(f"A1: angle TAS = 65 for A at {deg}", near(ang(T, pt(deg), S_), 65))

ok("A2: PC = 6, S = 24", sp.solve(sp.Eq(3 / x, R(5, 10)), x) == [6] and 6 * 4 == 24)
P = 0j
A, D, B, C = complex(-3, 0), complex(8, 0), complex(0, 4), complex(0, -6)
O = circum(A, B, C)
ok("A2: instance, four points on one circle", on_circle(O, d(O, A), A, B, C, D))
ok("A2: instance AB = 5, CD = 10, PA = 3, S_APB = 6",
   near(d(A, B), 5) and near(d(C, D), 10) and near(d(P, A), 3) and near(area(A, P, B), 6))
ok("A2 (1): angle BAD = angle BCD, APB ~ CPD",
   near(ang(B, A, D), ang(B, C, D)) and similar((A, P, B), (C, P, D)))
ok("A2 (2),(3): PC = 6, S_CPD = 24", near(d(P, C), 6) and near(area(C, P, D), 24))

ok("A3: CD = 2 sqrt(3), AC = 4", sp.sqrt(2 * 6) == 2 * sp.sqrt(3) and sp.sqrt(4 + 12) == 4)
A, B, D = complex(-4, 0), complex(4, 0), complex(-2, 0)
C = complex(-2, math.sqrt(12))
ok("A3: instance C on the circle, AD = 2, DB = 6", on_circle(0j, 4, C) and near(d(A, D), 2) and near(d(D, B), 6))
ok("A3 (1): angle CAD = angle BCD, ADC ~ CDB",
   near(ang(C, A, D), ang(B, C, D)) and similar((A, D, C), (C, D, B)))
ok("A3 (2): AC = 4", near(d(A, C), 4))

# ---------------------------------------------------------------- practice B1
# Winter 2025, question 4. Unit circle, K at the top, tangent y = 1,
# chord CD horizontal. A is found numerically so that AB/AC = 1/4.
ok("B1 c: AK/AB = 2", sp.sqrt(4) == 2)
S = sp.symbols('S', positive=True)
ok("B1 d: S_ABK = 18/5", sp.solve(sp.Eq(x + 4 * x, 18), x) == [R(18, 5)])
ok("B1 d: 4(3.6 - S) = 14.4 - 4S", sp.expand(4 * (R(18, 5) - S)) == R(72, 5) - 4 * S)
K = 1j
Cc, Dd = pt(220), pt(-40)


def build(t):
    A_ = pt(t)
    B_ = meet(Dd, A_ - Dd, K, 1 + 0j)
    return A_, B_


def f(t):
    A_, B_ = build(t)
    return d(A_, B_) / d(A_, Cc) - 0.25


lo, hi = -30.0, 80.0
ok("B1: a position of A with AB/AC = 1/4 exists", f(lo) * f(hi) < 0)
for _ in range(200):
    mid = (lo + hi) / 2
    if f(lo) * f(mid) <= 0:
        hi = mid
    else:
        lo = mid
A, B = build((lo + hi) / 2)
C, D = Cc, Dd
E = meet(B, C - B, A, K - A)
ok("B1: KB || CD, KB tangent, A between B and D, E inside AK and BC",
   parallel(B - K, D - C) and near(ang(B, K, 0j), 90) and between(B, A, D)
   and between(A, E, K) and between(B, E, C))
ok("B1 a: angle BKA = angle KCA", near(ang(B, K, A), ang(K, C, A)))
ok("B1 a: angle BKD = angle KCD = angle KDC",
   near(ang(B, K, D), ang(K, C, D)) and near(ang(K, C, D), ang(K, D, C)))
ok("B1 a: angle KAD + angle KCD = 180", near(ang(K, A, D) + ang(K, C, D), 180))
ok("B1 a: angle BAK = angle KCD = angle KAC",
   near(ang(B, A, K), ang(K, C, D)) and near(ang(B, A, K), ang(K, A, C)))
ok("B1 a: ABK ~ AKC", similar((A, B, K), (A, K, C)))
ok("B1 b: AB/AC = BE/CE", near(d(A, B) / d(A, C), d(B, E) / d(C, E)))
ok("B1: given BE = CE/4", near(d(B, E), d(C, E) / 4))
ok("B1 c: AK/AB = 2", near(d(A, K) / d(A, B), 2))
quad = area(A, B, K) + area(A, K, C)
sc = 18 / quad                      # scale the areas so that the quadrilateral is 18
ok("B1 d: B and C on opposite sides of AK", side(A, K, B) * side(A, K, C) < 0)
ok("B1 d: S_ABK = 3.6, S_AKC = 14.4", near(sc * area(A, B, K), 3.6) and near(sc * area(A, K, C), 14.4))
Sv = sc * area(A, E, B)
ok("B1 d: S_KEC = 14.4 - 4S", near(sc * area(K, E, C), 14.4 - 4 * Sv))
ok("B1 d: S_KEB = 3.6 - S", near(sc * area(K, E, B), 3.6 - Sv))
# The same relations hold for another chord CD (a second instance).
Cc, Dd = pt(200), pt(-20)
lo, hi = -10.0, 80.0
ok("B1 (2nd): a position of A exists", f(lo) * f(hi) < 0)
for _ in range(200):
    mid = (lo + hi) / 2
    if f(lo) * f(mid) <= 0:
        hi = mid
    else:
        lo = mid
A, B = build((lo + hi) / 2)
C, D = Cc, Dd
E = meet(B, C - B, A, K - A)
quad = area(A, B, K) + area(A, K, C)
sc = 18 / quad
ok("B1 (2nd): ABK ~ AKC, AK/AB = 2, S_KEC = 14.4 - 4S",
   similar((A, B, K), (A, K, C)) and near(d(A, K) / d(A, B), 2)
   and near(sc * area(K, E, C), 14.4 - 4 * sc * area(A, E, B)))

# ---------------------------------------------------------------- practice B2
ok("B2 a: BD = 4, DC = 6", sp.solve(sp.Eq(2 * x + 3 * x, 10), x) == [2])
ok("B2 c: 54", 6 * 9 == 54)
ok("B2 d: AD = sqrt(30)", sp.solve(sp.Eq(54, x ** 2 + 24), x) == [sp.sqrt(30)])
A, B, C = triangle(9, 6, 10)
O = circum(A, B, C)
rad = d(O, A)
bis = cmath.exp(1j * ang(B, A, C) / 2 * math.pi / 180)
E = second(A, bis, O, rad)
D = meet(A, bis, B, C - B)
ok("B2: D between B, C and between A, E", between(B, D, C) and between(A, D, E))
ok("B2 a: BD = 4, DC = 6", near(d(B, D), 4) and near(d(D, C), 6))
ok("B2 b: angle ABC = angle AEC, ABD ~ AEC",
   near(ang(A, B, C), ang(A, E, C)) and similar((A, B, D), (A, E, C)))
ok("B2 c: AD*AE = 54", near(d(A, D) * d(A, E), 54))
ok("B2 d: ABD ~ CED, AD*DE = 24", similar((A, B, D), (C, E, D)) and near(d(A, D) * d(D, E), 24))
ok("B2 d: AD = sqrt(30)", near(d(A, D), math.sqrt(30)))

# ---------------------------------------------------------------- practice C1
# Summer 2024 A, question 4. Instance: CD = 7, AC = AD = 28/3.
t = sp.symbols('t', positive=True)
ok("C1 b2: AD = 28t/3, ratio 4/3",
   sp.solve(sp.Eq(x / (7 * t), (x - 4 * t) / (4 * t)), x) == [28 * t / 3] and R(28, 3) / 7 == R(4, 3))
ok("C1 c: S + 3S/4 + S = 11S/4", S + R(3, 4) * S + S == R(11, 4) * S)
C, D = 0j, complex(7, 0)
A = complex(3.5, math.sqrt((28 / 3) ** 2 - 3.5 ** 2))
O = circum(A, C, D)
rad = d(O, A)
# B: the midpoint of the arc AC that does not contain D.
M = (A + C) / 2
cand = [O + rad * (M - O) / abs(M - O), O - rad * (M - O) / abs(M - O)]
B = [X for X in cand if side(A, C, X) * side(A, C, D) < 0][0]
F = meet(A, C - A, B, D - B)
E = meet(C, 1j * (C - O), A, B - A)
ok("C1: ABCD on the circle, AB = CB, F inside both diagonals",
   on_circle(O, rad, A, B, C, D) and near(d(A, B), d(C, B)) and between(A, F, C) and between(B, F, D))
ok("C1: CE tangent, E beyond B on AB", near(ang(E, C, O), 90) and between(A, B, E))
ok("C1: given AC bisects angle ECD", near(ang(E, C, A), ang(A, C, D)))
ok("C1: given CD/CF = 7/4", near(d(C, D) / d(C, F), 7 / 4))
ok("C1 a: angle BAC = angle BCA = angle BDC, angle EBC = 2 angle BDC",
   near(ang(B, A, C), ang(B, C, A)) and near(ang(B, A, C), ang(B, D, C))
   and near(ang(E, B, C), 2 * ang(B, D, C)))
ok("C1 b1: angle ECA = angle ADC = angle ACD, AC = AD",
   near(ang(E, C, A), ang(A, D, C)) and near(ang(A, D, C), ang(A, C, D)) and near(d(A, C), d(A, D)))
ok("C1 b2: angle ADB = angle BDC, AD/CD = AF/FC = 4/3",
   near(ang(A, D, B), ang(B, D, C)) and near(d(A, D) / d(C, D), d(A, F) / d(F, C))
   and near(d(A, D) / d(C, D), 4 / 3))
Sv = area(A, B, F)
ok("C1 b3: S_ABF/S_CBF = 4/3", near(Sv / area(C, B, F), 4 / 3))
ok("C1 c: angle EBC = angle ADC = angle ABF", near(ang(E, B, C), ang(A, D, C)) and near(ang(E, B, C), ang(A, B, F)))
ok("C1 c: angle ABD = angle ACD", near(ang(A, B, D), ang(A, C, D)))
ok("C1 c: angle ECB = angle BAC", near(ang(E, C, B), ang(B, A, C)))
ok("C1 c: EBC congruent to FBA", near(d(E, B), d(F, B)) and near(d(E, C), d(F, A)) and near(d(B, C), d(B, A)))
ok("C1 c: S_EBC = S", near(area(E, B, C), Sv))
ok("C1 c: S_AEC = 11S/4", near(area(A, E, C), 11 * Sv / 4))

# ---------------------------------------------------------------- self-check
ok("self2: ratio 3", R(3, 1) == 3)
ok("self3: 8 + 1 = 9, ratio 3", sp.sqrt(8 + 1) == 3)
ok("self5: AB = 6", sp.solve(sp.Eq(x ** 2, 3 * 12), x) == [6])
A, B = complex(-3, 0), complex(3, 0)
C = A + 3 * cmath.exp(1j * math.acos(3 / 6))
D = meet(A, C - A, B, 1j)
ok("self5: instance AC = 3, AD = 12", on_circle(0j, 3, C) and near(d(A, D), 12))
# self4: equal chords AB = CB, D on the other side of AC.
A, C, B = pt(150), pt(30), pt(90)
for deg in (200, 270, 330):
    D = pt(deg)
    ok(f"self4: DB bisects angle ADC (D at {deg})", near(ang(A, D, B), ang(B, D, C)))

print(f"\n{count} checks passed")
