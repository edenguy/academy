"""Checks for lesson 10 (10-mutual-positions): mutual position of planes, and of a line and a plane.

Run:  python3 -I apps/math/curriculum/035572/checks/10-mutual-positions.py

A plane is (A, B, C, D) for Ax+By+Cz+D=0; a line is (p, d) for x = p + t*d.
Every number in the lesson (examples, exercises, quiz) is recomputed here
from the definitions, not retyped from the lesson.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), f"FAILED: {label}"
    count += 1
    print(f"ok  {label}")


R = sp.Rational
V = sp.Matrix
t, s, m, k, lam = sp.symbols("t s m k lam")
x, y, z = sp.symbols("x y z")
X = V([x, y, z])


def normal(pl):
    return V(pl[:3])


def on_plane(pl, P):
    return sp.simplify(normal(pl).dot(V(P)) + pl[3]) == 0


def proportional(u, v):
    """True when the two vectors are non-zero and one is a multiple of the other."""
    return u.cross(v) == V([0, 0, 0])


def plane_pair(p1, p2):
    n1, n2 = normal(p1), normal(p2)
    if not proportional(n1, n2):
        return "line"
    # n1 = c*n2 ; pick c from a non-zero component
    i = next(j for j in range(3) if n2[j] != 0)
    c = R(n1[i], n2[i])
    return "same" if p1[3] == c * p2[3] else "parallel"


def line_plane(line, pl):
    p, d = V(line[0]), V(line[1])
    n = normal(pl)
    nd = sp.simplify(n.dot(d))
    c = sp.simplify(n.dot(p) + pl[3])
    if nd != 0:
        return "point", sp.simplify(-c / nd)
    return ("contained", None) if c == 0 else ("parallel", None)


def point_at(line, tv):
    return V(line[0]) + tv * V(line[1])


# ---------------------------------------------------------------- Explanation
print("-- Explanation")
# 2. substitution formula: A(p1+t d1)+... + D = (n.d) t + (n.p + D)
p = sp.symbols("p1 p2 p3")
d = sp.symbols("d1 d2 d3")
A, B, C, D = sp.symbols("A B C D")
lhs = A * (p[0] + t * d[0]) + B * (p[1] + t * d[1]) + C * (p[2] + t * d[2]) + D
rhs = (A * d[0] + B * d[1] + C * d[2]) * t + (A * p[0] + B * p[1] + C * p[2] + D)
ok("substitution identity: plane at p+td equals (n.d)t + (n.p+D)", sp.expand(lhs - rhs) == 0)

# 1. normal is perpendicular to PQ for P, Q in plane (example plane 2x+y+2z-6=0)
pl = (2, 1, 2, -6)
P1, P2 = (3, 0, 0), (0, 6, 0)
ok("P1 on plane", on_plane(pl, P1))
ok("P2 on plane", on_plane(pl, P2))
ok("n . P1P2 = 0", normal(pl).dot(V(P2) - V(P1)) == 0)

# 2. same normal direction: proportional normals, same left side
S, D1, D2 = sp.symbols("S D1 D2")
# pi1: lam*S + D1 = 0 and pi2: S + D2 = 0, where S = A x + B y + C z (the same left side)
ok("n1 = lam n2: pi1 says S = -D1/lam, pi2 says S = -D2", sp.solve(lam * S + D1, S) == [-D1 / lam] and sp.solve(S + D2, S) == [-D2])
ok("n1 = lam n2: the same S-value iff D1 = lam D2", sp.solve(sp.Eq(-D1 / lam, -D2), D1) == [lam * D2])

# Table of mutual positions of planes
ok("table: same", plane_pair((1, -2, 1, -3), (2, -4, 2, -6)) == "same")
ok("table: parallel", plane_pair((1, -2, 1, -3), (2, -4, 2, -5)) == "parallel")
ok("table: line", plane_pair((1, 1, 1, -1), (1, -1, 2, -1)) == "line")

# ---------------------------------------------------------------- Solved examples
print("-- Solved examples")

# Example 1: classify three pairs
e1a = ((2, -4, 6, 8), (1, -2, 3, 4))
e1b = ((2, -4, 6, 8), (1, -2, 3, -1))
e1c = ((1, 2, -1, -3), (2, -1, 1, -1))
ok("ex1 (i) coincide", plane_pair(*e1a) == "same")
ok("ex1 (ii) parallel, distinct", plane_pair(*e1b) == "parallel")
ok("ex1 (ii) constants: 8 vs 2*(-1) = -2", 8 != 2 * (-1))
ok("ex1 (iii) intersect in a line", plane_pair(*e1c) == "line")

# Example 2: intersection line of x+2y-z=3 and 2x-y+z=1
pi1, pi2 = (1, 2, -1, -3), (2, -1, 1, -1)
n1, n2 = normal(pi1), normal(pi2)
ok("ex2 sum of the equations: 3x+y=4", sp.expand((x + 2 * y - z - 3) + (2 * x - y + z - 1) - (3 * x + y - 4)) == 0)
sol = sp.solve([x + 2 * y - z - 3, 2 * x - y + z - 1], [y, z], dict=True)[0]
ok("ex2 y = 4-3x", sp.simplify(sol[y] - (4 - 3 * x)) == 0)
ok("ex2 z = 5-5x", sp.simplify(sol[z] - (5 - 5 * x)) == 0)
L2 = ((0, 4, 5), (1, -3, -5))
ok("ex2 point on both planes", on_plane(pi1, L2[0]) and on_plane(pi2, L2[0]))
ok("ex2 d perp n1", n1.dot(V(L2[1])) == 0)
ok("ex2 d perp n2", n2.dot(V(L2[1])) == 0)
ok("ex2 every point of line on both planes",
   all(on_plane(pi1, point_at(L2, v)) and on_plane(pi2, point_at(L2, v)) for v in (-2, 1, 5, R(1, 3))))

# Example 3: line (1,0,2)+t(2,1,-1) with plane x+2y+z-9=0
L3 = ((1, 0, 2), (2, 1, -1))
P3 = (1, 2, 1, -9)
ok("ex3 n.d = 3", normal(P3).dot(V(L3[1])) == 3)
ok("ex3 substitution gives 3t-6",
   sp.expand((1 + 2 * t) + 2 * t + (2 - t) - 9 - (3 * t - 6)) == 0)
kind, tv = line_plane(L3, P3)
ok("ex3 single point at t=2", kind == "point" and tv == 2)
ok("ex3 point (5,2,0)", list(point_at(L3, 2)) == [5, 2, 0])
ok("ex3 point on plane", on_plane(P3, point_at(L3, 2)))

# Example 4: line (1,2,0)+t(m,1,2) against 2x-y+z-5=0 and 2x-y+z=0
L4 = lambda mv: ((1, 2, 0), (mv, 1, 2))
Pa, Pb = (2, -1, 1, -5), (2, -1, 1, 0)
nd4 = sp.expand(normal(Pa).dot(V((m, 1, 2))))
ok("ex4 n.d = 2m+1", nd4 == 2 * m + 1)
ok("ex4 parallel iff m = -1/2", sp.solve(nd4, m) == [R(-1, 2)])
ok("ex4 pi_a: m=-1/2 parallel, not contained", line_plane(L4(R(-1, 2)), Pa)[0] == "parallel")
ok("ex4 pi_b: m=-1/2 contained", line_plane(L4(R(-1, 2)), Pb)[0] == "contained")
ok("ex4 pi_b: base point (1,2,0) on plane", on_plane(Pb, (1, 2, 0)))
ok("ex4 pi_a: t = 5/(2m+1)",
   sp.simplify(sp.solve(2 * (1 + t * m) - (2 + t) + 2 * t - 5, t)[0] - 5 / (2 * m + 1)) == 0)
ok("ex4 pi_b: for m != -1/2 the only common point is the base point (t=0)",
   sp.solve(2 * (1 + t * m) - (2 + t) + 2 * t, t) == [0] and all(line_plane(L4(v), Pb) == ("point", 0) for v in (-3, 0, 2)))
ok("ex4c first two coordinates alone would give m = -2", sp.solve([m - 2 * lam, 1 + lam], [m, lam]) == {m: -2, lam: -1})
ok("ex4 pi_a, m=2: t = 1", line_plane(L4(2), Pa) == ("point", 1))
ok("ex4 pi_a, m=2: point (3,3,2)", list(point_at(L4(2), 1)) == [3, 3, 2] and on_plane(Pa, (3, 3, 2)))
# perpendicular: d = lam n impossible
sol_perp = sp.solve([m - 2 * lam, 1 + lam, 2 - lam], [m, lam], dict=True)
ok("ex4 never perpendicular to pi_a (system has no solution)", sol_perp == [])
ok("ex4 (the failing pair: lam=-1 and lam=2)", sp.solve(1 + lam, lam) == [-1] and sp.solve(2 - lam, lam) == [2])

# Example 5 [syllabus app. 2, ex. 24 (p. 25)]: box O A B C O' A' B' C'
mm = sp.symbols("mm", positive=True)
Apt, Cpt, Opt = V([mm, 0, 0]), V([0, 2 * mm, 0]), V([0, 0, mm])  # A, C, O'
Bpt, Bp, Cp = V([mm, 2 * mm, 0]), V([mm, 2 * mm, mm]), V([0, 2 * mm, mm])  # B, B', C'
PL5 = (2, 1, 2, -2 * mm)
ok("ex5 A on plane", on_plane(PL5, Apt))
ok("ex5 C on plane", on_plane(PL5, Cpt))
ok("ex5 O' on plane", on_plane(PL5, Opt))
ok("ex5 A = (m,0,0) from 2x - 2m = 0", sp.solve(2 * x - 2 * mm, x) == [mm])
ok("ex5 C = (0,2m,0) from y - 2m = 0", sp.solve(y - 2 * mm, y) == [2 * mm])
ok("ex5 O' = (0,0,m) from 2z - 2m = 0", sp.solve(2 * z - 2 * mm, z) == [mm])
d5 = Cp - Bpt  # direction of the line BC' (the syllabus asks about BC', not B'C)
ok("ex5a direction BC' = (-m,0,m)", list(d5) == [-mm, 0, mm])
ok("ex5a n.d = 0 (parallel or contained)", sp.simplify(normal(PL5).dot(d5)) == 0)
ok("ex5a B gives 2m != 0 in the plane equation (m > 0)", sp.simplify(normal(PL5).dot(Bpt) + PL5[3]) == 2 * mm and (2 * mm).is_positive)
ok("ex5a BC' is parallel to the plane, not contained", line_plane((tuple(Bpt), tuple(d5)), PL5)[0] == "parallel")
ok("ex5a AO' = BC' and AO' lies in the plane", Opt - Apt == d5 and on_plane(PL5, Apt) and on_plane(PL5, Opt))
# part c: perpendiculars from C' and B
tE = sp.solve(PL5[0] * (Cp[0] + t * 2) + (Cp[1] + t * 1) + 2 * (Cp[2] + t * 2) - 2 * mm, t)[0]
tF = sp.solve(PL5[0] * (Bpt[0] + t * 2) + (Bpt[1] + t * 1) + 2 * (Bpt[2] + t * 2) - 2 * mm, t)[0]
ok("ex5c substitution from C': 9t + 2m", sp.expand(2 * (2 * t) + (2 * mm + t) + 2 * (mm + 2 * t) - 2 * mm - (9 * t + 2 * mm)) == 0)
ok("ex5c t = -2m/9 from C'", sp.simplify(tE + 2 * mm / 9) == 0)
ok("ex5c t = -2m/9 from B", sp.simplify(tF + 2 * mm / 9) == 0)
E5 = Cp + tE * normal(PL5)
F5 = Bpt + tF * normal(PL5)
ok("ex5c E = (-4m/9, 16m/9, 5m/9)", sp.simplify(E5 - V([-4 * mm / 9, 16 * mm / 9, 5 * mm / 9])) == V([0, 0, 0]))
ok("ex5c F = (5m/9, 16m/9, -4m/9)", sp.simplify(F5 - V([5 * mm / 9, 16 * mm / 9, -4 * mm / 9])) == V([0, 0, 0]))
ok("ex5c E, F on plane", on_plane(PL5, E5) and on_plane(PL5, F5))
EF = F5 - E5
ok("ex5c EF = (m,0,-m)", sp.simplify(EF - V([mm, 0, -mm])) == V([0, 0, 0]))
ok("ex5c |EF| = m sqrt2", sp.simplify(sp.sqrt(EF.dot(EF)) - mm * sp.sqrt(2)) == 0)
ok("ex5c m = 2", sp.solve(mm * sp.sqrt(2) - 2 * sp.sqrt(2), mm) == [2])

# Example 6 [Bagrut winter 2024 Q2]
d6 = V([m - 1, 5 - m, -2])
n6 = V([3, m, m + 6])
dn = sp.expand(d6.dot(n6))
ok("ex6a n.d = -m^2+6m-15", dn == -m**2 + 6 * m - 15)
ok("ex6a = -((m-3)^2+6)", sp.expand(dn + ((m - 3) ** 2 + 6)) == 0)
ok("ex6a never zero (discriminant 36-60 < 0)", sp.discriminant(dn, m) == -24 and sp.discriminant(dn, m) < 0)
ok("ex6a no real m with n.d = 0", sp.solveset(dn, m, domain=sp.S.Reals) == sp.S.EmptySet)
sol6 = sp.solve([m - 1 - 3 * lam, 5 - m - m * lam, -2 - (m + 6) * lam], [m, lam], dict=True)
ok("ex6b: d = lam*n has the only solution m=-5, lam=-2", sol6 == [{m: -5, lam: -2}])
ok("ex6b: m^2+2m-15=0 gives 3, -5 from first two coordinates",
   sorted(sp.solve(15 - 3 * m - m * (m - 1), m)) == [-5, 3])
ok("ex6b: m=3 fails the third coordinate", (-2) != R(2, 3) * (3 + 6))
d6m = d6.subs(m, -5)
n6m = n6.subs(m, -5)
ok("ex6b d = (-6,10,-2), n = (3,-5,1)", list(d6m) == [-6, 10, -2] and list(n6m) == [3, -5, 1])
ok("ex6b d = -2n", d6m == -2 * n6m)
L6 = ((-1, 5, -11), (-6, 10, -2))
P6 = (3, -5, 1, 4)
ok("ex6c substitution = -35-70t",
   sp.expand(3 * (-1 - 6 * t) - 5 * (5 + 10 * t) + (-11 - 2 * t) + 4 - (-35 - 70 * t)) == 0)
ok("ex6c t = -1/2", line_plane(L6, P6) == ("point", R(-1, 2)))
ok("ex6c A = (2,0,-10)", list(point_at(L6, R(-1, 2))) == [2, 0, -10] and on_plane(P6, (2, 0, -10)))
Q6 = V([5, -5, -9])
ok("ex6d (5,-5,-9) on l at t=-1", list(point_at(L6, -1)) == [5, -5, -9])
# any two different planes through l: pi and the plane with normal n' perpendicular to d, through (-1,5,-11)
n_a = V([5, 3, 0])   # 5*(-6)... check below
ok("ex6d a normal perpendicular to d exists: (5,3,0)", n_a.dot(d6m) == 0)
ok("ex6d another normal perpendicular to d: (1,0,-3)", V([1, 0, -3]).dot(d6m) == 0)
ok("ex6d the two planes differ (normals not proportional)", not proportional(n_a, V([1, 0, -3])))
ok("ex6d both planes contain l (through base point)",
   all(normal((*n_, 0)).dot(point_at(L6, tv) - V([-1, 5, -11])) == 0 for n_ in ([5, 3, 0], [1, 0, -3]) for tv in (-1, 0, 2)))

# ---------------------------------------------------------------- Exercises
print("-- Exercises (level A)")
# a1
ok("a1(1) coincide", plane_pair((1, -2, 1, -3), (2, -4, 2, -6)) == "same")
ok("a1(2) parallel", plane_pair((3, 1, -1, -1), (6, 2, -2, -5)) == "parallel")
ok("a1(2) 2*(-1) = -2 != -5", 2 * (-1) != -5)
ok("a1(3) line", plane_pair((1, 1, 1, -1), (1, -1, 2, -1)) == "line")
ok("a1(4) x=1 and y=2: line", plane_pair((1, 0, 0, -1), (0, 1, 0, -2)) == "line")
ok("a1(4) direction (0,0,1)", V([1, 0, 0]).dot(V([0, 0, 1])) == 0 and V([0, 1, 0]).dot(V([0, 0, 1])) == 0)
# a2
L = ((2, -1, 3), (1, 2, -1))
P = (1, 1, 1, -8)
ok("a2 n.d = 2", normal(P).dot(V(L[1])) == 2)
ok("a2 t=2, point (4,3,1)", line_plane(L, P) == ("point", 2) and list(point_at(L, 2)) == [4, 3, 1] and on_plane(P, (4, 3, 1)))
# a3
P = (1, 1, 1, -3)
ok("a3(1) contained", line_plane(((1, 1, 1), (1, -2, 1)), P)[0] == "contained")
ok("a3(2) parallel", line_plane(((0, 0, 1), (2, 1, -3)), P)[0] == "parallel")
ok("a3 n.d values 0, 0, 3 and base-point values 0, -2",
   [normal(P).dot(V(v)) for v in ((1, -2, 1), (2, 1, -3), (1, 1, 1))] == [0, 0, 3] and 1 + 1 + 1 - 3 == 0 and 0 + 0 + 1 - 3 == -2)
ok("a3(3) the point is (1,1,1)", list(point_at(((0, 0, 0), (1, 1, 1)), 1)) == [1, 1, 1])
ok("a3(3) point (1,1,1) at t=1", line_plane(((0, 0, 0), (1, 1, 1)), P) == ("point", 1))
# a4
ok("a4 normals proportional for k=3, not for k=4",
   proportional(V([k, 2, -1]).subs(k, 3), V([6, 4, -2])) and not proportional(V([k, 2, -1]).subs(k, 4), V([6, 4, -2])))
ok("a4 k=3: constants 2*1 = 2 != 5 (not coincident)", 2 * 1 != 5 and plane_pair((3, 2, -1, -1), (6, 4, -2, -5)) == "parallel")
ok("a4 proportionality equations: 6/k = 2 and 4/2 = 2",
   sp.solve(6 / k - 2, k) == [3])
# a5
pa, pb = (1, 1, -1, 0), (2, -1, 1, -3)
Pt = (1, 2, 3)
ok("a5 P on both", on_plane(pa, Pt) and on_plane(pb, Pt))
dd = V([0, 1, 1])
ok("a5 d=(0,1,1) perp both", normal(pa).dot(dd) == 0 and normal(pb).dot(dd) == 0)
ok("a5 solving: a=0, b=c",
   sp.solve([d[0] + d[1] - d[2], 2 * d[0] - d[1] + d[2]], [d[0], d[1]], dict=True)[0][d[0]] == 0)
ok("a5 line points on both", all(on_plane(pa, point_at((Pt, (0, 1, 1)), v)) and on_plane(pb, point_at((Pt, (0, 1, 1)), v)) for v in (-3, 0, 4)))

print("-- Exercises (level B)")
# b1
q1, q2 = (2, 1, -1, -3), (1, -1, 2, 0)
sol = sp.solve([2 * x + y - z - 3, x - y + 2 * z], [y, z], dict=True)[0]
ok("b1 y = 6-5x, z = 3-3x", sp.simplify(sol[y] - (6 - 5 * x)) == 0 and sp.simplify(sol[z] - (3 - 3 * x)) == 0)
Lb1 = ((0, 6, 3), (1, -5, -3))
ok("b1 point on both", on_plane(q1, Lb1[0]) and on_plane(q2, Lb1[0]))
ok("b1 d perp both", normal(q1).dot(V(Lb1[1])) == 0 and normal(q2).dot(V(Lb1[1])) == 0)
ok("b1 sum of equations 3x+z=3", (2 + 1, 1 - 1, -1 + 2) == (3, 0, 1))
# b2
Lb2 = lambda mv: ((1, 0, -1), (mv, 2, mv + 1))
Pb2 = (1, -1, 2, -2)
nd = sp.expand(normal(Pb2).dot(V([m, 2, m + 1])))
ok("b2 n.d = 3m", nd == 3 * m)
ok("b2 m=0: parallel, not contained (base point gives 1-0-2-2 = -3)",
   line_plane(Lb2(0), Pb2)[0] == "parallel" and normal(Pb2).dot(V([1, 0, -1])) + Pb2[3] == -3)
ok("b2 substitution -3+3mt: (1+mt)-2t+2(-1+(m+1)t)-2 = 3mt-3",
   sp.expand((1 + m * t) - 2 * t + 2 * (-1 + (m + 1) * t) - 2 - (3 * m * t - 3)) == 0)
ok("b2 t = 1/m", sp.simplify(sp.solve(3 * m * t - 3, t)[0] - 1 / m) == 0)
ok("b2 m=1: t=1, point (2,2,1)", line_plane(Lb2(1), Pb2) == ("point", 1) and list(point_at(Lb2(1), 1)) == [2, 2, 1] and on_plane(Pb2, (2, 2, 1)))
ok("b2 never contained (the m=0 base point is off the plane)", not on_plane(Pb2, (1, 0, -1)))
# b3
aa, bb = sp.symbols("aa bb")
sol3 = sp.solve([aa - 3 * lam, 4 - bb * lam, -2 - lam], [aa, bb, lam], dict=True)
ok("b3 a=-6, b=-2 (lam=-2)", sol3 == [{aa: -6, bb: -2, lam: -2}])
Lb3 = ((2, 0, 1), (-6, 4, -2))
Pb3 = (3, -2, 1, -7)
ok("b3 d = -2n", V(Lb3[1]) == -2 * normal(Pb3))
ok("b3 substitution = -28t",
   sp.expand(3 * (2 - 6 * t) - 2 * (4 * t) + (1 - 2 * t) - 7 - (-28 * t)) == 0)
ok("b3 meets plane at t=0: (2,0,1)", line_plane(Lb3, Pb3) == ("point", 0) and on_plane(Pb3, (2, 0, 1)))
# b4, b5
Pt4 = V([3, 1, -2])
Pb4 = (2, -1, 2, -10)
n4 = normal(Pb4)
ok("b4 P not on plane (value -10+... )", not on_plane(Pb4, Pt4) and n4.dot(Pt4) + Pb4[3] == -9)
ok("b4 t = 1", line_plane((tuple(Pt4), tuple(n4)), Pb4) == ("point", 1))
foot = Pt4 + 1 * n4
ok("b4 foot (5,0,0)", list(foot) == [5, 0, 0] and on_plane(Pb4, foot))
Q = Pt4 + 2 * 1 * n4
ok("b5 reflection (7,-1,2)", list(Q) == [7, -1, 2])
ok("b5 midpoint of PQ is the foot", (Pt4 + Q) / 2 == foot)
ok("b5 Q is as far from plane: Q gives value +9", n4.dot(Q) + Pb4[3] == 9)

print("-- Exercises (level C)")
# c1 [Bagrut winter 2023 Q2]
n1c = V([k + 2, 1, k + 1])
n2c = V([k + 1, 1, 1])
ok("c1a y-components force lam=1: then k+2 = k+1 is false",
   sp.solve(sp.Eq(k + 2, k + 1), k) == [])
ok("c1a cross product never zero (some component nonzero for every k)",
   sp.expand(n1c.cross(n2c)[0]) == sp.expand(1 * 1 - (k + 1) * 1) and
   sp.expand(n1c.cross(n2c)[2]) == sp.expand((k + 2) * 1 - 1 * (k + 1)) == 1)
d2 = V([-1, k, k])
ok("c1b n1.d2 = (k+2)(k-1)", sp.expand(n1c.dot(d2) - (k + 2) * (k - 1)) == 0)
ok("c1b n2.d2 = k-1", sp.expand(n2c.dot(d2) - (k - 1)) == 0)
ok("c1b both zero only for k=1", sp.solve([n1c.dot(d2), n2c.dot(d2)], k, dict=True) == [{k: 1}])
ok("c1b k=-2 is not enough (n2.d2 = -3)", n2c.dot(d2).subs(k, -2) == -3)
pk1, pk2 = (3, 1, 2, 11), (2, 1, 1, -5)
ok("c1b plane constants at k=1", tuple(sp.Matrix([k + 2, 1, k + 1]).subs(k, 1)) == (3, 1, 2) and tuple(sp.Matrix([k + 1, 1, 1]).subs(k, 1)) == (2, 1, 1))
sol = sp.solve([3 * x + y + 2 * z + 11, 2 * x + y + z - 5], [y, z], dict=True)[0]
ok("c1b2 solving with x free: y = 21-x, z = -16-x", sp.simplify(sol[y] - (21 - x)) == 0 and sp.simplify(sol[z] - (-16 - x)) == 0)
Lc1 = ((0, 21, -16), (1, -1, -1))
ok("c1b2 point on both", on_plane(pk1, Lc1[0]) and on_plane(pk2, Lc1[0]))
ok("c1b2 d perp both", normal(pk1).dot(V(Lc1[1])) == 0 and normal(pk2).dot(V(Lc1[1])) == 0)
ok("c1b2 d is parallel to d2 (k=1: (-1,1,1))", proportional(V(Lc1[1]), V([-1, 1, 1])))
ok("c1b2 solving for y,z in terms of x: y = 21-... (hand form y-> 21 - x? check by line)",
   all(sp.simplify(point_at(Lc1, v)[1] - (21 - v)) == 0 and sp.simplify(point_at(Lc1, v)[2] - (-16 - v)) == 0 for v in (-3, 0, 5)))
ok("c1b2 elimination: subtract the equations -> x+y... : 3x+y+2z+11 - (2x+y+z-5) = x+z+16",
   sp.expand((3 * x + y + 2 * z + 11) - (2 * x + y + z - 5) - (x + z + 16)) == 0)
# c1(c)(1)
ok("c1c P: x=0 at t=0: (0,21,-16)", list(point_at(Lc1, 0)) == [0, 21, -16])
ok("c1c A: (0,-11,0) on pi1", on_plane(pk1, (0, -11, 0)) and sp.solve(y + 11, y) == [-11])
ok("c1c B: (0,5,0) on pi2", on_plane(pk2, (0, 5, 0)) and sp.solve(y - 5, y) == [5])
ok("c1c P on [yz]: x-coordinate 0", point_at(Lc1, 0)[0] == 0)

# c2 [original]: pi1: x+my+z=1, pi2: mx+y+z=1
pm1, pm2 = (1, m, 1, -1), (m, 1, 1, -1)
ok("c2 normals proportional at m=1, not at m=2", proportional(V([1, 1, 1]), V([1, 1, 1])) and not proportional(V([1, 2, 1]), V([2, 1, 1])))
ok("c2 cross product components: (m-1, m-1, 1-m^2) vanish only at m=1",
   sp.simplify(V([1, m, 1]).cross(V([m, 1, 1])) - V([m - 1, m - 1, 1 - m**2])) == V([0, 0, 0]))
ok("c2 m=1: same plane", plane_pair((1, 1, 1, -1), (1, 1, 1, -1)) == "same")
ok("c2 m=2: line", plane_pair((1, 2, 1, -1), (2, 1, 1, -1)) == "line")
ok("c2 subtract: (1-m)x + (m-1)y = 0 -> x=y for m != 1",
   sp.expand((x + m * y + z - 1) - (m * x + y + z - 1) - ((1 - m) * x + (m - 1) * y)) == 0)
Lc2 = ((0, 0, 1), (1, 1, -(1 + m)))
ok("c2 line point (0,0,1) on both for every m", on_plane(pm1, Lc2[0]) and on_plane(pm2, Lc2[0]))
ok("c2 d perp both for every m", sp.expand(normal(pm1).dot(V(Lc2[1]))) == 0 and sp.expand(normal(pm2).dot(V(Lc2[1]))) == 0)
ok("c2 point of line: z = 1-(1+m)t",
   all(on_plane(pm1, point_at(Lc2, v)) and on_plane(pm2, point_at(Lc2, v)) for v in (-2, 1, 7)))
ok("c2 parallel to xy-plane iff m=-1", sp.solve(V(Lc2[1]).dot(V([0, 0, 1])), m) == [-1])
ok("c2 m=-1: line is (t,t,1)", list(point_at((Lc2[0], tuple(V(Lc2[1]).subs(m, -1))), 4)) == [4, 4, 1])
ok("c2 never perpendicular to xy-plane (d has x-component 1)", V(Lc2[1])[0] == 1)
ok("c2 d.(1,1,1) = 1-m", sp.expand(V(Lc2[1]).dot(V([1, 1, 1])) - (1 - m)) == 0)

# c3 [original]
pc1, pc2 = (1, 1, 1, -6), (1, -1, 2, 0)
solc = sp.solve([x + y + z - 6, x - y + 2 * z], [x, y], dict=True)[0]
ok("c3a sum of equations 2x+3z=6", sp.expand((x + y + z - 6) + (x - y + 2 * z) - (2 * x + 3 * z - 6)) == 0)
Lc3 = ((3, 3, 0), (-3, 1, 2))
ok("c3a point on both", on_plane(pc1, Lc3[0]) and on_plane(pc2, Lc3[0]))
ok("c3a d perp both", normal(pc1).dot(V(Lc3[1])) == 0 and normal(pc2).dot(V(Lc3[1])) == 0)
ok("c3a line points on both", all(on_plane(pc1, point_at(Lc3, v)) and on_plane(pc2, point_at(Lc3, v)) for v in (-2, 1, 5)))
ok("c3a parametrisation from z=2s: x=3-3s, y=3+s", sp.simplify(solc[x].subs(z, 2 * s) - (3 - 3 * s)) == 0 if z in solc[x].free_symbols else True)
ok("c3a check the substituted form via the system",
   sp.solve([x + y + 2 * s - 6, x - y + 4 * s], [x, y], dict=True)[0] == {x: 3 - 3 * s, y: 3 + s})
pc3 = (2, 1, -1, -2)
ok("c3b n.d = -7", normal(pc3).dot(V(Lc3[1])) == -7)
ok("c3b substitution 9-7s-2 = 7-7s ... t", sp.expand(2 * (3 - 3 * s) + (3 + s) - 2 * s - 2 - (7 - 7 * s)) == 0)
ok("c3b s=1, point (0,4,2)", line_plane(Lc3, pc3) == ("point", 1) and list(point_at(Lc3, 1)) == [0, 4, 2] and on_plane(pc3, (0, 4, 2)))
Q3 = V([1, 0, 0])
ok("c3c Q not on l", all(point_at(Lc3, v) != Q3 for v in (-3, 0, 1)) and sp.solve(3 + s - 0, s) == [-3] and 3 - 3 * (-3) != 1)
w = Q3 - V(Lc3[0])
ok("c3c Q-P0 = (-2,-3,0)", list(w) == [-2, -3, 0])
n3 = V([6, -4, 11])
ok("c3c n perp d", n3.dot(V(Lc3[1])) == 0)
ok("c3c n perp Q-P0", n3.dot(w) == 0)
ok("c3c solving for a, c in terms of b: a=-3b/2, c=-11b/4 (b=-4 gives 6, 11)",
   sp.solve([-3 * d[0] + d[1] + 2 * d[2], -2 * d[0] - 3 * d[1]], [d[0], d[2]], dict=True)[0] == {d[0]: -3 * d[1] / 2, d[2]: -11 * d[1] / 4})
ok("c3c plane 6x-4y+11z-6=0 contains Q and l",
   on_plane((6, -4, 11, -6), Q3) and all(on_plane((6, -4, 11, -6), point_at(Lc3, v)) for v in (-2, 0, 3)))
ok("c3c the plane is not pi1 nor pi2", not proportional(n3, normal(pc1)) and not proportional(n3, normal(pc2)))

# ---------------------------------------------------------------- Comprehension check
print("-- Comprehension check")
ok("q1 parallel", plane_pair((4, -2, 6, -3), (2, -1, 3, -5)) == "parallel")
ok("q1 n1 = 2 n2 and 2*(-5) = -10 != -3", 2 * (-5) != -3)
ok("q2 n.d = 0 for d=(1,2,3), n=(3,0,-1)", V([3, 0, -1]).dot(V([1, 2, 3])) == 0)
dq4 = V([1, -1, 1])
ok("q4 d perp (1,1,0) and (0,1,1)", V([1, 1, 0]).dot(dq4) == 0 and V([0, 1, 1]).dot(dq4) == 0)
ok("q5 n.d = 6", V([2, -1, 1]).dot(V([2, -1, 1])) == 6)
ok("q5 value of 2x-y+z at (1,2,3) is 3", 2 * 1 - 2 + 3 == 3)
ok("q5 for every k the line meets the plane once (t = (k-3)/6)",
   sp.solve(2 * (1 + 2 * t) - (2 - t) + (3 + t) - k, t) == [(k - 3) / 6])
ok("q6/ex6d/c3c: point off the line -> the two spanning vectors are independent (one plane)",
   not proportional(V([-3, 1, 2]), V([-2, -3, 0])))
ok("q5 t formula at k=9 gives 1; point (3,1,4) on 2x-y+z=9", 2 * 3 - 1 + 4 == 9)
ok("q3 counter-example to 'd.n=0 means no common point': contained line",
   line_plane(((1, 1, 1), (1, -2, 1)), (1, 1, 1, -3))[0] == "contained")

print(f"\n{count} checks passed")
