"""Checks for lesson 11 (11-space-angles.md). Run: python3 -I 11-space-angles.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Angles are computed in degrees with sympy (exact where possible) and compared to the rounded values in the text.
"""
import sympy as sp

R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def V(*c):
    return sp.Matrix(c)


def dot(p, q):
    return (p.T * q)[0]


def norm(p):
    return sp.sqrt(dot(p, p))


def deg(x):
    return float(sp.N(x * 180 / sp.pi, 12))


def near(x, y, tol=0.051):
    return abs(float(x) - float(y)) < tol


def line_angle(d1, d2):
    """Angle between lines in degrees, from direction vectors."""
    return deg(sp.acos(sp.Abs(dot(d1, d2)) / (norm(d1) * norm(d2))))


def line_plane_angle(d, n):
    return deg(sp.asin(sp.Abs(dot(d, n)) / (norm(d) * norm(n))))


def plane_angle(n1, n2):
    return deg(sp.acos(sp.Abs(dot(n1, n2)) / (norm(n1) * norm(n2))))


def lines_meet(p1, d1, p2, d2):
    t, s = sp.symbols("t s")
    sol = sp.solve(list(p1 + t * d1 - p2 - s * d2), [t, s], dict=True)
    return bool(sol)


# ---------- Explanation ----------
# line-plane: sin(theta) = |d.n|/(|d||n|) equals the projection definition (cos of angle between d and its projection)
d, n = V(1, 2, 2), V(2, 3, 6)
n_hat = n / norm(n)
d_perp = dot(d, n_hat) * n_hat
d_proj = d - d_perp
cos_proj = dot(d, d_proj) / (norm(d) * norm(d_proj))
ok("expl line-plane: projection definition = asin formula", near(deg(sp.acos(cos_proj)), line_plane_angle(d, n), 1e-6))
ok("expl line-plane: |d_perp| = |d| sin(theta)", sp.simplify(norm(d_perp) - norm(d) * sp.Abs(dot(d, n)) / (norm(d) * norm(n))) == 0)
# the angle with the projection is the smallest angle with any line of the plane
import itertools
best = min(
    line_angle(d, e)
    for e in [V(a, b, c) for a, b, c in itertools.product(range(-6, 7), repeat=3)
              if (a, b, c) != (0, 0, 0) and dot(V(a, b, c), n) == 0]
)
ok("expl smallest angle with lines of the plane is the line-plane angle", best >= line_plane_angle(d, n) - 1e-9)
# two planes: sign of the normal does not matter
ok("expl planes: -n gives the same angle", near(plane_angle(V(1, 2, 2), V(2, -1, 2)), plane_angle(V(1, 2, 2), -V(2, -1, 2)), 1e-9))
ok("expl lines: -d gives the same angle", near(line_angle(V(1, 2, 2), V(2, -1, 2)), line_angle(V(1, 2, 2), -V(2, -1, 2)), 1e-9))
# right triangle: sin(theta) = QH/PQ with Q=(0,0,3) above plane z=0 and P=(4,0,0)
Pp, Q = V(4, 0, 0), V(0, 0, 3)
ok("expl right triangle QPH: sin = 3/5", R(3, 5) == sp.Abs(dot(Q - Pp, V(0, 0, 1))) / norm(Q - Pp))

# ---------- Solved examples ----------
# Ex 1: two lines
p1, d1 = V(1, 0, 0), V(1, 2, 2)
p2, d2 = V(0, 3, 1), V(2, -1, 2)
ok("ex1 d1.d2 = 4", dot(d1, d2) == 4)
ok("ex1 |d1| = |d2| = 3", norm(d1) == 3 and norm(d2) == 3)
ok("ex1 cos = 4/9", sp.Abs(dot(d1, d2)) / (norm(d1) * norm(d2)) == R(4, 9))
ok("ex1 angle ~ 63.6", near(line_angle(d1, d2), 63.6, 0.06))
ok("ex1 the lines are skew (do not meet, not parallel)", (not lines_meet(p1, d1, p2, d2)) and d1.cross(d2) != sp.zeros(3, 1))
ok("ex1 reversed direction: dot = -4, same angle", dot(d1, -d2) == -4 and near(line_angle(d1, -d2), line_angle(d1, d2), 1e-9))
ok("ex1 arccos(-4/9) ~ 116.4", near(deg(sp.acos(R(-4, 9))), 116.4, 0.06))

_t, _s = sp.symbols("_t _s")
_sol = sp.solve([sp.Eq(1 + _t, 2 * _s), sp.Eq(2 * _t, 3 - _s)], [_t, _s])
ok("ex1 first two equations give s=1, t=1; third gives 2 vs 3", _sol == {_t: 1, _s: 1} and 2 * 1 != 1 + 2 * 1)

# Ex 2: line and plane by equations
d, n = V(1, 2, 2), V(2, 3, 6)
ok("ex2 d.n = 20", dot(d, n) == 20)
ok("ex2 |d| = 3, |n| = 7", norm(d) == 3 and norm(n) == 7)
ok("ex2 sin = 20/21", sp.Abs(dot(d, n)) / (norm(d) * norm(n)) == R(20, 21))
ok("ex2 angle ~ 72.2", near(line_plane_angle(d, n), 72.2, 0.06))
ok("ex2 wrong cos formula would give 17.8 (the complement)", near(deg(sp.acos(R(20, 21))), 17.8, 0.06))

# Ex 3: cube diagonal and the base
a = sp.symbols("a", positive=True)
A, B, C, D = V(0, 0, 0), V(a, 0, 0), V(a, a, 0), V(0, a, 0)
Ap, Cp = V(0, 0, a), V(a, a, a)
ok("ex3 AC = a*sqrt2", sp.simplify(norm(C - A) - a * sp.sqrt(2)) == 0)
ok("ex3 AC' = a*sqrt3", sp.simplify(norm(Cp - A) - a * sp.sqrt(3)) == 0)
ok("ex3 sin = CC'/AC' = 1/sqrt3", sp.simplify(a / norm(Cp - A) - 1 / sp.sqrt(3)) == 0)
ok("ex3 tan = CC'/AC = 1/sqrt2", sp.simplify(a / norm(C - A) - 1 / sp.sqrt(2)) == 0)
ok("ex3 angle ~ 35.3", near(deg(sp.asin(1 / sp.sqrt(3))), 35.3, 0.06))
ok("ex3 vector method agrees", near(line_plane_angle(V(1, 1, 1), V(0, 0, 1)), deg(sp.asin(1 / sp.sqrt(3))), 1e-9))
ok("ex3 tan and sin agree", near(deg(sp.atan(1 / sp.sqrt(2))), deg(sp.asin(1 / sp.sqrt(3))), 1e-9))

# Ex 4: planes in the cube, plane ABC'D' and the base
Dp = V(0, a, a)
ok("ex4 AD' is perpendicular to AB", dot(Dp - A, B - A) == 0)
ok("ex4 AD is perpendicular to AB", dot(D - A, B - A) == 0)
ok("ex4 tan(D'AD) = 1 so 45 degrees", deg(sp.atan(a / a)) == 45.0)
nn = (B - A).cross(Dp - A)
ok("ex4 normal of ABC'D' is parallel to (0,1,-1)", nn.cross(V(0, 1, -1)) == sp.zeros(3, 1))
ok("ex4 C' lies in plane ABC'D'", dot(V(a, a, a) - A, V(0, 1, -1)) == 0)
ok("ex4 vector method: 45", near(plane_angle(V(0, 1, -1), V(0, 0, 1)), 45.0, 1e-9))

# Ex 5: planes by equations, including obtuse normals
n1, n2 = V(1, -2, 2), V(0, 3, 4)
ok("ex5 n1.n2 = 2", dot(n1, n2) == 2)
ok("ex5 |n1| = 3, |n2| = 5", norm(n1) == 3 and norm(n2) == 5)
ok("ex5 cos = 2/15, angle ~ 82.3", sp.Abs(dot(n1, n2)) / (norm(n1) * norm(n2)) == R(2, 15) and near(plane_angle(n1, n2), 82.3, 0.06))
ok("ex5 with (0,-3,-4): dot = -2, arccos ~ 97.7, angle between planes still 82.3",
   dot(n1, -n2) == -2 and near(deg(sp.acos(R(-2, 15))), 97.7, 0.06) and near(plane_angle(n1, -n2), 82.3, 0.06))

# Ex 6 [Bagrut]: summer 2024 moed B, Q2 item gimel
BA = V(-3, 4, 5)
SE = 7
ok("ex6 |BA| = 5*sqrt2", sp.simplify(norm(BA) - 5 * sp.sqrt(2)) == 0)
ok("ex6 diagonal BD = 10, EB = 5", sp.simplify(norm(BA) * sp.sqrt(2)) == 10 and sp.simplify(norm(BA) * sp.sqrt(2) / 2) == 5)
ok("ex6 tan(SBE) = 7/5", R(SE, 5) == R(7, 5))
ok("ex6 angle ~ 54.5", near(deg(sp.atan(R(7, 5))), 54.5, 0.06))
ok("ex6 |SB| = sqrt74, sin = 7/sqrt74 agrees", near(deg(sp.asin(R(7) / sp.sqrt(74))), deg(sp.atan(R(7, 5))), 1e-9))
# coordinates check: a square with side vector BA, centre E, apex above E
Bq = V(0, 0, 0)
Aq = Bq + BA
u_ = V(4, 3, 0)  # any vector with |.|=5 in the base direction; build square: BA perpendicular direction
# build a perpendicular side BC in the base plane: BC perpendicular to BA, |BC| = |BA|
perp = BA.cross(V(1, 0, 0)) if BA.cross(V(1, 0, 0)) != sp.zeros(3, 1) else BA.cross(V(0, 1, 0))
BC = perp * norm(BA) / norm(perp)
Eq = Bq + (BA + BC) / 2
hdir = BA.cross(BC)
S = Eq + hdir * 7 / norm(hdir)
ok("ex6 coordinate model: SE = 7 and perpendicular to base", sp.simplify(norm(S - Eq) - 7) == 0 and sp.simplify(dot(S - Eq, BA)) == 0)
ok("ex6 coordinate model: angle(SB, base) ~ 54.5", near(line_plane_angle(S - Bq, hdir), 54.5, 0.06))

# ---------- Level A ----------
ok("A1.1 (1,1,0),(0,1,1): 60", near(line_angle(V(1, 1, 0), V(0, 1, 1)), 60, 1e-9))
ok("A1.2 (3,4,0),(-4,3,0): 90", dot(V(3, 4, 0), V(-4, 3, 0)) == 0)
ok("A1.3 (1,-1,2),(-2,2,-4): parallel, angle 0", V(-2, 2, -4) == -2 * V(1, -1, 2) and near(line_angle(V(1, -1, 2), V(-2, 2, -4)), 0, 1e-6))
ok("A1.4 (2,3,6),(3,6,-2): cos 12/49 ~ 75.8", dot(V(2, 3, 6), V(3, 6, -2)) == 12 and norm(V(2, 3, 6)) == 7 and norm(V(3, 6, -2)) == 7 and near(line_angle(V(2, 3, 6), V(3, 6, -2)), 75.8, 0.06))

# A2 cube, edge a=1
A, B, C, D = V(0, 0, 0), V(1, 0, 0), V(1, 1, 0), V(0, 1, 0)
Ap, Bp, Cp, Dp = V(0, 0, 1), V(1, 0, 1), V(1, 1, 1), V(0, 1, 1)
ok("A2.1 AB, A'D': 90", dot(B - A, Dp - Ap) == 0)
ok("A2.2 AB', AD': 60", near(line_angle(Bp - A, Dp - A), 60, 1e-9))
ok("A2.2 triangle AB'D' equilateral", norm(Bp - A) == norm(Dp - A) == norm(Dp - Bp))
ok("A2.3 AC, BD': 90", dot(C - A, Dp - B) == 0)
ok("A2.4 AB', BC': 60", near(line_angle(Bp - A, Cp - B), 60, 1e-9))
ok("A2.4 AB', BC' skew", not lines_meet(A, Bp - A, B, Cp - B) and (Bp - A).cross(Cp - B) != sp.zeros(3, 1))
ok("A2.4 BC' parallel to AD'", (Cp - B).cross(Dp - A) == sp.zeros(3, 1))

# A3 cube lines and the base
nb = V(0, 0, 1)
ok("A3.1 AA' with base: 90", near(line_plane_angle(Ap - A, nb), 90, 1e-9))
ok("A3.2 BD' with base: tan = 1/sqrt2, 35.3", near(line_plane_angle(Dp - B, nb), 35.3, 0.06) and sp.simplify(1 / norm(D - B) - 1 / sp.sqrt(2)) == 0)
ok("A3.3 AB' with base: 45", near(line_plane_angle(Bp - A, nb), 45, 1e-9))
ok("A3.4 A'C' with base: 0", near(line_plane_angle(Cp - Ap, nb), 0, 1e-9))

# A4 line and plane
d, n = V(2, 1, 2), V(1, 2, 2)
ok("A4.1 sin = 8/9, 62.7", dot(d, n) == 8 and norm(d) == 3 and norm(n) == 3 and near(line_plane_angle(d, n), 62.7, 0.06))
ok("A4.2 (1,1,-3) and plane 2x+y+z: parallel, 0", dot(V(1, 1, -3), V(2, 1, 1)) == 0)
# A5 planes
ok("A5.1 x+y=3 and x+z=5: 60", near(plane_angle(V(1, 1, 0), V(1, 0, 1)), 60, 1e-9))
ok("A5.2 parallel planes: 0", V(-4, 2, -4) == -2 * V(2, -1, 2) and near(plane_angle(V(2, -1, 2), V(-4, 2, -4)), 0, 1e-6))

ok("A5.2 planes are distinct: 1 != 7/(-2)", R(7, -2) != 1)

# ---------- Level B ----------
Tt = {"A": V(1, 1, 1), "B": V(1, -1, -1), "C": V(-1, 1, -1), "D": V(-1, -1, 1)}
edges = [norm(Tt[x] - Tt[y]) for x, y in itertools.combinations("ABCD", 2)]
ok("B1 tetrahedron edges all 2*sqrt2", all(sp.simplify(e - 2 * sp.sqrt(2)) == 0 for e in edges))
ok("B1 AB perpendicular to CD", dot(Tt["B"] - Tt["A"], Tt["D"] - Tt["C"]) == 0)
ok("B1 angle between AB and AC: 60", near(line_angle(Tt["B"] - Tt["A"], Tt["C"] - Tt["A"]), 60, 1e-9))
ok("B1 AB, AC dot = 4, |.|^2 = 8", dot(Tt["B"] - Tt["A"], Tt["C"] - Tt["A"]) == 4)
ok("B1 AC perpendicular to BD, AD perpendicular to BC",
   dot(Tt["C"] - Tt["A"], Tt["D"] - Tt["B"]) == 0 and dot(Tt["D"] - Tt["A"], Tt["C"] - Tt["B"]) == 0)

ok("B1.3 AB and CD are skew: x=1 on AB, x=-1 on CD, not parallel",
   Tt["A"][0] == Tt["B"][0] == 1 and Tt["C"][0] == Tt["D"][0] == -1
   and not lines_meet(Tt["A"], Tt["B"] - Tt["A"], Tt["C"], Tt["D"] - Tt["C"])
   and (Tt["B"] - Tt["A"]).cross(Tt["D"] - Tt["C"]) != sp.zeros(3, 1))
ok("B1 all six edge vectors as listed", [Tt[y] - Tt[x] for x, y in itertools.combinations("ABCD", 2)]
   == [V(0, -2, -2), V(-2, 0, -2), V(-2, -2, 0), V(-2, 2, 0), V(-2, 0, 2), V(0, -2, 2)])

d, n = V(2, 1, 2), V(1, -2, 2)
ok("B2 AB = (2,1,2)", V(3, 3, 5) - V(1, 2, 3) == d)
ok("B2 sin = 4/9, 26.4", dot(d, n) == 4 and near(line_plane_angle(d, n), 26.4, 0.06))

# B3 [Bagrut] summer 2024 A
k = sp.symbols("k", real=True)
t_, m_ = sp.symbols("t m")
L1 = t_ * V(-1, 3, 0)
L2 = V(1, -3, 0) + m_ * V(0, k, 1)
solA = sp.solve(list(L1 - L2), [t_, m_], dict=True)
ok("B3 intersection A = (1,-3,0) for every k", len(solA) == 1 and solA[0][m_] == 0 and solA[0][t_] == -1)
d1, d2 = V(-1, 3, 0), V(0, k, 1)
ok("B3 d1.d2 = 3k, |d1| = sqrt10", sp.simplify(dot(d1, d2) - 3 * k) == 0 and norm(d1) == sp.sqrt(10))
eq = sp.Eq(9 * k**2 / (10 * (k**2 + 1)), R(18, 25))
ok("B3 k = 2 or -2", set(sp.solve(eq, k)) == {2, -2})
for kv in (2, -2):
    cosv = sp.Abs(dot(d1, V(0, kv, 1))) / (norm(d1) * norm(V(0, kv, 1)))
    ok(f"B3 k={kv}: cos = 3*sqrt2/5", sp.simplify(cosv - 3 * sp.sqrt(2) / 5) == 0)
ok("B3 3*sqrt2/5 ~ 0.8485, angle ~ 32.0", near(deg(sp.acos(3 * sp.sqrt(2) / 5)), 32.0, 0.06))
ok("B3 k=-2: signed dot = -6, arccos negative cos is obtuse (148 deg)", dot(d1, V(0, -2, 1)) == -6 and near(deg(sp.acos(-3 * sp.sqrt(2) / 5)), 148.0, 0.06))

ok("B3 without the absolute value (angle between the direction vectors as written) only k = 2",
   sp.solve(sp.Eq(3 * k / (sp.sqrt(10) * sp.sqrt(k**2 + 1)), 3 * sp.sqrt(2) / 5), k) == [2])
ok("B3 225k^2 = 180(k^2+1) gives k^2 = 4", sp.solve(sp.Eq(225 * k**2, 180 * (k**2 + 1)), k**2) == [4])

# B4 parameter
d1, d2 = V(1, 1, 0), V(1, k, 1)
sols = sp.solve(sp.Eq(4 * (1 + k) ** 2, 2 * (k**2 + 2)), k)
ok("B4 k = 0 or -4", set(sols) == {0, -4})
for kv in (0, -4):
    ok(f"B4 k={kv}: angle 60", near(line_angle(d1, V(1, kv, 1)), 60, 1e-9))
ok("B4 k=0 and k=-4 only (squaring check on a grid)", all(abs(line_angle(d1, V(1, kv, 1)) - 60) > 1e-6 for kv in (-3, -2, -1, 1, 2, 3)))

# B5 right square pyramid, base 6, height 4
E_ = V(0, 0, 0)
Ap_, Bp_, Cp_, Dp_ = V(-3, -3, 0), V(3, -3, 0), V(3, 3, 0), V(-3, 3, 0)
S = V(0, 0, 4)
ok("B5 EB = 3*sqrt2", sp.simplify(norm(Bp_ - E_) - 3 * sp.sqrt(2)) == 0)
ok("B5.1 tan = 4/(3 sqrt2), angle ~ 43.3", near(deg(sp.atan(R(4) / (3 * sp.sqrt(2)))), 43.3, 0.06) and near(line_plane_angle(S - Bp_, V(0, 0, 1)), 43.3, 0.06))
F = (Bp_ + Cp_) / 2
ok("B5.2 SF perpendicular to BC, EF perpendicular to BC", dot(S - F, Cp_ - Bp_) == 0 and dot(F - E_, Cp_ - Bp_) == 0)
ok("B5.1 tan ~ 0.943", near(R(4) / (3 * sp.sqrt(2)), 0.943, 0.0006))
ok("B5.3 BS = (-3,3,4), BC = (0,6,0), both perpendicular to (4,0,3)",
   S - Bp_ == V(-3, 3, 4) and Cp_ - Bp_ == V(0, 6, 0) and dot(V(4, 0, 3), S - Bp_) == 0 and dot(V(4, 0, 3), Cp_ - Bp_) == 0)
ok("B5.2 EF = 3, SF = 5", norm(F - E_) == 3 and norm(S - F) == 5)
ok("B5.2 tan(SFE) = 4/3, angle ~ 53.1", near(deg(sp.atan(R(4, 3))), 53.1, 0.06))
nf = (Cp_ - Bp_).cross(S - Bp_)
ok("B5.2 normal of SBC parallel to (4,0,3)", nf.cross(V(4, 0, 3)) == sp.zeros(3, 1))
ok("B5.2 vector method: cos = 3/5", sp.Abs(dot(V(4, 0, 3), V(0, 0, 1))) / norm(V(4, 0, 3)) == R(3, 5) and near(plane_angle(V(4, 0, 3), V(0, 0, 1)), 53.1, 0.06))

# ---------- Level C ----------
# C1 [Bagrut] winter 2023, Q2, items b(1), b(3)
kk = sp.symbols("kk")
n1 = V(kk + 2, 1, kk + 1)
n2 = V(kk + 1, 1, 1)
dd = V(-1, kk, kk)
ok("C1 b1: d is perpendicular to n2 iff k = 1", sp.solve(sp.Eq(dot(dd, n2), 0), kk) == [1])
ok("C1 b1: d.n2 = k-1", sp.expand(dot(dd, n2) - (kk - 1)) == 0)
ok("C1 b1: d.n1 = (k-1)(k+2)", sp.expand(dot(dd, n1) - (kk - 1) * (kk + 2)) == 0)
n1v, n2v = n1.subs(kk, 1), n2.subs(kk, 1)
ok("C1 normals for k=1: (3,1,2), (2,1,1)", n1v == V(3, 1, 2) and n2v == V(2, 1, 1))
ok("C1 d for k=1 is perpendicular to both normals", dot(V(-1, 1, 1), n1v) == 0 and dot(V(-1, 1, 1), n2v) == 0)
ok("C1 n1.n2 = 9, |n1|=sqrt14, |n2|=sqrt6", dot(n1v, n2v) == 9 and norm(n1v) == sp.sqrt(14) and norm(n2v) == sp.sqrt(6))
ok("C1 cos = 9/sqrt84 = 3*sqrt21/14", sp.simplify(9 / sp.sqrt(84) - 3 * sp.sqrt(21) / 14) == 0)
ok("C1 cos ~ 0.982", near(9 / sp.sqrt(84), 0.982, 0.0006))
ok("C1 k = 1 is the only k with d perpendicular to both normals", sp.solve([dot(dd, n1), dot(dd, n2)], kk) == [(1,)])
ok("C1 angle ~ 10.9", near(plane_angle(n1v, n2v), 10.9, 0.06))
ok("C1 normals not parallel for any k (second coordinate 1 forces ratio 1)", sp.simplify((kk + 2) - (kk + 1)) == 1)

# C2 cube, plane A'BD
n = (B - Ap).cross(D - Ap)
ok("C2 plane A'BD normal parallel to (1,1,1)", n.cross(V(1, 1, 1)) == sp.zeros(3, 1))
ok("C2 plane equation x+y+z=1 holds for A', B, D", all(dot(V(1, 1, 1), P) == 1 for P in (Ap, B, D)))
ok("C2.1 vector: cos = 1/sqrt3, angle ~ 54.7", near(plane_angle(V(1, 1, 1), nb), 54.7, 0.06) and sp.simplify(1 / sp.sqrt(3) - 1 / norm(V(1, 1, 1))) == 0)
Em = (B + D) / 2
ok("C2.1 definition: A'E perpendicular to BD, AE perpendicular to BD", dot(Ap - Em, D - B) == 0 and dot(A - Em, D - B) == 0)
ok("C2.1 AE = sqrt2/2, tan(A'EA) = sqrt2", sp.simplify(norm(A - Em) - sp.sqrt(2) / 2) == 0 and sp.simplify(1 / norm(A - Em) - sp.sqrt(2)) == 0)
ok("C2.1 tan and cos agree", near(deg(sp.atan(sp.sqrt(2))), plane_angle(V(1, 1, 1), nb), 1e-9))
ok("C2.2 AC' perpendicular to plane A'BD: angle 90", V(1, 1, 1).cross(Cp - A) == sp.zeros(3, 1) and near(line_plane_angle(Cp - A, V(1, 1, 1)), 90, 1e-9))
# plane CB'D'
n_c = (Bp - C).cross(Dp - C)
ok("C2.3 plane CB'D' normal parallel to (1,1,1), parallel planes, angle 0", n_c.cross(V(1, 1, 1)) == sp.zeros(3, 1) and near(plane_angle(V(1, 1, 1), n_c), 0, 1e-6))

ok("C2.3 C, B', D' satisfy x+y+z=2", all(dot(V(1, 1, 1), P) == 2 for P in (C, Bp, Dp)))
ok("C2.1 A'B = A'D = sqrt2, E = (1/2,1/2,0)", norm(B - Ap) == sp.sqrt(2) and norm(D - Ap) == sp.sqrt(2) and Em == V(R(1, 2), R(1, 2), 0))

# C3 plane with parameter
m = sp.symbols("m", real=True)
n = V(2, 2, m)
solm = sp.solve(sp.Eq(m**2 / (8 + m**2), R(1, 2)), m)
ok("C3.1 m = 2*sqrt2 or -2*sqrt2", set(solm) == {2 * sp.sqrt(2), -2 * sp.sqrt(2)})
nv = n.subs(m, 2 * sp.sqrt(2))
ok("C3.1 angle with the xy-plane: 45", near(plane_angle(nv, nb), 45, 1e-9))
ok("C3.2 z-axis and plane: sin = 1/sqrt2, 45", near(line_plane_angle(V(0, 0, 1), nv), 45, 1e-9))
ok("C3.2 sum of the two angles is 90", near(plane_angle(nv, nb) + line_plane_angle(V(0, 0, 1), nv), 90, 1e-9))
ok("C3 |n|^2 = 16 for m = 2*sqrt2", sp.simplify(dot(nv, nv) - 16) == 0)

# ---------- Comprehension check ----------
ok("Q1 vectors (1,0,0),(-1,1,0): vector angle 135, line angle 45", near(deg(sp.acos(R(-1, 1) / sp.sqrt(2))), 135, 1e-9) and near(line_angle(V(1, 0, 0), V(-1, 1, 0)), 45, 1e-9))
ok("Q2 line along (0,0,1) and plane z=5: 90", near(line_plane_angle(V(0, 0, 1), V(0, 0, 1)), 90, 1e-9))
ok("Q3 d=(1,0,0), n=(1,1,0): sin = 1/sqrt2, 45", near(line_plane_angle(V(1, 0, 0), V(1, 1, 0)), 45, 1e-9))
ok("Q4 planes x=0 and y=0: 90", dot(V(1, 0, 0), V(0, 1, 0)) == 0)
ok("Q5 d=(1,2,2), n=(2,1,-2): d.n=0, angle 0", dot(V(1, 2, 2), V(2, 1, -2)) == 0)
ok("Q6 planes with normals (1,1,1),(1,1,-1)... cos 1/3", sp.Abs(dot(V(1, 1, 1), V(1, 1, -1))) / (norm(V(1, 1, 1)) * norm(V(1, 1, -1))) == R(1, 3) and near(plane_angle(V(1, 1, 1), V(1, 1, -1)), 70.5, 0.06))

print(f"\n{count} checks passed")
