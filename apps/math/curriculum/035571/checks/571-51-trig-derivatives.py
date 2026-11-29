"""Checks for lesson 571-51-trig-derivatives.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-51-trig-derivatives.py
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
ok("limit sinx/x", sp.limit(sin(x)/x, x, 0) == 1)
ok("table", round(float(sin(0.5)/0.5), 4) == 0.9589 and round(float(sin(0.1)/0.1), 4) == 0.9983 and round(float(sin(0.01)/0.01), 5) == 0.99998)
ok("degrees", round(float(sin(pi/180)), 5) == 0.01745 and sp.limit(sin(pi*x/180)/x, x, 0) == pi/180)
h = sp.symbols('h', real=True)
ok("sum to product", same(sin(x + h) - sin(x), 2*sin(h/2)*cos(x + h/2)))
ok("(sin)'", D(sin(x)) == cos(x))
ok("cos as sin", same(cos(x), sin(pi/2 - x)))
ok("(cos)'", D(cos(x)) == -sin(x))
ok("(tan)'", same(D(tan(x)), 1/cos(x)**2))
a_, b_ = sp.symbols('a b', real=True)
ok("chain sin", same(D(sin(a_*x + b_)), a_*cos(a_*x + b_)))
ok("chain cos", same(D(cos(a_*x + b_)), -a_*sin(a_*x + b_)))
ok("chain tan", sp.simplify((D(tan(a_*x + b_)) - a_/cos(a_*x + b_)**2).rewrite(sp.exp)) == 0)
ok("sin^2", same(D(sin(x)**2), sin(2*x)))
ok("cos^2", same(D(cos(x)**2), -sin(2*x)))
ok("cos^2(3x)", same(D(cos(3*x)**2), 2*cos(3*x)*(-sin(3*x))*3))
ok("x sin x", same(D(x*sin(x)), sin(x) + x*cos(x)))

# ---- examples ----
ok("ex1a", same(D(3*sin(x) - 2*cos(x) + x), 3*cos(x) + 2*sin(x) + 1))
ok("ex1b", same(D(sin(3*x)), 3*cos(3*x)))
ok("ex1c", same(D(cos(2*x - pi/4)), -2*sin(2*x - pi/4)))
ok("ex1d", same(D(tan(2*x)), 2/cos(2*x)**2))
ok("ex1e", same(D(cos(x)**3), -3*cos(x)**2*sin(x)))
ok("ex2b", same(D(sin(x)/(1 + cos(x))), 1/(1 + cos(x))))
f = sin(2*x) + cos(x)
ok("ex3 point", f.subs(x, pi/6) == sqrt(3))
ok("ex3 slope", D(f).subs(x, pi/6) == R(1, 2))
ok("ex3 tangent", same(tangent(f, pi/6), x/2 - pi/12 + sqrt(3)))
f = x + 2*cos(x)
ok("ex4 zeros", sp.solveset(D(f), x, sp.Interval(0, 2*pi)) == sp.FiniteSet(pi/6, 5*pi/6))
ok("ex4 values", f.subs(x, pi/6) == pi/6 + sqrt(3) and f.subs(x, 5*pi/6) == 5*pi/6 - sqrt(3))
f = (2*cos(x)**2 + sin(2*x))/(2*cos(x))
ok("ex5 simplify", same(f, cos(x) + sin(x)))
ok("ex5 derivative", same(D(f), cos(x) - sin(x)))
u = 2*cos(x)**2 + sin(2*x); v = 2*cos(x)
ok("ex5 u'", same(D(u), -4*cos(x)*sin(x) + 2*cos(2*x)))
ok("ex5 numerator", same(D(u)*v - u*D(v), 4*cos(x)**2*(cos(x) - sin(x))))

# ---- practice ----
ok("a1", same(D(5*sin(x)), 5*cos(x)) and same(D(cos(x) - x**2), -sin(x) - 2*x) and same(D(4*tan(x)), 4/cos(x)**2))
ok("a2", same(D(sin(5*x)), 5*cos(5*x)) and same(D(cos(x/2)), -sin(x/2)/2) and same(D(tan(3*x)), 3/cos(3*x)**2))
ok("a3", D(sin(x) + cos(x)).subs(x, pi/3) == (1 - sqrt(3))/2)
ok("a4", D(tan(x)).subs(x, pi/4) == 2)
ok("b1", same(D(x**2*cos(x)), 2*x*cos(x) - x**2*sin(x)))
ok("b2", same(D(cos(x)/sin(x)), -1/sin(x)**2))
ok("b3a", same(D(sin(x)**3), 3*sin(x)**2*cos(x)))
ok("b3b", same(D(cos(2*x)**2), -2*sin(4*x)))
f = 2*sin(x) - x
ok("b4", same(tangent(f, pi), -3*x + 2*pi))
f = sin(x) - x/2
ok("b5", sp.solveset(D(f), x, sp.Interval(0, 2*pi)) == sp.FiniteSet(pi/3, 5*pi/3))
f = sin(x)*cos(x)
ok("c1a", same(D(f), cos(2*x)))
ok("c1b", same(f, sin(2*x)/2))
ok("c1c", sp.solveset(cos(2*x), x, sp.Interval(0, pi)) == sp.FiniteSet(pi/4, 3*pi/4))
ok("c1d", same(tangent(f, 0), x))
f = a_*sin(x) + cos(2*x)
ok("c2a", sp.solve(D(f).subs(x, pi/6), a_) == [2])
f = f.subs(a_, 2)
ok("c2b factor", same(D(f), 2*cos(x)*(1 - 2*sin(x))))
ok("c2b zeros", sp.solveset(D(f), x, sp.Interval(0, pi)) == sp.FiniteSet(pi/6, pi/2, 5*pi/6))
ok("c2c", same(tangent(f, 0), 2*x + 1))

# ---- self-check ----
ok("s3", same(D(cos(4*x)), -4*sin(4*x)))
ok("s5", D(sin(x)).subs(x, pi) == -1)
ok("s6", sp.solveset(cos(x) - sin(x), x, sp.Interval(0, 2*pi)) == sp.FiniteSet(pi/4, 5*pi/4))

print(f"\n{count} checks passed")
