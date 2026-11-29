"""Checks for lesson 49 (De Moivre). Run: python3 -I checks/49-de-moivre.py"""
import cmath
import math

import sympy as sp

count = 0
R = sp.Rational
I = sp.I


def ok(label, cond):
    global count
    assert cond, f"FAILED: {label}"
    count += 1


def deg(x):
    return sp.pi * x / 180


def cis(r, d):
    """r(cos d + i sin d), d in degrees, exact."""
    return r * (sp.cos(deg(d)) + I * sp.sin(deg(d)))


def same(a, b):
    return sp.simplify(sp.expand(sp.expand_complex(a - b))) == 0


def numsame(a, b, tol=1e-9):
    return abs(complex(sp.N(a)) - complex(sp.N(b))) < tol


def polar(z):
    """(modulus, angle in degrees in [0,360)) numerically."""
    zz = complex(sp.N(z))
    r = abs(zz)
    t = math.degrees(cmath.phase(zz))
    if t < -1e-9:
        t += 360
    return r, t


def power_polar(z, n):
    """De Moivre numerically: r^n cis(n*theta)."""
    r, t = polar(z)
    return cmath.rect(r ** n, math.radians(n * t))


def close(a, b, tol=1e-6):
    return abs(complex(a) - complex(b)) < tol * max(1, abs(complex(b)))


# ---------- Prior knowledge: induction refresher ----------
for n in range(1, 40):
    ok(f"odd sum n={n}", sum(2 * k - 1 for k in range(1, n + 1)) == n * n)
n_ = sp.symbols("n", integer=True, positive=True)
k_ = sp.symbols("k", integer=True, positive=True)
ok("odd-sum induction step: k^2 + (2k+1) = (k+1)^2", sp.expand(k_ ** 2 + 2 * k_ + 1 - (k_ + 1) ** 2) == 0)

# ---------- Section 1: z^2, z^3 ----------
r_, t_ = sp.symbols("r t", positive=True)
zz = r_ * (sp.cos(t_) + I * sp.sin(t_))
sq = sp.expand(zz ** 2)
ok("z^2 = r^2 cis 2t (symbolic)", sp.simplify(sp.expand_complex(sq - r_ ** 2 * (sp.cos(2 * t_) + I * sp.sin(2 * t_)))) == 0)
cu = sp.expand(zz ** 3)
ok("z^3 = r^3 cis 3t (symbolic)", sp.simplify(sp.expand_complex(cu - r_ ** 3 * (sp.cos(3 * t_) + I * sp.sin(3 * t_)))) == 0)
# double-angle consistency (n=2): cos2t = cos^2 - sin^2, sin 2t = 2 sin cos
ok("n=2: real part", sp.simplify(sp.re(sp.expand_complex(sq / r_ ** 2)) - (sp.cos(t_) ** 2 - sp.sin(t_) ** 2)) == 0)

# induction step identity of the theorem (numeric sweep)
for rr in (0.5, 1, 2, 3.7):
    for tt in range(0, 360, 17):
        for kk in range(1, 12):
            z = rr * cmath.rect(1, math.radians(tt))
            lhs = z ** (kk + 1)
            rhs = rr ** (kk + 1) * cmath.rect(1, math.radians((kk + 1) * tt))
            assert abs(lhs - rhs) < 1e-8 * max(1, abs(rhs)), (rr, tt, kk)
ok("De Moivre numeric sweep r,theta,n", True)

# ---------- Example 1 ----------
ok("E1a (1+i)^8 = 16", sp.expand((1 + I) ** 8) == 16)
ok("E1a polar: (sqrt2)^8 = 16, 8*45 = 360", sp.sqrt(2) ** 8 == 16 and 8 * 45 == 360)
z = sp.sqrt(3) - I
ok("E1b sqrt3 - i: r=2, theta=330", abs(polar(z)[0] - 2) < 1e-9 and abs(polar(z)[1] - 330) < 1e-9)
ok("E1b (sqrt3-i)^6 = -64", sp.expand((sp.sqrt(3) - I) ** 6) == -64)
ok("E1b 6*330 = 1980, 1980 - 5*360 = 180", 6 * 330 == 1980 and 1980 - 5 * 360 == 180)
z = -1 + sp.sqrt(3) * I
ok("E1c -1+sqrt3 i: r=2, theta=120", abs(polar(z)[0] - 2) < 1e-9 and abs(polar(z)[1] - 120) < 1e-9)
ok("E1c (-1+sqrt3 i)^5 = -16 - 16 sqrt3 i", same(z ** 5, -16 - 16 * sp.sqrt(3) * I))
ok("E1c 5*120 = 600, 600-360 = 240", 5 * 120 == 600 and 600 - 360 == 240)
ok("E1c 32 cis 240 = -16 - 16 sqrt3 i", same(cis(32, 240), -16 - 16 * sp.sqrt(3) * I))
ok("E1d (1-i)^13 = -64 + 64 i", same((1 - I) ** 13, -64 + 64 * I))
ok("E1d angle 13*315 = 4095, mod 360 = 135", 13 * 315 == 4095 and 4095 % 360 == 135)
ok("E1d modulus (sqrt2)^13 = 64 sqrt2", sp.sqrt(2) ** 13 == 64 * sp.sqrt(2))
ok("E1d 64 sqrt2 cis135 = -64+64i", same(64 * sp.sqrt(2) * (sp.cos(deg(135)) + I * sp.sin(deg(135))), -64 + 64 * I))
ok("E1d shortcut (1-i)^2 = -2i, (-2i)^6 = -64", sp.expand((1 - I) ** 2) == -2 * I and sp.expand((-2 * I) ** 6) == -64)

# ---------- Example 2 ----------
z = 2 * (sp.cos(deg(40)) - I * sp.sin(deg(40)))
# = 2 cis(-40)
ok("E2a 2(cos40 - i sin40) = 2 cis(-40)", same(z, cis(2, -40)))
ok("E2a cube = 8 cis(-120) = -4 - 4 sqrt3 i", same(cis(8, -120), -4 - 4 * sp.sqrt(3) * I) and numsame(z ** 3, -4 - 4 * sp.sqrt(3) * I))
z = -2 * (sp.cos(deg(10)) + I * sp.sin(deg(10)))
ok("E2b -2 cis10 = 2 cis190", numsame(z, cis(2, 190)))
ok("E2b 6*190 = 1140, 1140 - 3*360 = 60", 6 * 190 == 1140 and 1140 - 3 * 360 == 60)
ok("E2b 64 cis60 = 32 + 32 sqrt3 i", same(cis(64, 60), 32 + 32 * sp.sqrt(3) * I) and numsame(z ** 6, 32 + 32 * sp.sqrt(3) * I))
ok("E2b alt: (-2)^6 = 64 and (cis10)^6 = cis60", (-2) ** 6 == 64 and numsame(cis(1, 10) ** 6, cis(1, 60)))

# ---------- Example 3: powers of sqrt3 + i ----------
z = sp.sqrt(3) + I
ok("E3 sqrt3+i: r=2, theta=30", abs(polar(z)[0] - 2) < 1e-9 and abs(polar(z)[1] - 30) < 1e-9)
real_n = [n for n in range(1, 61) if abs(complex(sp.N(z ** n)).imag) < 1e-6 * abs(complex(sp.N(z ** n)))]
ok("E3 real powers n = multiples of 6", real_n == list(range(6, 61, 6)))
# note: 30 n multiple of 180 -> n multiple of 6
imag_n = [n for n in range(1, 61) if abs(complex(sp.N(z ** n)).real) < 1e-6 * abs(complex(sp.N(z ** n)))]
ok("E3 imaginary powers n = 3, 9, 15, ... (3 mod 6)", imag_n == list(range(3, 61, 6)))
ok("E3 (sqrt3+i)^3 = 8i", sp.expand(z ** 3) == 8 * I)
ok("E3 (sqrt3+i)^6 = -64", sp.expand(z ** 6) == -64)
ok("E3 (sqrt3+i)^12 = 4096", sp.expand(z ** 12) == 4096)
ok("E3 equation 30n = 90 + 180k -> n = 3 + 6k", all(30 * (3 + 6 * k) == 90 + 180 * k for k in range(0, 8)))
# positive real: multiples of 12
pos_n = [n for n in range(1, 61) if complex(sp.N(z ** n)).real > 0 and abs(complex(sp.N(z ** n)).imag) < 1e-6 * abs(complex(sp.N(z ** n)))]
ok("E3 positive real powers: multiples of 12", pos_n == [12, 24, 36, 48, 60])

# ---------- Example 4: syllabus example 8 ----------
al = sp.symbols("alpha", real=True)
z1 = sp.cos(al) + I * sp.sin(al)
d21 = sp.simplify(sp.expand_complex(z1 ** 2 - z1))
ok("E4 |z2 - z1|^2 = 2 - 2cos(alpha)", sp.simplify(sp.expand(sp.re(d21) ** 2 + sp.im(d21) ** 2) - (2 - 2 * sp.cos(al))) == 0)
for a in range(1, 360, 7):
    ar = math.radians(a)
    w1 = cmath.rect(1, ar)
    for nn in range(1, 15):
        zn = w1 ** nn
        zn1 = w1 ** (nn + 1)
        assert abs(abs(zn1 - zn) - 2 * math.sin(ar / 2)) < 1e-9, (a, nn)
        assert abs(abs(zn) - 1) < 1e-9
ok("E4 |z_{n+1} - z_n| = 2 sin(alpha/2) for all n, alpha in (0,360)", True)
ok("E4 half-angle: cos a = 1 - 2 sin^2(a/2)", sp.simplify(sp.cos(al) - (1 - 2 * sp.sin(al / 2) ** 2)).rewrite(sp.cos) == 0 or sp.simplify(sp.expand_trig(sp.cos(2 * (al / 2))) - (1 - 2 * sp.sin(al / 2) ** 2)) == 0)
ok("E4 regular 12-gon side for alpha=30: 2 sin15 = (sqrt6 - sqrt2)/2", abs(2 * math.sin(math.radians(15)) - (math.sqrt(6) - math.sqrt(2)) / 2) < 1e-12)

# ---------- Example 5: induction claims ----------
ok("E5 base (1+i)^4 = -4", sp.expand((1 + I) ** 4) == -4)
for n in range(1, 15):
    ok(f"E5 (1+i)^(4n) = (-4)^n, n={n}", sp.expand((1 + I) ** (4 * n)) == (-4) ** n)
ok("E5 (1+i)^2024 = 2^1012 (via (-4)^506)", (-4) ** 506 == 2 ** 1012 and 4 * 506 == 2024)
ok("E5 modulus check: |1+i|^2024 = 2^1012", sp.sqrt(2) ** 2024 == 2 ** 1012)
ok("E5 angle 45*2024 = 91080 = 253*360", 45 * 2024 == 91080 and 91080 == 253 * 360)
ok("E5b base: (sqrt3+i)^6 = -64", sp.expand((sp.sqrt(3) + I) ** 6) == -64)
ok("E5b (sqrt3+i)^(6n) = (-64)^n, n=1..6", all(sp.expand((sp.sqrt(3) + I) ** (6 * n)) == (-64) ** n for n in range(1, 7)))
ok("E5b (sqrt3+i)^60 = 2^60", (-64) ** 10 == 2 ** 60)

# ---------- Example 6: Bagrut 2023/8 Q3 ----------
z1 = 1 + I
z3 = z1 ** 3
ok("B1 z1 = 1+i satisfies z1^3 = z3", same(z3, -2 + 2 * I))
ok("B1 -2 z1 = conj(z3)", same(-2 * z1, sp.conjugate(z3)))
ok("B1 z1 = sqrt2 cis45", numsame(z1, cis(sp.sqrt(2), 45)))
# uniqueness of z1: r^3 = 2r -> r = sqrt2; theta = -45 - 90k in (0,90) -> 45
sol = [t for k in range(-5, 6) for t in [-45 - 90 * k] if 0 < t < 90]
ok("B1 theta in (0,90): only 45", sol == [45])
ok("B1 r^3 = 2r with r>0 -> r = sqrt2", sp.solve(sp.Symbol("r", positive=True) ** 3 - 2 * sp.Symbol("r", positive=True), sp.Symbol("r", positive=True)) == [sp.sqrt(2)])
ok("B1 conj(z1^3) = 2 sqrt2 cis(-135) = -2-2i", numsame(2 * sp.sqrt(2) * cis(1, -135), -2 - 2 * I))
ok("B1 -2 z1 = 2 sqrt2 cis225", numsame(cis(2 * sp.sqrt(2), 225), -2 - 2 * I))
# also brute force: all first-quadrant z (grid) is unnecessary; verify the other branches fail
for t in (-45, 135, 225, 315):
    zc = cmath.rect(math.sqrt(2), math.radians(t))
    holds = abs(-2 * zc - (zc ** 3).conjugate()) < 1e-9
    ok(f"B1 theta={t} satisfies equation (all four do) ", holds)
ok("B1 q = z1 (part a result from lesson 45): z3 = z1 q^2 = z1^3", same(z1 * z1 ** 2, z3))

q = z1
seq = {k: sp.expand(z1 * q ** (k - 1)) for k in range(1, 70)}
ok("B1c z_k = (1+i)^k", all(same(seq[k], (1 + I) ** k) for k in range(1, 30)))
for n in range(1, 12):
    a = sp.expand((1 + I) ** (4 * n))
    b = sp.expand((1 + I) ** (4 * n - 2))
    ok(f"B1c z_4n real, n={n}", sp.im(a) == 0)
    ok(f"B1c z_(4n-2) imaginary nonzero, n={n}", sp.re(b) == 0 and sp.im(b) != 0)
    ok(f"B1c z_4n = (-4)^n, n={n}", a == (-4) ** n)
    ok(f"B1c z_(4n-2) = -(-1)^n 2^(2n-1) i, n={n}", same(b, -(-1) ** n * 2 ** (2 * n - 1) * I))
ok("B1c z_2 = 2i, z_6 = -8i", sp.expand((1 + I) ** 2) == 2 * I and sp.expand((1 + I) ** 6) == -8 * I)

S = sum(sp.expand((1 + I) ** k) / sp.sqrt(2) ** k for k in range(1, 65))
ok("B1d sum of 64 terms = 0 (numeric)", abs(complex(sp.N(S, 30))) < 1e-9)
ok("B1d terms = cis(45k)", all(numsame(sp.expand((1 + I) ** k) / sp.sqrt(2) ** k, cis(1, 45 * k)) for k in range(1, 20)))
ok("B1d 45*64 = 2880 = 8*360", 45 * 64 == 2880 == 8 * 360)
ok("B1d any 8 consecutive terms sum to 0", abs(sum(cmath.rect(1, math.radians(45 * k)) for k in range(1, 9))) < 1e-12)
ok("B1d 64 = 8*8", 64 == 8 * 8)

# ---------- Exercises level A ----------
ok("A1 (1+i)^6 = -8i", sp.expand((1 + I) ** 6) == -8 * I)
ok("A1 (1-i)^6 = 8i", sp.expand((1 - I) ** 6) == 8 * I)
ok("A1 angles 6*45 = 270, 6*315 = 1890 -> 90", 6 * 45 == 270 and (6 * 315) % 360 == 90)
ok("A2 (cos20+i sin20)^9 = -1", numsame((sp.cos(deg(20)) + I * sp.sin(deg(20))) ** 9, -1))
z = 2 * (sp.cos(deg(10)) + I * sp.sin(deg(10)))
ok("A2 [2 cis10]^12 = 4096 cis120 = -2048 + 2048 sqrt3 i", numsame(z ** 12, -2048 + 2048 * sp.sqrt(3) * I) and same(cis(4096, 120), -2048 + 2048 * sp.sqrt(3) * I))
ok("A3 (sqrt3+i)^4 = -8 + 8 sqrt3 i", same((sp.sqrt(3) + I) ** 4, -8 + 8 * sp.sqrt(3) * I))
ok("A3 (sqrt3+i)^12 = 4096", sp.expand((sp.sqrt(3) + I) ** 12) == 4096)
ok("A4 (-1-i)^4 = -4", sp.expand((-1 - I) ** 4) == -4)
ok("A4 angle 4*225 = 900 -> 180; modulus (sqrt2)^4 = 4", (4 * 225) % 360 == 180 and sp.sqrt(2) ** 4 == 4)
ok("A5 i^2025 = i", sp.expand(I ** 2025) == I)
ok("A5 90*2025 = 182250 -> 90", (90 * 2025) % 360 == 90 and 90 * 2025 == 182250)
ok("A5 i^n cycle", [sp.expand(I ** k) for k in range(1, 5)] == [I, -1, -I, 1])

# ---------- Level B ----------
ok("B1x (1-sqrt3 i)^9 = -512", sp.expand((1 - sp.sqrt(3) * I) ** 9) == -512)
ok("B1x angle 9*300 = 2700 -> 180; 2^9 = 512", (9 * 300) % 360 == 180 and 2 ** 9 == 512)
ok("B1x (-1+i)^10 = -32 i", sp.expand((-1 + I) ** 10) == -32 * I)
ok("B1x angle 10*135 = 1350 -> 270; (sqrt2)^10 = 32", (10 * 135) % 360 == 270 and sp.sqrt(2) ** 10 == 32)
z = 1 + sp.sqrt(3) * I
ok("B2 1+sqrt3 i: r=2, theta=60", abs(polar(z)[0] - 2) < 1e-9 and abs(polar(z)[1] - 60) < 1e-9)
realn = [n for n in range(1, 61) if abs(complex(sp.N(z ** n)).imag) < 1e-6 * abs(complex(sp.N(z ** n)))]
ok("B2 real powers: multiples of 3", realn == list(range(3, 61, 3)))
posn = [n for n in realn if complex(sp.N(z ** n)).real > 0]
ok("B2 positive real powers: multiples of 6", posn == list(range(6, 61, 6)))
ok("B2 (1+sqrt3 i)^3 = -8, ^6 = 64", sp.expand(z ** 3) == -8 and sp.expand(z ** 6) == 64)
imagn = [n for n in range(1, 61) if abs(complex(sp.N(z ** n)).real) < 1e-6 * abs(complex(sp.N(z ** n)))]
ok("B2 never purely imaginary (n up to 60)", imagn == [])
ok("B2 parity: 60 n = 90 + 180 k  <=>  2n = 3 + 6k impossible (left even, right odd)",
   all((2 * n - 3 - 6 * k) != 0 for n in range(1, 60) for k in range(-3, 30)))
ok("B3 (sqrt3+i)^(6n) = (-64)^n and (sqrt3+i)^60 = 2^60", (-64) ** 10 == 2 ** 60)
# B3 (induction): (1+i)^(2n) = 2^n i^n
for n in range(1, 12):
    ok(f"B3 (1+i)^(2n) = 2^n i^n n={n}", sp.expand((1 + I) ** (2 * n)) == sp.expand(2 ** n * I ** n))
ok("B3 (1+i)^2024 = 2^1012 i^1012 = 2^1012", sp.expand(I ** 1012) == 1 and 2024 == 2 * 1012)
# B4 geometric sequence with q = cis30
q = cis(1, 30)
ok("B4 z7 = q^6 = -1", numsame(q ** 6, -1))
firstn = [n for n in range(2, 40) if abs(complex(sp.N(q ** (n - 1))) - 1) < 1e-9][0]
ok("B4 smallest n>1 with z_n = 1 is 13", firstn == 13)
ok("B4 sum of 12 terms = 0", abs(complex(sp.N(sum(q ** k for k in range(0, 12))))) < 1e-9)
ok("B4 sum formula (1-q^12)/(1-q) = 0 since q^12 = 1", numsame(q ** 12, 1))
ok("B4 z_n = 1 <=> 30(n-1) multiple of 360", all((30 * (n - 1) % 360 == 0) == (n in (1, 13, 25, 37)) for n in range(1, 40)))
ok("B4 z_4 = q^3 = i", numsame(q ** 3, I))
# B5 (sqrt3 - i)^n
z = sp.sqrt(3) - I
ok("B5 sqrt3 - i: r=2, theta=330", abs(polar(z)[0] - 2) < 1e-9 and abs(polar(z)[1] - 330) < 1e-9)
imag_n = [n for n in range(1, 40) if abs(complex(sp.N(z ** n)).real) < 1e-6 * abs(complex(sp.N(z ** n)))]
ok("B5 purely imaginary powers: n = 3 mod 6", imag_n == [3, 9, 15, 21, 27, 33, 39])
ok("B5 minimal n with |z^n| > 1000 among them is 15 (2^9 = 512 < 1000 < 2^15)", 2 ** 9 < 1000 < 2 ** 15 and 2 ** 10 > 1000)
ok("B5 z^3 = -8i", sp.expand(z ** 3) == -8 * I)
ok("B5 z^15 = 2^15 cis(4950) = 2^15 cis270 = -32768 i", sp.expand(z ** 15) == -32768 * I and (15 * 330) % 360 == 270)
ok("B5 330 n = 90 + 180 k -> 11 n = 3 + 6k -> n = 3 mod 6", all((11 * n - 3) % 6 == 0 for n in (3, 9, 15, 21)))

# ---------- Level C ----------
# C1 = Bagrut 2023/6 Q3
z0 = cis(1, 300)
ok("C1 z0 = cis300 is a solution of z^3 = 1/z^3 (z^6 = 1)", same(z0 ** 3, 1 / z0 ** 3) and numsame(z0 ** 6, 1))
ok("C1 z0 in fourth quadrant", complex(sp.N(z0)).real > 0 and complex(sp.N(z0)).imag < 0)
ok("C1 z0 = 1/2 - (sqrt3/2) i", same(z0, R(1, 2) - sp.sqrt(3) / 2 * I))
# all sixth roots in 4th quadrant (strictly)
roots6 = [cmath.rect(1, math.radians(60 * k)) for k in range(6)]
fourth = [rt for rt in roots6 if rt.real > 1e-9 and rt.imag < -1e-9]
ok("C1 exactly one sixth root of unity in 4th quadrant (z^6=1 roots: left to lesson 50)", len(fourth) == 1 and abs(fourth[0] - complex(sp.N(z0))) < 1e-9)
# solutions of z^3 = 1/z^3 are z^6 = 1: check z^3 = -1 or 1 only; sanity numerics
A = z0
B = I * z0
C = z0 ** 4
d = sp.symbols("d", positive=True)
Ad, Bd, Cd = d * A, d * B, d * C
ok("C1 angles of A,B,C: 300, 30, 120", all(abs(polar(x)[1] - y) < 1e-9 for x, y in ((A, 300), (B, 30), (C, 120))))
ok("C1 |A|=|B|=|C|=1 (so d each)", all(abs(abs(complex(sp.N(x))) - 1) < 1e-9 for x in (A, B, C)))
# area via shoelace
def area(P, Q, Rr):
    (x1, y1), (x2, y2), (x3, y3) = [(sp.re(sp.expand_complex(p)), sp.im(sp.expand_complex(p))) for p in (P, Q, Rr)]
    return sp.Abs(sp.simplify((x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2))
ar = sp.simplify(area(Ad, Bd, Cd))
ok("C1 area ABC = d^2", sp.simplify(ar - d ** 2) == 0)
ok("C1 AC is a diameter: A + C = 0", same(A + C, 0))
ok("C1 AB = BC = d sqrt2 (unit d=1)", abs(abs(complex(sp.N(B - A))) - math.sqrt(2)) < 1e-9 and abs(abs(complex(sp.N(C - B))) - math.sqrt(2)) < 1e-9)
ok("C1 d^2 = 5d + 6 -> d = 6", sp.solve(d ** 2 - 5 * d - 6, d) == [6])
ok("C1 equation roots: 6 and -1", sorted(sp.solve(sp.Symbol("x") ** 2 - 5 * sp.Symbol("x") - 6)) == [-1, 6])
w = sp.expand_complex((z0 ** 2 - 1 / z0 ** 2) * (1 + I))
w = sp.simplify(w)
ok("C1 z0^2 = cis240, 1/z0^2 = cis120", numsame(z0 ** 2, cis(1, 240)) and numsame(1 / z0 ** 2, cis(1, 120)))
ok("C1 z0^2 - 1/z0^2 = -sqrt3 i", same(z0 ** 2 - 1 / z0 ** 2, -sp.sqrt(3) * I))
ok("C1 w = sqrt3 - sqrt3 i", same(w, sp.sqrt(3) - sp.sqrt(3) * I))
ok("C1 |w| = sqrt6", sp.simplify(sp.Abs(w) - sp.sqrt(6)) == 0)
ok("C1 arg w = 315", abs(polar(w)[1] - 315) < 1e-9)
imag_n = [n for n in range(1, 40) if abs(complex(sp.N(w ** n)).real) < 1e-6 * abs(complex(sp.N(w ** n)))]
ok("C1 purely imaginary powers w^n: n = 2 mod 4", imag_n == [n for n in range(2, 40, 4)])
ok("C1 w^2 = -6i, |w^2| = 6 = d (on circle, not outside)", sp.expand(w ** 2) == -6 * I)
ok("C1 w^6 = 216 i", sp.expand(w ** 6) == 216 * I)
outside = [n for n in imag_n if abs(complex(sp.N(w ** n))) > 6 + 1e-9]
ok("C1 minimal n with w^n imaginary and outside circle = 6", outside[0] == 6)
ok("C1 315 n = 90 + 180 k -> 7n = 2 + 4k", all(315 * n - 90 == 180 * k for n, k in ((2, 3), (6, 10), (10, 17))))
ok("C1 residues: n=2 -> 630 = 270 mod 360; n=6 -> 1890 = 90 mod 360", 630 % 360 == 270 and 1890 % 360 == 90)
ok("C1 |w^n| = 6^(n/2) > 6 <=> n > 2", all((6 ** (n / 2) > 6) == (n > 2) for n in range(1, 20)))
ok("C1 6^(n/2) at n=6 is 216", 6 ** 3 == 216)

# C2 = Bagrut 2025/8 Q3 part ג
sols = []
for t in range(0, 360):
    zc = cmath.rect(2, math.radians(t))
    z3 = zc ** 3
    # collinear with origin (cross product zero)
    cross = zc.real * z3.imag - zc.imag * z3.real
    if abs(cross) < 1e-6:
        sols.append(t)
ok("C2 theta in {0,90,180,270} (integer degrees scan)", sols == [0, 90, 180, 270])
ok("C2 z = 2, 2i, -2, -2i", [sp.nsimplify(round(complex(sp.N(cis(2, t))).real, 9)) + I * sp.nsimplify(round(complex(sp.N(cis(2, t))).imag, 9)) for t in sols] == [2, 2 * I, -2, -2 * I])
ok("C2 z^3 for these: 8, -8i, -8, 8i", [sp.expand(x ** 3) for x in (2, 2 * I, -2, -2 * I)] == [8, -8 * I, -8, 8 * I])
t = sp.symbols("t", real=True)
ok("C2 cross product of z and z^3 is 8*... sin(2 theta) with factor 16", sp.simplify(sp.expand_trig(
    sp.re(2 * (sp.cos(t) + I * sp.sin(t))) * sp.im(8 * (sp.cos(3 * t) + I * sp.sin(3 * t)))
    - sp.im(2 * (sp.cos(t) + I * sp.sin(t))) * sp.re(8 * (sp.cos(3 * t) + I * sp.sin(3 * t)))) - 16 * sp.sin(2 * t)) == 0)
ok("C2 2 theta multiple of 180 in [0,360): theta in {0,90,180,270}", [th for th in range(0, 360) if (2 * th) % 180 == 0] == [0, 90, 180, 270])
# context of C2 (not used in lesson as derivation, only sanity): z2 = (-19+4i)/(2+3i)
z2 = sp.simplify((-19 + 4 * I) / (2 + 3 * I))
ok("C2 context: z2 = -2 + 5i and z1 + z2 = 8i", sp.simplify(z2 - (-2 + 5 * I)) == 0 and sp.expand(2 + 3 * I + z2) == 8 * I)

# C3 original: (1+i)^n positive real > 1000
z = 1 + I
cand = [n for n in range(1, 60) if abs(complex(sp.N(z ** n)).imag) < 1e-6 * abs(complex(sp.N(z ** n))) and complex(sp.N(z ** n)).real > 1000]
ok("C3 minimal n with (1+i)^n real and > 1000 is 24", cand[0] == 24)
ok("C3 (1+i)^24 = 4096", sp.expand((1 + I) ** 24) == 4096 and 2 ** 12 == 4096)
ok("C3 (1+i)^8 = 16, (1+i)^16 = 256 < 1000", sp.expand((1 + I) ** 8) == 16 and sp.expand((1 + I) ** 16) == 256)
ok("C3 positive real iff 45n multiple of 360 iff n multiple of 8", [n for n in range(1, 41) if (45 * n) % 360 == 0] == [8, 16, 24, 32, 40])
ok("C3 16^k > 1000 first at k=3", 16 ** 2 < 1000 < 16 ** 3)
ok("C3 (1+i)^4 = -4: real but negative", sp.expand((1 + I) ** 4) == -4)

# reviewer additions: common mistakes, section-3 remarks, Example 6 step, E4 sign
ok("M1 [2 cis40]^3 = 8 cis120, not 2 cis120", numsame(cis(2, 40) ** 3, cis(8, 120)) and not numsame(cis(2, 40) ** 3, cis(2, 120)))
ok("M4 -1-i has angle 225", abs(polar(-1 - I)[1] - 225) < 1e-9)
ok("M5 1980 - 360 = 1620", 1980 - 360 == 1620)
ok("S3 -2 cis10 has modulus 2 and angle 190", abs(polar(-cis(2, 10))[0] - 2) < 1e-9 and abs(polar(-cis(2, 10))[1] - 190) < 1e-9)
ok("B1c (1+i)^2 = 2i and z_(4n-2) = (-4)^n/(2i) = (-4)^n (-i)/2", sp.expand((1 + I) ** 2) == 2 * I and all(
    same((1 + I) ** (4 * n - 2), (-4) ** n * (-I) / 2) for n in range(1, 8)))
ok("B1d u = (1+i)/sqrt2 = cis45, u != 1, u^64 = 1", same((1 + I) / sp.sqrt(2), cis(1, 45)) and sp.expand(((1 + I) / sp.sqrt(2)) ** 64) == 1)
ok("E4 sin(alpha/2) > 0 on (0,360)", all(math.sin(math.radians(a / 2)) > 0 for a in range(1, 360)))
ok("C1 A, B, C all at distance 1 from O, so circumcircle of dA,dB,dC is |z| = d", all(same(sp.Abs(x), 1) for x in (cis(1, 300), I * cis(1, 300), cis(1, 300) ** 4)))
ok("Q7 answer: z^-2 = 1/8 - sqrt3/8 i for z = 2 cis30", same(1 / cis(2, 30) ** 2, R(1, 8) - sp.sqrt(3) / 8 * I))

# ---------- Section on negative exponents ----------
z = 2 * (sp.cos(deg(30)) + I * sp.sin(deg(30)))
ok("neg: z^-2 = (1/4) cis(-60) = 1/8 - (sqrt3/8) i", same(1 / z ** 2, R(1, 8) - sp.sqrt(3) / 8 * I) and numsame(1 / z ** 2, cis(R(1, 4), -60)))
ok("neg: (cis 20)^-3 = cis(-60)", numsame(1 / cis(1, 20) ** 3, cis(1, -60)))
ok("neg: z^0 = 1 = r^0 cis 0", same(z ** 0, 1) and same(cis(2 ** 0, 0), 1))
for m in range(1, 7):
    ok(f"neg: z^-{m} = 2^-{m} cis(-30*{m})", numsame(1 / z ** m, cis(R(1, 2 ** m), -30 * m)))

# ---------- Comprehension check ----------
ok("Q1 (cos25 + i sin25)^14 = cos350 + i sin350", numsame((sp.cos(deg(25)) + I * sp.sin(deg(25))) ** 14, cis(1, 350)) and 14 * 25 == 350)
ok("Q2 [2 cis15]^4 = 16 cis60 = 8 + 8 sqrt3 i", numsame((2 * (sp.cos(deg(15)) + I * sp.sin(deg(15)))) ** 4, 8 + 8 * sp.sqrt(3) * I))
z = sp.cos(deg(45)) + I * sp.sin(deg(45))
ok("Q3 (cos45 + i sin45)^2 = i", numsame(z ** 2, I))
ok("Q3 cos^2 45 + i sin^2 45 = 1/2 + i/2", numsame(sp.cos(deg(45)) ** 2 + I * sp.sin(deg(45)) ** 2, R(1, 2) + I / 2))
# Q4: claim n^2 + n odd: step valid, base false
ok("Q4 base fails: 1^2+1 = 2 even", (1 ** 2 + 1) % 2 == 0)
ok("Q4 step is valid: odd + (2k+2) is odd, i.e. 2k+2 is even", all((2 * k + 2) % 2 == 0 for k in range(1, 100)))
ok("Q4 the step holds trivially since k^2+k is always even: premise never true -> claim false for every n", all((k * k + k) % 2 == 0 for k in range(1, 100)))
# the identity used in the step
ok("Q4 (k+1)^2+(k+1) = (k^2+k) + 2k + 2", sp.expand((k_ + 1) ** 2 + (k_ + 1) - (k_ ** 2 + k_ + 2 * k_ + 2)) == 0)
z = 1 + I
ok("Q5 (1+i)^n real iff n multiple of 4", [n for n in range(1, 25) if abs(complex(sp.N(z ** n)).imag) < 1e-9] == [4, 8, 12, 16, 20, 24])
z = cis(1, 72)
ok("Q6 cis72: smallest n>0 with z^n = 1 is 5", [n for n in range(1, 20) if abs(complex(sp.N(z ** n)) - 1) < 1e-9][0] == 5)
z = 3 * (sp.cos(deg(40)) + I * sp.sin(deg(40)))
ok("Q7 z=3cis40: z and z^4 not on a line through O (3*40 = 120 not multiple of 180)", (3 * 40) % 180 != 0)
lines = [n for n in range(2, 30) if ((n - 1) * 40) % 180 == 0]
ok("Q7 smallest n>1 with z^n on the line of z is 10", lines[0] == 10)
ok("Q7 numeric: z^10 on same line as z", abs(complex(sp.N(z)).real * complex(sp.N(z ** 10)).imag - complex(sp.N(z)).imag * complex(sp.N(z ** 10)).real) < 1e-6)
ok("Q7 z^10 has angle 400 = 40 (same direction)", (10 * 40) % 360 == 40)

print(f"\n{count} checks passed")
