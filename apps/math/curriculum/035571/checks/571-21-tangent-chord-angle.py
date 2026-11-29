"""Checks for lesson 21 (571-21-tangent-chord-angle.md). Run: python3 -I 571-21-tangent-chord-angle.py

Every numeric answer in the lesson is recomputed here and asserted. Angle answers are
asserted twice: exactly (rational arithmetic) and on a concrete coordinate instance of the
configuration (points on the unit circle, tolerance 1e-9). Proofs are checked on instances.
"""
import cmath
import math

import sympy as sp

count = 0
TOL = 1e-9


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def pt(deg, c=0j, r=1.0):
    """Point on the circle with centre c and radius r at the given polar angle."""
    return c + r * cmath.exp(1j * math.radians(deg))


def ang(P, Q, R):
    """Angle PQR in degrees (vertex Q), between 0 and 180."""
    return abs(math.degrees(cmath.phase((P - Q) / (R - Q))))


def near(x, y):
    return abs(x - y) < TOL


def meet(P, d1, Q, d2):
    """Intersection of the lines P + t*d1 and Q + s*d2."""
    t, s = sp.symbols("t s")
    sol = sp.solve(
        [sp.re(P) + t * sp.re(d1) - sp.re(Q) - s * sp.re(d2),
         sp.im(P) + t * sp.im(d1) - sp.im(Q) - s * sp.im(d2)], [t, s])
    return P + complex(sol[t]) * d1


O = 0j

# ---------- Explanation ----------
# Part 4: the theorem on instances (acute and obtuse angle), tangent at A = pt(0).
A = pt(0)
for b in (40, 104, 150, 170):
    B = pt(b)
    T = A + 1j * A          # on the side of the small arc AB
    S = A - 1j * A
    for c in (200, 260, 330):
        C = pt(c)           # on the big arc AB
        ok(f"expl: TAB = ACB (arc {b}, C at {c})", near(ang(T, A, B), ang(A, C, B)))
    Dp = pt(b / 2)          # on the small arc AB
    ok(f"expl: SAB = AD'B (arc {b})", near(ang(S, A, B), ang(A, Dp, B)))
    ok(f"expl: TAB + SAB = 180 (arc {b})", near(ang(T, A, B) + ang(S, A, B), 180))
    ok(f"expl: TAB = AOB/2 (arc {b})", near(ang(T, A, B), ang(A, O, B) / 2))
# the proof's construction: diameter AD
B = pt(104)
D = -A
T = A + 1j * A
ok("expl: TAD = 90", near(ang(T, A, D), 90))
ok("expl: ABD = 90", near(ang(A, B, D), 90))
ok("expl: TAB = ADB", near(ang(T, A, B), ang(A, D, B)))

# ---------- Solved examples ----------
# Example 1: ACB = 52
B = pt(104); C = pt(200); T = A + 1j * A; S = A - 1j * A
ok("ex1: instance has ACB = 52", near(ang(A, C, B), 52))
ok("ex1: TAB = 52", near(ang(T, A, B), 52))
ok("ex1: SAB = 128", near(ang(S, A, B), 128) and 180 - 52 == 128)
ok("ex1: AOB = 104", near(ang(A, O, B), 104) and 2 * 52 == 104)

# Example 2: B = 70, C = 45
B = pt(90); C = pt(220)
ok("ex2: instance angles 70, 45", near(ang(A, B, C), 70) and near(ang(A, C, B), 45))
ok("ex2: TAB = 45", near(ang(T, A, B), 45))
ok("ex2: SAC = 70", near(ang(S, A, C), 70))
ok("ex2: BAC = 65", near(ang(B, A, C), 65) and 180 - 70 - 45 == 65)
ok("ex2: 45 + 65 + 70 = 180", 45 + 65 + 70 == 180)

# Example 3: tangent parallel to BC  =>  AB = AC
A3 = pt(90)
for th in (35, 80, 110, 160):
    B = pt(90 + th); C = pt(90 - th)
    tangent = 1j * A3
    ok(f"ex3: tangent parallel to BC (theta {th})", near(((C - B) / tangent).imag, 0))
    ok(f"ex3: AB = AC (theta {th})", near(abs(A3 - B), abs(A3 - C)))

# Example 4 (winter 2023, q1b): AOB = 2*alpha, arc / circumference = alpha/180
al = sp.symbols("alpha", positive=True)
ok("ex4: ratio 2a/360 = a/180", sp.simplify(2 * al / 360 - al / 180) == 0)
for a in (20, 37, 75):
    B = pt(2 * a); E = A + 1j * A
    ok(f"ex4: EAB = alpha and AOB = 2 alpha (alpha {a})",
       near(ang(E, A, B), a) and near(ang(A, O, B), 2 * a))
    arc = math.radians(2 * a) * 1.0
    ok(f"ex4: arc / circumference = alpha/180 (alpha {a})", near(arc / (2 * math.pi), a / 180))

# Example 5 (summer 2022 A, q1d): angles of DEF are 2a, 2a, 180 - 4a
ok("ex5: sum 2a + 2a + 180 - 4a = 180", sp.simplify(2 * al + 2 * al + 180 - 4 * al) == 180)
for a in (20, 25, 40):
    Aa = pt(90)
    Bb = pt(90 - (180 - 2 * a))      # arc AB = 2 * angle C = 180 - 2a
    Cc = pt(90 + (180 - 2 * a))
    ok(f"ex5: apex angle 2a, AB = AC (a {a})",
       near(ang(Bb, Aa, Cc), 2 * a) and near(abs(Aa - Bb), abs(Aa - Cc)))
    D = meet(Aa, 1j * Aa, Cc, 1j * Cc)
    E = meet(Aa, 1j * Aa, Bb, 1j * Bb)
    F = meet(Bb, 1j * Bb, Cc, 1j * Cc)
    ok(f"ex5: D left, E right, F below (a {a})", D.real < 0 < E.real and F.imag < Bb.imag)
    ok(f"ex5: angle D = 2a (a {a})", near(ang(E, D, F), 2 * a))
    ok(f"ex5: angle E = 2a (a {a})", near(ang(D, E, F), 2 * a))
    ok(f"ex5: angle F = 180 - 4a (a {a})", near(ang(D, F, E), 180 - 4 * a))
    ok(f"ex5: DAC = DCA = 90 - a (a {a})",
       near(ang(D, Aa, Cc), 90 - a) and near(ang(D, Cc, Aa), 90 - a))

# ---------- Graded practice ----------
A = pt(0); T = A + 1j * A; S = A - 1j * A

# A1
B = pt(76); C = pt(230)
ok("A1: instance TAB = 38", near(ang(T, A, B), 38))
ok("A1: ACB = 38", near(ang(A, C, B), 38))
ok("A1: AOB = 76", near(ang(A, O, B), 76) and 2 * 38 == 76)

# A2: A = 70, B = 50, C = 60
B = pt(120); C = pt(260)            # arc AB = 2C = 120, arc CA = 2B = 100
ok("A2: instance angles", near(ang(B, A, C), 70) and near(ang(A, B, C), 50) and near(ang(A, C, B), 60))
ok("A2: tangent with AB = 60", near(ang(T, A, B), 60))
ok("A2: tangent with AC = 50", near(ang(S, A, C), 50))
ok("A2: 60 + 70 + 50 = 180", 60 + 70 + 50 == 180)

# A3: two tangents, APB = 40
half = 70                           # central angle AOB = 180 - 40 = 140
Aa = pt(half); Bb = pt(-half)
P = meet(Aa, 1j * Aa, Bb, 1j * Bb)
C = pt(180)
ok("A3: instance APB = 40", near(ang(Aa, P, Bb), 40))
ok("A3: PA = PB", near(abs(P - Aa), abs(P - Bb)))
ok("A3: PAB = 70", near(ang(P, Aa, Bb), 70) and sp.Rational(180 - 40, 2) == 70)
ok("A3: ACB = 70", near(ang(Aa, C, Bb), 70))

# A4: AB diameter, TAC = 35
B = -A
C = pt(70)                          # same side as T
ok("A4: instance TAC = 35", near(ang(T, A, C), 35))
ok("A4: ABC = 35", near(ang(A, B, C), 35))
ok("A4: CAB = 55", near(ang(C, A, B), 55) and 90 - 35 == 55)
ok("A4: ACB = 90", near(ang(A, C, B), 90) and 35 + 55 + 90 == 180)

# B1: tangent parallel to BC, BAC = 40
Aa = pt(90); B = pt(90 + 140); C = pt(90 - 140)
Tt = Aa + 1j * Aa                   # towards B's side
ok("B1: instance BAC = 40, tangent parallel to BC",
   near(ang(B, Aa, C), 40) and near(((C - B) / (1j * Aa)).imag, 0))
ok("B1: angle tangent-AB = 70", near(ang(Tt, Aa, B), 70) and sp.Rational(180 - 40, 2) == 70)

# B2: tangent PA, secant PBC, APC = 30, ACB = 25
# arc AB = 50 (inscribed 25); BAC = 100 gives arc BC = 200, so C sits 250 degrees from A.
A = pt(0); B = pt(-50); C = pt(-250)
P = meet(A, 1j * A, B, C - B)
ok("B2: instance APC = 30, ACB = 25", near(ang(A, P, C), 30) and near(ang(A, C, B), 25))
ok("B2: B between P and C", near(abs(P - B) + abs(B - C), abs(P - C)))
ok("B2: PAB = 25", near(ang(P, A, B), 25))
ok("B2: ABC = 55", near(ang(A, B, C), 55) and 30 + 25 == 55)
ok("B2: BAC = 100", near(ang(B, A, C), 100) and 180 - 55 - 25 == 100)

# B3: isosceles, apex 40, tangent at B meets extension of AC beyond C at P
Aa = pt(90); B = pt(90 + 140); C = pt(90 - 140)
P = meet(B, 1j * B, Aa, C - Aa)
ok("B3: instance apex 40, C between A and P",
   near(ang(B, Aa, C), 40) and near(abs(Aa - C) + abs(C - P), abs(Aa - P)))
ok("B3: PBC = 40", near(ang(P, B, C), 40))
ok("B3: BCP = 110", near(ang(B, C, P), 110) and 180 - 70 == 110)
ok("B3: BPC = 30", near(ang(B, P, C), 30) and 180 - 40 - 110 == 30)

# B4 (summer 2022 A, q4a): angles of ABG are 90 - a, 90 - a, 2a
ok("B4: 180 - 2(90 - a) = 2a", sp.simplify(180 - 2 * (90 - al) - 2 * al) == 0)
for dist in (1.6, 2.0, 3.5):
    Aa = complex(-dist, 0); C = complex(-1, 0); D = complex(1, 0)
    B = complex(-1 / dist, math.sqrt(1 - 1 / dist ** 2))
    ok(f"B4: AB tangent at B (OA = {dist})", near(((Aa - B) / B).real, 0))
    G = meet(D, B - D, Aa, 1j)
    ok(f"B4: B between D and G (OA = {dist})", near(abs(D - B) + abs(B - G), abs(D - G)))
    a = ang(Aa, D, B)
    ok(f"B4: ABC = alpha (OA = {dist})", near(ang(Aa, B, C), a))
    ok(f"B4: CBD = 90 (OA = {dist})", near(ang(C, B, D), 90))
    ok(f"B4: ABG = 90 - alpha (OA = {dist})", near(ang(Aa, B, G), 90 - a))
    ok(f"B4: AGB = 90 - alpha (OA = {dist})", near(ang(Aa, G, B), 90 - a))
    ok(f"B4: GAB = 2 alpha (OA = {dist})", near(ang(G, Aa, B), 2 * a))
    ok(f"B4: AB = AG (OA = {dist})", near(abs(Aa - B), abs(Aa - G)))

# C1: APB = 180 - 2 ACB
for half in (40, 70, 85):
    Aa = pt(half); Bb = pt(-half)
    P = meet(Aa, 1j * Aa, Bb, 1j * Bb)
    for c in (150, 180, 240):
        C = pt(c)
        ok(f"C1: APB = 180 - 2 ACB (half {half}, C {c})",
           near(ang(Aa, P, Bb), 180 - 2 * ang(Aa, C, Bb)))

# C2: BC diameter, BD perpendicular to the tangent at A  =>  BA bisects DBC
B = pt(180); C = pt(0)
for a in (40, 90, 130):
    Aa = pt(a)
    D = meet(Aa, 1j * Aa, B, Aa)    # perpendicular to the tangent has direction OA
    ok(f"C2: BD perpendicular to tangent (A at {a})", near(((D - B) / (1j * Aa)).real, 0))
    ok(f"C2: DBA = ABC (A at {a})", near(ang(D, B, Aa), ang(Aa, B, C)))
    ok(f"C2: DAB = ACB (A at {a})", near(ang(D, Aa, B), ang(Aa, C, B)))

# C3: cyclic quadrilateral, TAB = 35, SAD = 50
A = pt(0); B = pt(70); C = pt(180); D = pt(-100)
T = A + 1j * A; S = A - 1j * A
ok("C3: instance TAB = 35, SAD = 50", near(ang(T, A, B), 35) and near(ang(S, A, D), 50))
ok("C3: ACB = 35, ACD = 50", near(ang(A, C, B), 35) and near(ang(A, C, D), 50))
ok("C3: BCD = 85", near(ang(B, C, D), 85) and 35 + 50 == 85)
ok("C3: BAD = 95", near(ang(B, A, D), 95) and 180 - 35 - 50 == 95)
ok("C3: BAD + BCD = 180", 95 + 85 == 180)

# ---------- Self-check ----------
ok("Q2: central angle 128", 2 * 64 == 128)
A = pt(0); B = pt(60); C = pt(200); T = A + 1j * A; S = A - 1j * A   # C = 30, B = 80
ok("Q3: instance B = 80, C = 30", near(ang(A, B, C), 80) and near(ang(A, C, B), 30))
ok("Q3: 30 with AB, 80 with AC", near(ang(T, A, B), 30) and near(ang(S, A, C), 80))
B = pt(180)
ok("Q4: angle 90 <=> chord is a diameter", near(ang(T, A, B), 90) and near(abs(A - B), 2))
ok("Q5: base angles 65", sp.Rational(180 - 50, 2) == 65)
Aa = pt(65); Bb = pt(-65); P = meet(Aa, 1j * Aa, Bb, 1j * Bb)
ok("Q5: instance: APB = 50, inscribed angle on the small arc AB = 65",
   near(ang(Aa, P, Bb), 50) and near(ang(Aa, pt(180), Bb), 65))

print(f"\n{count} checks passed")
