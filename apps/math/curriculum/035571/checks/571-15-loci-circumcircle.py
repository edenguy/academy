"""Checks for lesson 15 (571-15-loci-circumcircle.md). Run: python3 -I 571-15-loci-circumcircle.py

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
    return P(c * sp.cos(angB * rad), c * sp.sin(angB * rad)), P(0, 0), P(1, 0)


def inradius(a, b, c):
    s = R(a + b + c) / 2
    area = sqrt(s * (s - a) * (s - b) * (s - c))
    return sp.simplify(2 * area / (a + b + c))


p, q, r, t = sp.symbols("p q r t", real=True)

# ---------- Explanation ----------
# Theorem A: a point on the perpendicular bisector is equidistant from the endpoints
A, B = P(-p, 0), P(p, 0)
X = P(0, t)
ok("thm A: PA = PB on the perpendicular bisector", eq(d(X, A) ** 2, d(X, B) ** 2))
# Theorem B: PA = PB forces the point onto the perpendicular bisector
x, y = sp.symbols("x y", real=True)
ok("thm B: PA = PB gives x = 0", sp.solve(sp.Eq((x + 3) ** 2 + y**2, (x - 3) ** 2 + y**2), x) == [0])
# Theorem C: a point on the bisector of an angle is equidistant from the arms.
# Arms: the x axis and the line 4y = 3x (through the origin); bisector direction (3, 1).
arm1, arm2 = sp.Line(P(0, 0), P(1, 0)), sp.Line(P(0, 0), P(4, 3))
Pt = P(3 * t, t)
d1, d2 = arm1.distance(Pt), arm2.distance(Pt)
ok("thm C: equal distances from the arms", sp.simplify(d1.subs(t, 2) - d2.subs(t, 2)) == 0 and d1.subs(t, 2) == 2)
D_, E_ = arm1.projection(P(6, 2)), arm2.projection(P(6, 2))
ok("thm C: AD = AE as well", d(P(0, 0), D_) == d(P(0, 0), E_))
# Theorem E: the three perpendicular bisectors meet (symbolic triangle)
A, B, C = P(p, q), P(0, 0), P(r, 0)
O = sp.Triangle(P(2, 5), P(0, 0), P(7, 0)).circumcenter
A1, B1, C1 = P(2, 5), P(0, 0), P(7, 0)
ok("thm E: OA = OB = OC", d(O, A1) == d(O, B1) == d(O, C1))
ok("thm E: O on all three perpendicular bisectors",
   all((O - mid(U, V)).dot(U - V) == 0 for U, V in [(A1, B1), (B1, C1), (C1, A1)]))
# Theorem F: the incentre is equidistant from the three sides
T1 = sp.Triangle(*tri(8, 11, 7))
I = T1.incenter
dist = [sp.simplify(sd.distance(I)) for sd in [sp.Line(*s_.points) for s_ in T1.sides]]
ok("thm F: equal distances from the three sides", eq(dist[0], dist[1]) and eq(dist[1], dist[2]))
ok("thm F: S = r * perimeter / 2", eq(abs(T1.area), dist[0] * (8 + 11 + 7) / 2))
# angle at the incentre: 180 - B/2 - C/2
A, B, C = from_angles(70, 60, 50)
I = sp.Triangle(A, B, C).incenter
ok("angle BIC = 180 - B/2 - C/2", near(deg(B, I, C), 180 - 30 - 25))

# ---------- Solved examples ----------
# ex1: AB = 7, AC = 11, BC = 8
A, B, C = tri(8, 11, 7)
ok("ex1: triangle has AB = 7, AC = 11, BC = 8", (d(A, B), d(A, C), d(B, C)) == (7, 11, 8))
D = sp.Line(P(4, 0), P(4, 1)).intersection(sp.Line(A, C))[0]
ok("ex1: D lies on segment AC", sp.Segment(A, C).contains(D))
ok("ex1: DB = DC", eq(d(D, B), d(D, C)))
ok("ex1: perimeter of ABD = 18", eq(d(A, B) + d(A, D) + d(D, B), 18))


# ex2: circle of radius 5 about A meets the perpendicular bisector of AB
def n_points(AB):
    sols = sp.solve([x**2 + y**2 - 25, x - R(AB, 2)], [x, y])
    return sols


ok("ex2a: two points, at distance 4 from line AB", sorted(s_[1] for s_ in n_points(6)) == [-4, 4])
ok("ex2b: one point, the midpoint", n_points(10) == [(5, 0)])
ok("ex2c: no points", [s_ for s_ in n_points(12) if s_[1].is_real] == [])

# ex3: right triangle, legs 6 and 8
C, A, B = P(0, 0), P(6, 0), P(0, 8)
O = sp.Triangle(A, B, C).circumcenter
ok("ex3a: AB = 10, O is the midpoint of AB, R = 5", d(A, B) == 10 and O == mid(A, B) and d(O, C) == 5)
ok("ex3b: distance from O to AC is 4, to BC is 3", sp.Line(A, C).distance(O) == 4 and sp.Line(B, C).distance(O) == 3)
ok("ex3b: OM^2 + MA^2 = 25", 4**2 + 3**2 == 25)

# ex4: circumcentre on BC => right angle at A (instance: A on the circle with diameter BC)
B, C = P(-5, 0), P(5, 0)
A = P(3, 4)
O = sp.Triangle(A, B, C).circumcenter
ok("ex4: circumcentre is the midpoint of BC and angle A is right", O == mid(B, C) and (B - A).dot(C - A) == 0)
# and the converse direction used in the proof: AO = BC/2
ok("ex4: AO = BC/2", d(A, O) == d(B, C) / 2)

# ex5: angles 70, 60, 50
ok("ex5: angle BIC = 125", 180 - 60 // 2 - 50 // 2 == 125)
A, B, C = from_angles(70, 60, 50)
ok("ex5: numeric check", near(deg(B, sp.Triangle(A, B, C).incenter, C), 125))

# ex6: legs 6, 8
ok("ex6: r = 2", inradius(6, 8, 10) == 2 and R(2 * 24, 24) == 2)
ok("ex6: sympy incircle agrees", sp.Triangle(P(0, 0), P(6, 0), P(0, 8)).inradius == 2)

# ---------- Practice, level A ----------
ok("A1: distance sqrt(24) = 2 sqrt(6)", sqrt(7**2 - 5**2) == 2 * sqrt(6) and near(2 * sqrt(6), 4.9, 0.01))
ok("A2: angle AIB = 110", 180 - 80 // 2 - 60 // 2 == 110)
A, B, C = from_angles(80, 60, 40)
ok("A2: numeric check", near(deg(A, sp.Triangle(A, B, C).incenter, B), 110))
ok("A3: hypotenuse 13, R = 13/2, r = 2", sqrt(5**2 + 12**2) == 13 and inradius(5, 12, 13) == 2 and R(13, 2) == R("6.5"))
ok("A4: angle BOC = 130", 180 - 2 * 25 == 130)
ok("A5: PE = 4, AE = 3", sqrt(5**2 - 4**2) == 3)

# ---------- Practice, level B ----------
# B1: isosceles 13, 13, 10
A, B, C = P(0, 12), P(-5, 0), P(5, 0)
T = sp.Triangle(A, B, C)
Rr = sp.symbols("Rr", positive=True)
ok("B1: AD = 12", sqrt(13**2 - 5**2) == 12)
ok("B1: R = 169/24", sp.solve(sp.Eq(Rr**2, (12 - Rr) ** 2 + 25), Rr) == [R(169, 24)])
ok("B1: sympy circumradius agrees", T.circumradius == R(169, 24) and near(R(169, 24), 7.04, 0.005))
ok("B2: r = 10/3", inradius(13, 13, 10) == R(10, 3) and T.inradius == R(10, 3))
# B3: DE = DB + EC, on the triangle 7, 8, 11 of ex1
A, B, C = tri(8, 11, 7)
I = sp.Triangle(A, B, C).incenter
par_line = sp.Line(I, I + (C - B))
D = par_line.intersection(sp.Line(A, B))[0]
E = par_line.intersection(sp.Line(A, C))[0]
ok("B3: DI = DB and EI = EC", eq(d(D, I), d(D, B)) and eq(d(E, I), d(E, C)))
ok("B3: DE = DB + EC", eq(d(D, E), d(D, B) + d(E, C)))
# B4: angles 60, 50, 70
ok("B4: x = 40", sp.solve(sp.Eq(2 * 20 + 2 * 30 + 2 * x, 180), x) == [40])
A, B, C = from_angles(60, 50, 70)
O = sp.Triangle(A, B, C).circumcenter
ok("B4: numeric: OAB = 20, OBC = 30, OCA = 40",
   near(deg(O, A, B), 20) and near(deg(O, B, C), 30) and near(deg(O, C, A), 40))

# ---------- Practice, level C ----------
# C1 [Bagrut 2025 summer B, Q5 c-d]: right angle at B, AB = k, angle A = 60
k = sp.symbols("k", positive=True)
Bp, Ap, Cp = P(0, 0), P(k, 0), P(0, sqrt(3) * k)
ok("C1: AC = 2k, BC = sqrt(3) k", eq(d(Ap, Cp), 2 * k) and eq(d(Bp, Cp), sqrt(3) * k))
ok("C1: angle CAB = 60", sp.simplify(sp.acos((Bp - Ap).dot(Cp - Ap) / (d(Ap, Bp) * d(Ap, Cp)))) == sp.pi / 3)
area, per = k * sqrt(3) * k / 2, (3 + sqrt(3)) * k
r_in = sp.simplify(2 * area / per)
ok("C1c: r = (sqrt(3) - 1) k / 2", eq(r_in, (sqrt(3) - 1) * k / 2))
M, E = P(r_in, r_in), mid(Ap, Cp)
ok("C1d: distances of E from the legs are k/2 and sqrt(3)k/2", eq(E.x, k / 2) and eq(E.y, sqrt(3) * k / 2))
ok("C1d: MT = k/2, TE = (2 - sqrt(3))k/2", eq(E.y - M.y, k / 2) and eq(E.x - M.x, (2 - sqrt(3)) * k / 2))
ME2 = sp.simplify((E.x - M.x) ** 2 + (E.y - M.y) ** 2)
ok("C1d: ME^2 = (2 - sqrt(3)) k^2", eq(ME2, (2 - sqrt(3)) * k**2))
ksol = sp.solve(sp.Eq(ME2, 36), k)
ok("C1d: k = 6 sqrt(2 + sqrt(3)) = 3(sqrt(6) + sqrt(2))",
   len(ksol) == 1 and eq(ksol[0] ** 2, 36 * (2 + sqrt(3))) and eq((3 * (sqrt(6) + sqrt(2))) ** 2, 36 * (2 + sqrt(3)))
   and near(ksol[0], 11.59, 0.005))
# sympy's own incentre / circumcentre for k = ksol
Tk = sp.Triangle(Bp.subs(k, 1), Ap.subs(k, 1), Cp.subs(k, 1))
ok("C1: sympy incentre and circumcentre agree (k = 1)",
   eq(Tk.inradius, (sqrt(3) - 1) / 2) and Tk.circumcenter == E.subs(k, 1))
# C2: angle DOE = 180 - A, numeric instance with A = 65 (acute triangle 65, 60, 55)
A, B, C = from_angles(65, 60, 55)
O = sp.Triangle(A, B, C).circumcenter
D, E = mid(A, B), mid(A, C)
ok("C2: OD perpendicular to AB, OE to AC", near((O - D).dot(A - B), 0) and near((O - E).dot(A - C), 0))
ok("C2: angle DOE = 115", near(deg(D, O, E), 115) and 180 - 65 == 115)
# C3: equilateral, side 6
A, B, C = P(0, 3 * sqrt(3)), P(-3, 0), P(3, 0)
T = sp.Triangle(A, B, C)
ok("C3a: circumcentre = incentre", T.circumcenter == T.incenter)
ok("C3b: AD = 3 sqrt(3)", sqrt(6**2 - 3**2) == 3 * sqrt(3))
ok("C3b: R = 2 sqrt(3)", sp.solve(sp.Eq(Rr**2, (3 * sqrt(3) - Rr) ** 2 + 9), Rr) == [2 * sqrt(3)] and T.circumradius == 2 * sqrt(3))
ok("C3b: r = sqrt(3), also by area", T.inradius == sqrt(3) and eq(2 * 9 * sqrt(3) / 18, sqrt(3)) and eq(abs(T.area), 9 * sqrt(3)))

# ---------- Self-check ----------
ok("Q3: R = 10", R(20, 2) == 10)
ok("Q4: r = 2", R(2 * 30, 30) == 2)
ok("Q5: angle BIC = 120", 180 - 80 // 2 - 40 // 2 == 120)

print(f"\n{count} checks passed")
