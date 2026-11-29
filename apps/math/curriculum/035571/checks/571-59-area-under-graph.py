"""Checks for lesson 571-59-area-under-graph.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-59-area-under-graph.py
"""
import sympy as sp

x, t, k, a = sp.symbols("x t k a", positive=True)
x = sp.Symbol("x", real=True)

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


def area(f, lo, hi, v=x):
    """Area between the graph and the x-axis: split at the real zeros inside (lo, hi)."""
    zs = sorted(z for z in sp.solve(f, v) if z.is_real and lo < z < hi)
    pts = [lo] + zs + [hi]
    return sum(sp.Abs(I(f, p, q, v)) for p, q in zip(pts, pts[1:]))


R = sp.Rational

# ---- examples ----
ok("ex1", I(x**2 + 1, 0, 3) == 12)
ok("ex2", sp.solve(4 - x**2, x) == [-2, 2] and 2 * I(4 - x**2, 0, 2) == R(32, 3) and area(4 - x**2, -2, 2) == R(32, 3))
ok("ex3", sp.solve(x**2 - 4 * x, x) == [0, 4] and I(x**2 - 4 * x, 0, 4) == R(-32, 3))
f4 = x**3 - 4 * x
F4 = x**4 / 4 - 2 * x**2
ok("ex4a", sp.solve(f4, x) == [-2, 0, 2] and f4.subs(x, -1) == 3 and f4.subs(x, 1) == -3
   and F4.subs(x, -2) == -4 and F4.subs(x, 2) == -4 and I(f4, -2, 0) == 4 and I(f4, 0, 2) == -4 and area(f4, -2, 2) == 8)
ok("ex4b", I(f4, -2, 2) == 0)
f5 = x**2 - 2 * x
ok("ex5", I(f5, 0, 2) == R(-4, 3) and I(f5, 2, 4) == R(20, 3) and area(f5, 0, 4) == 8 and I(f5, 0, 4) == R(16, 3))
f6 = 8 / x**2 - 2
F6 = -8 / x - 2 * x
ok("ex6", same(sp.diff(F6, x), f6) and f6.subs(x, 2) == 0 and f6.subs(x, 1) == 6 and f6.subs(x, 4) == R(-3, 2)
   and [F6.subs(x, v) for v in (1, 2, 4)] == [-10, -8, -10] and I(f6, 1, 2) == 2 and I(f6, 2, 4) == -2)
ok("ex7", same(I(k * x - x**2, 0, k), k**3 / 6) and sp.solve(sp.Eq(k**3 / 6, 36), k) == [6])
# ex8: Bagrut 2025 summer B, Q1 c (2)
g8 = x**4 * (x + 1)
ok("ex8", sp.solve(g8, x) == [-1, 0] and g8.subs(x, R(-1, 2)) > 0 and g8.subs(x, -2) < 0 and g8.subs(x, 1) > 0 and I(g8, -1, 0) == R(1, 30))

# ---- practice A ----
ok("A1", I(3 * x**2, 1, 2) == 7)
ok("A2", I(6 * x - x**2, 0, 6) == 36)
ok("A3", I(x**2 - 9, 0, 3) == -18 and area(x**2 - 9, -3, 3) == 36)
ok("A4", I(4 / x**2, 1, 4) == 3)
ok("A5", 5 + (-2) == 3 and 5 + 2 == 7)

# ---- practice B ----
fb1 = x**3 - x
ok("B1", sp.solve(fb1, x) == [-1, 0, 1] and fb1.subs(x, R(-1, 2)) == R(3, 8) and I(fb1, 0, 1) == R(-1, 4) and area(fb1, -1, 1) == R(1, 2))
fb2 = x**2 - 4 * x + 3
ok("B2", sp.solve(fb2, x) == [1, 3] and fb2.subs(x, 0) == 3 and I(fb2, 0, 1) == R(4, 3) and I(fb2, 1, 3) == R(-4, 3))
ok("B3", same(I(x**2 - k**2, 0, k), -2 * k**3 / 3) and sp.solve(sp.Eq(4 * k**3 / 3, 36), k) == [3])
fb4 = 1 - 4 / x**2
ok("B4", fb4.subs(x, 2) == 0 and fb4.subs(x, 1) == -3 and fb4.subs(x, 4) == R(3, 4) and I(fb4, 1, 2) == -1 and I(fb4, 2, 4) == 1)
ok("B5", (10 - 3) + (8 - 3) == 12)

# ---- practice C ----
# C1: Bagrut 2023 winter, Q6 e
for n in (2, 3, 4, 5):
    f = x**n * (x + 1) ** 2
    S = sp.Abs(I(f, -1, 0))
    g = a * f.subs(x, x - 2)
    T = sp.Abs(I(g, 1, 2))
    ok(f"C1: n={n}, zeros and T = a*S", sp.solve(f, x) == [-1, 0] and same(T, a * S) and S > 0)
# C2: Bagrut 2024 winter, Q1 d (3)
yC = sp.Symbol("yC")
ok("C2", sp.solve(sp.Eq((6 - 2) + (yC - 2), 7), yC) == [5])
# C3
fc = x * (x - 3) ** 2
Fc = x**4 / 4 - 2 * x**3 + R(9, 2) * x**2
ok("C3a", sp.solve(fc, x) == [0, 3] and fc.subs(x, -1) < 0 and fc.subs(x, 1) > 0 and fc.subs(x, 4) > 0)
ok("C3b", same(sp.diff(Fc, x), fc) and I(fc, 0, 3) == R(27, 4))
ok("C3c", Fc.subs(x, 4) == 8 and I(fc, 3, 4) == R(5, 4))
ok("C3d", I(2 * fc.subs(x, x - 1), 1, 4) == R(27, 2))

# ---- self-check ----
ok("q2", I(f4, -2, 2) == 0 and area(f4, -2, 2) == 8)
ok("q3", I(1 - x**2, -1, 1) == R(4, 3))
ok("q4", 3 * 10 == 30)
ok("q5", 9 - 1 == 8)
ok("q6", sp.solve(x**2 - 5 * x, x) == [0, 5])

print(f"\n{count} checks passed")
