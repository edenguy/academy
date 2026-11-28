"""Checks for lesson 01 (01-vectors-intro.md). Run: python3 -I 01-vectors-intro.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Vectors named u, v, w are free symbols; figures are also checked on a numeric instance.
"""
import sympy as sp

u, v, w, a, b, c = sp.symbols("u v w a b c")
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(x, y):
    return sp.expand(x - y) == 0


def polar(r, deg):
    t = sp.rad(deg)
    return sp.Matrix([r * sp.cos(t), r * sp.sin(t)])


# ---------- Solved examples ----------
# Example 1: box ABCDA'B'C'D', AB=u, AD=v, AA'=w (position vectors from A)
A, B, D, A1 = 0, u, v, w
C, B1, D1, C1 = u + v, u + w, v + w, u + v + w
ok("ex1 AC = u+v", same(C - A, u + v))
ok("ex1 BD = v-u", same(D - B, v - u))
ok("ex1 AC' = u+v+w", same(C1 - A, u + v + w))
ok("ex1 D'B = u-v-w", same(B - D1, u - v - w))
ok("ex1 D'C' = AB", same(C1 - D1, B - A))
ok("ex1 C'B = -v-w", same(B - C1, -v - w))

# Example 2: simplification
ok("ex2 3(u-2v)-2(u+v)+(1/2)(4v-2u) = -6v",
   same(3 * (u - 2 * v) - 2 * (u + v) + sp.Rational(1, 2) * (4 * v - 2 * u), -6 * v))

# Example 3: regular hexagon ABCDEF, centre O, OA=a, OB=b (numeric instance)
P = [polar(1, 60 * k) for k in range(6)]  # A..F
Av, Bv = P[0], P[1]
ok("ex3 OC = b-a", sp.simplify(P[2] - (Bv - Av)) == sp.zeros(2, 1))
ok("ex3 OD = -a", sp.simplify(P[3] + Av) == sp.zeros(2, 1))
ok("ex3 OE = -b", sp.simplify(P[4] + Bv) == sp.zeros(2, 1))
ok("ex3 OF = a-b", sp.simplify(P[5] - (Av - Bv)) == sp.zeros(2, 1))
ok("ex3 AB = b-a", sp.simplify((P[1] - P[0]) - (Bv - Av)) == sp.zeros(2, 1))
ok("ex3 BC = -a", sp.simplify((P[2] - P[1]) + Av) == sp.zeros(2, 1))
ok("ex3 CD = -b", sp.simplify((P[3] - P[2]) + Bv) == sp.zeros(2, 1))
ok("ex3 AD = -2a", sp.simplify((P[3] - P[0]) + 2 * Av) == sp.zeros(2, 1))

# Example 4: displacement 3 km east then 4 km north; two 10 N forces at 60 degrees
d = sp.Matrix([3, 0]) + sp.Matrix([0, 4])
ok("ex4a |3 east + 4 north| = 5", d.norm() == 5)
ok("ex4a direction 53.13 deg north of east",
   abs(sp.N(sp.deg(sp.atan2(4, 3))) - 53.13) < 0.005)
F1, F2 = polar(10, 0), polar(10, 60)
R = F1 + F2
ok("ex4b |F1+F2| = 10*sqrt(3)", sp.simplify(R.norm() - 10 * sp.sqrt(3)) == 0)
ok("ex4b 10*sqrt(3) ~ 17.32", abs(sp.N(10 * sp.sqrt(3)) - 17.32) < 0.005)
ok("ex4b resultant bisects the 60 deg angle", sp.simplify(sp.atan2(R[1], R[0]) - sp.rad(30)) == 0)

# Example 5 (programme, appendix 2, example 2): hiker
H = polar(7, 45) + polar(6, 300) + polar(8, 150)
ok("ex5 east component ~ 1.02", abs(sp.N(H[0]) - 1.02) < 0.005)
ok("ex5 north component ~ 3.75", abs(sp.N(H[1]) - 3.75) < 0.005)
ok("ex5 distance ~ 3.89 km", abs(sp.N(H.norm()) - 3.89) < 0.005)
ok("ex5 direction ~ 74.78 deg", abs(sp.N(sp.deg(sp.atan2(H[1], H[0]))) - 74.78) < 0.01)
# Not used in the lesson: the programme's printed answer to its second part ("about five metres").
miss = (polar(sp.Rational(389, 100), 74) - H).norm()
print(f"    note: programme example 2 part 2 recomputed = {sp.N(miss * 1000, 4)} m (not quoted in the lesson)")

# ---------- Practice, level A ----------
# A1: parallelogram ABCD with AB=u, AD=v, M the meeting point of the diagonals
A, B, D = 0, u, v
C = u + v
M = (A + C) / 2
ok("A1 AB = DC", same(B - A, C - D))
ok("A1 AD = BC, so AD = -CB", same(D - A, -(B - C)))
ok("A1 AM = MC", same(M - A, C - M))
ok("A1 MB = -MD", same(B - M, -(D - M)))
ok("A1 M is the midpoint of BD", same(M, (B + D) / 2))
# numeric: |AC| != |BD| in a non-rectangular parallelogram
U, V = sp.Matrix([4, 0]), sp.Matrix([1, 2])
ok("A1 |AC| != |BD| for u=(4,0), v=(1,2)", (U + V).norm() != (V - U).norm())

# A2: triangle rule with position vectors
pa, pb, pc, pp, pq, pr, pm, pn, pk = sp.symbols("pa pb pc pp pq pr pm pn pk")
ok("A2 AB+BC = AC", same((pb - pa) + (pc - pb), pc - pa))
ok("A2 PQ-PR = RQ", same((pq - pp) - (pr - pp), pq - pr))
ok("A2 AB+BC+CA = 0", same((pb - pa) + (pc - pb) + (pa - pc), 0))
ok("A2 MN+KM = KN", same((pn - pm) + (pm - pk), pn - pk))
ok("A2 AB-CB = AC", same((pb - pa) - (pb - pc), pc - pa))

# A3
ok("A3a 2(u+3v)-3(2u-v) = -4u+9v", same(2 * (u + 3 * v) - 3 * (2 * u - v), -4 * u + 9 * v))
ok("A3b (1/2)(4u-6v)+3v = 2u", same(sp.Rational(1, 2) * (4 * u - 6 * v) + 3 * v, 2 * u))
ok("A3c -(u-v)+2(u-v)-(v-u) = 2u-2v", same(-(u - v) + 2 * (u - v) - (v - u), 2 * u - 2 * v))

# A4: |u| = 6
ok("A4 |2u| = 12", abs(2) * 6 == 12)
ok("A4 |-(1/2)u| = 3", abs(sp.Rational(-1, 2)) * 6 == 3)
ok("A4 |0u| = 0", 0 * 6 == 0)
t = sp.symbols("t", real=True)
ok("A4 |t|*6 = 15 -> t = +-5/2", set(sp.solve(sp.Eq(sp.Abs(t) * 6, 15), t)) == {sp.Rational(5, 2), -sp.Rational(5, 2)})

# A5: 3x - 2u = x + 4v
x = sp.symbols("x")
ok("A5 x = u+2v", sp.solve(sp.Eq(3 * x - 2 * u, x + 4 * v), x) == [u + 2 * v])

# ---------- Practice, level B ----------
# B1: triangle ABC, AB=u, AC=v, M midpoint of BC
A, B, C = 0, u, v
M = (B + C) / 2
ok("B1 BC = v-u", same(C - B, v - u))
ok("B1 BM = (v-u)/2", same(M - B, (v - u) / 2))
ok("B1 AM = (u+v)/2", same(M - A, (u + v) / 2))

# B2: box, M midpoint of CC'
A, B, D, A1 = 0, u, v, w
C, B1, D1, C1 = u + v, u + w, v + w, u + v + w
M = (C + C1) / 2
ok("B2 BD' = -u+v+w", same(D1 - B, -u + v + w))
ok("B2 A'C = u+v-w", same(C - A1, u + v - w))
ok("B2 AM = u+v+w/2", same(M - A, u + v + w / 2))
ok("B2 MA' = -u-v+w/2", same(A1 - M, -u - v + w / 2))

# B3: trapezoid ABCD, AB=u, AD=v, DC=2u
A, B, D = 0, u, v
C = D + 2 * u
ok("B3 AC = 2u+v", same(C - A, 2 * u + v))
ok("B3 BC = u+v", same(C - B, u + v))
ok("B3 BD = v-u", same(D - B, v - u))
ok("B3 CA+AB+BD = CD = -2u", same((A - C) + (B - A) + (D - B), -2 * u))

# B4: boat 4 m/s across, current 3 m/s along, river 100 m wide
ok("B4 ground speed 5 m/s", sp.sqrt(4**2 + 3**2) == 5)
ok("B4 crossing time 25 s", sp.Rational(100, 4) == 25)
ok("B4 drift 75 m", 3 * sp.Rational(100, 4) == 75)
ok("B4 path length 125 m", 5 * sp.Rational(100, 4) == 125 and sp.sqrt(100**2 + 75**2) == 125)

# B5: equilibrium, F1 = 6 N east, F2 = 8 N north
F3 = -(sp.Matrix([6, 0]) + sp.Matrix([0, 8]))
ok("B5 |F3| = 10", F3.norm() == 10)
ok("B5 F3 points 53.13 deg south of west", abs(sp.N(sp.deg(sp.atan(sp.Rational(8, 6)))) - 53.13) < 0.005)

# B6 (proof): AB = DC  =>  AD = BC, with free position vectors
pd = sp.symbols("pd")
sol = sp.solve(sp.Eq(pb - pa, pc - pd), pd)[0]
ok("B6 AB=DC implies AD=BC", same((sol - pa), pc - pb))

# ---------- Practice, level C ----------
# C1 (programme, example 14): tetrahedron, a=AB, b=BC, c=AD
A = 0
B = a
C = a + b
D = c
ok("C1 AC = a+b", same(C - A, a + b))
ok("C1 BD = c-a", same(D - B, c - a))
ok("C1 CD = c-a-b", same(D - C, c - a - b))
ok("C1 AC+BD = AD+BC = b+c", same((C - A) + (D - B), (D - A) + (C - B)) and same((C - A) + (D - B), b + c))

# C2: regular hexagon ABCDEF, AB=u, BC=v (numeric instance)
P = [polar(1, 60 * k) for k in range(6)]
Uh, Vh = P[1] - P[0], P[2] - P[1]
Z = sp.zeros(2, 1)


def hx(i, j):
    return P[j] - P[i]


ok("C2 AD = 2v", sp.simplify(hx(0, 3) - 2 * Vh) == Z)
ok("C2 CD = v-u", sp.simplify(hx(2, 3) - (Vh - Uh)) == Z)
ok("C2 DE = -u", sp.simplify(hx(3, 4) + Uh) == Z)
ok("C2 EF = -v", sp.simplify(hx(4, 5) + Vh) == Z)
ok("C2 FA = u-v", sp.simplify(hx(5, 0) - (Uh - Vh)) == Z)
ok("C2 AC = u+v", sp.simplify(hx(0, 2) - (Uh + Vh)) == Z)
ok("C2 AE = 2v-u", sp.simplify(hx(0, 4) - (2 * Vh - Uh)) == Z)
ok("C2 CE = v-2u", sp.simplify(hx(2, 4) - (Vh - 2 * Uh)) == Z)
ok("C2 AC+AE = 3v = (3/2)AD", sp.simplify(hx(0, 2) + hx(0, 4) - 3 * Vh) == Z
   and sp.simplify(3 * Vh - sp.Rational(3, 2) * hx(0, 3)) == Z)

# C3 (programme, example 8): BH3 planar, NH3 as a regular tetrahedron
G = [polar(1, 90 + 120 * k) for k in range(3)]
ok("C3 BH3: three equal vectors at 120 deg sum to 0", sp.simplify(G[0] + G[1] + G[2]) == Z)
ok("C3 BH3: |a+b| = |a| and a+b = -c", sp.simplify((G[0] + G[1]).norm()) == 1 and sp.simplify(G[0] + G[1] + G[2]) == Z)
L = 1
Hs = [sp.Matrix([L / sp.sqrt(3) * sp.cos(sp.rad(90 + 120 * k)), L / sp.sqrt(3) * sp.sin(sp.rad(90 + 120 * k)), 0]) for k in range(3)]
N = sp.Matrix([0, 0, L * sp.sqrt(sp.Rational(2, 3))])
ok("C3 NH3 model: all six edges equal", all(sp.simplify((N - h).norm() - L) == 0 for h in Hs)
   and sp.simplify((Hs[0] - Hs[1]).norm() - L) == 0)
S = sum(((h - N) for h in Hs), sp.zeros(3, 1))
Gc = (Hs[0] + Hs[1] + Hs[2]) / 3
ok("C3 NH3: NA+NB+NC = 3*NG (N equidistant from A, B, C)", sp.simplify(S - 3 * (Gc - N)) == sp.zeros(3, 1))
ok("C3 NH3: sum is not zero (|sum| = sqrt(6)*|bond|)", sp.simplify(S.norm() - sp.sqrt(6) * L) == 0)

# ---------- Comprehension check ----------
ok("Q3 AB - AC = CB", same((pb - pa) - (pc - pa), pb - pc))
ok("Q4 |-3u| = 12 when |u| = 4", abs(-3) * 4 == 12)
ok("Q5 2(u-v)+3v-u = u+v", same(2 * (u - v) + 3 * v - u, u + v))
ok("Q6 5 N east + 12 N north -> 13 N", sp.sqrt(5**2 + 12**2) == 13)

print(f"\n{count} checks passed")
