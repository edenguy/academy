"""Checks for lesson 35 (35-number-e-ln.md). Run: python3 -I 35-number-e-ln.py

Every numeric or algebraic answer in the lesson is recomputed and asserted.
Decimal values printed in the lesson are checked against math / sympy.
"""
import math
import sympy as sp

R = sp.Rational
ln = math.log
lg = math.log10
x, t = sp.symbols("x t", real=True)
count = 0


def ok(label, cond):
    global count
    assert bool(cond), "FAIL: " + label
    count += 1
    print(f"ok  {label}")


def close(p, q, tol):
    return abs(float(p) - float(q)) <= tol


E_ = math.e
ok("e = 2.71828", close(E_, 2.718281828, 1e-9))

# ---------- s1: compound interest ----------
f = lambda n: (1 + 1 / n) ** n
ok("s1 n=1,2,4 exact", f(1) == 2 and f(2) == 2.25 and close(f(4), 2.44140625, 1e-12))
ok("s1 table 12", close(f(12), 2.6130, 5e-5))
ok("s1 table 365", close(f(365), 2.7145, 1e-4))
ok("s1 table 8760 = 365*24", 365 * 24 == 8760 and close(f(8760), 2.71812, 1e-5))
ok("s1 table 525600 = 365*24*60", 365 * 24 * 60 == 525600 and close(f(525600), 2.71827, 1e-5))
ok("s1 increasing in n", all(f(a) < f(b) for a, b in [(1, 2), (2, 4), (4, 12), (12, 365), (365, 8760), (8760, 525600)]))
ok("s1 below e", all(f(n) < E_ for n in [1, 2, 4, 12, 365, 8760, 525600]))
ok("s1 1000*1.25^4 = 2441.41", close(1000 * 1.25 ** 4, 2441.41, 5e-3))
ok("s1 1000*1.5^2 = 2250", 1000 * R(3, 2) ** 2 == 2250)
ok("s1 hour to minute adds ~0.15", close(1000 * (f(525600) - f(8760)), 0.15, 0.01))
ok("s1 1000e = 2718.28", close(1000 * E_, 2718.28, 5e-3))
ok("s1 limit symbolic = e", sp.limit((1 + 1 / sp.Symbol("n", positive=True)) ** sp.Symbol("n", positive=True), sp.Symbol("n", positive=True), sp.oo) == sp.E)

# ---------- s2/s3: e^x and ln ----------
ok("s2 e^2, e^-1, e^0.5", close(math.exp(2), 7.389, 5e-4) and close(math.exp(-1), 0.3679, 5e-5) and close(math.exp(0.5), 1.6487, 5e-5))
ok("s3 ln values", close(ln(2), 0.6931, 5e-5) and close(ln(3), 1.0986, 5e-5) and close(ln(5), 1.6094, 5e-5) and close(ln(10), 2.3026, 5e-5))
ok("s3 identities ln e^3, e^ln7, ln(1/e)", sp.log(sp.E ** 3) == 3 and sp.exp(sp.log(7)) == 7 and sp.log(1 / sp.E) == -1)
ok("s3 lg e = 0.43429", close(lg(E_), 0.43429, 5e-6))
ok("s3 ln x = 2.3026 lg x", all(close(ln(v), 2.3026 * lg(v), 5e-4) for v in [2, 3, 5, 7.5]))
ok("s3 ln2 = 2.3026*0.30103", close(2.3026 * 0.30103, 0.6931, 5e-4))
ok("s3 log_2 5 = ln5/ln2 = 2.3219", close(ln(5) / ln(2), 2.3219, 5e-5) and close(math.log(5, 2), 2.3219, 5e-5))
ok("s3 ln of product/quotient/power", close(ln(6), ln(2) + ln(3), 1e-12) and close(ln(1.5), ln(3) - ln(2), 1e-12) and close(ln(2 ** 5), 5 * ln(2), 1e-12))
ok("s3 mirror: ln(e)=1, ln(1)=0, ln(1/e)=-1", close(ln(E_), 1, 1e-12) and ln(1) == 0 and close(ln(1 / E_), -1, 1e-12))
ok("s3 ln increasing sign", ln(0.5) < 0 < ln(2))

# ---------- s4: a^x = e^{x ln a} ----------
ok("s4 a^x = e^(x ln a) numeric", all(close(a ** v, math.exp(v * ln(a)), 1e-9) for a in [2, 3, 0.9, 0.5, 10] for v in [-2, 0.5, 3]))
ok("s4 k values 2,1/2,10,0.9", close(ln(2), 0.6931, 5e-5) and close(ln(0.5), -0.6931, 5e-5) and close(ln(10), 2.3026, 5e-5) and close(ln(0.9), -0.1054, 5e-5))
ok("s4 e^0.05 = 1.0513", close(math.exp(0.05), 1.0513, 5e-5))

# ---------- s6/s7 ----------
kk = sp.Symbol("k", positive=True)
ok("s6 T = ln2/k solves e^(kT)=2", sp.simplify(sp.exp(kk * sp.log(2) / kk) - 2) == 0)
ok("s6 doubling independent of start", sp.simplify(sp.exp(kk * (x + sp.log(2) / kk)) - 2 * sp.exp(kk * x)) == 0)
ok("s6 T = log_a 2", close(ln(2) / ln(3), math.log(2, 3), 1e-12))
ok("s7 ln(b e^kx) = ln b + kx", sp.simplify(sp.expand_log(sp.log(5 * sp.exp(sp.Symbol("k") * x)), force=True) - (sp.log(5) + sp.Symbol("k") * x)) == 0)
ok("s7 table y=5,10,20,40", [5 * 2 ** n for n in range(4)] == [5, 10, 20, 40])
ok("s7 ln y values", [round(ln(v), 3) for v in [5, 10, 20, 40]] == [1.609, 2.303, 2.996, 3.689])
ok("s7 ln differences constant 0.693", all(close(ln(10 * 2 ** n) - ln(5 * 2 ** n), ln(2), 1e-12) for n in range(3)))

# ---------- examples ----------
ok("e1 daily", close(1000 * f(365), 2714.57, 5e-3))
ok("e1 hourly", close(1000 * f(8760), 2718.13, 5e-3))
ok("e1 per minute", close(1000 * f(525600), 2718.28, 5e-3))
ok("e1 factors", close(f(365), 2.714567, 5e-7) and close(f(8760), 2.718127, 5e-7) and close(f(525600), 2.718279, 5e-7))
ok("e2a 5*3^x", close(ln(3), 1.0986, 5e-5))
ok("e2b 0.9", close(ln(0.9), -0.1054, 5e-5))
ok("e2c (1/2)^x at x=1: 7e^-0.6931 ~ 3.5", close(7 * math.exp(-0.6931), 3.5, 1e-3))
ok("e2d 2^-3x k = -3 ln2 = -2.0794", close(-3 * ln(2), -2.0794, 5e-5) and all(close(2 ** (-3 * v), math.exp(-3 * ln(2) * v), 1e-12) for v in [0, 1, 2]))
ok("e3a 3e^2x=12", sp.solve(sp.Eq(3 * sp.exp(2 * x), 12), x) == [sp.log(2)] and close(ln(4) / 2, ln(2), 1e-12))
ok("e3b ln(x-1)=2", sp.solve(sp.Eq(sp.log(x - 1), 2), x) == [1 + sp.exp(2)] and close(1 + math.exp(2), 8.389, 5e-4))
sol = sp.solve(sp.Eq(x * (x - 2), 3), x)
ok("e3c roots 3 and -1", set(sol) == {3, -1})
ok("e3c domain keeps only 3", [v for v in sol if v > 2] == [3] and close(ln(3) + ln(1), ln(3), 1e-12))
tt = sp.Symbol("tt")
kr = sp.Symbol("kr", real=True)
s4 = sp.solve(tt ** 2 - 3 * tt + 2, tt)
ok("e3d t=1,2", set(s4) == {1, 2} and sp.log(1) == 0 and close(ln(2), 0.6931, 5e-5))
ok("e4a T = ln2/0.05 = 13.86", close(ln(2) / 0.05, 13.86, 5e-3))
ok("e4a 1600 after 3 doublings", 200 * 2 ** 3 == 1600 and close(ln(8) / 0.05, 41.59, 5e-3) and close(3 * ln(2) / 0.05, ln(8) / 0.05, 1e-9))
ok("e4b half-life ln2/0.12 = 5.78", close(ln(2) / 0.12, 5.78, 5e-3))
# e5: a=3
a3 = 3
ok("e5 (1) ln y = ln3 (1-x)", all(close(ln(3 * a3 ** (-v)), ln(3) * (1 - v), 1e-12) for v in [-2, 0, 1, 2.5]))
ok("e5 (1) slope -ln3, intercept ln3, zero at x=1", close(-ln(3), -1.0986, 5e-5) and close(ln(3 * a3 ** 0), ln(3), 1e-12) and close(ln(3 * a3 ** -1), 0, 1e-12))
ok("e5 (2) ln y = x ln3", all(close(ln(a3 ** v), v * ln(3), 1e-12) for v in [-2, 0, 1, 2.5]))
ok("e5 (3) ln(y-2) = -x ln3", all(close(ln(a3 ** (-v) + 2 - 2), -v * ln(3), 1e-12) for v in [-2, 0, 1, 2.5]))
ok("e5 (1),(3) parallel slopes", close(-ln(3), -ln(3), 0))
ok("e5 intersection (1),(2) at x=1/2", sp.solve(sp.Eq(sp.log(3) * (1 - x), x * sp.log(3)), x) == [R(1, 2)] and close(ln(math.sqrt(3)), 0.5 * ln(3), 1e-12))
# e6: f = K 3^x, g = 5K (3/2)^x
b = R(3, 2)
ok("e6 b = a/2 = 3/2", R(3, 2) == R(3) / 2)
ok("e6 slopes ln3, ln1.5", close(ln(3), 1.0986, 5e-5) and close(ln(1.5), 0.4055, 5e-5))
ok("e6 ln3 - ln1.5 = ln2", close(ln(3) - ln(1.5), ln(2), 1e-12))
ok("e6 intersect x = ln5/ln2 = 2.32", close(ln(5) / ln(2), 2.32, 5e-3) and close(ln(5) / ln(2), math.log2(5), 1e-12))
ok("e6 f=g at x for several K", all(close(K * 3 ** (math.log2(5)), 5 * K * 1.5 ** (math.log2(5)), 1e-9 * K) for K in [0.5, 1, 7, 100]))
ok("e6 ln5 = 1.6094 offset", close(ln(5), 1.6094, 5e-5))
ok("e6 ln g above for x<2.32, f above after", all(ln(5) + ln(1.5) * v > ln(3) * v for v in [0, 1, 2]) and all(ln(5) + ln(1.5) * v < ln(3) * v for v in [3, 4]))
ok("e7 ratios 1/2", R(150, 300) == R(1, 2) and R(75, 150) == R(1, 2))
ok("e7 k = -ln2/2 = -0.3466", close(-ln(2) / 2, -0.3466, 5e-5) and close((ln(150) - ln(300)) / 2, -ln(2) / 2, 1e-12))
ok("e7 half-life 2", close(ln(2) / 0.3466, 2, 1e-3))
ok("e7 y(3) = 300*2^-1.5 = 106.07", close(300 * math.exp(-0.3466 * 3), 106.07, 0.02) and close(300 * 2 ** -1.5, 106.07, 5e-3) and 106.07 < 112.5)

# ---------- exercises ----------
ok("a1 n=10 and 100", close(f(10), 2.5937, 5e-5) and close(f(100), 2.7048, 5e-5))
ok("a1 differences", close(E_ - f(10), 0.1246, 5e-4) and close(E_ - f(100), 0.0135, 5e-4) and close(1000 * 1.1 ** 10, 2593.74, 5e-3))
ok("a2 values", sp.log(sp.E ** 3) == 3 and sp.exp(sp.log(7)) == 7 and sp.log(1 / sp.E) == -1 and sp.log(1) == 0
   and sp.simplify(sp.exp(2 * sp.log(3))) == 9 and sp.simplify(sp.log(sp.E ** 2 * sp.E ** 5)) == 7)
ok("a3 k values", close(2 * ln(2), 1.3863, 5e-5) and close(ln(4), 1.3863, 5e-5) and close(-ln(3), -1.0986, 5e-5) and close(ln(10), 2.3026, 5e-5) and close(-ln(2), -0.6931, 5e-5))
ok("a4a e^x=5", close(ln(5), 1.6094, 5e-5))
ok("a4b e^2x=3", close(ln(3) / 2, 0.5493, 5e-5) and sp.solve(sp.Eq(sp.exp(2 * x), 3), x) == [sp.log(3) / 2])
ok("a4c ln x = 2", close(math.exp(2), 7.389, 5e-4))
ok("a4d ln(x-1)=0 -> 2", sp.solve(sp.Eq(sp.log(x - 1), 0), x) == [2])
ok("a4e 3e^x=12", close(ln(4), 1.3863, 5e-5) and sp.solve(sp.Eq(3 * sp.exp(x), 12), x) == [sp.log(4)])
ok("a5 ln(x-2)=0 at x=3", sp.solve(sp.Eq(sp.log(x - 2), 0), x) == [3])
ok("b1 values", close(50 * math.exp(0.4), 74.59, 5e-3) and close(math.exp(0.4), 1.4918, 5e-5))
ok("b1 doubling 17.33 and y=200 at 34.66", close(ln(2) / 0.04, 17.33, 5e-3) and close(ln(4) / 0.04, 34.66, 5e-3) and close(2 * ln(2) / 0.04, ln(4) / 0.04, 1e-9))
ok("b2 k and half-life", close(ln(0.9), -0.1054, 5e-5) and close(ln(2) / 0.1054, 6.58, 5e-3) and close(ln(2) / -ln(0.9), 6.5788, 5e-4) and close(math.log(0.5, 0.9), ln(2) / -ln(0.9), 1e-9))
s5 = sp.solve(tt ** 2 - 5 * tt + 6, tt)
ok("b3a t=2,3", set(s5) == {2, 3} and close(ln(2), 0.6931, 5e-5) and close(ln(3), 1.0986, 5e-5))
s6 = sp.solve(sp.Eq((x + 1) * (x - 1), 8), x)
ok("b3b roots +-3, domain x>1 keeps 3", set(s6) == {3, -3} and [v for v in s6 if v > 1] == [3] and close(ln(4) + ln(2), ln(8), 1e-12))
ok("b4a e^3x >= 10", close(ln(10) / 3, 0.7675, 5e-5) and math.exp(3 * 0.7676) >= 10 > math.exp(3 * 0.7674))
ok("b4b ln(2x-1)<1", close((math.e + 1) / 2, 1.859, 5e-4) and all((ln(2 * v - 1) < 1) for v in [0.6, 1, 1.8]) and not (ln(2 * 1.9 - 1) < 1))
ok("b5 M: k=-ln2/2, half-life 2", [sp.simplify(sp.expand_log(v - (-sp.log(2) / 2), force=True)) for v in sp.solve(sp.Eq(64 * sp.exp(6 * kr), 8), kr)] == [0] and close(-ln(2) / 2, -0.3466, 5e-5) and 64 / 2 ** 3 == 8)
ok("b6 b=4, a=2", 4 * 2 ** 3 == 32 and sp.Integer(32) / 4 == 8 and sp.integer_nthroot(8, 3) == (2, True))
ok("b6 slope ln2, intercept ln4", close(ln(32), 5 * ln(2), 1e-12) and close(1.3863 + 3 * 0.6931, 3.4656, 1e-3) and close(ln(4), 1.3863, 5e-5))
# g1 = example 13
ok("g1a x(0)=A", sp.Symbol("A") * sp.exp(0) == sp.Symbol("A"))
ok("g1b e^(c t) increasing in c", all(math.exp(c2 * tv) > math.exp(c1 * tv) for c1, c2 in [(0.5, 1), (1, 2)] for tv in [0.3, 1, 5]))
cs = sp.Symbol("c", positive=True)
ok("g1c T = ln2/c", sp.simplify(sp.exp(cs * (sp.log(2) / cs)) - 2) == 0)
ok("g1d T = 3.47", close(ln(2) / 0.2, 3.47, 5e-3))
ok("g1d 4000 after 3 doublings, t=10.40", 500 * 2 ** 3 == 4000 and close(ln(8) / 0.2, 10.40, 5e-3) and close(3 * ln(2) / 0.2, ln(8) / 0.2, 1e-9))
ok("g1e ln x = ln A + c t", all(close(ln(500 * math.exp(c * v)), ln(500) + c * v, 1e-9) for c in [1, 2] for v in [0, 1, 3]))
ok("g1e doubling halves with 2c", close(ln(2) / 2, 0.5 * ln(2), 1e-12) and close(ln(2) / (2 * 1.7), 0.5 * ln(2) / 1.7, 1e-12))
ok("g1e A = e^(y(0))", close(math.exp(ln(500)), 500, 1e-9))
ok("g2a k = ln3/4 = 0.2747", [sp.simplify(sp.expand_log(v - sp.log(3) / 4, force=True)) for v in sp.solve(sp.Eq(500 * sp.exp(4 * kr), 1500), kr)] == [0] and close(ln(3) / 4, 0.2747, 5e-5))
ok("g2b doubling 2.52", close(ln(2) / (ln(3) / 4), 2.52, 5e-3) and close(4 * ln(2) / ln(3), 4 * math.log(2, 3), 1e-12))
ok("g2c reach 10000 at 10.91", close(ln(20) / (ln(3) / 4), 10.91, 5e-3) and close(4 * ln(20) / ln(3), 10.91, 5e-3))
ok("g2d a = 3^(1/4) = 1.3161", close(3 ** 0.25, 1.3161, 5e-5) and close(500 * 3 ** (4 / 4), 1500, 1e-9))
roots = sp.solve(tt ** 2 - 3 * tt + 1, tt)
ok("g3 t = (3+-sqrt5)/2 positive", set(roots) == {(3 + sp.sqrt(5)) / 2, (3 - sp.sqrt(5)) / 2} and all(r > 0 for r in roots))
ok("g3 product 1 and x=+-0.9624", sp.simplify((3 + sp.sqrt(5)) / 2 * (3 - sp.sqrt(5)) / 2) == 1 and close(math.log((3 + 5 ** 0.5) / 2), 0.9624, 5e-5)
   and close(math.log((3 - 5 ** 0.5) / 2), -0.9624, 5e-5))
ok("g3 check original equation", all(close(math.exp(v) + math.exp(-v), 3, 1e-9) for v in [0.9624236501192069, -0.9624236501192069]))

# ---------- quiz ----------
ok("q1", sp.log(sp.E) == 1 and sp.log(1) == 0 and sp.exp(sp.log(5)) == 5)
ok("q4 ln(2x)=0 -> 1/2; e^x=1/e -> -1", sp.solve(sp.Eq(sp.log(2 * x), 0), x) == [R(1, 2)] and sp.solve(sp.Eq(sp.exp(x), 1 / sp.E), x) == [-1])
ok("q5 slope ln3", R(6, 2) == 3 and close(ln(3), 1.0986, 5e-5))
ok("q6 doubling 6.93 then 3.47", close(ln(2) / 0.1, 6.93, 5e-3) and close(ln(2) / 0.2, 3.47, 5e-3))
ok("q8 e^(ln3) = 3", sp.exp(sp.log(3)) == 3)
ok("q9 ln y = ln4 - 0.5x -> y = 4e^-0.5x", all(close(math.exp(ln(4) - 0.5 * v), 4 * math.exp(-0.5 * v), 1e-12) for v in [0, 1, 2]))

# ---------- added in review ----------
ok("s1 hour->minute changes the value by ~0.00015, from the 4th decimal",
   close(f(525600) - f(8760), 0.00015, 5e-6) and f"{f(8760):.6f}"[:6] == "2.7181" and f"{f(525600):.6f}"[:6] == "2.7182")
ok("e5 point C: 3^x = 3*3^-x at x=1/2, y=sqrt3", sp.solve(sp.Eq(3 ** x, 3 * 3 ** (-x)), x) == [R(1, 2)] and sp.sqrt(3) == 3 ** R(1, 2))
ok("g1c c = ln2/T inverts T = ln2/c", close(ln(2) / (ln(2) / 0.2), 0.2, 1e-12))
ok("g1e slope of ln x doubles when c doubles", close((ln(500 * math.exp(2 * 3)) - ln(500)) / 3, 2 * (ln(500 * math.exp(1 * 3)) - ln(500)) / 3, 1e-9))
ok("a5 domains", ln(3.1 - 3) < 0 and ln(5 - 4.9) < 0 and ln((-2) ** 2) > 0 and (3 - 3 <= 0) and (5 - 5 <= 0) and (0 ** 2 <= 0))
ok("q2 3e^(-0.2x): 3 at 0, decreasing", 3 * math.exp(0) == 3 and 3 * math.exp(-0.2) < 3)
ok("q3 5^x = e^(x ln5)", all(close(5 ** v, math.exp(v * ln(5)), 1e-9) for v in [-1, 0.5, 2]))
ok("s4 0.9^x = e^(-0.1054x) to 4 digits", close(ln(0.9), -0.1054, 5e-5))

print(f"\nall {count} checks passed")
