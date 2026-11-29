"""Checks for lesson 571-56-antiderivative.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-56-antiderivative.py
"""
import sympy as sp

x, n, C = sp.symbols("x n C", real=True)
xp = sp.symbols("x", positive=True)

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


def anti(F, f, v=x):
    """F is an antiderivative of f."""
    return same(D(F, v), f)


R = sp.Rational

# ---- explanation ----
ok("s1: x^2 is an antiderivative of 2x", anti(x**2, 2 * x))
ok("s2: x^2+5 and x^2-3 too", anti(x**2 + 5, 2 * x) and anti(x**2 - 3, 2 * x))
ok("s4: power rule", same(D(xp ** (n + 1) / (n + 1), xp), xp**n))
ok("s4 table: 1, x, x^2, x^3", all(anti(F, f) for F, f in [(x, 1), (x**2 / 2, x), (x**3 / 3, x**2), (x**4 / 4, x**3)]))
ok("s4 table: 1/x^2", anti(-1 / x, 1 / x**2))
ok("s4 table: 1/x^3", anti(-1 / (2 * x**2), 1 / x**3))
ok("s5: polynomial", anti(2 * x**3 - 2 * x**2 + 5 * x, 6 * x**2 - 4 * x + 5))

# ---- examples ----
ok("ex1", anti(2 * x**4 - 3 * x**3 + x**2 - 7 * x, 8 * x**3 - 9 * x**2 + 2 * x - 7))
ok("ex2: expansion", sp.expand((2 * x - 1) * (x + 3)) == 2 * x**2 + 5 * x - 3)
ok("ex2", anti(2 * x**3 / 3 + 5 * x**2 / 2 - 3 * x, (2 * x - 1) * (x + 3)))
wrong = (x**2 - x) * (x**2 / 2 + 3 * x)
ok("ex2: product of integrals is wrong", not anti(wrong, (2 * x - 1) * (x + 3)) and sp.degree(sp.expand(wrong), x) == 4)
ok("ex3", anti(-3 / x + 4 / x**2, 3 / x**2 - 8 / x**3))
ok("ex4", anti(x**3 / 3 - 2 / x, (x**4 + 2) / x**2))
f5 = x**3 - 3 * x**2 + 7
ok("ex5", anti(f5, 3 * x**2 - 6 * x) and f5.subs(x, 1) == 5)
f6 = x**3 - 2 * x**2 - 4 * x + 9
ok("ex6: f'' and both conditions", same(D(D(f6)), 6 * x - 4) and D(f6).subs(x, 2) == 0 and f6.subs(x, 2) == 1)
ok("ex6: f'(x)=3x^2-4x-4", same(D(f6), 3 * x**2 - 4 * x - 4))
ok("ex6: minimum", D(D(f6)).subs(x, 2) == 8)
f7 = x**2 - 3 / x + 6
ok("ex7: derivative with a=3", anti(f7, 2 * x + 3 / x**2))
ok("ex7: tangent y=5x-1 at x=1", D(f7).subs(x, 1) == 5 and f7.subs(x, 1) == 4 == 5 * 1 - 1)

# ---- practice A ----
ok("A1", anti(x**4 + 3 * x**2 - 2 * x, 4 * x**3 + 6 * x - 2))
ok("A2", anti(-3 / x**2, 6 / x**3))
ok("A3a", anti(x**3 - 5 * x + 8, 3 * x**2 - 5))
ok("A3b", not anti(x**3 - 5, 3 * x**2 - 5) and D(x**3 - 5) == 3 * x**2)
fa4 = 2 * x**2 - 3 * x - 1
ok("A4", anti(fa4, 4 * x - 3) and fa4.subs(x, 2) == 1)
ok("A5", anti(x**3 / 3 - 1 / x, x**2 + 1 / x**2))

# ---- practice B ----
ok("B1: expansion", sp.expand(x * (x - 2) ** 2) == x**3 - 4 * x**2 + 4 * x)
ok("B1", anti(x**4 / 4 - 4 * x**3 / 3 + 2 * x**2, x * (x - 2) ** 2))
ok("B2", anti(2 * x + 5 / x - 2 / x**2, (2 * x**3 - 5 * x + 4) / x**3))
fb3 = 2 * x**3 - x**2 + x + 6
ok("B3", anti(fb3, 6 * x**2 - 2 * x + 1) and fb3.subs(x, -1) == 2)
fb4 = x**3 - 12 * x + 16
ok("B4: derivative and zeros", anti(fb4, 3 * x**2 - 12) and sp.solve(D(fb4), x) == [-2, 2])
ok("B4: minimum at x=2 with value 0", fb4.subs(x, 2) == 0 and D(D(fb4)).subs(x, 2) > 0 and D(D(fb4)).subs(x, -2) < 0)
fb5 = x**3 - 3 * x + 4
ok("B5", same(D(D(fb5)), 6 * x) and D(fb5).subs(x, 0) == -3 and fb5.subs(x, 1) == 2)

# ---- practice C ----
a = sp.symbols("a", real=True)
ok("C1a: a=6", sp.solve(sp.Eq((a * x**2 - 4 * x).subs(x, 1), 2), a) == [6])
fc1 = 2 * x**3 - 2 * x**2 + 5
ok("C1b", anti(fc1, 6 * x**2 - 4 * x) and fc1.subs(x, 1) == 5 == 2 * 1 + 3)
ok("C1c: critical points", sp.solve(D(fc1), x) == [0, R(2, 3)])
ok("C1c: values", fc1.subs(x, 0) == 5 and fc1.subs(x, R(2, 3)) == R(127, 27))
ok("C1c: kinds", D(D(fc1)).subs(x, 0) < 0 and D(D(fc1)).subs(x, R(2, 3)) > 0)
fc2 = xp + 16 / xp - 5
ok("C2a: derivative", same(D(fc2, xp), 1 - 16 / xp**2))
ok("C2a: minimum 3 at x=4", sp.solve(D(fc2, xp), xp) == [4] and fc2.subs(xp, 4) == 3)
ok("C2a: sign change - to +", D(fc2, xp).subs(xp, 2) < 0 and D(fc2, xp).subs(xp, 5) > 0)
ok("C2b", sorted(sp.solve(sp.Eq(fc2, 5), xp)) == [2, 8])
F = x**4 - 3 * x**2 + C
ok("C3a", anti(F, 4 * x**3 - 6 * x) and sp.simplify(F.subs(x, 2) - F.subs(x, 1)) == 6)

# ---- self-check ----
ok("q3", anti(x**5 / 5, x**4))
ok("q4", anti(-1 / x, 1 / x**2))
ok("q5", anti(x**4 / 4, x * x**2) and not anti(x**2 / 2 * x**3 / 3, x**3))
ok("q6", anti(x**2 + 1, 2 * x) and (x**2 + 1).subs(x, 3) == 10)

print(f"\n{count} checks passed")
