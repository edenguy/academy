"""Checks for lesson 34 (571-34-trig-in-circle.md). Run: python3 -I 571-34-trig-in-circle.py

Every numeric answer is recomputed, with coordinate models (sympy Points)
for the triangles, the cyclic quadrilaterals and the three exam questions.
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
P = sp.Point
a, b = sp.symbols("alpha beta", positive=True)


def r2(e):
    return f"{float(sp.N(e, 30)):.2f}"


def r4(e):
    return f"{float(sp.N(e, 30)):.4f}"


def near(p, q, tol=1e-9):
    return abs(sp.N(p - q, 30)) < tol


def angle(P1, V, P2):
    return sp.acos(((P1 - V).dot(P2 - V)) / (V.distance(P1) * V.distance(P2))) * 180 / pi


def on_circle(rad, d):
    return P(rad * cos(d), rad * sin(d))


def tri_sss(a_, b_, c_):
    """Triangle ABC with BC=a, CA=b, AB=c: B at origin, C on the x axis."""
    xa = sp.Rational(a_**2 + c_**2 - b_**2, 2 * a_)
    return P(xa, sqrt(c_**2 - xa**2)), P(0, 0), P(a_, 0)


# --- explanation ---
x = sp.symbols("x", positive=True)
ok("chord: sin(180-a) = sin a", sp.simplify(sp.sin(pi - a) - sp.sin(a)) == 0)
ok("incenter angle 90 + a/2", sp.simplify(180 - (180 - x) / 2 - (90 + x / 2)) == 0)
# r = 2S/P and AO = r/sin(A/2), AT = r/tan(A/2) on a 3-4-5 model
T = sp.Triangle(P(0, 0), P(4, 0), P(0, 3))
ok("r = 2S/perimeter (3-4-5)", sp.Abs(T.inradius) == 2 * T.area / T.perimeter == 1)
ok("AO = r/sin(A/2), AT = r/tan(A/2)", near(P(4, 0).distance(T.incenter), 1 / sp.sin(sp.atan(R(3, 4)) / 2)) and
   near(3, 1 / sp.tan(sp.atan(R(3, 4)) / 2)))

# --- examples ---
ok("E1 a", r2(20 * sin(35)) == "11.47")
ok("E1 b", r2(asin(R(3, 5))) == "36.87" and r2(180 - asin(R(3, 5))) == "143.13")
A2, B2, C2 = tri_sss(5, 6, 7)
T2 = sp.Triangle(A2, B2, C2)
ok("E2 cos, sin", R(25 + 36 - 49, 60) == R(1, 5) and r4(sqrt(R(96, 100))) == "0.9798")
ok("E2 a R", r2(7 / (2 * sqrt(R(96, 100)))) == "3.57" and near(T2.circumradius, 7 / (2 * sqrt(R(96, 100)))))
ok("E2 b S, r", sp.simplify(sp.Abs(T2.area) - 6 * sqrt(6)) == 0 and r2(6 * sqrt(6)) == "14.70" and
   sp.simplify(sp.Abs(T2.inradius) - 2 * sqrt(6) / 3) == 0 and r2(sp.Abs(T2.inradius)) == "1.63" and f"{float(sp.Abs(T2.inradius)):.3f}" == "1.633")
ok("E2 c CO", r2(C2.distance(T2.incenter)) == "2.58" and near(C2.distance(T2.incenter), (2 * sqrt(6) / 3) / sqrt(R(2, 5))))
ok("E2 c angles", r2(acos(R(1, 5))) == "78.46" and r2(acos(R(1, 5)) / 2) == "39.23")
# E3: angles 50, 70, 60, BC = 12
k3 = 12 / sin(50)  # 2R
B3, C3 = P(0, 0), P(12, 0)
A3 = P(k3 * sin(60) * cos(70), k3 * sin(60) * sin(70))  # AB = 2R sin(gamma), at angle beta from BC
T3 = sp.Triangle(A3, B3, C3)
ok("E3 model angles", near(angle(B3, A3, C3), 50) and near(angle(A3, B3, C3), 70))
I3 = T3.incenter
ok("E3 angle BOC", near(angle(B3, I3, C3), 115))
ok("E3 OB", r2(6 / sin(115)) == "6.62" and near(B3.distance(I3), 6 / sin(115)))
ok("E3 r", r2(6 / sin(115) * sin(35)) == "3.80" and near(sp.Abs(T3.inradius), 6 / sin(115) * sin(35)))
# E4: cyclic quadrilateral 3, 5, 8, 5
t = sp.symbols("t")
ok("E4 cos", sp.solve(sp.Eq(34 - 30 * t, 89 + 80 * t), t) == [-R(1, 2)])
ok("E4 AC", 34 + 15 == 49 and 89 - 40 == 49)
ok("E4 R", r2(7 / sqrt(3)) == "4.04" and sp.simplify(7 / (2 * sin(120)) - 7 / sqrt(3)) == 0)
ok("E4 area", sp.simplify(R(1, 2) * 15 * sin(120) + R(1, 2) * 40 * sin(60) - 55 * sqrt(3) / 4) == 0 and r2(55 * sqrt(3) / 4) == "23.82")
# model: A, C on the x axis, B above, D below
Aq, Cq = P(0, 0), P(7, 0)
xb = R(9 + 49 - 25, 14); Bq = P(xb, sqrt(9 - xb**2))
xd = R(25 + 49 - 64, 14); Dq = P(xd, -sqrt(25 - xd**2))
circ = sp.Circle(Aq, Bq, Cq)
ok("E4 model is cyclic", sp.simplify(circ.center.distance(Dq) - circ.radius) == 0 and sp.simplify(circ.radius - 7 / sqrt(3)) == 0)
ok("E4 model sides, angle", Bq.distance(Cq) == 5 and Cq.distance(Dq) == 8 and near(angle(Aq, Bq, Cq), 120) and near(angle(Aq, Dq, Cq), 60))
# E5 (2025/8 Q5 c-d), k = 1 then scaled
A5, B5, C5 = P(1, 0), P(0, 0), P(0, sqrt(3))
T5 = sp.Triangle(A5, B5, C5)
ok("E5 sides", A5.distance(C5) == 2 and near(angle(C5, A5, B5), 60))
ok("E5 c r", near(sp.Abs(T5.inradius), (sqrt(3) - 1) / 2) and r2((sqrt(3) - 1) / 2) == "0.37")
rr = sp.symbols("rr", positive=True)
ok("E5 c tan30 = r/(k-r)", sp.simplify(sp.solve(sp.Eq(sp.tan(pi / 6), rr / (1 - rr)), rr)[0] - (sqrt(3) - 1) / 2) == 0)
ok("E5 c tangency point on AB is at distance r from B", near(P(sp.Abs(T5.inradius), 0).distance(T5.incenter), sp.Abs(T5.inradius)))
ok("E5 c algebra", sp.simplify(1 / (sqrt(3) + 1) - (sqrt(3) - 1) / 2) == 0)
M5, E5 = T5.incenter, T5.circumcenter
ok("E5 d E is the midpoint of AC", E5 == A5.midpoint(C5))
ok("E5 d AM, angle", near(A5.distance(M5), sqrt(3) - 1) and near(angle(M5, A5, E5), 30))
ok("E5 d ME^2", near(M5.distance(E5) ** 2, 2 - sqrt(3)))
k5 = 6 / sqrt(2 - sqrt(3))
ok("E5 d k", r2(k5) == "11.59" and near(k5, 3 * (sqrt(6) + sqrt(2))))
ok("E5 d same as lesson 15", sp.simplify(k5 ** 2 - 36 * (2 + sqrt(3))) == 0)

# --- practice ---
ok("A1", r2(12 * sin(50)) == "9.19")
ok("A2", 16 * sin(30) == 8 and r2(16 * sin(70)) == "15.04" and r2(16 * sin(80)) == "15.76")
Ta = sp.Triangle(P(0, 0), P(6, 0), P(0, 8))
ok("A3", Ta.circumradius == 5 and sp.Abs(Ta.inradius) == 2)
Te = sp.Triangle(P(0, 0), P(6, 0), P(3, 3 * sqrt(3)))
ok("A4", sp.simplify(Te.circumradius - 2 * sqrt(3)) == 0 and sp.simplify(sp.Abs(Te.inradius) - sqrt(3)) == 0 and r2(2 * sqrt(3)) == "3.46" and r2(sqrt(3)) == "1.73")
base = 20 * sin(20)
Tb = sp.Triangle(P(-base / 2, 0), P(base / 2, 0), P(0, 10 * cos(20)))
ok("B1 base", r2(base) == "6.84")
ok("B1 R", r2(base / (2 * sin(40))) == "5.32" and near(Tb.circumradius, base / (2 * sin(40))))
ok("B1 r", r2(10 * sin(20) * tan(35)) == "2.39" and near(sp.Abs(Tb.inradius), 10 * sin(20) * tan(35)))
A7, B7, C7 = tri_sss(7, 8, 9)
T7 = sp.Triangle(A7, B7, C7)
ok("B2 cos, sin", R(49 + 64 - 81, 112) == R(2, 7) and sp.simplify(sqrt(1 - R(4, 49)) - 3 * sqrt(5) / 7) == 0)
ok("B2 R", sp.simplify(T7.circumradius - 21 / (2 * sqrt(5))) == 0 and r2(T7.circumradius) == "4.70")
ok("B2 S, r", sp.simplify(sp.Abs(T7.area) - 12 * sqrt(5)) == 0 and r2(12 * sqrt(5)) == "26.83" and sp.simplify(sp.Abs(T7.inradius) - sqrt(5)) == 0 and r2(sqrt(5)) == "2.24")
# B3: circle radius 5; put B, D on the circle with arc BD = 140 (inscribed angle 70 at A)
ok("B3 lengths", r2(10 * sin(70)) == "9.40" and r2(10 * sin(40)) == "6.43" and r2(10 * sin(35)) == "5.74")
Bm, Dm = on_circle(5, 0), on_circle(5, 140)
Am = on_circle(5, 140 + 80)      # arc AD = 80 -> inscribed angle ABD = 40
Cm = on_circle(5, 70)            # midpoint of the arc BD not containing A
ok("B3 model angles", near(angle(Bm, Am, Dm), 70) and near(angle(Am, Bm, Dm), 40) and near(angle(Bm, Cm, Dm), 110))
ok("B3 model lengths", near(Bm.distance(Dm), 10 * sin(70)) and near(Am.distance(Dm), 10 * sin(40)) and near(Am.distance(Bm), 10 * sin(70))
   and near(Bm.distance(Cm), 10 * sin(35)) and near(Cm.distance(Dm), Cm.distance(Bm)))
# B4: 7, 7, 8, 15
ct = sp.solve(sp.Eq(98 - 98 * t, 289 + 240 * t), t)[0]
ok("B4 cos", ct == -R(191, 338) and r4(ct) == "-0.5651" and r2(acos(ct)) == "124.41")
AC2 = 98 - 98 * ct
ok("B4 AC", r2(AC2) == "153.38" and r2(sqrt(AC2)) == "12.38")
ok("B4 R", r4(sqrt(1 - ct**2)) == "0.8250" and r2(sqrt(AC2) / (2 * sqrt(1 - ct**2))) == "7.51")
ok("B4 second triangle agrees", sp.simplify(64 + 225 + 240 * ct - AC2) == 0 and sqrt(AC2) < 8 + 15 and sqrt(AC2) < 14)

# C1 (2023/6 Q5), R symbolic then 5
ok("C1 a1", sp.simplify(180 - x / 2 - (45 - x / 2) - 135) == 0)
ok("C1 a2 coefficient", sp.simplify(2 / sin(135) - 2 * sqrt(2)) == 0)
ok("C1 b", sp.simplify(2 * sqrt(2) * sin(45 - 15) - sqrt(2)) == 0)
ok("C1 c", sp.simplify(2 * R(1, 2) * (2 * cos(30)) * (2 * sin(30)) - sqrt(3)) == 0 and sp.solve(sp.Eq(sqrt(3) * x**2, 25 * sqrt(3)), x) == [5])
# model: circle radius 5, AC vertical diameter, B with angle CAB = 30, D the mirror image
Ak, Ck = P(0, 5), P(0, -5)
Bk = on_circle(5, 90 - 120)      # central angle AOB = 2*angle ACB = 120
Dk = P(-Bk.x, Bk.y)
ok("C1 model", near(angle(Ck, Ak, Bk), 30) and near(angle(Ak, Bk, Ck), 90) and near(Ak.distance(Bk), Ak.distance(Dk)))
ok("C1 model kite area", near(2 * sp.Abs(sp.Triangle(Ak, Bk, Ck).area), 25 * sqrt(3)))
Ok = sp.Triangle(Ak, Bk, Ck).incenter
ok("C1 model AO, angles", near(Ak.distance(Ok), 5 * sqrt(2)) and near(angle(Ak, Ok, Ck), 135) and near(angle(Ok, Ak, Ck), 15))
OM2 = 25 + 50 - 2 * 5 * 5 * sqrt(2) * cos(15)
ok("C1 d", sp.simplify(OM2 - (50 - 25 * sqrt(3))) == 0 and r2(OM2) == "6.70" and r2(sqrt(OM2)) == "2.59" and near(Ok.distance(P(0, 0)), sqrt(OM2)))

# C2 (2024/8 Q5 c), R = 1: A at 90+..., build from arcs. angle A = 40 -> arc BC = 80; angle B = 60 -> arc AC = 120
Cc = on_circle(1, -50); Bc = on_circle(1, -130); Dc = on_circle(1, -90); Ac = on_circle(1, 70)
ok("C2 model", near(angle(Bc, Ac, Cc), 40) and near(angle(Ac, Bc, Cc), 60) and near(angle(Ac, Cc, Bc), 80))
ok("C2 angles BCD, ACD", near(angle(Bc, Cc, Dc), 20) and near(angle(Ac, Cc, Dc), 100))
u = (Cc - Dc) / Dc.distance(Cc)
Ec = Cc + u * sqrt(3)            # CE = CA = sqrt(3), beyond C on line DC
ok("C2 E", near(angle(Cc, Ac, Ec), 50) and near(angle(Ac, Ec, Cc), 50) and near(Ac.distance(Cc), sqrt(3)))
rin = sqrt(3) * cos(50) * tan(25)
ok("C2 r", r2(rin) == "0.52" and near(sp.Abs(sp.Triangle(Ac, Cc, Ec).inradius), rin, 1e-8))

# C3
ok("C3 a", sp.simplify(sp.sin(pi - a - b) - sp.sin(a + b)) == 0)
ok("C3 c values", 8 * sin(30) == 4 and r2(8 * sin(75)) == "7.73")
S3 = 2 * 16 * sin(75) ** 2 * sin(60)
ok("C3 c area", r2(S3) == "25.86" and near(S3, 12 + 8 * sqrt(3)) and sp.simplify((1 - cos(150)) / 2 - (2 + sqrt(3)) / 4) == 0)
# model: circle radius 4, AB horizontal chord below centre; angle ACB = 75 -> arc AB = 150
At, Bt = on_circle(4, 270 - 75), on_circle(4, 270 + 75)
Ct = on_circle(4, 270 + 75 + 60)  # arc BC = 2*alpha = 60
Dt = P(-Ct.x, Ct.y)
ok("C3 model", near(angle(Ct, At, Bt), 30) and near(angle(At, Bt, Ct), 75) and near(Ct.y, Dt.y) and near(At.y, Bt.y) and At.distance(Bt) > Ct.distance(Dt))
ok("C3 model area", near(sp.Abs(sp.Polygon(At, Bt, Ct, Dt).area), 12 + 8 * sqrt(3)))
ok("C3 model lengths", near(Bt.distance(Ct), 4) and near(At.distance(Ct), 8 * sin(75)) and near(At.distance(Bt), 8 * sin(105)))

# --- self check ---
ok("Q1", 2 * sin(30) == 1)
ok("Q3", R(2 * 30, 30) == 2)
ok("Q4", 90 + R(80, 2) == 130)
ok("Q6", 3 / sin(30) == 6)

print(f"\n{count} checks passed")
