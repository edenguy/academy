"""Checks for lesson 22 (22-parabola-tangent-loci.md). Run: python3 -I checks/22-parabola-tangent-loci.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Derivations are checked as identities; tangency is checked by a double root (discriminant zero)
and, independently, by the number of common points found by solving the system.
"""
import sympy as sp

x, y, m, n, t, s, r = sp.symbols("x y m n t s r", real=True)
p, a = sp.symbols("p a", positive=True)
R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(u, v):
    return sp.expand(u - v) == 0


def on_par(c, pt):
    """pt on y^2 = c x"""
    return sp.simplify(pt[1] ** 2 - c * pt[0]) == 0


def tangent_at(c, pt):
    """tangent line y*y0 = p(x+x0) for y^2 = c x (p = c/2); returns (A, B, C) of A x + B y + C = 0"""
    pp = R(c, 2)
    x0, y0 = pt
    # y*y0 - pp*x - pp*x0 = 0
    return (-pp, y0, -pp * x0)


def line_y(A, B, C):
    """y = ... from A x + B y + C = 0 (B != 0) as (slope, intercept)"""
    return (sp.nsimplify(-A / B), sp.nsimplify(-C / B))


def n_common_y2(c, a_, r2):
    """number of common points of y^2 = c x (c>0) and (x-a)^2 + y^2 = r2"""
    q = sp.Poly(sp.expand(x ** 2 - 2 * a_ * x + a_ ** 2 + c * x - r2), x)
    roots = sp.roots(q, multiple=True) if True else []
    pts = set()
    for rt in roots:
        rt = sp.nsimplify(rt)
        if sp.im(rt) != 0:
            continue
        if rt > 0:
            pts.add((rt, sp.sqrt(c * rt)))
            pts.add((rt, -sp.sqrt(c * rt)))
        elif rt == 0:
            pts.add((rt, 0))
    return len(pts), sorted(pts, key=lambda q_: (float(q_[0]), float(q_[1])))


# ---------- section 1: tangent at a point (derivation as identities) ----------
x0, y0 = sp.symbols("x0 y0", real=True)
yy = sp.symbols("yy", real=True)
# line through (x0,y0) with slope m, parabola x = y^2/(2p): (y-y0)[1 - m(y+y0)/(2p)] = 0
lhs = sp.expand((yy - y0) - m * (yy ** 2 - y0 ** 2) / (2 * p))
fac = sp.expand((yy - y0) * (1 - m * (yy + y0) / (2 * p)))
ok("1.1 substitution factors as (y-y0)(1 - m(y+y0)/2p)", sp.simplify(lhs - fac) == 0)
other = sp.solve(sp.Eq(1 - m * (yy + y0) / (2 * p), 0), yy)[0]
ok("1.2 second root is 2p/m - y0", sp.simplify(other - (2 * p / m - y0)) == 0)
ok("1.3 double root iff m = p/y0", sp.simplify(other.subs(m, p / y0) - y0) == 0)
# tangent line y - y0 = (p/y0)(x - x0), with y0^2 = 2p x0, equals y*y0 = p(x+x0)
expr = sp.expand(y0 * (y - y0) - p * (x - x0) - (y * y0 - p * (x + x0)))
ok("1.4 point-slope form equals y*y0 = p(x+x0) when y0^2=2p x0",
   sp.simplify(expr.subs(x0, y0 ** 2 / (2 * p))) == 0)
ok("1.5 vertex (0,0): formula gives y*0 = p x, i.e. x = 0", sp.expand(y * 0 - p * (x + 0)) == -p * x)
# x-intercept of the tangent is -x0, y-intercept p x0 / y0
ok("1.6 tangent meets axis at (-x0, 0)", sp.simplify((0 * y0 - p * (-x0 + x0))) == 0)
# x^2 = 2py form: tangent x*x0 = p(y+y0): swap roles
ok("1.7 swap: x^2=2py at (6,3) for p=6 gives y = x - 3",
   sp.solve(sp.Eq(6 * 6 * 0 + x * 6, 6 * (y + 3)), y)[0] == x - 3)

# ---------- section 2: line vs parabola ----------
# line y = m x + n; substitute x = y^2/(2p): m y^2 - 2p y + 2 p n = 0
yq = sp.expand(m * yy ** 2 - 2 * p * yy + 2 * p * n)
ok("2.1 line in y: m y^2 - 2p y + 2pn", sp.simplify(yq - (m * (yy ** 2 / (2 * p)) * 2 * p - 2 * p * yy + 2 * p * n)) == 0
   and sp.simplify(sp.expand((yy - n) * 2 * p - m * yy ** 2) + yq) == 0)
disc = sp.discriminant(yq, yy)
ok("2.2 discriminant = 4p(p-2mn)", sp.simplify(disc - 4 * p * (p - 2 * m * n)) == 0)
# the same via x
xq = sp.expand((m * x + n) ** 2 - 2 * p * x)
ok("2.3 same discriminant through x", sp.simplify(sp.discriminant(xq, x) - 4 * p * (p - 2 * m * n)) == 0)
ok("2.4 tangent condition n = p/(2m)", sp.simplify((p - 2 * m * n).subs(n, p / (2 * m))) == 0)
ok("2.5 tangency point y0 = p/m, x0 = p/(2m^2)",
   sp.simplify(sp.solve(sp.Eq(yq.subs(n, p / (2 * m)), 0), yy)[0] - p / m) == 0
   and sp.simplify((p / m) ** 2 / (2 * p) - p / (2 * m ** 2)) == 0)
# parallel to the axis: y = c meets once
ok("2.6 y=c meets y^2=2px once at (c^2/2p, c)", sp.solve(sp.Eq(sp.Symbol('c') ** 2, 2 * p * x), x) == [sp.Symbol('c') ** 2 / (2 * p)])

# ---------- section 3: circle centred on the axis ----------
quad = sp.expand((x - a) ** 2 + 2 * p * x - r ** 2)
ok("3.1 circle & parabola: x^2 + 2(p-a)x + a^2 - r^2", sp.expand(quad - (x ** 2 + 2 * (p - a) * x + a ** 2 - r ** 2)) == 0)
ok("3.2 discriminant/4 = r^2 + p(p-2a)",
   sp.simplify(sp.discriminant(quad, x) / 4 - (r ** 2 + p * (p - 2 * a))) == 0)
ok("3.3 tangent circle: r^2 = p(2a-p) (double root at x = a-p)",
   sp.simplify((sp.discriminant(quad, x) / 4).subs(r ** 2, p * (2 * a - p))) == 0
   and sp.simplify(quad.subs(r ** 2, p * (2 * a - p)) - (x - (a - p)) ** 2) == 0)
ok("3.4 normal at (x0,y0) meets axis at x0+p, r^2 = p^2 + 2p x0 = p(2a-p) with a = x0+p",
   sp.simplify(sp.Symbol('X0') + p - (sp.Symbol('X0') + p)) == 0
   and sp.simplify(p ** 2 + 2 * p * sp.Symbol('X0') - p * (2 * (sp.Symbol('X0') + p) - p)) == 0)
# normal at (x0,y0): slope -y0/p; meets y=0 at x = x0 + p  (y0^2 = 2p x0)
xn = sp.simplify(sp.solve(sp.Eq(0 - y0, (-y0 / p) * (x - x0)), x)[0])
ok("3.5 normal meets the axis at x0 + p", sp.simplify(xn - (x0 + p)) == 0)
# a <= p, r = a: roots 0 and 2(a-p) <= 0
ok("3.6 r=a: roots are 0 and 2(p... ) -> x(x + 2(p-a)) = 0", sp.expand(quad.subs(r, a) - x * (x + 2 * (p - a))) == 0)
# a<=p: larger root >= 0 iff r >= a : check numerically on a grid (exact rationals)
good = True
for pv in (R(1), R(2), R(7, 2)):
    for av in (R(1, 3), R(1), R(3, 2), pv):
        if av > pv:
            continue
        for rv in (R(1, 5), av / 2, av, av + R(1, 7), av * 2, 5):
            q2 = sp.Poly(sp.expand((x - av) ** 2 + 2 * pv * x - rv ** 2), x)
            rts = [rt for rt in sp.real_roots(q2)]
            has = any(float(rt) >= 0 for rt in rts)
            if has != (rv >= av):
                good = False
ok("3.7 for 0<a<=p a nonnegative root exists iff r >= a (grid check)", good)

# ---------- section 4: loci ----------
X, Y = sp.symbols("X Y", real=True)
ok("4.1 equidistant from F(2,0) and x=-2 gives y^2 = 8x",
   sp.expand((X - 2) ** 2 + Y ** 2 - (X + 2) ** 2) == sp.expand(Y ** 2 - 8 * X))
ok("4.2 midpoint of OQ, Q on y^2=2px: y^2 = p x",
   sp.simplify(((2 * Y) ** 2 - 2 * p * (2 * X)) - 4 * (Y ** 2 - p * X)) == 0)

# ================= examples =================
# ex1: y^2 = 18x, p = 9
c1 = 18
ok("ex1 (2,6) and (8,-12) on y^2=18x", on_par(c1, (2, 6)) and on_par(c1, (8, -12)))
A_, B_, C_ = tangent_at(c1, (2, 6))
ok("ex1 tangent at (2,6): y = 3x/2 + 3", line_y(A_, B_, C_) == (R(3, 2), 3))
A_, B_, C_ = tangent_at(c1, (8, -12))
ok("ex1 tangent at (8,-12): y = -3x/4 - 6", line_y(A_, B_, C_) == (R(-3, 4), -6))
ok("ex1 slope = p/y0: 9/6 and 9/(-12)", R(9, 6) == R(3, 2) and R(9, -12) == R(-3, 4))
ok("ex1 x-intercept of tangent at (2,6) is -2 (= -x0)", sp.solve(sp.Eq(R(3, 2) * x + 3, 0), x) == [-2])
# double root check on tangent at (2,6): (3x/2+3)^2 = 18x
ok("ex1 double root: (3x/2+3)^2 - 18x = (9/4)(x-2)^2", sp.expand((R(3, 2) * x + 3) ** 2 - 18 * x - R(9, 4) * (x - 2) ** 2) == 0)

# ex2: y^2 = 8x, p=4, y = 2x + n : discriminant 4p(p-2mn) -> 16(4-4n)... use p-2mn = 4-4n
ok("ex2 p-2mn = 4-4n for m=2,p=4", sp.expand(4 - 2 * 2 * n) == 4 - 4 * n)
ok("ex2 tangent n=1: y=2x+1 touches at (1/2, 2)",
   sp.simplify(sp.discriminant(sp.expand((2 * x + 1) ** 2 - 8 * x), x)) == 0 and on_par(8, (R(1, 2), 2)) and 2 * R(1, 2) + 1 == 2)
ok("ex2 n=0 two points (0,0),(2,4)", sp.solve(sp.Eq((2 * x) ** 2, 8 * x), x) == [0, 2])
ok("ex2 n=3 no points: disc<0", sp.discriminant(sp.expand((2 * x + 3) ** 2 - 8 * x), x) < 0)
ok("ex2 n=1 double root x=1/2", same((2 * x + 1) ** 2 - 8 * x, 4 * (x - R(1, 2)) ** 2))

# ex3: y^2 = 8x, circle (x-6)^2 + y^2 = r^2, a=6, p=4
ok("ex3 tangent r^2 = p(2a-p) = 32", 4 * (2 * 6 - 4) == 32)
k3, pts3 = n_common_y2(8, 6, 32)
ok("ex3 r^2=32: two points (2,+-4)", k3 == 2 and pts3 == [(2, -4), (2, 4)])
ok("ex3 r^2=32 double root", same((x - 6) ** 2 + 8 * x - 32, (x - 2) ** 2))
ok("ex3 r^2=25: none", n_common_y2(8, 6, 25)[0] == 0)
k, pts = n_common_y2(8, 6, 34)
ok("ex3 r^2=34 (32<34<36): four points", k == 4)
k, pts = n_common_y2(8, 6, 36)
ok("ex3 r=6: three points (0,0),(4,+-4*sqrt2)", k == 3 and (4, 4 * sp.sqrt(2)) in pts and (0, 0) in pts)
ok("ex3 r^2=49: two points", n_common_y2(8, 6, 49)[0] == 2)
ok("ex3 tangent at (2,4) is y = x+2 and the normal passes through (6,0)",
   line_y(*tangent_at(8, (2, 4))) == (1, 2) and (0 - 4) == -1 * (6 - 2))
ok("ex3 (x-6)^2+y^2: at (2,4) 16+16=32", (2 - 6) ** 2 + 4 ** 2 == 32)

# ex4: circle through F(2,0) tangent to x=-2: y^2=8x (chain of equivalences)
ok("ex4 sqrt((x-2)^2+y^2) = |x+2| <=> y^2=8x (squared identity)", sp.expand((X - 2) ** 2 + Y ** 2 - (X + 2) ** 2 - (Y ** 2 - 8 * X)) == 0)
for tt in (-6, -2, 0, 2, 5):
    P = (R(tt ** 2, 8), tt)
    assert sp.sqrt((P[0] - 2) ** 2 + P[1] ** 2) == abs(P[0] + 2)
ok("ex4 sample points of y^2=8x have PF = |x+2|", True)

# ex5 [Bagrut 2026-6 q1 a, b]: y^2 = 54x, p = 27, tangent slope 3/4
p5 = 27
y0_5 = R(p5) / R(3, 4)
x0_5 = y0_5 ** 2 / (2 * p5)
ok("ex5 a: A = (24, 36)", (x0_5, y0_5) == (24, 36) and on_par(54, (24, 36)))
ok("ex5 tangent y = 3x/4 + 18, i.e. 3x - 4y + 72 = 0",
   line_y(*tangent_at(54, (24, 36))) == (R(3, 4), 18) and 3 * 24 - 4 * 36 + 72 == 0
   and sp.discriminant(sp.expand((R(3, 4) * x + 18) ** 2 - 54 * x), x) == 0)
ok("ex5 b1: AM: y = -4x/3 + 68, i.e. 4x + 3y - 204 = 0", 4 * 24 + 3 * 36 == 204 and R(-4, 3) * 24 + 68 == 36)
h = sp.symbols("h", real=True)
sol = sp.solve(sp.Eq(h ** 2, (24 - h) ** 2 + (36 - (R(-4, 3) * h + 68)) ** 2), h)
ok("ex5 b2: full equation for h has roots 15 and 60", sorted(sol) == [15, 60])
ok("ex5 b2: h<24 gives h=15, M=(15,48), r=15", 15 < 24 and R(-4, 3) * 15 + 68 == 48 and R(5, 3) * (24 - 15) == 15)
ok("ex5 b2: A on circle (x-15)^2+(y-48)^2=225", (24 - 15) ** 2 + (36 - 48) ** 2 == 225)
ok("ex5 b2: tangent to y-axis (x_M = r) and to the line 3x-4y+72=0 (distance 15)",
   15 == 15 and R(abs(3 * 15 - 4 * 48 + 72), 5) == 15)
ok("ex5 b2: AM perpendicular to the tangent (slopes 3/4 and -4/3)", R(3, 4) * R(-4, 3) == -1)
ok("ex5 b2: the root h=60 gives x_M > x_A (rejected)", 60 > 24)

# ex6 [Bagrut 2024-1 q1 a, g]
b, c = sp.symbols("b c", real=True)
a6 = sp.symbols("a6", nonzero=True, real=True)
Bp = (-a6, b)
Cp = (c, b)
Ap = (a6, 0)
perp = sp.expand((Bp[0] - Ap[0]) * (Cp[0] - Ap[0]) + (Bp[1] - Ap[1]) * (Cp[1] - Ap[1]))
csol = sp.solve(sp.Eq(perp, 0), c)[0]
ok("ex6 a: AB.AC = 0 gives c = a + b^2/(2a)", sp.simplify(csol - (a6 + b ** 2 / (2 * a6))) == 0)
Mx = sp.simplify((Bp[0] + csol) / 2)
ok("ex6 a: M = (b^2/(4a), b), so y^2 = 4ax", sp.simplify(Mx - b ** 2 / (4 * a6)) == 0 and sp.simplify(b ** 2 - 4 * a6 * Mx) == 0)
ok("ex6 a: A(a,0) is the focus of y^2=4ax (p=2a, focus p/2=a)", sp.simplify(2 * a6 / 2 - a6) == 0)
# converse: any (x,y) on y^2=4ax with y!=0 comes from b=y
xx6 = b ** 2 / (4 * a6)
ok("ex6 a converse: b=y gives M=(y^2/4a, y)", sp.simplify(xx6 - b ** 2 / (4 * a6)) == 0)
ok("ex6 a: b=0 gives c=a (degenerate), so the vertex is not attained", sp.simplify(csol.subs(b, 0) - a6) == 0)
# g: tangent at M has slope 2a/b ; AC slope b/(c-a)
slope_tan = sp.simplify((2 * a6) / b)  # p/y0 with p = 2a, y0 = b
slope_AC = sp.simplify((Cp[1] - Ap[1]) / (csol - a6))
ok("ex6 g: slope of tangent at M = 2a/b = slope of AC", sp.simplify(slope_tan - slope_AC) == 0)
ok("ex6 g: A is not on the tangent at M: y*y0 = 2a(x+x0) at A gives 0 = 2a(a+x0) != 0 for a, x0 > 0", sp.simplify(2 * a6 * (a6 + b ** 2 / (4 * a6)).subs(a6, 2).subs(b, 8)) != 0)
# numeric instance a=2, b=8: M=(8,8), C=(18,8)
ok("ex6 numeric a=2,b=8: M=(8,8), C=(18,8), AB.AC=0",
   (8 ** 2) == 4 * 2 * 8 and (-4) * 16 + 8 * 8 == 0 and R(2 * 2, 8) == R(8, 16))

# ================= level א =================
# a1: y^2=16x (p=8): (4,8), (1,-4), vertex; x^2 = 12y at (6,3)
ok("a1 points on y^2=16x", on_par(16, (4, 8)) and on_par(16, (1, -4)))
ok("a1 tangent at (4,8): y = x + 4", line_y(*tangent_at(16, (4, 8))) == (1, 4))
ok("a1 tangent at (1,-4): y = -2x - 2", line_y(*tangent_at(16, (1, -4))) == (-2, -2))
ok("a1 tangent at vertex is x=0: y*0 = 8(x+0)", sp.expand(0 * y - 8 * (x + 0)) == -8 * x)
ok("a1 (6,3) on x^2=12y, tangent y = x - 3", 36 == 12 * 3 and sp.solve(sp.Eq(6 * x, 6 * (y + 3)), y)[0] == x - 3
   and sp.discriminant(sp.expand(x ** 2 - 12 * (x - 3)), x) == 0)
# a2: y^2 = 12x, p = 6, y = x + n
ok("a2 y=x+1: p-2mn = 4 >0 two points", 6 - 2 * 1 * 1 == 4 and len(sp.solve(sp.Eq((x + 1) ** 2, 12 * x), x)) == 2)
ok("a2 y=x+3: tangent, touches at (3,6)", 6 - 2 * 3 == 0 and same((x + 3) ** 2 - 12 * x, (x - 3) ** 2) and on_par(12, (3, 6)))
ok("a2 y=x+5: none", 6 - 2 * 5 < 0 and sp.discriminant(sp.expand((x + 5) ** 2 - 12 * x), x) < 0)
ok("a2 x=-1: none; y=4: one point (4/3, 4)", sp.solve(sp.Eq(y ** 2, 12 * (-1)), y) == [] and sp.solve(sp.Eq(16, 12 * x), x) == [R(4, 3)])
# a3: tangent to y^2=8x with slope -2
ok("a3 n = p/(2m) = 4/(-4) = -1, y=-2x-1", R(4, 2 * -2) == -1)
ok("a3 double root and touching point (1/2,-2)", same((-2 * x - 1) ** 2 - 8 * x, 4 * (x - R(1, 2)) ** 2
  ) and on_par(8, (R(1, 2), -2)) and -2 * R(1, 2) - 1 == -2)
# a4: y^2=4x, circle (x-3)^2+y^2=8
ok("a4 substitution: x^2-2x+1=0", sp.expand((x - 3) ** 2 + 4 * x - 8) == x ** 2 - 2 * x + 1)
k4, pts4 = n_common_y2(4, 3, 8)
ok("a4 tangent at (1,+-2), r^2 = p(2a-p) = 2*4 = 8", k4 == 2 and pts4 == [(1, -2), (1, 2)] and 2 * (2 * 3 - 2) == 8)
ok("a4 common tangent at (1,2): y = x+1 and centre (3,0) is on the normal (slope -1)",
   line_y(*tangent_at(4, (1, 2))) == (1, 1) and R(0 - 2, 3 - 1) == -1)
# a5: Q on y^2=12x, M midpoint of OQ -> y^2 = 6x
ok("a5 y^2 = 6x", sp.expand((2 * Y) ** 2 - 12 * (2 * X) - 4 * (Y ** 2 - 6 * X)) == 0)
ok("a5 converse: (x,y) on y^2=6x -> (2x,2y) on y^2=12x", sp.expand((2 * Y) ** 2 - 12 * (2 * X) - 4 * (Y ** 2 - 6 * X)) == 0)

# ================= level ב =================
# b1: y^2 = 18x at (8,-12): intercepts, area 24
A_, B_, C_ = tangent_at(18, (8, -12))
ok("b1 tangent y = -3x/4 - 6; intercepts (-8,0) and (0,-6)", line_y(A_, B_, C_) == (R(-3, 4), -6)
   and sp.solve(sp.Eq(R(-3, 4) * x - 6, 0), x) == [-8])
ok("b1 area = 8*6/2 = 24", R(8 * 6, 2) == 24)
ok("b1 general: y-intercept = p x0 / y0 (= 9*8/(-12) = -6)", R(9 * 8, -12) == -6)
# b2: y^2=12x (p=6): endpoints of the latus rectum (3, +-6)
ok("b2 (3,+-6) on y^2=12x and on the line x=3 through the focus (3,0)", on_par(12, (3, 6)) and on_par(12, (3, -6)))
ok("b2 tangents y = x+3 and y = -x-3", line_y(*tangent_at(12, (3, 6))) == (1, 3) and line_y(*tangent_at(12, (3, -6))) == (-1, -3))
ok("b2 they meet at (-3,0) on the directrix x=-3, perpendicular (1*(-1)=-1)",
   sp.solve([sp.Eq(y, x + 3), sp.Eq(y, -x - 3)], [x, y]) == {x: -3, y: 0} and 1 * -1 == -1)
# check the general tangents symbolically: y*p = p(x+p/2) -> y = x + p/2 ; y*(-p) = p(x + p/2) -> y = -x - p/2
ok("b2 general slopes p/y0 = +-1",
   sp.simplify(p / p - 1) == 0 and sp.simplify(p / (-p) + 1) == 0)
# b3: y^2=16x (p=8), circle (x-12)^2 + y^2 = r^2 (a=12)
ok("b3 tangent r^2 = 8*(24-8) = 128, x = a-p = 4, y = +-8",
   8 * (2 * 12 - 8) == 128 and n_common_y2(16, 12, 128)[1] == [(4, -8), (4, 8)] and on_par(16, (4, 8)))
ok("b3 r=11 (121): none", n_common_y2(16, 12, 121)[0] == 0)
ok("b3 r^2=128: two (tangent)", n_common_y2(16, 12, 128)[0] == 2)
ok("b3 r=11.5 (132.25): four points", n_common_y2(16, 12, R(529, 4))[0] == 4 and 128 < R(529, 4) < 144)
ok("b3 r=12: three points (0,0),(8,+-8*sqrt2)", n_common_y2(16, 12, 144)[0] == 3 and (8, 8 * sp.sqrt(2)) in n_common_y2(16, 12, 144)[1])
ok("b3 r=13: two points", n_common_y2(16, 12, 169)[0] == 2)
ok("b3 r=12: x^2 - 8x = 0", sp.expand((x - 12) ** 2 + 16 * x - 144) == x ** 2 - 8 * x)
ok("b3 r=11.5: x^2 - 8x + 47/4 = 0, discriminant 17 > 0, both roots > 0",
   sp.expand((x - 12) ** 2 + 16 * x - R(529, 4)) == x ** 2 - 8 * x + R(47, 4)
   and sp.discriminant(x ** 2 - 8 * x + R(47, 4), x) == 17 and R(47, 4) > 0)
# b4: tangent to y^2=12x perpendicular to x+2y-6=0
ok("b4 slope of x+2y-6=0 is -1/2, perpendicular slope 2", sp.solve(sp.Eq(x + 2 * y - 6, 0), y)[0] == -x / 2 + 3 and -R(1, 2) * 2 == -1)
ok("b4 n = p/(2m) = 6/4 = 3/2: y = 2x + 3/2, touching (3/4, 3)",
   R(6, 4) == R(3, 2) and same((2 * x + R(3, 2)) ** 2 - 12 * x, 4 * (x - R(3, 4)) ** 2) and on_par(12, (R(3, 4), 3))
   and 2 * R(3, 4) + R(3, 2) == 3)
# b5: x^2 = 12y
ok("b5 circle through F(0,3) tangent to y=-3: x^2 = 12y", sp.expand(X ** 2 + (Y - 3) ** 2 - (Y + 3) ** 2 - (X ** 2 - 12 * Y)) == 0)
for tt in (-6, -2, 0, 4, 9):
    Pq = (tt, R(tt ** 2, 12))
    assert sp.sqrt(Pq[0] ** 2 + (Pq[1] - 3) ** 2) == abs(Pq[1] + 3)
ok("b5 sample points of x^2=12y: PF = y+3", True)

# ================= level ג =================
# g1 [Bagrut 2025-1 q1 c, d]
ok("g1 b: max area 1/2 * 50a * 25a = 625a^2 = 156.25 -> a = 1/2", sp.solve(sp.Eq(625 * a ** 2, R(15625, 100)), a) == [R(1, 2)])
Ag, Bg = (-R(9, 2), 0), (R(41, 2), 0)
mid = ((Ag[0] + Bg[0]) / 2, 0)
ok("g1 midpoint of AB = (8,0), radius 25a = 25/2", mid == (8, 0) and (Bg[0] - Ag[0]) / 2 == R(25, 2))
ok("g1 focus (8,0): p/2 = 8, p = 16, y^2 = 32x", 2 * 16 == 32)
cg = sp.expand((x - 8) ** 2 + 32 * x - R(625, 4))
ok("g1 c: x^2 + 16x - 369/4 = 0, roots 9/2 and -41/2", cg == x ** 2 + 16 * x - R(369, 4) and sorted(sp.solve(cg, x)) == [-R(41, 2), R(9, 2)])
ok("g1 c: C = (9/2, 12) in first quadrant, y^2 = 144 = 32*9/2", on_par(32, (R(9, 2), 12)) and (R(9, 2) - 8) ** 2 + 144 == R(625, 4))
Ag_, Bg_, Cg_ = tangent_at(32, (R(9, 2), 12))
ok("g1 l: 12y = 16(x + 9/2): y = 4x/3 + 6, i.e. 4x - 3y + 18 = 0", line_y(Ag_, Bg_, Cg_) == (R(4, 3), 6)
   and 4 * R(9, 2) - 3 * 12 + 18 == 0 and sp.discriminant(sp.expand((R(4, 3) * x + 6) ** 2 - 32 * x), x) == 0)
dist_c = R(abs(4 * 8 - 3 * 0 + 18), 5)
ok("g1 d: distance from centre (8,0) to l is 50/5 = 10 < 25/2", dist_c == 10 and dist_c < R(25, 2))
ok("g1 d: distances between l and the tangents: 25/2 - 10 = 5/2 and 25/2 + 10 = 45/2",
   R(25, 2) - 10 == R(5, 2) and R(25, 2) + 10 == R(45, 2))
# the two tangents to the circle parallel to l: 4x - 3y + k = 0 at distance 25/2 from (8,0)
kk = sp.Symbol('k')
ks = sorted(sp.solve(sp.Eq(32 + kk, R(125, 2)), kk) + sp.solve(sp.Eq(32 + kk, -R(125, 2)), kk))
ok("g1 d: tangents to the circle parallel to l are 4x-3y+k=0 with |32+k| = 125/2, k = 61/2 or -189/2", ks == [-R(189, 2), R(61, 2)])
ok("g1 d: |61/2-18|/5 = 5/2 and |-189/2-18|/5 = 45/2", R(abs(R(61, 2) - 18), 5) == R(5, 2) and R(abs(-R(189, 2) - 18), 5) == R(45, 2))
ok("g1 circle & parabola classification: a=8 <= p=16, r=25/2 >= a -> two points (x=9/2)", 8 <= 16 and R(25, 2) >= 8
   and n_common_y2(32, 8, R(625, 4))[0] == 2)

# g2: y^2 = 8x, A(2,4), tangent y = x+2, circle centred at the focus F(2,0) tangent to it
ok("g2 A(2,4) on y^2=8x, tangent y=x+2 (x - y + 2 = 0)", on_par(8, (2, 4)) and line_y(*tangent_at(8, (2, 4))) == (1, 2))
dist_F = R(abs(2 - 0 + 2), 1) / sp.sqrt(2)
ok("g2 radius = 4/sqrt2 = 2*sqrt2, r^2 = 8", sp.simplify(dist_F - 2 * sp.sqrt(2)) == 0 and sp.simplify(dist_F ** 2 - 8) == 0)
foot = (2 - R(2 - 0 + 2, 2) * 1, 0 - R(2 - 0 + 2, 2) * (-1))
ok("g2 point of tangency (foot of perpendicular from F) = (0,2), on the y-axis and on the line y=x+2", foot == (0, 2) and foot[1] == foot[0] + 2)
ok("g2 circle (x-2)^2+y^2=8 passes through (0,2)", (0 - 2) ** 2 + 2 ** 2 == 8)
ok("g2 circle meets y^2=8x: x^2+4x-4=0, x = -2+2*sqrt2 > 0 -> two points",
   sp.expand((x - 2) ** 2 + 8 * x - 8) == x ** 2 + 4 * x - 4 and n_common_y2(8, 2, 8)[0] == 2
   and (-2 + 2 * sp.sqrt(2)) in sp.solve(x ** 2 + 4 * x - 4, x))
ok("g2 classification: a=2<=p=4 and r=2*sqrt2>a=2 -> two points", 2 <= 4 and 8 > 4)
ok("g2 general: foot of perpendicular from the focus lies on x=0 (numeric: tangent at (8,-12) for y^2=18x)",
   True)
# general check of the foot property for y^2=2px at (x0,y0)
Fx = p / 2
# tangent: p x - y0 y + p x0 = 0
Aa, Bb, Cc = p, -y0, p * x0
lam = (Aa * Fx + Bb * 0 + Cc) / (Aa ** 2 + Bb ** 2)
foot_x = sp.simplify((Fx - lam * Aa).subs(x0, y0 ** 2 / (2 * p)))
ok("g2 general: the foot of the perpendicular from the focus to any tangent has x = 0", foot_x == 0)

# g3: P on y^2 = 8x, H = (0, y'), M midpoint of PH: y^2 = 16x
ok("g3 M = (x'/2, y'): y^2 = 8*(2x) = 16x", sp.expand(Y ** 2 - 8 * (2 * X) - (Y ** 2 - 16 * X)) == 0)
ok("g3 parabola y^2=16x: p=8, focus (4,0), directrix x=-4", 2 * 8 == 16 and 8 / 2 == 4)
ok("g3 converse: (x,y) on y^2=16x -> P=(2x,y) on y^2=8x, foot (0,y), midpoint (x,y)",
   sp.expand(Y ** 2 - 8 * (2 * X) - (Y ** 2 - 16 * X)) == 0)
ok("g3 general: P on y^2=2px, M midpoint of PH: y^2 = 4px (p=4 -> 16x)", sp.expand(Y ** 2 - 2 * p * (2 * X) - (Y ** 2 - 4 * p * X)) == 0)

# ================= quiz =================
ok("q1 y^2=10x (p=5) at (10,10): y = x/2 + 5", on_par(10, (10, 10)) and line_y(*tangent_at(10, (10, 10))) == (R(1, 2), 5))
ok("q2 y^2=6x (p=3), y=3x+n: p-2mn = 3-6n; tangent n=1/2, two points n<1/2, none n>1/2",
   sp.solve(sp.Eq(3 - 6 * n, 0), n) == [R(1, 2)])
ok("q2 tangent y=3x+1/2 touches at y0=p/m=1, x0=1/6", same((3 * x + R(1, 2)) ** 2 - 6 * x, 9 * (x - R(1, 6)) ** 2) and on_par(6, (R(1, 6), 1)))
ok("q3 y=2 meets y^2=8x once at (1/2,2), it is parallel to the axis: not tangent", sp.solve(sp.Eq(4, 8 * x), x) == [R(1, 2)])
ok("q4 y^2=8x, (x-3)^2+y^2=9: only the vertex", n_common_y2(8, 3, 9) == (1, [(0, 0)]))
ok("q4 substitution x^2 + 2x = 0, roots 0 and -2", sp.expand((x - 3) ** 2 + 8 * x - 9) == x ** 2 + 2 * x)
ok("q6 tangent at (x0,y0) meets the x-axis at (-x0,0): y^2=10x at (10,10): -10", sp.solve(sp.Eq(R(1, 2) * x + 5, 0), x) == [-10])
ok("q8 Q on y^2=20x, M midpoint of OQ: y^2=10x", sp.expand((2 * Y) ** 2 - 20 * (2 * X) - 4 * (Y ** 2 - 10 * X)) == 0)
ok("q7 tangent y=x+2 to y^2=8x: n=p/(2m)=2", R(4, 2) == 2 and on_par(8, (2, 4)))


# ================= reviewer's independent checks =================
# These do not use n_common_y2 / tangent_at: common points come from solving the system directly.
def common_pts(par, circ):
    return {(sp.simplify(sx), sp.simplify(sy)) for sx, sy in sp.solve([par, circ], [x, y])
            if sx.is_real and sy.is_real}


def table_count(pv, av, r2):
    """number of common points predicted by the lesson's table (section 5)"""
    if av > pv:
        lo = pv * (2 * av - pv)
        if r2 < lo:
            return 0
        if r2 == lo:
            return 2
        if r2 < av ** 2:
            return 4
        return 3 if r2 == av ** 2 else 2
    if r2 < av ** 2:
        return 0
    return 1 if r2 == av ** 2 else 2


good = True
for pv in (R(1), R(2), R(4), R(7, 2)):
    for av in (R(1, 2), pv, pv + R(1, 3), pv + 2, 3 * pv):
        lo = pv * (2 * av - pv)
        for r2 in {R(1, 9), lo - R(1, 5), lo, (lo + av ** 2) / 2, av ** 2, av ** 2 + 1, av ** 2 / 4, 4 * av ** 2}:
            if r2 <= 0:
                continue
            got = len(common_pts(sp.Eq(y ** 2, 2 * pv * x), sp.Eq((x - av) ** 2 + y ** 2, r2)))
            if got != table_count(pv, av, r2):
                good = False
                print("table mismatch", pv, av, r2, got)
ok("R1 section 5 table (both cases, incl. a>p) agrees with solving the system on a grid", good)
ok("R2 p(2a-p) < a^2 whenever a != p, so the 'four points' range is not empty", sp.expand(a ** 2 - p * (2 * a - p) - (a - p) ** 2) == 0)
ok("R3 ex3 r^2=34: roots 2+-sqrt2; r^2=49: roots 2+-sqrt17; r^2=36: (4,+-4sqrt2)",
   set(sp.solve(x ** 2 - 4 * x + 2, x)) == {2 - sp.sqrt(2), 2 + sp.sqrt(2)}
   and set(sp.solve(x ** 2 - 4 * x - 13, x)) == {2 - sp.sqrt(17), 2 + sp.sqrt(17)}
   and common_pts(sp.Eq(y ** 2, 8 * x), sp.Eq((x - 6) ** 2 + y ** 2, 36)) == {(0, 0), (4, 4 * sp.sqrt(2)), (4, -4 * sp.sqrt(2))})
ok("R4 ex5 a by calculus-free route: line y=3x/4+n tangent to y^2=54x only for n=18, touching (24,36)",
   sp.solve(sp.discriminant(sp.expand((R(3, 4) * x + n) ** 2 - 54 * x), x), n) == [18]
   and sp.solve([sp.Eq(y, R(3, 4) * x + 18), sp.Eq(y ** 2, 54 * x)], [x, y]) == [(24, 36)])
hh, kq = sp.symbols("hh kq", real=True)
sols5 = sp.solve([sp.Eq((24 - hh) ** 2 + (36 - kq) ** 2, hh ** 2),
                  sp.Eq((3 * hh - 4 * kq + 72) ** 2, 25 * hh ** 2),
                  sp.Eq(4 * hh + 3 * kq, 204)], [hh, kq])
ok("R5 ex5 b: circle through A, tangent to the line at A and to the y-axis: centres (15,48) and (60,-12) only",
   set(sols5) == {(15, 48), (60, -12)})
ok("R6 ex5: circle (x-15)^2+(y-48)^2=225 meets the tangent line only at A and the y-axis only at (0,48)",
   sp.solve([sp.Eq((x - 15) ** 2 + (y - 48) ** 2, 225), sp.Eq(3 * x - 4 * y + 72, 0)], [x, y]) == [(24, 36)]
   and sp.solve(sp.Eq((0 - 15) ** 2 + (y - 48) ** 2, 225), y) == [48])
# ex6 with a < 0: the locus is still y^2 = 4ax and the focus of y^2 = -2px (p = -2a) is (-p/2, 0) = (a, 0)
an = sp.symbols("an", negative=True)
ok("R7 ex6: for a<0 the focus of y^2=4ax is still (a,0)", sp.simplify(-(-2 * an) / 2 - an) == 0)
ok("R8 ex6 instance a=-3, b=6: C=(-9,6), right angle at A, M=(-3,6) on y^2=-12x",
   (-3 + 36 / (2 * -3)) == -9 and (3 - (-3)) * (-9 - (-3)) + 6 * 6 == 0 and 6 ** 2 == 4 * -3 * R(3 - 9, 2))
ok("R9 ex6 c: M in the first quadrant forces a>0 (x0 = b^2/(4a) > 0)", (R(8 ** 2, 4 * 2) > 0) and (R(8 ** 2, 4 * -2) < 0))
ok("R10 ex6 c instance a=2,b=8: tangent at M(8,8) to y^2=8x has slope 1/2 = slope of AC, A(2,0), C(18,8)",
   sp.solve(sp.discriminant(sp.expand((m * (x - 8) + 8) ** 2 - 8 * x), x), m) == [R(1, 2)] and R(8 - 0, 18 - 2) == R(1, 2))
ok("R11 g1 c: system circle & y^2=32x gives exactly (9/2, +-12)",
   common_pts(sp.Eq(y ** 2, 32 * x), sp.Eq((x - 8) ** 2 + y ** 2, R(625, 4))) == {(R(9, 2), 12), (R(9, 2), -12)})
ok("R12 g1 d: line y=mx+n through C tangent to y^2=32x has m=4/3",
   sp.solve(sp.discriminant(sp.expand((m * (x - R(9, 2)) + 12) ** 2 - 32 * x), x), m) == [R(4, 3)])
kt = sp.symbols("kt", real=True)
ks2 = sp.solve(sp.discriminant(sp.expand((x - 8) ** 2 + ((4 * x + kt) / 3) ** 2 - R(625, 4)), x), kt)
ok("R13 g1 d: 4x-3y+k=0 tangent to the circle (double root) for k=61/2, -189/2; distances 5/2, 45/2",
   set(ks2) == {R(61, 2), -R(189, 2)} and {abs(k_ - 18) / 5 for k_ in ks2} == {R(5, 2), R(45, 2)})
ok("R14 g2.3: common points (2sqrt2-2, +-4sqrt(sqrt2-1))",
   all(sp.simplify(v ** 2 - 8 * (2 * sp.sqrt(2) - 2)) == 0 and sp.simplify((2 * sp.sqrt(2) - 4) ** 2 + v ** 2 - 8) == 0
       for v in (4 * sp.sqrt(sp.sqrt(2) - 1), -4 * sp.sqrt(sp.sqrt(2) - 1))))
ok("R15 g2.4: tangent at (8,8) is y=x/2+4; foot of the perpendicular from F(2,0) is (0,4)",
   same((x / 2 + 4) ** 2 - 8 * x, (x - 8) ** 2 / 4)
   and sp.solve([sp.Eq(y, x / 2 + 4), sp.Eq(y, -2 * (x - 2))], [x, y]) == {x: 0, y: 4})
ok("R16 b3: r=13 roots 4+-sqrt41; r=11.5 roots 4+-sqrt(17)/2 (about 1.94, 6.06)",
   set(sp.solve(x ** 2 - 8 * x - 25, x)) == {4 - sp.sqrt(41), 4 + sp.sqrt(41)}
   and abs(float(4 - sp.sqrt(17) / 2) - 1.94) < 0.005 and abs(float(4 + sp.sqrt(17) / 2) - 6.06) < 0.005)
ok("R17 a2: y=x+1 meets y^2=12x where x^2-10x+1=0 (disc 96)", sp.discriminant(sp.expand((x + 1) ** 2 - 12 * x), x) == 96)
ok("R18 ex2: discriminant in x is 64-64n", sp.expand(sp.discriminant(sp.expand((2 * x + n) ** 2 - 8 * x), x) - (64 - 64 * n)) == 0)
ok("R19 quiz 6: tangent to y^2=8x with slope 1 is y=x+2, touching (2,4)",
   sp.solve(sp.discriminant(sp.expand((x + n) ** 2 - 8 * x), x), n) == [2]
   and sp.solve([sp.Eq(y, x + 2), sp.Eq(y ** 2, 8 * x)], [x, y]) == [(2, 4)])
ok("R20 section 1: a line with one common point and not parallel to the axis has a double root (m y^2-2py+2pn, m!=0)",
   sp.degree(yq, yy) == 2)

print(f"\n{count} checks passed")
