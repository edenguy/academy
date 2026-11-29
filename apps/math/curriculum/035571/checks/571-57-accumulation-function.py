"""Checks for lesson 571-57-accumulation-function.

Every numeric and symbolic answer in the lesson is recomputed here.
Run: python3 -I apps/math/curriculum/035571/checks/571-57-accumulation-function.py
"""
import sympy as sp

x, u, a, b = sp.symbols("x u a b", real=True)
S, k = sp.symbols("S k", positive=True)

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(p, q):
    return sp.simplify(p - q) == 0


R = sp.Rational


def acc(f, start, end):
    """Signed area of f(u) from start to end."""
    return sp.integrate(f, (u, start, end))


def pw(points):
    """Piecewise-linear function of u through the given points."""
    pieces = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        line = y0 + sp.Rational(y1 - y0) / (x1 - x0) * (u - x0)
        pieces.append((line, (u >= x0) & (u <= x1)))
    return sp.Piecewise(*pieces)


def sums(f, lo, hi, n):
    """Left and right rectangle sums of f(x) on [lo, hi] with n equal parts."""
    w = R(hi - lo, n)
    left = sum(f.subs(x, lo + i * w) for i in range(n)) * w
    right = sum(f.subs(x, lo + i * w) for i in range(1, n + 1)) * w
    return left, right


# ---- explanation ----
ok("s1: 60*3", 60 * 3 == 180)
ok("s5: triangle under 2u", same(acc(2 * u, 0, x), x**2) and same(x * 2 * x / 2, x**2))
trap = (b + (a * x + b)) * x / 2
ok("s5: trapezoid under au+b", same(trap, a * x**2 / 2 + b * x) and same(acc(a * u + b, 0, x), trap))
ok("s5: derivative is f", same(sp.diff(a * x**2 / 2 + b * x, x), a * x + b))

# ---- examples ----
step1 = sp.Piecewise((25, u <= 5), (-15, True))
ok("ex1: 125 and 80", acc(step1, 0, 5) == 125 and acc(step1, 0, 8) == 80)
ok("ex1: formula on 5..8", all(acc(step1, 0, t) == 125 - 15 * (t - 5) for t in (5, 6, R(15, 2), 8)))
ok("ex2: F0", same(acc(2 * u + 1, 0, x), x**2 + x) and same((1 + (2 * x + 1)) * x / 2, x**2 + x))
ok("ex2: 42", acc(2 * u + 1, 0, 6) == 42)
f3 = 6 - 2 * u
ok("ex3: F0(3)=9, F0(5)=5", acc(f3, 0, 3) == 9 and acc(f3, 3, 5) == -4 and acc(f3, 0, 5) == 5)
ok("ex3: zero and endpoints", f3.subs(u, 3) == 0 and f3.subs(u, 0) == 6 and f3.subs(u, 5) == -4)
vals = [(x**2).subs(x, t) for t in (1, R(5, 4), R(3, 2), R(7, 4), 2)]
ok("ex4: values", vals == [1, R(25, 16), R(9, 4), R(49, 16), 4] and float(vals[1]) == 1.5625 and float(vals[3]) == 3.0625)
lo4, hi4 = sums(x**2, 1, 2, 4)
ok("ex4: lower 1.96875", lo4 == R(63, 32) and float(lo4) == 1.96875)
ok("ex4: upper 2.71875", hi4 == R(87, 32) and float(hi4) == 2.71875)
ok("ex4: gap 0.75 and 3/n", hi4 - lo4 == R(3, 4) and all(sums(x**2, 1, 2, n)[1] - sums(x**2, 1, 2, n)[0] == R(3, n) for n in (4, 6, 12, 30)))
exact = sp.integrate(x**2, (x, 1, 2))
ok("ex4: true area between the sums for n=4,6,12,30", all(sums(x**2, 1, 2, n)[0] < exact < sums(x**2, 1, 2, n)[1] for n in (4, 6, 12, 30)))
f5 = pw([(0, 2), (2, 2), (4, 0), (6, -2), (7, 0), (8, 2)])
ok("ex5: line 2..6 is straight through (4,0)", f5.subs(u, 3) == 1 and f5.subs(u, 5) == -1)
ok("ex5: line 6..8 crosses at 7", pw([(6, -2), (8, 2)]).subs(u, 7) == 0)
ok("ex5a", [acc(f5, 0, t) for t in (2, 4, 6, 7, 8)] == [4, 6, 4, 3, 4])
ok("ex5b: sign changes", f5.subs(u, R(7, 2)) > 0 > f5.subs(u, R(9, 2)) and f5.subs(u, R(13, 2)) < 0 < f5.subs(u, R(15, 2)))
ok("ex5c: positive decreasing on 2..4", f5.subs(u, R(5, 2)) > f5.subs(u, R(7, 2)) > 0)
ok("ex6", acc(f5, 2, 8) == 0 and acc(f5, 4, 7) == -3)

# ex7: Bagrut 2025 summer B, Q1 d (1)-(2).
# A model with the sign pattern read from the exam graph.
m = -u * (u - 1) * (u - R(27, 10)) ** 2 * (u - R(9, 2))
ok("ex7: sign pattern of the model", m.subs(u, -1) > 0 and m.subs(u, R(1, 2)) < 0 and m.subs(u, 2) > 0 and m.subs(u, 3) > 0 and m.subs(u, 5) < 0)
gm = sp.integrate(m, (u, 0, x))
ok("ex7(1): min at 1, max at 4.5, none at 2.7", sp.diff(gm, x, 2).subs(x, 1) > 0 and sp.diff(gm, x, 2).subs(x, R(9, 2)) < 0
   and gm.subs(x, R(26, 10)) < gm.subs(x, R(27, 10)) < gm.subs(x, R(28, 10)))
ok("ex7(1): endpoint x=0 is a maximum", gm.subs(x, 0) == 0 and gm.subs(x, R(1, 10)) < 0)
A, B = sp.symbols("A B", positive=True)
sol = sp.solve([sp.Eq(-A + S, 0), sp.Eq(0 + B, 3 * S)], [A, B], dict=True)[0]
ok("ex7(2): 5S", sol[A] == S and sol[B] == 3 * S and sp.simplify(sol[A] + S + sol[B]) == 5 * S)

# ---- practice A ----
ok("A1", same(acc(sp.Integer(40), 0, x), 40 * x) and 40 * 15 == 600)
stepA2 = sp.Piecewise((3, u <= 4), (-2, True))
ok("A2a", acc(stepA2, 0, 4) == 12 and acc(stepA2, 0, 10) == 0)
ok("A2b", sp.solve(sp.Eq(12 - 2 * (x - 4), 6), x) == [7] and acc(stepA2, 0, 7) == 6)
ok("A3", same(acc(3 * u, 0, x), R(3, 2) * x**2) and acc(3 * u, 0, 4) == 24)
loA5, hiA5 = sums(x**2, 0, 2, 4)
ok("A5", loA5 == R(7, 4) and hiA5 == R(15, 4))

# ---- practice B ----
fb1 = 4 - u
ok("B1a", same((4 + (4 - x)) * x / 2, 4 * x - x**2 / 2) and same(acc(fb1, 0, x), 4 * x - x**2 / 2))
ok("B1b", acc(fb1, 0, 4) == 8 and acc(fb1, 4, 6) == -2 and acc(fb1, 0, 6) == 6)
ok("B1c", (4 * x - x**2 / 2).subs(x, 6) == 6)
stepB2 = sp.Piecewise((20, u <= 6), (-10, True))
ok("B2a", 50 + acc(stepB2, 0, 6) == 170)
ok("B2b", 50 + acc(stepB2, 0, 15) == 80)
ok("B2c", sp.solve(sp.Eq(170 - 10 * (x - 6), 100), x) == [13] and 50 + acc(stepB2, 0, 13) == 100)
lo6, hi6 = sums(x**2, 1, 2, 6)
ok("B3a", lo6 == R(451, 216) and hi6 == R(559, 216) and 36 + 49 + 64 + 81 + 100 + 121 == 451 and 49 + 64 + 81 + 100 + 121 + 144 == 559)
lo30, hi30 = sums(x**2, 1, 2, 30)
ok("B3b", hi30 - lo30 == R(1, 10))
ok("B4a", 4 - 7 == -3)

# ---- practice C ----
fc1 = pw([(0, -3), (3, 3), (5, 3), (8, -3)])
ok("C1: zeros of f", fc1.subs(u, R(3, 2)) == 0 and fc1.subs(u, R(13, 2)) == 0)
ok("C1a", [acc(fc1, 0, t) for t in (R(3, 2), 3, 5, R(13, 2), 8)] == [R(-9, 4), 0, 6, R(33, 4), 6])
ok("C1b: sign changes", fc1.subs(u, 1) < 0 < fc1.subs(u, 2) and fc1.subs(u, 6) > 0 > fc1.subs(u, 7))
ok("C1c: F0 stays positive after 3", all(acc(fc1, 0, R(t, 4)) > 0 for t in range(13, 33)) and all(acc(fc1, 0, R(t, 4)) < 0 for t in range(1, 12)))
ok("C1d", acc(fc1, 3, 8) == 6)
v = 12 - 3 * u
ok("C2a", acc(v, 0, 4) == 24 and acc(v, 0, 6) == 18 and v.subs(u, 4) == 0 and v.subs(u, 6) == -6)
ok("C2b", acc(v, 0, 4) - acc(v, 4, 6) == 30)
F0 = 12 * x - R(3, 2) * x**2
ok("C2c: formula", same(acc(v, 0, x), F0) and F0.subs(x, 4) == 24 and F0.subs(x, 6) == 18)
ok("C2c: 18 m", sorted(sp.solve(sp.Eq(F0, 18), x)) == [2, 6])
ok("C3b", 4 - 7 == -3)
ok("C3c", sp.solve(sp.Eq(-3 + k, 4), k) == [7])
ok("C3d: g values 0,4,-3,4 give two sign changes", [0 < 4, 4 > 0 > -3, -3 < 0 < 4] == [True, True, True])

# ---- self-check ----
ok("q4", same(acc(sp.Integer(5), 0, x), 5 * x))
ok("q5", 10 - 4 == 6 and 10 + 4 == 14)

print(f"\n{count} checks passed")
