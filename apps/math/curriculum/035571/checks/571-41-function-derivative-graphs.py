"""Recomputes every numeric and symbolic answer of lesson 571-41-function-derivative-graphs.

Run: python3 -I apps/math/curriculum/035571/checks/571-41-function-derivative-graphs.py
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


x, a, c = sp.symbols("x a c", real=True)
R = sp.Rational
Reals = sp.S.Reals
oo = sp.oo
D = lambda f: sp.diff(f, x)


def same(p, q):
    return sp.simplify(p - q) == 0


def signs(f, pts):
    return "".join("+" if f.subs(x, p) > 0 else "-" for p in pts)


def even(f):
    return sp.simplify(f.subs(x, -x) - f) == 0


def odd(f):
    return sp.simplify(f.subs(x, -x) + f) == 0


def nsol(f, kv):
    return len(sp.real_roots(sp.Poly(f - kv, x), multiple=False))


# ---- explanation ----
ok("f and f+c same derivative", D(x**3 - 3*x + c) == D(x**3 - 3*x))
f = x**4 - 8*x**2
ok("even -> odd", even(f) and D(f) == 4*x**3 - 16*x and odd(D(f)))
ok("odd -> even", odd(x**5 - 2*x**3 + x) and even(D(x**5 - 2*x**3 + x)))
ok("degree drops", all(sp.degree(D(x**n + x), x) == n - 1 for n in range(2, 8)))
ok("odd function at 0", D(f).subs(x, 0) == 0)

# ---- example 1 ----
fp = (x + 1)*(x - 3)
ok("ex1 signs", signs(fp, (-2, 0, 4)) == "+-+")
ok("ex1 vertex", sp.solve(D(fp), x) == [1] and fp.subs(x, 1) < 0)

# ---- example 2 (model: cubic with max (-2,5), min (1,-3)) ----
k, d = sp.symbols("k d", real=True)
F = k*(x**3/3 + x**2/2 - 2*x) + d
s = sp.solve([F.subs(x, -2) - 5, F.subs(x, 1) + 3], [k, d])
fm = F.subs(s)
ok("ex2 model", s[k] > 0 and fm.subs(x, -2) == 5 and fm.subs(x, 1) == -3
   and sp.factor(D(fm)/s[k]) == (x - 1)*(x + 2))
ok("ex2 derivative signs", signs(D(fm), (-3, 0, 2)) == "+-+")
v = sp.solve(D(D(fm)), x)
ok("ex2 derivative min between", len(v) == 1 and -2 < v[0] < 1 and D(fm).subs(x, v[0]) < 0)

# ---- example 3 ----
fp = (x + 1)*(x - 2)**2
ok("ex3 signs", signs(fp, (-2, 0, 3)) == "-++" and fp.subs(x, 2) == 0)
ok("ex3 derivative graph", sp.limit(fp, x, -oo) == -oo and set(sp.solve(D(fp), x)) == {0, 2}
   and fp.subs(x, 0) > 0)

# ---- example 4 ----
f = x**4 - 8*x**2
ok("ex4 A", set(sp.solve(D(f), x)) == {-2, 0, 2} and abs(float(sp.sqrt(8)) - 2.8) < 0.05)
ok("ex4 B crossing", signs(D(f), (-3, -1, 1, 3)) == "-+-+")
ok("ex4 A negative on (-2,0)", sp.solveset(f, x, sp.Interval.open(-2, 0)) == sp.S.EmptySet and f.subs(x, -1) < 0)
bext = sp.solve(D(D(f)), x)
ok("ex4 B extremum in (-2,0)", any(-2 < e < 0 for e in bext))

# ---- example 5 (winter 2025 q1 d(1)); model ----
f = -36*x/(x**2 + 9)
ok("ex5 model odd, min (3,-6)", odd(f) and f.subs(x, 3) == -6 and D(f).subs(x, 3) == 0
   and sp.solveset(D(f), x, Reals) == sp.FiniteSet(-3, 3) and f.subs(x, -3) == 6)
ok("ex5 asymptotes", sp.limit(f, x, oo) == 0 and sp.limit(f, x, -oo) == 0
   and sp.limit(D(f), x, oo) == 0 and sp.limit(D(f), x, -oo) == 0)
ok("ex5 f' even", even(D(f)))
ok("ex5 f' signs", all(D(f).subs(x, p) > 0 for p in (-10, -4, 4, 10)) and all(D(f).subs(x, p) < 0 for p in (-2, 0, 2)))
e2 = sp.solveset(D(D(f)), x, Reals)
ok("ex5 f' extrema", 0 in e2 and len(e2) == 3 and D(f).subs(x, 0) == -4
   and all(D(f).subs(x, e) > 0 for e in e2 if e != 0))

# ---- example 6 ----
fp = 2*x - 4
ok("ex6 line", fp.subs(x, 0) == -4 and fp.subs(x, 2) == 0 and R(0 - (-4), 2 - 0) == 2)
f = x**2 - 4*x + 3
ok("ex6 f", D(f) == fp and f.subs(x, 0) == 3 and f.subs(x, 2) == -1)
ok("ex6 family", D(x**2 - 4*x + c) == fp)

# ---- practice A ----
fp = 3 - x
ok("A1", signs(fp, (2, 4)) == "+-")
ok("A4 a", D(-x) == -1 and (-x).subs(x, -1) > 0)
ok("A4 b", D((x - 2)**3) == 3*(x - 2)**2 and signs(D((x - 2)**3), (1, 3)) == "++")
ok("A5", sp.degree(D(x**4), x) == 3)

# ---- practice B ----
fp = x*(x - 2)*(x + 2)
ok("B1", signs(fp, (-3, -1, 1, 3)) == "-+-+" and sp.limit(fp, x, -oo) == -oo)
fp = (x + 1)*(x - 2)
ok("B2", signs(fp, (-2, 0, 3)) == "+-+" and sp.solve(D(fp), x) == [R(1, 2)])
F = k*(x**3/3 - x**2/2 - 2*x) + d
s = sp.solve([F.subs(x, -1) - 3, F.subs(x, 2) + 1], [k, d])
ok("B2 model exists", s[k] > 0)
fp = (x - 1)**2
ok("B3", signs(fp, (0, 2)) == "++" and fp.subs(x, 1) == 0)
f = 3*x - x**3
ok("B4", D(f) == 3 - 3*x**2 and D(f).subs(x, 0) == 3 and set(sp.solve(D(f), x)) == {-1, 1}
   and set(sp.solve(f, x)) == {0, sp.sqrt(3), -sp.sqrt(3)} and abs(float(sp.sqrt(3)) - 1.7) < 0.05)
ok("B4 shapes", signs(D(f), (-2, 0, 2)) == "-+-" and sp.limit(f, x, -oo) == oo)
f = R(1, 4)*(x**2 - 4)**2
ok("B5 model", even(f) and f.subs(x, 0) == 4 and f.subs(x, 2) == 0 and odd(D(f))
   and signs(D(f), (-3, -1, 1, 3)) == "-+-+" and D(f).subs(x, 0) == 0)

# ---- C1 (summer 2024 B q1 c); piecewise-linear model of f ----
f = sp.Piecewise((-2 - 2*x, x < -R(1, 2)), (2*x, x <= R(1, 2)), (2 - 2*x, True))
pts = [-3, -1, -R(3, 4), -R(1, 2), -R(1, 4), 0, R(1, 4), R(1, 2), R(3, 4), 1, 3]
ok("C1 model odd", all(f.subs(x, -p) == -f.subs(x, p) for p in pts))
ok("C1 model zeros", [p for p in pts if f.subs(x, p) == 0] == [-1, 0, 1])
ok("C1 model extrema", f.subs(x, -R(1, 2)) == -1 and f.subs(x, R(1, 2)) == 1)
ok("C1 f signs", "".join("+" if f.subs(x, p) > 0 else "-" for p in (-3, -R(1, 2), R(1, 2), 3)) == "+-+-")
t = sp.symbols("t", real=True)
g = lambda u: 2 - sp.integrate(f.subs(x, t), (t, 1, u))
ok("C1 g even", all(sp.simplify(g(p) - g(-p)) == 0 for p in pts))
ok("C1 g minima", g(1) == 2 and g(-1) == 2)
ok("C1 I false", g(0) > 2)
ok("C1 II true", all(g(p) >= 2 for p in pts + [-10, 10, R(9, 10), R(11, 10)]))
ok("C1 g monotone", g(-3) > g(-2) > g(-1) and g(-1) < g(-R(1, 2)) < g(0) and g(0) > g(R(1, 2)) > g(1) and g(1) < g(2) < g(3))

# ---- C2 ----
fp = (x + 1)*(x - 2)**2*(x - 4)
ok("C2 signs", signs(fp, (-2, 0, 3, 5)) == "+--+")
F0 = sp.integrate(fp, x)
s = sp.solve([k*F0.subs(x, -1) + d - 5, k*F0.subs(x, 4) + d + 1], [k, d])
f = sp.expand(s[k]*F0 + s[d])
# The data fix the positive factor a of f'(x) = a(x+1)(x-2)^2(x-4): with a = 1
# the drop f(-1) - f(4) would be 125/4, not 6, so the lesson states a as a parameter.
ok("C2 data need a parameter", sp.integrate(fp, (x, -1, 4)) == -R(125, 4) and s[k] == R(24, 125))
ok("C2 model", s[k] > 0 and f.subs(x, -1) == 5 and f.subs(x, 4) == -1 and sp.degree(f, x) == 5)
ok("C2 b", f.subs(x, 0) > f.subs(x, 2))
ok("C2 c", nsol(f, 0) == 3 and nsol(f, 5) == 2)

# ---- C3 ----
fp = a*(x - 1)*(x - 5)
ok("C3 a", signs(fp.subs(a, -1), (0, 3, 6)) == "-+-")
ok("C3 b", sp.solve(D(fp), x) == [3] and sp.expand(fp.subs(x, 3)) == -4*a)
ok("C3 c", sp.integrate(fp.subs(a, -1), (x, 1, 5)) > 0)

# ---- self-check ----
ok("S5", signs((x - 1)**2*(x + 3), (-4, 0, 2)) == "-++")

print(f"\n{count} checks passed")
