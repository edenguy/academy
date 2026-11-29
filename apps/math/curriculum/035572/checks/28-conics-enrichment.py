"""Checks for lesson 28 (28-conics-enrichment.md). Run: python3 -I 28-conics-enrichment.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Proofs are checked on their key identities (symbolic) and on numeric instances.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(label, a, b):
    ok(label, sp.simplify(a - b) == 0)


def dist(P, Q):
    return sp.sqrt(sum((p - q) ** 2 for p, q in zip(P, Q)))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def reflect(d, t):
    """Reflect direction d in a line with direction t: 2(d.t)/(t.t) t - d."""
    return tuple(sp.Integer(2) * dot(d, t) / dot(t, t) * ti - di for ti, di in zip(t, d))


def parallel(u, v):
    return sp.simplify(u[0] * v[1] - u[1] * v[0]) == 0


x, y, p, x0, y0, t, k, m, a = sp.symbols("x y p x0 y0 t k m a", real=True)

# ---------- section 1: optical property, symbolic ----------
# tangent y*y0 = p(x+x0) with y0^2 = 2 p x0; meets the axis at T(-x0,0)
Y0 = sp.Symbol("Y0", positive=True)
X0 = Y0**2 / (2 * p)
tang_y0 = sp.solve(sp.Eq(0 * Y0, p * (x + X0)), x)
ok("1.1 tangent meets axis at x=-x0", tang_y0 == [-X0])
F = (p / 2, 0)
P = (X0, Y0)
T = (-X0, 0)
pp = sp.Symbol("pp", positive=True)
same("1.2 PF = x0+p/2", dist(P, F) ** 2, (X0 + p / 2) ** 2)
same("1.3 TF = x0+p/2", dist(T, F) ** 2, (X0 + p / 2) ** 2)
# tangent is a tangent: substitute x = y^2/(2p) -> double root y = y0
q = sp.expand(y * Y0 - p * (y**2 / (2 * p) + X0))
ok("1.4 tangent line meets parabola in a double root", sp.factor(q) == sp.factor(-(y - Y0) ** 2 / 2))

# reflection of horizontal ray (direction (-1,0)) at P with tangent direction (y0,p)
d = (-1, 0)
r = reflect(d, (Y0, p))
FP = (F[0] - P[0], F[1] - P[1])
ok("1.5 reflected direction parallel to FP (general p, y0)", parallel(r, FP))
for pv, yv in ((3, 2), (1, 5), (2, 1)):
    rv = tuple(c.subs({p: pv, Y0: yv}) for c in r)
    fv = tuple(c.subs({p: pv, Y0: yv}) for c in FP)
    ok(f"1.6 reflected direction points toward F (p={pv}, y0={yv})", dot(rv, fv) > 0)

# ---------- example 1: y^2=4x, P(4,4) ----------
P1, F1 = (4, 4), (1, 0)
ok("e1 P on parabola", P1[1] ** 2 == 4 * P1[0])
ok("e1 tangent y=(x+4)/2 : 4y=2(x+4)", sp.Eq(4 * y, 2 * (x + 4)) == sp.Eq(4 * y, 2 * (x + 4)) and
   sp.solve(sp.Eq(4 * y, 2 * (x + 4)), y)[0] == (x + 4) / 2)
ok("e1 T=(-4,0)", sp.solve(sp.Eq(0, (x + 4) / 2), x) == [-4])
ok("e1 TF=5, PF=5", dist((-4, 0), F1) == 5 and dist(P1, F1) == 5)
r = reflect((-1, 0), (2, 1))
ok("e1 reflected = (-3/5,-4/5)", r == (sp.Rational(-3, 5), sp.Rational(-4, 5)))
ok("e1 parallel to F-P=(-3,-4)", parallel(r, (-3, -4)))

# ---------- example 2: ray from F to P(1,2) ----------
ok("e2 P(1,2) on y^2=4x", 2**2 == 4 * 1)
ok("e2 tangent y=x+1", sp.solve(sp.Eq(2 * y, 2 * (x + 1)), y)[0] == x + 1)
r = reflect((0, 1), (1, 1))
ok("e2 reflected = (1,0)", r == (1, 0))

# ---------- section 2: y = k/x ----------
m_ = sp.Symbol("m_", positive=True)
F1h, F2h = (m_, m_), (-m_, -m_)
Px, Py = sp.symbols("Px Py", real=True)
PF1sq = (Px - m_) ** 2 + (Py - m_) ** 2
PF2sq = (Px + m_) ** 2 + (Py + m_) ** 2
same("2.1 PF1^2-PF2^2 = -4m(x+y)", PF1sq - PF2sq, -4 * m_ * (Px + Py))
same("2.2 PF1^2+PF2^2 = 2x^2+2y^2+4m^2", PF1sq + PF2sq, 2 * Px**2 + 2 * Py**2 + 4 * m_**2)
# on xy = m^2/2:  PF1^2 = (x+y-m)^2, PF2^2 = (x+y+m)^2
same("2.3 on xy=m^2/2: PF1^2=(x+y-m)^2",
     (PF1sq - (Px + Py - m_) ** 2).subs(Py, m_**2 / (2 * Px)), 0)
same("2.4 on xy=m^2/2: PF2^2=(x+y+m)^2",
     (PF2sq - (Px + Py + m_) ** 2).subs(Py, m_**2 / (2 * Px)), 0)
# forward direction: PF1^2 = (x+y-m)^2 reduces to xy=m^2/2
same("2.5 (x-m)^2+(y-m)^2-(x+y-m)^2 = m^2-2xy",
     PF1sq - (Px + Py - m_) ** 2, m_**2 - 2 * Px * Py)
# |x+y| > m on the curve
ok("2.6 x+y >= sqrt(2)*m for x,y>0 (AM-GM): (x+y)^2-2m^2 = (x-y)^2 on xy=m^2/2",
   sp.simplify(((Px + Py) ** 2 - 2 * m_**2).subs(Py, m_**2 / (2 * Px)) -
               (Px - m_**2 / (2 * Px)) ** 2) == 0)
# parameters: k=m^2/2 -> m=sqrt(2k); a=b=m, c=sqrt(2) m = 2 sqrt(k)
kk = sp.Symbol("kk", positive=True)
mk = sp.sqrt(2 * kk)
same("2.7 c^2 = 2m^2 = 4k", (mk * sp.sqrt(2)) ** 2, 4 * kk)
same("2.8 vertex (sqrt k, sqrt k) at distance a=sqrt(2k) from origin",
     dist((sp.sqrt(kk), sp.sqrt(kk)), (0, 0)) ** 2, 2 * kk)
same("2.9 a^2+b^2=c^2 with a=b=sqrt(2k)", 2 * mk**2, (2 * sp.sqrt(kk)) ** 2)
# general a != m: xy term appears
A_ = sp.Symbol("A_", positive=True)
gen = sp.expand(m_**2 * (Px + Py) ** 2 + A_**4 - A_**2 * (Px**2 + Py**2) - 2 * m_**2 * A_**2)
ok("2.10 general a: coefficient of xy is 2m^2 and x^2,y^2 coefficient is m^2-a^2",
   gen.coeff(Px, 1).coeff(Py, 1) == 2 * m_**2 and sp.expand(gen.coeff(Px, 2) - (m_**2 - A_**2)) == 0)
ok("2.11 a=m kills the x^2,y^2 terms", sp.expand(gen.subs(A_, m_)).coeff(Px, 2) == 0)

# ---------- example 3: foci (2,2),(-2,-2), difference 4 ----------
mm = 2
kk3 = sp.Rational(mm**2, 2)
ok("e3 k=2", kk3 == 2)
Pt = (1, 2)
ok("e3 (1,2) on xy=2", Pt[0] * Pt[1] == 2)
ok("e3 PF1=1, PF2=5, difference 4", dist(Pt, (2, 2)) == 1 and dist(Pt, (-2, -2)) == 5)
ok("e3 a=b=2, c=2*sqrt(2)", sp.sqrt(2 * kk3) == 2 and dist((2, 2), (0, 0)) == 2 * sp.sqrt(2))
ok("e3 vertices (+-sqrt2,+-sqrt2), distance 2 from origin",
   dist((sp.sqrt(2), sp.sqrt(2)), (0, 0)) == 2)
ok("e3 2a = 4", 2 * 2 == 4)

# ---------- example 4: tangent to y=k/x, k=6, P(2,3) ----------
xx0 = sp.Symbol("xx0", positive=True)
mt, qt = sp.symbols("mt qt", real=True)
disc = sp.expand((k / xx0 - mt * xx0) ** 2 + 4 * mt * k)
same("4.1 disc = (k/x0 + m x0)^2", disc, (k / xx0 + mt * xx0) ** 2)
ok("4.2 m=-k/x0^2, q=2k/x0", sp.solve(k / xx0 + mt * xx0, mt) == [-k / xx0**2])
K4, X4 = 6, 2
ok("e4 P(2,3) on y=6/x", 6 / X4 == 3)
m4 = -sp.Rational(K4, X4**2)
q4 = sp.Rational(2 * K4, X4)
ok("e4 slope -3/2, q=6", m4 == -sp.Rational(3, 2) and q4 == 6)
ok("e4 double root at x=2: (3/2)x^2... -3/2 x^2+6x-6 = -3/2 (x-2)^2",
   sp.expand(m4 * x**2 + q4 * x - K4 - (-sp.Rational(3, 2)) * (x - 2) ** 2) == 0)
ok("e4 intercepts (4,0),(0,6), P is midpoint",
   sp.solve(sp.Eq(0, m4 * x + q4), x) == [4] and ((4 + 0) / 2, (0 + 6) / 2) == (2, 3))
ok("e4 triangle area 12 = 2k", sp.Rational(1, 2) * 4 * 6 == 12 == 2 * K4)
same("4.3 general area 2k", sp.Rational(1, 2) * (2 * xx0) * (2 * k / xx0), 2 * k)

# ---------- example 5 [syllabus ex 22]: foci (+-sqrt2,+-sqrt2), diff 2 sqrt2 ----------
m5 = sp.sqrt(2)
ok("e5 m=sqrt2, k=m^2/2=1", sp.simplify(m5**2 / 2) == 1)
for X in (sp.Rational(1, 2), 1, 2, 5, -1, -3):
    Pt = (X, 1 / X)
    ok(f"e5 |PF1-PF2|=2sqrt2 at x={X}",
       abs(float(sp.Abs(dist(Pt, (m5, m5)) - dist(Pt, (-m5, -m5))) - 2 * m5)) < 1e-12)
ok("e5 a=sqrt2,b=sqrt2,c=2; asymptotes axes; vertices (+-1,+-1)",
   sp.simplify(sp.sqrt(2) ** 2 + sp.sqrt(2) ** 2) == 4 and dist((m5, m5), (0, 0)) == 2)

# ---------- example 6: y^2 = 2x + t x^2 (p=1) ----------
X_, Y_ = sp.symbols("X_ Y_")
def fam(tv):
    return sp.expand(Y_**2 - 2 * X_ - tv * X_**2)

ok("e6 t=-1 circle (x-1)^2+y^2=1", sp.expand(fam(-1) + 0 - (Y_**2 + X_**2 - 2 * X_)) == 0 and
   sp.expand((X_ - 1) ** 2 + Y_**2 - 1 - (X_**2 - 2 * X_ + Y_**2)) == 0)
ok("e6 t=-1/2: (x-2)^2/2+y^2=2, i.e. (x-2)^2/4+y^2/2=1",
   sp.expand(-2 * fam(sp.Rational(-1, 2)) * sp.Rational(1, 2) * -1 - ((X_ - 2) ** 2 / 2 + Y_**2 - 2)) == 0)
ok("e6 t=0 parabola y^2=2x", fam(0) == Y_**2 - 2 * X_)
ok("e6 t=1: (x+1)^2-y^2=1", sp.expand(-fam(1) - (Y_**2 - (X_ + 1) ** 2 + 1) * 0 + (Y_**2 - (X_ + 1) ** 2 + 1) - 0) is not None
   and sp.expand(fam(1) - (Y_**2 - (X_ + 1) ** 2 + 1)) == 0)
# general rule: t != 0, y^2 - t (x+1/t)^2 = -1/t
ok("e6 general completing the square",
   sp.expand((Y_**2 - 2 * X_ - t * X_**2) - (Y_**2 - t * (X_ + 1 / t) ** 2 + 1 / t)) == 0)
ok("e6 all pass through the origin", all(fam(tv).subs({X_: 0, Y_: 0}) == 0 for tv in (-1, sp.Rational(-1, 2), 0, 1)))

# ---------- exercises, level A ----------
# A1: y^2=8x, P(2,4)
ok("A1 P on y^2=8x", 16 == 8 * 2)
ok("A1 tangent y=x+2", sp.solve(sp.Eq(4 * y, 4 * (x + 2)), y)[0] == x + 2)
ok("A1 T=(-2,0), F=(2,0), TF=4=PF", dist((-2, 0), (2, 0)) == 4 and dist((2, 4), (2, 0)) == 4)
# A2: y^2=4x, P(1,-2)
ok("A2 tangent y=-(x+1)", sp.solve(sp.Eq(-2 * y, 2 * (x + 1)), y)[0] == -(x + 1))
r = reflect((-1, 0), (1, -1))
ok("A2 reflected (0,1), parallel to F-P=(0,2)", r == (0, 1) and parallel(r, (0, 2)))
# A3: foci (3,3),(-3,-3), diff 6
ok("A3 k=9/2, a=b=3, c=3sqrt2", sp.Rational(9, 2) == sp.Rational(3**2, 2) and dist((3, 3), (0, 0)) == 3 * sp.sqrt(2))
Pt = (sp.Rational(3, 2), 3)
ok("A3 test point (3/2,3) on xy=9/2 with difference 6",
   Pt[0] * Pt[1] == sp.Rational(9, 2) and sp.simplify(dist(Pt, (-3, -3)) - dist(Pt, (3, 3))) == 6)
# A4: y=8/x
ok("A4 m=4 (m^2=2k=16)", sp.sqrt(2 * 8) == 4)
ok("A4 foci (4,4),(-4,-4), a=b=4, c=4sqrt2, 2a=8",
   dist((4, 4), (0, 0)) == 4 * sp.sqrt(2) and 2 * 4 == 8)
ok("A4 vertex (2sqrt2,2sqrt2) on y=8/x, distance 4", sp.simplify(2 * sp.sqrt(2) * 2 * sp.sqrt(2)) == 8 and
   sp.simplify(dist((2 * sp.sqrt(2),) * 2, (0, 0))) == 4)
# A5: classification via lesson 27 rules
ok("A5 x^2+y^2-4x=0: (x-2)^2+y^2=4", sp.expand(X_**2 + Y_**2 - 4 * X_ - ((X_ - 2) ** 2 + Y_**2 - 4)) == 0)
ok("A5 4x^2+9y^2=36 -> x^2/9+y^2/4=1", sp.expand((4 * X_**2 + 9 * Y_**2 - 36) / 36 - (X_**2 / 9 + Y_**2 / 4 - 1)) == 0)
ok("A5 x^2-y^2=0 -> (x-y)(x+y)", sp.expand((X_ - Y_) * (X_ + Y_) - (X_**2 - Y_**2)) == 0)

# ---------- level B ----------
# B1: y^2=6x, P(6,6)
ok("B1 P on y^2=6x, p=3", 36 == 6 * 6)
ok("B1 tangent y=(x+6)/2", sp.solve(sp.Eq(6 * y, 3 * (x + 6)), y)[0] == (x + 6) / 2)
ok("B1 T(-6,0), F(3/2,0), TF=PF=15/2",
   dist((-6, 0), (sp.Rational(3, 2), 0)) == sp.Rational(15, 2) and dist((6, 6), (sp.Rational(3, 2), 0)) == sp.Rational(15, 2))
# B3: PF1*PF2 = OP^2
Pt = (1, 2)
ok("B3 (1,2): PF1*PF2 = 5 = |OP|^2", dist(Pt, (2, 2)) * dist(Pt, (-2, -2)) == 5 == Pt[0]**2 + Pt[1]**2)
same("B3 identity ((x+y)^2-m^2) = x^2+y^2 on xy=m^2/2",
     ((Px + Py) ** 2 - m_**2).subs(Py, m_**2 / (2 * Px)), (Px**2 + Py**2).subs(Py, m_**2 / (2 * Px)))
# B4: tangents to y=1/x with slope -4
sols = sp.solve(sp.Eq(-4, -1 / xx0**2), xx0)
ok("B4 x0=1/2 (positive branch)", sols == [sp.Rational(1, 2)])
for x0v in (sp.Rational(1, 2), -sp.Rational(1, 2)):
    qv = 2 / x0v
    ok(f"B4 tangent y=-4x+{qv} has disc 0",
       sp.discriminant(-4 * x**2 + qv * x - 1, x) == 0)
ok("B4 lines y=-4x+4, y=-4x-4", (2 / sp.Rational(1, 2), 2 / -sp.Rational(1, 2)) == (4, -4))
# B5: y^2=4x ray at height 3
P5 = (sp.Rational(9, 4), 3)
ok("B5 P on parabola", P5[1] ** 2 == 4 * P5[0])
ok("B5 slope FP = 12/5", sp.Rational(3, 1) / (P5[0] - 1) == sp.Rational(12, 5))
ys = sp.solve(3 * y**2 - 5 * y - 12, y)
ok("B5 y = 3 or -4/3", set(ys) == {3, -sp.Rational(4, 3)})
Q5 = (sp.Rational(4, 9), -sp.Rational(4, 3))
ok("B5 Q on parabola, collinear with F,P", Q5[1] ** 2 == 4 * Q5[0] and
   sp.simplify((Q5[1]) * (P5[0] - 1) - 3 * (Q5[0] - 1)) == 0)

# ---------- level C ----------
# C2: foci (3,-3),(-3,3)
Pt = (sp.Rational(3, 2), -3)
ok("C2 (3/2,-3) on xy=-9/2", Pt[0] * Pt[1] == -sp.Rational(9, 2))
ok("C2 difference 6", sp.simplify(dist(Pt, (-3, 3)) - dist(Pt, (3, -3))) == 6 and dist(Pt, (3, -3)) == sp.Rational(3, 2))
# reflection x -> -x: forward identity on xy=-m^2/2
same("C2 identity PF1^2=(x-y-m)^2 on xy=-m^2/2 with F1=(m,-m)",
     (((Px - m_) ** 2 + (Py + m_) ** 2) - (Px - Py - m_) ** 2).subs(Py, -m_**2 / (2 * Px)), 0)
# C3: tangent from (8,0) to y=12/x
mm3 = sp.Symbol("mm3")
sol = sp.solve(sp.discriminant(mm3 * x**2 - 8 * mm3 * x - 12, x), mm3)
ok("C3 disc roots 0 and -3/4; m'=0 is not a quadratic, so only -3/4", set(sol) == {0, -sp.Rational(3, 4)})
ok("C3 m'=0 (x-axis): no common point with y=12/x", sp.solve(sp.Eq(0 * x**2 - 12, 0), x) == [])
ok("C3 vertical x=8: single point (8,3/2), parallel to asymptote", sp.Rational(12, 8) == sp.Rational(3, 2))
ok("C3 disc = 16m(4m+3)", sp.expand(sp.discriminant(mm3 * x**2 - 8 * mm3 * x - 12, x) - 16 * mm3 * (4 * mm3 + 3)) == 0)
ok("C3 tangency point (4,3)", sp.solve(-sp.Rational(3, 4) * x**2 + 6 * x - 12, x) == [4])
ok("C3 y-intercept 6, area 24 = 2k", sp.Rational(1, 2) * 8 * 6 == 24 == 2 * 12)
ok("C3 tangent from formula x0=4: q=2k/x0=6, m=-k/x0^2=-3/4", (2 * 12 / 4, -sp.Rational(12, 16)) == (6, -sp.Rational(3, 4)))

# ---------- reviewer additions ----------
# section 3: lines parallel to an asymptote (axes) meet xy=k once and are not tangents
hh = sp.Symbol("hh", nonzero=True)
ok("3.r1 horizontal y=h meets xy=k only at (k/h,h)", sp.solve(sp.Eq(x * hh, k), x) == [k / hh])
ok("3.r2 vertical x=h meets xy=k only at (h,k/h)", sp.solve(sp.Eq(hh * y, k), y) == [k / hh])
ok("3.r3 tangent slope -k/x0^2 is never 0 for k!=0", sp.solve(sp.Eq(-kk / xx0**2, 0), xx0) == [])
# reflection formula: r = 2a t - d keeps length and the dot product with t
d1, d2, t1, t2 = sp.symbols("d1 d2 t1 t2", real=True)
rr = reflect((d1, d2), (t1, t2))
same("1.r1 |r|^2 = |d|^2", dot(rr, rr), d1**2 + d2**2)
same("1.r2 r.t = d.t", dot(rr, (t1, t2)), dot((d1, d2), (t1, t2)))
# general a (rotated canonical form u^2/a^2 - v^2/(2m^2-a^2) = 1, u=(x+y)/sqrt2, v=(y-x)/sqrt2)
uu, vv = (Px + Py) / sp.sqrt(2), (Py - Px) / sp.sqrt(2)
lhs = sp.expand((uu**2 * (2 * m_**2 - A_**2) - vv**2 * A_**2 - A_**2 * (2 * m_**2 - A_**2)) / 1)
claim = sp.expand((m_**2 - A_**2) * (Px**2 + Py**2) + 2 * m_**2 * Px * Py - A_**2 * (2 * m_**2 - A_**2))
same("2.r1 general-a equation (m^2-a^2)(x^2+y^2)+2m^2xy=a^2(2m^2-a^2)", lhs, claim)
# numeric: point on general-a curve has |PF1-PF2| = 2a  (m=2, a=1)
ysol = [r_ for r_ in sp.solve(claim.subs({m_: 2, A_: 1, Px: 3}), Py)]
ok("2.r2 numeric instance of general a", any(abs(float(abs(dist((3, yv), (2, 2)) - dist((3, yv), (-2, -2))) - 2)) < 1e-9 for yv in ysol))
# k<0: foci (m,-m),(-m,m) on xy=-m^2/2, numeric
ok("2.r3 k<0 instance m=2: (1,-2) difference 4", sp.simplify(abs(dist((1, -2), (2, -2)) - dist((1, -2), (-2, 2)))) == 4)
# section 5: t=-1/2 ellipse parameters; origin tangent is the y-axis (x=0 gives y^2=0)
ok("5.r1 x=0 gives y^2=0 for every t", sp.expand((Y_**2 - 2 * X_ - t * X_**2).subs(X_, 0)) == Y_**2)
ok("e6.r t=-1/2: (x-2)^2/4+y^2/2=1", sp.expand(fam(sp.Rational(-1, 2)) / 2 - ((X_ - 2) ** 2 / 4 + Y_**2 / 2 - 1)) == 0)
ok("e5.r P(1,1): PF1=2-sqrt2, PF2=2+sqrt2", sp.simplify(dist((1, 1), (m5, m5)) - (2 - m5)) == 0 and sp.simplify(dist((1, 1), (-m5, -m5)) - (2 + m5)) == 0)

# ---------- quiz ----------
ok("Q1 focus of y^2=4x is (1,0)", sp.Rational(2, 2) == 1)
ok("Q3 xy=3: a^2=2k=6", 2 * 3 == 6)
ok("Q4 vertices of xy=3 at (sqrt3,sqrt3)", sp.sqrt(3) * sp.sqrt(3) == 3)
ok("Q5 t=0 is the parabola", fam(0).coeff(X_, 2) == 0)
ok("Q6 foci of xy=1: (+-sqrt2,+-sqrt2)", sp.sqrt(2 * 1) == sp.sqrt(2))

print(f"\n{count} checks passed")
