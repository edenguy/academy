"""Checks for lesson 571-55-extremum-trig.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-55-extremum-trig.py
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

I2 = sp.Interval.open(0, pi/2)


def z(e):
    return sp.simplify(e) == 0


def zt(e):
    return sp.simplify(sp.expand_trig(e)) == 0


def near(a, b, tol=5e-3):
    return abs(float(a) - float(b)) < tol


# ---- explanation ----
ok("s4 cos = 1/2 in domain", sp.solveset(2*cos(x) - 1, x, I2) == sp.FiniteSet(pi/3))
ok("s4 sign 2cos x - 1", signs(2*cos(x) - 1, [R(1, 2), R(3, 2)]) == [1, -1])
ok("s4 tan = 3/4 triangle", sin(sp.atan(R(3, 4))) == R(3, 5) and cos(sp.atan(R(3, 4))) == R(4, 5))
ok("s5 identity", zt(100*sin(x)*cos(x) - 50*sin(2*x)))
ok("s5 max", (50*sin(2*x)).subs(x, pi/4) == 50)

# ---- examples ----
S = R(1, 2)*6*6*sin(x)
ok("e1 S", z(S - 18*sin(x)) and S.subs(x, pi/2) == 18)
ok("e1 S'", z(D(S) - 18*cos(x)) and sp.solveset(D(S), x, sp.Interval.open(0, pi)) == sp.FiniteSet(pi/2))
ok("e1 signs", signs(D(S), [1, 2]) == [1, -1])

P = 2*(10*cos(x) + 10*sin(x))
ok("e2 sides", z((10*cos(x))**2 + (10*sin(x))**2 - 100))
ok("e2 P'", z(D(P) - (-20*sin(x) + 20*cos(x))))
ok("e2 zero", sp.solveset(tan(x) - 1, x, I2) == sp.FiniteSet(pi/4) and D(P).subs(x, pi/4) == 0)
ok("e2 signs", signs(D(P), [R(1, 2), 1]) == [1, -1])
ok("e2 value", z(P.subs(x, pi/4) - 20*sqrt(2)) and near(20*sqrt(2), 28.28))
ok("e2 area", zt(10*cos(x)*10*sin(x) - 50*sin(2*x)))

S = (4 + 4 + 8*cos(x))*4*sin(x)/2
ok("e3 S", z(S - 16*sin(x)*(1 + cos(x))))
ok("e3 S'", z(D(S) - 16*(2*cos(x) - 1)*(cos(x) + 1)))
ok("e3 quadratic", sp.expand(2*t**2 + t - 1 - (2*t - 1)*(t + 1)) == 0)
ok("e3 zero", D(S).subs(x, pi/3) == 0)
ok("e3 signs", signs(D(S), [R(1, 2), R(5, 4)]) == [1, -1])
ok("e3 value", z(S.subs(x, pi/3) - 12*sqrt(3)) and near(12*sqrt(3), 20.78))

leg = 4*sin(pi/2 - x)
ok("e4 leg", z(leg - 4*cos(x)))
S = R(1, 2)*leg**2*sin(2*x)
ok("e4 S", zt(S - 16*sin(x)*cos(x)**3))
S = 16*sin(x)*cos(x)**3
ok("e4 S'", z(D(S) - 16*cos(x)**2*(cos(x)**2 - 3*sin(x)**2)))
ok("e4 rewrite", z(cos(x)**2 - 3*sin(x)**2 - (1 - 4*sin(x)**2)))
ok("e4 zero", D(S).subs(x, pi/6) == 0 and tan(pi/6) == 1/sqrt(3))
ok("e4 signs", signs(D(S), [R(1, 4), 1]) == [1, -1])
ok("e4 value", z(S.subs(x, pi/6) - 3*sqrt(3)) and near(3*sqrt(3), 5.20))
ok("e4 equilateral", 2*(pi/6) == pi/3 and pi/2 - pi/6 == pi/3)

a, b = sp.symbols("a b", positive=True)
AB = a/cos(x) + b/sin(x)
L = AB.subs(a, 2*b)
ok("e5 pieces", z(D(1/cos(x)) - sin(x)/cos(x)**2) and z(D(1/sin(x)) + cos(x)/sin(x)**2))
ok("e5 L'", z(D(L) - b*(2*sin(x)**3 - cos(x)**3)/(sin(x)**2*cos(x)**2)))
x0 = sp.atan(2**R(-1, 3))
ok("e5 zero", z(D(L).subs(x, x0)))
ok("e5 x0", near(tan(x0), 0.794, 1e-3) and near(x0, 0.671, 1e-3) and near(x0*180/pi, 38.4, 0.05))
ok("e5 signs", signs(D(L).subs(b, 1), [R(1, 2), 1]) == [-1, 1])
ok("e5 cos sin", near(cos(x0), 0.783, 1e-3) and near(sin(x0), 0.622, 1e-3))
Lmin = L.subs(x, x0)
ok("e5 Lmin exact", abs(sp.N(Lmin/b - (1 + 2**R(2, 3))**R(3, 2), 30)) < 1e-25)
ok("e5 Lmin approx", near(Lmin/b, 4.162, 1e-3))
ok("e5 b", near(8/(Lmin/b), 1.92))

# ---- practice ----
ok("a1", z(R(1, 2)*5*8*sin(x) - 20*sin(x)) and (20*sin(x)).subs(x, pi/2) == 20)
ok("a2", zt(R(1, 2)*6*sin(x)*6*cos(x) - 9*sin(2*x)) and (9*sin(2*x)).subs(x, pi/4) == 9)

L3 = 3*sin(x) + 4*cos(x)
x3 = sp.atan(R(3, 4))
ok("a3 L'", z(D(L3) - (3*cos(x) - 4*sin(x))) and z(D(L3).subs(x, x3)))
ok("a3 x", near(x3, 0.644, 1e-3))
ok("a3 signs", signs(D(L3), [R(1, 2), 1]) == [1, -1])
ok("a3 value", z(L3.subs(x, x3) - 5))

S4 = sin(x)**2*cos(x)
x4 = sp.atan(sqrt(2))
ok("a4 S'", z(D(S4) - sin(x)*(2*cos(x)**2 - sin(x)**2)))
ok("a4 rewrite", z(2*cos(x)**2 - sin(x)**2 - (2 - 3*sin(x)**2)))
ok("a4 zero", z(D(S4).subs(x, x4)) and near(x4, 0.955, 1e-3))
ok("a4 signs", signs(D(S4), [R(1, 2), R(5, 4)]) == [1, -1])
ok("a4 sin cos", z(sin(x4)**2 - R(2, 3)) and z(cos(x4) - 1/sqrt(3)))
ok("a4 value", z(S4.subs(x, x4) - 2*sqrt(3)/9) and near(2*sqrt(3)/9, 0.385, 1e-3))

Lb = 2*sin(x) + 2*cos(x)
ok("b1 zero", D(Lb).subs(x, pi/4) == 0)
ok("b1 values", Lb.subs(x, 0) == 2 and Lb.subs(x, pi/2) == 2 and z(Lb.subs(x, pi/4) - 2*sqrt(2)) and near(2*sqrt(2), 2.83))

ok("b2 area", zt(10*cos(x)*5*sin(x) - 25*sin(2*x)) and (25*sin(2*x)).subs(x, pi/4) == 25)
Pb = 2*(10*cos(x) + 5*sin(x))
xb = sp.atan(R(1, 2))
ok("b2 P'", z(D(Pb) - (-20*sin(x) + 10*cos(x))) and z(D(Pb).subs(x, xb)))
ok("b2 x", near(xb, 0.464, 1e-3))
ok("b2 signs", signs(D(Pb), [R(1, 4), 1]) == [1, -1])
ok("b2 sin cos", z(sin(xb) - 1/sqrt(5)) and z(cos(xb) - 2/sqrt(5)))
ok("b2 value", z(Pb.subs(x, xb) - 10*sqrt(5)) and near(10*sqrt(5), 22.36))
ok("b2 different angles", xb != pi/4)

# tangent at P: X cos x + Y sin x = 1
X, Y = sp.symbols("X Y", real=True)
tl = X*cos(x) + Y*sin(x) - 1
ok("b3 tangent through P", z(tl.subs({X: cos(x), Y: sin(x)})))
ok("b3 intercepts", sp.solve(tl.subs(Y, 0), X) == [1/cos(x)] and sp.solve(tl.subs(X, 0), Y) == [1/sin(x)])
ok("b3 area", zt(R(1, 2)/(cos(x)*sin(x)) - 1/sin(2*x)) and (1/sin(2*x)).subs(x, pi/4) == 1)
ok("b3 min", signs(D(1/sin(2*x)), [R(1, 2), 1]) == [-1, 1])

P4 = 2*(2*cos(x)) + 2*sin(2*x)
ok("b4 P'", zt(D(P4) - (-4)*(2*sin(x) - 1)*(sin(x) + 1)))
ok("b4 zero", D(P4).subs(x, pi/6) == 0)
ok("b4 signs", signs(D(P4), [R(1, 4), 1]) == [1, -1])
ok("b4 value", z(P4.subs(x, pi/6) - 3*sqrt(3)))

h = sp.symbols("h", positive=True)
CE = (h/2)/sin(x)
AF = h*cos(2*x)
g = CE - AF
ok("c1 g'", zt(D(g) - h*cos(x)*(8*sin(x)**3 - 1)/(2*sin(x)**2)))
ok("c1 zero", D(g).subs(x, pi/6) == 0 and pi/6 < pi/4)
ok("c1 signs", signs(D(g).subs(h, 1), [R(1, 4), R(7, 10)]) == [-1, 1])
BC = (h/2)/tan(pi/6)
rect = h*BC
tri = R(1, 2)*(h*cos(pi/3))*(h*sin(pi/3))
ok("c1 BC", z(BC - sqrt(3)*h/2))
ok("c1 areas", z(rect - sqrt(3)*h**2/2) and z(tri - sqrt(3)*h**2/8))
ok("c1 ratio", z(rect/tri - 4))

m = sp.symbols("m", positive=True)
ok("c2 m", sp.solve(R(1, 2)*m*(m/2)*sin(x) - 18, m**2) == [72/sin(x)])
DE2 = m**2 + m**2/4 - 2*m*(m/2)*cos(x)
ok("c2 cosine law", z(DE2 - m**2*(R(5, 4) - cos(x))))
Dx = (90 - 72*cos(x))/sin(x)
ok("c2 D", z(DE2.subs(m, sqrt(72/sin(x))) - Dx))
ok("c2 D'", z(D(Dx) - (72 - 90*cos(x))/sin(x)**2))
xc = sp.acos(R(4, 5))
ok("c2 zero", z(D(Dx).subs(x, xc)) and near(xc, 0.644, 1e-3))
ok("c2 signs", signs(D(Dx), [R(1, 2), 1, 2]) == [-1, 1, 1])
ok("c2 value", z(Dx.subs(x, xc) - 54) and z(sqrt(54) - 3*sqrt(6)) and near(3*sqrt(6), 7.35))
ok("c2 arithmetic", 90 - 72*R(4, 5) == R(162, 5) and R(162, 5)/R(3, 5) == 54)

# ---- self-check ----
ok("sc3", (7*sin(2*x)).subs(x, pi/4) == 7)
ok("sc4", sp.solveset(6*(2*cos(x) - 1), x, I2) == sp.FiniteSet(pi/3) and signs(6*(2*cos(x) - 1), [1, R(5, 4)]) == [1, -1])
ok("sc5", z(R(1, 2)*4*6*sin(x) - 12*sin(x)))

print(f"\n{count} checks passed")
