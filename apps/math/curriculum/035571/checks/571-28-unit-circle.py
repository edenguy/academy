"""Checks for lesson 28 (571-28-unit-circle.md). Run: python3 -I 571-28-unit-circle.py

Every numeric answer in the lesson is recomputed here and asserted.
Decimal answers are asserted at the rounding the lesson states (two places).
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


R = sp.Rational
pi, sqrt = sp.pi, sp.sqrt


def deg(d):
    return sp.rad(d)


def r2(expr):
    """value rounded to two places, as a string"""
    return f"{float(sp.N(expr, 30)):.2f}"


def adeg(expr):
    return sp.deg(expr)


# --- explanation ---
a = sp.symbols("alpha", positive=True)
ok("tan = sin/cos", sp.simplify(sp.tan(a) - sp.sin(a) / sp.cos(a)) == 0)
ok("sin(90-a)=cos a", sp.simplify(sp.sin(pi / 2 - a) - sp.cos(a)) == 0)
ok("cos(90-a)=sin a", sp.simplify(sp.cos(pi / 2 - a) - sp.sin(a)) == 0)
table = {30: (R(1, 2), sqrt(3) / 2, 1 / sqrt(3)), 45: (sqrt(2) / 2, sqrt(2) / 2, 1), 60: (sqrt(3) / 2, R(1, 2), sqrt(3))}
for d, (s, c, t) in table.items():
    ok(f"special angle {d}", sp.sin(deg(d)) == s and sp.cos(deg(d)) == c and sp.simplify(sp.tan(deg(d)) - t) == 0)
ok("sqrt3/3", sp.simplify(1 / sqrt(3) - sqrt(3) / 3) == 0)
ok("0.707 approx", f"{float(sqrt(2) / 2):.3f}" == "0.707")
conv = {0: 0, 30: pi / 6, 45: pi / 4, 60: pi / 3, 90: pi / 2, 180: pi, 270: 3 * pi / 2, 360: 2 * pi}
ok("degree-radian table", all(deg(d) == r for d, r in conv.items()))
axis = {0: (0, 1), pi / 2: (1, 0), pi: (0, -1), 3 * pi / 2: (-1, 0), 2 * pi: (0, 1)}
ok("axis values", all(sp.sin(x) == s and sp.cos(x) == c for x, (s, c) in axis.items()))
for q, d, signs in [(1, 40, (1, 1, 1)), (2, 130, (1, -1, -1)), (3, 220, (-1, -1, 1)), (4, 310, (-1, 1, -1))]:
    v = (sp.sin(deg(d)), sp.cos(deg(d)), sp.tan(deg(d)))
    ok(f"signs quadrant {q}", tuple(sp.sign(sp.N(t)) for t in v) == signs)
x = sp.symbols("x", real=True)
ok("period 2pi", sp.simplify(sp.sin(x + 2 * pi) - sp.sin(x)) == 0 and sp.simplify(sp.cos(x + 2 * pi) - sp.cos(x)) == 0)
ok("150 deg", sp.sin(deg(150)) == R(1, 2) and sp.cos(deg(150)) == -sqrt(3) / 2)

# --- examples ---
ok("E1", r2(12 * sp.sin(deg(35))) == "6.88" and r2(12 * sp.cos(deg(35))) == "9.83")
ok("E1 check", f"{6.88**2 + 9.83**2:.2f}" == "143.96")
al = sp.atan(R(5, 12))
ok("E2", r2(adeg(al)) == "22.62" and r2(90 - adeg(al)) == "67.38")
ok("E3", deg(150) == 5 * pi / 6 and sp.sin(5 * pi / 6) == R(1, 2) and sp.cos(5 * pi / 6) == -sqrt(3) / 2
   and sp.simplify(sp.tan(5 * pi / 6) + 1 / sqrt(3)) == 0)
ok("E4", deg(210) == 7 * pi / 6 and 2 * pi / 3 * 6 == 4 * pi and r2(4 * pi) == "12.57")
# E5: right angle at D, D on circle radius Rr, A on the tangent
Rr = sp.symbols("R", positive=True)
AD = Rr * sp.tan(a)
ok("E5 AO=R/cos", sp.simplify(sp.sqrt(Rr**2 + AD**2) - Rr / sp.cos(a)).subs(a, R(7, 10)).evalf() < 1e-12
   and sp.simplify((Rr**2 + AD**2) - (Rr / sp.cos(a)) ** 2) == 0)
ok("E6", r2(5 / sp.tan(deg(20))) == "13.74" and r2(5 / sp.sin(deg(20))) == "14.62")

# --- practice ---
ok("A1", r2(9 * sp.tan(deg(28))) == "4.79" and r2(9 / sp.cos(deg(28))) == "10.19")
ok("A2", r2(adeg(sp.asin(R(6, 10)))) == "36.87")
ok("A3", deg(135) == 3 * pi / 4 and adeg(5 * pi / 3) == 300)
ok("A4", deg(120) == 2 * pi / 3 and sp.sin(2 * pi / 3) == sqrt(3) / 2 and sp.cos(2 * pi / 3) == -R(1, 2) and sp.tan(2 * pi / 3) == -sqrt(3))
ok("A5", deg(315) == 7 * pi / 4 and sp.sin(7 * pi / 4) == -sqrt(2) / 2 and sp.cos(7 * pi / 4) == sqrt(2) / 2 and sp.tan(7 * pi / 4) == -1)
ok("B1", r2(4 * sp.sin(deg(70))) == "3.76" and r2(4 * sp.cos(deg(70))) == "1.37")
ok("B2", sqrt(5**2 + 12**2) == 13 and r2(2 * adeg(al)) == "45.24" and r2(180 - 2 * adeg(al)) == "134.76")
ok("B3", 1 - R(-6, 10) ** 2 == R(64, 100) and R(8, 10) / R(-6, 10) == -R(4, 3))
ok("B4", r2(8 * sp.cos(deg(50))) == "5.14" and r2(16 * sp.cos(deg(50))) == "10.28" and r2(8 * sp.sin(deg(50))) == "6.13"
   and r2(64 * sp.sin(deg(50)) * sp.cos(deg(50))) == "31.51")
k, r = sp.symbols("k r", positive=True)
# C1: B=(0,0), A=(k,0), C=(0,k tan a)
ok("C1 AC=k/cos", sp.simplify(k**2 + (k * sp.tan(a)) ** 2 - (k / sp.cos(a)) ** 2) == 0)
# C2: isosceles triangle, base CB on the x axis, M=(0,0), incentre O=(0,r), base angle 2a
CM = r / sp.tan(a)
C = sp.Matrix([-CM, 0])
O = sp.Matrix([0, r])
ok("C2(1) CO=r/sin", sp.simplify((C - O).dot(C - O) - (r / sp.sin(a)) ** 2) == 0)
AC = CM / sp.cos(2 * a)
A = sp.Matrix([0, CM * sp.tan(2 * a)])
ok("C2(2) AC", sp.simplify((A - C).dot(A - C) - AC**2) == 0)
# the circle centred O radius r really touches AC: distance from O to line AC equals r
num = sp.Abs((A[0] - C[0]) * (C[1] - O[1]) - (C[0] - O[0]) * (A[1] - C[1])) / AC
ok("C2 incircle touches AC", abs(float(num.subs({r: 2, a: R(4, 10)})) - 2) < 1e-12)
h = 20 / (1 / sp.tan(deg(40)) - 1 / sp.tan(deg(60)))
ok("C3", r2(h) == "32.55")

# --- self check ---
ok("Q1", 20 * sp.sin(deg(30)) == 10)
ok("Q2", deg(240) == 4 * pi / 3)
ok("Q3", sp.sin(pi) == 0 and sp.cos(pi) == -1)
ok("Q5", sp.cos(4 * pi / 3) == -R(1, 2))
ok("Q6", sp.cos(pi / 2) == 0)

print(f"\n{count} checks passed")
