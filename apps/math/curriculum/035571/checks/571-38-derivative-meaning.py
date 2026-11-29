"""Recomputes every numeric and symbolic answer of lesson 571-38-derivative-meaning.

Run: python3 -I apps/math/curriculum/035571/checks/571-38-derivative-meaning.py
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


x, h, a, b, x0 = sp.symbols("x h a b x0", real=True)
R = sp.Rational


def avg(f, p, q):
    return sp.Rational(f.subs(x, q) - f.subs(x, p)) / (q - p)


def quot(f, at=x):
    """Difference quotient (f(at+h)-f(at))/h, simplified."""
    return sp.cancel((f.subs(x, at + h) - f.subs(x, at)) / h)


def dq(f, at=x):
    """Derivative from the definition: the limit of the difference quotient."""
    return sp.limit(quot(f, at), h, 0)


# ---- explanation ----
f = x**2
ok("growth of x^2", f.subs(x, 1) - f.subs(x, 0) == 1 and f.subs(x, 4) - f.subs(x, 3) == 7)
tab = {1: 3, R(1, 2): R(5, 2), R(1, 10): R(21, 10), R(1, 100): R(201, 100),
       -R(1, 10): R(19, 10), -R(1, 100): R(199, 100)}
ok("secant table", all(quot(f, 1).subs(h, k) == v for k, v in tab.items()))
ok("quotient x^2", sp.expand(quot(f, x0) - (2*x0 + h)) == 0 and dq(f, x0) == 2*x0)
ok("derivative of line", dq(3*x + 7) == 3 and quot(3*x + 7) == 3)
ok("derivative of constant", dq(sp.Integer(5) + 0*x) == 0)
ok("sign of 2x", (2*x).subs(x, -1) < 0 and (2*x).subs(x, 1) > 0 and (2*x).subs(x, 0) == 0)
ok("|x| one-sided", sp.limit((sp.Abs(h) - 0)/h, h, 0, "+") == 1
   and sp.limit((sp.Abs(h) - 0)/h, h, 0, "-") == -1)

# ---- examples ----
f = x**2 - 4*x + 3
ok("ex1", f.subs(x, 1) == 0 and f.subs(x, 4) == 3 and avg(f, 1, 4) == 1
   and f.subs(x, 0) == 3 and f.subs(x, 2) == -1 and avg(f, 0, 2) == -2)
ok("ex1 vertex", sp.solve(sp.diff(f, x), x) == [2])
f = x**2
ok("ex2", sp.expand(quot(f, 3) - (6 + h)) == 0 and dq(f, 3) == 6 and f.subs(x, 3) == 9)
f = x**2 - 4*x
ok("ex3 quotient", sp.expand(quot(f) - (2*x - 4 + h)) == 0 and dq(f) == 2*x - 4)
ok("ex3 matches diff", sp.diff(f, x) == 2*x - 4 and sp.solve(2*x - 4, x) == [2])
f = x**3
ok("ex4 numerator", sp.expand((x + h)**3 - x**3 - (3*x**2*h + 3*x*h**2 + h**3)) == 0)
ok("ex4", sp.expand(quot(f) - (3*x**2 + 3*x*h + h**2)) == 0 and dq(f) == 3*x**2)
# ex5: a smooth model with max (-1,4), min (3,-2)
fm = R(9, 16)*(x**3/3 - x**2 - 3*x) + R(49, 16)
d = sp.diff(fm, x)
ok("ex5 model", fm.subs(x, -1) == 4 and fm.subs(x, 3) == -2 and set(sp.solve(d, x)) == {-1, 3})
ok("ex5 a", d.subs(x, -3) > 0 and d.subs(x, 0) < 0 and d.subs(x, 5) > 0)
ok("ex5 b", d.subs(x, R(5, 2)) > d.subs(x, 1) and d.subs(x, 1) < 0 and d.subs(x, R(5, 2)) < 0)
f = x**2 - x
ok("ex6 a", f.subs(x, 2) == 2 and f.subs(x, 3) == 6 and avg(f, 2, 3) == 4
   and sp.expand(4*(x - 2) + 2 - (4*x - 6)) == 0)
ok("ex6 b", sp.expand(f.subs(x, 2 + h) - (2 + 3*h + h**2)) == 0
   and sp.expand(quot(f, 2) - (3 + h)) == 0 and quot(f, 2).subs(h, 1) == 4)
ok("ex6 c", dq(f, 2) == 3)

# ---- practice A ----
f = x**2 + 1
ok("A1", f.subs(x, 1) == 2 and f.subs(x, 3) == 10 and avg(f, 1, 3) == 4)
f = 3*x - 5
ok("A2", f.subs(x, 2) == 1 and f.subs(x, 0) == -5 and avg(f, 0, 2) == 3
   and f.subs(x, 10) == 25 and f.subs(x, -4) == -17 and avg(f, -4, 10) == 3 and dq(f) == 3)
f = x**2
ok("A3", sp.expand(quot(f, -2) - (-4 + h)) == 0 and dq(f, -2) == -4)
fm = 5 - (x - 2)**2
d = sp.diff(fm, x)
ok("A4", d.subs(x, 0) > 0 and d.subs(x, 2) == 0 and d.subs(x, 4) < 0)
ok("A5", [quot(f, 1).subs(h, k) for k in (R(1, 2), R(1, 10), R(1, 100))]
   == [R(5, 2), R(21, 10), R(201, 100)] and dq(f, 1) == 2)

# ---- practice B ----
f = x**2 + 3*x
ok("B1", sp.expand(quot(f) - (2*x + 3 + h)) == 0 and dq(f) == 2*x + 3
   and sp.solve(2*x + 3, x) == [-R(3, 2)] and f.subs(x, -R(3, 2)) == -R(9, 4))
f = 2*x**2 - 1
ok("B2", f.subs(x, 1) == 1 and sp.expand(f.subs(x, 1 + h) - (1 + 4*h + 2*h**2)) == 0
   and sp.expand(quot(f, 1) - (4 + 2*h)) == 0 and dq(f, 1) == 4)
f = x**3
ok("B3", avg(f, 1, 2) == 7 and dq(f, 1) == 3 and dq(f, 2) == 12)
f = -x**2 + 6*x
ok("B4", sp.expand(quot(f) - (-2*x + 6 - h)) == 0 and dq(f) == -2*x + 6
   and sp.solve_univariate_inequality(-2*x + 6 > 0, x, relational=False) == sp.Interval.open(-sp.oo, 3))
ok("B5", 5 + (-3)*R(1, 10) == R(47, 10))

# ---- practice C ----
f = x**2
ok("C1", avg(f, 1, 5) == 6 and sp.solve(sp.Eq(2*x, 6), x) == [3] and f.subs(x, 3) == 9)
f = x**3 - 3*x
ok("C2 a", sp.expand(quot(f) - (3*x**2 + 3*x*h + h**2 - 3)) == 0 and dq(f) == 3*x**2 - 3)
ok("C2 b", set(sp.solve(3*x**2 - 3, x)) == {1, -1} and f.subs(x, 1) == -2 and f.subs(x, -1) == 2)
ok("C2 c", sp.solve_univariate_inequality(3*x**2 - 3 > 0, x, relational=False)
   == sp.Union(sp.Interval.open(-sp.oo, -1), sp.Interval.open(1, sp.oo)))
f = a*x**2 + b*x
ok("C3 a", sp.expand(quot(f) - (2*a*x + b + a*h)) == 0 and dq(f) == 2*a*x + b)
ok("C3 b", sp.solve([2*a + b - 4, -2*a + b + 8], [a, b]) == {a: 3, b: -2})

# ---- self-check ----
ok("S1", avg(x**2, 2, 4) == 6)
ok("S4", dq(7*x + 2) == 7)
ok("S5", dq(x**2, -5) == -10)

print(f"\n{count} checks passed")
