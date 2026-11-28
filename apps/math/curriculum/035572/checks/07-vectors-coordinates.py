"""Checks for lesson 07 (07-vectors-coordinates.md). Run: python3 -I 07-vectors-coordinates.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Points and vectors are sympy Matrices with three components.
"""
import sympy as sp

R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def P(*c):
    return sp.Matrix(c)


def mid(a, b):
    return (a + b) / 2


def norm(v):
    return sp.sqrt(v.dot(v))


def cosang(u, v):
    return sp.simplify(u.dot(v) / (norm(u) * norm(v)))


def same(a, b):
    return sp.simplify(a - b) == sp.zeros(*a.shape) if hasattr(a, "shape") else sp.simplify(a - b) == 0


# ---------- Explanation ----------
# section 2: unique representation and vector AB = B - A
A, B = P(1, 2, 3), P(4, -1, 7)
ok("expl AB = B - A = (3,-3,4)", same(B - A, P(3, -3, 4)))
ok("expl |(3,-3,4)| = sqrt(34)", norm(P(3, -3, 4)) == sp.sqrt(34))
ok("expl |(1,2,2)| = 3 (Pythagoras twice: 1+4=5, 5+4=9)", norm(P(1, 2, 2)) == 3)
# section 3: operations
u, v = P(2, -1, 4), P(-3, 5, 1)
ok("expl u+v = (-1,4,5)", same(u + v, P(-1, 4, 5)))
ok("expl 3u - 2v = (12,-13,10)", same(3 * u - 2 * v, P(12, -13, 10)))
# section 4: division by ratio. P = A + t AB, t = m/(m+n)
ok("expl AP:PB = 2:3 gives t = 2/5", R(2, 2 + 3) == R(2, 5))
ok("expl P = (nA + mB)/(m+n) equals A + (m/(m+n))(B-A)",
   same((3 * A + 2 * B) / 5, A + R(2, 5) * (B - A)))
# external: Q beyond B with AQ:QB = 3:1 gives t = 3/2 ; general rule t/(1-t) = -3
t = sp.symbols("t")
ok("expl external 3:1: t/(1-t) = -3 gives t = 3/2", sp.solve(sp.Eq(t / (1 - t), -3), t) == [R(3, 2)])
ok("expl external 3:1 : BQ = AB/2", R(3, 2) - 1 == R(1, 2))
# centroid: G on median AM with AG:GM = 2:1
A, B, C = P(1, 2, 3), P(5, 0, -1), P(3, 7, 4)
M = mid(B, C)
G = A + R(2, 3) * (M - A)
ok("expl centroid G = (A+B+C)/3", same(G, (A + B + C) / 3))
# dot product formula via law of cosines identity
a, b = P(1, 2, 3), P(4, -2, 5)
ok("expl u.v = (|u|^2+|v|^2-|u-v|^2)/2", a.dot(b) == (a.dot(a) + b.dot(b) - (a - b).dot(a - b)) / 2)
x1, y1, z1, x2, y2, z2 = sp.symbols("x1 y1 z1 x2 y2 z2")
uu, vv = sp.Matrix([x1, y1, z1]), sp.Matrix([x2, y2, z2])
ok("expl symbolic: (|u|^2+|v|^2-|u-v|^2)/2 = x1x2+y1y2+z1z2",
   sp.expand((uu.dot(uu) + vv.dot(vv) - (uu - vv).dot(uu - vv)) / 2 - uu.dot(vv)) == 0)
# parallel test example
ok("expl (2,-4,6) and (-3,6,-9) parallel, ratio -3/2", same(R(-3, 2) * P(2, -4, 6), P(-3, 6, -9)))

# ---------- Solved examples ----------
# Ex 1: A(1,2,-3), B(4,-2,1), C(0,5,2)
A, B, C = P(1, 2, -3), P(4, -2, 1), P(0, 5, 2)
ok("ex1 AB = (3,-4,4)", same(B - A, P(3, -4, 4)))
ok("ex1 BC = (-4,7,1)", same(C - B, P(-4, 7, 1)))
ok("ex1 AC = (-1,3,5) = AB + BC", same(C - A, P(-1, 3, 5)) and same(C - A, (B - A) + (C - B)))
ok("ex1 |AB| = sqrt(41)", norm(B - A) == sp.sqrt(41))
ok("ex1 2AB - 3AC = (9,-17,-7)", same(2 * (B - A) - 3 * (C - A), P(9, -17, -7)))
ok("ex1 midpoint of BC = (2, 3/2, 3/2)", same(mid(B, C), P(2, R(3, 2), R(3, 2))))

# Ex 2: A(2,-1,5), B(8,5,-1)
A, B = P(2, -1, 5), P(8, 5, -1)
ok("ex2 AB = (6,6,-6)", same(B - A, P(6, 6, -6)))
Pp = A + R(2, 3) * (B - A)
ok("ex2 P (AP:PB=2:1) = (6,3,1)", same(Pp, P(6, 3, 1)))
ok("ex2 P by formula (nA+mB)/(m+n), m=2,n=1", same((1 * A + 2 * B) / 3, Pp))
ok("ex2 PB = (1/2) AP", same(B - Pp, R(1, 2) * (Pp - A)))
Q = A + R(3, 2) * (B - A)
ok("ex2 Q beyond B (AQ:QB=3:1) = (11,8,-4)", same(Q, P(11, 8, -4)))
ok("ex2 |AQ| = 3|QB|", norm(Q - A) == 3 * norm(B - Q))
ok("ex2 B is between A and Q: B = (A+... ) AB = (2/3)AQ", same(B - A, R(2, 3) * (Q - A)))

# Ex 3: parallelogram ABCD, A(1,0,2), B(3,1,4), C(2,4,5)
A, B, C = P(1, 0, 2), P(3, 1, 4), P(2, 4, 5)
D = A + C - B
ok("ex3 D = (0,3,3)", same(D, P(0, 3, 3)))
ok("ex3 AB = DC", same(B - A, C - D))
ok("ex3 AD = BC", same(D - A, C - B))
ok("ex3 centre = (3/2, 2, 7/2)", same(mid(A, C), P(R(3, 2), 2, R(7, 2))) and same(mid(B, D), mid(A, C)))
ok("ex3 A,B,C not collinear (AC not a multiple of AB)", sp.Matrix.hstack(B - A, C - A).rank() == 2)

# Ex 4 [syllabus appendix 2 ex 12, p.21]: a=(1,2,3), b=(4,5,6), c=(2,1,0), x=(1,1,1)
a, b, c, xv = P(1, 2, 3), P(4, 5, 6), P(2, 1, 0), P(1, 1, 1)
ok("ex4 x = (1/3)b - (1/3)a", same(xv, R(1, 3) * b - R(1, 3) * a))
ok("ex4 x = (1/3)c + (1/3)a", same(xv, R(1, 3) * c + R(1, 3) * a))
ok("ex4 c = b - 2a", same(c, b - 2 * a))
ok("ex4 a,b,c dependent (rank 2)", sp.Matrix.hstack(a, b, c).rank() == 2)
ok("ex4 a,b independent", sp.Matrix.hstack(a, b).rank() == 2)
al, be, ga = sp.symbols("al be ga")
sol = sp.solve(list(al * a + be * b + ga * c - xv), [al, be, ga], dict=True)[0]
ok("ex4 system has a one-parameter family of solutions", len(sol) == 2)
# explicit: with ga = s, al = 1/3 - ... verify
s = sp.symbols("s")
ok("ex4 family solved by sympy satisfies the equation",
   all(sp.simplify((sol[al] * a + sol[be] * b + ga * c - xv)[i]) == 0 for i in range(3)))
ok("ex4 s=0 gives x=(1/3)b-(1/3)a", same(R(-1, 3) * a + R(1, 3) * b + 0 * c, xv))
ok("ex4 x=(1/3)a + (1/3)c", same(R(1, 3) * a + R(1, 3) * c, xv))
# family in clean form: x = (-1/3 - 2... ) solve by hand: al*a+be*b+ga*c, c=b-2a => (al-2ga) a + (be+ga) b ; need al-2ga=-1/3, be+ga=1/3
ok("ex4 hand family: al = 2ga - 1/3, be = 1/3 - ga",
   all(sp.simplify(((2 * ga - R(1, 3)) * a + (R(1, 3) - ga) * b + ga * c - xv)[i]) == 0 for i in range(3)))
ok("ex4 ga=1/3 gives al=1/3,be=0", (2 * R(1, 3) - R(1, 3), R(1, 3) - R(1, 3)) == (R(1, 3), 0))

# Ex 5 [Bagrut summer 2025 moed B, q2 b]: E(0,1,6), A(4,0,0), O(0,0,0); B on +y, O' on +z
b_, h = sp.symbols("b h", positive=True)
O1, Bv = P(0, 0, h), P(0, b_, 0)
Eq_ = sp.Matrix([0, 1, 6])
solbh = sp.solve(list(O1 + R(1, 3) * (Bv - O1) - Eq_), [b_, h], dict=True)
ok("ex5 b = 3, h = 9", solbh == [{b_: 3, h: 9}])
B5, O15, A5, E5 = P(0, 3, 0), P(0, 0, 9), P(4, 0, 0), P(0, 1, 6)
ok("ex5 O'E = (1/3)O'B", same(E5 - O15, R(1, 3) * (B5 - O15)))
N5 = A5 + R(3, 4) * (E5 - A5)
ok("ex5 N = (1, 3/4, 9/2)", same(N5, P(1, R(3, 4), R(9, 2))))
ok("ex5 AN:NE = 3:1", norm(N5 - A5) == 3 * norm(E5 - N5))

# Ex 6: A(2,1,0), B(4,2,2), C(3,3,-1)
A, B, C = P(2, 1, 0), P(4, 2, 2), P(3, 3, -1)
AB, AC = B - A, C - A
ok("ex6 AB=(2,1,2), AC=(1,2,-1)", same(AB, P(2, 1, 2)) and same(AC, P(1, 2, -1)))
ok("ex6 AB.AC = 2", AB.dot(AC) == 2)
ok("ex6 |AB|=3, |AC|=sqrt6", norm(AB) == 3 and norm(AC) == sp.sqrt(6))
ok("ex6 cos A = 2/(3 sqrt6) = sqrt6/9", sp.simplify(cosang(AB, AC) - sp.sqrt(6) / 9) == 0)
ang = sp.N(sp.acos(cosang(AB, AC)) * 180 / sp.pi)
ok("ex6 angle A about 74.2 degrees", abs(ang - 74.21) < 0.02)
tt = sp.symbols("tt")
ok("ex6 (t,2,1) perpendicular to AB: t = -2", sp.solve(sp.Eq(sp.Matrix([tt, 2, 1]).dot(AB), 0), tt) == [-2])

# ---------- Practice, level A ----------
# A1: A(2,-1,3), B(5,3,-1)
A, B = P(2, -1, 3), P(5, 3, -1)
ok("A1 AB = (3,4,-4), BA = (-3,-4,4)", same(B - A, P(3, 4, -4)) and same(A - B, P(-3, -4, 4)))
ok("A1 |AB| = sqrt41", norm(B - A) == sp.sqrt(41))
ok("A1 midpoint = (7/2, 1, 1)", same(mid(A, B), P(R(7, 2), 1, 1)))
# A2: u=(1,-2,3), v=(4,0,-1)
u, v = P(1, -2, 3), P(4, 0, -1)
ok("A2 u+v = (5,-2,2)", same(u + v, P(5, -2, 2)))
ok("A2 u-v = (-3,-2,4)", same(u - v, P(-3, -2, 4)))
ok("A2 3u-2v = (-5,-6,11)", same(3 * u - 2 * v, P(-5, -6, 11)))
ok("A2 |u|=sqrt14, |v|=sqrt17", norm(u) == sp.sqrt(14) and norm(v) == sp.sqrt(17))
# A3: projections of P(3,-2,5)
P3 = P(3, -2, 5)
proj = lambda keep: sp.diag(*[1 if i in keep else 0 for i in range(3)]) * P3
ok("A3 projections on planes: xy (3,-2,0), xz (3,0,5), yz (0,-2,5)",
   same(proj({0, 1}), P(3, -2, 0)) and same(proj({0, 2}), P(3, 0, 5)) and same(proj({1, 2}), P(0, -2, 5)))
ok("A3 projections on axes: (3,0,0), (0,-2,0), (0,0,5)",
   same(proj({0}), P(3, 0, 0)) and same(proj({1}), P(0, -2, 0)) and same(proj({2}), P(0, 0, 5)))
ok("A3 each residual P - proj is perpendicular to the plane/axis projected on",
   all((P3 - proj(k)).dot(proj(k)) == 0 for k in ({0, 1}, {0, 2}, {1, 2}, {0}, {1}, {2})))
# A4: A(1,2,3), B(7,-4,9)
A, B = P(1, 2, 3), P(7, -4, 9)
ok("A4 AB = (6,-6,6)", same(B - A, P(6, -6, 6)))
ok("A4 P (AP:PB=1:2) = (3,0,5)", same(A + R(1, 3) * (B - A), P(3, 0, 5)))
ok("A4 R beyond B with BR = AB/3 -> (9,-6,11)", same(B + R(1, 3) * (B - A), P(9, -6, 11)))
ok("A4 R = A + (4/3)AB", same(A + R(4, 3) * (B - A), P(9, -6, 11)))
# A5
u, v = P(2, -1, 2), P(1, 2, -2)
ok("A5 u.v = -4, |u|=|v|=3, cos = -4/9", u.dot(v) == -4 and norm(u) == 3 and norm(v) == 3 and cosang(u, v) == R(-4, 9))
ok("A5 angle about 116.4", abs(sp.N(sp.acos(R(-4, 9)) * 180 / sp.pi) - 116.39) < 0.02)
ok("A5 (t,1,2) perpendicular to u: t = -3/2", sp.solve(sp.Eq(sp.Matrix([tt, 1, 2]).dot(u), 0), tt) == [R(-3, 2)])

# ---------- Practice, level B ----------
# B1: parallelogram, A(1,1,0), B(4,2,1), C(6,5,3)
A, B, C = P(1, 1, 0), P(4, 2, 1), P(6, 5, 3)
D = A + C - B
ok("B1 D = (3,4,2)", same(D, P(3, 4, 2)))
ok("B1 centre = (7/2,3,3/2) from both diagonals", same(mid(A, C), P(R(7, 2), 3, R(3, 2))) and same(mid(B, D), mid(A, C)))
ok("B1 AB=(3,1,1), AD=(2,3,2): not parallel", sp.Matrix.hstack(B - A, D - A).rank() == 2)
# B2: collinearity
A, B, C = P(1, 2, 3), P(3, 6, 7), P(6, 12, 13)
ok("B2 AB=(2,4,4), AC=(5,10,10) = (5/2)AB", same(C - A, R(5, 2) * (B - A)))
ok("B2 collinear A,B,C", sp.Matrix.hstack(B - A, C - A).rank() == 1)
Dd = P(5, 10, 10)
ok("B2 AD=(4,8,7) not parallel to AB", sp.Matrix.hstack(B - A, Dd - A).rank() == 2)
m_, n_ = sp.symbols("m n")
E_ = P(7, m_, n_)
sol2 = sp.solve(list(E_ - A - 3 * (B - A)), [m_, n_], dict=True)
ok("B2 E(7,m,n) on line AB: m=14, n=15 (t=3)", sol2 == [{m_: 14, n_: 15}])
# B3: A(1,1,1), B(3,2,3), C(0,3,1)
A, B, C = P(1, 1, 1), P(3, 2, 3), P(0, 3, 1)
ok("B3 AB=(2,1,2), AC=(-1,2,0)", same(B - A, P(2, 1, 2)) and same(C - A, P(-1, 2, 0)))
ok("B3 AB.AC = 0 (right angle at A)", (B - A).dot(C - A) == 0)
ok("B3 |AB|=3, |AC|=sqrt5, area = 3sqrt5/2", norm(B - A) == 3 and norm(C - A) == sp.sqrt(5) and R(1, 2) * 3 * sp.sqrt(5) == 3 * sp.sqrt(5) / 2)
G = (A + B + C) / 3
ok("B3 G = (4/3, 2, 5/3)", same(G, P(R(4, 3), 2, R(5, 3))))
M = mid(B, C)
ok("B3 M = (3/2, 5/2, 2)", same(M, P(R(3, 2), R(5, 2), 2)))
ok("B3 AG = (2/3) AM", same(G - A, R(2, 3) * (M - A)))
# B4
p = sp.symbols("p")
ok("B4 (p,2,-1).(3,p,4)=0 gives p = 4/5", sp.solve(sp.Eq(sp.Matrix([p, 2, -1]).dot(sp.Matrix([3, p, 4])), 0), p) == [R(4, 5)])
u4, w4 = P(2, -4, 6), P(-3, 6, tt)
ok("B4 w=(-3,6,t) parallel to (2,-4,6): t = -9", same(R(-3, 2) * u4, P(-3, 6, -9)))
ok("B4 p-equation: 3p + 2p - 4 = 0", sp.expand(sp.Matrix([p, 2, -1]).dot(sp.Matrix([3, p, 4])) - (5 * p - 4)) == 0)
# B5: forces
F1, F2 = P(2, -1, 3), P(-1, 4, -2)
F3 = -(F1 + F2)
ok("B5 F3 = (-1,-3,-1)", same(F3, P(-1, -3, -1)))
ok("B5 |F3| = sqrt11", norm(F3) == sp.sqrt(11))
ok("B5 F1+F2+F3 = 0", same(F1 + F2 + F3, sp.zeros(3, 1)))

# ---------- Level C ----------
# C1 [Bagrut summer 2026 moed B, q2 c(1)]: A(0,0,0), B(0,12,0), D on +x, S on +z, square side 12, AS = 12
A, B = P(0, 0, 0), P(0, 12, 0)
D, S = P(12, 0, 0), P(0, 0, 12)
Cc = B + D - A
ok("C1 C = (12,12,0)", same(Cc, P(12, 12, 0)))
ok("C1 AD perpendicular AB, |AD|=|AB|=12", (D - A).dot(B - A) == 0 and norm(D - A) == norm(B - A) == 12)
E = S + R(3, 4) * (D - S)
ok("C1 E = (9,0,3)", same(E, P(9, 0, 3)))
Nn = S + R(1, 2) * (Cc - S)
ok("C1 N = (6,6,6)", same(Nn, P(6, 6, 6)))
ok("C1 consistency: EN = (-3,6,3), |EN| = 3sqrt6 = (sqrt6/4)|w|, |w|=12",
   same(Nn - E, P(-3, 6, 3)) and norm(Nn - E) == 3 * sp.sqrt(6) == sp.sqrt(6) / 4 * 12)
kk = sp.symbols("kk", positive=True)
ENk = (S + kk * (Cc - S)) - E
ok("C1 part b of the question: |EN| = sqrt6/4 |w| gives k = 1/2",
   sp.solve(sp.Eq(ENk.dot(ENk), R(6, 16) * 144), kk) == [R(1, 2)])
# C2 [Bagrut winter 2025, q2 b]: B(6,8,0), A=O, C(c,0,0) c>0, E midpoint BC, AE perp BC, SE=16 height
c_ = sp.symbols("c_", positive=True)
Bv = P(6, 8, 0)
Cv = P(c_, 0, 0)
Ev = mid(Bv, Cv)
eq = sp.expand(Ev.dot(Cv - Bv))
ok("C2 AE.BC = 0 gives c = 10", sp.solve(sp.Eq(eq, 0), c_) == [10])
C2 = P(10, 0, 0)
E2 = mid(P(6, 8, 0), C2)
ok("C2 E = (8,4,0)", same(E2, P(8, 4, 0)))
S2 = E2 + P(0, 0, 16)
ok("C2 S = (8,4,16)", same(S2, P(8, 4, 16)))
ok("C2 |AB| = |AC| = 10 (A on the perpendicular bisector of BC)", norm(P(6, 8, 0)) == 10 == norm(C2))
ok("C2 SE perpendicular to the base", (S2 - E2).dot(P(6, 8, 0)) == 0 and (S2 - E2).dot(C2) == 0)
ok("C2 AE.BC = 0 directly", E2.dot(C2 - P(6, 8, 0)) == 0)
# C3: tetrahedron A(0,0,0),B(4,0,0),C(0,6,0),D(0,0,8)
A, B, C, D = P(0, 0, 0), P(4, 0, 0), P(0, 6, 0), P(0, 0, 8)
m1 = mid(mid(A, B), mid(C, D))
m2 = mid(mid(A, C), mid(B, D))
m3 = mid(mid(A, D), mid(B, C))
ok("C3 mid AB = (2,0,0), mid CD = (0,3,4)", same(mid(A, B), P(2, 0, 0)) and same(mid(C, D), P(0, 3, 4)))
ok("C3 mid AC = (0,3,0), mid BD = (2,0,4)", same(mid(A, C), P(0, 3, 0)) and same(mid(B, D), P(2, 0, 4)))
ok("C3 mid AD = (0,0,4), mid BC = (2,3,0)", same(mid(A, D), P(0, 0, 4)) and same(mid(B, C), P(2, 3, 0)))
ok("C3 all three midpoints = (1, 3/2, 2)", same(m1, P(1, R(3, 2), 2)) and same(m2, m1) and same(m3, m1))
ok("C3 centroid (A+B+C+D)/4 = same", same((A + B + C + D) / 4, m1))
a1, a2, a3, b1, b2, b3, c1, c2, c3, d1, d2, d3 = sp.symbols("a1 a2 a3 b1 b2 b3 c1 c2 c3 d1 d2 d3")
Ag, Bg, Cg, Dg = sp.Matrix([a1, a2, a3]), sp.Matrix([b1, b2, b3]), sp.Matrix([c1, c2, c3]), sp.Matrix([d1, d2, d3])
gen = (Ag + Bg + Cg + Dg) / 4
ok("C3 general: mid of midpoints of AB, CD = (A+B+C+D)/4", sp.simplify(mid(mid(Ag, Bg), mid(Cg, Dg)) - gen) == sp.zeros(3, 1))
ok("C3 general: AC, BD", sp.simplify(mid(mid(Ag, Cg), mid(Bg, Dg)) - gen) == sp.zeros(3, 1))
ok("C3 general: AD, BC", sp.simplify(mid(mid(Ag, Dg), mid(Bg, Cg)) - gen) == sp.zeros(3, 1))

# ---------- Quiz ----------
ok("Q1 AB=(3,4,0), |AB|=5", same(P(5, 4, -1) - P(2, 0, -1), P(3, 4, 0)) and norm(P(3, 4, 0)) == 5)
ok("Q2 midpoint (1,3,1)", same(mid(P(-2, 6, 4), P(4, 0, -2)), P(1, 3, 1)))
ok("Q3 (1,-2,3),(-2,4,-5) not parallel", sp.Matrix.hstack(P(1, -2, 3), P(-2, 4, -5)).rank() == 2)
ok("Q4 (2,-1,3).(1,5,1)=0", P(2, -1, 3).dot(P(1, 5, 1)) == 0)
bb = sp.symbols("bb", positive=True)
ok("Q5 B(0,4,0)", sp.solve(sp.Eq(9 + bb**2, 25), bb) == [4])
A6, B6 = P(1, 1, 1), P(5, 9, -3)
ok("Q6 P=(2,3,0)", same(A6 + R(1, 4) * (B6 - A6), P(2, 3, 0)))
ok("Q7 centroid (2,2,3)", same((P(0, 0, 0) + P(6, 3, 0) + P(0, 3, 9)) / 3, P(2, 2, 3)))
ok("B5 |F3|=sqrt11 approx 3.3", abs(sp.N(sp.sqrt(11)) - 3.3166) < 0.001)
ok("C3 part 3 sample: (A+B+C+D)/4 = (1,3/2,2)", same((P(0,0,0)+P(4,0,0)+P(0,6,0)+P(0,0,8))/4, P(1, R(3, 2), 2)))
ok("B3 area = 3 sqrt5 / 2", sp.simplify(R(1, 2) * norm(P(2, 1, 2)) * norm(P(-1, 2, 0)) - 3 * sp.sqrt(5) / 2) == 0)
# --- added in review ---
# Ex 4: the lesson's own parameterisation (by beta): alpha = 1/3 - 2 beta, gamma = 1/3 - beta
a, b, c, xv = P(1, 2, 3), P(4, 5, 6), P(2, 1, 0), P(1, 1, 1)
ok("ex4 lesson family: al = 1/3 - 2be, ga = 1/3 - be solves for every be",
   sp.expand((R(1, 3) - 2 * be) * a + be * b + (R(1, 3) - be) * c - xv) == sp.zeros(3, 1))
ok("ex4 lesson family is the full solution set",
   sp.solve(list(al * a + be * b + ga * c - xv), [al, ga], dict=True) == [{al: R(1, 3) - 2 * be, ga: R(1, 3) - be}])
ok("ex4 be=1/3 -> (al,ga)=(-1/3,0); be=0 -> (1/3,1/3)",
   (R(1, 3) - 2 * R(1, 3), R(1, 3) - R(1, 3)) == (R(-1, 3), 0))
ok("ex4 substitution step: 2al + 5be + ga == 1 identically",
   sp.expand(2 * (R(1, 3) - 2 * be) + 5 * be + (R(1, 3) - be)) == 1)
# Ex 3 ratios quoted in the text: AC/AB componentwise 1/2 and 4
ok("ex3 ratios 1/2 and 4", (R(1, 2), R(4, 1)) == tuple(R((P(2, 4, 5) - P(1, 0, 2))[i], (P(3, 1, 4) - P(1, 0, 2))[i]) for i in (0, 1)))
# C1: derive D and S from the conditions instead of hard-coding
dd, ss = sp.symbols("dd ss", positive=True)
ok("C1 D on +x with |AD| = 12, S on +z with |AS| = 12",
   sp.solve(sp.Eq(norm(P(dd, 0, 0)), 12), dd) == [12] and sp.solve(sp.Eq(norm(P(0, 0, ss)), 12), ss) == [12])
ok("C1 AS perpendicular to the base (AB and AD)", P(0, 0, 12).dot(P(0, 12, 0)) == 0 and P(0, 0, 12).dot(P(12, 0, 0)) == 0)
# C2: both roots of c^2 = 100 and midpoint in terms of c
cc = sp.symbols("cc")
ok("C2 equation (c^2-36)/2 - 32 = 0 has roots +-10",
   set(sp.solve(sp.Eq(mid(P(6, 8, 0), P(cc, 0, 0)).dot(P(cc, 0, 0) - P(6, 8, 0)), 0), cc)) == {-10, 10})
ok("C2 |SE| = 16", norm(P(8, 4, 16) - P(8, 4, 0)) == 16)
# dot-product proof, degenerate (parallel) cases of the law-of-cosines step
ok("expl parallel same direction: |u-v|^2 = (|u|-|v|)^2", (P(2, 4, 4) - P(1, 2, 2)).dot(P(2, 4, 4) - P(1, 2, 2)) == (6 - 3) ** 2)
ok("expl parallel opposite: |u-v|^2 = (|u|+|v|)^2", (P(2, 4, 4) + P(1, 2, 2)).dot(P(2, 4, 4) + P(1, 2, 2)) == (6 + 3) ** 2)
# Q3 / B2 ratios quoted
ok("Q3 ratios -2, -2, -5/3", [R(P(-2, 4, -5)[i], P(1, -2, 3)[i]) for i in range(3)] == [-2, -2, R(-5, 3)])
ok("B2 ratios 2, 2, 7/4", [R((P(5, 10, 10) - P(1, 2, 3))[i], (P(3, 6, 7) - P(1, 2, 3))[i]) for i in range(3)] == [2, 2, R(7, 4)])
ok("ex6 wrong pairing AB, CA gives the supplement", cosang(P(2, 1, 2), -P(1, 2, -1)) == -cosang(P(2, 1, 2), P(1, 2, -1)))

print(f"\n{count} checks passed")
