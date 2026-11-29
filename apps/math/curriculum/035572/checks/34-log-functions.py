"""Checks for lesson 34 (34-log-functions.md). Run: python3 -I 34-log-functions.py

Every numeric or algebraic answer in the lesson is recomputed and asserted.
Given lg values are the ones printed in the lesson, and are checked against math.log10.
(The lesson itself uses no e and no ln. The two Bagrut quotes contain ln; the ln check below
uses math.log only to confirm the one fact the lesson states: the zero of ln x + x lies in (0,1).)
"""
import math
import sympy as sp

R = sp.Rational
lg = math.log10
x, y, t, a = sp.symbols("x y t a", positive=True)
xr = sp.symbols("xr", real=True)
count = 0


def ok(label, cond):
    global count
    assert bool(cond), "FAIL: " + label
    count += 1
    print(f"ok  {label}")


def close(p, q, tol):
    return abs(float(p) - float(q)) <= tol


def slog(v, b):
    return sp.simplify(sp.expand_log(sp.log(v) / sp.log(b), force=True))


def inverse_of(expr, var):
    """Solve y = expr(var) for var, return the list of solutions as expressions in y."""
    return sp.solve(sp.Eq(y, expr), var)


ok("given lg2, lg3", close(lg(2), 0.30103, 6e-6) and close(lg(3), 0.47712, 6e-6))

# ---------- explanation ----------
# s1: inverse function in general
f = 3 * x - 5
ok("s1 inverse of 3x-5 is (x+5)/3", sp.simplify(f.subs(x, (x + 5) / 3) - x) == 0 and sp.simplify(((3 * x - 5) + 5) / 3 - x) == 0)
ok("s1 x^2 not one-to-one: f(2)=f(-2)", 2 ** 2 == (-2) ** 2)
pts = [(R(1, 3), R(5, 7)), (2, -4), (-3, 8)]
ok("s1 reflection: midpoint of (p,q),(q,p) is on y=x, slope -1",
   all(((p + q) / 2 == (q + p) / 2) and (p != q and (p - q) / (q - p) == -1) for p, q in pts))
ok("s1 f(g(x)) = x for f=3x-5, g=(x+5)/3", sp.simplify(3 * ((x + 5) / 3) - 5 - x) == 0)

# s2: 2^x and log2
ok("s2 table 2^x", [R(2) ** n for n in range(-3, 4)] == [R(1, 8), R(1, 4), R(1, 2), 1, 2, 4, 8])
ok("s2 table log2 x", [slog(R(2) ** n, 2) for n in range(-3, 4)] == list(range(-3, 4)))
ok("s2 identities a^(log_a x)=x, log_a(a^x)=x numeric",
   close(3 ** math.log(7, 3), 7, 1e-9) and close(math.log(5 ** 2.5, 5), 2.5, 1e-9))
ok("s2 inverse of 2^x by solving is log2", inverse_of(2 ** xr, xr) == [sp.log(y) / sp.log(2)])

# s3: properties
ok("s3 passes (1,0),(a,1),(1/a,-1) for a=5", slog(1, 5) == 0 and slog(5, 5) == 1 and slog(R(1, 5), 5) == -1)
ok("s3 log2 sign: negative on (0,1), positive on (1,oo) sample",
   all(math.log2(v) < 0 for v in [0.001, 0.5, 0.99]) and all(math.log2(v) > 0 for v in [1.01, 3, 100]))
ok("s3 log_{1/2} sign: positive on (0,1), negative on (1,oo) sample",
   all(math.log(v, 0.5) > 0 for v in [0.001, 0.5, 0.99]) and all(math.log(v, 0.5) < 0 for v in [1.01, 3, 100]))
ok("s3 log2(1/2^n) = -n, so unbounded toward x=0", all(slog(R(1, 2 ** n), 2) == -n for n in [1, 5, 10, 20]))
ok("s3 log2 reaches 10 only at 1024", slog(1024, 2) == 10 and slog(512, 2) == 9)
ok("s3 log_{0.5} decreasing sample", math.log(3, 0.5) > math.log(5, 0.5))

# s4: bases
ok("s4 log_{1/a} x = -log_a x (a=3, several x)",
   all(close(math.log(v, 1 / 3), -math.log(v, 3), 1e-9) for v in [0.2, 0.5, 2, 7, 30]))
# (p,q) on a^x -> y-axis mirror (-p,q) on (1/a)^x -> y=x mirror (q,-p) on log_{1/a};
# and (p,q) -> y=x mirror (q,p) on log_a -> x-axis mirror (q,-p). Checked on real points, a=3.
ok("s4 mirror of (1/a)^x in y=x is the x-axis mirror of log_a (a=3, points)",
   all(R(1, 3) ** (-p) == R(3) ** p and slog(R(3) ** p, R(1, 3)) == -p and slog(R(3) ** p, 3) == p for p in [-2, -1, 0, 1, 3]))
ok("s4 general bases b>a>1: log_b x < log_a x for x>1, > for 0<x<1 (non-power pairs)",
   all(math.log(v, b_) < math.log(v, a_n) for a_n, b_ in [(2, 3), (1.5, 7), (3, 10)] for v in [1.1, 3, 50])
   and all(math.log(v, b_) > math.log(v, a_n) for a_n, b_ in [(2, 3), (1.5, 7), (3, 10)] for v in [0.01, 0.3, 0.9]))
ok("s4 log4 x = (1/2) log2 x", all(close(math.log(v, 4), 0.5 * math.log2(v), 1e-9) for v in [0.1, 0.5, 3, 20]))
ok("s4 at x=2: log2=1, log4=1/2, log_{1/2}=-1, log_{1/4}=-1/2",
   slog(2, 2) == 1 and slog(2, 4) == R(1, 2) and slog(2, R(1, 2)) == -1 and slog(2, R(1, 4)) == -R(1, 2))
ok("s4 for x>1 larger base gives lower value; for 0<x<1 higher",
   math.log(3, 4) < math.log(3, 2) and math.log(0.3, 4) > math.log(0.3, 2))

# s5: shifts and inverse of shifted exponential
h, k = sp.symbols("h k", real=True)
a_ = sp.Symbol("a", positive=True)
inv = sp.solve(sp.Eq(y, a_ ** (xr - h) + k), xr)
ok("s5 inverse of a^(x-h)+k is log_a(y-k)+h", len(inv) == 1 and sp.simplify(inv[0] - (sp.log(y - k) / sp.log(a_) + h)) == 0)
ok("s5 log_3(5-2x): domain x<5/2", sp.solve_univariate_inequality(5 - 2 * xr > 0, xr, relational=False) == sp.Interval.open(-sp.oo, R(5, 2)))
ok("s5 x^2-9>0 gives |x|>3", sp.solve_univariate_inequality(xr ** 2 - 9 > 0, xr, relational=False) == sp.Union(sp.Interval.open(-sp.oo, -3), sp.Interval.open(3, sp.oo)))

# ---------- solved examples ----------
# Example 1: f(x)=2^(x-1)+3
f1 = lambda v: R(2) ** (v - 1) + 3
g1 = lambda v: slog(v - 3, 2) + 1
ok("ex1 f(1)=4, f(0)=7/2, f(2)=5, f(4)=11", f1(1) == 4 and f1(0) == R(7, 2) and f1(2) == 5 and f1(4) == 11)
ok("ex1 g(4)=1, g(5)=2, g(11)=4, g(7/2)=0",
   sp.simplify(g1(4) - 1) == 0 and sp.simplify(g1(5) - 2) == 0 and sp.simplify(g1(11) - 4) == 0 and sp.simplify(g1(R(7, 2))) == 0)
ok("ex1 g is the inverse: solved symbolically", sp.simplify(inverse_of(2 ** (xr - 1) + 3, xr)[0] - (sp.log(y - 3) / sp.log(2) + 1)) == 0)
ok("ex1 f(x)=0 has no real solution (2^(x-1)=-3)", sp.solveset(sp.Eq(2 ** (xr - 1) + 3, 0), xr, sp.S.Reals) == sp.S.EmptySet)
ok("ex1 inverse x-intercept (7/2,0); domain x>3 excludes x=0", sp.simplify(g1(R(7, 2))) == 0 and not (0 > 3))

# Example 2: appendix 2 example 3: identification by value at x=2
vals = {"log2": 1, "log4": R(1, 2), "log0.5": -1, "log0.25": -R(1, 2)}
ok("ex2 values at x=2", slog(2, 2) == vals["log2"] and slog(2, 4) == vals["log4"]
   and slog(2, R(1, 2)) == vals["log0.5"] and slog(2, R(1, 4)) == vals["log0.25"])
ok("ex2 order of values at x=2: log2 > log4 > log0.25 > log0.5", vals["log2"] > vals["log4"] > vals["log0.25"] > vals["log0.5"])
ok("ex2 pairs: log0.5 = -log2, log0.25 = -log4",
   all(close(math.log(v, 0.5), -math.log(v, 2), 1e-9) and close(math.log(v, 0.25), -math.log(v, 4), 1e-9) for v in [0.3, 2, 9]))

# Example 3: g(x)=log_3(x+2)-1
g3 = lambda v: slog(v + 2, 3) - 1
ok("ex3 x-intercept x=1", sp.simplify(g3(1)) == 0)
ok("ex3 passes (p+1,k)=(-1,-1) and (7,1)", sp.simplify(g3(-1) + 1) == 0 and sp.simplify(g3(7) - 1) == 0)
ok("ex3 y-intercept log3(2)-1 ~ -0.369", close(lg(2) / lg(3) - 1, -0.36907, 1e-4) and close(0.30103 / 0.47712 - 1, -0.369, 1e-3))
ok("ex3 sign: negative on (-2,1), positive on (1,oo) sample",
   all(float(g3(v)) < 0 for v in [-1.9, -1, 0, 0.9]) and all(float(g3(v)) > 0 for v in [1.1, 2, 7, 50]))

# Example 4: appendix 2 example 15, noise intensity
I = lambda D: R(10) ** (-12) * R(10) ** (R(D, 10))
ok("ex4 I(0)=1e-12, I(10)=1e-11, I(60)=1e-6, I(120)=1", I(0) == R(10) ** -12 and I(10) == R(10) ** -11 and I(60) == R(10) ** -6 and I(120) == 1)
ok("ex4 each +10 dB multiplies by 10", all(I(d + 10) == 10 * I(d) for d in range(0, 120, 10)))
ok("ex4 base of exponential is 10^(1/10) ~ 1.259", close(10 ** 0.1, 1.2589, 1e-3) and close(10 ** (60 / 10) * 1e-12, 1e-6, 1e-18))
Dfun = lambda i: 10 * slog(i / R(10) ** -12, 10)
ok("ex4 D(I)=10 lg(I/1e-12): D(1e-12)=0, D(1e-6)=60, D(1)=120",
   sp.simplify(Dfun(R(10) ** -12)) == 0 and sp.simplify(Dfun(R(10) ** -6) - 60) == 0 and sp.simplify(Dfun(1) - 120) == 0)
ok("ex4 D(I) = 10 lg I + 120", all(close(Dfun(R(10) ** e), 10 * e + 120, 1e-9) for e in [-12, -9, -5, 0]))
ok("ex4 reflect: (D,I)->(I,D) pairs (20,1e-10)", I(20) == R(10) ** -10 and sp.simplify(Dfun(R(10) ** -10) - 20) == 0)

# Example 5: Bagrut winter 2024 Q5 a(1), b
w = lambda v: math.log(v) + v
lo, hi = 0.0001, 1.0
for _ in range(200):
    mid = (lo + hi) / 2
    if w(mid) < 0:
        lo = mid
    else:
        hi = mid
a0 = (lo + hi) / 2
ok("ex5 ln x + x increasing: strictly (sample)", all(w(p) < w(q) for p, q in [(0.1, 0.2), (0.5, 0.9), (1, 3), (3, 10)]))
ok("ex5 its zero a lies in (0,1)", 0 < a0 < 1 and abs(w(a0)) < 1e-9)
ok("ex5 w(1)=1>0 and w(0.01)<0 (sign change inside (0,1))", w(1) > 0 and w(0.01) < 0)
ok("ex5 A=(a,-a) has negative y, so ln a<0, so a<1", -a0 < 0 and math.log(a0) < 0)
ok("ex5 a is about 0.567 (numeric, not used in the lesson)", close(a0, 0.5671, 1e-3))
ok("ex5 ln x + x strictly increasing on x>0 (derivative 1/x+1>0; independent of the lesson's argument)",
   sp.simplify(sp.diff(sp.log(x) + x, x) - (1 / x + 1)) == 0 and (1 / x + 1).is_positive
   and close(sp.nsolve(sp.log(x) + x, x, 0.5), a0, 1e-9))
ok("ex5 A is not on y=x: ln x < x for all sampled x>0", all(math.log(v) < v for v in [0.01, 0.5, 1, 2, 2.7, 3, 10, 1000]))
ok("ex5 same conclusions for any base>1 (bases 2 and 10): zero of log_b x + x in (0,1)",
   all(math.log(0.001, b_) + 0.001 < 0 < math.log(1, b_) + 1 for b_ in [2, 10]))

# Example 6: y=log_a x through (9,-2)
a6 = sp.solve(sp.Eq(a ** -2, 9), a)
ok("ex6 a=1/3", a6 == [R(1, 3)])
ok("ex6 log_{1/3}(1/3)=1, log_{1/3}(1/27)=3, log_{1/3}(9)=-2, log_{1/3}(1)=0",
   slog(R(1, 3), R(1, 3)) == 1 and sp.simplify(slog(R(1, 27), R(1, 3)) - 3) == 0 and sp.simplify(slog(9, R(1, 3)) + 2) == 0)
ok("ex6 (1/3)^(-2)=9 and mirror log_3 passes (9,2)", R(1, 3) ** -2 == 9 and slog(9, 3) == 2)
ok("ex6 y=-1 at x=3", sp.simplify(slog(3, R(1, 3)) + 1) == 0)

# ---------- exercises: solutions ----------
# a1
pts3 = [(-2, R(1, 9)), (0, 1), (1, 3), (4, 81)]
ok("a1 points on 3^x", all(R(3) ** p == q for p, q in pts3))
ok("a1 mirrored points on log3", all(slog(q, 3) == p for p, q in pts3))
# a2
ok("a2 log2 64=6, log_{1/2} 16=-4, lg 0.001=-3, log_{1/3} 27=-3, 5^(log5 7)=7, log_{1/4}(1/64)=3",
   slog(64, 2) == 6 and sp.simplify(slog(16, R(1, 2)) + 4) == 0 and slog(R(1, 1000), 10) == -3
   and sp.simplify(slog(27, R(1, 3)) + 3) == 0 and sp.simplify(5 ** slog(7, 5) - 7) == 0 and sp.simplify(slog(R(1, 64), R(1, 4)) - 3) == 0)
ok("a2 log_7 7^(-3)... = -3 and 2^(log2 9)=9", slog(R(1, 343), 7) == -3 and sp.simplify(2 ** slog(9, 2) - 9) == 0)
# a3
ok("a3 domains",
   sp.solve_univariate_inequality(xr - 5 > 0, xr, relational=False) == sp.Interval.open(5, sp.oo)
   and sp.solve_univariate_inequality(10 - 2 * xr > 0, xr, relational=False) == sp.Interval.open(-sp.oo, 5)
   and sp.solve_univariate_inequality(xr ** 2 - 9 > 0, xr, relational=False) == sp.Union(sp.Interval.open(-sp.oo, -3), sp.Interval.open(3, sp.oo))
   and sp.solve_univariate_inequality(xr ** 2 + 1 > 0, xr, relational=False) == sp.S.Reals)
# a4
ok("a4 signs at 0.5 and 3",
   math.log(0.5, 7) < 0 < math.log(3, 7) and math.log(0.5, 0.2) > 0 > math.log(3, 0.2)
   and math.log(0.5, 1.5) < 0 < math.log(3, 1.5) and math.log(0.5, 0.1) > 0 > math.log(3, 0.1))
ok("a4 comparisons", math.log(5, 3) > math.log(4, 3) and math.log(5, 0.5) > math.log(7, 0.5) and math.log2(0.3) > math.log2(0.2))
# a5 Bagrut winter 2026 Q5 a: domain of (1/x)(a + 1/(ln x)^2): x>0 and ln x != 0
ok("a5 ln x = 0 only at x=1 (sample: nonzero elsewhere)", all(math.log(v) != 0 for v in [0.01, 0.5, 0.99, 1.01, 2, 50]) and math.log(1) == 0)
ok("a5 ln x = 0 solved: x=1 only", sp.solveset(sp.log(x), x, sp.Interval.open(0, sp.oo)) == sp.FiniteSet(1))
ap = sp.Symbol("ap", positive=True)
f_a5 = (1 / x) * (ap + 1 / sp.log(x) ** 2)
ok("a5 f defined on both sides of 1 and blows up at 1 for any a>0",
   all(sp.N(f_a5.subs({x: v, ap: av})).is_finite for v in [R(1, 10), R(1, 2), 2, 30] for av in [R(1, 3), 1, 5])
   and sp.limit(f_a5.subs(ap, 1), x, 1) == sp.oo)
# b1
f_b1 = lambda v: 2 * R(3) ** v + 1
ok("b1 inverse of 2*3^x+1 is log3((x-1)/2)",
   sp.simplify(inverse_of(2 * 3 ** xr + 1, xr)[0] - sp.log((y - 1) / 2) / sp.log(3)) == 0)
ok("b1 points (0,3),(1,7) and mirrors", f_b1(0) == 3 and f_b1(1) == 7 and slog(R(3 - 1, 2), 3) == 0 and sp.simplify(slog(R(7 - 1, 2), 3) - 1) == 0)
ok("b1 inverse x-intercept at 3 (log3((3-1)/2)=0); domain x>1; f>1 always",
   slog(R(3 - 1, 2), 3) == 0 and sp.solve_univariate_inequality((xr - 1) / 2 > 0, xr, relational=False) == sp.Interval.open(1, sp.oo)
   and all(f_b1(n) > 1 for n in range(-6, 6)))
# b2
# unknown u = log_a 2: u + k = 2, 2u + k = 3 (since log_a 4 = 2 log_a 2)
k2, u2 = sp.symbols("k2 u2", real=True)
sol = sp.solve([sp.Eq(u2 + k2, 2), sp.Eq(2 * u2 + k2, 3)], [u2, k2], dict=True)
ok("b2 a=2, k=1 (unique: log_a 2 = 1 and k = 1)", sol == [{u2: 1, k2: 1}] and sp.solve(sp.Eq(a ** 1, 2), a) == [2])
ok("b2 checks: (3,2),(5,3), x-intercept 3/2, value at 9 is 4",
   slog(2, 2) + 1 == 2 and slog(4, 2) + 1 == 3 and sp.simplify(slog(R(3, 2) - 1, 2) + 1) == 0 and slog(8, 2) + 1 == 4)
# b3
ok("b3 AB = 2 log3 t; t=27 gives 6; area 81",
   slog(27, 3) == 3 and 2 * slog(27, 3) == 6 and R(1, 2) * 6 * 27 == 81)
ok("b3 h = -f numeric", all(close(math.log(v, 1 / 3), -math.log(v, 3), 1e-9) for v in [2, 9, 27]))
# b4
ok("b4a log_{1/2}(x-1) > -3 iff 1<x<9 (samples)",
   all((math.log(v - 1, 0.5) > -3) == (1 < v < 9) for v in [1.01, 2, 5, 8.9, 9.1, 15]))
ok("b4b log2(3-x) <= 2 iff -1<=x<3 (samples)",
   all((math.log2(3 - v) <= 2 + 1e-12) == (-1 <= v < 3) for v in [-5, -1.5, -1, 0, 2.9]))
ok("b4b boundary: log2(4)=2 at x=-1", slog(4, 2) == 2)
ok("b4 solved exactly: (a) x-1<8 with x>1; (b) 3-x<=4 with x<3; (c) x<2x-5 with x>5/2",
   sp.Intersection(sp.Interval.open(1, sp.oo), sp.solve_univariate_inequality(xr - 1 < 8, xr, relational=False)) == sp.Interval.open(1, 9)
   and sp.Intersection(sp.Interval.open(-sp.oo, 3), sp.solve_univariate_inequality(3 - xr <= 4, xr, relational=False)) == sp.Interval.Ropen(-1, 3)
   and sp.Intersection(sp.Interval.open(R(5, 2), sp.oo), sp.solve_univariate_inequality(xr < 2 * xr - 5, xr, relational=False)) == sp.Interval.open(5, sp.oo))
ok("b4a boundary: log_{1/2} 8 = -3", sp.simplify(slog(8, R(1, 2)) + 3) == 0)
ok("b4c log3 x < log3(2x-5) iff x>5 (samples)",
   all((math.log(v, 3) < math.log(2 * v - 5, 3)) == (v > 5) for v in [2.6, 3, 4, 5.5, 8, 20]))
# b5 Bagrut 2025: f=ln(x^n), n even
ok("b5 x^n>0 for even n, x!=0; f(-x)=f(x)",
   all(p ** n > 0 and math.log(p ** n) == math.log((-p) ** n) for p in [0.5, 2, 3] for n in [2, 4, 6]))
ok("b5 f(x)=n ln|x| for x<0 (n=4)", close(math.log((-3.0) ** 4), 4 * math.log(3.0), 1e-9))
# graph II: even, zeros at x=+-1, -> -oo at 0, increasing for x>0. I is odd, III/IV live on x>0 only.
fb5 = lambda v, n: math.log(v ** n)
ok("b5 graph II features: zeros at +-1, negative near 0, unbounded below, rising for x>0",
   all(fb5(1, n) == 0 == fb5(-1, n) and fb5(0.1, n) < 0 and fb5(-0.1, n) < 0 and fb5(1e-6, n) < fb5(1e-3, n) < fb5(0.5, n) < fb5(2, n) < fb5(9, n)
       for n in [2, 4, 6]))
ok("b5 not odd (rules out I): f(-2) != -f(2)", all(fb5(-2, n) != -fb5(2, n) for n in [2, 4]))
# c1
f_c = lambda v: R(2) ** v - 1
ok("c1 inverse of 2^x-1 is log2(x+1)", sp.simplify(inverse_of(2 ** xr - 1, xr)[0] - sp.log(y + 1) / sp.log(2)) == 0)
ok("c1 A=(3,7) on f, B=(7,3) on g", f_c(3) == 7 and slog(7 + 1, 2) == 3)
AB = sp.sqrt((7 - 3) ** 2 + (3 - 7) ** 2)
ok("c1 AB = 4*sqrt2, midpoint (5,5), slope -1", sp.simplify(AB - 4 * sp.sqrt(2)) == 0 and (3 + 7) / 2 == 5 and (7 - 3) / (3 - 7) == -1)
ok("c1 (0,0),(1,1) on both graphs", f_c(0) == 0 and f_c(1) == 1 and slog(1, 2) == 0 and slog(2, 2) == 1)
ok("c1 (2,3),(3,2) mirror pair", f_c(2) == 3 and slog(4, 2) == 2)
ok("c1 f(x)=x only at x=0,1 among small integers", [n for n in range(-5, 10) if f_c(n) == n] == [0, 1])
# c2
ok("c2 base t-1: increasing for t>2 (sample t=3,5), decreasing for 1<t<2 (sample t=1.5,1.2)",
   all(math.log(2, tt - 1) < math.log(5, tt - 1) for tt in [3, 5, 2.1]) and all(math.log(2, tt - 1) > math.log(5, tt - 1) for tt in [1.5, 1.2, 1.9]))
tr = sp.Symbol("tr", real=True)
ok("c2 (t-1)^2=9 has roots 4 and -2; only 4 has t>1", sorted(sp.solve(sp.Eq((tr - 1) ** 2, 9), tr)) == [-2, 4])
ok("c2 f(9)=2 gives t=4", sp.solve(sp.Eq((t - 1) ** 2, 9), t) == [4])
ok("c2 t=4: f(x)=-1 gives x=1/3", slog(R(1, 3), 3) == -1)
ok("c2 t=3/2: base 1/2, f(x)>3 iff 0<x<1/8", slog(R(1, 8), R(1, 2)) == 3 and math.log(0.1, 0.5) > 3 and math.log(0.2, 0.5) < 3)
# c3
g3_ = lambda v: R(2) ** (v + 2) - 1
ok("c3 g(0)=3, g(-2)=0", g3_(0) == 3 and g3_(-2) == 0)
ok("c3 inverse is log2(x+1)-2", sp.simplify(inverse_of(2 ** (xr + 2) - 1, xr)[0] - (sp.log(y + 1) / sp.log(2) - 2)) == 0)
ok("c3 f(3)=0, f(0)=-2", slog(4, 2) - 2 == 0 and slog(1, 2) - 2 == -2)
quad = [(0, 3), (-2, 0), (0, -2), (3, 0)]
area = R(1, 2) * abs(sum(quad[i][0] * quad[(i + 1) % 4][1] - quad[(i + 1) % 4][0] * quad[i][1] for i in range(4)))
ok("c3 quadrilateral area 25/2 by shoelace", area == R(25, 2))
ok("c3 diagonals 5 and 5 on the axes: half the product is 25/2", (3 - (-2)) == 5 and R(1, 2) * 5 * 5 == R(25, 2))
ok("c3 kite symmetric in y=x", {(q, p) for p, q in quad} == set(quad))

# ---------- comprehension check ----------
ok("q3 (2,9) on a^x gives a=3, inverse passes (9,2)", sp.solve(sp.Eq(a ** 2, 9), a) == [3] and slog(9, 3) == 2)
ok("q4 log2(x-3)+5 passes (4,5)", slog(1, 2) + 5 == 5)
ok("q6 log_{0.3} 2 > log_{0.3} 5", math.log(2, 0.3) > math.log(5, 0.3))
ok("q7 log5(5^3)=3, 5^(log5 8)=8", slog(5 ** 3, 5) == 3 and sp.simplify(5 ** slog(8, 5) - 8) == 0)
ok("q10 log2(1/16) = -4", slog(R(1, 16), 2) == -4)
ok("q2 log_{0.5} 2 = -1 < 0 = log_{0.5} 1", sp.simplify(slog(2, R(1, 2)) + 1) == 0 and slog(1, R(1, 2)) == 0)
ok("q8 log_{1/3} x = -log_3 x, and log_9 x = (1/2) log_3 x is not a mirror",
   all(close(math.log(v, 1 / 3), -math.log(v, 3), 1e-9) and not close(math.log(v, 9), -math.log(v, 3), 1e-6) for v in [0.2, 2, 9]))
ok("s2 examples: 2^(log2 7)=7, log5(5^-3)=-3", sp.simplify(2 ** slog(7, 2) - 7) == 0 and slog(R(1, 125), 5) == -3)

print(f"\n{count} checks passed")
