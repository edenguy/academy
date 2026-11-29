"""Checks for lesson 14 (571-14-triangle-midsegment.md). Run: python3 -I 571-14-triangle-midsegment.py

Every numeric answer in the lesson is recomputed here and asserted.
Proofs are checked on concrete (or symbolic) coordinate instances.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


R = sp.Rational
P = sp.Point


def mid(X, Y):
    return P((X.x + Y.x) / 2, (X.y + Y.y) / 2)


def par(X1, Y1, X2, Y2):
    """Segments X1Y1 and X2Y2 are parallel."""
    u, v = Y1 - X1, Y2 - X2
    return sp.simplify(u.x * v.y - u.y * v.x) == 0


def perp(X1, Y1, X2, Y2):
    u, v = Y1 - X1, Y2 - X2
    return sp.simplify(u.x * v.x + u.y * v.y) == 0


def d(X, Y):
    return sp.sqrt(sp.simplify((X.x - Y.x) ** 2 + (X.y - Y.y) ** 2))


def meet(X1, Y1, X2, Y2):
    return sp.Line(X1, Y1).intersection(sp.Line(X2, Y2))[0]


def eq(u, v):
    return sp.simplify(u - v) == 0


p, q, r, s, t, u, v, w = sp.symbols("p q r s t u v w", real=True)

# ---------- Explanation ----------
# Theorem 1 (midsegment in a triangle), symbolic triangle A(p,q), B(0,0), C(r,0)
A, B, C = P(p, q), P(0, 0), P(r, 0)
D, E = mid(A, B), mid(A, C)
ok("thm1: DE parallel to BC", par(D, E, B, C))
ok("thm1: DE^2 = (BC/2)^2", eq((E.x - D.x) ** 2 + (E.y - D.y) ** 2, r**2 / 4))
# the construction in the proof: F with E the midpoint of DF; DBCF is a parallelogram
F = P(2 * E.x - D.x, 2 * E.y - D.y)
ok("thm1 proof: CF equals and is parallel to DB", eq((F - C).x, (B - D).x * -1) and eq((F - C).y, (B - D).y * -1))
# Theorem 2: line through D parallel to BC meets AC at its midpoint (concrete)
A, B, C = P(2, 6), P(0, 0), P(10, 0)
D = mid(A, B)
X = meet(D, D + (C - B), A, C)
ok("thm2: the parallel through a midpoint hits the midpoint", X == mid(A, C))
# Theorem 3: a segment parallel to BC and half as long is the midsegment
k = sp.symbols("k", positive=True)
Dk, Ek = A + k * (B - A), A + k * (C - A)
ok("thm3: half length forces k = 1/2", sp.solve(sp.Eq(d(Dk, Ek), d(B, C) / 2), k) == [R(1, 2)])
# Theorem 4 (trapezoid), symbolic: D(0,0), C(r,0), A(p,q), B(p+s,q)
D, C, A, B = P(0, 0), P(r, 0), P(p, q), P(p + s, q)
E, F = mid(A, D), mid(B, C)
ok("thm4: EF parallel to DC", par(E, F, D, C))
ok("thm4: EF = (AB + DC)/2 as signed lengths", eq(F.x - E.x, (s + r) / 2) and eq(F.y - E.y, 0))
# angle sum of a convex quadrilateral from the polygon formula
ok("polygon formula n=4 gives 360", 180 * (4 - 2) == 360)

# ---------- Solved examples ----------
# ex1: sides 10, 12, 14
AB, AC, BC = 10, 12, 14
ok("ex1: midsegments 7, 6, 5", (R(BC, 2), R(AC, 2), R(AB, 2)) == (7, 6, 5))
ok("ex1: perimeter 18, half of 36", 7 + 6 + 5 == 18 and AB + AC + BC == 36)
# concrete triangle with these sides: B(0,0), C(14,0), A from distances
x, y = sp.symbols("x y", real=True)
sol = [s_ for s_ in sp.solve([x**2 + y**2 - 100, (x - 14) ** 2 + y**2 - 144], [x, y]) if s_[1] > 0][0]
A, B, C = P(*sol), P(0, 0), P(14, 0)
D, E, F = mid(A, B), mid(A, C), mid(B, C)
ok("ex1: DE = 7, DF = 6, EF = 5 in coordinates", (d(D, E), d(D, F), d(E, F)) == (7, 6, 5))
ok("ex1b: ADFE is a parallelogram", par(D, F, A, E) and par(E, F, A, D))

# ex2: midpoints of any quadrilateral (symbolic)
A, B, C, D = P(0, 0), P(p, q), P(r, s), P(t, u)
K, L, M, N = mid(A, B), mid(B, C), mid(C, D), mid(D, A)
ok("ex2: KL parallel to AC and to NM", par(K, L, A, C) and par(N, M, A, C))
ok("ex2: KL = NM as vectors (parallelogram)", eq((L - K).x, (M - N).x) and eq((L - K).y, (M - N).y))

# ex3: trapezoid AB = 6, DC = 14
D, C, A, B = P(0, 0), P(14, 0), P(3, 4), P(9, 4)
E, F = mid(A, D), mid(B, C)
Pp, Q = meet(A, C, E, F), meet(B, D, E, F)
ok("ex3: EF = 10", d(E, F) == 10)
ok("ex3: P is the midpoint of AC, Q of BD", Pp == mid(A, C) and Q == mid(B, D))
ok("ex3: EP = 7, PF = 3", d(E, Pp) == 7 and d(Pp, F) == 3)
ok("ex3: EQ = 3, QP = 4", d(E, Q) == 3 and d(Q, Pp) == 4)
ok("ex3: order E, Q, P, F", E.x < Q.x < Pp.x < F.x)

# ex4: proof of the trapezoid theorem on the same trapezoid
G = meet(A, F, D, C)
ok("ex4: G beyond C on line DC", G.y == 0 and G.x > C.x)
ok("ex4: AF = GF and AB = GC", d(A, F) == d(G, F) and d(A, B) == d(G, C))
ok("ex4: EF = DG/2 = (AB + DC)/2", d(E, F) == d(D, G) / 2 == R(6 + 14, 2))

# ex5 [Bagrut 2023 summer A, Q1 b(1)]: D(0,0), C(c,0), A(a,h), B(a+b,h); ABHG parallelogram
a, b, c, h = sp.symbols("a b c h", positive=True)


def bagrut_2023(c_val):
    D, C, A, B = P(0, 0), P(c_val, 0), P(a, h), P(a + b, h)
    E, F = mid(A, D), mid(B, C)
    H, G = mid(A, C), mid(B, D)  # checked to lie on EF below
    return D, C, A, B, E, F, G, H


D, C, A, B, E, F, G, H = bagrut_2023(c)
ok("ex5: G and H (midpoints of the diagonals) lie on EF", eq(G.y, E.y) and eq(H.y, E.y))
# ABHG parallelogram <=> vector GH = vector AB <=> (c - b)/2 = b
cond = sp.solve(sp.Eq(H.x - G.x, b), c)
ok("ex5: the parallelogram condition is DC = 3AB", cond == [3 * b])
D, C, A, B, E, F, G, H = bagrut_2023(3 * b)
ok("ex5: ABHG is a parallelogram", eq((H - G).x, (B - A).x) and eq((H - G).y, (B - A).y))
ok("ex5: order E, G, H, F", sp.simplify(G.x - E.x) == b / 2 and sp.simplify(H.x - G.x) == b and sp.simplify(F.x - H.x) == b / 2)
ok("ex5: GH = 2EG", eq(H.x - G.x, 2 * (G.x - E.x)))

# ---------- Practice, level A ----------
ok("A1: BC = 18", 2 * 9 == 18)
A, B, C = P(4, 5), P(0, 0), P(18, 0)
D, E = mid(A, B), mid(A, C)
angADE = sp.acos(((A - D).dot(E - D)) / (d(A, D) * d(D, E)))
angABC = sp.acos(((A - B).dot(C - B)) / (d(A, B) * d(B, C)))
ok("A1: angle ADE equals angle ABC (corresponding angles)", eq(angADE, angABC) and d(D, E) == 9)
ok("A2: (7 + 15)/2 = 11", R(7 + 15, 2) == 11)
ok("A3: other base 15", sp.solve(sp.Eq((9 + x) / 2, 12), x) == [15])
ok("A4: perimeter of ABM = 21", 8 + R(10, 2) + R(16, 2) == 21)
ok("A4: such a parallelogram exists (triangle 8, 5, 8)", 5 + 8 > 8 and 8 + 8 > 5)
A, B, C = P(0, 12), P(-5, 0), P(5, 0)
ok("A5: median to the base is perpendicular (instance 13, 13, 10)", d(A, B) == d(A, C) == 13 and perp(A, mid(B, C), B, C))

# ---------- Practice, level B ----------
# B1: AC = 18, BC = 10
A, B, C = P(0, 0), P(12, 8), P(18, 0)
ok("B1: instance has AC = 18, BC = 10", d(A, C) == 18 and d(B, C) == 10)
D = mid(A, B)
E = meet(D, D + (C - B), A, C)
ok("B1: AE = 9, DE = 5", d(A, E) == 9 and d(D, E) == 5)
# B2: EF = 13, EP = 9
DC, PF = 2 * 9, 13 - 9
ok("B2: DC = 18, AB = 8", DC == 18 and 2 * PF == 8 and R(8 + 18, 2) == 13)
# B3: rectangle midpoints form a rhombus (symbolic sides)
A, B, C, D = P(0, 0), P(p, 0), P(p, q), P(0, q)
K, L, M, N = mid(A, B), mid(B, C), mid(C, D), mid(D, A)
sq = lambda X, Y: sp.expand((X.x - Y.x) ** 2 + (X.y - Y.y) ** 2)
ok("B3: KL = LM = MN = NK", sq(K, L) == sq(L, M) == sq(M, N) == sq(N, K))
# B4: triangles ADE and DBF (symbolic triangle)
A, B, C = P(p, q), P(0, 0), P(r, 0)
D, E, F = mid(A, B), mid(A, C), mid(B, C)
ok("B4: AD = DB, DE = BF, AE = DF", sq(A, D) == sq(D, B) and sq(D, E) == sq(B, F) and sq(A, E) == sq(D, F))

# ---------- Practice, level C ----------
# C1 [Bagrut 2023 summer A, Q1 b(2)]
D, C, A, B, E, F, G, H = bagrut_2023(3 * b)
M = meet(A, G, D, H)
ok("C1: M is the midpoint of DH", eq(M.x, mid(D, H).x) and eq(M.y, mid(D, H).y))
ok("C1: AG parallel to BH", par(A, G, B, H))
# C2: GH = (DC - AB)/2, symbolic with AB = s < DC = r
D, C, A, B = P(0, 0), P(r, 0), P(p, q), P(p + s, q)
E, G, H = mid(A, D), mid(B, D), mid(A, C)
ok("C2a: GH = (DC - AB)/2", eq(H.x - G.x, (r - s) / 2) and eq(H.y - G.y, 0))
ok("C2a: EG = AB/2, EH = DC/2", eq(G.x - E.x, s / 2) and eq(H.x - E.x, r / 2))
ok("C2b: DC = 17, AB = 7", sp.solve([x - y - 10, x + y - 24], [x, y]) == {x: 17, y: 7})
# C3: AF = AC/3, symbolic triangle
A, B, C = P(p, q), P(0, 0), P(r, 0)
D = mid(B, C)
E = mid(A, D)
F = meet(B, E, A, C)
ok("C3: F = A + (C - A)/3", eq(F.x, A.x + (C.x - A.x) / 3) and eq(F.y, A.y + (C.y - A.y) / 3))
G = meet(D, D + (F - B), A, C)
ok("C3: G is the midpoint of FC and F of AG", eq(G.x, mid(F, C).x) and eq(G.y, mid(F, C).y) and eq(F.x, mid(A, G).x))

# ---------- Self-check ----------
ok("Q1: BC = 13", 2 * R(13, 2) == 13 and R(13, 2) == R("6.5"))
ok("Q2: parts 2 and 5, sum 7", (R(4, 2), R(10, 2)) == (2, 5) and R(4 + 10, 2) == 7)

print(f"\n{count} checks passed")
