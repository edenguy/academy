"""Checks for lesson 571-61-integral-composite.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-61-integral-composite.py
"""
import sympy as sp

x = sp.Symbol("x", real=True)
a, b, t = sp.symbols("a b t", positive=True)

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(p, q):
    return sp.simplify(p - q) == 0


def anti(F, f):
    """F is an antiderivative of f."""
    return same(sp.diff(F, x), f)


def I(f, lo, hi, v=x):
    return sp.integrate(f, (v, lo, hi))


R = sp.Rational

# ---- explanation ----
m, n = sp.symbols("m n", positive=True)
ok("linear power rule", anti((m * x + b) ** (n + 1) / (m * (n + 1)), (m * x + b) ** n))
ok("linear, n=-2", anti(-1 / (m * (m * x + b)), 1 / (m * x + b) ** 2))
ok("sec4: constant fix", anti((x**2 + 1) ** 4 / 8, x * (x**2 + 1) ** 3))
g = sp.Function("g")(x)
ok("pattern g*g'", anti(g**2 / 2, g * sp.diff(g, x)))
ok("pattern f^2*f'", anti(g**3 / 3, g**2 * sp.diff(g, x)))
ok("pattern u'/u^2", anti(-1 / g, sp.diff(g, x) / g**2))

# ---- examples ----
ok("ex1a", anti((2 * x + 1) ** 4 / 8, (2 * x + 1) ** 3))
ok("ex1b", anti(-((5 - x) ** 5) / 5, (5 - x) ** 4))
ok("ex2a", anti(-2 / (3 * x - 1), 6 / (3 * x - 1) ** 2))
ok("ex2b", I(6 / (3 * x - 1) ** 2, 1, 3) == R(3, 4))
ok("ex3a", anti((x**2 + 1) ** 4 / 4, 2 * x * (x**2 + 1) ** 3))
ok("ex3b", anti((x**3 - 4) ** 6 / 18, x**2 * (x**3 - 4) ** 5))
ok("ex4", anti(-1 / (3 * (x**3 + 1)), x**2 / (x**3 + 1) ** 2) and I(x**2 / (x**3 + 1) ** 2, 0, 2) == R(8, 27))
f5 = 4 - 2 / (x**2 + 1)
ok("ex5", anti(f5, 4 * x / (x**2 + 1) ** 2) and f5.subs(x, 1) == 3)
ok("ex6", R(3**2 - 1**2, 2) == 4 and -R(1, 3) + 1 == R(2, 3))
# a concrete g with g(0)=1, g(2)=3, positive: g = x + 1
ok("ex6: concrete g", I((x + 1) * 1, 0, 2) == 4 and I(1 / (x + 1) ** 2, 0, 2) == R(2, 3))
f7 = 2 * (x + 1) / (x**2 + 2 * x) ** 2
ok("ex7 (2025-6 Q1d3)", anti(-1 / (x**2 + 2 * x), f7) and I(f7, 1, 4) == R(7, 24))
f8 = (x**2 - a**2) / (x - 4) ** 2
g8 = x**2 / (x - 4) ** 2
ok("ex8 (2023-8 Q6b1)", same(g8 - f8, a**2 / (x - 4) ** 2))
ok("ex8 (2023-8 Q6b2)", same(I(g8 - f8, 0, 1), a**2 / 12))

# ---- practice A ----
ok("A1", anti((3 * x - 2) ** 5 / 15, (3 * x - 2) ** 4))
ok("A2", anti(-((1 - 2 * x) ** 4) / 8, (1 - 2 * x) ** 3))
ok("A3", anti(-2 / (2 * x + 1), 4 / (2 * x + 1) ** 2))
ok("A4", I((2 * x + 1) ** 2, 0, 1) == R(13, 3))
ok("A5", anti((x**2 - 3) ** 5 / 5, 2 * x * (x**2 - 3) ** 4))

# ---- practice B ----
ok("B1", anti((x**3 + 2) ** 4 / 12, x**2 * (x**3 + 2) ** 3))
ok("B2", I((2 * x + 1) * (x**2 + x) ** 2, 0, 1) == R(8, 3))
fb3 = x / (x**2 + 1) ** 2
ok("B3", sp.solve(fb3, x) == [0] and anti(-1 / (2 * (x**2 + 1)), fb3) and I(fb3, 0, 2) == R(2, 5))
fb4 = (2 * x - 3) ** 3 + 4
ok("B4", anti(fb4, 6 * (2 * x - 3) ** 2) and fb4.subs(x, 2) == 5)
ok("B5", R((-1) ** 2 - 2**2, 2) == R(-3, 2) and R((-1) ** 3 - 2**3, 3) == -3)
# a concrete g with g(1)=2, g(3)=-1: the line through the two points
gl = 2 - R(3, 2) * (x - 1)
ok("B5: concrete g", gl.subs(x, 3) == -1 and I(gl * sp.diff(gl, x), 1, 3) == R(-3, 2) and I(gl**2 * sp.diff(gl, x), 1, 3) == -3)

# ---- practice C ----
# C1: 2024-8 Q6d
A = sp.Symbol("A", real=True)
fa = (x - 1) / (x - A) ** 3
ok("C1: only a=1 has no zero", all(fa.subs({A: v, x: 1}) == 0 for v in (-1, R(1, 2), 2)))
fc1 = 1 / (x - 1) ** 2
ok("C1: f for a=1", same(sp.cancel(fa.subs(A, 1)), fc1))
ok("C1: asymptote", sp.limit(fc1 - b, x, sp.oo) == -b)
tt = sp.Symbol("tt", real=True)
area = sp.simplify(-1 / (x - 1)).subs(x, 5) - (-1 / (tt - 1))
ok("C1: area expression", same(area, -R(1, 4) + 1 / (tt - 1)) and I(fc1, R(3, 2), 5) == R(7, 4))
ok("C1: t", sp.solve(sp.Eq(area, R(7, 4)), tt) == [R(3, 2)])
ok("C1: b", sp.solve(sp.Eq(fc1.subs(x, R(3, 2)) - b, 0), b) == [4])
# C2: 2025-1 Q1d(2)-(3): only the values of f at the ends matter
ok("C2: integral", R((-6) ** 3, 3) - R(6**3, 3) == -144)
# an odd model with max (-3,6), min (3,-6) and asymptote y=0
fm = -36 * x / (x**2 + 9)
ok("C2: model fits the data", fm.subs(x, 3) == -6 and sp.diff(fm, x).subs(x, 3) == 0 and sp.limit(fm, x, sp.oo) == 0
   and same(fm.subs(x, -x), -fm))
gm = fm**2 * sp.diff(fm, x)
ok("C2: model zeros", sorted(sp.solve(gm, x)) == [-3, 0, 3])
ok("C2: model area", I(gm, -3, 3) == -144 and gm.subs(x, 1) < 0 and gm.subs(x, 4) > 0 and gm.subs(x, -4) > 0)
# C3: 2026-6 Q6d
g3 = 6 * x / (x - 3) ** 2 + R(1, 2)
ok("C3: g", same(g3, (x + 3) ** 2 / (2 * (x - 3) ** 2)))
ok("C3: g'", same(sp.diff(g3, x), -6 * (x + 3) / (x - 3) ** 3))
h3 = g3 * sp.diff(g3, x)
ok("C3: signs", h3.subs(x, -4) < 0 and h3.subs(x, 0) > 0 and h3.subs(x, 4) < 0 and sp.solve(h3, x) == [-3])
ok("C3: values", g3.subs(x, -9) == R(1, 8) and g3.subs(x, -3) == 0 and g3.subs(x, 0) == R(1, 2))
ok("C3: pieces", I(h3, -9, -3) == R(-1, 128) and I(h3, -3, 0) == R(1, 8))
ok("C3: area", sp.Abs(I(h3, -9, -3)) + sp.Abs(I(h3, -3, 0)) == R(17, 128))
# C4: 2025-8 Q6b-c
f4 = 2 * a * x / (x**2 - 16) ** 2
ok("C4: f(-2)", same(f4.subs(x, -2), -a / 36))
ok("C4: a", sp.solve(sp.Eq(f4.subs(x, -2) + 1, 0), a) == [36])
g4 = -36 / (x**2 - 16) + x + 2
ok("C4: g", anti(g4, f4.subs(a, 36) + 1) and g4.subs(x, 2) == 7)
d4 = sp.diff(g4, x)
ok("C4: x=-2 is an extremum", d4.subs(x, -2) == 0 and d4.subs(x, -3) * d4.subs(x, -1) < 0)

# ---- common mistakes ----
ok("m1", not anti((2 * x + 1) ** 4 / 4, (2 * x + 1) ** 3))
ok("m3", not anti((x**2 + 1) ** 4 / (8 * x), (x**2 + 1) ** 3))

# ---- self-check ----
ok("q1", anti((4 * x + 1) ** 3 / 12, (4 * x + 1) ** 2))
ok("q3", anti(-1 / (x**2 + 5), 2 * x / (x**2 + 5) ** 2))
ok("q4", R(4**2 - 2**2, 2) == 6)
ok("q5", (-1 / (x - 1)).subs(x, 2) - (-1 / (x - 1)).subs(x, 0) == -2)
ok("q6", I((1 - x) ** 3, 0, 1) == R(1, 4))

print(f"\n{count} checks passed")
