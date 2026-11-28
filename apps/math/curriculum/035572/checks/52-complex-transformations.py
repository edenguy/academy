"""Checks for lesson 52 (complex transformations). Run: python3 -I checks/52-complex-transformations.py"""
import sympy as sp

count = 0
R = sp.Rational
I = sp.I
S3 = sp.sqrt(3)


def ok(label, cond):
    global count
    assert cond, f"FAILED: {label}"
    count += 1


def deg(x):
    return sp.pi * x / 180


def cis(r, d):
    return r * (sp.cos(deg(d)) + I * sp.sin(deg(d)))


def same(a, b):
    return sp.simplify(sp.expand(sp.expand_complex(a - b))) == 0


def area(pts):
    """Shoelace area of polygon given as complex points in order."""
    s = 0
    n = len(pts)
    for k in range(n):
        a, b = pts[k], pts[(k + 1) % n]
        s += sp.re(a) * sp.im(b) - sp.re(b) * sp.im(a)
    return sp.simplify(sp.Abs(s) / 2)


# --- section 1: segment lemma (symbolic, t real)
t = sp.symbols('t', real=True)
a, b, z1, z2 = sp.symbols('a b z1 z2')
f = lambda z: a * z + b
ok("lemma az+b", sp.simplify(f((1 - t) * z1 + t * z2) - ((1 - t) * f(z1) + t * f(z2))) == 0)
fc = lambda z: a * sp.conjugate(z) + b
lhs = a * sp.conjugate((1 - t) * z1 + t * z2) + b
rhs = (1 - t) * fc(z1) + t * fc(z2)
ok("lemma conj", sp.simplify(sp.expand(lhs - rhs)) == 0)

# --- section 3-4: dilation / rotation about p, fixed point
p = sp.symbols('p')
ok("dilation about p fixes p", sp.simplify(p + 2 * (p - p) - p) == 0)
w = sp.cos(sp.Symbol('th', real=True)) + I * sp.sin(sp.Symbol('th', real=True))
ok("rotation about p expansion", sp.simplify(sp.expand(p + w * (sp.Symbol('z') - p) - (w * sp.Symbol('z') + (1 - w) * p))) == 0)
ok("fixed point", sp.simplify(a * (b / (1 - a)) + b - b / (1 - a)) == 0)
ok("f(z)-p=a(z-p)", sp.simplify((a * z1 + b - b / (1 - a)) - a * (z1 - b / (1 - a))) == 0)
f1 = lambda z: 2 * z + sp.Symbol('c')
ok("order matters 2z+c vs 2(z+c)", sp.expand(2 * (z1 + b) - (2 * z1 + b)) == b)
a1, b1, a2, b2, u = sp.symbols('a1 b1 a2 b2 u')
ok("compose formula", sp.expand(a2 * (a1 * u + b1) + b2 - (a2 * a1 * u + a2 * b1 + b2)) == 0)

# reflections formula
for phi in [0, 30, 45, 60, 90]:
    mult = cis(1, 2 * phi)
    zz = 3 + 4 * I
    img = mult * sp.conjugate(zz)
    # mid-point on line at angle phi, modulus kept
    mid = (zz + img) / 2
    ok(f"refl modulus {phi}", sp.simplify(sp.Abs(img) ** 2 - 25) == 0)
    ok(f"refl midpoint on line {phi}", sp.simplify(sp.im(sp.expand_complex(mid * cis(1, -phi)))) == 0)
ok("refl y=x", same(I * sp.conjugate(3 + 4 * I), 4 + 3 * I))
x, y = sp.symbols('x y', real=True)
ok("refl y=x general", same(I * sp.conjugate(x + y * I), y + x * I))
ok("refl 90 = -conj", same(cis(1, 180) * sp.conjugate(x + y * I), -x + y * I))
# no az+b reflection: fix 0 and 1 forces identity
bb, aa = sp.symbols('bb aa')
sol = sp.solve([aa * 0 + bb - 0, aa * 1 + bb - 1], [aa, bb])
ok("az+b fixing reals is identity", sol == {aa: 1, bb: 0})

# --- ex1 cat
Apt, Bpt, Cpt = 1 + 6 * I, 2 + 6 * I, 5 + 5 * I
ok("ex1 i", [sp.expand(I * q) for q in (Apt, Bpt, Cpt)] == [-6 + I, -6 + 2 * I, -5 + 5 * I])
ok("ex1 |A|", sp.Abs(Apt) == sp.sqrt(37) == sp.Abs(I * Apt))
ok("ex1 x2", [2 * q for q in (Apt, Bpt, Cpt)] == [2 + 12 * I, 4 + 12 * I, 10 + 10 * I])
ok("ex1 half", [q / 2 for q in (Apt, Bpt, Cpt)] == [R(1, 2) + 3 * I, 1 + 3 * I, R(5, 2) + R(5, 2) * I])
cw = (1 - I) / sp.sqrt(2)
ok("cw is cis(-45)", same(cw, cis(1, -45)))
ok("ex1 cw A", same(Apt * cw, (7 + 5 * I) / sp.sqrt(2)))
ok("ex1 cw B", same(Bpt * cw, 4 * sp.sqrt(2) + 2 * sp.sqrt(2) * I))
ok("ex1 cw B alt", same(Bpt * cw, (8 + 4 * I) / sp.sqrt(2)))
ok("ex1 cw C", same(Cpt * cw, 5 * sp.sqrt(2)))
ok("ex1 |C|", sp.simplify(sp.Abs(Cpt) - 5 * sp.sqrt(2)) == 0)

# --- ex2
g = lambda z: 2 * z + (1 - I)
h = lambda z: 2 * (z + 1 - I)
za, zb = 1 + 2 * I, 3 + I
ok("ex2 g", (sp.expand(g(za)), sp.expand(g(zb))) == (3 + 3 * I, 7 + I))
ok("ex2 h", (sp.expand(h(za)), sp.expand(h(zb))) == (4 + 2 * I, 8))
ok("ex2 h form", sp.expand(h(u) - (2 * u + 2 - 2 * I)) == 0)
ok("ex2 dist", za - zb == -2 + I and sp.expand(g(za) - g(zb)) == 2 * (za - zb) and sp.expand(h(za) - h(zb)) == -4 + 2 * I)
ok("ex2 norms", sp.Abs(za - zb) == sp.sqrt(5) and sp.Abs(-4 + 2 * I) == 2 * sp.sqrt(5))

# --- ex3
Zp, pp = 4 + I, 1 + 3 * I
ok("ex3a", Zp - pp == 3 - 2 * I and sp.expand(I * (Zp - pp)) == 2 + 3 * I and sp.expand(pp + I * (Zp - pp)) == 3 + 6 * I)
ok("ex3a dist", sp.Abs(Zp - pp) == sp.sqrt(13) == sp.Abs(2 + 3 * I))
A, B = 1 + I, 3 + I
C = sp.expand(A + cis(1, 60) * (B - A))
Cp = sp.expand(A + cis(1, -60) * (B - A))
ok("ex3b C", same(C, 2 + (1 + S3) * I) and same(Cp, 2 + (1 - S3) * I))
ok("ex3b sides", sp.simplify(sp.Abs(C - A) - 2) == 0 and sp.simplify(sp.Abs(C - B) - 2) == 0)
ok("ex3b C-B", same(C - B, -1 + S3 * I))

# --- ex4
zz = 3 + 4 * I
ok("ex4 a,b,c", (sp.conjugate(zz), -sp.conjugate(zz), sp.expand(I * sp.conjugate(zz))) == (3 - 4 * I, -3 + 4 * I, 4 + 3 * I))
fd = sp.expand(cis(1, 60) * sp.conjugate(zz))
ok("ex4 d", same(fd, (R(3, 2) + 2 * S3) + (3 * S3 / 2 - 2) * I))
ok("ex4 d mod", sp.simplify(sp.Abs(fd) ** 2 - 25) == 0)
ok("ex4 d mod2", sp.simplify(sp.expand((R(3, 2) + 2 * S3) ** 2 + (3 * S3 / 2 - 2) ** 2) - 25) == 0)
fv = complex(sp.N(fd))
import math
ok("ex4 d approx", round(fv.real, 2) == 4.96 and round(fv.imag, 2) == 0.60)
ok("ex4 d mid approx", round(float(sp.re(sp.N((zz + fd) / 2))), 2) == 3.98 and round(float(sp.im(sp.N((zz + fd) / 2))), 2) == 2.30)
mid = (zz + fd) / 2
ok("ex4 d mid angle", abs(math.degrees(math.atan2(float(sp.im(sp.N(mid))), float(sp.re(sp.N(mid))))) - 30) < 1e-9)
print("ex4 d numeric:", fv, "mid", complex(sp.N(mid)))

# --- ex5
fz = lambda z: (1 + S3 * I) * z + S3 - S3 * I
a5 = 1 + S3 * I
ok("ex5 a", same(a5, cis(2, 60)))
p5 = sp.simplify(sp.expand_complex((S3 - S3 * I) / (1 - a5)))
ok("ex5 fixed pt", same(p5, 1 + I))
ok("ex5 f(1+i)", same(fz(1 + I), 1 + I))

# --- ex6 Bagrut 2024/8
verts = [cis(2, d) for d in (105, 165, 285, 345)]
zq = sp.symbols('zq')
ok("ex6 z^6=-64i", all(same(v ** 6, -64 * I) for v in verts))
ok("ex6 not roots of z^2=4i", all(not same(v ** 2, 4 * I) for v in verts))
ok("ex6 roots all", all(same(cis(2, 45 + 60 * k) ** 6, -64 * I) for k in range(6)))
ok("ex6 factor", sp.expand(zq ** 6 + 64 * I - (zq ** 2 - 4 * I) * (zq ** 4 + 4 * I * zq ** 2 - 16)) == 0)
ok("ex6 excluded", same(cis(2, 45) ** 2, 4 * I) and same(cis(2, 225) ** 2, 4 * I))
prod = sp.expand(sp.prod(verts))
ok("ex6 product -16", same(prod, -16))
ok("ex6 vieta", sp.Poly(zq ** 4 + 4 * I * zq ** 2 - 16, zq).all_coeffs()[-1] == -16)
ok("ex6 quartic roots", all(same(v ** 4 + 4 * I * v ** 2 - 16, 0) for v in verts))
ok("ex6 sum angles", 105 + 165 + 285 + 345 == 900 and 900 - 720 == 180)
al = sp.symbols('al', real=True)
Pal = sp.prod([v * (sp.cos(al) + I * sp.sin(al)) for v in verts])
ok("ex6 P(alpha)", sp.simplify(sp.expand_complex(sp.expand(Pal) - (-16) * (sp.cos(4 * al) + I * sp.sin(4 * al)))) == 0 or
   all(abs(complex(sp.N(Pal.subs(al, x))) - complex(sp.N(-16 * (sp.cos(4 * x) + I * sp.sin(4 * x))))) < 1e-9 for x in (0.3, 0.7, 1.2)))
Pn = lambda d: sp.prod([v * (sp.cos(deg(d)) + I * sp.sin(deg(d))) for v in verts])
ok("ex6 c", same(Pn(45), 16))
ok("ex6 d1", same(Pn(sp.Rational(45, 2)), -16 * I) and same(Pn(sp.Rational(135, 2)), 16 * I))
ok("ex6 d1 real part zero", abs(complex(sp.N(Pn(22.5))).real) < 1e-9 and abs(complex(sp.N(Pn(67.5))).real) < 1e-9)
sols = [d for d in range(1, 90) if abs(complex(sp.N(Pn(d))).real) < 1e-9]
ok("ex6 no integer degree sols", sols == [])
ok("ex6 d1 only two", [x for x in [sp.Rational(k, 2) for k in range(1, 180)] if abs(complex(sp.N(Pn(x))).real) < 1e-9] == [sp.Rational(45, 2), sp.Rational(135, 2)])
ok("ex6 d2 values", same(-16 * cis(1, 90), -16 * I) and same(-16 * cis(1, 270), 16 * I))
ok("ex6 rect", sp.simplify(sp.Abs(verts[0] - verts[1]) - 2 * sp.sqrt(2 - 2 * sp.cos(deg(60)))) == 0)

# --- level A
tri = [sp.Integer(1), 3 + I, 2 + 3 * I]
ok("a1 shift", [q + (-2 + 3 * I) for q in tri] == [-1 + 3 * I, 1 + 4 * I, 6 * I])
ok("a1 x3", [3 * q for q in tri] == [3, 9 + 3 * I, 6 + 9 * I])
ok("a1 half", [q / 2 for q in tri] == [R(1, 2), R(3, 2) + I / 2, 1 + R(3, 2) * I])
ok("a1 area", area(tri) == R(5, 2) and area([q + (-2 + 3 * I) for q in tri]) == R(5, 2)
   and area([3 * q for q in tri]) == R(45, 2) and area([q / 2 for q in tri]) == R(5, 8))
ok("a1 vec", sp.expand((3 + I) - 1) == 2 + I and sp.expand(2 + 3 * I - 1) == 1 + 3 * I and R(1, 2) * abs(2 * 3 - 1 * 1) == R(5, 2))
pts = [sp.Integer(3), 2 * I, -1 + I]
ok("a2 i", [sp.expand(I * q) for q in pts] == [3 * I, -2, -1 - I])
ok("a2 -i", [sp.expand(-I * q) for q in pts] == [-3 * I, 2, 1 + I])
ok("a2 -1", [-q for q in pts] == [-3, -2 * I, 1 - I])
q3 = [4 - 3 * I, -2 + 5 * I]
ok("a3 a", [sp.conjugate(q) for q in q3] == [4 + 3 * I, -2 - 5 * I])
ok("a3 b", [-sp.conjugate(q) for q in q3] == [-4 - 3 * I, 2 + 5 * I])
ok("a3 c", [-q for q in q3] == [-4 + 3 * I, 2 - 5 * I])
w4 = sp.expand(cis(3, 60))
ok("a4 w", same(w4, R(3, 2) + 3 * S3 / 2 * I))
ok("a4 2w", same(2 * w4, 3 + 3 * S3 * I) and sp.simplify(sp.Abs(2 * w4) - 6) == 0)
iw = sp.expand((1 + I) * w4)
ok("a4 (1+i)w", same(iw, (3 - 3 * S3) / 2 + (3 + 3 * S3) / 2 * I))
ok("a4 mod", sp.simplify(sp.expand(((3 - 3 * S3) ** 2 + (3 + 3 * S3) ** 2) / 4) - 18) == 0 and sp.simplify(sp.Abs(iw) - 3 * sp.sqrt(2)) == 0)
rect = [0, 4, 4 + 2 * I, 2 * I]
img = [sp.expand((1 + I) * q) for q in rect]
ok("a5 img", img == [0, 4 + 4 * I, 2 + 6 * I, -2 + 2 * I])
ok("a5 area", area(rect) == 8 and area(img) == 16 and sp.Abs(1 + I) ** 2 == 2)
ok("a5 sides", sp.Abs(4 + 4 * I) == 4 * sp.sqrt(2) and sp.Abs(-2 + 2 * I) == 2 * sp.sqrt(2))

# --- level B
A1, p1 = 5 + I, 2 - I
ok("b1", A1 - p1 == 3 + 2 * I and sp.expand(-I * (A1 - p1)) == 2 - 3 * I and sp.expand(p1 - I * (A1 - p1)) == 4 - 4 * I
   and sp.expand(I * (A1 - p1)) == -2 + 3 * I and sp.expand(p1 + I * (A1 - p1)) == 2 * I)
ok("b1 dist", all(sp.Abs(v) == sp.sqrt(13) for v in (3 + 2 * I, 2 - 3 * I, -2 + 3 * I)))
m120 = cis(1, 120)
ok("b2 m", same(m120, -R(1, 2) + S3 / 2 * I))
ok("b2 f(4)", same(m120 * 4, -2 + 2 * S3 * I))
ok("b2 f(1+i)", same(m120 * (1 - I), (S3 - 1) / 2 + (S3 + 1) / 2 * I))
ok("b2 mid", same((4 + (-2 + 2 * S3 * I)) / 2, 1 + S3 * I) and same(1 + S3 * I, cis(2, 60)))
ok("b2 mod", sp.simplify(sp.expand(((S3 - 1) ** 2 + (S3 + 1) ** 2) / 4) - 2) == 0)
fb = lambda z: I * z + 3
gb = lambda z: I * (z + 3)
ok("b3 images", sp.expand(fb(1 + I)) == 2 + I and sp.expand(gb(1 + I)) == -1 + 4 * I)
p3 = sp.simplify(3 / (1 - I))
ok("b3 fixed", same(p3, R(3, 2) + R(3, 2) * I) and same(fb(p3), p3))
d4 = (4 + 2 * I) - (1 + I)
ok("b4 d", d4 == 3 + I and sp.expand(I * d4) == -1 + 3 * I)
C4, D4 = sp.expand(4 + 2 * I + I * d4), sp.expand(1 + I + I * d4)
ok("b4 CD", (C4, D4) == (3 + 5 * I, 4 * I))
ok("b4 area", sp.Abs(d4) ** 2 == 10 and area([1 + I, 4 + 2 * I, C4, D4]) == 10)
ok("b4 center", (1 + I + C4) / 2 == 2 + 3 * I == (4 + 2 * I + D4) / 2)
C4b, D4b = sp.expand(4 + 2 * I - I * d4), sp.expand(1 + I - I * d4)
ok("b4 other", (C4b, D4b) == (5 - I, 2 - 2 * I) and area([1 + I, 4 + 2 * I, C4b, D4b]) == 10)
a5s = sp.expand(((4 + 3 * I) - (2 + I)) / I)
b5s = sp.expand(2 + I - a5s)
ok("b5 ab", (a5s, b5s) == (2 - 2 * I, 3 * I))
ok("b5 checks", sp.expand(a5s * (1 + I) + b5s) == 4 + 3 * I and sp.expand(a5s + b5s) == 2 + I)
ok("b5 polar", same(a5s, cis(2 * S3 / S3 * sp.sqrt(2), -45) * 2 / 1 if False else cis(2 * sp.sqrt(2), -45)))
p5b = sp.simplify(sp.expand_complex(b5s / (1 - a5s)))
ok("b5 fixed", same(p5b, R(6, 5) - R(3, 5) * I) and same(a5s * p5b + b5s, p5b))

# --- level C
ok("c1 area factor", sp.simplify(sp.expand_complex(sp.Abs(3 * (sp.cos(al) + I * sp.sin(al))) ** 2) - 9) == 0)
poly = [1, 2, 3, 4 + I]
# the actual polygon of 2025/8 Q3: w^3 = z1+z2 = 8i and z = 2cis(90k)
z2c = sp.simplify(sp.expand_complex((-19 + 4 * I) / (2 + 3 * I)))
ok("c1 z2 and sum", z2c == -2 + 5 * I and sp.expand(2 + 3 * I + z2c) == 8 * I)
hexa = [cis(2, d) for d in (0, 30, 90, 150, 180, 270)]
ok("c1 w roots", all(same(cis(2, d) ** 3, 8 * I) for d in (30, 150, 270)))
ok("c1 scale", all(abs(sp.N(area([q * 3 * cis(1, d) for q in hexa]) - 9 * area(hexa))) < 1e-9 for d in (0, 17, 200)))
# extra aside from plan: not used in lesson text. 
# c2
Ac, Bc = 2, 2 * I
ok("c2 roots", sp.expand((zq - 2) * (zq - 2 * I) - (zq ** 2 - zq * (2 + 2 * I) + 4 * I)) == 0)
Cc = sp.expand(Bc + I * (Bc - Ac)); Dc = sp.expand(Ac + I * (Bc - Ac))
ok("c2 CD", (Cc, Dc) == (-2, -2 * I))
Cs = sp.expand(Bc - I * (Bc - Ac)); Ds = sp.expand(Ac - I * (Bc - Ac))
ok("c2 other side", (Cs, Ds) == (2 + 4 * I, 4 + 2 * I))
ok("c2 8", all(same((cis(2, 45 * k)) ** 8, 256) for k in range(8)) and 2 ** 8 == 256)
ok("c2 8 alpha", all(same((cis(2, 45 + 90 * k)) ** 8, 256) for k in range(4)))
ok("c2 alpha only 45", [x for x in [sp.Rational(k, 2) for k in range(1, 180)] if abs(complex(sp.N(cis(2, x) ** 8)) - 256) < 1e-6] == [45])
ok("c2 n=24", all(same(cis(2, 15 + 90 * k) ** 24, 2 ** 24) and same(cis(2, 90 * k) ** 24, 2 ** 24) for k in range(4)))
ok("c2 b", 2 ** 24 == 16777216)
ok("c2 min n", min(n for n in range(1, 200) if (15 * n) % 360 == 0 and (90 * n) % 360 == 0) == 24)
# n=8 check that other alpha fail
ok("c2 n=8 alpha 15 fails", not same(cis(2, 15) ** 8, 256))
# c3
Oc, Bc3, Cc3 = 0, 4, 2 + 2 * S3 * I
ok("c3 equilateral", sp.simplify(sp.Abs(Cc3) - 4) == 0 and sp.simplify(sp.Abs(Cc3 - 4) - 4) == 0)
M = sp.simplify((Oc + Bc3 + Cc3) / 3)
ok("c3 M", same(M, 2 + 2 * S3 / 3 * I))
rot = lambda z: M + cis(1, 120) * (z - M)
ok("c3 O->B", same(rot(0), 4))
ok("c3 B->C", same(rot(4), Cc3))
ok("c3 C->O", same(rot(Cc3), 0))
ok("c3 O-M", same(0 - M, -2 - 2 * S3 / 3 * I))
ok("c3 O-M * w", same((0 - M) * cis(1, 120), 2 - 2 * S3 / 3 * I))
ok("c3 B-M * w", same((4 - M) * cis(1, 120), 4 * S3 / 3 * I))
ok("c3 C-M", same(Cc3 - M, 4 * S3 / 3 * I))
ok("c3 C-M * w", same((Cc3 - M) * cis(1, 120), -2 - 2 * S3 / 3 * I))

# --- quiz
ok("q2", same(-R(1, 2) + S3 / 2 * I, cis(1, 120)) and same(2 * I, cis(2, 90)))
pq = 2 + I
fq = sp.expand(pq + I * (u - pq))
ok("q3", sp.expand(fq - (I * u + 3 - I)) == 0 and sp.expand((I * u + 3 - I).subs(u, pq)) == pq)
ok("q4", sp.Abs(3 - 4 * I) ** 2 * 10 == 250)
ok("q5", sp.expand(I * sp.conjugate(3 + I)) == 1 + 3 * I and -sp.conjugate(3 + I) == -3 + I)
ok("q6", sp.expand(2 + I + I * (2 + I)) == 1 + 3 * I and sp.expand(I * (2 + I)) == -1 + 2 * I)
ok("q7", sp.expand(a1) == a1 and sp.expand(2 * (u + I) + 1) == 2 * u + 1 + 2 * I and sp.expand((2 * u + 1) + I) == 2 * u + 1 + I)
ok("q7 differ", sp.expand((2 * u + 1 + I) - (2 * u + 1 + 2 * I)) != 0)

# inverse / find a,b
fq8 = lambda z: (1 + I) * z + 2
ok("q8", sp.expand(fq8(3 + I)) == 4 + 4 * I and same((4 + 4 * I - 2) * (1 - I) / 2, 3 + I) and same((4 + 4 * I - 2) / (1 + I), 3 + I))
ok("q9", same(cis(1, 60) * cis(1, 30), I))
f1_, f2_ = 2 + I, 4 + 3 * I
ok("q1", (2 + 3 * I) + (5 + 2 * I) == 7 + 5 * I and sp.Abs(R(1, 3) * (3 + 4 * I)) == R(5, 3))
ok("two fixed points force identity", sp.solve([aa * 2 + bb - 2, aa * (1 + I) + bb - (1 + I)], [aa, bb]) == {aa: 1, bb: 0})
ok("sec8 a,b", sp.simplify((f2_ - f1_) / ((1 + I) - 1)) == 2 - 2 * I)
ok("sec8 inverse", sp.simplify(((a * u + b) - b) / a - u) == 0)

print(f"\n{count} checks passed")
