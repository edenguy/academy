"""Checks for lesson 18 (571-18-chords.md). Run: python3 -I 571-18-chords.py

Every numeric answer in the lesson is recomputed here and asserted.
Proofs are checked on concrete (or symbolic) coordinate instances.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


R = sp.Rational
P = sp.Point
sqrt = sp.sqrt


def mid(X, Y):
    return P((X.x + Y.x) / 2, (X.y + Y.y) / 2)


def d(X, Y):
    return sqrt(sp.simplify((X.x - Y.x) ** 2 + (X.y - Y.y) ** 2))


def eq(u, v):
    return sp.simplify(u - v) == 0


def deg(X, V, Y):
    """Angle XVY in degrees (float)."""
    a, b = X - V, Y - V
    return float(sp.N(sp.acos(a.dot(b) / (d(X, V) * d(Y, V))) * 180 / sp.pi))


def near(u, v, tol=1e-9):
    return abs(float(u) - float(v)) < tol


def tri(a, b, c):
    """Triangle with BC = a, CA = b, AB = c; B at the origin, C on the x axis."""
    x = R(a**2 + c**2 - b**2) / (2 * a)
    return P(x, sqrt(c**2 - x**2)), P(0, 0), P(a, 0)


def from_angles(angA, angB, angC):
    """Numeric triangle with the given angles in degrees, BC = 1."""
    assert angA + angB + angC == 180
    rad = sp.pi / 180
    c = sp.sin(angC * rad) / sp.sin(angA * rad)
    c = sp.N(c, 30)
    return P(c * sp.cos(sp.N(angB * rad, 30)), c * sp.sin(sp.N(angB * rad, 30)), evaluate=False), P(0, 0), P(1, 0)


def meet(A1, A2, B1, B2):
    return sp.Line(A1, A2).intersection(sp.Line(B1, B2))[0]


def perp(A1, A2, B1, B2):
    return sp.simplify((A2 - A1).dot(B2 - B1)) == 0


def par(A1, A2, B1, B2):
    u, v = A2 - A1, B2 - B1
    return sp.simplify(u.x * v.y - u.y * v.x) == 0


def foot(X, L1, L2):
    return sp.Line(L1, L2).projection(X)


def area(X, Y, Z):
    return sp.Abs(sp.simplify((Y.x - X.x) * (Z.y - X.y) - (Z.x - X.x) * (Y.y - X.y))) / 2


def on(theta, radius=1, centre=None):
    """Numeric point on a circle: angle theta in degrees."""
    th = sp.N(theta * sp.pi / 180, 30)
    c = centre if centre is not None else P(0, 0)
    return P(c.x + radius * sp.cos(th), c.y + radius * sp.sin(th), evaluate=False)


def npar(A1, A2, B1, B2, tol=1e-9):
    u, v = A2 - A1, B2 - B1
    return abs(float(u.x * v.y - u.y * v.x)) < tol


def nperp(A1, A2, B1, B2, tol=1e-9):
    return abs(float((A2 - A1).dot(B2 - B1))) < tol


def second(X, Y, centre, radius):
    """Second intersection of line XY with the circle, X on the circle (numeric)."""
    u = Y - X
    k = -2 * (X - centre).dot(u) / u.dot(u)
    return P(X.x + k * u.x, X.y + k * u.y, evaluate=False)


O = P(0, 0)

T = 1e-7


def half_chord(radius, dist):
    return sqrt(radius**2 - dist**2)


# ---------- Explanation ----------
# Theorem A: the perpendicular from the centre bisects the chord and the central angle
A, B = on(20), on(130)
M = foot(O, A, B)
ok("thm A: AM = MB", near(d(A, M), d(M, B), T))
ok("thm A: central angle is bisected", near(deg(A, O, M), deg(B, O, M), T))
N = P(M.x / d(O, M), M.y / d(O, M), evaluate=False)  # the point of the circle on ray OM
ok("thm A: arc is bisected (equal chords AN, NB)", near(d(A, N), d(N, B), T))
# Theorem B: the segment from the centre to the midpoint of a chord is perpendicular
ok("thm B: OM perpendicular to AB", nperp(O, mid(A, B), A, B))
# R^2 = d^2 + (chord/2)^2
ok("formula: R^2 = d^2 + (AB/2)^2", near(d(O, M) ** 2 + (d(A, B) / 2) ** 2, 1, T))
# Theorems C, D, E through the formula
r, d1, d2 = sp.symbols("r d1 d2", positive=True)
ok("thm C/D: equal distance <-> equal chord", eq(half_chord(r, d1).subs(d1, d2), half_chord(r, d2)))
ok("thm E: chord decreases with distance", sp.diff(half_chord(r, d1), d1).subs({r: 5, d1: 3}) < 0)
ok("diameter: distance 0 gives chord 2R", 2 * half_chord(r, 0) == 2 * r)
# Theorem F: inscribed angle on a diameter
for th in (25, 77, 140, 250):
    ok(f"thm F: right angle at on({th})", near(deg(on(0), on(th), on(180)), 90, T))
# Theorem G: a right inscribed angle stands on a diameter (3-4-5 instance)
A, B, C = P(3, 0), P(0, 4), P(0, 0)
Mh = mid(A, B)
ok("thm G: midpoint of hypotenuse is equidistant", d(Mh, A) == d(Mh, B) == d(Mh, C) == R(5, 2))
# Finding the centre: perpendicular bisectors of two chords meet at the centre
c0 = P(R(3, 2), -2)
X1, X2, X3, X4 = (P(c0.x + 5 * sp.cos(t), c0.y + 5 * sp.sin(t)) for t in (0, sp.pi / 2, sp.pi, sp.atan(R(4, 3))))
l1 = sp.Segment(X1, X2).perpendicular_bisector()
l2 = sp.Segment(X3, X4).perpendicular_bisector()
ok("construction: bisectors meet at the centre", l1.intersection(l2)[0] == c0)

# ---------- Solved examples ----------
ok("ex1: distance 5", half_chord(13, 12) == 5)
ok("ex2: distances 5 and 12", half_chord(13, 12) == 5 and half_chord(13, 5) == 12)
ok("ex2: 17 or 7", 12 + 5 == 17 and 12 - 5 == 7)
# ex3: equal chords at equal distances (numeric instance)
A, B, C, D = on(10), on(100), on(200), on(290)
ok("ex3: instance has AB = CD", near(d(A, B), d(C, D), T))
ok("ex3: OM = ON", near(d(O, foot(O, A, B)), d(O, foot(O, C, D)), T))
# ex4: Bagrut winter 2022 Q4a
B, C, A = P(-1, 0), P(1, 0), on(70)
G = P(2 * A.x - C.x, 2 * A.y - C.y, evaluate=False)
D = second(B, G, O, 1)
ok("ex4: GA = AC", near(d(G, A), d(A, C), T))
ok("ex4: angle BAC = 90", near(deg(B, A, C), 90, T))
ok("ex4: BG = BC", near(d(B, G), d(B, C), T))
ok("ex4: AB bisects angle GBC", near(deg(G, B, A), deg(A, B, C), T))
ok("ex4: D on the circle, between G and B", near(d(O, D), 1, T) and near(d(G, D) + d(D, B), d(G, B), T))
# ex5
A, B = P(-5, 0), P(5, 0)
C = P(-R(7, 5), R(24, 5))
ok("ex5: instance (C on circle, AC = 6)", d(O, C) == 5 and d(A, C) == 6)
ok("ex5a: BC = 8", d(B, C) == 8 and sqrt(10**2 - 6**2) == 8)
ok("ex5b: distance 4", d(O, foot(O, A, C)) == 4 and half_chord(5, 3) == 4)
ok("ex5b: midsegment BC/2", d(O, mid(A, C)) == d(B, C) / 2)

# ---------- Practice, level A ----------
ok("A1: 6", half_chord(10, 8) == 6)
ok("A2: 30", 2 * half_chord(17, 8) == 30)
ok("A3: 10", sqrt(6**2 + 8**2) == 10)
A, B = on(180), on(0)
C = on(70)  # central angle COB = 70, so the inscribed angle CAB is 35
ok("A4: instance has angle CAB = 35", near(deg(C, A, B), 35, T))
ok("A4: 90 and 55", near(deg(A, C, B), 90, T) and near(deg(C, B, A), 55, T))
ok("A5: chords 10 and 6", 2 * half_chord(sqrt(34), 3) == 10 and 2 * half_chord(sqrt(34), 5) == 6)
ok("A5: nearer chord is longer", 10 > 6)

# ---------- Practice, level B ----------
C, A, B = P(0, 0), P(8, 0), P(0, 15)
Oc = mid(A, B)
ok("B1a: AB = 17, radius 8.5", d(A, B) == 17 and d(Oc, C) == R("8.5"))
ok("B1b: distance 4", d(Oc, foot(Oc, B, C)) == 4)
ok("B1b: by Pythagoras", sqrt(R("8.5") ** 2 - R("7.5") ** 2) == 4 and R("8.5") ** 2 == R("72.25") and R("7.5") ** 2 == R("56.25"))
# B2: equal distances -> equal chords (numeric instance built from the distances)
dist = R(3, 5)
h = half_chord(1, dist)
A, B = P(-h, dist), P(h, dist)
C, D = P(dist, -h), P(dist, h)
ok("B2: both chords at distance 3/5", d(O, foot(O, A, B)) == dist and d(O, foot(O, C, D)) == dist)
ok("B2: AB = CD", d(A, B) == d(C, D))
# B3
A, B = P(-4, 3), P(4, 3)
M, Pp, Q = mid(A, B), P(0, 5), P(0, -5)
ok("B3: instance (R = 5, AB = 8)", d(O, A) == 5 and d(A, B) == 8)
ok("B3a: OM = 3, MP = 2, MQ = 8", d(O, M) == 3 and d(M, Pp) == 2 and d(M, Q) == 8)
ok("B3b: AP = 2 sqrt 5, AQ = 4 sqrt 5", d(A, Pp) == 2 * sqrt(5) and d(A, Q) == 4 * sqrt(5))
ok("B3c: 20 + 80 = 100", d(A, Pp) ** 2 + d(A, Q) ** 2 == 100 == d(Pp, Q) ** 2)
ok("B3c: right angle", perp(A, Pp, A, Q))
# B4
A, B = P(-1, 0), P(1, 0)
M = P(R(2, 5), 0)
C, D = P(M.x, half_chord(1, M.x)), P(M.x, -half_chord(1, M.x))
ok("B4a: CM = MD", d(C, M) == d(M, D))
ok("B4b: AC = AD", d(A, C) == d(A, D))

# ---------- Practice, level C ----------
# C1: Bagrut summer B 2025 Q4 b(1)
r48 = R("4.8")
A, B = P(-r48, 0), P(r48, 0)
C = P(R(28, 15), 4 * sqrt(11) / 3)
ok("C1: instance (C on circle, AC = 8)", eq(d(O, C), r48) and eq(d(A, C), 8))
Pm = mid(B, C)
ok("C1: PO = 4", eq(d(O, Pm), 4))
K = P(-r48 * Pm.x / 4, -r48 * Pm.y / 4)
ok("C1: K on the circle, K-O-P collinear", eq(d(O, K), r48) and par(K, O, O, Pm))
E = meet(C, K, A, O)
ok("C1: E on the radius AO", E.y == 0 and -r48 < sp.N(E.x) < 0)
ok("C1: given angle EKO = angle ABK holds", near(deg(E, K, O), deg(A, B, K), T))
ok("C1: angle CKB = angle CAB = 2 alpha", near(deg(C, K, B), deg(C, A, B), T) and near(deg(C, K, B), 2 * deg(A, B, K), T))
ok("C1: angle AOK = 2 alpha", near(deg(A, O, K), 2 * deg(A, B, K), T))
ok("C1: AC parallel to KP", par(A, C, K, Pm))
ok("C1: angle ACB = 90, OP perpendicular to CB", perp(C, A, C, B) and perp(O, Pm, C, B))
ok("C1: PO = AC/2", eq(d(O, Pm), d(A, C) / 2))
# C2
A, B, C = P(2, 6), P(0, 0), P(7, 0)
ok("C2: triangle is acute", all(x > 0 for x in ((B - A).dot(C - A), (A - B).dot(C - B), (A - C).dot(B - C))))
E, F, M = foot(B, A, C), foot(C, A, B), mid(B, C)
ok("C2a: ME = MF = BC/2", d(M, E) == d(M, F) == d(B, C) / 2)
ok("C2b: B, C, E, F on the circle centred M", d(M, B) == d(M, C) == d(M, E) == d(M, F))
ok("C2c: MN perpendicular to EF", perp(M, mid(E, F), E, F))
# C3
A, B = P(-8, 6), P(8, 6)
Pp = P(-4, 6)
ok("C3: instance (R = 10, AB = 16, AP = 4)", d(O, A) == 10 and d(A, B) == 16 and d(A, Pp) == 4)
ok("C3a: OM = 6, MP = 4, OP = 2 sqrt 13", d(O, mid(A, B)) == 6 and d(mid(A, B), Pp) == 4 and d(O, Pp) == 2 * sqrt(13))
ok("C3a: about 7.21", round(float(2 * sqrt(13)), 2) == 7.21)
ok("C3b: CD = 8 sqrt 3", 2 * half_chord(10, 2 * sqrt(13)) == 8 * sqrt(3) and sqrt(48) == 4 * sqrt(3))
ok("C3b: about 13.86", round(float(8 * sqrt(3)), 2) == 13.86)
t = sp.symbols("t", real=True)
length = 2 * sqrt(100 - (2 * sqrt(13) * sp.cos(t)) ** 2)  # chord through P at angle t to OP's normal
ok("C3c: shortest chord is the one perpendicular to OP", sp.minimum(length, t, sp.Interval(0, sp.pi)) == 8 * sqrt(3))
ok("C3c: AB is nearer and longer", 6 < 2 * sqrt(13) and 16 > 8 * sqrt(3))

# ---------- Self-check ----------
ok("Q1: 4", half_chord(5, 3) == 4)
ok("Q2: 90", near(deg(on(0), on(123), on(180)), 90, T))
ok("Q3: nearer chord longer", half_chord(10, 2) > half_chord(10, 7))
ok("Q4: circumcentre of a right triangle", d(mid(P(3, 0), P(0, 4)), P(0, 0)) == R(5, 2))
ok("Q5: perpendicular", nperp(O, mid(on(15), on(95)), on(15), on(95)))

print(f"\n{count} checks passed")
