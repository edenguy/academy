"""Checks for lesson 13 (13-solids.md). Run: python3 -I 13-solids.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Points are 3-vectors (position vectors from the origin named in each item).
"""
import sympy as sp
from sympy import Matrix as M, sqrt, Rational as R

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def dot(p, q):
    return sp.simplify((p.T * q)[0])


def n2(p):
    return sp.simplify(dot(p, p))


def mid(p, q):
    return (p + q) / 2


def zero(p):
    return all(sp.simplify(c) == 0 for c in p)


def vec(name):
    return M(sp.symbols(f"{name}1 {name}2 {name}3"))


# ---------- Explanation ----------
# section 2: in a prism X' = X + w for every vertex, so X'Y' = XY
A, B, C, w = vec("A"), vec("B"), vec("C"), vec("w")
ok("E1 prism: A'B' = AB", zero(((B + w) - (A + w)) - (B - A)))
ok("E2 prism: A'B' via triangle rule = -w + AB + w", zero((-w + (B - A) + w) - (B - A)))

# section 4: regular triangle base, side a
a = sp.symbols("a", positive=True)
At, Bt, Ct = M([0, 0, 0]), M([a, 0, 0]), M([a / 2, a * sqrt(3) / 2, 0])
ok("E3 regular triangle: AB^2 = a^2", sp.simplify(n2(Bt - At) - a**2) == 0)
ok("E4 regular triangle: AC^2 = a^2", sp.simplify(n2(Ct - At) - a**2) == 0)
ok("E5 regular triangle: BC^2 = a^2", sp.simplify(n2(Ct - Bt) - a**2) == 0)
Et = (At + Bt + Ct) / 3
ok("E6 centroid = (a/2, a*sqrt3/6, 0)", zero(Et - M([a / 2, a * sqrt(3) / 6, 0])))
ok("E7 centroid equidistant from A,B,C",
   sp.simplify(n2(Et - At) - n2(Et - Bt)) == 0 and sp.simplify(n2(Et - At) - n2(Et - Ct)) == 0)

# right pyramid, square base side a, height h: lateral edges equal
h = sp.symbols("h", positive=True)
Sq = [M([0, 0, 0]), M([a, 0, 0]), M([a, a, 0]), M([0, a, 0])]
Ssq = M([a / 2, a / 2, h])
ok("E8 square pyramid: SA^2 = a^2/2 + h^2", sp.simplify(n2(Ssq - Sq[0]) - (a**2 / 2 + h**2)) == 0)
ok("E9 square pyramid: all lateral edges equal",
   all(sp.simplify(n2(Ssq - P) - n2(Ssq - Sq[0])) == 0 for P in Sq))
ok("E10 SE perpendicular to AB, AD", dot(Ssq - M([a / 2, a / 2, 0]), Sq[1] - Sq[0]) == 0
   and dot(Ssq - M([a / 2, a / 2, 0]), Sq[3] - Sq[0]) == 0)
ok("E11 centre of square = midpoint of AC = midpoint of BD", zero(mid(Sq[0], Sq[2]) - mid(Sq[1], Sq[3])))

# parallelogram: D = A + C - B (example of the fourth vertex)
ok("E12 parallelogram fourth vertex D = A + C - B: AD = BC", zero((A + C - B - A) - (C - B)))

# ---------- Example 1 (syllabus appendix 2, example 14, p.21) ----------
a_, b_, c_ = vec("a"), vec("b"), vec("c")
Ao = M([0, 0, 0])
Bo, Co, Do = a_, a_ + b_, c_
ok("X1.1 AC = a + b", zero((Co - Ao) - (a_ + b_)))
ok("X1.1 BD = c - a", zero((Do - Bo) - (c_ - a_)))
ok("X1.1 CD = c - a - b", zero((Do - Co) - (c_ - a_ - b_)))
ok("X1.2 AC + BD = b + c", zero(((Co - Ao) + (Do - Bo)) - (b_ + c_)))
ok("X1.2 AD + BC = c + b", zero(((Do - Ao) + (Co - Bo)) - (c_ + b_)))
# coplanar numeric instance: A,B,C,D in the plane z=0
P1, P2, P3, P4 = M([0, 0, 0]), M([3, 1, 0]), M([4, 5, 0]), M([-2, 4, 0])
ok("X1.3 identity holds for coplanar points",
   zero(((P3 - P1) + (P4 - P2)) - ((P4 - P1) + (P3 - P2))))

# ---------- Example 2: right triangular prism, AB=3, AC=4, AA'=5 ----------
A2, B2, C2 = M([0, 0, 0]), M([3, 0, 0]), M([0, 4, 0])
w2 = M([0, 0, 5])
A2p, B2p, C2p = A2 + w2, B2 + w2, C2 + w2
u2, v2 = B2 - A2, C2 - A2
ok("X2 B'=(3,0,5), C'=(0,4,5)", B2p == M([3, 0, 5]) and C2p == M([0, 4, 5]))
ok("X2 B'C = v - u - w", zero((C2 - B2p) - (v2 - u2 - w2)))
P2_ = B2p + (C2 - B2p) / 3
ok("X2 P = (2, 4/3, 10/3)", P2_ == M([2, R(4, 3), R(10, 3)]))
ok("X2 AP = 2/3 u + 1/3 v + 2/3 w", zero((P2_ - A2) - (R(2, 3) * u2 + R(1, 3) * v2 + R(2, 3) * w2)))
ok("X2 right prism: w perpendicular to u and v", dot(w2, u2) == 0 and dot(w2, v2) == 0)

# ---------- Example 3: right pyramid, regular triangle base side 6, height 4 ----------
A3, B3, C3 = M([0, 0, 0]), M([6, 0, 0]), M([3, 3 * sqrt(3), 0])
E3 = (A3 + B3 + C3) / 3
S3 = E3 + M([0, 0, 4])
ok("X3 E = (3, sqrt3, 0)", zero(E3 - M([3, sqrt(3), 0])))
ok("X3 S = (3, sqrt3, 4)", zero(S3 - M([3, sqrt(3), 4])))
ok("X3 SA^2 = SB^2 = SC^2 = 28", n2(S3 - A3) == 28 and n2(S3 - B3) == 28 and n2(S3 - C3) == 28)
ok("X3 SE perpendicular to AB and AC", dot(S3 - E3, B3 - A3) == 0 and dot(S3 - E3, C3 - A3) == 0)
ok("X3 triangle sides 6", n2(B3 - A3) == 36 and n2(C3 - A3) == 36 and n2(C3 - B3) == 36)
ok("X3 EA^2 = 12", n2(E3 - A3) == 12)

# ---------- Example 4: regular tetrahedron in a cube ----------
T = [M([0, 0, 0]), M([1, 1, 0]), M([1, 0, 1]), M([0, 1, 1])]
d2 = {n2(T[i] - T[j]) for i in range(4) for j in range(i + 1, 4)}
ok("X4 all six edges squared = 2", d2 == {2})
G = sum(T, M([0, 0, 0])) / 4
ok("X4 centroid = cube centre (1/2,1/2,1/2)", G == M([R(1, 2)] * 3))
ok("X4 vectors from centre sum to zero", zero(sum([P - G for P in T], M([0, 0, 0]))))
ok("X4 edge of cube a: tetra edge a*sqrt2",
   sp.simplify(n2(M([a, a, 0]) - M([0, 0, 0])) - 2 * a**2) == 0)

# ---------- Example 5 (Bagrut 2023 moed B, q2 gimel) ----------
p, n = sp.symbols("p n", positive=True)
Bg, Cg, Ag = M([p, 3, 0]), M([0, n, 0]), M([0, 0, 0])
ug, vg = Bg - Ag, Cg - Ag
ok("X5 u.v = 3n", sp.simplify(dot(ug, vg) - 3 * n) == 0)
nn = sp.solve(sp.Eq(dot(ug, vg), 24), n)
ok("X5 n = 8", nn == [8])
Dg = Bg + M([-4, 5, 12])
ok("X5 D = (p-4, 8, 12) once n=8", zero(Dg.subs(n, 8) - M([p - 4, 8, 12])) or zero(Dg - M([p - 4, 8, 12])))
# D above C: D - C parallel to z axis => x_D = x_C = 0, y_D = n
pp = sp.solve(sp.Eq(p - 4, 0), p)
ok("X5 p = 4", pp == [4])
Bf, Cf, Df = M([4, 3, 0]), M([0, 8, 0]), M([0, 8, 12])
ok("X5 BD = (-4,5,12)", Df - Bf == M([-4, 5, 12]))
ok("X5 u.v = 24", dot(Bf, Cf) == 24)
ok("X5 DC = (0,0,-12) perpendicular to plane z=0", Cf - Df == M([0, 0, -12]))
ok("X5 DC perpendicular to CA and CB", dot(Cf - Df, Ag - Cf) == 0 and dot(Cf - Df, Bf - Cf) == 0)

# ---------- Example 6 (Bagrut 2024 moed B, q2 heh) ----------
E6 = M([0, 4, 5])
BA6 = M([-3, 4, 5])
nrm = M([4, 3, 0])
ok("X6 normal (4,3,0) perpendicular to BA", dot(nrm, BA6) == 0)
ok("X6 plane 4x+3y=12 through E", dot(nrm, E6) == 12)
z = sp.symbols("z")
B6 = M([3, 0, z])
ok("X6 B on plane: 4*3+3*y=12 -> y=0", 4 * 3 + 3 * 0 == 12)
A6 = B6 + BA6
EA, EB = A6 - E6, B6 - E6
zs = sp.solve(sp.Eq(n2(EA), n2(EB)), z)
ok("X6 |EA|=|EB| gives z=5", zs == [5])
B6f = B6.subs(z, 5)
A6f = A6.subs(z, 5)
C6f, D6f = 2 * E6 - A6f, 2 * E6 - B6f
ok("X6 B=(3,0,5)", B6f == M([3, 0, 5]))
ok("X6 A=(0,4,10)", A6f == M([0, 4, 10]))
ok("X6 C=(0,4,0)", C6f == M([0, 4, 0]))
ok("X6 D=(-3,8,5)", D6f == M([-3, 8, 5]))
ok("X6 EA.EB=0", dot(A6f - E6, B6f - E6) == 0)
ok("X6 |EA|=|EB|=5", n2(A6f - E6) == 25 and n2(B6f - E6) == 25)
sq = [A6f, B6f, C6f, D6f]
ok("X6 ABCD square: AB.BC=0, |AB|=|BC|",
   dot(B6f - A6f, C6f - B6f) == 0 and n2(B6f - A6f) == n2(C6f - B6f))
ok("X6 all four vertices on 4x+3y=12", all(4 * P[0] + 3 * P[1] == 12 for P in sq))
# z=0 alternative would make A coincide with E
ok("X6 z=0 would give A = E (rejected)", A6.subs(z, 0) == E6)

# ---------- Level alef ----------
# a1: rectangular right prism AB=4, AD=3, height 2
A1 = {"A": M([0, 0, 0]), "B": M([4, 0, 0]), "C": M([4, 3, 0]), "D": M([0, 3, 0])}
A1p = {k + "'": v + M([0, 0, 2]) for k, v in A1.items()}
ok("a1 A'=(0,0,2) C'=(4,3,2)", A1p["A'"] == M([0, 0, 2]) and A1p["C'"] == M([4, 3, 2]))
ok("a1 midpoint A'C = (2, 3/2, 1)", mid(A1p["A'"], A1["C"]) == M([2, R(3, 2), 1]))
# a2: oblique prism
A2o, B2o, C2o = M([1, 2, 0]), M([4, 2, 0]), M([1, 6, 0])
w_ = M([1, 1, 3])
ok("a2 A'=(2,3,3)", A2o + w_ == M([2, 3, 3]))
ok("a2 B'=(5,3,3)", B2o + w_ == M([5, 3, 3]))
ok("a2 C'=(2,7,3)", C2o + w_ == M([2, 7, 3]))
ok("a2 B'C' = BC", (C2o + w_) - (B2o + w_) == C2o - B2o)
ok("a2 prism is oblique: w.AB = 3 != 0", dot(w_, B2o - A2o) == 3)
# a3: right square pyramid side 6 height 4
Ap, Bp, Cp, Dp = M([0, 0, 0]), M([6, 0, 0]), M([6, 6, 0]), M([0, 6, 0])
Ep = mid(Ap, Cp)
Sp = Ep + M([0, 0, 4])
ok("a3 E=(3,3,0), S=(3,3,4)", Ep == M([3, 3, 0]) and Sp == M([3, 3, 4]))
ok("a3 SA = (-3,-3,-4)", Ap - Sp == M([-3, -3, -4]))
ok("a3 SA^2 = SB^2 = SC^2 = SD^2 = 34", all(n2(Sp - P) == 34 for P in [Ap, Bp, Cp, Dp]))
# a4: prism with symbolic u,v,w
u4, v4, w4 = vec("u"), vec("v"), vec("w")
Ap4, Bp4, Cp4 = M([0, 0, 0]), u4, v4
Ap4t, Bp4t, Cp4t = w4, u4 + w4, v4 + w4
ok("a4 B'C = v - u - w", zero((Cp4 - Bp4t) - (v4 - u4 - w4)))
M4 = mid(Bp4, Cp4)
ok("a4 A'M = u/2 + v/2 - w", zero((M4 - Ap4t) - (u4 / 2 + v4 / 2 - w4)))
ok("a4 C'B = u - v - w", zero((Bp4 - Cp4t) - (u4 - v4 - w4)))
# a5: parallelogram base, right prism
Aq, Bq, Cq = M([1, 0, 0]), M([4, 1, 0]), M([6, 4, 0])
Dq = Aq + Cq - Bq
ok("a5 D=(3,3,0)", Dq == M([3, 3, 0]))
ok("a5 AD = BC", Dq - Aq == Cq - Bq)
ok("a5 D'=(3,3,5)", Dq + M([0, 0, 5]) == M([3, 3, 5]))
ok("a5 mid AC = mid BD", mid(Aq, Cq) == mid(Bq, Dq))

# ---------- Level bet ----------
# b1: regular triangle side 4, right prism height 6
A_, B_, C_ = M([0, 0, 0]), M([4, 0, 0]), M([2, 2 * sqrt(3), 0])
ok("b1 triangle sides 4", n2(B_ - A_) == 16 and n2(C_ - A_) == 16 and n2(C_ - B_) == 16)
Mb = mid(A_ + M([0, 0, 6]), B_ + M([0, 0, 6]))
ok("b1 M=(2,0,6)", Mb == M([2, 0, 6]))
ok("b1 CM = (0, -2sqrt3, 6)", zero((Mb - C_) - M([0, -2 * sqrt(3), 6])))
ok("b1 CM.AB = 0", dot(Mb - C_, B_ - A_) == 0)
# b2: right pyramid regular triangle side 6, SA perpendicular SB
hh = sp.symbols("hh", positive=True)
Ab, Bb, Cb = M([0, 0, 0]), M([6, 0, 0]), M([3, 3 * sqrt(3), 0])
Sb = M([3, sqrt(3), hh])
hs = sp.solve(sp.Eq(dot(Ab - Sb, Bb - Sb), 0), hh)
ok("b2 h = sqrt6", hs == [sqrt(6)])
Sb6 = Sb.subs(hh, sqrt(6))
ok("b2 SA.SB = 0 = SA.SC = SB.SC",
   all(sp.simplify(dot(P - Sb6, Q - Sb6)) == 0 for P, Q in [(Ab, Bb), (Ab, Cb), (Bb, Cb)]))
ok("b2 SA.SB = -9+3+h^2", sp.simplify(dot(Ab - Sb, Bb - Sb) - (-9 + 3 + hh**2)) == 0)
# b3: syllabus example 26, cube of side 2
cube_bot = [M([0, 0, 0]), M([2, 0, 0]), M([2, 2, 0]), M([0, 2, 0])]
S26 = M([1, 1, 2])
E26 = mid(cube_bot[0], cube_bot[2])
ok("b3 S=(1,1,2), E=(1,1,0)", S26 == M([1, 1, 2]) and E26 == M([1, 1, 0]))
ok("b3 SE=(0,0,-2) perpendicular to base", dot(S26 - E26, cube_bot[1] - cube_bot[0]) == 0
   and dot(S26 - E26, cube_bot[3] - cube_bot[0]) == 0)
ok("b3 SA^2 = 6 for all four", all(n2(S26 - P) == 6 for P in cube_bot))
ok("b3 E also midpoint of BD", E26 == mid(cube_bot[1], cube_bot[3]))
ok("b3 S is the centre of the top face", S26 == mid(M([0, 0, 2]), M([2, 2, 2])))
# b4: square pyramid, A(0,0,0), C(6,8,0), SA=13
A4_, C4_ = M([0, 0, 0]), M([6, 8, 0])
E4_ = mid(A4_, C4_)
ok("b4 E=(3,4,0)", E4_ == M([3, 4, 0]))
h4 = sp.symbols("h4", positive=True)
hs4 = sp.solve(sp.Eq(n2(M([3, 4, h4])), 169), h4)
ok("b4 h = 12", hs4 == [12])
dirv = M([4, -3, 0])
B4_, D4_ = E4_ + dirv, E4_ - dirv
ok("b4 B=(7,1,0), D=(-1,7,0)", B4_ == M([7, 1, 0]) and D4_ == M([-1, 7, 0]))
ok("b4 EB perpendicular to EA, |EB|=|EA|=5",
   dot(B4_ - E4_, A4_ - E4_) == 0 and n2(B4_ - E4_) == 25 and n2(A4_ - E4_) == 25)
ok("b4 AB.BC = 0, |AB|^2 = |BC|^2 = 50", dot(B4_ - A4_, C4_ - B4_) == 0 and n2(B4_ - A4_) == 50
   and n2(C4_ - B4_) == 50)
ok("b4 ABCD parallelogram AD=BC", (D4_ - A4_) == (C4_ - B4_))
ok("b4 ABCD sides all sqrt50", all(n2(x) == 50 for x in [B4_ - A4_, C4_ - B4_, D4_ - C4_, A4_ - D4_]))
S4_ = M([3, 4, 12])
ok("b4 SA=SB=SC=SD=13", all(n2(S4_ - P) == 169 for P in [A4_, B4_, C4_, D4_]))
t = sp.symbols("t")
ts = sp.solve(sp.Eq(n2(t * dirv), 25), t)
ok("b4 |EB|=5 gives t=+-1", set(ts) == {1, -1})
# b5: prism, centroids G, G': GG' = w
Ao5, Bo5, Co5, wo5 = vec("P"), vec("Q"), vec("T"), vec("w")
Gc = (Ao5 + Bo5 + Co5) / 3
Gcp = ((Ao5 + wo5) + (Bo5 + wo5) + (Co5 + wo5)) / 3
ok("b5 GG' = w", zero((Gcp - Gc) - wo5))
Gn = (M([0, 0, 0]) + M([3, 0, 0]) + M([0, 4, 0])) / 3
Gnp = (M([0, 0, 5]) + M([3, 0, 5]) + M([0, 4, 5])) / 3
ok("b5 numeric: GG' = (0,0,5)", Gnp - Gn == M([0, 0, 5]))

# ---------- Level gimel ----------
# g1: like 2023 but other numbers
pg, ng = sp.symbols("pg ng", positive=True)
Bq1, Cq1 = M([pg, 3, 0]), M([0, ng, 0])
ok("g1 u.v = 3n", sp.simplify(dot(Bq1, Cq1) - 3 * ng) == 0)
ok("g1 n = 5", sp.solve(sp.Eq(3 * ng, 15), ng) == [5])
Dq1 = M([pg - 3, 5, 6])
ok("g1 D = B + BD = (p-3, 5, 6)", zero(Dq1 - (Bq1.subs(ng, 5) + M([-3, 2, 6]))))
ok("g1 p = 3", sp.solve(sp.Eq(pg - 3, 0), pg) == [3])
B1f, C1f, D1f = M([3, 3, 0]), M([0, 5, 0]), M([0, 5, 6])
ok("g1 BD = (-3,2,6)", D1f - B1f == M([-3, 2, 6]))
ok("g1 u.v = 15", dot(B1f, C1f) == 15)
ok("g1 DC = (0,0,-6)", C1f - D1f == M([0, 0, -6]))
# g2: square, E(1,2,3), BA=(0,3,3), plane x-2y+2z=3, x_B=3
E2g = M([1, 2, 3])
BA2g = M([0, 3, 3])
N2g = M([1, -2, 2])
ok("g2 normal perpendicular to BA", dot(N2g, BA2g) == 0)
ok("g2 plane through E: 1-4+6=3", dot(N2g, E2g) == 3)
y = sp.symbols("y")
Bg2 = M([3, y, y])
ok("g2 B on plane gives z=y", sp.simplify(dot(N2g, Bg2) - 3) == 0)
Ag2 = Bg2 + BA2g
ys = sp.solve(sp.Eq(n2(Ag2 - E2g), n2(Bg2 - E2g)), y)
ok("g2 |EA|=|EB| gives y=1", ys == [1])
Bg2f = Bg2.subs(y, 1)
Ag2f = Ag2.subs(y, 1)
Cg2f, Dg2f = 2 * E2g - Ag2f, 2 * E2g - Bg2f
ok("g2 B=(3,1,1)", Bg2f == M([3, 1, 1]))
ok("g2 A=(3,4,4)", Ag2f == M([3, 4, 4]))
ok("g2 C=(-1,0,2)", Cg2f == M([-1, 0, 2]))
ok("g2 D=(-1,3,5)", Dg2f == M([-1, 3, 5]))
ok("g2 EA.EB=0", dot(Ag2f - E2g, Bg2f - E2g) == 0)
ok("g2 |EA|=|EB|=3", n2(Ag2f - E2g) == 9 and n2(Bg2f - E2g) == 9)
ok("g2 all four on plane", all(dot(N2g, P) == 3 for P in [Ag2f, Bg2f, Cg2f, Dg2f]))
ok("g2 ABCD square", dot(Bg2f - Ag2f, Cg2f - Bg2f) == 0 and n2(Bg2f - Ag2f) == n2(Cg2f - Bg2f) == 18)
ok("g2 BA = (0,3,3)", Ag2f - Bg2f == M([0, 3, 3]))
# g3: trirectangular tetrahedron
a3, b3, c3 = sp.symbols("a3 b3 c3", positive=True)
O3 = M([0, 0, 0])
Ag3, Bg3, Cg3 = M([a3, 0, 0]), M([0, b3, 0]), M([0, 0, c3])
ok("g3 AB.AC = a^2", sp.simplify(dot(Bg3 - Ag3, Cg3 - Ag3) - a3**2) == 0)
ok("g3 BA.BC = b^2", sp.simplify(dot(Ag3 - Bg3, Cg3 - Bg3) - b3**2) == 0)
ok("g3 CA.CB = c^2", sp.simplify(dot(Ag3 - Cg3, Bg3 - Cg3) - c3**2) == 0)
num = {a3: 2, b3: 3, c3: 6}
ok("g3 numeric AB.AC=4, BA.BC=9, CA.CB=36",
   (dot(Bg3 - Ag3, Cg3 - Ag3).subs(num), dot(Ag3 - Bg3, Cg3 - Bg3).subs(num),
    dot(Ag3 - Cg3, Bg3 - Cg3).subs(num)) == (4, 9, 36))
ok("g3 AB^2 = a^2+b^2 (Pythagoras)", sp.simplify(n2(Bg3 - Ag3) - (a3**2 + b3**2)) == 0)

# ---------- Quiz ----------
ok("Q1 BB' = w and B'C' = BC", zero(((vec("B") + w) - vec("B")) - w)
   and zero(((vec("C") + w) - (vec("B") + w)) - (vec("C") - vec("B"))))
ok("Q2 right prism height 7 from (1,2,0): top (1,2,7)", M([1, 2, 0]) + M([0, 0, 7]) == M([1, 2, 7]))
ok("Q3 square A(0,0,0), C(4,4,0): E=(2,2,0), S=(2,2,5)",
   mid(M([0, 0, 0]), M([4, 4, 0])) == M([2, 2, 0]) and M([2, 2, 0]) + M([0, 0, 5]) == M([2, 2, 5]))
ok("Q4 SA=13, EA=5 gives h=12", sp.solve(sp.Eq(25 + h**2, 169), h) == [12])
ok("Q5 parallelogram D = A + C - B = (3,5,0)", (M([1, 1, 0]) + M([5, 4, 0]) - M([3, 0, 0])) == M([3, 5, 0]))
ok("Q6 Bagrut 2023 pyramid is not right: DA^2=208 != DB^2=185",
   n2(Df - Ag) == 208 and n2(Df - Bf) == 185)

# ---------- Reviewer additions ----------
# X6: the plane of the base is forced by the data (parallel to the z axis, contains BA, through E)
na, nb = sp.symbols("na nb")
sol6 = sp.solve(sp.Eq(dot(M([na, nb, 0]), BA6), 0), na)
ok("X6 normal (na,nb,0) perpendicular to BA forces na:nb = 4:3", sol6 == [R(4, 3) * nb])
ok("X6 normal (4,3,0) is perpendicular to the z axis", dot(nrm, M([0, 0, 1])) == 0)
ok("X6 EA.EB = z(z-5)", sp.expand(dot(EA, EB) - z * (z - 5)) == 0)
ok("X6 BA = (-3,4,5) on the answer", A6f - B6f == BA6)
# b4: the base is stated to lie in z=0; the perpendicular to AC inside that plane is +-(4,-3,0)
bx, by = sp.symbols("bx by", real=True)
sb4 = sp.solve([sp.Eq(dot(M([bx, by, 0]), C4_ - A4_), 0), sp.Eq(bx**2 + by**2, 25)], [bx, by])
ok("b4 EB in z=0, perpendicular to AC, length 5: only +-(4,-3,0)", set(sb4) == {(4, -3), (-4, 3)})
# g2: perpendicular diagonals give the same y (data consistent, one answer)
ok("g2 EA.EB = 2(y-1)^2, so perpendicular diagonals also give only y=1",
   sp.expand(dot(Ag2 - E2g, Bg2 - E2g) - 2 * (y - 1)**2) == 0)
# g1: D above C also in y once n=5
ok("g1 y_D = 5 = y_C", (Bq1 + M([-3, 2, 6]))[1] == 5)
# X3 / b5 numbers quoted in the text
ok("X3 SA = 2*sqrt7", sqrt(28) == 2 * sqrt(7))
ok("b5 numeric G = (1, 4/3, 0)", Gn == M([1, R(4, 3), 0]))
ok("Q6 CA != CB (C is not the circumcentre)", n2(Ag - Cf) == 64 and n2(Bf - Cf) == 41)

print(f"\n{count} checks passed")
