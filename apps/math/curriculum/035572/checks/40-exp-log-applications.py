"""Checks for lesson 40 (40-exp-log-applications.md). Run: python3 -I 40-exp-log-applications.py

Every numeric answer in the lesson (explanation, examples, exercises, quiz) is recomputed and asserted.
Rounded values printed in the lesson are compared at the precision printed.
"""
import sympy as sp
from math import exp, log, log10, sqrt

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def near(x, y, tol):
    return abs(x - y) <= tol


t = sp.symbols("t", real=True)

# ---------- Explanation ----------
# section 2: y = 80 e^{-0.25 t}
y = 80 * sp.exp(-sp.Rational(1, 4) * t)
ok("s2 y(4)", near(float(y.subs(t, 4)), 29.43, 0.005))
ok("s2 avg [0,4]", near((float(y.subs(t, 4)) - 80) / 4, -12.64, 0.005))
ok("s2 y'(4) = k y", near(float(sp.diff(y, t).subs(t, 4)), -7.36, 0.005))
ok("s2 y' = k y symbolic", sp.simplify(sp.diff(y, t) + y / 4) == 0)
# section 3: table, 6 e^{-0.3 x}
ys = [6, 4.44, 3.29, 2.44, 1.81]
lns = [log(v) for v in ys]
ok("s3 ln values", all(near(a, b, 0.0006) for a, b in zip(lns, [1.792, 1.491, 1.191, 0.892, 0.593])))
diffs = [lns[i + 1] - lns[i] for i in range(4)]
ok("s3 diffs ~ -0.30", all(near(d, -0.30, 0.0015) for d in diffs))
ok("s3 a = e^-0.3", near(exp(-0.3), 0.741, 0.0005))
ok("s3 half-life", near(log(2) / 0.3, 2.31, 0.005))
ok("s3 b = e^1.792", near(exp(1.792), 6, 0.005))
# section 5: peak of c = C(e^{-pt} - e^{-qt})
C, p, q = sp.symbols("C p q", positive=True)
c = C * (sp.exp(-p * t) - sp.exp(-q * t))
ts = sp.solve(sp.Eq(sp.diff(c, t), 0), t)
ok("s5 t* = ln(q/p)/(q-p)", len(ts) == 1 and sp.simplify(ts[0] - sp.log(q / p) / (q - p)) == 0)
ok("s5 factorisation c'", sp.simplify(sp.diff(c, t) - C * sp.exp(-q * t) * (q - p * sp.exp((q - p) * t))) == 0)
# section 6: decibels
d = sp.symbols("d")
I_of_d = sp.Rational(1, 10**12) * 10 ** (d / 10)
ok("s6 +10 dB multiplies I by 10", sp.simplify(I_of_d.subs(d, d + 10) / I_of_d) == 10)
ok("s6 I(0) = 1e-12", I_of_d.subs(d, 0) == sp.Rational(1, 10**12))
ok("s6 d(I) = 10 lg I + 120 inverse", near(10 * log10(float(I_of_d.subs(d, 37))) + 120, 37, 1e-9))
ok("s6 1.259 base", near(10 ** 0.1, 1.259, 0.0005))
ok("s6 sqrt10", near(sqrt(10), 3.16, 0.005))

# ---------- Examples ----------
# ex1
k1 = log(0.88)
A = lambda x: 400 * 0.88 ** x
ok("ex1 k", near(k1, -0.1278, 0.00005))
ok("ex1 A(5)", near(A(5), 211.1, 0.05))
ok("ex1 t for 50", near(log(1 / 8) / log(0.88), 16.27, 0.005))
ok("ex1 half-life", near(log(2) / -k1, 5.42, 0.005))
ok("ex1 3 half-lives", near(3 * log(2) / -k1, log(1 / 8) / log(0.88), 1e-9))
ok("ex1 avg", near((A(5) - 400) / 5, -37.78, 0.005))
ok("ex1 A'(5)", near(k1 * A(5), -26.98, 0.005))
ok("ex1 A' via sympy", near(float(sp.diff(400 * sp.exp(sp.log(sp.Rational(88, 100)) * t), t).subs(t, 5)), -26.98, 0.005))
# ex2
k2 = log(65 / 80) / 3
ok("ex2 k", near(k2, -0.0692, 0.00005))
ok("ex2 T", near(log(2) / -k2, 10.01, 0.005))
ok("ex2 m(10)", near(80 * exp(10 * k2), 40.04, 0.005))
# ex3
t3 = 5730 * log(0.35) / log(0.5)
ok("ex3 t", near(t3, 8679, 0.5))
ok("ex3 check", near(0.5 ** (t3 / 5730), 0.35, 1e-12))
ok("ex3 between 5730 and 11460", 5730 < t3 < 11460)
ok("ex3 exponent 1.515", near(8679 / 5730, 1.515, 0.0005))
# ex4
f = lambda x: 10 * 0.95 ** x
ok("ex4 f(45)", near(f(45), 0.99, 0.005))
tab = [10, 7.74, 5.99, 4.63, 3.58, 2.77, 2.15, 1.66, 1.29]
ok("ex4 table", all(near(f(5 * i), tab[i], 0.005) for i in range(9)))
ok("ex4 steps", near(f(5) - f(0), -2.26, 0.005) and near(f(10) - f(5), -1.75, 0.005) and near(f(15) - f(10), -1.35, 0.005))
ok("ex4 ratio 0.774", near(0.95 ** 5, 0.774, 0.0005))
ok("ex4 f(60)", near(f(60), 0.46, 0.005))
ok("ex4 f(90)", near(f(90), 0.099, 0.0005))
ok("ex4 half", near(log(0.5) / log(0.95), 13.5, 0.05))
ok("ex4 half unit", near(log(0.05) / log(0.95), 58.4, 0.05))
ok("ex4 58.4 < 60 and f(60)<0.5", 58.4 < 60 and f(60) < 0.5)
sl = log(1 / 10) / 45
ok("ex4 slope", near(sl, -0.0512, 0.00005) and near(exp(sl), 0.950, 0.0005))
ok("ex4 ln10", near(log(10), 2.303, 0.0005))
# ex5
ok("ex5 d=70", near(1e-12 * 10 ** 7, 1e-5, 1e-17) and near(10 * log10(1e-5) + 120, 70, 1e-9))
ok("ex5 60->90 ratio", near(10 ** 9 / 10 ** 6, 1000, 1e-9))
ok("ex5 line slope", near((log10(I_of_d.subs(d, 100).evalf()) - log10(I_of_d.subs(d, 50).evalf())) / 50, 0.1, 1e-9))
# ex6
c6 = lambda x: 40 * (exp(-0.2 * x) - exp(-0.5 * x))
x6 = sp.symbols("x6")
c6s = 40 * (sp.exp(-sp.Rational(1, 5) * x6) - sp.exp(-sp.Rational(1, 2) * x6))
ok("ex6 factorisation", sp.simplify(sp.diff(c6s, x6) - 8 * sp.exp(-sp.Rational(1, 2) * x6) * (sp.Rational(5, 2) - sp.exp(sp.Rational(3, 10) * x6))) == 0)
t6 = log(2.5) / 0.3
ok("ex6 t*", near(t6, 3.054, 0.0005))
ok("ex6 minutes", near((t6 - 3) * 60, 3.26, 0.01))
ok("ex6 peak", near(c6(t6), 13.03, 0.005))
ok("ex6 exps", near(exp(-0.6109), 0.5430, 0.0005) and near(exp(-1.527), 0.2170, 0.0005))
ok("ex6 c(10)", near(c6(10), 5.14, 0.005))
ok("ex6 c'(t*)=0", near(float(sp.diff(c6s, x6).subs(x6, t6)), 0, 1e-9))
ok("ex6 max among samples", all(c6(x) <= c6(t6) + 1e-12 for x in [i / 10 for i in range(0, 300)]))

# ---------- Exercises ----------
# a1
ok("a1 A(3)", near(250 * 0.9 ** 3, 182.25, 1e-9))
ok("a1 t", near(log(0.4) / log(0.9), 8.70, 0.005))
# a2
k = -log(2) / 8
ok("a2 k", near(k, -0.0866, 0.00005))
ok("a2 m(20)", near(120 * 2 ** -2.5, 21.21, 0.005))
ok("a2 rate", near(k * 120 * 2 ** -2.5, -1.84, 0.005))
# a3
N = lambda x: 500 * exp(0.04 * x)
ok("a3 N(10)", near(N(10), 745.9, 0.05))
ok("a3 N'(10)", near(0.04 * N(10), 29.84, 0.005))
ok("a3 doubling", near(log(2) / 0.04, 17.33, 0.005))
# a4
ya = [7, 10.5, 15.75, 23.6]
la = [log(v) for v in ya]
ok("a4 ln", all(near(a, b, 0.0006) for a, b in zip(la, [1.946, 2.351, 2.757, 3.161])))
ok("a4 diffs", all(near(la[i + 1] - la[i], log(1.5), 0.002) for i in range(3)) and near(log(1.5), 0.405, 0.0005))
ok("a4 23.625 rounds to 23.6", round(7 * 1.5 ** 3, 1) == 23.6)
# a5
ok("a5 a", 10 ** (3) == 1000)
ok("a5 b", near(10 ** -6.5, 3.16e-7, 0.005e-7))

# b1
c1 = lambda x: 100 * exp(-0.3 * x)
ok("b1 values", near(c1(4), 30.12, 0.005) and near(c1(8), 9.07, 0.005))
ok("b1 avg1", near((c1(4) - 100) / 4, -17.47, 0.005))
ok("b1 avg2", near((c1(8) - c1(4)) / 4, -5.26, 0.005))
ok("b1 c at -5", near(5 / 0.3, 16.67, 0.005))
tb1 = log(6) / 0.3
ok("b1 t", near(tb1, 5.97, 0.005) and near(c1(tb1), 5 / 0.3, 1e-9) and near(-0.3 * c1(tb1), -5, 1e-9))
# b2
rr = lambda r: 5730 * log(1 / r) / log(2)
ok("b2 a", near(rr(0.6), 4223, 0.5))
ok("b2 b", near(rr(0.3), 9953, 0.5))
ok("b2 ranges", 0 < rr(0.6) < 5730 and 5730 < rr(0.3) < 11460)
# b3
xb = [0, 2, 4, 6, 8]
yb = [50, 32.0, 20.5, 13.1, 8.4]
lb = [log(v) for v in yb]
ok("b3 ln", all(near(a, b, 0.0006) for a, b in zip(lb, [3.912, 3.466, 3.020, 2.573, 2.128])))
ok("b3 diffs", all(near(lb[i + 1] - lb[i], 2 * log(0.8), 0.003) for i in range(4)) and near(2 * log(0.8), -0.446, 0.0005))
ok("b3 k", near(log(0.8), -0.223, 0.0005))
ok("b3 data from model", all(near(50 * 0.8 ** x, v, 0.05) for x, v in zip(xb, yb)))
ok("b3 y(5)", near(50 * 0.8 ** 5, 16.4, 0.05))
ok("b3 x for 10", near(log(0.2) / log(0.8), 7.21, 0.005))
# b4
Tt = [0, 5, 10, 15]
Tv = [80, 56.4, 42.1, 33.4]
ok("b4 data from model", all(near(20 + 60 * exp(-0.1 * a), b, 0.05) for a, b in zip(Tt, Tv)))
lt = [log(v - 20) for v in Tv]
ok("b4 ln", all(near(a, b, 0.0006) for a, b in zip(lt, [4.094, 3.595, 3.096, 2.595])))
ok("b4 diffs", all(near(lt[i + 1] - lt[i], -0.5, 0.002) for i in range(3)))
ok("b4 T-20", [round(v - 20, 1) for v in Tv] == [60, 36.4, 22.1, 13.4])
ok("b4 t for 30", near(10 * log(6), 17.92, 0.005))
ok("b4 T'(0)", float(sp.diff(20 + 60 * sp.exp(-sp.Rational(1, 10) * t), t).subs(t, 0)) == -6)
# b5
cb5 = 20 * t * sp.exp(-t / 2)
ok("b5 c' factor", sp.simplify(sp.diff(cb5, t) - 10 * sp.exp(-t / 2) * (2 - t)) == 0)
ok("b5 crit", sp.solve(sp.diff(cb5, t), t) == [2])
ok("b5 peak", near(float(cb5.subs(t, 2)), 14.72, 0.005) and near(40 / exp(1), 14.72, 0.005))
ok("b5 c(6)", near(float(cb5.subs(t, 6)), 5.97, 0.005))
ok("b5 limit", sp.limit(cb5, t, sp.oo) == 0)

# c1
cc = lambda x: 30 * (exp(-0.1 * x) - exp(-0.6 * x))
cs = 30 * (sp.exp(-sp.Rational(1, 10) * t) - sp.exp(-sp.Rational(3, 5) * t))
tc = log(6) / 0.5
ok("c1 factor c'", sp.simplify(sp.diff(cs, t) - 3 * sp.exp(-sp.Rational(3, 5) * t) * (6 - sp.exp(t / 2))) == 0)
ok("c1 t*", near(tc, 3.58, 0.005))
ok("c1 peak", near(cc(tc), 17.47, 0.005))
ok("c1 exps", near(exp(-0.358), 0.6988, 0.001) and near(exp(-2.15), 0.1165, 0.0005))
ok("c1 c'(0)", float(sp.diff(cs, t).subs(t, 0)) == 15)
ok("c1 c(10)", near(cc(10), 10.96, 0.005))
ok("c1 c'' factor", sp.simplify(sp.diff(cs, t, 2) - sp.Rational(3, 10) * sp.exp(-sp.Rational(3, 5) * t) * (sp.exp(t / 2) - 36)) == 0)
tf = 2 * log(36)
ok("c1 t fastest", near(tf, 7.17, 0.005))
ok("c1 rate", near(float(sp.diff(cs, t).subs(t, tf)), -1.22, 0.005))
ok("c1 exps2", near(exp(-0.1 * tf), 0.4880, 0.0005) and near(exp(-0.6 * tf), 0.01357, 0.00005))
grid = [i / 100 for i in range(0, 3000)]
dd = [float(sp.diff(cs, t).subs(t, g)) for g in grid[::50]]
ok("c1 min of c' near 7.17", near(min(zip(dd, grid[::50]))[1], 7.0, 0.5))
# c2
ok("c2 a", near(10 ** 1.5, 31.6, 0.05))
ok("c2 b", near(log10(50), 1.70, 0.005))
ok("c2 c", near(log10(2000), 3.30, 0.005) and near(log10(15), 1.18, 0.005) and near(log10(2000 / 15), 2.12, 0.005))
# c3
k3 = log(40 / 90) / 4
ok("c3 k", near(k3, -0.2027, 0.00005) and near(log(2 / 3) / 2, k3, 1e-12))
ok("c3 b", near(90 * exp(-2 * k3), 135, 1e-9))
ok("c3 data", near(135 * exp(2 * k3), 90, 1e-9) and near(135 * exp(6 * k3), 40, 1e-9))
ok("c3 T", near(log(2) / -k3, 3.42, 0.005))
ok("c3 avg", (40 - 90) / 4 == -12.5)
m = 5 / -k3
ok("c3 m", near(m, 24.66, 0.005))
t3d = log(5 / -k3 / 135) / k3
ok("c3 t", near(t3d, 8.39, 0.005))
ok("c3 check", near(k3 * 135 * exp(k3 * t3d), -5, 1e-9))

# ---------- Quiz ----------
ok("q1", -0.05 * 200 == -10)
ok("q2", near(exp(2), 7.39, 0.005))
ok("q3", near(2 ** -2.5, 0.177, 0.0005))
ok("q4", 10 ** (6 - 4) == 100)
cq = t * sp.exp(-t)
ok("q5", sp.solve(sp.diff(cq, t), t) == [1] and near(float(cq.subs(t, 1)), 0.368, 0.0005))

# ---------- review additions ----------
ok("ex5 three points", all(near(10 ** (d / 10 - 12), I, 1e-15) and near(d / 10 - 12, lgI, 1e-12)
                             for d, I, lgI in [(20, 1e-10, -10), (30, 1e-9, -9), (120, 1.0, 0)]))
ok("ex4 half on graph window", 10 * 0.95 ** 12 > 5 > 10 * 0.95 ** 15 and 58.4 > 45)
ly = [log(v) for v in (50, 32, 20.5, 13.1, 8.4)]
ok("b3 diffs", [round(ly[i + 1] - ly[i], 3) for i in range(4)] == [-0.446, -0.445, -0.448, -0.444])
ok("ex3 age", near(5730 * log(0.35) / log(0.5), 8679, 0.6))

print(f"\nall {count} checks passed")
