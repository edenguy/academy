"""Checks for lesson 05 (05-dot-product.md). Run: python3 -I 05-dot-product.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Vectors are coefficient tuples over a base (u, v, w) with a given Gram matrix (the table of
pairwise dot products), so dot(a, b) is computed from the definition's data only.
Where a figure is involved, explicit coordinates are used as an independent second check.
"""
import sympy as sp

R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def deg(x):
    return sp.N(sp.acos(x) * 180 / sp.pi, 6)


def close(x, y, tol=1e-3):
    return abs(float(x) - float(y)) < tol


def gram_dot(G):
    """dot product of coefficient vectors a, b over a base with Gram matrix G."""
    M = sp.Matrix(G)
    return lambda a, b: sp.simplify((sp.Matrix([a]) * M * sp.Matrix(b))[0])


def cosd(a):
    """exact cosine of a degree value from the table in the lesson."""
    return {0: 1, 30: sp.sqrt(3) / 2, 45: sp.sqrt(2) / 2, 60: R(1, 2), 90: 0,
            120: -R(1, 2), 135: -sp.sqrt(2) / 2, 150: -sp.sqrt(3) / 2, 180: -1}[a]


def dd(lu, lv, a):
    """u.v from lengths and the angle in degrees (the definition)."""
    return sp.simplify(lu * lv * cosd(a))


# ---------- Explanation ----------
ok("expl cosine table: cos^2 + sin^2 = 1 at 30,45,60",
   all(sp.simplify(cosd(a) ** 2 + sp.sin(sp.pi * a / 180) ** 2 - 1) == 0 for a in (30, 45, 60)))
ok("expl cos(180-a) = -cos a for the table", all(cosd(180 - a) == -cosd(a) for a in (0, 30, 45, 60, 90)))
ok("expl parallel same direction: u.v = |u||v|", dd(3, 2, 0) == 6)
ok("expl parallel opposite direction: u.v = -|u||v|", dd(3, 2, 180) == -6)
ok("expl perpendicular: u.v = 0", dd(3, 2, 90) == 0)
# scalar law, k<0: angle becomes 180-a, length |k||u|
for a in (30, 60, 90, 120):
    ok(f"expl (-2u).v = -2(u.v), alpha={a}", dd(2 * 3, 4, 180 - a) == -2 * dd(3, 4, a))
# distributive law: numeric instance in the plane
ua, va, wa = sp.Matrix([3, 1]), sp.Matrix([-2, 5]), sp.Matrix([4, -1])
ok("expl distributive law, numeric instance", ua.dot(va + wa) == ua.dot(va) + ua.dot(wa))
# w = u + EB with u perpendicular to EB gives u.w = |u|^2 (numeric: u=(0,0,-7), EB=(a,b,0))
a_, b_ = sp.symbols("a b")
uu = sp.Matrix([0, 0, -7])
ww = uu + sp.Matrix([a_, b_, 0])
ok("expl u.(u+EB) = |u|^2 when u perp EB", sp.expand(uu.dot(ww)) == 49)
# |u+v|^2 expansion
G = [[9, 0], [0, 25]]
ok("expl |u+v|^2 = |u|^2 + 2u.v + |v|^2 (symbolic)",
   sp.expand((sp.Symbol("p") + sp.Symbol("q")) ** 2 - (sp.Symbol("p") ** 2 + 2 * sp.Symbol("p") * sp.Symbol("q") + sp.Symbol("q") ** 2)) == 0)

# ---------- Solved examples ----------
# Ex 1: |u|=3, |v|=4
ok("ex1 alpha=60: 6", dd(3, 4, 60) == 6)
ok("ex1 alpha=120: -6", dd(3, 4, 120) == -6)
ok("ex1 alpha=90: 0", dd(3, 4, 90) == 0)
ok("ex1 alpha=0: 12", dd(3, 4, 0) == 12)
ok("ex1 alpha=180: -12", dd(3, 4, 180) == -12)
ok("ex1 alpha=150: -6*sqrt(3)", sp.simplify(dd(3, 4, 150) + 6 * sp.sqrt(3)) == 0)

# Ex 2: equilateral triangle, side 2; A=(0,0), B=(2,0), C=(1,sqrt3)
A, B, C = sp.Matrix([0, 0]), sp.Matrix([2, 0]), sp.Matrix([1, sp.sqrt(3)])
AB, AC, BC, CA, BA = B - A, C - A, C - B, A - C, A - B
ok("ex2 AB.AC = 2", sp.simplify(AB.dot(AC)) == 2 and dd(2, 2, 60) == 2)
ok("ex2 AB.BC = -2", sp.simplify(AB.dot(BC)) == -2 and dd(2, 2, 120) == -2)
ok("ex2 AB.CA = -2", sp.simplify(AB.dot(CA)) == -2 and dd(2, 2, 120) == -2)
ok("ex2 AB.BA = -4 and AB.AB = 4", AB.dot(BA) == -4 and AB.dot(AB) == 4)
ok("ex2 AB.BC + BC.CA + CA.AB = -6", sp.simplify(AB.dot(BC) + BC.dot(CA) + CA.dot(AB)) == -6)
ok("ex2 |AB+BC+CA|^2 = 0 = 12 + 2(-6)", 3 * 4 + 2 * (-6) == 0)

# Ex 3: |u|=3, |v|=5, angle 60
G3 = [[9, R(15, 2)], [R(15, 2), 25]]
d3 = gram_dot(G3)
ok("ex3 u.v = 15/2", dd(3, 5, 60) == R(15, 2))
ok("ex3 |u+v|^2 = 49, |u+v| = 7", d3((1, 1), (1, 1)) == 49)
ok("ex3 |u-v|^2 = 19", d3((1, -1), (1, -1)) == 19)

# Ex 4: triangle AB=5, AC=8, BC=7
uv = sp.Symbol("uv")
sol = sp.solve(sp.Eq(25 - 2 * uv + 64, 49), uv)
ok("ex4 u.v = 20", sol == [20])
ok("ex4 cos A = 1/2, A = 60", R(20, 5 * 8) == R(1, 2) and close(deg(R(1, 2)), 60))
# independent: A=(0,0), B=(5,0), C=(4,4*sqrt3) -> |AC|=8, |BC|=sqrt(1+48)=7
Ac, Bc, Cc = sp.Matrix([0, 0]), sp.Matrix([5, 0]), sp.Matrix([4, 4 * sp.sqrt(3)])
ok("ex4 coordinates instance: AB=5 AC=8 BC=7",
   (Bc - Ac).norm() == 5 and sp.simplify((Cc - Ac).norm()) == 8 and sp.simplify((Cc - Bc).norm()) == 7)

# Ex 5 (Bagrut 2024 summer B Q2 b): |u|=7, SE height, w = u + EB, u perp EB
ok("ex5 u.w = 49", sp.expand(uu.dot(ww)) == 49 and 7 ** 2 == 49)
# concrete square base: S=(0,0,7), E=(0,0,0), base square with E centre side s=4: B=(2,2,0)
S_, E_, B_ = sp.Matrix([0, 0, 7]), sp.Matrix([0, 0, 0]), sp.Matrix([2, 2, 0])
ok("ex5 instance: SE.SB = 49", (E_ - S_).dot(B_ - S_) == 49 and (E_ - S_).norm() == 7)
# a second, different instance (rectangle half-diagonal EB=(5,-3,0))
B2 = sp.Matrix([5, -3, 0])
ok("ex5 second instance: SE.SB = 49", (E_ - S_).dot(B2 - S_) == 49)

# Ex 6: box |u|=2, |v|=3, |w|=6 pairwise perpendicular
G6 = [[4, 0, 0], [0, 9, 0], [0, 0, 36]]
d6 = gram_dot(G6)
ok("ex6 |AC'|^2 = 49", d6((1, 1, 1), (1, 1, 1)) == 49)
ok("ex6 AC'.u = 4, cos = 2/7", d6((1, 1, 1), (1, 0, 0)) == 4 and R(4, 7 * 2) == R(2, 7))
ok("ex6 angle with AB ~ 73.4", close(deg(R(2, 7)), 73.398, 0.01))
ok("ex6 AC'.w = 36, cos = 6/7", d6((1, 1, 1), (0, 0, 1)) == 36 and R(36, 7 * 6) == R(6, 7))
ok("ex6 angle with AA' ~ 31.0", close(deg(R(6, 7)), 31.0020, 0.01))
ok("ex6 cos^2 sum = 1", R(2, 7) ** 2 + R(3, 7) ** 2 + R(6, 7) ** 2 == 1)
ok("ex6 AC'.v = 9, cos = 3/7", d6((1, 1, 1), (0, 1, 0)) == 9 and R(9, 7 * 3) == R(3, 7))

# ---------- Exercises ----------
# a1: |u|=4, |v|=5
ok("a1.1 60 -> 10", dd(4, 5, 60) == 10)
ok("a1.2 90 -> 0", dd(4, 5, 90) == 0)
ok("a1.3 120 -> -10", dd(4, 5, 120) == -10)
ok("a1.4 0 -> 20", dd(4, 5, 0) == 20)
ok("a1.5 180 -> -20", dd(4, 5, 180) == -20)
ok("a1.6 u.u = 16", dd(4, 4, 0) == 16)
# a2: |u|=6, |v|=4
ok("a2.1 u.v=12 -> cos 1/2 -> 60", R(12, 24) == R(1, 2) and close(deg(R(1, 2)), 60))
ok("a2.2 u.v=-12 -> cos -1/2 -> 120", R(-12, 24) == -R(1, 2) and close(deg(-R(1, 2)), 120))
ok("a2.3 u.v=-24 -> cos -1 -> 180", R(-24, 24) == -1 and close(deg(R(-24, 24)), 180))
ok("a2.4 u.v=12*sqrt2 -> cos sqrt2/2 -> 45", sp.simplify(12 * sp.sqrt(2) / 24 - sp.sqrt(2) / 2) == 0 and close(deg(12 * sp.sqrt(2) / 24), 45))
ok("a2.5 u.v=0 -> 90", close(deg(R(0, 24)), 90))
# a3: |u|=3, |v|=2, u.v=-1
G_a3 = [[9, -1], [-1, 4]]
da3 = gram_dot(G_a3)
ok("a3.1 (u+v).(u-v) = 5", da3((1, 1), (1, -1)) == 5)
ok("a3.2 (2u-v).(u+3v) = 1", da3((2, -1), (1, 3)) == 1)
ok("a3.3 |u+v|^2 = 11", da3((1, 1), (1, 1)) == 11)
ok("a3.4 cos of angle(u,v) = -1/6", R(-1, 3 * 2) == -R(1, 6) and float(deg(-R(1, 6))) > 90)
ok("a3.4 angle ~ 99.6", close(deg(-R(1, 6)), 99.5940, 0.01))
# a4: square ABCD side 4
Aq, Bq, Cq, Dq = sp.Matrix([0, 0]), sp.Matrix([4, 0]), sp.Matrix([4, 4]), sp.Matrix([0, 4])
ok("a4.1 AB.AC = 16", (Bq - Aq).dot(Cq - Aq) == 16 and sp.simplify(dd(4, 4 * sp.sqrt(2), 45)) == 16)
ok("a4.2 AB.BC = 0", (Bq - Aq).dot(Cq - Bq) == 0)
ok("a4.3 AC.BD = 0", (Cq - Aq).dot(Dq - Bq) == 0)
ok("a4.4 AB.CD = -16", (Bq - Aq).dot(Dq - Cq) == -16 and dd(4, 4, 180) == -16)
ok("a4.5 AD.CB = -16", (Dq - Aq).dot(Bq - Cq) == -16)
# a5: |u|=5, |v|=12, perpendicular
G_a5 = [[25, 0], [0, 144]]
da5 = gram_dot(G_a5)
ok("a5.1 |u+v| = 13", da5((1, 1), (1, 1)) == 169)
ok("a5.2 |u-v| = 13", da5((1, -1), (1, -1)) == 169)
ok("a5.3 |2u-v|^2 = 244 = 4*61", da5((2, -1), (2, -1)) == 244 and 244 == 4 * 61)
ok("a5.4 (u+v).(u-v) = -119", da5((1, 1), (1, -1)) == -119)

# b1: |u|=2, |v|=3, angle 60 -> u.v=3
G_b1 = [[4, 3], [3, 9]]
db1 = gram_dot(G_b1)
kk = sp.Symbol("k")
f1 = sp.expand(db1((1, kk), (1, -1)))
ok("b1.1 (u+kv).(u-v) = 1 - 6k", sp.expand(f1 - (1 - 6 * kk)) == 0)
ok("b1.1 k = 1/6", sp.solve(f1, kk) == [R(1, 6)])
f2 = sp.expand(db1((1, kk), (1, 0)))
ok("b1.2 (u+kv).u = 4 + 3k, k = -4/3", sp.expand(f2 - (4 + 3 * kk)) == 0 and sp.solve(f2, kk) == [-R(4, 3)])
ok("b1.3 |u+v|^2 = 4+6+9 = 19", db1((1, 1), (1, 1)) == 19)
# b2: AB=3, AC=5, BC=7
sol2 = sp.solve(sp.Eq(9 - 2 * uv + 25, 49), uv)
ok("b2.1 u.v = -15/2", sol2 == [-R(15, 2)])
ok("b2.2 cos A = -1/2, A = 120", R(-15, 2) / 15 == -R(1, 2) and close(deg(-R(1, 2)), 120))
ok("b2.3 right-triangle check: 3^2+5^2 != 7^2, obtuse at A", 9 + 25 < 49)
# b3: parallelogram AB=4, AD=3, angle DAB=60 -> u.v = 6
G_b3 = [[16, 6], [6, 9]]
db3 = gram_dot(G_b3)
ok("b3.1 |AC|^2 = 37", db3((1, 1), (1, 1)) == 37)
ok("b3.2 |BD|^2 = 13", db3((-1, 1), (-1, 1)) == 13)
ok("b3.3 AC.BD = -7", db3((1, 1), (-1, 1)) == -7)
ok("b3.4 cos between vectors = -7/sqrt(481)", sp.simplify(R(-7) / sp.sqrt(37 * 13) + 7 / sp.sqrt(481)) == 0)
ang_b3 = deg(-7 / sp.sqrt(481))
ok("b3.4 angle between vectors ~ 108.6", close(ang_b3, 108.6, 0.1))
ok("b3.4 acute angle ~ 71.4", close(180 - ang_b3, 71.4, 0.1))
print("   (b3 angle between diagonal vectors:", ang_b3, ")")
# b4: cube edge 1
G_b4 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
db4 = gram_dot(G_b4)
ok("b4.1 |AC'|^2 = 3", db4((1, 1, 1), (1, 1, 1)) == 3)
ok("b4.1 cos(AC',AB) = 1/sqrt3", sp.simplify(db4((1, 1, 1), (1, 0, 0)) / sp.sqrt(3) - 1 / sp.sqrt(3)) == 0)
ok("b4.1 angle ~ 54.74", close(deg(1 / sp.sqrt(3)), 54.7356, 0.01))
ok("b4.2 AC'.AC = 2, cos = sqrt6/3", db4((1, 1, 1), (1, 1, 0)) == 2 and sp.simplify(2 / (sp.sqrt(3) * sp.sqrt(2)) - sp.sqrt(6) / 3) == 0)
ok("b4.2 angle ~ 35.26", close(deg(sp.sqrt(6) / 3), 35.2644, 0.01))
ok("b4.3 AC'.BD' (BD' = -u+v+w) = 1, cos = 1/3", db4((1, 1, 1), (-1, 1, 1)) == 1)
ok("b4.3 angle ~ 70.53", close(deg(R(1, 3)), 70.5288, 0.01))
# b5: work
ok("b5.1 W = 50*4*cos30 = 100*sqrt3 ~ 173.2", sp.simplify(50 * 4 * cosd(30) - 100 * sp.sqrt(3)) == 0 and close(100 * sp.sqrt(3), 173.205, 0.01))
ok("b5.2 W(120) = -100", 50 * 4 * cosd(120) == -100)
ok("b5.3 W(90) = 0", 50 * 4 * cosd(90) == 0)

# c1: regular tetrahedron edge 2; u=AB, v=AC, w=AD, pairwise dot 2
G_c1 = [[4, 2, 2], [2, 4, 2], [2, 2, 4]]
dc1 = gram_dot(G_c1)
ok("c1.1 AB.AC = AB.AD = AC.AD = 2", dd(2, 2, 60) == 2 and G_c1[0][1] == G_c1[0][2] == G_c1[1][2] == 2)
ok("c1.2 AD.BC = 0", dc1((0, 0, 1), (-1, 1, 0)) == 0)
ok("c1.3 AB.CD = 0", dc1((1, 0, 0), (0, -1, 1)) == 0)
ok("c1.3 AC.BD = 0", dc1((0, 1, 0), (-1, 0, 1)) == 0)
ok("c1.4 |AM|^2 = 3 (M midpoint of BC)", dc1((R(1, 2), R(1, 2), 0), (R(1, 2), R(1, 2), 0)) == 3)
ok("c1.4 AM.AD = 2", dc1((R(1, 2), R(1, 2), 0), (0, 0, 1)) == 2)
ok("c1.4 cos = 2/(2 sqrt3) = 1/sqrt3, angle ~ 54.74", sp.simplify(R(2) / (sp.sqrt(3) * 2) - 1 / sp.sqrt(3)) == 0 and close(deg(1 / sp.sqrt(3)), 54.7356, 0.01))
# coordinate instance of a regular tetrahedron of edge 2: (1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1) scaled: edge = 2*sqrt2 -> scale by 1/sqrt2
s2 = sp.sqrt(2)
Pa, Pb, Pc, Pd = [sp.Matrix(t) / s2 for t in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
ok("c1 coordinate instance: all edges 2", all(sp.simplify((x - y).norm()) == 2 for x, y in [(Pa, Pb), (Pa, Pc), (Pa, Pd), (Pb, Pc), (Pb, Pd), (Pc, Pd)]))
ok("c1 coordinate instance: AD.BC = 0, AB.CD = 0, AM.AD = 2",
   sp.simplify((Pd - Pa).dot(Pc - Pb)) == 0 and sp.simplify((Pb - Pa).dot(Pd - Pc)) == 0
   and sp.simplify(((Pb + Pc) / 2 - Pa).dot(Pd - Pa)) == 2)

# c2: parallelogram diagonals; Thales
pa, pb = sp.symbols("pa pb", positive=True)
Gp = [[pa ** 2, sp.Symbol("t")], [sp.Symbol("t"), pb ** 2]]
dpp = gram_dot(Gp)
ok("c2.1 AC.BD = |v|^2 - |u|^2", sp.expand(dpp((1, 1), (-1, 1)) - (pb ** 2 - pa ** 2)) == 0)
ok("c2.1 AC.BD = 0 iff |u|=|v| (positive lengths)", sp.solve(sp.Eq(pb ** 2 - pa ** 2, 0), pb) == [pa])
ok("c2.1 rhombus numeric: |u|=|v|=3 gives 0", 9 - 9 == 0)
ok("c2.1' |u+v|^2 - |u-v|^2 = 4 u.v", sp.expand(dpp((1, 1), (1, 1)) - dpp((1, -1), (1, -1)) - 4 * sp.Symbol("t")) == 0)
# Thales: O origin, circle radius r, A=-B, P on circle; PA.PB = |p|^2 - |a|^2 = 0
a1, a2, p1, p2 = sp.symbols("a1 a2 p1 p2")
Av, Bv, Pv = sp.Matrix([a1, a2]), -sp.Matrix([a1, a2]), sp.Matrix([p1, p2])
expr = sp.expand((Av - Pv).dot(Bv - Pv) - (Pv.dot(Pv) - Av.dot(Av)))
ok("c2.2 PA.PB = |p|^2 - |a|^2 (identity)", expr == 0)
ok("c2.2 numeric: A=(5,0), P=(3,4)", (sp.Matrix([5, 0]) - sp.Matrix([3, 4])).dot(sp.Matrix([-5, 0]) - sp.Matrix([3, 4])) == 0)
ok("c2.2 numeric: A=(5,0), P=(0,5)", (sp.Matrix([5, 0]) - sp.Matrix([0, 5])).dot(sp.Matrix([-5, 0]) - sp.Matrix([0, 5])) == 0)

# c3: box |u|=3, |v|=4, |w|=12 perpendicular
G_c3 = [[9, 0, 0], [0, 16, 0], [0, 0, 144]]
dc3 = gram_dot(G_c3)
ok("c3.1 |AC'|^2 = 169, |AC'| = 13", dc3((1, 1, 1), (1, 1, 1)) == 169)
ok("c3.2 BD' = -u+v+w, |BD'| = 13", dc3((-1, 1, 1), (-1, 1, 1)) == 169)
ok("c3.2 AC'.BD' = 151", dc3((1, 1, 1), (-1, 1, 1)) == 151)
ok("c3.2 cos = 151/169, angle ~ 26.7", close(deg(R(151, 169)), 26.7, 0.1))
print("   (c3 angle:", deg(R(151, 169)), ")")
ok("c3.3 AC'.AA' = 144, cos = 12/13", dc3((1, 1, 1), (0, 0, 1)) == 144 and R(144, 13 * 12) == R(12, 13))
ok("c3.3 angle ~ 22.62", close(deg(R(12, 13)), 22.6199, 0.01))
ok("c3.4 face diagonal AC = 5, AC.AC' = 25, cos = 5/13", dc3((1, 1, 0), (1, 1, 1)) == 25 and R(25, 5 * 13) == R(5, 13))
ok("c3.4 angle ~ 67.38", close(deg(R(5, 13)), 67.3801, 0.01))

# c4 [syllabus appendix 2, example 19, printed p.23]: pyramid ABCDE, square base side 5
# u=AB, v=AD, w=AE; AD perp DE; AE makes equal angles with AD and AB; EH=(2/5)EC; |AH|=2 sqrt17
W2, wv, wu = sp.symbols("W2 wv wu", real=True)      # |w|^2, w.v, w.u
dc4 = gram_dot([[25, 0, wu], [0, 25, wv], [wu, wv, W2]])  # order (u, v, w)
wv_sol = sp.solve(dc4((0, 1, 0), (0, -1, 1)), wv)   # v.(w-v) = 0
ok("c4.a w.v = 25", wv_sol == [25])
ok("c4.a equal angles and |u|=|v| -> w.u = w.v = 25",
   sp.solve(sp.Eq(wu / (sp.sqrt(W2) * 5), 25 / (sp.sqrt(W2) * 5)), wu) == [25])
dc4n = gram_dot([[25, 0, 25], [0, 25, 25], [25, 25, W2]])
AH = (R(2, 5), R(2, 5), R(3, 5))                    # w + (2/5)(u+v-w)
ok("c4.b |AH|^2 = (9/25)|w|^2 + 32", sp.expand(dc4n(AH, AH) - (R(9, 25) * W2 + 32)) == 0)
ok("c4.b |w|^2 = 100, |AE| = 10", sp.solve(sp.Eq(dc4n(AH, AH), 68), W2) == [100])
dc4f = gram_dot([[25, 0, 25], [0, 25, 25], [25, 25, 100]])
CE, CD = (-1, -1, 1), (-1, 0, 0)
ok("c4.c CE.CD = 0 (right angle at C)", dc4f(CE, CD) == 0)
ok("c4.c |CE|^2 = 50", dc4f(CE, CE) == 50)
ok("c4.c area EDC = 25 sqrt2 / 2 ~ 17.7",
   sp.simplify(R(1, 2) * 5 * sp.sqrt(50) - 25 * sp.sqrt(2) / 2) == 0 and close(25 * sp.sqrt(2) / 2, 17.7, 0.05))
# coordinate instance: A=0, B=(5,0,0), D=(0,5,0), C=(5,5,0), E=(5,5,5 sqrt2)
A4, B4, D4, C4 = sp.Matrix([0, 0, 0]), sp.Matrix([5, 0, 0]), sp.Matrix([0, 5, 0]), sp.Matrix([5, 5, 0])
E4 = sp.Matrix([5, 5, 5 * sp.sqrt(2)])
H4 = E4 + R(2, 5) * (C4 - E4)
ok("c4 coords: AD.DE = 0, AE.AD = AE.AB = 25, |AE| = 10",
   D4.dot(E4 - D4) == 0 and E4.dot(D4) == 25 and E4.dot(B4) == 25 and E4.norm() == 10)
ok("c4 coords: |AH| = 2 sqrt17", sp.simplify(H4.norm() - 2 * sp.sqrt(17)) == 0)
ok("c4 coords: DE^2 = DC^2 + CE^2 (75 = 25 + 50)",
   (E4 - D4).dot(E4 - D4) == 75 and (E4 - C4).dot(E4 - C4) == 50)

# ---------- Comprehension check ----------
ok("Q1 3*2*cos150 = -3 sqrt3", sp.simplify(3 * 2 * cosd(150) + 3 * sp.sqrt(3)) == 0)
ok("Q4 cos = -1/2 -> 120", close(deg(-R(1, 2)), 120))
ok("Q5 (u+v).(u+v) = |u|^2+2u.v+|v|^2",
   sp.expand(dpp((1, 1), (1, 1)) - (pa ** 2 + 2 * sp.Symbol("t") + pb ** 2)) == 0)
ok("Q6 equilateral side 3: AB.BC = 9 cos120 = -9/2", dd(3, 3, 120) == -R(9, 2))
ok("Q3 perpendicular nonzero vectors: (3,4).(4,-3) = 0", sp.Matrix([3, 4]).dot(sp.Matrix([4, -3])) == 0)
ok("Q2 |u|=2,|v|=5,u.v=-4: cos = -2/5 < 0, obtuse", R(-4, 10) == -R(2, 5) and R(-4, 10) < 0)

print(f"\n{count} checks passed")
