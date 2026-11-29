"""Checks for lesson 33 (571-33-trig-identities.md). Run: python3 -I 571-33-trig-identities.py

Every identity used is verified symbolically, every equation's full
solution set on the stated interval is recomputed, and every numeric
answer is asserted (decimals at the two-decimal rounding the lesson states).
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


R = sp.Rational
sqrt = sp.sqrt
pi = sp.pi
deg = lambda v: pi * v / 180
sin = lambda v: sp.sin(deg(v))
cos = lambda v: sp.cos(deg(v))
tan = lambda v: sp.tan(deg(v))
asin = lambda v: sp.asin(v) * 180 / pi
acos = lambda v: sp.acos(v) * 180 / pi
a, b, x, u, v = sp.symbols("alpha beta x u v", real=True)
P = sp.Point


def r2(e):
    return f"{float(sp.N(e, 30)):.2f}"


def r3(e):
    return f"{float(sp.N(e, 30)):.3f}"


def ident(lhs, rhs):
    return sp.simplify(sp.expand_trig(lhs - rhs)) == 0


def near(p, q, tol=1e-10):
    return abs(sp.N(p - q, 30)) < tol


def in_interval(eq, lo, hi):
    return sorted(sp.solveset(eq, x, sp.Interval(lo, hi)), key=lambda t: float(t))


def angle(P1, V, P2):
    return sp.acos(((P1 - V).dot(P2 - V)) / (V.distance(P1) * V.distance(P2))) * 180 / pi


# --- section 1 ---
ok("sin(30+60) != sin30 + sin60", sin(90) == 1 and r2(sin(30) + sin(60)) == "1.37")

# --- sum and difference identities ---
ok("sin(a+b)", ident(sp.sin(a + b), sp.sin(a) * sp.cos(b) + sp.cos(a) * sp.sin(b)))
ok("sin(a-b)", ident(sp.sin(a - b), sp.sin(a) * sp.cos(b) - sp.cos(a) * sp.sin(b)))
ok("cos(a+b)", ident(sp.cos(a + b), sp.cos(a) * sp.cos(b) - sp.sin(a) * sp.sin(b)))
ok("cos(a-b)", ident(sp.cos(a - b), sp.cos(a) * sp.cos(b) + sp.sin(a) * sp.sin(b)))
# proof steps
PQ2 = (sp.cos(a) - sp.cos(b)) ** 2 + (sp.sin(a) - sp.sin(b)) ** 2
ok("proof: PQ^2", sp.simplify(PQ2 - (2 - 2 * (sp.cos(a) * sp.cos(b) + sp.sin(a) * sp.sin(b)))) == 0)
ok("proof: P'Q'^2", sp.simplify((sp.cos(u) - 1) ** 2 + sp.sin(u) ** 2 - (2 - 2 * sp.cos(u))) == 0)
ok("derive: sin(a+b) = cos((90-a)-b)", ident(sp.sin(a + b), sp.cos((pi / 2 - a) - b)))

# --- double angle ---
ok("sin 2a", ident(sp.sin(2 * a), 2 * sp.sin(a) * sp.cos(a)))
ok("cos 2a, three forms", ident(sp.cos(2 * a), sp.cos(a) ** 2 - sp.sin(a) ** 2) and ident(sp.cos(2 * a), 2 * sp.cos(a) ** 2 - 1)
   and ident(sp.cos(2 * a), 1 - 2 * sp.sin(a) ** 2))
ok("cos^2, sin^2 from cos 2a", ident(sp.cos(a) ** 2, (1 + sp.cos(2 * a)) / 2) and ident(sp.sin(a) ** 2, (1 - sp.cos(2 * a)) / 2))
ok("k sin 2a is largest at 45", sin(2 * 45) == 1)

# --- sum to product ---
ok("sin a + sin b", ident(sp.sin(a) + sp.sin(b), 2 * sp.sin((a + b) / 2) * sp.cos((a - b) / 2)))
ok("sin a - sin b", ident(sp.sin(a) - sp.sin(b), 2 * sp.sin((a - b) / 2) * sp.cos((a + b) / 2)))
ok("cos a + cos b", ident(sp.cos(a) + sp.cos(b), 2 * sp.cos((a + b) / 2) * sp.cos((a - b) / 2)))
ok("cos a - cos b", ident(sp.cos(a) - sp.cos(b), -2 * sp.sin((a + b) / 2) * sp.sin((a - b) / 2)))
ok("sin(u+v) + sin(u-v)", ident(sp.sin(u + v) + sp.sin(u - v), 2 * sp.sin(u) * sp.cos(v)))

# --- examples ---
ok("E1 sin75", sp.simplify(sin(75) - (sqrt(6) + sqrt(2)) / 4) == 0)
ok("E1 cos75", sp.simplify(cos(75) - (sqrt(6) - sqrt(2)) / 4) == 0)
ok("E1 cos15", sp.simplify(cos(15) - (sqrt(6) + sqrt(2)) / 4) == 0)
ok("E1 lesson-30 ratio", sp.simplify(sqrt(6) / (2 * (sqrt(6) - sqrt(2)) / 4) - (3 + sqrt(3))) == 0 and sp.simplify(sqrt(6) / (2 * cos(75)) - 3 - sqrt(3)) == 0)
s_, c_ = R(3, 5), R(4, 5)
ok("E2 a", 2 * s_ * c_ == R(24, 25) and 1 - 2 * s_**2 == R(7, 25) and near(sp.sin(2 * sp.asin(s_)), R(24, 25)))
ok("E2 b", 2 * s_ * (-c_) == -R(24, 25) and near(sp.sin(2 * (pi - sp.asin(s_))), -R(24, 25)) and near(sp.cos(2 * (pi - sp.asin(s_))), R(7, 25)))
ok("E3 a", ident((sp.sin(a) + sp.cos(a)) ** 2, 1 + sp.sin(2 * a)))
ok("E3 b", ident(sp.cos(a) ** 4 - sp.sin(a) ** 4, sp.cos(2 * a)))
ok("E4", in_interval(sp.sin(2 * x) - sp.sin(x), 0, 2 * pi) == [0, pi / 3, pi, 5 * pi / 3, 2 * pi])
t = sp.symbols("t")
ok("E5 quadratic", sorted(sp.solve(2 * t**2 - 3 * t + 1, t)) == [R(1, 2), 1])
ok("E5", in_interval(sp.cos(2 * x) + 3 * sp.sin(x) - 2, 0, 2 * pi) == [pi / 6, pi / 2, 5 * pi / 6])
# E6 (2025/6 Q5 b)
ok("E6 quadratic", sorted(sp.solve(2 * sqrt(3) * t**2 - t - sqrt(3), t), key=float) == [-1 / sqrt(3), sqrt(3) / 2] or
   [sp.simplify(z) for z in sorted(sp.solve(2 * sqrt(3) * t**2 - t - sqrt(3), t), key=float)] == [-sqrt(3) / 3, sqrt(3) / 2])
ok("E6 alpha", acos(sqrt(3) / 2) == 30)
r = sp.symbols("r", positive=True)
ok("E6 AC = sqrt3 CO at 30", sp.simplify(r / (tan(30) * cos(60)) - sqrt(3) * r / sin(30)) == 0)
# equilateral model: inradius 1, side 2*sqrt(3)
Ce, Be, Ae, Oe = P(0, 0), P(2 * sqrt(3), 0), P(sqrt(3), 3), P(sqrt(3), 1)
ok("E6 model", sp.simplify(Ae.distance(Ce) - sqrt(3) * Oe.distance(Ce)) == 0 and sp.Line(Ae, Ce).distance(Oe) == 1)

# --- practice ---
ok("A1", sp.simplify(sin(15) - (sqrt(6) - sqrt(2)) / 4) == 0)
ok("A2", near(sin(40) * cos(20) + cos(40) * sin(20), sqrt(3) / 2) and near(cos(70) * cos(10) + sin(70) * sin(10), R(1, 2)))
ok("A3", 2 * R(12, 13) * R(5, 13) == R(120, 169) and 2 * R(25, 169) - 1 == -R(119, 169) and r2(acos(R(5, 13))) == "67.38")
ok("A4", near(2 * sin(15) * cos(15), R(1, 2)) and near(sp.cos(pi / 8) ** 2 - sp.sin(pi / 8) ** 2, sqrt(2) / 2) and near(1 - 2 * sin(15) ** 2, sqrt(3) / 2))
ok("B1", ident(sp.sin(a + b) * sp.sin(a - b), sp.sin(a) ** 2 - sp.sin(b) ** 2))
ok("B2 quadratic", sorted(sp.solve(2 * t**2 - t - 1, t)) == [-R(1, 2), 1])
ok("B2", in_interval(sp.cos(2 * x) - sp.cos(x), 0, 2 * pi) == [0, 2 * pi / 3, 4 * pi / 3, 2 * pi])
ok("B3 identity", ident(sp.sin(3 * x) + sp.sin(x), 2 * sp.sin(2 * x) * sp.cos(x)))
ok("B3", in_interval(sp.sin(3 * x) + sp.sin(x), 0, pi) == [0, pi / 2, pi])
ok("B4 a", ident(sp.sin(x) + sp.cos(x), sqrt(2) * sp.sin(x + pi / 4)))
ok("B4 b", sp.maximum(sp.sin(x) + sp.cos(x), x, sp.Interval(0, 2 * pi)) == sqrt(2))
ok("B4 c", in_interval(sp.sin(x) + sp.cos(x) - 1, 0, 2 * pi) == [0, pi / 2, 2 * pi])
ok("B5 a", ident(R(1, 2) * 10 * sp.sin(a) * 10 * sp.cos(a), 25 * sp.sin(2 * a)))
ok("B5 b, c", 25 * sin(90) == 25 and 25 * sin(30) == R(25, 2) and 25 * sin(150) == R(25, 2))

# C1 (2024/6 Q5 b), k = 1
al = asin(R(3, 4)) / 2
ok("C1 area expression", ident(R(1, 2) * R(4, 3) * sp.sin(a) * sp.cos(a), sp.sin(2 * a) / 3))
ok("C1 sin 2a", sp.solve(sp.Eq(t / 3, R(1, 4)), t) == [R(3, 4)])
ok("C1 angles", r2(asin(R(3, 4))) == "48.59" and r2(180 - asin(R(3, 4))) == "131.41" and r2(al) == "24.30")
# model: P=(0,0), A on the y axis, B on the negative x axis, AB = 1
alr = al * pi / 180
Pm = P(0, 0); Am = P(0, sp.cos(alr)); Bm = P(-sp.sin(alr), 0); Dm = P(sp.sin(alr) / 3, 0)
ok("C1 model", near(Am.distance(Bm), 1) and near(angle(Bm, Am, Pm), al) and near(Bm.distance(Pm), 3 * Pm.distance(Dm)))
ok("C1 model area = 1/4", near(sp.Abs(sp.Triangle(Am, Bm, Dm).area), R(1, 4)))
Cm = Dm * 2 - Am  # D is the midpoint of AC
ok("C1 model alpha < beta, E on BC", near(angle(Am, Bm, Pm), 90 - al) and al < 45 and
   0 < float(sp.N(sp.Line(Am, Pm).intersection(sp.Line(Bm, Cm))[0].distance(Bm) / Bm.distance(Cm))) < 1)

# C2 (2025/1 Q5), R = 1
ok("C2 a", ident(1 / (sp.sin(b) * sp.cos(b)), 2 / sp.sin(2 * b)))
ok("C2 b", sp.solve(sp.Eq(2 / t, R(5, 2)), t) == [R(4, 5)] and r2(asin(R(4, 5))) == "53.13" and r2(asin(R(4, 5)) / 2) == "26.57")
ok("C2 c identity", ident(2 * sp.sin(2 * b) / sp.tan(b), 4 * sp.cos(b) ** 2))
ok("C2 c", sqrt(1 - R(16, 25)) == R(3, 5) and (1 + R(3, 5)) / 2 == R(4, 5) and 4 * R(4, 5) == R(16, 5))
ok("C2 d BC, tan", 16 * R(4, 5) == R(64, 5) and sqrt(R(1, 5) / R(4, 5)) == R(1, 2))
ok("C2 d BC^2", R(5, 2) ** 2 + 16 - 2 * R(5, 2) * 4 * R(3, 5) == R(41, 4))
Rv = R(64, 5) / sqrt(R(41, 4))
ok("C2 d R", sp.simplify(Rv - R(128, 5) / sqrt(41)) == 0 and r2(Rv) == "4.00" and r3(Rv) == "3.998")
# model with R = 1: A=(0,0), E=(2,0), O=(2,1), C=(4,0); B on the second tangent with BO perpendicular to AO
Aq, Eq_, Oq, Cq = P(0, 0), P(2, 0), P(2, 1), P(4, 0)
Bq = R(5, 2) * P(R(3, 5), R(4, 5))  # direction at angle 2*beta, cos = 3/5, sin = 4/5
ok("C2 model", sp.Line(Aq, Bq).distance(Oq) == 1 and (Bq - Oq).dot(Aq - Oq) == 0 and Aq.distance(Bq) == R(5, 2))
ok("C2 model ratio", sp.Abs(sp.Triangle(Aq, Bq, Cq).area) / sp.Abs(sp.Triangle(Aq, Oq, Bq).area) == R(16, 5))
ok("C2 model circumradius scale", sp.simplify(sp.Triangle(Aq, Bq, Cq).circumradius * Rv - 8) == 0)

# C3
bb = sp.symbols("b", positive=True)
ok("C3 a", ident(R(1, 2) * 2 * bb * sp.sin(a) * bb * sp.cos(a), bb**2 * sp.sin(2 * a) / 2))
ok("C3 c sin", sp.solve(sp.Eq(50 * t, 30), t) == [R(3, 5)])
A1 = asin(R(3, 5))
ok("C3 c angles", r2(A1) == "36.87" and r2(180 - A1) == "143.13" and r2(A1 / 2) == "18.43" and r2(90 - A1 / 2) == "71.57")
ok("C3 c bases", r2(20 * sp.sin(deg(A1 / 2))) == "6.32" and r2(20 * sp.sin(deg(90 - A1 / 2))) == "18.97")
ok("C3 c bases exact", near(20 * sp.sin(deg(A1 / 2)), 2 * sqrt(10)) and near(20 * sp.sin(deg(90 - A1 / 2)), 6 * sqrt(10)))

# --- self check ---
ok("Q1", sp.cos(0) == 1 and sp.cos(0) + sp.cos(0) == 2)
ok("Q2", near(cos(20) * cos(40) - sin(20) * sin(40), R(1, 2)))
ok("Q3", 2 * R(1, 9) - 1 == -R(7, 9))
ok("Q6", ident(sp.cos(5 * x) + sp.cos(x), 2 * sp.cos(3 * x) * sp.cos(2 * x)))

print(f"\n{count} checks passed")
