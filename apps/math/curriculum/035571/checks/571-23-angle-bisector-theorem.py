"""Checks for lesson 23 (571-23-angle-bisector-theorem.md).
Run: python3 -I 571-23-angle-bisector-theorem.py

Every numeric answer in the lesson is recomputed here with exact values and asserted.
The theorem, its converse and the proof's auxiliary construction are checked on exact
coordinate instances. The two Bagrut questions are built in coordinates and every claim
that the lesson's solution proves is checked on the instance.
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


def dist(X, Y):
    return sp.sqrt(sp.simplify((X - Y).dot(X - Y)))


def cosang(X, V, Y):
    """Cosine of the angle XVY (vertex V)."""
    u, w = X - V, Y - V
    return sp.simplify(u.dot(w) / (dist(X, V) * dist(Y, V)))


def same_angle(X1, V1, Y1, X2, V2, Y2):
    return abs(sp.N(cosang(X1, V1, Y1) - cosang(X2, V2, Y2), 30)) < sp.Float("1e-20")


def meet(X, u, Y, v):
    t, s = sp.symbols("t s")
    sol = sp.solve(list(X + t * u - Y - s * v), [t, s])
    return sp.simplify(X + sol[t] * u), sol[t]


def area(X, Y, Z):
    return sp.Abs(cross(Y - X, Z - X)) / 2


def tri(ab, ac, bc):
    """Triangle with the three given sides: B at the origin, C on the x-axis."""
    ab, ac, bc = map(sp.nsimplify, (ab, ac, bc))
    x = (ab**2 + bc**2 - ac**2) / (2 * bc)
    y = sp.sqrt(ab**2 - x**2)
    return P(x, y), P(0, 0), P(bc, 0)


def foot(A, B, C):
    """Foot D on BC of the bisector of angle A: BD/DC = AB/AC."""
    ab, ac = dist(A, B), dist(A, C)
    return sp.simplify(B + (ab / (ab + ac)) * (C - B))


# ---------- Explanation: theorem, proof construction, converse, areas ----------
for sides in ((6, 9, 10), (8, 12, 15), (7, 5, 6), (13, 14, 15)):
    A, B, C = tri(*sides)
    D = foot(A, B, C)
    ok(f"expl {sides}: D with BD/DC = AB/AC bisects angle A",
       same_angle(B, A, D, D, A, C))
    ok(f"expl {sides}: BD/DC = AB/AC",
       sp.simplify(dist(B, D) / dist(D, C) - dist(A, B) / dist(A, C)) == 0)
    ok(f"expl {sides}: BD/AB = DC/AC",
       sp.simplify(dist(B, D) / dist(A, B) - dist(D, C) / dist(A, C)) == 0)
    # proof: line through C parallel to AD meets ray BA beyond A at E
    E, t = meet(B, A - B, C, D - A)
    ok(f"expl {sides}: E is beyond A on ray BA", sp.N(t) > 1)
    ok(f"expl {sides}: AE = AC", sp.simplify(dist(A, E) - dist(A, C)) == 0)
    ok(f"expl {sides}: Thales BD/DC = BA/AE",
       sp.simplify(dist(B, D) / dist(D, C) - dist(B, A) / dist(A, E)) == 0)
    ok(f"expl {sides}: S_ABD/S_ACD = AB/AC",
       sp.simplify(area(A, B, D) / area(A, C, D) - dist(A, B) / dist(A, C)) == 0)
    # a point that divides BC in another ratio does not bisect
    M = (B + C) / 2
    if sides[0] != sides[1]:
        ok(f"expl {sides}: the midpoint of BC does not bisect angle A",
           not same_angle(B, A, M, M, A, C))

x, BC, AB, AC = sp.symbols("x BC AB AC", positive=True)
sol = sp.solve(sp.Eq(x / (BC - x), AB / AC), x)[0]
ok("expl: x/(BC-x) = AB/AC  =>  x = BC*AB/(AB+AC)", sp.simplify(sol - BC * AB / (AB + AC)) == 0)
A, B, C = tri(7, 7, 6)
ok("expl: isosceles => BD = DC", dist(B, foot(A, B, C)) == dist(foot(A, B, C), C))

# ---------- Examples ----------
ok("ex1: DC = 6", sp.solve(sp.Eq(R(4) / x, R(6, 9)), x) == [6])
ok("ex1: triangle 6, 9, 10 exists", 6 + 9 > 10)

A, B, C = tri(8, 12, 15)
D = foot(A, B, C)
ok("ex2: BD = 6", dist(B, D) == 6)
ok("ex2: DC = 9", dist(D, C) == 9)
ok("ex2: 6/9 = 8/12", R(6, 9) == R(8, 12))

ok("ex3: 10/15 = 2/3", R(10, 15) == R(2, 3))
# The data are AB = 10, AC = 15, angle BAC = 70 and BD/DC = 2/3. Lengths BD = 4, DC = 6
# would contradict the 70 degree angle (sides 10, 15, 10 give about 41.4 degrees).
_t = sp.rad(70)
_A, _B, _C = sp.Matrix([0, 0]), sp.Matrix([10, 0]), sp.Matrix([15 * sp.cos(_t), 15 * sp.sin(_t)])
_D = _B + R(2, 5) * (_C - _B)
_ang = sp.acos(_D.dot(_B) / (_D.norm() * _B.norm()))
ok("ex3: with angle A = 70 and BD/DC = 2/3, angle BAD = 35", abs(sp.N(_ang - sp.rad(35), 30)) < sp.Float(10) ** -20)
ok("ex3: sides 10, 15 with BC = 10 would give an angle other than 70",
   abs(sp.N(sp.acos(R(100 + 225 - 100, 300)) - _t)) > R(1, 10))
ok("ex3: 70/2 = 35", R(70, 2) == 35)

A, B, C = P(0, 6), P(0, 0), P(8, 0)
ok("ex4: AC = 10", dist(A, C) == 10)
D = foot(A, B, C)
ok("ex4: BD = 3", dist(B, D) == 3)
ok("ex4: DC = 5", dist(D, C) == 5)
ok("ex4: AD = 3*sqrt(5)", sp.simplify(dist(A, D) - 3 * sp.sqrt(5)) == 0)
ok("ex4: AD bisects", same_angle(B, A, D, D, A, C))

# Example 5: Bagrut winter 2023, question 4 part c(2), on an instance with DC = FE
O1, O2, rr = P(-1, 0), P(1, 0), sp.sqrt(5)
A, B, C, E = P(0, 2), P(0, -2), P(-2, -2), P(2, -2)
for name, X in (("A", A), ("B", B), ("C", C)):
    ok(f"ex5: {name} on the left circle", dist(X, O1) == rr)
for name, X in (("A", A), ("B", B), ("E", E)):
    ok(f"ex5: {name} on the right circle", dist(X, O2) == rr)
D = A + R(3, 5) * (C - A)
F = A + R(3, 5) * (E - A)
ok("ex5: D on the right circle, on segment AC", dist(D, O2) == rr)
ok("ex5: F on the left circle, on segment AE", dist(F, O1) == rr)
ok("ex5: B on segment CE", cross(B - C, E - C) == 0 and C[0] < B[0] < E[0])
ok("ex5: DC = FE (the question's given)", dist(D, C) == dist(F, E))
ok("ex5: AC*BE = AE*BC (given from part c(1))",
   sp.simplify(dist(A, C) * dist(B, E) - dist(A, E) * dist(B, C)) == 0)
ok("ex5: AB bisects angle CAE", same_angle(C, A, B, B, A, E))
# the converse itself, on a non-symmetric triangle
A2, C2, E2 = tri(9, 6, 10)
B2 = C2 + R(9, 15) * (E2 - C2)
ok("ex5: converse on a non-symmetric triangle: AC*BE = AE*BC",
   sp.simplify(dist(A2, C2) * dist(B2, E2) - dist(A2, E2) * dist(B2, C2)) == 0)
ok("ex5: converse on a non-symmetric triangle: AB bisects",
   same_angle(C2, A2, B2, B2, A2, E2))

# ---------- Practice ----------
ok("A1: DC = 9", sp.solve(sp.Eq(R(6) / x, R(10, 15)), x) == [9])
A, B, C = tri(7, 5, 6)
D = foot(A, B, C)
ok("A2: BD = 3.5", dist(B, D) == R(7, 2))
ok("A2: DC = 2.5", dist(D, C) == R(5, 2))
ok("A3: AC = 15", sp.solve(sp.Eq(R(4, 5), 12 / x), x) == [15])
ok("A3: triangle 12, 15, 9 exists", 12 + 9 > 15)
ok("A4: 4.5/3 = 9/6 = 3/2", R(9, 2) / 3 == R(9, 6) == R(3, 2))
A, B, C = tri(9, 6, R(15, 2))
D = B + R(9, 15) * (C - B)
ok("A4: BD = 4.5 on the instance", dist(B, D) == R(9, 2))
ok("A4: AD bisects", same_angle(B, A, D, D, A, C))

ok("B1: x = 12", sp.solve(sp.Eq(R(6, 8), x / (x + 4)), x) == [12])
ok("B1: triangle 12, 16, 14 exists", 12 + 14 > 16)
t = sp.symbols("t", positive=True)
ok("B2: t = 4", sp.solve(sp.Eq(2 * t + 3 * t, 30 - 10), t) == [4])
A, B, C = tri(8, 12, 10)
D = foot(A, B, C)
ok("B2: AB = 8, AC = 12 give BD = 4, DC = 6", dist(B, D) == 4 and dist(D, C) == 6)
ok("B2: perimeter 30", 8 + 12 + 10 == 30)

A, B, C = P(0, 5), P(0, 0), P(12, 0)
ok("B3: AC = 13", dist(A, C) == 13)
D = foot(A, B, C)
ok("B3a: BD = 10/3", dist(B, D) == R(10, 3))
ok("B3a: AD bisects", same_angle(B, A, D, D, A, C))
E = foot(C, A, B)                       # bisector from C meets AB at E, AE/EB = CA/CB
ok("B3b: AE = 2.6", dist(A, E) == R(13, 5))
ok("B3b: EB = 2.4", dist(E, B) == R(12, 5))
ok("B3b: CE bisects angle C", same_angle(A, C, E, E, C, B))

ok("B4: areas 16 and 24", (R(2, 5) * 40, R(3, 5) * 40) == (16, 24))
ok("B4: 16/24 = 8/12", R(16, 24) == R(8, 12))

A, B, C = tri(6, 8, 7)
D = foot(A, B, C)
ok("C1a: BD = 3", dist(B, D) == 3)
ok("C1a: DC = 4", dist(D, C) == 4)
I = foot(B, A, D)                       # bisector of angle B in triangle ABD meets AD
ok("C1b: AI/ID = 2", sp.simplify(dist(A, I) / dist(I, D)) == 2)
ok("C1b: BI bisects angle ABC", same_angle(A, B, I, I, B, C))
ok("C1b: I is on the bisector of angle C too (incentre)", same_angle(A, C, I, I, C, B))

# C2: Bagrut winter 2024, question 4, on an exact instance
D, C, E, G, A = P(0, 0), P(36, 0), P(0, 18), P(0, 48), P(16, 0)
u = E - C
B = sp.simplify(C + ((A - C).dot(u) / u.dot(u)) * u)        # foot of the perpendicular from A to CE
ok("C2: CE is perpendicular to AB", sp.simplify((B - A).dot(E - C)) == 0)
ok("C2: order C, B, E", 0 < sp.N((B - C).dot(u) / u.dot(u)) < 1)
OL, OR_ = (A + E) / 2, (A + C) / 2                           # centres: AE and AC are diameters
rL, rR = dist(A, E) / 2, dist(A, C) / 2
for name, X in (("D", D), ("A", A), ("B", B), ("E", E)):
    ok(f"C2: {name} on the left circle", sp.simplify(dist(X, OL) - rL) == 0)
for name, X in (("A", A), ("B", B), ("C", C)):
    ok(f"C2: {name} on the right circle", sp.simplify(dist(X, OR_) - rR) == 0)
s = sp.symbols("s")
Fs = C + s * (G - C)
roots = sp.solve(sp.Eq((Fs - OR_).dot(Fs - OR_), rR**2), s)
sF = [r for r in roots if r != 0][0]
F = sp.simplify(C + sF * (G - C))
ok("C2: F on the right circle, between C and G", sp.simplify(dist(F, OR_) - rR) == 0 and 0 < sF < 1)
ok("C2: F and A on opposite sides of the line BC", cross(B - C, F - C) * cross(B - C, A - C) < 0)
H, tH = meet(A, F - A, C, B - C)
ok("C2: H on the chord AF", 0 < sp.N(tH) < 1)
ok("C2: given angle GEC = angle CHA holds on the instance", same_angle(G, E, C, C, H, A))
ok("C2a: angle EDA = angle CBA", same_angle(E, D, A, C, B, A))
ok("C2b: angle AFC = angle ABC", same_angle(A, F, C, A, B, C))
ok("C2b: angle GDA + angle AFG = 180", sp.simplify(cosang(G, D, A) + cosang(A, F, G)) == 0)
# G, D, A, F concyclic: the circle with diameter AG (right angles at D and F)
OG = (A + G) / 2
ok("C2b: G, D, A, F on one circle",
   sp.simplify(dist(D, OG) - dist(A, G) / 2) == 0 and sp.simplify(dist(F, OG) - dist(A, G) / 2) == 0)
ok("C2c: CE bisects angle DCG", same_angle(D, C, E, E, C, G))
ok("C2c: CG/CD = GE/DE", sp.simplify(dist(C, G) / dist(C, D) - dist(G, E) / dist(D, E)) == 0)
ok("C2d: angle CBA = 90 and angle EDA = 90",
   cosang(C, B, A) == 0 and cosang(E, D, A) == 0)
ok("C2d: the equation gives x = 30 (x positive)",
   sp.solve(sp.Eq((2 * x) ** 2, 36**2 + (18 + x) ** 2), x) == [30])
xr = sp.symbols("xr")
ok("C2d: roots of x^2 - 12x - 540 are 30 and -18", set(sp.solve(xr**2 - 12 * xr - 540, xr)) == {30, -18})
ok("C2d: 3x^2 - 36x - 1620 = 3(x^2 - 12x - 540)",
   sp.expand(4 * xr**2 - (1296 + 324 + 36 * xr + xr**2) - 3 * (xr**2 - 12 * xr - 540)) == 0)
ok("C2d: EG = 30", dist(E, G) == 30)
ok("C2d: CG = 60", dist(C, G) == 60)
ok("C2d: 36^2 + 48^2 = 60^2", 36**2 + 48**2 == 60**2 and dist(D, G) == 48)

# ---------- Self-check ----------
ok("self2: DC = 3", sp.solve(sp.Eq(R(2) / x, R(4, 6)), x) == [3])
ok("self2: triangle 4, 6, 5 exists", 4 + 5 > 6)
A, B, C = tri(9, 6, 10)
ok("self3: BD = 6", dist(B, foot(A, B, C)) == 6)
ok("self6: ratio of areas 3/4", R(3, 4) == R(3) / 4)

print(f"\n{count} checks passed")
