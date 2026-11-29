"""Checks for lesson 571-49-root-quotient.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-49-root-quotient.py
"""
import sympy as sp

x, t = sp.symbols("x t", real=True)
oo = sp.oo
pi = sp.pi
sqrt, sin, cos, tan = sp.sqrt, sp.sin, sp.cos, sp.tan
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


def signs(f, pts, v=x):
    return [int(sp.sign(sp.N(f.subs(v, p)))) for p in pts]


def tangent(f, x0):
    return sp.expand(f.subs(x, x0) + D(f).subs(x, x0) * (x - x0))


R = sp.Rational

a = sp.symbols("a", positive=True)
Reals = sp.S.Reals
U, I, Io = sp.Union, sp.Interval, sp.Interval.open


def near(v, target, tol=0.0005):
    return abs(sp.N(v) - target) < tol


# ---- explanation ----
ok("s1: domain", sp.solveset(x - 1 > 0, x, Reals) == Io(1, oo))
ok("s1: vertical asymptote", sp.limit(x / sqrt(x - 1), x, 1, "+") == oo)
f = x / sqrt(x**2 - 25)
ok("s2: table", near(f.subs(x, 10), 1.155) and near(f.subs(x, 100), 1.00125, 5e-6) and near(f.subs(x, -10), -1.155) and near(f.subs(x, -100), -1.00125, 5e-6))
ok("s2: two horizontal asymptotes", sp.limit(f, x, oo) == 1 and sp.limit(f, x, -oo) == -1)
ok("s2: no horizontal asymptote", sp.limit(x / sqrt(x - 1), x, oo) == oo)
ok("s3: derivative", same(D(x / sqrt(x - 1)), (x - 2) / (2 * (x - 1) * sqrt(x - 1))))
F = sp.Function("F")
ok("s4: derivative of sqrt(f)", same(D(sqrt(F(x))), D(F(x)) / (2 * sqrt(F(x)))))
ok("s4: sqrt above/below", sqrt(R(1, 4)) > R(1, 4) and sqrt(9) < 9 and sqrt(1) == 1 and sqrt(0) == 0)

# ---- examples ----
f = x / sqrt(x - 1)
ok("ex1: critical point", sp.solve(D(f), x) == [2] and f.subs(x, 2) == 2)
ok("ex1: sign of f'", signs(D(f), [R(3, 2), 3]) == [-1, 1])

f = 2 * x / sqrt(x**2 + 1)
ok("ex2: asymptotes", sp.limit(f, x, oo) == 2 and sp.limit(f, x, -oo) == -2)
ok("ex2: numbers", near(f.subs(x, 10), 1.990) and near(f.subs(x, -10), -1.990))
ok("ex2: derivative", same(D(f), 2 / ((x**2 + 1) * sqrt(x**2 + 1))))
ok("ex2: never reaches 2", sp.solveset(f**2 - 4, x, Reals) == sp.S.EmptySet)

f = x / sqrt(x**2 - a**2)
ok("ex3: domain (a=3)", sp.solveset(x**2 - 9 > 0, x, Reals) == U(Io(-oo, -3), Io(3, oo)))
ok("ex3: vertical", sp.limit(f, x, a, "+") == oo and sp.limit(f, x, -a, "-") == -oo)
ok("ex3: horizontal", sp.limit(f, x, oo) == 1 and sp.limit(f, x, -oo) == -1)
ok("ex3: odd", same(f.subs(x, -x), -f))
ok("ex3: derivative", same(D(f), -a**2 / ((x**2 - a**2) * sqrt(x**2 - a**2))))
ok("ex3: decreasing both sides (a=1)", signs(D(f).subs(a, 1), [-3, 3]) == [-1, -1])
ok("ex3: branch positions (a=1)", signs((f - 1).subs(a, 1), [2, 50]) == [1, 1] and signs((f + 1).subs(a, 1), [-2, -50]) == [-1, -1])

f = 4 * x - x**2
g = sqrt(f)
ok("ex4: parabola", sp.solve(f, x) == [0, 4] and f.subs(x, 2) == 4 and D(f).subs(x, 2) == 0)
ok("ex4: g", same(D(g), (2 - x) / sqrt(4 * x - x**2)) and g.subs(x, 2) == 2)
ok("ex4: vertical tangents", sp.limit(D(g), x, 0, "+") == oo and sp.limit(D(g), x, 4, "-") == -oo)

f = 4 * x / (x - 1)
ok("ex5: f decreasing", same(D(f), -4 / (x - 1) ** 2))
ok("ex5: f asymptotes", sp.limit(f, x, oo) == 4 and sp.limit(f, x, -oo) == 4 and sp.limit(f, x, 1, "+") == oo and sp.limit(f, x, 1, "-") == -oo)
ok("ex5: domain of g", sp.solveset(f >= 0, x, Reals) == U(I(-oo, 0), Io(1, oo)))
g = sqrt(f)
ok("ex5: g asymptotes", sp.limit(g, x, oo) == 2 and sp.limit(g, x, -oo) == 2 and sp.limit(g, x, 1, "+") == oo)
ok("ex5: sides of y=2", signs(g - 2, [-10, 10]) == [-1, 1])
ok("ex5: g decreasing", signs(D(g), [-3, 3]) == [-1, -1])
ok("ex5: vertical tangent at 0", sp.limit(D(g), x, 0, "-") == -oo)

# ---- practice ----
ok("A1", sp.solveset(x - 2 > 0, x, Reals) == Io(2, oo) and sp.solveset(9 - x**2 > 0, x, Reals) == Io(-3, 3))
f = 3 * x / sqrt(x**2 + 4)
ok("A2", sp.limit(f, x, oo) == 3 and sp.limit(f, x, -oo) == -3)
f = -(x + 1) * (x - 3)
ok("A3", f.subs(x, 1) == 4 and D(f).subs(x, 1) == 0 and sqrt(f).subs(x, 1) == 2 and sp.solveset(f >= 0, x, Reals) == I(-1, 3))
ok("A4", sqrt(R(1, 4)) == R(1, 2) and sqrt(9) == 3)
f = sqrt(x) / (x + 1)
ok("B1: derivative", same(D(f), (1 - x) / (2 * sqrt(x) * (x + 1) ** 2)))
ok("B1: max", sp.solve(D(f), x) == [1] and f.subs(x, 1) == R(1, 2) and signs(D(f), [R(1, 4), 4]) == [1, -1])
ok("B1: asymptote", sp.limit(f, x, oo) == 0 and f.subs(x, 100) == R(10, 101) and near(R(10, 101), 0.099))
ok("B1: vertical tangent", sp.limit(D(f), x, 0, "+") == oo)
f = (x + 1) / sqrt(x**2 + 3)
ok("B2: asymptotes", sp.limit(f, x, oo) == 1 and sp.limit(f, x, -oo) == -1)
ok("B2: derivative", same(D(f), (3 - x) / ((x**2 + 3) * sqrt(x**2 + 3))))
ok("B2: max", sp.solve(D(f), x) == [3] and same(f.subs(x, 3), 2 * sqrt(3) / 3) and near(2 * sqrt(3) / 3, 1.155))
ok("B2: crosses y=1 at x=1", sp.solve(f - 1, x) == [1])
ok("B3", 3**2 == 9)
f = 1 / sqrt(4 - x**2)
ok("B4: domain", sp.solveset(4 - x**2 > 0, x, Reals) == Io(-2, 2))
ok("B4: derivative", same(D(f), x / ((4 - x**2) * sqrt(4 - x**2))))
ok("B4: min", f.subs(x, 0) == R(1, 2) and signs(D(f), [-1, 1]) == [-1, 1])
ok("B4: vertical asymptotes", sp.limit(f, x, 2, "-") == oo and sp.limit(f, x, -2, "+") == oo)

f1 = x / sqrt(x**2 - 1)
g1 = sqrt(x) / (x**2 - 1)
h1 = sqrt(x / (x**2 - 1))
ok("C1: f asymptotes", sp.limit(f1, x, oo) == 1 and sp.limit(f1, x, -oo) == -1)
ok("C1: g signs and ends", signs(g1, [R(1, 2), 2]) == [-1, 1] and g1.subs(x, 0) == 0 and sp.limit(g1, x, 1, "-") == -oo and sp.limit(g1, x, 1, "+") == oo and sp.limit(g1, x, oo) == 0)
ok("C1: h shape", h1.subs(x, 0) == 0 and sp.limit(h1, x, -1, "+") == oo and sp.limit(h1, x, 1, "+") == oo and sp.limit(h1, x, oo) == 0)

f = 3 + x / sqrt(x**2 - 25)
ok("C2: domain", sp.solveset(x**2 - 25 > 0, x, Reals) == U(Io(-oo, -5), Io(5, oo)))
ok("C2: asymptotes", sp.limit(f, x, oo) == 4 and sp.limit(f, x, -oo) == 2)
ok("C2: area", (5 - (-5)) * (4 - 2) == 20)

f = (x**2 - 9) / sqrt(x + a)
ok("C3: a", sp.solve(a**2 - 9, a) == [3])
f3 = f.subs(a, 3)
ok("C3: no vertical asymptote", sp.limit(f3, x, -3, "+") == 0)
ok("C3: vertical asymptote otherwise", sp.limit(f.subs(a, 2), x, -2, "+") == -oo and sp.limit(f.subs(a, 4), x, -4, "+") == oo)
ok("C3: simplified", same(f3, (x - 3) * sqrt(x + 3)))
ok("C3: no horizontal asymptote", sp.limit(f3, x, oo) == oo)
ok("C3: intercepts", same(f3.subs(x, 0), -3 * sqrt(3)) and f3.subs(x, 3) == 0)
ok("C3: derivative", same(D((x - 3) * sqrt(x + 3)), (3 * x + 3) / (2 * sqrt(x + 3))))
ok("C3: min", same(f3.subs(x, -1), -4 * sqrt(2)) and near(-4 * sqrt(2), -5.66, 0.005) and signs(D(f3), [-2, 0]) == [-1, 1])

# ---- self-check ----
f = 5 * x / sqrt(x**2 + 1)
ok("S2", sp.limit(f, x, oo) == 5 and sp.limit(f, x, -oo) == -5)
ok("S4, S6", sqrt(16) == 4 and 5**2 == 25)

print(f"\n{count} checks passed")
