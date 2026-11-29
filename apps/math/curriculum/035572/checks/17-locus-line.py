"""Checks for lesson 17 (17-locus-line.md). Run: python3 -I 17-locus-line.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
A line is stored as a coefficient triple (A, B, C) meaning A x + B y + C = 0, and two
lines are compared up to a non-zero factor.
"""
import sympy as sp

x, y, t, k, a, s = sp.symbols("x y t k a s", real=True)
R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def d2(P, Q):
    """Squared distance between points P and Q."""
    return (P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2


def coeffs(expr):
    """Coefficients (A, B, C) of A x + B y + C for an expression linear in x and y."""
    e = sp.expand(expr)
    assert sp.Poly(e, x, y).total_degree() <= 1, "not linear"
    return (e.coeff(x, 1), e.coeff(y, 1), e.subs({x: 0, y: 0}))


def same_line(c1, c2):
    """True if (A, B, C) triples describe the same line (proportional)."""
    m = sp.Matrix([list(c1), list(c2)])
    return m.rank() == 1 and any(v != 0 for v in c1)


def line_eq(c):
    return c[0] * x + c[1] * y + c[2]


def dist_pt_line(P, c):
    return sp.Abs(c[0] * P[0] + c[1] * P[1] + c[2]) / sp.sqrt(c[0] ** 2 + c[1] ** 2)


# ---------- Explanation ----------
# section 1: |PO| = |PA| with O(0,0), A(4,0)  ->  x = 2
O, A = (0, 0), (4, 0)
ok("expl |PO|=|PA|, A(4,0): x = 2", same_line(coeffs(d2((x, y), O) - d2((x, y), A)), (1, 0, -2)))

# section 3: perpendicular bisector, general A(x1,y1), B(x2,y2)
x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2", real=True)
gen = sp.expand(d2((x, y), (x1, y1)) - d2((x, y), (x2, y2)))
target = 2 * (x2 - x1) * x + 2 * (y2 - y1) * y - ((x2**2 + y2**2) - (x1**2 + y1**2))
ok("expl PA^2-PB^2 = 2(x2-x1)x + 2(y2-y1)y - (|B|^2-|A|^2)", sp.expand(gen - target) == 0)
# direction vector of the locus line (y2-y1, -(x2-x1)) is perpendicular to AB
ok("expl locus line direction is perpendicular to AB", sp.expand((y2 - y1) * (x2 - x1) + (-(x2 - x1)) * (y2 - y1)) == 0)

# section 3: difference of squares of distances = k gives a line
kk = sp.symbols("kk", real=True)
ok("expl PA^2-PB^2=k is linear in x, y", sp.Poly(sp.expand(gen - kk), x, y).total_degree() == 1)

# section 4: distance from a point to a line (formula of lesson 16): 3x+4y-5=0, point (1,2)
ok("expl dist (1,2) to 3x+4y-5 = 6/5", dist_pt_line((1, 2), (3, 4, -5)) == R(6, 5))

# section 4: area of a triangle with base AB and apex P:  S = (1/2)|AB| d
ok("expl height = 2S/|AB|", R(2) * 4 / 5 == R(8, 5))

# section 5: moving point, P = B + (C - B)/2 maps a line to a parallel line (slope kept)
m_, c_ = sp.symbols("m_ c_", real=True)
Bx, By = sp.symbols("Bx By", real=True)
Cx = t
Cy = m_ * t + c_
Px, Py = (Bx + Cx) / 2, (By + Cy) / 2
tt = sp.solve(sp.Eq(Px, x), t)[0]
ok("expl midpoint of fixed B and C on y=mx+c: slope m kept",
   sp.simplify(sp.diff(Py.subs(t, tt), x) - m_) == 0)

# ---------- Solved examples ----------
# Ex 1: A(1,2), B(5,0), |PA|=|PB|  ->  2x - y - 5 = 0
A, B = (1, 2), (5, 0)
c = coeffs(d2((x, y), A) - d2((x, y), B))
ok("ex1 locus 2x - y - 5 = 0", same_line(c, (2, -1, -5)))
ok("ex1 midpoint (3,1) is on the locus", line_eq((2, -1, -5)).subs({x: 3, y: 1}) == 0)
ok("ex1 slope AB = -1/2 and slope of locus = 2: product -1", R(0 - 2, 5 - 1) * 2 == -1)
# reverse direction: a point on the locus has equal distances
for px in (-2, 0, 1, 4, 10):
    py = 2 * px - 5
    ok(f"ex1 reverse x={px}: PA = PB", d2((px, py), A) == d2((px, py), B))

# Ex 2 [syllabus ex 2, p.27]: A(-a,0), B(a,0)  ->  x = 0
ok("ex2 |PA|=|PB| with A(-a,0),B(a,0) gives x = 0",
   sp.expand(d2((x, y), (-a, 0)) - d2((x, y), (a, 0))) == 4 * a * x)
# general formula on the numbers of ex1
ok("ex2 general formula on ex1: 8x - 4y = 20", same_line((8, -4, -20), (2, -1, -5)))

# Ex 3 [syllabus ex 28, p.31]: A(2,0), B(1,3), area 4
A, B = (2, 0), (1, 3)
lineAB = coeffs((x - 2) * (3 - 0) - (y - 0) * (1 - 2))  # (x-xA)(yB-yA)-(y-yA)(xB-xA)
ok("ex3 line AB: 3x + y - 6 = 0", same_line(lineAB, (3, 1, -6)))
ok("ex3 |AB| = sqrt(10)", sp.sqrt(d2(A, B)) == sp.sqrt(10))
h = sp.nsimplify(2 * 4 / sp.sqrt(10))
ok("ex3 height 8/sqrt(10)", sp.simplify(h - 8 / sp.sqrt(10)) == 0)
for cc in ((3, 1, -14), (3, 1, 2)):
    # every point of each line is at distance 8/sqrt(10) from AB, giving area 4
    P = (0, -cc[2])  # (0, -C) is on 3x + y + C = 0
    ok(f"ex3 line {cc}: point {P} gives area 4", sp.simplify(R(1, 2) * sp.sqrt(10) * dist_pt_line(P, (3, 1, -6)) - 4) == 0)
    P2 = (1, -cc[2] - 3)
    ok(f"ex3 line {cc}: point {P2} gives area 4", sp.simplify(R(1, 2) * sp.sqrt(10) * dist_pt_line(P2, (3, 1, -6)) - 4) == 0)
ok("ex3 the two lines are 3x+y-14=0 and 3x+y+2=0 (3x+y-6 = 8 and 3x+y-6 = -8)",
   same_line(coeffs(3 * x + y - 6 - 8), (3, 1, -14)) and same_line(coeffs(3 * x + y - 6 + 8), (3, 1, 2)))
# no other lines: |3x+y-6| = 8  <=>  3x+y = 14 or 3x+y = -2
ok("ex3 |u|=8 splits into u=8 or u=-8 (u = 3x+y-6)", sp.solve(sp.Eq(sp.Abs(s), 8), s) == [-8, 8])
ok("ex3 distance between 3x+y-14=0 and 3x+y+2=0 is 16/sqrt(10)",
   sp.simplify(dist_pt_line((0, 14), (3, 1, 2)) - 16 / sp.sqrt(10)) == 0)

# Ex 4: F(6,0), Q on 2x - y + 4 = 0, FP:PQ = 1:2
F = (6, 0)
Q = (t, 2 * t + 4)
P = (F[0] + (Q[0] - F[0]) / 3, F[1] + (Q[1] - F[1]) / 3)
ok("ex4 P = ((12+t)/3, (2t+4)/3)", sp.simplify(P[0] - (12 + t) / 3) == 0 and sp.simplify(P[1] - (2 * t + 4) / 3) == 0)
tsol = sp.solve(sp.Eq(P[0], x), t)[0]
ok("ex4 t = 3x - 12", sp.simplify(tsol - (3 * x - 12)) == 0)
ok("ex4 locus 6x - 3y - 20 = 0", same_line(coeffs(P[1].subs(t, tsol) - y), (6, -3, -20)))
ok("ex4 example point Q(0,4) gives P(4,4/3) on the locus", 6 * 4 - 3 * R(4, 3) - 20 == 0)
# reverse: for P on the locus, Q = 3P - 2F is on the given line
Py_ = (6 * x - 20) / 3
Qrev = (3 * x - 2 * F[0], 3 * Py_ - 2 * F[1])
ok("ex4 reverse: Q = 3P - 2F lies on 2x - y + 4 = 0", sp.simplify(2 * Qrev[0] - Qrev[1] + 4) == 0)
ok("ex4 reverse: FP:PQ = 1:2", sp.simplify(d2(F, (x, Py_)) * 4 - d2((x, Py_), Qrev)) == 0 or
   sp.simplify(sp.expand(d2(F, (x, Py_)) * 4 - d2((x, Py_), Qrev)) ) == 0)

# Ex 5 [Bagrut summer 2024 moed A, q1 a-b]
K, L = (3, 4), (-5, 2)
rI, rII = 3, 1
f = sp.expand((d2((x, y), K) - rI**2) - (d2((x, y), L) - rII**2))
ok("ex5a MK^2-9 = ML^2-1 gives 4x + y + 3 = 0", same_line(coeffs(f), (4, 1, 3)))
ok("ex5a f = -16x - 4y - 12", sp.expand(f - (-16 * x - 4 * y - 12)) == 0)
# every point of the line is outside both circles (so both tangents exist)
xx = sp.symbols("xx", real=True)
Mline = (xx, -4 * xx - 3)
gI = sp.expand(d2(Mline, K) - rI**2)
gII = sp.expand(d2(Mline, L) - rII**2)
ok("ex5a MK^2 - 9 = 17x^2 + 50x + 49 on the line", sp.expand(gI - (17 * xx**2 + 50 * xx + 49)) == 0)
ok("ex5a MK^2 - 9 > 0 on the whole line (discriminant < 0)", sp.discriminant(gI, xx) < 0 and gI.subs(xx, 0) > 0)
ok("ex5a same expression for circle II", sp.expand(gI - gII) == 0)
ok("ex5a distance of K from the line is 19/sqrt(17) > 3", dist_pt_line(K, (4, 1, 3)) == 19 / sp.sqrt(17) and 19 / sp.sqrt(17) > 3)
ok("ex5a distance of L from the line is 15/sqrt(17) > 1", dist_pt_line(L, (4, 1, 3)) == 15 / sp.sqrt(17) and 15 / sp.sqrt(17) > 1)
# an explicit point: x = 0, M(0,-3); tangent points exist, both tangent lengths are sqrt(49) = 7
M0 = (0, -3)
ok("ex5a M(0,-3): MA^2 = MB^2 = 49", d2(M0, K) - 9 == 49 and d2(M0, L) - 1 == 49)
ok("ex5b1 slope KL = 1/4", R(2 - 4, -5 - 3) == R(1, 4))
ok("ex5b1 slope of locus -4, product -1", R(1, 4) * (-4) == -1)
ok("ex5b1 KL direction (-8,-2) dot line direction (1,-4) = 0", (-8) * 1 + (-2) * (-4) == 0)
midKL = (R(3 - 5, 2), R(4 + 2, 2))
ok("ex5b2 midpoint of KL is (-1,3)", midKL == (-1, 3))
bis = coeffs(d2((x, y), K) - d2((x, y), L))
ok("ex5b2 perpendicular bisector of KL: 4x + y + 1 = 0", same_line(bis, (4, 1, 1)))
ok("ex5b2 it is parallel to 4x+y+3=0 and different", bis[0] * 1 - bis[1] * 4 == 0 and not same_line(bis, (4, 1, 3)))
ok("ex5b2 MK^2 - ML^2 = 8 on the locus (cannot be 0)", sp.simplify(sp.expand(d2(Mline, K) - d2(Mline, L)) - 8) == 0)
ok("ex5b2 MK^2 - 9 = 17x^2 + 50x + 49 on the locus, discriminant -832 < 0",
   sp.expand(d2(Mline, K) - 9 - (17 * xx ** 2 + 50 * xx + 49)) == 0 and sp.discriminant(17 * x ** 2 + 50 * x + 49, x) == -832)
ok("ex5 centre/radius from the distance formula: circle I is d((x,y),K)^2 = 9, circle II is d((x,y),L)^2 = 1",
   sp.expand(d2((x, y), (3, 4)) - ((x - 3) ** 2 + (y - 4) ** 2)) == 0
   and sp.expand(d2((x, y), (-5, 2)) - ((x + 5) ** 2 + (y - 2) ** 2)) == 0 and K == (3, 4) and L == (-5, 2))

# Ex 6: bisectors of 3x+4y-5=0 and 4x-3y+10=0
l1, l2 = (3, 4, -5), (4, -3, 10)
plus = coeffs(line_eq(l1) - line_eq(l2))   # 3x+4y-5 = 4x-3y+10
minus = coeffs(line_eq(l1) + line_eq(l2))  # 3x+4y-5 = -(4x-3y+10)
ok("ex6 first bisector: x - 7y + 15 = 0", same_line(plus, (1, -7, 15)))
ok("ex6 second bisector: 7x + y + 5 = 0", same_line(minus, (7, 1, 5)))
inter = sp.solve([line_eq(l1), line_eq(l2)], [x, y])
ok("ex6 lines meet at (-1,2)", inter == {x: -1, y: 2})
ok("ex6 both bisectors pass through (-1,2)", line_eq((1, -7, 15)).subs({x: -1, y: 2}) == 0 and line_eq((7, 1, 5)).subs({x: -1, y: 2}) == 0)
ok("ex6 bisectors perpendicular: slopes 1/7 and -7", R(1, 7) * (-7) == -1)
ok("ex6 the original lines are perpendicular: 3*4 + 4*(-3) = 0", 3 * 4 + 4 * (-3) == 0)
# a point on a bisector has equal distances
Pb = (0, R(15, 7))
ok("ex6 point (0,15/7) on x-7y+15=0 is equidistant from both lines",
   sp.simplify(dist_pt_line(Pb, l1) - dist_pt_line(Pb, l2)) == 0)
Pb2 = (0, -5)
ok("ex6 point (0,-5) on 7x+y+5=0 is equidistant from both lines",
   sp.simplify(dist_pt_line(Pb2, l1) - dist_pt_line(Pb2, l2)) == 0)

# ---------- Practice, level A ----------
# A1: A(-1,3), B(5,1)
A, B = (-1, 3), (5, 1)
ok("A1 locus 3x - y - 4 = 0", same_line(coeffs(d2((x, y), A) - d2((x, y), B)), (3, -1, -4)))
ok("A1 midpoint (2,2) on it", 3 * 2 - 2 - 4 == 0)
ok("A1 slope AB = -1/3, slope of locus 3, product -1", R(1 - 3, 5 + 1) * 3 == -1)
# A2: distance sqrt(5) from 2x - y - 1 = 0
ok("A2 |2x-y-1| = 5 gives 2x-y-6=0 or 2x-y+4=0", sp.solve(sp.Eq(sp.Abs(s), 5), s) == [-5, 5])
ok("A2 distance of (0,-6)... point (3,0) on 2x-y-6=0 is sqrt(5) from the line",
   sp.simplify(dist_pt_line((3, 0), (2, -1, -1)) - sp.sqrt(5)) == 0)
ok("A2 point (0,4) on 2x-y+4=0 is sqrt(5) from the line",
   sp.simplify(dist_pt_line((0, 4), (2, -1, -1)) - sp.sqrt(5)) == 0)
# A3: points on A1's locus?
for P, on in (((0, -4), True), ((3, -1), False)):
    ok(f"A3 point {P} on locus: {on}", (d2(P, A) == d2(P, B)) == on)
ok("A3 (0,-4): PA^2 = PB^2 = 50", d2((0, -4), A) == 50 and d2((0, -4), B) == 50)
ok("A3 (3,-1): PA^2 = 32, PB^2 = 8", d2((3, -1), A) == 32 and d2((3, -1), B) == 8)
# A4: F(4,2), C on y = x, P midpoint of FC
Pm = ((4 + t) / 2, (2 + t) / 2)
tsol = sp.solve(sp.Eq(Pm[0], x), t)[0]
ok("A4 t = 2x - 4", tsol == 2 * x - 4)
ok("A4 locus y = x - 1", sp.simplify(Pm[1].subs(t, tsol) - (x - 1)) == 0)
ok("A4 reverse: C = 2P - F on y=x for P on y = x-1", sp.simplify((2 * x - 4) - (2 * (x - 1) - 2)) == 0)
# A5: A(0,0), B(4,0), PA = PB gives x = 2, reverse
ok("A5 x = 2 gives PA^2 = PB^2", sp.expand(d2((2, y), (0, 0)) - d2((2, y), (4, 0))) == 0)
ok("A5 PA^2-PB^2 = 8x - 16", sp.expand(d2((x, y), (0, 0)) - d2((x, y), (4, 0))) == 8 * x - 16)

# ---------- Practice, level B ----------
# B1: A(1,1), B(5,3), PA^2 - PB^2 = 12
A, B = (1, 1), (5, 3)
f = sp.expand(d2((x, y), A) - d2((x, y), B) - 12)
ok("B1 PA^2-PB^2 = 8x + 4y - 32", sp.expand(d2((x, y), A) - d2((x, y), B) - (8 * x + 4 * y - 32)) == 0)
ok("B1 locus 2x + y - 11 = 0", same_line(coeffs(f), (2, 1, -11)))
ok("B1 slope AB = 1/2, slope locus -2, product -1", R(3 - 1, 5 - 1) * (-2) == -1)
ok("B1 point (5,1) on locus has PA^2-PB^2 = 12", 2 * 5 + 1 - 11 == 0 and d2((5, 1), A) - d2((5, 1), B) == 12)
# the foot of the perpendicular from the midpoint; the locus meets AB at:
sol = sp.solve([2 * x + y - 11, x - 2 * y + 1], [x, y])  # line AB: x - 2y + 1 = 0
ok("B1 line AB is x - 2y + 1 = 0", (1 - 2 * 1 + 1 == 0) and (5 - 2 * 3 + 1 == 0))
ok("B1 locus meets AB at (21/5, 13/5)", sol == {x: R(21, 5), y: R(13, 5)})
# B2: A(0,1), B(3,5), area 10
ok("B2 |AB| = 5", d2((0, 1), (3, 5)) == 25)
ok("B2 line AB: 4x - 3y + 3 = 0", 4 * 0 - 3 * 1 + 3 == 0 and 4 * 3 - 3 * 5 + 3 == 0)
ok("B2 height = 2*10/5 = 4", R(2 * 10, 5) == 4)
ok("B2 |4x-3y+3| = 20 gives 4x-3y-17=0 or 4x-3y+23=0", sp.solve(sp.Eq(sp.Abs(s), 20), s) == [-20, 20])
ok("B2 point (5,1) on 4x-3y-17=0 gives area 10",
   sp.simplify(R(1, 2) * 5 * dist_pt_line((5, 1), (4, -3, 3)) - 10) == 0 and 4 * 5 - 3 * 1 - 17 == 0)
ok("B2 point (-5,1) on 4x-3y+23=0 gives area 10",
   sp.simplify(R(1, 2) * 5 * dist_pt_line((-5, 1), (4, -3, 3)) - 10) == 0 and 4 * (-5) - 3 * 1 + 23 == 0)
# B3: A(0,0), B(6,0), C on y = 2x + 3, centroid
G = ((0 + 6 + t) / 3, (0 + 0 + 2 * t + 3) / 3)
tsol = sp.solve(sp.Eq(G[0], x), t)[0]
ok("B3 t = 3x - 6", tsol == 3 * x - 6)
ok("B3 centroid locus y = 2x - 3", sp.simplify(G[1].subs(t, tsol) - (2 * x - 3)) == 0)
ok("B3 reverse: C = 3G - A - B on y=2x+3", sp.simplify((2 * (3 * x - 6) + 3) - (3 * (2 * x - 3))) == 0)
# B4: equidistant from 2x - y + 1 = 0 and 2x - y - 9 = 0
l1, l2 = (2, -1, 1), (2, -1, -9)
ok("B4 plus sign has no solution (1 = -9)", coeffs(line_eq(l1) - line_eq(l2)) == (0, 0, 10))
ok("B4 minus sign gives 2x - y - 4 = 0", same_line(coeffs(line_eq(l1) + line_eq(l2)), (2, -1, -4)))
ok("B4 distance between the two lines is 10/sqrt(5)", sp.simplify(dist_pt_line((0, 1), l1) - 0) == 0 and
   sp.simplify(dist_pt_line((0, 1), l2) - 10 / sp.sqrt(5)) == 0)
ok("B4 midline is at distance 5/sqrt(5) = sqrt(5) from each",
   sp.simplify(dist_pt_line((0, -4), l1) - sp.sqrt(5)) == 0 and sp.simplify(dist_pt_line((0, -4), l2) - sp.sqrt(5)) == 0)
# B5: |y| = 2|x|
ok("B5 |y|=2|x| splits into y=2x or y=-2x", sp.solve(sp.Eq(y**2, 4 * x**2), y) == [-2 * x, 2 * x])
ok("B5 point (1,2): dist to x-axis 2 = 2*dist to y-axis 1", abs(2) == 2 * abs(1))
ok("B5 point (-3,6): dist to x-axis 6 = 2*3", abs(6) == 2 * abs(-3))

# ---------- Practice, level C ----------
# C1 [Bagrut winter 2026 q1 b]: ellipse x^2/16 + y^2/9.6 = 1, A(1,3), focus (sqrt(6.4),0)
a2, b2 = sp.symbols("a2 b2", positive=True)
sol = sp.solve([a2 - b2 - R(64, 10), 1 / a2 + 9 / b2 - 1], [a2, b2], dict=True)
ok("C1a ellipse: a^2 = 16, b^2 = 48/5", any(s_[a2] == 16 and s_[b2] == R(48, 5) for s_ in sol))
ok("C1a A(1,3) on x^2/16 + y^2/9.6 = 1", R(1, 16) + R(9) / R(96, 10) == 1)
ok("C1a c^2 = a^2 - b^2 = 6.4", 16 - R(48, 5) == R(32, 5))
ok("C1b B(4,0): 16/16 = 1", R(16, 16) == 1)
Aa, Bb, Oo = (1, 3), (4, 0), (0, 0)
ok("C1b line AO: y = 3x", Aa[1] == 3 * Aa[0])
Cc = (t, 3 * t)
Pc = ((Bb[0] + Cc[0]) / 2, (Bb[1] + Cc[1]) / 2)
tsol = sp.solve(sp.Eq(Pc[0], x), t)[0]
ok("C1b t = 2x - 4", tsol == 2 * x - 4)
ok("C1b locus y = 3x - 6", sp.simplify(Pc[1].subs(t, tsol) - (3 * x - 6)) == 0)
ok("C1b reverse: C = 2P - B on y = 3x for P on y = 3x - 6",
   sp.simplify(3 * (2 * x - 4) - (2 * (3 * x - 6) - 0)) == 0)
ok("C1b parallel to AO (slope 3) through midpoint of BO (2,0)", 0 == 3 * 2 - 6)
ok("C1b special points: C=O gives P(2,0); C=A gives P(5/2,3/2)",
   (R(4 + 0, 2), R(0 + 0, 2)) == (2, 0) and (R(4 + 1, 2), R(0 + 3, 2)) == (R(5, 2), R(3, 2)) and
   3 * R(5, 2) - 6 == R(3, 2))

# C2: P on y = 2x, Q on y = 2x + 6, M midpoint
p_, q_ = sp.symbols("p_ q_", real=True)
Mx, My = (p_ + q_) / 2, (2 * p_ + 2 * q_ + 6) / 2
ok("C2 midpoint has y = 2x + 3", sp.simplify(My - (2 * Mx + 3)) == 0)
ok("C2 reverse: M(m, 2m+3) is the midpoint of P(m-1, 2m-2), Q(m+1, 2m+8)",
   sp.simplify((x - 1 + x + 1) / 2 - x) == 0 and sp.simplify((2 * x - 2 + 2 * x + 8) / 2 - (2 * x + 3)) == 0)
Pq = (x - 1, 2 * (x - 1))
Qq = (x + 1, 2 * (x + 1) + 6)
ok("C2 reverse: P on y=2x", sp.simplify(Pq[1] - 2 * Pq[0]) == 0)
ok("C2 reverse: Q on y=2x+6", sp.simplify(Qq[1] - (2 * Qq[0] + 6)) == 0)
ok("C2 reverse: midpoint of PQ is (x, 2x+3)",
   sp.simplify((Pq[0] + Qq[0]) / 2 - x) == 0 and sp.simplify((Pq[1] + Qq[1]) / 2 - (2 * x + 3)) == 0)
ok("C2 midline is equidistant: distance between lines 6/sqrt(5)", sp.simplify(dist_pt_line((0, 6), (2, -1, 0)) - 6 / sp.sqrt(5)) == 0)

# C3: A(-a,0), B(a,0), PA^2 - PB^2 = k
ok("C3 PA^2 - PB^2 = 4ax", sp.expand(d2((x, y), (-a, 0)) - d2((x, y), (a, 0))) == 4 * a * x)
ok("C3 locus x = k/(4a)", sp.solve(sp.Eq(4 * a * x, k), x) == [k / (4 * a)])
Pk = (k / (4 * a), y)
ok("C3 reverse: the point (k/4a, y) satisfies PA^2-PB^2 = k",
   sp.simplify(sp.expand(d2(Pk, (-a, 0)) - d2(Pk, (a, 0))) - k) == 0)
ok("C3 k = 0: x = 0 (perpendicular bisector)", (k / (4 * a)).subs(k, 0) == 0)
ok("C3 numeric: a=2, k=16: x = 2 (the line through B)", (k / (4 * a)).subs({k: 16, a: 2}) == 2)
ok("C3 numeric: a=2, k=16: B(2,0) has PA^2-PB^2 = 16", d2((2, 0), (-2, 0)) - d2((2, 0), (2, 0)) == 16)

# ---------- Comprehension check ----------
ok("Q2 A(0,0), B(0,6): |PA|=|PB| gives y = 3", same_line(coeffs(d2((x, y), (0, 0)) - d2((x, y), (0, 6))), (0, 1, -3)))
ok("Q3 distance 2 from the x-axis: |y| = 2", sp.solve(sp.Eq(sp.Abs(y), 2), y) == [-2, 2])
ok("Q4 height = 2S/|AB|: S=12, |AB|=6 gives 4", R(2 * 12, 6) == 4)
Pq5 = ((6 + t) / 2, (3 * t + 1) / 2)
tq5 = sp.solve(sp.Eq(Pq5[0], x), t)[0]
ok("Q5 F(6,0), Q on y=3x+1, P midpoint: locus y = 3x - 17/2", sp.simplify(Pq5[1].subs(t, tq5) - (3 * x - R(17, 2))) == 0)
ok("Q5 same line as 6x - 2y - 17 = 0", same_line((6, -2, -17), (3, -1, R(-17, 2))))
ok("Q6 A(0,0), B(2,0): PA^2-PB^2 = 4x - 4", sp.expand(d2((x, y), (0, 0)) - d2((x, y), (2, 0))) == 4 * x - 4)
ok("Q6 PA^2-PB^2 = 8 gives x = 3", sp.solve(sp.Eq(4 * x - 4, 8), x) == [3])
ok("Q6 PA^2-PB^2 = 0 gives x = 1 (midpoint of AB)", sp.solve(sp.Eq(4 * x - 4, 0), x) == [1])
ok("Q1 isosceles apex: PA=PB with A(0,0),B(4,0), P=(2,y), y != 0 gives non-degenerate triangle", d2((2, 1), (0, 0)) == d2((2, 1), (4, 0)))

# ---------- Section 8: analytic proof with chosen axes (circumcentre) ----------
b_, c_ = sp.symbols("b_ c_", real=True)
A8, B8, C8 = (-a, 0), (a, 0), (b_, c_)
ok("s8 perpendicular bisector of BC: 2(b-a)x + 2cy = b^2 + c^2 - a^2",
   sp.expand(d2((x, y), B8) - d2((x, y), C8) - (2 * (b_ - a) * x + 2 * c_ * y - (b_ ** 2 + c_ ** 2 - a ** 2))) == 0)
T8 = (0, (b_ ** 2 + c_ ** 2 - a ** 2) / (2 * c_))
ok("s8 T(0,(b^2+c^2-a^2)/(2c)) is at equal distance from A, B and C",
   sp.simplify(d2(T8, A8) - d2(T8, B8)) == 0 and sp.simplify(d2(T8, B8) - d2(T8, C8)) == 0)
ok("s8 T is on the perpendicular bisector of AC",
   sp.simplify((d2((x, y), A8) - d2((x, y), C8)).subs({x: T8[0], y: T8[1]})) == 0)
num8 = {a: 2, b_: 1, c_: 3}
T8n = (0, T8[1].subs(num8))
ok("s8 numbers a=2, b=1, c=3: T(0,1), all three squared distances are 5",
   T8n == (0, 1) and d2(T8n, (-2, 0)) == 5 and d2(T8n, (2, 0)) == 5 and d2(T8n, (1, 3)) == 5)
ok("s8 C(0,c) makes the triangle isosceles", sp.expand(d2((0, c_), A8) - d2((0, c_), B8)) == 0)

# ---------- B6: right angle at A, A(1,2), B(5,4) ----------
dotB6 = (x - 1) * (5 - 1) + (y - 2) * (4 - 2)
ok("B6 locus 2x + y - 4 = 0", same_line(coeffs(dotB6), (2, 1, -4)))
ok("B6 A(1,2) satisfies the equation (must be removed)", 2 * 1 + 2 - 4 == 0)
ok("B6 P(0,4) on the line, AP.AB = 0", 2 * 0 + 4 - 4 == 0 and (0 - 1) * 4 + (4 - 2) * 2 == 0)
ok("B6 slope AB = 1/2, line slope -2", R(4 - 2, 5 - 1) == R(1, 2) and R(1, 2) * (-2) == -1)

# ---------- C4: the altitude as a locus ----------
ok("C4(1) PA^2 - PB^2 = 4ax and CA^2 - CB^2 = 4ab",
   sp.expand(d2((x, y), A8) - d2((x, y), B8)) == 4 * a * x and sp.expand(d2(C8, A8) - d2(C8, B8)) == 4 * a * b_)
A4, B4, C4 = (1, 1), (5, 3), (2, 6)
ok("C4(2) PA^2 - PB^2 = 8x + 4y - 32", sp.expand(d2((x, y), A4) - d2((x, y), B4)) == 8 * x + 4 * y - 32)
ok("C4(2) CA^2 = 26, CB^2 = 18, difference 8", d2(C4, A4) == 26 and d2(C4, B4) == 18)
altC = coeffs(d2((x, y), A4) - d2((x, y), B4) - 8)
ok("C4(2) altitude line 2x + y - 10 = 0", same_line(altC, (2, 1, -10)))
ok("C4(2) C is on it and it is perpendicular to AB",
   2 * 2 + 6 - 10 == 0 and R(-2) * R(3 - 1, 5 - 1) == -1)

print(f"\n{count} checks passed")
