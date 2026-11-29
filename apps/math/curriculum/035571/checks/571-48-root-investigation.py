"""Checks for lesson 571-48-root-investigation.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-48-root-investigation.py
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

k = sp.symbols("k", real=True)
Reals = sp.S.Reals

# ---- explanation ----
ok("s3: slopes of sqrt", [D(sqrt(x)).subs(x, v) for v in (1, R(1, 100), R(1, 10000))] == [R(1, 2), 5, 50])
ok("s3: slope unbounded at 0", sp.limit(D(sqrt(x)), x, 0, "+") == oo)
ok("s4: product derivative", same(D(x * sqrt(4 - x)), (8 - 3 * x) / (2 * sqrt(4 - x))))
ok("s4: sum derivative", same(D(x + sqrt(8 - x**2)), 1 - x / sqrt(8 - x**2)))

# ---- examples ----
f = x - 2 * sqrt(x)
ok("ex1: zeros", sp.solve(f, x) == [0, 4])
ok("ex1: sign", signs(f, [1, 9]) == [-1, 1])
ok("ex1: derivative", same(D(f), (sqrt(x) - 1) / sqrt(x)) and sp.solve(D(f), x) == [1])
ok("ex1: sign of f'", signs(D(f), [R(1, 4), 4]) == [-1, 1])
ok("ex1: min value", f.subs(x, 1) == -1)
ok("ex1: slope to -oo at 0", sp.limit(D(f), x, 0, "+") == -oo)
xp = sp.symbols("xp", positive=True)
ok("ex1: second derivative", same(D(f, x).diff(x).subs(x, xp), 1 / (2 * xp * sqrt(xp))))

f = x * sqrt(4 - x)
ok("ex2: zeros", sp.solve(f, x) == [0, 4])
ok("ex2: sign", signs(f, [-1, 1]) == [-1, 1])
ok("ex2: critical point", sp.solve(D(f), x) == [R(8, 3)])
ok("ex2: sign of f'", signs(D(f), [0, 3]) == [1, -1])
ok("ex2: max value", same(f.subs(x, R(8, 3)), 16 * sqrt(3) / 9) and abs(sp.N(16 * sqrt(3) / 9) - 3.08) < 0.005)
ok("ex2: numerator at 4", (8 - 3 * x).subs(x, 4) == -4)
ok("ex2: f -> -oo", sp.limit(f, x, -oo) == -oo)

f = x + sqrt(8 - x**2)
ok("ex3: domain", sp.solveset(8 - x**2 >= 0, x, Reals) == sp.Interval(-2 * sqrt(2), 2 * sqrt(2)))
ok("ex3: squared equation", sp.solve(8 - 2 * x**2, x) == [-2, 2])
ok("ex3: only x=2", sp.solve(D(f), x) == [2])
ok("ex3: f'(0)=1", D(f).subs(x, 0) == 1)
ok("ex3: f'(2.5)", abs(sp.N(D(f).subs(x, R(5, 2))) + 0.89) < 0.005)
ok("ex3: values", f.subs(x, 2) == 4 and f.subs(x, -2 * sqrt(2)) == -2 * sqrt(2) and f.subs(x, 2 * sqrt(2)) == 2 * sqrt(2))
ok("ex3: abs min is left end", sp.minimum(f, x, sp.Interval(-2 * sqrt(2), 2 * sqrt(2))) == -2 * sqrt(2))

f = sqrt(x**2 - 4 * x)
ok("ex4: domain", sp.solveset(x**2 - 4 * x >= 0, x, Reals) == sp.Union(sp.Interval(-oo, 0), sp.Interval(4, oo)))
ok("ex4: derivative", same(D(f), (x - 2) / sqrt(x**2 - 4 * x)))
ok("ex4: sign of f'", signs(D(f), [-1, 5]) == [-1, 1])
ok("ex4: no horizontal asymptote", sp.limit(f, x, oo) == oo and sp.limit(f, x, -oo) == oo)

f = x * sqrt(21 - x)
ok("ex5: domain", sp.solveset(21 - x >= 0, x, Reals) == sp.Interval(-oo, 21))
ok("ex5: sign", signs(f, [-1, 1, 20]) == [-1, 1, 1])
ok("ex5: derivative", same(D(f), (42 - 3 * x) / (2 * sqrt(21 - x))))
ok("ex5: max", sp.solve(D(f), x) == [14] and f.subs(x, 14) == 14 * sqrt(7) and abs(sp.N(14 * sqrt(7)) - 37.04) < 0.005)
ok("ex5: sign of f'", signs(D(f), [0, 20]) == [1, -1])
ok("ex5: numerator at 21", (42 - 3 * x).subs(x, 21) == -21)
f2 = sp.simplify(D(f).diff(x))
ok("ex5: concave down, no inflection", sp.solveset(f2, x, sp.Interval.open(-oo, 21)) == sp.S.EmptySet and signs(f2, [-5, 0, 10, 20]) == [-1, -1, -1, -1])

# ---- practice ----
ok("A1", same(D(sqrt(x - 3)), 1 / (2 * sqrt(x - 3))) and sqrt(x - 3).subs(x, 3) == 0)
ok("A2", [D(sqrt(x)).subs(x, v) for v in (4, R(1, 4), R(1, 100))] == [R(1, 4), 1, 5])
f = 2 * sqrt(x) - x
ok("A3", sp.solve(D(f), x) == [1] and f.subs(x, 1) == 1 and signs(D(f), [R(1, 4), 4]) == [1, -1])
f = sqrt(9 - x**2)
ok("A4", same(D(f), -x / sqrt(9 - x**2)) and f.subs(x, 0) == 3 and signs(D(f), [-1, 1]) == [1, -1] and f.subs(x, 3) == 0 and f.subs(x, -3) == 0)
f = x * sqrt(x + 3)
ok("B1: derivative", same(D(f), (3 * x + 6) / (2 * sqrt(x + 3))))
ok("B1: min", sp.solve(D(f), x) == [-2] and f.subs(x, -2) == -2 and signs(D(f), [R(-5, 2), 0]) == [-1, 1])
ok("B1: zeros and sign", sp.solve(f, x) == [-3, 0] and signs(f, [-1, 1]) == [-1, 1])
f = x - sqrt(2 * x - 1)
ok("B2: derivative", same(D(f), 1 - 1 / sqrt(2 * x - 1)) and sp.solve(D(f), x) == [1])
ok("B2: values", f.subs(x, 1) == 0 and f.subs(x, R(1, 2)) == R(1, 2) and signs(D(f), [R(3, 4), 2]) == [-1, 1])
ok("B2: f>=0", sp.minimum(f, x, sp.Interval(R(1, 2), oo)) == 0)
f = sqrt(x**2 + 2 * x + 5)
ok("B3", sp.expand((x + 1) ** 2 + 4) == x**2 + 2 * x + 5 and same(D(f), (x + 1) / f) and f.subs(x, -1) == 2)
ok("B4", same(D(sqrt(xp), xp).diff(xp), -1 / (4 * xp * sqrt(xp))))
II = -x * sqrt(6 - x)
ok("C1: signs of II", signs(II, [-1, 3]) == [1, -1] and II.subs(x, 6) == 0)
ok("C1: signs of I", signs(x * sqrt(6 - x), [-1, 3]) == [-1, 1])
ok("C1: III, IV defined only for x>=6", sp.solveset(x - 6 >= 0, x, Reals) == sp.Interval(6, oo))
f = (x - 3) * sqrt(x)
ok("C2: zeros", sp.solve(f, x) == [0, 3])
ok("C2: derivative", same(D(f), (3 * x - 3) / (2 * sqrt(x))) and sp.solve(D(f), x) == [1] and f.subs(x, 1) == -2)
ok("C2: sign of f'", signs(D(f), [R(1, 4), 4]) == [-1, 1])
def nsol(kv):
    u = sp.symbols("u", real=True)  # x = u**2, u >= 0
    return len({r for r in sp.real_roots(u**3 - 3 * u - kv, u) if r >= 0})


ok("C2: number of solutions", [nsol(v) for v in (-3, -2, -1, 0, 1)] == [0, 1, 2, 2, 1])

# ---- self-check ----
ok("S4", sp.solve(D(x * sqrt(4 - x)), x) == [R(8, 3)])
ok("S6", sp.solve(sqrt(8 - x**2) - x, x) == [2])

print(f"\n{count} checks passed")
