"""Checks for lesson 571-54-extremum-rational-root.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-54-extremum-rational-root.py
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

a = sp.symbols("a", positive=True)
u = sp.symbols("u", positive=True)


def z(e):
    return sp.simplify(e) == 0


def roots(e, v=t):
    return set(sp.solve(sp.numer(sp.together(e)), v))


# ---- explanation ----
ok("expl split derivative", z(D(2*t + 32/t, t) - (2 - 32/t**2)))
ok("expl root product derivative", z(D(t*sqrt(12 - t), t) - (24 - 3*t)/(2*sqrt(12 - t))))
ok("expl S^2", sp.expand((2*t*sqrt(25 - t**2))**2 - 4*t**2*(25 - t**2)) == 0)
xp = sp.symbols("xp", positive=True)
ok("expl completing square", z(xp + 9/xp - ((sqrt(xp) - 3/sqrt(xp))**2 + 6)))
ok("expl min 6 at 3", (xp + 9/xp).subs(xp, 3) == 6 and sp.solve(D(xp + 9/xp, xp), xp) == [3])

# ---- examples ----
L = 2*t + 32/t
ok("ex1 L'", z(D(L, t) - 2*(t - 4)*(t + 4)/t**2) and roots(D(L, t)) == {-4, 4})
ok("ex1 signs", signs(D(L, t), [2, 6], t) == [-1, 1])
ok("ex1 value", L.subs(t, 4) == 16 and R(16, 4) == 4)

yint = (3/(2 - t)*(x - t)).subs(x, 0)
ok("ex2 line through (2,3)", z((3/(2 - t)*(x - t)).subs(x, 2) - 3))
ok("ex2 y-intercept", z(yint - 3*t/(t - 2)))
S = R(1, 2)*t*3*t/(t - 2)
ok("ex2 S", z(S - 3*t**2/(2*(t - 2))))
ok("ex2 S'", z(D(S, t) - 3*t*(t - 4)/(2*(t - 2)**2)) and roots(D(S, t)) == {0, 4})
ok("ex2 signs", signs(D(S, t), [3, 5], t) == [-1, 1])
ok("ex2 value", S.subs(t, 4) == 12 and yint.subs(t, 4) == 6)

S = t*sqrt(12 - t)
ok("ex3 zero", sp.solve(D(S, t), t) == [8])
ok("ex3 signs", signs(D(S, t), [4, 10], t) == [1, -1])
ok("ex3 value", S.subs(t, 8) == 16 and sqrt(12 - 8) == 2)

L = sqrt(t**2 + 4) + sqrt((6 - t)**2 + 1)
ok("ex4 L'", z(D(L, t) - (t/sqrt(t**2 + 4) - (6 - t)/sqrt((6 - t)**2 + 1))))
ok("ex4 squared eq", sp.expand(t**2*((6 - t)**2 + 1) - (6 - t)**2*(t**2 + 4) - (t**2 - 4*(6 - t)**2)) == 0)
ok("ex4 candidates", set(sp.solve(t**2 - 4*(6 - t)**2, t)) == {4, 12})
ok("ex4 t=4 solves", D(L, t).subs(t, 4) == 0 and R(4)/sqrt(20) - 2/sqrt(5) == 0)
ok("ex4 only zero in domain", sp.solveset(D(L, t), t, sp.Interval(0, 6)) == sp.FiniteSet(4))
ok("ex4 value", z(L.subs(t, 4) - 3*sqrt(5)))
ok("ex4 ends", L.subs(t, 0) == 2 + sqrt(37) and L.subs(t, 6) == sqrt(40) + 1)
ok("ex4 approx", [round(float(L.subs(t, v)), 2) for v in (0, 4, 6)] == [8.08, 6.71, 7.32])

f = a/(x - 1)**2 + 9
ok("ex5 asymptotes", sp.limit(f, x, oo) == 9 and sp.limit(f, x, -oo) == 9 and sp.limit(f, x, 1) == oo)
ok("ex5 C", f.subs(x, 2) == a + 9)
ok("ex5 f'", z(D(f) + 2*a/(x - 1)**3) and D(f).subs(x, 2) == -2*a)
tan_ = tangent(f, 2)
ok("ex5 tangent", sp.expand(tan_ - (-2*a*x + 5*a + 9)) == 0)
xA = sp.solve(tan_, x)[0]
yB = tan_.subs(x, 1)
ok("ex5 A, B", z(xA - (5*a + 9)/(2*a)) and sp.expand(yB - (3*a + 9)) == 0)
ok("ex5 AD", z(xA - 1 - (3*a + 9)/(2*a)))
S = R(1, 2)*(xA - 1)*yB
ok("ex5 S", z(S - (3*a + 9)**2/(4*a)) and z(S - 9*(a + 3)**2/(4*a)))
ok("ex5 S'", z(D(S, a) - 9*(a + 3)*(a - 3)/(4*a**2)) and sp.solve(D(S, a), a) == [3])
ok("ex5 signs", signs(D(S, a), [1, 5], a) == [-1, 1])
ok("ex5 min area", S.subs(a, 3) == 27)

# ---- practice ----
f = xp + 4/xp
ok("a1", sp.solve(D(f, xp), xp) == [2] and f.subs(xp, 2) == 4)
ok("a1 square", z(f - ((sqrt(xp) - 2/sqrt(xp))**2 + 4)))
ok("a1 signs", signs(D(f, xp), [1, 3], xp) == [-1, 1])

S = t*sqrt(6 - t)
ok("a2 S'", z(D(S, t) - (12 - 3*t)/(2*sqrt(6 - t))) and sp.solve(D(S, t), t) == [4])
ok("a2 values", S.subs(t, 0) == 0 and S.subs(t, 6) == 0 and S.subs(t, 4) == 4*sqrt(2) and round(float(4*sqrt(2)), 2) == 5.66)

Dq = (t - 2)**2 + t
ok("a3 D", sp.expand(Dq - (t**2 - 3*t + 4)) == 0 and sp.solve(D(Dq, t), t) == [R(3, 2)])
ok("a3 value", Dq.subs(t, R(3, 2)) == R(7, 4) and round(float(sqrt(7)/2), 2) == 1.32)

ok("a4", f.subs(xp, 1) == 5 and f.subs(xp, 5) == R(29, 5) and R(29, 5) == sp.Rational("5.8"))

L = 2*t + 8/t**2
ok("b1 L'", z(D(L, t) - 2*(t**3 - 8)/t**3) and sp.solve(D(L, t), t) == [2])
ok("b1 signs/value", signs(D(L, t), [1, 3], t) == [-1, 1] and L.subs(t, 2) == 6)

line = 4/(1 - t)*(x - t)
ok("b2 line", z(line.subs(x, 1) - 4) and z(line.subs(x, 0) - 4*t/(t - 1)))
L = t + 4*t/(t - 1)
ok("b2 L'", z(D(L, t) - (1 - 4/(t - 1)**2)) and z(D(L, t) - (t - 3)*(t + 1)/(t - 1)**2))
ok("b2 zeros", roots(D(L, t)) == {-1, 3} and signs(D(L, t), [2, 4], t) == [-1, 1])
ok("b2 value", L.subs(t, 3) == 9 and (4*t/(t - 1)).subs(t, 3) == 6)

S = 2*t*sqrt(25 - t**2)
ok("b3 S'", z(D(S, t) - 2*(25 - 2*t**2)/sqrt(25 - t**2)))
ok("b3 zero", sp.solveset(D(S, t), t, sp.Interval.open(0, 5)) == sp.FiniteSet(5/sqrt(2)))
ok("b3 value", z(S.subs(t, 5/sqrt(2)) - 25))
w = sp.symbols("w")
ok("b3 square way", sp.solve(D(4*w*(25 - w), w), w) == [R(25, 2)])

S = R(1, 2)*(12 - t)*sqrt(t)
ok("b4 S'", z(D(S, t) - (12 - 3*t)/(4*sqrt(t))) and sp.solve(D(S, t), t) == [4])
ok("b4 signs/value", signs(D(S, t), [1, 9], t) == [1, -1] and S.subs(t, 4) == 8)

f = t*sqrt(21 - t)
P = 2*(21 - t) + 2*f
ok("c1 f zeros", set(sp.solve(f, t)) == {0, 21})
ok("c1 f'", z(D(f, t) - (42 - 3*t)/(2*sqrt(21 - t))))
ok("c1 P'", z(D(P, t) - (-2 + (42 - 3*t)/sqrt(21 - t))))
ok("c1 substitution", sp.expand((42 - 3*t).subs(t, 21 - u**2) - (3*u**2 - 21)) == 0)
ok("c1 factor", sp.expand(3*u**2 - 2*u - 21 - (3*u + 7)*(u - 3)) == 0)
ok("c1 zero", sp.solveset(D(P, t), t, sp.Interval.open(0, 21)) == sp.FiniteSet(12))
ok("c1 signs", signs(D(P, t), [5, 17], t) == [1, -1])
ok("c1 A", f.subs(t, 12) == 36 and P.subs(t, 12) == 90)

ok("c2 intersections", set(sp.solve(x**3 - sqrt(x**3), x)) == {0, 1})
tt = sp.symbols("tt", positive=True)
ok("c2 B", z(sqrt((tt**2)**3) - tt**3))
S = R(1, 2)*(t - t**2)*t**3
ok("c2 S", sp.expand(S - (t**4 - t**5)/2) == 0)
ok("c2 S'", sp.expand(D(S, t) - t**3*(4 - 5*t)/2) == 0 and set(sp.solve(D(S, t), t)) == {0, R(4, 5)})
ok("c2 signs", signs(D(S, t), [R(1, 2), R(9, 10)], t) == [1, -1])
ok("c2 max area", S.subs(t, R(4, 5)) == R(128, 3125) and round(float(R(128, 3125)), 3) == 0.041)
ok("c2 d", sp.solve(D(t - t**2, t), t) == [R(1, 2)] and S.subs(t, R(1, 2)) == R(1, 64) and round(float(R(1, 64)), 3) == 0.016)

# c3: bagrut 2024-1 Q8 (two rectangular gardens)
k = sp.symbols("k", positive=True)
SB, SA = 2*t + 2, t*(k - 1 - t)
ok("c3 lengths", sp.simplify(SB/2 - (t + 1)) == 0 and sp.expand(SA - t*(k - (t + 1))) == 0)
Rr = SA/SB
ok("c3 R'", sp.simplify(D(Rr, t) - (k - (t + 1)**2)/(2*(t + 1)**2)) == 0)
ok("c3 zero", sp.simplify(D(Rr, t).subs(t, sqrt(k) - 1)) == 0)
for kv in [R(3, 2), 4, 9, 30]:
    tv = sqrt(kv) - 1
    assert 0 < tv < kv - 1
    assert D(Rr, t).subs({k: kv, t: tv/2}) > 0 and D(Rr, t).subs({k: kv, t: (tv + kv - 1)/2}) < 0
    assert sp.simplify(D(SB/SA, t).subs({k: kv, t: tv})) == 0
    assert D(SB/SA, t).subs({k: kv, t: tv/2}) < 0 and D(SB/SA, t).subs({k: kv, t: (tv + kv - 1)/2}) > 0
ok("c3 in domain, max of A/B, min of B/A (sampled k)", True)

# ---- self-check ----
ok("sc1", z(D(t + 25/t, t) - (1 - 25/t**2)) and roots(D(t + 25/t, t)) == {-5, 5})
ok("sc2", (2*(t + 25/t)).subs(t, 5) == 20)
ok("sc4", signs((t - 5)/(t - 1)**2, [3, 7], t) == [-1, 1])

print(f"\n{count} checks passed")
