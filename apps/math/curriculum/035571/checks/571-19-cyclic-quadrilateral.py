"""Checks for lesson 19 (571-19-cyclic-quadrilateral.md). Run: python3 -I 571-19-cyclic-quadrilateral.py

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


def centre3(X, Y, Z):
    """Circumcentre of three points (numeric or exact)."""
    x, y = sp.symbols("x y")
    sol = sp.solve(
        [
            (x - X.x) ** 2 + (y - X.y) ** 2 - (x - Y.x) ** 2 - (y - Y.y) ** 2,
            (x - X.x) ** 2 + (y - X.y) ** 2 - (x - Z.x) ** 2 - (y - Z.y) ** 2,
        ],
        [x, y],
    )
    return P(sol[x], sol[y], evaluate=False)


def quad_angles(A, B, C, D):
    return deg(D, A, B), deg(A, B, C), deg(B, C, D), deg(C, D, A)


# ---------- Explanation ----------
# Theorem A on several inscribed quadrilaterals (including an obtuse inscribed angle)
for ths in ((10, 80, 170, 300), (0, 40, 90, 200), (20, 140, 200, 260)):
    a, b, c, e = quad_angles(*(on(t) for t in ths))
    ok(f"thm A: opposite angles sum to 180 for {ths}", near(a + c, 180, T) and near(b + e, 180, T))
# the two central angles on the two arcs BD add up to 360
ok("thm A: central angles 2A + 2C = 360", near(2 * a + 2 * c, 360, T))
# Theorem B (idea): a fourth vertex inside the circle gives a larger sum, outside a smaller one
A, B, C = on(200), on(90), on(340)
Din, Dout = P(0, R(-1, 2)), P(0, -2)
ok("thm B: D inside gives B + D > 180", deg(A, B, C) + deg(A, Din, C) > 180 + T)
ok("thm B: D outside gives B + D < 180", deg(A, B, C) + deg(A, Dout, C) < 180 - T)
ok("thm B: D on the circle gives exactly 180", near(deg(A, B, C) + deg(A, on(270), C), 180, T))
# one pair is enough: angle sum of a quadrilateral
ok("one pair suffices", 360 - 180 == 180)
# two opposite right angles -> the other diagonal is a diameter
A, C = P(0, 0), P(5, 0)
B, D = P(R(9, 5), R(12, 5)), P(R(16, 5), -R(12, 5))
ok("section 6: right angles at B and D", perp(B, A, B, C) and perp(D, A, D, C))
Mq = mid(A, C)
ok("section 6: midpoint of AC is equidistant from all four", d(Mq, A) == d(Mq, B) == d(Mq, C) == d(Mq, D))

# ---------- Solved examples ----------
ok("ex1: 110 and 75", 180 - 70 == 110 and 180 - 105 == 75 and 70 + 105 + 110 + 75 == 360)
# ex2: inscribed trapezoid is isosceles
A, B, C, D = on(120), on(60), on(-20), on(200)
ok("ex2: AB parallel to DC", npar(A, B, D, C))
ok("ex2: angle ABD = angle BDC", near(deg(A, B, D), deg(B, D, C), T))
ok("ex2: AD = BC", near(d(A, D), d(B, C), T))
# ex3: exterior angle
A, B, C, D = on(170), on(100), on(20), on(260)
E = P(2 * B.x - A.x, 2 * B.y - A.y, evaluate=False)
ok("ex3a: angle CBE = angle ADC", near(deg(C, B, E), deg(A, D, C), T))
ok("ex3b: 80 and 100", 180 - 80 == 100)
# ex4: Bagrut summer B 2022 Q1b
A, B, C = P(2, 6), P(0, 0), P(7, 0)
ok("ex4: triangle is acute", all(x > 0 for x in ((B - A).dot(C - A), (A - B).dot(C - B), (A - C).dot(B - C))))
D, E, F = foot(A, B, C), foot(B, A, C), foot(C, A, B)
H = meet(A, D, B, E)  # the point called O in the exam
ok("ex4: the three altitudes meet at one point", sp.Line(C, F).contains(H))
for name, V, X, Y in (("AEOF", A, E, F), ("BDOF", B, D, F), ("CDOE", C, D, E)):
    ok(f"ex4(1): {name} has two opposite right angles", perp(X, V, X, H) and perp(Y, V, Y, H))
    Mc = mid(V, H)
    ok(f"ex4(2): circle of {name} has diameter from the vertex to O", d(Mc, X) == d(Mc, Y) == d(V, H) / 2)
total = d(A, H) + d(B, H) + d(C, H)
scale = 20 / total
ok("ex4(2): sum of circumferences is 20 pi", eq(sp.pi * scale * d(A, H) + sp.pi * scale * d(B, H) + sp.pi * scale * d(C, H), 20 * sp.pi))
ok("ex4(2): about 62.83", round(float(20 * sp.pi), 2) == 62.83)
# ex5: Bagrut summer B 2024 Q4a -- general E on BC, F from the circle through C, E, O
A, B = P(1, 0), P(-1, 0)
C = on(125)
for k in (R(1, 2), R(2, 5), R(3, 5)):
    E = P(B.x + k * (C.x - B.x), B.y + k * (C.y - B.y), evaluate=False)
    cc = centre3(C, E, O)
    F = P(2 * cc.x, 0, evaluate=False)  # second meeting point of the circle with line AB (the first is O)
    ok(f"ex5: F on segment BO (k = {k})", -1 < float(F.x) < 0 and near(d(cc, F), d(cc, O), T))
    ok(f"ex5: angles EFO + ECO = 180 (k = {k})", near(deg(E, F, O) + deg(E, C, O), 180, T))
    ok(f"ex5: EF = EB (k = {k})", near(d(E, F), d(E, B), T))

# ---------- Practice, level A ----------
ok("A1: 95 and 70", 180 - 85 == 95 and 180 - 110 == 70)
ok("A2: yes, no, yes", 80 + 100 == 180 and 70 + 70 == 140 and 90 + 90 == 180)
ok("A2: each list sums to 360", 80 + 100 + 100 + 80 == 360 and 2 * 70 + 2 * 110 == 360 and 90 + 60 + 90 + 120 == 360)
x = sp.symbols("x")
sol = sp.solve(3 * x + 2 * x + 20 - 180, x)[0]
ok("A3: x = 32, angles 96 and 84", sol == 32 and 3 * sol == 96 and 2 * sol + 20 == 84)
ok("A4: 108 and 72", 180 - 72 == 108 and 180 - 108 == 72)
A, B, D, C = on(90), on(190), on(-10), on(270)
ok("A5: instance (AB = AD, angle BCD = 100)", near(d(A, B), d(A, D), T) and near(deg(B, C, D), 100, T))
ok("A5: 80 and 50", near(deg(B, A, D), 80, T) and near(deg(A, B, D), 50, T))

# ---------- Practice, level B ----------
# B1: a parallelogram with all four vertices on a circle
A, B = on(30), on(150)
C, D = P(-A.x, -A.y, evaluate=False), P(-B.x, -B.y, evaluate=False)
ok("B1: inscribed parallelogram has a right angle", npar(A, B, D, C) and npar(A, D, B, C) and near(deg(D, A, B), 90, T))
# a non-rectangular parallelogram is not cyclic
A, B, C, D = P(0, 0), P(4, 0), P(5, 2), P(1, 2)
cc = centre3(A, B, C)
ok("B1: slanted parallelogram is not cyclic", d(cc, D) != d(cc, A))
# B2
A, B, C, D = on(0), on(90), on(210), on(290)
ok("B2: instance", near(deg(A, B, D), 35, T) and near(deg(D, B, C), 40, T) and near(deg(B, D, C), 60, T))
ok("B2a: ADC = 105", near(deg(A, D, C), 105, T))
ok("B2b: ADB = 45", near(deg(A, D, B), 45, T))
ok("B2c: BAD = 100", near(deg(B, A, D), 100, T))
ok("B2d: BCD = 80", near(deg(B, C, D), 80, T) and 40 + 60 + 80 == 180)
# B3
A, B, C = from_angles(60, 70, 50)
D, E = foot(A, B, C), foot(B, A, C)
H = meet(A, D, B, E)
ok("B3a: right angles at D and E", near(deg(C, D, H), 90, T) and near(deg(C, E, H), 90, T))
ok("B3b: DHE = AHB = 130", near(deg(D, H, E), 130, T) and near(deg(A, H, B), 130, T))
# B4
A, B, C = P(0, 4), P(-3, 0), P(3, 0)
k = R(2, 5)
D, E = P(A.x + k * (B.x - A.x), A.y + k * (B.y - A.y)), P(A.x + k * (C.x - A.x), A.y + k * (C.y - A.y))
ok("B4: DE parallel to BC", par(D, E, B, C))
ok("B4: BDE + ECB = 180", near(deg(B, D, E) + deg(E, C, B), 180, T))
cc = centre3(B, D, E)
ok("B4: C on the circle through B, D, E", eq(d(cc, C), d(cc, B)))

# ---------- Practice, level C ----------
# C1: Bagrut summer B 2024 Q4b -- instance with E, D midpoints
A, B = P(1, 0), P(-1, 0)
C = on(125)
E, D = mid(B, C), mid(A, C)
cc = centre3(C, E, O)
F = P(2 * cc.x, 0, evaluate=False)
ok("C1: C, E, F, O, D on one circle", all(near(d(cc, X), d(cc, O), T) for X in (C, E, F, D)))
ok("C1: F on BO, D on AC, ED parallel to AB", -1 < float(F.x) < 0 and npar(E, D, A, B))
ok("C1(1): angle ODE = angle OCE = angle OBC", near(deg(O, D, E), deg(O, C, E), T) and near(deg(O, C, E), deg(O, B, C), T))
ok("C1(1): angle ODE = angle DOA", near(deg(O, D, E), deg(D, O, A), T))
ok("C1(1): OD parallel to BC, EDOB parallelogram", npar(O, D, B, C) and npar(E, D, O, B))
ok("C1(2): OD perpendicular to AC", nperp(O, D, A, C) and nperp(C, A, C, B))
# C2: two intersecting circles
c1, c2 = P(0, 0), P(6, 0)
Pp, Q = P(3, 4), P(3, -4)
ok("C2: P, Q on both circles", d(c1, Pp) == d(c2, Pp) == d(c1, Q) == d(c2, Q) == 5)
u, v = P(5, 1), P(5, -2)
A, B = second(Pp, Pp - u, c1, 5), second(Pp, Pp + u, c2, 5)
C, D = second(Q, Q - v, c1, 5), second(Q, Q + v, c2, 5)
ok("C2: A, C on circle 1; B, D on circle 2", d(c1, A) == d(c1, C) == 5 and d(c2, B) == d(c2, D) == 5)
ok("C2: P between A and B, Q between C and D", A.x < 3 < B.x and C.x < 3 < D.x)
ok("C2: PAC + PQC = 180 and PBD + PQD = 180", near(deg(Pp, A, C) + deg(Pp, Q, C), 180, T) and near(deg(Pp, B, D) + deg(Pp, Q, D), 180, T))
ok("C2: AC parallel to BD", par(A, C, B, D))
# C3
A, B, C, D = on(200), on(120), on(60), on(-20)
E = meet(A, B, D, C)
ok("C3: instance (EB = EC, angle E = 40)", near(d(E, B), d(E, C), T) and near(deg(A, E, D), 40, T))
ok("C3: B between A and E, C between D and E", near(d(A, B) + d(B, E), d(A, E), T) and near(d(D, C) + d(C, E), d(D, E), T))
ok("C3a: BC parallel to AD", npar(B, C, A, D))
ok("C3b: AB = DC", near(d(A, B), d(D, C), T))
ok("C3c: angles 70, 110, 110, 70", all(near(u, v, T) for u, v in zip(quad_angles(A, B, C, D), (70, 110, 110, 70))))

# ---------- Self-check ----------
ok("Q1: 115", 180 - 65 == 115)
ok("Q2: 100 + 80 = 180", 100 + 80 == 180 and 100 + 70 + 80 + 110 == 360)
ok("Q5: 95", 180 - (180 - 95) == 95)

print(f"\n{count} checks passed")
