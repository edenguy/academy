"""Checks for lesson 24 (24-ellipse-positions-loci.md). Run: python3 -I 24-ellipse-positions-loci.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Counting of common points is done twice: by the elimination formula of section 3 and by
solving the system directly with sympy. Loci are checked by an identity or by sample points.
"""
import sympy as sp

x, y, m, k, p, r, a, b, c = sp.symbols("x y m k p r a b c", real=True)
R = sp.Rational
S = sp.sqrt
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def zero(e):
    return sp.simplify(e) == 0


def on_ell(P, A2, B2):
    return zero(sp.sympify(P[0]) ** 2 / A2 + sp.sympify(P[1]) ** 2 / B2 - 1)


def line_pts(A2, B2, mm, kk):
    """Common points of x^2/A2 + y^2/B2 = 1 and y = mm*x + kk (direct solve)."""
    sols = sp.solve([x ** 2 / A2 + y ** 2 / B2 - 1, y - (mm * x + kk)], [x, y], dict=True)
    return {(sp.nsimplify(s[x]), sp.nsimplify(s[y])) for s in sols
            if sp.im(s[x]) == 0 and sp.im(s[y]) == 0}


def circ_count_direct(A2, B2, pp, r2):
    """Number of common points of the ellipse and the circle (x-pp)^2+y^2=r2, solved directly."""
    sols = sp.solve([x ** 2 / A2 + y ** 2 / B2 - 1, (x - pp) ** 2 + y ** 2 - r2], [x, y], dict=True)
    pts = {(sp.nsimplify(sp.simplify(s[x])), sp.nsimplify(sp.simplify(s[y])))
           for s in sols if sp.im(sp.N(s[x])) == 0 and sp.im(sp.N(s[y])) == 0}
    return len(pts)


def circ_count_formula(A2, B2, pp, r2):
    """Section 3: c^2 x^2 - 2 A2 p x + A2 (p^2 + B2 - r2) = 0, keep roots with |x| <= a."""
    c2 = A2 - B2
    roots = sp.solve(c2 * x ** 2 - 2 * A2 * pp * x + A2 * (pp ** 2 + B2 - r2), x)
    roots = {sp.simplify(z) for z in roots if sp.im(sp.N(z)) == 0}
    a_ = S(A2)
    n = 0
    for z in roots:
        if abs(sp.N(z)) < sp.N(a_) - 1e-12:
            n += 2
        elif abs(abs(sp.N(z)) - sp.N(a_)) < 1e-12:
            n += 1
    return n


# ============================================================ Explanation
# section 1: substituting y = mx + k into b^2 x^2 + a^2 y^2 = a^2 b^2
quad = sp.expand(b ** 2 * x ** 2 + a ** 2 * (m * x + k) ** 2 - a ** 2 * b ** 2)
A_ = sp.Poly(quad, x).coeff_monomial(x ** 2)
B_ = sp.Poly(quad, x).coeff_monomial(x)
C_ = sp.Poly(quad, x).coeff_monomial(1)
ok("expl 1: leading coefficient is b^2 + a^2 m^2", zero(A_ - (b ** 2 + a ** 2 * m ** 2)))
ok("expl 1: middle coefficient is 2 a^2 m k", zero(B_ - 2 * a ** 2 * m * k))
ok("expl 1: constant term is a^2 (k^2 - b^2)", zero(C_ - a ** 2 * (k ** 2 - b ** 2)))
ok("expl 1: (Delta/4) = a^2 b^2 (a^2 m^2 + b^2 - k^2)",
   zero((B_ / 2) ** 2 - A_ * C_ - a ** 2 * b ** 2 * (a ** 2 * m ** 2 + b ** 2 - k ** 2)))
ok("expl 1: for a = b = r it is the circle condition k^2 = r^2 (1 + m^2)",
   zero((a ** 2 * m ** 2 + b ** 2 - k ** 2).subs({a: r, b: r}) - (r ** 2 * (1 + m ** 2) - k ** 2)))

# section 2: tangent at (x0, y0): x0 x / a^2 + y0 y / b^2 = 1; identity used in the proof
x0, y0 = sp.symbols("x0 y0", real=True)
ident = (x - x0) ** 2 / a ** 2 + (y - y0) ** 2 / b ** 2 - (
    (x ** 2 / a ** 2 + y ** 2 / b ** 2 - 1) - 2 * (x0 * x / a ** 2 + y0 * y / b ** 2 - 1)
    + (x0 ** 2 / a ** 2 + y0 ** 2 / b ** 2 - 1))
ok("expl 2: (x-x0)^2/a^2+(y-y0)^2/b^2 = E(x,y) - 2 L(x,y) + E(x0,y0) (E=ellipse side minus 1, L=line side minus 1)",
   zero(ident))
# the slope form of the same tangent has k^2 = a^2 m^2 + b^2 (for y0 != 0): m = -b^2 x0/(a^2 y0), k = b^2/y0
m_t = -b ** 2 * x0 / (a ** 2 * y0)
k_t = b ** 2 / y0
cond = sp.simplify((k_t ** 2 - (a ** 2 * m_t ** 2 + b ** 2)).subs(y0 ** 2, b ** 2 * (1 - x0 ** 2 / a ** 2)))
ok("expl 2: the tangent at (x0,y0) satisfies k^2 = a^2 m^2 + b^2", zero(sp.expand(cond)))

# section 3: elimination of y^2 for a circle centred (p, 0)
elim = sp.expand((x - p) ** 2 + (b ** 2 - b ** 2 * x ** 2 / a ** 2) - r ** 2)
target = (a ** 2 - b ** 2) / a ** 2 * x ** 2 - 2 * p * x + p ** 2 + b ** 2 - r ** 2
ok("expl 3: elimination gives (c^2/a^2) x^2 - 2 p x + p^2 + b^2 - r^2 = 0", zero(elim.subs(x ** 2, x ** 2) - sp.expand(target)))
# circle centred at a focus (p = c): roots x = a(a - r)/c and a(a + r)/c
c_ = sp.symbols("c_", positive=True)
a_, b_, r_ = sp.symbols("a_ b_ r_", positive=True)
quad_f = sp.expand(c_ ** 2 * x ** 2 - 2 * a_ ** 2 * c_ * x + a_ ** 2 * (c_ ** 2 + (a_ ** 2 - c_ ** 2) - r_ ** 2))
rootsf = {sp.simplify(z) for z in sp.solve(quad_f, x)}
ok("expl 3: circle centred at a focus: roots a(a-r)/c and a(a+r)/c",
   rootsf == {sp.simplify(a_ * (a_ - r_) / c_), sp.simplify(a_ * (a_ + r_) / c_)})
ok("expl 3: a(a+r)/c > a since a + r > c (numeric sample a=5,c=3,r=1)", R(5 * 6, 3) > 5)
# focal distance PF2 = a - (c/a) x lies between a-c and a+c: sample ellipse x^2/25+y^2/16
Pt = (R(3), R(16, 5))
ok("expl 3: sample point on x^2/25+y^2/16=1", on_ell(Pt, 25, 16))
ok("expl 3: PF2 = a - (c/a)x for F2(3,0) at that point", S((Pt[0] - 3) ** 2 + Pt[1] ** 2) == 5 - R(3, 5) * Pt[0])

# section 3: concentric circle x^2 + y^2 = r^2 against x^2/a^2 + y^2/b^2 = 1 (a=4, b=3) -- see exercise A3
# section 4: stretch locus  (x, y) -> (x, k y): circle x^2+y^2=a^2  ->  x^2/a^2 + y^2/(k a)^2 = 1
ok("expl 4: stretch of x^2+y^2=a^2 by k gives x^2/a^2 + y^2/(k^2 a^2) = 1",
   zero((x ** 2 + (y / k) ** 2 - a ** 2) / a ** 2 - (x ** 2 / a ** 2 + y ** 2 / (k ** 2 * a ** 2) - 1)))

# ============================================================ Solved examples
# Ex 1 [original]: x^2/16 + y^2/9 = 1, line y = x + k;  a^2 m^2 + b^2 = 25
A2, B2 = 16, 9
ok("ex1: threshold k^2 < a^2 m^2 + b^2 = 25", A2 * 1 + B2 == 25)
P1 = line_pts(A2, B2, 1, 3)
ok("ex1: k=3 two common points (0,3) and (-96/25,-21/25)", P1 == {(0, 3), (R(-96, 25), R(-21, 25))})
ok("ex1: both k=3 points on the ellipse", all(on_ell(P, A2, B2) for P in P1))
ok("ex1: k=5 one common point (-16/5, 9/5)", line_pts(A2, B2, 1, 5) == {(R(-16, 5), R(9, 5))})
ok("ex1: k=-5 one common point (16/5, -9/5)", line_pts(A2, B2, 1, -5) == {(R(16, 5), R(-9, 5))})
ok("ex1: k=6 no common points", line_pts(A2, B2, 1, 6) == set())
ok("ex1: k=6 discriminant 192^2 - 4*25*432 < 0", 192 ** 2 - 4 * 25 * 432 < 0)
ok("ex1: k=0 two points (+-12/5, +-12/5)", len(line_pts(A2, B2, 1, 0)) == 2)

# Ex 2 [original]: x^2/25 + y^2/9 = 1, line through F2(4,0) with slope 3/4
A2, B2 = 25, 9
ok("ex2: c = 4", S(A2 - B2) == 4)
P2 = line_pts(A2, B2, R(3, 4), -3)
ok("ex2: points (0,-3) and (200/41, 27/41)", P2 == {(0, -3), (R(200, 41), R(27, 41))})
ok("ex2: line passes through (4,0)", R(3, 4) * 4 - 3 == 0)
(Pa, Pb) = sorted(P2)
ok("ex2: chord length 250/41", sp.simplify(S((Pa[0] - Pb[0]) ** 2 + (Pa[1] - Pb[1]) ** 2) - R(250, 41)) == 0)
ok("ex2: check by focal distances: (5 - 4*0/5) + (5 - 4*(200/41)/5) = 250/41",
   (5 - R(4, 5) * 0) + (5 - R(4, 5) * R(200, 41)) == R(250, 41))
ok("ex2: 369 x^2 - 1800 x = 0 is the substituted equation",
   sp.expand(9 * x ** 2 + 25 * R(9, 16) * (x - 4) ** 2 - 225) * 16 == sp.expand(369 * x ** 2 - 1800 * x))

# Ex 3 [syllabus, App. 2 ex. 16]: 2x^2 + 4y^2 = 16, (x-2)^2 + y^2 = m^2
A2, B2 = 8, 4
ok("ex3: 2x^2+4y^2=16 is x^2/8 + y^2/4 = 1", zero(R(1, 16) * (2 * x ** 2 + 4 * y ** 2) - (x ** 2 / 8 + y ** 2 / 4)))
ok("ex3: c^2 = 4 so (2,0) is a focus", A2 - B2 == 4)
ok("ex3: elimination: x^2/2 - 4x + 8 = m^2", zero(sp.expand((x - 2) ** 2 + 4 - x ** 2 / 2) - (x ** 2 / 2 - 4 * x + 8)))
ok("ex3: (x-4)^2 = 2 m^2 equivalent", zero(2 * (x ** 2 / 2 - 4 * x + 8 - k) - ((x - 4) ** 2 - 2 * k)))
lo, hi = 2 * S(2) - 2, 2 * S(2) + 2
samples = {"m=0": 0, "m=1/2": R(1, 2), "|m|=2sqrt2-2": lo, "m=1": 1, "m=2": 2, "m=4": 4, "|m|=2sqrt2+2": hi, "m=5": 5}
expected = {"m=0": 0, "m=1/2": 0, "|m|=2sqrt2-2": 1, "m=1": 2, "m=2": 2, "m=4": 2, "|m|=2sqrt2+2": 1, "m=5": 0}
for name, mv in samples.items():
    r2 = sp.simplify(mv ** 2)
    cf = circ_count_formula(A2, B2, 2, r2) if mv != 0 else 0
    cd = circ_count_direct(A2, B2, 2, r2) if mv != 0 else 0
    ok(f"ex3: {name}: formula count {cf}, direct count {cd}, expected {expected[name]}",
       cf == expected[name] and cd == expected[name])
ok("ex3: m=0 circle is the point (2,0), not on the ellipse", not on_ell((2, 0), 8, 4))
ok("ex3: PF2 range a-c .. a+c = 2sqrt2-2 .. 2sqrt2+2", zero(S(8) - 2 - lo) and zero(S(8) + 2 - hi))
ok("ex3: tangent points x = 2sqrt2 and x = -2sqrt2 on the x-axis",
   zero(4 - S(2) * lo - 2 * S(2)) and zero(4 - S(2) * hi + 2 * S(2)))

# Ex 4 [syllabus, App. 2 ex. 17 a]: M(m, n), A = (0, n+6), r^2 = m^2 + 36, OM = r/2
mm_, nn_ = sp.symbols("mm_ nn_", real=True)
ok("ex4: 4(m^2+n^2) = m^2 + 36  <=>  3m^2 + 4n^2 = 36",
   zero(sp.expand(4 * (mm_ ** 2 + nn_ ** 2) - (mm_ ** 2 + 36)) - (3 * mm_ ** 2 + 4 * nn_ ** 2 - 36)))
ok("ex4: 3x^2+4y^2=36 is x^2/12 + y^2/9 = 1", zero((3 * x ** 2 + 4 * y ** 2 - 36) / 36 - (x ** 2 / 12 + y ** 2 / 9 - 1)))
# converse on a sample point of the ellipse, e.g. (2, 2.5)? use (0,3): circle centre M(0,3), r^2=36, A=(0,9)
for (mv, nv) in [(0, 3), (-2 * S(3), 0), (2, S(6))]:
    if zero(3 * mv ** 2 + 4 * nv ** 2 - 36):
        r2 = mv ** 2 + 36
        Ay = nv + 6
        ok(f"ex4: converse at M=({mv},{nv}): A=(0,{Ay}) on circle, Ay>0, OM = r/2",
           zero((0 - mv) ** 2 + (Ay - nv) ** 2 - r2) and Ay > 0 and zero(4 * (mv ** 2 + nv ** 2) - r2))
ok("ex4: on the ellipse n >= -3 so n + 6 >= 3 > 0 (A positive) and n - 6 <= -3 < 0", -3 + 6 > 0 and 3 - 6 < 0)

# Ex 5 [Bagrut 2025 summer A, Q1 a-b given, c]
dist_line = sp.Abs(3 * 1 - 1 * 0) / S(1 ** 2 + 1 ** 2)
ok("ex5 (given): circle I (x-3)^2+y^2=9-t; distance from (3,0) to y=x is 3/sqrt2, squared 9/2",
   zero(dist_line - 3 / S(2)) and sp.simplify(dist_line ** 2) == R(9, 2))
t_ = sp.symbols("t_")
ok("ex5 (given): tangency r^2 = 9/2 gives t = 9/2", sp.solve(sp.Eq(9 - t_, R(9, 2)), t_) == [R(9, 2)])
xA, yA = sp.symbols("xA yA", real=True)
ok("ex5: PO^2 = x^2 + yA^2 and (AB/2)^2 = xA^2, so AB = 2 PO gives x^2 + yA^2 = xA^2",
   zero(sp.expand((x ** 2 + yA ** 2) - xA ** 2) - (x ** 2 + yA ** 2 - xA ** 2)))
ok("ex5: with xA^2 + yA^2 = 9/2: x^2 + 2 y^2 = 9/2",
   zero(sp.expand((x ** 2 + y ** 2) - (R(9, 2) - y ** 2)) - (x ** 2 + 2 * y ** 2 - R(9, 2))))
ok("ex5: x^2+2y^2=9/2 is x^2/(9/2) + y^2/(9/4) = 1", zero((x ** 2 + 2 * y ** 2 - R(9, 2)) * R(2, 9) - (x ** 2 / R(9, 2) + y ** 2 / R(9, 4) - 1)))
ok("ex5: coverage: x^2 = 9/2 - 2y^2 >= 0 exactly when |y| <= 3/2", sp.solve(R(9, 2) - 2 * y ** 2 >= 0, y).as_set() == sp.Interval(-R(3, 2), R(3, 2)))
ok("ex5: |yA| <= 3/2 < sqrt(9/2), so xA != 0 (A and B are two points)", R(3, 2) < S(R(9, 2)))
for (px, py) in [(S(R(9, 2)), 0), (0, R(3, 2)), (1, sp.sqrt(R(7, 4)))]:
    if on_ell((px, py), R(9, 2), R(9, 4)):
        xa = S(R(9, 2) - py ** 2)
        ok(f"ex5: converse at P=({px},{py}): A=({xa},{py}), B=(-{xa},{py}), AB = 2 PO, P on AB",
           zero(2 * xa - 2 * S(px ** 2 + py ** 2)) and abs(sp.N(px)) <= sp.N(xa) + 1e-12 and zero(xa ** 2 + py ** 2 - R(9, 2)))

# Ex 6 [Bagrut 2023 winter, Q1 c-d]; b^2 = 4.5, a^2 = 9
c2 = 9 - R(9, 2)
ok("ex6: c = 3/sqrt2, F1 = (-3/sqrt2, 0)", zero(S(c2) - 3 / S(2)))
ok("ex6 (given from b): circle centre F1, radius 2a = 6", 2 * S(9) == 6)
ok("ex6 (given from c, solved in lesson 27): shift right by 3/sqrt2 gives x^2 + y^2 = 36",
   zero(sp.expand((x - 3 / S(2) + 3 / S(2)) ** 2 + y ** 2 - 36) - (x ** 2 + y ** 2 - 36)))
ok("ex6 (given from c, solved in lesson 27): y' = (2/3)y gives x^2/36 + y'^2/16 = 1",
   zero((x ** 2 + (R(3, 2) * y) ** 2 - 36) / 36 - (x ** 2 / 36 + y ** 2 / 16 - 1)))
ok("ex6: x-axis intersections (+-6, 0)", on_ell((6, 0), 36, 16) and on_ell((-6, 0), 36, 16))
ok("ex6: area 6|y| <= 6*4 = 24, attained at (0, +-4)", 6 * 4 == 24 and on_ell((0, 4), 36, 16))

# ============================================================ Exercises
# A1: x^2/8 + y^2/2 = 1, y = x/2 + k; a^2 m^2 + b^2 = 2 + 2 = 4
ok("A1: threshold k^2 < 8*(1/4) + 2 = 4", 8 * R(1, 4) + 2 == 4)
ok("A1: k=1 two points x = -1 +- sqrt3", {pt[0] for pt in line_pts(8, 2, R(1, 2), 1)} == {-1 + S(3), -1 - S(3)})
ok("A1: k=2 one point (-2,1)", line_pts(8, 2, R(1, 2), 2) == {(-2, 1)})
ok("A1: k=3 no points (discriminant 36-56<0)", line_pts(8, 2, R(1, 2), 3) == set() and 36 - 56 < 0)

# A2: tangent at (3, 12/5) to x^2/25 + y^2/9 = 1
ok("A2: (3,12/5) on the ellipse", on_ell((3, R(12, 5)), 25, 9))
ok("A2: tangent 3x/25 + (12/5)y/9 = 1 is 9x + 20y = 75", zero(75 * (3 * x / 25 + R(12, 5) * y / 9 - 1) - (9 * x + 20 * y - 75)))
ok("A2: slope -9/20, k = 15/4: k^2 = 225/16 = 25*81/400 + 9",
   R(15, 4) ** 2 == 25 * R(9, 20) ** 2 + 9 and R(225, 16) == R(15, 4) ** 2)
ok("A2: line_pts of y = -9x/20 + 15/4 is the single point (3,12/5)", line_pts(25, 9, -R(9, 20), R(15, 4)) == {(3, R(12, 5))})
ok("A2: tangent at (5,0) is x=5; at (0,3) is y=3 (formula)", zero(5 * x / 25 + 0 - 1 - (x / 5 - 1)) and zero(0 + 3 * y / 9 - 1 - (y / 3 - 1)))

# A3: x^2/16 + y^2/9 = 1 with x^2 + y^2 = r^2 (circle centred at the origin, p = 0)
for rv, n in [(2, 0), (3, 2), (R(7, 2), 4), (4, 2), (5, 0)]:
    ok(f"A3: r={rv}: {n} points", circ_count_formula(16, 9, 0, rv ** 2) == n and circ_count_direct(16, 9, 0, rv ** 2) == n)
ok("A3: r=7/2: x^2 = 52/7, y^2 = 9 - 9*(52/7)/16 > 0", R(52, 7) < 16 and 9 - 9 * R(52, 7) / 16 > 0)
ok("A3: x^2 = 52/7 from 7x^2/16 = 13/4", R(7, 16) * R(52, 7) == R(13, 4))

# A4: x^2/25 + y^2/9 = 1 and x^2 + y^2 = 17
sol = sp.solve([x ** 2 / 25 + y ** 2 / 9 - 1, x ** 2 + y ** 2 - 17], [x, y], dict=True)
want = {(sx * 5 / S(2), sy * 3 / S(2)) for sx in (1, -1) for sy in (1, -1)}
want = {(sp.simplify(5 * sx / S(2)), sp.simplify(3 * sy / S(2))) for sx in (1, -1) for sy in (1, -1)}
got = {(sp.simplify(s_[x]), sp.simplify(s_[y])) for s_ in sol}
ok("A4: four points (+-5/sqrt2, +-3/sqrt2)", len(sol) == 4 and all(any(zero(g[0] - w[0]) and zero(g[1] - w[1]) for w in want) for g in got))
ok("A4: x^2 = 25/2, y^2 = 9/2 satisfy both equations",
   R(25, 2) / 25 + R(9, 2) / 9 == 1 and R(25, 2) + R(9, 2) == 17)

# A5: P = (x_Q, y_Q/2), Q on x^2 + y^2 = 36
ok("A5: x^2 + 4y^2 = 36 is x^2/36 + y^2/9 = 1", zero((x ** 2 + 4 * y ** 2 - 36) / 36 - (x ** 2 / 36 + y ** 2 / 9 - 1)))

# B1: x^2/9 + y^2/4 = 1, y = m x + 5
ok("B1: condition 25 < 9 m^2 + 4  <=>  m^2 > 7/3", R(25 - 4, 9) == R(7, 3))
mt = S(21) / 3
ok("B1: m = sqrt21/3 gives tangency", zero(25 - (9 * mt ** 2 + 4)))
ok("B1: m=2 (>sqrt21/3 ~1.53) two points", len(line_pts(9, 4, 2, 5)) == 2)
ok("B1: m=1 (<1.53) no points", len(line_pts(9, 4, 1, 5)) == 0)
ok("B1: m=sqrt21/3 one point", len(line_pts(9, 4, mt, 5)) == 1)

# B2: tangents from (0,4) to x^2/16 + y^2/4 = 1
ok("B2: k^2 = 16 = 16 m^2 + 4 gives m^2 = 3/4", sp.solve(16 - (16 * m ** 2 + 4), m) == [-S(3) / 2, S(3) / 2])
for mv, (tx, ty) in [(S(3) / 2, (-2 * S(3), 1)), (-S(3) / 2, (2 * S(3), 1))]:
    ok(f"B2: m={mv}: one common point ({tx},{ty})",
       {(sp.simplify(q[0]), sp.simplify(q[1])) for q in line_pts(16, 4, mv, 4)} == {(sp.simplify(tx), ty)})
    ok(f"B2: m={mv}: point of tangency on the ellipse and on the line", on_ell((tx, ty), 16, 4) and zero(ty - (mv * tx + 4)))
ok("B2: tangent at (-2sqrt3, 1): y = (sqrt3/2) x + 4", zero((-2 * S(3) * x / 16 + y / 4 - 1) * 4 - (y - S(3) / 2 * x - 4)))

# B3: x^2/16 + y^2/4 = 1, circle centre (2,0)
ok("B3: c^2 = 12, equation 3x^2 - 16x + 32 - 4r^2 = 0 (divided by 4)",
   zero(sp.expand(12 * x ** 2 - 2 * 16 * 2 * x + 16 * (4 + 4 - r ** 2)) - 4 * (3 * x ** 2 - 16 * x + 32 - 4 * r ** 2)))
ok("B3: d^2 = 3x^2/4 - 4x + 8, min at x = 8/3 is 8/3, at x=4 is 4, at x=-4 is 36",
   zero(sp.expand((x - 2) ** 2 + 4 - x ** 2 / 4) - (R(3, 4) * x ** 2 - 4 * x + 8)) and
   (R(3, 4) * R(8, 3) ** 2 - 4 * R(8, 3) + 8) == R(8, 3) and
   (R(3, 4) * 16 - 16 + 8) == 4 and (R(3, 4) * 16 + 16 + 8) == 36)
B3 = [(sp.Integer(1), 0), (S(R(8, 3)), 2), (sp.Rational(9, 5), 4), (sp.Integer(2), 3), (sp.Rational(5, 2), 2), (sp.Integer(3), 2), (sp.Integer(6), 1), (sp.Integer(7), 0)]
for rv, n in B3:
    r2 = sp.simplify(rv ** 2)
    ok(f"B3: r^2={r2}: {n} points (formula and direct)", circ_count_formula(16, 4, 2, r2) == n and circ_count_direct(16, 4, 2, r2) == n)
ok("B3: r=2 roots x=4 (one point (4,0)) and x=4/3 (two points)", sorted(sp.solve(3 * x ** 2 - 16 * x + 16, x)) == [R(4, 3), 4])
ok("B3: tangent case x = 8/3, y^2 = 20/9", 4 * (1 - R(64, 9) / 16) == R(20, 9))
ok("B3: r=9/5 gives four points: r is in the range (r in (sqrt(8/3), 2))", sp.N(S(R(8, 3))) < 9 / 5 < 2)
_b3r = sorted(sp.solve(3 * x ** 2 - 16 * x + 32 - 4 * R(81, 25), x))
ok("B3: r=9/5 roots are 8/3 -+ 2 sqrt(43)/15, one on each side of 8/3, both inside (4/3, 4)",
   zero(_b3r[0] - (R(8, 3) - 2 * sp.sqrt(43) / 15)) and zero(_b3r[1] - (R(8, 3) + 2 * sp.sqrt(43) / 15))
   and R(4, 3) < _b3r[0] < R(8, 3) < _b3r[1] < 4)
ok("B3: r=2: x = 4/3 gives y^2 = 32/9, points (4/3, +-4 sqrt2/3) on ellipse and on circle",
   4 * (1 - R(16, 9) / 16) == R(32, 9) and zero((R(4, 3) - 2) ** 2 + R(32, 9) - 4)
   and zero((4 * sp.sqrt(2) / 3) ** 2 - R(32, 9)))
_xe, _ye, _me = sp.symbols("_xe _ye _me", real=True)
ok("expl 2: from Q on the line x = sqrt(A) the m-equation is linear (A m^2 cancels)",
   sp.degree(sp.expand((_ye - _me * 4) ** 2 - (16 * _me ** 2 + 9)), _me) == 1)

# B4: ladder, AB = 6, AP = 2, PB = 4
th = sp.symbols("th", real=True)
Pl = (4 * sp.cos(th), 2 * sp.sin(th))
ok("B4: P = A + (1/3)(B - A) = (4cos t, 2 sin t) for A=(6cos t,0), B=(0,6 sin t)",
   zero(6 * sp.cos(th) + (0 - 6 * sp.cos(th)) / 3 - Pl[0]) and zero(0 + (6 * sp.sin(th) - 0) / 3 - Pl[1]))
ok("B4: x^2/16 + y^2/4 = 1 on the locus", zero(Pl[0] ** 2 / 16 + Pl[1] ** 2 / 4 - 1))
ok("B4: AP^2 = 4 and PB^2 = 16",
   zero(sp.simplify((Pl[0] - 6 * sp.cos(th)) ** 2 + Pl[1] ** 2 - 4)) and zero(sp.simplify(Pl[0] ** 2 + (Pl[1] - 6 * sp.sin(th)) ** 2 - 16)))
ok("B4: converse: p = 3x/2, q = 3y give p^2+q^2 = 36", zero(sp.expand((3 * x / 2) ** 2 + (3 * y) ** 2 - 36 * (x ** 2 / 16 + y ** 2 / 4))))

# B5: F1(-3,0), F2(3,0), circle centre F1 radius 10
ok("B5: PF1 + PF2 = F1M = 10, a = 5, c = 3, b^2 = 16", 10 / 2 == 5 and 25 - 9 == 16 and 2 * 3 < 10)
ok("B5: sample P=(0,4): PF1+PF2 = 10", S(9 + 16) + S(9 + 16) == 10)
ok("B5: ex: P=(0,4), M on ray F1P with F1M = 10: M = F1 + 2*(P - F1) = (3,8); PM = PF2",
   S((3 - 0) ** 2 + (8 - 4) ** 2) == 5 == S((0 - 3) ** 2 + 16))

# C1: Bagrut 2025 summer A, Q1 d-e; ellipse x^2/(9/2) + y^2/(9/4) = 1 (given from c)
a2, b2 = R(9, 2), R(9, 4)
c2 = a2 - b2
ok("C1: c = 3/2, F=(-3/2,0), K=(3/2,0), KF = 3", S(c2) == R(3, 2) and 2 * S(c2) == 3)
ok("C1: 2a = 3 sqrt2", zero(2 * S(a2) - 3 * S(2)))
ok("C1: perimeter = 2a + 2c = 3 sqrt2 + 3", zero(2 * S(a2) + 2 * S(c2) - (3 * S(2) + 3)))
ok("C1: area = (1/2)*3*|y| <= (3/2)*(3/2) = 9/4 < 3", R(1, 2) * 3 * S(b2) == R(9, 4) and R(9, 4) < 3)
ok("C1: |y| would have to be 2 > b = 3/2", 3 / (R(1, 2) * 3) == 2 and 2 > S(b2))
Cpt = (0, S(b2))
ok("C1: sample C=(0,3/2): CK + CF = 2a", zero(2 * S((0 - R(3, 2)) ** 2 + S(b2) ** 2) - 3 * S(2)))

# C2: syllabus App. 2 ex. 17 b; ellipse x^2/12 + y^2/9 = 1
ok("C2: c^2 = 3, F1F2 = 2 sqrt3", 12 - 9 == 3)
yy1, yy2 = sp.symbols("yy1 yy2", real=True)
# explicit shoelace with generic D1=(u1,yy1), D2=(u2,yy2)
u1, u2 = sp.symbols("u1 u2", real=True)
pts = [(-S(3), 0), (u1, yy1), (S(3), 0), (u2, yy2)]
sh = sp.Rational(1, 2) * sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4))
ok("C2: shoelace (generic D1, D2): |area| = sqrt3 |y1 - y2|", zero(sp.expand(sh) - S(3) * (yy2 - yy1)) or zero(sp.expand(sh) + S(3) * (yy2 - yy1)))
ok("C2: maximum sqrt3 * 6 = 6 sqrt3 at D1=(0,3), D2=(0,-3)", on_ell((0, 3), 12, 9) and on_ell((0, -3), 12, 9) and zero(S(3) * 6 - 6 * S(3)))
ok("C2: perimeter 4a = 4 sqrt12 = 8 sqrt3", zero(4 * S(12) - 8 * S(3)))
ok("C2: sample D1=(2,sqrt6)... check on ellipse and perimeter",
   on_ell((2, 3 * sp.sqrt(R(2, 3))), 12, 9) and
   zero(S((2 + S(3)) ** 2 + 6) + S((2 - S(3)) ** 2 + 6) + S((2 + S(3)) ** 2 + 6) + S((2 - S(3)) ** 2 + 6) - 8 * S(3)))

# C3: x^2/25 + y^2/16 = 1, circle centre (3,0) radius r (a focus)
ok("C3: c = 3 is a focus", 25 - 16 == 9)
rr = sp.symbols("rr", positive=True)
ro = sp.solve(9 * x ** 2 - 150 * x + 25 * (25 - rr ** 2), x)
ok("C3: the roots of 9x^2 - 150x + 25(25 - r^2) are 5(5-r)/3 and 5(5+r)/3",
   {sp.simplify(z) for z in ro} == {sp.simplify(5 * (5 - rr) / 3), sp.simplify(5 * (5 + rr) / 3)})
for rv, n in [(1, 0), (2, 1), (4, 2), (5, 2), (8, 1), (9, 0)]:
    ok(f"C3: r={rv}: {n} points", circ_count_formula(25, 16, 3, rv ** 2) == n and circ_count_direct(25, 16, 3, rv ** 2) == n)
ok("C3: r=4: x = 5/3, y^2 = 128/9, distance 4", 16 * (1 - R(1, 9)) == R(128, 9) and (R(5, 3) - 3) ** 2 + R(128, 9) == 16)

# ============================================================ Quiz
ok("Q2: x^2/9+y^2/4=1, y=2x+k: 9*4+4 = 40, tangent k = +-2sqrt10", 9 * 4 + 4 == 40 and zero(S(40) - 2 * S(10)))
ok("Q2: k=2sqrt10 gives one common point", len(line_pts(9, 4, 2, 2 * S(10))) == 1)
ok("Q2: k=6 (<2sqrt10=6.32) gives two points", len(line_pts(9, 4, 2, 6)) == 2)
ok("Q2: k=7 gives none", len(line_pts(9, 4, 2, 7)) == 0)
for rv, n in [(3, 2), (R(7, 2), 4), (5, 0)]:
    ok(f"Q3: x^2/16+y^2/9, circle r={rv}: {n}", circ_count_formula(16, 9, 0, rv ** 2) == n)
ok("Q4: (x, 3y) stretch of x^2+y^2=4 is x^2/4 + y^2/36 = 1, c^2 = 32",
   zero((x ** 2 + (y / 3) ** 2 - 4) / 4 - (x ** 2 / 4 + y ** 2 / 36 - 1)) and 36 - 4 == 32)
ok("Q6: from B3 tangent case: two points (8/3, +-sqrt(20)/3)", on_ell((R(8, 3), S(R(20, 9))), 16, 4) and on_ell((R(8, 3), -S(R(20, 9))), 16, 4))

print(f"\n{count} checks passed")
