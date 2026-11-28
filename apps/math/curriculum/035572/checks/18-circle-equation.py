"""Lesson 18 (circle equation, completing the square): recompute every number in the lesson."""
import sympy as sp

R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert cond, f"FAILED: {label}"
    count += 1


x, y, k, t, C, D, E = sp.symbols("x y k t C D E", real=True)


def circle_from(expr):
    """expr: x^2+y^2+Cx+Dy+E (=0). Return (center, r^2) by completing the square."""
    p = sp.Poly(sp.expand(expr), x, y)
    c = p.coeff_monomial(x)
    d = p.coeff_monomial(y)
    e = p.coeff_monomial(1)
    assert p.coeff_monomial(x**2) == 1 and p.coeff_monomial(y**2) == 1
    return (-c / 2, -d / 2), sp.simplify((c**2 + d**2 - 4 * e) / 4)


def dist2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


def three_points(pts):
    sol = sp.solve([px**2 + py**2 + C * px + D * py + E for px, py in pts], [C, D, E], dict=True)[0]
    return sol[C], sol[D], sol[E]


# ---- Explanation
a, b, r = sp.symbols("a b r", real=True)
gen = sp.expand((x - a) ** 2 + (y - b) ** 2 - r**2)
ok("general expansion C", gen.coeff(x, 1) == -2 * a)
ok("general expansion D", gen.coeff(y, 1) == -2 * b)
ok("general expansion E", sp.expand(gen - x**2 - y**2 + 2*a*x + 2*b*y) == a**2 + b**2 - r**2)
# completing the square in general
lhs = (x + C / 2) ** 2 + (y + D / 2) ** 2 - (C**2 + D**2 - 4 * E) / 4
ok("general completion", sp.expand(lhs - (x**2 + y**2 + C * x + D * y + E)) == 0)
# shift table
# shift table: substitute x -> x-p, y -> y-q in x^2+y^2-r^2 and read the centre back
def shifted(p_, q_):
    return circle_from(((x - p_) ** 2 + (y - q_) ** 2 - 9))[0]
ok("shift 2 right", shifted(2, 0) == (2, 0) and sp.expand((x - 2) ** 2 + y**2 - ((x - 2) ** 2 + (y - 0) ** 2)) == 0)
ok("shift 3 left", shifted(-3, 0) == (-3, 0))
ok("shift (1 up, 4 left)", shifted(-4, 1) == (-4, 1))
# section 7 table: E=0 <=> origin on circle; D=0 <=> b=0; C=0 <=> a=0
ok("sec7 E", (x**2 + y**2 + C*x + D*y + E).subs({x: 0, y: 0}) == E)
ok("sec7 centre", circle_from(x**2 + y**2 + C*x + D*y + E)[0] == (-C/2, -D/2))
# numeric instance of both directions: points at distance r from M lie on the equation
M = (R(2), R(-3))
for px, py in [(2 + 5, -3), (2, -3 + 5), (2 - 3, -3 + 4), (2 + 4, -3 - 3)]:
    ok("instance on circle", dist2((px, py), M) == 25 and (px - 2) ** 2 + (py + 3) ** 2 == 25)
# point-position claim
ok("sign claim", sp.expand((x - a) ** 2 + (y - b) ** 2 - r**2 - (x**2 + y**2 - 2*a*x - 2*b*y + a**2 + b**2 - r**2)) == 0)

# ---- Example 1
ok("ex1 expand", sp.expand((x - 2) ** 2 + (y + 3) ** 2 - 25) == x**2 + y**2 - 4*x + 6*y - 12)
ok("ex1 CDE", (-2*2, -2*(-3), 4 + 9 - 25) == (-4, 6, -12))
f1 = lambda p: (p[0] - 2) ** 2 + (p[1] + 3) ** 2
ok("ex1 (5,1)", f1((5, 1)) == 25)
ok("ex1 (-1,-7)", f1((-1, -7)) == 25)
ok("ex1 (0,0)", f1((0, 0)) == 13 and 13 < 25)

# ---- Example 2
cen, r2 = circle_from(x**2 + y**2 - 6*x + 10*y + 18)
ok("ex2 center", cen == (3, -5))
ok("ex2 r2", r2 == 16)
ok("ex2 formula", R(36 + 100 - 72, 4) == 16)

# ---- Example 3
cen, r2 = circle_from(x**2 + y**2 + 4*x - 2*y + k)
ok("ex3 center", cen == (-2, 1))
ok("ex3 r2", sp.simplify(r2 - (5 - k)) == 0)
ok("ex3 condition", sp.solve(sp.Gt(r2, 0), k) == sp.Lt(k, 5) or sp.solve_univariate_inequality(r2 > 0, k) == sp.Lt(k, 5))
ok("ex3 k=5", r2.subs(k, 5) == 0)
ok("ex3 k=6", r2.subs(k, 6) == -1)

# ---- Example 4
A, B = (-1, 2), (5, -6)
Mc = (R(A[0] + B[0], 2), R(A[1] + B[1], 2))
ok("ex4 center", Mc == (2, -2))
ok("ex4 diameter", dist2(A, B) == 100)
ok("ex4 r", sp.sqrt(dist2(A, B)) / 2 == 5)
ok("ex4 expand", sp.expand((x - 2) ** 2 + (y + 2) ** 2 - 25) == x**2 + y**2 - 4*x + 4*y - 17)
ok("ex4 A on", dist2(A, Mc) == 25)
ok("ex4 B on", dist2(B, Mc) == 25)

# ---- Example 5 (Bagrut 2025/6 Q1 a)
cen, r2 = circle_from(x**2 - 6*x + y**2 + t)
ok("ex5 center", cen == (3, 0))
ok("ex5 r2", sp.simplify(r2 - (9 - t)) == 0)
ok("ex5 condition t<9", sp.solve_univariate_inequality(36 - 4*t > 0, t) == sp.Lt(t, 9))

# ---- Example 6
pts = [(6, 4), (-1, 5), (5, -3)]
ok("ex6 squares", [p[0]**2 + p[1]**2 for p in pts] == [52, 26, 34])
ok("ex6 diff1", sp.expand((52 + 6*C + 4*D) - (26 - C + 5*D)) == 26 + 7*C - D)
ok("ex6 diff2", sp.expand((52 + 6*C + 4*D) - (34 + 5*C - 3*D)) == 18 + C + 7*D)
c6 = three_points(pts)
ok("ex6 CDE", c6 == (-4, -2, -20))
cen, r2 = circle_from(x**2 + y**2 - 4*x - 2*y - 20)
ok("ex6 center r", cen == (2, 1) and r2 == 25)
for p in pts:
    ok("ex6 on circle", dist2(p, (2, 1)) == 25)

# ---- Exercises A
ok("a1.4 expand", sp.expand((x + 2) ** 2 + (y + 4) ** 2 - 36) == x**2 + y**2 + 4*x + 8*y - 16)
ok("a1.4 E", 4 + 16 - 36 == -16)
ok("a1.1", circle_from(sp.expand(x**2 + y**2 - 16)) == ((0, 0), 16))
ok("a1.2", circle_from(sp.expand((x - 3) ** 2 + y**2 - 4)) == ((3, 0), 4))
ok("a1.3", circle_from(sp.expand((x + 1) ** 2 + (y - 5) ** 2 - 3)) == ((-1, 5), 3))
ok("a1.4 centre", circle_from(x**2 + y**2 + 4*x + 8*y - 16) == ((-2, -4), 36))
ok("a2.1", circle_from(sp.expand((x + 1) ** 2 + (y - 4) ** 2 - 9)) == ((-1, 4), 9))
ok("a2.2", circle_from(sp.expand(x**2 + (y - 2) ** 2 - 7)) == ((0, 2), 7))
ok("a2.3", circle_from(sp.expand((x - 5) ** 2 + (y + 1) ** 2 - 12)) == ((5, -1), 12))
ok("a2.4 centre r", circle_from(sp.expand((4 * (x - 1) ** 2 + 4 * (y + 2) ** 2 - 36) / 4)) == ((1, -2), 9))
ok("a2.4 divide", sp.expand(4 * (x - 1) ** 2 + 4 * (y + 2) ** 2 - 36 - 4 * ((x - 1) ** 2 + (y + 2) ** 2 - 9)) == 0)
ok("a2.3 12", sp.sqrt(12) == 2 * sp.sqrt(3))
for expr, c_, r2_ in [
    (x**2 + y**2 - 8*x + 2*y + 8, (4, -1), 9),
    (x**2 + y**2 + 10*x, (-5, 0), 25),
    (x**2 + y**2 - 2*x - 4*y + 5, (1, 2), 0),
    (x**2 + y**2 + 2*x + 2*y + 7, (-1, -1), -5),
]:
    cen, r2 = circle_from(expr)
    ok("a3 " + str(expr), cen == c_ and r2 == r2_)
ok("a3.2 origin E=0", (x**2 + y**2 + 10*x).subs({x: 0, y: 0}) == 0)
f4 = lambda p: (p[0] - 1) ** 2 + (p[1] + 2) ** 2
for name, p, val in [("A", (4, 2), 25), ("B", (-3, -1), 17), ("C", (6, 3), 50), ("D", (1, 3), 25), ("O", (0, 0), 5)]:
    ok("a4 " + name, f4(p) == val)
ok("a5 radius", sp.sqrt(dist2((3, -4), (0, 0))) == 5)
ok("a5 expand", sp.expand((x - 3) ** 2 + (y + 4) ** 2 - 25) == x**2 + y**2 - 6*x + 8*y)

# ---- Exercises B
A1, B1 = (-3, 1), (5, 7)
ok("b1 center", (R(A1[0] + B1[0], 2), R(A1[1] + B1[1], 2)) == (1, 4))
ok("b1 r", sp.sqrt(dist2(A1, B1)) == 10)  # diameter 10
ok("b1 equation", dist2(A1, (1, 4)) == 25 and dist2(B1, (1, 4)) == 25)
cen, r2 = circle_from(x**2 + y**2 + 2*k*x - 6*y + 10)
ok("b2 center", sp.simplify(cen[0] + k) == 0 and cen[1] == 3)
ok("b2 r2", sp.simplify(r2 - (k**2 - 1)) == 0)
ok("b2.1 solution set", set(sp.solve(sp.Eq(k**2 - 1, 0), k)) == {-1, 1})
ok("b2.1 test points", all((kk**2 - 1 > 0) == (abs(kk) > 1) for kk in [-3, -1, 0, 1, 2]))
ok("b2.3", set(sp.solve(sp.Eq(k**2 - 1, 4), k)) == {sp.sqrt(5), -sp.sqrt(5)})
ok("b2.4 E", (x**2 + y**2 + 2*k*x - 6*y + 10).subs({x: 0, y: 0}) == 10)
ok("b2.5 k=-3", sp.solve(sp.Eq(3, -k), k) == [-3] and (-3) ** 2 - 1 == 8)
cen, r2 = circle_from(x**2 + y**2 - 4*x + 2*y - 4)
ok("b3.1", cen == (2, -1) and r2 == 9)
ok("b3.2 center", (2 + 2, -1 + 3) == (4, 2))
ok("b3.2 expand", sp.expand((x - 4) ** 2 + (y - 2) ** 2 - 9) == x**2 + y**2 - 8*x - 4*y + 11)
ok("b3.3", (2 - 2, -1 + 1) == (0, 0))
ok("b3.2 centre r", circle_from(x**2 + y**2 - 8*x - 4*y + 11) == ((4, 2), 9))
c4 = three_points([(-2, 0), (6, 0), (2, 8)])
ok("b4 CDE", c4 == (-4, -6, -12))
cen, r2 = circle_from(x**2 + y**2 - 4*x - 6*y - 12)
ok("b4 center r", cen == (2, 3) and r2 == 25)
for p in [(-2, 0), (6, 0), (2, 8)]:
    ok("b4 on", dist2(p, (2, 3)) == 25)
aa = sp.symbols("aa")
sol = sp.solve(sp.Eq(dist2((1, 3), (aa, 0)), dist2((6, 2), (aa, 0))), aa)
ok("b5 a", sol == [3])
ok("b5 r2", dist2((1, 3), (3, 0)) == 13 and dist2((6, 2), (3, 0)) == 13)

# ---- Exercises C
# g1: rhombus 2024/8 Q1 b
Ap, Bq = sp.Point(5, 0), sp.Point(0, R(5, 2))
line = sp.Line(Ap, Bq)
ok("g1 line", sp.simplify(line.equation(x, y) - (x + 2*y - 5) * sp.Rational(1, 1)) in (0,) or sp.simplify(line.equation(x, y) / (x + 2*y - 5)).is_number)
ok("g1 distance", sp.simplify(line.distance(sp.Point(0, 0)) - sp.sqrt(5)) == 0)
bs = sp.symbols("bs", positive=True)
ok("g1 solve b", sp.solve(sp.Eq(1 / (R(1, 25) + 1 / bs**2), 5), bs) == [R(5, 2)])
ok("g1 AC", 2 * 5 == 10)
ok("g1 equation", sp.sqrt(5) ** 2 == 5)
# all four sides at sqrt5 by symmetry
for P, Q in [((5, 0), (0, R(5, 2))), ((0, R(5, 2)), (-5, 0)), ((-5, 0), (0, -R(5, 2))), ((0, -R(5, 2)), (5, 0))]:
    ok("g1 side dist", sp.simplify(sp.Line(sp.Point(*P), sp.Point(*Q)).distance(sp.Point(0, 0)) - sp.sqrt(5)) == 0)

cen, r2 = circle_from(x**2 + y**2 - 8*x + 6*y + k)
ok("g2 center", cen == (4, -3))
ok("g2 r2", sp.simplify(r2 - (25 - k)) == 0)
ok("g2.1 k<25", sp.solve_univariate_inequality(25 - k > 0, k) == sp.Lt(k, 25))
ok("g2.3 k", sp.solve((49 + 1 - 56 + 6 + k), k) == [0])
ok("g2.3 r", dist2((7, 1), (4, -3)) == 25)
ok("g2.4 origin", dist2((0, 0), (4, -3)) == 25)
ok("g2.4 cases", all(
    ((25 - kk > 25) == (kk < 0)) and ((25 - kk == 25) == (kk == 0)) and ((25 - kk < 25) == (kk > 0))
    for kk in [-5, 0, 5, 20]))
ok("g2.5", 25 - (-11) == 36 and (4 - 4, -3 + 3) == (0, 0))

aq = sp.symbols("aq")
sol = sp.solve(sp.Eq(dist2((aq, 2*aq), (5, 0)), dist2((aq, 2*aq), (-2, 1))), aq)
ok("g3 a", sol == [2])
ok("g3 r2", dist2((2, 4), (5, 0)) == 25 and dist2((2, 4), (-2, 1)) == 25)
ok("g3 R", dist2((6, 7), (2, 4)) == 25)
ok("g3 S", dist2((-2, 8), (2, 4)) == 32 and 32 > 25)

# ---- Quiz
ok("q1", circle_from(sp.expand((x + 2) ** 2 + (y - 5) ** 2 - 7)) == ((-2, 5), 7))
ok("q2", circle_from(x**2 + y**2 - 10*x + 4*y + 20) == ((5, -2), 9))
cen, r2 = circle_from(x**2 + y**2 + 2*x + t)
ok("q3", cen == (-1, 0) and sp.simplify(r2 - (1 - t)) == 0)
ok("q3 t<1", sp.solve_univariate_inequality(1 - t > 0, t) == sp.Lt(t, 1))
ok("q4", 3**2 + 4**2 == 25 and dist2((3, 4), (1, 1)) == 13 < 25)
ok("q5", circle_from(sp.expand((x + 3 - 1) ** 2 + (y - 2) ** 2 - 9)) == ((-2, 2), 9))
cen, r2 = circle_from(x**2 + y**2 - 6*x + 4*y)
ok("q6", cen == (3, -2) and r2 == 13)
ok("q6 k", sp.solve((x**2 + y**2 - 6*x + 4*y + k).subs({x: 0, y: 0}), k) == [0])

print(f"\n{count} checks passed")
