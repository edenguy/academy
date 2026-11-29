"""Lesson 20 (circle loci): recompute every number and identity in the lesson."""
import sympy as sp

R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert cond, f"FAILED: {label}"
    count += 1


x, y, a, k, t = sp.symbols("x y a k t", real=True)
a_pos = sp.symbols("a_pos", positive=True)


def d2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


def circle_from(expr):
    """expr = 0 with leading x^2+y^2 (after dividing by the common coefficient). Return (centre, r^2)."""
    p = sp.Poly(sp.expand(expr), x, y)
    lead = p.coeff_monomial(x**2)
    ok("equal x^2,y^2 coeffs", lead == p.coeff_monomial(y**2) and lead != 0)
    c, d, e = (p.coeff_monomial(x) / lead, p.coeff_monomial(y) / lead, p.coeff_monomial(1) / lead)
    return (sp.simplify(-c / 2), sp.simplify(-d / 2)), sp.simplify((c**2 + d**2 - 4 * e) / 4)


def same_circle(expr, centre, r2):
    return circle_from(expr) == (centre, r2)


P = (x, y)

# --- section 3: AP^2+BP^2 = k with A(-a,0), B(a,0)
A_, B_ = (-a_pos, 0), (a_pos, 0)
ok("s3 identity", sp.expand(d2(P, A_) + d2(P, B_) - (2 * x**2 + 2 * y**2 + 2 * a_pos**2)) == 0)
# general A, B: r^2 = k/2 - AB^2/4 and centre = midpoint
a1, a2, b1, b2 = sp.symbols("a1 a2 b1 b2", real=True)
cen, r2 = circle_from(d2(P, (a1, a2)) + d2(P, (b1, b2)) - k)
ok("s3 general centre", cen == ((a1 + b1) / 2, (a2 + b2) / 2))
ok("s3 general r2", sp.simplify(r2 - (k / 2 - d2((a1, a2), (b1, b2)) / 4)) == 0)

# --- section 4: right angle <=> PA^2+PB^2=AB^2 ; compare with the dot-product / diameter form
dot = (x - a1) * (x - b1) + (y - a2) * (y - b2)
pyth = d2(P, (a1, a2)) + d2(P, (b1, b2)) - d2((a1, a2), (b1, b2))
ok("s4 pythagoras = 2*dot", sp.expand(pyth - 2 * dot) == 0)
# P on line AB between A and B, and outside the segment: not satisfying Pythagoras
A0, B0 = (0, 0), (4, 0)
for px in (1, 3, -2, 7):
    ok(f"s4 collinear px={px}", d2((px, 0), A0) + d2((px, 0), B0) != d2(A0, B0))

# --- section 6: general scaling rule
Mx, My, rr, Ax, Ay = sp.symbols("Mx My rr Ax Ay", real=True)
tt = sp.symbols("tt", nonzero=True, real=True)
Qx = Ax + (x - Ax) / tt
Qy = Ay + (y - Ay) / tt
cond = sp.expand((Qx - Mx) ** 2 + (Qy - My) ** 2 - rr**2)
Cx, Cy = Ax + tt * (Mx - Ax), Ay + tt * (My - Ay)
target = ((x - Cx) ** 2 + (y - Cy) ** 2 - tt**2 * rr**2) / tt**2
ok("s6 scaling rule", sp.simplify(cond - target) == 0)

# --- section 5: ratio, lambda != 1 gives circle, lambda = 1 gives a line
lam = sp.symbols("lam", positive=True)
expr = d2(P, (0, 0)) - lam**2 * d2(P, (6, 0))
pol = sp.Poly(sp.expand(expr), x, y)
ok("s5 coefficient of x^2 is 1-lam^2", sp.simplify(pol.coeff_monomial(x**2) - (1 - lam**2)) == 0)
ok("s5 lam=1 is linear", sp.Poly(sp.expand(expr.subs(lam, 1)), x, y).total_degree() == 1)

# --- Example 1
A1, B1 = (1, 1), (5, 3)
e1 = d2(P, A1) + d2(P, B1) - 60
ok("ex1 circle", same_circle(e1, (3, 2), 25))
ok("ex1 centre is midpoint", (R(1 + 5, 2), R(1 + 3, 2)) == (3, 2))
ok("ex1 r2 formula", R(60, 2) - R(d2(A1, B1), 4) == 25 and d2(A1, B1) == 20)
ok("ex1 k=10 gives a point", circle_from(d2(P, A1) + d2(P, B1) - 10)[1] == 0)

# --- Example 2
A2, B2 = (1, -1), (7, 7)
ok("ex2 AB2", d2(A2, B2) == 100)
ok("ex2 circle", same_circle(d2(P, A2) + d2(P, B2) - 100, (4, 3), 25))
ok("ex2 A,B on circle", d2(A2, (4, 3)) == 25 and d2(B2, (4, 3)) == 25)
ok("ex2 diameter form", sp.expand((x - 1) * (x - 7) + (y + 1) * (y - 7)) == x**2 + y**2 - 8 * x - 6 * y)

# --- Example 3
e3 = d2(P, (6, 0)) - 4 * d2(P, (0, 0))
ok("ex3 expansion", sp.expand(e3) == -3 * x**2 - 3 * y**2 - 12 * x + 36 + 0 * y)
ok("ex3 circle", same_circle(e3, (-2, 0), 16))
ok("ex3 points", d2((2, 0), (0, 0)) == 4 and d2((2, 0), (6, 0)) == 16
   and d2((-6, 0), (0, 0)) == 36 and d2((-6, 0), (6, 0)) == 144
   and d2((2, 0), (-2, 0)) == 16 and d2((-6, 0), (-2, 0)) == 16)

# --- Example 4
e4 = (2 * x - 10) ** 2 + (2 * y) ** 2 - 64
ok("ex4 circle", same_circle(e4, (5, 0), 16))
ok("ex4 rule t=1/2", (Ax + R(1, 2) * (0 - Ax)).subs(Ax, 10) == 5)

# --- Example 5 (Bagrut 2023 moed B Q1 a)
A5, B5 = (0, 24), (18, 0)
e5 = d2(P, A5) + d2(P, B5) - 1250
ok("ex5 expansion", sp.expand(e5 / 2) == sp.expand(x**2 + y**2 - 18 * x - 24 * y - 175))
ok("ex5 circle", same_circle(e5, (9, 12), 400))
ok("ex5 AB2", d2(A5, B5) == 900 and R(1250, 2) - R(900, 4) == 400)
ok("ex5 centre midpoint", (R(0 + 18, 2), R(24 + 0, 2)) == (9, 12))
# shift 9 left, 12 down: new point (x, y) comes from (x + 9, y + 12) on the old circle
ok("ex5 shifted circle", sp.expand(((x - 9) ** 2 + (y - 12) ** 2 - 400).subs({x: x + 9, y: y + 12}, simultaneous=True) - (x**2 + y**2 - 400)) == 0)

# --- Example 6 (Bagrut winter 2025 Q1 a, b)
A6, B6 = (-9 * a_pos, 0), (41 * a_pos, 0)
ok("ex6 AB", sp.simplify(d2(A6, B6) - (50 * a_pos) ** 2) == 0)
e6 = d2(P, A6) + d2(P, B6) - d2(A6, B6)
cen6, r26 = circle_from(e6)
ok("ex6 circle", cen6 == (16 * a_pos, 0) and sp.simplify(r26 - 625 * a_pos**2) == 0)
ok("ex6 diameter form", sp.expand((x + 9 * a_pos) * (x - 41 * a_pos) + y**2 - (x**2 - 32 * a_pos * x - 369 * a_pos**2 + y**2)) == 0)
ok("ex6 completed square", sp.expand((x - 16 * a_pos) ** 2 + y**2 - 625 * a_pos**2 - (x**2 - 32 * a_pos * x - 369 * a_pos**2 + y**2)) == 0)
ok("ex6 A,B on circle", sp.simplify(d2(A6, (16 * a_pos, 0)) - 625 * a_pos**2) == 0 and sp.simplify(d2(B6, (16 * a_pos, 0)) - 625 * a_pos**2) == 0)
sol = sp.solve(sp.Eq(R(1, 2) * 50 * a_pos * 25 * a_pos, R(15625, 100)), a_pos)
ok("ex6 a=1/2", sol == [R(1, 2)])

# --- A1..A5
ok("a1", same_circle(d2(P, (0, 0)) + d2(P, (8, 0)) - 40, (4, 0), 4))
c_ = sp.symbols("c_")
cen2, r22 = circle_from(d2(P, (0, 0)) + d2(P, (6, 0)) - k)
ok("a2 centre", cen2 == (3, 0))
ok("a2 r2 = (2k-36)/4", sp.simplify(r22 - (2 * k - 36) / 4) == 0)
ok("a2 circle iff k>18", sp.solve(sp.Eq(2 * k - 36, 0), k) == [18] and (2 * 19 - 36) > 0 and (2 * 17 - 36) < 0)
ok("a2 k=26", circle_from(d2(P, (0, 0)) + d2(P, (6, 0)) - 26) == ((3, 0), 4))
ok("a2 k=18 point", circle_from(d2(P, (0, 0)) + d2(P, (6, 0)) - 18)[1] == 0)
ok("a2 AB2/2", R(d2((0, 0), (6, 0)), 2) == 18)
A3, B3 = (0, 5), (12, 0)
ok("a3 AB2", d2(A3, B3) == 169)
ok("a3 diameter form", sp.expand(x * (x - 12) + (y - 5) * y) == x**2 + y**2 - 12 * x - 5 * y)
ok("a3 circle", circle_from(d2(P, A3) + d2(P, B3) - 169) == ((6, R(5, 2)), R(169, 4)))
ok("a3 radius", sp.sqrt(R(169, 4)) == R(13, 2))
e_a4 = d2(P, (0, 0)) - 4 * d2(P, (9, 0))
ok("a4 expansion", sp.expand(e_a4) == -3 * x**2 - 3 * y**2 + 72 * x - 324)
ok("a4 circle", same_circle(e_a4, (12, 0), 36))
ok("a4 points", d2((6, 0), (0, 0)) == 4 * d2((6, 0), (9, 0)) and d2((18, 0), (0, 0)) == 4 * d2((18, 0), (9, 0)))
e_a5 = (2 * x - 4) ** 2 + (2 * y + 2) ** 2 - 36
ok("a5 circle", same_circle(e_a5, (2, -1), 9))
ok("a5 rule", (R(4, 2), R(-2, 2)) == (2, -1) and R(1, 2) * 6 == 3)

# --- B1..B5
cen_b1, r2_b1 = circle_from(d2(P, (-a_pos, 0)) + d2(P, (a_pos, 0)) - k)
ok("b1 centre", cen_b1 == (0, 0))
ok("b1 r2", sp.simplify(r2_b1 - (k / 2 - a_pos**2)) == 0)
ok("b1 threshold", sp.simplify((k / 2 - a_pos**2).subs(k, 2 * a_pos**2)) == 0)
# B2
A_b2, B_b2 = (1, 3), (7, -1)
M_b2 = (R(1 + 7, 2), R(3 - 1, 2))
ok("b2 midpoint", M_b2 == (4, 1))
ok("b2 circle", same_circle(d2(P, M_b2) - 25, (4, 1), 25))
slope = R(-1 - 3, 7 - 1)
ok("b2 slope", slope == R(-2, 3))
s13 = sp.sqrt(13)
pts = []
for sgn in (1, -1):
    pt = (4 + sgn * 15 / s13, 1 - sgn * 10 / s13)
    pts.append(pt)
    ok(f"b2 point {sgn} on circle", sp.simplify(d2(pt, M_b2) - 25) == 0)
    # collinear with A, B: cross product zero
    cross = (B_b2[0] - A_b2[0]) * (pt[1] - A_b2[1]) - (B_b2[1] - A_b2[1]) * (pt[0] - A_b2[0])
    ok(f"b2 point {sgn} on line AB", sp.simplify(cross) == 0)
ok("b2 direction unit", sp.simplify(sp.sqrt(3**2 + 2**2) - s13) == 0)
# the line AB meets the circle at exactly these two points
sols = sp.solve([(x - 4) ** 2 + (y - 1) ** 2 - 25, 2 * x + 3 * y - 11], [x, y])
ok("b2 line AB equation passes A,B", 2 * 1 + 3 * 3 == 11 and 2 * 7 + 3 * (-1) == 11)
ok("b2 two intersection points", len(sols) == 2)
for pt in pts:
    ok("b2 pt in solution set", any(sp.simplify(pt[0] - s[0]) == 0 and sp.simplify(pt[1] - s[1]) == 0 for s in sols))
# B3
e_b3 = d2(P, (-4, 0)) - 4 * d2(P, (2, 0))
ok("b3 circle", same_circle(e_b3, (4, 0), 16))
ok("b3 expansion", sp.expand(e_b3) == -3 * x**2 - 3 * y**2 + 24 * x + 0 * y)
ok("b3 points", d2((0, 0), (-4, 0)) == 4 * d2((0, 0), (2, 0)) and d2((8, 0), (-4, 0)) == 4 * d2((8, 0), (2, 0)))
# B4
A4, B4 = (1, 1), (9, 7)
ok("b4 AB2", d2(A4, B4) == 100)
ok("b4 circle", same_circle(d2(P, A4) + d2(P, B4) - 100, (5, 4), 25))
ok("b4 A,B on circle", d2(A4, (5, 4)) == 25 and d2(B4, (5, 4)) == 25)
for Pt in ((2, 8), (8, 0)):
    ok(f"b4 P={Pt} on circle", d2(Pt, (5, 4)) == 25)
    ok(f"b4 P={Pt} equidistant", d2(Pt, A4) == 50 and d2(Pt, B4) == 50)
    area = R(1, 2) * abs((B4[0] - A4[0]) * (Pt[1] - A4[1]) - (B4[1] - A4[1]) * (Pt[0] - A4[0]))
    ok(f"b4 P={Pt} area 25", area == 25)
ok("b4 unit perpendicular", (R(-6, 10), R(8, 10)) == (R(-3, 5), R(4, 5)) and (5 - 3, 4 + 4) == (2, 8) and (5 + 3, 4 - 4) == (8, 0))
ok("b4 max area", R(1, 2) * 10 * 5 == 25)
# B5
Qx5, Qy5 = R(3, 1) + R(3, 2) * (x - 3), R(3, 2) * y
ok("b5 Q expression", sp.expand(Qx5 - (3 * x - 3) / 2) == 0)
ok("b5 circle", same_circle(Qx5**2 + Qy5**2 - 9, (1, 0), 4))
ok("b5 rule", (3 + R(2, 3) * (0 - 3), 0) == (1, 0) and R(2, 3) * 3 == 2)

# --- C1 (Bagrut summer 2026 moed A Q1: parabola y^2=54x, then locus)
# part a: tangent slope 3/4: y' = 27/y => y = 36, x = 24
yA = sp.solve(sp.Eq(27 / sp.Symbol("yy"), R(3, 4)), sp.Symbol("yy"))[0]
xA = R(yA**2, 54)
ok("c1 A", (xA, yA) == (24, 36))
# part b: normal through A, circle tangent to y-axis => radius = x_M, x_M < 24
m = sp.symbols("m", real=True)
My_ = 36 - R(4, 3) * (m - 24)
sol_m = sp.solve(sp.Eq(d2((24, 36), (m, My_)), m**2), m)
ok("c1 M candidates", set(sol_m) == {15, 60})
ok("c1 M", [s for s in sol_m if s < 24] == [15] and My_.subs(m, 15) == 48)
ok("c1 circle given", d2((24, 36), (15, 48)) == 225)
ok("c1 tangent perpendicular to radius", (24 - 15) * 4 + (36 - 48) * 3 == 0)  # radius direction (9,-12) . tangent direction (4,3)
ok("c1 R+d", 15**2 + 36**2 == 1521 == 39**2)
ok("c1 tangent length from circle", sp.sqrt(39**2 - 15**2) == 36)
ok("c1 diameter", 2 * 39 == 78 and 78 < 80)
# direct: B on the circle, P = B +- 36 * unit tangent; always at distance 39 from M
th = sp.symbols("th", real=True)
for sg in (36, -36):
    Pc1 = (15 + 15 * sp.cos(th) - sg * sp.sin(th), 48 + 15 * sp.sin(th) + sg * sp.cos(th))
    ok(f"c1 P on locus circle ({sg})", sp.simplify(d2(Pc1, (15, 48)) - 1521) == 0)
ok("c1 rejected centre 60 > 24", 60 > 24 and 15 < 24)

# --- C2 (Bagrut summer 2026 moed B Q1)
p = sp.symbols("p", positive=True)
Ap = (2 * p, 2 * p)
ok("c2 A on parabola", Ap[1] ** 2 == 2 * p * Ap[0])
slopeA = p / Ap[1]
ok("c2 tangent slope 1/2", sp.simplify(slopeA - R(1, 2)) == 0)
F = (p / 2, 0)
# tangent: x - 2y + 2p = 0
ok("c2 tangent through A", sp.simplify(Ap[0] - 2 * Ap[1] + 2 * p) == 0)
Bp = (0, p)
ok("c2 B on tangent and y-axis", sp.simplify(Bp[0] - 2 * Bp[1] + 2 * p) == 0)
# tangent direction is (2, 1); FB must be perpendicular to it
ok("c2 FB perpendicular to tangent", sp.simplify((Bp[0] - F[0]) * 2 + (Bp[1] - F[1]) * 1) == 0)
# A is the first-quadrant intersection of y = x with the parabola
ok("c2 A from y=x", set(sp.solve(sp.Eq(x**2, 2 * p * x), x)) == {0, 2 * p})
# circle I in terms of p: radius^2 = dist(F, tangent)^2 = FB^2 = 5p^2/4
ok("c2 I radius^2 in p", sp.simplify((F[0] - 2 * F[1] + 2 * p) ** 2 / 5 - 5 * p**2 / 4) == 0 and sp.simplify(d2(F, Bp) - 5 * p**2 / 4) == 0)
ok("c2 FB direction (-p/2, p) proportional to normal (1,-2)", sp.simplify((Bp[0] - F[0]) * (-2) - (Bp[1] - F[1]) * 1) == 0)
ok("c2 AB^2 = 5p^2", sp.simplify(d2(Ap, Bp) - 5 * p**2) == 0)
p_val = sp.solve(sp.Eq(d2(Ap, Bp), 80), p)
ok("c2 p=4", p_val == [4])
ok("c2 F", F[0].subs(p, 4) == 2)
ok("c2 I radius", sp.simplify(d2(F, Bp).subs(p, 4) - 20) == 0 and sp.sqrt(20) == 2 * sp.sqrt(5))
ok("c2 r positive and smaller than R", 0 < 2 * sp.sqrt(5) - 3 < 2 * sp.sqrt(5) and sp.sqrt(20) > 3)
ok("c2 R-r = 3", sp.simplify(2 * sp.sqrt(5) - (2 * sp.sqrt(5) - 3)) == 3)
ok("c2 locus", same_circle(d2(P, (2, 0)) - 9, (2, 0), 9))

# --- C3
A_c3, B_c3 = (0, 0), (10, 0)
ok("c3 (1)", same_circle(d2(P, A_c3) + d2(P, B_c3) - 100, (5, 0), 25))
ok("c3 diameter form", sp.expand(x * (x - 10) + y**2) == x**2 + y**2 - 10 * x)
e_c3 = d2(P, A_c3) - 4 * d2(P, B_c3)
ok("c3 (2) circle", same_circle(e_c3, (R(40, 3), 0), R(400, 9)))
ok("c3 (2) expansion", sp.expand(e_c3) == -3 * x**2 - 3 * y**2 + 80 * x - 400)
inter = sp.solve([x**2 + y**2 - 10 * x, 3 * (x**2 + y**2) - 80 * x + 400], [x, y])
ok("c3 (3) points", set(inter) == {(8, 4), (8, -4)})
for Pt in inter:
    ok(f"c3 P={Pt} ratio", d2(Pt, A_c3) == 4 * d2(Pt, B_c3))
    ok(f"c3 P={Pt} right angle", d2(Pt, A_c3) + d2(Pt, B_c3) == 100)
    ok(f"c3 P={Pt} area", R(1, 2) * 10 * abs(Pt[1]) == 20)

# --- quiz
ok("q2 threshold", R(d2((0, 0), (4, 0)), 2) == 8)
ok("q2 k=8 point", circle_from(d2(P, (0, 0)) + d2(P, (4, 0)) - 8)[1] == 0 and circle_from(d2(P, (0, 0)) + d2(P, (4, 0)) - 8)[0] == (2, 0))
ok("q3", circle_from(3 * x**2 + 3 * y**2 - 6 * x + 12 * y + 9) == ((1, -2), 2) and 4 + 16 - 12 == 8)
ok("q4", circle_from(d2(P, (1, 2)) + d2(P, (3, 6)) - d2((1, 2), (3, 6))) == ((2, 4), 5) and d2((1, 2), (3, 6)) == 20)
ok("q6", sp.Poly(sp.expand(d2(P, (0, 0)) - d2(P, (6, 0))), x, y).total_degree() == 1)
ok("q7", same_circle((2 * x - 6) ** 2 + (2 * y) ** 2 - 16, (3, 0), 4))

# --- review additions
# s4: perpendicularity form equals half of the Pythagoras form, for any A, B
xa_, ya_, xb_, yb_ = sp.symbols("xa_ ya_ xb_ yb_", real=True)
ok("s4 pythagoras = 2 * dot", sp.expand(d2((x, y), (xa_, ya_)) + d2((x, y), (xb_, yb_)) - d2((xa_, ya_), (xb_, yb_))
   - 2 * ((x - xa_) * (x - xb_) + (y - ya_) * (y - yb_))) == 0)
# s7: tangent length d from a point at distance sqrt(r^2+d^2)
rr_, dd_ = sp.symbols("rr_ dd_", positive=True)
ok("s7 tangent length", sp.simplify(sp.sqrt((sp.sqrt(rr_**2 + dd_**2)) ** 2 - rr_**2) - dd_) == 0)
# ex6: value of the maximal area for a = 1/2
ok("ex6 max area value", sp.Rational(1, 2) * 50 * 25 * sp.Rational(1, 2) ** 2 == sp.Rational(15625, 100))

print(f"\n{count} checks passed")
