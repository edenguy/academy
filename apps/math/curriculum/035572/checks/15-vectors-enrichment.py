"""Checks for lesson 15 (15-vectors-enrichment.md). Run: python3 -I 15-vectors-enrichment.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Vectors in R^n are sympy column matrices; symbolic laws are checked on free symbols.
"""
import itertools

import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def V(*xs):
    return sp.Matrix(xs)


def dot(p, q):
    return sum(a * b for a, b in zip(p, q))


def norm(p):
    return sp.sqrt(dot(p, p))


def cosang(p, q):
    return dot(p, q) / (norm(p) * norm(q))


def deg(c):
    return float(sp.deg(sp.acos(c)))


Z3 = sp.zeros(3, 1)

# ---------- Section 3: the relation "same length and same direction" on a box ----------
# Box ABCDA'B'C'D' with AB=u, AD=v, AA'=w; use a concrete 2x3x5 box.
P = {
    "A": V(0, 0, 0), "B": V(2, 0, 0), "C": V(2, 3, 0), "D": V(0, 3, 0),
    "A1": V(0, 0, 5), "B1": V(2, 0, 5), "C1": V(2, 3, 5), "D1": V(0, 3, 5),
}
edges = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"),
         ("A1", "B1"), ("B1", "C1"), ("C1", "D1"), ("D1", "A1"),
         ("A", "A1"), ("B", "B1"), ("C", "C1"), ("D", "D1")]
directed = edges + [(q, p) for p, q in edges]
vec = {e: P[e[1]] - P[e[0]] for e in directed}
classes = {}
for e in directed:
    classes.setdefault(tuple(vec[e]), []).append(e)
ok("ex1 24 directed edges fall into 6 classes", len(directed) == 24 and len(classes) == 6)
ok("ex1 every class has 4 directed edges", all(len(c) == 4 for c in classes.values()))
cls_u = classes[tuple(P["B"] - P["A"])]
ok("ex1 class of AB = {AB, DC, A'B', D'C'}",
   sorted(cls_u) == sorted([("A", "B"), ("D", "C"), ("A1", "B1"), ("D1", "C1")]))
ok("ex1 class of BA is the opposite class", tuple(-(P["B"] - P["A"])) in classes
   and ("B", "A") in classes[tuple(P["A"] - P["B"])])

# ---------- Section 4: swap lemma on random concrete instances ----------
import random

random.seed(7)
for _ in range(200):
    A = V(*[random.randint(-9, 9) for _ in range(3)])
    d = V(*[random.randint(-9, 9) for _ in range(3)])
    s = V(*[random.randint(-9, 9) for _ in range(3)])
    B = A + d
    A1 = A + s
    B1 = A1 + d          # AB ~ A'B'
    assert B1 - B == A1 - A  # AA' ~ BB'
ok("lemma: AB~A'B' implies AA'~BB' (200 random instances)", True)


def equiv(p, q, r, w):
    """pq ~ rw by the lesson's definition: same length, and (if non-zero) parallel with the same sense."""
    a, b = q - p, w - r
    if dot(a, a) != dot(b, b):
        return False
    if dot(a, a) == 0:
        return True
    return bool(dot(a, b) ** 2 == dot(a, a) * dot(b, b) and dot(a, b) > 0)


hits = 0
for _ in range(6000):
    A, B, A1, B1 = [V(*[random.randint(-1, 1) for _ in range(3)]) for _ in range(4)]
    assert equiv(A, B, A1, B1) == equiv(A, A1, B, B1)
    hits += equiv(A, B, A1, B1)
ok("lemma both directions, from the length-and-direction definition (6000 random quadruples)", hits > 20)
for _ in range(2000):   # case 2 of the proof: four points on one line (zero-length segments included)
    A0 = V(1, -2, 3)
    dr = V(2, 1, -1)
    A, B, A1, B1 = [A0 + random.randint(-3, 3) * dr for _ in range(4)]
    assert equiv(A, B, A1, B1) == equiv(A, A1, B, B1)
ok("lemma both directions, collinear points (2000 random quadruples)", True)
hits = 0
grid = [V(x_, y_) for x_ in (0, 1, 2) for y_ in (0, 1)]   # the theorem of section 4, from the definition
for A, B, C, A1, B1, C1 in itertools.product(grid, repeat=6):   # exhaustive: 6^6 = 46656 choices
    if equiv(A, B, A1, B1) and equiv(B, C, B1, C1):
        hits += 1
        assert equiv(A, C, A1, C1)
ok("theorem: AB~A'B' and BC~B'C' imply AC~A'C' (definition-based, all 6-tuples on a 3x2 grid; 450 hits)", hits == 450)

# ---------- Section 5: sum does not depend on representatives (symbolic) ----------
a1, a2, a3, b1, b2, b3, c1, c2, c3, s1, s2, s3, p1, p2, p3 = sp.symbols("a1 a2 a3 b1 b2 b3 c1 c2 c3 s1 s2 s3 p1 p2 p3")
A = V(a1, a2, a3)
Bp = V(b1, b2, b3)
C = V(c1, c2, c3)
d1 = V(s1, s2, s3)   # shift taking A to A'
# A'B' ~ AB  and  B'C' ~ BC  with A' = A + d1
A1 = A + d1
B1 = A1 + (Bp - A)
C1 = B1 + (C - Bp)
ok("sum independent of representative: A'C' = AC (symbolic)", sp.expand((C1 - A1) - (C - A)) == Z3)
ok("sum independent: AA' = BB' = CC' (symbolic)",
   sp.expand((A1 - A) - (B1 - Bp)) == Z3 and sp.expand((B1 - Bp) - (C1 - C)) == Z3)

# ---------- Example 2 (numeric instance of independence) ----------
A, B, C = V(1, 2, 3), V(4, 0, 5), V(2, 2, 2)
A1 = V(5, 5, 5)
B1 = A1 + (B - A)
C1 = B1 + (C - B)
ok("ex2 B' = (8,3,7)", B1 == V(8, 3, 7))
ok("ex2 C' = (6,5,4)", C1 == V(6, 5, 4))
ok("ex2 AB=(3,-2,2), BC=(-2,2,-3)", B - A == V(3, -2, 2) and C - B == V(-2, 2, -3))
ok("ex2 AC = A'C' = (1,0,-1)", C - A == V(1, 0, -1) and C1 - A1 == V(1, 0, -1))
ok("ex2 AA' = BB' = CC' = (4,3,2)", A1 - A == B1 - B == C1 - C == V(4, 3, 2))

# ---------- Example 3 ----------
Pp, Q, R = V(2, -1, 3), V(5, 1, 6), V(1, 4, -2)
ok("ex3 PQ = (3,2,3)", Q - Pp == V(3, 2, 3))
S = R + (Q - Pp)
ok("ex3 S = (4,6,1)", S == V(4, 6, 1))
ok("ex3 QP = (-3,-2,-3)", Pp - Q == V(-3, -2, -3))
ok("ex3 |PQ| = sqrt(22)", norm(Q - Pp) == sp.sqrt(22))

# ---------- Example 4: R^4 ----------
u, v = V(1, 2, 0, -1), V(3, -1, 4, 2)
ok("ex4 u+v = (4,1,4,1)", u + v == V(4, 1, 4, 1))
ok("ex4 2u-3v = (-7,7,-12,-8)", 2 * u - 3 * v == V(-7, 7, -12, -8))
ok("ex4 |u| = sqrt6, |v| = sqrt30", norm(u) == sp.sqrt(6) and norm(v) == sp.sqrt(30))
ok("ex4 u.v = -1", dot(u, v) == -1)
ok("ex4 cos = -1/(6 sqrt5)", sp.simplify(cosang(u, v) + 1 / (6 * sp.sqrt(5))) == 0)
ok("ex4 angle ~ 94.27 deg", abs(deg(cosang(u, v)) - 94.27) < 0.01)

# ---------- Example 5: unit hypercube ----------
d4 = V(1, 1, 1, 1)
e1 = V(1, 0, 0, 0)
ok("ex5 |(1,1,1,1)| = 2", norm(d4) == 2)
ok("ex5 cos(diagonal, edge) = 1/2, angle 60", cosang(d4, e1) == sp.Rational(1, 2) and abs(deg(cosang(d4, e1)) - 60) < 1e-9)
ok("ex5 R^3 angle ~ 54.74", abs(deg(cosang(V(1, 1, 1), V(1, 0, 0))) - 54.7356) < 1e-3)
verts = list(itertools.product([0, 1], repeat=4))
ok("ex5 hypercube has 16 vertices", len(verts) == 16)
ok("ex5 vertices at distance 1 from origin: 4 (edges at a vertex)",
   sum(1 for t in verts if sum(x * x for x in t) == 1) == 4)
ok("ex5 general cos = 1/sqrt(n)", all(sp.simplify(cosang(sp.ones(n, 1), sp.eye(n)[:, 0]) - 1 / sp.sqrt(n)) == 0 for n in range(2, 12)))

# ---------- Example 6: dependence in R^4 ----------
w1, w2, w3 = V(1, 2, 3, 4), V(2, 3, 4, 5), V(3, 4, 5, 6)
ok("ex6 w3 = 2 w2 - w1", w3 == 2 * w2 - w1)
ok("ex6 w1 - 2 w2 + w3 = 0", w1 - 2 * w2 + w3 == sp.zeros(4, 1))
ok("ex6 w1, w2 not parallel (rank 2)", sp.Matrix.hstack(w1, w2).rank() == 2)
ok("ex6 rank of the three = 2", sp.Matrix.hstack(w1, w2, w3).rank() == 2)

# ---------- Section 8: laws in R^n (symbolic, n = 4) ----------
x = sp.symbols("x1:5")
y = sp.symbols("y1:5")
z = sp.symbols("z1:5")
s, t = sp.symbols("s t")
X, Y, W = V(*x), V(*y), V(*z)
zero4 = sp.zeros(4, 1)
ok("law commutativity", X + Y == Y + X)
ok("law associativity", (X + Y) + W == X + (Y + W))
ok("law zero", X + zero4 == X)
ok("law negative", X + (-X) == zero4)
ok("law 1*u", 1 * X == X)
ok("law s(tu) = (st)u", s * (t * X) == (s * t) * X)
ok("law (s+t)u = su+tu", sp.expand((s + t) * X - (s * X + t * X)) == zero4)
ok("law t(u+v) = tu+tv", sp.expand(t * (X + Y) - (t * X + t * Y)) == zero4)

# ---------- Section 9: dot product laws ----------
ok("dot symmetric", sp.expand(dot(X, Y) - dot(Y, X)) == 0)
ok("dot additive", sp.expand(dot(X + Y, W) - (dot(X, W) + dot(Y, W))) == 0)
ok("dot homogeneous", sp.expand(dot(s * X, Y) - s * dot(X, Y)) == 0)
ok("|u|^2 = u.u", sp.expand(dot(X, X) - sum(a * a for a in x)) == 0)
# |u - tv|^2 expansion used in Cauchy-Schwarz
expr = sp.expand(dot(X - t * Y, X - t * Y))
ok("|u-tv|^2 = |u|^2 - 2t u.v + t^2 |v|^2",
   sp.expand(expr - (dot(X, X) - 2 * t * dot(X, Y) + t**2 * dot(Y, Y))) == 0)
# discriminant of the quadratic in t
a_, b_, c_ = sp.symbols("a_ b_ c_")
ok("discriminant of |v|^2 t^2 - 2 (u.v) t + |u|^2 is 4((u.v)^2 - |u|^2|v|^2)",
   sp.expand(sp.discriminant(dot(Y, Y) * t**2 - 2 * dot(X, Y) * t + dot(X, X), t)
             - 4 * (dot(X, Y) ** 2 - dot(X, X) * dot(Y, Y))) == 0)
# Lagrange identity (a second route to Cauchy-Schwarz) in R^4
lag = sum((x[i] * y[j] - x[j] * y[i]) ** 2 for i in range(4) for j in range(i + 1, 4))
ok("Lagrange identity: |u|^2|v|^2 - (u.v)^2 = sum_{i<j}(x_i y_j - x_j y_i)^2",
   sp.expand(dot(X, X) * dot(Y, Y) - dot(X, Y) ** 2 - lag) == 0)

# ---------- Exercises, level A ----------
# a1: parallelogram ABCD, centre M (concrete coordinates)
pA, pB, pC, pD = V(0, 0), V(4, 1), V(5, 4), V(1, 3)
pM = (pA + pC) / 2
ok("a1 setup: ABCD is a parallelogram, M also midpoint of BD", pB - pA == pC - pD and pM == (pB + pD) / 2)
ok("a1 (1) AB ~ DC", pB - pA == pC - pD)
ok("a1 (2) AD !~ CB (CB = -AD)", pD - pA != pB - pC and pD - pA == -(pB - pC))
ok("a1 (3) AM ~ MC", pM - pA == pC - pM)
ok("a1 (4) AM !~ CM", pM - pA != pM - pC)
ok("a1 (5) BM ~ MD", pM - pB == pD - pM)

# a2
A, B, C = V(1, 0, 2), V(4, -2, 3), V(0, 5, -1)
ok("a2 AB = (3,-2,1)", B - A == V(3, -2, 1))
ok("a2 D = (3,3,0)", C + (B - A) == V(3, 3, 0))
ok("a2 BA = (-3,2,-1)", A - B == V(-3, 2, -1))
E, F = V(-2, 1, 0), V(1, -1, 1)
ok("a2 EF ~ AB", F - E == B - A)
G, H = V(0, 0, 0), V(-3, 2, -1)
ok("a2 GH = (-3,2,-1): GH !~ AB but GH ~ BA", H - G == V(-3, 2, -1) and H - G != B - A and H - G == A - B)

# a3
u, v = V(2, -1, 0, 3), V(-1, 4, 2, 1)
ok("a3 u+v = (1,3,2,4)", u + v == V(1, 3, 2, 4))
ok("a3 u-v = (3,-5,-2,2)", u - v == V(3, -5, -2, 2))
ok("a3 3u = (6,-3,0,9)", 3 * u == V(6, -3, 0, 9))
ok("a3 2u+v = (3,2,2,7)", 2 * u + v == V(3, 2, 2, 7))

# a4
ok("a4 |u| = sqrt14", norm(u) == sp.sqrt(14))
ok("a4 |v| = sqrt22", norm(v) == sp.sqrt(22))
ok("a4 u.v = -3", dot(u, v) == -3)
ok("a4 cos = -3/sqrt308 ; angle ~ 99.84", abs(deg(cosang(u, v)) - 99.84) < 0.01
   and sp.simplify(cosang(u, v) + 3 / sp.sqrt(308)) == 0)

# a5 grades
ga, gb = V(80, 90, 70, 100), V(60, 70, 90, 80)
ok("a5 average (70,80,80,90)", (ga + gb) / 2 == V(70, 80, 80, 90))
ok("a5 a-b = (20,20,-20,20)", ga - gb == V(20, 20, -20, 20))
ok("a5 |a-b| = 40", norm(ga - gb) == 40)
ok("a5 sum of all marks: 340 and 300", sum(ga) == 340 and sum(gb) == 300)

# ---------- Level B ----------
# b1: three-term sum independence (symbolic)
Pa, Pb, Pc, Pd, sh = [V(*sp.symbols(f"{n}1:4")) for n in ("pa", "pb", "pc", "pd", "sh")]
A1_, B1_ = Pa + sh, Pa + sh + (Pb - Pa)
C1_ = B1_ + (Pc - Pb)
D1_ = C1_ + (Pd - Pc)
ok("b1 A'D' = AD when AB~A'B', BC~B'C', CD~C'D'", sp.expand((D1_ - A1_) - (Pd - Pa)) == Z3)

# b2
A, B, C = V(0, 1, 2), V(2, -1, 5), V(3, 3, 3)
A1 = V(1, 1, 1)
B1 = A1 + (B - A)
C1 = B1 + (C - B)
ok("b2 B' = (3,-1,4), C' = (4,3,2)", B1 == V(3, -1, 4) and C1 == V(4, 3, 2))
ok("b2 AC = A'C' = (3,2,1)", C - A == V(3, 2, 1) and C1 - A1 == V(3, 2, 1))
ok("b2 AA' = BB' = CC' = (1,0,-1)", A1 - A == B1 - B == C1 - C == V(1, 0, -1))

# b3: Hadamard-type basis of R^4
h = [V(1, 1, 1, 1), V(1, -1, 1, -1), V(1, 1, -1, -1), V(1, -1, -1, 1)]
ok("b3 all pairs perpendicular", all(dot(h[i], h[j]) == 0 for i in range(4) for j in range(i + 1, 4)))
ok("b3 all lengths 2", all(norm(q) == 2 for q in h))
xx = V(4, 2, 0, -2)
coef = [dot(xx, q) / 4 for q in h]
ok("b3 x.p_i = 4, 4, 8, 0", [dot(xx, q) for q in h] == [4, 4, 8, 0])
ok("b3 coefficients (1,1,2,0)", coef == [1, 1, 2, 0])
ok("b3 x = u+v+2w", sum((c * q for c, q in zip(coef, h)), sp.zeros(4, 1)) == xx)
ok("b3 (a) u.v = 0 detail: 1-1+1-1", 1 - 1 + 1 - 1 == 0)

# b4
vals = {2: 45.0, 3: 54.7356, 4: 60.0, 9: 70.5288, 100: 84.2608}
for n, expect in vals.items():
    c = cosang(sp.ones(n, 1), sp.eye(n)[:, 0])
    ok(f"b4 n={n}: cos = 1/sqrt(n), angle ~ {expect}", abs(deg(c) - expect) < 1e-3)
ok("b4 n=9: cos = 1/3", cosang(sp.ones(9, 1), sp.eye(9)[:, 0]) == sp.Rational(1, 3))
ok("b4 n=100: cos = 1/10", cosang(sp.ones(100, 1), sp.eye(100)[:, 0]) == sp.Rational(1, 10))
ok("b4 cos -> 0 monotonic decreasing in n", all(1 / sp.sqrt(n) > 1 / sp.sqrt(n + 1) for n in range(2, 200)))

# b5: laws shown component by component
ok("b5 (s+t)(x1..x4) = s(x)+t(x)", sp.expand((s + t) * X - s * X - t * X) == zero4)
ok("b5 t(u+v) = tu+tv", sp.expand(t * (X + Y) - t * X - t * Y) == zero4)
ok("b5 u+(-u) = 0 with -u = (-1)u", X + (-1) * X == zero4)
ok("b5 0*u = 0 vector", 0 * X == zero4)

# ---------- Level C ----------
# c1: Cauchy-Schwarz and triangle inequality, numeric instance
cu, cv = V(1, 2, 3, 4), V(4, 3, 2, 1)
ok("c1 u.v = 20", dot(cu, cv) == 20)
ok("c1 |u|^2 = |v|^2 = 30", dot(cu, cu) == 30 and dot(cv, cv) == 30)
ok("c1 (u.v)^2 = 400 <= 900 = |u|^2 |v|^2", dot(cu, cv) ** 2 == 400 and dot(cu, cu) * dot(cv, cv) == 900)
ok("c1 discriminant 4*(400-900) = -2000 < 0 (u, v not parallel)", 4 * (400 - 900) == -2000)
ok("c1 triangle: |u+v| = 10 < 2 sqrt30", norm(cu + cv) == 10 and 10 < 2 * sp.sqrt(30))
pu, pv = V(1, 2, -1, 3), V(2, 4, -2, 6)
ok("c1 parallel case: u.v = 30, |u|^2 = 15, |v|^2 = 60, 15*60 = 900 = 30^2",
   dot(pu, pv) == 30 and dot(pu, pu) == 15 and dot(pv, pv) == 60 and dot(pu, pv) ** 2 == dot(pu, pu) * dot(pv, pv) == 900)
ok("c1 v = 2u", pv == 2 * pu)
for _ in range(2000):
    k = random.randint(1, 6)
    ru = V(*[random.randint(-6, 6) for _ in range(k)])
    rv = V(*[random.randint(-6, 6) for _ in range(k)])
    assert dot(ru, rv) ** 2 <= dot(ru, ru) * dot(rv, rv)
    assert dot(ru + rv, ru + rv) <= dot(ru, ru) + 2 * norm(ru) * norm(rv) + dot(rv, rv)
ok("c1 Cauchy-Schwarz and the triangle inequality on 2000 random pairs in R^1..R^6", True)
ok("c1 equality case: discriminant zero, t = u.v/|v|^2 = 1/2 gives u - t v = 0",
   (pu - sp.Rational(dot(pu, pv), dot(pv, pv)) * pv) == sp.zeros(4, 1) and sp.Rational(dot(pu, pv), dot(pv, pv)) == sp.Rational(1, 2))

# c2: length-only equivalence does not give a well-defined sum
A, B, D = V(0, 0), V(1, 0), V(2, 0)
A1, B1 = V(0, 0), V(0, 1)           # A'B' same length as AB, different direction
D1a, D1b = V(0, 2), V(1, 1)         # two segments B'D' of length 1 from B'
ok("c2 |AB| = |A'B'| = 1", norm(B - A) == 1 and norm(B1 - A1) == 1)
ok("c2 |BD| = |B'D'a| = |B'D'b| = 1", norm(D - B) == 1 and norm(D1a - B1) == 1 and norm(D1b - B1) == 1)
ok("c2 |AD| = 2 but |A'D'b| = sqrt2", norm(D - A) == 2 and norm(D1b - A1) == sp.sqrt(2) and norm(D1a - A1) == 2)
ok("c2 the two sums have different lengths (2 vs sqrt2)", norm(D - A) != norm(D1b - A1))

# c3: cyclic vectors in R^4
u1, u2, u3, u4 = V(1, 1, 0, 0), V(0, 1, 1, 0), V(0, 0, 1, 1), V(1, 0, 0, 1)
ok("c3 u1 - u2 + u3 - u4 = 0", u1 - u2 + u3 - u4 == sp.zeros(4, 1))
ok("c3 u4 = u1 - u2 + u3", u4 == u1 - u2 + u3)
al, be, ga_ = sp.symbols("al be ga")
sol = sp.solve(list(al * u1 + be * u2 + ga_ * u3), [al, be, ga_], dict=True)
ok("c3 u1,u2,u3 independent (only trivial solution)", sol == [{al: 0, be: 0, ga_: 0}])
ok("c3 rank of u1..u3 is 3, of u1..u4 is 3", sp.Matrix.hstack(u1, u2, u3).rank() == 3 and sp.Matrix.hstack(u1, u2, u3, u4).rank() == 3)
ok("c3 e1..e4 independent (rank 4)", sp.eye(4).rank() == 4)
ok("c3 (c) e1..e4 with (1,2,3,4): five vectors of rank 4, so dependent", sp.Matrix.hstack(sp.eye(4), V(1, 2, 3, 4)).rank() == 4)
ok("c3 (c) the vector (1,2,3,4) = e1+2e2+3e3+4e4", V(1, 2, 3, 4) == sp.eye(4)[:, 0] + 2 * sp.eye(4)[:, 1] + 3 * sp.eye(4)[:, 2] + 4 * sp.eye(4)[:, 3])

# ---------- Comprehension check ----------
ok("q4 (1,0,2,-1)+(2,2,-2,3) = (3,2,0,2)", V(1, 0, 2, -1) + V(2, 2, -2, 3) == V(3, 2, 0, 2))
ok("q5 |(2,2,2,2)| = 4", norm(V(2, 2, 2, 2)) == 4)
ok("q6 (1,2,3) != (3,2,1)", V(1, 2, 3) != V(3, 2, 1))
ok("q7 (1,2,2,4) . (2,1,-1,0)  = 2", dot(V(1, 2, 2, 4), V(2, 1, -1, 0)) == 2)
ok("q8 |(1,2,2)| = 3 and |(1,2,2,4)| = 5", norm(V(1, 2, 2)) == 3 and norm(V(1, 2, 2, 4)) == 5)

print(f"\n{count} checks passed")
