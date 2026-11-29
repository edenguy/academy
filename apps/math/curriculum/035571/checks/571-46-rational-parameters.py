"""Checks for lesson 571-46-rational-parameters.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-46-rational-parameters.py
"""
import sympy as sp

x = sp.symbols("x", real=True)
a, m = sp.symbols("a m", positive=True)
b, k = sp.symbols("b k", real=True)
oo = sp.oo
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(p, q):
    return sp.simplify(p - q) == 0


def D(f):
    return sp.diff(f, x)


def signs(f, pts):
    return [int(sp.sign(f.subs(x, p))) for p in pts]


R = sp.Rational

# ---- explanation ----
ok("part 1: (ax)' = a", D(b * x) == b and D(b) == 0)
ok("part 2: 1/(x^2-a), a>0 has poles at +-sqrt(a)", sp.solve(x**2 - a, x) == [-sp.sqrt(a), sp.sqrt(a)])
ok("part 2: a<0 denominator positive", sp.solve(x**2 + a, x) == [])

# ---- examples ----
f = x**2 / (x**2 - b)
ok("ex1: horizontal asymptote y=1", sp.limit(f.subs(b, 3), x, oo) == 1 and sp.limit(f.subs(b, -3), x, oo) == 1)
ok("ex1: a=0 gives the constant 1", sp.simplify(f.subs(b, 0)) == 1)

f = (x + b) / x**2
ok("ex2: f' = (-x-2a)/x^3", same(D(f), (-x - 2 * b) / x**3))
ok("ex2: a = 2", sp.solve(D(f).subs(x, -4), b) == [2])
f2 = f.subs(b, 2)
ok("ex2: signs of f'", signs(D(f2), [-5, -1, 1]) == [-1, 1, -1])
ok("ex2: min (-4,-1/8)", f2.subs(x, -4) == R(-1, 8))
ok("ex2: zero at x=-2, y=0 asymptote", f2.subs(x, -2) == 0 and sp.limit(f2, x, oo) == 0)

f = x / (x**2 + a)
ok("ex3: f' = (a-x^2)/(x^2+a)^2", same(D(f), (a - x**2) / (x**2 + a) ** 2))
ok("ex3: max value 1/(2 sqrt a)", same(f.subs(x, sp.sqrt(a)), 1 / (2 * sp.sqrt(a))))
ok("ex3: min value", same(f.subs(x, -sp.sqrt(a)), -1 / (2 * sp.sqrt(a))))
ok("ex3: signs for a=4", signs(D(f.subs(a, 4)), [-3, 0, 3]) == [-1, 1, -1])
ok("ex4: a=0 is 1/x", same((x / (x**2 + b)).subs(b, 0), 1 / x))
ok("ex4: a=-1 derivative", same(D(x / (x**2 - 1)), (-1 - x**2) / (x**2 - 1) ** 2))

f = x**2 / (x**3 - m) ** 2
ok("ex5: f' form", same(D(f), -2 * x * (2 * x**3 + m) / (x**3 - m) ** 3))
ok("ex5: m = 2", sp.solve(D(f).subs(x, -1), m) == [2])
f2 = f.subs(m, 2)
ok("ex5: f' with m=2", same(D(f2), -4 * x * (x**3 + 1) / (x**3 - 2) ** 3))
ok("ex5: signs of f'", signs(D(f2), [-2, R(-1, 2), 1, 2]) == [1, -1, 1, -1])
ok("ex5: numerator at x=-2 is -56", (-4 * x * (x**3 + 1)).subs(x, -2) == -56)
ok("ex5: f(-1)=1/9, f(0)=0", f2.subs(x, -1) == R(1, 9) and f2.subs(x, 0) == 0)
ok("ex5: cube root of 2 ~ 1.26", round(float(sp.root(2, 3)), 2) == 1.26)
ok("ex5: y=0 asymptote", sp.limit(f2, x, oo) == 0 and sp.limit(f2, x, -oo) == 0)

# ---- practice ----
ok("A1: y=2", sp.limit(2 * x / (x - 5), x, oo) == 2)
ok("A2: a=3", sp.solve(sp.limit((b * x + 1) / (x - 2), x, oo) - 3, b) == [3])
ok("A3: a=4", sp.solve((b / x + x).subs(x, 1) - 5, b) == [4])
f = x + a / x
ok("B1: f'", same(D(f), (x**2 - a) / x**2))
ok("B1: values", same(f.subs(x, sp.sqrt(a)), 2 * sp.sqrt(a)) and same(f.subs(x, -sp.sqrt(a)), -2 * sp.sqrt(a)))
ok("B1: signs a=4", signs(D(f.subs(a, 4)), [-3, -1, 1, 3]) == [1, -1, -1, 1])
f = a * x / (x**2 + 4)
ok("B2: f'", same(D(f), a * (4 - x**2) / (x**2 + 4) ** 2))
ok("B2: a=4", sp.solve(f.subs(x, 2) - 1, a) == [4])
ok("B3: hole (2,4)", sp.limit((x**2 - 4) / (x - 2), x, 2) == 4)
ok("B4: h(0)=-2", (2 / (x**2 - 1)).subs(x, 0) == -2)

f = a * x / (x - 3) ** 2
ok("C1: f'", same(D(f), -a * (x + 3) / (x - 3) ** 3))
ok("C1: signs a=1", signs(D(f.subs(a, 1)), [-4, 0, 4]) == [-1, 1, -1])
ok("C1: f(-3) = -a/12", same(f.subs(x, -3), -a / 12))
ok("C1: a=6", sp.solve(-a / 12 + R(1, 2), a) == [6])
g = f.subs(a, 6) + R(1, 2)
ok("C1: g has exactly one zero for a=6", sp.solve(g, x) == [-3])
ok("C1: a=3 gives no zero, a=12 gives two", len(sp.solve(f.subs(a, 3) + R(1, 2), x)) == 0 and len(sp.solve(f.subs(a, 12) + R(1, 2), x)) == 2)

f = (x**2 + b) / (x**2 - 4)
ok("C2: f'", same(D(f), -2 * x * (4 + b) / (x**2 - 4) ** 2))
ok("C2: f(0) = -a/4", f.subs(x, 0) == -b / 4)
ok("C2: a=0 max, a=-8 min", signs(D(f.subs(b, 0)), [-1, 1]) == [1, -1] and signs(D(f.subs(b, -8)), [-1, 1]) == [-1, 1])
ok("C2: a=-4 constant 1", sp.simplify(f.subs(b, -4)) == 1)

# ---- self-check ----
ok("S4: asymptote a/2", sp.limit((b * x**2 + 1) / (2 * x**2 - 3), x, oo) == b / 2)

print(f"\n{count} checks passed")
