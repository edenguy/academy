"""Checks for lesson 29 (571-29-trig-graphs-equations.md). Run: python3 -I 571-29-trig-graphs-equations.py

Every value table, identity and equation in the lesson is recomputed here.
For each equation the full solution set on the stated interval is asserted,
and each general solution is checked against sympy's solution set.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


R = sp.Rational
pi, sqrt = sp.pi, sp.sqrt
x = sp.symbols("x", real=True)
K = range(-12, 13)


def in_interval(eq, lo, hi):
    """all solutions of eq = 0 in [lo, hi], as a sorted list"""
    sol = sp.solveset(eq, x, sp.Interval(lo, hi))
    assert isinstance(sol, sp.FiniteSet), sol
    return sorted(sol, key=lambda v: float(v))


def families_cover(eq, families, lo=-6 * sp.pi, hi=6 * sp.pi):
    """the listed families (functions of k) give exactly the solutions of eq = 0 in [lo, hi]"""
    mine = {sp.nsimplify(f(k)) for f in families for k in K if lo <= f(k) <= hi}
    return mine == set(in_interval(eq, lo, hi))


# --- explanation: tables ---
sin_tab = {0: 0, pi / 6: R(1, 2), pi / 2: 1, 5 * pi / 6: R(1, 2), pi: 0, 7 * pi / 6: -R(1, 2), 3 * pi / 2: -1, 11 * pi / 6: -R(1, 2), 2 * pi: 0}
cos_tab = {0: 1, pi / 3: R(1, 2), pi / 2: 0, 2 * pi / 3: -R(1, 2), pi: -1, 4 * pi / 3: -R(1, 2), 3 * pi / 2: 0, 5 * pi / 3: R(1, 2), 2 * pi: 1}
tan_tab = {-pi / 3: -sqrt(3), -pi / 4: -1, -pi / 6: -sqrt(3) / 3, 0: 0, pi / 6: sqrt(3) / 3, pi / 4: 1, pi / 3: sqrt(3)}
ok("sin table", all(sp.sin(a) == v for a, v in sin_tab.items()))
ok("cos table", all(sp.cos(a) == v for a, v in cos_tab.items()))
ok("tan table", all(sp.simplify(sp.tan(a) - v) == 0 for a, v in tan_tab.items()))
ok("zeros of sin", families_cover(sp.sin(x), [lambda k: pi * k]))
ok("zeros of cos", families_cover(sp.cos(x), [lambda k: pi / 2 + pi * k]))
ok("max of sin", families_cover(sp.sin(x) - 1, [lambda k: pi / 2 + 2 * pi * k]))
ok("min of sin", families_cover(sp.sin(x) + 1, [lambda k: 3 * pi / 2 + 2 * pi * k]))
ok("max of cos", families_cover(sp.cos(x) - 1, [lambda k: 2 * pi * k]))
ok("min of cos", families_cover(sp.cos(x) + 1, [lambda k: pi + 2 * pi * k]))
ok("zeros of tan", families_cover(sp.tan(x), [lambda k: pi * k]))
ok("periods", sp.simplify(sp.sin(x + 2 * pi) - sp.sin(x)) == 0 and sp.simplify(sp.cos(x + 2 * pi) - sp.cos(x)) == 0
   and sp.simplify(sp.tan(x + pi) - sp.tan(x)) == 0)

# --- identities ---
ids = {
    "sin^2+cos^2": sp.sin(x) ** 2 + sp.cos(x) ** 2 - 1,
    "sin(-x)": sp.sin(-x) + sp.sin(x),
    "cos(-x)": sp.cos(-x) - sp.cos(x),
    "sin(pi-x)": sp.sin(pi - x) - sp.sin(x),
    "cos(pi-x)": sp.cos(pi - x) + sp.cos(x),
    "sin(pi/2-x)": sp.sin(pi / 2 - x) - sp.cos(x),
    "cos(pi/2-x)": sp.cos(pi / 2 - x) - sp.sin(x),
    "tan": sp.tan(x) - sp.sin(x) / sp.cos(x),
}
for name, e in ids.items():
    ok(f"identity {name}", sp.simplify(e) == 0)
ok("sin x = cos x is not an identity", sp.sin(pi / 4) == sp.cos(pi / 4) and sp.sin(0) != sp.cos(0))

# --- general solutions of the three basic equations (spot values) ---
ok("sin x=a families", families_cover(sp.sin(x) - R(1, 2), [lambda k: pi / 6 + 2 * pi * k, lambda k: pi - pi / 6 + 2 * pi * k]))
ok("cos x=b families", families_cover(sp.cos(x) - R(1, 2), [lambda k: pi / 3 + 2 * pi * k, lambda k: -pi / 3 + 2 * pi * k]))
ok("tan x=c families", families_cover(sp.tan(x) - 1, [lambda k: pi / 4 + pi * k]))

# --- examples ---
ok("E1 zeros", in_interval(sp.cos(x), 0, 2 * pi) == [pi / 2, 3 * pi / 2])
ok("E1 sign", all(sp.cos(t) > 0 for t in [0, 1, R(3, 2), 5, 6, 2 * pi]) and all(sp.cos(t) <= 0 for t in [pi / 2, 2, 3, 4, 3 * pi / 2]))
ok("E2 general", families_cover(sp.sin(x) + sqrt(3) / 2, [lambda k: -pi / 3 + 2 * pi * k, lambda k: 4 * pi / 3 + 2 * pi * k]))
ok("E2 interval", in_interval(sp.sin(x) + sqrt(3) / 2, 0, 2 * pi) == [4 * pi / 3, 5 * pi / 3])
e3 = 2 * sp.cos(2 * x - pi / 3) - 1
ok("E3 general", families_cover(e3, [lambda k: pi / 3 + pi * k, lambda k: pi * k]))
ok("E3 interval", in_interval(e3, 0, pi) == [0, pi / 3, pi])
e4 = sp.tan(2 * x) + 1
ok("E4 general", families_cover(e4, [lambda k: -pi / 8 + pi * k / 2], -3 * pi, 3 * pi))
ok("E4 interval", in_interval(e4, 0, pi) == [3 * pi / 8, 7 * pi / 8])
ok("E5 (1) true", sp.simplify(sp.sin(pi / 2 - x) - sp.sin(pi / 2 + x)) == 0 and sp.simplify(sp.sin(pi / 2 + x) - sp.cos(x)) == 0)
ok("E5 (2) false", sp.simplify(sp.sin(x - pi / 2) + sp.cos(x)) == 0 and sp.sin(pi / 2 - 0) == 1 and sp.sin(0 - pi / 2) == -1)
ok("E6a", families_cover(sp.sin(x) - sqrt(3) * sp.cos(x), [lambda k: pi / 3 + pi * k]))
s = sp.symbols("s")
ok("E6b quadratic", set(sp.solve(2 * s**2 + 3 * s - 2, s)) == {R(1, 2), -2})
ok("E6b interval", in_interval(2 * sp.cos(x) ** 2 - 3 * sp.sin(x), 0, 2 * pi) == [pi / 6, 5 * pi / 6])

# --- practice ---
ok("A1", families_cover(sp.sin(x) - R(1, 2), [lambda k: pi / 6 + 2 * pi * k, lambda k: 5 * pi / 6 + 2 * pi * k]))
ok("A2", in_interval(sp.cos(x) + R(1, 2), 0, 2 * pi) == [2 * pi / 3, 4 * pi / 3])
ok("A3", in_interval(sp.tan(x) - sqrt(3), -pi, pi) == [-2 * pi / 3, pi / 3])
ok("A4", 1 - R(6, 10) ** 2 == R(64, 100) and R(6, 10) / -R(8, 10) == -R(3, 4))
ok("A5a", sp.simplify(sp.sin(pi - x) + sp.sin(-x)) == 0)
ok("A5b", sp.simplify(sp.cos(pi / 2 - x) * sp.sin(pi - x) + sp.cos(-x) * sp.cos(x) - 1) == 0)
b1 = 2 * sp.sin(3 * x) - sqrt(2)
ok("B1 general", families_cover(b1, [lambda k: pi / 12 + 2 * pi * k / 3, lambda k: pi / 4 + 2 * pi * k / 3], -3 * pi, 3 * pi))
ok("B1 interval", in_interval(b1, 0, pi) == [pi / 12, pi / 4, 3 * pi / 4, 11 * pi / 12])
b2 = 4 * sp.cos(x / 2 + pi / 6) + 2 * sqrt(3)
ok("B2 general", families_cover(b2, [lambda k: 4 * pi / 3 + 4 * pi * k, lambda k: -2 * pi + 4 * pi * k], -12 * pi, 12 * pi))
ok("B2 interval", in_interval(b2, 0, 4 * pi) == [4 * pi / 3, 2 * pi])
ok("B3", in_interval(sp.sin(x) - sp.cos(x), 0, 2 * pi) == [pi / 4, 5 * pi / 4])
ok("B4a", R(-5, 3) < -1)
ok("B4b", len(in_interval(sp.sin(x) - R(3, 10), 0, 3 * pi)) == 4)
ok("B5 quadratic", set(sp.solve(2 * s**2 - s - 1, s)) == {1, -R(1, 2)})
ok("B5 interval", in_interval(2 * sp.cos(x) ** 2 + sp.sin(x) - 1, 0, 2 * pi) == [pi / 2, 7 * pi / 6, 11 * pi / 6])
a = lambda n: sp.cos(pi * 2**n) / (5 * 2**n)
ok("C1 (1)", [a(1), a(2), a(3)] == [R(1, 10), R(1, 20), R(1, 40)])
ok("C1 (2)", all(sp.cos(pi * 2**n) == 1 and a(n + 1) / a(n) == R(1, 2) for n in range(1, 30)))
n = sp.symbols("n", integer=True, positive=True)
ok("C1 (3)", R(1, 10) / (1 - R(1, 2)) == R(1, 5) and sp.summation(1 / (5 * 2**n), (n, 1, sp.oo)) == R(1, 5))
c2 = 2 * sp.sin(2 * x + pi / 3) - sqrt(3)
ok("C2 general", families_cover(c2, [lambda k: pi * k, lambda k: pi / 6 + pi * k]))
ok("C2 interval", in_interval(c2, -pi, pi) == [-pi, -5 * pi / 6, 0, pi / 6, pi])
m = sp.symbols("m", real=True)
ok("C3a", sp.solve_univariate_inequality(-1 <= (m - 1) / 2, m, relational=False).intersect(
    sp.solve_univariate_inequality((m - 1) / 2 <= 1, m, relational=False)) == sp.Interval(-1, 3))
ok("C3b max", sp.maximum(5 - 3 * sp.cos(2 * x), x) == 8)
ok("C3b where", families_cover(sp.cos(2 * x) + 1, [lambda k: pi / 2 + pi * k]))

# --- self check ---
ok("Q2", in_interval(sp.cos(x), 0, 2 * pi) == [pi / 2, 3 * pi / 2])
ok("Q3", sp.cos(pi - 0) == -1 and sp.cos(0) == 1)
ok("Q4", families_cover(sp.tan(x) + 1, [lambda k: -pi / 4 + pi * k]))
ok("Q5", R(3, 2) > 1)
ok("Q6", 1 - R(5, 13) ** 2 == R(144, 169) and sqrt(R(144, 169)) == R(12, 13))

print(f"\n{count} checks passed")
