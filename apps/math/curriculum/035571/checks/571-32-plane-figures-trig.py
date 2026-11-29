"""Checks for lesson 32 (571-32-plane-figures-trig.md). Run: python3 -I 571-32-plane-figures-trig.py

Every numeric answer is recomputed; decimal answers are asserted at the
two-decimal rounding the lesson states. Quadrilaterals are rebuilt from
coordinates and measured.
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
deg = lambda v: sp.pi * v / 180
sin = lambda v: sp.sin(deg(v))
cos = lambda v: sp.cos(deg(v))
tan = lambda v: sp.tan(deg(v))
acos = lambda v: sp.acos(v) * 180 / sp.pi
asin = lambda v: sp.asin(v) * 180 / sp.pi
P = sp.Point


def r2(e):
    return f"{float(sp.N(e, 30)):.2f}"


def r4(e):
    return f"{float(sp.N(e, 30)):.4f}"


def near(x, y, tol=1e-10):
    return abs(sp.N(x - y, 30)) < tol


def angle(P1, V, P2):
    return sp.acos(((P1 - V).dot(P2 - V)) / (V.distance(P1) * V.distance(P2))) * 180 / sp.pi


def sarea(*pts):  # shoelace, signed (positive for counter-clockwise order)
    n = len(pts)
    return sum(pts[i].x * pts[(i + 1) % n].y - pts[(i + 1) % n].x * pts[i].y for i in range(n)) / 2


def area(*pts):
    return sp.Abs(sarea(*pts))


# --- formulas ---
a, b, t = sp.symbols("a b t", positive=True)
A0, B0, D0 = P(0, 0), P(a, 0), P(b * sp.cos(t), b * sp.sin(t))
C0 = B0 + D0
ok("parallelogram area", sp.simplify(sarea(A0, B0, C0, D0) - a * b * sp.sin(t)) == 0)
ok("parallelogram d1", sp.simplify(B0.distance(D0) ** 2 - (a**2 + b**2 - 2 * a * b * sp.cos(t))) == 0)
ok("parallelogram d2", sp.simplify(A0.distance(C0) ** 2 - (a**2 + b**2 + 2 * a * b * sp.cos(t))) == 0)
p, q, u, v = sp.symbols("p q u v", positive=True)
ok("diagonal area factorisation", sp.expand(p * u + q * u + q * v + p * v - (p + q) * (u + v)) == 0)
# quadrilateral with diagonals meeting at origin at angle t
Aq, Cq = P(-p, 0), P(q, 0)
Bq, Dq = P(-u * sp.cos(t), -u * sp.sin(t)), P(v * sp.cos(t), v * sp.sin(t))
ok("S = d1 d2 sin(theta)/2", sp.simplify(sarea(Aq, Bq, Cq, Dq) - (p + q) * (u + v) * sp.sin(t) / 2) == 0)
# kite: A=(0,h1) ... two congruent triangles
x, y1, y2 = sp.symbols("x y1 y2", positive=True)
Ak, Bk, Ck, Dk = P(0, y1), P(x, 0), P(0, -y2), P(-x, 0)
ok("kite: congruent halves, perpendicular diagonals", sp.simplify(sarea(Ak, Bk, Ck) + sarea(Ak, Dk, Ck)) == 0 and (Ak - Ck).dot(Bk - Dk) == 0)

# --- examples ---
ok("E1 area", sp.simplify(60 * sin(60) - 30 * sqrt(3)) == 0 and r2(30 * sqrt(3)) == "51.96")
ok("E1 diagonals", 136 - 120 * cos(60) == 76 and r2(sqrt(76)) == "8.72" and 136 - 120 * cos(120) == 196)
ok("E2 height, AB", sp.simplify(5 * sin(60) - 5 * sqrt(3) / 2) == 0 and r2(5 * sin(60)) == "4.33" and 4 + 2 * 5 * cos(60) == 9)
ok("E2 area", sp.simplify(R(13, 2) * 5 * sqrt(3) / 2 - 65 * sqrt(3) / 4) == 0 and r2(65 * sqrt(3) / 4) == "28.15")
ok("E2 diagonal", 81 + 25 - 90 * cos(60) == 61 and r2(sqrt(61)) == "7.81")
h2 = 5 * sqrt(3) / 2
ok("E2 model", sp.simplify(P(0, 0).distance(P(R(13, 2), h2)) ** 2) == 61 and area(P(0, 0), P(9, 0), P(R(13, 2), h2), P(R(5, 2), h2)) == 65 * sqrt(3) / 4)
S3 = 40 * sin(110)
AC3sq = 89 - 80 * cos(110)
ok("E3 area", r2(S3) == "37.59")
ok("E3 AC", r2(AC3sq) == "116.36" and r2(sqrt(AC3sq)) == "10.79")
ok("E3 BD", r2(2 * S3 / sqrt(AC3sq)) == "6.97")
# kite model: B=(0,0), A=(5,0), C at 110 deg distance 8; D = reflection of B in line AC
Bm, Am, Cm = P(0, 0), P(5, 0), P(8 * cos(110), 8 * sin(110))
Dm = Bm.reflect(sp.Line(Am, Cm))
ok("E3 model", near(Am.distance(Dm), 5) and near(Cm.distance(Dm), 8) and near(Bm.distance(Dm), 2 * S3 / sqrt(AC3sq)))
BD4 = 10 * sin(70) / sin(80)
BC4sq = BD4**2 + 36 - 12 * BD4 * cos(30)
ok("E4 BD", r2(BD4) == "9.54")
ok("E4 BC", r2(BC4sq) == "27.89" and r2(sqrt(BC4sq)) == "5.28")
ok("E4 area", r2(4 * BD4) == "38.17")
A4, B4 = P(0, 0), P(10, 0)
D4 = B4 + BD4 * P(-cos(30), sin(30))
C4 = D4 + P(6, 0)
ok("E4 model", near(angle(D4, A4, B4), 70) and near(B4.distance(C4) ** 2, BC4sq) and near(area(A4, B4, C4, D4), 4 * BD4))

# E5 (2026/6 Q5)
k, c = sp.symbols("k c", positive=True)
al = sp.symbols("alpha", positive=True)
ok("E5 a", sp.simplify(sp.sin(2 * al) / sp.sin(al) - 2 * sp.cos(al)) == 0)
eq = (2 * k * c) ** 2 + (2 * k) ** 2 - 2 * (2 * k * c) * (2 * k) * c - (R(6, 5) * k) ** 2
ok("E5 b", sp.solve(eq, c) == [R(4, 5)] and r2(acos(R(4, 5))) == "36.87")
ok("E5 c", R(6, 5) ** 2 + R(8, 5) ** 2 == 4 and r2(90 - acos(R(4, 5))) == "53.13")
half = (90 - acos(R(4, 5))) / 2
ok("E5 d tan half", near(sp.tan(half * sp.pi / 180), R(1, 2)) and r2(half) == "26.57")
ok("E5 d k", R(14) / (R(6, 5) * R(1, 2)) == R(70, 3) and r2(R(70, 3)) == "23.33")
# model with k = 1: D=(0,0), C=(2,0); A at distance 1.2 from D with angle ADC, cos = 0.6
Dt, Ct = P(0, 0), P(2, 0)
At = P(R(6, 5) * R(3, 5), R(6, 5) * R(4, 5))
Bt = At + P(1, 0)
ok("E5 model trapezoid", Bt.distance(Ct) == 1 and At.distance(Ct) == R(8, 5) and near(angle(At, Ct, Bt), acos(R(4, 5))))
Et = sp.Line(Dt, At).intersection(sp.Line(Ct, Bt))[0]
tri = sp.Triangle(Et, Dt, Ct)
ok("E5 model inradius = 0.6k, incentre on CA", tri.inradius == R(3, 5) and sp.Line(Ct, At).contains(tri.incenter))

# --- practice ---
ok("A1", 28 * sin(30) == 14)
ok("A2", sp.simplify(36 * sin(45) - 18 * sqrt(2)) == 0 and r2(18 * sqrt(2)) == "25.46" and r2(72 - 72 * cos(45)) == "21.09" and r2(sqrt(72 - 72 * cos(45))) == "4.59")
ok("A3", 89 - 80 * cos(60) == 49 and 89 - 80 * cos(120) == 129 and r2(sqrt(129)) == "11.36")
ok("A4", 24 * sin(90) == 24 and sqrt(52) == 2 * sqrt(13) and r2(sqrt(52)) == "7.21")
ok("B1", sqrt(25 - 9) == 4 and r2(acos(R(3, 5))) == "53.13" and 196 + 25 - 2 * 14 * 5 * R(3, 5) == 137 and r2(sqrt(137)) == "11.70" and 11**2 + 4**2 == 137)
ok("B2", sp.simplify(R(1, 2) * 160 * sin(60) - 40 * sqrt(3)) == 0 and r2(40 * sqrt(3)) == "69.28" and 89 - 80 * cos(60) == 49 and 89 + 40 == 129)
ok("B2 consistent with parallelogram area", near(7 * sqrt(129) * sp.sin(sp.acos((49 + 129 - 256) / (2 * 7 * sqrt(129)))), 40 * sqrt(3)))
h = 6 * sin(50)
BC = h / sin(70)
AB = 15 - 6 * cos(50) - BC * cos(70)
ok("B3", r2(h) == "4.60" and r2(BC) == "4.89" and r2(6 * cos(50)) == "3.86" and r2(BC * cos(70)) == "1.67" and r2(AB) == "9.47" and r2((15 + AB) * h / 2) == "56.24")
ok("B4 a", sp.expand((k**2 + 4 * k**2 - 4 * k**2 * c) + (k**2 + 4 * k**2 + 4 * k**2 * c)) == 10 * k**2)
ok("B4 b", sp.solve(5 + 4 * c - 7, c) == [R(1, 2)] and acos(R(1, 2)) == 60)

# C1 (2023/8 Q5)
ok("C1 a1 angles sum", sp.simplify(120 + (180 - 2 * al) + (2 * al - 120)) == 180)
# model: alpha = 75 (deg); build from triangle ACE with AC = k = 1
al0 = 75
C1p = P(0, 0); A1p = P(1, 0)
E1p = P(cos(120), sin(120))  # CE = CA = 1, angle ACE = 120
# B on ray EC beyond C with angle ACB = 60, angle ABC = 75: CB = sin(45)/sin(75)
CBlen = sin(45) / sin(75)
B1p = C1p - CBlen * E1p
# D on EA with DC parallel AB
D1p = sp.Line(E1p, A1p).intersection(sp.Line(C1p, C1p + (B1p - A1p)))[0]
ok("C1 model angles", near(angle(C1p, D1p, E1p), 75) and near(angle(A1p, C1p, B1p), 60) and near(angle(C1p, A1p, E1p), 2 * 75 - 120))
circ = sp.Circle(A1p, B1p, C1p)
ok("C1 model cyclic", near(circ.center.distance(D1p), circ.radius))
ok("C1 a2 AB", near(A1p.distance(B1p), sqrt(3) / (2 * sin(75))))
ok("C1 a2 DC", near(D1p.distance(C1p), sin(2 * 75 - 120) / sin(75)))
ok("C1 b area ratio 3", near(area(A1p, B1p, E1p) / area(D1p, C1p, E1p), 3))
th = sp.symbols("th", real=True)
sols = sorted(sp.solveset(sp.sin(sp.pi * (2 * th - 120) / 180) - R(1, 2), th, sp.Interval.open(60, 180)))
ok("C1 b solutions", sols == [75, 135])
ok("C1 c", sp.expand(k**2 + k**2 / 4 - 2 * k * (k / 2) * cos(120)) == 7 * k**2 / 4 and sp.solve(7 * k**2 / 4 - 7, k) == [2])
ok("C1 c in model", sp.simplify(A1p.distance(E1p.midpoint(C1p)) ** 2) == R(7, 4))

# C2
ok("C2 a", R(64 + 25 - 49, 80) == R(1, 2))
ok("C2 b", sp.simplify(40 * sin(60) - 20 * sqrt(3)) == 0 and r2(20 * sqrt(3)) == "34.64")
ok("C2 c", 89 + 40 == 129)
st = 40 * sqrt(3) / (7 * sqrt(129))
ok("C2 d", r4(st) == "0.8714" and r2(asin(st)) == "60.62")
Ap, Bp, Dp = P(0, 0), P(8, 0), P(R(5, 2), 5 * sqrt(3) / 2)
Cp = Bp + Dp
ang = angle(Bp, Ap.midpoint(Cp), Cp)
ok("C2 d in model", Bp.distance(Dp) == 7 and (near(ang, asin(st)) or near(180 - ang, asin(st))))

# C3
half_a = al / 2
ok("C3 a", sp.simplify((sp.pi - (sp.pi - al)) / 2 - half_a) == 0)
Dz, Cz = P(0, 0), P(1 + 2 * sp.cos(al), 0)
Az = P(sp.cos(al), sp.sin(al)); Bz = Az + P(1, 0)
ok("C3 a AC", sp.simplify(Az.distance(Cz) ** 2 - (2 * sp.cos(al / 2)) ** 2) == 0 and sp.simplify(Bz.distance(Cz) ** 2) == 1)
ok("C3 b area", sp.simplify((2 + 2 * sp.cos(al)) * sp.sin(al) / 2 - (1 + sp.cos(al)) * sp.sin(al)) == 0)
ok("C3 c", sp.simplify((1 + cos(60)) * sin(60) - 3 * sqrt(3) / 4) == 0 and sp.solve(3 * sqrt(3) / 4 * k**2 - 27 * sqrt(3), k) == [6])
ok("C3 c perpendicular", sp.simplify((Az - Dz).dot(Cz - Az).subs(al, sp.pi / 3)) == 0)

# --- self check ---
ok("Q1", 24 * sin(150) == 12)
ok("Q4", 15 * sin(30) == R(15, 2))
ok("Q5", R(1, 2) * 60 * sin(30) == 15)
ok("Q6", 10 * sin(30) == 5)

print(f"\n{count} checks passed")
