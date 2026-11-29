"""Checks for lesson 09 (571-09-conditional-probability.md). Run: python3 -I 571-09-conditional-probability.py

Every numeric answer in the lesson is recomputed here and asserted.
"""
from itertools import product

import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


R = sp.Rational


def cond(event, given, omega):
    g = [w for w in omega if given(w)]
    return R(len([w for w in g if event(w)]), len(g))


die = list(range(1, 7))
two = list(product(die, die))

# ---------- Explanation ----------
ok("T1 six given even", cond(lambda w: w == 6, lambda w: w % 2 == 0, die) == R(1, 3))
ok("T2 formula", R(1, 6) / R(1, 2) == R(1, 3))

# ---------- Example 1 ----------
ev = lambda w: w % 2 == 0
gt4 = lambda w: w > 4
ok("E1 A/B", cond(ev, gt4, die) == R(1, 2) == R(1, 6) / R(2, 6))
ok("E1 B/A", cond(gt4, ev, die) == R(1, 3) == R(1, 6) / R(3, 6))

# ---------- Example 2 ----------
ok("E2 table", 50 + 30 == 80 and 40 + 80 == 120 and 50 + 40 == 90 and 30 + 80 == 110 and 80 + 120 == 200)
ok("E2.1", R(50, 80) == R(5, 8))
ok("E2.2", R(50, 90) == R(5, 9))
ok("E2.3", R(80, 110) == R(8, 11))

# ---------- Example 3 ----------
pA, pB, pAB = R(5, 10), R(4, 10), R(1, 10)
ok("E3 A/B", pAB / pB == R(1, 4))
ok("E3 B/A", pAB / pA == R(1, 5))
ok("E3 notA/B", 1 - pAB / pB == R(3, 4))
ok("E3 A/notB", (pA - pAB) / (1 - pB) == R(2, 3))
ok("E3 sum not 1", R(1, 4) + R(2, 3) != 1)

# ---------- Example 4 ----------
a_def = R(4, 10) * R(1, 10)
b_def = R(6, 10) * R(5, 100)
ok("E4 cells", a_def == R(4, 100) and b_def == R(3, 100))
ok("E4 defective", a_def + b_def == R(7, 100))
ok("E4 answer", a_def / (a_def + b_def) == R(4, 7))

# ---------- Example 5: winter 2025 Q1b ----------
p, x = sp.symbols("p x", positive=True)
second = sp.solve(sp.Eq(R(8, 9) * x, 4 * p), x)[0]
ok("E5 second test", second == R(9, 2) * p)
ok("E5 only second", second - 4 * p == p / 2)
atleast = p + 4 * p + p / 2
ok("E5 (1)", sp.simplify(atleast - R(11, 2) * p) == 0)
ok("E5 (2)", sp.simplify(4 * p / atleast) == R(8, 11))

# ---------- Example 6 ----------
ok("E6.1 count", len([w for w in two if w[0] % 2 == 0]) == 18)
ok("E6.1", cond(lambda w: sum(w) == 8, lambda w: w[0] % 2 == 0, two) == R(1, 6))
ok("E6.2 count", len([w for w in two if sum(w) >= 10]) == 6)
ok("E6.2", cond(lambda w: 6 in w, lambda w: sum(w) >= 10, two) == R(5, 6))

# ---------- Practice A ----------
ok("A1", R(12, 100) / R(3, 10) == R(4, 10))
balls = list(range(1, 11))
pr = lambda w: sp.isprime(w)
od = lambda w: w % 2 == 1
ok("A2 sets", [w for w in balls if pr(w) and od(w)] == [3, 5, 7])
ok("A2 A/B", cond(pr, od, balls) == R(3, 5))
ok("A2 B/A", cond(od, pr, balls) == R(3, 4))
ok("A3 table", 7 + 23 == 30 and 5 + 15 == 20 and 7 + 5 == 12 and 23 + 15 == 38 and 30 + 20 == 50)
ok("A3.1", R(7, 30) == R(7, 30))
ok("A3.2", R(7, 12) == R(7, 12))
ok("A4 intersection", R(4, 10) * R(7, 10) == R(28, 100))
ok("A4 complement", 1 - R(7, 10) == R(3, 10))

# ---------- Practice B ----------
pA, pB, pU = R(7, 10), R(5, 10), R(9, 10)
pAB = pA + pB - pU
ok("B1 intersection", pAB == R(3, 10))
ok("B1 A/B", pAB / pB == R(6, 10))
ok("B1 B/A", pAB / pA == R(3, 7))
ok("B1 B/notA", (pB - pAB) / (1 - pA) == R(2, 3))
mb, nb = R(3, 10) * R(8, 10), R(7, 10) * R(4, 10)
ok("B2 table", (mb, R(3, 10) - mb, nb, R(7, 10) - nb) == (R(24, 100), R(6, 100), R(28, 100), R(42, 100)))
ok("B2 margins", mb + nb == R(52, 100) and 1 - (mb + nb) == R(48, 100))
ok("B2.1", mb / (mb + nb) == R(6, 13))
ok("B2.2", (R(7, 10) - nb) / (1 - (mb + nb)) == R(7, 8))
ok("B3.1 count", len([w for w in two if 4 in w]) == 11)
ok("B3.1", cond(lambda w: sum(w) == 7, lambda w: 4 in w, two) == R(2, 11))
ok("B3.2", cond(lambda w: w[0] % 2 == 0 and w[1] % 2 == 0, lambda w: sum(w) == 8, two) == R(3, 5))
ok("B4 intersection", R(3, 10) * R(4, 10) == R(12, 100))
ok("B4 P(B)", R(12, 100) / R(25, 100) == R(48, 100))
ok("B5 adults", 3 * p * R(8, 3) == 8 * p and sp.simplify(3 * p + 8 * p - 11 * p) == 0)
ok("B5 answer", sp.simplify(3 * p / (11 * p)) == R(3, 11))

# ---------- Practice C ----------
q = sp.symbols("q")
af, bf, ba = R(8, 10) * q, R(2, 10) * q, R(8, 10) * q
aa = 1 - af - bf - ba
ok("C1 table", sp.simplify(aa - (1 - R(18, 10) * q)) == 0 and sp.simplify(bf + ba - q) == 0
   and sp.simplify(af + aa - (1 - q)) == 0)
ok("C1a", sp.simplify(ba / (bf + ba)) == R(4, 5))
ok("C1b rhs", R(1, 5) + R(13, 35) == R(4, 7))
solq = sp.solve(sp.Eq(af / (1 - q), R(1, 5) + R(13, 35)), q)
ok("C1b p", solq == [R(5, 12)])
ok("C1b check", (R(8, 10) * R(5, 12)) / R(7, 12) == R(4, 7))
solx = sp.solve(sp.Eq(R(11, 12) * q, R(55, 100)), q)
ok("C2b share", solx == [R(6, 10)] and 1 - solx[0] == R(4, 10))
ok("C2c cell", R(2, 10) * R(4, 10) * 100 == 8)
ok("C2 table", (R(8, 10) * 40, R(1, 12) * 60, R(11, 12) * 60) == (32, 5, 55) and 32 + 5 == 37 and 8 + 55 == 63)
solc = sp.solve(sp.Eq(R(4, 10) * R(3, 2) * q + R(6, 10) * q, R(72, 100)), q)
ok("C3.1", solc == [R(6, 10)])
part_pass = R(4, 10) * R(3, 2) * solc[0]
ok("C3.2 cell", part_pass == R(36, 100))
ok("C3.2", part_pass / R(72, 100) == R(1, 2))
ok("C3.3", (R(4, 10) - part_pass) / (1 - R(72, 100)) == R(1, 7))

# ---------- Self-check ----------
ok("Q1", R(2, 10) / R(8, 10) == R(1, 4))
ok("Q2", cond(lambda w: w == 6, ev, die) == R(1, 3))
ok("Q3", R(50, 80) == R(5, 8) and R(50, 90) == R(5, 9))
ok("Q4", 1 - R(35, 100) == R(65, 100))
ok("Q5", 0 / R(1, 2) == 0)
ok("Q6", R(3, 10) / R(7, 10) == R(3, 7))

print(f"\n{count} checks passed")
