"""Checks for lesson 53 (53-complex-enrichment.md). Run: python3 -I checks/53-complex-enrichment.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Complex numbers are exact sympy expressions; loci are checked both by the formula
(centre, radius) and by substituting points into the original equation.
"""
import sympy as sp

I = sp.I
x, y, z = sp.symbols("x y z", real=True)
Z = sp.symbols("Z")
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def ab(w):
    """absolute value of an exact complex number"""
    return sp.simplify(sp.sqrt(sp.expand(sp.re(w) ** 2 + sp.im(w) ** 2)))


def eq(w1, w2):
    return sp.simplify(sp.expand_complex(w1 - w2)) == 0


def centre(a, b, m):
    return sp.simplify((a - m**2 * b) / (1 - m**2))


def radius(a, b, m):
    return sp.simplify(m * ab(a - b) / abs(1 - m**2))


def on_locus(w, a, b, m):
    return sp.simplify(ab(w - a) - m * ab(w - b)) == 0


# ---------- Section 1: the derivation of the Apollonius circle (symbolic) ----------
p, q, r, s, m = sp.symbols("p q r s m", real=True)
lhs = (x - p) ** 2 + (y - q) ** 2 - m**2 * ((x - r) ** 2 + (y - s) ** 2)
cx = (p - m**2 * r) / (1 - m**2)
cy = (q - m**2 * s) / (1 - m**2)
R2 = m**2 * ((p - r) ** 2 + (q - s) ** 2) / (1 - m**2) ** 2
rhs = (1 - m**2) * ((x - cx) ** 2 + (y - cy) ** 2 - R2)
ok("derivation: |z-a|^2 - m^2|z-b|^2 = (1-m^2)(|z-c|^2 - R^2)", sp.simplify(lhs - rhs) == 0)

# translated form used in the lesson: u = z-b, d = a-b, q = d/(1-m^2)
dx, dy, ux, uy = sp.symbols("dx dy ux uy", real=True)
ex_, ey_ = dx / (1 - m**2), dy / (1 - m**2)
lhs_u = (ux - dx) ** 2 + (uy - dy) ** 2 - m**2 * (ux**2 + uy**2)
rhs_u = (1 - m**2) * ((ux - ex_) ** 2 + (uy - ey_) ** 2 - m**2 * (dx**2 + dy**2) / (1 - m**2) ** 2)
ok("derivation in u = z-b: same identity", sp.simplify(lhs_u - rhs_u) == 0)
ok("centre b + d/(1-m^2) = (a - m^2 b)/(1-m^2)",
   sp.simplify((r + (p - r) / (1 - m**2)) - (p - m**2 * r) / (1 - m**2)) == 0)

# c-a and c-b formulas, and |c-a||c-b| = R^2
ok("c - b = (a-b)/(1-m^2)", sp.simplify(cx - r - (p - r) / (1 - m**2)) == 0)
ok("c - a = m^2 (a-b)/(1-m^2)", sp.simplify(cx - p - m**2 * (p - r) / (1 - m**2)) == 0)
ok("|c-a||c-b| = R^2",
   sp.simplify(sp.sqrt(((cx - p) ** 2 + (cy - q) ** 2) * ((cx - r) ** 2 + (cy - s) ** 2)) - sp.sqrt(R2)**2) == 0
   or sp.simplify(((cx - p) ** 2 + (cy - q) ** 2) * ((cx - r) ** 2 + (cy - s) ** 2) - R2**2) == 0)

# m = 1: no quadratic terms, the perpendicular bisector (lesson 51)
l1 = sp.expand(lhs.subs(m, 1))
ok("m=1: no x^2, y^2 terms", sp.Poly(l1, x, y).total_degree() == 1)
ok("m=1: 2(r-p)x + 2(s-q)y + p^2+q^2-r^2-s^2",
   sp.expand(l1 - (2 * (r - p) * x + 2 * (s - q) * y + p**2 + q**2 - r**2 - s**2)) == 0)

# the two points on the line AB: (a+mb)/(1+m) and (a-mb)/(1-m); their midpoint is c
a_, b_ = sp.symbols("a_ b_")
P1, P2 = (a_ + m * b_) / (1 + m), (a_ - m * b_) / (1 - m)
ok("midpoint of the two line points is the centre", sp.simplify((P1 + P2) / 2 - (a_ - m**2 * b_) / (1 - m**2)) == 0)
ok("P1 - a = m(b-a)/(1+m) and P1 - b = (a-b)/(1+m): ratio m",
   sp.simplify((P1 - a_) / (P1 - b_) + m) == 0)
ok("P2 - a = -m(b-a)/(1-m) ... ratio m in absolute value",
   sp.simplify((P2 - a_) / (P2 - b_) - m) == 0)

# ---------- Section 2: radii and the inside/outside rule ----------
for mm in (sp.Rational(1, 2), sp.Rational(1, 3), 2, 3):
    A_, B_ = sp.Integer(1), sp.Integer(-4)
    c_ = centre(A_, B_, mm)
    ca, cb, R_ = ab(c_ - A_), ab(c_ - B_), radius(A_, B_, mm)
    inside_a = ca < R_
    ok(f"m={mm}: a inside iff m<1", inside_a == (mm < 1))
    ok(f"m={mm}: |c-a||c-b| = R^2", sp.simplify(ca * cb - R_**2) == 0)

# ---------- Solved examples ----------
# Example 1: |z| = 2|z-3|
a, b, mm = sp.Integer(0), sp.Integer(3), sp.Integer(2)
ok("Ex1 centre 4", centre(a, b, mm) == 4)
ok("Ex1 radius 2", radius(a, b, mm) == 2)
xy = sp.expand(x**2 + y**2 - 4 * ((x - 3) ** 2 + y**2))
ok("Ex1 Cartesian: 3x^2+3y^2-24x+36 = 0", sp.expand(-xy - (3 * x**2 + 3 * y**2 - 24 * x + 36)) == 0)
ok("Ex1 completed square (x-4)^2+y^2=4", sp.expand((-xy) / 3 - ((x - 4) ** 2 + y**2 - 4)) == 0)
ok("Ex1 point 2", on_locus(sp.Integer(2), a, b, mm))
ok("Ex1 point 6", on_locus(sp.Integer(6), a, b, mm))
ok("Ex1 point 4+2i", on_locus(4 + 2 * I, a, b, mm))
ok("Ex1 point 4-2i", on_locus(4 - 2 * I, a, b, mm))
ok("Ex1 (a+mb)/(1+m)=2", (a + mm * b) / (1 + mm) == 2)
ok("Ex1 (a-mb)/(1-m)=6", (a - mm * b) / (1 - mm) == 6)

# Example 2: |z-(1+2i)| = (1/2)|z-(-2+5i)|
a, b, mm = 1 + 2 * I, -2 + 5 * I, sp.Rational(1, 2)
ok("Ex2 |a-b| = 3 sqrt2", ab(a - b) == 3 * sp.sqrt(2))
ok("Ex2 centre 2+i", eq(centre(a, b, mm), 2 + I))
ok("Ex2 radius 2 sqrt2", radius(a, b, mm) == 2 * sp.sqrt(2))
ok("Ex2 point 3i", on_locus(3 * I, a, b, mm))
ok("Ex2 point 4-i", on_locus(4 - I, a, b, mm))
ok("Ex2 (a+mb)/(1+m) = 3i", eq((a + mm * b) / (1 + mm), 3 * I))
ok("Ex2 (a-mb)/(1-m) = 4-i", eq((a - mm * b) / (1 - mm), 4 - I))
ok("Ex2 a inside: |c-a| = sqrt2 < 2 sqrt2", ab(2 + I - a) == sp.sqrt(2))
ok("Ex2 |c-b| = 4 sqrt2 (b outside)", ab(2 + I - b) == 4 * sp.sqrt(2))
ok("Ex2 |c-a||c-b| = 8 = R^2", ab(2 + I - a) * ab(2 + I - b) == 8 == radius(a, b, mm) ** 2)

# Example 3: extremes on |z| = 2|z-3| (centre 4, radius 2)
# parametrise the circle z = 4 + 2(cos t + i sin t): |z|^2 = 20 + 16 cos t, between 4 and 36
t_ = sp.symbols("t", real=True)
mod2 = sp.simplify((4 + 2 * sp.cos(t_)) ** 2 + (2 * sp.sin(t_)) ** 2)
ok("Ex3 |z|^2 on the circle is 20 + 16 cos t", sp.simplify(mod2 - (20 + 16 * sp.cos(t_))) == 0)
ok("Ex3 max |z| = 6 (t=0, z=6)", sp.sqrt(mod2.subs(t_, 0)) == 6 and sp.maximum(mod2, t_, sp.Interval(0, 2 * sp.pi)) == 36)
ok("Ex3 min |z| = 2 (t=pi, z=2)", sp.sqrt(mod2.subs(t_, sp.pi)) == 2 and sp.minimum(mod2, t_, sp.Interval(0, 2 * sp.pi)) == 4)
ok("Ex3 Im z = 2 sin t is at most 2, at t = pi/2 (z = 4+2i)", sp.maximum(2 * sp.sin(t_), t_, sp.Interval(0, 2 * sp.pi)) == 2)
ok("Ex3 greatest Im z is 2 at 4+2i, |4+2i| = 2|1+2i|", ab(4 + 2 * I) == 2 * ab(1 + 2 * I) == 2 * sp.sqrt(5))

# Example 4 (appendix 2, example 10): Euler
th = sp.symbols("theta", real=True)
ok("Ex4 e^{i pi/2} = i", eq(sp.exp(I * sp.pi / 2), I))
ok("Ex4 e^{-i pi} = -1", eq(sp.exp(-I * sp.pi), -1))
ok("Ex4 e^{i pi} + 1 = 0", eq(sp.exp(I * sp.pi) + 1, 0))
E = lambda t: sp.cos(t) + I * sp.sin(t)
ok("Ex4 sin x = (e^{ix}-e^{-ix})/(2i)", sp.simplify(((E(th) - E(-th)) / (2 * I)) - sp.sin(th)) == 0)
ok("Ex4 cos x = (e^{ix}+e^{-ix})/2", sp.simplify(((E(th) + E(-th)) / 2) - sp.cos(th)) == 0)
ok("Ex4 sympy agrees: exp(ix) rewrites to cos+i sin",
   sp.simplify(sp.expand_complex(sp.exp(I * th)) - E(th)) == 0)

# Example 5: products, quotients, powers in e-form
z1 = 2 * sp.exp(I * sp.pi / 3)
z2 = 3 * sp.exp(I * sp.pi / 6)
ok("Ex5 z1 z2 = 6i", eq(z1 * z2, 6 * I))
ok("Ex5 z1/z2 = sqrt3/3 + i/3", eq(z1 / z2, sp.sqrt(3) / 3 + I / 3))
ok("Ex5 z1^3 = -8", eq(z1**3, -8))
w = -1 + sp.sqrt(3) * I
ok("Ex5 |w| = 2", ab(w) == 2)
ok("Ex5 w = 2 e^{2 pi i/3}", eq(w, 2 * sp.exp(2 * sp.pi * I / 3)))
ok("Ex5 w^3 = 8", eq(w**3, 8))
ok("Ex5 w^6 = 64", eq(w**6, 64))
ok("Ex5 1-i = sqrt2 e^{-i pi/4}", eq(1 - I, sp.sqrt(2) * sp.exp(-I * sp.pi / 4)))
ok("Ex5 (1-i)^8 = 16", eq((1 - I) ** 8, 16))

# Example 6 (appendix 2, example 2 b): real cubic with roots 1+i and 1
P = sp.expand((Z - 1) * (Z - (1 + I)) * (Z - (1 - I)))
ok("Ex6 (z-1)(z^2-2z+2) = z^3-3z^2+4z-2", sp.expand(P - (Z**3 - 3 * Z**2 + 4 * Z - 2)) == 0)
ok("Ex6 real coefficients", all(sp.im(cf) == 0 for cf in sp.Poly(P, Z).all_coeffs()))
ok("Ex6 roots 1, 1+i, 1-i", set(sp.roots(sp.Poly(P, Z)).keys()) == {1, 1 + I, 1 - I})
ok("Ex6 p(1+i) = 0", sp.expand(P.subs(Z, 1 + I)) == 0)
ok("Ex6 sum of roots 3 = -coefficient of z^2", (1 + (1 + I) + (1 - I)) == 3)

# ---------- Exercises, level A ----------
a, b, mm = sp.Integer(1), sp.Integer(-2), sp.Integer(2)
ok("A1 centre -3", centre(a, b, mm) == -3)
ok("A1 radius 2", radius(a, b, mm) == 2)
ok("A1 point -1", on_locus(sp.Integer(-1), a, b, mm))
ok("A1 point -5", on_locus(sp.Integer(-5), a, b, mm))

a, b, mm = -I, 3 * I, sp.Rational(1, 3)
ok("A2 centre -3i/2", eq(centre(a, b, mm), -3 * I / 2))
ok("A2 radius 3/2", radius(a, b, mm) == sp.Rational(3, 2))
ok("A2 point 0", on_locus(sp.Integer(0), a, b, mm))
ok("A2 point -3i", on_locus(-3 * I, a, b, mm))
ok("A2 a=-i inside: |c-a| = 1/2 < 3/2", ab(-3 * I / 2 - a) == sp.Rational(1, 2))

ok("A3 e^{i pi} = -1", eq(sp.exp(I * sp.pi), -1))
ok("A3 e^{3 pi i/2} = -i", eq(sp.exp(3 * sp.pi * I / 2), -I))
ok("A3 e^{i pi/6} = sqrt3/2 + i/2", eq(sp.exp(I * sp.pi / 6), sp.sqrt(3) / 2 + I / 2))
ok("A3 2e^{-i pi/3} = 1 - sqrt3 i", eq(2 * sp.exp(-I * sp.pi / 3), 1 - sp.sqrt(3) * I))
ok("A3 e^{2 pi i} = 1", eq(sp.exp(2 * sp.pi * I), 1))

ok("A4 1+i = sqrt2 e^{i pi/4}", eq(1 + I, sp.sqrt(2) * sp.exp(I * sp.pi / 4)))
ok("A4 -3 = 3 e^{i pi}", eq(-3, 3 * sp.exp(I * sp.pi)))
ok("A4 -2i = 2 e^{-i pi/2}", eq(-2 * I, 2 * sp.exp(-I * sp.pi / 2)))
ok("A4 sqrt3 - i = 2 e^{-i pi/6}", eq(sp.sqrt(3) - I, 2 * sp.exp(-I * sp.pi / 6)))
ok("A4 |sqrt3 - i| = 2", ab(sp.sqrt(3) - I) == 2)

Q = sp.expand((Z - 1) ** 3 * (Z + 2) * (Z**2 + 4))
rt = sp.roots(sp.Poly(Q, Z))
ok("A5 degree 6", sp.degree(Q, Z) == 6)
ok("A5 multiplicities 1:3, -2:1, 2i:1, -2i:1", rt == {1: 3, -2: 1, 2 * I: 1, -2 * I: 1})
ok("A5 six roots with multiplicity", sum(rt.values()) == 6)
ok("A5 four different roots", len(rt) == 4)
ok("A5 real coefficients", all(sp.im(cf) == 0 for cf in sp.Poly(Q, Z).all_coeffs()))
ok("A5 2i and -2i are conjugates", sp.conjugate(2 * I) == -2 * I)

# ---------- Exercises, level B ----------
# B1: |z| = 3|z-1|
ok("B1 Cartesian 8x^2+8y^2-18x+9=0",
   sp.expand((x**2 + y**2 - 9 * ((x - 1) ** 2 + y**2)) + (8 * x**2 + 8 * y**2 - 18 * x + 9)) == 0 or
   sp.expand(-(x**2 + y**2 - 9 * ((x - 1) ** 2 + y**2)) - (8 * x**2 + 8 * y**2 - 18 * x + 9)) == 0)
ok("B1 (x-9/8)^2+y^2 = 9/64",
   sp.expand((8 * x**2 + 8 * y**2 - 18 * x + 9) / 8 - ((x - sp.Rational(9, 8)) ** 2 + y**2 - sp.Rational(9, 64))) == 0)
ok("B1 formula centre 9/8", centre(sp.Integer(0), sp.Integer(1), sp.Integer(3)) == sp.Rational(9, 8))
ok("B1 formula radius 3/8", radius(sp.Integer(0), sp.Integer(1), sp.Integer(3)) == sp.Rational(3, 8))
ok("B1 general a=0,b=1: centre m^2/(m^2-1), radius m/|1-m^2|",
   sp.simplify(centre(sp.Integer(0), sp.Integer(1), m) - m**2 / (m**2 - 1)) == 0)

# B2: circle with diameter endpoints 1 and 4 as |z| = m|z-b|
mm2, bb = sp.Rational(5, 3), sp.Rational(8, 5)
ok("B2 point 1: mb/(1+m) = 1", mm2 * bb / (1 + mm2) == 1)
ok("B2 point 4: mb/(m-1) = 4", mm2 * bb / (mm2 - 1) == 4)
ok("B2 centre 5/2", centre(sp.Integer(0), bb, mm2) == sp.Rational(5, 2))
ok("B2 radius 3/2", radius(sp.Integer(0), bb, mm2) == sp.Rational(3, 2))
ok("B2 point 1 on locus", on_locus(sp.Integer(1), sp.Integer(0), bb, mm2))
ok("B2 point 4 on locus", on_locus(sp.Integer(4), sp.Integer(0), bb, mm2))
ok("B2 solving m: (m-1)/(m+1) = 1/4 gives m=5/3", sp.solve(sp.Eq((m - 1) / (m + 1), sp.Rational(1, 4)), m) == [sp.Rational(5, 3)])

# B3: properties of e^{i theta} from the definition
al, be = sp.symbols("alpha beta", real=True)
ok("B3 e^{ia} e^{ib} = e^{i(a+b)}",
   sp.simplify(sp.expand(E(al) * E(be)) - E(al + be)) == 0 or
   sp.simplify(sp.expand(sp.expand_trig(E(al + be)) - E(al) * E(be))) == 0)
ok("B3 conj(e^{i t}) = e^{-i t}", sp.simplify(sp.conjugate(E(th)) - E(-th)) == 0)
ok("B3 e^{it} e^{-it} = 1", sp.simplify(sp.expand(E(th) * E(-th))) == 1)
ok("B3 e^{i(t+2pi)} = e^{it}", sp.simplify(E(th + 2 * sp.pi) - E(th)) == 0)
ok("B3 |e^{it}| = 1", sp.simplify(sp.expand(E(th) * sp.conjugate(E(th)))) == 1)

# B4: z^4 = -16
sols = [2 * sp.exp(I * (sp.pi + 2 * sp.pi * k) / 4) for k in range(4)]
ok("B4 each solves z^4 = -16", all(eq(s_**4, -16) for s_ in sols))
ok("B4 solutions are +-sqrt2 +- sqrt2 i",
   {sp.nsimplify(sp.simplify(sp.expand_complex(s_))) for s_ in sols} ==
   {sp.sqrt(2) + sp.sqrt(2) * I, -sp.sqrt(2) + sp.sqrt(2) * I, -sp.sqrt(2) - sp.sqrt(2) * I, sp.sqrt(2) - sp.sqrt(2) * I})
ok("B4 four distinct solutions", len(set(sp.nsimplify(sp.expand_complex(s_)) for s_ in sols)) == 4)
ok("B4 solve agrees", len(sp.roots(sp.Poly(Z**4 + 16, Z))) == 4)

# B5: real cubic z^3-5z^2+17z-13 with root 2+3i
C = Z**3 - 5 * Z**2 + 17 * Z - 13
ok("B5 p(2+3i) = 0", sp.expand(C.subs(Z, 2 + 3 * I)) == 0)
ok("B5 p(2-3i) = 0", sp.expand(C.subs(Z, 2 - 3 * I)) == 0)
ok("B5 p(1) = 0", C.subs(Z, 1) == 0)
ok("B5 (z^2-4z+13) from the pair", sp.expand((Z - (2 + 3 * I)) * (Z - (2 - 3 * I)) - (Z**2 - 4 * Z + 13)) == 0)
ok("B5 (z-r)(z^2-4z+13): constant -13r = -13 gives r = 1", sp.expand((Z - 1) * (Z**2 - 4 * Z + 13) - C) == 0)
ok("B5 roots are exactly 1, 2+3i, 2-3i", set(sp.roots(sp.Poly(C, Z)).keys()) == {1, 2 + 3 * I, 2 - 3 * I})
ok("B5b real cubic with 2+i, 2-i, 5i would need -5i too: 4 roots > 3",
   len({2 + I, 2 - I, 5 * I, -5 * I}) == 4 > 3)

# ---------- Exercises, level C ----------
# C1: circle |z| = 2|z-3| meets the bisector |z-1| = |z-7| (the line Re z = 4)
cands = [4 + 2 * I, 4 - 2 * I]
ok("C1 bisector of 1 and 7 is Re z = 4", all(eq(ab(c_ - 1), ab(c_ - 7)) for c_ in cands))
ok("C1 both on Apollonius circle", all(on_locus(c_, sp.Integer(0), sp.Integer(3), sp.Integer(2)) for c_ in cands))
ok("C1 from circle: (4-4)^2 + y^2 = 4 gives y = +-2", sp.solve(sp.Eq((4 - 4) ** 2 + y**2, 4), y) == [-2, 2])
ok("C1 |4+2i| = sqrt20 = 2 sqrt5", ab(4 + 2 * I) == 2 * sp.sqrt(5))
ok("C1 |3+2i| = |-3+2i| = sqrt13", ab(3 + 2 * I) == ab(-3 + 2 * I) == sp.sqrt(13))

# C2: |c-a||c-b| = R^2 (done symbolically above); numeric instance for ex 2 done in Ex2

# C3: identities from Euler
ok("C3 cos^2 x = (1+cos2x)/2 via exponentials",
   sp.simplify(sp.expand(((E(th) + E(-th)) / 2) ** 2) - (1 + sp.cos(2 * th)) / 2) == 0)
ok("C3 exponential form: ((e^{ix}+e^{-ix})/2)^2 = (e^{2ix} + 2 + e^{-2ix})/4",
   sp.simplify(sp.expand(((E(th) + E(-th)) / 2) ** 2) - (E(2 * th) + 2 + E(-2 * th)) / 4) == 0)
ok("C3 sin x cos x = sin2x/2 via exponentials",
   sp.simplify(sp.expand(((E(th) - E(-th)) / (2 * I)) * ((E(th) + E(-th)) / 2)) - sp.sin(2 * th) / 2) == 0)
ok("C3 (e^{ix}-e^{-ix})(e^{ix}+e^{-ix}) = e^{2ix}-e^{-2ix}",
   sp.simplify(sp.expand((E(th) - E(-th)) * (E(th) + E(-th))) - (E(2 * th) - E(-2 * th))) == 0)

# ---------- Common mistakes ----------
ok("Mistake: z^2-(1+i)z+i has roots 1, i (not a conjugate pair, complex coefficients)",
   set(sp.roots(sp.Poly(Z**2 - (1 + I) * Z + I, Z)).keys()) == {1, I})
ok("Mistake: (z-1)^2 has one different root but two roots with multiplicity",
   sp.roots(sp.Poly((Z - 1) ** 2, Z)) == {1: 2})
ok("Mistake: e^{i 90} is not i (90 radians): real part is cos 90 ~ -0.448",
   abs(sp.N(sp.cos(90)) + 0.448) < 0.001 and abs(sp.N(sp.sin(90)) - 0.894) < 0.001)
ok("Mistake: pi radians = 180 degrees: e^{i 180 deg} means e^{i pi}",
   sp.rad(180) == sp.pi)

# ---------- Quiz ----------
ok("Quiz1 m=1 gives a line, not a circle", sp.Poly(l1, x, y).total_degree() == 1)
ok("Quiz2 e^{i pi} + 1 = 0", eq(sp.exp(I * sp.pi) + 1, 0))
ok("Quiz3 |e^{i t}| = 1", sp.simplify(sp.expand(E(th) * sp.conjugate(E(th)))) == 1)
ok("Quiz4 real quartic with i, -i, 2i has 4th root -2i",
   sp.expand((Z**2 + 1) * (Z**2 + 4)) == Z**4 + 5 * Z**2 + 4
   and set(sp.roots(sp.Poly(Z**4 + 5 * Z**2 + 4, Z)).keys()) == {I, -I, 2 * I, -2 * I})
ok("Quiz5 e^{i 90} is not i; e^{i pi/2} = i", not eq(E(sp.Integer(90)), I) and eq(sp.exp(I * sp.pi / 2), I))
ok("Section 4: 90 radians is about 14.3 turns", abs(sp.N(90 / (2 * sp.pi)) - 14.3) < 0.05)
ok("Section 4: e^{i pi/3} = cos 60deg + i sin 60deg", eq(sp.exp(I * sp.pi / 3), sp.cos(sp.rad(60)) + I * sp.sin(sp.rad(60))))
ok("Section 4 table: 30,45,60,90,120,180,270,360 degrees",
   [sp.rad(d_) for d_ in (30, 45, 60, 90, 120, 180, 270, 360)] ==
   [sp.pi / 6, sp.pi / 4, sp.pi / 3, sp.pi / 2, 2 * sp.pi / 3, sp.pi, 3 * sp.pi / 2, 2 * sp.pi])
ok("Quiz6 m<1: a inside (shown for a=1, b=-4, m=1/2)",
   ab(centre(sp.Integer(1), sp.Integer(-4), sp.Rational(1, 2)) - 1) < radius(sp.Integer(1), sp.Integer(-4), sp.Rational(1, 2)))

ok("Quiz6 centre 8/3, radius 10/3, |c-a| = 5/3 = mR",
   centre(sp.Integer(1), sp.Integer(-4), sp.Rational(1, 2)) == sp.Rational(8, 3)
   and radius(sp.Integer(1), sp.Integer(-4), sp.Rational(1, 2)) == sp.Rational(10, 3)
   and ab(sp.Rational(8, 3) - 1) == sp.Rational(5, 3) == sp.Rational(1, 2) * sp.Rational(10, 3))
ok("Quiz7 z^3 = 8: roots 2, -1+sqrt3 i, -1-sqrt3 i = 2e^{2 pi i k/3}",
   set(sp.roots(sp.Poly(Z**3 - 8, Z)).keys()) == {2, -1 + sp.sqrt(3) * I, -1 - sp.sqrt(3) * I}
   and eq(2 * sp.exp(2 * sp.pi * I / 3), -1 + sp.sqrt(3) * I) and eq(2 * sp.exp(4 * sp.pi * I / 3), -1 - sp.sqrt(3) * I))
ok("B1 general radius m/|1-m^2| at m=3 and m=1/2",
   radius(sp.Integer(0), sp.Integer(1), sp.Integer(3)) == sp.Rational(3, 8)
   and radius(sp.Integer(0), sp.Integer(1), sp.Rational(1, 2)) == sp.Rational(2, 3))
ok("Section 9: conj(p(z0)) = p(conj z0) for the real cubic of B5 at z0 = 1+2i; -i is not a root of z^2-(1+i)z+i",
   sp.expand(sp.conjugate(C.subs(Z, 1 + 2 * I)) - C.subs(Z, 1 - 2 * I)) == 0
   and sp.expand((Z**2 - (1 + I) * Z + I).subs(Z, -I)) != 0)
# every point of each circle satisfies the original equation (complex arithmetic, not x,y)
for a0, b0, m0 in ((0, 3, 2), (1 + 2 * I, -2 + 5 * I, sp.Rational(1, 2)), (1, -2, 2), (-I, 3 * I, sp.Rational(1, 3)), (0, sp.Rational(8, 5), sp.Rational(5, 3))):
    a0, b0 = sp.sympify(a0), sp.sympify(b0)
    c0, R0 = centre(a0, b0, m0), radius(a0, b0, m0)
    w0 = c0 + R0 * (sp.cos(t_) + I * sp.sin(t_))
    d1 = sp.expand(sp.expand_complex((w0 - a0) * sp.conjugate(w0 - a0)))
    d2 = sp.expand(sp.expand_complex((w0 - b0) * sp.conjugate(w0 - b0)))
    ok(f"whole circle on locus: a={a0}, b={b0}, m={m0}", sp.simplify(d1 - m0**2 * d2) == 0)

# ---------- Links to other lessons ----------
ok("Roots of unity: e^{2 pi i k/6} are the sixth roots of 1", all(eq(sp.exp(2 * sp.pi * I * k / 6) ** 6, 1) for k in range(6)))
ok("Lesson 49 consistency: (cis t)^3 = cis 3t", sp.simplify(sp.expand(sp.expand_trig(sp.expand(E(th) ** 3 - E(3 * th))))) == 0)

print(f"\n{count} checks passed")
