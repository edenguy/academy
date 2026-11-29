"""Recomputes every numeric and symbolic answer of lesson 571-39-polynomial-derivative-tangent.

Run: python3 -I apps/math/curriculum/035571/checks/571-39-polynomial-derivative-tangent.py
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


x, a, b, c = sp.symbols("x a b c", real=True)
R = sp.Rational
D = lambda f: sp.diff(f, x)


def same(p, q):
    return sp.expand(p - q) == 0


def tangent(f, x0):
    """Tangent line to f at x0, as an expression in x."""
    return sp.expand(f.subs(x, x0) + D(f).subs(x, x0)*(x - x0))


# ---- explanation ----
ok("power table", [D(x**n) for n in (1, 2, 3, 4, 10)] == [1, 2*x, 3*x**2, 4*x**3, 10*x**9])
ok("constant multiple", D(5*x**3) == 15*x**2)
ok("polynomial", same(D(4*x**3 - 2*x**2 + 7*x - 9), 12*x**2 - 4*x + 7))
ok("fraction coefficient", D(x**4/2) == 2*x**3)
ok("product is not product of derivatives", not same(D((x**2 + 1)*(x - 3)), 2*x*1))

# ---- examples ----
ok("ex1 a", D(x**5) == 5*x**4)
ok("ex1 c", same(D(x**4/2 - x/3), 2*x**3 - R(1, 3)))
ok("ex1 d", same((x**2 + 1)*(x - 3), x**3 - 3*x**2 + x - 3)
   and same(D((x**2 + 1)*(x - 3)), 3*x**2 - 6*x + 1))
ok("ex1 e", same((2*x - 1)**2, 4*x**2 - 4*x + 1) and same(D((2*x - 1)**2), 8*x - 4))
f = x**3 - 2*x + 1
ok("ex2", f.subs(x, 2) == 5 and D(f) == 3*x**2 - 2 and D(f).subs(x, 2) == 10
   and same(tangent(f, 2), 10*x - 15))
f = x**3 - 12*x
ok("ex3", set(sp.solve(D(f), x)) == {2, -2} and f.subs(x, 2) == -16 and f.subs(x, -2) == 16)
f = x**2 - 5*x + 1
ok("ex4", sp.solve(sp.Eq(D(f), 3), x) == [4] and f.subs(x, 4) == -3 and same(tangent(f, 4), 3*x - 15))
f = a*x**2 + b*x + 3
s = sp.solve([f.subs(x, 1) - 7, D(f).subs(x, 1) - 2], [a, b])
ok("ex5", s == {a: -2, b: 6} and same(tangent(f.subs(s), 1), 2*x + 5))
f = -x**2 + 4
t = tangent(f, 1)
ok("ex6 tangent", f.subs(x, 1) == 3 and D(f).subs(x, 1) == -2 and same(t, -2*x + 5))
ok("ex6 area", t.subs(x, 0) == 5 and sp.solve(t, x) == [R(5, 2)] and R(1, 2)*R(5, 2)*5 == R(25, 4))

# ---- practice A ----
ok("A1", D(x**7) == 7*x**6 and same(D(3*x**4 - x), 12*x**3 - 1)
   and same(D(-2*x**3 + 5*x**2 - 4), -6*x**2 + 10*x) and same(D(x**2/4 + 6*x), x/2 + 6))
f = x**2 + 3*x
ok("A2", D(f) == 2*x + 3 and D(f).subs(x, 2) == 7 and D(f).subs(x, -1) == 1)
ok("A3", same(tangent(x**2, 3), 6*x - 9))
f = x**3 - 3*x**2
ok("A4", set(sp.solve(D(f), x)) == {0, 2} and f.subs(x, 0) == 0 and f.subs(x, 2) == -4)
f = (x + 2)*(x - 5)
ok("A5", same(f, x**2 - 3*x - 10) and same(D(f), 2*x - 3)
   and D(f).subs(x, -2) == -7 and D(f).subs(x, 5) == 7)

# ---- practice B ----
f = x**3 - 4*x
ok("B1", f.subs(x, -1) == 3 and D(f).subs(x, -1) == -1 and same(tangent(f, -1), -x + 2))
f = 2*x**2 - 3*x
ok("B2", sp.solve(sp.Eq(D(f), 5), x) == [2] and f.subs(x, 2) == 2 and same(tangent(f, 2), 5*x - 8))
f = x**3 - 3*x + 2
ok("B3 slope", -1/(-R(1, 9)) == 9 and set(sp.solve(sp.Eq(D(f), 9), x)) == {2, -2})
ok("B3 tangents", f.subs(x, 2) == 4 and f.subs(x, -2) == 0
   and same(tangent(f, 2), 9*x - 14) and same(tangent(f, -2), 9*x + 18))
f = x**2 + b*x + c
ok("B4", sp.solve([D(f).subs(x, 2) + 1, f.subs(x, 2) - 1], [b, c]) == {b: -5, c: 7})
f = x**4 - 2*x**2
ok("B5", same(D(f), 4*x**3 - 4*x) and same(tangent(f, 1), -1) and f.subs(x, 2) == 8
   and D(f).subs(x, 2) == 24 and same(tangent(f, 2), 24*x - 40))

# ---- practice C ----
f = x**3
t = tangent(f, 1)
ok("C1 a", same(t, 3*x - 2))
ok("C1 b", same(f - t, (x - 1)**2*(x + 2)) and same((x - 1)*(x**2 + x - 2), x**3 - 3*x + 2)
   and f.subs(x, -2) == -8)
f = -x**2 + 6*x - 5
t1, t2 = tangent(f, 1), tangent(f, 5)
ok("C2 a", set(sp.solve(f, x)) == {1, 5} and same(f, -(x - 1)*(x - 5)))
ok("C2 b", same(t1, 4*x - 4) and same(t2, -4*x + 20))
xi = sp.solve(sp.Eq(t1, t2), x)
ok("C2 c", xi == [3] and t1.subs(x, 3) == 8 and R(1, 2)*4*8 == 16)
f = x**3 + a*x**2 + b*x
s = sp.solve([f.subs(x, 1) + 1, D(f).subs(x, 1) - 2], [a, b])
ok("C3 a", s == {a: 1, b: -3})
f = f.subs(s)
ok("C3 b", same(f - (2*x - 3), (x - 1)**2*(x + 3)) and f.subs(x, -3) == -9 and 2*(-3) - 3 == -9)

# ---- self-check ----
ok("S1", same(D(6*x**5 - x**2 + 8), 30*x**4 - 2*x))
ok("S2", D(x**3 - x).subs(x, 2) == 11)
ok("S3", same(tangent(x**2 + 1, 1), 2*x))
f = x**2 - 8*x
ok("S5", sp.solve(sp.Eq(D(f), 2), x) == [5] and f.subs(x, 5) == -15)
ok("S6", 4*3 - 1 == 11)

print(f"\n{count} checks passed")
