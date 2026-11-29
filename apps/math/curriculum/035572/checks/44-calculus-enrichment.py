"""Checks for lesson 44 (44-calculus-enrichment.md). Run: python3 -I 44-calculus-enrichment.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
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


def cbrt(v):
    """Real cube root (odd root): the definition for q = 3 in the syllabus."""
    v = sp.nsimplify(v)
    return sp.real_root(v, 3)


def rpow(v, p, q):
    """x^(p/q) = q-th root of x^p, p/q reduced, q > 0 (syllabus p. 10, footnote 4). Odd q only for negatives."""
    assert sp.gcd(p, q) == 1 and q > 0
    return sp.real_root(sp.Rational(v) ** p, q)


x, h = sp.symbols("x h", real=True)
xp = sp.symbols("xp", positive=True)
r2 = sp.sqrt(2)

# ---------------- section 1: irrational exponent ----------------
ok("1.414 < sqrt2 < 1.415", 1.414 < r2 < 1.415)
ok("1.414^2 = 1.999396", sp.Rational("1.414") ** 2 == sp.Rational("1.999396"))
ok("1.415^2 = 2.002225", sp.Rational("1.415") ** 2 == sp.Rational("2.002225"))
lo, hi = sp.N(2 ** sp.Rational("1.414"), 8), sp.N(2 ** sp.Rational("1.415"), 8)
ok("2^1.414 ~ 2.66475", abs(lo - 2.66475) < 1e-4)
ok("2^1.415 ~ 2.66660", abs(hi - 2.66660) < 1e-4)
v = sp.N(2 ** r2, 12)
ok("example 1: 2.66 < 2^sqrt2 < 2.67 and between the bounds", 2.66 < v < 2.67 and lo < v < hi)
ok("2^1.4 ~ 2.6390, 2^1.41 ~ 2.6574", abs(sp.N(2 ** sp.Rational("1.4")) - 2.6390) < 1e-4 and abs(sp.N(2 ** sp.Rational("1.41")) - 2.6574) < 1e-4)
ok("2^1.41 < 2^sqrt2 (monotone)", sp.N(2 ** sp.Rational("1.41")) < v)

# sandwich converges: width shrinks
widths = [sp.N(2 ** (sp.Rational(int(r2 * 10**k) + 1, 10**k)) - 2 ** (sp.Rational(int(r2 * 10**k), 10**k)), 12) for k in range(1, 7)]
ok("sandwich widths decrease", all(widths[i] > widths[i + 1] for i in range(len(widths) - 1)))

# example 2
a_ = sp.Symbol("a_", positive=True)
same("2a symbolic (3^sqrt2)^sqrt8 = 3^4", sp.sqrt(2) * sp.sqrt(8), 4)
ok("2a = 81", sp.simplify(3 ** (r2 * sp.sqrt(8))) == 81)
ok("2b = 25", sp.simplify(5 ** (sp.sqrt(3) + 2 - sp.sqrt(3))) == 25)
ok("2c = 7", sp.simplify(7 ** (1 + r2 - r2)) == 7)
ok("2d: 4^sqrt2 = (2^sqrt2)^2 numerically", abs(sp.N(4 ** r2 - (2 ** r2) ** 2, 20)) < 1e-15)
ok("2d: 4^sqrt2 ~ 7.10", abs(sp.N(4 ** r2) - 7.10) < 0.005)
ok("2^sqrt2 ~ 2.665", abs(sp.N(2 ** r2) - 2.665) < 0.001)

# ---------------- section 2: rational power as a function ----------------
ok("(-8)^(1/3) = -2", rpow(-8, 1, 3) == -2)
ok("(-8)^(2/6) naive sixth root of 64 = 2, but reduced gives -2", sp.real_root(64, 6) == 2 and rpow(-8, 1, 3) == -2)
ok("(-8)^(2/3) = 4", rpow(-8, 2, 3) == 4)
ok("(-27)^(-1/3) = -1/3", rpow(-27, -1, 3) == sp.Rational(-1, 3))
ok("x^(2/3) >= 0 for sample negatives", all(rpow(v_, 2, 3) >= 0 for v_ in [-1, -8, -27, 5]))


# domain table, by testing the real-valued evaluation on sample points
def defined(p, q, v_):
    """Is x^(p/q) real for x = v_ (reduced, q>0)?"""
    if v_ == 0 and p < 0:
        return False
    if v_ == 0:
        return True
    if q % 2 == 1:
        return True
    return v_ > 0


for (p, q, dom) in [(2, 3, "R"), (3, 2, ">=0"), (-1, 3, "!=0"), (-3, 2, ">0"),
                    (3, 2, ">=0"), (-2, 3, "!=0"), (5, 3, "R"), (-1, 2, ">0"), (1, 4, ">=0"), (-3, 4, ">0"), (4, 5, "R")]:
    pts = [-2, -1, 0, 1, 2]
    for pt in pts:
        want = {"R": True, ">=0": pt >= 0, "!=0": pt != 0, ">0": pt > 0}[dom]
        ok(f"domain {p}/{q} at {pt}", defined(p, q, pt) == want)

# tangent to x^(2/3) at -8
f = x ** sp.Rational(2, 3)
fp = lambda t: sp.Rational(2, 3) * rpow(t, -1, 3)
ok("3c f(-8)=4", rpow(-8, 2, 3) == 4)
ok("3c f'(-8) = -1/3", fp(-8) == sp.Rational(-1, 3))
ok("3c tangent y = -x/3 + 4/3", sp.simplify(4 + sp.Rational(-1, 3) * (x + 8) - (-x / 3 + sp.Rational(4, 3))) == 0)

# ---------------- section 3: derivative of x^r ----------------
for r in [sp.Rational(2, 3), sp.Rational(-1, 2), sp.Rational(3, 2), sp.Rational(5, 3), sp.Rational(3, 4), sp.Rational(1, 3)]:
    same(f"(x^r)' = r x^(r-1), r={r}, x>0", sp.diff(xp ** r, xp), r * xp ** (r - 1))
    same(f"x^r = exp(r ln x), r={r}", xp ** r, sp.exp(r * sp.log(xp)))

# x<0, q odd: numeric derivative vs formula
for (p, q) in [(1, 3), (2, 3), (5, 3), (4, 3), (-1, 3), (-2, 3)]:
    r = sp.Rational(p, q)
    for x0 in [-8, -1, -27]:
        g = lambda t: rpow(t, p, q)
        eps = sp.Rational(1, 10**6)
        num = (sp.N(g(sp.Integer(x0) + eps) - g(sp.Integer(x0) - eps), 30)) / (2 * eps)
        form = sp.N(r * rpow(x0, p - q, q), 30)
        ok(f"x<0 derivative p/q={p}/{q} at {x0}", abs(num - form) < 1e-6)
    ok(f"sign identity (-1)^(p-q) = (-1)^(p+1), q odd, p={p}", (-1) ** (p - q) == (-1) ** (p + 1))
    ok(f"x^(p/q) = (-1)^p |x|^(p/q) at -8, p/q={p}/{q}", rpow(-8, p, q) == sp.Integer(-1) ** p * rpow(8, p, q))

# behaviour at 0
ok("h^(r-1) -> 0 for r=4/3", sp.limit(h ** sp.Rational(1, 3), h, 0, "+") == 0)
ok("x^(1/3): quotient -> +oo from right", sp.limit(h ** sp.Rational(-2, 3), h, 0, "+") == sp.oo)
ok("x^(1/3): quotient 1/cbrt(h^2) > 0 on the left too", all(1 / rpow(v_, 2, 3) > 0 for v_ in [-1, -sp.Rational(1, 100), -sp.Rational(1, 10**6)]))
ok("x^(2/3): quotient h^(-1/3) negative on left, positive on right",
   all(1 / rpow(v_, 1, 3) < 0 for v_ in [-1, -sp.Rational(1, 1000)]) and all(1 / rpow(v_, 1, 3) > 0 for v_ in [1, sp.Rational(1, 1000)]))
ok("x^(2/3) quotient magnitude grows", abs(1 / rpow(sp.Rational(-1, 10**6), 1, 3)) > 99)
ok("x^(4/3): quotient h^(1/3) -> 0 both sides", abs(rpow(sp.Rational(1, 10**9), 1, 3)) < 0.01 and abs(rpow(sp.Rational(-1, 10**9), 1, 3)) < 0.01)

# section 4: the two basic functions (use x>0 and x<0 via explicit real-root forms)
xr = sp.symbols("xr", real=True, nonzero=True)
f13 = sp.real_root(xr, 3)
f23 = sp.real_root(xr, 3) ** 2
same("f=x^(1/3): f' = 1/(3 cbrt(x^2)) (x<0 sample -8)", sp.diff(f13, xr).subs(xr, -8), sp.Rational(1, 12))
same("f=x^(1/3): f'(x)=1/3 x^(-2/3) at 8", sp.diff(f13, xr).subs(xr, 8), sp.Rational(1, 12))
for t in [-27, -8, -1, 1, 8, 27]:
    fpp = sp.diff(f13, xr, 2).subs(xr, t)
    same(f"f''= -2/9 x^(-5/3) at {t}", fpp, sp.Rational(-2, 9) * rpow(t, -5, 3))
    ok(f"f'' sign of x^(1/3) at {t}", (fpp > 0) == (t < 0))
    f23pp = sp.diff(f23, xr, 2).subs(xr, t)
    same(f"(x^(2/3))'' = -2/9 x^(-4/3) at {t}", f23pp, sp.Rational(-2, 9) * rpow(t, -4, 3))
    ok(f"(x^(2/3))'' < 0 at {t}", f23pp < 0)
    ok(f"(x^(2/3))' sign at {t}", (sp.diff(f23, xr).subs(xr, t) > 0) == (t > 0))

# ---------------- example 4: x^(4/3) - 4 x^(1/3) ----------------
F = lambda t: rpow(t, 4, 3) - 4 * rpow(t, 1, 3)
Fe = sp.real_root(xr, 3) ** 4 - 4 * sp.real_root(xr, 3)
ok("ex4: f(0)=0, f(4)=0", F(0) == 0 and F(4) == 0)
ok("ex4: f = x^(1/3)(x-4)", all(sp.simplify(F(t) - rpow(t, 1, 3) * (t - 4)) == 0 for t in [-8, -1, 1, 4, 27, 8]))
fp4 = sp.diff(Fe, xr)
for t in [-8, -1, 2, 8]:
    same(f"ex4: f'(x) = 4/3 x^(-2/3)(x-1) at {t}", fp4.subs(xr, t), sp.Rational(4, 3) * rpow(t, -2, 3) * (t - 1))
ok("ex4: f'<0 for x<1 (x!=0)", all(fp4.subs(xr, t) < 0 for t in [-5, -1, sp.Rational(-1, 100), sp.Rational(1, 2), sp.Rational(9, 10)]))
ok("ex4: f'>0 for x>1", all(fp4.subs(xr, t) > 0 for t in [sp.Rational(11, 10), 2, 8]))
ok("ex4: f'(1)=0, f(1)=-3", fp4.subs(xr, 1) == 0 and F(1) == -3)
fpp4 = sp.diff(Fe, xr, 2)
for t in [-8, -3, -1, 1, 5]:
    same(f"ex4: f'' = 4/9 x^(-5/3)(x+2) at {t}", fpp4.subs(xr, t), sp.Rational(4, 9) * rpow(t, -5, 3) * (t + 2))
ok("ex4: f'' signs", fpp4.subs(xr, -3) > 0 and fpp4.subs(xr, -1) < 0 and fpp4.subs(xr, 1) > 0 and fpp4.subs(xr, -2) == 0)
ok("ex4: f(-2) = 6 cbrt2 ~ 7.56", sp.simplify(F(-2) - 6 * sp.cbrt(2)) == 0 and abs(sp.N(F(-2)) - 7.56) < 0.01)
ok("ex4: vertical tangent quotient -> -oo both sides", all((F(t) / t) < 0 and abs(F(t) / t) > 100 for t in [sp.Rational(1, 10**6), sp.Rational(-1, 10**6)]))
ok("ex4: f -> +oo at both ends", F(10**9) > 10**9 and F(-10**9) > 10**9)
ok("ex4: minimum value -3 is global on samples", all(F(t) >= -3 for t in [-5, -1, 0, sp.Rational(1, 2), 1, 2, 4, 10]))

# ---------------- example 5: integrals ----------------
t = sp.symbols("t", positive=True)
ok("5a antiderivative", sp.simplify(sp.diff(sp.Rational(3, 5) * t ** sp.Rational(5, 3), t) - t ** sp.Rational(2, 3)) == 0)
ok("5a = 96/5", sp.integrate(t ** sp.Rational(2, 3), (t, 0, 8)) == sp.Rational(96, 5))
G = lambda u: (2 * u - 1) ** sp.Rational(3, 2) / 3
same("5b antiderivative", sp.diff(G(t), t), (2 * t - 1) ** sp.Rational(1, 2))
ok("5b = 26/3", G(5) - G(1) == sp.Rational(26, 3) and sp.integrate(sp.sqrt(2 * t - 1), (t, 1, 5)) == sp.Rational(26, 3))
ok("5c F(8)=12", sp.Rational(3, 4) * rpow(8, 4, 3) == 12)
ok("5c F(-8)=12", sp.Rational(3, 4) * rpow(-8, 4, 3) == 12)
ok("5c integral = 0", sp.Rational(3, 4) * rpow(8, 4, 3) - sp.Rational(3, 4) * rpow(-8, 4, 3) == 0)
ok("5c area = 24", 2 * sp.integrate(t ** sp.Rational(1, 3), (t, 0, 8)) == 24)
ok("5 general rule: (x^(r+1)/(r+1))' = x^r", all(sp.simplify(sp.diff(t ** (r + 1) / (r + 1), t) - t ** r) == 0 for r in [sp.Rational(1, 2), sp.Rational(-3, 4), sp.Rational(5, 3)]))
k_, b_, r_ = sp.symbols("k_ b_ r_", positive=True)
same("5 linear inner rule", sp.diff((k_ * t + b_) ** (r_ + 1) / (k_ * (r_ + 1)), t), (k_ * t + b_) ** r_)

# ---------------- example 6 ----------------
ok("6a area = 1/4", sp.integrate(t ** sp.Rational(1, 3) - t, (t, 0, 1)) == sp.Rational(1, 4))
ok("6a cbrt x > x at 1/8", sp.Rational(1, 2) > sp.Rational(1, 8))
ok("6b C = 3", sp.Rational(3, 4) * rpow(8, 4, 3) + 3 == 15)

# ---------------- example 7 (syllabus appendix 2, example 4, p. 33) ----------------
R = sp.Rational
ok("7: common points (-1,-1),(0,0),(1,1)", all(rpow(u, 3, 5) == u and rpow(u, 5, 3) == u for u in [-1, 0, 1]))
ok("7: (1/32)^(3/5) = 1/8 > 1/32", rpow(R(1, 32), 3, 5) == R(1, 8) and R(1, 8) > R(1, 32))
ok("7: (1/8)^(5/3) = 1/32 < 1/8", rpow(R(1, 8), 5, 3) == R(1, 32) and R(1, 32) < R(1, 8))
ok("7: 32^(3/5) = 8 < 32, 8^(5/3) = 32 > 8", rpow(32, 3, 5) == 8 and rpow(8, 5, 3) == 32)
ok("7: x^(3/5) > x^(5/3) on (0,1), reversed for x>1",
   all(sp.N(rpow(u, 3, 5) - rpow(u, 5, 3)) > 0 for u in [R(1, 100), R(1, 3), R(9, 10)])
   and all(sp.N(rpow(u, 3, 5) - rpow(u, 5, 3)) < 0 for u in [R(11, 10), 2, 50]))
ok("7: both odd", all(rpow(-u, 3, 5) == -rpow(u, 3, 5) and rpow(-u, 5, 3) == -rpow(u, 5, 3) for u in [R(1, 32), 1, 32, R(1, 8), 8]))
ok("7: x^(5/3) quotient h^(2/3) -> 0 both sides", all(abs(sp.N(rpow(u, 5, 3) / u)) < 1e-3 for u in [R(1, 10**6), R(-1, 10**6)]))
ok("7: x^(3/5) quotient 1/h^(2/5) -> +oo both sides", all(sp.N(rpow(u, 3, 5) / u) > 100 for u in [R(1, 10**6), R(-1, 10**6)]))

# ---------------- exercises, level a ----------------
for (p, q, dom) in [(3, 2, ">=0"), (-2, 3, "!=0"), (5, 3, "R"), (-1, 2, ">0"), (1, 4, ">=0")]:
    for pt in [-2, -1, 0, 1, 2]:
        want = {"R": True, ">=0": pt >= 0, "!=0": pt != 0, ">0": pt > 0}[dom]
        ok(f"a1 domain {p}/{q} at {pt}", defined(p, q, pt) == want)
ok("a2a = 8", sp.simplify(2 ** (sp.sqrt(3) * sp.sqrt(3))) == 8)
ok("a2b = 1", sp.simplify(3 ** (sp.sqrt(5) - sp.sqrt(5))) == 1)
ok("a2c = 1", sp.simplify(9 ** r2 / 3 ** sp.sqrt(8)) == 1 and sp.sqrt(8) == 2 * r2)
ok("a2c numeric", abs(sp.N(9 ** r2 / 3 ** sp.sqrt(8), 20) - 1) < 1e-15)
ok("a2d = 16^sqrt2", abs(sp.N(2 ** r2 * 8 ** r2 - 16 ** r2, 20)) < 1e-12)
a3a = sp.Rational(5, 3) * rpow(-8, 2, 3)
ok("a3a f'(-8) = 20/3", a3a == sp.Rational(20, 3))
ok("a3a symbolic check", sp.diff(xp ** sp.Rational(5, 3), xp).subs(xp, 8) == sp.Rational(5, 3) * 4)
ok("a3b g'(4) = -1/16", sp.diff(xp ** sp.Rational(-1, 2), xp).subs(xp, 4) == sp.Rational(-1, 16))
ok("a3c h'(16) = 3/2", sp.diff(4 * xp ** sp.Rational(3, 4), xp).subs(xp, 16) == sp.Rational(3, 2))
ok("a4a = 4", sp.integrate(t ** sp.Rational(-3, 4), (t, 1, 16)) == 4)
ok("a4b = 12", sp.integrate(t ** sp.Rational(-1, 3), (t, 1, 27)) == 12)
ok("a5: 1.4 < sqrt2 < 1.5", sp.Rational(14, 10) < r2 < sp.Rational(15, 10) and sp.Rational(14, 10) ** 2 == sp.Rational(196, 100) and sp.Rational(15, 10) ** 2 == sp.Rational(225, 100))
ok("a5: 3^1.4 > 4.65", sp.N(3 ** sp.Rational("1.4")) > 4.65)
ok("a5: 3^1.5 = 3 sqrt3 < 5.20", 3 ** sp.Rational(3, 2) == 3 * sp.sqrt(3) and sp.N(3 * sp.sqrt(3)) < 5.20)
ok("a5: 3^sqrt2 ~ 4.729", abs(sp.N(3 ** r2) - 4.729) < 0.001 and 4.65 < sp.N(3 ** r2) < 5.20)

# ---------------- level b ----------------
ok("b1 f(4)=8, f'(4)=3", 4 ** sp.Rational(3, 2) == 8 and sp.diff(xp ** sp.Rational(3, 2), xp).subs(xp, 4) == 3)
ok("b1 tangent y=3x-4", sp.simplify(8 + 3 * (x - 4) - (3 * x - 4)) == 0)
sol = sp.solve(sp.Eq(1 / (3 * sp.real_root(xr ** 2, 3)), sp.Rational(1, 12)), xr)
ok("b2 x = +-8", set(sol) == {-8, 8})
ok("b2 points", rpow(8, 1, 3) == 2 and rpow(-8, 1, 3) == -2)

B = lambda u: rpow(u, 5, 3) - 5 * rpow(u, 2, 3)
Be = sp.real_root(xr, 3) ** 5 - 5 * sp.real_root(xr, 3) ** 2
ok("b3 f=x^(2/3)(x-5)", all(sp.simplify(B(u) - rpow(u, 2, 3) * (u - 5)) == 0 for u in [-8, -1, 1, 5, 8]))
ok("b3 zeros 0,5", B(0) == 0 and B(5) == 0)
bp = sp.diff(Be, xr)
for u in [-8, -1, 1, 3, 8]:
    same(f"b3 f' at {u}", bp.subs(xr, u), sp.Rational(5, 3) * rpow(u, -1, 3) * (u - 2))
ok("b3 signs: + on x<0, - on (0,2), + on x>2", bp.subs(xr, -1) > 0 and bp.subs(xr, 1) < 0 and bp.subs(xr, 3) > 0 and bp.subs(xr, 2) == 0)
ok("b3 f(2) = -3*2^(2/3) ~ -4.76", sp.simplify(B(2) + 3 * sp.cbrt(4)) == 0 and abs(sp.N(B(2)) + 4.76) < 0.01)
ok("b3 cusp quotient -> +oo left, -oo right", B(sp.Rational(-1, 10**6)) / sp.Rational(-1, 10**6) > 100 and B(sp.Rational(1, 10**6)) / sp.Rational(1, 10**6) < -100)
ok("b3 ends: f->+oo, f->-oo", B(10**9) > 0 and B(-10**9) < 0)
ok("b3 (0,0) is a local max", all(B(u) < 0 for u in [sp.Rational(-1, 100), sp.Rational(1, 100), sp.Rational(-1, 10**4), sp.Rational(1, 10**4)]))
ok("b4 = 156/5", sp.integrate(t ** sp.Rational(1, 3) + t ** sp.Rational(2, 3), (t, 0, 8)) == sp.Rational(156, 5))
bb = lambda u: sp.Rational(3, 8) * rpow(2 * u + 1, 4, 3)
ok("b5 antiderivative derivative", all(abs(sp.N((bb(u + sp.Rational(1, 10**6)) - bb(u - sp.Rational(1, 10**6))) / sp.Rational(2, 10**6) - rpow(2 * u + 1, 1, 3), 20)) < 1e-6 for u in [-1, 0, 3, 13]))
ok("b5 = 30", bb(13) - bb(-1) == 30 and rpow(27, 4, 3) == 81 and rpow(-1, 4, 3) == 1)

# ---------------- level c ----------------
cf = lambda u: sp.real_root(u, 3) ** 2 * sp.exp(-u)
cfe = sp.real_root(xr, 3) ** 2 * sp.exp(-xr)
cp = sp.diff(cfe, xr)
for u in [-8, -1, sp.Rational(1, 3), 1, 2]:
    same(f"c1 f'({u})", cp.subs(xr, u), sp.exp(-u) * rpow(u, -1, 3) * (sp.Rational(2, 3) - u))
ok("c1 signs", cp.subs(xr, -1) < 0 and cp.subs(xr, sp.Rational(1, 3)) > 0 and cp.subs(xr, 1) < 0 and cp.subs(xr, sp.Rational(2, 3)) == 0)
ok("c1 f(2/3) ~ 0.392", abs(sp.N(cf(sp.Rational(2, 3))) - 0.392) < 0.001)
ok("c1 f(2/3) formula", sp.simplify(cf(sp.Rational(2, 3)) - sp.Rational(2, 3) ** sp.Rational(2, 3) * sp.exp(-sp.Rational(2, 3))) == 0)
ok("c1 f>=0, f(0)=0", cf(0) == 0 and all(cf(u) > 0 for u in [-5, -1, 1, 3, 10]))
ok("c1 cusp quotient -> -oo left, +oo right", cf(sp.Rational(-1, 10**6)) / sp.Rational(-1, 10**6) < -99 and cf(sp.Rational(1, 10**6)) / sp.Rational(1, 10**6) > 99)
ok("c1 limit x->oo is 0", sp.limit(sp.exp(-t) * t ** sp.Rational(2, 3), t, sp.oo) == 0)
ok("c1 x->-oo is +oo", cf(-50) > cf(-10) > cf(-1))
ok("c1 max at 2/3 is local only", cf(-1) > cf(sp.Rational(2, 3)) and cf(sp.Rational(2, 3)) > cf(sp.Rational(1, 2)) and cf(sp.Rational(2, 3)) > cf(1))
ok("c1 (0,0) is global min", all(cf(u) >= 0 for u in [-3, -1, 0, 1, 5]))

ok("c2 intersections x^(1/3)=x^3 at -1,0,1", all(rpow(u, 1, 3) == u ** 3 for u in [-1, 0, 1]))
ok("c2 x^9 = x -> {0, 1, -1}", set(sp.solve(sp.Eq(x ** 9, x), x)) >= {0, 1, -1} and [u for u in sp.solve(sp.Eq(x ** 9, x), x) if u.is_real] != [])
ok("c2 cbrt x > x^3 at 1/8", sp.Rational(1, 2) > sp.Rational(1, 8) ** 3)
ok("c2 area = 1", 2 * sp.integrate(t ** sp.Rational(1, 3) - t ** 3, (t, 0, 1)) == 1)
ok("c2 symmetry: integrand odd", all(rpow(-u, 1, 3) - (-u) ** 3 == -(rpow(u, 1, 3) - u ** 3) for u in [1, 2, 8]))
ok("c3 (sqrt2^sqrt2)^sqrt2 = 2", sp.simplify((r2 ** r2) ** r2 - 2) == 0 and abs(sp.N((r2 ** r2) ** r2, 20) - 2) < 1e-15)
ok("c3 sqrt2^sqrt2 ~ 1.6325", abs(sp.N(r2 ** r2) - 1.6325) < 0.0001)

# ---------------- quiz ----------------
ok("q1 = 25", sp.simplify(5 ** (r2 * r2)) == 25)
ok("q2 2.66 < 2^sqrt2 < 2.67", 2.66 < sp.N(2 ** r2) < 2.67)
for (p, q, dom) in [(-3, 4, ">0"), (4, 5, "R")]:
    for pt in [-2, -1, 0, 1, 2]:
        want = {"R": True, ">0": pt > 0}[dom]
        ok(f"q3 domain {p}/{q} at {pt}", defined(p, q, pt) == want)
same("q4 (x^(3/4))'", sp.diff(xp ** sp.Rational(3, 4), xp), sp.Rational(3, 4) * xp ** sp.Rational(-1, 4))
ok("q5 = 2/3", sp.integrate(sp.sqrt(t), (t, 0, 1)) == sp.Rational(2, 3))

# ---------------- mistakes ----------------
ok("m7 int (2x-1)^(1/2) has 1/3 not 2/3", sp.simplify(sp.diff((2 * t - 1) ** sp.Rational(3, 2) / 3, t) - sp.sqrt(2 * t - 1)) == 0 and sp.simplify(sp.diff(sp.Rational(2, 3) * (2 * t - 1) ** sp.Rational(3, 2), t) - sp.sqrt(2 * t - 1)) != 0)

print(f"\nall {count} checks passed")
