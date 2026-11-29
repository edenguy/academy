"""Checks for lesson 571-53-extremum-polynomial.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-53-extremum-polynomial.py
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

def rr(p, v=t):
    return set(sp.real_roots(sp.Poly(sp.expand(p), v)))


# ---- explanation ----
a_, b_, c_ = sp.symbols('a_ b_ c_', real=True, nonzero=True)
ok("vertex", sp.solve(D(a_*x**2 + b_*x + c_), x) == [-b_/(2*a_)])

# ---- examples ----
S = 2*t*(12 - t**2)
ok("ex1 S", sp.expand(S) == 24*t - 2*t**3)
ok("ex1 S'", D(S, t) == 24 - 6*t**2 and rr(D(S, t)) == {-2, 2})
ok("ex1 S''", sp.diff(S, t, 2) == -12*t and sp.diff(S, t, 2).subs(t, 2) == -24)
ok("ex1 value", S.subs(t, 2) == 32 and (12 - t**2).subs(t, 2) == 8)

ok("ex2 intersections", set(sp.solve(x**2 - x - 2, x)) == {-1, 2})
d = (t + 2) - t**2
ok("ex2 vertex", sp.solve(D(d, t), t) == [R(1, 2)] and d.subs(t, R(1, 2)) == R(9, 4))

f = x**2 - 9*x + 24
ok("ex3 f>0", sp.discriminant(f, x) == 81 - 96)
S = sp.expand(t*f.subs(x, t))
ok("ex3 S", S == t**3 - 9*t**2 + 24*t)
ok("ex3 S'", sp.expand(D(S, t) - 3*(t - 2)*(t - 4)) == 0)
ok("ex3 table", [S.subs(t, v) for v in [1, 2, 4, 6]] == [16, 20, 16, 36])

Dd = (t - 3)**2 + t**4
ok("ex4 D", sp.expand(Dd) == t**4 + t**2 - 6*t + 9)
ok("ex4 D'", sp.expand(D(Dd, t) - 2*(t - 1)*(2*t**2 + 2*t + 3)) == 0)
ok("ex4 factor", sp.discriminant(2*t**2 + 2*t + 3, t) == 4 - 24 and rr(D(Dd, t)) == {1})
ok("ex4 value", Dd.subs(t, 1) == 5 and signs(D(Dd, t), [0, 2], t) == [-1, 1])

# bagrut 2022-8 Q8
f = x**3 + 4*x**2
tan_line = sp.expand(f.subs(x, t) + D(f).subs(x, t)*(x - t))
ok("ex5 tangent", sp.expand(tan_line - ((3*t**2 + 8*t)*x - 2*t**3 - 4*t**2)) == 0)
yC = tan_line.subs(x, 0)
ok("ex5 yC", sp.expand(yC + 2*t**2*(t + 2)) == 0)
ok("ex5 domain", sp.solve_univariate_inequality(yC < 0, t, relational=False).intersect(sp.Interval.open(-4, 0)) == sp.Interval.open(-2, 0))
ok("ex5 B quadrant", sp.solveset(f.subs(x, t) > 0, t, sp.Interval.open(-oo, 0)) == sp.Interval.open(-4, 0))
S = sp.expand(R(1, 2)*(-yC)*(-t))
ok("ex5 S", S == -t**4 - 2*t**3)
ok("ex5 S'", sp.expand(D(S, t) + 2*t**2*(2*t + 3)) == 0)
ok("ex5 signs", signs(D(S, t), [-R(7, 4), -1], t) == [1, -1])
ok("ex5 max", S.subs(t, -R(3, 2)) == R(27, 16))

# ---- practice ----
ok("a1", sp.solve(D(x*(10 - x)), x) == [5] and (x*(10 - x)).subs(x, 5) == 25)
d = t**2 - 2*t + 3
ok("a2", sp.discriminant(d, t) == 4 - 12 and sp.solve(D(d, t), t) == [1] and d.subs(t, 1) == 2)
S = t*(6 - 2*t)
ok("a3", sp.solve(D(S, t), t) == [R(3, 2)] and S.subs(t, R(3, 2)) == R(9, 2) and sp.diff(S, t, 2) == -4)
S = t**3 - 12*t + 20
ok("a4", rr(D(S, t)) == {-2, 2} and [S.subs(t, v) for v in [0, 2, 3]] == [20, 4, 11])

S = t*(9 - t**2)
ok("b1", rr(D(S, t)) == {-sqrt(3), sqrt(3)} and sp.simplify(S.subs(t, sqrt(3)) - 6*sqrt(3)) == 0 and round(float(6*sqrt(3)), 2) == 10.39)
S = R(1, 2)*t*(6*t - t**2)
ok("b2 S'", sp.expand(D(S, t) - R(3, 2)*t*(4 - t)) == 0)
ok("b2", signs(D(S, t), [3, 5], t) == [1, -1] and S.subs(t, 4) == 16)
Dd = t**2 + (t**2/2 - 3)**2
ok("b3 D", sp.expand(Dd) == t**4/4 - 2*t**2 + 9)
ok("b3 D'", rr(D(Dd, t)) == {-2, 0, 2})
ok("b3 signs", signs(D(Dd, t), [-3, -1, 1, 3], t) == [-1, 1, -1, 1])
ok("b3 values", Dd.subs(t, 2) == 5 and Dd.subs(t, 0) == 9)
tl = tangent(x**2, t)
ok("b4 tangent", sp.expand(tl - (2*t*x - t**2)) == 0 and sp.solve(tl, x) == [t/2] and sp.expand(tl.subs(x, 3) - t*(6 - t)) == 0)
S = R(1, 2)*(3 - t/2)*t*(6 - t)
ok("b4 S", sp.expand(S - t*(6 - t)**2/4) == 0)
ok("b4 S'", sp.expand(D(S, t) - R(3, 4)*(t - 2)*(t - 6)) == 0)
ok("b4 values", D(S, t).subs(t, 1) == R(15, 4) and D(S, t).subs(t, 3) == -R(9, 4) and S.subs(t, 2) == 8 and S.subs(t, 3) == R(27, 4))

# c1: bagrut 2026-8 Q8
b = sp.symbols('b', positive=True)
xB = sp.solve(sp.Eq(3*x + b, (4*t - 2)**3), x)[0]
ok("c1 xB", sp.expand(xB - ((4*t - 2)**3 - b)/3) == 0)
L = t - xB
ok("c1 L'", sp.expand(D(L, t) - (1 - 4*(4*t - 2)**2)) == 0)
ok("c1 zeros", rr(D(L, t)) == {R(3, 8), R(5, 8)})
ok("c1 signs", signs(D(L, t), [R(1, 10), R(1, 2), R(13, 20)], t) == [-1, 1, -1])
vals = [sp.expand(L - b/3).subs(t, v) for v in [0, R(3, 8), R(5, 8), R(7, 10)]]
ok("c1 values", vals[:3] == [R(8, 3), R(5, 12), R(7, 12)] and round(float(vals[3]), 3) == 0.529)
ok("c1 approx", round(8/3, 3) == 2.667 and round(5/12, 3) == 0.417 and round(7/12, 3) == 0.583)
ok("c1 min max", min(vals) == vals[1] and max(vals) == vals[0])
ok("c1 A right of B", min(vals) > 0)

# c2: bagrut 2026-1 Q8
k = sp.symbols('k', positive=True)
f = k*x**3 - 3*x**2 + 8*k*x
ok("c2 f''", sp.expand(sp.diff(f, x, 2) - (6*k*x - 6)) == 0 and sp.solve(sp.diff(f, x, 2), x) == [1/k])
yA = sp.simplify(f.subs(x, 1/k))
ok("c2 yA", sp.simplify(yA - (8 - 2/k**2)) == 0)
ok("c2 k range", sp.solveset(8 - 2/k**2 > 0, k, sp.Interval.open(0, oo)) == sp.Interval.open(R(1, 2), oo))
u = sp.symbols('u', positive=True)
Su = sp.expand((8 - 2*u)**2 + u)
ok("c2 S(u)", Su == 4*u**2 - 31*u + 64)
ok("c2 vertex", sp.solve(D(Su, u), u) == [R(31, 8)] and R(31, 8) < 4)
Sk = (8 - 2/k**2)**2 + 1/k**2
kk = sp.solve(D(Sk, k), k)
ok("c2 k", len(kk) == 1 and sp.simplify(kk[0] - sqrt(R(8, 31))) == 0 and round(float(kk[0]), 3) == 0.508)
ok("c2 min", signs(D(Sk, k), [R(501, 1000), R(6, 10)], k) == [-1, 1])

# ---- self-check ----
ok("q2", sp.expand(t**2 + 1 - (-t)) == t**2 + t + 1 and sp.discriminant(t**2 + t + 1, t) < 0)

print(f"\n{count} checks passed")
