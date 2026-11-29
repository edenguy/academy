"""Checks for lesson 571-62-trig-integrals.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-62-trig-integrals.py
"""
import sympy as sp

x, m, b = sp.symbols("x m b", real=True)
n = sp.symbols("n", positive=True, integer=True)
R = sp.Rational
pi, sin, cos, tan, sqrt = sp.pi, sp.sin, sp.cos, sp.tan, sp.sqrt
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print("ok ", label)


def same(p, q):
    return sp.simplify(p - q) == 0


def anti(F, f):
    return same(sp.diff(F, x), f)


def I(f, lo, hi, v=x):
    return sp.integrate(f, (v, lo, hi))


# ---- explanation ----
ok("1: int cos", anti(sin(x), cos(x)))
ok("1: int sin", anti(-cos(x), sin(x)))
ok("1: int 1/cos^2", anti(tan(x), 1 / cos(x) ** 2))
ok("2: sin(mx+b)", anti(-cos(m * x + b) / m, sin(m * x + b)))
ok("2: cos(mx+b)", anti(sin(m * x + b) / m, cos(m * x + b)))
ok("2: 1/cos^2(mx+b)", same(sp.diff(sin(m * x + b) / cos(m * x + b) / m, x), 1 / cos(m * x + b) ** 2))
ok("3: sin^2", same(sin(x) ** 2, (1 - cos(2 * x)) / 2))
ok("3: cos^2", same(cos(x) ** 2, (1 + cos(2 * x)) / 2))
ok("3: sin cos", same(sin(x) * cos(x), sin(2 * x) / 2))
ok("3: sin^3/3 is wrong", not anti(sin(x) ** 3 / 3, sin(x) ** 2))
ok("4: sin^n cos", anti(sin(x) ** (n + 1) / (n + 1), sin(x) ** n * cos(x)))
ok("4: cos^n sin", anti(-cos(x) ** (n + 1) / (n + 1), cos(x) ** n * sin(x)))
ok("6: odd", I(sin(x), -2, 2) == 0)
ok("6: even", same(I(cos(x), -2, 2), 2 * I(cos(x), 0, 2)))
ok("6: full period", I(sin(x), 0, 2 * pi) == 0 and I(cos(x), 0, 2 * pi) == 0)
ok("7: simplify", same((2 * cos(x) ** 2 + sin(2 * x)) / (2 * cos(x)), cos(x) + sin(x)))

# ---- examples ----
ok("ex1a", anti(3 * sin(x) + 2 * cos(x), 3 * cos(x) - 2 * sin(x)))
ok("ex1b", I(cos(x), 0, pi / 2) == 1)
ok("ex2a", anti(-cos(2 * x) / 2, sin(2 * x)))
ok("ex2b", I(cos(3 * x), 0, pi / 6) == R(1, 3))
ok("ex2c", anti(tan(2 * x) / 2, 1 / cos(2 * x) ** 2))
ok("ex3a", I(sin(x), 0, pi) == 2)
ok("ex3b", I(sin(x), 0, 2 * pi) == 0)
ok("ex3c", I(sin(x), 0, pi) + abs(I(sin(x), pi, 2 * pi)) == 4)
ok("ex4 antiderivative", anti(x / 2 - sin(2 * x) / 4, sin(x) ** 2))
ok("ex4", same(I(sin(x) ** 2, 0, pi / 2), pi / 4))
ok("ex5a", I(sin(x) ** 2 * cos(x), 0, pi / 2) == R(1, 3))
ok("ex5b antiderivative", anti(-1 / sin(x), cos(x) / sin(x) ** 2))
ok("ex5b", same(-1 / sin(pi / 2) + 1 / sin(pi / 6), 1))
ok("ex6 intersections", same(sin(pi / 4), cos(pi / 4)) and same(sin(5 * pi / 4), cos(5 * pi / 4)))
ok("ex6", same(I(sin(x) - cos(x), pi / 4, 5 * pi / 4), 2 * sqrt(2)))
f7 = sin(2 * x) + cos(x) + 2
ok("ex7", anti(f7, 2 * cos(2 * x) - sin(x)) and f7.subs(x, 0) == 3)
f8 = (2 * cos(x) ** 2 + sin(2 * x)) / (2 * cos(x))
d8 = cos(x) - sin(x)
ok("ex8 derivative", same(sp.diff(f8, x), d8))
ok("ex8 zeros", same(d8.subs(x, 5 * pi / 4), 0) and d8.subs(x, pi) == -1)
ok("ex8 no zero inside", all(d8.subs(x, t) < 0 for t in [3 * pi / 4, pi, R(6, 5) * pi]))
ok("ex8 endpoint values", same((sin(x) + cos(x)).subs(x, 5 * pi / 4), -sqrt(2))
   and same((sin(x) + cos(x)).subs(x, 3 * pi / 4), 0))
ok("ex8 area", same(abs(I(d8, 3 * pi / 4, 5 * pi / 4)), sqrt(2)))

# ---- practice A ----
ok("A1", anti(-4 * cos(x) + sin(x), 4 * sin(x) + cos(x)))
ok("A2", I(sin(x), 0, pi / 3) == R(1, 2))
ok("A3", anti(sin(4 * x) / 4, cos(4 * x)))
ok("A4", I(1 / cos(x) ** 2, 0, pi / 4) == 1)
ok("A5", I(cos(x), -pi / 2, pi / 2) == 2)

# ---- practice B ----
ok("B1", I(sin(2 * x), 0, pi / 4) == R(1, 2))
ok("B2", same(I(cos(x) ** 2, 0, pi / 4), pi / 8 + R(1, 4)))
ok("B3", I(cos(x), 0, pi / 2) + abs(I(cos(x), pi / 2, pi)) == 2 and I(cos(x), 0, pi) == 0)
ok("B4", I(cos(x) ** 3 * sin(x), 0, pi / 2) == R(1, 4))
fB5 = 2 * sin(3 * x) + 3
ok("B5", anti(fB5, 6 * cos(3 * x)) and fB5.subs(x, pi / 6) == 5)

# ---- practice C ----
fC1 = 2 * sin(x) / (cos(x) ** 2 - 1)
ok("C1 simplify", same(fC1, -2 / sin(x)))
dC1 = sp.diff(fC1, x)
ok("C1 derivative", same(dC1, 2 * cos(x) / sin(x) ** 2))
ok("C1 interval", pi / 2 < R(17, 10) and 2 < pi)
ok("C1 sign", all(dC1.subs(x, t).evalf() < 0 for t in [R(17, 10), R(18, 10), 2]))
aC1 = 2 / sin(2) - 2 / sin(R(17, 10))
ok("C1 area exact", abs(sp.Integral(dC1, (x, R(17, 10), 2)).evalf() + aC1.evalf()) < 1e-12)
ok("C1 area approx", abs(aC1.evalf() - 0.183) < 5e-4)
ok("C1 calculator values", abs(sin(2).evalf() - 0.9093) < 5e-5 and abs(sin(R(17, 10)).evalf() - 0.9917) < 5e-5
   and abs(2 / 0.9093 - 2.1995) < 1e-4 and abs(2 / 0.9917 - 2.0168) < 1e-4)

fC2 = (1 + cos(x)) * sin(x)
dC2 = sp.diff(fC2, x)
ok("C2 derivative", same(dC2, 2 * cos(x) ** 2 + cos(x) - 1) and same(dC2, (2 * cos(x) - 1) * (cos(x) + 1)))
gC2 = fC2 ** 2 * dC2
ok("C2 zeros", gC2.subs(x, 0) == 0 and same(gC2.subs(x, pi / 3), 0))
ok("C2 sign", gC2.subs(x, pi / 6).evalf() > 0 and gC2.subs(x, pi / 2).evalf() < 0
   and gC2.subs(x, R(9, 10) * pi).evalf() < 0)
ok("C2 f(pi/3)", same(fC2.subs(x, pi / 3), 3 * sqrt(3) / 4))
ok("C2 area", same(I(gC2, 0, pi / 3), 27 * sqrt(3) / 64))
ok("C2 approx", abs((27 * sqrt(3) / 64).evalf() - 0.73) < 5e-3)

fC3 = sin(x) + sin(2 * x)
ok("C3a zeros", all(same(fC3.subs(x, t), 0) for t in [0, 2 * pi / 3, pi]))
ok("C3a no other zero", fC3.subs(x, pi / 3) > 0 and fC3.subs(x, 5 * pi / 6) < 0)
FC3 = -cos(x) - cos(2 * x) / 2
ok("C3b antiderivative", anti(FC3, fC3))
ok("C3b values", FC3.subs(x, 0) == -R(3, 2) and FC3.subs(x, 2 * pi / 3) == R(3, 4) and FC3.subs(x, pi) == R(1, 2))
ok("C3b area", I(fC3, 0, 2 * pi / 3) == R(9, 4) and I(fC3, 2 * pi / 3, pi) == -R(1, 4))
ok("C3c", I(fC3, 0, pi) == 2)

# ---- common mistakes ----
ok("m5", I(sin(x), 0, pi) + abs(I(sin(x), pi, 2 * pi)) == 4)
ok("m6", anti(-cos(x) ** 4 / 4, cos(x) ** 3 * sin(x)))

# ---- self-check ----
ok("q2", anti(-cos(5 * x) / 5, sin(5 * x)))
ok("q4", I(sin(x), -1, 1) == 0)
ok("q5", I(sin(x) * cos(x), 0, pi / 2) == R(1, 2))
ok("q6", sum(abs(I(sin(x), k * pi, (k + 1) * pi)) for k in range(3)) == 6)

print(f"\n{count} checks passed")
