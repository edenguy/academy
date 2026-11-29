"""Checks for lesson 30 (571-30-area-sine-law.md). Run: python3 -I 571-30-area-sine-law.py

Every numeric answer is recomputed; decimal answers are asserted at the
two-decimal rounding the lesson states. Triangles are also rebuilt from
coordinates where the lesson derives a formula.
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
asin = lambda v: sp.asin(v) * 180 / sp.pi


def r2(e):
    return f"{float(sp.N(e, 30)):.2f}"


def r4(e):
    return f"{float(sp.N(e, 30)):.4f}"


t, u, v = sp.symbols("t u v", positive=True)

# --- prerequisites and formulas ---
ok("sin(180-t)", sp.simplify(sp.sin(sp.pi - t) - sp.sin(t)) == 0)
ok("cos(180-t)", sp.simplify(sp.cos(sp.pi - t) + sp.cos(t)) == 0)
# triangle from coordinates: A=(0,0), C=(b,0), B=(c cos A, c sin A); works for acute and obtuse A
b_, c_, A_ = sp.symbols("b c A", positive=True)
Bx, By = c_ * sp.cos(A_), c_ * sp.sin(A_)
area_coords = R(1, 2) * b_ * By
ok("area formula from height", sp.simplify(area_coords - R(1, 2) * b_ * c_ * sp.sin(A_)) == 0)
for Aval in (50, 130):  # acute and obtuse numeric instance
    pts = [sp.Point(0, 0), sp.Point(7, 0), sp.Point(4 * cos(Aval), 4 * sin(Aval))]
    tri = sp.Triangle(*pts)
    ok(f"area instance A={Aval}", abs(sp.N(abs(tri.area) - R(1, 2) * 7 * 4 * sin(Aval))) < 1e-12)
    a_len = pts[1].distance(pts[2])
    ok(f"a/sinA = 2R instance A={Aval}", abs(sp.N(a_len / sin(Aval) - 2 * tri.circumradius)) < 1e-12)
# area from a side and two angles
al = sp.pi - u - v
a_ = sp.symbols("a", positive=True)
b_from = a_ * sp.sin(u) / sp.sin(al)
ok("area from side and two angles", sp.simplify(R(1, 2) * a_ * b_from * sp.sin(v) - a_**2 * sp.sin(u) * sp.sin(v) / (2 * sp.sin(u + v))) == 0)
ok("sin beta = 0.5 gives 30 or 150", sin(30) == R(1, 2) and sin(150) == R(1, 2))

# --- examples ---
ok("E1", R(1, 2) * 8 * 5 * sin(150) == 10 and R(1, 2) * 8 * 5 * sin(30) == 10)
ok("E2 gamma", 180 - 40 - 75 == 65)
ok("E2 b", r2(10 * sin(75) / sin(40)) == "15.03")
ok("E2 c", r2(10 * sin(65) / sin(40)) == "14.10")
ok("E2 R", r2(5 / sin(40)) == "7.78")
be = asin(R(5, 7))
ok("E3a sin", 10 * R(1, 2) / 7 == R(5, 7))
ok("E3a beta", r2(be) == "45.58" and r2(180 - be) == "134.42")
ok("E3a both valid", sp.N(30 + 180 - be) < 180)
ok("E3a gamma", r2(150 - be) == "104.42" and r2(be - 30) == "15.58")
ok("E3a c", r2(14 * sp.sin(deg(150) - sp.asin(R(5, 7)))) == "13.56" and r2(14 * sp.sin(sp.asin(R(5, 7)) - deg(30))) == "3.76")
be = asin(R(5, 12))
ok("E3b beta", r2(be) == "24.62" and r2(180 - be) == "155.38" and sp.N(30 + 180 - be) > 180)
ok("E3b gamma, c", r2(150 - be) == "125.38" and r2(24 * sp.sin(deg(150) - sp.asin(R(5, 12)))) == "19.57")
ok("E4 a", R(1, 2) * 6 * 9 == 27 and sin(90) == 1)
ok("E4 b", R(27, 2) / 27 == R(1, 2) and 27 * sin(30) == R(27, 2) and 27 * sin(150) == R(27, 2))
# E5 (2024/6 Q5 a): triangle ABP with AB = k and angles u at A, v at B
k = sp.symbols("k", positive=True)
AP = k * sp.sin(v) / sp.sin(u + v)
BP = k * sp.sin(u) / sp.sin(u + v)
# cosine-law consistency: AB^2 = AP^2 + BP^2 - 2 AP BP cos(pi-u-v)
ok("E5 AP, BP consistent", sp.simplify(AP**2 + BP**2 - 2 * AP * BP * sp.cos(sp.pi - u - v) - k**2) == 0)
ok("E5 numeric instance", abs(sp.N((AP / BP).subs({u: deg(25), v: deg(65)}) - sin(65) / sin(25))) < 1e-12)

# --- practice ---
ok("A1", R(1, 2) * 6 * 10 * sin(30) == 15)
ok("A2", R(12, 24) == R(1, 2) and R(1, 2) * 6 * 8 * sin(30) == 12 and R(1, 2) * 6 * 8 * sin(150) == 12)
ok("A3", R(5) / (2 * sin(30)) == 5 and 10 * sin(45) == 5 * sqrt(2) and r2(5 * sqrt(2)) == "7.07")
ok("A4", r2(8 * sin(60) / sin(50)) == "9.04")
ok("B1 b", sp.simplify(8 * sin(60) / sin(45) - 4 * sqrt(6)) == 0)
ok("B1 S", r2(R(1, 2) * 8 * 4 * sqrt(6) * sin(75)) == "37.86")
sb = 9 * sin(35) / 6
ok("B2a", r4(sb) == "0.8604" and r2(asin(sb)) == "59.36" and r2(180 - asin(sb)) == "120.64" and sp.N(35 + 180 - asin(sb)) < 180)
sb = 6 * sin(35) / 9
ok("B2b", r4(sb) == "0.3824" and r2(asin(sb)) == "22.48" and sp.N(35 + 180 - asin(sb)) > 180)
ok("B3 sides", r2(20 * sin(40)) == "12.86" and sp.simplify(20 * sin(60) - 10 * sqrt(3)) == 0 and r2(10 * sqrt(3)) == "17.32" and r2(20 * sin(80)) == "19.70")
ok("B3 area", r2(R(1, 2) * 20 * sin(40) * 20 * sin(60) * sin(80)) == "109.64")
BC = k * sp.sin(u) / sp.sin(3 * u)
AC = k * sp.sin(2 * u) / sp.sin(3 * u)
ok("B4", sp.simplify(BC**2 + AC**2 - 2 * BC * AC * sp.cos(sp.pi - 3 * u) - k**2) == 0)

# C1 (2022/6 Q5), R = 1
ok("C1 b sines", R(1, 2) == sin(30) and sp.simplify(sqrt(2) / 2 - sin(45)) == 0)
ok("C1 b alpha", 180 - 30 - 45 == 105 and 180 - 105 == 75)
# rebuild on the unit circle: central angles are twice the inscribed ones
# arcs: BC = 60 (BDC=30), CD = 90 (CBD=45), DA = 90 (ABD=45), AB = 120 (ADB=60)
P = lambda a: sp.Point(cos(a), sin(a))
Bp, Cp, Dp, Ap = P(0), P(60), P(150), P(240)
ok("C1 BC=R, CD=R*sqrt2", sp.simplify(Bp.distance(Cp) - 1) == 0 and sp.simplify(Cp.distance(Dp) - sqrt(2)) == 0)
ok("C1 a BD = 2R sin(alpha)", abs(sp.N(Bp.distance(Dp) - 2 * sin(75))) < 1e-12)
angle = lambda P1, V, P2: sp.acos(((P1 - V).dot(P2 - V)) / (V.distance(P1) * V.distance(P2))) * 180 / sp.pi
ok("C1 alpha = 75 in the model", abs(sp.N(angle(Dp, Ap, Bp) - 75)) < 1e-9)
ok("C1 c ABD = CBD = 45", abs(sp.N(angle(Ap, Bp, Dp) - 45)) < 1e-9 and abs(sp.N(angle(Cp, Bp, Dp) - 45)) < 1e-9)
ok("C1 d AB", abs(sp.N(Ap.distance(Bp) - sqrt(3))) < 1e-12 and sp.simplify(2 * sin(60) - sqrt(3)) == 0)
lineBD = sp.Line(Bp, Dp)
h1 = lineBD.distance(Ap)
h2 = lineBD.distance(sp.Point(0, 0))
ok("C1 d h1", abs(sp.N(h1 - sqrt(6) / 2)) < 1e-12 and sp.simplify(sqrt(3) * sqrt(2) / 2 - sqrt(6) / 2) == 0)
ok("C1 d h2", abs(sp.N(h2 - cos(75))) < 1e-12)
ok("C1 d ratio", r2(sqrt(6) / (2 * cos(75))) == "4.73" and abs(sp.N(sqrt(6) / (2 * cos(75)) - (3 + sqrt(3)))) < 1e-12)

# C2 (2024/8 Q5 a-b), R = 1, alpha symbolic then 40
S_ABC = sqrt(3) * sp.sin(u) * sp.sin(deg(120) - u)
S_ODC = R(1, 2) * sp.sin(u)
ok("C2 a ABC", sp.simplify(R(1, 2) * (2 * sp.sin(u)) * sqrt(3) * sp.sin(deg(120) - u) - S_ABC) == 0 and sp.simplify(2 * sin(60) - sqrt(3)) == 0)
ok("C2 b ratio", sp.simplify(S_ABC / S_ODC - 2 * sqrt(3) * sp.sin(deg(120) - u)) == 0)
# model for alpha = 40: A, B, C on the unit circle with arcs BC = 80, CA = 120, AB = 160
Bq, Cq, Aq, Dq = P(0), P(80), P(200), P(40)
ok("C2 model angles", abs(sp.N(angle(Bq, Aq, Cq) - 40)) < 1e-9 and abs(sp.N(angle(Aq, Bq, Cq) - 60)) < 1e-9)
ok("C2 model areas", abs(sp.N(abs(sp.Triangle(Aq, Bq, Cq).area) - S_ABC.subs(u, deg(40)))) < 1e-12
   and abs(sp.N(abs(sp.Triangle(sp.Point(0, 0), Dq, Cq).area) - S_ODC.subs(u, deg(40)))) < 1e-12)
ok("C2 b alpha", 120 - 80 == 40 and 120 - 100 == 20 and 120 - 20 == 100 and max(40, 60, 80) < 90)
ok("C2 b ratio at 40", abs(sp.N((S_ABC / S_ODC).subs(u, deg(40)) - 2 * sqrt(3) * sin(80))) < 1e-12)

# C3
ok("C3 a", sp.simplify(R(1, 2) * 6 * 9 * sin(60) - 27 * sqrt(3) / 2) == 0 and r2(27 * sqrt(3) / 2) == "23.38")
d = sp.symbols("d", positive=True)
sol = sp.solve(R(1, 2) * 6 * d * sin(30) + R(1, 2) * 9 * d * sin(30) - 27 * sqrt(3) / 2, d)
ok("C3 b", sol == [18 * sqrt(3) / 5] and r2(sol[0]) == "6.24" and R(1, 2) * 6 * R(1, 2) + R(1, 2) * 9 * R(1, 2) == R(15, 4))
# C3 c in coordinates
A0 = sp.Point(0, 0); B0 = sp.Point(6, 0); C0 = sp.Point(9 * cos(60), 9 * sin(60))
D0 = sp.Line(B0, C0).intersection(sp.Line(A0, sp.Point(cos(30), sin(30))))[0]
ok("C3 c", sp.simplify(B0.distance(D0) / D0.distance(C0) - R(6, 9)) == 0 and sp.simplify(A0.distance(D0) - 18 * sqrt(3) / 5) == 0)

# --- self check ---
ok("Q1", R(1, 2) * 4 * 7 * sin(90) == 14)
ok("Q2", R(10) / (2 * sin(30)) == 10)
ok("Q3", sp.simplify(sin(45) - sqrt(2) / 2) == 0 and sp.simplify(sin(135) - sqrt(2) / 2) == 0)
ok("Q5", 6 * R(8, 10) / R(6, 10) == 8)

print(f"\n{count} checks passed")
