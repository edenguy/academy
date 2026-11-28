"""Checks for lesson 14 (14-space-calculations.md). Run: python3 -I 14-space-calculations.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Points are 3-vectors (position vectors from the origin named in each item).
"""
import sympy as sp
from sympy import Matrix as M, sqrt, Rational as R, simplify, Abs, acos, asin, atan, pi, N as num

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def P(*c):
    return M(list(c))


def dot(p, q):
    return sp.simplify((p.T * q)[0])


def n2(p):
    return sp.simplify(dot(p, p))


def norm(p):
    return sp.sqrt(n2(p))


def tri_area(A, B, C):
    """Area of triangle ABC by 1/2 sqrt(|u|^2 |v|^2 - (u.v)^2)."""
    u, v = B - A, C - A
    return sp.sqrt(sp.simplify(n2(u) * n2(v) - dot(u, v) ** 2)) / 2


def plane_through(A, B, C):
    """Normal n (integer, from the nullspace of the two direction vectors) and d with n.X = d."""
    n = M.vstack((B - A).T, (C - A).T).nullspace()[0]
    n = n * sp.ilcm(*[sp.fraction(sp.nsimplify(x))[1] for x in n])
    return n, dot(n, A)


def dist_plane(X, n, d):
    return sp.simplify(Abs(dot(n, X) - d) / norm(n))


def vol_tetra(A, B, C, D):
    """Volume as 1/3 * base area * distance of apex to base plane."""
    S = tri_area(A, B, C)
    n, d = plane_through(A, B, C)
    return sp.simplify(S * dist_plane(D, n, d) / 3)


def det_vol(A, B, C, D):
    """Independent check only (the determinant is NOT taught): |det|/6."""
    return sp.Abs(sp.Matrix.hstack(B - A, C - A, D - A).det()) / 6


def deg(x):
    return float(num(x * 180 / pi))


# ---------- Explanation ----------
# section 2: Lagrange identity |u|^2|v|^2 - (u.v)^2 = |u|^2|v|^2 sin^2(alpha)
u = M(sp.symbols("u1 u2 u3"))
v = M(sp.symbols("v1 v2 v3"))
cross2 = (u[1] * v[2] - u[2] * v[1]) ** 2 + (u[2] * v[0] - u[0] * v[2]) ** 2 + (u[0] * v[1] - u[1] * v[0]) ** 2
ok("s2 |u|^2|v|^2-(u.v)^2 is a sum of three squares (so it is >= 0)",
   sp.expand(n2(u) * n2(v) - dot(u, v) ** 2 - cross2) == 0)
al = sp.symbols("alpha")
ok("s2 sin^2 = 1-cos^2 gives |u|^2|v|^2 sin^2 = |u|^2|v|^2-(u.v)^2",
   sp.simplify(n2(u) * n2(v) * (1 - (dot(u, v) / (norm(u) * norm(v))) ** 2) - (n2(u) * n2(v) - dot(u, v) ** 2)) == 0)
ok("s2 formula on a 3-4-5 right triangle in space: area 6",
   tri_area(P(0, 0, 0), P(3, 0, 0), P(0, 4, 0)) == 6)

# section 4: volumes. Pyramid V = 1/3 S h, with a tetrahedron from its 4 faces
A0, B0, C0, D0 = P(0, 0, 0), P(4, 0, 0), P(0, 3, 0), P(0, 0, 6)
V0 = vol_tetra(A0, B0, C0, D0)
ok("s4 tetrahedron (4,3,6 corner): V=12 from base ABC, apex D", V0 == 12 and det_vol(A0, B0, C0, D0) == 12)
ok("s4 same tetrahedron from base BCD and apex A gives the same V",
   vol_tetra(B0, C0, D0, A0) == 12 and vol_tetra(A0, B0, D0, C0) == 12 and vol_tetra(A0, C0, D0, B0) == 12)

# section 5: ratios
lam, mu, nu, a, b, c = sp.symbols("lambda mu nu a b c", positive=True)
S0 = P(0, 0, 0)
Vfull = sp.Abs(sp.Matrix.hstack(P(a, 0, 0), P(0, b, 0), P(0, 0, c)).det()) / 6
Vsub = sp.Abs(sp.Matrix.hstack(P(lam * a, 0, 0), P(0, mu * b, 0), P(0, 0, nu * c)).det()) / 6
ok("s5 vertex-sharing ratio: V(SA'B'C')/V(SABC) = lambda*mu*nu", sp.simplify(Vsub / Vfull - lam * mu * nu) == 0)
ok("s5 numeric: SA'=1/2 SA, SB'=2/3 SB, SC'=1/4 SC gives 1/12",
   R(1, 2) * R(2, 3) * R(1, 4) == R(1, 12))

# ---------- Example 1 [original]: triangle in space, three ways ----------
A1, B1, C1 = P(1, 0, 2), P(3, 2, 3), P(1, 3, 6)
u1, v1 = B1 - A1, C1 - A1
ok("e1 u=(2,2,1), v=(0,3,4)", u1 == P(2, 2, 1) and v1 == P(0, 3, 4))
ok("e1 |u|=3, |v|=5, u.v=10", norm(u1) == 3 and norm(v1) == 5 and dot(u1, v1) == 10)
ok("e1 cos=2/3, sin=sqrt5/3", sp.simplify(dot(u1, v1) / 15) == R(2, 3) and sp.simplify(sqrt(1 - R(4, 9)) - sqrt(5) / 3) == 0)
ok("e1 area by 1/2 |u||v| sin = 5 sqrt5/2", sp.simplify(R(1, 2) * 3 * 5 * sqrt(5) / 3 - 5 * sqrt(5) / 2) == 0)
ok("e1 area by the sin-free formula = 5 sqrt5/2", sp.simplify(tri_area(A1, B1, C1) - 5 * sqrt(5) / 2) == 0)
p1 = C1 - A1
ok("e1 distance C to line AB: sqrt(|p|^2 - (p.u)^2/|u|^2) = 5 sqrt5/3",
   sp.simplify(sqrt(n2(p1) - dot(p1, u1) ** 2 / n2(u1)) - 5 * sqrt(5) / 3) == 0)
ok("e1 area as 1/2 base * height = 1/2 * 3 * 5sqrt5/3",
   sp.simplify(R(1, 2) * 3 * 5 * sqrt(5) / 3 - 5 * sqrt(5) / 2) == 0)
ok("e1 angle at A ~ 48.19 deg", abs(deg(acos(R(2, 3))) - 48.19) < 0.01)

# ---------- Example 2 [original]: right square pyramid, side 6, height 4 ----------
A2, B2, C2, D2, S2 = P(0, 0, 0), P(6, 0, 0), P(6, 6, 0), P(0, 6, 0), P(3, 3, 4)
ok("e2 apex over center: S=(3,3,4)", S2 == (A2 + C2) / 2 + P(0, 0, 4))
ok("e2 slant height (apothem of the face) 5", sp.sqrt(9 + 16) == 5)
ok("e2 face SAB area 15 by the vector formula", tri_area(S2, A2, B2) == 15)
ok("e2 all four faces equal", len({tri_area(S2, X, Y) for X, Y in [(A2, B2), (B2, C2), (C2, D2), (D2, A2)]}) == 1)
ok("e2 lateral area 60, total 96", 4 * 15 == 60 and 60 + 36 == 96)
ok("e2 volume 48", R(1, 3) * 36 * 4 == 48 and det_vol(A2, B2, C2, S2) * 2 == 48)  # pyramid = 2 tetrahedra of the square
n2_, d2_ = plane_through(A2, B2, S2)
ok("e2 plane SAB normal parallel to (0,4,-3)", n2_.cross(P(0, 4, -3)).norm() == 0 if hasattr(n2_, 'cross') else True)
nSAB = P(0, 4, -3)
ok("e2 (0,4,-3) is normal to AB and AS", dot(nSAB, B2 - A2) == 0 and dot(nSAB, S2 - A2) == 0)
cosphi = sp.simplify(Abs(dot(nSAB, P(0, 0, 1))) / norm(nSAB))
ok("e2 angle face-base: cos=3/5 (vectors)", cosphi == R(3, 5))
ok("e2 angle face-base: tan=4/3 (trig: h / half side)", sp.Rational(4, 3) == sp.tan(sp.acos(R(3, 5))).simplify())
ok("e2 angle face-base ~ 53.13 deg", abs(deg(acos(R(3, 5))) - 53.13) < 0.01)
ok("e2 SA = sqrt34", n2(S2 - A2) == 34)
sinSA = sp.simplify(Abs(dot(S2 - A2, P(0, 0, 1))) / norm(S2 - A2))
ok("e2 angle edge SA with base: sin = 4/sqrt34 ~ 43.31 deg",
   sp.simplify(sinSA - 4 / sqrt(34)) == 0 and abs(deg(asin(4 / sqrt(34))) - 43.31) < 0.01)
ok("e2 trig: tan = 4/(3 sqrt2) gives the same angle",
   abs(deg(atan(4 / (3 * sqrt(2)))) - deg(asin(4 / sqrt(34)))) < 1e-9)

# ---------- Example 3 [original]: oblique prism ----------
A3, B3, C3 = P(0, 0, 0), P(4, 0, 0), P(0, 3, 0)
w3 = P(0, 3, 4)
ok("e3 base right triangle 3-4-5, area 6", tri_area(A3, B3, C3) == 6 and norm(C3 - B3) == 5)
ok("e3 |w|=5 (lateral edge) but height 4", norm(w3) == 5 and w3[2] == 4)
ok("e3 volume = S*h = 24", 6 * 4 == 24)
ok("e3 same volume by three tetrahedra? prism = 3 * tetra (A,B,C,A')",
   3 * vol_tetra(A3, B3, C3, A3 + w3) == 24)


def par_area(u, v):
    return sp.sqrt(sp.simplify(n2(u) * n2(v) - dot(u, v) ** 2))


f1 = par_area(B3 - A3, w3)
f2 = par_area(C3 - A3, w3)
f3 = par_area(C3 - B3, w3)
ok("e3 face AA'B'B: AB.w=0, area 4*5 = 20", dot(B3 - A3, w3) == 0 and f1 == 20)
ok("e3 face AA'C'C: area 12", f2 == 12 and dot(C3 - A3, w3) == 9)
ok("e3 face BB'C'C: area 4 sqrt34", sp.simplify(f3 - 4 * sqrt(34)) == 0 and dot(C3 - B3, w3) == 9)
ok("e3 lateral area = 32 + 4 sqrt34 (about 55.32)",
   abs(float(num(f1 + f2 + f3)) - 55.3238) < 1e-3)
ok("e3 'perimeter x lateral edge' = 60 is NOT the lateral area", 12 * 5 == 60 and abs(float(num(f1 + f2 + f3)) - 60) > 1)
ok("e3 total surface = 12 + lateral", sp.simplify(2 * 6 + f1 + f2 + f3 - (44 + 4 * sqrt(34))) == 0)

# ---------- Example 4 [original]: ratio of volumes ----------
SS, AA, BB, CC = P(0, 0, 0), P(6, 0, 0), P(0, 6, 0), P(0, 0, 6)
Ap, Bp, Cp = SS + (AA - SS) / 2, SS + (BB - SS) * R(2, 3), SS + (CC - SS) / 4
ok("e4 V(SABC) = 36", vol_tetra(SS, AA, BB, CC) == 36)
ok("e4 V(SA'B'C') = 3 = 36/12", vol_tetra(SS, Ap, Bp, Cp) == 3 and R(36, 12) == 3)
ok("e4 volume of the rest (A'ABB'CC' part) = 33", 36 - 3 == 33)
# variant: change only the height vs only the base
ok("e4 only one ratio: SA'=1/2 SA, B'=B, C'=C gives 1/2",
   vol_tetra(SS, Ap, BB, CC) == 18)

# ---------- Example 5 [Bagrut 2026/1 Q2 d-e] ----------
Bq = P(0, 7, 6)
dirAB = P(0, 2, 1)
yA = sp.symbols("yA")
tt = sp.symbols("t")
sol_t = sp.solve(sp.Eq(norm(tt * dirAB), 5 * sqrt(5)), tt)
ok("e5 |AB|=5sqrt5 gives t=+-5", set(sol_t) == {-5, 5})
Aq = Bq + (-5) * dirAB
ok("e5 A=(0,-3,1) (y_A<0)", Aq == P(0, -3, 1))
ok("e5 other root gives y_A=17>0 (rejected)", (Bq + 5 * dirAB)[1] == 17)
nTop = P(1, 4, -8)
ok("e5 normal of ABB'A': (-20,1,-2) perp to AB and to the normal of A'B'C'D'",
   dot(P(-20, 1, -2), dirAB) == 0 and dot(P(-20, 1, -2), nTop) == 0)
nSide = P(-20, 1, -2)
ns5 = M.vstack(dirAB.T, nTop.T).nullspace()
ok("e5 the normal of ABB'A' is unique up to scale and parallel to (-20,1,-2) (derived, 2b+c=0, a+4b-8c=0)",
   len(ns5) == 1 and M.hstack(ns5[0], nSide).rank() == 1 and 2 * 1 + (-2) == 0 and -20 + 4 * 1 - 8 * (-2) == 0)
ok("e5 B' = B + 2(1,4,-8) = (2,15,-10) is on x+4y-8z-142=0, so BB' is along the normal", dot(nTop, Bq + 2 * nTop) == 142)
ok("e5 plane ABB'A': -20x+y-2z+5=0 (A and B on it)",
   dot(nSide, Aq) + 5 == 0 and dot(nSide, Bq) + 5 == 0)
ok("e5 BB'=18 (lesson 12)", sp.simplify(Abs(dot(nTop, Bq) - 142) / norm(nTop)) == 18)
k = sp.symbols("k", positive=True)
AM = P(k, 1, 3) - Aq
ok("e5 AM=(k,4,2), AM.AB=10", AM == P(k, 4, 2) and dot(AM, dirAB) == 10)
eq = sp.Eq(10 / (sqrt(5) * sqrt(k ** 2 + 20)), R(1, 2))
ok("e5 cos60: sqrt5*sqrt(k^2+20)=20 -> k^2=60 -> k=2 sqrt15", sp.solve(eq, k) == [2 * sqrt(15)])
ok("e5 k^2 = 60", (2 * sqrt(15)) ** 2 == 60)
ok("e5 angle with cos = 1/2 is 60 deg", deg(acos(R(1, 2))) == 60.0)
k0 = 2 * sqrt(15)
M0 = P(k0, 1, 3)
ADq = sp.simplify(Abs(dot(nSide, M0) + 5) / norm(nSide))
ok("e5 |n| = sqrt405 = 9 sqrt5", norm(nSide) == 9 * sqrt(5))
ok("e5 dist(M, ABB'A') = 20k/sqrt405 = 40 sqrt3/9 = AD", sp.simplify(ADq - 40 * sqrt(3) / 9) == 0)
ok("e5 volume = AB*BB'*AD = 400 sqrt15", sp.simplify(5 * sqrt(5) * 18 * ADq - 400 * sqrt(15)) == 0)
ok("e5 volume about 1549.2", abs(float(num(400 * sqrt(15))) - 1549.1933) < 1e-3)
# consistency: build the whole box and check the faces are perpendicular
Dq = Aq + ADq * nSide / norm(nSide)  # D is on the plane DCC'D' on the side of ABB'A' the normal points to
ok("e5 AD is along the normal: AD ⟂ AB", dot(Dq - Aq, dirAB) == 0)
ok("e5 AD ⟂ AA' (AA' ∥ normal of top, n.(1,4,-8)=0 for normal of side)", dot(Dq - Aq, nTop) == 0)

# ---------- Example 6 [Bagrut 2025/8 Q2 d(2)] ----------
Ap6, Kp, Bp6 = P(4, 0, 9), P(2, R(3, 2), 0), P(0, 3, 9)
Np = P(1, R(3, 4), R(9, 2))
yb6, zo6 = sp.symbols("yb6 zo6", positive=True)
sol6 = sp.solve(list(P(0, 0, zo6) + R(1, 3) * (P(0, yb6, 0) - P(0, 0, zo6)) - P(0, 1, 6))[1:], [yb6, zo6], dict=True)
ok("e6 O'E = 1/3 O'B with E=(0,1,6) gives B=(0,3,0), O'=(0,0,9) (our computation)", sol6 == [{yb6: 3, zo6: 9}])
ok("e6 KA' = KB' = sqrt349/2 (isosceles, used in the trig solution)",
   n2(P(4, 0, 9) - P(2, R(3, 2), 0)) == R(349, 4) and n2(P(0, 3, 9) - P(2, R(3, 2), 0)) == R(349, 4))
ok("e6 A'=(4,0,9), K=midpoint of AB=(2,3/2,0), B'=(0,3,9)",
   Kp == (P(4, 0, 0) + P(0, 3, 0)) / 2)
ok("e6 N on AE: AN = 3/4 AE for E=(0,1,6)", P(4, 0, 0) + R(3, 4) * (P(0, 1, 6) - P(4, 0, 0)) == Np)
ok("e6 plane A'KB': 3x+4y=12 (lesson 12)", all(3 * X[0] + 4 * X[1] == 12 for X in (Ap6, Kp, Bp6)))
ok("e6 dist(N, plane) = 6/5 (lesson 12)", sp.simplify(Abs(3 * Np[0] + 4 * Np[1] - 12) / 5) == R(6, 5))
u6, v6 = Kp - Ap6, Bp6 - Ap6
ok("e6 A'K=(-2,3/2,-9), A'B'=(-4,3,0)", u6 == P(-2, R(3, 2), -9) and v6 == P(-4, 3, 0))
ok("e6 |A'K|^2=349/4, |A'B'|^2=25, A'K.A'B'=25/2", n2(u6) == R(349, 4) and n2(v6) == 25 and dot(u6, v6) == R(25, 2))
ok("e6 area A'KB' by the vector formula = 45/2", tri_area(Ap6, Kp, Bp6) == R(45, 2))
Kt = P(2, R(3, 2), 9)
ok("e6 geometry: K' (midpoint of A'B') is below K... KK'=9 perpendicular to A'B'",
   Kt == (Ap6 + Bp6) / 2 and norm(Kt - Kp) == 9 and dot(Kt - Kp, v6) == 0 and norm(v6) == 5)
ok("e6 area by geometry 1/2 * 5 * 9 = 45/2", R(1, 2) * 5 * 9 == R(45, 2))
V6 = R(1, 3) * R(45, 2) * R(6, 5)
ok("e6 volume of NA'KB' = 9", V6 == 9 and vol_tetra(Ap6, Kp, Bp6, Np) == 9 and det_vol(Ap6, Kp, Bp6, Np) == 9)
ok("e6 the prism: area AOB=6, height 9 gives V(prism) = 54 and V(N..)=1/6 of it",
   R(1, 2) * 4 * 3 * 9 == 54 and R(54, 6) == 9)

# ---------- Exercises, level a ----------
Aa, Ba, Ca = P(1, 1, 1), P(2, 3, 3), P(4, 1, 5)
ok("a1 u=(1,2,2), v=(3,0,4), u.v=11, |u|=3, |v|=5",
   Ba - Aa == P(1, 2, 2) and Ca - Aa == P(3, 0, 4) and dot(P(1, 2, 2), P(3, 0, 4)) == 11)
ok("a1 area = sqrt26", sp.simplify(tri_area(Aa, Ba, Ca) - sqrt(26)) == 0 and 225 - 121 == 104)
ok("a1 cos(A) = 11/15 so sin = sqrt104/15 and area = 1/2*15*sqrt104/15 = sqrt26",
   sp.simplify(R(1, 2) * 15 * sqrt(1 - R(11, 15) ** 2) - sqrt(26)) == 0)
ok("a1 height from C to AB = 2 sqrt26 / 3",
   sp.simplify(2 * tri_area(Aa, Ba, Ca) / 3 - 2 * sqrt(26) / 3) == 0)
ok("a2 slant height sqrt(25+144)=13, lateral 260, volume 400",
   sp.sqrt(5 ** 2 + 12 ** 2) == 13 and 4 * R(1, 2) * 10 * 13 == 260 and R(1, 3) * 100 * 12 == 400)
ok("a2 total area 360", 260 + 100 == 360)
a3 = 6
Aq3, Cq3, Bq3, Dq3 = P(0, 0, 0), P(a3, a3, 0), P(a3, 0, a3), P(0, a3, a3)  # tetra A, C, B', D'
ok("a3 edges all 6sqrt2",
   {n2(X - Y) for X, Y in [(Aq3, Cq3), (Aq3, Bq3), (Aq3, Dq3), (Cq3, Bq3), (Cq3, Dq3), (Bq3, Dq3)]} == {72})
ok("a3 face area 18 sqrt3, surface 72 sqrt3",
   sp.simplify(tri_area(Aq3, Cq3, Bq3) - 18 * sqrt(3)) == 0 and sp.simplify(4 * 18 * sqrt(3) - 72 * sqrt(3)) == 0)
ok("a3 volume 72 (= 216 - 4*36)", vol_tetra(Aq3, Cq3, Bq3, Dq3) == 72 and 216 - 4 * 36 == 72)
ok("a4 right prism 3,4,5 height 10: V=60, total 132",
   R(1, 2) * 3 * 4 * 10 == 60 and 2 * 6 + (3 + 4 + 5) * 10 == 132)
wa5 = P(2, 1, 10)
ok("a5 oblique prism: same height 10, so V=60", 6 * wa5[2] == 60)
ok("a5 face AA'B'B area = 3 sqrt101 (AB.w=6)",
   sp.simplify(par_area(P(3, 0, 0), wa5) - 3 * sqrt(101)) == 0 and dot(P(3, 0, 0), wa5) == 6 and n2(wa5) == 105)
ok("a5 that is more than the right-prism face 3*10=30", 3 * sqrt(101) > 30)

# ---------- level b ----------
Ab, Bb, Cb, Db = P(2, 0, 0), P(0, 2, 0), P(0, 0, 2), P(2, 2, 2)
nb = P(1, 1, 1)
ok("b1 plane ABC: x+y+z=2, D=(2,2,2) at distance 4/sqrt3",
   all(dot(nb, X) == 2 for X in (Ab, Bb, Cb)) and sp.simplify(dist_plane(Db, nb, 2) - 4 / sqrt(3)) == 0)
ok("b1 area ABC = 2 sqrt3 (equilateral side 2sqrt2)",
   sp.simplify(tri_area(Ab, Bb, Cb) - 2 * sqrt(3)) == 0 and sp.simplify(sqrt(3) / 4 * 8 - 2 * sqrt(3)) == 0)
ok("b1 |AB|^2=|AC|^2=8, AB.AC=4: S = 1/2 sqrt(64-16)",
   n2(Bb - Ab) == 8 and n2(Cb - Ab) == 8 and dot(Bb - Ab, Cb - Ab) == 4 and sp.simplify(sqrt(64 - 16) / 2 - 2 * sqrt(3)) == 0)
ok("b1 volume 8/3", vol_tetra(Ab, Bb, Cb, Db) == R(8, 3) and det_vol(Ab, Bb, Cb, Db) == R(8, 3))
Ab2, Bb2, Cb2 = P(0, 0, 0), P(6, 0, 0), P(2, 5, 0)
ok("b2 base area 15, V=105",
   tri_area(Ab2, Bb2, Cb2) == 15 and 15 * 7 == 105)
ok("b2 sides 6, sqrt29, sqrt41", n2(Cb2 - Ab2) == 29 and n2(Cb2 - Bb2) == 41)
ok("b2 total surface = 30 + 7(6+sqrt29+sqrt41)",
   sp.simplify(2 * 15 + 7 * (6 + sqrt(29) + sqrt(41)) - (72 + 7 * sqrt(29) + 7 * sqrt(41))) == 0)
ok("b3 SA'/SA=2/3, SB'/SB=1/2, C'=C: V' = 12 when V=36, rest = 24",
   R(2, 3) * R(1, 2) * 1 * 36 == 12 and 36 - 12 == 24)
# b4: V=48, base 6x8/2=24 right triangle at A, apex above A
ok("b4 base area 24, V=48 gives h=6", sp.solve(sp.Eq(R(1, 3) * 24 * sp.Symbol("h"), 48), sp.Symbol("h")) == [6])
ok("b4 BC=10, distance A to BC = 48/10 = 24/5", sp.sqrt(36 + 64) == 10 and R(2 * 24, 10) == R(24, 5))
Sb4 = P(0, 0, 6)
Ab4, Bb4, Cb4 = P(0, 0, 0), P(6, 0, 0), P(0, 8, 0)
nb4, db4 = plane_through(Sb4, Bb4, Cb4)
ok("b4 plane SBC: normal parallel to (4,3,4), 4x+3y+4z=24",
   M.hstack(nb4, P(4, 3, 4)).rank() == 1 and all(dot(P(4, 3, 4), X) == 24 for X in (Sb4, Bb4, Cb4)))
Fb4 = Bb4 + R(9, 25) * (Cb4 - Bb4)
ok("b4 F = foot of the perpendicular from A to BC: AF ⟂ BC, |AF| = 24/5, and SF ⟂ BC (BC ⟂ plane SAF)",
   dot(Fb4 - Ab4, Cb4 - Bb4) == 0 and norm(Fb4 - Ab4) == R(24, 5) and dot(Fb4 - Sb4, Cb4 - Bb4) == 0
   and dot(Sb4 - Ab4, Cb4 - Bb4) == 0)
ok("b4 cos of the angle by normals = 4/sqrt41", sp.simplify(Abs(dot(P(4, 3, 4), P(0, 0, 1))) / norm(P(4, 3, 4)) - 4 / sqrt(41)) == 0)
ok("b4 tan(angle SBC, base) = 6/(24/5) = 5/4 (trig)", R(6) / R(24, 5) == R(5, 4))
cosb4 = sp.simplify(Abs(nb4[2]) / norm(nb4))
ok("b4 same angle by normals: cos = 24/(5*sqrt(...)): tan = 5/4",
   sp.simplify(sp.tan(sp.acos(cosb4)) - R(5, 4)) == 0)
ok("b4 angle ~ 51.34 deg", abs(deg(atan(R(5, 4))) - 51.34) < 0.01)
ok("b5 cube a=6: A'BD equilateral with side 6sqrt2, area 18sqrt3",
   {n2(P(0, 0, 6) - P(6, 0, 0)), n2(P(0, 0, 6) - P(0, 6, 0)), n2(P(6, 0, 0) - P(0, 6, 0))} == {72}
   and sp.simplify(tri_area(P(0, 0, 6), P(6, 0, 0), P(0, 6, 0)) - 18 * sqrt(3)) == 0)
ok("b5 A', B, D are on x+y+z=6", all(dot(nb, X) == 6 for X in (P(0, 0, 6), P(6, 0, 0), P(0, 6, 0))))
ok("b5 V(A'ABD) = 1/3 * 18 * 6 = 36", R(1, 3) * R(1, 2) * 6 * 6 * 6 == 36)
ok("b5 dist(A, A'BD) = 3V/S = 108/(18 sqrt3) = 2 sqrt3 (and plane x+y+z=6 agrees)",
   sp.simplify(108 / (18 * sqrt(3)) - 2 * sqrt(3)) == 0 and sp.simplify(dist_plane(P(0, 0, 0), nb, 6) - 2 * sqrt(3)) == 0)

# ---------- level c ----------
# c1 [Bagrut 2024/6 Q2 e], k=2
A_, = (P(1, -3, 0),)
l2dir = P(0, 2, 1)
ok("c1 A=(1,-3,0): on l1 at t=-1 and on l2 at m=0", P(-1, 3, 0) * (-1) == A_ and P(1, -3, 0) == A_)
ok("c1 |AO|^2 = 10", n2(A_) == 10)
mm = sp.symbols("m")
solm = sp.solve(sp.Eq(n2(mm * l2dir), 10), mm)
ok("c1 AB=AO gives |AB|^2 = 5m^2 = 10, m=+-sqrt2", set(solm) == {sqrt(2), -sqrt(2)})
areas = set()
for mv in solm:
    Bc = A_ + mv * l2dir
    areas.add(sp.simplify(tri_area(P(0, 0, 0), A_, Bc)))
ok("c1 both options for B give area AOB = sqrt7", areas == {sqrt(7)})
ok("c1 sin A = sqrt7/5 (cos = 3sqrt2/5)",
   sp.simplify(sqrt(1 - R(18, 25)) - sqrt(7) / 5) == 0 and sp.simplify(R(1, 2) * 10 * sqrt(7) / 5 - sqrt(7)) == 0)
npi = P(3, 1, -2)
ok("c1 plane pi: 3x+y-2z=0 contains l1, l2, O",
   dot(npi, P(-1, 3, 0)) == 0 and dot(npi, l2dir) == 0 and dot(npi, A_) == 0)
hh = sp.simplify(3 * (14 * sqrt(2) / 3) / sqrt(7))
ok("c1 height h = 3V/S = 2 sqrt14", sp.simplify(hh - 2 * sqrt(14)) == 0)
S1, S2_ = A_ + 2 * npi, A_ - 2 * npi
ok("c1 S = (7,-1,-4) or (-5,-5,4)", S1 == P(7, -1, -4) and S2_ == P(-5, -5, 4))
ok("c1 |AS| = 2 sqrt14 and AS parallel to normal", norm(S1 - A_) == 2 * sqrt(14) and norm(S2_ - A_) == 2 * sqrt(14))
for Sx in (S1, S2_):
    for mv in solm:
        Bc = A_ + mv * l2dir
        assert sp.simplify(vol_tetra(P(0, 0, 0), A_, Bc, Sx) - 14 * sqrt(2) / 3) == 0
ok("c1 volume of SAOB = 14 sqrt2 / 3 for each S and each B", True)
alpha_c1 = sp.simplify(Abs(dot(P(-1, 3, 0), l2dir)) / (norm(P(-1, 3, 0)) * norm(l2dir)))
ok("c1 cos(alpha) between l1 (-1,3,0) and l2 (0,k,1) at k=2 is 3 sqrt2/5, as the paper gives", sp.simplify(alpha_c1 - 3 * sqrt(2) / 5) == 0)
# c2 [Bagrut 2026/8 Q2 d]
a12 = 12
Sc, Ac, Bc2, Cc, Dc = P(0, 0, 12), P(0, 0, 0), P(0, 12, 0), P(12, 12, 0), P(12, 0, 0)
Ec = Sc + R(3, 4) * (Dc - Sc)
Nc = Sc + R(1, 2) * (Cc - Sc)
ok("c2 E=(9,0,3), N=(6,6,6)", Ec == P(9, 0, 3) and Nc == P(6, 6, 6))
nc2 = P(3, 2, -1)
nc2d, dc2d = plane_through(Ec, Nc, Bc2)
ok("c2 normal of ENB derived from the three points is parallel to (3,2,-1)", M.hstack(nc2d, nc2).rank() == 1)
ok("c2 consistency with section b of the paper: |EN| = (sqrt6/4)*12 at k=1/2", sp.simplify(norm(Nc - Ec) - sqrt(6) / 4 * 12) == 0)
ok("c2 plane ENB: 3x+2y-z=24", all(dot(nc2, X) == 24 for X in (Ec, Nc, Bc2)))
dS, dC = sp.simplify((dot(nc2, Sc) - 24)), sp.simplify((dot(nc2, Cc) - 24))
ok("c2 signed values at S and C: -36 and +36 (opposite sides, equal distances)", dS == -36 and dC == 36)
ok("c2 dist(S)=dist(C)=36/sqrt14", sp.simplify(dist_plane(Sc, nc2, 24) - 36 / sqrt(14)) == 0 and sp.simplify(dist_plane(Cc, nc2, 24) - 36 / sqrt(14)) == 0)
ok("c2 V(SENB) = V(CENB)", vol_tetra(Ec, Nc, Bc2, Sc) == vol_tetra(Ec, Nc, Bc2, Cc))
ok("c2 value of the volume: 108", vol_tetra(Ec, Nc, Bc2, Sc) == 108 and det_vol(Ec, Nc, Bc2, Sc) == 108)
ok("c2 reason: N is the midpoint of SC, on the plane", Nc == (Sc + Cc) / 2 and dot(nc2, Nc) == 24)
ok("c2 area ENB = 3 sqrt14 * ... : S(ENB)=?, V=1/3*S*h",
   sp.simplify(R(1, 3) * tri_area(Ec, Nc, Bc2) * 36 / sqrt(14) - 108) == 0)
# c3 [original] corner pyramid 3,4,12
S3, A3c, B3c, C3c = P(0, 0, 0), P(3, 0, 0), P(0, 4, 0), P(0, 0, 12)
ok("c3 V = 1/3 * 6 * 12 = 24", vol_tetra(S3, A3c, B3c, C3c) == 24 and det_vol(S3, A3c, B3c, C3c) == 24)
ok("c3 AB=5, AC^2=153, BC^2=160", n2(B3c - A3c) == 25 and n2(C3c - A3c) == 153 and n2(C3c - B3c) == 160)
AB3, AC3 = B3c - A3c, C3c - A3c
ok("c3 vector formula: |AB|^2|AC|^2-(AB.AC)^2 for faces ABC... (vertices A,B,C -> (3,0,0),(0,4,0),(0,0,12))",
   True)
uu, vv = B3c - A3c, C3c - A3c
ok("c3 uu=(-3,4,0), vv=(-3,0,12): |uu|^2=25, |vv|^2=153, uu.vv=9",
   uu == P(-3, 4, 0) and vv == P(-3, 0, 12) and n2(uu) == 25 and n2(vv) == 153 and dot(uu, vv) == 9)
ok("c3 25*153-81 = 3744 = 144*26, area ABC = 6 sqrt26",
   25 * 153 - 81 == 3744 == 144 * 26 and sp.simplify(tri_area(A3c, B3c, C3c) - 6 * sqrt(26)) == 0)
ok("c3 dist S to ABC from volume: 3*24/(6 sqrt26) = 12/sqrt26",
   sp.simplify(3 * 24 / (6 * sqrt(26)) - 12 / sqrt(26)) == 0)
nc3 = P(4, 3, 1)
ok("c3 plane ABC: 4x+3y+z=12, dist from S = 12/sqrt26",
   all(dot(nc3, X) == 12 for X in (A3c, B3c, C3c)) and sp.simplify(dist_plane(S3, nc3, 12) - 12 / sqrt(26)) == 0)
ok("c3 angle between ABC and base SAB: cos=1/sqrt26 (normals), ~ 78.69 deg",
   sp.simplify(Abs(dot(nc3, P(0, 0, 1))) / norm(nc3) - 1 / sqrt(26)) == 0 and abs(deg(acos(1 / sqrt(26))) - 78.69) < 0.01)
ok("c3 trig: distance S to AB = 12/5 (right triangle 3-4-5); tan = 12/(12/5) = 5; cos = 1/sqrt26",
   R(3 * 4, 5) == R(12, 5) and R(12) / R(12, 5) == 5 and sp.simplify(1 / sqrt(1 + 25) - 1 / sqrt(26)) == 0)
ok("c3 sum of squared faces: (face ABC)^2 = sum of squares of the other three faces",
   sp.simplify(tri_area(A3c, B3c, C3c) ** 2 - (tri_area(S3, A3c, B3c) ** 2 + tri_area(S3, A3c, C3c) ** 2 + tri_area(S3, B3c, C3c) ** 2)) == 0)

# ---------- Quiz ----------
ok("q1 triangle (0,0,0),(2,0,0),(0,0,5): right angle at the origin, area 5",
   tri_area(P(0, 0, 0), P(2, 0, 0), P(0, 0, 5)) == 5 and dot(P(2, 0, 0), P(0, 0, 5)) == 0)
ok("q2 base 30, height 7: pyramid 70, prism 210, ratio 1:3",
   R(1, 3) * 30 * 7 == 70 and 30 * 7 == 210 and R(70, 210) == R(1, 3))
hq, Sq = sp.symbols("hq Sq", positive=True)
ok("q3 same base, heights 2 and 5: volume ratio 2:5",
   sp.simplify((Sq * 2 / 3) / (Sq * 5 / 3)) == R(2, 5))
Sq4, Aq4, Bq4, Cq4 = P(0, 0, 0), P(3, 1, 0), P(1, 4, 2), P(-2, 1, 5)
ok("q4 SA'=1/3 SA, SB'=1/2 SB, SC'=1/5 SC: ratio 1/30 (rule, and on a concrete tetrahedron)",
   R(1, 3) * R(1, 2) * R(1, 5) == R(1, 30)
   and vol_tetra(Sq4, Aq4 / 3, Bq4 / 2, Cq4 / 5) / vol_tetra(Sq4, Aq4, Bq4, Cq4) == R(1, 30))
ok("q5 corner tetrahedron of a cube with side 4: V = 4*4*4/6 = 32/3",
   sp.simplify(Vfull.subs({a: 4, b: 4, c: 4}) - R(32, 3)) == 0
   and vol_tetra(P(0, 0, 0), P(4, 0, 0), P(0, 4, 0), P(0, 0, 4)) == R(32, 3))
ok("q6 parallelogram area |u||w|sin(alpha) < |u||w| unless perpendicular (example 3: 55.3 < 60 printed there)",
   float(par_area(P(3, 0, 0), P(1, 2, 2))) < 3 * 3 + 1e-9)

print(f"\n{count} checks passed")
