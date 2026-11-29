"""Checks for lesson 48 (polar form). Run: python3 -I checks/48-polar-form.py"""
import sympy as sp

count = 0
R = sp.Rational
I = sp.I


def ok(label, cond):
    global count
    assert cond, f"FAILED: {label}"
    count += 1


def deg(x):
    return sp.pi * x / 180


def cis(r, d):
    """r(cos d + i sin d), d in degrees, exact."""
    return r * (sp.cos(deg(d)) + I * sp.sin(deg(d)))


def same(a, b):
    return sp.simplify(sp.expand(sp.expand_complex(a - b))) == 0


def numsame(a, b, tol=1e-9):
    return abs(complex(sp.N(a)) - complex(sp.N(b))) < tol


def polar(z):
    """(modulus, angle in degrees in [0,360)) numerically."""
    zz = complex(sp.N(z))
    import cmath
    r = abs(zz)
    t = cmath.phase(zz) * 180 / 3.141592653589793
    if t < -1e-9:
        t += 360
    return r, t


def polar_is(z, r, t, tol=1e-7):
    rr, tt = polar(z)
    dt = (tt - t + 180) % 360 - 180
    return abs(rr - float(sp.N(r))) < tol and abs(dt) < tol


s2, s3 = sp.sqrt(2), sp.sqrt(3)

# ---- Section 1: uniqueness / modulus of r cis
for r_, d in [(2, 30), (5, 200), (R(1, 3), 77)]:
    ok(f"|r cis| = r ({r_},{d})", sp.simplify(sp.Abs(cis(r_, d))) == r_)

# ---- Section 2 table: quadrant rule on sample points
for a, b, t in [(1, 1, 45), (-1, 1, 135), (-1, -1, 225), (1, -1, 315)]:
    ok(f"quadrant ({a},{b})", polar_is(a + b * I, s2, t))

# ---- Example 1
ok("ex1 a", same(s2 * (sp.cos(deg(45)) + I * sp.sin(deg(45))), 1 + I))
ok("ex1 b", same(cis(2, 120), -1 + s3 * I))
ok("ex1 c", same(cis(3 * s2, 225), -3 - 3 * I))
ok("ex1 d", same(cis(4, 300), 2 - 2 * s3 * I))
ok("ex1 d r", sp.sqrt(4 + 12) == 4)
ok("ex1 e1", same(cis(5, 180), -5))
ok("ex1 e2", same(cis(2, 270), -2 * I))
ok("ex1 f r", sp.sqrt(9 + 16) == 5)
ok("ex1 f polar", polar_is(-3 + 4 * I, 5, 126.8699, tol=1e-3))
ok("ex1 f tan", abs(sp.N(sp.atan(R(4, 3)) * 180 / sp.pi) - 53.1301) < 1e-3)
ok("ex1 f calc wrong quadrant", sp.N(sp.atan(R(-4, 3)) * 180 / sp.pi) < 0)
ok("ex1 a r", sp.sqrt(2) == s2)
ok("ex1 b r", sp.sqrt(4) == 2)
ok("ex1 c r", sp.sqrt(18) == 3 * s2)

# ---- Example 2
ok("ex2 a1", same(cis(4, 150), -2 * s3 + 2 * I))
ok("ex2 a2", same(cis(6, 225), -3 * s2 - 3 * s2 * I))
ok("ex2 b1", same(-2 * (sp.cos(deg(30)) + I * sp.sin(deg(30))), cis(2, 210)))
ok("ex2 b2", same(3 * (sp.cos(deg(40)) - I * sp.sin(deg(40))), cis(3, 320)))
ok("ex2 b3", same(cis(5, -60), cis(5, 300)))

# ---- Example 3
lhs = sp.expand((1 + I) * (s3 + I))
ok("ex3 algebraic", same(lhs, (s3 - 1) + (s3 + 1) * I))
ok("ex3 polar factors", same(cis(s2, 45), 1 + I) and same(cis(2, 30), s3 + I))
ok("ex3 product", numsame(cis(2 * s2, 75), lhs))
c75 = (sp.sqrt(6) - s2) / 4
s75 = (sp.sqrt(6) + s2) / 4
ok("ex3 cos75", sp.simplify(sp.cos(deg(75)) - c75) == 0)
ok("ex3 sin75", sp.simplify(sp.sin(deg(75)) - s75) == 0)
ok("ex3 cos75 form", sp.simplify((s3 - 1) / (2 * s2) - c75) == 0)
ok("ex3 sin75 form", sp.simplify((s3 + 1) / (2 * s2) - s75) == 0)
ok("ex3 cos75 num", abs(float(c75) - 0.2588) < 1e-4)

# ---- Example 4
z4 = sp.expand((3 + I) * (1 + s3 * I))
ok("ex4 multiplier", same(cis(2, 60), 1 + s3 * I))
ok("ex4 result", same(z4, (3 - s3) + (3 * s3 + 1) * I))
ok("ex4 modulus^2", sp.expand((3 - s3) ** 2 + (3 * s3 + 1) ** 2) == 40)
ok("ex4 parts", sp.expand((3 - s3) ** 2) == 12 - 6 * s3 and sp.expand((3 * s3 + 1) ** 2) == 28 + 6 * s3)
_, t1 = polar(3 + I)
_, t2 = polar(z4)
ok("ex4 angles", abs((t2 - t1) - 60) < 1e-7)
ok("ex4 18.43", abs(t1 - 18.43) < 0.01 and abs(t2 - 78.43) < 0.01)

# ---- Example 5 (2025/1 Q3 a-b)
th = sp.symbols('theta', real=True)
r_ = sp.symbols('r', positive=True)
w = r_ * (sp.cos(th) + I * sp.sin(th))
inv = sp.simplify(sp.expand_complex(1 / w))
claim = (sp.cos(th) - I * sp.sin(th)) / r_
ok("ex5 a reciprocal", sp.simplify(sp.expand_complex(w * claim) - 1) == 0)
# angle AOB = 360-2theta in (0,180) for theta in (90,180); area = 1/2 sin
for t in [100, 120, 135, 150, 170]:
    ok(f"ex5 angle range {t}", 0 < 360 - 2 * t < 180)
ok("ex5 theta=157.5 area", sp.simplify(sp.sin(deg(45)) / 2 - s2 / 4) == 0)
# numeric check with explicit points, r=2
rr = 2
A = cis(rr, R(315, 2))
B = 1 / A
area = abs(sp.N(sp.im(sp.conjugate(A) * B))) / 2
ok("ex5 area numeric", abs(float(area) - float(s2 / 4)) < 1e-9)
cosAOB = float(sp.N(sp.re(sp.conjugate(A) * B) / (abs(complex(sp.N(A))) * abs(complex(sp.N(B))))))
ok("ex5 AOB acute", cosAOB > 0)
# solutions of sin(360-2t)=sqrt2/2 in (90,180)
sols = [t for t in [R(315, 2), R(225, 2)] if abs(float(sp.sin(deg(360 - 2 * t))) - float(s2 / 2)) < 1e-9]
ok("ex5 two candidates", len(sols) == 2)
ok("ex5 112.5 obtuse", 360 - 2 * R(225, 2) == 135 and 360 - 2 * R(315, 2) == 45)

# ---- Example 6
z6 = cis(2, 150)
ok("ex6 a z", same(z6, -s3 + I))
inv6 = sp.expand(1 / z6)
ok("ex6 a polar", same(R(1, 2) * (sp.cos(deg(210)) + I * sp.sin(deg(210))), -s3 / 4 - I / 4))
ok("ex6 a value", same(inv6, -s3 / 4 - I / 4))
ok("ex6 a conj", same(sp.conjugate(-s3 + I) / 4, -s3 / 4 - I / 4))
q = sp.simplify((-1 + s3 * I) / (1 + I))
ok("ex6 b algebraic", same(q, (s3 - 1) / 2 + (s3 + 1) / 2 * I))
ok("ex6 b polar", numsame(cis(s2, 75), q))
ok("ex6 b via 75", sp.simplify(s2 * c75 - (s3 - 1) / 2) == 0 and sp.simplify(s2 * s75 - (s3 + 1) / 2) == 0)
ok("ex6 b numerator", sp.expand((-1 + s3 * I) * (1 - I)) == sp.expand(-1 + I + s3 * I + s3))

# ---- Section 4: general multiplication identity (symbolic)
a_, b_ = sp.symbols('alpha beta', real=True)
r1, r2 = sp.symbols('r1 r2', positive=True)
lhs = (r1 * (sp.cos(a_) + I * sp.sin(a_))) * (r2 * (sp.cos(b_) + I * sp.sin(b_)))
rhs = r1 * r2 * (sp.cos(a_ + b_) + I * sp.sin(a_ + b_))
ok("product rule symbolic",
   sp.simplify(sp.expand_trig(sp.expand(sp.expand_complex(lhs - rhs)))) == 0)
# quotient
lhs = (r1 * (sp.cos(a_) + I * sp.sin(a_))) / (r2 * (sp.cos(b_) + I * sp.sin(b_)))
rhs = r1 / r2 * (sp.cos(a_ - b_) + I * sp.sin(a_ - b_))
ok("quotient rule symbolic",
   sp.simplify(sp.expand_trig(sp.expand_complex(lhs - rhs))) == 0)
# conjugate
ok("conjugate polar", sp.simplify(sp.expand_trig(sp.expand_complex(
    sp.conjugate(r1 * (sp.cos(a_) + I * sp.sin(a_))) - r1 * (sp.cos(-a_) + I * sp.sin(-a_))))) == 0)
# 1/z = conj/|z|^2
ok("1/z = conj/r^2", sp.simplify(sp.expand_complex(1 / (r1 * (sp.cos(a_) + I * sp.sin(a_)))
                                                  - sp.conjugate(r1 * (sp.cos(a_) + I * sp.sin(a_))) / r1 ** 2)) == 0)
# special multipliers
ok("i = cis90", same(cis(1, 90), I))
ok("-i = cis270", same(cis(1, 270), -I))
ok("-1 = cis180", same(cis(1, 180), -1))
# numeric product rule on example from table
ok("mult by i rotates 90", polar_is(I * cis(3, 20), 3, 110))

# ---- Section 6: area of triangle O Z1 Z2
z1_, z2_ = cis(3, 20), cis(4, 110)
cross = sp.im(sp.conjugate(z1_) * z2_) / 2
ok("area formula", abs(float(sp.N(cross)) - 0.5 * 3 * 4 * float(sp.sin(deg(90)))) < 1e-9)

# ---- Exercises level a
for z, rr, tt in [(5, 5, 0), (-7, 7, 180), (3 * I, 3, 90), (-2 * I, 2, 270)]:
    ok(f"a1 {z}", polar_is(z, rr, tt))
ok("a2 1", polar_is(s3 + I, 2, 30))
ok("a2 2", polar_is(-2 + 2 * I, 2 * s2, 135) and sp.sqrt(8) == 2 * s2)
ok("a2 3", polar_is(-s3 - I, 2, 210))
ok("a2 4", polar_is(1 - s3 * I, 2, 300))
ok("a3 1", same(cis(2, 60), 1 + s3 * I))
ok("a3 2", same(cis(5, 180), -5))
ok("a3 3", same(cis(3, 315), 3 * s2 / 2 - 3 * s2 / 2 * I))
ok("a3 4", same(cis(10, 270), -10 * I))
ok("a4 1", same(cis(2, 25) * cis(4, 35), cis(8, 60)) if False else numsame(cis(2, 25) * cis(4, 35), cis(8, 60)))
ok("a4 1 alg", same(cis(8, 60), 4 + 4 * s3 * I))
ok("a4 2", numsame(cis(3, 200) * cis(2, 250), 6 * I))
ok("a4 3", numsame(cis(5, 10) * cis(R(1, 5), -10), 1))
for zz, tt in [(1, 180), (1, 90), (1, 270)]:
    pass
th0, r0 = 20, 2
zA = cis(r0, th0)
ok("a5 -z", numsame(-zA, cis(r0, th0 + 180)))
ok("a5 iz", numsame(I * zA, cis(r0, th0 + 90)))
ok("a5 -iz", numsame(-I * zA, cis(r0, th0 - 90)) and numsame(-I * zA, cis(r0, th0 + 270)))
ok("a5 example", numsame(I * cis(2, 20), cis(2, 110)))

# ---- Level b
ok("b1 quotient", numsame(cis(12, 100) / cis(3, 40), cis(4, 60)))
ok("b1 alg", same(cis(4, 60), 2 + 2 * s3 * I))
ok("b1 reciprocal", numsame(1 / cis(3, 40), cis(R(1, 3), 320)))
ok("b1 check", numsame(cis(12, 100) * cis(R(1, 3), 320), cis(4, 60)))
# b2
p2 = sp.expand((1 + I) * (-1 + s3 * I))
ok("b2 algebraic", same(p2, (-1 - s3) + (s3 - 1) * I))
ok("b2 polar", numsame(cis(2 * s2, 165), p2))
c165 = -(s2 + sp.sqrt(6)) / 4
s165 = (sp.sqrt(6) - s2) / 4
ok("b2 cos165", sp.simplify(sp.cos(deg(165)) - c165) == 0)
ok("b2 sin165", sp.simplify(sp.sin(deg(165)) - s165) == 0)
ok("b2 cos165 form", sp.simplify(-(1 + s3) / (2 * s2) - c165) == 0)
ok("b2 sin165 form", sp.simplify((s3 - 1) / (2 * s2) - s165) == 0)
ok("b2 sin165=sin15", abs(float(s165) - 0.2588) < 1e-4)

# b3: 2024/6 Q3 b(1)
z = sp.symbols('z')
rr_, tt_ = sp.symbols('r theta', positive=True)
zr = rr_ * (sp.cos(tt_) + I * sp.sin(tt_))
zB, zC, zD = 2 * I * zr, -zr, -2 * I * zr


def eq(x, y):
    return sp.simplify(sp.expand_trig(sp.expand_complex(x - y))) == 0


ok("b3 1/z", eq(1 / zr, (sp.cos(-tt_) + I * sp.sin(-tt_)) / rr_))
ok("b3 1/C", eq(1 / zC, (sp.cos(sp.pi - tt_) + I * sp.sin(sp.pi - tt_)) / rr_))
ok("b3 1/B", eq(1 / zB, (sp.cos(3 * sp.pi / 2 - tt_) + I * sp.sin(3 * sp.pi / 2 - tt_)) / (2 * rr_)))
ok("b3 1/D", eq(1 / zD, (sp.cos(sp.pi / 2 - tt_) + I * sp.sin(sp.pi / 2 - tt_)) / (2 * rr_)))
ok("b3 1/B alg", eq(1 / zB, (-sp.sin(tt_) - I * sp.cos(tt_)) / (2 * rr_)))
# rhombus: B quadrant II when A in quadrant I, BD = 2AC
ok("b3 diagonals", sp.simplify(sp.Abs(zB - zD) - 2 * sp.Abs(zr - zC)) == 0 or
   sp.simplify(sp.Abs(zB - zD) ** 2 - 4 * sp.Abs(zr - zC) ** 2) == 0)
ok("b3 moduli", [sp.simplify(sp.Abs(1 / v)) for v in (zr, zB, zC, zD)] ==
   [1 / rr_, 1 / (2 * rr_), 1 / rr_, 1 / (2 * rr_)])
# independent numeric check of the four polar forms (modulus and angle), A in quadrant I
for t0 in [20, 50, 80]:
    zn = cis(R(17, 10), t0)
    for v, m_, a_exp in [(zn, R(10, 17), -t0), (2 * I * zn, R(5, 17), 270 - t0),
                         (-zn, R(10, 17), 180 - t0), (-2 * I * zn, R(5, 17), 90 - t0)]:
        ok(f"b3 numeric {t0} {a_exp}", polar_is(1 / v, m_, a_exp % 360))
ok("b3 A B quadrants", polar_is(cis(1, 40), 1, 40) and polar_is(2 * I * cis(1, 40), 2, 130))

# b4
ok("b4 1 ccw", sp.expand(I * (3 + 4 * I)) == -4 + 3 * I)
ok("b4 1 cw", sp.expand(-I * (3 + 4 * I)) == 4 - 3 * I)
m = R(1, 3) * (sp.cos(deg(30)) + I * sp.sin(deg(30)))
ok("b4 2 multiplier", same(m, s3 / 6 + I / 6))
res = sp.expand((3 + 4 * I) * (s3 / 6 + I / 6))
ok("b4 2 result", same(res, (3 * s3 - 4) / 6 + (3 + 4 * s3) / 6 * I))
ok("b4 2 modulus", sp.expand(((3 * s3 - 4) / 6) ** 2 + ((3 + 4 * s3) / 6) ** 2) == R(100, 36))
ok("b4 2 parts", sp.expand((3 * s3 - 4) ** 2) == 43 - 24 * s3 and sp.expand((3 + 4 * s3) ** 2) == 57 + 24 * s3)
t3, _ = polar(3 + 4 * I)[1], 0
ok("b4 2 angle", abs(polar(res)[1] - (polar(3 + 4 * I)[1] + 30)) < 1e-7)

# b5
prod_angles = {"a": 325, "b1": 55, "b2": 235, "c": 145}
for k, ph in prod_angles.items():
    p = cis(3, 35) * cis(2, ph)
    zz = complex(sp.N(p))
    if k == "a":
        ok("b5 a", abs(zz.imag) < 1e-9 and zz.real > 0)
    elif k.startswith("b"):
        ok(f"b5 {k}", abs(zz.real) < 1e-9 and abs(zz.imag) > 1)
    else:
        ok("b5 c", abs(zz.imag) < 1e-9 and zz.real < 0)
# completeness: sum angle in [35,395); real needs multiple of 180, imaginary 90+180k
reals = [ph for ph in range(0, 360) if (35 + ph) % 180 == 0]
imags = [ph for ph in range(0, 360) if (35 + ph) % 180 == 90]
ok("b5 real set", reals == [145, 325])
ok("b5 imag set", imags == [55, 235])

# ---- Level c
# c1: 2026/8 Q3 a-b
al, rv = sp.symbols('alpha r', real=True)
z1 = rv * (sp.cos(al) + I * sp.sin(al))
z2 = (sp.cos(al + sp.pi / 2) + I * sp.sin(al + sp.pi / 2)) / rv
wv = z1 * z2 + z1 / z2
wv_c = sp.expand_complex(wv)
wre = sp.simplify(sp.re(wv_c).subs({}))
ok("c1 product", sp.simplify(sp.expand_trig(sp.expand_complex(z1 * z2 - (-sp.sin(2 * al) + I * sp.cos(2 * al))))) == 0)
rp = sp.symbols('rp', positive=True)
z1p = rp * (sp.cos(al) + I * sp.sin(al))
z2p = (sp.cos(al + sp.pi / 2) + I * sp.sin(al + sp.pi / 2)) / rp
ok("c1 quotient", sp.simplify(sp.expand_complex(z1p / z2p) + rp ** 2 * I) == 0)
wp = sp.expand_complex(z1p * z2p + z1p / z2p)
ok("c1 w real part", sp.simplify(sp.re(wp) + sp.sin(2 * al)) == 0)
ok("c1 w imag part", sp.simplify(sp.im(wp) - (sp.cos(2 * al) - rp ** 2)) == 0)
# numeric spot checks of the quotient and w
for a0, r0v in [(30, 2), (45, 1), (70, R(1, 2))]:
    zz1 = cis(r0v, a0)
    zz2 = cis(1 / r0v, a0 + 90)
    ww = zz1 * zz2 + zz1 / zz2
    exp_w = -sp.sin(deg(2 * a0)) + I * (sp.cos(deg(2 * a0)) - r0v ** 2)
    ok(f"c1 w formula {a0},{r0v}", numsame(ww, exp_w))
    ok(f"c1 quotient {a0},{r0v}", numsame(zz1 / zz2, -I * r0v ** 2))
ok("c1 a", sp.solveset(sp.Eq(sp.sin(2 * al), 1), al, sp.Interval.open(0, sp.pi / 2)) == sp.FiniteSet(sp.pi / 4))
cand = [a0 for a0 in range(1, 90) if abs(float(sp.sin(deg(2 * a0))) - 1) < 1e-12]
ok("c1 a unique 45", cand == [45])
ok("c1 b", sp.solve(sp.Eq(sp.im(wp).subs(al, sp.pi / 4), -1), rp) == [1])
w_final = sp.nsimplify(complex(sp.N(cis(1, 45) * cis(1, 135) + cis(1, 45) / cis(1, 135))), rational=True)
ok("c1 w final", numsame(cis(1, 45) * cis(1, 135) + cis(1, 45) / cis(1, 135), -1 - I))
ok("c1 z1z2 = -1", numsame(cis(1, 45) * cis(1, 135), -1))
ok("c1 z1/z2 = -i", numsame(cis(1, 45) / cis(1, 135), -I))

# c2
w60 = sp.cos(deg(60)) + I * sp.sin(deg(60))
for t0 in [20, 45, 70]:
    zz = cis(3, t0)
    zb = zz * w60
    zc = zz + zb
    ok(f"c2 B angle {t0}", numsame(zb, cis(3, t0 + 60)))
    ok(f"c2 |AB|=r {t0}", abs(abs(complex(sp.N(zb - zz))) - 3) < 1e-9)
    ok(f"c2 C polar {t0}", numsame(zc, cis(3 * s3, t0 + 30)))
    ok(f"c2 C = zz*sqrt3 cis30 {t0}", numsame(zc, zz * s3 * (sp.cos(deg(30)) + I * sp.sin(deg(30)))))
    # parallelogram: OA + OB = OC => OACB parallelogram, sides equal
    ok(f"c2 sides {t0}", abs(abs(complex(sp.N(zz))) - abs(complex(sp.N(zb)))) < 1e-9)
    tri = abs(float(sp.N(sp.im(sp.conjugate(zz) * zb)))) / 2
    ok(f"c2 triangle area {t0}", abs(tri - float(s3 / 4 * 9)) < 1e-9)
    diag = 0.5 * abs(complex(sp.N(zc))) * abs(complex(sp.N(zb - zz)))
    ok(f"c2 rhombus area {t0}", abs(diag - float(s3 / 2 * 9)) < 1e-9)
ok("c2 1+w", same(1 + w60, R(3, 2) + s3 / 2 * I))
ok("c2 sqrt3 cis30", same(s3 * (sp.cos(deg(30)) + I * sp.sin(deg(30))), R(3, 2) + s3 / 2 * I))
ok("c2 base angles", R(180 - 60, 2) == 60)
ok("c2 areas", sp.simplify(2 * s3 / 4 - s3 / 2) == 0 and sp.simplify(sp.sin(deg(60)) / 2 - s3 / 4) == 0)

# c3
rs = sp.symbols('rs', positive=True)
sol = sp.solve(sp.Eq(3 * rs * sp.sin(deg(150)), 6), rs)
ok("c3 r", sol == [4])
p3 = cis(4, 40) * cis(3, 110)
ok("c3 product", numsame(p3, cis(12, 150)))
ok("c3 alg", same(cis(12, 150), -6 * s3 + 6 * I))
ok("c3 imag", sp.simplify(sp.im(sp.expand_complex(-6 * s3 + 6 * I)) - 6) == 0)
q3 = cis(4, 40) / cis(3, 110)
ok("c3 quotient", numsame(q3, cis(R(4, 3), 290)))
ok("c3 quadrant IV", complex(sp.N(q3)).real > 0 and complex(sp.N(q3)).imag < 0)

# ---- Quiz
ok("q1", numsame(-3 * (sp.cos(deg(20)) + I * sp.sin(deg(20))), cis(3, 200)))
ok("q2", polar_is(-1 - I, s2, 225) and polar_is(1 + I, s2, 45))
ok("q3", 2 * 5 == 10 and (100 + 300) % 360 == 40)
ok("q4 first", numsame(cis(3, 90), 3 * I))
ok("q4 second", numsame(cis(R(1, 2), -30), cis(R(1, 2), 330)))
ok("q5", (50 - 80) % 360 == 330 and (50 + 80) % 360 == 130)
ok("q6", [p for p in range(0, 360) if (20 + p) % 180 == 90] == [70, 250])
ok("q7", eq(1 / zr, sp.conjugate(zr) / rr_ ** 2))

# ---- Common mistakes
ok("m1 -1+i", polar_is(-1 + I, s2, 135) and abs(sp.N(sp.atan(-1)) * 180 / sp.pi + 45) < 1e-9)
ok("m2", numsame(-2 * (sp.cos(deg(30)) + I * sp.sin(deg(30))), cis(2, 210)))
ok("m3", numsame(cis(2, 25) - 0, cis(2, 25)) and
   numsame(2 * (sp.cos(deg(25)) - I * sp.sin(deg(25))), cis(2, -25)))
ok("m4", numsame(cis(2, 30) * cis(3, 40), cis(6, 70)))
ok("m6 rad", abs(float(sp.atan(1)) - 0.785398) < 1e-5)
ok("m8", 360 - 2 * 157.5 == 45)
ok("m10", numsame(-3 * (1 + I), cis(3, 180) * (1 + I)))

print(f"\n{count} checks passed")
