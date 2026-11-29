"""Checks for lesson 20 (571-20-tangent.md). Run: python3 -I 571-20-tangent.py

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


def tangents(Pt, radius):
    """Exact tangency points from Pt = (p, 0) to the circle x^2 + y^2 = radius^2."""
    p = Pt.x
    x = R(radius) ** 2 / p
    y = sqrt(R(radius) ** 2 - x**2)
    return P(x, y), P(x, -y)


def incircle(A, B, C):
    """Incentre, inradius and the touch points on BC, CA, AB."""
    a, b, c = d(B, C), d(C, A), d(A, B)
    I = P(sp.simplify((a * A.x + b * B.x + c * C.x) / (a + b + c)),
          sp.simplify((a * A.y + b * B.y + c * C.y) / (a + b + c)))
    r = sp.simplify(2 * area(A, B, C) / (a + b + c))
    return I, r, foot(I, B, C), foot(I, C, A), foot(I, A, B)


# ---------- Explanation ----------

# Theorem A (proof by contradiction): a non-perpendicular line through T meets the circle again.
Tp = P(R(3, 5), R(4, 5))
X = P(2, 3)
H = foot(O, Tp, X)
Tq = P(2 * H.x - Tp.x, 2 * H.y - Tp.y)
ok("thm A: line not perpendicular to OT", not perp(O, Tp, Tp, X))
ok("thm A: mirror point T' differs from T", Tq != Tp)
ok("thm A: T' is on the circle too", eq(d(O, Tq), 1))

# Theorem B: on the perpendicular at T every other point is outside the circle.
u = P(-Tp.y, Tp.x)
for k in (R(-3), R(-1, 7), R(1, 100), R(5, 2)):
    Xk = P(Tp.x + k * u.x, Tp.y + k * u.y)
    ok(f"thm B: OX > OT for k={k}", d(O, Xk) > 1)
t = sp.symbols("t", real=True)
ok("thm B: OX^2 = 1 + t^2 symbolically",
   eq((Tp.x + t * u.x) ** 2 + (Tp.y + t * u.y) ** 2, 1 + t**2))

# Theorems C and D on a concrete instance: radius 5, P at distance 13.
Pt = P(13, 0)
A, B = tangents(Pt, 5)
ok("tangency points on the circle", eq(d(O, A), 5) and eq(d(O, B), 5))
ok("thm A on instance: OA perp PA, OB perp PB", perp(O, A, Pt, A) and perp(O, B, Pt, B))
ok("thm C: PA = PB", eq(d(Pt, A), d(Pt, B)))
ok("thm D: OP bisects angle APB", near(deg(A, Pt, O), deg(B, Pt, O), T))
ok("OP bisects central angle AOB", near(deg(A, O, Pt), deg(B, O, Pt), T))
ok("property 1: APB + AOB = 180", near(deg(A, Pt, B) + deg(A, O, B), 180, T))
M = mid(A, B)
ok("property 2: OP perp AB and bisects it", perp(O, Pt, A, B) and eq(M.y, 0))
N = mid(O, Pt)
ok("property 3: P, A, O, B on the circle with diameter OP",
   all(eq(d(N, Z), d(O, Pt) / 2) for Z in (Pt, A, O, B)))
ok("section 4: PA^2 = OP^2 - R^2", eq(d(Pt, A) ** 2, 13**2 - 5**2))

# Section 5: tangent segments, general rule, on the 7-8-9 triangle.
A, B, C = tri(7, 8, 9)
I, r, D, E, F = incircle(A, B, C)
s = R(7 + 8 + 9, 2)
ok("sec 5: ID = IE = IF = r", eq(d(I, D), r) and eq(d(I, E), r) and eq(d(I, F), r))
ok("sec 5: AF = AE = s - BC", eq(d(A, F), s - 7) and eq(d(A, E), s - 7))
ok("sec 5: BF = BD = s - CA", eq(d(B, F), s - 8) and eq(d(B, D), s - 8))
ok("sec 5: CD = CE = s - AB", eq(d(C, D), s - 9) and eq(d(C, E), s - 9))

# Right triangle: CDIE is a square and r = (BC + CA - AB) / 2.
C, B, A = P(0, 0), P(8, 0), P(0, 6)
I, r, D, E, F = incircle(A, B, C)
ok("sec 5 right triangle: r = (a+b-c)/2", eq(r, R(8 + 6 - 10, 2)))
ok("sec 5 right triangle: CD = CE = r", eq(d(C, D), r) and eq(d(C, E), r))
ok("sec 5 right triangle: CDIE has right angles at D and E", perp(I, D, C, D) and perp(I, E, C, E))

# Section 6: construction from an outside point (circle on diameter OP).
Pt = P(4, 1)
x, y = sp.symbols("x y", real=True)
sols = sp.solve([x**2 + y**2 - 4, (x - 2) ** 2 + (y - R(1, 2)) ** 2 - R(17, 4)], [x, y])
ok("sec 6: two intersection points", len(sols) == 2)
for i, (sx, sy) in enumerate(sols):
    Z = P(sx, sy)
    ok(f"sec 6: PZ{i+1} perpendicular to radius OZ{i+1}", perp(O, Z, Pt, Z))

# ---------- Solved examples ----------

ok("ex1: tangent length 12", sqrt(13**2 - 5**2) == 12)

# ex2: angle APB = 40.  Tangency points at +-70 degrees, P on the x axis.
A, B = on(70), on(-70)
Pt = P(1 / sp.cos(sp.N(70 * sp.pi / 180, 30)), 0)
ok("ex2: PA perp OA (instance is valid)", nperp(O, A, Pt, A))
ok("ex2: angle APB = 40", near(deg(A, Pt, B), 40, T))
ok("ex2: angle AOB = 140", near(deg(A, O, B), 140, T))
ok("ex2: angle APO = 20", near(deg(A, Pt, O), 20, T))
ok("ex2: angle PAB = 70", near(deg(Pt, A, B), 70, T))

# ex3: triangle 7, 8, 9.
A, B, C = tri(7, 8, 9)
I, r, D, E, F = incircle(A, B, C)
ok("ex3: AF = 5", eq(d(A, F), 5))
ok("ex3: BD = 4", eq(d(B, D), 4))
ok("ex3: CE = 3", eq(d(C, E), 3))
xx, yy, zz = sp.symbols("xx yy zz")
ok("ex3: the system gives 5, 4, 3",
   sp.solve([xx + yy - 9, yy + zz - 7, zz + xx - 8], [xx, yy, zz]) == {xx: 5, yy: 4, zz: 3})

# ex4: summer B 2023, question 1 part b.  R = 1: O origin, A = (1,0), B = (-1,0), C = (-3,0).
A, B, C = P(1, 0), P(-1, 0), P(-3, 0)
ok("ex4: B is the midpoint of AC", mid(A, C) == B)
D = P(-R(1, 3), 2 * sqrt(2) / 3)
ok("ex4: D on the circle and CD tangent", eq(d(O, D), 1) and perp(O, D, C, D))
E = meet(C, D, A, P(1, 1))
ok("ex4: CO = 3R, CA = 4R", d(C, O) == 3 and d(C, A) == 4)
ok("ex4: CD = 2*sqrt(2)*R", eq(d(C, D), 2 * sqrt(2)))
ok("ex4: EA = ED = sqrt(2)*R", eq(d(E, A), sqrt(2)) and eq(d(E, D), sqrt(2)))
ok("ex4 (1): angles OAE and ODE are right", perp(O, A, E, A) and perp(O, D, E, D))
tt = sp.symbols("tt", positive=True)
ok("ex4: Pythagoras equation gives t = sqrt(2)",
   sp.solve(sp.Eq(16 + tt**2, (2 * sqrt(2) + tt) ** 2), tt) == [sqrt(2)])
ok("ex4: OE = sqrt(3)*R", eq(d(O, E), sqrt(3)))
N = mid(O, E)
ok("ex4 (2): A, O, D, E on a circle of radius sqrt(3)/2 * R",
   all(eq(d(N, Z), sqrt(3) / 2) for Z in (A, O, D, E)))

# ex5: summer A 2025, question 4 parts a-b.  Small circle: centre O, radius 1.  Big circle: centre M.
A = P(0, 1)
K = P(-R(12, 5), 1)
Mc = mid(O, K)
Rbig = d(Mc, O)
ok("ex5: AK tangent to the small circle at A", perp(O, A, A, K))
ok("ex5: O, A, K on the big circle", eq(d(Mc, A), Rbig) and eq(d(Mc, K), Rbig))
ok("ex5 b: KO is a diameter, M the centre", eq(d(K, O), 2 * Rbig))
for th in (120, 150, 165):
    E = on(th)
    ok(f"ex5 a: angle AOE = 2 * angle KAE (E at {th})", near(deg(A, O, E), 2 * deg(K, A, E), T))
# The exam's configuration: M, the midpoint of OK, lies on line AE.
E = second(A, Mc, O, 1)
ok("ex5: E on the small circle, on segment AM", near(d(O, E), 1, T) and 0 < float((E - A).dot(Mc - A) / (Mc - A).dot(Mc - A)) < 1)
ok("ex5 a: in the exam configuration", near(deg(A, O, E), 2 * deg(K, A, E), T))

# ---------- Practice, level A ----------

ok("A1: 15", sqrt(17**2 - 8**2) == 15)
ok("A2: 25", sqrt(24**2 + 7**2) == 25)

A, B = on(55), on(-55)
Pt = P(1 / sp.cos(sp.N(55 * sp.pi / 180, 30)), 0)
ok("A3: instance has angle APB = 70", nperp(O, A, Pt, A) and near(deg(A, Pt, B), 70, T))
ok("A3: angle AOB = 110", near(deg(A, O, B), 110, T))
ok("A3: angle APO = 35", near(deg(A, Pt, O), 35, T))

Pt = P(2, 0)
A, B = tangents(Pt, 1)
ok("A4: instance has angle AOB = 120", near(deg(A, O, B), 120, T))
ok("A4: triangle PAB is equilateral", eq(d(Pt, A), d(A, B)) and eq(d(Pt, B), d(A, B)))

C, B, A = P(0, 0), P(8, 0), P(0, 15)
I, r, D, E, F = incircle(A, B, C)
ok("A5: hypotenuse 17", d(A, B) == 17)
ok("A5 a: r = 3", eq(r, 3))
ok("A5 b: hypotenuse split into 5 and 12", {sp.simplify(d(B, F)), sp.simplify(d(A, F))} == {5, 12})

# ---------- Practice, level B ----------

Pt = P(10, 0)
A, B = tangents(Pt, 6)
M = meet(O, Pt, A, B)
ok("B1 a: PA = 8", eq(d(Pt, A), 8))
ok("B1 b: AM = 4.8", eq(d(A, M), R("4.8")))
ok("B1 b: AB = 9.6", eq(d(A, B), R("9.6")))
ok("B1 c: OM = 3.6", eq(d(O, M), R("3.6")))

A, B = on(37), on(217)
ok("B2: AB is a diameter", near(d(A, B), 2, T))
ok("B2: tangents at A and B are parallel",
   npar(A, P(A.x - A.y, A.y + A.x, evaluate=False), B, P(B.x - B.y, B.y + B.x, evaluate=False)))

A, B, C = tri(14, 15, 13)
ok("B3: area 84", eq(area(A, B, C), 84))
I, r, D, E, F = incircle(A, B, C)
ok("B3 a: from A 7", eq(d(A, F), 7) and eq(d(A, E), 7))
ok("B3 a: from B 6", eq(d(B, F), 6) and eq(d(B, D), 6))
ok("B3 a: from C 8", eq(d(C, D), 8) and eq(d(C, E), 8))
ok("B3 b: r = 4", eq(r, 4))
ok("B3 c: AI = sqrt(65)", eq(d(A, I), sqrt(65)))
ok("B3 c: about 8.06", round(float(sqrt(65)), 2) == 8.06)

Tp = P(0, 5)
A, B = P(-12, 5), P(12, 5)
ok("B4: A, B on the big circle", d(O, A) == 13 and d(O, B) == 13)
ok("B4: AB tangent to the small circle at T", perp(O, Tp, A, B) and d(O, Tp) == 5)
ok("B4 a: T is the midpoint of AB", mid(A, B) == Tp)
ok("B4 b: AB = 24", d(A, B) == 24)

# ---------- Practice, level C ----------

# C1: summer B 2024, question 4 part c.
A, B = P(1, 0), P(-1, 0)
for th in (125, 110, 140):
    C = on(th)
    Nc = mid(O, C)
    rad = d(Nc, C)
    E = second(C, B, Nc, rad)
    D = second(C, A, Nc, rad)
    F = second(O, B, Nc, rad)
    ok(f"C1 ({th}): E on side BC, D on side AC, F on segment BO",
       near(d(B, E) + d(E, C), d(B, C), T) and near(d(A, D) + d(D, C), d(A, C), T)
       and near(d(B, F) + d(F, O), 1, T))
    ok(f"C1 ({th}): C, E, F, O, D on one circle",
       all(near(d(Nc, Z), rad, T) for Z in (C, E, F, O, D)))
    ok(f"C1 ({th}): ED parallel to AB", npar(E, D, A, B, T))
    ok(f"C1 ({th}): OD perp AC (part b)", nperp(O, D, A, C, T))
    L2 = P(C.x - C.y, C.y + C.x, evaluate=False)
    ok(f"C1 ({th}): l is tangent to the big circle at C", nperp(O, C, C, L2, T))
    ok(f"C1 ({th}): l is perpendicular to the radius NC of the small circle", nperp(Nc, C, C, L2, T))
    H = foot(Nc, C, L2)
    ok(f"C1 ({th}): distance from N to l equals the small radius", near(d(Nc, H), rad, T))

# C2: radius 5, OP = 13, AC a diameter.
Pt = P(13, 0)
A, B = tangents(Pt, 5)
C = P(-A.x, -A.y)
ok("C2 a: BC parallel to OP", par(B, C, O, Pt))
ok("C2: angle ABC = 90", perp(A, B, C, B))
M = mid(A, B)
ok("C2 b: PA = 12", eq(d(Pt, A), 12))
ok("C2 b: AM = 60/13", eq(d(A, M), R(60, 13)))
ok("C2 b: OM = 25/13", eq(d(O, M), R(25, 13)))
ok("C2 b: BC = 50/13", eq(d(B, C), R(50, 13)))
ok("C2 b: about 3.85", round(float(R(50, 13)), 2) == 3.85)

# C3: right triangle, AF = 4, FB = 6.
rr = sp.symbols("rr", positive=True)
ok("C3 a: r = 2", sp.solve(sp.Eq((4 + rr) ** 2 + (6 + rr) ** 2, 100), rr) == [2])
C, B, A = P(0, 0), P(8, 0), P(0, 6)
I, r, D, E, F = incircle(A, B, C)
ok("C3: instance has AF = 4, FB = 6, r = 2", eq(d(A, F), 4) and eq(d(F, B), 6) and eq(r, 2))
ok("C3 b: legs 6 and 8", d(C, A) == 6 and d(C, B) == 8)
ok("C3 c: area 24 = AF * FB", eq(area(A, B, C), 24) and 4 * 6 == 24)

# ---------- Self-check ----------

Pt = P(5, 0)
A, B = tangents(Pt, 3)
ok("Q1: tangent perpendicular to radius", perp(O, A, Pt, A))
ok("Q2: tangent length 4", eq(d(Pt, A), 4))
A, B = on(65), on(-65)
Pt = P(1 / sp.cos(sp.N(65 * sp.pi / 180, 30)), 0)
ok("Q3: APB = 50 gives AOB = 130", near(deg(A, Pt, B), 50, T) and near(deg(A, O, B), 130, T))
A, B, C = tri(7, 5, 6)
I, r, D, E, F = incircle(A, B, C)
ok("Q5: tangent segment from the vertex opposite the side 7 is 2", eq(d(A, F), 2) and eq(d(A, E), 2))
Pt = P(5, 0)
A, B = tangents(Pt, 3)
ok("Q6: OP bisects the angle and is the perpendicular bisector of AB",
   near(deg(A, Pt, O), deg(B, Pt, O), T) and perp(O, Pt, A, B) and eq(mid(A, B).y, 0))

print(f"\n{count} checks passed")
