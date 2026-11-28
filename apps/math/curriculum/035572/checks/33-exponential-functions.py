"""Checks for lesson 33 (33-exponential-functions.md). Run: python3 -I 33-exponential-functions.py

Every numeric or algebraic answer in the lesson is recomputed and asserted.
Given lg values are the ones printed in the lesson, and are checked against math.log10.
"""
import math
import sympy as sp

R = sp.Rational
lg = math.log10
x, t, m = sp.symbols("x t m", real=True)
count = 0


def ok(label, cond):
    global count
    assert bool(cond), "FAIL: " + label
    count += 1
    print(f"ok  {label}")


def close(p, q, tol):
    return abs(float(p) - float(q)) <= tol


ok("given lg2, lg3, lg5", close(lg(2), 0.30103, 6e-6) and close(lg(3), 0.47712, 6e-6) and close(lg(5), 0.69897, 6e-6))

# ---------- explanation ----------
ok("s1 table 2^x and (1/2)^x", [R(2) ** n for n in range(-3, 4)] == [R(1, 8), R(1, 4), R(1, 2), 1, 2, 4, 8]
   and [R(1, 2) ** n for n in range(-3, 4)] == [8, 4, 2, 1, R(1, 2), R(1, 4), R(1, 8)])
ok("s2 monotone identity a^x2 - a^x1 = a^x1 (a^d - 1)", sp.simplify(sp.Symbol("a") ** (x + t) - sp.Symbol("a") ** x - sp.Symbol("a") ** x * (sp.Symbol("a") ** t - 1)) == 0)
ok("s2 2^x < 0.001 iff x < log2(0.001) = -9.97", close(math.log2(0.001), -9.9658, 1e-3))
ok("s2 a^(x+1)-a^x = a^x (a-1)", all(R(3) ** (n + 1) - R(3) ** n == R(3) ** n * 2 for n in range(-3, 4)))
ok("s3 (1/a)^x = a^-x", all(R(1, 3) ** n == R(3) ** (-n) for n in range(-4, 5)))
ok("s3 f(x) f(-x) = 1", all(R(5, 2) ** n * R(5, 2) ** (-n) == 1 for n in range(-4, 5)))
ok("s4 0<a<b: sign of (b/a)^x - 1", all((R(3, 2) ** n > 1) == (n > 0) for n in [-3, -1, 1, 2]))
ok("s4 (1/3)^2 < (1/2)^2", R(1, 9) < R(1, 4))
ok("s4 4^x = 2^(2x), 8^x = 2^(3x), 2^(x/2) = sqrt2^x", R(4) ** 3 == R(2) ** 6 and R(8) ** 2 == R(2) ** 6 and close(2 ** 1.5, math.sqrt(2) ** 3, 1e-12))
ok("s5 2^(x+3) = 8*2^x", all(R(2) ** (n + 3) == 8 * R(2) ** n for n in range(-5, 6)))
ok("s5 c a^x = a^(x+log_a c) numeric", close(5 * 3.0 ** 2, 3.0 ** (2 + math.log(5, 3)), 1e-9))

# ---------- examples ----------
ok("e1 3^x table", [R(3) ** n for n in range(-2, 3)] == [R(1, 9), R(1, 3), 1, 3, 9])
ok("e1 (1/2)^x = 2^-x table", [R(1, 2) ** n for n in range(-2, 3)] == [4, 2, 1, R(1, 2), R(1, 4)])
ok("e2 x=2 values and order", sorted([("2", R(4)), ("3", R(9)), ("h", R(1, 4)), ("t", R(1, 9))], key=lambda p: p[1])[0][0] == "t"
   and R(1, 9) < R(1, 4) < 4 < 9)
ok("e2 x=-2 values and order", R(1, 9) < R(1, 4) < 4 < 9 and R(3) ** -2 == R(1, 9) and R(2) ** -2 == R(1, 4) and R(1, 2) ** -2 == 4 and R(1, 3) ** -2 == 9)
ok("e2 3^x/(1/2)^x = 6^x", all(R(3) ** n / R(1, 2) ** n == R(6) ** n for n in range(-3, 4)))
ok("e3a a=3/2, f(-1)=2/3", R(3, 2) ** 3 == R(27, 8) and R(3, 2) ** -1 == R(2, 3))
ok("e3b a=2/5, f(-1)=5/2", R(2, 5) ** -2 == R(25, 4) and R(2, 5) ** -1 == R(5, 2))
ok("e3c a=16, f(-1)=1/16, f(1/2)=4", sp.sqrt(16) == 4 and R(16) ** -1 == R(1, 16))

# example 4 (appendix 2 example 11)
a_ = sp.Symbol("a", positive=True)
f1 = lambda xv, av: 3 * (1 / av) ** xv
f2 = lambda xv, av: av ** xv
f3 = lambda xv, av: av ** (-xv) + 2
ok("e4 values at x=0: 3, 1, 3", f1(0, 3) == 3 and f2(0, 3) == 1 and f3(0, 3) == 3)
ok("e4 a=3 from vertex (2,1/3)", sp.solve(sp.Eq(3 / a_ ** 2, R(1, 3)), a_) == [3])
ok("e4 left vertex: 3^x = 1/3 -> x=-1, width 3, area 1", R(3) ** -1 == R(1, 3) and (2 - (-1)) * R(1, 3) == 1)
ok("e4 (3) is above its asymptote y=2", all(f3(n, 3) > 2 for n in range(-5, 6)))

# example 5
h = lambda xv: 3 * R(2) ** (-xv) - 6
k = lambda xv: -R(2) ** (xv - 1) + 4
ok("e5 h(0)=-3, h(-1)=0", h(0) == -3 and h(-1) == 0)
ok("e5 h > -6 and decreasing", all(h(n) > -6 for n in range(-5, 6)) and all(h(n + 1) < h(n) for n in range(-5, 5)))
ok("e5 k(0)=7/2, k(3)=0", k(0) == R(7, 2) and k(3) == 0)
ok("e5 k < 4 and decreasing", all(k(n) < 4 for n in range(-5, 6)) and all(k(n + 1) < k(n) for n in range(-5, 5)))

# example 6
ok("e6a 2^1+1=3, unique", sp.solve(sp.Eq(2 ** x + x, 3), x) == [1] and all((R(2) ** n + n > 3) == (n > 1) for n in range(-4, 6)))
G = lambda xv: R(1, 2) ** xv - (xv + 3)
ok("e6b (1/2)^-1 = 2 = -1+3, G>0 iff x<-1", G(-1) == 0 and all((G(n) > 0) == (n < -1) for n in range(-6, 6)))

# ---------- exercises ----------
ok("a1 (sqrt2)>1, 0.3<1, 2^-x=(1/2)^x, (1/3)^-x=3^x", math.sqrt(2) > 1 and R(1, 3) ** -2 == 3 ** 2 and R(2) ** -3 == R(1, 2) ** 3)
ok("a1 (-2)^(1/2) not real", sp.sqrt(-2).is_real is not True)
fa = lambda xv: R(2, 3) ** xv
ok("a2 values", fa(0) == 1 and fa(1) == R(2, 3) and fa(2) == R(4, 9) and fa(-1) == R(3, 2) and fa(-3) == R(27, 8))
ok("a2 point (1,3/2) not on graph", fa(1) != R(3, 2))
ok("a3 comparisons", 2 ** 0.7 < 2 ** 0.8 and 0.5 ** 0.7 > 0.5 ** 0.8 and R(1, 9) > R(1, 25) and 0.9 ** 5 < 1 and 7 ** -0.1 < 1 and (1 / 3) ** 0.5 > 0.25 ** 0.5)
ok("a3 0.9^5 = 0.59049, 1/sqrt3 = 0.577", close(0.9 ** 5, 0.59049, 1e-9) and close(1 / math.sqrt(3), 0.577, 1e-3))
ok("a4 rewrites", R(1, 4) ** 2 == R(4) ** -2 and R(1, 5) ** 3 == R(5) ** -3 and R(2, 3) ** 2 == R(3, 2) ** -2 and R(8) ** -2 == R(1, 8) ** 2 and R(2) ** (-6) == R(1, 8) ** 2)
ok("a5 a: (0,4); b: (0,0)", 2 ** 0 + 3 == 4 and 2 ** 0 - 1 == 0 and sp.solve(sp.Eq(2 ** x - 1, 0), x) == [0])
ok("a5 c: (0,-1); d: (0,2)", -(3 ** 0) == -1 and 2 ** (0 + 1) == 2)

ok("b1a a=5/3", R(5, 3) ** 2 == R(25, 9))
ok("b1b a=3/4", R(3, 4) ** -3 == R(64, 27))
ok("b1c a=8", 8 ** R(1, 3) == 2)
ok("b2a f(0)=9/8", R(2) ** -3 + 1 == R(9, 8))
ok("b2b g(0)=8, root -2, increasing", -1 + 9 == 8 and -R(1, 3) ** -2 + 9 == 0 and all(-R(1, 3) ** (n + 1) > -R(1, 3) ** n for n in range(-4, 4)))
ok("b2c h(0)=-12, root 1, increasing", 2 * 3 - 18 == -12 and 2 * 3 ** 2 - 18 == 0 and all(2 * R(3) ** (n + 2) - 18 < 2 * R(3) ** (n + 3) - 18 for n in range(-4, 4)))
ok("b3a 2*(1/2)^x+3 through (0,5),(1,4)", 2 + 3 == 5 and 2 * R(1, 2) + 3 == 4)
ok("b3b 2^x-4 through (0,-3),(2,0)", 1 - 4 == -3 and 4 - 4 == 0)
ok("b4a (4/3)^x>1 iff x>0", all((R(4, 3) ** n > 1) == (n > 0) for n in range(-3, 4)) and R(4, 3) == R(2) / R(3, 2))
ok("b4b 4^x=2^(x+1) at x=1, y=4", sp.solve(sp.Eq(4 ** x, 2 ** (x + 1)), x) == [1] and 4 == 2 ** 2)
ok("b4c 3^x=9*(1/3)^x at x=1, y=3", sp.solve(sp.Eq(3 ** x, 9 * R(1, 3) ** x), x) == [1] and 9 * R(1, 3) == 3)
ok("b5c m=0: (1/2)^-2 = 4", R(1, 2) ** -2 == 4)

# ---------- c1 ----------
ok("c1 b = 3/2", R(3) / 2 == R(3, 2))
ok("c1 intersection x = log2 5 = 2.32", close(lg(5) / lg(2), 2.32193, 1e-3) and close(0.69897 / 0.30103, 2.3219, 1e-3))
ok("c1 equation K*3^x = 5K*(3/2)^x iff 2^x = 5", close(3 ** 2.32193, 5 * 1.5 ** 2.32193, 1e-3))
ok("c1 g above f at 0, f above g after", 5 > 1 and 3 ** 3 > 5 * 1.5 ** 3)
# ---------- c2 ----------
ok("c2a A=(3,8), B=(-3,8), AB=6, area 24", 2 ** 3 == 8 and R(1, 2) ** -3 == 8 and 6 * 8 / 2 == 24)
ok("c2b AB = 2 log2 k, k=8 -> 6", 2 * math.log2(8) == 6)
ok("c2c k=32, 1/32 -> AB=10", 2 * abs(math.log2(32)) == 10 and 2 * abs(math.log2(1 / 32)) == 10)
# ---------- c3 ----------
ok("c3 exponential iff |t|>2, |t|!=sqrt5", all(((tv ** 2 - 4 > 0) and (tv ** 2 - 4 != 1)) == (abs(tv) > 2 and tv ** 2 != 5) for tv in [R(0), R(1), R(2), R(3), R(-3), R(5, 2), R(9, 4), -R(5, 2)]))
ok("c3 increasing iff t^2>5", sp.solve_univariate_inequality(t ** 2 - 4 > 1, t, relational=False) == sp.Union(sp.Interval.open(-sp.oo, -sp.sqrt(5)), sp.Interval.open(sp.sqrt(5), sp.oo)))
ok("c3 decreasing iff 4<t^2<5", all((0 < tv ** 2 - 4 < 1) == (2 < abs(tv) < math.sqrt(5)) for tv in [2.1, 2.2, 2.3, 2.5, 3, 1, 0]))
ok("c3 t=3: base 5, g(0)=-2, root log5 3 = 0.683", 9 - 4 == 5 and 5 ** 0 - 3 == -2 and close(lg(3) / lg(5), 0.683, 1e-3) and close(0.47712 / 0.69897, 0.683, 1e-3))

# ---------- quiz ----------
ok("q1 a=2/5", R(2, 5) ** -1 == R(5, 2))
ok("q2 (1/2)^-3 =8 > 4", R(1, 2) ** -3 == 8 and R(1, 2) ** -2 == 4)
ok("q5 (1/3)^x = 7 gives x<0", math.log(7, 1 / 3) < 0)
ok("q6 0.9^x decreasing, positive", all(0.9 ** (n + 1) < 0.9 ** n and 0.9 ** n > 0 for n in range(0, 200)))
ok("q7 (7/4)^x = 1 only at 0", sp.solve(sp.Eq((R(7, 4)) ** x, 1), x) == [0])
ok("s7 2^x=5 iff 3^x = 5(3/2)^x", close(3 ** 2.32193, 5 * 1.5 ** 2.32193, 1e-3))
ok("q9 sqrt3 base: 3^(x/2) = (sqrt3)^x", close(3 ** 1.5, math.sqrt(3) ** 3, 1e-12))
ok("q10 1/2^x + 2 > 2 and tends to 2", all(R(1, 2) ** n + 2 > 2 for n in range(0, 30)) and R(1, 2) ** 30 < R(1, 10 ** 9))
ok("q8 2^(x+3) = 8*2^x", sp.simplify(2 ** (x + 3) - 8 * 2 ** x) == 0)

# ---------- added in review ----------
_a = sp.Symbol("a", positive=True)
_c, _k = sp.symbols("c k", real=True)
ok("s2 irrational step: a^d = a^(d-r) a^r", sp.simplify(_a ** (x - t) * _a ** t - _a ** x) == 0)
ok("e3 bases solved", sp.solve(_a ** 3 - R(27, 8), _a) == [R(3, 2)] and sp.solve(_a ** -2 - R(25, 4), _a) == [R(2, 5)] and sp.solve(sp.sqrt(_a) - 4, _a) == [16])
ok("e4 (2,1/3) not on graph (2) when a>1; left vertex solved", sp.solve(sp.Eq(_a ** 2, R(1, 3)), _a) == [1 / sp.sqrt(3)] and 1 / sp.sqrt(3) < 1 and sp.solve(sp.Eq(3 ** x, R(1, 3)), x) == [-1])
ok("e4 note: C=(1/2,sqrt3), D=(0.80,2.41) for a=3", sp.solve(sp.Eq(3 ** x, 3 * 3 ** -x), x) == [R(1, 2)] and sp.sqrt(3) == 3 ** R(1, 2)
   and close(math.log(1 + math.sqrt(2), 3), 0.80, 5e-3) and close(1 + math.sqrt(2), 2.41, 5e-3) and close(3 ** 0.8022608, 3 ** -0.8022608 + 2, 1e-6))
ok("e4 note: side ratio 2 at height 1/3, about 2.2 at height 0.4", close(math.log(9) / math.log(3), 2, 1e-12) and close(math.log(3 / 0.4) / math.log(1 / 0.4), 2.2, 0.02))
ok("e5 roots solved", sp.solve(3 * 2 ** -x - 6, x) == [-1] and sp.solve(-2 ** (x - 1) + 4, x) == [3])
ok("e5 asymptotes", sp.limit(3 * 2 ** -x - 6, x, sp.oo) == -6 and sp.limit(-2 ** (x - 1) + 4, x, -sp.oo) == 4)
ok("a5/b2 asymptotes", sp.limit(2 ** x + 3, x, -sp.oo) == 3 and sp.limit(2 ** x - 1, x, -sp.oo) == -1 and sp.limit(2 ** (x - 3) + 1, x, -sp.oo) == 1
   and sp.limit(-R(1, 3) ** x + 9, x, sp.oo) == 9 and sp.limit(2 * 3 ** (x + 1) - 18, x, -sp.oo) == -18)
ok("b1 bases solved", sp.solve(_a ** 2 - R(25, 9), _a) == [R(5, 3)] and sp.solve(_a ** -3 - R(64, 27), _a) == [R(3, 4)] and sp.solve(_a ** R(1, 3) - 2, _a) == [8])
ok("b2 roots solved", sp.solve(2 ** (x - 3) + 1, x) == [] and sp.solve(-R(1, 3) ** x + 9, x) == [-2] and sp.solve(2 * 3 ** (x + 1) - 18, x) == [1])
ok("b3 data determine c, a", sp.solve([_c + 3 - 5, _c * _a + 3 - 4], [_c, _a], dict=True) == [{_c: 2, _a: R(1, 2)}]
   and sp.solve([_c - 4 + 3, _c * _a ** 2 - 4], [_c, _a], dict=True) == [{_c: 1, _a: 2}])
ok("b4 inequalities", all((R(4) ** n > R(2) ** (n + 1)) == (n > 1) for n in [R(-2), R(0), R(1, 2), R(1), R(3, 2), R(3)])
   and all((R(3) ** n < 9 * R(1, 3) ** n) == (n < 1) for n in [R(-2), R(0), R(1), R(2), R(3)]))
ok("b5 solvable iff m>5, m>1, m>-4", all((mv - 5 > 0) == (mv > 5) and (mv - 1 > 0) == (mv > 1) and (mv + 4 > 0) == (mv > -4) for mv in [-5, -4, 0, 1, 2, 5, 6])
   and close(3 ** math.log(6 - 5 + 2, 3), 3, 1e-9) and sp.solve(sp.Eq(R(1, 2) ** x, 4), x) == [-2])
_b = sp.Symbol("b", positive=True)
ok("c1 a=2b from K a^3 = L, 5K b^3 = 5/8 L (lessons 31-32)", sp.solve(sp.Eq(5 * _b ** 3, R(5, 8) * _a ** 3), _a) == [2 * _b]
   and sp.solve(sp.Eq(3, 2 * _b), _b) == [R(3, 2)] and 5 * R(3, 2) ** 3 == R(5, 8) * 27)
ok("c2a area by determinant", abs(sp.Matrix([[3, 8], [-3, 8]]).det()) / 2 == 24)
ok("c2c check k=1/32", sp.log(R(1, 32), 2) == -5 and R(1, 2) ** 5 == R(1, 32))
ok("c3d constant iff t^2=5; undefined base iff |t|<=2", sp.solve(t ** 2 - 4 - 1, t) == [-sp.sqrt(5), sp.sqrt(5)]
   and all((tv ** 2 - 4 <= 0) == (abs(tv) <= 2) for tv in [R(-3), R(-2), R(0), R(2), R(5, 2)]))
ok("q1, q3", sp.solve(_a ** -1 - R(5, 2), _a) == [R(2, 5)] and sp.limit(3 * 2 ** x - 5, x, -sp.oo) == -5)

print(f"OK: {count} checks passed")
