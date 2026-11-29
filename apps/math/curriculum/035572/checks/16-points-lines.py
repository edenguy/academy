"""Checks for lesson 16 (16-points-lines.md). Run: python3 -I 16-points-lines.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Points are tuples of sympy Rationals; lines are (a, b, c) meaning ax + by + c = 0.
"""
import sympy as sp

R = sp.Rational
x, y, t, k, m, n = sp.symbols("x y t k m n", real=True)
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def P(a, b):
    return (R(a), R(b))


def dist(p, q):
    return sp.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)


def divide(A, B, mm, nn):
    """Point P on AB with AP:PB = mm:nn (internal)."""
    mm, nn = R(mm), R(nn)
    return ((nn * A[0] + mm * B[0]) / (mm + nn), (nn * A[1] + mm * B[1]) / (mm + nn))


def mid(A, B):
    return divide(A, B, 1, 1)


def line2(p, q):
    """Line through p and q as (a, b, c)."""
    a = q[1] - p[1]
    b = p[0] - q[0]
    c = -(a * p[0] + b * p[1])
    return (a, b, c)


def on(line, p):
    return sp.simplify(line[0] * p[0] + line[1] * p[1] + line[2]) == 0


def pl(line, p):
    """Distance from point to line."""
    a, b, c = line
    return sp.simplify(sp.Abs(a * p[0] + b * p[1] + c) / sp.sqrt(a**2 + b**2))


def foot(line, p):
    a, b, c = line
    s = a * p[0] + b * p[1] + c
    return (p[0] - a * s / (a**2 + b**2), p[1] - b * s / (a**2 + b**2))


def parallel_dist(l1, l2):
    """Distance between parallel lines, after scaling l2 to the same (a, b) as l1."""
    a1, b1, c1 = l1
    a2, b2, c2 = l2
    assert a1 * b2 - a2 * b1 == 0
    s = a1 / a2 if a2 != 0 else b1 / b2
    return sp.simplify(sp.Abs(c1 - s * c2) / sp.sqrt(a1**2 + b1**2))


def area(A, B, C):
    return sp.Abs((B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1])) / 2


# ---------- Explanation ----------
# section 2: division formula, symbolic proof with AP = m/(m+n) AB
x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2", real=True)
Px = x1 + m / (m + n) * (x2 - x1)
Py = y1 + m / (m + n) * (y2 - y1)
ok("expl division formula x: (n x1 + m x2)/(m+n)", sp.simplify(Px - (n * x1 + m * x2) / (m + n)) == 0)
ok("expl division formula y: (n y1 + m y2)/(m+n)", sp.simplify(Py - (n * y1 + m * y2) / (m + n)) == 0)
ok("expl m=n gives the midpoint", sp.simplify((n * x1 + n * x2) / (n + n) - (x1 + x2) / 2) == 0)
# numeric illustration: A(1,2), B(11,7), AP:PB = 2:3 -> P(5,4) and the distances are in ratio 2:3
A, B = P(1, 2), P(11, 7)
Pp = divide(A, B, 2, 3)
ok("expl A(1,2) B(11,7) 2:3 -> P(5,4)", Pp == P(5, 4))
ok("expl AP:PB = sqrt20 : sqrt45 = 2:3", sp.simplify(dist(A, Pp) / dist(Pp, B) - R(2, 3)) == 0)
# the point is on segment AB (P = A + (2/5)(B - A))
ok("expl P = A + (2/5)AB", Pp == (A[0] + R(2, 5) * (B[0] - A[0]), A[1] + R(2, 5) * (B[1] - A[1])))

# section 4: point-line distance. general proof: foot F on line, PF perpendicular, distance formula
a, b, c, x0, y0 = sp.symbols("a b c x0 y0", real=True)
s = a * x0 + b * y0 + c
Fx = x0 - a * s / (a**2 + b**2)
Fy = y0 - b * s / (a**2 + b**2)
ok("expl foot F lies on the line", sp.simplify(a * Fx + b * Fy + c) == 0)
ok("expl PF^2 = s^2/(a^2+b^2)", sp.simplify((x0 - Fx) ** 2 + (y0 - Fy) ** 2 - s**2 / (a**2 + b**2)) == 0)
ok("expl direction (b,-a) of the line is perpendicular to PF = -(s/(a^2+b^2))(a,b)",
   sp.simplify(((Fx - x0) * b + (Fy - y0) * (-a))) == 0)
# minimisation check: P(3,4), line 3x+4y-5=0, parametrise by x = u, y = (5-3u)/4
u = sp.symbols("u", real=True)
f = (3 - u) ** 2 + (4 - (5 - 3 * u) / 4) ** 2
crit = sp.solve(sp.diff(f, u), u)
ok("expl minimising PQ^2 along the line gives u = 3/5", crit == [R(3, 5)])
ok("expl minimum PQ = 4", sp.sqrt(f.subs(u, crit[0])) == 4)
# y = mx + n form of the formula
mm_, nn_ = sp.symbols("mm nn", real=True)
ok("expl y=mx+n: |m x0 - y0 + n|/sqrt(m^2+1) equals the general formula with (m,-1,n)",
   sp.simplify(sp.Abs(mm_ * x0 - y0 + nn_) ** 2 / (mm_**2 + 1) - (mm_ * x0 + (-1) * y0 + nn_) ** 2 / (mm_**2 + 1)) == 0)

# section 5: parallel lines formula  ax+by+c1 = 0, ax+by+c2 = 0
c1, c2 = sp.symbols("c1 c2", real=True)
# a point of the second line: ( -c2 a/(a^2+b^2), -c2 b/(a^2+b^2) )
Q2 = (-c2 * a / (a**2 + b**2), -c2 * b / (a**2 + b**2))
ok("expl point on second line", sp.simplify(a * Q2[0] + b * Q2[1] + c2) == 0)
ok("expl numerator a x + b y + c1 at that point equals c1 - c2",
   sp.simplify(a * Q2[0] + b * Q2[1] + c1 - (c1 - c2)) == 0)

# section 6: elimination formulas for two lines a1 x + b1 y + c1 = 0, a2 x + b2 y + c2 = 0
a1, b1, e1, a2, b2, e2 = sp.symbols("a1 b1 e1 a2 b2 e2", real=True)
D = a1 * b2 - a2 * b1
X = (b1 * e2 - b2 * e1) / D
Y = (a2 * e1 - a1 * e2) / D
ok("expl intersection x satisfies line 1", sp.simplify(a1 * X + b1 * Y + e1) == 0)
ok("expl intersection satisfies line 2", sp.simplify(a2 * X + b2 * Y + e2) == 0)

# ---------- Solved examples ----------
# Ex 1: A(-2,5), B(10,-3)
A, B = P(-2, 5), P(10, -3)
ok("ex1 AP:PB = 1:3 -> P(1,3)", divide(A, B, 1, 3) == P(1, 3))
ok("ex1 P = A + (1/4)AB", divide(A, B, 1, 3) == (A[0] + R(1, 4) * 12, A[1] + R(1, 4) * (-8)))
ok("ex1 AQ:QB = 3:1 -> Q(7,-1)", divide(A, B, 3, 1) == P(7, -1))
T = (R(6), R(-1, 3))
ok("ex1 T(6,-1/3) divides AB 2:1", divide(A, B, 2, 1) == T)
ok("ex1 x-ratio for T: (6+2):(10-6) = 2:1", R(6 + 2, 10 - 6) == 2)
ok("ex1 y-ratio for T: (-1/3-5):(-3+1/3) = 2:1", (T[1] - A[1]) / (B[1] - T[1]) == 2)
Rr = P(6, 1)
ok("ex1 R(6,1): x-ratio 2:1", (Rr[0] - A[0]) / (B[0] - Rr[0]) == 2)
ok("ex1 R(6,1): y-ratio 1:1, not equal, so R not on AB", (Rr[1] - A[1]) / (B[1] - Rr[1]) == 1)
ok("ex1 R not on line AB", not on(line2(A, B), Rr))

# Ex 2: A(1,2), P(4,5), AP:PB = 3:2 -> B(6,7)
A, Pp = P(1, 2), P(4, 5)
Bsol = (R(6), R(7))
ok("ex2 B(6,7) gives P(4,5) for AP:PB = 3:2", divide(A, Bsol, 3, 2) == Pp)
ok("ex2 equation for x: (2*1+3*xB)/5 = 4 -> xB = 6", sp.solve((2 * 1 + 3 * sp.Symbol("xB")) / 5 - 4, sp.Symbol("xB")) == [6])
ok("ex2 equation for y: (2*2+3*yB)/5 = 5 -> yB = 7", sp.solve((2 * 2 + 3 * sp.Symbol("yB")) / 5 - 5, sp.Symbol("yB")) == [7])
ok("ex2 distances AP:PB = 3:2", sp.simplify(dist(A, Pp) / dist(Pp, Bsol) - R(3, 2)) == 0)

# Ex 3: P(3,4), line 3x+4y-5=0
Pt = P(3, 4)
l3 = (R(3), R(4), R(-5))
ok("ex3 distance = 4 (formula)", pl(l3, Pt) == 4)
perp = (R(4), R(-3), R(0))  # 4x - 3y = 0 through P, slope 4/3
ok("ex3 perpendicular line 4x-3y=0 passes through P", on(perp, Pt))
ok("ex3 slopes 3/4 and 4/3: product -1 as -(3/4) * (4/3)", (-R(3, 4)) * R(4, 3) == -1)
sol = sp.solve([3 * x + 4 * y - 5, 4 * x - 3 * y], [x, y])
ok("ex3 foot (3/5, 4/5)", (sol[x], sol[y]) == (R(3, 5), R(4, 5)))
ok("ex3 foot from the general formula", foot(l3, Pt) == (R(3, 5), R(4, 5)))
ok("ex3 PF = 4 (distance formula)", dist(Pt, (R(3, 5), R(4, 5))) == 4)
# any other point of the line is farther
Qother = (R(-1), R(2))
ok("ex3 other point (-1,2) of the line is farther: sqrt(20) > 4", on(l3, Qother) and dist(Pt, Qother) > 4)

# Ex 4: 5x-12y+7=0 and 10x-24y-6=0
l1, l2 = (R(5), R(-12), R(7)), (R(10), R(-24), R(-6))
ok("ex4 same slope 5/12", R(5, 12) == R(10, 24))
ok("ex4 second line is 5x-12y-3=0", (l2[0] / 2, l2[1] / 2, l2[2] / 2) == (5, -12, -3))
ok("ex4 not coinciding: c's 7 and -3 differ", 7 != -3)
ok("ex4 distance = 10/13", parallel_dist(l1, l2) == R(10, 13))
ok("ex4 point (3/5,0) on second line, distance to first = 10/13", on(l2, (R(3, 5), R(0))) and pl(l1, (R(3, 5), R(0))) == R(10, 13))
ok("ex4 wrong shortcut |7-(-6)|/13 = 13/13 would give 1, not 10/13", R(13, 13) != R(10, 13))

# Ex 5: l1: kx+3y-6=0, l2: 3x+ky-6=0
Dk = k * k - 3 * 3
ok("ex5 determinant k^2-9 vanishes at k = 3, -3", sorted(sp.solve(Dk, k)) == [-3, 3])
ok("ex5 k=3: lines are identical", sp.expand((k * x + 3 * y - 6).subs(k, 3) - (3 * x + k * y - 6).subs(k, 3)) == 0)
ok("ex5 k=-3: first line -3x+3y-6=0 is -(3x-3y+6)", (-3, 3, -6) == tuple(-v for v in (3, -3, 6)))
ok("ex5 k=-3: second line 3x-3y-6=0, constants 6 and -6 differ", 6 != -6)
ok("ex5 k=-3: distance = 2*sqrt(2)", parallel_dist((R(-3), R(3), R(-6)), (R(3), R(-3), R(-6))) == 2 * sp.sqrt(2))
solk = sp.solve([k * x + 3 * y - 6, 3 * x + k * y - 6], [x, y], dict=True)[0]
ok("ex5 intersection (6/(k+3), 6/(k+3))", sp.simplify(solk[x] - 6 / (k + 3)) == 0 and sp.simplify(solk[y] - 6 / (k + 3)) == 0)
ok("ex5 subtract the equations: (k-3)(x-y) = 0", sp.expand((k * x + 3 * y - 6) - (3 * x + k * y - 6) - (k - 3) * (x - y)) == 0)
ok("ex5 add the equations: (k+3)(x+y) = 12", sp.expand((k * x + 3 * y - 6) + (3 * x + k * y - 6) + 12 - (k + 3) * (x + y)) == 0)

# Ex 6 [Bagrut summer 2024 moed B, q1 a]: rhombus, AC = 10, distance of each side from O is sqrt5
bb = sp.symbols("bb", positive=True)
eq = sp.Eq(5 * bb / sp.sqrt(bb**2 + 25), sp.sqrt(5))
sol_b = sp.solve(eq, bb)
ok("ex6 OB = 5/2", sol_b == [R(5, 2)])
A6, B6 = P(5, 0), (R(0), R(5, 2))
l6 = line2(A6, B6)
ok("ex6 side AB through (5,0),(0,5/2) is proportional to x+2y-5=0",
   sp.Matrix([list(l6), [1, 2, -5]]).rank() == 1)
ok("ex6 A(5,0), C(-5,0): AC = 10 with O the midpoint", dist(A6, P(-5, 0)) == 10 and mid(A6, P(-5, 0)) == P(0, 0))
ok("ex6 squared equation 25b^2 = 5(b^2+25) gives b^2 = 25/4", sp.solve(25 * bb**2 - 5 * (bb**2 + 25), bb) == [R(5, 2)])
ok("ex6 x+2y-5=0 passes through A(5,0) and B(0,5/2)", on((R(1), R(2), R(-5)), A6) and on((R(1), R(2), R(-5)), B6))
ok("ex6 distance of O from x+2y-5=0 is sqrt(5)", pl((R(1), R(2), R(-5)), P(0, 0)) == sp.sqrt(5))
ok("ex6 slope -1/2", R(-1, 2) == -R(1, 2))
ok("ex6 area method: OA*OB = AB*sqrt5", sp.simplify(5 * R(5, 2) - dist(A6, B6) * sp.sqrt(5)) == 0)
ok("ex6 the other sides are at the same distance (symmetry)",
   all(pl(l, P(0, 0)) == sp.sqrt(5) for l in [(R(1), R(-2), R(-5)), (R(1), R(-2), R(5)), (R(1), R(2), R(5))]))

# ---------- Practice ----------
# A1
A, B = P(3, -1), P(-5, 7)
ok("A1 midpoint (-1,3)", mid(A, B) == P(-1, 3))
ok("A1 AP:PB = 1:3 -> (1,1)", divide(A, B, 1, 3) == P(1, 1))
ok("A1 AQ:QB = 3:1 -> (-3,5)", divide(A, B, 3, 1) == P(-3, 5))
ok("A1 P is the midpoint of AM", mid(A, mid(A, B)) == divide(A, B, 1, 3))
ok("A1 Q is the midpoint of MB", mid(mid(A, B), B) == divide(A, B, 3, 1))
# A2
ok("A2.1 (0,0) to 5x+12y-26=0 is 2", pl((R(5), R(12), R(-26)), P(0, 0)) == 2)
ok("A2.2 (2,-1) to y=2x+4 is 9/sqrt5 = 9sqrt5/5", pl((R(2), R(-1), R(4)), P(2, -1)) == 9 * sp.sqrt(5) / 5)
ok("A2.3 (-3,5) to x=4 is 7", pl((R(1), R(0), R(-4)), P(-3, 5)) == 7)
l_ab = line2(P(0, 3), P(4, 0))
ok("A2.4 line through (0,3),(4,0) is proportional to 3x+4y-12=0", l_ab[0] * 4 == l_ab[1] * 3 and on((R(3), R(4), R(-12)), P(0, 3)) and on((R(3), R(4), R(-12)), P(4, 0)))
ok("A2.4 distance of origin is 12/5", pl((R(3), R(4), R(-12)), P(0, 0)) == R(12, 5))
# A3
ok("A3.1 y=2x+1 and 4x-2y+6=0 (y=2x+3): parallel", sp.solve([2 * x - y + 1, 4 * x - 2 * y + 6], [x, y]) == [])
ok("A3.1 distance 2/sqrt5", parallel_dist((R(2), R(-1), R(1)), (R(4), R(-2), R(6))) == 2 / sp.sqrt(5))
ok("A3.2 x+y=3 and 2x+2y=6 coincide", (2, 2, -6) == tuple(2 * v for v in (1, 1, -3)))
sol31 = sp.solve([3 * x - y - 1, x + 3 * y - 7], [x, y])
ok("A3.3 3x-y=1 and x+3y=7 meet at (1,2)", (sol31[x], sol31[y]) == (1, 2))
ok("A3.3 slopes 3 and -1/3: perpendicular", 3 * R(-1, 3) == -1)
ok("A3.4 x=2 and y=5 meet at (2,5)", sp.solve([x - 2, y - 5], [x, y]) == {x: 2, y: 5})
ok("A3.5 x=2 and x=-1 are parallel, distance 3", abs(2 - (-1)) == 3)
# A4
ok("A4 2x+y-3=0 and 4x+2y+14=0: distance 2sqrt5", parallel_dist((R(2), R(1), R(-3)), (R(4), R(2), R(14))) == 2 * sp.sqrt(5))
ok("A4 second line is 2x+y+7=0", (4 / 2, 2 / 2, 14 / 2) == (2, 1, 7))
# A5
A, B = P(2, 3), P(8, -6)
ok("A5 AP:PB = 1:2 on the x-axis", (0 - A[1]) / (B[1] - 0) == R(1, 2))
ok("A5 P(4,0)", divide(A, B, 1, 2) == P(4, 0))
ok("A5 P is on line AB", on(line2(A, B), P(4, 0)))
ok("A5 y of the division point is 0", divide(A, B, 1, 2)[1] == 0)

# B1: triangle A(-1,2), B(5,-2), C(4,6)
A, B, C = P(-1, 2), P(5, -2), P(4, 6)
lAB = line2(A, B)
ok("B1 line AB proportional to 2x+3y-4=0", on((R(2), R(3), R(-4)), A) and on((R(2), R(3), R(-4)), B))
ok("B1 AB = 2sqrt13", dist(A, B) == 2 * sp.sqrt(13))
ok("B1 distance from C to AB = 22/sqrt13", pl((R(2), R(3), R(-4)), C) == 22 / sp.sqrt(13))
ok("B1 area = 22", sp.simplify(dist(A, B) * pl((R(2), R(3), R(-4)), C) / 2) == 22)
ok("B1 area = 22 (independent coordinate formula)", area(A, B, C) == 22)
# B2: centroid
A, B, C = P(-3, 2), P(5, 0), P(1, 7)
M_ = mid(B, C)
ok("B2 M midpoint of BC = (3, 7/2)", M_ == (R(3), R(7, 2)))
G = divide(A, M_, 2, 1)
ok("B2 G = (1,3)", G == P(1, 3))
N_ = mid(A, C)
ok("B2 N midpoint of AC = (-1, 9/2)", N_ == (R(-1), R(9, 2)))
ok("B2 G also divides BN as 2:1", divide(B, N_, 2, 1) == G)
L_ = mid(A, B)
ok("B2 G also divides CL as 2:1", divide(C, L_, 2, 1) == G)
ok("B2 G = average of the vertices", G == ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3))
# B3: kx+4y=8, x+ky=2
Dk2 = k * k - 4
ok("B3 determinant k^2-4 zero at k = 2, -2", sorted(sp.solve(Dk2, k)) == [-2, 2])
ok("B3 k=2: 2x+4y-8=0 is 2(x+2y-4), second x+2y-2: parallel, not coinciding", (2, 4, -8) == tuple(2 * v for v in (1, 2, -4)) and -4 != -2)
ok("B3 k=2: distance 2/sqrt5", parallel_dist((R(2), R(4), R(-8)), (R(1), R(2), R(-2))) == 2 / sp.sqrt(5))
ok("B3 k=-2: -2x+4y-8=0 is -2(x-2y+4), second x-2y-2: parallel", (-2, 4, -8) == tuple(-2 * v for v in (1, -2, 4)) and 4 != -2)
ok("B3 k=-2: distance 6/sqrt5", parallel_dist((R(-2), R(4), R(-8)), (R(1), R(-2), R(-2))) == 6 / sp.sqrt(5))
ok("B3 never coincide: coincide needs k/1 = 4/k = 8/2 = 4 -> k = 4 and k^2 = 4 contradict", all(sp.linsolve([kk * x + 4 * y - 8, x + kk * y - 2], x, y) == sp.EmptySet for kk in (2, -2)))
sol_b3 = sp.solve([1 * x + 4 * y - 8, x + 1 * y - 2], [x, y])
ok("B3 k=1 intersection (0,2)", (sol_b3[x], sol_b3[y]) == (0, 2))
# B4: foot of O on 2x-y+3=0
l4 = (R(2), R(-1), R(3))
F4 = foot(l4, P(0, 0))
ok("B4 foot (-6/5, 3/5)", F4 == (R(-6, 5), R(3, 5)))
ok("B4 foot on the line", on(l4, F4))
ok("B4 distance 3/sqrt5", pl(l4, P(0, 0)) == 3 / sp.sqrt(5))
ok("B4 distance equals |OF|", sp.simplify(dist(P(0, 0), F4) - 3 / sp.sqrt(5)) == 0)
O2 = (2 * F4[0] - 0, 2 * F4[1] - 0)
ok("B4 reflection O' = (-12/5, 6/5)", O2 == (R(-12, 5), R(6, 5)))
ok("B4 F is the midpoint of OO'", mid(P(0, 0), O2) == F4)
ok("B4 O' at the same distance from the line", pl(l4, O2) == pl(l4, P(0, 0)))
ok("B4 O'O perpendicular to line: slope of OO' is -1/2, line slope 2", (O2[1] / O2[0]) * 2 == -1)
# B5: pipeline 4x+3y=24, village (8,9)
l5 = (R(4), R(3), R(-24))
ok("B5 distance 7", pl(l5, P(8, 9)) == 7)
F5 = foot(l5, P(8, 9))
ok("B5 foot (12/5, 24/5)", F5 == (R(12, 5), R(24, 5)))
ok("B5 foot on the line", on(l5, F5))
ok("B5 point (6,0) of the line is farther: sqrt85", on(l5, P(6, 0)) and dist(P(8, 9), P(6, 0)) == sp.sqrt(85) and sp.sqrt(85) > 7)

# C1 [Bagrut summer 2024 moed A, q1 c]
K, L = P(3, 4), P(-5, 2)
ok("C1 M(-2,5) is outside both circles and MA^2 = MB^2 = 17",
   dist(P(-2, 5), K) ** 2 - 9 == 17 and dist(P(-2, 5), L) ** 2 - 1 == 17)
ml = sp.symbols("ml")
# the line of part a: MA = MB  <=>  MK^2 - 9 = ML^2 - 1
lhs = (x - 3) ** 2 + (y - 4) ** 2 - 9
rhs = (x + 5) ** 2 + (y - 2) ** 2 - 1
ok("C1 MK^2-9 = ML^2-1 reduces to 4x+y+3=0", sp.expand((rhs - lhs) - (16 * x + 4 * y + 12)) == 0)
lKL = line2(K, L)
ok("C1 line KL proportional to x-4y+13=0", on((R(1), R(-4), R(13)), K) and on((R(1), R(-4), R(13)), L))
ok("C1 slope of KL 1/4 and of the line from a is -4: perpendicular", R(1, 4) * (-4) == -1)
ok("C1 KL = 2sqrt17", dist(K, L) == 2 * sp.sqrt(17))
Mx = sp.symbols("Mx", real=True)
Mpt = (Mx, -4 * Mx - 3)
d_expr = (Mpt[0] - 4 * Mpt[1] + 13) / sp.sqrt(17)
ok("C1 distance numerator: x-4y+13 at (t,-4t-3) is 17t+25", sp.expand(Mpt[0] - 4 * Mpt[1] + 13 - (17 * Mx + 25)) == 0)
sols = sp.solve(sp.Eq(sp.Abs(17 * Mx + 25), 9), Mx)
ok("C1 |17t+25| = 9 gives t = -2 or -16/17", sorted(sols) == [R(-34, 17), R(-16, 17)] and R(-34, 17) == -2)
ok("C1 area with t=-2 is 9", area(K, L, P(-2, 5)) == 9)
ok("C1 M(-2,5) on 4x+y+3=0", 4 * (-2) + 5 + 3 == 0)
ok("C1 M(-2,5) above line KL: y > (x+13)/4 = 11/4", 5 > R(-2 + 13, 4))
M2 = (R(-16, 17), -4 * R(-16, 17) - 3)
ok("C1 other candidate (-16/17, 13/17) has area 9 but is below KL", M2[1] == R(13, 17) and area(K, L, M2) == 9 and M2[1] < (M2[0] + 13) / 4)

# C2 [syllabus ex. 6, Bagrut winter 2016]
cc = sp.symbols("cc", real=True)
solc = sp.solve(sp.Eq((1 - cc) ** 2 + 4**2, (-6 - cc) ** 2 + 3**2), cc)
ok("C2 centre (-2,0)", solc == [-2])
r2 = (1 + 2) ** 2 + 16
ok("C2 radius^2 = 25", r2 == 25 and (-6 + 2) ** 2 + 9 == 25)
ok("C2 circle meets x-axis at (3,0), (-7,0)", sorted(sp.solve((x + 2) ** 2 - 25, x)) == [-7, 3])
lAB2 = line2(P(1, 4), P(-6, 3))
ok("C2 line AB proportional to x-7y+27=0", on((R(1), R(-7), R(27)), P(1, 4)) and on((R(1), R(-7), R(27)), P(-6, 3)))
ok("C2 slope of AB is 1/7, of AD and BC is -7", R(1, 7) * (-7) == -1)
ok("C2 AD: 7x+y+49=0 through (-7,0); BC: 7x+y-21=0 through (3,0)", on((R(7), R(1), R(49)), P(-7, 0)) and on((R(7), R(1), R(-21)), P(3, 0)))
ok("C2 width = distance between AD and BC = 7sqrt2", parallel_dist((R(7), R(1), R(49)), (R(7), R(1), R(-21))) == 7 * sp.sqrt(2))
ok("C2 DC: x-7y+c=0 at distance sqrt2 from O gives c = 10 or -10", sorted(sp.solve(sp.Abs(cc) / sp.sqrt(50) - sp.sqrt(2), cc)) == [-10, 10])
ok("C2 c=10: D = (-353/50, 21/50) above x-axis (quadrant II)",
   sp.solve([7 * x + y + 49, x - 7 * y + 10], [x, y]) == {x: R(-353, 50), y: R(21, 50)})
ok("C2 c=-10: D has negative y (rejected)", sp.solve([7 * x + y + 49, x - 7 * y - 10], [x, y])[y] < 0)
ok("C2 c=10: C = (137/50, 91/50)", sp.solve([7 * x + y - 21, x - 7 * y + 10], [x, y]) == {x: R(137, 50), y: R(91, 50)})
ok("C2 c=10: A = (-37/5, 14/5) in quadrant II", sp.solve([7 * x + y + 49, x - 7 * y + 27], [x, y]) == {x: R(-37, 5), y: R(14, 5)})
ok("C2 c=10: B = (12/5, 21/5) in quadrant I", sp.solve([7 * x + y - 21, x - 7 * y + 27], [x, y]) == {x: R(12, 5), y: R(21, 5)})
ok("C2 height = distance between AB and DC = 17/sqrt50 = 17sqrt2/10", parallel_dist((R(1), R(-7), R(27)), (R(1), R(-7), R(10))) == 17 * sp.sqrt(2) / 10)
ok("C2 area = 7sqrt2 * 17sqrt2/10 = 119/5", sp.simplify(7 * sp.sqrt(2) * 17 * sp.sqrt(2) / 10) == R(119, 5))
Ar, Br, Cr, Dr = (R(-37, 5), R(14, 5)), (R(12, 5), R(21, 5)), (R(137, 50), R(91, 50)), (R(-353, 50), R(21, 50))
ok("C2 area from the vertices (shoelace) = 119/5", area(Ar, Br, Cr) + area(Ar, Cr, Dr) == R(119, 5))
ok("C2 ABCD is a rectangle: AB perpendicular AD", (Br[0] - Ar[0]) * (Dr[0] - Ar[0]) + (Br[1] - Ar[1]) * (Dr[1] - Ar[1]) == 0)

# C3 [syllabus ex. 5]: midsegment theorems with chosen axes
b_, p_, q_, h_ = sp.symbols("b p q h", positive=True)
Ac, Bc, Cc = (0, 0), (b_, 0), (p_, q_)
Mc = ((Ac[0] + Cc[0]) / 2, (Ac[1] + Cc[1]) / 2)
Nc = ((Bc[0] + Cc[0]) / 2, (Bc[1] + Cc[1]) / 2)
ok("C3.1 triangle: M and N have equal y, so MN is horizontal, parallel to AB", sp.simplify(Mc[1] - Nc[1]) == 0)
ok("C3.1 triangle: MN = b/2 = AB/2", sp.simplify(Nc[0] - Mc[0] - b_ / 2) == 0)
# trapezoid A(0,0), B(b,0), C(q,h), D(p,h) with q > p
At, Bt, Ct, Dt = (0, 0), (b_, 0), (q_, h_), (p_, h_)
Mt = ((At[0] + Dt[0]) / 2, (At[1] + Dt[1]) / 2)
Nt = ((Bt[0] + Ct[0]) / 2, (Bt[1] + Ct[1]) / 2)
ok("C3.2 trapezoid: MN horizontal at height h/2", sp.simplify(Mt[1] - Nt[1]) == 0 and sp.simplify(Mt[1] - h_ / 2) == 0)
ok("C3.2 trapezoid: MN = (AB+DC)/2 where DC = q-p", sp.simplify((Nt[0] - Mt[0]) - (b_ + (q_ - p_)) / 2) == 0)
# numeric instance: A(0,0), B(8,0), C(7,4), D(2,4): MN = (8+5)/2 = 13/2
Mn, Nn = (R(1), R(2)), (R(15, 2), R(2))
ok("C3.2 numeric instance: MN = 13/2 = (8+5)/2", Nn[0] - Mn[0] == R(13, 2) == R(8 + 5, 2))

# ---------- Comprehension check ----------
A, B = P(2, 1), P(8, 10)
ok("Q1 AP:PB = 1:2 -> P(4,4)", divide(A, B, 1, 2) == P(4, 4))
ok("Q1 the swapped-weights mistake gives (6,7), which is closer to B", divide(A, B, 2, 1) == P(6, 7))
ok("Q2 (0,0) to 3x-4y+10=0 is 2", pl((R(3), R(-4), R(10)), P(0, 0)) == 2)
ok("Q3 y=3x-1 and 6x-2y+5=0 (y=3x+5/2): parallel, not coinciding", sp.solve([3 * x - y - 1, 6 * x - 2 * y + 5], [x, y]) == [])
ok("Q4 x=1 and x=-4: distance 5", abs(1 - (-4)) == 5)
ok("Q5 Pythagoras: PQ^2 = PF^2 + FQ^2 for Q=(-1,2) on line of ex3", dist(P(3, 4), (R(-1), R(2))) ** 2 == dist(P(3, 4), (R(3, 5), R(4, 5))) ** 2 + dist((R(3, 5), R(4, 5)), (R(-1), R(2))) ** 2)
ok("Q6 2x+3y=6 and 4x+6y=12 coincide", (4, 6, -12) == tuple(2 * v for v in (2, 3, -6)))
ok("Q7 3x+4y+k=0 at distance 2 from O: k = 10 or -10", sorted(sp.solve(sp.Abs(k) / 5 - 2, k)) == [-10, 10])

print(f"\n{count} checks passed")
