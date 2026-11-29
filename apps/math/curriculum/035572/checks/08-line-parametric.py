"""Checks for lesson 08 (08-line-parametric.md). Run: python3 -I 08-line-parametric.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Lines are given as (point, direction) pairs of sympy Matrices.
"""
import sympy as sp

t, s, m, k, a, b, c = sp.symbols("t s m k a b c")
R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def V(*xs):
    return sp.Matrix([sp.sympify(x) for x in xs])


def pt(line, par):
    p, d = line
    return p + par * d


def on_line(line, q):
    """Return the parameter t with q = p + t d, or None."""
    p, d = line
    q = sp.Matrix(q)
    sol = sp.solve(list(p + t * d - q), t, dict=True)
    return sol[0][t] if sol else None


def proportional(d1, d2):
    n = len(d1)
    for i in range(n):
        for j in range(i + 1, n):
            if sp.simplify(d1[i] * d2[j] - d1[j] * d2[i]) != 0:
                return False
    return True


def classify(l1, l2):
    """Return ('coincide'|'parallel'|'intersect'|'skew', point or None)."""
    (p1, d1), (p2, d2) = l1, l2
    if proportional(d1, d2):
        return ("coincide", None) if on_line(l1, p2) is not None else ("parallel", None)
    eqs = list(p1 + t * d1 - p2 - s * d2)
    sol = sp.solve(eqs, [t, s], dict=True)
    if not sol:
        return ("skew", None)
    return ("intersect", tuple(pt(l1, sol[0][t])))


# ---------- Explanation ----------
# section 1: line through A, B: x = A + t(B-A); t=0 -> A, t=1 -> B, t=1/2 -> midpoint
A, B = V(1, 2, 3), V(4, 0, 5)
L = (A, B - A)
ok("expl t=0 is A, t=1 is B", pt(L, 0) == A and pt(L, 1) == B)
ok("expl t=1/2 is midpoint", pt(L, R(1, 2)) == (A + B) / 2)
# the same line written from B with direction A-B: s = 1 - t
ok("expl reversed form, s = 1-t", all(sp.simplify(x) == 0 for x in (pt((B, A - B), 1 - t) - pt(L, t))))
# uniqueness of t: a + t d = a + t' d  =>  t = t' (d != 0)
ok("expl one point per parameter", sp.solve(list(t * V(3, -2, 2) - s * V(3, -2, 2)), t, dict=True) == [{t: s}])
# distance travelled |t d| = |t| |d|
d = V(3, -2, 2)
ok("expl |t d| = |t||d|, |d| = sqrt(17)", sp.simplify((t * d).norm() - sp.Abs(t) * sp.sqrt(17)) == 0 and d.norm() == sp.sqrt(17))
# section 4: line a x + b y = c has direction (b, -a): check with symbols
x0, y0 = sp.symbols("x0 y0")
ok("expl direction of ax+by=c is (b,-a)", sp.expand(a * (x0 + t * b) + b * (y0 - t * a) - (a * x0 + b * y0)) == 0)
# slope of x=(a1,a2)+t(d1,d2) is d2/d1
d1s, d2s, a1s, a2s, xx = sp.symbols("d1s d2s a1s a2s xx")
tt = (xx - a1s) / d1s
ok("expl slope = d2/d1", sp.simplify(sp.diff(a2s + tt * d2s, xx) - d2s / d1s) == 0)
# section 6: uniqueness of the intersection point; plane case solves for any a2-a1
# in the plane, t*d1 - s*d2 = w has determinant -(p1 q2 - p2 q1): nonzero exactly when
# the directions are not proportional, so the solution exists and is unique
p1s, p2s, q1s, q2s = sp.symbols("p1s p2s q1s q2s")
ok("expl plane: determinant of the 2x2 system is -(p1 q2 - p2 q1)",
   sp.expand(sp.Matrix([[p1s, -q1s], [p2s, -q2s]]).det() + (p1s * q2s - p2s * q1s)) == 0)

# ---------- Solved examples ----------
# Ex 1
A, B = V(1, 2, 3), V(4, 0, 5)
L = (A, B - A)
ok("ex1 direction (3,-2,2)", B - A == V(3, -2, 2))
ok("ex1 C(7,-2,7) on line at t=2", on_line(L, (7, -2, 7)) == 2)
ok("ex1 D(-2,4,1) on line at t=-1", on_line(L, (-2, 4, 1)) == -1)
ok("ex1 E(2,2,4) not on line", on_line(L, (2, 2, 4)) is None)
ok("ex1 E: x gives t=1/3, then y=4/3", pt(L, R(1, 3))[0] == 2 and pt(L, R(1, 3))[1] == R(4, 3))
ok("ex1 midpoint (5/2,1,4)", pt(L, R(1, 2)) == V(R(5, 2), 1, 4))
ok("ex1 z=7 at t=2", pt(L, 2)[2] == 7 and pt(L, 2) == V(7, -2, 7))

# Ex 2
P2, Q2 = V(2, 1), V(5, 7)
d2 = Q2 - P2
ok("ex2a direction (3,6), proportional to (1,2)", d2 == V(3, 6) and proportional(d2, V(1, 2)))
ok("ex2a y=2x-3 through both points", 2 * 2 - 3 == 1 and 2 * 5 - 3 == 7)
ms, ns = sp.symbols("ms ns")
ok("ex2a m=2, n=-3 solved from P and Q", sp.solve([ms * 2 + ns - 1, ms * 5 + ns - 7], [ms, ns]) == {ms: 2, ns: -3})
ok("ex2b y=-x/2+4 -> x=(0,4)+t(2,-1)", all(sp.simplify(pt((V(0, 4), V(2, -1)), t)[1] - (-pt((V(0, 4), V(2, -1)), t)[0] / 2 + 4)) == 0 for _ in [0]))
ok("ex2d 3x+2y=12 with (0,6)+t(2,-3)", sp.expand(3 * (2 * t) + 2 * (6 - 3 * t) - 12) == 0)

# Ex 3
l1 = (V(1, 0, 2), V(2, 1, -1))
l2 = (V(3, 1, 1), V(-4, -2, 2))
l3 = (V(0, 0, 0), V(-4, -2, 2))
l4 = (V(5, 0, 0), V(-2, 1, 1))
l5 = (V(0, 0, 0), V(1, 1, 1))
ok("ex3 (3,1,1) on l1 at t=1", on_line(l1, (3, 1, 1)) == 1)
ok("ex3 l2 coincides with l1", classify(l1, l2)[0] == "coincide")
ok("ex3 origin not on l1", on_line(l1, (0, 0, 0)) is None)
ok("ex3 l3 parallel to l1", classify(l1, l3)[0] == "parallel")
r4 = classify(l1, l4)
ok("ex3 l4 meets l1 at (3,1,1)", r4 == ("intersect", (3, 1, 1)))
ok("ex3 l4 at s=1 and l1 at t=1", pt(l1, 1) == V(3, 1, 1) and pt(l4, 1) == V(3, 1, 1))
ok("ex3 l5 skew to l1", classify(l1, l5)[0] == "skew")
ok("ex3 l5 first two eq give t=s=-1, third fails",
   (1 + 2 * (-1) == -1) and (-1 == -1) and (2 - (-1) != -1))

# Ex 4
l1 = (V(0, 0, 0), V(1, 2, 1))
sol = sp.solve([t - 1, 2 * t - (1 + s), t - (k + s)], [t, s, k], dict=True)
ok("ex4 intersect only for k=0", sol == [{t: 1, s: 1, k: 0}])
ok("ex4 point (1,2,1)", pt(l1, 1) == V(1, 2, 1) and pt((V(1, 1, 0), V(0, 1, 1)), 1) == V(1, 2, 1))
ok("ex4 directions not proportional", not proportional(V(1, 2, 1), V(0, 1, 1)))
ok("ex4 k=1 gives skew", classify(l1, (V(1, 1, 1), V(0, 1, 1)))[0] == "skew")
ok("ex4 k=0 gives intersect", classify(l1, (V(1, 1, 0), V(0, 1, 1)))[0] == "intersect")

# Ex 5: Bagrut summer 2024 moed A, Q2 a
l1 = (V(0, 0, 0), V(-1, 3, 0))
for kv in (0, 1, 2, R(1, 3), -5):
    l2 = (V(1, -3, 0), V(0, kv, 1))
    ok(f"ex5 intersection A=(1,-3,0) for k={kv}", classify(l1, l2) == ("intersect", (1, -3, 0)))
l2k = (V(1, -3, 0), V(0, k, 1))
sol = sp.solve(list(pt(l1, t) - pt(l2k, m)), [t, m], dict=True)
ok("ex5 symbolic k: t=-1, m=0", sol == [{t: -1, m: 0}])
ok("ex5 A on l1 at t=-1 and on l2 at m=0", pt(l1, -1) == V(1, -3, 0) and pt(l2k, 0) == V(1, -3, 0))

# Ex 6: drones
P = (V(0, 0, 10), V(2, 1, 0))
Q = (V(10, 0, 10), V(-1, 2, 0))
r = classify(P, Q)
ok("ex6 paths meet at (8,4,10)", r == ("intersect", (8, 4, 10)))
sol = sp.solve(list(pt(P, t) - pt(Q, s)), [t, s], dict=True)[0]
ok("ex6 P at t=4, Q at s=2", sol == {t: 4, s: 2})
ok("ex6 at time 4 Q is at (6,8,10), not (8,4,10)", pt(Q, 4) == V(6, 8, 10) and pt(P, 4) == V(8, 4, 10))
ok("ex6 at time 2 P is at (4,2,10)", pt(P, 2) == V(4, 2, 10) and pt(Q, 2) == V(8, 4, 10))
# collision variant: Q starts at (12,-4,10)
Q2c = (V(12, -4, 10), V(-1, 2, 0))
ok("ex6b same time t=4 at (8,4,10)", pt(Q2c, 4) == V(8, 4, 10) and pt(P, 4) == V(8, 4, 10))
cd, dd = sp.symbols("cd dd")
sol = sp.solve(list(pt(P, 4) - pt((V(cd, dd, 10), V(-1, 2, 0)), 4)), [cd, dd], dict=True)
ok("ex6b unique start (12,-4)", sol == [{cd: 12, dd: -4}])
# collision at same t for all t? only at t=4
ok("ex6b P-Q separation vanishes only at t=4",
   sp.solve(list(pt(P, t) - pt(Q2c, t)), t, dict=True) == [{t: 4}])

# ---------- Practice, level A ----------
# a1
A, B = V(2, -1, 4), V(5, 3, 4)
L = (A, B - A)
ok("a1 direction (3,4,0)", B - A == V(3, 4, 0))
ok("a1 B at t=1", on_line(L, (5, 3, 4)) == 1)
ok("a1 x=-1 at t=-1 gives (-1,-5,4)", pt(L, -1) == V(-1, -5, 4))
ok("a1 every point has z=4", sp.simplify(pt(L, t)[2] - 4) == 0)
# a2
P, Q = V(1, 5), V(3, 1)
d = Q - P
ok("a2a direction (2,-4) ~ (1,-2)", d == V(2, -4) and proportional(d, V(1, -2)))
ok("a2a y=-2x+7 passes both", -2 * 1 + 7 == 5 and -2 * 3 + 7 == 1)
ok("a2a m=-2, n=7 solved from P and Q", sp.solve([ms * 1 + ns - 5, ms * 3 + ns - 1], [ms, ns]) == {ms: -2, ns: 7})
ok("a2b y=x/2+3 with (0,3)+t(2,1)", pt((V(0, 3), V(2, 1)), t)[1] - (pt((V(0, 3), V(2, 1)), t)[0] / 2 + 3) == 0)
xs = sp.symbols("xs")
tq = (xs - 1) / 3
ok("a2c y=6-2x", sp.simplify(4 + tq * (-6) - (6 - 2 * xs)) == 0)
# a3
L = (V(3, -1, 2), V(1, 2, -2))
ok("a3 P(7,7,-6) at t=4", on_line(L, (7, 7, -6)) == 4)
ok("a3 Q(5,3,-1) not on line", on_line(L, (5, 3, -1)) is None)
ok("a3 Q first two coords give t=2 but z=-2", pt(L, 2) == V(5, 3, -2))
ok("a3 y=0 at t=1/2 gives (7/2,0,1)", pt(L, R(1, 2)) == V(R(7, 2), 0, 1))
ok("a3 z=0 at t=1 gives (4,1,0)", pt(L, 1) == V(4, 1, 0))
# a4
l1 = (V(0, 1), V(2, 1))
l2 = (V(5, 0), V(-4, -2))
l3 = (V(1, 1), V(1, -1))
ok("a4 l1, l2 parallel distinct", classify(l1, l2)[0] == "parallel")
ok("a4 (5,0) on l1 needs t=5/2 but then y=7/2", pt(l1, R(5, 2)) == V(5, R(7, 2)))
ok("a4 l1, l3 meet at (2/3,4/3)", classify(l1, l3) == ("intersect", (R(2, 3), R(4, 3))))
ok("a4 t=1/3 on l1, s=-1/3 on l3", pt(l1, R(1, 3)) == V(R(2, 3), R(4, 3)) and pt(l3, -R(1, 3)) == V(R(2, 3), R(4, 3)))
# a5
base = (V(1, 2, 3), V(2, 4, 6))
ok("a5 (a) same line", classify(base, (V(0, 0, 0), V(1, 2, 3)))[0] == "coincide")
ok("a5 (b) same line", classify(base, (V(3, 6, 9), V(1, 2, 3)))[0] == "coincide")
ok("a5 (c) not parallel", not proportional(V(2, 4, 6), V(2, 4, 7)))
ok("a5 (d) parallel distinct", classify(base, (V(2, 3, 4), V(1, 2, 3)))[0] == "parallel")
ok("a5 (a) origin at t=-1/2", pt(base, -R(1, 2)) == V(0, 0, 0))
ok("a5 (d) (2,3,4): x gives t=1/2, point (2,4,6)", pt(base, R(1, 2)) == V(2, 4, 6))

# ---------- Practice, level B ----------
# b1
p1 = ((V(1, 1, 1), V(1, 2, 3)), (V(2, 3, 4), V(2, 4, 6)))
p2 = ((V(0, 1, 2), V(1, -1, 0)), (V(1, 0, 5), V(0, 0, 1)))
p3 = ((V(0, 0, 0), V(1, 1, 0)), (V(0, 0, 1), V(1, -1, 0)))
ok("b1 pair 1 coincide", classify(*p1)[0] == "coincide")
ok("b1 pair 1 (2,3,4) on first at t=1", on_line(p1[0], (2, 3, 4)) == 1)
ok("b1 pair 2 intersect at (1,0,2)", classify(*p2) == ("intersect", (1, 0, 2)))
ok("b1 pair 2 t=1, s=-3", pt(p2[0], 1) == V(1, 0, 2) and pt(p2[1], -3) == V(1, 0, 2))
ok("b1 pair 3 skew", classify(*p3)[0] == "skew")
# b2
l1 = (V(1, 2, 0), V(1, 1, 1))
l2k = (V(4, k, 3), V(1, -1, 0))
sol = sp.solve(list(pt(l1, t) - pt(l2k, s)), [t, s, k], dict=True)
ok("b2 intersect only for k=5", sol == [{t: 3, s: 0, k: 5}])
ok("b2 point (4,5,3)", pt(l1, 3) == V(4, 5, 3))
ok("b2 k=5 intersect, k=0 skew", classify(l1, (V(4, 5, 3), V(1, -1, 0)))[0] == "intersect" and classify(l1, (V(4, 0, 3), V(1, -1, 0)))[0] == "skew")
ok("b2 directions not proportional", not proportional(V(1, 1, 1), V(1, -1, 0)))
# b3: Bagrut winter 2026 Q2 b
Bp = V(0, 7, 6)
Ld = V(0, 2, 1)
tr = sp.symbols("tr", real=True)
sol = sp.solve(sp.sqrt(5) * sp.Abs(tr) - 5 * sp.sqrt(5), tr)
ok("b3 |t| = 5", set(sol) == {5, -5})
Av = Bp + (-5) * Ld
ok("b3 y of A negative only for t=-5", (Bp + 5 * Ld)[1] > 0 and Av[1] < 0)
ok("b3 A = (0,-3,1)", Av == V(0, -3, 1))
ok("b3 |AB| = 5 sqrt 5", sp.simplify((Bp - Av).norm() - 5 * sp.sqrt(5)) == 0)
ok("b3 other point (0,17,11) has y>0", Bp + 5 * Ld == V(0, 17, 11))
# b4
L = (V(1, 2, 6), V(1, 1, 2))
ok("b4 z=0 at t=-3: (-2,-1,0)", pt(L, -3) == V(-2, -1, 0))
ok("b4 y=0 at t=-2: (-1,0,2)", pt(L, -2) == V(-1, 0, 2))
ok("b4 x=0 at t=-1: (0,1,4)", pt(L, -1) == V(0, 1, 4))
# b5: ships
SA = (V(0, 0), V(30, 40))
SB = (V(200, 0), V(-35, 20))
sol = sp.solve(list(pt(SA, t) - pt(SB, s)), [t, s], dict=True)[0]
ok("b5 paths cross at (60,80)", pt(SA, sol[t]) == V(60, 80))
ok("b5 A at 2 h, B at 4 h", sol == {t: 2, s: 4})
ok("b5 at t=2 B is at (130,40); at t=4 A at (120,160)", pt(SB, 2) == V(130, 40) and pt(SA, 4) == V(120, 160))
lam = sp.symbols("lam")
sol = sp.solve(list(4 * lam * V(30, 40) - V(60, 80)), lam, dict=True)
ok("b5c lambda = 1/2, velocity (15,20)", sol == [{lam: R(1, 2)}] and R(1, 2) * V(30, 40) == V(15, 20))
ok("b5c |new velocity| = 25", (R(1, 2) * V(30, 40)).norm() == 25)
ok("b5c original speed of A is 50", V(30, 40).norm() == 50)

# ---------- Practice, level C ----------
# c1: Bagrut winter 2025 Q2 b, c(1)
Av = V(0, 0, 0)
Bv = V(6, 8, 0)
cc = sp.symbols("cc", positive=True)
Cv = V(cc, 0, 0)
E = (Bv + Cv) / 2
eq = sp.expand((E - Av).dot(Cv - Bv))
sol = sp.solve(eq, cc)
ok("c1 AE.BC = 0 gives c = 10", sol == [10])
Cv = V(10, 0, 0)
E = (Bv + Cv) / 2
ok("c1 E = (8,4,0)", E == V(8, 4, 0))
# the exam's given |u+v| = |u-v| (u = AE, v = EC) holds for these coordinates
ok("c1 given |u+v| = |u-v| holds", ((E - Av) + (Cv - E)).norm() == ((E - Av) - (Cv - E)).norm())
ok("c1 A, B, C all in the plane z=0", Av[2] == 0 and Bv[2] == 0 and Cv[2] == 0)
Sv = E + V(0, 0, 16)
ok("c1 S = (8,4,16), |SE| = 16", Sv == V(8, 4, 16) and (Sv - E).norm() == 16)
F = Sv + (Cv - Sv) / 4
ok("c1 F = (17/2,3,12)", F == V(R(17, 2), 3, 12))
ok("c1 AC direction (10,0,0)", Cv - Av == V(10, 0, 0))
FM = (F, V(1, 0, 0))
ok("c1 SF = (1/4) SC", F - Sv == (Cv - Sv) / 4)
ok("c1 F on line SC", on_line((Sv, Cv - Sv), tuple(F)) == R(1, 4))
ok("c1 FM parallel to AC", proportional(FM[1], Cv - Av))
# c2
l1 = (V(0, 0, 0), V(1, 2, k))
l2 = (V(1, 1, 1), V(1, k, 1))
sol = sp.solve(list(pt(l1, t) - pt(l2, s)), [t, s, k], dict=True)
ok("c2 intersect only for k=1 (t=0, s=-1)", sol == [{t: 0, s: -1, k: 1}])
ok("c2 never parallel (sample k values)", all(not proportional(V(1, 2, kv), V(1, kv, 1)) for kv in (-3, -1, 0, 1, 2, R(1, 2), sp.sqrt(2), -sp.sqrt(2))))
# the lines share a point exactly when det[d1, d2, P2-P1] = 0
ok("c2 det(d1, d2, P2-P1) = -(k-1)^2", sp.expand(sp.Matrix.hstack(V(1, 2, k), V(1, k, 1), V(1, 1, 1)).det() + (k - 1) ** 2) == 0)
ok("c2 k=1 point is origin", pt((V(1, 1, 1), V(1, 1, 1)), -1) == V(0, 0, 0))
ok("c2 k=2 skew", classify((V(0, 0, 0), V(1, 2, 2)), (V(1, 1, 1), V(1, 2, 1)))[0] == "skew")
ok("c2 k=0 skew", classify((V(0, 0, 0), V(1, 2, 0)), (V(1, 1, 1), V(1, 0, 1)))[0] == "skew")
# the 2x2 minors of directions never all vanish: (1,2,k) x (1,k,1)
minors = [sp.expand(1 * k - 2 * 1), sp.expand(1 * 1 - k * 1), sp.expand(2 * 1 - k * k)]
ok("c2 minors k-2, 1-k, 2-k^2 have no common zero", sp.solve(minors, k) == [])
# c3: box
A0, B0, D0, A1 = V(0, 0, 0), V(a, 0, 0), V(0, b, 0), V(0, 0, c)
C0 = V(a, b, 0)
C1 = V(a, b, c)
D1 = V(0, b, c)
B1 = V(a, 0, c)
l_AC1 = (A0, C1 - A0)
l_BD1 = (B0, D1 - B0)
sol = sp.solve(list(pt(l_AC1, t) - pt(l_BD1, s)), [t, s], dict=True)
ok("c3a diagonals AC', BD' meet with t=s=1/2", sol == [{t: R(1, 2), s: R(1, 2)}])
ok("c3a at the centre (a/2,b/2,c/2)", pt(l_AC1, R(1, 2)) == V(a / 2, b / 2, c / 2))
ok("c3a directions not proportional", sp.simplify(sp.Matrix.hstack(C1 - A0, D1 - B0).rank()) == 2)
lBD = (B0, D0 - B0)
lA1C = (A1, C0 - A1)
sol = sp.solve(list(pt(lBD, s) - pt(lA1C, t)), [t, s], dict=True)
ok("c3b BD and A'C have no common point", sol == [])
ok("c3b numeric a=2,b=3,c=4 skew", classify((V(2, 0, 0), V(-2, 3, 0)), (V(0, 0, 4), V(2, 3, -4)))[0] == "skew")
ok("c3b directions (-a,b,0), (a,b,-c): cross product has component -2ab != 0",
   sp.expand((D0 - B0).cross(C0 - A1)[2] + 2 * a * b) == 0)
ok("c3b det(d1, d2, A'-B) = -abc != 0, so no common point",
   sp.expand(sp.Matrix.hstack(D0 - B0, C0 - A1, A1 - B0).det() + a * b * c) == 0)
ok("c3 centre also lies on A'C and B'D", pt((A1, C0 - A1), R(1, 2)) == V(a / 2, b / 2, c / 2) and pt((B1, D0 - B1), R(1, 2)) == V(a / 2, b / 2, c / 2))

# ---------- Comprehension check ----------
ok("q2 direction (2,4,-4)", V(3, 4, -2) - V(1, 0, 2) == V(2, 4, -4))
L = (V(1, 0, 2), V(2, 4, -4))
ok("q3 (5,8,-6) at t=2", on_line(L, (5, 8, -6)) == 2)
ok("q4 parallel distinct", classify((V(1, 2, 3), V(1, -1, 2)), (V(0, 0, 0), V(2, -2, 4)))[0] == "parallel")
ok("q4 origin at t=-1 gives (0,3,1)", pt((V(1, 2, 3), V(1, -1, 2)), -1) == V(0, 3, 1))
ok("q6 y=3x-1 as (0,-1)+t(1,3)", sp.simplify(pt((V(0, -1), V(1, 3)), t)[1] - (3 * pt((V(0, -1), V(1, 3)), t)[0] - 1)) == 0)
ok("q5 skew example exists", classify((V(0, 0, 0), V(1, 0, 0)), (V(0, 0, 1), V(0, 1, 0)))[0] == "skew")

# extra: claims made in the text
ok("text: two forms of one line coincide", classify((V(1, 2, 3), V(3, -2, 2)), (V(7, -2, 7), V(-3, 2, -2)))[0] == "coincide")
ok("text: c1 AE.BC expression (c^2-36)/2-32", sp.simplify(((6 + cc) / 2) * (cc - 6) + 4 * (-8) - ((cc**2 - 36) / 2 - 32)) == 0)
ok("text: c1 SC = (2,-4,-16)", Cv - Sv == V(2, -4, -16))
ok("text: ex6 speeds, P(2) and Q(4)", pt((V(0, 0, 10), V(2, 1, 0)), 2) == V(4, 2, 10) and pt((V(10, 0, 10), V(-1, 2, 0)), 4) == V(6, 8, 10))
ok("text: b5 A at t=4 is (120,160), B at s=2 is (130,40)", pt(SA, 4) == V(120, 160) and pt(SB, 2) == V(130, 40))
ok("text: a5(c) not proportional, a5(d) point (2,3,4) y at t=1/2 is 4", not proportional(V(2, 4, 6), V(2, 4, 7)) and pt(base, R(1, 2))[1] == 4)

print(f"\n{count} checks passed")
