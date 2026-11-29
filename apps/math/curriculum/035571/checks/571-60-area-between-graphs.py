"""Checks for lesson 571-60-area-between-graphs.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-60-area-between-graphs.py
"""
import sympy as sp

x = sp.Symbol("x", real=True)
k = sp.Symbol("k", positive=True)

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(p, q):
    return sp.simplify(p - q) == 0


def I(f, lo, hi, v=x):
    return sp.integrate(f, (v, lo, hi))


def between(f, g, lo=None, hi=None):
    """Area between two graphs: split at the real intersection points."""
    zs = sorted(z for z in sp.solve(f - g, x) if z.is_real)
    if lo is None:
        lo, hi = zs[0], zs[-1]
    pts = [lo] + [z for z in zs if lo < z < hi] + [hi]
    return sum(sp.Abs(I(f - g, p, q)) for p, q in zip(pts, pts[1:]))


R = sp.Rational

# ---- examples ----
ok("ex1", sp.solve(x**2 - x - 2, x) == [-1, 2] and I(x + 2 - x**2, -1, 2) == R(9, 2) and between(x**2, x + 2) == R(9, 2))
ok("ex2", sp.solve(sp.Eq(x**2, 8 - x**2), x) == [-2, 2] and 2 * I(8 - 2 * x**2, 0, 2) == R(64, 3) and between(x**2, 8 - x**2) == R(64, 3))
ok("ex3", sp.solve(x**2 - 2 * x - 3, x) == [-1, 3] and sp.expand(2 * x - 1 - (x**2 - 4)) == -x**2 + 2 * x + 3
   and I(-x**2 + 2 * x + 3, -1, 3) == R(32, 3))
ok("ex4", sp.solve(x**3 - x, x) == [-1, 0, 1] and I(x - x**3, 0, 1) == R(1, 4) and I(x**3 - x, -1, 0) == R(1, 4) and between(x**3, x) == R(1, 2))
ok("ex5", sp.discriminant(x**2 - x + 2, x) == -7 and I(x**2 - x + 2, 0, 3) == R(21, 2))
tan6 = 4 * (x - 2) + 4
ok("ex6: tangent", sp.diff(x**2, x).subs(x, 2) == 4 and sp.expand(tan6) == 4 * x - 4 and sp.solve(tan6, x) == [1])
ok("ex6: split", I(x**2, 0, 1) == R(1, 3) and I(x**2 - tan6, 1, 2) == R(1, 3))
ok("ex6: subtraction", I(x**2, 0, 2) - R(1, 2) * 1 * 4 == R(2, 3))
ok("ex7", sp.limit(4 / x**2 + 1, x, sp.oo) == 1 and I(4 / x**2, 1, 4) == 3)

# ---- practice A ----
ok("A1", between(x**2, sp.Integer(4)) == R(32, 3))
ok("A2", between(x**2, 2 * x) == R(4, 3))
ok("A3", between(x**2 + 1, 3 - x**2) == R(8, 3))
ok("A4", sp.discriminant(x**2 - x + 3, x) == -11 and I(x**2 - x + 3, 0, 2) == R(20, 3))
ok("A5", 10 - (-2) == 12)

# ---- practice B ----
ok("B1", sp.solve(sp.Eq(x**2 - 2 * x, 4 * x - x**2), x) == [0, 3] and I(6 * x - 2 * x**2, 0, 3) == 9)
h = x**3 - x**2 - 2 * x
H = x**4 / 4 - x**3 / 3 - x**2
ok("B2", sp.solve(h, x) == [-1, 0, 2] and h.subs(x, R(-1, 2)) == R(5, 8) and h.subs(x, 1) == -2
   and H.subs(x, -1) == R(-5, 12) and H.subs(x, 2) == R(-8, 3) and between(x**3 - x**2, 2 * x) == R(37, 12))
ok("B3", sp.expand(2 * (x - 1) + 2) == 2 * x and sp.factor(x**2 + 1 - 2 * x) == (x - 1) ** 2 and I(x**2 + 1 - 2 * x, 0, 1) == R(1, 3))
ok("B4", same(I(k * x - x**2, 0, k), k**3 / 6) and sp.solve(sp.Eq(k**3 / 6, R(9, 2)), k) == [3])
ok("B5", (9 - 5) - (3 - 2) == 3)

# ---- practice C ----
# C1: Bagrut 2025 summer A, Q1 c (3). Values read from the graphs.
f_a, fp_a, f_0, fp_0 = 5, 0, 4, 2
ok("C1: 3", (f_a - fp_a) - (f_0 - fp_0) == 3)
F = sp.Function("F")
ok("C1: antiderivative of f'-f'' is f-f'", same(sp.diff(F(x) - sp.diff(F(x), x), x), sp.diff(F(x), x) - sp.diff(F(x), x, 2)))
# C2
p = 4 * x - x**2
ok("C2a", sp.solve(sp.diff(p, x), x) == [2] and p.subs(x, 2) == 4)
ok("C2b", between(p, 2 * x) == R(4, 3))
ok("C2c", R(1, 2) * 2 * 4 + I(p, 2, 4) == R(28, 3) and I(p, 2, 4) == R(16, 3))
ok("C2d", I(p, 0, 4) == R(32, 3) and R(4, 3) + R(28, 3) == R(32, 3))
# C3
xp = sp.Symbol("x", positive=True)
ok("C3a", sp.solve(sp.Eq(16 / xp**2, xp**2), xp) == [2])
ok("C3b", sp.integrate(16 / xp**2 - xp**2, (xp, 1, 2)) == R(17, 3))
ok("C3c", sp.integrate(xp**2, (xp, 0, 2)) + sp.integrate(16 / xp**2, (xp, 2, 4)) == R(20, 3))

# ---- self-check ----
ok("q3", between(x**2, sp.Integer(1)) == R(4, 3))
ok("q6", 14 - I(2, 1, 5) == 6)

print(f"\n{count} checks passed")
