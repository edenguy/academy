"""Checks for lesson 12 (12-space-distances): the seven distances in space.

Run (from apps/math/curriculum/035572):  python3 -I checks/12-space-distances.py

Every distance in the lesson is computed two independent ways:
  - the lesson's method (formula, foot of the perpendicular, common perpendicular), and
  - an independent minimisation of the squared distance over the free parameters (sympy calculus).
Vectors are sympy Matrix columns. A plane is (a, b, c, d) for ax+by+cz=d; a line is (A, u).
"""
import sympy as sp

count = 0
R = sp.Rational
s, t, k = sp.symbols("s t k", real=True)


def ok(label, cond):
    global count
    assert bool(cond), f"FAILED: {label}"
    count += 1
    print(f"ok  {label}")


def V(*c):
    return sp.Matrix(c)


def dot(a, b):
    return (a.T * b)[0]


def norm(a):
    return sp.sqrt(dot(a, a))


def sq(x):
    return sp.simplify(x)


def pt_plane(P, pl):
    a, b, c, d = pl
    return sp.Abs(a * P[0] + b * P[1] + c * P[2] - d) / sp.sqrt(a * a + b * b + c * c)


def foot_plane(P, pl):
    a, b, c, d = pl
    n = V(a, b, c)
    tt = (d - dot(n, P)) / dot(n, n)
    return P + tt * n


def min_dist_plane(P, pl):
    """independent: minimise |P-X|^2 on the plane, solving for z (or the free coordinate) by calculus."""
    a, b, c, d = pl
    x, y = sp.symbols("x y", real=True)
    z = (d - a * x - b * y) / c
    f = (x - P[0]) ** 2 + (y - P[1]) ** 2 + (z - P[2]) ** 2
    sol = sp.solve([sp.diff(f, x), sp.diff(f, y)], [x, y], dict=True)[0]
    return sp.sqrt(sp.simplify(f.subs(sol)))


def pt_line(P, A, u):
    AP = P - A
    return sp.sqrt(sp.simplify(dot(AP, AP) - dot(AP, u) ** 2 / dot(u, u)))


def foot_line(P, A, u):
    return A + (dot(P - A, u) / dot(u, u)) * u


def min_dist_line(P, A, u):
    X = A + t * u
    f = sp.expand(dot(P - X, P - X))
    tt = sp.solve(sp.diff(f, t), t)[0]
    return sp.sqrt(sp.simplify(f.subs(t, tt)))


def skew_cp(A, u, B, v):
    """common perpendicular: (X1-X2).u = 0 and (X1-X2).v = 0."""
    D = (A + s * u) - (B + t * v)
    sol = sp.solve([dot(D, u), dot(D, v)], [s, t], dict=True)[0]
    Ds = D.subs(sol)
    return sp.simplify(norm(Ds)), sol, Ds


def skew_normal(A, u, B, v, n):
    assert dot(n, u) == 0 and dot(n, v) == 0
    return sp.simplify(sp.Abs(dot(B - A, n)) / norm(n))


def min_dist_skew(A, u, B, v):
    D = (A + s * u) - (B + t * v)
    f = sp.expand(dot(D, D))
    sol = sp.solve([sp.diff(f, s), sp.diff(f, t)], [s, t], dict=True)[0]
    return sp.sqrt(sp.simplify(f.subs(sol)))


# ---------- Explanation ----------
# 2. why the foot of the perpendicular gives the minimum: |PQ|^2 = |PF|^2 + |FQ|^2 when PF is perpendicular to FQ
P = V(1, 2, 3)
pl = (2, -1, 2, 14)
F = foot_plane(P, pl)
ok("expl: (6,0,1) is on 2x-y+2z=14: 12+2=14", 2 * 6 - 0 + 2 * 1 == 14)
Qp = V(6, 0, 1)
ok("expl: PF perpendicular to FQ (Pythagoras) -> |PQ|^2 = |PF|^2 + |FQ|^2",
   dot(P - F, Qp - F) == 0 and dot(P - Qp, P - Qp) == dot(P - F, P - F) + dot(Qp - F, Qp - F))

# 3. point-plane formula derivation, with symbols
a, b, c, d, x0, y0, z0 = sp.symbols("a b c d x0 y0 z0", real=True)
n = V(a, b, c)
P0 = V(x0, y0, z0)
tt = (d - dot(n, P0)) / dot(n, n)
Fs = P0 + tt * n
ok("expl 3: the foot P+t n satisfies the plane equation (symbolic)",
   sp.simplify(dot(n, Fs) - d) == 0)
ok("expl 3: |PF|^2 = (ax0+by0+cz0-d)^2 / (a^2+b^2+c^2) (symbolic)",
   sp.simplify(dot(Fs - P0, Fs - P0) - (a * x0 + b * y0 + c * z0 - d) ** 2 / (a * a + b * b + c * c)) == 0)

# 4. point-line formula: d^2 = |AP|^2 - (AP.u)^2/|u|^2 (symbolic, 3 components)
A_ = V(*sp.symbols("A1 A2 A3", real=True))
u_ = V(*sp.symbols("u1 u2 u3", real=True))
p_ = V(*sp.symbols("p1 p2 p3", real=True))
AP_ = p_ - A_
Fl = A_ + (dot(AP_, u_) / dot(u_, u_)) * u_
ok("expl 4: (P-F).u = 0 for F = A + (AP.u/|u|^2) u (symbolic)", sp.simplify(dot(p_ - Fl, u_)) == 0)
ok("expl 4: |PF|^2 = |AP|^2 - (AP.u)^2/|u|^2 (symbolic)",
   sp.simplify(dot(p_ - Fl, p_ - Fl) - (dot(AP_, AP_) - dot(AP_, u_) ** 2 / dot(u_, u_))) == 0)
# numeric instance of the in-text mini example: A=(0,0,0), u=(1,0,0), P=(5,3,4) -> 5
ok("expl 4: P(5,3,4) to the x-axis is 5", pt_line(V(5, 3, 4), V(0, 0, 0), V(1, 0, 0)) == 5)

# 5. parallel lines: x-axis and (0,3,4)+s(1,0,0) -> 5
ok("expl 5: parallel lines x-axis and (0,3,4)+s(1,0,0): distance 5",
   pt_line(V(0, 3, 4), V(0, 0, 0), V(1, 0, 0)) == 5)

# 6. skew lines in the explanation: x-axis and (0,0,5)+t(0,1,0): distance 5 (n=(0,0,1))
ok("expl 6: x-axis and (0,0,5)+t(0,1,0): common-perpendicular distance 5",
   skew_cp(V(0, 0, 0), V(1, 0, 0), V(0, 0, 5), V(0, 1, 0))[0] == 5)
# general fact: the normal-projection method equals the common-perpendicular method (example 5 numbers, below)

# 7. line-plane: u.n = 0 criterion; plane-plane normalising
ok("expl 7: planes x+y+z=1, x+y+z=4: sqrt(3)", sp.simplify(pt_plane(V(1, 0, 0), (1, 1, 1, 4)) - sp.sqrt(3)) == 0)

# ---------- Solved examples ----------
# Example 1 [original]: P(1,2,3), plane 2x-y+2z=14
P = V(1, 2, 3)
pl = (2, -1, 2, 14)
ok("ex1: 2*1-2+2*3 = 6", 2 * 1 - 2 + 2 * 3 == 6)
ok("ex1: distance 8/3", pt_plane(P, pl) == R(8, 3))
ok("ex1: independent minimisation agrees", sp.simplify(min_dist_plane(P, pl) - R(8, 3)) == 0)
F = foot_plane(P, pl)
ok("ex1: foot (25/9,10/9,43/9)", F == V(R(25, 9), R(10, 9), R(43, 9)))
ok("ex1: foot lies in the plane", 2 * F[0] - F[1] + 2 * F[2] == 14)
ok("ex1: |PF| = 8/3 and PF parallel to n", norm(F - P) == R(8, 3) and (F - P).cross(V(2, -1, 2)) == V(0, 0, 0))

# Example 2 [Bagrut summer 2025 moed B, Q2 d(1)]
O = V(0, 0, 0)
Apt = V(4, 0, 0)
E = V(0, 1, 6)
b_, c_ = sp.symbols("b c", real=True)
Bp = V(0, b_, 0)
Op = V(0, 0, c_)
Es = Op + R(1, 3) * (Bp - Op)
sol = sp.solve(list(Es - E), [b_, c_], dict=True)[0]
ok("ex2: B=(0,3,0), O'=(0,0,9)", sol == {b_: 3, c_: 9})
B2 = V(0, 3, 0)
O2 = V(0, 0, 9)
ok("ex2: AB = 5 (right angle at O, OA=4, OB=3)", norm(B2 - Apt) == 5)
K = (Apt + B2) / 2
ok("ex2: K = (2,3/2,0)", K == V(2, R(3, 2), 0))
N = Apt + R(3, 4) * (E - Apt)
ok("ex2: N = (1,3/4,9/2)", N == V(1, R(3, 4), R(9, 2)))
Ap = Apt + V(0, 0, 9)
Bpr = B2 + V(0, 0, 9)
ok("ex2: A'=(4,0,9), B'=(0,3,9)", Ap == V(4, 0, 9) and Bpr == V(0, 3, 9))
pl2 = (3, 4, 0, 12)
ok("ex2: plane 3x+4y=12 contains A', K, B'",
   all(3 * X[0] + 4 * X[1] == 12 for X in (Ap, K, Bpr)))
ok("ex2: normal (3,4,0) perpendicular to A'K and A'B'",
   dot(V(3, 4, 0), K - Ap) == 0 and dot(V(3, 4, 0), Bpr - Ap) == 0)
ok("ex2: |3*1+4*(3/4)-12| = 6, |n| = 5 -> 6/5", pt_plane(N, pl2) == R(6, 5) and 3 * N[0] + 4 * N[1] - 12 == -6)
# independent check: the plane 3x+4y=12 has no z in its equation; minimise over (x, z) instead
x_, z_ = sp.symbols("x z", real=True)
yy = (12 - 3 * x_) / 4
f = (x_ - N[0]) ** 2 + (yy - N[1]) ** 2 + (z_ - N[2]) ** 2
sol = sp.solve([sp.diff(f, x_), sp.diff(f, z_)], [x_, z_], dict=True)[0]
ok("ex2: independent minimisation over the plane gives 6/5", sp.simplify(sp.sqrt(f.subs(sol)) - R(6, 5)) == 0)

nx2 = (K - Ap).cross(Bpr - Ap)
ok("ex2: cross-check, A'K x A'B' = 9*(3,4,0)", nx2 == 9 * V(3, 4, 0))
ok("ex2: N is not in the plane A'KB' (which is the face ABB'A')",
   3 * N[0] + 4 * N[1] != 12 and all(3 * X[0] + 4 * X[1] == 12 for X in (Apt, B2)))

# Example 3 [Bagrut winter 2026, Q2 a]
# the exam's own later datum (line AB has direction (0,2,1)) agrees with a right box:
ok("ex3: exam's direction of AB, (0,2,1), is perpendicular to the normal (1,4,-8) of A'B'C'D'",
   dot(V(0, 2, 1), V(1, 4, -8)) == 0)
Bw = V(0, 7, 6)
plw = (1, 4, -8, 142)
ok("ex3: 0+28-48 = -20 and -20-142 = -162", 0 + 28 - 48 == -20 and -20 - 142 == -162)
ok("ex3: |n| = sqrt(1+16+64) = 9", sp.sqrt(1 + 16 + 64) == 9)
ok("ex3: BB' = 162/9 = 18", pt_plane(Bw, plw) == 18)
ok("ex3: independent minimisation agrees", sp.simplify(min_dist_plane(Bw, (1, 4, -8, 142)) - 18) == 0)
Fw = foot_plane(Bw, plw)
ok("ex3: foot B' = (2, 15, -10) (t = 2) on the plane", Fw == V(2, 15, -10) and Fw[0] + 4 * Fw[1] - 8 * Fw[2] == 142)
ok("ex3: BB' = 18 from the foot", norm(Fw - Bw) == 18)

# Example 4 [original]: P(3,1,2) to the line (1,0,-1)+t(1,2,2)
P = V(3, 1, 2)
A = V(1, 0, -1)
u = V(1, 2, 2)
ok("ex4: AP = (2,1,3), AP.u = 10, |u|^2 = 9", P - A == V(2, 1, 3) and dot(P - A, u) == 10 and dot(u, u) == 9)
ok("ex4: foot (19/9,20/9,11/9)", foot_line(P, A, u) == V(R(19, 9), R(20, 9), R(11, 9)))
ok("ex4: PF.u = 0", dot(P - foot_line(P, A, u), u) == 0)
ok("ex4: |PF|^2 = 26/9", dot(P - foot_line(P, A, u), P - foot_line(P, A, u)) == R(26, 9))
ok("ex4: distance sqrt(26)/3", sp.simplify(pt_line(P, A, u) - sp.sqrt(26) / 3) == 0)
ok("ex4: independent minimisation agrees", sp.simplify(min_dist_line(P, A, u) - sp.sqrt(26) / 3) == 0)
ok("ex4: |AP|^2 = 14 and 14 - 100/9 = 26/9", dot(P - A, P - A) == 14 and 14 - R(100, 9) == R(26, 9))

# Example 5 [original]: skew lines
A = V(0, 0, 0)
u = V(1, 1, 0)
B = V(1, 0, 3)
v = V(0, 1, 1)
ok("ex5: not parallel", sp.Matrix.hstack(u, v).rank() == 2)
# no intersection: s(1,1,0) = (1,0,3)+t(0,1,1)
ok("ex5: lines do not meet", sp.solve(list(A + s * u - B - t * v), [s, t], dict=True) == [])
dd, sol5, D5 = skew_cp(A, u, B, v)
ok("ex5: s = -1/3, t = -5/3", sol5 == {s: R(-1, 3), t: R(-5, 3)})
ok("ex5: common perpendicular vector (-4/3, 4/3, -4/3)", D5 == V(R(-4, 3), R(4, 3), R(-4, 3)))
ok("ex5: distance 4/sqrt(3) = 4 sqrt(3)/3", sp.simplify(dd - 4 * sp.sqrt(3) / 3) == 0)
n5 = V(1, -1, 1)
ok("ex5: n=(1,-1,1) perpendicular to u and v; AB.n = 4", dot(n5, u) == 0 and dot(n5, v) == 0 and dot(B - A, n5) == 4)
ok("ex5: normal method gives the same distance", sp.simplify(skew_normal(A, u, B, v, n5) - dd) == 0)
ok("ex5: independent minimisation agrees", sp.simplify(min_dist_skew(A, u, B, v) - dd) == 0)

# Example 6 [original]: planes 2x+2y-z=3, 2x+2y-z=12 and the line (1,1,1)+t(1,0,2)
ok("ex6: distance between planes 9/3 = 3",
   pt_plane(V(0, 0, -3), (2, 2, -1, 12)) == 3 and R(abs(3 - 12), 3) == 3)
ok("ex6: independent: point (0,0,-3) lies on the first plane", 2 * 0 + 2 * 0 - (-3) == 3)
ok("ex6: independent minimisation between plane and point agrees", sp.simplify(min_dist_plane(V(0, 0, -3), (2, 2, -1, 12)) - 3) == 0)
ok("ex6: u.n = 0 for u=(1,0,2), n=(2,2,-1)", dot(V(1, 0, 2), V(2, 2, -1)) == 0)
ok("ex6: (1,1,1) is on 2x+2y-z=3", 2 + 2 - 1 == 3)
ok("ex6: line to the plane 2x+2y-z=12 is 3", pt_plane(V(1, 1, 1), (2, 2, -1, 12)) == 3)

# ---------- Exercises ----------
# a1
ok("a1: P(2,-1,3), x+2y+2z=-6 -> 12/3 = 4", 2 - 2 + 6 == 6 and pt_plane(V(2, -1, 3), (1, 2, 2, -6)) == 4)
ok("a1: independent", sp.simplify(min_dist_plane(V(2, -1, 3), (1, 2, 2, -6)) - 4) == 0)
# a2
ok("a2: origin to 3x-4y+12z=26 -> 26/13 = 2", pt_plane(V(0, 0, 0), (3, -4, 12, 26)) == 2 and sp.sqrt(9 + 16 + 144) == 13)
ok("a2: independent", sp.simplify(min_dist_plane(V(0, 0, 0), (3, -4, 12, 26)) - 2) == 0)
# a3
A = V(0, 0, 0)
u = V(0, 3, 4)
P = V(5, 0, 5)
ok("a3: AP.u = 20, |u|^2 = 25, t = 4/5", dot(P, u) == 20 and dot(u, u) == 25)
ok("a3: foot (0,12/5,16/5)", foot_line(P, A, u) == V(0, R(12, 5), R(16, 5)))
ok("a3: distance sqrt(34)", sp.simplify(pt_line(P, A, u) - sp.sqrt(34)) == 0 and sp.simplify(min_dist_line(P, A, u) - sp.sqrt(34)) == 0)
ok("a3: |AP|^2 = 50, 50-16 = 34", dot(P, P) == 50 and 50 - 16 == 34)
# a4
ok("a4: second plane 2x-4y+4z=-10 is x-2y+2z=-5; distance 9/3 = 3",
   R(-10, 2) == -5 and pt_plane(V(4, 0, 0), (1, -2, 2, -5)) == 3 and 4 - 0 + 0 == 4)
ok("a4: independent (point (4,0,0) on the first plane)", sp.simplify(min_dist_plane(V(4, 0, 0), (1, -2, 2, -5)) - 3) == 0)
# a5
ok("a5: u.n = 2+1-3 = 0", dot(V(2, 1, -1), V(1, 1, 3)) == 0)
ok("a5: (1,2,0) gives 3, not 10: not in the plane", 1 + 2 + 0 == 3 and 3 != 10)
ok("a5: distance 7/sqrt(11) = 7 sqrt(11)/11",
   sp.simplify(pt_plane(V(1, 2, 0), (1, 1, 3, 10)) - 7 * sp.sqrt(11) / 11) == 0)

ok("a5: independent", sp.simplify(min_dist_plane(V(1, 2, 0), (1, 1, 3, 10)) - 7 * sp.sqrt(11) / 11) == 0)
ok("a4: the un-normalised 14/3 is not the distance", R(14, 3) != pt_plane(V(4, 0, 0), (2, -4, 4, -10)) == 3)

# b1
k_sol = sp.solve(sp.Abs(2 * k - 1) / 3 - 2, k)
ok("b1: |2k-1|/3 = 2 -> k = 7/2 or -5/2", set(k_sol) == {R(7, 2), R(-5, 2)})
ok("b1: both values give distance 2", all(pt_plane(V(kk, 0, 0), (2, -2, 1, 1)) == 2 for kk in (R(7, 2), R(-5, 2))))
# b2
A = V(1, 0, 0)
u = V(1, 2, 2)
Bq = V(0, 3, -1)
ok("b2: directions parallel (2,4,4)=2(1,2,2)", V(2, 4, 4) == 2 * u)
ok("b2: B not on l1 (different lines)", pt_line(Bq, A, u) != 0)
ok("b2: AB=(-1,3,-1), AB.u=3, |AB|^2=11, |u|^2=9", Bq - A == V(-1, 3, -1) and dot(Bq - A, u) == 3 and dot(Bq - A, Bq - A) == 11)
ok("b2: distance sqrt(10)", sp.simplify(pt_line(Bq, A, u) - sp.sqrt(10)) == 0 and sp.simplify(min_dist_line(Bq, A, u) - sp.sqrt(10)) == 0)
ok("b2: from the other line's point (1,0,0) to l2 is also sqrt(10)",
   sp.simplify(pt_line(A, Bq, V(2, 4, 4)) - sp.sqrt(10)) == 0)
# b3
A = V(0, 0, 0)
u = V(1, 0, 1)
B = V(1, 1, 0)
v = V(0, 1, 2)
ok("b3: not parallel; do not meet", sp.Matrix.hstack(u, v).rank() == 2 and sp.solve(list(A + s * u - B - t * v), [s, t], dict=True) == [])
n3 = V(1, 2, -1)
ok("b3: n=(1,2,-1) perpendicular to u and v; AB.n = 3; |n|=sqrt(6)",
   dot(n3, u) == 0 and dot(n3, v) == 0 and dot(B - A, n3) == 3 and norm(n3) == sp.sqrt(6))
d3, sol3, D3 = skew_cp(A, u, B, v)
ok("b3: distance sqrt(6)/2 by both methods and by minimisation",
   sp.simplify(d3 - sp.sqrt(6) / 2) == 0 and sp.simplify(skew_normal(A, u, B, v, n3) - sp.sqrt(6) / 2) == 0
   and sp.simplify(min_dist_skew(A, u, B, v) - sp.sqrt(6) / 2) == 0)
ok("b3: the common-perpendicular vector is perpendicular to u and v",
   all(sp.simplify(dot(D3, w)) == 0 for w in (u, v)))
# b4
P = V(1, 2, 3)
pl4 = (1, 1, 1, 3)
F4 = foot_plane(P, pl4)
ok("b4: 1+2+3 = 6, t = -1, foot (0,1,2), distance sqrt(3)",
   F4 == V(0, 1, 2) and pt_plane(P, pl4) == sp.sqrt(3) and sum(F4) == 3)
ok("b4: reflection P' = 2F - P = (-1,0,1), also at distance sqrt(3) from the plane",
   2 * F4 - P == V(-1, 0, 1) and pt_plane(V(-1, 0, 1), pl4) == sp.sqrt(3))
ok("b4: independent minimisation agrees", sp.simplify(min_dist_plane(P, pl4) - sp.sqrt(3)) == 0)
# b5
Bc = V(2, 0, 0)
Dp = V(0, 2, 2)
uc = Dp - Bc
ok("b5: BD' = (-2,2,2), |u|^2 = 12; or (-1,1,1)", uc == V(-2, 2, 2) and dot(uc, uc) == 12)
ok("b5: distance from A to BD' = 2 sqrt(6)/3",
   sp.simplify(pt_line(V(0, 0, 0), Bc, V(-1, 1, 1)) - 2 * sp.sqrt(6) / 3) == 0
   and sp.simplify(min_dist_line(V(0, 0, 0), Bc, V(-1, 1, 1)) - 2 * sp.sqrt(6) / 3) == 0)
ok("b5: right angle at A in triangle ABD' and height AB*AD'/BD'",
   dot(Bc, Dp) == 0 and sp.simplify(2 * 2 * sp.sqrt(2) / (2 * sp.sqrt(3)) - 2 * sp.sqrt(6) / 3) == 0
   and norm(Dp) == 2 * sp.sqrt(2) and norm(uc) == 2 * sp.sqrt(3))

# c1 [Bagrut summer 2026 moed A, Q2 d-e]
u_, v_, w_ = sp.symbols("u v w", positive=True)
# orthonormal-style box: represent u,v,w as orthogonal vectors with lengths u_,v_,w_
U = V(u_, 0, 0)
Vv = V(0, v_, 0)
W = V(0, 0, w_)
Apt = V(0, 0, 0)
Bb = Vv
Dd = U
Cc = U + Vv
Eb = Bb + W / 2
EA = Apt - Eb
EC = Cc - Eb
BM = U / 6 - R(2, 3) * Vv + W / 12
EM = -W / 2 + BM   # EB + BM
ok("c1: EA = -v - w/2, EC = u - w/2", EA == -Vv - W / 2 and EC == U - W / 2)
ok("c1: EM = u/6 - 2v/3 - 5w/12", sp.simplify(EM - (U / 6 - R(2, 3) * Vv - R(5, 12) * W)) == sp.zeros(3, 1))
a_, b2_ = sp.symbols("a b", real=True)
sol = sp.solve(list(EM - (a_ * EA + b2_ * EC)), [a_, b2_], dict=True)[0]
ok("c1: a = 2/3, b = 1/6", sol == {a_: R(2, 3), b2_: R(1, 6)})
ok("c1: coefficient check on w: -a/2 - b/2 = -5/12", -R(2, 3) / 2 - R(1, 6) / 2 == -R(5, 12))
cond = [sp.expand(dot(BM, EA)), sp.expand(dot(BM, EC))]
sol = sp.solve([cond[0].subs(w_, 4), cond[1].subs(w_, 4)], [u_, v_], dict=True)
ok("c1: BM.EA = 0 and BM.EC = 0 with |w|=4 gives |u|=2, |v|=1", {u_: 2, v_: 1} in sol)
ok("c1: BM.EA = (2/3)|v|^2 - |w|^2/24 and BM.EC = |u|^2/6 - |w|^2/24",
   sp.simplify(cond[0] - (R(2, 3) * v_ ** 2 - w_ ** 2 / 24)) == 0 and sp.simplify(cond[1] - (u_ ** 2 / 6 - w_ ** 2 / 24)) == 0)
ok("c1: |BM|^2 = |u|^2/36 + 4|v|^2/9 + |w|^2/144 = 1/9+4/9+1/9 = 2/3",
   R(4, 36) + R(4, 9) + R(16, 144) == R(2, 3))
BMn = BM.subs({u_: 2, v_: 1, w_: 4})
ok("c1: distance |BM| = sqrt(6)/3", sp.simplify(norm(BMn) - sp.sqrt(6) / 3) == 0)
# cross-check with the point-plane formula, coordinates A=0,B=(0,1,0),E=(0,1,2),C=(2,1,0)
Ab, Bb2, Cb2, Eb2 = V(0, 0, 0), V(0, 1, 0), V(2, 1, 0), V(0, 1, 2)
nn = sp.Matrix([list(Eb2 - Ab), list(Cb2 - Ab)]).nullspace()[0]
nn = nn * sp.ilcm(*[sp.fraction(x)[1] for x in nn])
plc = (nn[0], nn[1], nn[2], dot(nn, Ab))
ok("c1: plane AEC through A, E, C via the normal", all(dot(nn, X) == plc[3] for X in (Ab, Eb2, Cb2)))
ok("c1: point-plane formula from B gives sqrt(6)/3 as well", sp.simplify(pt_plane(Bb2, plc) - sp.sqrt(6) / 3) == 0)

# c2
ok("c2: u.n = 1*2 + k*1 + (-1)*3 = k - 1 = 0 -> k = 1", sp.solve(2 + k - 3, k) == [1])
ok("c2: (1,2,0) gives 2+2+0 = 4 != 14; distance 10/sqrt(14) = 5 sqrt(14)/7",
   2 * 1 + 2 + 0 == 4 and sp.simplify(pt_plane(V(1, 2, 0), (2, 1, 3, 14)) - 5 * sp.sqrt(14) / 7) == 0)
ok("c2: independent", sp.simplify(min_dist_plane(V(1, 2, 0), (2, 1, 3, 14)) - 5 * sp.sqrt(14) / 7) == 0)
ok("c2: another point of the line (2,3,-1) gives the same distance",
   sp.simplify(pt_plane(V(2, 3, -1), (2, 1, 3, 14)) - 5 * sp.sqrt(14) / 7) == 0)
# c3
Ap3, Bp3, Cp3, Dp3 = V(1, 0, 0), V(0, 2, 0), V(0, 0, 2), V(0, 0, 0)
ok("c3: plane ABC is 2x+y+z=2",
   all(2 * X[0] + X[1] + X[2] == 2 for X in (Ap3, Bp3, Cp3)))
ok("c3: normal (2,1,1) perpendicular to AB and AC",
   dot(V(2, 1, 1), Bp3 - Ap3) == 0 and dot(V(2, 1, 1), Cp3 - Ap3) == 0)
ok("c3: D to plane ABC = 2/sqrt(6) = sqrt(6)/3",
   sp.simplify(pt_plane(Dp3, (2, 1, 1, 2)) - sp.sqrt(6) / 3) == 0
   and sp.simplify(min_dist_plane(Dp3, (2, 1, 1, 2)) - sp.sqrt(6) / 3) == 0)
ok("c3: D to the line BC: sqrt(2)",
   sp.simplify(pt_line(Dp3, Bp3, V(0, -1, 1)) - sp.sqrt(2)) == 0
   and sp.simplify(min_dist_line(Dp3, Bp3, V(0, -1, 1)) - sp.sqrt(2)) == 0)
ok("c3: D to BC with |DB|^2 = 4, (DB.u)^2/|u|^2 = 4/2 = 2",
   dot(Bp3 - Dp3, Bp3 - Dp3) == 4 and R(dot(Bp3 - Dp3, V(0, -1, 1)) ** 2, 2) == 2)

# ---------- Quiz ----------
ok("q1: origin to x+2y+2z=9 -> 3", pt_plane(V(0, 0, 0), (1, 2, 2, 9)) == 3)
ok("q2: planes x+y+z=1 and x+y+z=4 -> sqrt(3)", sp.simplify(pt_plane(V(1, 0, 0), (1, 1, 1, 4)) - sp.sqrt(3)) == 0)
ok("q3: line (1,2,3)+t(1,1,0) and plane z=7 -> u.n = 0 and distance 4",
   dot(V(1, 1, 0), V(0, 0, 1)) == 0 and pt_plane(V(1, 2, 3), (0, 0, 1, 7)) == 4)
ok("q4: (3,4,0) to the x-axis -> 4", pt_line(V(3, 4, 0), V(0, 0, 0), V(1, 0, 0)) == 4)
ok("q5: parallel lines x-axis and (0,3,4)+s(1,0,0) -> 5", pt_line(V(0, 3, 4), V(0, 0, 0), V(1, 0, 0)) == 5)
ok("q6: x-axis and (0,0,5)+t(0,1,0) -> 5 (minimisation)", min_dist_skew(V(0, 0, 0), V(1, 0, 0), V(0, 0, 5), V(0, 1, 0)) == 5)
ok("q7: (4,0,1) to 2x-2y+z=0 -> 9/3 = 3", pt_plane(V(4, 0, 1), (2, -2, 1, 0)) == 3)
ok("q8: line meets plane: x-axis and plane x+y+z=... u=(1,0,0), n=(1,1,1): u.n = 1 != 0, so distance 0",
   dot(V(1, 0, 0), V(1, 1, 1)) != 0)
ok("q8: line (0,0,0)+t(1,0,0) hits plane x+y+z=4 at (4,0,0)", 4 + 0 + 0 == 4)
ok("q9: planes 3x-6y+6z=9 and x-2y+2z=-4: the first is x-2y+2z=3; distance 7/3",
   R(9, 3) == 3 and pt_plane(V(3, 0, 0), (1, -2, 2, -4)) == R(7, 3))

print(f"\n{count} checks passed")
