"""Checks for lesson 22 (571-22-thales.md). Run: python3 -I 571-22-thales.py

Every numeric answer in the lesson is recomputed here with exact rationals and asserted.
Each configuration is also built in exact coordinates, so that the lengths in the lesson
really come with parallel lines (or really do not). Proofs are checked on instances.
"""
import sympy as sp

count = 0
R = sp.Rational


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def P(x, y):
    return sp.Matrix([sp.nsimplify(x), sp.nsimplify(y)])


def cross(u, v):
    return sp.simplify(u[0] * v[1] - u[1] * v[0])


def parallel(u, v):
    return cross(u, v) == 0


def dist(X, Y):
    return sp.sqrt(sp.simplify((X - Y).dot(X - Y)))


def along(X, Y, t):
    """Point X + t (Y - X)."""
    return X + sp.nsimplify(t) * (Y - X)


def meet(X, u, Y, v):
    t, s = sp.symbols("t s")
    sol = sp.solve(list(X + t * u - Y - s * v), [t, s])
    return sp.simplify(X + sol[t] * u)


def area(X, Y, Z):
    return sp.Abs(cross(Y - X, Z - X)) / 2


def triangle(ab, ac):
    """A triangle with AB = ab and AC = ac (exact coordinates, angle A not special)."""
    A = P(0, 0)
    B = P(ab, 0)
    C = P(R(3, 5) * ac, R(4, 5) * ac)
    return A, B, C


# ---------- Explanation ----------
a, b, c, d = sp.symbols("a b c d", positive=True)
dd = b * c / a                       # a/b = c/d
ok("expl: a/b = c/d  =>  ad = bc", sp.simplify(a * dd - b * c) == 0)
ok("expl: b/a = d/c", sp.simplify(b / a - dd / c) == 0)
ok("expl: a/c = b/d", sp.simplify(a / c - b / dd) == 0)
ok("expl: (a+b)/b = (c+d)/d", sp.simplify((a + b) / b - (c + dd) / dd) == 0)
ok("expl: ratio 6/4 = 3/2", R(6, 4) == R(3, 2))

# Thales and its proof by areas, on a generic exact instance
A, B, C = P(0, 0), P(10, 0), P(3, 12)
for t in (R(1, 4), R(2, 5), R(3, 5)):
    D = along(A, B, t); E = along(A, C, t)
    ok(f"expl: DE parallel BC (t = {t})", parallel(E - D, C - B))
    ok(f"expl: AD/DB = AE/EC (t = {t})",
       sp.simplify(dist(A, D) / dist(D, B) - dist(A, E) / dist(E, C)) == 0)
    ok(f"expl: AD/AB = AE/AC and DB/AB = EC/AC (t = {t})",
       sp.simplify(dist(A, D) / dist(A, B) - dist(A, E) / dist(A, C)) == 0
       and sp.simplify(dist(D, B) / dist(A, B) - dist(E, C) / dist(A, C)) == 0)
    ok(f"expl proof: S_ADE/S_BDE = AD/DB (t = {t})",
       sp.simplify(area(A, D, E) / area(B, D, E) - dist(A, D) / dist(D, B)) == 0)
    ok(f"expl proof: S_ADE/S_CDE = AE/EC (t = {t})",
       sp.simplify(area(A, D, E) / area(C, D, E) - dist(A, E) / dist(E, C)) == 0)
    ok(f"expl proof: S_BDE = S_CDE (t = {t})", sp.simplify(area(B, D, E) - area(C, D, E)) == 0)
    ok(f"expl: DE/BC = AD/AB, not AD/DB (t = {t})",
       sp.simplify(dist(D, E) / dist(B, C) - t) == 0
       and sp.simplify(dist(D, E) / dist(B, C) - dist(A, D) / dist(D, B)) != 0)
# extended theorem: beyond BC (t > 1) and on the other side of A (t < 0)
for t in (R(3, 2), R(-2, 5), R(-1)):
    D = along(A, B, t); E = along(A, C, t)
    ok(f"expl: extended, DE parallel BC (t = {t})", parallel(E - D, C - B))
    ok(f"expl: extended, AD/AB = AE/AC (t = {t})",
       sp.simplify(dist(A, D) / dist(A, B) - dist(A, E) / dist(A, C)) == 0)
# converse: equal ratios force parallel, unequal ratios force non-parallel
D = along(A, B, R(2, 5)); E = along(A, C, R(2, 5)); E2 = along(A, C, R(1, 2))
ok("expl: converse instance", parallel(E - D, C - B) and not parallel(E2 - D, C - B))
# the wrongly ordered proportion AD/DB = EC/AE does not give parallel lines
E3 = along(A, C, R(3, 5))            # AE/EC = 3/2 while AD/DB = 2/3
ok("expl: AD/DB = EC/AE is not enough", not parallel(E3 - D, C - B))
# midsegment as the ratio-1 case
D = along(A, B, R(1, 2)); E = along(A, C, R(1, 2))
ok("expl: midsegment is ratio 1", parallel(E - D, C - B) and dist(A, D) == dist(D, B))

# ---------- Solved examples ----------
# Example 1
EC = sp.solve(sp.Eq(R(6, 4), 9 / sp.Symbol("x")), sp.Symbol("x"))[0]
ok("ex1: EC = 6", EC == 6)
ok("ex1: AC = 15", 9 + EC == 15)
A, B, C = triangle(10, 15)
D = along(A, B, R(6, 10)); E = along(A, C, R(9, 15))
ok("ex1: instance has these lengths and DE parallel BC",
   dist(A, D) == 6 and dist(D, B) == 4 and dist(A, E) == 9 and dist(E, C) == 6
   and parallel(E - D, C - B))

# Example 2
AE = R(8 * 25, 20)
ok("ex2: AE = 10", AE == 10)
ok("ex2: EC = 15", 25 - AE == 15)
ok("ex2: check 8/12 = 10/15 = 2/3", R(8, 12) == R(10, 15) == R(2, 3))
A, B, C = triangle(20, 25)
D = along(A, B, R(8, 20)); E = along(A, C, R(10, 25))
ok("ex2: instance", dist(A, D) == 8 and dist(A, E) == 10 and parallel(E - D, C - B))

# Example 3 (hourglass)
AE = R(4, 10) * 15
ok("ex3: AE = 6", AE == 6)
ok("ex3: CE = 21", 15 + AE == 21)
A, B, C = triangle(10, 15)
D = along(A, B, R(-4, 10)); E = along(A, C, R(-6, 15))
ok("ex3: instance", dist(A, D) == 4 and dist(A, E) == 6 and dist(C, E) == 21
   and parallel(E - D, C - B))

# Example 4
ok("ex4a: 6/9 = 8/12 = 2/3", R(6, 9) == R(8, 12) == R(2, 3))
ok("ex4b: 8/11 != 2/3", R(8, 11) != R(2, 3))
A, B, C = triangle(15, 20)
D = along(A, B, R(6, 15)); E = along(A, C, R(8, 20))
ok("ex4a: instance is parallel", dist(D, B) == 9 and dist(E, C) == 12 and parallel(E - D, C - B))
A, B, C = triangle(15, 19)
D = along(A, B, R(6, 15)); E = along(A, C, R(8, 19))
ok("ex4b: instance is not parallel", dist(E, C) == 11 and not parallel(E - D, C - B))

# Example 5 (summer 2026 A, q4 a, second proof). Part b is solved in lesson 17 (exercise C1);
# the "q4b" checks below only confirm the configuration that lesson 25 (C3) relies on.
for cx, cy, k in ((R(7, 25), R(-24, 25), R(3, 5)), (R(-3, 5), R(4, 5), R(1, 2)), (R(5, 13), R(12, 13), R(7, 10))):
    O = P(0, 0); A = P(-1, 0); B = P(1, 0); C = P(cx, cy)
    ok(f"ex5: C on the circle (C = {cx},{cy})", dist(O, C) == 1)
    K = along(O, C, k); E = along(O, B, k)
    ok(f"ex5: OK = OE, KC = EB (k = {k})", dist(O, K) == dist(O, E) and dist(K, C) == dist(E, B))
    ok(f"ex5: OK/KC = OE/EB (k = {k})",
       sp.simplify(dist(O, K) / dist(K, C) - dist(O, E) / dist(E, B)) == 0)
    ok(f"ex5: EK parallel BC (k = {k})", parallel(K - E, C - B))
    # M: on the line AK and on the perpendicular bisector of EK (so that MK = ME)
    mid = (E + K) / 2
    perp = sp.Matrix([-(K - E)[1], (K - E)[0]])
    M = meet(A, K - A, mid, perp)
    ok(f"q4b: MK = ME, so EMKO is a kite (k = {k})", sp.simplify(dist(M, K) - dist(M, E)) == 0)
    ok(f"q4b: OM perpendicular EK (k = {k})", sp.simplify((M - O).dot(K - E)) == 0)
    ok(f"q4b: OM perpendicular BC, AC perpendicular BC (k = {k})",
       sp.simplify((M - O).dot(C - B)) == 0 and sp.simplify((C - A).dot(C - B)) == 0)
    ok(f"q4b: OM parallel AC (k = {k})", parallel(M - O, C - A))

# ---------- Graded practice ----------
x = sp.Symbol("x")
ok("A1: EC = 7.5", sp.solve(sp.Eq(R(3, 5), R(9, 2) / x), x) == [R(15, 2)])
A, B, C = triangle(8, 12)
D = along(A, B, R(3, 8)); E = along(A, C, R(9, 24))
ok("A1: instance", dist(A, E) == R(9, 2) and dist(E, C) == R(15, 2) and parallel(E - D, C - B))

ok("A2: AE = 6, EC = 9", R(4, 10) * 15 == 6 and 15 - 6 == 9)
ok("A3: 5/7.5 = 4/6 = 2/3", R(5) / R(15, 2) == R(4, 6) == R(2, 3))
A, B, C = triangle(R(25, 2), 10)
D = along(A, B, R(2, 5)); E = along(A, C, R(2, 5))
ok("A3: instance is parallel", dist(A, D) == 5 and dist(A, E) == 4 and parallel(E - D, C - B))
ok("A4: AE = 12", R(9, 6) * 8 == 12)
A, B, C = triangle(6, 8)
D = along(A, B, R(-9, 6)); E = along(A, C, R(-12, 8))
ok("A4: instance", dist(A, D) == 9 and dist(A, E) == 12 and parallel(E - D, C - B))

sol = sp.solve(sp.Eq(x / 6, (x + 1) / 8), x)
ok("B1: x = 3", sol == [3])
ok("B1: AB = 9, AC = 12", 3 + 6 == 9 and 4 + 8 == 12 and R(3, 6) == R(4, 8) == R(1, 2))

ok("B2: BC = 6", sp.solve(sp.Eq(R(6, 4), 9 / x), x) == [6])
Pp, Dd, Cc = triangle(10, 15)        # P, D, C with PD = 10, PC = 15
Aa = along(Pp, Dd, R(6, 10)); Bb = along(Pp, Cc, R(9, 15))
ok("B2: instance is a trapezoid with these lengths",
   parallel(Bb - Aa, Cc - Dd) and dist(Aa, Dd) == 4 and dist(Pp, Bb) == 9 and dist(Bb, Cc) == 6)

EG = sp.solve(sp.Eq(R(4, 6), 6 / x), x)[0]
GC = sp.solve(sp.Eq(R(10, 5), (6 + EG) / x), x)[0]
ok("B3: EG = 9", EG == 9)
ok("B3: GC = 7.5", GC == R(15, 2))
A, B, C = triangle(15, R(45, 2))
D = along(A, B, R(4, 15)); F = along(A, B, R(10, 15))
E = along(A, C, R(4, 15)); G = along(A, C, R(10, 15))
ok("B3: instance", dist(A, E) == 6 and dist(E, G) == 9 and dist(G, C) == R(15, 2)
   and parallel(E - D, C - B) and parallel(G - F, C - B))

# B4: a generic quadrilateral
A, B, C, D = P(0, 0), P(9, 1), P(11, 8), P(-2, 6)
Pq = along(A, B, R(1, 3)); Q = along(A, D, R(1, 3))
Rr = along(C, B, R(1, 3)); T = along(C, D, R(1, 3))
ok("B4: AP/PB = AQ/QD = 1/2", sp.simplify(dist(A, Pq) / dist(Pq, B)) == R(1, 2)
   and sp.simplify(dist(A, Q) / dist(Q, D)) == R(1, 2))
ok("B4: PQ parallel BD and RT parallel BD", parallel(Q - Pq, D - B) and parallel(T - Rr, D - B))
ok("B4: PQ parallel RT", parallel(Q - Pq, T - Rr))

# C1: trapezoid, line through E parallel to the bases
A, B, C, D = P(2, 6), P(7, 6), P(12, 0), P(0, 0)
for t in (R(2, 5), R(1, 3), R(3, 4)):
    E = along(A, D, t)
    G = meet(E, B - A, A, C - A)
    F = meet(E, B - A, B, C - B)
    ok(f"C1a: AE/ED = AG/GC = BF/FC (t = {t})",
       sp.simplify(dist(A, E) / dist(E, D) - dist(A, G) / dist(G, C)) == 0
       and sp.simplify(dist(A, E) / dist(E, D) - dist(B, F) / dist(F, C)) == 0)
tt = sp.Symbol("t")
tv = sp.solve(sp.Eq(2 * tt + 3 * tt, 20), tt)[0]
ok("C1b: BF = 8, FC = 12", tv == 4 and 2 * tv == 8 and 3 * tv == 12 and R(6, 9) == R(2, 3))

# C2
A, B, C = P(1, 7), P(0, 0), P(15, 0)
for t in (R(2, 5), R(1, 2), R(5, 7)):
    D = along(A, B, t)
    E = meet(D, C - B, A, C - A)
    F = meet(E, B - A, B, C - B)
    ok(f"C2a: AD/DB = AE/EC = BF/FC (t = {t})",
       sp.simplify(dist(A, D) / dist(D, B) - dist(A, E) / dist(E, C)) == 0
       and sp.simplify(dist(A, D) / dist(D, B) - dist(B, F) / dist(F, C)) == 0)
tv = sp.solve(sp.Eq(2 * tt + 3 * tt, 15), tt)[0]
ok("C2b: BF = 6, FC = 9", tv == 3 and 2 * tv == 6 and 3 * tv == 9 and R(4, 6) == R(2, 3))
D = along(A, B, R(2, 5)); E = meet(D, C - B, A, C - A); F = meet(E, B - A, B, C - B)
ok("C2b: instance with BC = 15 gives BF = 6", dist(B, F) == 6 and dist(F, C) == 9)

# ---------- Self-check ----------
ok("Q2: AE = 4", R(2, 3) * 6 == 4)
ok("Q3: AD/AB = 2/7", R(2, 2 + 5) == R(2, 7))
ok("Q4: DE/BC = 1/3, not 1/2", R(1, 1 + 2) == R(1, 3))
ok("Q5: 4/6 = 6/9 = 2/3", R(4, 6) == R(6, 9) == R(2, 3))

print(f"\n{count} checks passed")
