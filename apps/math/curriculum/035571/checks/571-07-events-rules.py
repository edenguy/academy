"""Checks for lesson 07 (571-07-events-rules.md). Run: python3 -I 571-07-events-rules.py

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


die = list(range(1, 7))
two = list(product(die, die))

# ---------- Example 1: one die ----------
A = {2, 4, 6}
B = {5, 6}
ok("E1 A", {w for w in die if w % 2 == 0} == A and R(len(A), 6) == R(1, 2))
ok("E1 B", {w for w in die if w > 4} == B and R(len(B), 6) == R(1, 3))
ok("E1 A∩B", A & B == {6} and R(len(A & B), 6) == R(1, 6))
ok("E1 A∪B", A | B == {2, 4, 5, 6} and R(len(A | B), 6) == R(2, 3))
ok("E1 complement", set(die) - A == {1, 3, 5})
ok("E1 union rule", R(1, 2) + R(1, 3) - R(1, 6) == R(2, 3))

# ---------- Example 2: two dice ----------
ok("E2 count", len(two) == 36)
ok("E2.1 sum 8", prob(lambda w: sum(w) == 8, two) == R(5, 36))
ok("E2.1 pairs", sorted(w for w in two if sum(w) == 8) == [(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)])
ok("E2.2 sum>=11", prob(lambda w: sum(w) >= 11, two) == R(1, 12))
ok("E2.3 doubles", prob(lambda w: w[0] == w[1], two) == R(1, 6))

# ---------- Example 3: area ratio ----------
ok("E3 inside", R(8 * 5, 20 * 20) == R(1, 10))
ok("E3 outside", 1 - R(1, 10) == R(9, 10))

# ---------- Example 4: four regions ----------
pA, pB, pAB = R(6, 10), R(5, 10), R(3, 10)
union = pA + pB - pAB
ok("E4.1 union", union == R(8, 10))
ok("E4.2 neither", 1 - union == R(2, 10))
ok("E4.3 only A", pA - pAB == R(3, 10))
ok("E4.4 exactly one", (pA - pAB) + (pB - pAB) == R(5, 10))
ok("E4 regions sum", (pA - pAB) + pAB + (pB - pAB) + (1 - union) == 1)

# ---------- Example 5: multiples among 1..20 ----------
cards = list(range(1, 21))
A = {w for w in cards if w % 3 == 0}
B = {w for w in cards if w % 5 == 0}
ok("E5 sets", A == {3, 6, 9, 12, 15, 18} and B == {5, 10, 15, 20} and A & B == {15})
ok("E5 union", R(len(A | B), 20) == R(9, 20) == R(6, 20) + R(4, 20) - R(1, 20))
ok("E5 neither", 1 - R(len(A | B), 20) == R(11, 20))

# ---------- Example 6: relative frequency ----------
ok("E6 200", R(124, 200) == R(62, 100))
ok("E6 1000", R(630, 1000) == R(63, 100))

# ---------- Practice A ----------
balls = list(range(1, 11))
ok("A1.1 primes", [w for w in balls if sp.isprime(w)] == [2, 3, 5, 7] and R(4, 10) == R(2, 5))
ok("A1.2", prob(lambda w: w > 7, balls) == R(3, 10))
ok("A1.3", prob(lambda w: w <= 3, balls) == R(3, 10))
ok("A1.4", prob(lambda w: w < 11, balls) == 1)
ok("A1.5", prob(lambda w: w == 0, balls) == 0)
ok("A2", 1 - R(35, 100) == R(65, 100))
ok("A3 union", R(2, 10) + R(45, 100) == R(65, 100))
ok("A3 neither", 1 - R(65, 100) == R(35, 100))
ok("A4", R(7, 10) + R(4, 10) - R(25, 100) == R(85, 100))
ok("A5", R(3 * 3, 12 * 5) == R(3, 20))

# ---------- Practice B ----------
ok("B1.1 odd product", prob(lambda w: (w[0] * w[1]) % 2 == 1, two) == R(1, 4))
ok("B1.2 at least one six", prob(lambda w: 6 in w, two) == R(11, 36) == 1 - R(25, 36))
ok("B1.3 sum<=4", prob(lambda w: sum(w) <= 4, two) == R(1, 6))
inter = R(5, 10) + R(6, 10) - R(9, 10)
ok("B2 intersection", inter == R(2, 10))
ok("B2 only A", R(5, 10) - inter == R(3, 10))
ok("B2 neither", 1 - R(9, 10) == R(1, 10))
ok("B3.1 not disjoint", R(7, 10) + R(5, 10) == R(12, 10) and R(12, 10) > 1)
ok("B3.2 min intersection", R(12, 10) - 1 == R(2, 10))
nums = list(range(1, 31))
ev = lambda w: w % 2 == 0
th = lambda w: w % 3 == 0
ok("B4 counts", (len([w for w in nums if ev(w)]), len([w for w in nums if th(w)]),
                 [w for w in nums if ev(w) and th(w)]) == (15, 10, [6, 12, 18, 24, 30]))
ok("B4.1", prob(lambda w: ev(w) or th(w), nums) == R(2, 3))
ok("B4.2", prob(lambda w: not ev(w) and not th(w), nums) == R(1, 3))
ok("B4.3", prob(lambda w: th(w) and not ev(w), nums) == R(1, 6))
coins = list(product("HT", repeat=3))
ok("B5.1", len(coins) == 8)
ok("B5.2", prob(lambda w: w.count("H") == 2, coins) == R(3, 8))
ok("B5.3", prob(lambda w: "H" in w, coins) == R(7, 8))
fa = lambda w: w[0] == "H"
fb = lambda w: len(set(w)) == 1
ok("B5.4 parts", (prob(fa, coins), prob(fb, coins), prob(lambda w: fa(w) and fb(w), coins))
   == (R(4, 8), R(2, 8), R(1, 8)))
ok("B5.4 union", prob(lambda w: fa(w) or fb(w), coins) == R(5, 8))

# ---------- Practice C ----------
ok("C1", R(5, 10) - R(3, 10) == R(2, 10))
x = sp.symbols("x")
sol = sp.solve(sp.Eq(x + 2 * x - R(1, 10), R(8, 10)), x)
ok("C2.1 x", sol == [R(3, 10)])
ok("C2.2 only B", 2 * sol[0] - R(1, 10) == R(5, 10))
ok("C2.3 neither", 1 - R(8, 10) == R(2, 10))
ok("C2 regions", (sol[0] - R(1, 10)) + R(1, 10) + R(5, 10) + R(2, 10) == 1)
ok("C3 bounds", R(6, 10) + R(7, 10) - 1 == R(3, 10) and min(R(6, 10), R(7, 10)) == R(6, 10))

# ---------- Self-check ----------
ok("Q1", prob(lambda w: w <= 2, die) == R(1, 3))
ok("Q2", 1 - R(15, 100) == R(85, 100))
ok("Q3", {1, 2} & {5, 6} == set() and ({1, 2} | {5, 6}) != set(die))
ok("Q4", R(4, 10) + R(3, 10) - R(1, 10) == R(6, 10))
ok("Q5", prob(lambda w: sum(w) == 7, two) == R(1, 6))
ok("Q6", prob(lambda w: "H" in w, list(product("HT", repeat=4))) == R(15, 16))

print(f"\n{count} checks passed")
