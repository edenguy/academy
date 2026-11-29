"""Checks for lesson 37 (37-log-derivatives.md). Run: python3 -I 37-log-derivatives.py

Every numeric or algebraic answer in the lesson is recomputed and asserted.
"""
import math
import sympy as sp

R = sp.Rational
x = sp.Symbol("x", real=True)
a, n = sp.symbols("a n", positive=True)
E = sp.E
L = sp.log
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

# ---------- s1: (ln x)' = 1/x ----------
ok("(ln x)' = 1/x", same(d(L(x)), 1 / x))
# inverse relation: e^(ln x) = x, chain rule gives e^(ln x) * (ln x)' = 1
ok("derivation via inverse", same(d(sp.exp(L(x))), 1) and same(x * (1 / x), 1))
# reflected points: (0,1)<->(1,0) slopes 1 and 1; (1,e)<->(e,1) slopes e and 1/e; (ln2,2)<->(2,ln2)
ok("reciprocal slopes at mirror points",
   d(sp.exp(x)).subs(x, 1) == E and d(L(x)).subs(x, E) == 1 / E
   and same(d(sp.exp(x)).subs(x, L(2)), 2) and same(d(L(x)).subs(x, 2), R(1, 2)))
# mirror of e^x at (a, e^a) is (e^a, a): slopes multiply to 1
ok("slope product 1", same(d(sp.exp(x)).subs(x, a) * d(L(x)).subs(x, sp.exp(a)), 1))

# ---------- s2: ln f ----------
f = sp.Function("f")
ok("(ln f)' = f'/f", same(d(L(f(x))), d(f(x)) / f(x)))
ok("ln(x^2) derivative 2/x", same(d(L(x ** 2)), 2 / x) and same(d(2 * L(x)), 2 / x))
ok("ln|x| at x<0: derivative 1/x", same(d(L(-x)), 1 / x))
# s3: log base a
ok("(log_a x)' = 1/(x ln a)", same(d(L(x) / L(a)), 1 / (x * L(a))))
ok("log_a x = ln x/ln a numeric", close(math.log(5, 2), math.log(5) / math.log(2), 1e-12))
ok("(log_2 x)' at 4", same(d(L(x) / L(2)).subs(x, 4), 1 / (4 * L(2))) and close(1 / (4 * math.log(2)), 0.3607, 5e-5))

# ---------- examples ----------
ok("e1a ln5x", same(d(L(5 * x)), 1 / x))
ok("e1b ln(x^2+1)", same(d(L(x ** 2 + 1)), 2 * x / (x ** 2 + 1)))
ok("e1c ln(4-x^2)", same(d(L(4 - x ** 2)), -2 * x / (4 - x ** 2)))
ok("e1c domain |x|<2", all((4 - t ** 2 > 0) == (abs(t) < 2) for t in [-3, -2, -1, 0, 1, 2, 3]))
ok("e1d log2 x", same(d(L(x) / L(2)), 1 / (x * L(2))))
ok("e1e log3(2x+1)", same(d(L(2 * x + 1) / L(3)), 2 / ((2 * x + 1) * L(3))))
ok("e2a x ln x", same(d(x * L(x)), L(x) + 1))
ok("e2b ln x / x", same(d(L(x) / x), (1 - L(x)) / x ** 2))
ok("e2c x^2(ln x - 1/2)", same(d(x ** 2 * (L(x) - R(1, 2))), 2 * x * L(x)))
fe = x * L(x)
ok("e3 tangent x ln x at e: y=2x-e", fe.subs(x, E) == E and same(d(fe).subs(x, E), 2)
   and same(2 * x - E, d(fe).subs(x, E) * (x - E) + fe.subs(x, E)))
g4 = L(x ** 2 - 4 * x + 5)
ok("e4 disc<0", 16 - 20 < 0 and sp.expand(x ** 2 - 4 * x + 5 - ((x - 2) ** 2 + 1)) == 0)
ok("e4 g'", same(d(g4), (2 * x - 4) / (x ** 2 - 4 * x + 5)) and sp.solve(d(g4), x) == [2] and g4.subs(x, 2) == 0)
ok("e4 g(0)=ln5, g(4)=ln5", same(g4.subs(x, 0), L(5)) and same(g4.subs(x, 4), L(5)))

# e5 Bagrut summer 2026 A Q4 b
f5 = x ** n * (3 - L(x))
ok("e5 f'(1)=3n-1", same(d(f5).subs(x, 1), 3 * n - 1))
ok("e5 n=1", sp.solve(sp.Eq(3 * n - 1, 2), n) == [1])
ok("e5 check n=1: f=x(3-ln x), f'(1)=2", d(x * (3 - L(x))).subs(x, 1) == 2)

# e6 Bagrut winter 2025 Q4 c(2)
fw = sp.exp(x) - 1 / (1 - sp.exp(x))
gw = -x + L(sp.exp(x) - 1)
ok("e6 g' = 1/(e^x-1)", same(d(gw), 1 / (sp.exp(x) - 1)))
ok("e6 g' = f - e^x", same(d(gw), fw - sp.exp(x)))
ok("e6 domain of g: e^x>1 iff x>0", all((math.exp(t) - 1 > 0) == (t > 0) for t in [-2, -0.5, 0.5, 2]))

# ---------- level a ----------
ok("a1a", same(d(L(7 * x)), 1 / x))
ok("a1b", same(d(L(x ** 2 + 3)), 2 * x / (x ** 2 + 3)))
ok("a1c", same(d(L(1 - 2 * x)), -2 / (1 - 2 * x)) and same(-2 / (1 - 2 * x), 2 / (2 * x - 1)))
ok("a1c domain x<1/2", all((1 - 2 * t > 0) == (t < 0.5) for t in [-1, 0, 0.4, 0.5, 1]))
ok("a1d", same(d(5 * L(x) - x ** 2), 5 / x - 2 * x))
ok("a1e ln(-x): 1/x, domain x<0, negative there", same(d(L(-x)), 1 / x)
   and all((-v > 0) == (v < 0) for v in [-2, -1, 1, 2]) and all(d(L(-x)).subs(x, v) < 0 for v in [-3, -1, R(-1, 2)]))
ok("a2a", same(d(L(x) / L(5)), 1 / (x * L(5))))
ok("a2b", same(d(L(3 * x - 1) / L(2)), 3 / ((3 * x - 1) * L(2))))
ok("a2c log_{1/2}", same(d(L(x) / L(R(1, 2))), -1 / (x * L(2))))
ok("a2d lg(x+1)", same(d(L(x + 1) / L(10)), 1 / ((x + 1) * L(10))))
dom = lambda e, ts: [t for t in ts if e(t) > 0]
ts = [-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6]
ok("a3a x^2-9>0", dom(lambda t: t * t - 9, ts) == [-5, -4, 4, 5, 6])
ok("a3b 6-2x>0", dom(lambda t: 6 - 2 * t, ts) == [t for t in ts if t < 3])
ok("a3c x^2+1>0 always", len(dom(lambda t: t * t + 1, ts)) == len(ts))
ok("a3d x(x-4)>0", dom(lambda t: t * (t - 4), ts) == [-5, -4, -3, -2, -1, 5, 6])
ok("a4 slopes", [d(L(x)).subs(x, t) for t in (1, 2, R(1, 2), E)] == [1, R(1, 2), 2, 1 / E])
ok("a4 slope 5 at x=1/5, y=-ln5", sp.solve(sp.Eq(1 / x, 5), x) == [R(1, 5)] and same(L(R(1, 5)), -L(5)))
fa5 = L(x ** 2 + 1)
ok("a5 f'", same(d(fa5), 2 * x / (x ** 2 + 1)) and sp.solve(d(fa5), x) == [0] and fa5.subs(x, 0) == 0)
ok("a5 sign of f' = sign x", all((d(fa5).subs(x, t) > 0) == (t > 0) for t in [-3, -1, 1, 3]))

# ---------- level b ----------
ok("b1a", same(d(x ** 2 * L(x)), 2 * x * L(x) + x))
ok("b1b", same(d(L(x) / x ** 2), (1 - 2 * L(x)) / x ** 3))
ok("b1c", same(d(x * L(x) - x), L(x)))
ok("b1d", same(d((x + 1) * L(x)), L(x) + (x + 1) / x))
ok("b2a ln ln x", same(d(L(L(x))), 1 / (x * L(x))))
ok("b2a domain x>1", all((math.log(t) > 0) == (t > 1) for t in [0.5, 1, 1.5, 3]))
ok("b2b", same(d(L(sp.exp(x) + 1)), sp.exp(x) / (sp.exp(x) + 1)))
ok("b2c", same(d(L(x ** 2 - 4 * x + 5)), (2 * x - 4) / (x ** 2 - 4 * x + 5)))
ok("b2d", same(d(L(x) ** 2), 2 * L(x) / x))
ok("b2d ln^2 vs ln x^2", not same(L(x) ** 2, L(x ** 2)))
fb3 = L(2 * x - 1)
ok("b3a tangent at 1: y=2x-2", fb3.subs(x, 1) == 0 and d(fb3).subs(x, 1) == 2)
ok("b3b slope 2/3 at x=2, f=ln3", sp.solve(sp.Eq(2 / (2 * x - 1), R(2, 3)), x) == [2] and same(fb3.subs(x, 2), L(3)))
fb4 = a * L(x) + x ** 2
ok("b4 a=3", sp.solve(sp.Eq(d(fb4).subs(x, 1), 5), a) == [3])
fb4c = 3 * L(x) + x ** 2
ok("b4 tangent y=5x-4", fb4c.subs(x, 1) == 1 and d(fb4c).subs(x, 1) == 5 and 5 * 1 - 4 == 1)
fb5 = L(x ** 2 - 5 * x + 6)
ok("b5 domain", dom(lambda t: t * t - 5 * t + 6, [R(k, 2) for k in range(-2, 14)]) ==
   [R(k, 2) for k in range(-2, 14) if R(k, 2) < 2 or R(k, 2) > 3])
ok("b5 f'", same(d(fb5), (2 * x - 5) / (x ** 2 - 5 * x + 6)))
ok("b5 zero 5/2 outside domain", R(5, 2) ** 2 - 5 * R(5, 2) + 6 == R(-1, 4) and sp.solve(2 * x - 5, x) == [R(5, 2)])
ok("b5 signs", d(fb5).subs(x, 1) < 0 and d(fb5).subs(x, 4) > 0)

# b6: inverse-function link
tt = sp.Symbol("t", real=True)
ok("b6a A(ln3,3) on e^x, A'(3,ln3) on ln x, slopes 3 and 1/3",
   same(sp.exp(L(3)), 3) and same(d(sp.exp(x)).subs(x, L(3)), 3) and d(L(x)).subs(x, 3) == R(1, 3))
ok("b6b tangents y=x+1 and y=x-1",
   same(d(sp.exp(x)).subs(x, 0) * (x - 0) + 1, x + 1) and same(d(L(x)).subs(x, 1) * (x - 1) + 0, x - 1))
yy = sp.Symbol("y", real=True)
ok("b6b swap x,y in y=x+1 gives y=x-1", sp.solve(sp.Eq(x, yy + 1), yy) == [x - 1])
ok("b6c slopes of 2^x and log_2 x multiply to 1",
   same(d(2 ** x).subs(x, tt), 2 ** tt * L(2)) and same(d(L(x) / L(2)).subs(x, 2 ** tt), 1 / (2 ** tt * L(2)))
   and same(d(2 ** x).subs(x, tt) * d(L(x) / L(2)).subs(x, 2 ** tt), 1))

# ---------- level c ----------
f1 = 4 * sp.exp(x) - x + 9 * L(4 - sp.exp(x))
ok("c1 f' formula", same(d(f1), -4 * (sp.exp(x) - 1) ** 2 / (4 - sp.exp(x))))
ok("c1 numerator", sp.expand((4 * sp.exp(x) - 1) * (4 - sp.exp(x)) - 9 * sp.exp(x) + 4 * (sp.exp(x) - 1) ** 2) == 0)
ok("c1 domain x<ln4, 0 inside", 0 < math.log(4) and close(math.log(4), 1.386, 5e-4))
ok("c1 f'=0 at x=0", sp.solve(sp.Eq(sp.exp(x), 1), x) == [0] and d(f1).subs(x, 0) == 0)
ok("c1 f(0)=4+9ln3", same(f1.subs(x, 0), 4 + 9 * L(3)) and close(4 + 9 * math.log(3), 13.8875, 5e-4))
ok("c1 f' <= 0", all(d(f1).subs(x, t) <= 0 for t in [-3, -1, 0, 0.5, 1.3]))
fc2 = L(x) / x
ok("c2a f'", same(d(fc2), (1 - L(x)) / x ** 2))
ok("c2b x=e, y=1/e", sp.solve(sp.Eq(1 - L(x), 0), x) == [E] and fc2.subs(x, E) == 1 / E)
ok("c2c tangent at 1: y=x-1", fc2.subs(x, 1) == 0 and d(fc2).subs(x, 1) == 1)
ok("c2d f'<0 iff x>e", all((d(fc2).subs(x, t) < 0) == (t > math.e) for t in [0.5, 1, 2, 2.7, 3, 10]))
gc3 = L(sp.exp(x) + sp.exp(-x))
ok("c3a g'", same(d(gc3), (sp.exp(x) - sp.exp(-x)) / (sp.exp(x) + sp.exp(-x))))
ok("c3a form 1-2/(e^2x+1)", same(d(gc3), 1 - 2 / (sp.exp(2 * x) + 1)))
ok("c3b g(0)=ln2, g'(0)=0", same(gc3.subs(x, 0), L(2)) and d(gc3).subs(x, 0) == 0)
ok("c3c sign g' = sign x", all((d(gc3).subs(x, t) > 0) == (t > 0) for t in [-2, -0.5, 0.5, 2]))
ok("c3 e^x+e^-x>0", all(math.exp(t) + math.exp(-t) > 0 for t in [-5, 0, 5]))

# ---------- quiz ----------
ok("q1 1/4", d(L(x)).subs(x, 4) == R(1, 4))
ok("q2 5-x>0 iff x<5", all((5 - t > 0) == (t < 5) for t in [3, 5, 7]))
ok("q4 log_3 slope at 1", same(d(L(x) / L(3)).subs(x, 1), 1 / L(3)) and close(1 / math.log(3), 0.9102, 5e-5))
ok("q5 ln(x^2-1)' >0 for x>1", all(d(L(x ** 2 - 1)).subs(x, t) > 0 for t in [1.5, 2, 10]))
ok("q6 ln(x^3)", same(d(L(x ** 3)), 3 / x))
ok("q7 (x ln x)'(1)=1", d(x * L(x)).subs(x, 1) == 1)
ok("q8 d ln5 = 0", d(L(5) + 0 * x) == 0)

print(f"\nall {count} checks passed")
