"""Checks for lesson 571-47-root-functions.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-47-root-functions.py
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

# ---- explanation ----
ok("part 1: points on sqrt", sqrt(1) == 1 and sqrt(4) == 2 and sqrt(9) == 3)
ok("part 3: sqrt((-3)^2) = 3", sqrt((-3) ** 2) == 3)
ok("part 3: sqrt(x^2) = |x|", sqrt(x**2) == sp.Abs(x))
ok("part 4: (sqrt x)'", same(D(sqrt(x)), 1 / (2 * sqrt(x))))
ok("part 4: (sqrt(x^2+9))'", same(D(sqrt(x**2 + 9)), x / sqrt(x**2 + 9)))
ok("part 4: (x sqrt(x-5))'", same(D(x * sqrt(x - 5)), (3 * x - 10) / (2 * sqrt(x - 5))))

# ---- examples ----
ok("ex1a", sp.solveset(6 - 2 * x >= 0, x, sp.S.Reals) == sp.Interval(-oo, 3))
ok("ex1b", sp.solveset(x**2 - 4 * x >= 0, x, sp.S.Reals) == sp.Union(sp.Interval(-oo, 0), sp.Interval(4, oo)))
ok("ex1c", sp.solveset(x + 3 > 0, x, sp.S.Reals) == sp.Interval.open(-3, oo))
ok("ex2a", same(D(sqrt(3 * x + 1)), 3 / (2 * sqrt(3 * x + 1))))
xp = sp.symbols("xp", positive=True)
ok("ex2b", same(sp.diff(xp**2 * sqrt(xp), xp), R(5, 2) * xp * sqrt(xp)))
ok("ex2c", same(D((x - 1) * sqrt(2 * x + 1)), 3 * x / sqrt(2 * x + 1)))
ok("ex3: squared equation roots 3, 11", sp.solve(x**2 - 14 * x + 33, x) == [3, 11])
ok("ex3: only 11 solves", sp.solve(sqrt(2 * x + 3) - (x - 6), x) == [11])
ok("ex3: check values", sqrt(9) == 3 and 3 - 6 == -3 and sqrt(25) == 5)
f = x - 4 * sqrt(x)
ok("ex4: f'", same(D(f), 1 - 2 / sqrt(x)))
ok("ex4: f'=0 at 4, f(4)=-4", sp.solve(D(f), x) == [4] and f.subs(x, 4) == -4)
ok("ex4: tangent at 1", tangent(f, 1) == -x - 2)
h = x * (x + 2)
ok("ex5: domain of h", sp.solveset(h >= 0, x, sp.S.Reals) == sp.Union(sp.Interval(-oo, -2), sp.Interval(0, oo)))
ok("ex5: domain of f", sp.solveset(x**2 * (x + 2) >= 0, x, sp.S.Reals) == sp.Interval(-2, oo))
kf = x * sqrt(x + 2)
ok("ex5: k negative on (-2,0)", signs(kf, [-1, R(-1, 2)]) == [-1, -1])
ok("ex5: k'(0) = sqrt 2", D(kf).subs(x, 0) == sqrt(2))
for n in (2, 3, 4, 5):
    g = x**n * sqrt(x + 2)
    ok(f"ex5: g'(0)=0 for n={n}", D(g).subs(x, 0) == 0)
    ok(f"ex5: sign of g on (-2,0) for n={n}", signs(g, [-1]) == [(-1) ** n])

# ---- practice ----
ok("A1b", sp.solveset(10 - 5 * x >= 0, x, sp.S.Reals) == sp.Interval(-oo, 2))
ok("A2", sqrt((-5) ** 2) == 5 and sqrt(5) ** 2 == 5 and sqrt(4 * x**2) == 2 * sp.Abs(x))
ok("A3a", same(D(6 * sqrt(x)), 3 / sqrt(x)))
ok("A3b", same(D(sqrt(5 * x - 2)), 5 / (2 * sqrt(5 * x - 2))))
ok("A3c", same(D(sqrt(x**2 + 1)), x / sqrt(x**2 + 1)))
ok("A4", sp.solve(sqrt(x - 1) - 3, x) == [10])
ok("B1a", sp.solveset(9 - x**2 >= 0, x, sp.S.Reals) == sp.Interval(-3, 3))
ok("B1b", sp.solveset(x**2 - x - 6 >= 0, x, sp.S.Reals) == sp.Union(sp.Interval(-oo, -2), sp.Interval(3, oo)))
ok("B2", same(D(x * sqrt(4 - x)), (8 - 3 * x) / (2 * sqrt(4 - x))) and sp.solve(D(x * sqrt(4 - x)), x) == [R(8, 3)])
ok("B3", sp.solve(x**2 - x - 6, x) == [-2, 3] and sp.solve(sqrt(x + 6) - x, x) == [3])
ok("B4", sp.solve(x**2 - 9 * x + 18, x) == [3, 6] and sp.solve(x + sqrt(x - 2) - 4, x) == [3])
ok("B5", tangent(sqrt(2 * x + 1), 4) == x / 3 + R(5, 3))
q = x / (x**2 - 1)
ok("C1: domain f", sp.solveset(x**2 - 1 > 0, x, sp.S.Reals) == sp.Union(sp.Interval.open(-oo, -1), sp.Interval.open(1, oo)))
ok("C1: domain h", sp.solveset(q >= 0, x, sp.S.Reals) == sp.Union(sp.Interval.Lopen(-1, 0), sp.Interval.open(1, oo)))
ok("C1: sign row", signs(q, [-2, R(-1, 2), R(1, 2), 2]) == [-1, 1, -1, 1])
f = sqrt(x**2 * (3 - x))
ok("C2: domain", sp.solveset(x**2 * (3 - x) >= 0, x, sp.S.Reals) == sp.Interval(-oo, 3))
ok("C2: f(-1)=2, other is -2", f.subs(x, -1) == 2 and (x * sqrt(3 - x)).subs(x, -1) == -2)
ok("C2: derivative", same(D(x * sqrt(3 - x)), (6 - 3 * x) / (2 * sqrt(3 - x))) and sp.solve(D(x * sqrt(3 - x)), x) == [2])

# ---- self-check ----
ok("S6: no solution", sp.solve(sqrt(x + 1) + 2, x) == [])

print(f"\n{count} checks passed")
