"""Checks for lesson 25 (25-hyperbola-definition.md). Run: python3 -I checks/25-hyperbola-definition.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Derivations are checked as identities; focal distances with the distance formula.
"""
import sympy as sp

x, y = sp.symbols("x y", real=True)
a_, c_ = sp.symbols("a c", positive=True)
R = sp.Rational
S = sp.sqrt
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def dist(p, q):
    return S(sum((u - v) ** 2 for u, v in zip(p, q)))


def eq_hx(a2, b2):
    return x ** 2 / a2 - y ** 2 / b2 - 1


def on_hx(a2, b2, pt):
    return sp.simplify(eq_hx(a2, b2).subs({x: pt[0], y: pt[1]})) == 0


def read(a2, b2):
    a, b = S(a2), S(b2)
    return a, b, S(a2 + b2)


# --- Section 3: the derivation as identities
b2s = c_ ** 2 - a_ ** 2
ok("s3: u^2 - v^2 = 4cx", sp.expand(((x + c_) ** 2 + y ** 2) - ((x - c_) ** 2 + y ** 2) - 4 * c_ * x) == 0)
yy = b2s * (x ** 2 / a_ ** 2 - 1)
u2 = (x + c_) ** 2 + yy
v2 = (x - c_) ** 2 + yy
ok("s3: u^2 = (cx/a + a)^2 on the curve", sp.simplify(u2 - (c_ * x / a_ + a_) ** 2) == 0)
ok("s3: v^2 = (cx/a - a)^2 on the curve", sp.simplify(v2 - (c_ * x / a_ - a_) ** 2) == 0)
ok("s3: first direction, y^2 = b^2(x^2/a^2 - 1)",
   sp.simplify(((c_ * x / a_ + a_) ** 2 - (x + c_) ** 2) - yy) == 0)

# --- Section 5: asymptote gap
aa, bb = sp.symbols("aa bb", positive=True)
gap = bb / aa * x - bb / aa * S(x ** 2 - aa ** 2)
ok("s5: gap identity", sp.simplify(gap - aa * bb / (x + S(x ** 2 - aa ** 2))) == 0)
xs = sp.symbols("xs", positive=True)
ok("s5: gap -> 0", sp.limit(aa * bb / (xs + S(xs ** 2 - aa ** 2)), xs, sp.oo) == 0)
ok("s5: on the curve y^2 < (b/a)^2 x^2", sp.simplify(bb ** 2 * (x ** 2 / aa ** 2 - 1) - bb ** 2 / aa ** 2 * x ** 2) == -bb ** 2)

# --- Section 6 / ex 2,3: focal radii
F1, F2 = (-5, 0), (5, 0)
pt = (5, R(16, 3))
ok("ex2: point on x^2/9 - y^2/16 = 1", on_hx(9, 16, pt))
ok("ex2: PF2 = 16/3", sp.simplify(dist(pt, F2) - R(16, 3)) == 0)
ok("ex2: PF1 = 34/3", sp.simplify(dist(pt, F1) - R(34, 3)) == 0)
ok("ex2: difference 6", abs(float(dist(pt, F1) - dist(pt, F2)) - 6) < 1e-9)
ok("ex2: b^2 = 25 - 9", 25 - 9 == 16)

# --- Example 1
a, b, c = read(16, 9)
ok("ex1a: a,b,c = 4,3,5, asympt 3/4", (a, b, c) == (4, 3, 5) and R(3, 4) == b / a)
a, b, c = read(25, 144)
ok("ex1b: a=5,b=12,c=13, asympt a/b = 5/12", (a, b, c) == (5, 12, 13))
ok("ex1c: 4x^2-y^2=16 -> x^2/4 - y^2/16", sp.simplify((4 * x ** 2 - y ** 2 - 16) / 16 - eq_hx(4, 16)) == 0)
a, b, c = read(4, 16)
ok("ex1c: a=2,b=4,c=2sqrt5, slope 2", (a, b, c) == (2, 4, 2 * S(5)) and b / a == 2)
ok("ex1d: 25y^2-9x^2=225 -> y^2/9 - x^2/25", sp.simplify((25 * y ** 2 - 9 * x ** 2 - 225) / 225 - (y ** 2 / 9 - x ** 2 / 25 - 1)) == 0)
a, b, c = read(9, 25)
ok("ex1d: a=3,b=5,c=sqrt34, slope 3/5", (a, b, c) == (3, 5, S(34)) and R(3, 5) == a / b)

# --- Example 3
ok("ex3: y^2 = 48 at x=6", sp.simplify(16 * (R(36, 9) - 1)) == 48)
p3 = (6, 4 * S(3))
ok("ex3: PF2 = 7, PF1 = 13", sp.simplify(dist(p3, (5, 0)) - 7) == 0 and sp.simplify(dist(p3, (-5, 0)) - 13) == 0)
ok("ex3: formulas cx/a -+ a", R(5, 3) * 6 - 3 == 7 and R(5, 3) * 6 + 3 == 13)

# --- Example 4
a, b, c = 6, 8, 10
ok("ex4: b^2 = 100-36 = 64", 100 - 36 == 64 and a / R(b) * 1 == R(3, 4))
p4 = (16, 6 * S(5))
ok("ex4: point on y^2/36 - x^2/64 = 1", sp.simplify(p4[1] ** 2 / 36 - p4[0] ** 2 / 64 - 1) == 0)
d1 = dist(p4, (0, 10))
d2 = dist(p4, (0, -10))
ok("ex4: distances 10sqrt5 -+ 6", sp.simplify(d1 - (10 * S(5) - 6)) == 0 and sp.simplify(d2 - (10 * S(5) + 6)) == 0)
ok("ex4: difference 12", abs(float(d2 - d1) - 12) < 1e-9)

# --- Example 5
A2 = sp.symbols("A2", positive=True)
sol = sp.solve(sp.Eq(64 / A2 - 27 / (R(9, 16) * A2), 1), A2)
ok("ex5: a^2 = 16", sol == [16])
ok("ex5: point on x^2/16 - y^2/9", on_hx(16, 9, (8, 3 * S(3))))
ok("ex5: c = 5", S(16 + 9) == 5)

# --- Example 6
f = S(x ** 2 - 4)
ok("ex6: y^2 = x^2-4 <-> x^2/4 - y^2/4 = 1", sp.simplify(f ** 2 - (x ** 2 - 4)) == 0)
ok("ex6: c = 2sqrt2", S(8) == 2 * S(2))

# --- a1
for lbl, a2, b2, exp in [("a", 25, 144, (5, 12, 13)), ("b", 36, 64, (6, 8, 10)), ("c", 16, 9, (4, 3, 5))]:
    ok(f"a1{lbl}", read(a2, b2) == exp)
a, b, c = read(1, 8)
ok("a1d: a=1,b=2sqrt2,c=3", (a, b, c) == (1, 2 * S(2), 3))
ok("a1b: slope 4/3", R(8, 6) == R(4, 3))
ok("a1c: y-axis, slope a/b = 4/3", R(4, 3) == R(4, 3))

# --- a2
ok("a2a: 16x^2-9y^2=144 -> x^2/9 - y^2/16", sp.simplify((16 * x ** 2 - 9 * y ** 2 - 144) / 144 - eq_hx(9, 16)) == 0 and read(9, 16) == (3, 4, 5))
ok("a2b: 4y^2-x^2=36 -> y^2/9 - x^2/36", sp.simplify((4 * y ** 2 - x ** 2 - 36) / 36 - (y ** 2 / 9 - x ** 2 / 36 - 1)) == 0)
a, b, c = read(9, 36)
ok("a2b: a=3,b=6,c=3sqrt5", (a, b, c) == (3, 6, 3 * S(5)))
ok("a2c: x^2-4y^2=4 -> x^2/4 - y^2", sp.simplify((x ** 2 - 4 * y ** 2 - 4) / 4 - eq_hx(4, 1)) == 0 and read(4, 1) == (2, 1, S(5)))
ok("a2d: 9x^2-y^2=9 -> x^2 - y^2/9", sp.simplify((9 * x ** 2 - y ** 2 - 9) / 9 - eq_hx(1, 9)) == 0 and read(1, 9) == (1, 3, S(10)))

# --- a3
ok("a3a", 169 - 25 == 144)
ok("a3b", 25 - 9 == 16)
ok("a3c: c=10", read(36, 64)[2] == 10)
ok("a3d", 25 - 16 == 9)

# --- a4
H = lambda pt: sp.simplify(R(pt[0] ** 2, 16) - pt[1] ** 2 / R(9)) == 1
ok("a4: (4,0) on", H((4, 0)))
ok("a4: (5,9/4) on", H((5, R(9, 4))))
ok("a4: (0,3) off", not H((0, 3)))
ok("a4: (-5,-9/4) on", H((-5, -R(9, 4))))
ok("a4: (2,1) off", not H((2, 1)))
ok("a4: x=3 no points", sp.solve(sp.Eq(R(9, 16) - y ** 2 / 9, 1), y) == [])
ok("a4: x=5 gives y=+-9/4", sorted(sp.solve(sp.Eq(R(25, 16) - y ** 2 / 9, 1), y)) == [-R(9, 4), R(9, 4)])
ok("a4: y=0 two points, x=0 none", sorted(sp.solve(sp.Eq(x ** 2 / 16, 1), x)) == [-4, 4] and sp.solve(sp.Eq(-y ** 2 / 9, 1), y) == [])

# --- a5
ok("a5a: 3/5", R(3, 5) == S(9) / S(25))
ok("a5b: a=6,b=8, 6/8=3/4", read(36, 64)[:2] == (6, 8) and R(6, 8) == R(3, 4))
ok("a5c: perpendicular", 1 * -1 == -1)

# --- b1
ok("b1: u^2-v^2 = 20x", sp.expand((x + 5) ** 2 - (x - 5) ** 2 - 20 * x) == 0)
yb = R(9, 16) * x ** 2 - 9
ok("b1: u^2 = (5x/4+4)^2", sp.simplify((x + 5) ** 2 + yb - (R(5, 4) * x + 4) ** 2) == 0)
ok("b1: v^2 = (5x/4-4)^2", sp.simplify((x - 5) ** 2 + yb - (R(5, 4) * x - 4) ** 2) == 0)
ok("b1: from 25x^2/16+10x+16 = x^2+10x+25+y^2", sp.simplify(R(25, 16) * x ** 2 + 16 - x ** 2 - 25 - yb) == 0)

# --- b2
ok("b2: x=8 from 5x/4+4=14", sp.solve(sp.Eq(R(5, 4) * x + 4, 14), x) == [8])
ok("b2: y^2 = 27", 9 * (R(64, 16) - 1) == 27)
p = (8, 3 * S(3))
ok("b2: PF2 = 6, PF1 = 14", sp.simplify(dist(p, (5, 0)) - 6) == 0 and sp.simplify(dist(p, (-5, 0)) - 14) == 0)
ok("b2: min PF2 = c - a = 1 at vertex", R(5, 4) * 4 - 4 == 1 and dist((4, 0), (5, 0)) == 1)

# --- b3
ok("b3: a=2,b=3", 13 - 4 == 9)
ok("b3: area 24 = 4ab", 4 * 6 == 24 and 4 * 2 * 3 == 24)
ok("b3: (2,3) on y = 3x/2, diagonal 2sqrt13", R(3, 2) * 2 == 3 and dist((-2, -3), (2, 3)) == 2 * S(13) == dist((-S(13), 0), (S(13), 0)))

# --- b4
sol = sp.solve(sp.Eq(36 / A2 - 48 / (R(16, 9) * A2), 1), A2)
ok("b4: a^2 = 9", sol == [9])
ok("b4: point on x^2/9 - y^2/16", on_hx(9, 16, (6, 4 * S(3))) and read(9, 16)[2] == 5)

# --- b5
ok("b5: b = 12 from 5/b = 5/12, c = 13", read(25, 144)[2] == 13)
ok("b5: x=12 -> y^2=50", sp.solve(sp.Eq(y ** 2 / 25 - 1, 1), y) == sorted([-5 * S(2), 5 * S(2)], key=lambda t: float(t)) or sorted(sp.solve(sp.Eq(y ** 2 / 25 - 1, 1), y), key=float) == [-5 * S(2), 5 * S(2)])
p = (12, 5 * S(2))
ok("b5: point on curve", sp.simplify(p[1] ** 2 / 25 - p[0] ** 2 / 144 - 1) == 0)
d1 = dist(p, (0, 13)); d2 = dist(p, (0, -13))
ok("b5: distances 13sqrt2 -+ 5", sp.simplify(d1 - (13 * S(2) - 5)) == 0 and sp.simplify(d2 - (13 * S(2) + 5)) == 0 and abs(float(d2 - d1) - 10) < 1e-9)
ok("b5: (13sqrt2-5)^2 = 363-130sqrt2", sp.expand((13 * S(2) - 5) ** 2 - (363 - 130 * S(2))) == 0)

# --- c1
x0, y0 = sp.symbols("x0 y0", real=True)
d1 = (bb * x0 - aa * y0) / S(aa ** 2 + bb ** 2)
d2 = (bb * x0 + aa * y0) / S(aa ** 2 + bb ** 2)
prod = sp.simplify(d1 * d2)
ok("c1: product numerator b^2x0^2 - a^2y0^2", sp.simplify(prod - (bb ** 2 * x0 ** 2 - aa ** 2 * y0 ** 2) / (aa ** 2 + bb ** 2)) == 0)
y0s = sp.solve(sp.Eq(x0 ** 2 / aa ** 2 - y0 ** 2 / bb ** 2, 1), y0 ** 2) if False else None
ok("c1: on curve gives a^2 b^2", sp.simplify((bb ** 2 * x0 ** 2 - aa ** 2 * y0 ** 2).subs(y0, bb * S(x0 ** 2 / aa ** 2 - 1)) - aa ** 2 * bb ** 2) == 0)
ok("c1c: d1=6/5, d2=24/5, product 144/25", (15 - 9) / R(5) == R(6, 5) and (15 + 9) / R(5) == R(24, 5) and R(6, 5) * R(24, 5) == R(144, 25) == R(16 * 9, 25))

# --- c2
ok("c2: 100-36 = 64, product 32, area 16", (100 - 36) / 2 == 32 and 32 / 2 == 16)
xc = sp.symbols("xc", positive=True)
ok("c2: x^2 = 369/25", sp.solve(sp.Eq(R(25, 9) * xc ** 2 - 9, 32), xc) == [3 * S(41) / 5])
ok("c2: y^2 = 256/25", sp.simplify(16 * (R(369, 25) / 9 - 1)) == R(256, 25))
p = (3 * S(41) / 5, R(16, 5))
ok("c2: point on x^2/9 - y^2/16", on_hx(9, 16, p))
d1 = dist(p, (-5, 0)); d2 = dist(p, (5, 0))
ok("c2: PF = sqrt41 -+ 3", sp.simplify(d1 - (S(41) + 3)) == 0 and sp.simplify(d2 - (S(41) - 3)) == 0)
ok("c2: sum of squares 100", abs(float(d1 ** 2 + d2 ** 2) - 100) < 1e-9)
ok("c2: area 1/2*10*16/5 = 16", R(1, 2) * 10 * R(16, 5) == 16)

# --- c3
xs = sp.symbols("xs", positive=True)
gx = R(3, 4) * (xs - S(xs ** 2 - 16))
ok("c3: g identity", sp.simplify(gx - 12 / (xs + S(xs ** 2 - 16))) == 0)
g20 = 12 / (20 + S(384))
ok("c3: g(20) ~ 0.303", abs(float(g20) - 0.303) < 0.0005)
ok("c3: f^2 -> hyperbola", sp.simplify((R(3, 4) * S(x ** 2 - 16)) ** 2 / 9 - (x ** 2 / 16 - 1)) == 0)

# --- quiz
ok("q2: a=8,b=6,c=10, slope 3/4", read(64, 36) == (8, 6, 10))
ok("q3: a=12,c=13,b=5", 169 - 144 == 25)
ok("q4: foci distance 6", dist((-3, 0), (3, 0)) == 6)
ok("q5: PF2 = 8.5, PF1 = 16.5", R(5, 4) * 10 - 4 == R(17, 2) and R(5, 4) * 10 + 4 == R(33, 2))
ok("q5: y^2 = 9*84/16", 9 * (R(100, 16) - 1) == R(9 * 84, 16))
ok("q6: 9x^2-16y^2=144 -> x^2/16 - y^2/9", sp.simplify((9 * x ** 2 - 16 * y ** 2 - 144) / 144 - eq_hx(16, 9)) == 0)
ok("q7: a=2,b=3,c=sqrt13, slope 2/3", read(4, 9) == (2, 3, S(13)))

# --- reviewer additions: independent checks straight from the definition
def focal_diff(pt, f1, f2):
    return abs(float(dist(pt, f1) - dist(pt, f2)))


def slope_at_infinity(expr_y):
    t = sp.symbols("t", positive=True)
    return sp.limit(expr_y.subs(x, t) / t, t, sp.oo)


# equations written from foci + difference: a point of the answer really has that difference
for lbl, f1, f2, two_a, pt in [
    ("ex2", (-5, 0), (5, 0), 6, (6, 4 * S(3))),
    ("a3a", (-13, 0), (13, 0), 10, (10, 12 * S(3))),            # x^2/25 - y^2/144 = 1
    ("a3b", (0, -5), (0, 5), 6, (4, 3 * S(2))),                 # y^2/9 - x^2/16 = 1
    ("a3d", (0, -5), (0, 5), 8, (3, 4 * S(2))),                 # y^2/16 - x^2/9 = 1
    ("b3", (-S(13), 0), (S(13), 0), 4, (4, 3 * S(3))),          # x^2/4 - y^2/9 = 1
    ("q3", (0, -13), (0, 13), 24, (5, 12 * S(2))),              # y^2/144 - x^2/25 = 1
]:
    ok(f"rev {lbl}: |PF1-PF2| = {two_a} at a point of the answer", abs(focal_diff(pt, f1, f2) - two_a) < 1e-9)
ok("rev a3a/a3b/a3d/b3/q3: the sample points are on the stated curves",
   on_hx(25, 144, (10, 12 * S(3))) and sp.simplify((3 * S(2)) ** 2 / 9 - R(16, 16) - 1) == 0
   and sp.simplify((4 * S(2)) ** 2 / 16 - R(9, 9) - 1) == 0 and on_hx(4, 9, (4, 3 * S(3)))
   and sp.simplify((12 * S(2)) ** 2 / 144 - R(25, 25) - 1) == 0)

# asymptote slopes as limits of y/x on the upper half of each curve
for lbl, yexpr, m in [
    ("ex1a", R(3, 4) * S(x ** 2 - 16), R(3, 4)),
    ("ex1b", 5 * S(1 + x ** 2 / 144), R(5, 12)),
    ("ex1c", S(4 * x ** 2 - 16), 2),
    ("ex1d", 3 * S(1 + x ** 2 / 25), R(3, 5)),
    ("ex2", R(4, 3) * S(x ** 2 - 9), R(4, 3)),
    ("ex4/a5b", 6 * S(1 + x ** 2 / 64), R(3, 4)),
    ("a1a", R(12, 5) * S(x ** 2 - 25), R(12, 5)),
    ("a1b", R(8, 6) * S(x ** 2 - 36), R(4, 3)),
    ("a1c", 4 * S(1 + x ** 2 / 9), R(4, 3)),
    ("a1d", S(8) * S(x ** 2 - 1), 2 * S(2)),
    ("a5a", R(3, 5) * S(x ** 2 - 25), R(3, 5)),
    ("a5c", S(x ** 2 - 9), 1),
    ("b3", R(3, 2) * S(x ** 2 - 4), R(3, 2)),
    ("b5", 5 * S(1 + x ** 2 / 144), R(5, 12)),
    ("q2", R(6, 8) * S(x ** 2 - 64), R(3, 4)),
    ("q6", S((9 * x ** 2 - 144) / 16), R(3, 4)),
    ("q7", 2 * S(1 + x ** 2 / 9), R(2, 3)),
]:
    ok(f"rev {lbl}: asymptote slope {m}", sp.simplify(slope_at_infinity(yexpr) - m) == 0)

# section 1 / quiz 4: 2a = 2c gives the rays, 2a > 2c gives nothing
ok("rev q4: on the ray x>=3 the difference is exactly 6", abs(focal_diff((7, 0), (-3, 0), (3, 0)) - 6) < 1e-12
   and abs(focal_diff((3, 0), (-3, 0), (3, 0)) - 6) < 1e-12)
ok("rev q4: off the line the difference is below 6", focal_diff((7, 2), (-3, 0), (3, 0)) < 6
   and focal_diff((1, 0), (-3, 0), (3, 0)) < 6)

# section 6 on the left branch (general formulas, numeric instance a=3, c=5)
pl = (-6, 4 * S(3))
ok("rev s6: left branch PF1 = -cx/a - a = 7, PF2 = -cx/a + a = 13",
   sp.simplify(dist(pl, (-5, 0)) - 7) == 0 and sp.simplify(dist(pl, (5, 0)) - 13) == 0)

# c1: distances through the foot of the perpendicular, not through the formula
def dist_to_line_through_origin(pt, direction):
    px, py = pt
    dx, dy = direction
    t = (px * dx + py * dy) / R(dx * dx + dy * dy)
    return dist(pt, (t * dx, t * dy))


pc = (5, R(9, 4))
ok("rev c1: d1 = 6/5 and d2 = 24/5 by perpendicular foot",
   sp.simplify(dist_to_line_through_origin(pc, (4, 3)) - R(6, 5)) == 0
   and sp.simplify(dist_to_line_through_origin(pc, (4, -3)) - R(24, 5)) == 0)
ok("rev c1: product constant at a second point (8, 3sqrt3)",
   sp.simplify(dist_to_line_through_origin((8, 3 * S(3)), (4, 3)) * dist_to_line_through_origin((8, 3 * S(3)), (4, -3)) - R(144, 25)) == 0)

# c2: the angle at P really is a right angle, at all four points, and the product is 32
for sx in (1, -1):
    for sy in (1, -1):
        P = (sx * 3 * S(41) / 5, sy * R(16, 5))
        dot = (-5 - P[0]) * (5 - P[0]) + P[1] ** 2
        ok(f"rev c2: right angle and product 32 at ({sx},{sy})",
           sp.simplify(dot) == 0 and on_hx(9, 16, P) and sp.simplify(dist(P, (-5, 0)) * dist(P, (5, 0)) - 32) == 0)

# c3: g is decreasing on x > 4
ok("rev c3: g' < 0 at sample points", all(float(sp.diff(gx, xs).subs(xs, v)) < 0 for v in (5, 20, 300)))

# ex6: the graph y = sqrt(x^2-4) has y >= 0 and lies on x^2/4 - y^2/4 = 1 on both branches
ok("rev ex6: points on both branches", all(on_hx(4, 4, (v, S(v * v - 4))) for v in (3, -3, 2, -5)))

# q5: y = +-(3/2)sqrt21
ok("rev q5: y = 3sqrt21/2", sp.simplify(S(9 * R(84, 16)) - R(3, 2) * S(21)) == 0 and on_hx(16, 9, (10, R(3, 2) * S(21))))

print(f"\n{count} checks passed")
