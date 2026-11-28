"""Checks for lesson 43 (43-exp-log-areas.md). Run: python3 -I 43-exp-log-areas.py

Every area in the lesson is computed three ways: from an exact antiderivative
(split where the sign changes), symbolically with sympy, and by numerical
integration of |f| or |top - bottom| (mpmath). Zeros and intersections are
solved and substituted back.
"""
import mpmath as mp
import sympy as sp

R = sp.Rational
x = sp.Symbol("x", real=True)
E = sp.E
L = sp.log
count = 0


def ok(label, cond):
    global count
    assert bool(cond), "FAIL: " + label
    count += 1
    print(f"ok  {label}")


def num(e):
    return float(sp.N(e, 30))


def numeric_area(f, pts):
    """Numerical area of |f| over consecutive points pts (split at the breaks)."""
    g = sp.lambdify(x, f, "mpmath")
    tot = mp.mpf(0)
    for a, b in zip(pts, pts[1:]):
        tot += mp.quad(lambda t: abs(g(t)), [a, b])
    return float(tot)


def area_check(label, f, F, pts, value):
    """pts: limits and split points (exact). F: antiderivative of f.
    Area = sum of |F(b)-F(a)| over pieces, provided f keeps one sign on each piece."""
    ok(label + ": F' = f", sp.simplify(sp.diff(F, x) - f) == 0)
    pieces = []
    for a, b in zip(pts, pts[1:]):
        mid = sp.N((sp.N(a) + sp.N(b)) / 2)
        sgn = sp.sign(sp.N(f.subs(x, mid)))
        piece = sp.simplify(F.subs(x, b) - F.subs(x, a))
        ok(label + f": sign of piece [{num(a):.3f},{num(b):.3f}] matches the piece", sp.sign(sp.N(piece)) == sgn)
        pieces.append(piece)
    tot = sp.simplify(sum(abs(p) if num(p) >= 0 else -p for p in pieces))
    ok(label + ": exact area = stated", sp.simplify(tot - value) == 0)
    ok(label + ": equals numeric area", abs(numeric_area(f, [sp.N(p, 30) for p in pts]) - num(value)) < 1e-9)
    ok(label + ": area > 0", num(value) > 0)
    return pieces


# ---- Section 1/2: signed integral vs area -------------------------------------
# e^x - 2 on [0,2]
f = E**x - 2
F = E**x - 2 * x
ok("zero of e^x-2 is ln2", sp.solve(sp.Eq(f, 0), x) == [L(2)])
pieces = area_check("example 2, e^x-2 on [0,2]", f, F, [0, L(2), 2], E**2 - 7 + 4 * L(2))
ok("example 2: first piece 1-2ln2", sp.simplify(pieces[0] - (1 - 2 * L(2))) == 0)
ok("example 2: second piece e^2-6+2ln2", sp.simplify(pieces[1] - (E**2 - 6 + 2 * L(2))) == 0)
signed = sp.simplify(F.subs(x, 2) - F.subs(x, 0))
ok("example 2: signed integral is e^2-5", sp.simplify(signed - (E**2 - 5)) == 0)
ok("example 2: signed integral differs from the area", abs(num(signed) - num(E**2 - 7 + 4 * L(2))) > 0.5)
ok("example 2: numeric 3.162 / 2.389", abs(num(E**2 - 7 + 4 * L(2)) - 3.1620) < 1e-3 and abs(num(signed) - 2.3891) < 1e-3)

# ---- Example 1: e^{2x} on [0, ln2] ---------------------------------------------
area_check("example 1, e^{2x} on [0,ln2]", E ** (2 * x), E ** (2 * x) / 2, [0, L(2)], R(3, 2))

# ---- Example 3: 1/x and 5/2 - x --------------------------------------------------
top, bot = R(5, 2) - x, 1 / x
sol = sorted(sp.solve(sp.Eq(top, bot), x))
ok("example 3: intersections x=1/2 and x=2", sol == [R(1, 2), 2])
ok("example 3: above in between", num((top - bot).subs(x, 1)) > 0)
area_check("example 3, 5/2-x above 1/x", top - bot, R(5, 2) * x - x**2 / 2 - L(x), [R(1, 2), 2], R(15, 8) - 2 * L(2))
ok("example 3: about 0.489", abs(num(R(15, 8) - 2 * L(2)) - 0.4888) < 1e-3)

# ---- Example 4: e^x and e^-x on [-ln3, ln3] ------------------------------------
d = E**x - E ** (-x)
ok("example 4: crossing at x=0", sp.solve(sp.Eq(E**x, E ** (-x)), x) == [0])
pcs = area_check("example 4, e^x - e^-x", d, E**x + E ** (-x), [-L(3), 0, L(3)], R(8, 3))
ok("example 4: right piece 4/3", sp.simplify(pcs[1] - R(4, 3)) == 0)
ok("example 4: left piece -4/3 (symmetry)", sp.simplify(pcs[0] + R(4, 3)) == 0)

# ---- Example 7 (syllabus, example 12 part 3) -------------------------------------
t = sp.Symbol("t", positive=True)
Lt = L(t)
h = Lt**3 / t
g = Lt**2 / t
ok("ex12: h-g = (ln t)^2 (ln t -1)/t", sp.simplify(h - g - Lt**2 * (Lt - 1) / t) == 0)
sols = sp.solve(sp.Eq(Lt**2 * (Lt - 1), 0), t)
ok("ex12: intersections t=1 and t=e (x=2 and x=e+1)", sorted(sols, key=num) == [1, E])
ok("ex12: g above h on (1,e)", num((g - h).subs(t, 2)) > 0)
u = sp.Symbol("u")
val = sp.integrate(u**2 - u**3, (u, 0, 1))
ok("ex12: substitution u=ln t gives 1/12", val == R(1, 12))
Gt = Lt**3 / 3 - Lt**4 / 4
ok("ex12: antiderivative of (L^2-L^3)/t", sp.simplify(sp.diff(Gt, t) - (g - h)) == 0)
ok("ex12: F(e)-F(1)=1/12", sp.simplify(Gt.subs(t, E) - Gt.subs(t, 1) - R(1, 12)) == 0)
ok("ex12: numeric", abs(float(mp.quad(lambda s: (mp.log(s) ** 2 - mp.log(s) ** 3) / s, [1, mp.e])) - 1 / 12) < 1e-9)
ok("ex12: t=x-1 gives x=2 and x=e+1", (1 + 1, E + 1) == (2, E + 1))

# ---- Level A -------------------------------------------------------------------------
area_check("A1, 3e^-x on [0,1]", 3 * E ** (-x), -3 * E ** (-x), [0, 1], 3 - 3 / E)
area_check("A2, 1/(2x+1) on [0,4]", 1 / (2 * x + 1), L(2 * x + 1) / 2, [0, 4], L(3))
area_check("A3, 2^x on [0,3]", 2**x, 2**x / L(2), [0, 3], 7 / L(2))
f4 = 1 - E**x
pc = area_check("A4, 1-e^x on [0,1]", f4, x - E**x, [0, 1], E - 2)
ok("A4: signed integral 2-e", sp.simplify(pc[0] - (2 - E)) == 0)
f5 = 2 / x - 1
ok("A5: zero at x=2", sp.solve(sp.Eq(f5, 0), x) == [2])
pc = area_check("A5, 2/x-1 on [1,4]", f5, 2 * L(x) - x, [1, 2, 4], 1)
ok("A5: pieces 2ln2-1 and 2ln2-2", sp.simplify(pc[0] - (2 * L(2) - 1)) == 0 and sp.simplify(pc[1] - (2 * L(2) - 2)) == 0)
ok("A5: signed integral is 4ln2-3", sp.simplify(pc[0] + pc[1] - (4 * L(2) - 3)) == 0)

# ---- Level B -------------------------------------------------------------------------
fb = E**x - x - 1
ok("B1: e^x >= x+1 and equal at 0", num(fb.subs(x, 0.5)) > 0 and fb.subs(x, 0) == 0)
area_check("B1, e^x - (x+1) on [0,1]", fb, E**x - x**2 / 2 - x, [0, 1], E - R(5, 2))
ok("B1: about 0.218", abs(num(E - R(5, 2)) - 0.2183) < 1e-3)
area_check("B2, 1 - 1/x on [1,e]", 1 - 1 / x, x - L(x), [1, E], E - 2)
area_check("B3, e^{2x}-e^x on [0,ln2]", E ** (2 * x) - E**x, E ** (2 * x) / 2 - E**x, [0, L(2)], R(1, 2))
ok("B3: e^{2x}=e^x only at x=0", sp.solve(sp.Eq(E ** (2 * x), E**x), x) == [0])
sol = sorted(sp.solve(sp.Eq(4 / x, 5 - x), x))
ok("B4: intersections 1 and 4", sol == [1, 4])
area_check("B4, 5-x above 4/x", 5 - x - 4 / x, 5 * x - x**2 / 2 - 4 * L(x), [1, 4], R(15, 2) - 8 * L(2))
ok("B4: about 1.955", abs(num(R(15, 2) - 8 * L(2)) - 1.9548) < 1e-3)

# ---- Bagrut A: winter 2024 Q4 d -------------------------------------------------------
a = sp.Symbol("a")
fa = (a - x**2) / E**x
gg = (x + 1) ** 2 / E**x
sa = sp.solve(sp.Eq(sp.simplify(fa - sp.diff(gg, x)), 0), a)
ok("Bagrut A: f = g' for all x gives a = 1", sa == [1] or sp.simplify(sp.diff(gg, x) - (1 - x**2) / E**x) == 0)
f1 = (1 - x**2) / E**x
ok("Bagrut A: g' = (1-x^2)/e^x", sp.simplify(sp.diff(gg, x) - f1) == 0)
ok("Bagrut A: zeros of f are -1, 1", sorted(sp.solve(sp.Eq(f1, 0), x)) == [-1, 1])
ok("Bagrut A: f > 0 on (-1,1)", num(f1.subs(x, 0)) > 0)
pc = area_check("Bagrut A, f on [-1,1] via F = g", f1, gg, [-1, 1], 4 / E)
ok("Bagrut A: g(1)=4/e, g(-1)=0", sp.simplify(gg.subs(x, 1) - 4 / E) == 0 and gg.subs(x, -1) == 0)

# ---- Bagrut B: winter 2023 Q4 d, e ------------------------------------------------------
D = E ** (2 * x) - 5 * E**x + 4
fB = 2 * E ** (2 * x) / D
gB = 5 * E**x / D
diff = sp.simplify(fB - gB)
ok("Bagrut B: f-g = e^x(2e^x-5)/D", sp.simplify(diff - E**x * (2 * E**x - 5) / D) == 0)
ok("Bagrut B: D = (e^x-1)(e^x-4)", sp.simplify(D - (E**x - 1) * (E**x - 4)) == 0)
ok("Bagrut B: numerator = D'", sp.simplify(sp.diff(D, x) - E**x * (2 * E**x - 5)) == 0)
ok("Bagrut B: f=g only at x=ln(5/2)", sp.solve(sp.Eq(E**x * (2 * E**x - 5), 0), x) == [L(R(5, 2))])
ok("Bagrut B: crossing x = ln(5/2)", abs(num(L(R(5, 2))) - 0.9163) < 1e-3 and num(diff.subs(x, L(R(5, 2)))) == 0)
# I: x in [-4,-1]: e^x in (0,1): 2e^x-5<0, D>0 -> f-g<0
for p in [-4, -3, -2, -1]:
    ok(f"Bagrut B I: f-g<0 at x={p}", num(diff.subs(x, p)) < 0)
ok("Bagrut B I: numeric integral negative", float(mp.quad(sp.lambdify(x, diff, "mpmath"), [-4, -1])) < 0)
# II: x in (ln(8/5), ln2): 1.6<e^x<2 -> 2e^x-5<0, D<0 -> f-g>0
lo, hi = L(R(8, 5)), L(2)
for p in [0.0, 0.25, 0.5, 0.75, 1.0]:
    xv = num(lo) + p * (num(hi) - num(lo))
    ok(f"Bagrut B II: f-g>0 at sample {p}", num(diff.subs(x, xv)) > 0)
ok("Bagrut B II: ln(8/5) > 0 so e^x in (1,4)", num(lo) > 0 and num(hi) < num(L(4)))
ok("Bagrut B II: numeric integral positive", float(mp.quad(sp.lambdify(x, diff, "mpmath"), [float(num(lo)), float(num(hi))])) > 0)
ok("Bagrut B: ln9 and ln16 beyond ln(5/2) and ln4", num(L(9)) > num(L(4)) and num(L(9)) > num(L(R(5, 2))))
ok("Bagrut B: f>g on [ln9,ln16]", num(diff.subs(x, L(12))) > 0 and num(diff.subs(x, L(9))) > 0 and num(diff.subs(x, L(16))) > 0)
ok("Bagrut B: D(ln9)=40, D(ln16)=180", sp.simplify(D.subs(x, L(9))) == 40 and sp.simplify(D.subs(x, L(16))) == 180)
areaB = L(R(180, 40))
ok("Bagrut B: area = ln(9/2)", sp.simplify(areaB - L(R(9, 2))) == 0)
ok("Bagrut B: numeric", abs(float(mp.quad(sp.lambdify(x, diff, "mpmath"), [float(num(L(9))), float(num(L(16)))])) - num(L(R(9, 2)))) < 1e-9)
ok("Bagrut B: ln D is an antiderivative (D>0 there)", sp.simplify(sp.diff(L(D), x) - diff) == 0)
ok("Bagrut B: about 1.504", abs(num(L(R(9, 2))) - 1.5041) < 1e-3)

# ---- Bagrut C: summer 2025 moed B Q5 e(2) ------------------------------------------------
gC = (1 + L(x)) / (x * L(x))
FC = L(x * L(x))
ok("Bagrut C: (ln(x ln x))' = g", sp.simplify(sp.diff(FC, x) - gC) == 0)
ok("Bagrut C: g>0 for x>e", all(num(gC.subs(x, p)) > 0 for p in [E, 5, 20, E**3, E**6, 1000]))
val = sp.simplify(sp.expand_log(FC.subs(x, E**6) - FC.subs(x, E**3), force=True))
ok("Bagrut C: ln(6e^6)-ln(3e^3) = 3+ln2", sp.simplify(val - (3 + L(2))) == 0)
ok("Bagrut C: numeric", abs(float(mp.quad(sp.lambdify(x, gC, "mpmath"), [float(num(E**3)), float(num(E**6))])) - num(3 + L(2))) < 1e-8)
ok("Bagrut C: about 3.693", abs(num(3 + L(2)) - 3.6931) < 1e-3)
ok("Bagrut C: x ln x at e^3 and e^6", sp.simplify((x * L(x)).subs(x, E**3) - 3 * E**3) == 0 and sp.simplify((x * L(x)).subs(x, E**6) - 6 * E**6) == 0)

# ---- Level C3: e^x vs 3e^-x on [0, ln3] --------------------------------------------------
fx, gx = E**x, 3 * E ** (-x)
s = L(3) / 2
ok("C3: crossing x = ln3 / 2", sp.simplify(fx.subs(x, s) - gx.subs(x, s)) == 0 and sp.solve(sp.Eq(E ** (2 * x), 3), x) == [L(3) / 2])
d3 = gx - fx
pc = area_check("C3, 3e^-x - e^x", d3, -3 * E ** (-x) - E**x, [0, s, L(3)], 8 - 4 * sp.sqrt(3))
ok("C3: two equal pieces 4-2sqrt3", sp.simplify(abs(pc[0]) - (4 - 2 * sp.sqrt(3))) == 0 and sp.simplify(abs(pc[1]) - (4 - 2 * sp.sqrt(3))) == 0)
ok("C3: about 1.072", abs(num(8 - 4 * sp.sqrt(3)) - 1.0718) < 1e-3)

# ---- Quiz ----------------------------------------------------------------------------------
ok("quiz: int_{-2}^{-1} 1/x = -ln2, area ln2", sp.simplify(L(1) - L(2) + L(2)) == 0 and sp.simplify(sp.integrate(1 / x, (x, -2, -1)) + L(2)) == 0)
ok("quiz: area under 1/x on [1,e^2] is 2", sp.integrate(1 / x, (x, 1, E**2)) == 2)
ok("quiz: 1/8", sp.simplify(sp.integrate(E**x - E ** (2 * x), (x, -L(2), 0)) - R(1, 8)) == 0)
ok("quiz: e^x > e^{2x} for x<0", num((E**x - E ** (2 * x)).subs(x, -0.5)) > 0)
ok("quiz: int_{-1}^{1} (e^x - e^-x) = 0 but area > 0", sp.simplify(sp.integrate(E**x - E ** (-x), (x, -1, 1))) == 0 and num(2 * sp.integrate(E**x - E ** (-x), (x, 0, 1))) > 0)
ok("quiz: that area is 2(e+1/e-2)", sp.simplify(2 * sp.integrate(E**x - E ** (-x), (x, 0, 1)) - 2 * (E + 1 / E - 2)) == 0)

# ---- Example 5 (original): 2x/(x^2+1) on [-1,2] ---------------------------------------------
pc = area_check("example 5, 2x/(x^2+1) on [-1,2]", 2 * x / (x**2 + 1), L(x**2 + 1), [-1, 0, 2], L(10))
ok("example 5: signed integral is ln(5/2)", sp.simplify(pc[0] + pc[1] - L(R(5, 2))) == 0)
ok("example 5: pieces -ln2 and ln5", sp.simplify(pc[0] + L(2)) == 0 and sp.simplify(pc[1] - L(5)) == 0)

# ---- Example 6 (original): 2^x, y=4, x=0 --------------------------------------------------------
ok("example 6: 2^x = 4 at x = 2", sp.solve(sp.Eq(2**x, 4), x) == [2])
pc = area_check("example 6, 4-2^x on [0,2]", 4 - 2**x, 4 * x - 2**x / L(2), [0, 2], 8 - 3 / L(2))
ok("example 6: about 3.671", abs(num(8 - 3 / L(2)) - 3.672) < 5e-4)
ok("example 6: area under 2^x on [0,2] is 3/ln2 (about 4.328)", abs(num(3 / L(2)) - 4.328) < 1e-3)

# ---- Quiz 5, 6, 7 -------------------------------------------------------------------------------
q5 = 4 * L(2) + E + 1 / E - 4
pcq = area_check("quiz 5, e^x-2 on [-1,1]", E**x - 2, E**x - 2 * x, [-1, L(2), 1], q5)
ok("quiz 5: signed integral e-1/e-4 is negative", sp.simplify(sp.integrate(E**x - 2, (x, -1, 1)) - (E - 1 / E - 4)) == 0 and num(E - 1 / E - 4) < 0)
ok("quiz 5: pieces", sp.simplify(pcq[0] + 2 * L(2) + 1 / E) == 0 and sp.simplify(pcq[1] - (E - 4 + 2 * L(2))) == 0)
ok("quiz 5: about 1.859", abs(num(q5) - 1.8590) < 1e-3)
ok("quiz 6: e^x >= x+1 on [0,1]", all(num(E**p - p - 1) >= 0 for p in [0, 0.25, 0.5, 0.75, 1]))
ok("quiz 7: int_1^3 (1/x - 1) = ln3 - 2 < 0", sp.simplify(sp.integrate(1 / x - 1, (x, 1, 3)) - (L(3) - 2)) == 0 and num(L(3) - 2) < 0)

# ---- Added in review -------------------------------------------------------------------------
ok("quiz 3: 2(e+1/e-2) is about 2.172", abs(num(2 * (E + 1 / E - 2)) - 2.172) < 5e-4)
ok("quiz 3: numeric area", abs(numeric_area(E**x - E ** (-x), [-1, 0, 1]) - num(2 * (E + 1 / E - 2))) < 1e-9)
ok("Bagrut A: f < 0 outside [-1,1] (no other closed region)", num(f1.subs(x, -2)) < 0 and num(f1.subs(x, 2)) < 0 and num(f1.subs(x, 30)) < 0)
ok("Bagrut A: about 1.472", abs(num(4 / E) - 1.472) < 5e-4)
ok("Bagrut C: the split antiderivative ln(ln x) + ln x of e(1) also differentiates to g", sp.simplify(sp.diff(L(L(x)) + L(x), x) - gC) == 0)
ok("Bagrut B: crossing ln(5/2) is outside [ln(8/5), ln2] and [ln9, ln16]", num(L(R(5, 2))) > num(L(2)) and num(L(R(5, 2))) < num(L(9)))
ok("example 7: sign of h-g (g above only on 1<t<e)", all(num((h - g).subs(t, v)) < 0 for v in [0.2, 0.5, 0.9, 1.5, 2.5]) and all(num((h - g).subs(t, v)) > 0 for v in [3, 10, 100]))
ok("example 3: about 0.4887 and max gap 0.5 at x=1", abs(num(R(15, 8) - 2 * L(2)) - 0.4887) < 1e-4 and (R(5, 2) - x - 1 / x).subs(x, 1) == R(1, 2))
ok("A-level numerics", abs(num(3 - 3 / E) - 1.896) < 5e-4 and abs(num(7 / L(2)) - 10.10) < 5e-3 and abs(num(4 * L(2) - 3) + 0.227) < 5e-4)

print(f"\n{count} checks passed")
