"""Checks for lesson 571-52-trig-investigation.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-52-trig-investigation.py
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

def zeros(f, a, b):
    out = set()
    for fac, _ in sp.factor_list(sp.numer(sp.together(f)))[1]:
        sol = sp.solveset(fac, x, sp.Interval(a, b))
        assert isinstance(sol, sp.FiniteSet) or sol == sp.S.EmptySet, (fac, sol)
        out |= set(sol)
    return out


def ex(e):
    return sp.simplify(e.rewrite(sp.exp)) == 0


# ---- explanation ----
ok("sin'' = -sin", D(sin(x), x) == cos(x) and sp.diff(sin(x), x, 2) == -sin(x))
ok("sin concavity", signs(-sin(x), [pi/2, 3*pi/2]) == [-1, 1])

# ---- examples ----
f = x - 2*sin(x)
ok("ex1 f'", D(f) == 1 - 2*cos(x))
ok("ex1 zeros", zeros(D(f), 0, 2*pi) == {pi/3, 5*pi/3})
ok("ex1 signs", signs(D(f), [pi/6, pi, 11*pi/6]) == [-1, 1, -1])
ok("ex1 sample values", D(f).subs(x, pi/6) == 1 - sqrt(3) and D(f).subs(x, pi) == 3)
ok("ex1 values", f.subs(x, pi/3) == pi/3 - sqrt(3) and f.subs(x, 5*pi/3) == 5*pi/3 + sqrt(3))
ok("ex1 approx", round(float(pi/3 - sqrt(3)), 2) == -0.68 and round(float(5*pi/3 + sqrt(3)), 2) == 6.97 and round(float(2*pi), 2) == 6.28)
ok("ex1 edges", f.subs(x, 0) == 0 and f.subs(x, 2*pi) == 2*pi)
ok("ex1 f''", sp.diff(f, x, 2) == 2*sin(x) and f.subs(x, pi) == pi)

f = sin(x)**2 + sin(x)
ok("ex2 x-axis", zeros(f, 0, 2*pi) == {0, pi, 3*pi/2, 2*pi})
ok("ex2 f'", same(D(f), cos(x)*(2*sin(x) + 1)))
ok("ex2 zeros", zeros(D(f), 0, 2*pi) == {pi/2, 3*pi/2, 7*pi/6, 11*pi/6})
pts = [pi/4, pi, 4*pi/3, 5*pi/3, R(23, 12)*pi]
ok("ex2 cos signs", signs(cos(x), pts) == [1, -1, -1, 1, 1])
ok("ex2 factor signs", signs(2*sin(x) + 1, pts) == [1, 1, -1, -1, 1])
ok("ex2 f' signs", signs(D(f), pts) == [1, -1, 1, -1, 1])
ok("ex2 values", [f.subs(x, p) for p in [pi/2, 7*pi/6, 3*pi/2, 11*pi/6, 0, 2*pi]] == [2, -R(1, 4), 0, -R(1, 4), 0, 0])

f = 1/cos(x)
ok("ex3 f'", same(D(f), sin(x)/cos(x)**2))
ok("ex3 signs", signs(D(f), [-pi/4, pi/4, 3*pi/4, 5*pi/4]) == [-1, 1, 1, -1])
ok("ex3 values", f.subs(x, 0) == 1 and f.subs(x, pi) == -1)
ok("ex3 asymptotes", sp.limit(f, x, pi/2, '-') == oo and sp.limit(f, x, pi/2, '+') == -oo and sp.limit(f, x, -pi/2, '+') == oo and sp.limit(f, x, 3*pi/2, '-') == -oo)

f = tan(x) - 2*x
ok("ex4 odd", same(f.subs(x, -x), -f))
ok("ex4 f'", ex(D(f) - (1/cos(x)**2 - 2)))
ok("ex4 zero", D(f).subs(x, pi/4) == 0 and D(f).subs(x, -pi/4) == 0)
ok("ex4 signs", D(f).subs(x, 0) == -1 and D(f).subs(x, pi/3) == 2)
ok("ex4 values", f.subs(x, pi/4) == 1 - pi/2 and f.subs(x, -pi/4) == pi/2 - 1)

# bagrut 2025-6 Q7 a-b
f = sin(x)/(1 + sin(x)**2)
ok("ex5 x-axis", zeros(f, 0, 2*pi) == {0, pi, 2*pi})
ok("ex5 f'", same(D(f), cos(x)**3/(1 + sin(x)**2)**2))
ok("ex5 signs", signs(D(f), [pi/4, pi, 7*pi/4]) == [1, -1, 1])
ok("ex5 values", f.subs(x, pi/2) == R(1, 2) and f.subs(x, 3*pi/2) == -R(1, 2) and D(f).subs(x, 0) == 1)
F25 = f

# ---- practice ----
f = x/2 + cos(x)
ok("a1 zeros", zeros(D(f), 0, 2*pi) == {pi/6, 5*pi/6})
ok("a1 signs", [D(f).subs(x, p) for p in [0, pi/2, pi]] == [R(1, 2), -R(1, 2), R(1, 2)])
ok("a1 values", f.subs(x, pi/6) == pi/12 + sqrt(3)/2 and f.subs(x, 5*pi/6) == 5*pi/12 - sqrt(3)/2)
ok("a2", zeros(sin(x), 0, 2*pi) == {0, pi, 2*pi} and sp.limit(1/sin(x), x, 0, '+') == oo)
f = sin(2*x) - x
ok("a3 zeros", zeros(D(f), 0, pi) == {pi/6, 5*pi/6})
ok("a3 signs", [D(f).subs(x, p) for p in [0, pi/2, pi]] == [1, -3, 1])
ok("a4", sp.diff(cos(x), x, 2) == -cos(x) and signs(-cos(x), [pi/4, 3*pi/4]) == [-1, 1] and cos(pi/2) == 0)

f = 2*sin(x) + sin(2*x)
ok("b1 f'", same(D(f), 2*(2*cos(x) - 1)*(cos(x) + 1)))
ok("b1 zeros", zeros(D(f), 0, 2*pi) == {pi/3, pi, 5*pi/3})
ok("b1 signs", signs(D(f), [pi/6, 2*pi/3, 4*pi/3, 11*pi/6]) == [1, -1, -1, 1])
ok("b1 values", same(f.subs(x, pi/3), 3*sqrt(3)/2) and same(f.subs(x, 5*pi/3), -3*sqrt(3)/2) and f.subs(x, 0) == 0 and f.subs(x, 2*pi) == 0)

f = sqrt(sin(x))
ok("b2 f'", same(D(f), cos(x)/(2*sqrt(sin(x)))))
ok("b2 signs", signs(D(f), [pi/4, 3*pi/4]) == [1, -1] and f.subs(x, pi/2) == 1)
ok("b2 domain", signs(sin(x), [pi/2, 3*pi/2]) == [1, -1] and sin(2*pi) == 0)

f = sin(x)/(2 + cos(x))
ok("b3 f'", same(D(f), (2*cos(x) + 1)/(2 + cos(x))**2))
ok("b3 zeros", zeros(2*cos(x) + 1, 0, 2*pi) == {2*pi/3, 4*pi/3})
ok("b3 signs", signs(D(f), [pi/2, pi, 3*pi/2]) == [1, -1, 1])
ok("b3 values", same(f.subs(x, 2*pi/3), sqrt(3)/3) and same(f.subs(x, 4*pi/3), -sqrt(3)/3) and round(float(sqrt(3)/3), 3) == 0.577)
ok("b3 k=1/2 two solutions", len(sp.solveset(f - R(1, 2), x, sp.Interval(0, 2*pi))) == 2)
ok("b3 k=1 none", sqrt(3)/3 < 1)

# c1: bagrut 2025-6 Q7 c-d
s = sp.symbols('s')
ok("c1 quadratic", set(sp.solve(sp.Eq(s/(1 + s**2), R(2, 5)), s)) == {R(1, 2), 2})
ok("c1 x", zeros(sin(x) - R(1, 2), 0, 2*pi) == {pi/6, 5*pi/6})
g = sp.Abs(F25 - R(2, 5))
ok("c1 table", [g.subs(x, p) for p in [0, pi/6, pi/2, 5*pi/6, pi, 3*pi/2, 2*pi]] == [R(2, 5), 0, R(1, 10), 0, R(2, 5), R(9, 10), R(2, 5)])
ok("c1 sign of f-0.4", signs(F25 - R(2, 5), [pi/12, pi/2, pi, 3*pi/2]) == [-1, 1, -1, -1])
ok("c1 no extremum at pi", signs(D(F25), [pi - R(1, 10), pi + R(1, 10)]) == [-1, -1])

# c2: bagrut 2022-6 Q7 a, b(2), c
f = (2*cos(x)**2 + sin(2*x))/(2*cos(x))
ok("c2 simplified", same(f, cos(x) + sin(x)))
ok("c2 holes", sp.limit(f, x, pi/2) == 1 and sp.limit(f, x, 3*pi/2) == -1)
fs = cos(x) + sin(x)
ok("c2 intercepts", fs.subs(x, 0) == 1 and fs.subs(x, 3*pi/4) == 0 and fs.subs(x, 7*pi/4) == 0)
ok("c2 tan=-1", zeros(tan(x) + 1, 0, 2*pi) == {3*pi/4, 7*pi/4})
ok("c2 f' zeros", zeros(tan(x) - 1, 0, 2*pi) == {pi/4, 5*pi/4})
ok("c2 signs", [D(fs).subs(x, p) for p in [0, pi, 2*pi]] == [1, -1, 1])
ok("c2 values", fs.subs(x, pi/4) == sqrt(2) and fs.subs(x, 5*pi/4) == -sqrt(2) and fs.subs(x, 2*pi) == 1 and fs.subs(x, pi) == -1)


def nsol(k):
    sols = zeros(fs - k, 0, 2*pi)
    return len([p for p in sols if cos(p) != 0])


ok("c2 counts", [nsol(k) for k in [2, sqrt(2), R(6, 5), 1, 0, -1, -R(6, 5), -sqrt(2), -2]] == [0, 1, 2, 2, 2, 1, 2, 1, 0])

# c3: bagrut 2026-6 Q7 c-e
b = sp.symbols('b', positive=True)
f = (1 + cos(x))*(-1 + b*cos(x))
ok("c3 f'", same(D(f), -sin(x)*(2*b*cos(x) + b - 1)))
ok("c3 b", sp.solve(D(f).subs(x, pi/3), b) == [R(1, 2)])
f = f.subs(b, R(1, 2))
ok("c3 f' half", same(D(f), -sin(x)*(cos(x) - R(1, 2))))
ok("c3 signs", signs(D(f), [pi/6, pi/2, -pi/6, -pi/2]) == [-1, 1, 1, -1])
ok("c3 values", f.subs(x, pi/3) == -R(9, 8) and f.subs(x, -pi/3) == -R(9, 8) and f.subs(x, 0) == -1 and f.subs(x, pi) == 0 and f.subs(x, -pi) == 0)
ok("c3 f<=0", sp.maximum(f, x, sp.Interval(-pi, pi)) == 0)
ok("c3 h=0", all(abs(sp.N((f + sp.Abs(f)).subs(x, p))) < 1e-12 for p in [-3, -2, -1, 0, 1, 2, 3]))

# ---- self-check ----
fp = cos(x)*(1 + sin(x))
ok("q2", signs(fp, [3*pi/2 - R(1, 10), 3*pi/2 + R(1, 10)]) == [-1, 1])
ok("q3", zeros(cos(x), 0, 2*pi) == {pi/2, 3*pi/2})
ok("q4", sp.limit(sin(2*x)/cos(x), x, pi/2) == 2)
ok("q5", D(x + sin(x)) == 1 + cos(x) and signs(1 + cos(x), [pi - R(1, 10), pi + R(1, 10)]) == [1, 1])

print(f"\n{count} checks passed")
