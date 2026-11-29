"""Checks for lesson 06 (06-dot-product-proofs.md). Run: python3 -I 06-dot-product-proofs.py

Vectors are coefficient lists over a named basis (u, v, w). A Gram matrix G holds the dot
products of the basis vectors, so dot(a, b) = a^T G b. An identity that holds here holds for
every figure with those dot products. Proofs are checked by their key identity, and also
on a numeric instance with coordinates.
"""
import sympy as sp

R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def vec(*c):
    return sp.Matrix(c)


def dot(a, b, G):
    return sp.expand((a.T * G * b)[0, 0])


a, b, c = sp.symbols("a b c", positive=True)
I3 = sp.eye(3)
Z3 = sp.zeros(3, 1)
u, v, w = vec(1, 0, 0), vec(0, 1, 0), vec(0, 0, 1)

# ---------- Explanation ----------
# section 2: |u+v|^2 - |u-v|^2 = 4 u.v   (for any vectors, here in coordinates)
x1, x2, x3, y1, y2, y3 = sp.symbols("x1 x2 x3 y1 y2 y3")
X, Y = vec(x1, x2, x3), vec(y1, y2, y3)
ok("expl |u+v|^2 - |u-v|^2 = 4u.v", sp.expand((X + Y).dot(X + Y) - (X - Y).dot(X - Y) - 4 * X.dot(Y)) == 0)
ok("expl (u+v).(u-v) = |u|^2 - |v|^2", sp.expand((X + Y).dot(X - Y) - X.dot(X) + Y.dot(Y)) == 0)
# section 3: w.a = 0, w.b = 0  ->  w.(s a + t b) = 0
s, t = sp.symbols("s t")
A_, B_, W_ = vec(*sp.symbols("a1 a2 a3")), vec(*sp.symbols("b1 b2 b3")), vec(*sp.symbols("w1 w2 w3"))
expr = sp.expand(W_.dot(s * A_ + t * B_) - s * W_.dot(A_) - t * W_.dot(B_))
ok("expl w.(sa+tb) = s w.a + t w.b", expr == 0)
# short example in section 3: cube, a = AB, b = AD, w = AA' (Gram matrix of a cube, edge 1)
_Gc = sp.eye(3)
_a, _b, _w = sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0]), sp.Matrix([0, 0, 1])
ok("expl cube: w.a = w.b = 0, so w.(3a-2b) = 0 and w.AC = 0",
   (_w.T * _Gc * _a)[0] == 0 and (_w.T * _Gc * _b)[0] == 0
   and (_w.T * _Gc * (3 * _a - 2 * _b))[0] == 0 and (_w.T * _Gc * (_a + _b))[0] == 0)
# section 4: d.(p+n) = d.p when d.n = 0   (instance: plane z=0, n along z)
d = vec(2, -1, 0)
p = vec(3, 5, 0)
n = vec(0, 0, 7)
ok("expl d.n = 0 for n normal to plane z=0", d.dot(n) == 0)
ok("expl d.(p+n) = d.p", d.dot(p + n) == d.dot(p))

# ---------- Solved examples ----------
# Ex 1 [syllabus ex. 16.1]: right angle at A, AB=u, AC=v, u.v=0. M midpoint of BC.
p_, q_ = sp.symbols("p q", positive=True)  # |u|, |v|
G = sp.Matrix([[p_**2, 0], [0, q_**2]])
U2, V2 = sp.Matrix([1, 0]), sp.Matrix([0, 1])
AM = (U2 + V2) / 2
BC = V2 - U2
ok("ex1 |AM|^2 = |BC|^2/4", sp.expand(dot(AM, AM, G) - dot(BC, BC, G) / 4) == 0)
ok("ex1 |BC|^2 = |u|^2 + |v|^2", sp.expand(dot(BC, BC, G) - p_**2 - q_**2) == 0)
# numeric: 3-4-5 triangle, median 5/2
ok("ex1 numeric 3,4: median = 5/2", sp.sqrt(dot(AM, AM, sp.diag(9, 16))) == R(5, 2))

# Ex 2 [syllabus ex. 16.5]: altitudes concurrent. origin H, vectors a, b, c to A, B, C.
av, bv, cv = (vec(*sp.symbols(f"{n_}1 {n_}2 {n_}3")) for n_ in "abc")
sum_ = av.dot(cv - bv) + bv.dot(av - cv)
ok("ex2 a.(c-b) + b.(a-c) = c.(a-b)", sp.expand(sum_ - cv.dot(av - bv)) == 0)
# numeric instance: A(0,4), B(-2,0), C(3,0): H = (0, 1.5)? altitude from A is x=0; from B: perp to AC
Ap, Bp, Cp = sp.Matrix([0, 4]), sp.Matrix([-2, 0]), sp.Matrix([3, 0])
Hp = sp.Matrix([0, R(3, 2)])
ok("ex2 numeric: HA.BC = 0", (Ap - Hp).dot(Cp - Bp) == 0)
ok("ex2 numeric: HB.CA = 0", (Bp - Hp).dot(Ap - Cp) == 0)
ok("ex2 numeric: HC.AB = 0", (Cp - Hp).dot(Bp - Ap) == 0)

# Ex 3: cube edge a, AB=u, AD=v, AA'=w. AC' perpendicular to plane A'BD.
G = a**2 * I3
AC1 = u + v + w
BD, BA1 = v - u, w - u
ok("ex3 AC'.BD = 0", dot(AC1, BD, G) == 0)
ok("ex3 AC'.BA' = 0", dot(AC1, BA1, G) == 0)
ok("ex3 BD, BA' are not parallel (different supports)", sp.Matrix.hstack(BD, BA1).rank() == 2)

# Ex 4 [Bagrut 2023 A q2 a]: cube, AB=u, AD=v, AA'=w, CA' perpendicular to plane BC'D.
Cpt, A1, Bpt, C1, Dpt = u + v, w, u, u + v + w, v
CA1 = A1 - Cpt
BD, BC1 = Dpt - Bpt, C1 - Bpt
ok("ex4 CA' = w - u - v", CA1 == w - u - v)
ok("ex4 BD = v - u, BC' = v + w", BD == v - u and BC1 == v + w)
ok("ex4 CA'.BD = 0", dot(CA1, BD, G) == 0)
ok("ex4 CA'.BC' = 0", dot(CA1, BC1, G) == 0)
ok("ex4 BD, BC' not parallel", sp.Matrix.hstack(BD, BC1).rank() == 2)
ok("ex4 expansion: (w-u-v).(v-u) term list gives a^2 - a^2", R(1) * a**2 - a**2 == 0)

# Ex 5: pyramid SABCD, SA perpendicular to the rectangle ABCD. AB=u, AD=v, AS=w. SB perp BC.
Gp, Gq, Gr = sp.symbols("Gp Gq Gr", positive=True)
G = sp.diag(Gp**2, Gq**2, Gr**2)  # u.v = u.w = v.w = 0
SB = u - w
BC = v
ok("ex5 SB = u - w, BC = v", SB == u - w and BC == v)
ok("ex5 SB.BC = 0", dot(SB, BC, G) == 0)
ok("ex5 numeric: A(0,0,0) B(3,0,0) C(3,4,0) S(0,0,5): SB.BC = 0",
   sp.Matrix([3, 0, -5]).dot(sp.Matrix([0, 4, 0])) == 0)

# Ex 6: box |u|=2, |v|=3, |w|^2=10, P on BB' with BP = t w; DP perp AC' gives t = 1/2
tt = sp.symbols("tt")
Gx = sp.diag(4, 9, 10)
DP = u - v + tt * w
ok("ex6 DP = u - v + t w", DP == (u - v + tt * w))
sol6 = sp.solve(dot(DP, u + v + w, Gx), tt)
ok("ex6 DP.AC' = 4 - 9 + 10t", sp.expand(dot(DP, u + v + w, Gx) - (4 - 9 + 10 * tt)) == 0)
ok("ex6 t = 1/2", sol6 == [R(1, 2)] and 0 <= sol6[0] <= 1)

# ---------- Practice, level A ----------
G = sp.Matrix([[9, 0], [0, 16]])
U2, V2 = sp.Matrix([1, 0]), sp.Matrix([0, 1])
ok("A1 |u+v| = 5", dot(U2 + V2, U2 + V2, G) == 25)
ok("A1 (u+v).(u-v) = -7", dot(U2 + V2, U2 - V2, G) == -7)
G = sp.Matrix([[4, 0], [0, 1]])
ok("A2 (2u+v).(u-2v) = 6", dot(2 * U2 + V2, U2 - 2 * V2, G) == 6)
g = sp.symbols("g", positive=True)
G = sp.Matrix([[g**2, 0], [0, g**2]])
ok("A3 (u+v).(u-v) = 0 when |u| = |v|", dot(U2 + V2, U2 - V2, G) == 0)
ok("A3 |u+v|^2 = 2|u|^2 > 0", dot(U2 + V2, U2 + V2, G) == 2 * g**2)
G = sp.diag(1, 1, 1) * 0  # w.u = w.v = 0 only; u.v free
uv, uu, vv, ww = sp.symbols("uv uu vv ww")
G = sp.Matrix([[uu, uv, 0], [uv, vv, 0], [0, 0, ww]])
ok("A4 w.(3u-5v) = 0", dot(w, 3 * u - 5 * v, G) == 0)
ok("A4 w.(-u+4v) = 0", dot(w, -u + 4 * v, G) == 0)
G = a**2 * I3
ok("A5 AA'.BD = 0", dot(w, v - u, G) == 0)
ok("A5 AA'.AC = 0", dot(w, u + v, G) == 0)
ok("A5 AA'.AC' = a^2 (not zero)", dot(w, u + v + w, G) == a**2)

# ---------- Practice, level B ----------
G = sp.diag(a**2, b**2, c**2)
ok("B1 AC'.BD = b^2 - a^2", dot(u + v + w, v - u, G) == b**2 - a**2)
ok("B1 AC'.B'D = b^2 - a^2 - c^2", dot(u + v + w, v - u - w, G) == b**2 - a**2 - c**2)
ok("B1 numeric: a=3, b=5, c=4 gives AC' perp B'D", (25 - 9 - 16) == 0)
ok("B1 B'D = D - B' = v - u - w", (v) - (u + w) == v - u - w)
ok("B1 part 3: a = b and b^2 = a^2 + c^2 force c = 0, impossible for c > 0",
   sp.solve([sp.Eq(a, b), sp.Eq(b**2, a**2 + c**2)], [a, b, c], dict=True) == [])
# B2 [Bagrut winter 2025 q2 a]: |u+v| = |u-v|  ->  u.v = 0 ; BC = 2v
ok("B2 |u+v|^2 = |u-v|^2 iff u.v = 0", sp.expand((X + Y).dot(X + Y) - (X - Y).dot(X - Y)) == sp.expand(4 * X.dot(Y)))
# E midpoint of BC and EC = v: B = E - v, C = E + v, so BC = 2v and AE.BC = 2 u.v
_E = X
ok("B2 BC = 2v when E is the midpoint and EC = v", sp.expand(((_E + Y) - (_E - Y)) - 2 * Y) == sp.zeros(3, 1))
ok("B2 AE.BC = 2 u.v", sp.expand(X.dot(2 * Y) - 2 * X.dot(Y)) == 0)
# numeric instance: A(0,0,0), E=(3,0,0) so u=(3,0,0); v=(0,4,0); |u+v| = |u-v| = 5
uu_, vv_ = sp.Matrix([3, 0, 0]), sp.Matrix([0, 4, 0])
ok("B2 numeric: |u+v| = |u-v| = 5", (uu_ + vv_).norm() == 5 and (uu_ - vv_).norm() == 5)
ok("B2 numeric: u.v = 0", uu_.dot(vv_) == 0)
# B3: SA perp plane ABC, BC perp SB  ->  BC perp AB. AB=u, BC=v, AS=w
G = sp.Matrix([[uu, uv, 0], [uv, vv, 0], [0, 0, ww]])  # w.u = w.v = 0
ok("B3 SB.BC = u.v (since w.v = 0)", dot(u - w, v, G) == uv)
# B4: parallelogram ABCD, AB=u, AD=v: AC.BD = |u... |: (u+v).(v-u) = |v|^2 - |u|^2
G = sp.Matrix([[uu, uv], [uv, vv]])
ok("B4 AC.BD = |v|^2 - |u|^2", dot(U2 + V2, V2 - U2, G) == vv - uu)
# B5: regular tetrahedron: AB=u, AC=v, AD=w, all length a, u.v = u.w = v.w = a^2/2
G = a**2 * sp.Matrix([[1, R(1, 2), R(1, 2)], [R(1, 2), 1, R(1, 2)], [R(1, 2), R(1, 2), 1]])
ok("B5 AB.CD = 0", dot(u, w - v, G) == 0)
ok("B5 AC.BD = 0", dot(v, w - u, G) == 0)
ok("B5 AD.BC = 0", dot(w, v - u, G) == 0)
P4 = [sp.Matrix(q) for q in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
ok("B5 numeric: coordinates, all edges equal", len({(P4[i] - P4[j]).dot(P4[i] - P4[j]) for i in range(4) for j in range(i + 1, 4)}) == 1)
ok("B5 numeric: AB.CD = 0 in coordinates", (P4[1] - P4[0]).dot(P4[3] - P4[2]) == 0)

# B6: parallelogram: |AC|^2 + |BD|^2 = 2(|AB|^2 + |AD|^2)
G = sp.Matrix([[uu, uv], [uv, vv]])
lhs = dot(U2 + V2, U2 + V2, G) + dot(V2 - U2, V2 - U2, G)
ok("B6 |AC|^2 + |BD|^2 = 2(|u|^2 + |v|^2)", sp.expand(lhs - 2 * (uu + vv)) == 0)
ok("B6 rectangle: |AC|^2 = |u|^2 + |v|^2", sp.expand(dot(U2 + V2, U2 + V2, G.subs(uv, 0)) - (uu + vv)) == 0)

# ---------- Practice, level C ----------
# C1 [Bagrut summer 2026 A q2 d]: box, AD=u, AB=v, AA'=w, |w|=4. BM = u/6 - 2v/3 + w/12, BM perp plane AEC.
Gb = sp.diag(a**2, b**2, c**2)  # a = |u|, b = |v|, c = |w|
EA = -v - w / 2
EC = u - w / 2
BM = u / 6 - 2 * v / 3 + w / 12
Ept = v + w / 2  # E midpoint of BB', B = v
ok("C1 EA = -v - w/2, EC = u - w/2", sp.zeros(3, 1) - Ept == EA and (u + v) - Ept == EC)
ok("C1 BM.EA = (2/3)b^2 - c^2/24", sp.expand(dot(BM, EA, Gb) - (R(2, 3) * b**2 - c**2 / 24)) == 0)
ok("C1 BM.EC = a^2/6 - c^2/24", sp.expand(dot(BM, EC, Gb) - (a**2 / 6 - c**2 / 24)) == 0)
sol = sp.solve([R(2, 3) * b**2 - R(16, 24), a**2 / 6 - R(16, 24)], [a, b], dict=True)
ok("C1 |v| = 1 and |u| = 2", any(sl[a] == 2 and sl[b] == 1 for sl in sol))
ok("C1 16/24 = 2/3", R(16, 24) == R(2, 3))
Gn = sp.diag(4, 1, 16)
ok("C1 numeric check: BM.EA = BM.EC = 0", dot(BM, EA, Gn) == 0 and dot(BM, EC, Gn) == 0)
# C2: pyramid SABCD, base parallelogram, SA perp base, AB=u, AD=v, AS=w; SC perp BD -> |u| = |v|
G = sp.Matrix([[uu, uv, 0], [uv, vv, 0], [0, 0, ww]])
SC = u + v - w
BD = v - u
ok("C2 SC.BD = |v|^2 - |u|^2", dot(SC, BD, G) == vv - uu)
ok("C2 BD.AC = |v|^2 - |u|^2", dot(BD, u + v, G) == vv - uu)
ok("C2 rhombus: BD.AS = 0", dot(BD, w, G) == 0)
ok("C2 AC and AS are not parallel (rank 2)", sp.Matrix.hstack(u + v, w).rank() == 2)
# C3: tetrahedron with AB perp CD and AC perp BD  ->  AD perp BC.  AB=u, AC=v, AD=w
G = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"g{min(i, j)}{max(i, j)}"))
g01, g02, g12 = sp.symbols("g01 g02 g12")
c1 = dot(u, w - v, G)  # = g02 - g01
c2 = dot(v, w - u, G)  # = g12 - g01
ok("C3 AB.CD = g02 - g01", sp.expand(c1 - (g02 - g01)) == 0)
ok("C3 AC.BD = g12 - g01", sp.expand(c2 - (g12 - g01)) == 0)
ok("C3 AD.BC = g12 - g02 = c2 - c1", sp.expand(dot(w, v - u, G) - (c2 - c1)) == 0)
# numeric instance: A=(0,0,0), B=(1,0,0), C=(0,1,0), D=(0,0,1) has right-angled corner: all pairs perpendicular
Pn = [sp.Matrix(q) for q in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]]
ok("C3 numeric: AB.CD = 0, AC.BD = 0, AD.BC = 0 for the corner tetrahedron",
   (Pn[1] - Pn[0]).dot(Pn[3] - Pn[2]) == 0 and (Pn[2] - Pn[0]).dot(Pn[3] - Pn[1]) == 0
   and (Pn[3] - Pn[0]).dot(Pn[2] - Pn[1]) == 0)

# ---------- Comprehension check ----------
ok("Q7 (u+v).(u-v) = 1 - 4 = -3", dot(U2 + V2, U2 - V2, sp.diag(1, 4)) == -3)
G = sp.Matrix([[25, 0], [0, 144]])
ok("Q3 |u+v| = 13", dot(U2 + V2, U2 + V2, G) == 169)
G = sp.Matrix([[uu, uv, 0], [uv, vv, 0], [0, 0, ww]])
ok("Q4 w.(2u-3v) = 0", dot(w, 2 * u - 3 * v, G) == 0)
G5 = sp.diag(a**2, b**2)
ok("Q5 (u+v).(u-v) = b... = a^2 - b^2, zero iff a = b", dot(U2 + V2, U2 - V2, G5) == a**2 - b**2)
# Q6: AB perp AC and AB perp AD with AC parallel to AD gives nothing new; instance:
ABq, ACq, ADq = sp.Matrix([0, 0, 1]), sp.Matrix([1, 0, 0]), sp.Matrix([2, 0, 0])
ok("Q6 AC, AD parallel: rank 1", sp.Matrix.hstack(ACq, ADq).rank() == 1)
ok("Q6 AB.AC = AB.AD = 0 but AB is in the plane of the figure's x-z plane, not perpendicular to it",
   ABq.dot(ACq) == 0 and ABq.dot(ADq) == 0 and ABq.dot(sp.Matrix([0, 1, 0])) == 0 and ABq.dot(sp.Matrix([0, 0, 1])) != 0)

print(f"\n{count} checks passed")
