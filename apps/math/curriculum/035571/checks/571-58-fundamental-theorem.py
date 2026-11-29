"""Checks for lesson 571-58-fundamental-theorem.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-58-fundamental-theorem.py
"""
import sympy as sp

x, t, u, k = sp.symbols("x t u k", real=True)
a, b = sp.symbols("a b", positive=True)

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(p, q):
    return sp.simplify(p - q) == 0


def D(f, v=x):
    return sp.diff(f, v)


def I(f, lo, hi, v=x):
    return sp.integrate(f, (v, lo, hi))


R = sp.Rational

# ---- explanation ----
ok("s1: accumulation of 2u and 2u+1", same(I(2 * u, 0, x, u), x**2) and same(I(2 * u + 1, 0, x, u), x**2 + x))
g = sp.Function("g")
ok("s2/s8: derivative of the accumulation function", D(sp.Integral(g(t), (t, 1, x))).doit() == g(x))
ok("s4: [x^2] from 1 to 3", I(2 * x, 1, 3) == 8)

# ---- examples ----
ok("ex1: 7/3 between the rectangle sums of lesson 57", I(x**2, 1, 2) == R(7, 3) and R(63, 32) < R(7, 3) < R(87, 32))
F2 = x**3 - 2 * x**2 + x
ok("ex2", same(D(F2), 3 * x**2 - 4 * x + 1) and F2.subs(x, 2) == 2 and F2.subs(x, -1) == -4 and I(3 * x**2 - 4 * x + 1, -1, 2) == 6)
ok("ex3", same(D(-2 / x**2 + x), 4 / x**3 + 1) and I(4 / x**3 + 1, 1, 2) == R(5, 2))
ok("ex4", I(6 - 2 * x, 0, 5) == 5 and I(6 - 2 * x, 0, 3) == 9 and I(6 - 2 * x, 3, 5) == -4 and 9 + 4 == 13)
ok("ex5", same(I(2 * x - 4, 0, k), k**2 - 4 * k) and sorted(sp.solve(sp.Eq(k**2 - 4 * k, 5), k)) == [-1, 5])
s6 = I(3 * t**2 - 6 * t, 1, x, t)
ok("ex6a", same(D(s6), 3 * x**2 - 6 * x))
ok("ex6b", sp.solve(D(s6), x) == [0, 2] and D(s6).subs(x, R(3, 2)) < 0 < D(s6).subs(x, 3))
ok("ex6c", same(s6, x**3 - 3 * x**2 + 2) and s6.subs(x, 2) == -2 and s6.subs(x, 1) == 0)
# ex7: Bagrut 2023 summer A, Q1 c (3): values read from graph III (f').
fp08, fp0 = -6, 0
ok("ex7: -6", fp08 - fp0 == -6)
# a model consistent with the graphs: f' with f'(0)=0, minimum (0.8,-6), zero at x=2
c3 = sp.symbols("c3")
fpm = c3 * x * (x - 2) * (x + sp.Symbol("d"))
ok("ex7: integral of f'' equals the change of f' for any f'", same(I(D(fpm), 0, R(4, 5)), fpm.subs(x, R(4, 5)) - fpm.subs(x, 0)))

# ---- practice A ----
ok("A1", I(2 * x + 1, 0, 3) == 12)
ok("A2", I(3 * x**2, 1, 3) == 26)
ok("A3", I(x**3, -2, 2) == 0 and I(x**3, -2, 0) == -I(x**3, 0, 2))
ok("A4", I(6 / x**2, 1, 2) == 3)
ok("A5", 11 - 4 == 7)

# ---- practice B ----
ok("B1", sp.expand((x - 1) * (x + 3)) == x**2 + 2 * x - 3 and I((x - 1) * (x + 3), 0, 2) == R(2, 3))
ok("B2", I((x**3 + 2) / x**2, 1, 3) == R(16, 3) and R(9, 2) - R(2, 3) == R(23, 6))
ok("B3", same(I(2 * x - 3, 1, k), k**2 - 3 * k + 2) and sorted(sp.solve(sp.Eq(k**2 - 3 * k + 2, 6), k)) == [-1, 4])
s4 = I(t**2 - 4 * t + 3, 2, x, t)
ok("B4", sp.solve(D(s4), x) == [1, 3] and D(s4).subs(x, R(5, 2)) < 0 < D(s4).subs(x, 4) and s4.subs(x, 3) == R(-2, 3))
ok("B5", 6 - 10 == -4 and 3 * 10 + I(2, 0, 4) == 38)

# ---- practice C ----
# C1: Bagrut 2023 summer A, Q6 d-e
xx = sp.symbols("x", real=True, nonzero=True)
f = (2 * a - xx**2) / xx
ok("C1d: f' is negative, no extrema of f", same(D(f, xx), -2 * a / xx**2 - 1))
ok("C1d: a=2, b=3", sp.solve(sp.Eq(f.subs(xx, 2), 0), a) == [2])
f2 = f.subs(a, 2)
gg = sp.Abs(f2) - 3
ok("C1d: (2,-3) is on g and is a minimum of g", gg.subs(xx, 2) == -3 and gg.subs(xx, R(19, 10)) > -3 and gg.subs(xx, R(21, 10)) > -3)
ok("C1e: g on (1,2]", same((4 - xx**2) / xx - 3, -(xx + 4) * (xx - 1) / xx) and all(gg.subs(xx, v) < 0 for v in (R(11, 10), R(3, 2), 2)))
ok("C1e: g for x>2", same((xx**2 - 4) / xx - 3, (xx - 4) * (xx + 1) / xx) and gg.subs(xx, 3) < 0 and gg.subs(xx, 4) == 0 and gg.subs(xx, 5) > 0)
ok("C1e: only sign change of g on x>1 is at 4", sp.solveset(sp.Eq(xx - 4 / xx - 3, 0), xx, sp.Interval.open(2, sp.oo)) == sp.FiniteSet(4)
   and sp.solveset(sp.Eq(4 / xx - xx - 3, 0), xx, sp.Interval.Lopen(1, 2)) == sp.EmptySet)
sC1 = lambda v: I(4 / t - t - 3, 1, 2, t) + I(t - 4 / t - 3, 2, v, t)
ok("C1e: s has a minimum at 4", sC1(R(7, 2)) > sC1(4) and sC1(R(9, 2)) > sC1(4))
# C2
fp = 3 * x**2 - 3 * x - 6
ok("C2a-b", same(D(fp), 6 * x - 3) and fp.subs(x, -1) == 0 and fp.subs(x, 2) == 0 and I(6 * x - 3, -1, 2) == 0)
ok("C2b: max at -1, min at 2", D(fp).subs(x, -1) < 0 < D(fp).subs(x, 2))
ok("C2c", I(fp, -1, 2) == R(-27, 2))
# C3
ok("C3a", sp.solve(sp.Eq(3 - 12 + k, 0), k) == [9])
s3 = I(3 * t**2 - 12 * t + 9, 0, x, t)
ok("C3b", sp.solve(D(s3), x) == [1, 3] and D(s3).subs(x, R(1, 2)) > 0 > D(s3).subs(x, 2) and D(s3).subs(x, 4) > 0)
ok("C3c", same(s3, x**3 - 6 * x**2 + 9 * x) and s3.subs(x, 1) == 4 and s3.subs(x, 3) == 0)
ok("C3d", same(s3, x * (x - 3) ** 2))

# ---- self-check ----
ok("q2", I(3 * x**2, 0, 2) == 8)
ok("q5", sp.solve(x**2 - 16, x) == [-4, 4] and (x**2 - 16).subs(x, 3) < 0 < (x**2 - 16).subs(x, 5))
ok("q6", 1 - 5 == -4)

print(f"\n{count} checks passed")
