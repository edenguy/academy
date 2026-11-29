"""Checks for lesson 02 (571-02-geometric-definition.md). Run: python3 -I 571-02-geometric-definition.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


n, q, a1, k, x = sp.symbols("n q a1 k x")
R = sp.Rational


def geo(first, ratio, m):
    return [first * ratio**i for i in range(m)]


def ratio_of(expr):
    """a_{n+1}/a_n simplified."""
    return sp.simplify(sp.powsimp(sp.expand_power_base(expr.subs(n, n + 1) / expr, force=True), force=True))


def A(i):
    """General term of a geometric sequence with first term a1 and ratio q."""
    return a1 * q ** (i - 1)


# ---------- Explanation ----------
ok("explain: 80,40,20,10 ratio 1/2", geo(80, R(1, 2), 4) == [80, 40, 20, 10])
ok("explain: 2,-6,18,-54 ratio -3", geo(2, -3, 4) == [2, -6, 18, -54])
ok("explain: 2,4,6 not geometric", R(4, 2) != R(6, 4))
ok("explain: a_n = a_m q^(n-m)", sp.simplify(A(7) - A(4) * q**3) == 0)
ok("explain: power examples", (R(2, 3) ** 3, R(2) ** -3, R(1, 3) ** -2) == (R(8, 27), R(1, 8), 9))
ok("explain: q^(n-1) q^n = q^(2n-1)", sp.simplify(q ** (n - 1) * q**n / q ** (2 * n - 1)) == 1)
ok("explain: (-2)^4, (-2)^5", ((-2) ** 4, (-2) ** 5) == (16, -32))
ok("explain: middle term", sp.simplify(A(5) ** 2 - A(4) * A(6)) == 0)

# ---------- Solved examples ----------
ok("ex1: a_8 = 384", geo(3, 2, 8)[7] == 384 and geo(3, 2, 3) == [3, 6, 12])

ok("ex2.1: q=2, a1=3", sp.real_roots(x**3 - R(96, 12)) == [2] and R(12, 2**2) == 3)
qs = sp.solve(x**2 - R(8, 18), x)
ok("ex2.2: q = +-2/3", sorted(qs) == [R(-2, 3), R(2, 3)])
ok("ex2.2: a1 = +-27", [18 / v for v in sorted(qs)] == [-27, 27])
ok("ex2.2: both sequences", geo(27, R(2, 3), 4) == [27, 18, 12, 8] and geo(-27, R(-2, 3), 4) == [-27, 18, -12, 8])

e = 5 * 3 ** (2 * n - 1)
ok("ex3.1: ratio 9, a1 = 15", ratio_of(e) == 9 and e.subs(n, 1) == 15)
b = n * 2**n
ok("ex3.2: 2, 8, 24 with ratios 4 and 3", [b.subs(n, i) for i in (1, 2, 3)] == [2, 8, 24])
ok("ex3.2: general ratio 2(n+1)/n", sp.simplify(b.subs(n, n + 1) / b - 2 * (n + 1) / n) == 0)

ok("ex4: 64 (1/2)^(n-1) = 2^(7-n)", all(64 * R(1, 2) ** (i - 1) == R(2) ** (7 - i) for i in range(1, 15)))
ok("ex4: a_10 = 1/8", 64 * R(1, 2) ** 9 == R(1, 8))

# ex5: Bagrut summer 2025 A, Q2 a
a2, a4 = sp.symbols("a2 a4")
sol = sp.solve([sp.Eq(a4, 4 * a2), sp.Eq(2 * a2 + 8, a4)], [a2, a4])
ok("ex5: a2 = 4, a4 = 16", sol == {a2: 4, a4: 16})
ok("ex5: a3 = +-8", sorted(4 * v for v in sp.solve(x**2 - 4, x)) == [-8, 8])
ok("ex5: a3^2 = a2 a4 = 64", 8**2 == 4 * 16)

# ex6: Bagrut winter 2023, Q2 a
B = lambda i: A(i) * q ** (i - 1)
ok("ex6: b_{n+1}/b_n = q^2", sp.simplify(B(n + 1) / B(n) - q**2) == 0)
ok("ex6: b_n = a1 (q^2)^(n-1)", all(sp.simplify(B(i) - a1 * (q**2) ** (i - 1)) == 0 for i in range(1, 7)))

# ---------- Practice ----------
ok("A1: q=3, a_6 = 486", geo(2, 3, 6)[5] == 486)
ok("A2: a_5 = 5", geo(80, R(1, 2), 5)[4] == 5)
ok("A3.1: ratios 1.5", R(6, 4) == R(9, 6) == sp.Rational("13.5") / 9 == R(3, 2))
ok("A3.2: not geometric", R(4, 2) != R(6, 4))
ok("A4", geo(-3, -2, 5) == [-3, 6, -12, 24, -48])
ok("A5.1-3", (R(2) ** -3, R(1, 3) ** -2, 5**0) == (R(1, 8), 9, 1))
ok("A5.4", sp.simplify(q ** (n + 2) / q ** (n - 1) - q**3) == 0)
ok("A5.5", sp.simplify(sp.powsimp((q ** (n - 1)) ** 2 * q / q ** (2 * n - 1), force=True).subs(q, 3)) == 1)

ok("B1: q=3, a1=2", sp.real_roots(x**3 - R(162, 6)) == [3] and R(6, 3) == 2 and geo(2, 3, 5)[4] == 162)
qs = sorted(sp.solve(x**2 - R(5, 20), x))
ok("B2: q = +-1/2, a1 = 80, a4 = +-10", qs == [R(-1, 2), R(1, 2)] and all(20 / v**2 == 80 for v in qs) and [20 * v for v in qs] == [-10, 10])
ok("B3: x = 6, ratio 2", sp.solve(sp.Eq((x + 6) ** 2, x * (x + 18)), x) == [6] and R(12, 6) == R(24, 12) == 2)
e = 3 ** (n + 1) / 2**n
ok("B4: ratio 3/2, a1 = 9/2", ratio_of(e) == R(3, 2) and e.subs(n, 1) == R(9, 2))

# B5: Bagrut summer 2022 B, Q2 d
ok("B5: 1/a_n has ratio 1/q", sp.simplify((1 / A(n + 1)) / (1 / A(n)) - 1 / q) == 0)
# B6: Bagrut summer 2024 A, Q2 a
Bn = lambda i: A(i) * A(i + 2)
ok("B6: ratio q^2", sp.simplify(Bn(n + 1) / Bn(n) - q**2) == 0)
ok("B6: with a1=1, b_n = q^(2n)", all(sp.simplify(Bn(i).subs(a1, 1) - q ** (2 * i)) == 0 for i in range(1, 7)))

# C1: Bagrut summer 2022 B, Q2 a
ok("C1: a1 a_{2n} = a_n a_{n+1}", sp.simplify(A(1) * A(2 * n) - A(n) * A(n + 1)) == 0)
ok("C1: both sides a1^2 q^(2n-1)", sp.simplify(A(n) * A(n + 1) - a1**2 * q ** (2 * n - 1)) == 0)
# C2: Bagrut winter 2025, Q2 b (ratio of A is 2)
Bk = lambda i: k**i / (a1 * 2 ** (i - 1))
ok("C2: ratio k/2", sp.simplify(Bk(n + 1) / Bk(n) - k / 2) == 0)
# C3: Bagrut summer 2026 B, Q2 b
Bs = lambda i: A(i) + A(i + 1) + A(i + 2)
ok("C3: b_n = a_n (1+q+q^2)", sp.simplify(Bs(n) - A(n) * (1 + q + q**2)) == 0)
ok("C3: ratio q", all(sp.cancel(Bs(i + 1) / Bs(i) - q) == 0 for i in range(1, 9)))
ok("C3: 1+q+q^2 has no real root", sp.discriminant(1 + q + q**2, q) < 0)

# ---------- Comprehension check ----------
ok("Q1", geo(5, 2, 4)[3] == 40)
ok("Q2", sorted(sp.solve(x**2 - R(3, 12), x)) == [R(-1, 2), R(1, 2)])
ok("Q3", ratio_of(4**n) == 4 and 4**1 == 4)
ok("Q4", sp.simplify(3 * A(n + 1) / (3 * A(n)) - q) == 0)
ok("Q5", [2**i + 1 for i in (1, 2, 3)] == [3, 5, 9] and R(5, 3) != R(9, 5))
ok("Q6", sp.simplify(a1 * q ** (n + 1) / (a1 * q ** (n - 2)) - q**3) == 0)

print(f"\n{count} checks passed")
