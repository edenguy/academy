"""Checks for lesson 571-44-rational-asymptotes.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-44-rational-asymptotes.py
"""
import sympy as sp

x, k, a, b = sp.symbols("x k a b", real=True)
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(p, q):
    return sp.simplify(p - q) == 0


def poles(f):
    """x values where the ORIGINAL denominator vanishes."""
    return set(sp.solve(sp.denom(sp.together(f)), x))


def lim(f, x0, side=None):
    return sp.limit(f, x, x0, side) if side else sp.limit(f, x, x0)


oo = sp.oo

# ---- explanation ----
g = (x + 1) / (x**2 - 9)
ok("part 1: domain of (x+1)/(x^2-9)", set(sp.solve(x**2 - 9, x)) == {3, -3})
ok("part 1: x/(x^2+1) defined everywhere", sp.solve(x**2 + 1, x) == [])
f = 1 / (x - 2)
vals = {sp.Rational(19, 10): -10, sp.Rational(199, 100): -100, sp.Rational(1999, 1000): -1000,
        sp.Rational(2001, 1000): 1000, sp.Rational(201, 100): 100, sp.Rational(21, 10): 10}
ok("part 2: table of 1/(x-2)", all(f.subs(x, p) == v for p, v in vals.items()))
ok("part 2: one-sided behaviour at 2", lim(f, 2, "+") == oo and lim(f, 2, "-") == -oo)
f = (x**2 - 4) / (x - 2)
ok("part 3: (x^2-4)/(x-2) = x+2", same(sp.cancel(f), x + 2))
ok("part 3: hole at (2,4)", lim(f, 2) == 4)
f = (x - 2) / (x - 2) ** 2
ok("part 3: (x-2)/(x-2)^2 still has asymptote", lim(f, 2, "+") == oo and lim(f, 2, "-") == -oo)
ok("part 4: 1/x values", [sp.Rational(1, n) for n in (100, 1000, 10000)] ==
   [sp.Rational(1, 100), sp.Rational(1, 1000), sp.Rational(1, 10000)])
f = (3 * x**2 + 1) / (x**2 - 4)
ok("part 4: horizontal asymptote y=3", lim(f, oo) == 3 and lim(f, -oo) == 3)
f = 5 * x / (x**2 + 1)
ok("part 4: 5x/(x^2+1) -> 0 and crosses y=0 at x=0", lim(f, oo) == 0 and lim(f, -oo) == 0 and f.subs(x, 0) == 0)
f = x**2 / (x + 1)
ok("part 4: x^2/(x+1) has no horizontal asymptote", lim(f, oo) == oo and lim(f, -oo) == -oo)
f = (x - 2) / (x + 3)
ok("part 5: signs of (x-2)/(x+3)", [sp.sign(f.subs(x, p)) for p in (-4, 0, 3)] == [1, -1, 1])
ok("part 5: direction at x=-3", lim(f, -3, "-") == oo and lim(f, -3, "+") == -oo)
u = sp.Function("u")(x)
ok("part 6: (1/u)' = -u'/u^2 (opposite monotonicity, same-sign region)",
   same(sp.diff(1 / u, x), -sp.diff(u, x) / u**2))
ok("part 6: f = 1/f iff f = 1 or f = -1", set(sp.solve(k - 1 / k, k)) == {1, -1})

# ---- examples ----
f = (x + 1) / (x**2 - 9)
ok("ex1: numerator at the poles", (x + 1).subs(x, 3) == 4 and (x + 1).subs(x, -3) == -2)
ok("ex1: asymptote y=0", lim(f, oo) == 0 and lim(f, -oo) == 0)
ok("ex1: intercepts", f.subs(x, 0) == sp.Rational(-1, 9) and sp.solve(f, x) == [-1])
f = (x**2 - x - 6) / (x - 3)
ok("ex2: reduces to x+2", same(sp.cancel(f), x + 2))
ok("ex2: hole (3,5)", lim(f, 3) == 5)
f = (x**2 - 1) / (x**2 - 3 * x + 2)
ok("ex3: factorisations", same((x - 1) * (x + 1), x**2 - 1) and same((x - 1) * (x - 2), x**2 - 3 * x + 2))
ok("ex3: domain", poles(f) == {1, 2})
ok("ex3: reduced form", same(sp.cancel(f), (x + 1) / (x - 2)))
ok("ex3: hole (1,-2)", lim(f, 1) == -2)
ok("ex3: vertical asymptote x=2", lim(f, 2, "+") == oo and lim(f, 2, "-") == -oo)
ok("ex3: horizontal asymptote y=1", lim(f, oo) == 1 and lim(f, -oo) == 1)
ok("ex3: intercepts", f.subs(x, 0) == sp.Rational(-1, 2) and sp.solve(sp.cancel(f), x) == [-1])
f = 2 * x / (x - 1)
ok("ex4: asymptotes", lim(f, oo) == 2 and lim(f, -oo) == 2 and lim(f, 1, "+") == oo and lim(f, 1, "-") == -oo)
ok("ex4: signs", [sp.sign(f.subs(x, p)) for p in (-1, sp.Rational(1, 2), 2)] == [1, -1, 1])
ok("ex4: 2x/(x-1) = 2 + 2/(x-1)", same(f, 2 + 2 / (x - 1)))
ok("ex4: left branch below y=2, right branch above", f.subs(x, -100) < 2 and f.subs(x, 100) > 2)
ok("ex4: decreasing on both branches", same(sp.diff(f, x), -2 / (x - 1) ** 2))
p = x**2 - 4
g = 1 / p
ok("ex5: vertical asymptotes x=+-2", set(sp.solve(p, x)) == {2, -2})
ok("ex5: horizontal asymptote y=0", lim(g, oo) == 0 and lim(g, -oo) == 0)
ok("ex5: g(0) = -1/4 is a local max", g.subs(x, 0) == sp.Rational(-1, 4)
   and sp.diff(g, x).subs(x, 0) == 0 and sp.diff(g, x, 2).subs(x, 0) < 0)
ok("ex5: common points", set(sp.solve(p - 1, x)) == {sp.sqrt(5), -sp.sqrt(5)}
   and set(sp.solve(p + 1, x)) == {sp.sqrt(3), -sp.sqrt(3)})
# ex6: summer 2022 B, Q1 d
A = sp.symbols("A", positive=True)
f = A * x / (x**2 - 4)
pts = (-3, -1, 1, 3)
ok("ex6 (1): a>0 signs -,+,-,+ (graph b)", [sp.sign(f.subs(x, p)) for p in pts] == [-1, 1, -1, 1])
ok("ex6 (2): a<0 signs +,-,+,- (graph e)", [sp.sign((-f).subs(x, p)) for p in pts] == [1, -1, 1, -1])
ok("ex6: f is odd", same(f.subs(x, -x), -f))
table = {"a": [1, -1, -1, 1], "b": [-1, 1, -1, 1], "c": [-1, 1, 1, -1], "d": [-1, -1, 1, 1], "e": [1, -1, 1, -1]}
ok("ex6: exactly one graph matches each sign row",
   [n for n, s in table.items() if s == [-1, 1, -1, 1]] == ["b"]
   and [n for n, s in table.items() if s == [1, -1, 1, -1]] == ["e"])

# ---- practice A ----
ok("A1: domains", sp.solve(x + 4, x) == [-4] and set(sp.solve(x**2 - 5 * x + 6, x)) == {2, 3}
   and sp.solve(x**2 + 1, x) == [])
f = 4 / (x - 3)
ok("A2: asymptotes and direction", lim(f, oo) == 0 and lim(f, 3, "+") == oo and lim(f, 3, "-") == -oo)
ok("A3a: y=3", lim((6 * x - 1) / (2 * x + 5), oo) == 3 and lim((6 * x - 1) / (2 * x + 5), -oo) == 3)
ok("A3b: y=0", lim((x + 7) / (x**2 + 2), oo) == 0 and lim((x + 7) / (x**2 + 2), -oo) == 0)
ok("A3c: none", lim(x**3 / (x**2 + 1), oo) == oo and lim(x**3 / (x**2 + 1), -oo) == -oo)
f = (x**2 - 25) / (x + 5)
ok("A4: line y=x-5 with hole (-5,-10)", same(sp.cancel(f), x - 5) and lim(f, -5) == -10)
f = (2 * x - 6) / (x + 1)
ok("A5: intercepts", f.subs(x, 0) == -6 and sp.solve(f, x) == [3])

# ---- practice B ----
f = (x**2 - 4) / (x**2 - x - 2)
ok("B1: domain", poles(f) == {2, -1})
ok("B1: reduced form", same(sp.cancel(f), (x + 2) / (x + 1)))
ok("B1: hole (2, 4/3)", lim(f, 2) == sp.Rational(4, 3))
ok("B1: asymptotes x=-1, y=1", lim(f, -1, "+") == oo and lim(f, -1, "-") == -oo and lim(f, oo) == 1 and lim(f, -oo) == 1)
f = (x + 1) / (x - 4)
ok("B2a: signs", [sp.sign(f.subs(x, p)) for p in (-2, 0, 5)] == [1, -1, 1])
ok("B2b: direction at x=4", lim(f, 4, "-") == -oo and lim(f, 4, "+") == oo)
f = (a * x + 1) / (x - b)
ok("B3: horizontal asymptote is y=a", sp.limit(f, x, sp.oo) == a)
f = (3 * x + 1) / (x - 2)
ok("B3: asymptotes x=2, y=3", lim(f, oo) == 3 and lim(f, 2, "+") == oo and (3 * x + 1).subs(x, 2) == 7)
ok("B3: intercepts", f.subs(x, 0) == sp.Rational(-1, 2) and sp.solve(f, x) == [sp.Rational(-1, 3)])
g = 1 / (x - 3) + 2
ok("B4a: asymptotes x=3, y=2", lim(g, oo) == 2 and lim(g, -oo) == 2 and lim(g, 3, "+") == oo)
ok("B4b: intercepts", g.subs(x, 0) == sp.Rational(5, 3) and sp.solve(g, x) == [sp.Rational(5, 2)])
ok("B4b: common denominator form", same(g, (2 * x - 5) / (x - 3)))
f = x**2 / (x**2 - 1)
ok("B5a: domain, asymptotes, intercept", poles(f) == {1, -1} and lim(f, oo) == 1 and lim(f, -oo) == 1
   and lim(f, 1, "+") == oo and lim(f, 1, "-") == -oo and lim(f, -1, "-") == oo and lim(f, -1, "+") == -oo
   and sp.solve(f, x) == [0])
ok("B5b: signs", [sp.sign(f.subs(x, p)) for p in (-2, sp.Rational(-1, 2), 0, sp.Rational(1, 2), 2)] == [1, -1, 0, -1, 1])
ok("B5c: f - 1 = 1/(x^2-1)", same(f - 1, 1 / (x**2 - 1)))
ok("B5c: (0,0) is a maximum", sp.diff(f, x).subs(x, 0) == 0 and sp.diff(f, x, 2).subs(x, 0) < 0)
ok("B5d: even", same(f.subs(x, -x), f))
ok("B5d: right branch decreasing", sp.simplify(sp.diff(f, x)).subs(x, 3) < 0)

# ---- practice C ----
# C1: summer 2023 A, Q1 d.  f = +-1 at intersections; model consistent with the described graph.
ok("C1 (1): f=1/f iff f^2=1", set(sp.solve(k**2 - 1, k)) == {1, -1})
kk = 2


def model(av):
    # asymptotes x=+-1, y=kk; passes through (0,-av); outer branches above y=kk
    return kk + (av + kk) / (x**2 - 1)


def crossings(av):
    fm = model(av)
    return len(sp.solve(fm**2 - 1, x))


ok("C1 model: f(0) = -a, asymptote y=k", model(a).subs(x, 0) == -a and lim(model(3), oo) == kk)
ok("C1 model: outer branches above k, middle branch has max at 0",
   model(sp.Rational(1, 2)).subs(x, 2) > kk and sp.diff(model(sp.Rational(1, 2)), x).subs(x, 0) == 0
   and sp.diff(model(sp.Rational(1, 2)), x, 2).subs(x, 0) < 0)
ok("C1 (1): a=1/2 -> 2 points, a=1 -> 1 point, a=2 -> 0 points",
   crossings(sp.Rational(1, 2)) == 2 and crossings(1) == 1 and crossings(2) == 0)
ok("C1 (2): k - 1/k = 1.5 -> 2k^2-3k-2=0 -> k=2",
   set(sp.solve(2 * k**2 - 3 * k - 2, k)) == {2, sp.Rational(-1, 2)}
   and sp.Rational(2) - sp.Rational(1, 2) == sp.Rational(3, 2))
ok("C1 (2): equation equivalence", same(sp.together(k - 1 / k - sp.Rational(3, 2)) * 2 * k, 2 * k**2 - 3 * k - 2))
# C2: summer 2026 B, Q1 c.  Bell model through (0,1) with max (3,4), asymptote y=0.
c = sp.log(4) / 9
fm = 4 * sp.exp(-c * (x - 3) ** 2)
ok("C2 model: f(0)=1, f(3)=4, single extremum, f->0",
   sp.simplify(fm.subs(x, 0) - 1) == 0 and fm.subs(x, 3) == 4
   and sp.solve(sp.diff(fm, x), x) == [3] and lim(fm, oo) == 0 and lim(fm, -oo) == 0)
sols = sorted(sp.solve(fm - 2, x), key=lambda s: float(s))
ok("C2 (1): f=2 at exactly two points with 0<x1<3<x2", len(sols) == 2 and 0 < float(sols[0]) < 3 < float(sols[1]))
gm = 1 / (fm - 2)
ok("C2 (2): horizontal asymptote y=-1/2", lim(gm, oo) == sp.Rational(-1, 2) and lim(gm, -oo) == sp.Rational(-1, 2))
ok("C2 (3): g(0)=-1, g(3)=1/2", sp.simplify(gm.subs(x, 0) + 1) == 0 and gm.subs(x, 3) == sp.Rational(1, 2))
x1, x2 = float(sols[0]), float(sols[1])
dg = sp.lambdify(x, sp.diff(gm, x))
gv = sp.lambdify(x, gm)
ok("C2 (3): sign and monotonicity per interval",
   gv(x1 - 1) < 0 and dg(x1 - 1) < 0 and gv((x1 + 3) / 2) > 0 and dg((x1 + 3) / 2) < 0
   and gv((3 + x2) / 2) > 0 and dg((3 + x2) / 2) > 0 and gv(x2 + 1) < 0 and dg(x2 + 1) > 0)
ok("C2 (3): outer branches lie below y=-1/2", gv(-5) < -0.5 and gv(11) < -0.5 and gv(x1 - 0.5) < -0.5)
ok("C2 (3): min of middle branch at x=3", sp.diff(gm, x).subs(x, 3) == 0 and sp.diff(gm, x, 2).subs(x, 3) > 0)
# C3
f = (x**2 - 2 * x) / (x**2 - 4)
ok("C3a: domain and reduced form", poles(f) == {2, -2} and same(sp.cancel(f), x / (x + 2)))
ok("C3a: hole (2,1/2), asymptotes x=-2, y=1", lim(f, 2) == sp.Rational(1, 2) and lim(f, -2, "+") == -oo
   and lim(f, -2, "-") == oo and lim(f, oo) == 1 and lim(f, -oo) == 1)
sol = sp.solve(sp.Eq(x / (x + 2), k), x)
ok("C3b: x = 2k/(1-k)", len(sol) == 1 and same(sol[0], 2 * k / (1 - k)))
ok("C3b: solution equals 2 only for k=1/2, never -2",
   sp.solve(sp.Eq(2 * k / (1 - k), 2), k) == [sp.Rational(1, 2)] and sp.solve(sp.Eq(2 * k / (1 - k), -2), k) == [])
ok("C3b: no solution for k=1 and k=1/2; solution for k=0, 3",
   [s for s in sp.solve(sp.Eq(x / (x + 2), 1), x)] == []
   and [s for s in sp.solve(sp.Eq(x / (x + 2), sp.Rational(1, 2)), x) if s not in (2, -2)] == []
   and sp.solve(sp.Eq(f, 0), x) == [0] and sp.solve(sp.Eq(f, 3), x) == [-3])

# ---- self-check ----
ok("S1: domain", set(sp.solve(x**2 - 16, x)) == {4, -4})
f = (x**2 - 9) / (x - 3)
ok("S2: hole (3,6)", same(sp.cancel(f), x + 3) and lim(f, 3) == 6)
ok("S3: y=2", lim(4 * x**2 / (2 * x**2 + 3), oo) == 2)
f = (x - 1) / (x**2 - 1)
ok("S4: no x-intercept", same(sp.cancel(f), 1 / (x + 1)) and sp.solve(sp.cancel(f), x) == [])
ok("S5: downwards left of x=-2", lim(3 / (x + 2), -2, "-") == -oo)
ok("S6: 1/4", sp.Rational(1, 4) == 1 / sp.Integer(4))

print(f"\n{count} checks passed")
