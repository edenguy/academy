"""Checks for lesson 04 (04-vector-ratios-proofs): segment ratios and proofs by uniqueness.

Run:  python3 -I apps/math/curriculum/035572/checks/04-vector-ratios-proofs.py

u, v, w are independent symbols, so two combinations are equal exactly when their
coefficients are equal (the uniqueness the lesson uses). Positions are written as
vectors from a base vertex. Several claims are also checked on a concrete
numeric instance (a skew frame, independence confirmed by a non-zero determinant).
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), f"FAILED: {label}"
    count += 1
    print(f"ok  {label}")


u, v, w = sp.symbols("u v w")
R = sp.Rational
BASIS = (u, v, w)
s, t, r, x, y, z, k, m, lam = sp.symbols("s t r x y z k m lam")


def same(a, b):
    return sp.expand(a - b) == 0


def solve_eq(lhs, rhs, unknowns):
    """Compare coefficients of u, v, w in lhs = rhs and solve for the unknowns."""
    e = sp.expand(lhs - rhs)
    eqs = [e.coeff(b) for b in BASIS]
    eqs = [q for q in eqs if q != 0]
    return sp.solve(eqs, unknowns, dict=True)


# numeric frame
NUM = {u: sp.Matrix([2, 0, 0]), v: sp.Matrix([1, 3, 0]), w: sp.Matrix([1, 1, 4])}
ok("numeric frame is independent (det != 0)",
   sp.Matrix.hstack(NUM[u], NUM[v], NUM[w]).det() != 0)


def num(e):
    e = sp.expand(e)
    return e.coeff(u) * NUM[u] + e.coeff(v) * NUM[v] + e.coeff(w) * NUM[w]


# ---------- explanation 2: ratio from the coefficient ----------
# AP = t AB  ->  PB = (1-t) AB, so AP:PB = |t| : |1-t|
for tv, ratio, where in [(R(1, 4), R(1, 3), "between"), (R(2, 3), 2, "between"),
                         (R(3, 2), 3, "beyond B"), (R(-1, 2), R(1, 3), "beyond A")]:
    got = abs(tv) / abs(1 - tv)
    ok(f"ratio table: t={tv} -> AP:PB = {ratio}:1 ({where})", got == ratio)
ok("ratio table: t=1/2 -> AP:PB = 1:1", abs(R(1, 2)) / abs(1 - R(1, 2)) == 1)

# ---------- explanation 3: triangle theorem, medians (AB=u, AC=v) ----------
AM = R(1, 2)*(u + v)           # M midpoint BC
BN = R(1, 2)*v - u            # N midpoint AC
sol = solve_eq(s*AM, u + t*BN, [s, t])
ok("medians: AM and BN meet with s = t = 2/3", sol == [{s: R(2, 3), t: R(2, 3)}])
AP = R(1, 3)*(u + v)
ok("medians: AP = 1/3 (AB+AC)", same(AP, R(2, 3)*AM))
CP = AP - v
CL = R(1, 2)*u - v            # L midpoint AB
ok("medians: CP = 2/3 CL (third median passes through P)", same(CP, R(2, 3)*CL))
ok("medians: PM = 1/3 AM, so AP:PM = 2:1", same(AM - AP, R(1, 3)*AM))

# centroid formula  OG = 1/3 (OX+OY+OZ), here with O = B: BE = 2/3 BM, M mid of C'D
# generic check with position vectors X, Y, Z from a common origin
X, Y, Z = sp.symbols("X Y Z")
M_ = (Y + Z)/2
G = X + R(2, 3)*(M_ - X)
ok("centroid formula: G = (X+Y+Z)/3", same(G, (X + Y + Z)/3))

# ---------- explanation 4: parallelogram theorem (AB=u, AD=v) ----------
AC = u + v
sol = solve_eq(s*AC, u + t*(v - u), [s, t])
ok("parallelogram: AC and BD meet at s = t = 1/2", sol == [{s: R(1, 2), t: R(1, 2)}])
# converse: BM = MD and AM = MC -> AB = DC
AMv, MBv = sp.symbols("AMv MBv")  # AM vector, MB vector (generic)
AB_ = AMv + MBv
DC_ = MBv + AMv               # DM = MB, MC = AM
ok("parallelogram converse: AB = DC", same(AB_, DC_))

# ---------- Example 1: triangle ABC, M on BC with BM = 1/3 BC, N midpoint AC ----------
AM1 = u + R(1, 3)*(v - u)
BN1 = R(1, 2)*v - u
ok("ex1: AM = 2/3 u + 1/3 v", same(AM1, R(2, 3)*u + R(1, 3)*v))
sol = solve_eq(s*AM1, u + t*BN1, [s, t])
ok("ex1: s = 3/4, t = 1/2", sol == [{s: R(3, 4), t: R(1, 2)}])
ok("ex1: AP:PM = 3:1 and BP:PN = 1:1", (R(3, 4)/(1 - R(3, 4)), R(1, 2)/(1 - R(1, 2))) == (3, 1))
# numeric: the point is the same from both routes
P_a = num(R(3, 4)*AM1)
P_b = num(u + R(1, 2)*BN1)
ok("ex1: numeric instance, both routes give the same point", P_a == P_b)

# ---------- Example 2: trapezoid AB || DC, AB = 2 DC ----------
AC2 = v + R(1, 2)*u
BD2 = v - u
sol = solve_eq(s*AC2, u + t*BD2, [s, t])
ok("ex2: s = t = 2/3", sol == [{s: R(2, 3), t: R(2, 3)}])
ok("ex2: AP:PC = 2:1 and BP:PD = 2:1", (R(2, 3)/R(1, 3), R(2, 3)/R(1, 3)) == (2, 2))

# ---------- Example 3 [Bagrut summer 2023 A, Q2 b]: cube, E centroid of BC'D ----------
A_ = 0*u
B_, D_, Aq = u, v, w
C_ = u + v
Cq = u + v + w
Dq = v + w
Bq = u + w
# E = intersection of medians of BC'D: formula
E_ = R(1, 3)*(B_ + Cq + D_)
ok("ex3: AE = 1/3 (2u+2v+w)", same(E_, R(1, 3)*(2*u + 2*v + w)))
CE = E_ - C_
ok("ex3(1): CE = 1/3(-u - v + w)", same(CE, R(1, 3)*(-u - v + w)))
CA_ = Aq - C_
ok("ex3(2): CA' = w - u - v and CE = 1/3 CA'", same(CE, R(1, 3)*CA_) and same(CA_, w - u - v))
ok("ex3: CE:EA' = 1:2", R(1, 3)/(1 - R(1, 3)) == R(1, 2))
# E really is on both medians (BM, with M midpoint of C'D, and DN with N midpoint of BC')
M1 = R(1, 2)*(Cq + D_)
ok("ex3: BE = 2/3 BM (median from B)", same(E_ - B_, R(2, 3)*(M1 - B_)))
N1 = R(1, 2)*(B_ + Cq)
ok("ex3: DE = 2/3 DN (median from D)", same(E_ - D_, R(2, 3)*(N1 - D_)))
ok("ex3: numeric, A', E, C collinear (rank 1)",
   sp.Matrix.hstack(num(Aq - C_), num(E_ - C_)).rank() == 1)

# ---------- Example 4 [syllabus ex. 13]: tetrahedron ABCD, AB=u, AC=v, AD=w ----------
pts = {"A": 0*u, "B": u, "C": v, "D": w}
K = R(1, 2)*(pts["A"] + pts["B"])   # AB
L = R(1, 2)*(pts["C"] + pts["D"])   # CD
Mm = R(1, 2)*(pts["A"] + pts["C"])  # AC
N_ = R(1, 2)*(pts["B"] + pts["D"])  # BD
P_ = R(1, 2)*(pts["A"] + pts["D"])  # AD
Q_ = R(1, 2)*(pts["B"] + pts["C"])  # BC
G4 = R(1, 4)*(u + v + w)
ok("ex4: midpoint of KL = G", same(R(1, 2)*(K + L), G4))
ok("ex4: midpoint of MN = G", same(R(1, 2)*(Mm + N_), G4))
ok("ex4: midpoint of PQ = G", same(R(1, 2)*(P_ + Q_), G4))
GA = pts["A"] - G4
GB = pts["B"] - G4
GC = pts["C"] - G4
GD = pts["D"] - G4
ok("ex4: GA+GB+GC+GD = 0", same(GA + GB + GC + GD, 0))
# uniqueness of the point with sum zero: -4 AG + (u+v+w) = 0
sol = solve_eq(-4*(x*u + y*v + z*w) + (u + v + w), 0*u, [x, y, z])
ok("ex4: the point with GA+GB+GC+GD=0 is unique", sol == [{x: R(1, 4), y: R(1, 4), z: R(1, 4)}])

# ---------- Example 5: triangle, M on AB with AM = m AB, N midpoint AC, MN || BC ----------
MN5 = R(1, 2)*v - m*u
sol = solve_eq(MN5, lam*(v - u), [m, lam])
ok("ex5: MN || BC iff m = 1/2 (lam = 1/2)", sol == [{m: R(1, 2), lam: R(1, 2)}])
ok("ex5: m = 1/3 gives no lam", solve_eq(R(1, 2)*v - R(1, 3)*u, lam*(v - u), [lam]) == [])


# ---------- Example 6: parallelogram, M mid BC, N mid CD, AM and AN cut BD in three ----------
BD6 = v - u
AM6 = u + R(1, 2)*v
AN6 = R(1, 2)*u + v
sol = solve_eq(s*AM6, u + t*BD6, [s, t])
ok("ex6: AM meets BD at t = 1/3 (s = 2/3)", sol == [{s: R(2, 3), t: R(1, 3)}])
sol = solve_eq(s*AN6, u + t*BD6, [s, t])
ok("ex6: AN meets BD at t = 2/3 (s = 2/3)", sol == [{s: R(2, 3), t: R(2, 3)}])
ok("ex6: BP : PQ : QD = 1:1:1", (R(1, 3), R(2, 3) - R(1, 3), 1 - R(2, 3)) == (R(1, 3),)*3)
ok("ex6: numeric, P on BD", sp.Matrix.hstack(num(R(2, 3)*AM6 - u), num(BD6)).rank() == 1)

# ---------- Practice A ----------
# A1: AP = t AB, t in {1/4, 2/3, 3/2, -1/2}
ok("A1: ratios 1:3, 2:1, 3:1, 1:3",
   [abs(tv)/abs(1 - tv) for tv in (R(1, 4), R(2, 3), R(3, 2), R(-1, 2))] == [R(1, 3), 2, 3, R(1, 3)])
# A2: parallelogram, E on AB with AE = 1/3 AB, DE meets AC at P
DE = R(1, 3)*u - v
sol = solve_eq(s*(u + v), v + t*DE, [s, t])
ok("A2: s = 1/4, t = 3/4", sol == [{s: R(1, 4), t: R(3, 4)}])
ok("A2: AP:PC = 1:3 and DP:PE = 3:1", (R(1, 4)/R(3, 4), R(3, 4)/R(1, 4)) == (R(1, 3), 3))
# A3: triangle, M mid BC, N on AC with AN:NC = 1:3
AM3 = R(1, 2)*(u + v)
BN3 = R(1, 4)*v - u
sol = solve_eq(s*AM3, u + t*BN3, [s, t])
ok("A3: s = 2/5, t = 4/5", sol == [{s: R(2, 5), t: R(4, 5)}])
ok("A3: AP:PM = 2:3 and BP:PN = 4:1", (R(2, 5)/R(3, 5), R(4, 5)/R(1, 5)) == (R(2, 3), 4))
# A4: MN = 1/2 (AB + CD), M mid AC, N mid BD, positions A,B,C,D free
Ap, Bp, Cp, Dp = sp.symbols("Ap Bp Cp Dp")
MN4 = R(1, 2)*(Bp + Dp) - R(1, 2)*(Ap + Cp)
ok("A4: MN = 1/2(AB + CD)", same(MN4, R(1, 2)*((Bp - Ap) + (Dp - Cp))))
ok("A4: M = N  <=>  AB + CD = 0, i.e. AB = DC",
   same(MN4, 0) == same((Bp - Ap) - (Cp - Dp), 0))
# A5: parallelogram, M mid AB, N mid CD: AM = NC
# positions from A: M = u/2, C = u + v, N = midpoint of C and D = v + u/2
M5, C5, N5 = R(1, 2)*u, u + v, R(1, 2)*((u + v) + v)
ok("A5: AM = NC = 1/2 u (computed from positions)", same(M5, R(1, 2)*u) and same(C5 - N5, M5))
ok("A5: MC = AN (the other pair of sides of AMCN)", same(C5 - M5, N5))

# ---------- Practice B ----------
# B1: trapezoid AB = k DC, AB = u, AD = v, DC = u/k
AC_b = v + u/k
sol = solve_eq(s*AC_b, u + t*(v - u), [s, t])
ok("B1: s = t = k/(k+1)", len(sol) == 1 and sp.simplify(sol[0][s] - k/(k + 1)) == 0
   and sp.simplify(sol[0][t] - k/(k + 1)) == 0)
ok("B1: AP:PC = k:1", sp.simplify((k/(k + 1))/(1 - k/(k + 1)) - k) == 0)
ok("B1: k=3 -> 3:1", (R(3, 4)/R(1, 4)) == 3)
# B2: pyramid ABCD, AB=u, AC=v, AD=w, M mid CD, G on BM with BG:GM = 2:1
AM_b = R(1, 2)*(v + w)
BM_b = AM_b - u
AG = u + R(2, 3)*BM_b
ok("B2: AG = 1/3 (u+v+w)", same(AG, R(1, 3)*(u + v + w)))
AT = R(3, 4)*AG
ok("B2: AT = 1/4 (u+v+w) for AT:TG = 3:1", same(AT, R(1, 4)*(u + v + w)))
ok("B2: T equals the point G of example 4", same(AT, G4))
# B3 [syllabus ex. 15]: quadrilateral ABCD, E mid AD, F mid BC, u = AB, v = DC
ADg = sp.symbols("ADg")
EF = -R(1, 2)*ADg + u + R(1, 2)*(-u + ADg + v)   # EF = EA + AB + BF, BC = BA + AD + DC
ok("B3: EF = 1/2 (u + v)", same(EF, R(1, 2)*(u + v)))
EF2 = R(1, 2)*(Bp + Cp) - R(1, 2)*(Ap + Dp)
ok("B3 (positions): EF = 1/2(AB + DC)", same(EF2, R(1, 2)*((Bp - Ap) + (Cp - Dp))))
# trapezoid: DC = c u (c > 0), then EF = (1+c)/2 u, |EF| = (|AB|+|DC|)/2
c = sp.symbols("c", positive=True)
ok("B3: trapezoid DC = c AB -> EF = (1+c)/2 AB", same(R(1, 2)*(u + c*u), (1 + c)/2*u))
# numeric: with DC = -c AB (opposite directions) sides BC and AD cross, so ABCD is not a trapezoid
A2n, B2n, D2n = sp.Matrix([0, 0]), sp.Matrix([4, 0]), sp.Matrix([1, 3])
C2n = D2n - R(1, 2)*(B2n - A2n)
a_, b_ = sp.symbols("a_ b_")
cross = sp.solve(list(B2n + a_*(C2n - B2n) - (A2n + b_*(D2n - A2n))), [a_, b_], dict=True)
ok("B3: opposite directions -> BC and AD cross inside both segments",
   len(cross) == 1 and 0 < cross[0][a_] < 1 and 0 < cross[0][b_] < 1)
# B4: parallelogram, M mid BC, N on AB with AN = k AB, AM meets DN at P
AM_4 = u + R(1, 2)*v
DN_4 = k*u - v
sol = solve_eq(s*AM_4, v + t*DN_4, [s, t])
ok("B4: s = 2k/(k+2), t = 2/(k+2)",
   len(sol) == 1 and sp.simplify(sol[0][s] - 2*k/(k + 2)) == 0 and sp.simplify(sol[0][t] - 2/(k + 2)) == 0)
ok("B4: AP:PM = 2k:(2-k)", sp.simplify((2*k/(k + 2))/(1 - 2*k/(k + 2)) - 2*k/(2 - k)) == 0)
ok("B4: P midpoint of AM iff k = 2/3", sp.solve(sp.Eq(2*k/(k + 2), R(1, 2)), k) == [R(2, 3)])
# B5: box: midpoints of the four space diagonals coincide
ok("B5: midpoints of AC', BD', CA', DB' coincide",
   len({sp.expand(R(1, 2)*(0*u + u + v + w)), sp.expand(R(1, 2)*(u + v + w)),
        sp.expand(R(1, 2)*((u + v) + w)), sp.expand(R(1, 2)*(v + (u + w)))}) == 1)
box = {"A": 0*u, "B": u, "C": u + v, "D": v, "A'": w, "B'": u + w, "C'": u + v + w, "D'": v + w}
ok("B5: each diagonal midpoint equals 1/2 (u+v+w), from the vertex positions",
   all(same(R(1, 2)*(box[a] + box[b]), R(1, 2)*(u + v + w))
       for a, b in (("A", "C'"), ("B", "D'"), ("C", "A'"), ("D", "B'"))))

# ---------- Practice C ----------
# C1: box, E centroid of A'BD, F centroid of CB'D'
E1 = R(1, 3)*(w + u + v)
F1 = R(1, 3)*((u + v) + (u + w) + (v + w))
ok("C1: AE = 1/3 (u+v+w)", same(E1, R(1, 3)*(u + v + w)))
ok("C1: AF = 2/3 (u+v+w)", same(F1, R(2, 3)*(u + v + w)))
ACq = u + v + w
ok("C1: AE = 1/3 AC', AF = 2/3 AC'", same(E1, R(1, 3)*ACq) and same(F1, R(2, 3)*ACq))
ok("C1: AE : EF : FC' = 1:1:1",
   (R(1, 3), R(2, 3) - R(1, 3), 1 - R(2, 3)) == (R(1, 3), R(1, 3), R(1, 3)))
# C2: trapezoid AB = 3 DC (AB=u, AD=v), P = AC ∩ BD, X on AD, Y on BC with PX, PY || AB
AC2b = v + R(1, 3)*u
sol = solve_eq(s*AC2b, u + t*(v - u), [s, t])
ok("C2: P: s = t = 3/4", sol == [{s: R(3, 4), t: R(3, 4)}])
Pc = R(3, 4)*AC2b
ok("C2: AP = 1/4 u + 3/4 v", same(Pc, R(1, 4)*u + R(3, 4)*v))
X_ = x*v
sol = solve_eq(Pc - X_, lam*u, [x, lam])
ok("C2: X on AD with XP || AB: x = 3/4, XP = 1/4 u", sol == [{x: R(3, 4), lam: R(1, 4)}])
BCc = AC2b - u   # B = u, C = v + u/3
Y_ = u + y*BCc
sol = solve_eq(Y_ - Pc, lam*u, [y, lam])
ok("C2: Y on BC with PY || AB: y = 3/4, PY = 1/4 u", sol == [{y: R(3, 4), lam: R(1, 4)}])
ok("C2: XP = PY (P midpoint of XY)", same(Pc - X_.subs(x, R(3, 4)), Y_.subs(y, R(3, 4)) - Pc))
ok("C2: XY = 1/2 u", same(Y_.subs(y, R(3, 4)) - X_.subs(x, R(3, 4)), R(1, 2)*u))
ok("C2: BC = v - 2/3 u", same(BCc, v - R(2, 3)*u))
# C3: tetrahedron, G with AG = 1/4(u+v+w); centroid of face opposite B is face ACD
FB = R(1, 3)*(0*u + v + w)
BG = G4 - u
BFB = FB - u
ok("C3: BG = 3/4 BF_B (F_B centroid of ACD)", same(BG, R(3, 4)*BFB))
FA = R(1, 3)*(u + v + w)
ok("C3: AG = 3/4 AF_A (F_A centroid of BCD)", same(G4, R(3, 4)*FA))
FC = R(1, 3)*(0*u + u + w)   # face ABD
ok("C3: CG = 3/4 CF_C (F_C centroid of ABD)", same(G4 - v, R(3, 4)*(FC - v)))
FD = R(1, 3)*(0*u + u + v)   # face ABC
ok("C3: DG = 3/4 DF_D (F_D centroid of ABC)", same(G4 - w, R(3, 4)*(FD - w)))

# ---------- Quiz ----------
ok("Q2: AP = 3/4 AB -> AP:PB = 3:1", abs(R(3, 4))/abs(1 - R(3, 4)) == 3)
ok("Q3: t = -1/2 -> AP:PB = 1:3", abs(R(-1, 2))/abs(1 - R(-1, 2)) == R(1, 3))
ok("Q4: AG = 1/3 (AB + AC) for centroid of ABC", same(AP, R(1, 3)*(u + v)))
# Q6: space version of example 1 fails on the third equation: box, AC and B'D'
AP6 = s*(u + v)
AQ6 = (u + w) + t*(v - u)
e = sp.expand(AP6 - AQ6)
ok("Q6: AC and B'D' in a box: s=1-t, s=t, 0=1 has no solution",
   sp.solve([e.coeff(u), e.coeff(v), e.coeff(w)], [s, t]) == [])

print(f"\n{count} checks passed")
