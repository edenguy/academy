"""Checks for lesson 10 (571-10-independent-events.md). Run: python3 -I 571-10-independent-events.py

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


def prob(event, omega):
    return R(len([w for w in omega if event(w)]), len(omega))


def cond(event, given, omega):
    g = [w for w in omega if given(w)]
    return R(len([w for w in g if event(w)]), len(g))


def indep(e1, e2, omega):
    return prob(lambda w: e1(w) and e2(w), omega) == prob(e1, omega) * prob(e2, omega)


die = list(range(1, 7))
two = list(product(die, die))
ev = lambda w: w % 2 == 0
le4 = lambda w: w <= 4
gt3 = lambda w: w > 3

# ---------- Explanation ----------
ok("T1 even given <=4", cond(ev, le4, die) == R(1, 2) == prob(ev, die))
ok("T1 even given >3", cond(ev, gt3, die) == R(2, 3))
a, b = sp.symbols("a b")
ok("T7 complement identity", sp.expand(a - a * b - a * (1 - b)) == 0)
ok("T7 union identity", sp.expand(a + b - a * b - (1 - (1 - a) * (1 - b))) == 0)

# ---------- Example 1 ----------
ok("E1.1 parts", prob(lambda w: ev(w) and le4(w), die) == R(1, 3) and prob(ev, die) * prob(le4, die) == R(1, 3))
ok("E1.1 independent", indep(ev, le4, die))
ok("E1.2 parts", prob(lambda w: ev(w) and gt3(w), die) == R(1, 3) and prob(ev, die) * prob(gt3, die) == R(1, 4))
ok("E1.2 dependent", not indep(ev, gt3, die))

# ---------- Example 2 ----------
ok("E2 table", 32 + 48 == 80 and 48 + 72 == 120 and 32 + 48 == 80 and 48 + 72 == 120 and 80 + 120 == 200)
ok("E2 product", R(32, 200) == R(16, 100) == R(80, 200) * R(80, 200))
ok("E2 conditional vs margin", R(32, 80) == R(4, 10) == R(80, 200))
ok("E2 two conditionals", R(32, 80) == R(48, 120) == R(4, 10))

# ---------- Example 3 ----------
pA, pB = R(6, 10), R(5, 10)
ok("E3.1", pA * pB == R(3, 10))
ok("E3.2", pA + pB - pA * pB == R(8, 10))
ok("E3.3", 1 - R(8, 10) == R(2, 10) == (1 - pA) * (1 - pB))
ok("E3.4", pA * (1 - pB) + (1 - pA) * pB == R(5, 10))

# ---------- Example 4 ----------
sol = sp.solve(sp.Eq(R(7, 10), R(4, 10) + b - R(4, 10) * b), b)
ok("E4 b", sol == [R(1, 2)])
ok("E4 check", R(4, 10) + R(5, 10) - R(2, 10) == R(7, 10))

# ---------- Example 5: summer 2022 B, Q3 d-e ----------
p = sp.symbols("p")
ad_k, ad_n, yo_k = 3 * p, 3 * p * R(8, 3), p
yo_n = 1 - ad_k - ad_n - yo_k
ok("E5 table", ad_n == 8 * p and sp.expand(yo_n - (1 - 12 * p)) == 0 and ad_k + yo_k == 4 * p
   and ad_k + ad_n == 11 * p)
solp = sp.solve(sp.Eq(ad_n / (ad_n + yo_n), yo_n / (ad_n + yo_n)), p)
ok("E5d p", solp == [R(1, 20)])
pv = solp[0]
ok("E5e values", (4 * pv, 11 * pv, 3 * pv) == (R(1, 5), R(11, 20), R(3, 20)))
ok("E5e product", 4 * pv * 11 * pv == R(11, 100) and R(3, 20) == R(15, 100))
ok("E5e dependent", 4 * pv * 11 * pv != 3 * pv)
ok("E5e other reason", (3 * pv) / (11 * pv) == R(3, 11) and R(3, 11) != R(1, 5))

# ---------- Example 6 ----------
ok("E6.1", 1 - R(2, 10) * R(5, 10) == R(9, 10))
only1, only2 = R(8, 10) * R(5, 10), R(2, 10) * R(5, 10)
ok("E6.2 parts", (only1, only2, only1 + only2) == (R(4, 10), R(1, 10), R(5, 10)))
ok("E6.2", only1 / (only1 + only2) == R(4, 5))

# ---------- Practice A ----------
ok("A1", R(3, 10) * R(5, 10) == R(15, 100))
ok("A2", R(4, 10) * R(6, 10) == R(24, 100) and R(24, 100) != R(2, 10))
ok("A3 intersection", R(2, 10) * R(7, 10) == R(14, 100))
ok("A3 union", R(2, 10) + R(7, 10) - R(14, 100) == R(76, 100))
ok("A4", (R(6, 10) * R(3, 10)) / R(3, 10) == R(6, 10) and (R(6, 10) * R(3, 10)) / R(6, 10) == R(3, 10))
ok("A5", R(1, 2) * R(1, 6) == R(1, 12))

# ---------- Practice B ----------
red6 = lambda w: w[0] == 6
s7 = lambda w: sum(w) == 7
s8 = lambda w: sum(w) == 8
ok("B1 P(A)", prob(red6, two) == R(1, 6))
ok("B1.1 parts", prob(s7, two) == R(1, 6) and [w for w in two if red6(w) and s7(w)] == [(6, 1)])
ok("B1.1 independent", indep(red6, s7, two))
ok("B1.2 parts", prob(s8, two) == R(5, 36) and [w for w in two if red6(w) and s8(w)] == [(6, 2)]
   and R(1, 6) * R(5, 36) == R(5, 216))
ok("B1.2 dependent", not indep(red6, s8, two))
ok("B2 table", 18 + 42 == 60 and 12 + 28 == 40 and 18 + 12 == 30 and 42 + 28 == 70 and 60 + 40 == 100)
ok("B2", R(18, 60) == R(3, 10) == R(30, 100) and R(6, 10) * R(3, 10) == R(18, 100))
nb = R(3, 10) / R(5, 10)
ok("B3 P(B)", nb == R(6, 10) and 1 - nb == R(4, 10))
ok("B3 union", R(5, 10) + R(4, 10) - R(5, 10) * R(4, 10) == R(7, 10))
ok("B4.1", R(3, 10) + R(4, 10) == R(7, 10))
ok("B4.2", R(3, 10) + R(4, 10) - R(3, 10) * R(4, 10) == R(58, 100))
ok("B4.3", R(3, 10) * R(4, 10) == R(12, 100) and R(12, 100) != 0)
eq = sp.Eq(1 - (1 - 3 * p) ** 2, R(9, 2) * p)
ok("B5 expand", sp.expand(1 - (1 - 3 * p) ** 2) == 6 * p - 9 * p ** 2)
ok("B5 p", [s for s in sp.solve(eq, p) if s > 0] == [R(1, 6)])
ok("B5 check", 1 - (1 - R(1, 2)) ** 2 == R(3, 4) == R(9, 2) * R(1, 6))

# ---------- Practice C ----------
solb = sp.solve(sp.Eq(2 * b + b - 2 * b ** 2, R(72, 100)), b)
ok("C1 roots", sorted(solb) == [R(3, 10), R(12, 10)])
ok("C1 discriminant", sp.sqrt(9 - 4 * 2 * R(72, 100)) == R(18, 10))
ok("C1 check", R(6, 10) + R(3, 10) - R(18, 100) == R(72, 100))
x = sp.symbols("x")
sup = R(4, 10) * R(7, 10) + R(6, 10) * x
ok("C2.1", sp.expand(sup - (R(28, 100) + R(6, 10) * x)) == 0)
ok("C2.2", sp.solve(sp.Eq(R(4, 10) * R(7, 10), R(4, 10) * sup), x) == [R(7, 10)])
ok("C2.2 check", sup.subs(x, R(7, 10)) == R(7, 10))
ok("C2.3", sup.subs(x, R(1, 2)) == R(58, 100) and R(28, 100) / R(58, 100) == R(14, 29))
w1, w2, w3 = R(9, 10), R(8, 10), R(5, 10)
ok("C3.1", w1 * w2 * w3 == R(36, 100))
ok("C3.2", 1 - w1 * w2 * w3 == R(64, 100))
f = [(1 - w1) * w2 * w3, w1 * (1 - w2) * w3, w1 * w2 * (1 - w3)]
ok("C3.3 parts", f == [R(4, 100), R(9, 100), R(36, 100)])
ok("C3.3", sum(f) == R(49, 100))
ok("C3.4", f[2] / sum(f) == R(36, 49))

# ---------- Self-check ----------
ok("Q1", R(5, 10) * R(4, 10) == R(2, 10))
ok("Q2", R(5, 10) * R(2, 10) == R(1, 10) and R(1, 10) != R(15, 100))
ok("Q3", (R(3, 10) * R(1, 2)) / R(1, 2) == R(3, 10))
ok("Q4", R(3, 10) * R(4, 10) > 0)
ok("Q5", 1 - R(1, 10) * R(1, 10) == R(99, 100))
ok("Q6", R(40, 100) == R(60, 150) == R(4, 10))

print(f"\n{count} checks passed")
