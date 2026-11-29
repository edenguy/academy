"""Recomputes every numeric and symbolic answer of lesson 571-40-polynomial-investigation.

Run: python3 -I apps/math/curriculum/035571/checks/571-40-polynomial-investigation.py
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


x, a, b, k = sp.symbols("x a b k", real=True)
R = sp.Rational
Reals = sp.S.Reals
oo = sp.oo
D = lambda f: sp.diff(f, x)


def same(p, q):
    return sp.simplify(p - q) == 0


def signs(f, pts):
    return "".join("+" if f.subs(x, p) > 0 else "-" for p in pts)


def nsol(f, kv):
    """Number of distinct real solutions of f(x) = kv."""
    return len(sp.real_roots(sp.Poly(f - kv, x), multiple=False))


def even(f):
    return sp.expand(f.subs(x, -x) - f) == 0


# ---- explanation ----
f = x**3
ok("x^3 no extremum", D(f) == 3*x**2 and signs(D(f), (-1, 1)) == "++")
f = x**3 - 3*x**2 - 9*x + 5
ok("expl derivative", same(D(f), 3*(x - 3)*(x + 1)))
ok("expl signs", signs(D(f), (-2, 0, 4)) == "+-+")
ok("expl values", f.subs(x, -1) == 10 and f.subs(x, 3) == -22)
ok("expl count", [nsol(f, v) for v in (11, 10, 0, -22, -23)] == [1, 2, 3, 2, 1])

# ---- example 1 ----
ok("ex1 y-intercept", f.subs(x, 0) == 5)
ok("ex1 ends", sp.limit(f, x, -oo) == -oo and sp.limit(f, x, oo) == oo)
roots = sorted(sp.real_roots(sp.Poly(f, x)), key=lambda r: r.evalf())
ok("ex1 roots location", len(roots) == 3 and roots[0] < -1 and 0 < roots[1] < 3 and roots[2] > 3)

# ---- example 2 ----
f = x**4 - 8*x**2
ok("ex2 even", even(f))
ok("ex2 roots", set(sp.solve(f, x)) == {0, sp.sqrt(8), -sp.sqrt(8)})
ok("ex2 derivative", same(D(f), 4*x*(x - 2)*(x + 2)))
ok("ex2 signs", signs(D(f), (-3, -1, 1, 3)) == "-+-+")
ok("ex2 values", f.subs(x, 2) == -16 and f.subs(x, -2) == -16 and f.subs(x, 0) == 0)
ok("ex2 absolute min", sp.minimum(f, x, Reals) == -16 and sp.limit(f, x, oo) == oo)

# ---- example 3 ----
f = x**3 - 3*x**2 + 3*x
ok("ex3 derivative", same(D(f), 3*(x - 1)**2))
ok("ex3 no sign change", signs(D(f), (0, 2)) == "++" and f.subs(x, 1) == 1)
ok("ex3 roots", sp.solveset(f, x, Reals) == sp.FiniteSet(0) and sp.discriminant(x**2 - 3*x + 3, x) == -3)

# ---- example 4 ----
f = x**3 - 6*x**2 + 9*x + 1
ok("ex4 derivative", same(D(f), 3*(x - 1)*(x - 3)))
ok("ex4 values", [f.subs(x, v) for v in (0, 1, 3, 5)] == [1, 5, 1, 21])
ok("ex4 absolute", sp.maximum(f, x, sp.Interval(0, 5)) == 21 and sp.minimum(f, x, sp.Interval(0, 5)) == 1)

# ---- example 5 ----
f = x**4 - 8*x**2
ok("ex5 count", [nsol(f, v) for v in (-17, -16, -8, 0, 5)] == [0, 2, 4, 3, 2])

# ---- example 6 (summer 2025 B q1 c(1)) ----
for n in (2, 3, 4, 5, 6, 7):
    f = x**n*(x - 1)
    g = x**n*(x + 1)
    ok(f"ex6 roots n={n}", set(sp.solve(f, x)) == {0, 1} and set(sp.solve(g, x)) == {0, -1})
    ok(f"ex6 f' n={n}", same(D(f), x**(n - 1)*((n + 1)*x - n)))
    c = R(n, n + 1)
    ok(f"ex6 min n={n}", 0 < c < 1 and D(f).subs(x, c) == 0
       and D(f).subs(x, c - R(1, 100)) < 0 and D(f).subs(x, c + R(1, 100)) > 0)
    e = R(1, 100)
    if n % 2 == 1:
        ok(f"ex6 ends odd n={n}", sp.limit(f, x, -oo) == oo and sp.limit(g, x, -oo) == oo)
        # crosses at the origin, no extremum there
        ok(f"ex6 origin odd n={n}", f.subs(x, -e) > 0 > f.subs(x, e) and g.subs(x, -e) < 0 < g.subs(x, e)
           and D(f).subs(x, -e)*D(f).subs(x, e) > 0)
    else:
        ok(f"ex6 ends even n={n}", sp.limit(f, x, -oo) == -oo and sp.limit(g, x, -oo) == -oo)
        # touches at the origin: f from below (max), g from above (min)
        ok(f"ex6 origin even n={n}", f.subs(x, -e) < 0 and f.subs(x, e) < 0
           and g.subs(x, -e) > 0 and g.subs(x, e) > 0)
    cg = -R(n, n + 1)
    ok(f"ex6 g extremum n={n}", D(g).subs(x, cg) == 0 and -1 < cg < 0)

# ---- practice A ----
f = x**3 - 3*x
ok("A1", same(D(f), 3*(x - 1)*(x + 1)) and signs(D(f), (-2, 0, 2)) == "+-+"
   and f.subs(x, -1) == 2 and f.subs(x, 1) == -2)
f = -x**3 + 12*x
ok("A2", same(D(f), -3*(x - 2)*(x + 2)) and signs(D(f), (-3, 0, 3)) == "-+-"
   and f.subs(x, -2) == -16 and f.subs(x, 2) == 16)
f = x**3 + 3*x
ok("A3", sp.solveset(D(f), x, Reals) == sp.S.EmptySet and D(f) == 3*x**2 + 3)
f = x**2 - 4*x
ok("A4", sp.solve(D(f), x) == [2] and [f.subs(x, v) for v in (0, 2, 5)] == [0, -4, 5]
   and sp.maximum(f, x, sp.Interval(0, 5)) == 5 and sp.minimum(f, x, sp.Interval(0, 5)) == -4)
fp = (x - 2)*(x + 4)
ok("A5", signs(fp, (-5, 0, 3)) == "+-+")

# ---- practice B ----
f = x**3 - 6*x**2 + 9*x
ok("B1 factor", same(f, x*(x - 3)**2) and same(D(f), 3*(x - 1)*(x - 3)))
ok("B1 table", signs(D(f), (0, 2, 4)) == "+-+" and f.subs(x, 1) == 4 and f.subs(x, 3) == 0)
ok("B1 ends", sp.limit(f, x, -oo) == -oo and sp.limit(f, x, oo) == oo)
f = x**4 - 4*x**3
ok("B2 factor", same(f, x**3*(x - 4)) and same(D(f), 4*x**2*(x - 3)))
ok("B2 table", signs(D(f), (-1, 1, 4)) == "--+" and f.subs(x, 3) == -27)
f = 2*x**3 - 3*x**2 - 12*x + 1
ok("B3 derivative", same(D(f), 6*(x - 2)*(x + 1)))
ok("B3 values", [f.subs(x, v) for v in (-2, -1, 2, 3)] == [-3, 8, -19, -8])
ok("B3 absolute", sp.maximum(f, x, sp.Interval(-2, 3)) == 8 and sp.minimum(f, x, sp.Interval(-2, 3)) == -19)
f = x**3 - 3*x
ok("B4", [nsol(f, v) for v in (-3, -2, -1, 0, 1, 2, 3)] == [1, 2, 3, 3, 3, 2, 1])
f = x**3 + a*x**2 + b*x
s = sp.solve([D(f).subs(x, 1), D(f).subs(x, 3)], [a, b])
ok("B5", s == {a: -6, b: 9} and same(f.subs(s), x**3 - 6*x**2 + 9*x))

# ---- C1 ----
f = x**4 - 2*x**2 + a
ok("C1 a", same(D(f), 4*x*(x - 1)*(x + 1)) and signs(D(f), (-2, -R(1, 2), R(1, 2), 2)) == "-+-+"
   and f.subs(x, 1) == a - 1 and f.subs(x, -1) == a - 1 and f.subs(x, 0) == a)
ok("C1 b", [nsol(f.subs(a, v), 0) for v in (-1, 0, R(1, 2), 1, 2)] == [2, 3, 4, 2, 0])
ok("C1 c", same(f.subs(a, 1), (x**2 - 1)**2))

# ---- C2 ----
for n in (2, 3, 4, 5, 6, 7):
    f = x**n*(x - 2)
    ok(f"C2 a n={n}", same(D(f), x**(n - 1)*((n + 1)*x - 2*n)))
    c = R(2*n, n + 1)
    e = R(1, 100)
    ok(f"C2 min n={n}", D(f).subs(x, c) == 0 and D(f).subs(x, c - e) < 0 and D(f).subs(x, c + e) > 0)
    if n % 2 == 0:
        ok(f"C2 x=0 max n={n}", D(f).subs(x, -e) > 0 and D(f).subs(x, e) < 0)
    else:
        ok(f"C2 x=0 none n={n}", D(f).subs(x, -e) < 0 and D(f).subs(x, e) < 0)

# ---- C3 ----
ap = sp.symbols("a", positive=True)
f = x**3 - 3*ap**2*x
ok("C3 a", same(D(f), 3*(x - ap)*(x + ap)) and same(f.subs(x, -ap), 2*ap**3) and same(f.subs(x, ap), -2*ap**3))
ok("C3 a signs", signs(D(f).subs(ap, 1), (-2, 0, 2)) == "+-+")
ok("C3 b", f.subs(x, 0) == 0 and same(f.subs(x, 2*ap), 2*ap**3))
ok("C3 c", sp.solve(sp.Eq(-2*ap**3, -16), ap) == [2]
   and sp.minimum(f.subs(ap, 2), x, sp.Interval(0, 4)) == -16
   and sp.maximum(f.subs(ap, 2), x, sp.Interval(0, 4)) == 16)

# ---- self-check ----
f = x**2 - 10*x
ok("S2", sp.solve(D(f), x) == [5] and f.subs(x, 5) == -25)
ok("S3", signs(x**2*(x - 1), (-1, R(1, 2), 2)) == "--+")
ok("S6", sp.maximum(x**3, x, sp.Interval(-1, 2)) == 8)

print(f"\n{count} checks passed")
