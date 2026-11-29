"""Checks for lesson 571-50-trig-functions-period.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-50-trig-functions-period.py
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
b_ = sp.symbols('b', positive=True)
ok("period sin(bx)", same(sin(b_*(x + 2*pi/b_)), sin(b_*x)))
ok("period tan(bx)", same(tan(b_*(x + pi/b_)), tan(b_*x)))
ok("shift c/b", same(sin(2*x - pi/3), sin(2*(x - pi/6))))
ok("sin(pi-x)", same(sin(pi - x), sin(x)))
ok("sin^2 period pi", same(sin(x + pi)**2, sin(x)**2))

# ---- examples ----
f = 3*sin(x) + 1
ok("ex1 max", f.subs(x, pi/2) == 4 and f.subs(x, 3*pi/2) == -2)
f = cos(2*x)
ok("ex2 zeros", f.subs(x, pi/4) == 0 and f.subs(x, 3*pi/4) == 0)
ok("ex2 ext", f.subs(x, 0) == 1 and f.subs(x, pi) == 1 and f.subs(x, pi/2) == -1)
ok("ex2 period", same(f.subs(x, x + pi), f))
f = 2*sin(2*x - pi/3)
ok("ex3 max", f.subs(x, 5*pi/12) == 2)
ok("ex3 min", f.subs(x, 11*pi/12) == -2)
ok("ex3 zeros", f.subs(x, pi/6) == 0 and f.subs(x, 2*pi/3) == 0)
ok("ex3 crit", D(f).subs(x, 5*pi/12) == 0 and D(f).subs(x, 11*pi/12) == 0)
ok("ex3 shift", pi/4 + pi/6 == 5*pi/12)
f = 2*cos(2*x) + 3
ok("ex4", f.subs(x, 0) == 5 and f.subs(x, pi/2) == 1 and f.subs(x, pi) == 5)
f = sin(x)**2 - cos(x)**2 - 1
ok("ex5 even", same(f.subs(x, -x), f))
ok("ex5 form1", same(f, -2*cos(x)**2))
ok("ex5 form2", same(f, -cos(2*x) - 1))
ok("ex5 x-int", f.subs(x, pi/2) == 0 and f.subs(x, -pi/2) == 0)
ok("ex5 y-int", f.subs(x, 0) == -2)
ok("ex5 min", f.subs(x, pi) == -2 and f.subs(x, -pi) == -2)
ok("ex5 zeros in domain", sp.solveset(cos(x), x, sp.Interval(-pi, pi)) == sp.FiniteSet(-pi/2, pi/2))
g = f.subs(x, 2*x)
ok("ex5 g max", g.subs(x, pi/4) == 0 and g.subs(x, -pi/4) == 0)
ok("ex5 g min", g.subs(x, 0) == -2 and g.subs(x, pi/2) == -2 and g.subs(x, -pi/2) == -2)
ok("ex5 g crit", all(sp.simplify(D(g).subs(x, v)) == 0 for v in [-pi/4, 0, pi/4]))
ok("ex5 g'' signs", sp.simplify(D(D(g)).subs(x, 0)) > 0 and sp.simplify(D(D(g)).subs(x, pi/4)) < 0)

# ---- practice ----
ok("a1", same(sin(3*(x + 2*pi/3)), sin(3*x)) and same(cos((x + 4*pi)/2), cos(x/2)) and same(tan(4*(x + pi/4)), tan(4*x)))
ok("a2", 5 - 2*1 == 3 and 5 - 2*(-1) == 7)
ok("a3a", same((cos(x) + 1).subs(x, -x), cos(x) + 1))
ok("a3b", same((sin(x)*cos(x)).subs(x, -x), -sin(x)*cos(x)))
h = sin(x) + 1
ok("a3c", h.subs(x, pi/2) == 2 and h.subs(x, -pi/2) == 0)
ok("a4", sin(2*pi/4) == 1 and sin(2*5*pi/4) == 1)
f = 4*cos(x - pi/3) - 1
ok("b1", f.subs(x, pi/3) == 3 and f.subs(x, 4*pi/3) == -5 and f.subs(x, 0) == 1)
f = sin(3*x)
ok("b2 zeros", all(f.subs(x, v) == 0 for v in [0, pi/3, 2*pi/3, pi]))
ok("b2 ext", f.subs(x, pi/6) == 1 and f.subs(x, 5*pi/6) == 1 and f.subs(x, pi/2) == -1)
A_, d_ = sp.symbols('A d')
ok("b3", sp.solve([d_ + A_ - 7, d_ - A_ + 1], [A_, d_]) == {A_: 4, d_: 3} and 2*pi/4 == pi/2)
f = sin(x)**2
ok("b4", f.subs(x, 0) == 0 and f.subs(x, pi/2) == 1)
sol = sp.solveset(2*sin(2*x) - 1, x, sp.Interval(0, 2*pi))
ok("b5", sol == sp.FiniteSet(pi/12, 5*pi/12, 13*pi/12, 17*pi/12))
bb = sp.symbols('bb', positive=True)
f = (1 + cos(x))*(-1 + bb*cos(x))
ok("c1 even", same(f.subs(x, -x), f))
ok("c1 zeros", f.subs(x, pi) == 0 and f.subs(x, -pi) == 0)
ok("c1 none", sp.solveset(cos(x) - 2, x, sp.Interval(-pi, pi)) == sp.EmptySet)
f = 2*cos(3*x) - 1
ok("c2 period", same(f.subs(x, x + 2*pi/3), f))
ok("c2 zeros", sp.solveset(f, x, sp.Interval(0, pi)) == sp.FiniteSet(pi/9, 5*pi/9, 7*pi/9))
ok("c2 ext", f.subs(x, 0) == 1 and f.subs(x, 2*pi/3) == 1 and f.subs(x, pi/3) == -3 and f.subs(x, pi) == -3)
ok("c2 e", sp.solveset(f - 1, x, sp.Interval(0, pi)) == sp.FiniteSet(0, 2*pi/3))

# ---- example 6 and exercise b6: given periodic models (map item 5.5.7) ----
h = 11 - 10*cos(pi*t/4)
ok("ex6 period", same(h.subs(t, t + 8), h) and 2*pi/(pi/4) == 8)
ok("ex6 range", h.subs(t, 0) == 1 and h.subs(t, 4) == 21 and h.subs(t, 8) == 1)
ok("ex6 h=16", sp.solveset(h - 16, t, sp.Interval(0, 8)) == sp.FiniteSet(sp.Rational(8, 3), sp.Rational(16, 3)))
ok("ex6 duration", sp.Rational(16, 3) - sp.Rational(8, 3) == sp.Rational(8, 3) and sp.Rational(8, 3)*60 == 160)
h = 3 + 2*sin(pi*t/6)
ok("b6 period", same(h.subs(t, t + 12), h))
ok("b6 ext", h.subs(t, 3) == 5 and h.subs(t, 9) == 1)
ok("b6 h=4", sp.solveset(h - 4, t, sp.Interval(0, 12)) == sp.FiniteSet(1, 5))
ok("b6 above", sp.solveset(h >= 4, t, sp.Interval(0, 12)) == sp.Interval(1, 5))

# ---- self-check ----
ok("s1", same(cos(4*(x + pi/2)), cos(4*x)))
ok("s2", 2*(-1) - 3 == -5 and 2*1 - 3 == -1)
ok("s3", same(sin(2*x + pi/2), sin(2*(x + pi/4))))
f = 3*cos(x) + 1
ok("s6", f.subs(x, 0) == 4 and f.subs(x, pi) == -2)

print(f"\n{count} checks passed")
