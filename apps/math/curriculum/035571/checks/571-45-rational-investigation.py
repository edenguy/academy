"""Checks for lesson 571-45-rational-investigation.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-45-rational-investigation.py
"""
import sympy as sp

x, h, k = sp.symbols("x h k", real=True)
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


def tangent(f, x0):
    return sp.expand(f.subs(x, x0) + D(f).subs(x, x0) * (x - x0))


R = sp.Rational

# ---- explanation ----
ok("part 1: difference quotient of 1/x", same((1 / (x + h) - 1 / x) / h, -1 / (x * (x + h))))
ok("part 1: (1/x)' = -1/x^2", same(D(1 / x), -1 / x**2))
u, v = sp.Function("u")(x), sp.Function("v")(x)
ok("part 1: (1/u)' = -u'/u^2", same(D(1 / u), -D(u) / u**2))
ok("part 1: (1/(x^2+1))'", same(D(1 / (x**2 + 1)), -2 * x / (x**2 + 1) ** 2))
ok("part 1: (5/x)'", same(D(5 / x), -5 / x**2))
ok("part 2: quotient rule from product and chain", same(D(u) / v + u * (-D(v) / v**2), (D(u) * v - u * D(v)) / v**2)
   and same(D(u / v), (D(u) * v - u * D(v)) / v**2))
ok("part 2: ((2x+1)/(x-3))' = -7/(x-3)^2", same(D((2 * x + 1) / (x - 3)), -7 / (x - 3) ** 2))
ok("part 3: 1/x: f(-1) < f(1)", (1 / x).subs(x, -1) == -1 and (1 / x).subs(x, 1) == 1)

# ---- examples ----
ok("ex1a", same(D(3 / x), -3 / x**2))
ok("ex1b", same(D(1 / (x**2 + 1)), -2 * x / (x**2 + 1) ** 2))
ok("ex1c", same(D(4 / (2 * x - 1)), -8 / (2 * x - 1) ** 2))
f = x**2 / (x + 1)
ok("ex2: derivative", same(D(f), (x**2 + 2 * x) / (x + 1) ** 2))
ok("ex2: zeros", set(sp.solve(D(f), x)) == {0, -2})
f = (x + 2) / (x - 1)
ok("ex3: derivative", same(D(f), -3 / (x - 1) ** 2))
ok("ex3: tangent y=-3x+10", f.subs(x, 2) == 4 and D(f).subs(x, 2) == -3 and same(tangent(f, 2), -3 * x + 10))
f = x**2 / (x - 1)
ok("ex4: derivative", same(D(f), x * (x - 2) / (x - 1) ** 2))
ok("ex4: zeros and values", set(sp.solve(D(f), x)) == {0, 2} and f.subs(x, 0) == 0 and f.subs(x, 2) == 4)
ok("ex4: sign table", signs(D(f), [-1, R(1, 2), R(3, 2), 3]) == [1, -1, -1, 1])
ok("ex4: sides of x=1", sp.limit(f, x, 1, "-") == -oo and sp.limit(f, x, 1, "+") == oo)
ok("ex4: no horizontal asymptote", sp.limit(f, x, oo) == oo and sp.limit(f, x, -oo) == -oo)
f = 6 / (x**2 + 3)
ok("ex5: f'", same(D(f), -12 * x / (x**2 + 3) ** 2))
ok("ex5: max (0,2)", f.subs(x, 0) == 2 and signs(D(f), [-1, 1]) == [1, -1])
ok("ex5: f'' intermediate step", same(D(D(f)), (-12 * (x**2 + 3) + 48 * x**2) / (x**2 + 3) ** 3))
ok("ex5: f''", same(D(D(f)), 36 * (x**2 - 1) / (x**2 + 3) ** 3))
ok("ex5: concavity signs", signs(D(D(f)), [-2, 0, 2]) == [1, -1, 1])
ok("ex5: inflection heights", f.subs(x, 1) == R(3, 2) and f.subs(x, -1) == R(3, 2))
ok("ex5: asymptote y=0", sp.limit(f, x, oo) == 0)
# ex6: summer 2025 A, Q1 d (1)-(2)
f = 2 * (x + 1) / (x**2 + 2 * x) ** 2
pts = [-3, R(-3, 2), R(-1, 2), 1]
ok("ex6 (1): signs -,-,+,+", signs(f, pts) == [-1, -1, 1, 1])
ok("ex6 (1): zero only at x=-1", sp.solve(f, x) == [-1])
graphs = {  # sign left of -2, signs in the middle branch (left part, right part), sign right of 0
    "I": [1, -1, 1, 1], "II": [1, 1, -1, -1], "III": [-1, -1, 1, 1], "IV": [-1, 1, -1, 1]}
ok("ex6 (2): only graph III matches", [n for n, s in graphs.items() if s == signs(f, pts)] == ["III"])
ok("ex6: derivative", same(D(f), 2 * (-3 * x**2 - 6 * x - 4) / (x**2 + 2 * x) ** 3))
ok("ex6: intermediate step", same(D(f), (2 * (x**2 + 2 * x) - 8 * (x + 1) ** 2) / (x**2 + 2 * x) ** 3))
ok("ex6: numerator has no roots", sp.discriminant(-3 * x**2 - 6 * x - 4, x) == 36 - 48
   and sp.solve(-3 * x**2 - 6 * x - 4, x) == [] and (-3 * x**2 - 6 * x - 4).subs(x, 0) < 0)
ok("ex6: monotonicity -,+,+,-", signs(D(f), pts) == [-1, 1, 1, -1])
ok("ex6: behaviour at the asymptotes matches III",
   sp.limit(f, x, -2, "-") == -oo and sp.limit(f, x, -2, "+") == -oo
   and sp.limit(f, x, 0, "-") == oo and sp.limit(f, x, 0, "+") == oo and sp.limit(f, x, oo) == 0)

# ---- practice A ----
ok("A1a", same(D(5 / x), -5 / x**2))
ok("A1b", same(D(1 / (x - 4)), -1 / (x - 4) ** 2))
ok("A1c", same(D(2 / (x**2 + 5)), -4 * x / (x**2 + 5) ** 2))
ok("A2", same(D((3 * x - 1) / (x + 2)), 7 / (x + 2) ** 2))
f = (x**2 + 1) / x
ok("A3", same(D(f), (x**2 - 1) / x**2) and set(sp.solve(D(f), x)) == {1, -1} and same(D(f), 1 - 1 / x**2))
f = 4 / x
ok("A4: tangent y=-x+4", f.subs(x, 2) == 2 and D(f).subs(x, 2) == -1 and same(tangent(f, 2), -x + 4))
f = (x - 1) / (x + 1)
ok("A5: f' = 2/(x+1)^2", same(D(f), 2 / (x + 1) ** 2) and sp.solve(D(f), x) == [])

# ---- practice B ----
f = 1 / (x**2 - 4 * x)
ok("B1a: domain and asymptotes", set(sp.solve(x**2 - 4 * x, x)) == {0, 4} and sp.limit(f, x, oo) == 0)
ok("B1b: derivative", same(D(f), -(2 * x - 4) / (x**2 - 4 * x) ** 2))
ok("B1b: sign table", sp.solve(D(f), x) == [2] and signs(D(f), [-1, 1, 3, 5]) == [1, 1, -1, -1])
ok("B1b: max (2,-1/4)", f.subs(x, 2) == R(-1, 4))
f = (x**2 + 3) / (x - 1)
ok("B2: derivative", same(D(f), (x - 3) * (x + 1) / (x - 1) ** 2))
ok("B2: sign table", signs(D(f), [-2, 0, 2, 4]) == [1, -1, -1, 1])
ok("B2: values", f.subs(x, -1) == -2 and f.subs(x, 3) == 6)
f = 2 * x / (x + 1)
ok("B3: derivative", same(D(f), 2 / (x + 1) ** 2))
ok("B3: points", set(sp.solve(sp.Eq(D(f), R(1, 2)), x)) == {1, -3} and f.subs(x, 1) == 1 and f.subs(x, -3) == 3)
ok("B3: tangents", same(tangent(f, 1), x / 2 + R(1, 2)) and same(tangent(f, -3), x / 2 + R(9, 2)))
f = 8 * x / (x**2 + 4)
ok("B4: derivative", same(D(f), 8 * (4 - x**2) / (x**2 + 4) ** 2))
ok("B4: sign table", signs(D(f), [-3, 0, 3]) == [-1, 1, -1])
ok("B4: values, odd, asymptote", f.subs(x, 2) == 2 and f.subs(x, -2) == -2 and same(f.subs(x, -x), -f)
   and sp.limit(f, x, oo) == 0 and sp.limit(f, x, -oo) == 0 and sp.solve(f, x) == [0])
ok("B4: below axis on the left, above on the right", f.subs(x, -10) < 0 and f.subs(x, 10) > 0)
f = 4 / (x**2 + 12)
ok("B5: f'", same(D(f), -8 * x / (x**2 + 12) ** 2) and f.subs(x, 0) == R(1, 3))
ok("B5: f''", same(D(D(f)), 24 * (x**2 - 4) / (x**2 + 12) ** 3))
ok("B5: concavity and inflection", signs(D(D(f)), [-3, 0, 3]) == [1, -1, 1] and f.subs(x, 2) == R(1, 4)
   and f.subs(x, -2) == R(1, 4))

# ---- practice C ----
f = (x**2 - 3 * x) / (x + 1)
ok("C1a: numerator at -1 is 4; intercepts", (x**2 - 3 * x).subs(x, -1) == 4 and set(sp.solve(f, x)) == {0, 3})
ok("C1b: derivative", same(D(f), (x + 3) * (x - 1) / (x + 1) ** 2))
ok("C1b: sign table", signs(D(f), [-4, -2, 0, 2]) == [1, -1, -1, 1])
ok("C1b: values", f.subs(x, -3) == -9 and f.subs(x, 1) == -1)
ok("C1c: sides of x=-1", sp.limit(f, x, -1, "-") == -oo and sp.limit(f, x, -1, "+") == oo
   and sp.limit(f, x, -oo) == -oo and sp.limit(f, x, oo) == oo)
nsol = lambda kv: len(sp.solve(sp.Eq(f, kv), x))
ok("C1d: number of solutions of f=k", nsol(-5) == 0 and nsol(-2) == 0 and nsol(-9) == 1 and nsol(-1) == 1
   and nsol(-10) == 2 and nsol(0) == 2)
disc = sp.discriminant(sp.expand(x**2 - 3 * x - k * (x + 1)), x)
ok("C1d: discriminant negative exactly for -9<k<-1", same(disc, (k + 9) * (k + 1)))
f = (x**2 - x) / (x**2 - 1)
ok("C2a: reduced form, hole, asymptotes", same(sp.cancel(f), x / (x + 1)) and sp.limit(f, x, 1) == R(1, 2)
   and sp.limit(f, x, -1, "-") == oo and sp.limit(f, x, -1, "+") == -oo and sp.limit(f, x, oo) == 1)
ok("C2b: derivative", same(D(f), 1 / (x + 1) ** 2))
g = x / (x + 1)
ok("C2c: points with slope 1", set(sp.solve(sp.Eq(D(g), 1), x)) == {0, -2} and g.subs(x, -2) == 2)
ok("C2c: tangents", same(tangent(g, 0), x) and same(tangent(g, -2), x + 4))
f = (x - 1) ** 2 / x**2
ok("C3a: asymptotes", sp.limit(f, x, 0, "-") == oo and sp.limit(f, x, 0, "+") == oo and sp.limit(f, x, oo) == 1
   and sp.limit(f, x, -oo) == 1)
ok("C3b: derivative", same(D(f), 2 * (x - 1) / x**3))
ok("C3b: sign table and min", signs(D(f), [-1, R(1, 2), 2]) == [1, -1, 1] and f.subs(x, 1) == 0)
ok("C3c: crosses y=1 at x=1/2", sp.solve(sp.Eq(f, 1), x) == [R(1, 2)])
ok("C3d: f''", same(D(D(f)), (6 - 4 * x) / x**4))
ok("C3d: concavity and inflection", signs(D(D(f)), [-1, 1, 2]) == [1, 1, -1] and f.subs(x, R(3, 2)) == R(1, 9))
ok("C3e: left branch above y=1, right end below", f.subs(x, -5) > 1 and f.subs(x, 10) < 1)

# ---- self-check ----
ok("S1", same(D(2 / x), -2 / x**2))
ok("S2", same(D(1 / (x**2 + 7)), -2 * x / (x**2 + 7) ** 2))
ok("S3", same(D((x + 3) / (x - 2)), -5 / (x - 2) ** 2))
fp = (x - 4) / (x - 1) ** 2
ok("S5: min at x=4", signs(fp, [0, 2, 5]) == [-1, -1, 1])
ok("S6", D(x / (x + 1)).subs(x, 0) == 1)

print(f"\n{count} checks passed")
