"""Checks for lesson 31 (571-31-cosine-law.md). Run: python3 -I 571-31-cosine-law.py

Every numeric answer is recomputed; decimal answers are asserted at the
two-decimal rounding the lesson states. The Bagrut figures are rebuilt
from coordinates and measured.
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
acos = lambda v: sp.acos(v) * 180 / sp.pi


def r2(e):
    return f"{float(sp.N(e, 30)):.2f}"


def r4(e):
    return f"{float(sp.N(e, 30)):.4f}"


def angle(P1, V, P2):
    return sp.acos(((P1 - V).dot(P2 - V)) / (V.distance(P1) * V.distance(P2))) * 180 / sp.pi


def near(x, y, tol=1e-10):
    return abs(sp.N(x - y, 30)) < tol


# --- the theorem, from coordinates: C=(0,0), B=(a,0), A=(b cos g, b sin g); acute and obtuse g alike
a, b, g = sp.symbols("a b g", positive=True)
c2 = (b * sp.cos(g) - a) ** 2 + (b * sp.sin(g)) ** 2
ok("cosine law", sp.simplify(c2 - (a**2 + b**2 - 2 * a * b * sp.cos(g))) == 0)
CD = sp.symbols("CD")
ok("proof step, acute", sp.expand(b**2 - CD**2 + (a - CD) ** 2 - (a**2 + b**2 - 2 * a * CD)) == 0)
ok("proof step, obtuse", sp.expand(b**2 - CD**2 + (a + CD) ** 2 - (a**2 + b**2 + 2 * a * CD)) == 0)
ok("cos(180-g) = -cos g", sp.simplify(sp.cos(sp.pi - g) + sp.cos(g)) == 0)
ok("gamma = 90 gives Pythagoras", cos(90) == 0)

# --- examples ---
ok("E1 c", 25 + 64 - 2 * 5 * 8 * cos(60) == 49)
ok("E1 alpha", R(64 + 49 - 25, 2 * 8 * 7) == R(11, 14) and r2(acos(R(11, 14))) == "38.21")
ok("E1 beta", r2(120 - acos(R(11, 14))) == "81.79")
ok("E2 cos", R(16 + 25 - 49, 40) == -R(1, 5) and r2(acos(-R(1, 5))) == "101.54" and 49 > 16 + 25)
ok("E2 area", sp.simplify(R(1, 2) * 4 * 5 * sqrt(R(96, 100)) - 4 * sqrt(6)) == 0 and r2(4 * sqrt(6)) == "9.80")
ok("E2 area by Heron", sp.simplify(sqrt(8 * 4 * 3 * 1) - 4 * sqrt(6)) == 0)
ok("E3", 36 + 100 - 2 * 6 * 10 * cos(120) == 196 and sqrt(196) == 14)
ok("E4 cos", R(49 + 64 - 81, 2 * 7 * 8) == R(2, 7))
ok("E4 AM", 49 + 16 - 2 * 7 * 4 * R(2, 7) == 49)
# E5 (2025/8 Q5 b)
k = sp.symbols("k", positive=True)
x = sp.symbols("x", positive=True)  # x = cos(alpha)
eq = (k / x) ** 2 + (R(3, 2) * k) ** 2 - 2 * (k / x) * R(3, 2) * k * x - R(13, 4) * k**2
ok("E5 3.25 = 13/4, 1.5^2 = 2.25", R(13, 4) == sp.Rational("3.25") and R(3, 2) ** 2 == sp.Rational("2.25"))
ok("E5 cos alpha", sp.solve(eq, x) == [R(1, 2)] and acos(R(1, 2)) == 60)
# model: B=(0,0), A=(1,0), C=(0,tan60); D with AD=1.5 at angle 60 from AC (away from B)
A_, B_, C_ = sp.Point(1, 0), sp.Point(0, 0), sp.Point(0, sqrt(3))
D_ = A_ + R(3, 2) * sp.Point(cos(60), sin(60))  # ray AC is at 120 deg; rotate by -60 -> 60 deg
ok("E5 model", near(angle(C_, A_, D_), 60) and near(angle(C_, A_, B_), 60) and sp.simplify(C_.distance(D_) ** 2 - R(13, 4)) == 0)

# --- practice ---
ok("A1", 9 + 25 - 2 * 3 * 5 * cos(120) == 49)
ok("A2", R(49 + 64 - 169, 112) == -R(1, 2) and acos(-R(1, 2)) == 120)
ok("A3", 64 < 36 + 49 and 49 > 9 + 25 and 225 == 81 + 144)
ok("A4", sp.simplify(2 + 9 - 2 * sqrt(2) * 3 * cos(45)) == 5 and r2(sqrt(5)) == "2.24")
c2v = 25 + 49 - 70 * cos(40)
cv = sqrt(c2v)
al = acos((49 + c2v - 25) / (2 * 7 * cv))
ok("B1 c", r2(c2v) == "20.38" and r2(cv) == "4.51")
ok("B1 alpha, beta", r2(al) == "45.40" and r2(140 - al) == "94.60")
ok("B1 sine-law trap", r2(sp.asin(7 * sin(40) / cv) * 180 / sp.pi) == "85.40")
d2 = 144 + 81 - 2 * 12 * 9 * cos(70)
ok("B2", r2(d2) == "151.12" and r2(sqrt(d2)) == "12.29")
ok("B3", R(25 + 36 - 49, 60) == R(1, 5) and sp.simplify(15 * sqrt(R(96, 100)) - 6 * sqrt(6)) == 0 and r2(6 * sqrt(6)) == "14.70"
   and sp.simplify(sqrt(9 * 4 * 3 * 2) - 6 * sqrt(6)) == 0)
ok("B4", sp.expand(k**2 + 4 * k**2 - 2 * k * 2 * k * cos(60)) == 3 * k**2 and (2 * k) ** 2 == k**2 + 3 * k**2)

# C1 (2023/1 Q5), R = 1
m, Rr = sp.symbols("m R", positive=True)
CE2 = m**2 + Rr**2 / 4 - 2 * m * (Rr / 2) * (m / (2 * Rr))
ok("C1 b", sp.simplify(CE2 - (2 * m**2 + Rr**2) / 4) == 0)
solm = sp.solve(sp.Eq(4 * Rr**2 - m**2, (2 * m**2 + Rr**2) / 4), m**2)
ok("C1 c m^2", solm == [R(5, 2) * Rr**2])
ca = sqrt(R(5, 2)) / 2
ok("C1 c alpha", sp.simplify(ca - sqrt(10) / 4) == 0 and r2(acos(ca)) == "37.76")
# coordinates: O=(0,0), B=(0,1), D=(0,-1), C on the circle, left side, with CD = m = sqrt(2.5)
al1 = sp.acos(ca)  # radians
O_ = sp.Point(0, 0); Bc = sp.Point(0, 1); Dc = sp.Point(0, -1); Ec = sp.Point(0, -R(1, 2))
Cc = Dc + sqrt(R(5, 2)) * sp.Point(-sp.sin(al1), sp.cos(al1))
ok("C1 model C on circle", near(Cc.distance(O_), 1) and near(angle(Cc, Dc, Bc) * sp.pi / 180, al1))
ok("C1 model BC = EC", near(Bc.distance(Cc), Ec.distance(Cc)))
ok("C1 model CE formula", near(Ec.distance(Cc), sqrt(2 * R(5, 2) + 1) / 2))
Gc = sp.Point(sp.sin(al1), -sp.cos(al1))  # OG parallel to CD, on the other side of BD
ok("C1 d OG parallel CD", near((Gc - O_).x * (Cc - Dc).y - (Gc - O_).y * (Cc - Dc).x, 0) and Gc.x > 0 and Cc.x < 0)
EG2 = R(5, 4) - ca
ok("C1 d EG^2", near(Ec.distance(Gc) ** 2, EG2) and r4(EG2) == "0.4594")
cosOEG = (R(1, 4) + EG2 - 1) / sqrt(EG2)
ok("C1 d cos", r4(cosOEG) == "-0.4287")
ok("C1 d angle", r2(acos(cosOEG)) == "115.38" and near(angle(O_, Ec, Gc), acos(cosOEG)))
ok("C1 d sine-law alternatives", r2(180 - acos(cosOEG)) == "64.62")

# C2 (2025/6 Q5 c-d)
r = sp.symbols("r", positive=True)
ok("C2 c CK^2", sp.expand((2 * r) ** 2 + r**2 - 2 * 2 * r * r * cos(120)) == 7 * r**2 and sp.solve(7 * r**2 - 175, r) == [5])
# equilateral triangle with inradius 5: side 10*sqrt(3); C=(0,0), B=(10 sqrt3, 0), O=(5 sqrt3, 5)
Ct = sp.Point(0, 0); Bt = sp.Point(10 * sqrt(3), 0); Ot = sp.Point(5 * sqrt(3), 5)
At = sp.Point(5 * sqrt(3), 15)
ok("C2 model", sp.simplify(At.distance(Bt) - 10 * sqrt(3)) == 0 and sp.simplify(Ct.distance(Ot) - 10) == 0 and sp.Line(At, Bt).distance(Ot) == 5)
Kt = Ot + (Bt - Ot) * R(5, 10)
ok("C2 c in model", sp.simplify(Ct.distance(Kt) ** 2) == 175)
ok("C2 d height", Kt.y == R(5, 2) and 5 * sin(30) == R(5, 2))
CE = sp.Rational(18) / (R(1, 2) * R(5, 2))
ok("C2 d CE", CE == sp.Rational("14.4"))
ok("C2 d CB", sp.simplify(2 * 10 * cos(30) - 10 * sqrt(3)) == 0)
ok("C2 d BE", r2(10 * sqrt(3) - CE) == "2.92" and CE < 10 * sqrt(3))
ok("C2 d area in model", sp.Triangle(Ct, Kt, sp.Point(CE, 0)).area in (18, -18))

# C3
bb, cc, aa, d, th = sp.symbols("b c a d theta", positive=True)
e1 = d**2 + aa**2 / 4 - d * aa * sp.cos(th) - cc**2
e2 = d**2 + aa**2 / 4 + d * aa * sp.cos(th) - bb**2
ok("C3 a", sp.simplify(sp.solve(sp.expand(e1 + e2), d**2)[0] - (2 * bb**2 + 2 * cc**2 - aa**2) / 4) == 0)
ok("C3 b", R(2 * 36 + 2 * 64 - 100, 4) == 25 and 100 == 36 + 64)
ok("C3 formula agrees with E4", R(2 * 81 + 2 * 49 - 64, 4) == 49)

# --- self check ---
ok("Q2", 4 + 9 - 2 * 2 * 3 * cos(60) == 7)
ok("Q3", 64 > 25 + 36)
ok("Q6", R(9 + 25 - 49, 30) == -R(1, 2) and acos(-R(1, 2)) == 120)

print(f"\n{count} checks passed")
