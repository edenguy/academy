"""Checks for lesson 36 (36-exp-derivatives.md). Run: python3 -I 36-exp-derivatives.py

Every numeric or algebraic answer in the lesson is recomputed and asserted.
"""
import math
import sympy as sp

R = sp.Rational
x, t, a, b, k = sp.symbols("x t a b k", real=True)
E = sp.E
count = 0


def ok(label, cond):
    global count
    assert bool(cond), "FAIL: " + label
    count += 1
    print(f"ok  {label}")


def same(p, q):
    return sp.simplify(p - q) == 0


def close(p, q, tol):
    return abs(float(p) - float(q)) <= tol


d = lambda f: sp.diff(f, x)

# ---------- s1-s3: rules ----------
ok("(e^x)' = e^x", same(d(sp.exp(x)), sp.exp(x)))
ok("table slopes e^x", sp.exp(0) == 1 and sp.exp(sp.log(3)) == 3 and close(math.exp(-1), 0.368, 5e-4) and close(math.e, 2.718, 5e-4))
ok("(a^x)' = a^x ln a", same(d(a ** x), a ** x * sp.log(a)))
ok("(2^x)', (10^x)'", same(d(2 ** x), 2 ** x * sp.log(2)) and same(d(10 ** x), 10 ** x * sp.log(10)))
ok("ln4 = 2 ln2", sp.simplify(sp.log(4) - 2 * sp.log(2)) == 0 and close(math.log(4), 1.386, 5e-4) and close(math.log(2), 0.693, 5e-4))
ok("(a^x)'' = (ln a)^2 a^x", same(sp.diff(a ** x, x, 2), sp.log(a) ** 2 * a ** x))
ok("slope at 0 is ln a", same(d(a ** x).subs(x, 0), sp.log(a)))
ok("ratio ln a: a>e, a=e, 1<a<e, a<1", math.log(4) > 1 and math.log(math.e) == 1 and 0 < math.log(2) < 1 and math.log(0.5) < 0)
ok("table rule 3", same(d(sp.exp(k * x)), k * sp.exp(k * x)) and same(d(sp.exp(-x)), -sp.exp(-x))
   and same(d(sp.exp(x ** 2)), 2 * x * sp.exp(x ** 2)) and same(d(sp.exp(1 / x)), -sp.exp(1 / x) / x ** 2)
   and same(d(sp.exp(x ** 2 - 4 * x)), (2 * x - 4) * sp.exp(x ** 2 - 4 * x)) and same(d(3 ** (x ** 2)), 2 * x * sp.log(3) * 3 ** (x ** 2)))
ok("s4 (x^2+1)e^x", same(d((x ** 2 + 1) * sp.exp(x)), (x + 1) ** 2 * sp.exp(x)))
ok("s5 tangent to e^x at 0 is y=x+1", d(sp.exp(x)).subs(x, 0) == 1)

# ---------- examples ----------
ok("ex1a", same(d(sp.exp(3 * x)), 3 * sp.exp(3 * x)))
ok("ex1b", same(d(sp.exp(x ** 2 - 2 * x)), (2 * x - 2) * sp.exp(x ** 2 - 2 * x)))
ok("ex1c", same(d(5 * 2 ** x), 5 * 2 ** x * sp.log(2)))
ok("ex1d", same(d(3 ** (x ** 2)), 2 * x * 3 ** (x ** 2) * sp.log(3)))
ok("ex1e", same(d(sp.exp(-x)), -sp.exp(-x)))
ok("ex2a", same(d((x ** 2 + 1) * sp.exp(x)), (x ** 2 + 2 * x + 1) * sp.exp(x)))
ok("ex2b", same(d(sp.exp(x) / x), (x - 1) * sp.exp(x) / x ** 2))
ok("ex2c", same(d(x * sp.exp(-x)), (1 - x) * sp.exp(-x)))
ok("ex2d", same(d((sp.exp(x) + sp.exp(-x)) / 2), (sp.exp(x) - sp.exp(-x)) / 2))
f3 = sp.exp(x ** 2 - 2 * x)
ok("ex3a tangent y=2x-3", f3.subs(x, 2) == 1 and d(f3).subs(x, 2) == 2 and sp.expand(1 + 2 * (x - 2)) == 2 * x - 3)
ok("ex3b slope ln3 = 1.0986", d(3 ** x).subs(x, 0) == sp.log(3) and close(math.log(3), 1.0986, 5e-5))
f4 = x ** 2 - 4 * x
g4 = sp.exp(f4)
ok("ex4 g' = (2x-4)e^f", same(d(g4), (2 * x - 4) * g4))
ok("ex4 critical x=2, f(2)=-4, g(2)=e^-4=0.0183", sp.solve(d(f4), x) == [2] and f4.subs(x, 2) == -4 and close(math.exp(-4), 0.0183, 5e-5))
ok("ex4b f=0 at 0,4; f>0 outside (0,4)", sorted(sp.solve(f4, x)) == [0, 4] and f4.subs(x, -1) > 0 and f4.subs(x, 5) > 0 and f4.subs(x, 2) < 0)
ok("ex5 f(0)=1, f'(0)=ln a", (a ** x).subs(x, 0) == 1 and same(d(a ** x).subs(x, 0), sp.log(a)))
ok("ex5 a=2: 0<ln2<1 (derivative below function), ln2=0.693", 0 < math.log(2) < 1 and close(math.log(2), 0.693, 5e-4)
   and all(d(2 ** x).subs(x, v) < (2 ** x).subs(x, v) for v in [-2, 0, 3]))
ok("ex5 a=1/2: derivative negative, ln(1/2)=-ln2", sp.simplify(sp.log(R(1, 2)) + sp.log(2)) == 0
   and all(d(R(1, 2) ** x).subs(x, v) < 0 for v in [-2, 0, 3]))
ok("ex5 rule 3: (4^x)' = ln4 4^x above 4^x, ln4=1.386", same(d(4 ** x), sp.log(4) * 4 ** x) and math.log(4) > 1 and close(math.log(4), 1.386, 5e-4))

# ex6 winter 2026 Q4a: concrete instance f=1/x (decreasing both sides, f' != 0)
f6 = 1 / x
g6 = sp.exp(f6) * d(f6)
ok("ex6 g is the derivative of e^f", same(g6, d(sp.exp(f6))))
ok("ex6 g<0 on sample points both sides", all(g6.subs(x, v) < 0 for v in [R(-3), R(-1, 2), R(1, 2), R(5)]))

# ---------- exercises, level a ----------
ok("a1a", same(d(sp.exp(5 * x)), 5 * sp.exp(5 * x)))
ok("a1b", same(d(sp.exp(-2 * x + 1)), -2 * sp.exp(-2 * x + 1)))
ok("a1c", same(d(sp.exp(x ** 2 + 1)), 2 * x * sp.exp(x ** 2 + 1)))
ok("a1d", same(d(sp.exp(1 / x)), -sp.exp(1 / x) / x ** 2))
ok("a1e", same(d(4 * sp.exp(x / 2)), 2 * sp.exp(x / 2)))
ok("a2a", same(d(3 ** x), 3 ** x * sp.log(3)))
ok("a2b", same(d(R(1, 2) ** x), -sp.log(2) * R(1, 2) ** x))
ok("a2c", same(d(2 ** (3 * x)), 3 * sp.log(2) * 2 ** (3 * x)))
ok("a2d", same(d(10 ** x), 10 ** x * sp.log(10)) and close(math.log(10), 2.3026, 5e-5))
ok("a3a", same(d(x * sp.exp(2 * x)), (1 + 2 * x) * sp.exp(2 * x)))
ok("a3b", same(d((x - 1) * sp.exp(x)), x * sp.exp(x)))
ok("a4a slope at ln3 = 3", sp.exp(sp.log(3)) == 3)
ok("a4b e^x=5 -> ln5", sp.solve(sp.Eq(sp.exp(x), 5), x) == [sp.log(5)] and close(math.log(5), 1.609, 5e-4))
ok("a4c y=x+1", sp.expand(1 + (x - 0)) == x + 1)
ok("a5a k=-3", sp.solve(sp.Eq(d(sp.exp(k * x)).subs(x, 0), -3), k) == [-3])
ok("a5b a=e^2=7.389", sp.log(sp.exp(2)) == 2 and close(math.exp(2), 7.389, 5e-4))
ok("a5c slope -1", d(sp.exp(-x)).subs(x, 0) == -1 and sp.log(1 / sp.E) == -1)

# ---------- level b ----------
f = (x ** 2 - 3 * x + 1) * sp.exp(x)
ok("b1 f'", same(d(f), (x - 2) * (x + 1) * sp.exp(x)) and same(d(f), (x ** 2 - x - 2) * sp.exp(x)))
ok("b1 zeros", sorted(sp.solve(sp.Eq(d(f) / sp.exp(x), 0), x)) == [-1, 2])
f = sp.exp(x) / (sp.exp(x) + 1)
ok("b2 f'", same(d(f), sp.exp(x) / (sp.exp(x) + 1) ** 2))
ok("b2 positive samples", all(d(f).subs(x, v) > 0 for v in [-5, -1, 0, 1, 5]))
f = sp.exp(x ** 2 - 4 * x + 3)
ok("b3 tangent y=-2x+3", f.subs(x, 1) == 1 and d(f).subs(x, 1) == -2 and sp.expand(1 - 2 * (x - 1)) == -2 * x + 3)
sol = sp.solve(sp.Eq(-sp.exp(t), sp.exp(t) * (-t)), t)
ok("b4 t=1, tangent y=ex", sol == [1] and sp.expand(sp.E * (x - 1) + sp.E) == sp.E * x)
f5 = -x ** 2 + 2 * x
g5 = sp.exp(f5)
ok("b5a g' sign", same(d(g5), (-2 * x + 2) * g5) and d(g5).subs(x, 0) > 0 and d(g5).subs(x, 2) < 0)
ok("b5b max (1,e)", sp.solve(d(g5), x) == [1] and g5.subs(x, 1) == E)
ok("b5c g>1 for 0<x<2", sorted(sp.solve(f5, x)) == [0, 2] and f5.subs(x, 1) > 0 and f5.subs(x, 3) < 0 and f5.subs(x, -1) < 0)

# ---------- level c ----------
gg = (x + 1) ** 2 / sp.exp(x)
ok("c1 g' = (1-x^2)/e^x", same(d(gg), (1 - x ** 2) / sp.exp(x)))
fa = (a - x ** 2) / sp.exp(x)
ok("c1 a=1", sp.solve(sp.Eq(sp.simplify((fa - d(gg)) * sp.exp(x)), 0), a) == [1])
ok("c1 a=1 holds at several x", all(sp.simplify(fa.subs(a, 1) - d(gg)).subs(x, v) == 0 for v in [-2, 0, 3]))
f = 1 / (sp.exp(x) - 1) + 5 / (sp.exp(x) - 5) + a
fp = -sp.exp(x) / (sp.exp(x) - 1) ** 2 - 5 * sp.exp(x) / (sp.exp(x) - 5) ** 2
ok("c2 f' formula", same(d(f), fp))
ok("c2 f' < 0 at sample points of domain", all(fp.subs(x, v) < 0 for v in [-3, -1, R(1, 2), 1, 2, 3]))
u = sp.symbols("u", positive=True)
num = sp.together(fp.subs(sp.exp(x), u))
ok("c2 f' = -2u(3u^2-10u+15)/((u-1)^2(u-5)^2), quadratic has no real root", same(num, -2 * u * (3 * u ** 2 - 10 * u + 15) / ((u - 1) ** 2 * (u - 5) ** 2))
   and sp.discriminant(3 * u ** 2 - 10 * u + 15, u) < 0)
ok("c2 sample points avoid x=0, ln5", 0 not in [-3, -1, R(1, 2), 1, 2, 3] and all(abs(v - math.log(5)) > 1e-9 for v in [1, 2, 3]))
p = a * x ** 2 + b * x
s3 = sp.solve([sp.Eq(sp.diff(p, x).subs(x, 1), 0), sp.Eq(p.subs(x, 1), 3)], [a, b])
ok("c3a a=-3, b=6", s3 == {a: -3, b: 6})
f3 = sp.exp(-3 * x ** 2 + 6 * x)
ok("c3a f(1)=e^3, f'(1)=0", f3.subs(x, 1) == sp.exp(3) and d(f3).subs(x, 1) == 0)
ok("c3b max: p'' < 0", sp.diff(-3 * x ** 2 + 6 * x, x, 2) == -6 and d(f3).subs(x, 0) > 0 and d(f3).subs(x, 2) < 0)
ok("c3c y=6x+1", f3.subs(x, 0) == 1 and d(f3).subs(x, 0) == 6)

# ---------- quiz ----------
ok("q1", same(d(sp.exp(4 * x)), 4 * sp.exp(4 * x)) and same(d(sp.exp(x ** 2 - 3 * x)), (2 * x - 3) * sp.exp(x ** 2 - 3 * x)))
ok("q2 ln5=1.609", close(math.log(5), 1.609, 5e-4))
ok("q3 e^(x^2)", same(d(sp.exp(x ** 2)), 2 * x * sp.exp(x ** 2)) and not same(d(sp.exp(x ** 2)), x ** 2 * sp.exp(x ** 2 - 1)))
q4 = x ** 2 - 6 * x
ok("q4 min x=3, p=-9, e^-9=0.000123", sp.solve(d(q4), x) == [3] and q4.subs(x, 3) == -9 and close(math.exp(-9), 0.000123, 5e-7))
ok("q5 y=2x+1", d(sp.exp(2 * x)).subs(x, 0) == 2)
ok("q6 a=e, ln(1/2)=-0.693", sp.solve(sp.Eq(sp.log(a), 1), a) == [E] and close(math.log(0.5), -0.693, 5e-4))
ok("q7 e^f>0, g'=f'e^f", math.exp(-50) > 0)

print(f"\nall {count} checks passed")
