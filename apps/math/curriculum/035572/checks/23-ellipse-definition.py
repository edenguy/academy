"""Checks for lesson 23 (23-ellipse-definition.md). Run: python3 -I 23-ellipse-definition.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
The ellipse is the locus PF1 + PF2 = 2a; the canonical equation is x^2/a^2 + y^2/b^2 = 1
with b^2 = a^2 - c^2. Distances use the distance formula, so no result is taken from the
equation it is meant to confirm.
"""
import sympy as sp

x, y, a, b, c, k, r, t = sp.symbols("x y a b c k r t", positive=True)
X, Y = sp.symbols("X Y", real=True)
R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def dist(P, Q):
    """Distance between points P and Q."""
    return sp.sqrt(sp.simplify((P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2))


def on_ell(P, A2, B2):
    """Is P on x^2/A2 + y^2/B2 = 1 ?"""
    return sp.simplify(sp.sympify(P[0]) ** 2 / sp.sympify(A2) + sp.sympify(P[1]) ** 2 / sp.sympify(B2) - 1) == 0


# ---------------------------------------------------------------- section 3: the derivation
# d1^2 - d2^2 = 4 c x for F1(-c,0), F2(c,0)
d1sq = (X + c) ** 2 + Y ** 2
d2sq = (X - c) ** 2 + Y ** 2
ok("derivation: d1^2 - d2^2 = 4cx", sp.expand(d1sq - d2sq - 4 * c * X) == 0)
# if d1 + d2 = 2a then d1 - d2 = 2cx/a, so d1 = a + cx/a and d2 = a - cx/a
ok("derivation: d1 = a + cx/a and d2 = a - cx/a give d1 + d2 = 2a and d1 - d2 = 2cx/a",
   sp.simplify((a + c * X / a) + (a - c * X / a) - 2 * a) == 0
   and sp.simplify((a + c * X / a) - (a - c * X / a) - 2 * c * X / a) == 0)
# squaring d1 = a + cx/a gives the canonical equation (b^2 = a^2 - c^2)
lhs = sp.expand(d1sq - (a + c * X / a) ** 2)
canon = sp.expand((X ** 2 / a ** 2 + Y ** 2 / (a ** 2 - c ** 2) - 1) * (a ** 2 - c ** 2))
ok("derivation: (x+c)^2+y^2-(a+cx/a)^2 = (a^2-c^2)(x^2/a^2 + y^2/(a^2-c^2) - 1)",
   sp.simplify(lhs - canon) == 0)
# converse: on the canonical ellipse, d1^2 = (a + cx/a)^2
Y2 = (a ** 2 - c ** 2) * (1 - X ** 2 / a ** 2)
ok("converse: y^2 = b^2 (1 - x^2/a^2) gives d1^2 = (a + cx/a)^2",
   sp.simplify(d1sq.subs(Y ** 2, Y2) - (a + c * X / a) ** 2) == 0)
ok("converse: ... and d2^2 = (a - cx/a)^2",
   sp.simplify(d2sq.subs(Y ** 2, Y2) - (a - c * X / a) ** 2) == 0)
# the right triangle O D F2: D(0,b), DF2 = a
ok("right triangle O D F2: DF2^2 = b^2 + c^2 = a^2 when b^2 = a^2 - c^2",
   sp.simplify(((0 - c) ** 2 + (sp.sqrt(a ** 2 - c ** 2)) ** 2) - a ** 2) == 0)
# focal chord: at x = c, y^2 = b^4/a^2
ok("chord through a focus: x = c gives y = b^2/a (so length 2b^2/a)",
   sp.simplify(Y2.subs(X, c) - ((a ** 2 - c ** 2) ** 2) / a ** 2) == 0)
# a - c <= a + cx/a <= a + c for |x| <= a
ok("distance to F1 ranges over [a-c, a+c]: endpoints at x = -a and x = a",
   sp.simplify((a + c * X / a).subs(X, -a) - (a - c)) == 0
   and sp.simplify((a + c * X / a).subs(X, a) - (a + c)) == 0)
# y-axis foci: swapping roles of x and y
ok("foci on y-axis: distance from (x,y) to (0,+-c) equals distance from (y,x) to (+-c,0)",
   sp.simplify(X ** 2 + (Y + c) ** 2 - ((Y + c) ** 2 + X ** 2)) == 0
   and sp.simplify((X ** 2 + (Y - c) ** 2) - d2sq.xreplace({X: Y, Y: X})) == 0)

# ---------------------------------------------------------------- section 6: compression
# circle x^2 + y^2 = a^2, image (x, (b/a) y): (x')^2/a^2 + (y')^2/b^2 = 1
xp, yp = sp.symbols("xp yp", real=True)
pre = (xp, yp * a / b)
ok("compression: preimage of (x',y') on circle x^2+y^2=a^2 gives x'^2/a^2 + y'^2/b^2 = 1",
   sp.simplify((pre[0] ** 2 + pre[1] ** 2 - a ** 2) / a ** 2 - (xp ** 2 / a ** 2 + yp ** 2 / b ** 2 - 1)) == 0)

# ---------------------------------------------------------------- example 1
# foci (+-3,0), sum 10
a1, c1 = 5, 3
b1sq = a1 ** 2 - c1 ** 2
ok("E1 a = 5, c = 3, b^2 = 16", b1sq == 16)
ok("E1 point (0,4) on x^2/25 + y^2/16 = 1", on_ell((0, 4), 25, 16))
ok("E1 (0,4): distances to foci are 5 and 5, sum 10",
   dist((0, 4), (3, 0)) == 5 and dist((0, 4), (-3, 0)) == 5)
P = (3, R(16, 5))
ok("E1 point (3, 16/5) on the ellipse", on_ell(P, 25, 16))
ok("E1 (3, 16/5): PF2 = 16/5, PF1 = 34/5, sum 10",
   dist(P, (3, 0)) == R(16, 5) and dist(P, (-3, 0)) == R(34, 5)
   and dist(P, (3, 0)) + dist(P, (-3, 0)) == 10)
ok("E1 2a = 10 > 2c = 6", 10 > 6)

# ---------------------------------------------------------------- example 2
# foci (0,+-5), sum 26
a2, c2 = 13, 5
b2sq = a2 ** 2 - c2 ** 2
ok("E2 a = 13, c = 5, b = 12", b2sq == 144)
P = (R(144, 13), 5)
ok("E2 point (144/13, 5) on x^2/144 + y^2/169 = 1", on_ell(P, 144, 169))
ok("E2 PF to (0,5) = 144/13, to (0,-5) = 194/13, sum 26",
   dist(P, (0, 5)) == R(144, 13) and dist(P, (0, -5)) == R(194, 13)
   and dist(P, (0, 5)) + dist(P, (0, -5)) == 26)

# ---------------------------------------------------------------- example 3 (compression / stretching)
ok("E3a circle x^2+y^2=25 compressed by 3/5: a = 5, b = 3, c = 4", 5 ** 2 - 3 ** 2 == 4 ** 2)
ok("E3a image of (3,4) is (3, 12/5), on x^2/25 + y^2/9 = 1", on_ell((3, R(3, 5) * 4), 25, 9))
ok("E3a (3,12/5): distances to (+-4,0) sum to 10",
   dist((3, R(12, 5)), (4, 0)) + dist((3, R(12, 5)), (-4, 0)) == 10)
ok("E3b circle x^2+y^2=9 stretched by 2: x^2/9 + y^2/36 = 1", on_ell((0, 6), 9, 36) and on_ell((3, 0), 9, 36))
ok("E3b image of (0,3) is (0,6); image of (3,0) is (3,0)", 2 * 3 == 6)
ok("E3b a = 6 on y-axis, c^2 = 36 - 9 = 27, c = 3 sqrt(3)", sp.sqrt(27) == 3 * sp.sqrt(3))
ok("E3b image of (3/2, 3 sqrt(3)/2) is (3/2, 3 sqrt(3)) on the ellipse",
   on_ell((R(3, 2), 3 * sp.sqrt(3)), 9, 36) and sp.simplify(R(3, 2) ** 2 + (3 * sp.sqrt(3) / 2) ** 2 - 9) == 0)

# ---------------------------------------------------------------- example 4 (syllabus, Earth)
dmin, dmax = R(1471, 10), R(1521, 10)
sum_ = dmin + dmax
a4 = sum_ / 2
c4 = (dmax - dmin) / 2
ok("E4 constant sum = 299.2", sum_ == R(2992, 10))
ok("E4 a = 149.6", a4 == R(1496, 10))
ok("E4 c = 2.5 and a - c = 147.1, a + c = 152.1", c4 == R(5, 2) and a4 - c4 == dmin and a4 + c4 == dmax)
b4sq = a4 ** 2 - c4 ** 2
ok("E4 b^2 = 22373.91", b4sq == R(2237391, 100))
ok("E4 b = 149.58 (to 2 decimals)", round(float(sp.sqrt(b4sq)), 2) == 149.58)
ok("E4 b < a (semi-minor shorter than semi-major)", sp.sqrt(b4sq) < a4)

# ---------------------------------------------------------------- example 5 (Bagrut winter 2023 Q1 a)
bs = sp.symbols("bs", positive=True)
sol = sp.solve(sp.Eq(9, 2 * bs ** 2), bs)
ok("E5 square F1D1F2D2 means c = b, so a^2 = 9 = 2 b^2", sol == [3 * sp.sqrt(2) / 2])
ok("E5 b^2 = 4.5", R(9, 2) == sp.Rational(45, 10))
ok("E5 b = 3/sqrt(2) = 3 sqrt(2)/2", sp.simplify(3 / sp.sqrt(2) - 3 * sp.sqrt(2) / 2) == 0)
b5 = 3 * sp.sqrt(2) / 2
c5 = sp.sqrt(9 - b5 ** 2)
ok("E5 c = b (consistency)", sp.simplify(c5 - b5) == 0)
ok("E5 foci on x-axis requires b^2 < 9", b5 ** 2 < 9)
F1, F2, D1, D2 = (-c5, 0), (c5, 0), (0, b5), (0, -b5)
side = dist(F1, D1)
ok("E5 side F1D1 = 3 = a", sp.simplify(side - 3) == 0)
ok("E5 all four sides equal 3",
   all(sp.simplify(s - 3) == 0 for s in [dist(D1, F2), dist(F2, D2), dist(D2, F1)]))
ok("E5 diagonals equal: F1F2 = D1D2 = 3 sqrt(2)",
   sp.simplify(dist(F1, F2) - dist(D1, D2)) == 0 and sp.simplify(dist(F1, F2) - 3 * sp.sqrt(2)) == 0)
ok("E5 area = side^2 = 9", sp.simplify(side ** 2 - 9) == 0)
ok("E5 area = d^2/2 = 9", sp.simplify(dist(F1, F2) ** 2 / 2 - 9) == 0)

# ---------------------------------------------------------------- example 6 (Bagrut winter 2026 Q1 a)
A = (1, 3)
c6sq = R(64, 10)
tt = sp.symbols("tt", real=True)
roots = sp.solve(sp.Eq(1 / tt + 9 / (tt - c6sq), 1), tt)
ok("E6 quadratic t^2 - 16.4 t + 6.4 = 0", sp.expand((tt - 16) * (tt - R(2, 5))) == tt ** 2 - R(164, 10) * tt + R(64, 10))
ok("E6 roots t = 16 and t = 2/5", sorted(roots) == [R(2, 5), 16])
ok("E6 t = 2/5 rejected: 2/5 < c^2 = 6.4 so b^2 < 0", R(2, 5) < c6sq)
a6sq = 16
b6sq = a6sq - c6sq
ok("E6 b^2 = 9.6 = 48/5", b6sq == R(48, 5))
ok("E6 A(1,3) on x^2/16 + y^2/9.6 = 1", on_ell(A, 16, b6sq))
ok("E6 focus (sqrt(6.4),0): c^2 = a^2 - b^2", a6sq - b6sq == c6sq)
c6 = sp.sqrt(c6sq)
sumA = dist(A, (c6, 0)) + dist(A, (-c6, 0))
ok("E6 alternative: AF1 + AF2 = 8 = 2a", sp.simplify(sumA - 8) == 0)
ok("E6 alternative: (AF1+AF2)^2 = 32.8 + 2 sqrt(243.36) = 64, sqrt(243.36) = 15.6",
   sp.sqrt(R(24336, 100)) == R(156, 10) and R(328, 10) + 2 * R(156, 10) == 64)
ok("E6 16.4^2 - 4*6.4 = 243.36", R(164, 10) ** 2 - 4 * R(64, 10) == R(24336, 100))
ok("E6 equation as fraction: x^2/16 + 5y^2/48 = 1", sp.simplify(x ** 2 / 16 + y ** 2 / R(48, 5) - (x ** 2 / 16 + 5 * y ** 2 / 48)) == 0)

# ---------------------------------------------------------------- exercises, level a
# a1: foci (+-12,0), sum 26
ok("a1 a = 13, c = 12, b = 5", 13 ** 2 - 12 ** 2 == 5 ** 2)
ok("a1 (0,5) on x^2/169 + y^2/25 = 1 with distances 13 and 13", on_ell((0, 5), 169, 25)
   and dist((0, 5), (12, 0)) == 13 and dist((0, 5), (-12, 0)) == 13)
# a2: x^2/49 + y^2/25 = 1
ok("a2 c^2 = 24, c = 2 sqrt(6), sum 14", sp.sqrt(49 - 25) == 2 * sp.sqrt(6))
ok("a2 foci (+-2sqrt6, 0): (0,5) at distance 7 from each, sum 14",
   sp.simplify(dist((0, 5), (2 * sp.sqrt(6), 0)) - 7) == 0)
# a3: x^2/16 + y^2/25 = 1
ok("a3 foci on y-axis, c^2 = 25 - 16 = 9, foci (0,+-3), sum 10", 25 - 16 == 9)
ok("a3 (4,0) on the ellipse: distances to (0,+-3) are 5 and 5", on_ell((4, 0), 16, 25)
   and dist((4, 0), (0, 3)) == 5 and dist((4, 0), (0, -3)) == 5)
# a4: x^2/36 + y^2/20 = 1, foci (+-4,0)
ok("a4 c^2 = 36 - 20 = 16", 36 - 20 == 16)
ok("a4 A(3, sqrt15) on the ellipse", on_ell((3, sp.sqrt(15)), 36, 20))
ok("a4 B(2,4) not on the ellipse (value 41/45 < 1, inside)", sp.simplify(R(4, 36) + R(16, 20)) == R(41, 45) and R(41, 45) < 1)
ok("a4 C(-6,0) on the ellipse", on_ell((-6, 0), 36, 20))
ok("a4 A: distances to (+-4,0) are 4 and 8, sum 12 = 2a",
   dist((3, sp.sqrt(15)), (4, 0)) == 4 and dist((3, sp.sqrt(15)), (-4, 0)) == 8)
# a5: Bagrut summer 2023 Q1 a
ok("a5 c^2 = 144 - (144 - 4k^2) = 4k^2, c = 2k", sp.simplify(144 - (144 - 4 * k ** 2) - 4 * k ** 2) == 0 and sp.simplify(sp.sqrt(4 * k ** 2) - 2 * k) == 0)
ok("a5 0 < k < 6 gives 0 < 144 - 4k^2 < 144 (so foci on x-axis)",
   all(0 < 144 - 4 * kk ** 2 < 144 for kk in [R(1, 10), 1, 3, R(59, 10)]))

# ---------------------------------------------------------------- level b
# b1: circle x^2+y^2=36 compressed by 2/3
ok("b1 a = 6, b = 4, c^2 = 20, c = 2 sqrt(5)", 36 - 16 == 20 and sp.sqrt(20) == 2 * sp.sqrt(5))
ok("b1 (sqrt20, 4) on the circle", sp.sqrt(20) ** 2 + 4 ** 2 == 36)
ok("b1 image (sqrt20, 8/3) on x^2/36 + y^2/16 = 1", on_ell((sp.sqrt(20), R(8, 3)), 36, 16))
ok("b1 b = (2/3) * 6 = 4", R(2, 3) * 6 == 4)
# b2: foci (+-3,0), through (0,4)
ok("b2 b = 4, c = 3, a^2 = 25", 4 ** 2 + 3 ** 2 == 25)
ok("b2 (0,4) at distance 5 from each focus, so 2a = 10", dist((0, 4), (3, 0)) == 5 and dist((0, 4), (-3, 0)) == 5)
# b3: foci (0,+-4), through (9/5, 4)
P = (R(9, 5), 4)
ok("b3 distances to (0,4) and (0,-4): 9/5 and 41/5, sum 10", dist(P, (0, 4)) == R(9, 5)
   and dist(P, (0, -4)) == R(41, 5) and dist(P, (0, 4)) + dist(P, (0, -4)) == 10)
ok("b3 a = 5, b^2 = 25 - 16 = 9, x^2/9 + y^2/25 = 1 contains P", on_ell(P, 9, 25))
# b4: x^2/25 + y^2/9 = 1, points with x = -3
ok("b4 x = -3: y^2 = 144/25", 9 * (1 - R(9, 25)) == R(144, 25))
Pb = (-3, R(12, 5))
ok("b4 distances 13/5 (to (-4,0)) and 37/5 (to (4,0))", dist(Pb, (-4, 0)) == R(13, 5) and dist(Pb, (4, 0)) == R(37, 5))
ok("b4 formulas: a + cx/a = 5 - 12/5 = 13/5 and a - cx/a = 5 + 12/5 = 37/5",
   5 + 4 * (-3) / R(5) == R(13, 5) and 5 - 4 * (-3) / R(5) == R(37, 5))
# b5: x^2/100 + y^2/36 = 1: min / max distance from focus
ok("b5 c = 8, distances to F2(8,0) range from a - c = 2 to a + c = 18", 100 - 36 == 64 and 10 - 8 == 2 and 10 + 8 == 18)
ok("b5 (10,0) at distance 2 and (-10,0) at distance 18 from F2",
   dist((10, 0), (8, 0)) == 2 and dist((-10, 0), (8, 0)) == 18)
ok("b5 no point at distance 1 from F2 (1 < a - c = 2); distance 10 gives x = 0, points (0,+-6)",
   1 < 10 - 8 and sp.solve(sp.Eq(10 - R(4, 5) * X, 10), X) == [0]
   and on_ell((0, 6), 100, 36) and dist((0, 6), (8, 0)) == 10 and dist((0, -6), (8, 0)) == 10)
ok("a2 intercepts (+-7,0), (0,+-5) on x^2/49 + y^2/25 = 1", on_ell((7, 0), 49, 25) and on_ell((0, -5), 49, 25))
ok("a5 F1(2k,0), F2(-2k,0): the point (0, sqrt(144-4k^2)) is at distance 12 = a from each (k = 1, 3, 5)",
   all(dist((0, sp.sqrt(144 - 4 * kk ** 2)), (2 * kk, 0)) == 12 and dist((0, sp.sqrt(144 - 4 * kk ** 2)), (-2 * kk, 0)) == 12
       for kk in [1, 3, 5]))
ok("q2 (0,8) on x^2/100 + y^2/64 = 1 at distance 10 from (+-6,0)", on_ell((0, 8), 100, 64) and dist((0, 8), (6, 0)) == 10)
ok("q4 image of (0,6) under factor 1/3 is (0,2), on x^2/36 + y^2/4 = 1", on_ell((0, R(1, 3) * 6), 36, 4))

# ---------------------------------------------------------------- level c
# c1: focus (3,0), through (3, 16/5), canonical
Pc = (3, R(16, 5))
ok("c1 distance method: PF2 = 16/5, PF1 = 34/5, 2a = 10", dist(Pc, (3, 0)) == R(16, 5)
   and dist(Pc, (-3, 0)) == R(34, 5) and R(16, 5) + R(34, 5) == 10)
ok("c1 a^2 = 25, b^2 = 16", 5 ** 2 - 3 ** 2 == 16)
roots1 = sp.solve(sp.Eq(9 / tt + R(256, 25) / (tt - 9), 1), tt)
ok("c1 quadratic in t = a^2 has roots 25 and 81/25", sorted(roots1) == [R(81, 25), 25])
ok("c1 t = 81/25 = 3.24 rejected (< c^2 = 9)", R(81, 25) < 9)
ok("c1 t^2 - 28.24 t + 81 = 0", sp.expand((tt - 25) * (tt - R(81, 25))) == tt ** 2 - R(2824, 100) * tt + 81)
ok("c1 point (3,16/5) on x^2/25 + y^2/16 = 1", on_ell(Pc, 25, 16))
# c2: perimeter and product
ok("c2 perimeter F1PF2 = 2a + 2c = 18 for x^2/25+y^2/9=1 (P=(0,3): 5+5+8)",
   dist((0, 3), (4, 0)) + dist((0, 3), (-4, 0)) + 8 == 18)
Pp = (R(5, 2), 3 * sp.sqrt(3) / 2)
ok("c2 second point on ellipse, perimeter 18",
   on_ell(Pp, 25, 9) and sp.simplify(dist(Pp, (4, 0)) + dist(Pp, (-4, 0)) + 8 - 18) == 0)
ok("c2 product identity PF1*PF2 + OP^2 = a^2 + b^2 (symbolic)",
   sp.simplify(((a + c * X / a) * (a - c * X / a) + X ** 2 + Y2.subs(Y ** 2, Y ** 2)) - (a ** 2 + (a ** 2 - c ** 2))) == 0)
ok("c2 product identity numeric at (5/2, 3sqrt3/2): PF1*PF2 + OP^2 = 34",
   sp.simplify(dist(Pp, (4, 0)) * dist(Pp, (-4, 0)) + Pp[0] ** 2 + Pp[1] ** 2 - 34) == 0)
ok("c2 numeric: PF1 = 7, PF2 = 3 at (5/2, 3sqrt3/2)",
   sp.simplify(dist(Pp, (-4, 0)) - 7) == 0 and sp.simplify(dist(Pp, (4, 0)) - 3) == 0)
# c3: r = 4, foci (+-2,0)
ok("c3 b^2 = 16 - 4 = 12, k = b/a = sqrt(3)/2", sp.simplify(sp.sqrt(12) / 4 - sp.sqrt(3) / 2) == 0)
ok("c3 general: k = sqrt(1 - c^2/r^2)", sp.simplify(sp.sqrt(r ** 2 - c ** 2) / r - sp.sqrt(1 - c ** 2 / r ** 2)) == 0)
ok("c3 (2, 2sqrt3) on the circle, image (2,3) on x^2/16 + y^2/12 = 1",
   2 ** 2 + (2 * sp.sqrt(3)) ** 2 == 16 and on_ell((2, sp.sqrt(3) / 2 * 2 * sp.sqrt(3)), 16, 12))
ok("c3 (2,3): distances to (+-2,0) are 3 and 5, sum 8 = 2a", dist((2, 3), (2, 0)) == 3 and dist((2, 3), (-2, 0)) == 5)

# ---------------------------------------------------------------- quiz
ok("q2 foci (+-6,0), sum 20: a = 10, c = 6, b = 8", 10 ** 2 - 6 ** 2 == 8 ** 2)
ok("q3 x^2/9+y^2/25=1: c = 4, foci (0,+-4), sum 10", 25 - 9 == 16)
ok("q4 x^2/36 + y^2/4 = 1: c^2 = 32, c = 4 sqrt(2)", 36 - 4 == 32 and sp.sqrt(32) == 4 * sp.sqrt(2))
Pq = (R(5, 2), 3 * sp.sqrt(3) / 2)
ok("q5 PF2 = 5 - 4x/5 = 3 gives x = 5/2; y^2 = 27/4", 5 - 4 * R(5, 2) / 5 == 3 and 9 * (1 - R(1, 4)) == R(27, 4))
ok("q5 PF1 = 7 (distance formula)", sp.simplify(dist(Pq, (-4, 0)) - 7) == 0)
ok("q6 (5,0) on x^2/25+y^2/9=1 but (0,5) is not (value 25/9 != 1)", on_ell((5, 0), 25, 9) and not on_ell((0, 5), 25, 9))

# ---------------------------------------------------------------- common mistakes
ok("mistake: foci (+-5,0), sum 8 < 10 gives no ellipse (triangle inequality)", 8 < 10)
ok("mistake: foci (+-5,0), sum 10 gives only the segment F1F2: (0,y) has PF1+PF2 > 10 for y != 0",
   dist((0, 1), (5, 0)) + dist((0, 1), (-5, 0)) > 10 and dist((3, 0), (5, 0)) + dist((3, 0), (-5, 0)) == 10)

print(f"\n{count} checks passed")
