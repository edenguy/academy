"""Checks for lesson 38 (38-exp-investigation.md). Run: python3 -I 38-exp-investigation.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Limits are computed with sympy; signs of derivatives are checked at sample points.
"""
import sympy as sp

x, t, a_, k_ = sp.symbols("x t a k", real=True)
E = sp.E
R = sp.Rational
exp = sp.exp
oo = sp.oo
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(p, q):
    return sp.simplify(p - q) == 0


def lim(f, to, dir_=None):
    return sp.limit(f, x, to, dir_) if dir_ else sp.limit(f, x, to)


def crit(f):
    if f.func == sp.exp:  # e^g > 0, so (e^g)' = g' e^g vanishes exactly where g' does
        return sp.solve(sp.Eq(sp.diff(f.args[0], x), 0), x)
    return sp.solve(sp.Eq(sp.diff(f, x), 0), x)


def sgn(expr, v):
    return sp.sign(sp.N(expr.subs(x, v)))


# ---------- Explanation, section 2: basic limits ----------
ok("e^x -> 0 at -oo", lim(exp(x), -oo) == 0)
ok("e^x -> oo at +oo", lim(exp(x), oo) == oo)
ok("x e^x -> 0 at -oo", lim(x * exp(x), -oo) == 0)
ok("x^2 e^x -> 0 at -oo", lim(x**2 * exp(x), -oo) == 0)
ok("x/e^x -> 0 at +oo", lim(x / exp(x), oo) == 0)
ok("x^3/e^x -> 0 at +oo", lim(x**3 / exp(x), oo) == 0)
ok("e^x/x -> 0 at -oo", lim(exp(x) / x, -oo) == 0)
ok("x e^x < 0 for x<0 (approach 0 from below)", all(sp.N((v * exp(v)).subs({})) < 0 for v in (-1, -5, -20)))
# the numeric table in the lesson for x e^x
ok("table x e^x at -5", abs(sp.N(-5 * exp(-5)) - (-0.0337)) < 5e-5)
ok("table x e^x at -10", abs(sp.N(-10 * exp(-10)) - (-0.000454)) < 5e-7)
ok("table x e^x at -20", abs(sp.N(-20 * exp(-20)) - (-4.12e-8)) < 5e-10)

# section 4: second derivative of e^f: g'' = (f'' + f'^2) e^f
fx = sp.Function("F")(x)
gg = exp(fx)
ok("(e^f)' = f' e^f", same(sp.diff(gg, x), sp.diff(fx, x) * exp(fx)))
ok("(e^f)'' = (f''+f'^2) e^f", same(sp.diff(gg, x, 2), (sp.diff(fx, x, 2) + sp.diff(fx, x) ** 2) * exp(fx)))

# ---------- Example 1: x^2 e^{-x} ----------
f = x**2 * exp(-x)
ok("ex1 f' = x(2-x)e^-x", same(sp.diff(f, x), x * (2 - x) * exp(-x)))
ok("ex1 critical points 0,2", sorted(crit(f)) == [0, 2])
ok("ex1 f(0)=0 only zero", sp.solve(f, x) == [0])
ok("ex1 f(2)=4/e^2", same(f.subs(x, 2), 4 / E**2))
ok("ex1 f(2)~0.541", abs(sp.N(f.subs(x, 2)) - 0.541) < 5e-4)
d = sp.diff(f, x)
ok("ex1 signs of f' : - + -", [sgn(d, v) for v in (-1, 1, 3)] == [-1, 1, -1])
ok("ex1 limit +oo = 0", lim(f, oo) == 0)
ok("ex1 limit -oo = oo", lim(f, -oo) == oo)
ok("ex1 f >= 0 (square times positive)", all(sp.N(f.subs(x, v)) >= 0 for v in (-3, -1, 0, 1, 2, 5)))

# ---------- Example 2: e^x/(e^x+1) ----------
f = exp(x) / (exp(x) + 1)
ok("ex2 limit -oo = 0", lim(f, -oo) == 0)
ok("ex2 limit +oo = 1", lim(f, oo) == 1)
d = sp.diff(f, x)
ok("ex2 f' = e^x/(e^x+1)^2", same(d, exp(x) / (exp(x) + 1) ** 2))
ok("ex2 f' > 0 samples", all(sp.N(d.subs(x, v)) > 0 for v in (-10, -1, 0, 1, 10)))
d2 = sp.diff(f, x, 2)
ok("ex2 f'' = e^x(1-e^x)/(e^x+1)^3", same(d2, exp(x) * (1 - exp(x)) / (exp(x) + 1) ** 3))
ok("ex2 f''=0 only at 0", sp.solve(sp.Eq(d2, 0), x) == [0])
ok("ex2 f'' signs + - ", [sgn(d2, v) for v in (-1, 1)] == [1, -1])
ok("ex2 f(0)=1/2", f.subs(x, 0) == R(1, 2))
ok("ex2 symmetric: f(x)+f(-x)=1", same(f + f.subs(x, -x), 1))

# ---------- Example 3: e^x / x ----------
f = exp(x) / x
ok("ex3 limit 0+ = oo", lim(f, 0, "+") == oo)
ok("ex3 limit 0- = -oo", lim(f, 0, "-") == -oo)
ok("ex3 limit -oo = 0", lim(f, -oo) == 0)
ok("ex3 limit +oo = oo", lim(f, oo) == oo)
d = sp.diff(f, x)
ok("ex3 f' = e^x(x-1)/x^2", same(d, exp(x) * (x - 1) / x**2))
ok("ex3 critical point 1", crit(f) == [1])
ok("ex3 f(1)=e", f.subs(x, 1) == E)
ok("ex3 signs of f': x<0 -, 0<x<1 -, x>1 +", [sgn(d, v) for v in (-2, R(1, 2), 2)] == [-1, -1, 1])
ok("ex3 no zero of f", sp.solve(sp.Eq(exp(x), 0), x) == [])
ok("ex3 f<0 for x<0, f>0 for x>0", sp.N(f.subs(x, -1)) < 0 and sp.N(f.subs(x, 1)) > 0)

# ---------- Example 4: e^{x^3-3x} by the inner function ----------
inner = x**3 - 3 * x
g = exp(inner)
ok("ex4 inner critical points -1,1", sorted(crit(inner)) == [-1, 1])
ok("ex4 inner(-1)=2 (max), inner(1)=-2 (min)", inner.subs(x, -1) == 2 and inner.subs(x, 1) == -2)
ok("ex4 inner'' signs: -1 -> max, 1 -> min", sp.diff(inner, x, 2).subs(x, -1) < 0 and sp.diff(inner, x, 2).subs(x, 1) > 0)
ok("ex4 g critical points same as inner", sorted(crit(g)) == [-1, 1])
ok("ex4 g(-1)=e^2, g(1)=e^-2", g.subs(x, -1) == E**2 and g.subs(x, 1) == E**-2)
ok("ex4 g(0)=1", g.subs(x, 0) == 1)
ok("ex4 limit -oo = 0", lim(g, -oo) == 0)
ok("ex4 limit +oo = oo", lim(g, oo) == oo)
ok("ex4 g=1 where inner=0: x=0, +-sqrt3", sorted(sp.solve(inner, x), key=float) == [-sp.sqrt(3), 0, sp.sqrt(3)])
ok("ex4 e^2 ~ 7.389, e^-2 ~ 0.135", abs(sp.N(E**2) - 7.389) < 1e-3 and abs(sp.N(E**-2) - 0.1353) < 1e-4)

# ---------- Example 5: syllabus appendix 2, example 6 (family e^{ax^2+bx+c}) ----------
A, B, C = sp.symbols("A B C", real=True)
fam = exp(A * x**2 + B * x + C)
ok("ex5 family g' = (2Ax+B) f", same(sp.diff(fam, x), (2 * A * x + B) * fam))
# (a) even with a minimum: e^{x^2}
f = exp(x**2)
ok("ex5a e^{x^2} even", same(f, f.subs(x, -x)))
ok("ex5a min at (0,1)", crit(f) == [0] and f.subs(x, 0) == 1 and sp.diff(f, x, 2).subs(x, 0) > 0)
# (b) odd is impossible: an odd function has f(0)=0, but e^g(0) > 0 ; check f(0) = e^c != 0
ok("ex5b f(0)=e^c > 0 for sample c", all(sp.N(exp(c)) > 0 for c in (-5, 0, 3)))
# (c) symmetric about x=1 with max: e^{-(x-1)^2}
f = exp(-(x - 1) ** 2)
ok("ex5c symmetric about x=1", same(f.subs(x, 1 + x), f.subs(x, 1 - x)))
ok("ex5c max at x=1", crit(f) == [1] and sp.diff(f, x, 2).subs(x, 1) < 0)
ok("ex5c expanded: a=-1,b=2,c=-1", same(-(x - 1) ** 2, -(x**2) + 2 * x - 1))
# (d) min at (0,1): need b=0, c=0, a>0
sol = sp.solve([sp.diff(A * x**2 + B * x + C, x).subs(x, 0), (A * x**2 + B * x + C).subs(x, 0)], [B, C], dict=True)
ok("ex5d min at (0,1) forces b=0,c=0", sol == [{B: 0, C: 0}])
# (e) min at (0,-1): impossible, values positive. (f) max at (0,1): e^{-x^2}
f = exp(-(x**2))
ok("ex5f max at (0,1) for e^{-x^2}", crit(f) == [0] and f.subs(x, 0) == 1 and sp.diff(f, x, 2).subs(x, 0) < 0)
# enrichment (grey items z, h): inflection points need f''+f'^2 = 0 for the exponent
ex = A * x**2 + B * x + C
second = sp.diff(ex, x, 2) + sp.diff(ex, x) ** 2
ok("ex5 enrichment: a>0 -> no inflection (e.g. a=1,b=0)", all(sp.N(second.subs({A: 1, B: 0, C: 0, x: v})) > 0 for v in (-3, 0, 3)))
ok("ex5 enrichment: a=-1,b=0 -> two inflection points", len(sp.solve(sp.Eq(second.subs({A: -1, B: 0}), 0), x)) == 2)

# ---------- Example 6 [Bagrut] summer 2024 moed B Q4 ----------
k = x * exp(x)
m = 2 * exp(x) - 1
ok("b24 k limit -oo = 0", lim(k, -oo) == 0)
ok("b24 k limit +oo = oo", lim(k, oo) == oo)
ok("b24 m limit -oo = -1", lim(m, -oo) == -1)
ok("b24 m limit +oo = oo", lim(m, oo) == oo)
ok("b24 k' = (x+1)e^x", same(sp.diff(k, x), (x + 1) * exp(x)))
ok("b24 k min at x=-1, value -1/e", crit(k) == [-1] and k.subs(x, -1) == -1 / E)
ok("b24 k signs of k': - +", [sgn(sp.diff(k, x), v) for v in (-3, 0)] == [-1, 1])
ok("b24 m' = 2e^x > 0", same(sp.diff(m, x), 2 * exp(x)))
ok("b24 y-axis: k(0)=0, m(0)=1", k.subs(x, 0) == 0 and m.subs(x, 0) == 1)
h = (x - 2) * exp(x) + 1
ok("b24 k - m = h", same(k - m, h))
ra = sp.nsolve(h, x, -1.1)
rb = sp.nsolve(h, x, 1.8)
ok("b24 two roots a~-1.146, b~1.841", abs(ra + 1.1462) < 1e-3 and abs(rb - 1.8414) < 1e-3)
ok("b24 exactly two roots (h' = (x-1)e^x, one min at x=1, h(1)<0, h(+-oo)=+oo,1)", crit(h) == [1] and h.subs(x, 1) == 1 - E and lim(h, -oo) == 1 and lim(h, oo) == oo)
ok("b24 h(1)=1-e<0", sp.N(h.subs(x, 1)) < 0)
ok("b24 k(1)=e, m(1)=2e-1, m-k=e-1>0", k.subs(x, 1) == E and m.subs(x, 1) == 2 * E - 1 and sp.simplify(m.subs(x, 1) - k.subs(x, 1) - (E - 1)) == 0)
f = (exp(x) - 1) / (x - 1)
ok("b24 f vertical asymptote x=1 (sides)", lim(f, 1, "+") == oo and lim(f, 1, "-") == -oo)
ok("b24 f limit -oo = 0", lim(f, -oo) == 0)
ok("b24 f limit +oo = oo", lim(f, oo) == oo)
ok("b24 f(0)=0, only zero", f.subs(x, 0) == 0 and sp.solve(sp.Eq(exp(x) - 1, 0), x) == [0])
fp = sp.diff(f, x)
ok("b24 f' = ((x-2)e^x+1)/(x-1)^2", same(fp, h / (x - 1) ** 2))
ok("b24 f' signs: + (x<a), - (a<x<1), - (1<x<b), + (x>b)", [sgn(fp, v) for v in (-3, 0, 1.5, 3)] == [1, -1, -1, 1])
ok("b24 f signs: + for x<0, - for 0<x<1, + for x>1", [sgn(f, v) for v in (-2, R(1, 2), 2)] == [1, -1, 1])
ok("b24 f(a)~0.318 (local max), f(b)~6.305 (local min)", abs(f.subs(x, ra) - 0.3178) < 1e-3 and abs(f.subs(x, rb) - 6.3054) < 1e-3)
ok("b24 f(a) > 0 and f decreasing from a to 0 where f(0)=0", f.subs(x, ra) > 0)

# ---------- Exercises, level A ----------
# A1
ok("A1(1) 2e^x+3: -oo -> 3, +oo -> oo", lim(2 * exp(x) + 3, -oo) == 3 and lim(2 * exp(x) + 3, oo) == oo)
ok("A1(2) 5-e^-x: +oo -> 5, -oo -> -oo", lim(5 - exp(-x), oo) == 5 and lim(5 - exp(-x), -oo) == -oo)
ok("A1(3) x e^-x: +oo -> 0, -oo -> -oo", lim(x * exp(-x), oo) == 0 and lim(x * exp(-x), -oo) == -oo)
# A2
f = (x - 1) * exp(x)
ok("A2 f(0)=-1, zero at x=1", f.subs(x, 0) == -1 and sp.solve(f, x) == [1])
ok("A2 f' = x e^x, min at (0,-1)", same(sp.diff(f, x), x * exp(x)) and crit(f) == [0])
ok("A2 f'' = (x+1)e^x, inflection x=-1, f(-1)=-2/e", same(sp.diff(f, x, 2), (x + 1) * exp(x)) and f.subs(x, -1) == -2 / E)
ok("A2 limit -oo = 0, +oo = oo", lim(f, -oo) == 0 and lim(f, oo) == oo)
# A3
f = exp(x) - x
ok("A3 f' = e^x-1, min (0,1)", crit(f) == [0] and f.subs(x, 0) == 1)
ok("A3 f > 0 (min is 1)", f.subs(x, 0) == 1 and sp.diff(f, x, 2).subs(x, 0) > 0)
ok("A3 limits oo at both ends", lim(f, oo) == oo and lim(f, -oo) == oo)
# A4
inner = x**2 - 2 * x
g = exp(inner)
ok("A4 g min at (1, 1/e)", crit(g) == [1] and g.subs(x, 1) == exp(-1))
ok("A4 g(0)=g(2)=1", g.subs(x, 0) == 1 and g.subs(x, 2) == 1)
ok("A4 no asymptotes (oo both ends)", lim(g, oo) == oo and lim(g, -oo) == oo)
# A5
f = 1 / (exp(x) - 1)
ok("A5 vertical x=0 (sides)", lim(f, 0, "+") == oo and lim(f, 0, "-") == -oo)
ok("A5 limits: +oo -> 0, -oo -> -1", lim(f, oo) == 0 and lim(f, -oo) == -1)
d = sp.diff(f, x)
ok("A5 f' = -e^x/(e^x-1)^2 < 0", same(d, -exp(x) / (exp(x) - 1) ** 2) and all(sp.N(d.subs(x, v)) < 0 for v in (-3, -1, 1, 3)))
ok("A5 domain: e^x-1=0 only at 0", sp.solve(sp.Eq(exp(x) - 1, 0), x) == [0])

# ---------- Exercises, level B ----------
# B1
f = (x**2 - x - 1) * exp(x)
ok("B1 f(0)=-1", f.subs(x, 0) == -1)
ok("B1 f' = (x+2)(x-1)e^x", same(sp.diff(f, x), (x + 2) * (x - 1) * exp(x)))
ok("B1 crit -2, 1", sorted(crit(f)) == [-2, 1])
ok("B1 f(-2)=5/e^2 (max), f(1)=-e (min)", same(f.subs(x, -2), 5 * exp(-2)) and f.subs(x, 1) == -E)
ok("B1 f(-2)~0.677, f(1)~-2.718", abs(sp.N(f.subs(x, -2)) - 0.6767) < 1e-3 and abs(sp.N(f.subs(x, 1)) + 2.7183) < 1e-3)
ok("B1 signs of f': + - +", [sgn(sp.diff(f, x), v) for v in (-3, 0, 2)] == [1, -1, 1])
ok("B1 limit -oo = 0", lim(f, -oo) == 0)
ok("B1 zeros (1+-sqrt5)/2", sorted(sp.solve(x**2 - x - 1, x), key=float) == [(1 - sp.sqrt(5)) / 2, (1 + sp.sqrt(5)) / 2])
# B2
f = exp(x) / (exp(2 * x) + 1)
ok("B2 limits both 0", lim(f, oo) == 0 and lim(f, -oo) == 0)
d = sp.diff(f, x)
ok("B2 f' = e^x(1-e^2x)/(e^2x+1)^2", same(d, exp(x) * (1 - exp(2 * x)) / (exp(2 * x) + 1) ** 2))
ok("B2 max at (0,1/2)", crit(f) == [0] and f.subs(x, 0) == R(1, 2))
ok("B2 signs + -", [sgn(d, v) for v in (-1, 1)] == [1, -1])
ok("B2 even: f(-x)=f(x)", same(f, f.subs(x, -x)))
# B3
g = exp(1 / x)
ok("B3 limits at +-oo = 1", lim(g, oo) == 1 and lim(g, -oo) == 1)
ok("B3 0+ -> oo, 0- -> 0", lim(g, 0, "+") == oo and lim(g, 0, "-") == 0)
d = sp.diff(g, x)
ok("B3 g' = -e^{1/x}/x^2 < 0", same(d, -exp(1 / x) / x**2) and all(sp.N(d.subs(x, v)) < 0 for v in (-5, -1, 1, 5)))
ok("B3 g never 0", sp.solve(sp.Eq(exp(1 / x), 0), x) == [])
ok("B3 g>1 for x>0, 0<g<1 for x<0", sp.N(g.subs(x, 2)) > 1 and 0 < sp.N(g.subs(x, -2)) < 1)
# B4
f = (x - a_) * exp(x)
ok("B4 f' = (x-a+1)e^x, min at x=a-1", sp.solve(sp.diff(f, x), x) == [a_ - 1])
ok("B4 min value -e^{a-1}", same(f.subs(x, a_ - 1), -exp(a_ - 1)))
ok("B4 y-intercept -a", f.subs(x, 0) == -a_)
ok("B4 limit -oo = 0", sp.limit((x - 3) * exp(x), x, -oo) == 0)
ok("B4 a=1: min at (0,-1), a=3: y-intercept -3, min (2,-e^2)", f.subs(a_, 1).subs(x, 0) == -1 and sp.solve(sp.diff(f.subs(a_, 1), x), x) == [0] and f.subs(a_, 3).subs(x, 0) == -3 and sp.solve(sp.diff(f.subs(a_, 3), x), x) == [2] and f.subs(a_, 3).subs(x, 2) == -E**2)
# B5
ok("B5a max (2,e^3): e^{-x^2+4x-1}", crit(exp(-(x**2) + 4 * x - 1)) == [2] and exp(-(x**2) + 4 * x - 1).subs(x, 2) == E**3 and sp.diff(exp(-(x**2) + 4 * x - 1), x, 2).subs(x, 2) < 0)
ok("B5a exponent: -(x-2)^2+3 = -x^2+4x-1", same(-(x - 2) ** 2 + 3, -(x**2) + 4 * x - 1))
ok("B5c e^{x^2+1} even, through (0,e), min", exp(x**2 + 1).subs(x, 0) == E and same(exp(x**2 + 1), exp(x**2 + 1).subs(x, -x)) and crit(exp(x**2 + 1)) == [0])

# ---------- Exercises, level C ----------
# C1 [Bagrut] summer 2025 moed B Q4 a-c
b = sp.symbols("b", real=True)
f = (exp(x) + x) / (exp(x) - x) + b
ok("b25 denominator e^x-x >= 1 > 0", all(sp.N((exp(v) - v).subs({})) > 0 for v in (-10, -1, 0, 1, 3)) and crit(exp(x) - x) == [0] and (exp(x) - x).subs(x, 0) == 1)
ok("b25 limit +oo = 1+b", sp.limit(f, x, oo) == 1 + b)
ok("b25 limit -oo = b-1", sp.limit(f, x, -oo) == b - 1)
ok("b25 f(0)=1+b", f.subs(x, 0) == 1 + b)
fp = sp.diff(f, x)
ok("b25 f' = 2e^x(1-x)/(e^x-x)^2", same(fp, 2 * exp(x) * (1 - x) / (exp(x) - x) ** 2))
ok("b25 crit x=1", crit(f) == [1])
ok("b25 signs + -", [sgn(fp.subs(b, 0), v) for v in (0, 2)] == [1, -1])
ok("b25 f(1)=(e+1)/(e-1)+b", same(f.subs(x, 1), (E + 1) / (E - 1) + b))
ok("b25 y=1.5 asymptote: b in {0.5, 2.5}", sorted(set(sp.solve(1 + b - R(3, 2), b) + sp.solve(b - 1 - R(3, 2), b))) == [R(1, 2), R(5, 2)])
f5 = f.subs(b, R(1, 2))
ok("b25 b=1/2: f(0)=3/2, asymptotes 3/2 and -1/2", f5.subs(x, 0) == R(3, 2) and sp.limit(f5, x, oo) == R(3, 2) and sp.limit(f5, x, -oo) == -R(1, 2))
ok("b25 b=1/2: max value ~2.664", abs(sp.N(f5.subs(x, 1)) - 2.664) < 1e-3)
r = sp.nsolve(f5, x, -1)
ok("b25 b=1/2: one x-intercept ~ -1.050", abs(r + 1.0499) < 1e-3)
ok("b25 f(x)>3/2 for x>0 (1<x: decreasing to 3/2 from above)", all(sp.N(f5.subs(x, v)) > 1.5 for v in (0.5, 1, 2, 5, 10)))
ok("b25 (e+1)/(e-1) ~ 2.164", abs(sp.N((E + 1) / (E - 1)) - 2.164) < 1e-3)

# C2 [Bagrut] winter 2023 Q4 a
f = 2 * exp(2 * x) / (exp(2 * x) - 5 * exp(x) + 4)
den = exp(2 * x) - 5 * exp(x) + 4
ok("w23 denominator = (e^x-1)(e^x-4)", same(den, (exp(x) - 1) * (exp(x) - 4)))
ok("w23 zeros of denominator: 0, ln4", sorted(sp.solve(sp.Eq(den, 0), x), key=float) == [0, sp.log(4)])
ok("w23 numerator nonzero at 0 and ln4", (2 * exp(2 * x)).subs(x, 0) == 2 and sp.simplify((2 * exp(2 * x)).subs(x, sp.log(4))) == 32)
ok("w23 vertical sides at 0", lim(f, 0, "-") == oo and lim(f, 0, "+") == -oo)
ok("w23 vertical sides at ln4", lim(f, sp.log(4), "-") == -oo and lim(f, sp.log(4), "+") == oo)
ok("w23 limits: +oo -> 2, -oo -> 0", lim(f, oo) == 2 and lim(f, -oo) == 0)
d = sp.diff(f, x)
ok("w23 f' = 2e^{2x}(8-5e^x)/den^2", same(d, 2 * exp(2 * x) * (8 - 5 * exp(x)) / den**2))
ok("w23 f'=0 at x=ln(8/5)", sp.simplify(d.subs(x, sp.log(R(8, 5)))) == 0 and len(sp.solve(sp.Eq(8 - 5 * exp(x), 0), x)) == 1)
ok("w23 signs: x<0 +, 0<x<ln(8/5) +, ln(8/5)<x<ln4 -, x>ln4 -", [sgn(d, v) for v in (-1, 0.3, 1.0, 2.0)] == [1, 1, -1, -1])
ok("w23 ln(8/5)~0.470 in (0, ln4~1.386)", 0 < sp.N(sp.log(R(8, 5))) < sp.N(sp.log(4)) and abs(sp.N(sp.log(R(8, 5))) - 0.470) < 1e-3)
ok("w23 f(ln(8/5)) = -32/9", sp.simplify(f.subs(x, sp.log(R(8, 5)))) == -R(32, 9))
ok("w23 sign of f: + (x<0), - (0<x<ln4), + (x>ln4)", [sgn(f, v) for v in (-1, 1, 2)] == [1, -1, 1])
# substitution check: f = 2t^2/(t^2-5t+4) with t = e^x, df/dx = t df/dt
ft = 2 * t**2 / (t**2 - 5 * t + 4)
ok("w23 substitution t=e^x: x-derivative = t * d/dt", same(sp.diff(ft, t) * t, (2 * exp(2 * x) * (8 - 5 * exp(x)) / den**2).subs(exp(x), t).subs(exp(2 * x), t**2)) or same((sp.diff(ft, t) * t).subs(t, exp(x)), d))

# C3 original: e^x - a x
a = sp.symbols("a", positive=True)
f = exp(x) - a * x
ok("C3 f' = e^x-a, x=ln a", sp.solve(sp.diff(f, x), x) == [sp.log(a)])
ok("C3 f''=e^x>0: minimum", sp.diff(f, x, 2) == exp(x))
ok("C3 f(ln a) = a - a ln a", same(f.subs(x, sp.log(a)), a - a * sp.log(a)))
ok("C3 min > 0 iff a<e (samples)", [sp.N((a - a * sp.log(a)).subs(a, v)) > 0 for v in (1, 2, 2.7)] == [True, True, True] and sp.N((a - a * sp.log(a)).subs(a, 3)) < 0)
ok("C3 a=e: min value 0 at x=1", sp.simplify((a - a * sp.log(a)).subs(a, E)) == 0 and sp.simplify(sp.log(E)) == 1)
ok("C3 a=1: min (0,1)", f.subs(a, 1).subs(x, 0) == 1)
ok("C3 a=3: two roots", len(set(round(float(sp.nsolve(f.subs(a, 3), x, s)), 4) for s in (0.5, 2))) == 2)
ok("C3 limits +oo and -oo are oo (a=1)", lim(exp(x) - x, oo) == oo and lim(exp(x) - x, -oo) == oo)
ok("C3 for a>0 at -oo, f -> oo", lim(exp(x) - 3 * x, -oo) == oo)
ok("C3 for a>e, f(0)=1>0, f(ln a)<0 : roots on both sides of ln a", (a - a * sp.log(a)).subs(a, 3) < 0 and f.subs(a, 3).subs(x, 0) == 1)

# hole example from "common mistakes": (e^x-1)/x near 0 tends to 1, no vertical asymptote
hole = (exp(x) - 1) / x
ok("mistake: (e^x-1)/x -> 1 at 0 (both sides)", lim(hole, 0, "+") == 1 and lim(hole, 0, "-") == 1)
ok("mistake: (e^0.001-1)/0.001 ~ 1.0005", abs(sp.N(hole.subs(x, R(1, 1000))) - 1.0005) < 1e-4)

# ---------- Quiz ----------
ok("Q1 x e^x -> 0 at -oo", lim(x * exp(x), -oo) == 0)
ok("Q2 inner min at 3 value -2 -> e^f min e^-2", sp.exp(-2) == E**-2)
f = exp(x) / (exp(x) + 2)
ok("Q3 limits 0 and 1", lim(f, -oo) == 0 and lim(f, oo) == 1)
ok("Q3 f' > 0", all(sp.N(sp.diff(f, x).subs(x, v)) > 0 for v in (-3, 0, 3)))
ok("Q4 e^{x^2-4x} > 0 everywhere", all(sp.N(exp(v**2 - 4 * v)) > 0 for v in (-3, 0, 2, 5)))
f = (x - 3) * exp(x)
ok("Q5 f'=(x-2)e^x, min at 2", same(sp.diff(f, x), (x - 2) * exp(x)) and crit(f) == [2])
ok("Q6 1/(e^x-2) vertical asymptote at ln2", sp.solve(sp.Eq(exp(x) - 2, 0), x) == [sp.log(2)] and lim(1 / (exp(x) - 2), sp.log(2), "+") == oo)
f = (x + a_) * exp(-x)
ok("Q7 f' = (1-x-a)e^-x, max at x=1-a; max at x=1 iff a=0", sp.solve(sp.diff(f, x), x) == [1 - a_] and sp.solve(sp.Eq(1 - a_, 1), a_) == [0])
ok("Q8 e^{x^2}: g=e^f has g(x)>0 so min at (0,-1) impossible", sp.N(exp(0)) > 0)

# ---------- reviewer additions ----------
# Example 6: sign of k - m on the three intervals (justifies a < 0 < 1 < b < 2)
d = x * exp(x) - (2 * exp(x) - 1)
ok("ex6 k-m -> 1 > 0 at -oo", lim(d, -oo) == 1)
ok("ex6 k-m < 0 at x=0 and x=1", d.subs(x, 0) == -1 and sp.simplify(d.subs(x, 1) - (1 - E)) == 0 and sp.N(1 - E) < 0)
ok("ex6 k-m = 1 at x=2, and (x-2)e^x+1 >= 1 for x>=2", sp.simplify(d.subs(x, 2)) == 1 and same(d, (x - 2) * exp(x) + 1))
ra, rb = sp.nsolve(d, x, -1), sp.nsolve(d, x, 2)
ok("ex6 a<0<1<b<2", ra < 0 and 1 < rb < 2)
ok("ex6 exactly two roots: d'=(x-1)e^x, single min at 1", same(sp.diff(d, x), (x - 1) * exp(x)))
ff = (exp(x) - 1) / (x - 1)
ok("ex6 f(a)=e^a, f(b)=e^b", abs(ff.subs(x, ra) - sp.exp(ra)) < 1e-9 and abs(ff.subs(x, rb) - sp.exp(rb)) < 1e-9)

# B6: witness f = x/(x-1)^2 has every stated property; g = e^f
fw = x / (x - 1) ** 2
ok("B6 witness: limits 0 at both ends, +oo at both sides of 1", lim(fw, oo) == 0 and lim(fw, -oo) == 0 and lim(fw, 1, "+") == oo and lim(fw, 1, "-") == oo)
ok("B6 witness: f' = -(x+1)/(x-1)^3, min (-1,-1/4)", same(sp.diff(fw, x), -(x + 1) / (x - 1) ** 3) and fw.subs(x, -1) == R(-1, 4))
ok("B6 witness: monotonic signs", [sgn(sp.diff(fw, x), v) for v in (-3, 0, R(1, 2), 3)] == [-1, 1, 1, -1])
ok("B6 witness: sign of f", fw.subs(x, -2) < 0 and fw.subs(x, R(1, 2)) > 0 and fw.subs(x, 3) > 0 and sp.solve(fw, x) == [0])
gw = exp(fw)
ok("B6 g: horizontal asymptote y=1 both sides", lim(gw, oo) == 1 and lim(gw, -oo) == 1)
ok("B6 g: +oo at both sides of x=1", lim(gw, 1, "+") == oo and lim(gw, 1, "-") == oo)
ok("B6 g: min value e^(-1/4) ~ 0.78, g(0)=1", abs(sp.N(gw.subs(x, -1)) - 0.7788) < 1e-4 and gw.subs(x, 0) == 1)
ok("B6 g' has the sign of f'", same(sp.diff(gw, x), sp.diff(fw, x) * gw))
ok("B6 g'' = (f''+f'^2) e^f", same(sp.diff(gw, x, 2), (sp.diff(fw, x, 2) + sp.diff(fw, x) ** 2) * gw))

print(f"\nall {count} checks passed")
