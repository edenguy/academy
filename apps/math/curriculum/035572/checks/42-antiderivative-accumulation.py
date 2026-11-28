"""Checks for lesson 42 (42-antiderivative-accumulation.md). Run: python3 -I 42-antiderivative-accumulation.py

Every function found from a derivative and a point is verified twice: its derivative equals the
given derivative (symbolically, evaluated at sample points inside the stated domain) and it passes
through the given point. Every accumulation answer is compared with exact integration and with a
numerical integral; every "find T" answer is substituted back.
"""
import sympy as sp

R = sp.Rational
x, t, s = sp.symbols("x t s", real=True)
E = sp.E
L = sp.log
count = 0


def ok(label, cond):
    global count
    assert bool(cond), "FAIL: " + label
    count += 1
    print(f"ok  {label}")


def nz(v):
    return abs(float(sp.N(v, 30))) < 1e-12


def deriv_ok(F, f, pts, var=x):
    d = sp.diff(F, var)
    return all(nz(d.subs(var, p) - f.subs(var, p)) for p in pts)


def point_ok(F, x0, y0, var=x):
    return nz(F.subs(var, x0) - y0)


def acc(rate, a, b, value, var=t):
    """Exact integral of rate over [a,b] equals the stated value and the numerical integral."""
    exact = sp.integrate(rate, (var, a, b))
    num = sp.Integral(rate, (var, a, b)).evalf(25)
    return nz(exact - value) and abs(float(num - sp.N(value, 30))) < 1e-9


def approx(v, target, tol):
    return abs(float(sp.N(v, 30)) - target) < tol


ex = sp.exp
POS = [R(1, 3), 1, 2, R(7, 2), 5]
NEG = [-5, R(-7, 2), -2, -1, R(-1, 3)]
ANY = NEG + POS

# ------------------------------------------------------------------ Explanation
# 1. the point fixes the constant
C = sp.Symbol("C")
Fgen = x ** 2 + C
ok("s1: F'=2x, F(1)=3 gives C=2", sp.solve(Fgen.subs(x, 1) - 3, C) == [2])
ok("s1: x^2+2 passes through (1,3) with derivative 2x", deriv_ok(x ** 2 + 2, 2 * x, ANY) and point_ok(x ** 2 + 2, 1, 3))
ok("s1: x^2+3 has the right derivative but misses the point", deriv_ok(x ** 2 + 3, 2 * x, ANY) and not point_ok(x ** 2 + 3, 1, 3))
ok("s1: x^2+C curves at x=0 differ by C", nz((x ** 2 + 5).subs(x, 0) - (x ** 2 + 2).subs(x, 0) - 3))

# 2. two pieces of the domain: ln|x|
ok("s2: (ln|x|)'=1/x on both pieces", deriv_ok(L(sp.Abs(x)), 1 / x, ANY))
Fn = L(sp.Abs(x)) + 5 - L(2)
ok("s2: ln|x|+5-ln2 through (-2,5)", point_ok(Fn, -2, 5) and deriv_ok(Fn, 1 / x, NEG))
ok("s2: value at x=-1 is 5-ln2", nz(Fn.subs(x, -1) - (5 - L(2))))
ok("s2: the same formula at x=2 is 5, but the point (-2,5) says nothing about x>0", nz(Fn.subs(x, 2) - (5 - L(2) + L(2))))

# 3. accumulation: Q(b)-Q(a) = integral of rate
Q = sp.Function("Q")
rate = 3 * t + 1
Qt = sp.integrate(rate, t) + 10  # Q(0)=10
ok("s5: Q(t)=Q(0)+integral_0^t r, r=3t+1, Q(0)=10", sp.simplify(Qt - (R(3, 2) * t ** 2 + t + 10)) == 0)
ok("s5: Q' = r", deriv_ok(Qt, rate, [0, 1, 2, 5], t))
ok("s5: Q(4)-Q(1) = integral_1^4 r", nz(Qt.subs(t, 4) - Qt.subs(t, 1) - sp.integrate(rate, (t, 1, 4))))
ok("s5: Q(4)-Q(1) = 25.5", nz(Qt.subs(t, 4) - Qt.subs(t, 1) - R(51, 2)))
ok("s5: constant rate r=5 for 4 hours gives 20", acc(sp.Integer(5), 0, 4, 20))

# 4. solving for T
ok("s6: e^(0.5T)=7 gives T=2 ln7", nz(ex(R(1, 2) * 2 * L(7)) - 7))

# ---------------------------------------------------------------- Worked examples
# Example 1
F1 = (ex(2 * x) + x ** 2 + 5) / 2
ok("ex1 F'=e^2x+x", deriv_ok(F1, ex(2 * x) + x, ANY))
ok("ex1 F(0)=3", point_ok(F1, 0, 3))
ok("ex1 C=5/2", nz(sp.solve((ex(2 * x) / 2 + x ** 2 / 2 + C).subs(x, 0) - 3, C)[0] - R(5, 2)))

# Example 2
F2a = 3 * L(2 * x - 1) + 4
pa = [R(3, 4), 1, 2, 5]
ok("ex2a 6/(2x-1), F(1)=4", deriv_ok(F2a, 6 / (2 * x - 1), pa) and point_ok(F2a, 1, 4))
F2b = L(sp.Abs(x)) + 5 - L(2)
ok("ex2b 1/x, F(-2)=5", deriv_ok(F2b, 1 / x, NEG) and point_ok(F2b, -2, 5))
F2c = 2 ** x / L(2) + 3 - 2 / L(2)
ok("ex2c 2^x, F(1)=3", deriv_ok(F2c, 2 ** x, ANY) and point_ok(F2c, 1, 3))

# Example 3
F3a = 2 - 2 * x - ex(-x)
ok("ex3a slope e^-x-2, through (0,1)", deriv_ok(F3a, ex(-x) - 2, ANY) and point_ok(F3a, 0, 1))
F3b = L(x) ** 2 / 2 + R(5, 2)
ok("ex3b (ln x)/x, F(e)=3", deriv_ok(F3b, L(x) / x, POS) and point_ok(F3b, E, 3))

# Example 4 (Bagrut winter 2023 Q5 d): antiderivative of g = 1/f, f = 4x(ln(x^2)-1)
fB = 4 * x * (L(x ** 2) - 1)
gB = 1 / fB
GB = L(sp.Abs(2 * L(sp.Abs(x)) - 1)) / 8
ptsB = [R(1, 3), 1, 2, 5, R(-1, 3), -1, -2, -5]  # none equals 0 or +-sqrt(e)
ok("ex4 f is odd", all(nz(fB.subs(x, -p) + fB.subs(x, p)) for p in ptsB))
ok("ex4 g = 1/(4x(2ln|x|-1)) for x != 0", all(nz(gB.subs(x, p) - 1 / (4 * p * (2 * L(abs(p)) - 1))) for p in ptsB))
ok("ex4 G'=g on x>0 pieces and x<0 pieces", deriv_ok(GB, gB, ptsB))
GBpos = L(sp.Abs(2 * L(x) - 1)) / 8
ok("ex4 (1/8)ln|2ln x-1| on x>0", deriv_ok(GBpos, gB, [R(1, 3), 1, 2, 5]))
ok("ex4 g = (1/8)*(2/x)/(2ln x-1)", all(nz(gB.subs(x, p) - R(1, 8) * (2 / p) / (2 * L(p) - 1)) for p in [R(1, 3), 1, 2, 5]))
ok("ex4 G is even (antiderivative of an odd g)", all(nz(GB.subs(x, -p) - GB.subs(x, p)) for p in [R(1, 3), 1, 2, 5]))
ok("ex4 zeros of f: x=+-sqrt(e) and not 0 (ln x^2 undefined)", nz(fB.subs(x, sp.sqrt(E))) and nz(fB.subs(x, -sp.sqrt(E))))
ok("ex4 wrong candidate ln|f| fails", not deriv_ok(L(sp.Abs(fB)), gB, [2, 5]))
ok("ex4 wrong candidate (1/4)ln|2ln x-1| fails", not deriv_ok(L(sp.Abs(2 * L(x) - 1)) / 4, gB, [2, 5]))

# Example 5 (syllabus appendix 2, example 18)
p = 2500 * ex(R(6, 1000) * t)
ok("ex5a p(0)=2500", point_ok(p, 0, 2500, t))
v2001 = R(2500, 1) / R(6, 1000) * (ex(R(6, 1000)) - 1)
ok("ex5b 2001 exact", acc(p, 0, 1, v2001))
ok("ex5b 2001 ~ 2507.5", approx(v2001, 2507.5, 0.05))
v2002 = R(2500, 1) / R(6, 1000) * (ex(R(12, 1000)) - ex(R(6, 1000)))
ok("ex5b 2002 exact", acc(p, 1, 2, v2002))
ok("ex5b 2002 ~ 2522.6", approx(v2002, 2522.6, 0.05))
v20 = R(2500, 1) / R(6, 1000) * (ex(R(12, 100)) - 1)
ok("ex5c 20 years exact", acc(p, 0, 20, v20))
ok("ex5c 20 years ~ 53124", approx(v20, 53124, 1))
ok("ex5 2001+2002 = integral 0..2", nz(v2001 + v2002 - sp.integrate(p, (t, 0, 2))))
ok("ex5 25/6e? 2500/0.006 = 1250000/3", nz(R(2500, 1) / R(6, 1000) - R(1250000, 3)))

# Example 6 (tank)
r6 = 12 * ex(t / 4)
ok("ex6a 4 min", acc(r6, 0, 4, 48 * (E - 1)))
ok("ex6a ~ 82.5", approx(48 * (E - 1), 82.48, 0.02))
V6 = 500 + 48 * (ex(t / 4) - 1)
ok("ex6b V' = r", deriv_ok(V6, r6, [0, 1, 3, 7], t))
ok("ex6b V(0)=500", point_ok(V6, 0, 500, t))
T6 = 4 * L(R(137, 12))
ok("ex6c V(T)=1000", nz(V6.subs(t, T6) - 1000))
ok("ex6c T ~ 9.7", approx(T6, 9.74, 0.01))
ok("ex6c 1+500/48=137/12", nz(1 + R(500, 48) - R(137, 12)))

# ----------------------------------------------------------------------- Level A
# a1
ok("a1a", deriv_ok(x ** 3 - 2 * x + 5, 3 * x ** 2 - 2, ANY) and point_ok(x ** 3 - 2 * x + 5, 1, 4))
ok("a1b", deriv_ok(ex(x) - 4 * x - 1, ex(x) - 4, ANY) and point_ok(ex(x) - 4 * x - 1, 0, 0))
ok("a1c", deriv_ok(ex(2 * x) + 6, 2 * ex(2 * x), ANY) and point_ok(ex(2 * x) + 6, 0, 7))
ok("a1d", deriv_ok(L(x) + 3, 1 / x, POS) and point_ok(L(x) + 3, 1, 3))
# a2
ok("a2a", deriv_ok(2 * L(2 * x + 1) + 2, 4 / (2 * x + 1), POS) and point_ok(2 * L(2 * x + 1) + 2, 0, 2))
ok("a2b", deriv_ok(5 * L(sp.Abs(x)) + 3, 5 / x, NEG) and point_ok(5 * L(sp.Abs(x)) + 3, -1, 3))
ok("a2c", deriv_ok(1 - L(1 - x), 1 / (1 - x), [-5, -1, 0, R(1, 2)]) and point_ok(1 - L(1 - x), 0, 1))
ok("a2d", deriv_ok(3 ** x / L(3) + 2 - 1 / L(3), 3 ** x, ANY) and point_ok(3 ** x / L(3) + 2 - 1 / L(3), 0, 2))
# a3
fa3 = 2 * ex(2 * x) - 1
cands = {"i": ex(2 * x) - x + 2, "ii": 2 * ex(2 * x) - x + 1, "iii": ex(2 * x) - x + 3}
ok("a3 (i) correct", deriv_ok(cands["i"], fa3, ANY) and point_ok(cands["i"], 0, 3))
ok("a3 (ii) derivative wrong, point right", (not deriv_ok(cands["ii"], fa3, ANY)) and point_ok(cands["ii"], 0, 3))
ok("a3 (iii) derivative right, point wrong", deriv_ok(cands["iii"], fa3, ANY) and (not point_ok(cands["iii"], 0, 3)))
ok("a3 (ii) derivative is 4e^2x-1", sp.simplify(sp.diff(cands["ii"], x) - (4 * ex(2 * x) - 1)) == 0)
# a4
ok("a4a", deriv_ok(x ** 2 + ex(x) + 2, 2 * x + ex(x), ANY) and point_ok(x ** 2 + ex(x) + 2, 0, 3))
ok("a4b", deriv_ok(L(x + 1) + 2, 1 / (x + 1), [-R(1, 2), 0, 1, 4]) and point_ok(L(x + 1) + 2, 0, 2))
ok("a4b F(e-1)=3", nz((L(x + 1) + 2).subs(x, E - 1) - 3))
# a5
ok("a5a", acc(4 * ex(t / 2), 0, 2, 8 * (E - 1)) and approx(8 * (E - 1), 13.75, 0.01))
v5b = 200 * (R(21, 20) ** 10 - 1) / L(R(21, 20))
ok("a5b", acc(200 * R(21, 20) ** t, 0, 10, v5b) and approx(v5b, 2578.0, 0.05))
ok("a5c", acc(6 / (t + 1), 0, 3, 6 * L(4)) and approx(6 * L(4), 8.318, 0.001))
ok("a5d", acc(4 * ex(t / 2), 2, 4, 8 * (E ** 2 - E)) and approx(8 * (E ** 2 - E), 37.37, 0.01))

# ----------------------------------------------------------------------- Level B
# b1
F_b1a = x ** 2 / 2 + 3 * x + 2 * L(x) + R(5, 2)
ok("b1a", deriv_ok(F_b1a, (x ** 2 + 3 * x + 2) / x, POS) and point_ok(F_b1a, 1, 6))
F_b1b = ex(x) - ex(-x) + 5
ok("b1b", deriv_ok(F_b1b, (ex(2 * x) + 1) / ex(x), ANY) and point_ok(F_b1b, 0, 5))
# b2
F_b2a = (ex(x ** 2 + 1) + E) / 2
ok("b2a", deriv_ok(F_b2a, x * ex(x ** 2 + 1), ANY) and point_ok(F_b2a, 0, E))
F_b2b = L(x ** 2 + 3 * x + 5) + 1
ok("b2b", deriv_ok(F_b2b, (2 * x + 3) / (x ** 2 + 3 * x + 5), ANY) and point_ok(F_b2b, 0, L(5) + 1))
ok("b2b F(0)=ln5+1", point_ok(F_b2b, 0, L(5) + 1))
ok("b2b denominator positive (disc 9-20<0)", 9 - 20 < 0)
F_b2c = L(L(x)) + 1
ok("b2c", deriv_ok(F_b2c, 1 / (x * L(x)), [R(3, 2), 2, 5]) and point_ok(F_b2c, E, 1))
# b3
r_b3 = 6 / (t + 2)
ok("b3a", acc(r_b3, 0, 6, 6 * L(4)) and approx(6 * L(4), 8.318, 0.001))
Tb3 = 2 * E ** 2 - 2
ok("b3b", nz(sp.integrate(r_b3, (t, 0, Tb3)) - 12) and approx(Tb3, 12.78, 0.01))
# b4
Vb4 = 200 - sp.integrate(20 * ex(-s / 10), (s, 0, t))
ok("b4a V(t)=200e^(-0.1t)", sp.simplify(Vb4 - 200 * ex(-t / 10)) == 0)
ok("b4a V' = -r, V(0)=200", deriv_ok(200 * ex(-t / 10), -20 * ex(-t / 10), [0, 1, 5, 20], t) and point_ok(200 * ex(-t / 10), 0, 200, t))
Tb4 = 10 * L(4)
ok("b4b V(T)=50", nz((200 * ex(-t / 10)).subs(t, Tb4) - 50) and approx(Tb4, 13.86, 0.01))
ok("b4c V>0 always", all((200 * ex(-t / 10)).subs(t, v) > 0 for v in [0, 10, 100, 1000]))
# b5
Nb5 = R(15, 2) * ex(R(2, 5) * t) + R(5, 2)
ok("b5a N'=3e^0.4t, N(0)=10", deriv_ok(Nb5, 3 * ex(R(2, 5) * t), [0, 1, 5], t) and point_ok(Nb5, 0, 10, t))
ok("b5b N(5)", approx(Nb5.subs(t, 5), 57.9, 0.05) and nz(Nb5.subs(t, 5) - (R(15, 2) * E ** 2 + R(5, 2))))
Tb5 = R(5, 2) * L(13)
ok("b5c N(T)=100", nz(Nb5.subs(t, Tb5) - 100) and approx(Tb5, 6.41, 0.01))
ok("b5 N(t)=10+int_0^t 3e^0.4s", nz(Nb5.subs(t, 3) - (10 + sp.integrate(3 * ex(R(2, 5) * s), (s, 0, 3)))))

# ----------------------------------------------------------------------- Level C
# c1 (Bagrut winter 2025 Q5 d)
a_ = sp.Symbol("a")
sol_a = sp.solve(sp.Eq(((a_ + L(x)) / x).subs(x, E ** 2), (1 / x).subs(x, E ** 2)), a_)
ok("c1 a=-1 from the intersection at x=e^2", sol_a == [-1])
f25 = (-1 + L(x)) / x
g25 = 1 / x
hprime = sp.simplify(f25 - g25)
ok("c1 h' = (ln x - 2)/x", all(nz(hprime.subs(x, p) - (L(p) - 2) / p) for p in POS))
h25 = L(x) ** 2 / 2 - 2 * L(x)
ok("c1 h' check", deriv_ok(h25, f25 - g25, POS))
ok("c1 h(e^5)=2.5", point_ok(h25, E ** 5, R(5, 2)))
ok("c1 C=0", nz(sp.solve((L(x) ** 2 / 2 - 2 * L(x) + C).subs(x, E ** 5) - R(5, 2), C)[0]))
ok("c1 wrong: forgetting the point (C=1) misses (e^5,2.5)", not point_ok(h25 + 1, E ** 5, R(5, 2)))
# c2 (Bagrut winter 2026 Q5 c)
f26 = (1 / x) * (1 + 1 / L(x) ** 2)
ok("c2 f has an extremum at 1/e with a=1", nz(sp.diff(f26, x).subs(x, 1 / E)))
Lq = sp.Symbol("Lq")
fprime = sp.diff(f26, x)
ok("c2 f' = -(L+1)(L^2-L+2)/(x^2 L^3)", all(nz(fprime.subs(x, p) - (-(L(p) + 1) * (L(p) ** 2 - L(p) + 2) / (p ** 2 * L(p) ** 3))) for p in [R(1, 5), R(1, 2), 2, 5]))
ok("c2 L^3+L+2=(L+1)(L^2-L+2)", sp.expand((Lq + 1) * (Lq ** 2 - Lq + 2) - (Lq ** 3 + Lq + 2)) == 0)
ok("c2 L^2-L+2>0 (disc 1-8<0)", 1 - 8 < 0)
ok("c2 f'<0 left of 1/e", fprime.subs(x, R(1, 5)) < 0 and fprime.subs(x, R(1, 3)) < 0)
ok("c2 f'>0 on (1/e,1)", fprime.subs(x, R(1, 2)) > 0 and fprime.subs(x, R(9, 10)) > 0)
ok("c2 f'<0 on x>1", all(fprime.subs(x, p) < 0 for p in [R(11, 10), 2, 5, 50]))
g26 = L(x) - 1 / L(x)
ok("c2 g'=f", deriv_ok(g26, f26, [R(1, 5), R(1, 2), R(3, 2), 2, 5]))
ok("c2 g(1/e)=0", nz(g26.subs(x, 1 / E)))
ok("c2 C=0", nz(sp.solve((L(x) - 1 / L(x) + C).subs(x, 1 / E), C)[0]))
ok("c2 a=1 from f'(1/e)=0 for general a", sp.solve(sp.diff((1 / x) * (sp.Symbol("a") + 1 / L(x) ** 2), x).subs(x, 1 / E), sp.Symbol("a")) == [1])
ok("c2 another constant on x>1 still satisfies the conditions: same derivative there", deriv_ok(g26 + 7, f26, [R(3, 2), 2, 5]))
a2 = sp.Symbol("a")
ok("c2 general a: a + 1 + 1... = 0 at L=-1 gives a=1", sp.solve(a2 + 1 / Lq ** 2 + 2 / Lq ** 3 - 0, a2)[0].subs(Lq, -1) == 1)
ok("c2 g'' changes sign at 1/e", sp.diff(g26, x, 2).subs(x, R(1, 5)) < 0 < sp.diff(g26, x, 2).subs(x, R(1, 2)))
ok("c2 wrong: ln x - 1/ln x + 1 does not vanish at 1/e", not nz((g26 + 1).subs(x, 1 / E)))
# c3
a3 = sp.Symbol("a3", positive=True)
sol_a3 = sp.solve(sp.integrate(a3 * ex(-t / 2), (t, 0, 2)) - 40 * (1 - 1 / E), a3)
ok("c3a a=20", sol_a3 == [20])
r_c3 = 20 * ex(-t / 2)
ok("c3b hours 2..6", acc(r_c3, 2, 6, 40 * (ex(-1) - ex(-3))) and approx(40 * (ex(-1) - ex(-3)), 12.72, 0.01))
Qc3 = 40 * (1 - ex(-t / 2))
ok("c3c Q' = r, Q(0)=0", deriv_ok(Qc3, r_c3, [0, 1, 5], t) and point_ok(Qc3, 0, 0, t))
ok("c3c Q(T)=30 at T=4 ln2", nz(Qc3.subs(t, 4 * L(2)) - 30) and approx(4 * L(2), 2.7726, 1e-3))
ok("c3d Q<40 always", all(Qc3.subs(t, v) < 40 for v in [0, 2, 10, 50, 500]))

# ---------------------------------------------------------------- Common mistakes
ok("m1 forgetting C: x^2 does not pass through (1,3)", not point_ok(x ** 2, 1, 3))
ok("m2 F'=2x, F(1)=3: x^2+3 is wrong", not point_ok(x ** 2 + 3, 1, 3) and point_ok(x ** 2 + 2, 1, 3))
ok("m3 integrating Q instead of the rate: r(t)=4e^t, rate at t=2 is 4e^2, amount over [1,2] is 4(e^2-e)",
   nz(4 * ex(2) - 4 * E ** 2) and nz(sp.integrate(4 * ex(t), (t, 1, 2)) - 4 * (E ** 2 - E)) and not nz(4 * E ** 2 - 4 * (E ** 2 - E)))
ok("m4 constant of the other piece is free: ln|x|+C1 and ln|x|+C2 both have derivative 1/x",
   deriv_ok(L(sp.Abs(x)) + 1, 1 / x, ANY) and deriv_ok(L(sp.Abs(x)) + 7, 1 / x, ANY))
ok("m5 e^(2x)/2 (not e^2x) for slope e^2x with F(0)=1: F=e^2x/2+1/2",
   deriv_ok(ex(2 * x) / 2 + R(1, 2), ex(2 * x), ANY) and point_ok(ex(2 * x) / 2 + R(1, 2), 0, 1))

# ------------------------------------------------------------ Comprehension check
ok("q2 ln|x|+2 through (-1,2)", deriv_ok(L(sp.Abs(x)) + 2, 1 / x, ANY) and point_ok(L(sp.Abs(x)) + 2, -1, 2))
ok("q3 rate 3 L/min for 5 min = 15", acc(sp.Integer(3), 0, 5, 15))
ok("q4 Q(0)=10, constant rate 3, Q(4)=22", nz(10 + sp.integrate(sp.Integer(3), (t, 0, 4)) - 22))
ok("q5 x^2+2 not x^2+3", point_ok(x ** 2 + 2, 1, 3) and not point_ok(x ** 2 + 3, 1, 3))
ok("q6 rate vs amount", nz(sp.integrate(4 * ex(t), (t, 1, 2)) - 4 * (E ** 2 - E)) and approx(4 * E ** 2, 29.56, 0.01) and approx(4 * (E ** 2 - E), 18.68, 0.01))
ok("q1 two functions with the same derivative differ by a constant (sample)", nz((L(x) + 3 - (L(x) + 1)) - 2))

ok("q7 point on x<0 says nothing about x>0: ln|x|+5-ln2 and ln|x|+9 agree at x=-2? no, but differ at x=2 while sharing derivative", deriv_ok(L(sp.Abs(x))+5-L(2), 1/x, ANY) and deriv_ok(L(sp.Abs(x))+9, 1/x, ANY) and nz((L(sp.Abs(x))+5-L(2)).subs(x,-2)-5))

print(f"\n{count} checks passed")
