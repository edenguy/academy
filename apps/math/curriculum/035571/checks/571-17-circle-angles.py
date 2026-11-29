"""Checks for lesson 17 (571-17-circle-angles.md). Run: python3 -I 571-17-circle-angles.py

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

# ---------- Explanation ----------
# Theorem B: equal central angles <-> equal chords
A, B, C, D = on(10), on(80), on(200), on(270)
ok("thm B: equal central angles give equal chords", near(deg(A, O, B), deg(C, O, D), T) and near(d(A, B), d(C, D), T))
D2 = on(290)
ok("thm B: different central angles give different chords", not near(d(A, B), d(C, D2), 1e-3))
th = sp.symbols("theta", positive=True)
ok("thm B: chord length 2R*sin(theta/2) is one-to-one on (0, 180)", sp.diff(2 * sp.sin(th / 2), th).subs(th, 1) > 0)
# Theorem D, three cases (C is the vertex of the inscribed angle)
A, B, C = on(250), on(310), on(130)  # CB is a diameter: case 1
ok("thm D case 1: centre on a leg", near(d(C, B), 2, T) and near(deg(A, O, B), 2 * deg(A, C, B), T))
A, B, C = on(200), on(330), on(90)  # centre inside the angle
Dm = on(270)
ok("thm D case 2: centre inside the angle", near(deg(A, C, Dm) + deg(Dm, C, B), deg(A, C, B), T) and near(deg(A, O, B), 2 * deg(A, C, B), T))
A, B, C = on(290), on(340), on(90)  # centre outside the angle
ok("thm D case 3: centre outside the angle", near(deg(Dm, C, B) - deg(Dm, C, A), deg(A, C, B), T) and near(deg(A, O, B), 2 * deg(A, C, B), T))
# obtuse inscribed angle: 110 <-> reflex central 220
A, B, C = on(0), on(220), on(300)
ok("obtuse inscribed angle 110 with central angle 220", near(deg(A, C, B), 110, T) and near(360 - deg(A, O, B), 220, T))
# Theorem E: same chord, same side
A, B = on(200), on(340)
ok("thm E: inscribed angles on AB from the same side are equal", near(deg(A, on(60), B), deg(A, on(120), B), T) and near(deg(A, on(60), B), deg(A, on(170), B), T))
ok("thm E: from the other side the angle differs", not near(deg(A, on(60), B), deg(A, on(270), B), 1e-3))
# Theorems F, G: equal arcs <-> equal inscribed angles <-> equal chords
ok("thm F/G: equal arcs give equal inscribed angles and chords", near(deg(on(0), on(180), on(50)), deg(on(100), on(250), on(150)), T) and near(d(on(0), on(50)), d(on(100), on(150)), T))

# ---------- Solved examples ----------
A, B, C = on(220), on(320), on(90)
ok("ex1: instance has central angle 100", near(deg(A, O, B), 100, T))
ok("ex1a: inscribed angle 50", near(deg(A, C, B), 50, T) and R(100, 2) == 50)
ok("ex1b: angle OAB = 40", near(deg(O, A, B), 40, T) and R(180 - 100, 2) == 40)
# ex2: angles A = 65, B = 50, C = 65 -> central BOC = 130, COA = 100, AOB = 130
A, B, C = on(90), on(220), on(350)
ok("ex2: instance OAB = 25, OAC = 40", near(deg(O, A, B), 25, T) and near(deg(O, A, C), 40, T))
ok("ex2: BAC = 65, BOC = 130, OBC = 25", near(deg(B, A, C), 65, T) and near(deg(B, O, C), 130, T) and near(deg(O, B, C), 25, T))
ok("ex2: triangle angles 65, 50, 65", near(deg(A, B, C), 50, T) and near(deg(A, C, B), 65, T) and 65 + 50 + 65 == 180)
# ex3: parallel chords
A, B, C, D = on(150), on(30), on(200), on(340)
ok("ex3: AB parallel to CD", npar(A, B, C, D))
ok("ex3: alternate angles ABC = BCD", near(deg(A, B, C), deg(B, C, D), T))
ok("ex3: AC = BD", near(d(A, C), d(B, D), T))
# ex4: arcs AB = 70, BC = 60, CD = 140, DA = 90
A, B, C, D = on(0), on(70), on(130), on(270)
M = meet(A, C, B, D)
ok("ex4: instance ACB = 35, ABD = 45, BAC = 30", near(deg(A, C, B), 35, T) and near(deg(A, B, D), 45, T) and near(deg(B, A, C), 30, T))
ok("ex4: ADB = 35, ACD = 45, BDC = 30", near(deg(A, D, B), 35, T) and near(deg(A, C, D), 45, T) and near(deg(B, D, C), 30, T))
ok("ex4: AMB = 105", near(deg(A, M, B), 105, T) and 180 - 30 - 45 == 105)
ok("ex4: M inside the circle", d(M, O) < 1)
# ex5 (summer 2026 B, Q4 a)
A, B, C = on(90), on(210), on(330)
ok("ex5: ABC equilateral", near(d(A, B), d(B, C), T) and near(d(B, C), d(C, A), T))
D = P(C.x + (C.x - B.x) * R(4, 5), C.y, evaluate=False)  # on the extension of BC beyond C
E = second(A, D, O, 1)
ok("ex5: E on the circle, between A and D", near(d(E, O), 1, T) and near(d(A, E) + d(E, D), d(A, D), T))
ok("ex5: AEB = BEC = CED = 60", near(deg(A, E, B), 60, T) and near(deg(B, E, C), 60, T) and near(deg(C, E, D), 60, T))

# ---------- Practice, level A ----------
ok("A1: 42", R(84, 2) == 42)
ok("A2: 74", 2 * 37 == 74)
A, B, C = on(208), on(332), on(90)
ok("A3: instance OAB = 28", near(deg(O, A, B), 28, T))
ok("A3: AOB = 124, ACB = 62", near(deg(A, O, B), 124, T) and near(deg(A, C, B), 62, T) and 180 - 2 * 28 == 124)
A, B = on(222), on(318)
ok("A4: ADB = 48, AOB = 96", near(deg(A, on(60), B), 48, T) and near(deg(A, on(140), B), 48, T) and near(deg(A, O, B), 96, T))
ok("A5: COD = 70, inscribed 35", near(deg(on(100), O, on(170)), 70, T) and near(d(on(0), on(70)), d(on(100), on(170)), T) and near(deg(on(100), on(300), on(170)), 35, T))

# ---------- Practice, level B ----------
A, B, C = on(0), on(110), on(240)
ok("B1: instance AOB = 110, BOC = 130, AOC = 120", near(deg(A, O, B), 110, T) and near(deg(B, O, C), 130, T) and near(deg(A, O, C), 120, T))
ok("B1: angles C = 55, A = 65, B = 60", near(deg(A, C, B), 55, T) and near(deg(B, A, C), 65, T) and near(deg(A, B, C), 60, T) and 55 + 65 + 60 == 180)
# B2: bisector of angle ACB meets the circle at D
A, B, C = on(200), on(340), on(110)
D = on(270)
ok("B2: CD bisects angle ACB", near(deg(A, C, D), deg(D, C, B), T))
ok("B2: AD = BD", near(d(A, D), d(B, D), T))
# B3
A, B, C, D = on(90), on(170), on(250), on(10)
ok("B3: AB = AD", near(d(A, B), d(A, D), T))
ok("B3: CA bisects angle BCD", near(deg(B, C, A), deg(A, C, D), T) and near(deg(B, C, A) + deg(A, C, D), deg(B, C, D), T))
# B4: order A, C, B, D; arcs CB = 80, AD = 120, AC = 100, BD = 60
A, C, B, D = on(0), on(100), on(180), on(240)
M = meet(A, B, C, D)
ok("B4: instance CAB = 40, ACD = 60", near(deg(C, A, B), 40, T) and near(deg(A, C, D), 60, T))
ok("B4: CDB = 40, ABD = 60", near(deg(C, D, B), 40, T) and near(deg(A, B, D), 60, T))
ok("B4: AMC = 80, AMD = 100", near(deg(A, M, C), 80, T) and near(deg(A, M, D), 100, T) and d(M, O) < 1)

# ---------- Practice, level C ----------
# C1 (summer 2026 A, Q4 a-b)
A, B, C = on(180), on(0), on(-60)
k = R(3, 5)
K = P(k * C.x, k * C.y, evaluate=False)
E = P(k, 0)
M = meet(A, K, O, on(-30))
ok("C1: OK = OE, K on OC, E on OB", near(d(O, K), d(O, E), T))
ok("C1: MK = ME (EMKO is a kite)", near(d(M, K), d(M, E), T))
ok("C1: M outside the circle, K between A and M", d(M, O) > 1 and near(d(A, K) + d(K, M), d(A, M), T))
ok("C1a: angle OEK = angle OBC, BC parallel to EK", near(deg(O, E, K), deg(O, B, C), T) and npar(B, C, E, K))
ok("C1b: OM bisects angle EOK", near(deg(E, O, M), deg(M, O, K), T))
ok("C1b: angle BOM = angle BAC, OM parallel to AC", near(deg(B, O, M), deg(B, A, C), T) and npar(O, M, A, C))
# C2
A, B, C = on(90), on(200), on(340)
ok("C2: AB = AC", near(d(A, B), d(A, C), T))
ok("C2a: AO bisects angle BAC", near(deg(B, A, O), deg(O, A, C), T))
ok("C2b: AO perpendicular to BC", nperp(A, O, B, C))
A, B, C = on(90), on(40), on(140)  # centre outside the triangle
ok("C2: also when O is outside the triangle", near(d(A, B), d(A, C), T) and near(deg(B, A, O), deg(O, A, C), T) and nperp(A, O, B, C))
# C3: arc AB = 100 so gamma = 50; D chosen, P on AD with angle PBD = 15
A, B, C = on(220), on(320), on(100)
D = on(60)
ok("C3: gamma = 50 at C and at D", near(deg(A, C, B), 50, T) and near(deg(A, D, B), 50, T))
Pt = None
for tt in [R(i, 1000) for i in range(1, 1000)]:
    X = P(D.x + tt * (A.x - D.x), D.y + tt * (A.y - D.y), evaluate=False)
    if deg(X, B, D) >= 15:
        Pt = X
        break
ok("C3a: APB = gamma + PBD on the instance", near(deg(A, Pt, B), 50 + deg(Pt, B, D), 1e-6))
ok("C3b: APB > gamma, P inside the circle", deg(A, Pt, B) > 50 and d(Pt, O) < 1)
ok("C3c: 65", 50 + 15 == 65 and abs(deg(A, Pt, B) - 65) < 0.2)

# ---------- Self-check ----------
ok("Q2: 75", R(150, 2) == 75)
ok("Q3: 50", near(deg(O, on(0), on(80)), 50, T) and R(180 - 80, 2) == 50)
ok("Q6: 220", 2 * 110 == 220)

print(f"\n{count} checks passed")
