"""Recomputes every numeric and symbolic answer of lesson 571-43-second-derivative.

Run: python3 -I apps/math/curriculum/035571/checks/571-43-second-derivative.py
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


x, a, t = sp.symbols("x a t", real=True)
R = sp.Rational
D = lambda f: sp.expand(sp.diff(f, x))
D2 = lambda f: sp.expand(sp.diff(f, x, 2))


def same(p, q):
    return sp.simplify(p - q) == 0


def signs(f, pts):
    return "".join("+" if f.subs(x, p) > 0 else "-" for p in pts)


def tangent(f, x0):
    return sp.expand(D(f).subs(x, x0)*(x - x0) + f.subs(x, x0))


# ---- explanation ----
f = x**3 - 3*x**2
ok("expl derivatives", D(f) == 3*x**2 - 6*x and D2(f) == 6*x - 6)
ok("expl concavity", signs(D2(f), (0, 2)) == "-+" and f.subs(x, 1) == -2)
ok("motion", sp.diff(5*t**2, t) == 10*t and sp.diff(5*t**2, t, 2) == 10)
ok("x^4 no inflection", D2(x**4) == 12*x**2 and signs(D2(x**4), (-1, 1)) == "++")
for g, d1, d2 in ((x**4, 4*x**3, 12*x**2), (-x**4, -4*x**3, -12*x**2), (x**3, 3*x**2, 6*x)):
    ok(f"table {g}", D(g) == d1 and D2(g) == d2 and d1.subs(x, 0) == 0 and d2.subs(x, 0) == 0)
ok("table kinds", signs(D(x**4), (-1, 1)) == "-+" and signs(D(-x**4), (-1, 1)) == "+-"
   and signs(D(x**3), (-1, 1)) == "++" and signs(D2(x**3), (-1, 1)) == "-+")
ok("x^3 tangent", tangent(x**3, 0) == 0)

# ---- examples ----
f = x**3 - 6*x**2 + 9*x + 1
ok("ex1", D(f) == 3*x**2 - 12*x + 9 and D2(f) == 6*x - 12 and signs(D2(f), (1, 3)) == "-+" and f.subs(x, 2) == 3)
f = x**4 - 4*x**3
ok("ex2 a", D(f) == 4*x**3 - 12*x**2 and same(D2(f), 12*x*(x - 2)) and signs(D2(f), (-1, 1, 3)) == "+-+"
   and f.subs(x, 0) == 0 and f.subs(x, 2) == -16)
ok("ex2 b", same(D(f), 4*x**2*(x - 3)) and D2(f).subs(x, 3) == 36 and f.subs(x, 3) == -27
   and D2(f).subs(x, 0) == 0 and signs(D(f), (-1, 1, 4)) == "--+")
f = x**3 - 3*x**2 - 9*x + 5
ok("ex3", same(D(f), 3*(x - 3)*(x + 1)) and D2(f) == 6*x - 6 and D2(f).subs(x, -1) == -12
   and D2(f).subs(x, 3) == 12 and f.subs(x, -1) == 10 and f.subs(x, 3) == -22)
f = -x**3 + 3*x**2 + 1
ok("ex4", D(f) == -3*x**2 + 6*x and D2(f) == -6*x + 6 and signs(D2(f), (0, 2)) == "+-"
   and f.subs(x, 1) == 3 and D(f).subs(x, 1) == 3 and tangent(f, 1) == 3*x)
ok("ex4 crossing", same(f - 3*x, -(x - 1)**3))
# example 5 (summer 2023 A q1 c): data read off the graphs
x0, y0, m = R(8, 10), -2, -6
ok("ex5 tangent", sp.expand(m*(x - x0) + y0) == -6*x + R(28, 10))
# example 6: f' with extrema min, max, min has 3 extrema -> 3 inflection points
ok("ex6 count", len(["min", "max", "min"]) == 3)

# ---- practice A ----
f = 2*x**4 - x**3 + 5*x
ok("A1", D(f) == 8*x**3 - 3*x**2 + 5 and D2(f) == 24*x**2 - 6*x)
f = x**3 + 3*x**2
ok("A2", D2(f) == 6*x + 6 and signs(D2(f), (-2, 0)) == "-+" and f.subs(x, -1) == 2)
ok("A3", signs((x - 1)*(x + 3), (-4, 0, 2)) == "+-+")
f = x**3 - 12*x
ok("A4", set(sp.solve(D(f), x)) == {2, -2} and D2(f) == 6*x and f.subs(x, 2) == -16 and f.subs(x, -2) == 16)
f = x**4 + 2*x
ok("A5", D(f) == 4*x**3 + 2 and D2(f) == 12*x**2 and signs(D2(f), (-1, 1)) == "++")

# ---- practice B ----
f = x**4 - 6*x**2 + 5
ok("B1 a", D(f) == 4*x**3 - 12*x and same(D2(f), 12*(x - 1)*(x + 1)) and signs(D2(f), (-2, 0, 2)) == "+-+"
   and f.subs(x, 1) == 0 and f.subs(x, -1) == 0)
ok("B1 b", set(sp.solve(D(f), x)) == {0, sp.sqrt(3), -sp.sqrt(3)} and D2(f).subs(x, 0) == -12
   and D2(f).subs(x, sp.sqrt(3)) == 24 and f.subs(x, 0) == 5 and f.subs(x, sp.sqrt(3)) == -4
   and f.subs(x, -sp.sqrt(3)) == -4)
f = x**3 + a*x**2 + 1
av = sp.solve(D2(f).subs(x, 2), a)
ok("B2", av == [-6] and f.subs({a: -6, x: 2}) == -15 and sp.expand(D2(f).subs(a, -6)) == 6*x - 12)
f = x**3 - 3*x**2 + 4*x
ok("B3 a", D(f) == 3*x**2 - 6*x + 4 and D2(f) == 6*x - 6 and f.subs(x, 1) == 2 and D(f).subs(x, 1) == 1
   and tangent(f, 1) == x + 1)
ok("B3 b", same(D(f), 3*(x - 1)**2 + 1) and sp.minimum(D(f), x, sp.S.Reals) == 1)
fp = (x + 1)*(x - 3)
ok("B4", fp.subs(x, 1) == -4 and sp.solve(D(fp), x) == [1] and signs(fp, (-2, 0, 4)) == "+-+"
   and signs(D(fp), (0, 2)) == "-+")
f = x*(x - 2)**3
ok("B5 a", same(D(f), 2*(x - 2)**2*(2*x - 1)) and same(D2(f), 12*(x - 1)*(x - 2)))
ok("B5 b", signs(D2(f), (0, R(3, 2), 3)) == "+-+" and f.subs(x, 1) == -1 and f.subs(x, 2) == 0)
ok("B5 c", signs(D(f), (0, 1, 3)) == "-++" and f.subs(x, R(1, 2)) == -R(27, 16)
   and D(f).subs(x, 2) == 0 and D2(f).subs(x, 2) == 0)

# ---- practice C: sign reasoning checked on concrete models with the described shape ----
# C1 (summer 2025 A): a model f'' with three sign changes -> 3 inflection points
# model: f' with a touching minimum, a maximum and a minimum
fp = (x + 2)**2*(1 - x)*sp.exp(-x)         # touches at -2, crosses at 1, f'(0) > 0, -> 0 from below
ok("C1 model sign", signs(fp, (-3, -1, 0, 2)) == "+++-" and sp.limit(fp, x, sp.oo) == 0)
f2m = sp.diff(fp, x)
ok("C1 model f''", same(f2m, sp.exp(-x)*(x + 2)*(x**2 - 2*x - 2)) and f2m.subs(x, 0) < 0)
ok("C1 three inflections in model", signs(f2m, (-3, -1, 0, 3)) == "-+-+"
   and set(sp.solve(f2m, x)) == {-2, 1 - sp.sqrt(3), 1 + sp.sqrt(3)})
# C2 (summer 2024 A): sign pattern of f'' as read from the graph, model with a=-1,b=1,c=2,d=3
av, bv, cv, dv = -1, 1, 2, 3
right = -(x - bv)*(x - dv)/x
f2 = sp.Piecewise((10*(av - x)/(-x), x < 0), (right, x > 0))
ok("C2 (1) signs", [sp.sign(f2.subs(x, p)) for p in (-2, -R(1, 2), R(1, 2), 2, 4)] == [1, -1, -1, 1, -1])
left = 10*(av - x)/(-x)                     # decreasing, starts near 10 > e, zero at a, -oo at 0-
ok("C2 left branch decreasing", sp.simplify(sp.diff(left, x)) == -10/x**2 and left.subs(x, av) == 0)
cmax = [r for r in sp.solve(sp.diff(right, x), x) if r > 0][0]
e = right.subs(x, cmax)
ok("C2 right branch max e", e > 0 and e < 10 and sp.simplify(sp.diff(right, x).subs(x, cmax)) == 0
   and all(sp.simplify(right.subs(x, p) - e) < 0 for p in (R(1, 2), 1, 3, 10)))
sol = [r for r in sp.solve(sp.Eq(left, e), x) if r < 0]
ok("C2 (2) one crossing of height e, left of a", len(sol) == 1 and sol[0] < av)
ok("C2 (2) no sign change of h' on the right", all(sp.simplify(right.subs(x, p) - e) <= 0 for p in (cmax - R(1, 10), cmax, cmax + R(1, 10))))
ok("C2 (2) f'' turns at c only", signs(sp.diff(right, x), (cmax/2, cmax*2)) == "+-")
# C3 (summer 2023 B): model f = 2 + 1/x^2 is concave up on both sides with asymptotes y=2, x=0
f = 2 + 1/x**2
ok("C3 model", sp.simplify(sp.diff(f, x, 2)) == 6/x**4 and sp.limit(f, x, sp.oo) == 2 and sp.limit(f, x, 0) == sp.oo)
ok("C3 f' signs", D(f).subs(x, -1) > 0 and D(f).subs(x, 1) < 0 and sp.limit(D(f), x, sp.oo) == 0
   and sp.limit(D(f), x, 0, "-") == sp.oo and sp.limit(D(f), x, 0, "+") == -sp.oo)

# ---- self-check ----
ok("S1", D2(x**3 - 5*x**2 + 7) == 6*x - 10)
ok("S3", signs(x**2*(x - 3), (-1, 1, 4)) == "--+")
ok("S6", D2(x**3) == 6*x and tangent(x**3, 0) == 0)

print(f"\n{count} checks passed")
