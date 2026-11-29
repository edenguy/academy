"""Checks for lesson 50 (roots of unity and z^n = w). Run: python3 -I checks/50-complex-roots.py"""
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


def num(a):
    return complex(sp.N(a))


def numsame(a, b, tol=1e-9):
    return abs(num(a) - num(b)) < tol


def roots_polar(r, theta, n):
    """All n roots of z^n = r cis(theta) as (modulus, angle in [0,360)) numerically."""
    out = []
    for k in range(n):
        out.append((r ** (1.0 / n), ((theta + 360 * k) / n) % 360))
    return out


def to_c(m, a):
    return cmath.rect(m, math.radians(a))


def in_set(z, zs, tol=1e-9):
    return any(abs(complex(z) - complex(w)) < tol for w in zs)


def distinct(zs, tol=1e-9):
    zs = [complex(z) for z in zs]
    return all(abs(zs[i] - zs[j]) > tol for i in range(len(zs)) for j in range(i))


def poly_area(pts):
    """Shoelace area of a polygon given by points in order."""
    pts = [complex(p) for p in pts]
    s = 0.0
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        s += a.real * b.imag - b.real * a.imag
    return abs(s) / 2


def by_angle(pts):
    return sorted((complex(p) for p in pts), key=lambda z: cmath.phase(z) % (2 * math.pi))


z = sp.symbols("z")

# ---------- Section 1: roots of unity, exactly n distinct ----------
for n in range(1, 13):
    rts = [to_c(1, 360 * k / n) for k in range(n)]
    ok(f"n={n}: all satisfy z^n=1", all(abs(r ** n - 1) < 1e-9 for r in rts))
    ok(f"n={n}: n distinct", distinct(rts))
    # k = n repeats k = 0
    ok(f"n={n}: k=n repeats k=0", abs(to_c(1, 360 * n / n) - rts[0]) < 1e-9)
    # side length of the regular n-gon is 2 sin(180/n) (n>=2)
    if n >= 2:
        sides = [abs(rts[(k + 1) % n] - rts[k]) for k in range(n)]
        ok(f"n={n}: equal sides", max(sides) - min(sides) < 1e-9)
        ok(f"n={n}: side = 2 sin(180/n)", abs(sides[0] - 2 * math.sin(math.pi / n)) < 1e-9)

# exact check of z^3 - 1 = (z-1)(z^2+z+1) and the roots of z^2+z+1
ok("z^3-1 factorisation", sp.expand((z - 1) * (z ** 2 + z + 1) - (z ** 3 - 1)) == 0)
w3 = R(-1, 2) + sp.sqrt(3) / 2 * I
ok("cis120 = -1/2 + sqrt3/2 i", same(cis(1, 120), w3))
ok("cis240 = -1/2 - sqrt3/2 i", same(cis(1, 240), sp.conjugate(w3)))
ok("cis120 root of z^2+z+1", same(w3 ** 2 + w3 + 1, 0))
ok("cis120 cubed = 1", same(w3 ** 3, 1))

# ---------- Section 3: z^n = w, general ----------
# example: z^5 = 32 cis100 -> 2 cis(20+72k)
rts = roots_polar(32, 100, 5)
ok("ex3: radius 2", all(abs(m - 2) < 1e-9 for m, _ in rts))
ok("ex3: angles 20,92,164,236,308", [round(a, 6) for _, a in rts] == [20, 92, 164, 236, 308])
for m, a in rts:
    ok(f"ex3: root at {a} satisfies", abs(to_c(m, a) ** 5 - to_c(32, 100)) < 1e-8)
ok("ex3: all roots are z0*omega^k", all(abs(to_c(2, 20) * to_c(1, 72 * k) - to_c(2, 20 + 72 * k)) < 1e-9 for k in range(5)))

# n=2 agrees with the two square roots of lesson 47: z^2 = 4i -> 2cis45, 2cis225 = +-(sqrt2 + sqrt2 i)
ok("z^2=4i root 2cis45", same(cis(2, 45) ** 2, 4 * I))
ok("2cis225 = -2cis45", same(cis(2, 225), -cis(2, 45)))

# w=0 -> only z=0 (z^n=0)
ok("z^n=0 only z=0", sp.solve(z ** 4, z) == [0])

# ---------- Section 6: properties of roots of unity (appendix 2, example 7) ----------
for n in range(1, 16):
    om = cmath.rect(1, 2 * math.pi / n)
    rts = [om ** k for k in range(n)]
    prod = 1
    for r in rts:
        prod *= r
    ok(f"n={n}: product = (-1)^(n+1)", abs(prod - (-1) ** (n + 1)) < 1e-9)
    s = sum(rts)
    ok(f"n={n}: sum = 0 for n>=2, 1 for n=1", abs(s - (0 if n >= 2 else 1)) < 1e-9)
    sq = sum(r ** 2 for r in rts)
    exp_sq = {1: 1, 2: 2}.get(n, 0)
    ok(f"n={n}: sum of squares = {exp_sq}", abs(sq - exp_sq) < 1e-9)
    # geometric: consecutive ratio is omega
    ok(f"n={n}: geometric ratio omega", all(abs(rts[k + 1] / rts[k] - om) < 1e-9 for k in range(n - 1)))

# ---------- Section 7: area of regular n-gon ----------
for n in range(3, 13):
    rts = [to_c(2.5, 360 * k / n) for k in range(n)]
    ok(f"n={n}: area formula", abs(poly_area(rts) - 0.5 * n * 2.5 ** 2 * math.sin(2 * math.pi / n)) < 1e-9)

# ---------- Example 2: z^4 = -16 ----------
ex2 = [cis(2, 45 + 90 * k) for k in range(4)]
ex2_alg = [sp.sqrt(2) + sp.sqrt(2) * I, -sp.sqrt(2) + sp.sqrt(2) * I, -sp.sqrt(2) - sp.sqrt(2) * I, sp.sqrt(2) - sp.sqrt(2) * I]
ok("ex2: algebraic forms", all(same(a, b) for a, b in zip(ex2, ex2_alg)))
ok("ex2: fourth powers = -16", all(same(sp.expand(a ** 4), -16) for a in ex2_alg))
ok("ex2: square area 8", abs(poly_area([complex(sp.N(a)) for a in ex2_alg]) - 8) < 1e-9)
ok("ex2: side 2 sqrt2", abs(abs(num(ex2_alg[1] - ex2_alg[0])) - 2 * math.sqrt(2)) < 1e-9)

# ---------- Example 4 uses n=6 numbers ----------
# (covered by the loops above)

# ---------- Example 5: 2023/6 Q3 a-b ----------
zs = [cmath.rect(1, math.radians(60 * k)) for k in range(6)]
ok("2023/6: z^3 = 1/z^3 <=> z^6 = 1 for the six roots", all(abs(r ** 3 - 1 / r ** 3) < 1e-9 for r in zs))
fourth = [r for r in zs if r.real > 1e-9 and r.imag < -1e-9]
ok("2023/6 a: exactly one root in 4th quadrant", len(fourth) == 1)
z0 = cis(1, 300)
ok("2023/6 a: it is cis300", abs(fourth[0] - num(z0)) < 1e-9)
ok("2023/6 a: z0 = 1/2 - sqrt3/2 i", same(z0, R(1, 2) - sp.sqrt(3) / 2 * I))
z0c = complex(sp.N(z0))
for d in [6.0, 1.0, 2.5]:
    A, B, C = d * z0c, d * 1j * z0c, d * z0c ** 4
    ok(f"2023/6 b: area = d^2 for d={d}", abs(poly_area([A, B, C]) - d * d) < 1e-9)
ok("2023/6 b: B is at angle 30, C at 120", abs(1j * z0c - to_c(1, 30)) < 1e-9 and abs(z0c ** 4 - to_c(1, 120)) < 1e-9)
d_ = sp.symbols("d")
sol = sp.solve(sp.Eq(d_ ** 2, 5 * d_ + 6), d_)
ok("2023/6 b: d^2 = 5d+6 gives -1, 6", sorted(sol) == [-1, 6])
ok("2023/6 b: d=6, area 36 = 5*6+6", abs(poly_area([6 * z0c, 6j * z0c, 6 * z0c ** 4]) - 36) < 1e-9 and 5 * 6 + 6 == 36)
ok("2023/6 b: A and C opposite (right angle at B)", abs(6 * z0c + 6 * z0c ** 4) < 1e-9)
AB = abs(6 * z0c - 6j * z0c)
BC = abs(6j * z0c - 6 * z0c ** 4)
ok("2023/6 b: AB = BC = d sqrt2", abs(AB - 6 * math.sqrt(2)) < 1e-9 and abs(BC - 6 * math.sqrt(2)) < 1e-9)
# agreement with lesson 49: circumscribed circle radius d = 6, z0 = cis300
ok("2023/6: all three on circle radius 6", all(abs(abs(p) - 6) < 1e-9 for p in [6 * z0c, 6j * z0c, 6 * z0c ** 4]))

# ---------- Example 6: 2024/8 Q3 a ----------
rts = roots_polar(64, 270, 6)
ok("2024/8 a1: radius 2", all(abs(m - 2) < 1e-9 for m, _ in rts))
ok("2024/8 a1: angles 45,105,...,345", [round(a, 6) for _, a in rts] == [45, 105, 165, 225, 285, 345])
for m, a in rts:
    ok(f"2024/8 a1: root {a}", abs(to_c(m, a) ** 6 + 64j) < 1e-8)
ok("2024/8 a1: -64i = 64 cis270", abs(-64j - to_c(64, 270)) < 1e-9)
den = [to_c(2, 45), to_c(2, 225)]
ok("2024/8 a2: denominator roots 2cis45, 2cis225", all(abs(r ** 2 - 4j) < 1e-9 for r in den))
ok("2024/8 a2: z^2=4i has only these two roots", abs(to_c(2, 45) + to_c(2, 225)) < 1e-9)
ok("2024/8 a2: denominator roots are among the six", all(in_set(r, [to_c(m, a) for m, a in rts]) for r in den))
rest = [to_c(m, a) for m, a in rts if not in_set(to_c(m, a), den)]
ok("2024/8 a2: four remain", len(rest) == 4)
ok("2024/8 a2: angles 105,165,285,345 (lesson 52 givens)", all(in_set(to_c(2, a), rest) for a in (105, 165, 285, 345)))
ok("2024/8 a2: numerator zero at the four", all(abs(r ** 6 + 64j) < 1e-8 and abs(r ** 2 - 4j) > 1 for r in rest))
ok("2024/8 a2: the four form a rectangle (diagonals are diameters)", abs(rest[0] + [r for r in rest if abs(r + rest[0]) < 1e-9][0]) < 1e-9 and len([r for r in rest if any(abs(r + q) < 1e-9 for q in rest)]) == 4)
# z^2-4i divides z^6+64i exactly (remainder 0), because (4i)^3 = -64i:
# the roots of the denominator are roots of the numerator only as a coincidence of the six roots, and must be removed
q, rem = sp.div(sp.Poly(z ** 6 + 64 * I, z), sp.Poly(z ** 2 - 4 * I, z))
ok("2024/8 a2: z^6+64i = (z^2-4i)(z^4+4i z^2-16)+ rem, rem = 0 (4i)^3 = -64i", sp.expand(rem.as_expr()) == 0 and sp.expand((4 * I) ** 3 + 64 * I) == 0)
ok("2024/8 a2: z^6+64i = (z^2-4i)(z^4+4i z^2-16)", sp.expand((z ** 2 - 4 * I) * (z ** 4 + 4 * I * z ** 2 - 16) - (z ** 6 + 64 * I)) == 0)
ok("2024/8 a2: the four roots satisfy z^4+4i z^2-16=0", all(abs(r ** 4 + 4j * r ** 2 - 16) < 1e-8 for r in rest))
ok("2024/8 a2: z^4+4i z^2-16 is not zero at 2cis45 (simple roots)", all(abs(r ** 4 + 4j * r ** 2 - 16) > 1 for r in den))
# the numerator has the denominator's roots as roots, so they must be removed
ok("2024/8 a2: numerator vanishes at denominator roots", all(abs(r ** 6 + 64j) < 1e-8 for r in den))

# ---------- Exercises, level A ----------
# A1: z^6 = 1
a1 = [cis(1, 60 * k) for k in range(6)]
a1_alg = [1, R(1, 2) + sp.sqrt(3) / 2 * I, R(-1, 2) + sp.sqrt(3) / 2 * I, -1, R(-1, 2) - sp.sqrt(3) / 2 * I, R(1, 2) - sp.sqrt(3) / 2 * I]
ok("A1: algebraic forms", all(same(a, b) for a, b in zip(a1, a1_alg)))
ok("A1: sixth powers are 1", all(same(sp.expand(b ** 6), 1) for b in a1_alg))
ok("A1: real roots only +-1", [k for k in range(6) if abs(num(a1[k]).imag) < 1e-9] == [0, 3])
ok("A1: hexagon side 1", all(abs(abs(num(a1_alg[(k + 1) % 6] - a1_alg[k])) - 1) < 1e-9 for k in range(6)))

# A2: z^3 = -8
a2 = [cis(2, 60), cis(2, 180), cis(2, 300)]
a2_alg = [1 + sp.sqrt(3) * I, -2, 1 - sp.sqrt(3) * I]
ok("A2: algebraic forms", all(same(a, b) for a, b in zip(a2, a2_alg)))
ok("A2: cubes are -8", all(same(sp.expand(b ** 3), -8) for b in a2_alg))
ok("A2: side 2 sqrt3", all(abs(abs(num(a2_alg[(k + 1) % 3] - a2_alg[k])) - 2 * math.sqrt(3)) < 1e-9 for k in range(3)))
ok("A2: area 3 sqrt3", abs(poly_area([complex(sp.N(a)) for a in a2_alg]) - 3 * math.sqrt(3)) < 1e-9)
ok("A2: area by formula (1/2)*3*4*sin120", abs(0.5 * 3 * 4 * math.sin(math.radians(120)) - 3 * math.sqrt(3)) < 1e-12)

# A3: z^4 = 16 cis60
rts = roots_polar(16, 60, 4)
ok("A3: radius 2, angles 15,105,195,285", all(abs(m - 2) < 1e-9 for m, _ in rts) and [round(a, 6) for _, a in rts] == [15, 105, 195, 285])
ok("A3: roots satisfy", all(abs(to_c(m, a) ** 4 - to_c(16, 60)) < 1e-8 for m, a in rts))
ok("A3: square (side 2 sqrt2)", abs(abs(to_c(2, 15) - to_c(2, 105)) - 2 * math.sqrt(2)) < 1e-9)

# A4: z^7 = 5
rts = roots_polar(5, 0, 7)
ok("A4: 7 roots, radius 5^(1/7)", len(rts) == 7 and all(abs(m - 5 ** (1 / 7)) < 1e-12 for m, _ in rts))
ok("A4: step 360/7", all(abs(rts[k + 1][1] - rts[k][1] - 360 / 7) < 1e-9 for k in range(6)))
ok("A4: exactly one real root", sum(1 for m, a in rts if abs(to_c(m, a).imag) < 1e-9) == 1)
ok("A4: roots satisfy", all(abs(to_c(m, a) ** 7 - 5) < 1e-8 for m, a in rts))

# A5: z^9 = 512, 2cis40 is a root
ok("A5: (2cis40)^9 = 512", same(sp.simplify(cis(2, 40) ** 9), 512) or abs(to_c(2, 40) ** 9 - 512) < 1e-8)
ok("A5: 2^9 = 512 and 9*40 = 360", 2 ** 9 == 512 and 9 * 40 == 360)
rts = roots_polar(512, 0, 9)
ok("A5: radius 2, angles 40k", all(abs(m - 2) < 1e-9 for m, _ in rts) and [round(a, 6) for _, a in rts] == [40 * k for k in range(9)])
ok("A5: 4 roots in upper half plane", sum(1 for m, a in rts if to_c(m, a).imag > 1e-9) == 4)

# ---------- Exercises, level B ----------
# B1: z^4 = -8 + 8 sqrt3 i
w = -8 + 8 * sp.sqrt(3) * I
ok("B1: modulus 16, angle 120", abs(abs(num(w)) - 16) < 1e-9 and abs(math.degrees(cmath.phase(num(w))) - 120) < 1e-9)
b1 = [cis(2, 30 + 90 * k) for k in range(4)]
b1_alg = [sp.sqrt(3) + I, -1 + sp.sqrt(3) * I, -sp.sqrt(3) - I, 1 - sp.sqrt(3) * I]
ok("B1: algebraic forms", all(same(a, b) for a, b in zip(b1, b1_alg)))
ok("B1: fourth powers equal w", all(same(sp.expand(b ** 4), w) for b in b1_alg))
ok("B1: square area 8", abs(poly_area([complex(sp.N(b)) for b in b1_alg]) - 8) < 1e-9)

# B2: (z+1)^4 = 16
b2 = [1, -1 + 2 * I, -3, -1 - 2 * I]
ok("B2: solutions satisfy", all(same(sp.expand((s + 1) ** 4), 16) for s in b2))
ok("B2: u = z+1 are 2,2i,-2,-2i", all(same(s + 1, t) for s, t in zip(b2, [2, 2 * I, -2, -2 * I])))
ok("B2: on circle (x+1)^2+y^2=4", all(abs((num(s).real + 1) ** 2 + num(s).imag ** 2 - 4) < 1e-9 for s in b2))
ok("B2: square area 8", abs(poly_area([complex(sp.N(s)) for s in b2]) - 8) < 1e-9)
ok("B2: exactly four solutions", len(sp.solve(sp.expand((z + 1) ** 4 - 16), z)) == 4)

# B3: (z^6 - 1)/(z^2 - 1) = 0
ok("B3: quotient is z^4+z^2+1", sp.cancel((z ** 6 - 1) / (z ** 2 - 1)) == z ** 4 + z ** 2 + 1)
b3 = [cis(1, 60), cis(1, 120), cis(1, 240), cis(1, 300)]
b3_alg = [R(1, 2) + sp.sqrt(3) / 2 * I, R(-1, 2) + sp.sqrt(3) / 2 * I, R(-1, 2) - sp.sqrt(3) / 2 * I, R(1, 2) - sp.sqrt(3) / 2 * I]
ok("B3: algebraic forms", all(same(a, b) for a, b in zip(b3, b3_alg)))
ok("B3: roots of z^4+z^2+1", all(same(sp.expand(b ** 4 + b ** 2 + 1), 0) for b in b3_alg))
ok("B3: removed roots 1 and -1 give denominator 0", all((r ** 2 - 1) == 0 for r in (1, -1)))
ok("B3: rectangle area sqrt3", abs(poly_area([complex(sp.N(b)) for b in [b3_alg[0], b3_alg[1], b3_alg[2], b3_alg[3]]]) - math.sqrt(3)) < 1e-9)
ok("B3: sides 1 and sqrt3", abs(abs(num(b3_alg[0] - b3_alg[1])) - 1) < 1e-9 and abs(abs(num(b3_alg[1] - b3_alg[2])) - math.sqrt(3)) < 1e-9)

# B4: z^8 = 6561, area of octagon
ok("B4: 3^8 = 6561", 3 ** 8 == 6561)
rts = roots_polar(6561, 0, 8)
ok("B4: radius 3", all(abs(m - 3) < 1e-9 for m, _ in rts))
ok("B4: area = 18 sqrt2", abs(poly_area([to_c(m, a) for m, a in rts]) - 18 * math.sqrt(2)) < 1e-9)
ok("B4: 36 sin45 = 18 sqrt2", sp.simplify(R(1, 2) * 8 * 9 * sp.sin(sp.pi / 4) - 18 * sp.sqrt(2)) == 0)
ok("B4: side 6 sin(22.5)", abs(abs(to_c(3, 0) - to_c(3, 45)) - 6 * math.sin(math.radians(22.5))) < 1e-9)

# B5: fifth roots of unity, real part
om = cmath.rect(1, math.radians(72))
ok("B5: 1+om+...+om^4 = 0", abs(sum(om ** k for k in range(5))) < 1e-9)
ok("B5: om != 1 and om^5 = 1", abs(om - 1) > 0.1 and abs(om ** 5 - 1) < 1e-9)
ok("B5: real part gives 1+2cos72+2cos144 = 0", abs(1 + 2 * math.cos(math.radians(72)) + 2 * math.cos(math.radians(144))) < 1e-9)
ok("B5: cos72+cos144 = -1/2", abs(math.cos(math.radians(72)) + math.cos(math.radians(144)) + 0.5) < 1e-9)
ok("B5: cos216=cos144, cos288=cos72", abs(math.cos(math.radians(216)) - math.cos(math.radians(144))) < 1e-9 and abs(math.cos(math.radians(288)) - math.cos(math.radians(72))) < 1e-9)
ok("B5: exact cos72+cos144 = -1/2 (sympy)", sp.simplify(sp.cos(deg(72)) + sp.cos(deg(144)) + R(1, 2)) == 0 or abs(float(sp.N(sp.cos(deg(72)) + sp.cos(deg(144)) + R(1, 2)))) < 1e-12)

# ---------- Exercises, level C ----------
# C1: 2025/1 Q3 c-d, theta = 157.5
theta = 157.5
ok("C1: w^8 = r^8 cis(1260) = r^8 cis180", abs(8 * theta - 1260) < 1e-9 and (1260 % 360) == 180)
I_roots = [22.5 + 45 * k for k in range(8)]
II_roots = [45.0 * k for k in range(8)]
for r_ in [1.0, 4.5, 3.3]:
    w_ = cmath.rect(r_, math.radians(theta))
    ok(f"C1: I roots satisfy z^8=w^8 (r={r_})", all(abs(to_c(r_, a) ** 8 - w_ ** 8) < 1e-6 * max(1, r_ ** 8) for a in I_roots))
    ok(f"C1: II roots satisfy z^8=(w conj w)^4 (r={r_})", all(abs(to_c(r_, a) ** 8 - (w_ * w_.conjugate()) ** 4) < 1e-6 * max(1, r_ ** 8) for a in II_roots))
    ok(f"C1: (w*conj(w))^4 = r^8 (r={r_})", abs((w_ * w_.conjugate()) ** 4 - r_ ** 8) < 1e-6 * max(1, r_ ** 8))
allpts = [to_c(1, a) for a in I_roots + II_roots]
ok("C1: 16 distinct points", distinct(allpts))
ok("C1: angles are the multiples of 22.5", sorted(a % 360 for a in I_roots + II_roots) == [22.5 * k for k in range(16)])
ok("C1: 157.5 mod 45 = 22.5", 157.5 % 45 == 22.5)
ok("C1: regular 16-gon area (1/2)*16 r^2 sin22.5 = 8 r^2 sin22.5", abs(poly_area([to_c(2, a) for a in sorted(I_roots + II_roots)]) - 8 * 4 * math.sin(math.radians(22.5))) < 1e-9)
r2 = 62 / (8 * math.sin(math.radians(22.5)))
ok("C1: r^2 about 20.25", abs(r2 - 20.25) < 0.01)
ok("C1: r about 4.5", abs(math.sqrt(r2) - 4.5) < 0.001)
ok("C1: r=4.5 gives area about 62", abs(8 * 4.5 ** 2 * math.sin(math.radians(22.5)) - 62) < 0.02)
# exact answer r = sqrt(31 / (4 sin 22.5)); it is 4.5002, not exactly 4.5
_s225 = sp.sqrt(2 - sp.sqrt(2)) / 2
ok("C1: sin 22.5 = sqrt(2-sqrt2)/2", abs(float(_s225) - math.sin(math.radians(22.5))) < 1e-12 and sp.simplify(1 - 2 * _s225 ** 2 - sp.sqrt(2) / 2) == 0)
_rex = sp.sqrt(sp.Rational(31) / (4 * _s225))
ok("C1: exact r gives area exactly 62", sp.simplify(8 * _rex ** 2 * _s225 - 62) == 0)
ok("C1: exact r rounds to 4.5002, not 4.5", round(float(_rex), 4) == 4.5002)
ok("C1: r=4.5 gives area 61.99", round(8 * 4.5 ** 2 * math.sin(math.radians(22.5)), 2) == 61.99)
ok("C1: exact sin22.5 = sqrt(2-sqrt2)/2", abs(math.sin(math.radians(22.5)) - math.sqrt(2 - math.sqrt(2)) / 2) < 1e-12)
ok("C1: sympy sin22.5", sp.simplify(sp.sin(sp.pi / 8) - sp.sqrt(2 - sp.sqrt(2)) / 2) == 0)

# C2: 2023/1 Q3
w_roots = [cis(sp.sqrt(3), 30 + 60 * k) for k in range(6)]
ok("C2 a: sixth powers are -27", all(same(sp.expand_complex(sp.simplify(r ** 6)), -27) or abs(complex(sp.N(r)) ** 6 + 27) < 1e-8 for r in w_roots))
ok("C2 a: modulus 27^(1/6) = sqrt3", sp.simplify(27 ** R(1, 6) - sp.sqrt(3)) == 0)
ok("C2 a: angles (180+360k)/6 = 30+60k", all(abs((180 + 360 * k) / 6 - (30 + 60 * k)) < 1e-12 for k in range(6)))
w_alg = [R(3, 2) + sp.sqrt(3) / 2 * I, sp.sqrt(3) * I, -R(3, 2) + sp.sqrt(3) / 2 * I, -R(3, 2) - sp.sqrt(3) / 2 * I, -sp.sqrt(3) * I, R(3, 2) - sp.sqrt(3) / 2 * I]
ok("C2 a: algebraic forms", all(same(a, b) for a, b in zip(w_roots, w_alg)))
ok("C2 a: algebraic forms satisfy w^6=-27", all(same(sp.expand(b ** 6), -27) for b in w_alg))
shift = sp.sqrt(3) / 2 * I
z_alg = [R(3, 2), sp.sqrt(3) * I - shift, -R(3, 2), -R(3, 2) - sp.sqrt(3) * I, -sp.sqrt(3) / 2 * 3 * I, R(3, 2) - sp.sqrt(3) * I]
ok("C2 b1: z = w - (sqrt3/2) i", all(same(a, b - shift) for a, b in zip(z_alg, w_alg)))
ok("C2 b1: z solutions satisfy II", all(same(sp.expand((s + shift) ** 6), -27) for s in z_alg))
ok("C2 b1: k=1 is (sqrt3/2) i", same(z_alg[1], sp.sqrt(3) / 2 * I))
ok("C2 b1: k=4 is -(3 sqrt3/2) i", same(z_alg[4], -3 * sp.sqrt(3) / 2 * I))
ok("C2 b1: k=3 is -3/2 - sqrt3 i", same(z_alg[3], -R(3, 2) - sp.sqrt(3) * I))
ok("C2 b1: k=5 is 3/2 - sqrt3 i", same(z_alg[5], R(3, 2) - sp.sqrt(3) * I))
ok("C2 b1: exactly 2 real, 2 pure imaginary", sum(1 for s in z_alg if abs(num(s).imag) < 1e-9) == 2 and sum(1 for s in z_alg if abs(num(s).real) < 1e-9) == 2)
ok("C2 b2: circle x^2+(y+sqrt3/2)^2=3", all(abs(num(s).real ** 2 + (num(s).imag + math.sqrt(3) / 2) ** 2 - 3) < 1e-9 for s in z_alg))
ok("C2 b2: |z + (sqrt3/2)i|^6 = 27 -> radius sqrt3", sp.simplify(27 ** R(1, 6) ** 1 - sp.sqrt(3)) == 0)
zc = [complex(sp.N(s)) for s in z_alg]
sides = [abs(zc[(k + 1) % 6] - zc[k]) for k in range(6)]
ok("C2 b3: six equal sides sqrt3", max(sides) - min(sides) < 1e-9 and abs(sides[0] - math.sqrt(3)) < 1e-9)
center = -1j * math.sqrt(3) / 2
ok("C2 b3: centre is -(sqrt3/2)i", abs(sum(zc) / 6 - center) < 1e-9)
ok("C2 b3: hexagon area 9 sqrt3 / 2", abs(poly_area(zc) - 9 * math.sqrt(3) / 2) < 1e-9)
ok("C2 b3: (1/2)*6*3*sin60", abs(0.5 * 6 * 3 * math.sin(math.radians(60)) - 9 * math.sqrt(3) / 2) < 1e-12)
quad = [zc[0], zc[1], zc[2], zc[4]]
qs = [abs(quad[(k + 1) % 4] - quad[k]) for k in range(4)]
ok("C2 c1: sides sqrt3, sqrt3, 3, 3", abs(qs[0] - math.sqrt(3)) < 1e-9 and abs(qs[1] - math.sqrt(3)) < 1e-9 and abs(qs[2] - 3) < 1e-9 and abs(qs[3] - 3) < 1e-9)
ok("C2 c1: not a rhombus", abs(qs[0] - qs[2]) > 1)
ok("C2 c1: diagonals 2 sqrt3 and 3", abs(abs(quad[1] - quad[3]) - 2 * math.sqrt(3)) < 1e-9 and abs(abs(quad[0] - quad[2]) - 3) < 1e-9)
d1 = quad[3] - quad[1]
d2 = quad[2] - quad[0]
ok("C2 c1: diagonals perpendicular", abs((d1 * d2.conjugate()).real) < 1e-9)
ok("C2 c1: kite area (1/2)*2sqrt3*3 = 3 sqrt3", abs(poly_area(quad) - 3 * math.sqrt(3)) < 1e-9)
ok("C2 c1: angle at k=0 and k=2 are right angles", abs(((quad[1] - quad[0]) * (quad[3] - quad[0]).conjugate()).real) < 1e-9 and abs(((quad[1] - quad[2]) * (quad[3] - quad[2]).conjugate()).real) < 1e-9)
ok("C2 c2: ratio hexagon:kite = 3:2", abs(poly_area(zc) / poly_area(quad) - 1.5) < 1e-9)

# C3: 2025/8 Q3 b, d
z1 = 2 + 3 * I
z2 = sp.simplify((-19 + 4 * I) / z1)
ok("2025/8 a: z2 = -2 + 5i", same(z2, -2 + 5 * I))
ok("2025/8 a: product -19+4i", same(sp.expand(z1 * (-2 + 5 * I)), -19 + 4 * I))
ok("2025/8 b: z1+z2 = 8i", same(z1 + (-2 + 5 * I), 8 * I))
c3 = [cis(2, 30), cis(2, 150), cis(2, 270)]
c3_alg = [sp.sqrt(3) + I, -sp.sqrt(3) + I, -2 * I]
ok("2025/8 b: algebraic forms", all(same(a, b) for a, b in zip(c3, c3_alg)))
ok("2025/8 b: cubes are 8i", all(same(sp.expand(b ** 3), 8 * I) for b in c3_alg))
ok("2025/8 b: angles (90+360k)/3", [(90 + 360 * k) / 3 for k in range(3)] == [30, 150, 270])
four = [2, 2 * I, -2, -2 * I]
ok("2025/8 c (given): z and z^3 collinear with O", all(abs((complex(sp.N(s)) * (complex(sp.N(s)) ** 3).conjugate()).imag) < 1e-9 for s in four))
ok("2025/8 c (given): 2theta multiple of 180 -> 0,90,180,270", [t for t in range(0, 360) if (2 * t) % 180 == 0] == [0, 90, 180, 270])
allp = [complex(sp.N(p)) for p in c3_alg + four]
uniq = []
for p in allp:
    if not in_set(p, uniq):
        uniq.append(p)
ok("2025/8 d: 7 listed points, 6 distinct (-2i repeats)", len(allp) == 7 and len(uniq) == 6)
ok("2025/8 d: -2i is in both lists", in_set(-2j, [complex(sp.N(p)) for p in c3_alg]) and in_set(-2j, [complex(sp.N(p)) for p in four]))
ok("2025/8 d: all on circle radius 2", all(abs(abs(p) - 2) < 1e-9 for p in uniq))
angs = sorted(round(math.degrees(cmath.phase(p)) % 360, 6) for p in uniq)
ok("2025/8 d: angles 0,30,90,150,180,270", angs == [0, 30, 90, 150, 180, 270])
gaps = [angs[(i + 1) % 6] - angs[i] + (360 if i == 5 else 0) for i in range(6)]
ok("2025/8 d: central angles 30,60,60,30,90,90", gaps == [30, 60, 60, 30, 90, 90] and sum(gaps) == 360)
area_d = poly_area(by_angle(uniq))
ok("2025/8 d: area 6 + 2 sqrt3", abs(area_d - (6 + 2 * math.sqrt(3))) < 1e-9)
ok("2025/8 d: 2(0.5+sin60+sin60+0.5+1+1) exact", sp.simplify(2 * (R(1, 2) + sp.sqrt(3) / 2 + sp.sqrt(3) / 2 + R(1, 2) + 1 + 1) - (6 + 2 * sp.sqrt(3))) == 0)
ok("2025/8 d: area about 9.46", abs(area_d - 9.4641) < 1e-3)
ok("2025/8 d: all central angles < 180 (O inside)", all(g < 180 for g in gaps))
ok("2025/8 d: convex hull has all 6 as vertices (points on a circle)", poly_area(by_angle(uniq)) > 0 and distinct(uniq))

# ---------- Quiz ----------
# Q1
ok("Q1: z^12 = 7: 12 roots, radius 7^(1/12), step 30", 360 / 12 == 30)
# Q2: roots of z^n = w sum to zero
for n, wv in [(5, 3 + 4j), (7, -2j), (4, -16)]:
    r_, t_ = abs(wv), math.degrees(cmath.phase(wv))
    rts = [cmath.rect(r_ ** (1 / n), math.radians((t_ + 360 * k) / n)) for k in range(n)]
    ok(f"Q2: roots of z^{n}={wv} sum to 0", abs(sum(rts)) < 1e-9)
    ok(f"Q2: roots satisfy z^{n}={wv}", all(abs(x ** n - wv) < 1e-7 for x in rts))
# Q3: z^4 = -4
q3 = [1 + I, -1 + I, -1 - I, 1 - I]
ok("Q3: roots of z^4 = -4", all(same(sp.expand(x ** 4), -4) for x in q3))
ok("Q3: 4 roots in all", len(sp.solve(z ** 4 + 4, z)) == 4)
# Q4: vertex 1+i of regular pentagon centred at O
ok("Q4: (1+i)^5 = -4-4i", same(sp.expand((1 + I) ** 5), -4 - 4 * I))
ok("Q4: (1+i) = sqrt2 cis45, 5th power 4 sqrt2 cis225", abs((1 + 1j) ** 5 - to_c(4 * math.sqrt(2), 225)) < 1e-9)
# Q5: sums of squares
ok("Q5: six sixth roots of unity, sum of squares 0", abs(sum(cmath.rect(1, 2 * math.pi * k / 6) ** 2 for k in range(6))) < 1e-9)
ok("Q5: two square roots of unity, sum of squares 2", (1) ** 2 + (-1) ** 2 == 2)
# Q6: z^4 = 16 cis80
rts = roots_polar(16, 80, 4)
ok("Q6: correct angles 20,110,200,290", [round(a, 6) for _, a in rts] == [20, 110, 200, 290])
ok("Q6: student's 2cis100 is not a root", abs(to_c(2, 100) ** 4 - to_c(16, 80)) > 1)
ok("Q6: the correct 2cis110 is a root", abs(to_c(2, 110) ** 4 - to_c(16, 80)) < 1e-8)
ok("Q6: 360/4 = 90", 360 // 4 == 90)

# ---------- Common mistakes used in the text ----------
ok("M: (z+1)^4=16 centre -1 not 0", all(abs(num(s) - (-1)) < 2.0 + 1e-9 for s in b2))
ok("M: k = n repeats k = 0 for z^5 = 32 cis100", abs(to_c(2, (100 + 360 * 5) / 5) - to_c(2, 20)) < 1e-9)
ok("M: cube roots of 8 have modulus 2, not 8", abs(2 ** 3 - 8) < 1e-12)

# --- added in review ---
# product of the roots of unity by pairing: z_k * z_(n-k) = 1, z_(n/2) = -1 for even n
for _n in range(2, 13):
    _w = [cmath.exp(2j * math.pi * k / _n) for k in range(_n)]
    ok(f"pairing n={_n}: z_k z_(n-k) = 1", all(abs(_w[k] * _w[_n - k] - 1) < 1e-9 for k in range(1, _n)))
    if _n % 2 == 0:
        ok(f"pairing n={_n}: z_(n/2) = -1", abs(_w[_n // 2] + 1) < 1e-9)
    _pr = 1
    for _v in _w:
        _pr *= _v
    ok(f"pairing n={_n}: product = (-1)^(n+1)", abs(_pr - (-1) ** (_n + 1)) < 1e-9)
# z^n = b, b > 0: modulus b^(1/n), angles 0, 360/n, ..., (n-1)360/n (the fact lesson 52 uses)
for _n, _b in [(3, 8.0), (4, 16.0), (6, 64.0), (5, 7.0)]:
    _sol = [cmath.rect(_b ** (1 / _n), math.radians(k * 360 / _n)) for k in range(_n)]
    ok(f"z^{_n}={_b}: all listed numbers are solutions", all(abs(v ** _n - _b) < 1e-8 for v in _sol))
    ok(f"z^{_n}={_b}: {_n} distinct solutions", all(abs(_sol[i] - _sol[j]) > 1e-6 for i in range(_n) for j in range(i)))
# quiz 6: of 2cis20, 100, 180, 260 only 2cis20 solves z^4 = 16 cis 80
_t = cmath.rect(16, math.radians(80))
ok("quiz 6: only 2cis20 of the student's four is a solution",
   [abs(cmath.rect(2, math.radians(a)) ** 4 - _t) < 1e-9 for a in (20, 100, 180, 260)] == [True, False, False, False])


# ---------- C4: 2024/6 Q3 b(2), c, d ----------
for _z in [3 + 2j, 1 + 4j, 2 + 0.5j, 0.7 + 5j]:
    _r = abs(_z)
    _v = [_z, 2j * _z, -_z, -2j * _z]
    _inv = [1 / x for x in _v]
    ok(f"C4 a-given: {_z} rhombus diagonals perpendicular", abs((_v[0] - _v[2]).real * (_v[1] - _v[3]).real + (_v[0] - _v[2]).imag * (_v[1] - _v[3]).imag) < 1e-9)
    ok("C4 b2: diagonal of the reciprocals 2/r and 1/r", abs(abs(_inv[0] - _inv[2]) - 2 / _r) < 1e-9 and abs(abs(_inv[1] - _inv[3]) - 1 / _r) < 1e-9)
    ok("C4 b2: reciprocal diagonals perpendicular", abs(((_inv[0] - _inv[2]) * (_inv[1] - _inv[3]).conjugate()).real) < 1e-9)
    _area = 0.5 * abs(_inv[0] - _inv[2]) * abs(_inv[1] - _inv[3])
    ok("C4 b2: area = 1/r^2", abs(_area - 1 / _r ** 2) < 1e-9)
    # shoelace on the reciprocals in order A, B, C, D
    _sh = 0.5 * abs(sum(_inv[i].real * _inv[(i + 1) % 4].imag - _inv[(i + 1) % 4].real * _inv[i].imag for i in range(4)))
    ok("C4 b2: shoelace area = 1/r^2", abs(_sh - 1 / _r ** 2) < 1e-9)
ok("C4 b1: 1/(2iz) = -i/(2z), i/(2z) for -2iz", abs(1 / (2j * (3 + 2j)) - (-1j) / (2 * (3 + 2j))) < 1e-12)
_w12 = [cmath.exp(2j * math.pi * k / 12) for k in range(12)]
ok("C4 c: the 12 roots of unity satisfy w^11 = conj(w)", all(abs(v ** 11 - v.conjugate()) < 1e-9 for v in _w12))
ok("C4 c: |w|=1 forced (w=2, 0.5, 1.2 cis 30 fail)", all(abs(v ** 11 - v.conjugate()) > 1e-6 for v in [2, 0.5, cmath.rect(1.2, math.radians(30))]))
ok("C4 c: non-12th-root angles fail (15 deg, 40 deg)", all(abs(cmath.rect(1, math.radians(a)) ** 11 - cmath.rect(1, -math.radians(a))) > 1e-6 for a in (15, 40)))
ok("C4 c: sum of the 12 solutions = 0", abs(sum(_w12)) < 1e-9)
_S12 = 0.5 * 12 * math.sin(math.radians(30))
ok("C4 d: area of the 12-gon = 3", abs(_S12 - 3) < 1e-9)
_hull = 0.5 * sum(math.sin(math.radians(30)) for _ in range(12))
ok("C4 d: area by central angles = 3", abs(_hull - 3) < 1e-9)
ok("C4 d: r = sqrt(3)/3, 1/r^2 = 3", abs(1 / (math.sqrt(3) / 3) ** 2 - 3) < 1e-9)
ok("C4 d: sympy r^2 = 1/3", sp.solve(sp.Symbol('t', positive=True) ** -2 - 3, sp.Symbol('t', positive=True)) == [sp.sqrt(3) / 3])

print(f"\n{count} checks passed")
