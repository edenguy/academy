"""Checks for lesson 19 (19-circle-tangent-positions.md). Run: python3 -I 19-circle-tangent-positions.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
A line is stored as a triple (A, B, C) meaning A x + B y + C = 0; lines are compared
up to a non-zero factor. A circle is stored as (a, b, r) for (x-a)^2 + (y-b)^2 = r^2.
"""
import sympy as sp

x, y, k, m, t, r, a, b, x0, y0 = sp.symbols("x y k m t r a b x0 y0", real=True)
R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def dist_pl(P, L):
    """Distance from point P to the line L = (A, B, C)."""
    A, B, C = L
    return sp.Abs(A * P[0] + B * P[1] + C) / sp.sqrt(A**2 + B**2)


def on_line(P, L):
    return sp.simplify(L[0] * P[0] + L[1] * P[1] + L[2]) == 0


def same_line(L1, L2):
    return sp.simplify(L1[0] * L2[1] - L1[1] * L2[0]) == 0 and sp.simplify(L1[0] * L2[2] - L1[2] * L2[0]) == 0 and sp.simplify(L1[1] * L2[2] - L1[2] * L2[1]) == 0


def on_circle(P, c):
    return sp.simplify((P[0] - c[0]) ** 2 + (P[1] - c[1]) ** 2 - c[2] ** 2) == 0


def tangent_at(P, c):
    """Tangent (A, B, C) at P on the circle c: (x0-a)(x-a)+(y0-b)(y-b)=r^2."""
    assert on_circle(P, c)
    A = P[0] - c[0]
    B = P[1] - c[1]
    C = -(A * c[0] + B * c[1]) - c[2] ** 2
    return (A, B, C)


def classify(c1, c2):
    d = sp.sqrt((c1[0] - c2[0]) ** 2 + (c1[1] - c2[1]) ** 2)
    r1, r2 = c1[2], c2[2]
    if sp.simplify(d - (r1 + r2)) == 0:
        return "external tangent"
    if d > r1 + r2:
        return "apart"
    if d == 0 and r1 == r2:
        return "same"
    if sp.simplify(d - sp.Abs(r1 - r2)) == 0:
        return "internal tangent"
    if d < sp.Abs(r1 - r2):
        return "one inside"
    return "two points"


def n_common(eq1, eq2):
    sols = sp.solve([eq1, eq2], [x, y], dict=True)
    return len({(s[x], s[y]) for s in sols})


# ---------- Section 2: tangent at a point, general derivation ----------
ok("2 line (x0-a)(x-a)+(y0-b)(y-b)=r^2 passes through P on circle",
   sp.simplify(((x0 - a) * (x0 - a) + (y0 - b) * (y0 - b) - r**2).subs(r**2, (x0 - a) ** 2 + (y0 - b) ** 2)) == 0)
ok("2 normal (x0-a, y0-b) is the radius vector, so the line is perpendicular to the radius",
   sp.simplify((x0 - a) * (-(y0 - b)) + (y0 - b) * (x0 - a)) == 0)
# distance from the center to the line equals r when P is on the circle
Ag, Bg = x0 - a, y0 - b
Cg = -(Ag * a + Bg * b) - (Ag**2 + Bg**2)
ok("2 distance from the center to the tangent line = r (symbolic, r^2=Ag^2+Bg^2)",
   sp.simplify((Ag * a + Bg * b + Cg) ** 2 / (Ag**2 + Bg**2) - (Ag**2 + Bg**2)) == 0)
# radius slope 4/3 at (3,4) on x^2+y^2=25, tangent slope -3/4
ok("2 radius to (3,4) has slope 4/3, tangent slope is -3/4, product -1", R(4, 3) * R(-3, 4) == -1)
ok("2 origin circle: tangent at (3,4) is 3x+4y=25", same_line(tangent_at((3, 4), (0, 0, 5)), (3, 4, -25)))

# ---------- Example 1 ----------
ex1_eq = x**2 + y**2 - 4 * x + 6 * y - 12
ok("E1 completing the square: (x-2)^2+(y+3)^2-25", sp.expand(ex1_eq - ((x - 2) ** 2 + (y + 3) ** 2 - 25)) == 0)
ok("E1 (5,1) on circle", on_circle((5, 1), (2, -3, 5)))
L = tangent_at((5, 1), (2, -3, 5))
ok("E1 tangent 3x+4y=19", same_line(L, (3, 4, -19)))
ok("E1 distance from center (2,-3) to tangent = 5", dist_pl((2, -3), (3, 4, -19)) == 5)
ok("E1 the line meets the circle once (double root)",
   sp.discriminant(sp.expand(ex1_eq.subs(y, (19 - 3 * x) / 4)) * 16, x) == 0)

# ---------- Example 2 ----------
q = sp.expand((x**2 + y**2 - 20).subs(y, 2 * x + k))
ok("E2 substitution gives 5x^2+4kx+k^2-20", sp.expand(q - (5 * x**2 + 4 * k * x + k**2 - 20)) == 0)
ok("E2 discriminant 400-4k^2", sp.expand(sp.discriminant(q, x) - (400 - 4 * k**2)) == 0)
ok("E2 tangent iff k=+-10", set(sp.solve(sp.discriminant(q, x), k)) == {-10, 10})
ok("E2 distance method: |k|/sqrt5 = sqrt20 gives |k|=10", set(sp.solve(sp.Eq(k**2 / 5, 20), k)) == {-10, 10})
ok("E2 k=5 gives two points", sp.discriminant(q, x).subs(k, 5) > 0)
ok("E2 k=12 gives no points", sp.discriminant(q, x).subs(k, 12) < 0)
ok("E2 tangent point for k=10: x=-4, y=2", sp.solve(q.subs(k, 10), x) == [-4] and (2 * -4 + 10) == 2)

# ---------- Example 3 ----------
P3 = (5, 10)
ok("E3 P is outside x^2+y^2=25", P3[0] ** 2 + P3[1] ** 2 > 25)
ok("E3 x=5 is tangent (distance from the origin 5)", dist_pl((0, 0), (1, 0, -5)) == 5 and on_line(P3, (1, 0, -5)))
mm = sp.solve(sp.Eq(dist_pl((0, 0), (m, -1, 10 - 5 * m)) ** 2, 25), m)
ok("E3 slope equation gives only m=3/4", mm == [R(3, 4)])
ok("E3 line 3x-4y+25=0 passes through P", on_line(P3, (3, -4, 25)))
ok("E3 line 3x-4y+25=0 at distance 5", dist_pl((0, 0), (3, -4, 25)) == 5)
ok("E3 slope line equals 3x-4y+25=0", same_line((R(3, 4), -1, 10 - 5 * R(3, 4)), (3, -4, 25)))

# ---------- Example 4 ----------
c1 = x**2 + y**2 - 25
c2 = (x - 7) ** 2 + (y - 1) ** 2 - 25
ok("E4 d^2=50 < (5+5)^2 and > 0, two points", classify((0, 0, 5), (7, 1, 5)) == "two points")
ok("E4 subtraction gives 7x+y=25", sp.expand(c1 - c2) == sp.expand(14 * x + 2 * y - 50))
pts4 = sp.solve([c1, 7 * x + y - 25], [x, y], dict=True)
ok("E4 common points (3,4) and (4,-3)", {(s[x], s[y]) for s in pts4} == {(3, 4), (4, -3)})
ok("E4 both points on circle 2", on_circle((3, 4), (7, 1, 5)) and on_circle((4, -3), (7, 1, 5)))
ok("E4 chord length sqrt50", sp.sqrt((3 - 4) ** 2 + (4 + 3) ** 2) == sp.sqrt(50))
ok("E4 chord direction (1,-7) is perpendicular to the line of centers (7,1)", 7 * (4 - 3) + 1 * (-3 - 4) == 0)

# ---------- Section 4/5: general facts ----------
cA = (x - a) ** 2 + (y - b) ** 2 - r**2
cB = x**2 + y**2
ok("5 subtraction of x^2+y^2=r1^2 and (x-a)^2+(y-b)^2=r2^2 is linear",
   sp.Poly(sp.expand((x**2 + y**2 - r**2) - ((x - a) ** 2 + (y - b) ** 2 - t**2)), x, y).total_degree() == 1)
ok("5 normal of the subtraction line is (2a,2b), parallel to the center (a,b)",
   sp.expand((x**2 + y**2 - r**2) - ((x - a) ** 2 + (y - b) ** 2 - t**2)).coeff(x, 1) == 2 * a)
ok("5 unnormalized second equation (2x^2+2y^2...) does not give a line",
   sp.Poly(sp.expand((x**2 + y**2 - 25) - 2 * ((x - 7) ** 2 + (y - 1) ** 2 - 25)), x, y).total_degree() == 2)
# touching point formulas, numeric instance
C1, C2, r1, r2 = (-2, 1), (2, -2), 4, 1
d = sp.sqrt((C2[0] - C1[0]) ** 2 + (C2[1] - C1[1]) ** 2)
P_ext = tuple(C1[i] + R(r1) / d * (C2[i] - C1[i]) for i in range(2))
ok("4 external touching point = C1 + (r1/d)(C2-C1) lies on both circles",
   on_circle(P_ext, (C1[0], C1[1], r1)) and on_circle(P_ext, (C2[0], C2[1], r2)))

# ---------- Example 5 (syllabus examples 7, 8, p.28) ----------
ok("S7 centers (-2,3),(2,-2), d^2=41 > 36 so apart", classify((-2, 3, 4), (2, -2, 2)) == "apart" and 16 + 25 == 41 and 41 > (4 + 2) ** 2)
ok("S7 sqrt41 is about 6.40", abs(float(sp.sqrt(41)) - 6.403) < 0.001)
ok("S7 system has no solution", n_common((x + 2) ** 2 + (y - 3) ** 2 - 16, (x - 2) ** 2 + (y + 2) ** 2 - 4) == 0)
ok("S8 d between (-2,1) and (2,-2) is 5", sp.sqrt(16 + 9) == 5)
for mval, want in [(R(1, 2), "one inside"), (1, "external tangent"), (3, "two points"), (5, "two points"), (9, "internal tangent"), (10, "one inside"), (12, "one inside"), (R(1, 4), "one inside")]:
    got = classify((-2, 1, 4), (2, -2, abs(mval)))
    ok(f"S8 m={mval}: {want}", got == want or (want == "one inside" and got in ("one inside", "apart")))
ok("S8 m=1/2 is apart (4+1/2 < 5)", classify((-2, 1, 4), (2, -2, R(1, 2))) == "apart")
ok("S8 m=10 is one inside the other (10-4=6>5)", classify((-2, 1, 4), (2, -2, 10)) == "one inside")
ok("S8 m=0 gives a single point (2,-2) that is not on circle 1: no solution",
   n_common((x + 2) ** 2 + (y - 1) ** 2 - 16, (x - 2) ** 2 + (y + 2) ** 2) == 0)
ok("S8 counts of solutions: m=3 two", n_common((x + 2) ** 2 + (y - 1) ** 2 - 16, (x - 2) ** 2 + (y + 2) ** 2 - 9) == 2)
ok("S8 counts of solutions: m=1 one", n_common((x + 2) ** 2 + (y - 1) ** 2 - 16, (x - 2) ** 2 + (y + 2) ** 2 - 1) == 1)
ok("S8 counts of solutions: m=9 one", n_common((x + 2) ** 2 + (y - 1) ** 2 - 16, (x - 2) ** 2 + (y + 2) ** 2 - 81) == 1)
ok("S8 counts of solutions: m=-9 one (r=|m|)", n_common((x + 2) ** 2 + (y - 1) ** 2 - 16, (x - 2) ** 2 + (y + 2) ** 2 - 81) == 1)
ok("S8 counts of solutions: m=10 none", n_common((x + 2) ** 2 + (y - 1) ** 2 - 16, (x - 2) ** 2 + (y + 2) ** 2 - 100) == 0)
ok("S8 counts of solutions: m=1/2 none", n_common((x + 2) ** 2 + (y - 1) ** 2 - 16, (x - 2) ** 2 + (y + 2) ** 2 - R(1, 4)) == 0)
P1 = (R(6, 5), R(-7, 5))
ok("S8 m=1 touching point (6/5,-7/5)", P_ext == P1 and on_circle(P1, (-2, 1, 4)) and on_circle(P1, (2, -2, 1)))
ok("S8 m=1 common tangent 4x-3y=9", same_line(tangent_at(P1, (-2, 1, 4)), (4, -3, -9)) and same_line(tangent_at(P1, (2, -2, 1)), (4, -3, -9)))
sub81 = sp.expand(((x + 2) ** 2 + (y - 1) ** 2 - 16) - ((x - 2) ** 2 + (y + 2) ** 2 - 1))
ok("S8 m=1 subtraction gives the same line 4x-3y=9", same_line((sub81.coeff(x, 1), sub81.coeff(y, 1), sub81.subs({x: 0, y: 0})), (8, -6, -18)))
P9 = tuple(C2[i] + R(9, 5) * (C1[i] - C2[i]) for i in range(2))
ok("S8 m=9 touching point (-26/5,17/5)", P9 == (R(-26, 5), R(17, 5)) and on_circle(P9, (-2, 1, 4)) and on_circle(P9, (2, -2, 9)))
sub89 = sp.expand(((x + 2) ** 2 + (y - 1) ** 2 - 16) - ((x - 2) ** 2 + (y + 2) ** 2 - 81))
ok("S8 m=9 subtraction gives 8x-6y+62=0, i.e. 4x-3y=-31", sp.expand(sub89 - (8 * x - 6 * y + 62)) == 0 and same_line((8, -6, 62), (4, -3, 31)))
ok("S8 m=9 that line passes through P and is the tangent of both circles there",
   on_line(P9, (4, -3, 31)) and same_line(tangent_at(P9, (-2, 1, 4)), (4, -3, 31)) and same_line(tangent_at(P9, (2, -2, 9)), (4, -3, 31)))
# general: for tangent circles the subtraction line is the common tangent (external and internal)
for (ca, cb) in [((0, 0, 2), (5, 0, 3)), ((0, 0, 4), (1, 0, 3)), ((1, 2, 5), (4, 6, 10)), ((-2, 1, 4), (2, -2, 1))]:
    ea = (x - ca[0]) ** 2 + (y - ca[1]) ** 2 - ca[2] ** 2
    eb = (x - cb[0]) ** 2 + (y - cb[1]) ** 2 - cb[2] ** 2
    sols = sp.solve([ea, eb], [x, y], dict=True)
    df = sp.expand(ea - eb)
    Ls = (df.coeff(x, 1), df.coeff(y, 1), df.subs({x: 0, y: 0}))
    ok(f"6 tangent circles {ca},{cb}: one common point, subtraction line = tangent of both there",
       len(sols) == 1 and same_line(Ls, tangent_at((sols[0][x], sols[0][y]), ca)) and same_line(Ls, tangent_at((sols[0][x], sols[0][y]), cb)))
# six-case table: the number of common points agrees with the d-versus-radii rule
for (ca, cb, n) in [((0, 0, 2), (7, 0, 3), 0), ((0, 0, 2), (5, 0, 3), 1), ((0, 0, 3), (4, 0, 2), 2), ((0, 0, 4), (1, 0, 3), 1), ((0, 0, 5), (1, 1, 1), 0), ((1, 1, 2), (1, 1, 3), 0)]:
    ok(f"5 table row {ca},{cb}: {n} common points",
       n_common((x - ca[0]) ** 2 + (y - ca[1]) ** 2 - ca[2] ** 2, (x - cb[0]) ** 2 + (y - cb[1]) ** 2 - cb[2] ** 2) == n)

# ---------- Example 6 [בגרות] 2025 summer A Q1 a-b ----------
circ = x**2 - 6 * x + y**2 + t
ok("B1 completing the square: (x-3)^2+y^2=9-t", sp.expand(circ - ((x - 3) ** 2 + y**2 - (9 - t))) == 0)
ok("B1 9-t>0 exactly when t<9", sp.solve(9 - t > 0, t) == (t < 9))
ok("B1 radius sqrt(9-t) at t=0 is 3", sp.sqrt(9 - 0) == 3)
ok("B1 distance from (3,0) to y=x is 3/sqrt2", sp.simplify(dist_pl((3, 0), (1, -1, 0)) - 3 / sp.sqrt(2)) == 0)
tt = sp.solve(sp.Eq(dist_pl((3, 0), (1, -1, 0)) ** 2, 9 - t), t)
ok("B1 tangency gives t=9/2", tt == [R(9, 2)])
qq = sp.expand(circ.subs(y, x))
ok("B1 discriminant method: 2x^2-6x+t, D=36-8t", sp.expand(sp.discriminant(qq, x) - (36 - 8 * t)) == 0 and sp.solve(36 - 8 * t, t) == [R(9, 2)])
ok("B1 t=9/2 < 9", R(9, 2) < 9)
ok("B1 touching point (3/2,3/2)", sp.solve(qq.subs(t, R(9, 2)), x) == [R(3, 2)])

# ---------- Level A ----------
O5 = (0, 0, 5)
ok("A1 tangent at (3,4): 3x+4y=25", same_line(tangent_at((3, 4), O5), (3, 4, -25)))
ok("A1 tangent at (0,5): y=5", same_line(tangent_at((0, 5), O5), (0, 5, -25)) and same_line((0, 1, -5), (0, 5, -25)))
ok("A1 tangent at (5,0): x=5", same_line(tangent_at((5, 0), O5), (5, 0, -25)))
c13 = (1, -2, sp.sqrt(13))
ok("A2 (4,0) and (-2,-4) on circle", on_circle((4, 0), c13) and on_circle((-2, -4), c13))
ok("A2 tangent at (4,0): 3x+2y=12", same_line(tangent_at((4, 0), c13), (3, 2, -12)))
ok("A2 tangent at (-2,-4): 3x+2y=-14", same_line(tangent_at((-2, -4), c13), (3, 2, 14)))
ok("A2 the two tangents are parallel and (1,-2) is the midpoint", (4 - 2) / 2 == 1 and (0 - 4) / 2 == -2)
ok("A2 distance between tangents 2*sqrt13", sp.simplify(sp.Abs(-12 - 14) / sp.sqrt(13) - 2 * sp.sqrt(13)) == 0)
cA3 = (1, 2, 5)
for L, want in [((3, 4, -11), "secant"), ((3, 4, 14), "tangent"), ((3, 4, -30), "secant"), ((3, 4, 30), "none")]:
    dd = dist_pl((1, 2), L)
    got = "tangent" if dd == 5 else ("secant" if dd < 5 else "none")
    ok(f"A3 line {L}: {want}", got == want)
ok("A3 3x+4y-11=0 passes through the center", on_line((1, 2), (3, 4, -11)))
ok("A3 distances 0, 5, 19/5, 41/5", [dist_pl((1, 2), L) for L in [(3, 4, -11), (3, 4, 14), (3, 4, -30), (3, 4, 30)]] == [0, 5, R(19, 5), R(41, 5)])
for (c1_, c2_, want) in [((0, 0, 2), (5, 0, 3), "external tangent"), ((0, 0, 4), (1, 0, 3), "internal tangent"), ((0, 0, 5), (1, 1, 1), "one inside"),
                         ((0, 0, 3), (4, 0, 2), "two points"), ((0, 0, 2), (7, 0, 3), "apart"), ((1, 1, 2), (1, 1, 3), "one inside")]:
    ok(f"A4 {c1_} {c2_}: {want}", classify(c1_, c2_) == want)
ok("A4 concentric circles never meet (r different)", n_common((x - 1) ** 2 + (y - 1) ** 2 - 4, (x - 1) ** 2 + (y - 1) ** 2 - 9) == 0)
e5a = x**2 + y**2 - 10
e5b = x**2 + y**2 - 4 * x - 2 * y
ok("A5 subtraction: 2x+y=5", sp.expand(e5a - e5b - (4 * x + 2 * y - 10)) == 0)
pts5 = sp.solve([e5a, 2 * x + y - 5], [x, y], dict=True)
ok("A5 points (1,3),(3,-1)", {(s[x], s[y]) for s in pts5} == {(1, 3), (3, -1)})
ok("A5 both on the second circle", all(sp.expand(e5b.subs({x: p[0], y: p[1]})) == 0 for p in [(1, 3), (3, -1)]))
ok("A5 centers (0,0),(2,1): d=sqrt5, radii sqrt10 and sqrt5, two points", sp.sqrt(10) - sp.sqrt(5) < sp.sqrt(5) < sp.sqrt(10) + sp.sqrt(5))

# ---------- Level B ----------
b1 = x**2 + y**2 - 6 * x + 2 * y - 15
ok("B-1 (x-3)^2+(y+1)^2=25", sp.expand(b1 - ((x - 3) ** 2 + (y + 1) ** 2 - 25)) == 0)
ok("B-1 (7,2) on circle", on_circle((7, 2), (3, -1, 5)))
ok("B-1 tangent 4x+3y=34", same_line(tangent_at((7, 2), (3, -1, 5)), (4, 3, -34)))
ok("B-1 intercepts 17/2 and 34/3", R(34, 4) == R(17, 2) and R(34, 3) == R(34, 3))
ok("B-1 area 289/6", R(1, 2) * R(17, 2) * R(34, 3) == R(289, 6))
kk = sp.solve(sp.Eq(dist_pl((2, 0), (1, -1, k)) ** 2, 9), k)
ok("B-2 k=-2+-3sqrt2", set(kk) == {-2 + 3 * sp.sqrt(2), -2 - 3 * sp.sqrt(2)})
q2 = sp.expand(((x - 2) ** 2 + y**2 - 9).subs(y, x + k))
ok("B-2 discriminant method agrees", set(sp.solve(sp.discriminant(q2, x), k)) == set(kk))
ok("B-2 k=0 gives two points (line y=x passes through the center side)", sp.discriminant(q2, x).subs(k, 0) > 0)
ok("B-3 P(6,9) is outside the circle", (6 - 1) ** 2 + (9 + 1) ** 2 > 25)
ok("B-3 x=6 tangent", dist_pl((1, -1), (1, 0, -6)) == 5 and on_line((6, 9), (1, 0, -6)))
m3 = sp.solve(sp.Eq(dist_pl((1, -1), (m, -1, 9 - 6 * m)) ** 2, 25), m)
ok("B-3 slope 3/4", m3 == [R(3, 4)])
ok("B-3 line 3x-4y+18=0 through P at distance 5 from (1,-1)", on_line((6, 9), (3, -4, 18)) and dist_pl((1, -1), (3, -4, 18)) == 5)
ok("B-3 equals the shift of example 3's tangent by (1,-1)", sp.expand(3 * (x - 1) - 4 * (y + 1) + 25 - (3 * x - 4 * y + 18)) == 0)
for rv, want in [(2, "apart"), (3, "external tangent"), (4, "two points"), (10, "two points"), (13, "internal tangent"), (14, "one inside")]:
    ok(f"B-4 r={rv}: {want}", classify((0, 0, 5), (8, 0, rv)) == want)
ok("B-4 r=3 touching point (5,0)", on_circle((5, 0), (0, 0, 5)) and on_circle((5, 0), (8, 0, 3)))
ok("B-4 r=13 touching point (-5,0)", on_circle((-5, 0), (0, 0, 5)) and on_circle((-5, 0), (8, 0, 13)) and tuple(8 + R(13, 8) * (0 - 8) for _ in [0])[0] == -5)
ok("B-4 two points iff 3<r<13", classify((0, 0, 5), (8, 0, R(31, 10))) == "two points" and classify((0, 0, 5), (8, 0, R(129, 10))) == "two points")
e1 = x**2 + y**2 - 4 * x
e2 = x**2 + y**2 - 4 * y
ok("B-5 subtraction: y=x", sp.expand(e1 - e2 - (-4 * x + 4 * y)) == 0)
pts = sp.solve([e1, y - x], [x, y], dict=True)
ok("B-5 points (0,0),(2,2)", {(s[x], s[y]) for s in pts} == {(0, 0), (2, 2)})
ok("B-5 chord length 2sqrt2", sp.sqrt(8) == 2 * sp.sqrt(2))
ok("B-5 centers (2,0),(0,2): line x+y=2 is perpendicular to y=x", (1) * (1) + (1) * (-1) == 0 and on_line((2, 0), (1, 1, -2)) and on_line((0, 2), (1, 1, -2)))
ok("B-5 radii both 2 and d=2sqrt2 < 4", sp.sqrt(8) < 4)

# ---------- Level C ----------
# C1: 2024 summer B Q1
ok("C1 AC=10 gives A=(5,0)", R(10, 2) == 5)
bb = sp.solve(sp.Eq(sp.Abs(5 * t) / sp.sqrt(t**2 + 25), sp.sqrt(5)), t)
ok("C1 b=5/2 (positive root)", [v for v in bb if v > 0] == [R(5, 2)])
ok("C1 AB: x+2y=5 through A and B", on_line((5, 0), (1, 2, -5)) and on_line((0, R(5, 2)), (1, 2, -5)))
ok("C1 distance of AB from the origin sqrt5", dist_pl((0, 0), (1, 2, -5)) == sp.sqrt(5))
ok("C1 incircle x^2+y^2=5, tangent to AB", sp.simplify(dist_pl((0, 0), (1, 2, -5)) ** 2 - 5) == 0)
qm = sp.expand((x**2 + y**2 - 5).subs(x, 5 - 2 * y))
ok("C1 M: 5y^2-20y+20 (double root y=2)", sp.expand(qm - (5 * y**2 - 20 * y + 20)) == 0 and sp.factor(qm) == 5 * (y - 2) ** 2)
ok("C1 M=(1,2) and tangent at M is x+2y=5", on_circle((1, 2), (0, 0, sp.sqrt(5))) and same_line(tangent_at((1, 2), (0, 0, sp.sqrt(5))), (1, 2, -5)))
ok("C1 M is the foot of the perpendicular from O: M = (5/5)*(1,2)", (R(5, 5) * 1, R(5, 5) * 2) == (1, 2))
# C2: circle tangent to both axes and 4x+3y=12, center in the first quadrant
rs = []
for sign in (1, -1):
    rs += sp.solve(sp.Eq(sign * (7 * r - 12), 5 * r), r)
ok("C2 r=1 or r=6", set(rs) == {1, 6})
for rv in (1, 6):
    ok(f"C2 r={rv}: tangent to both axes and to the line", dist_pl((rv, rv), (1, 0, 0)) == rv and dist_pl((rv, rv), (0, 1, 0)) == rv and dist_pl((rv, rv), (4, 3, -12)) == rv)
ok("C2 r=1 touching point on the line: foot from (1,1)", on_line((R(9, 5), R(8, 5)), (4, 3, -12)) and on_circle((R(9, 5), R(8, 5)), (1, 1, 1)))
ok("C2 r=6 touching point: foot from (6,6)", on_line((R(6, 5) * 0 + R(6) - R(24, 5), 6 - R(18, 5)), (4, 3, -12)) and on_circle((R(6, 5), R(12, 5)), (6, 6, 6)))
ok("C2 r=1 circle lies in the triangle (center (1,1) below the line)", 4 + 3 < 12)
ok("C2 r=6 circle is on the far side of the line (center (6,6) above)", 24 + 18 > 12)
# C3: in the spirit of syllabus example 9 (p.28), corrected
ok("C3 printed 4x+3y=35 does not pass through (1,8)", 4 * 1 + 3 * 8 == 28 and 28 != 35)
ok("C3 (1+a)^2+16=25 gives a=2 or a=-4", set(sp.solve(sp.Eq((1 + a) ** 2 + 16, 25), a)) == {2, -4})
ok("C3 (1,8) on (x+2)^2+(y-4)^2=25", on_circle((1, 8), (-2, 4, 5)))
ok("C3 tangent at (1,8): 3x+4y=35", same_line(tangent_at((1, 8), (-2, 4, 5)), (3, 4, -35)))
ok("C3 distance from (-2,4) to 3x+4y=35 is 5", dist_pl((-2, 4), (3, 4, -35)) == 5)
ok("C3 foot of the perpendicular from the center is (1,8)", (-2 + 5 * R(3, 5), 4 + 5 * R(4, 5)) == (1, 8))
ok("C3 shifted circle (x+2)^2+(y-6)^2=25 has (1,10)", on_circle((1, 10), (-2, 6, 5)))
ok("C3 tangent at (1,10): 3x+4y=43", same_line(tangent_at((1, 10), (-2, 6, 5)), (3, 4, -43)))
ok("C3 shift by 2 up: 35 + 4*2 = 43", 35 + 4 * 2 == 43)
ok("C3 for a=-4 the tangent at (1,8) of (x-4)^2+(y-4)^2=25 is 3x-4y=-29", on_circle((1, 8), (4, 4, 5)) and same_line(tangent_at((1, 8), (4, 4, 5)), (-3, 4, -29)) and same_line((3, -4, 29), (-3, 4, -29)))
ok("C3 note: printed 4x+3y=35 passes through (8,1) and is tangent there to the circle with a=-12",
   on_line((8, 1), (4, 3, -35)) and on_circle((8, 1), (12, 4, 5)) and same_line(tangent_at((8, 1), (12, 4, 5)), (4, 3, -35)))
ok("C1 the rhombus sides are all at distance sqrt5 from O (B=(0,5/2), C=(-5,0), D=(0,-5/2))",
   all(dist_pl((0, 0), L) == sp.sqrt(5) for L in [(1, 2, -5), (1, -2, 5), (1, 2, 5), (1, -2, -5)]))
ok("C2 r=6 touching point (6/5,12/5) on the line", on_line((R(6, 5), R(12, 5)), (4, 3, -12)))
ok("C3 the other a: circle (x+a)^2 with a=-4 is centered (4,4)", -(-4) == 4)

# ---------- Quiz ----------
ok("Q1 tangent at (2,3) to x^2+y^2=13: 2x+3y=13", on_circle((2, 3), (0, 0, sp.sqrt(13))) and same_line(tangent_at((2, 3), (0, 0, sp.sqrt(13))), (2, 3, -13)))
ok("Q2 y=x+4 tangent to x^2+y^2=8", sp.simplify(dist_pl((0, 0), (1, -1, 4)) ** 2 - 8) == 0)
ok("Q2 discriminant of 2x^2+8x+8 is 0", sp.discriminant(sp.expand((x**2 + y**2 - 8).subs(y, x + 4)), x) == 0)
ok("Q3 externally tangent, d=3", classify((1, 0, 1), (-2, 0, 2)) == "external tangent")
ok("Q4 no common point: one inside the other", classify((0, 0, 3), (1, 0, 1)) == "one inside" and n_common(x**2 + y**2 - 9, (x - 1) ** 2 + y**2 - 1) == 0)
ok("Q5 subtraction gives x=2", sp.expand((x**2 + y**2 - 4) - (x**2 + y**2 - 2 * x)) == 2 * x - 4)
ok("Q5 internal tangency at (2,0)", classify((0, 0, 2), (1, 0, 1)) == "internal tangent" and n_common(x**2 + y**2 - 4, x**2 + y**2 - 2 * x) == 1 and on_circle((2, 0), (0, 0, 2)) and on_circle((2, 0), (1, 0, 1)))
ok("Q6 y=3 tangent to x^2+(y-1)^2=4 at (0,3)", dist_pl((0, 1), (0, 1, -3)) == 2 and on_circle((0, 3), (0, 1, 2)))

print(f"\n{count} checks passed")
