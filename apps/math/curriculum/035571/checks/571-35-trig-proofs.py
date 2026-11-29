"""Checks for lesson 35 (571-35-trig-proofs.md). Run: python3 -I 571-35-trig-proofs.py

Identities are checked symbolically; the exam questions are rebuilt as
coordinate models (sympy Points) and every expression is compared with them.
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
acos = lambda v: sp.acos(v) * 180 / pi
P = sp.Point
a, b, g = sp.symbols("alpha beta gamma", positive=True)
S, C, T = sp.sin, sp.cos, sp.tan


def r2(e):
    return f"{float(sp.N(e, 30)):.2f}"


def r4(e):
    return f"{float(sp.N(e, 30)):.4f}"


def near(p, q, tol=1e-9):
    return abs(sp.N(p - q, 30)) < tol


def ident(lhs, rhs):
    return sp.simplify(sp.expand_trig(lhs - rhs)) == 0


def angle(P1, V, P2):
    return sp.acos(((P1 - V).dot(P2 - V)) / (V.distance(P1) * V.distance(P2))) * 180 / pi


def area(*pts):
    return sp.Abs(sp.Polygon(*pts).area)


def on_circle(rad, d):
    return P(rad * cos(d), rad * sin(d))


def meet(P1, P2, P3, P4):
    return sp.Line(P1, P2).intersection(sp.Line(P3, P4))[0]


# --- examples ---
# E1 angle-bisector theorem on a numeric model
A1, B1, C1 = P(1, 4), P(0, 0), P(6, 0)
D1 = meet(B1, C1, A1, sp.Triangle(A1, B1, C1).incenter)
ok("E1 bisector theorem", near(angle(B1, A1, D1), angle(D1, A1, C1)) and near(B1.distance(D1) / D1.distance(C1), A1.distance(B1) / A1.distance(C1)))
ok("E1 sin(180-d) = sin d", sp.simplify(S(pi - a) - S(a)) == 0)
# E2
ratio2 = (6 * sin(30)) / (4 * sin(45))
ok("E2", sp.simplify(ratio2 - 3 / (2 * sqrt(2))) == 0 and r2(ratio2) == "1.06")
A2 = P(0, 0); B2 = P(6 * cos(-30), 6 * sin(-30)); C2 = P(4 * cos(45), 4 * sin(45))
D2 = meet(B2, C2, A2, P(1, 0))
ok("E2 model", near(angle(B2, A2, D2), 30) and near(angle(D2, A2, C2), 45) and near(B2.distance(D2) / D2.distance(C2), ratio2))
# E3: c = 1, alpha = 35 as a test value, then 30
for al in (35, 30):
    A3, B3 = P(0, 0), P(1, 0)
    C3 = P(cos(al) * cos(al), cos(al) * sin(al))
    D3 = P(C3.x, 0)
    ok(f"E3 model alpha={al}", near(angle(A3, C3, B3), 90) and near(C3.distance(D3), sin(al) * cos(al)) and near(A3.distance(D3), cos(al) ** 2)
       and near(area(A3, C3, D3) / area(A3, B3, C3), cos(al) ** 2))
ok("E3 c", cos(30) ** 2 == R(3, 4))
# E4 (2022/8 Q5)
ok("E4 b algebra", sp.simplify(sp.solve(sp.Eq(1 / C(a) ** 2 + 1 - 2 * g / C(a), 2), g)[0] - S(a) ** 2 / (2 * C(a))) == 0)
ca = sqrt(7) / 5
ok("E4 c alpha", r4(ca) == "0.5292" and r2(acos(ca)) == "58.05")
cb = (1 - ca**2) / (2 * ca)
ok("E4 c beta", 1 - ca**2 == R(18, 25) and sp.simplify(cb - 9 / (5 * sqrt(7))) == 0 and r4(cb) == "0.6803" and r2(acos(cb)) == "47.13")
# model, R = 1: D at angle -al, A on the ray at angle 0, B at angle +be
al, be = sp.acos(ca), sp.acos(cb)
O4 = P(0, 0); A4 = P(1 / ca, 0); D4 = P(sp.cos(al), -sp.sin(al)); B4 = P(sp.cos(be), sp.sin(be))
ok("E4 model tangent, AO", near(angle(O4, D4, A4), 90) and near(O4.distance(A4), 1 / ca))
ok("E4 model AB = sqrt2 R", near(A4.distance(B4), sqrt(2)))
ok("E4 model R/r", near(1 / sp.Triangle(A4, D4, O4).circumradius, 2 * sqrt(7) / 5))
ok("E4 a2 formula", near(A4.distance(B4) ** 2, 1 / ca**2 + 1 - 2 * cb / ca))

# --- practice ---
ok("A1", sp.simplify(R(1, 2) * (1 / (2 * C(a))) ** 2 * S(pi - 2 * a) - T(a) / 4) == 0)
ok("A2", ident(S(pi - 3 * a), S(3 * a)) and ident(S(2 * a) / S(a), 2 * C(a)))
A_, B_, C_ = P(0, 0), P(1, 0), None
al2 = 25
C_ = meet(A_, P(cos(al2), sin(al2)), B_, B_ + P(-cos(2 * al2), sin(2 * al2)))
ok("A2 model", near(B_.distance(C_), sin(al2) / sin(3 * al2)) and near(A_.distance(C_), sin(2 * al2) / sin(3 * al2)))
# A3: bisector with BD = 2 DC -> AB/AC = 2 (model: AB = 6, AC = 3, angle 50)
Bm, Cm, Am = P(6, 0), P(3 * cos(50), 3 * sin(50)), P(0, 0)
Dm = meet(Bm, Cm, Am, P(cos(25), sin(25)))
ok("A3", near(Bm.distance(Dm) / Dm.distance(Cm), 2) and near(area(Am, Bm, Dm) / area(Am, Dm, Cm), 2))
ok("B1", ident(S(b + g), S(b) * C(g) + C(b) * S(g)) and sp.simplify(S(pi - b - g) - S(b + g)) == 0)
Tm = sp.Triangle(P(1, 4), P(0, 0), P(6, 0))
sa, sb, sc_ = 6, P(1, 4).distance(P(6, 0)), P(1, 4).distance(P(0, 0))
ok("B1 model", near(sa, sb * sp.cos(sp.rad(angle(P(1, 4), P(6, 0), P(0, 0)))) + sc_ * sp.cos(sp.rad(angle(P(1, 4), P(0, 0), P(6, 0))))))
ok("B2", ident(S(a) * C(b) - C(a) * S(b), S(a - b)))
th = sp.symbols("theta")
ok("B2 only zero of sin in (-180, 180)", sp.solveset(sp.sin(th), th, sp.Interval.open(-pi, pi)) == sp.FiniteSet(0))
ok("B3 a", ident(S(pi / 2 - a / 2), C(a / 2)) and sp.simplify(R(1, 2) * (2 * C(a / 2)) ** 2 * S(a) - 2 * C(a / 2) ** 2 * S(a)) == 0)
A6, B6, C6 = on_circle(1, -90 - 40), on_circle(1, -90 + 40), P(0, 1)  # inscribed angle ACB = 40
ok("B3 model", near(angle(A6, C6, B6), 40) and near(A6.distance(B6), 2 * sin(40)) and near(C6.distance(A6), 2 * cos(20)) and near(area(A6, B6, C6), 2 * cos(20) ** 2 * sin(40)))
ok("B3 b", 2 * cos(30) == sqrt(3))
ok("B4 a identity", ident(S(a), 2 * S(a / 2) * C(a / 2)))
ok("B4 b", R(2 * 6 * 3, 9) * cos(60) == 2)
A8, B8, C8 = P(0, 0), P(3, 0), P(6 * cos(120), 6 * sin(120))
D8 = meet(B8, C8, A8, P(cos(60), sin(60)))
ok("B4 model", near(A8.distance(D8), 2))

# C1 (2022/1 Q5): R = 1, O origin, B = (1,0), A = (-1,0); angle ABD = al -> arc AD = 2 al
ok("C1 d identity", ident(S(3 * a) / S(a), 1 + 2 * C(2 * a)) and ident(2 * S(a) * C(a) ** 2, S(a) * (1 + C(2 * a))))
ok("C1 d2", sp.solve(sp.Eq(1 + 2 * g, 1 + sqrt(3)), g) == [sqrt(3) / 2] and cos(30) == sqrt(3) / 2)
for al in (15, 20):
    O_, A9, B9 = P(0, 0), P(-1, 0), P(1, 0)
    D9 = on_circle(1, 180 + 2 * al)
    E9 = meet(A9, B9, D9, D9 + P(-D9.y, D9.x))          # tangent at D meets line AB
    # F on AB with FD = ED: mirror image of E in the foot of the perpendicular from D
    F9 = P(2 * D9.x - E9.x, 0)
    ok(f"C1 model al={al}: angle ADE, ABD", near(angle(A9, D9, E9), al) and near(angle(A9, B9, D9), al) and near(angle(B9, A9, D9), 90 - al))
    ok(f"C1 model al={al}: F between A and O, E beyond A", -1 < sp.N(F9.x) < 0 and sp.N(E9.x) < -1 and near(E9.distance(D9), F9.distance(D9)))
    ok(f"C1 model al={al}: angles", near(angle(A9, E9, D9), 90 - 2 * al) and near(angle(F9, D9, A9), 3 * al) and near(angle(E9, D9, F9), 4 * al))
    ok(f"C1 model al={al}: AD, AF, AE", near(A9.distance(D9), 2 * sin(al)) and near(A9.distance(F9), 2 * sin(al) * sin(3 * al) / cos(2 * al))
       and near(A9.distance(E9), 2 * sin(al) * sin(al) / cos(2 * al)))
    ok(f"C1 model al={al}: area AFD", near(area(A9, F9, D9), 2 * sin(al) ** 2 * cos(al) * sin(3 * al) / cos(2 * al)))
    ok(f"C1 model al={al}: ratio", near(area(A9, F9, D9) / area(A9, E9, D9), sin(3 * al) / sin(al)))
    if al == 15:
        ok("C1 model: ratio is 1 + sqrt3 at 15", near(area(A9, F9, D9) / area(A9, E9, D9), 1 + sqrt(3)))

# C2 (2024/1 Q5): R = 1, O origin, C = (0, -1/2), chord AB horizontal, A on the right
ok("C2 c algebra", ident(2 * S(a) / (2 * S(2 * a)), 1 / (2 * C(a))) and sp.solve(sp.Eq(1 / (2 * g), R(4, 7)), g) == [R(7, 8)])
alx = sp.acos(R(7, 8))
ok("C2 c alpha", r2(alx * 180 / pi) == "28.96")
for alv in (sp.rad(20), alx):
    Oc, Cc = P(0, 0), P(0, -R(1, 2))
    Ac, Bc = P(sqrt(3) / 2, -R(1, 2)), P(-sqrt(3) / 2, -R(1, 2))
    Dc = P(sp.cos(-pi / 6 + 2 * alv), sp.sin(-pi / 6 + 2 * alv))   # OA is at -30 deg; D is 2*alpha further
    Ec = meet(Ac, Bc, Dc, Dc + P(-Dc.y, Dc.x))
    A_d = lambda e: e * 180 / pi
    ok("C2 model: E beyond A, angle AOC = 60", sp.N(Ec.x) > sp.N(Ac.x) and near(angle(Ac, Oc, Cc), 60))
    ok("C2 a angles", near(angle(Oc, Dc, Ec), 90) and near(angle(Oc, Cc, Ec), 90) and near(angle(Dc, Oc, Cc), A_d(2 * alv) + 60)
       and near(angle(Dc, Ec, Cc), 120 - A_d(2 * alv)))
    ok("C2 b triangle ADE", near(angle(Ec, Dc, Ac), A_d(alv)) and near(angle(Dc, Ac, Ec), 60 + A_d(alv)) and near(Ac.distance(Dc), 2 * sp.sin(alv)))
    DEf = 2 * sp.sin(alv) * sp.sin(pi / 3 + alv) / sp.sin(2 * pi / 3 - 2 * alv)
    ok("C2 b DE", near(Dc.distance(Ec), DEf))
    ok("C2 c circumradius AOD", near(sp.Triangle(Ac, Oc, Dc).circumradius, 1 / (2 * sp.cos(alv))))
    ok("C2 d OE is a diameter of circle DOCE", near(sp.Circle(Dc, Oc, Cc).center.distance(Oc.midpoint(Ec)), 0) and near(Oc.distance(Ec) ** 2, 1 + DEf**2))
DEx = 2 * sp.sin(alx) * sp.sin(pi / 3 + alx) / sp.sin(2 * pi / 3 - 2 * alx)
ok("C2 d numbers", r4(DEx) == "1.0955" and r4(DEx**2) == "1.2001" and r4(1 + DEx**2) == "2.2001" and r2((1 + DEx**2) / 4) == "0.55")
ok("C2 d displayed angles", r2(60 + alx * 180 / pi) == "88.96" and r2(120 - 2 * alx * 180 / pi) == "62.09")
ok("C2 circumradius is 4/7 at the solution", near(sp.Triangle(Ac, Oc, Dc).circumradius, R(4, 7)))

# C3: acute triangle model
Ah, Bh, Ch = P(2, 5), P(0, 0), P(6, 0)
Dh = sp.Line(Ah, Ch).projection(Bh)
Eh = sp.Line(Ah, Bh).projection(Ch)
cA = sp.cos(sp.rad(angle(Bh, Ah, Ch)))
ok("C3 a", near(Ah.distance(Dh), Ah.distance(Bh) * cA) and near(Ah.distance(Eh), Ah.distance(Ch) * cA))
ok("C3 b", near(Dh.distance(Eh), 6 * cA))
ok("C3 area ratio", near(area(Ah, Dh, Eh) / area(Ah, Bh, Ch), cA**2))
ok("C3 c", cos(60) ** 2 == R(1, 4) and 1 - R(3, 4) == R(1, 4))

# --- self check ---
ok("Q1", ident(R(1, 2) * S(a) * C(a), S(2 * a) / 4))
ok("Q3", sp.solve(120 - 2 * a > 0, a) == (a < 60))
ok("Q4", 2 * cos(30) == sqrt(3))
ok("Q6", sp.simplify(R(1, 2) * 2 * S(a) * 2 * S(b) * S(pi - a - b) - 2 * S(a) * S(b) * S(a + b)) == 0)

print(f"\n{count} checks passed")
