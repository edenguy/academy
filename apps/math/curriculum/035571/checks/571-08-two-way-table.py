"""Checks for lesson 08 (571-08-two-way-table.md). Run: python3 -I 571-08-two-way-table.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


R = sp.Rational
p, k, x, t = sp.symbols("p k x t")


def table(pa, pb, pab):
    """2x2 table from P(A), P(B), P(A∩B): rows A, not A; columns B, not B."""
    return [[pab, pa - pab], [pb - pab, 1 - pa - pb + pab]]


def rng(ineqs):
    """Solution set of a list of inequalities in p."""
    return sp.reduce_inequalities(ineqs, p).as_set()


def consistent(tb):
    return sp.simplify(sum(tb[0]) + sum(tb[1]) - 1) == 0


# ---------- Explanation part 5 ----------
ok("T5 boys who play", R(4, 10) * R(3, 10) == R(12, 100))

# ---------- Example 1 ----------
tb = table(R(60, 100), R(45, 100), R(25, 100))
ok("E1 table", tb == [[R(25, 100), R(35, 100)], [R(20, 100), R(20, 100)]] and consistent(tb))
ok("E1 margins", (1 - R(60, 100), 1 - R(45, 100)) == (R(4, 10), R(55, 100)))
ok("E1.3 union", 1 - tb[1][1] == R(8, 10) == tb[0][0] + tb[0][1] + tb[1][0])

# ---------- Example 2 (counts) ----------
ad_s, ad, sat, tot = 50, 80, 90, 200
yo = tot - ad
ok("E2 cells", (ad - ad_s, sat - ad_s, yo - (sat - ad_s), tot - sat) == (30, 40, 80, 110) and yo == 120)
ok("E2.1", R(80, 200) == R(2, 5))
ok("E2.2", R(50 + 30 + 40, 200) == R(3, 5))

# ---------- Example 3 ----------
a_d, b_d = R(1, 10) * R(4, 10), R(5, 100) * R(6, 10)
ok("E3 cells", (a_d, b_d) == (R(4, 100), R(3, 100)))
ok("E3 defective", a_d + b_d == R(7, 100))
ok("E3 good cells", (R(4, 10) - a_d, R(6, 10) - b_d, 1 - R(7, 100)) == (R(36, 100), R(57, 100), R(93, 100)))

# ---------- Example 4 (parameter) ----------
cells = [p, 3 * p, 2 * p, 1 - 6 * p]
ok("E4 sum", sp.simplify(sum(cells) - 1) == 0)
ok("E4 margins", (sp.expand(p + 3 * p), sp.expand(2 * p + 1 - 6 * p), sp.expand(p + 2 * p), sp.expand(3 * p + 1 - 6 * p))
   == (4 * p, 1 - 4 * p, 3 * p, 1 - 3 * p))
ok("E4.2 range", rng([p > 0, 1 - 6 * p > 0]) == sp.Interval.open(0, R(1, 6)))
s = sp.solve(sp.Eq(1 - 4 * p, R(6, 10)), p)
ok("E4.3 p", s == [R(1, 10)] and 0 < s[0] < R(1, 6))
ok("E4.3 yes", 3 * s[0] == R(3, 10))

# ---------- Example 5 (Bagrut, winter 2024 Q3 a-b) ----------
young_sup = k - (1 - p)
ok("E5a cell", sp.expand(young_sup) == k + p - 1)
ok("E5a table", sp.simplify(young_sup + (1 - k) - p) == 0)
s = sp.solve([sp.Eq(young_sup, p / 2), sp.Eq(young_sup, R(3, 7) * k)], [p, k], dict=True)
ok("E5b p,k", s == [{p: R(3, 5), k: R(7, 10)}])
ok("E5b check", young_sup.subs(s[0]) == R(3, 10) == R(3, 5) / 2 == R(3, 7) * R(7, 10))

# ---------- Example 6 (2x3) ----------
passed = [R(24, 100), R(27, 100), R(20, 100)]
cls = [R(30, 100), R(45, 100), R(25, 100)]
failed = [c - q for c, q in zip(cls, passed)]
ok("E6 failed", failed == [R(6, 100), R(18, 100), R(5, 100)])
ok("E6.1", sum(passed) == R(71, 100) and sum(failed) == R(29, 100) and sum(cls) == 1)
ok("E6.2", cls[1] + sum(failed) - failed[1] == R(56, 100))

# ---------- Practice A ----------
tb = table(R(4, 10), R(7, 10), R(3, 10))
ok("A1", tb == [[R(3, 10), R(1, 10)], [R(4, 10), R(2, 10)]] and consistent(tb))
ok("A2 cells", (30 - 7, 12 - 7, 20 - 5, 50 - 12) == (23, 5, 15, 38))
ok("A2.1", R(15, 50) == R(3, 10))
ok("A2.2", R(7 + 23 + 5, 50) == R(7, 10))
nab = R(5, 10) - R(15, 100)
ok("A3", nab == R(35, 100) and R(6, 10) - nab == R(25, 100))
ok("A3 table", table(R(5, 10), R(6, 10), R(25, 100)) == [[R(25, 100), R(25, 100)], [R(35, 100), R(15, 100)]])
ok("A4 fourth", 1 - R(2, 10) - R(3, 10) - R(4, 10) == R(1, 10))
ok("A4 margins", (R(2, 10) + R(3, 10), R(2, 10) + R(4, 10), R(3, 10) + R(4, 10)) == (R(5, 10), R(6, 10), R(7, 10)))

# ---------- Practice B ----------
mb, nb = R(8, 10) * R(3, 10), R(4, 10) * R(7, 10)
ok("B1 cells", (mb, nb, R(3, 10) - mb, R(7, 10) - nb) == (R(24, 100), R(28, 100), R(6, 100), R(42, 100)))
ok("B1.1", mb + nb == R(52, 100))
ok("B1.2", 1 - R(42, 100) == R(58, 100) == R(3, 10) + R(52, 100) - mb)
cb = R(2, 10) * R(7, 10)
ok("B2 cells", (cb, R(7, 10) - cb, R(35, 100) - cb, R(3, 10) - (R(35, 100) - cb)) == (R(14, 100), R(56, 100), R(21, 100), R(9, 100)))
ok("B2.2", R(21, 100) / R(3, 10) == R(7, 10))
s = sp.solve(sp.Eq(p + 2 * p + (p + R(1, 10)) + R(3, 10), 1), p)
ok("B3 p", s == [R(15, 100)])
ok("B3 P(A),P(B)", (3 * s[0], 2 * s[0] + R(1, 10)) == (R(45, 100), R(4, 10)))
ok("B4 cells", (70 - 20 - 40, 50 - 25 - 5, 20 + 25, 40 + 5, 10 + 20) == (10, 20, 45, 45, 30))
ok("B4.1", R(20, 120) == R(1, 6))
ok("B4.2", R(45 + 70 - 20, 120) == R(19, 24))
# B5: Bagrut winter 2025 Q1b(1)
both = 4 * p
sec = sp.solve(sp.Eq(R(8, 9) * x, both), x)[0]
ok("B5 second", sec == R(9, 2) * p)
ok("B5 only second", sec - both == p / 2)
ok("B5 at least one", sp.simplify(both + p + (sec - both) - R(11, 2) * p) == 0)
ok("B5 table", sp.simplify((1 - 5 * p) - p / 2 - (1 - R(11, 2) * p)) == 0)

# ---------- Practice C ----------
# C1: Bagrut summer B 2022 Q3 c
ok("C1 mixed number", 2 + R(2, 3) == R(8, 3) and R(8, 3) * 3 * p == 8 * p)
ok("C1(1)", sp.expand(1 - p - 3 * p - 8 * p) == 1 - 12 * p)
ok("C1 margins", (sp.expand(p + 1 - 12 * p), 3 * p + 8 * p, p + 3 * p, sp.expand(1 - 12 * p + 8 * p)) == (1 - 11 * p, 11 * p, 4 * p, 1 - 4 * p))
ok("C1(2) range", rng([p > 0, 1 - 12 * p > 0]) == sp.Interval.open(0, R(1, 12)))
# C2: Bagrut summer B 2023 Q3 a-b
ontime = sp.solve(sp.Eq(R(5, 9) * t, R(3, 4) * p), t)[0]
ok("C2a on time", ontime == R(27, 20) * p)
ta_on = ontime - R(3, 4) * p
ok("C2a answer", ta_on == R(3, 5) * p)
ta_late = R(3, 2) * ta_on
ok("C2b late", ta_late == R(9, 10) * p)
s = sp.solve(sp.Eq(ta_on + ta_late, 1 - p), p)
ok("C2b p", s == [R(2, 5)])
ok("C2b percent", ontime.subs(p, s[0]) == R(54, 100))
# C3
cells = [4 * p, 1 - 6 * p, p, p]
ok("C3 sum", sp.simplify(sum(cells) - 1) == 0)
ok("C3.1", sp.expand(1 - 6 * p + p) == 1 - 5 * p)
ok("C3.2", rng([p > 0, 1 - 6 * p > 0]) == sp.Interval.open(0, R(1, 6)))
s = sp.solve(sp.Eq(1 - 2 * p, R(8, 10)), p)
ok("C3.3", s == [R(1, 10)])
ok("C3.4", 1 - s[0] == R(9, 10) == (4 * p + 1 - 6 * p + p).subs(p, s[0]))

# ---------- Self-check ----------
ok("Q1", R(5, 10) - R(2, 10) == R(3, 10))
ok("Q2", table(R(3, 10), R(4, 10), R(1, 10))[1][1] == R(4, 10))
ok("Q3", R(3, 10) * R(2, 10) == R(6, 100))
ok("Q4", sp.solve(sp.Eq(6 * p + R(4, 10), 1), p) == [R(1, 10)])
ok("Q5", rng([p > 0, 1 - 5 * p > 0]) == sp.Interval.open(0, R(1, 5)))
ok("Q6", R(10, 40) == R(1, 4))

print(f"\n{count} checks passed")
