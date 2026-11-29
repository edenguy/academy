"""Checks for lesson 571-63-integral-applications.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-63-integral-applications.py
"""
import sympy as sp

x, t, s = sp.symbols("x t s", real=True)
a = sp.symbols("a", positive=True)
R = sp.Rational
pi, sin, cos = sp.pi, sp.sin, sp.cos
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print("ok ", label)


def same(p, q):
    return sp.simplify(p - q) == 0


def anti(F, f, v=x):
    return same(sp.diff(F, v), f)


def I(f, lo, hi, v=x):
    return sp.integrate(f, (v, lo, hi))


def polyline(points):
    """Piecewise-linear function through the given points."""
    pieces = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        pieces.append((y0 + (y1 - y0) * (x - x0) / (x1 - x0), (x >= x0) & (x <= x1)))
    return sp.Piecewise(*pieces)


def Ipoly(points, lo, hi):
    total = 0
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        l, h = max(lo, x0), min(hi, x1)
        if l < h:
            total += I(y0 + (y1 - y0) * (x - x0) / (x1 - x0), l, h)
    return total


# ---- explanation ----
# 4: chord property on a sample concave-down function
fs = -(x - 1) ** 2 + 5
chord = fs.subs(x, 0) + (fs.subs(x, 3) - fs.subs(x, 0)) / 3 * x
ok("4: graph above chord", all((fs - chord).subs(x, v) > 0 for v in [R(1, 2), 1, 2, R(5, 2)]))
ok("4: integral above trapezoid", I(fs, 0, 3) > (fs.subs(x, 0) + fs.subs(x, 3)) / 2 * 3)
fu = x ** 2
ok("4: concave up below trapezoid", I(fu, 0, 3) < (0 + 9) / 2 * 3)
# 5: symmetry
ev, od = x ** 4 + cos(x), x ** 3 + sin(x)
ok("5: even", same(I(ev, -2, 0), I(ev, 0, 2)))
ok("5: odd", same(I(od, -2, 0), -I(od, 0, 2)) and I(od, -2, 2) == 0)
dev = sp.diff(ev, x)
ok("5: derivative of even is odd", same(dev.subs(x, -x), -dev))
# 6: average of a line equals the endpoint mean
ok("6: line", same(I(3 * x + 2, 1, 4) / 3, ((3 + 2) + (12 + 2)) / R(2)))

# ---- examples ----
pts = [(0, 2), (2, 0), (3, -1), (4, 0), (6, 1)]
ok("ex1 triangles", Ipoly(pts, 0, 2) == 2 and Ipoly(pts, 2, 4) == -1 and Ipoly(pts, 4, 6) == 1)
ok("ex1a", Ipoly(pts, 0, 4) == 1)
ok("ex1b", Ipoly(pts, 2, 4) == -1)
ok("ex1c", Ipoly(pts, 2, 6) == 0)
ok("ex1d", -Ipoly(pts, 0, 4) == -1)
# ex2: a concrete decreasing f with f(1)=5, f(2)=3, f(3)=2
f2 = sp.interpolate([(1, 5), (2, 3), (3, 2)], x)
ok("ex2 sample values", f2.subs(x, 1) == 5 and f2.subs(x, 2) == 3 and f2.subs(x, 3) == 2)
ok("ex2 sample decreasing", all(sp.diff(f2, x).subs(x, v) < 0 for v in [1, R(3, 2), 2, R(5, 2), 3]))
ok("ex2a", 3 <= I(f2, 1, 2) <= 5 and 2 <= I(f2, 2, 3) <= 3)
ok("ex2b", I(sp.diff(f2, x), 1, 3) == -3 and 2 - 5 == -3)
ok("ex2c", -3 < I(f2, 2, 3) <= I(f2, 1, 2))
ok("ex3a", I(x ** 2, 0, 3) / 3 == 3)
ok("ex3b", R(0 + 9, 2) == R(9, 2) and I(x ** 2, 0, 3) == 9 and R(9, 2) * 3 == R(27, 2))
v4 = t ** 2 - 4 * t + 3
X4 = t ** 3 / 3 - 2 * t ** 2 + 3 * t
ok("ex4a", sp.solve(v4, t) == [1, 3] and v4.subs(t, 0) > 0 and v4.subs(t, 2) < 0 and v4.subs(t, 4) > 0)
ok("ex4b", anti(X4, v4, t) and I(v4, 0, 4, t) == R(4, 3))
ok("ex4c values", [X4.subs(t, k) for k in (0, 1, 3, 4)] == [0, R(4, 3), 0, R(4, 3)])
ok("ex4c", I(v4, 0, 1, t) + abs(I(v4, 1, 3, t)) + I(v4, 3, 4, t) == 4)
ok("ex4d", I(v4, 0, 4, t) / 4 == R(1, 3))
r5 = 6 * t - t ** 2
V5 = 10 + 3 * t ** 2 - t ** 3 / 3
ok("ex5 V", same(V5, 10 + I(r5.subs(t, s), 0, t, s)))
ok("ex5a", r5.subs(t, 3) > 0 and r5.subs(t, 7) < 0 and r5.subs(t, 6) == 0 and V5.subs(t, 6) == 46)
ok("ex5a max on interval", all(V5.subs(t, k) <= 46 for k in range(0, 9)))
ok("ex5b", V5.subs(t, 8) == R(94, 3) and abs(float(R(94, 3)) - 31.3) < 0.05)
f6 = 1 + x / 2 + x * (4 - x) / 4
ok("ex6 sample", f6.subs(x, 0) == 1 and f6.subs(x, 4) == 3 and sp.diff(f6, x, 2) == -R(1, 2))
ok("ex6", I(f6, 0, 4) == 8 + R(8, 3) and R(1 + 3, 2) * 4 == 8)
# ex7: a concrete function with the given shape: f = 2 + 1/x^2
f7 = 2 + 1 / x ** 2
ok("ex7 sample shape", sp.limit(f7, x, sp.oo) == 2 and sp.diff(f7, x, 2).subs(x, -1) > 0
   and sp.diff(f7, x, 2).subs(x, 1) > 0 and sp.diff(f7, x).subs(x, 1) < 0)
for av in [R(1, 10), 1, 5]:
    e1 = I(f7, av, av + 1)
    e2 = I(f7, av + 1, av + 2)
    e3 = I(sp.diff(f7, x), av, av + 1)
    ok(f"ex7 order a={av}", e3 < 2 < e2 < e1)

# ---- practice A ----
ok("A1", I(2 * x + 1, 1, 5) / 4 == 7 and R(3 + 11, 2) == 7)
ok("A2", I(3 * t ** 2, 0, 2, t) == 8)
ok("A4", 7 - (-2) == 9)
ok("A5", 3 * 5 == 15)

# ---- practice B ----
ok("B1", same(I(sin(x), 0, pi) / pi, 2 / pi) and abs(float(2 / pi) - 0.64) < 0.005)
vB2 = 6 - 2 * t
ok("B2 displacement", I(vB2, 0, 5, t) == 5)
ok("B2 distance", I(vB2, 0, 3, t) == 9 and I(vB2, 3, 5, t) == -4 and 9 + 4 == 13)
bb = sp.symbols("b", positive=True)
ok("B3", same(I(3 * x ** 2, 0, bb) / bb, bb ** 2) and sp.solve(bb ** 2 - 16, bb) == [4])
vB4 = 3 + I(6 * s - 2, 0, t, s)
xB4 = I(vB4.subs(t, s), 0, t, s)
ok("B4 v", same(vB4, 3 * t ** 2 - 2 * t + 3) and vB4.subs(t, 2) == 11)
ok("B4 x", same(xB4, t ** 3 - t ** 2 + 3 * t) and xB4.subs(t, 2) == 10)
ok("B5", 2 * 5 == 10 and I(x ** 3, -3, 3) == 0 and I(2, -3, 3) == 12 and 10 + 12 == 22)

# ---- practice C ----
fC1 = (sin(x) - 1) / (sin(x) + 1)
hC1 = fC1 + 1
ok("C1 values", hC1.subs(x, 0) == 0 and hC1.subs(x, pi / 2) == 1 and hC1.subs(x, pi) == 0)
ok("C1 concave down on (0, pi)", all(sp.diff(fC1, x, 2).subs(x, v).evalf() < 0
                                     for v in [R(1, 10), 1, pi / 2, 2, 3]))
valC1 = sp.Integral(hC1, (x, 0, pi)).evalf()
ok("C1 integral", abs(valC1 - (2 * pi - 4).evalf()) < 1e-10 and abs(valC1 - 2.28) < 0.005)
ok("C1 claim true", valC1 > (pi / 2).evalf() and abs((pi / 2).evalf() - 1.57) < 0.005)

fC2 = sin(x) ** 2 - cos(x) ** 2 - 1
gC2 = fC2.subs(x, 2 * x)
ok("C2 even", same(fC2.subs(x, -x), fC2) and same(gC2.subs(x, -x), gC2))
dC2 = sp.diff(gC2, x) - sp.diff(fC2, x)
ok("C2 odd integrand", same(dC2.subs(x, -x), -dC2))
ok("C2", same(I(dC2, -pi / 8, 0), -I(dC2, 0, pi / 8)))

fC3 = 6 * (x - 1) ** 2 / (x ** 2 + a)
dC3 = sp.diff(fC3, x)
ok("C3b derivative", same(dC3, 12 * (x - 1) * (x + a) / (x ** 2 + a) ** 2))
ok("C3b values", same(fC3.subs(x, -a), 6 * (a + 1) / a) and fC3.subs(x, 1) == 0)
d4 = dC3.subs(a, 4)
ok("C3b signs (a=4)", d4.subs(x, -5) > 0 and d4.subs(x, 0) < 0 and d4.subs(x, 2) > 0)
ok("C3c", sp.solve(6 * (a + 1) / a - R(15, 2), a) == [4])
f4 = fC3.subs(a, 4)
g4 = -d4 / f4 ** 2
ok("C3e1", sp.solve(f4, x) == [1])
ok("C3e2", g4.subs(x, -5) < 0 and g4.subs(x, 0) > 0 and g4.subs(x, 2) < 0 and g4.subs(x, -4) == 0)
ok("C3e3 antiderivative", same(sp.diff(1 / f4, x), g4))
ok("C3e3 values", f4.subs(x, 0) == R(3, 2) and f4.subs(x, -4) == R(15, 2))
ok("C3e3 area", same(I(sp.simplify(g4), -4, 0), R(8, 15)) and R(2, 3) - R(2, 15) == R(8, 15))

# ---- self-check ----
ok("q4", I(x ** 2, 0, 3) / 3 == 3 and R(0 + 9, 2) == R(9, 2))
fq6 = 4 + x + x * (x - 2) / 2
ok("q6", fq6.subs(x, 0) == 4 and fq6.subs(x, 2) == 6 and sp.diff(fq6, x, 2) > 0
   and I(fq6, 0, 2) < 10 and R(4 + 6, 2) * 2 == 10)

print(f"\n{count} checks passed")
