"""Checks for lesson 16 (571-16-medians-altitudes.md). Run: python3 -I 571-16-medians-altitudes.py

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


p, q, r, t = sp.symbols("p q r t", real=True)

# ---------- Explanation ----------
# Theorems A, B: medians of a general triangle A(p,q), B(0,0), C(r,0)
A, B, C = P(p, q), P(0, 0), P(r, 0)
D, E, F = mid(B, C), mid(A, C), mid(A, B)
G = P((p + r) / 3, q / 3)
for name, V, M in (("AD", A, D), ("BE", B, E), ("CF", C, F)):
    ok(f"thm A: G lies on median {name}", par(V, G, V, M))
    ok(f"thm B: G divides {name} 2:1 from the vertex", eq(G.x - V.x, 2 * (M.x - G.x)) and eq(G.y - V.y, 2 * (M.y - G.y)))
K, L = mid(B, G), mid(C, G)
ok("proof: FE parallel to KL and equal", eq(E.x - F.x, L.x - K.x) and eq(E.y - F.y, L.y - K.y))
ok("proof: diagonals FL, EK of FELK meet at G", eq(mid(F, L).x, G.x) and eq(mid(F, L).y, G.y) and eq(mid(E, K).x, G.x) and eq(mid(E, K).y, G.y))
# Theorem C: altitudes of a general triangle are concurrent
H = P(p, p * (r - p) / q)
ok("thm C: AH perpendicular to BC", perp(A, H, B, C))
ok("thm C: BH perpendicular to AC", perp(B, H, A, C))
ok("thm C: CH perpendicular to AB", perp(C, H, A, B))
# Enrichment idea: the big triangle through the vertices, parallel to the sides
A1, B1, C1 = B + C - A, A + C - B, A + B - C
ok("enrichment: A is the midpoint of B1C1", eq(mid(B1, C1).x, A.x) and eq(mid(B1, C1).y, A.y))
ok("enrichment: B1C1 parallel to BC", par(B1, C1, B, C))
ok("enrichment: H equidistant from A1, B1, C1", eq(d(H, A1) ** 2, d(H, B1) ** 2) and eq(d(H, A1) ** 2, d(H, C1) ** 2))
# right triangle: altitudes meet at the right-angle vertex
A, B, C = P(0, 6), P(8, 0), P(0, 0)
ok("right triangle: orthocentre is the right-angle vertex", meet(A, foot(A, B, C), B, foot(B, A, C)) == C)
# obtuse triangle: orthocentre outside
A, B, C = P(-2, 3), P(0, 0), P(5, 0)
H = meet(A, foot(A, B, C), C, foot(C, A, B))
ok("obtuse triangle: orthocentre outside the triangle", not sp.Polygon(A, B, C).encloses_point(H) and H.y < 0)
# isosceles triangle: the four points are on the axis
A, B, C = P(0, 12), P(-5, 0), P(5, 0)
tr = sp.Triangle(A, B, C)
ok("isosceles: four special points on one line", all(X.x == 0 for X in (tr.circumcenter, tr.incenter, tr.centroid, tr.orthocenter)))
# Converse of Pythagoras, symbolic: a^2 + b^2 = c^2 forces a right angle (law of cosines as a check)
a, b = sp.symbols("a b", positive=True)
c = sqrt(a**2 + b**2)
ok("converse Pythagoras: angle opposite c is 90", sp.simplify((a**2 + b**2 - c**2) / (2 * a * b)) == 0)

# ---------- Solved examples ----------
ok("ex1a: AG = 8, GD = 4", R(2, 3) * 12 == 8 and R(1, 3) * 12 == 4)
ok("ex1b: BE = 15", R(3, 2) * 10 == 15)
# ex2: equal distances from the arms -> on the bisector (concrete instance)
A = P(0, 0)
Pt = P(5, 2)  # arms: the x axis and the reflection of the x axis in line AP
Dp = P(5, 0)
Ep = Dp.reflect(sp.Line(A, Pt))
ok("ex2: PD = PE and both perpendicular", eq(d(Pt, Dp), d(Pt, Ep)) and perp(Pt, Ep, A, Ep) and perp(Pt, Dp, A, Dp))
ok("ex2: AP bisects the angle", near(deg(Dp, A, Pt), deg(Ep, A, Pt)))
ok("ex2: hypotenuse AP larger than leg PD", d(A, Pt) > d(Pt, Dp))
ok("ex3a: 9, 12, 15 is right", 9**2 + 12**2 == 225 == 15**2)
ok("ex3b: 5, 6, 8 is not right", 5**2 + 6**2 == 61 and 8**2 == 64)
# ex4
A, B, C, D, M = P(0, 12), P(-5, 0), P(5, 0), P(-2, 0), P(0, 0)
ok("ex4: instance AB = AC = 13, BC = 10, BD = 3, DC = 7", d(A, B) == 13 and d(A, C) == 13 and d(B, C) == 10 and d(B, D) == 3 and d(D, C) == 7)
ok("ex4: AM = 12, DM = 2", d(A, M) == 12 and d(D, M) == 2)
ok("ex4: AD = 2*sqrt(37) = sqrt(148)", eq(d(A, D), 2 * sqrt(37)) and eq(d(A, D) ** 2, 148))
ok("ex4: AD approx 12.17 < 13", round(float(d(A, D)), 2) == 12.17 and d(A, D) < 13)
ok("ex4: base angles equal", near(deg(A, B, D), deg(A, C, D)))
ok("ex4: angles ADB and ADC supplementary, not equal", near(deg(A, D, B) + deg(A, D, C), 180) and not near(deg(A, D, B), deg(A, D, C)))
# ex5
C, A, B = P(0, 0), P(6, 0), P(0, 8)
G = sp.Triangle(A, B, C).centroid
ok("ex5: AB = 10, CM = 5", d(A, B) == 10 and d(C, mid(A, B)) == 5)
ok("ex5: CG = 10/3", eq(d(C, G), R(10, 3)))
# ex6
A, B, C = from_angles(50, 60, 70)
E, F = foot(B, A, C), foot(C, A, B)
H = meet(B, E, C, F)
ok("ex6: angle BHC = 130", near(deg(B, H, C), 130, 1e-7))
ok("ex6: angle FHE = 130", near(deg(F, H, E), 130, 1e-7))
ok("ex6: H inside the triangle", min(deg(B, A, H) + deg(H, A, C) - deg(B, A, C), deg(A, B, H) + deg(H, B, C) - deg(A, B, C)) > -1e-9 and H.y > 0)

# ---------- Practice, level A ----------
ok("A1: BG = 12, GE = 6", R(2, 3) * 18 == 12 and R(1, 3) * 18 == 6)
ok("A2: AD = 15, AG = 10", 3 * 5 == 15 and 2 * 5 == 10 and R(1, 3) * 15 == 5)
ok("A3a: 8, 15, 17 is right", 8**2 + 15**2 == 289 == 17**2)
ok("A3b: 7, 9, 12 is not right", 7**2 + 9**2 == 130 and 12**2 == 144)
A, B, C = from_angles(60, 50, 70)
D, E = foot(A, B, C), foot(B, A, C)
H = meet(A, D, B, E)
ok("A5: angle AHB = 110", near(deg(A, H, B), 110, 1e-7))

# ---------- Practice, level B ----------
# B1: isosceles instance has equal altitudes; a scalene one does not
A, B, C = P(0, 12), P(-5, 0), P(5, 0)
ok("B1: AB = AC gives BE = CF", eq(d(B, foot(B, A, C)), d(C, foot(C, A, B))))
A2_, B2_, C2_ = tri(14, 15, 13)
ok("B1: scalene 13-14-15 has BE != CF", not eq(d(B2_, foot(B2_, A2_, C2_)), d(C2_, foot(C2_, A2_, B2_))))
# equal altitudes force AB = AC: BE = 2S/AC, CF = 2S/AB
S, bb, cc = sp.symbols("S bb cc", positive=True)
ok("B1: 2S/b = 2S/c forces b = c", sp.solve(sp.Eq(2 * S / bb, 2 * S / cc), bb) == [cc])
# B2
C, A, B = P(0, 0), P(9, 0), P(0, 12)
G = sp.Triangle(A, B, C).centroid
D = mid(B, C)
ok("B2: AB = 15, median to hypotenuse 7.5", d(A, B) == 15 and d(C, mid(A, B)) == R("7.5"))
ok("B2: CG = 5", eq(d(C, G), 5))
ok("B2: AD = 3*sqrt(13) = sqrt(117)", eq(d(A, D), 3 * sqrt(13)) and eq(d(A, D) ** 2, 117))
ok("B2: AG = 2*sqrt(13), approx 7.21", eq(d(A, G), 2 * sqrt(13)) and round(float(d(A, G)), 2) == 7.21)
# B3: symbolic, G = A + t(D - A)
A, B, C = P(p, q), P(0, 0), P(r, 0)
D = mid(B, C)
Gt = P(A.x + t * (D.x - A.x), A.y + t * (D.y - A.y))
ok("B3: area ABG = area ACG for every G on AD", eq(area(A, B, Gt), area(A, C, Gt)))
# B4
A, B, C = tri(14, 15, 13)
D = P(5, 0)
ok("B4: instance AB = 13, AC = 15, BC = 14, BD = 5, AD = 12", d(A, B) == 13 and d(A, C) == 15 and d(B, C) == 14 and d(B, D) == 5 and d(A, D) == 12)
ok("B4a: 5^2 + 12^2 = 13^2 and AD perpendicular to BC", 25 + 144 == 169 and perp(A, D, B, C))
ok("B4a: DC = 9 and 9^2 + 12^2 = 15^2", d(D, C) == 9 and 81 + 144 == 225)
ok("B4b: area = 84", area(A, B, C) == 84 and R(14 * 12, 2) == 84)

# ---------- Practice, level C ----------
# C1: equal medians force AB = AC. B(-1,0), C(1,0), A(p,q): BE^2 - CF^2 = 0 gives p = 0
A, B, C = P(p, q), P(-1, 0), P(1, 0)
E, F = mid(A, C), mid(A, B)
ok("C1: BE = CF forces p = 0 (AB = AC)", sp.solve(sp.Eq(d(B, E) ** 2, d(C, F) ** 2), p) == [0])
A0 = P(0, 3)
G0 = sp.Triangle(A0, B, C).centroid
ok("C1: instance BG = CG and GF = GE", eq(d(B, G0), d(C, G0)) and eq(d(G0, mid(A0, B)), d(G0, mid(A0, C))))
# C2
A, B, C = from_angles(50, 60, 70)
D, E, F = foot(A, B, C), foot(B, A, C), foot(C, A, B)
H = meet(B, E, C, F)
ok("C2a: angle BHC = 180 - angle BAC", near(deg(B, H, C), 180 - deg(B, A, C), 1e-7))
ok("C2b: HA perpendicular to BC", abs(float((A - H).dot(C - B))) < 1e-9)
ok("C2b: BA perpendicular to HC", abs(float((A - B).dot(C - H))) < 1e-9)
ok("C2b: CA perpendicular to HB", abs(float((A - C).dot(B - H))) < 1e-9)
ok("C2: angle BHC obtuse", deg(B, H, C) > 90)
# C3: G origin, BE on the x axis, CF on the y axis
G = P(0, 0)
B, E = P(-6, 0), P(3, 0)
C, F = P(0, -8), P(0, 4)
A = P(2 * E.x - C.x, 2 * E.y - C.y)
ok("C3: A consistent (F is the midpoint of AB)", mid(A, B) == F and mid(A, C) == E)
ok("C3: BE = 9, CF = 12, medians perpendicular", d(B, E) == 9 and d(C, F) == 12 and perp(B, E, C, F))
ok("C3: G is the centroid", sp.Triangle(A, B, C).centroid == G)
ok("C3a: BC = 10", d(B, C) == 10)
ok("C3b: BF = 2*sqrt(13), AB = 4*sqrt(13) approx 14.42", eq(d(B, F), 2 * sqrt(13)) and eq(d(A, B), 4 * sqrt(13)) and round(float(d(A, B)), 2) == 14.42)
ok("C3b: CE = sqrt(73), AC = 2*sqrt(73) approx 17.09", eq(d(C, E), sqrt(73)) and eq(d(A, C), 2 * sqrt(73)) and round(float(d(A, C)), 2) == 17.09)
ok("C3c: EF = 5 both ways", d(E, F) == 5 and d(B, C) / 2 == 5)

# ---------- Self-check ----------
ok("Q1: AG = 14", R(2, 3) * 21 == 14)
ok("Q3: 10, 24, 26 is right", 10**2 + 24**2 == 676 == 26**2)

print(f"\n{count} checks passed")
