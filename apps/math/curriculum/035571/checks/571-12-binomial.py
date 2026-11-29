"""Checks for lesson 12 (571-12-binomial.md). Run: python3 -I 571-12-binomial.py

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
C = sp.binomial


def bern(n, k, p):
    return C(n, k) * p**k * (1 - p) ** (n - k)


def brute(n, p, event):
    """Sum the probabilities of all success/failure paths that satisfy event."""
    total = sp.Integer(0)
    for w in product((1, 0), repeat=n):
        if event(w):
            total += p ** sum(w) * (1 - p) ** (n - sum(w))
    return total


# ---------- Explanation ----------
p = sp.symbols("p")
ok("T2 three paths", sp.expand(brute(3, p, lambda w: sum(w) == 2) - 3 * p**2 * (1 - p)) == 0)
ok("T3 factorial", sp.factorial(4) == 24 and sp.factorial(0) == 1)
ok("T3 C(4,2)", C(4, 2) == 6 == R(24, 2 * 2)
   and len([w for w in product((1, 0), repeat=4) if sum(w) == 2]) == 6)
ok("T3 properties", all(C(n, 0) == 1 and C(n, n) == 1 and C(n, 1) == n for n in range(1, 9)))
ok("T3 symmetry", all(C(n, k) == C(n, n - k) for n in range(1, 9) for k in range(n + 1)))
ok("T4 formula vs paths", all(
    sp.expand(bern(n, k, p) - brute(n, p, lambda w: sum(w) == k)) == 0
    for n in range(1, 6) for k in range(n + 1)))
ok("T5 at least one", sp.expand(1 - bern(5, 0, p) - (1 - (1 - p) ** 5)) == 0)
ok("T5 at most 4 of 5", sp.expand(sum(bern(5, k, p) for k in range(5)) - (1 - p**5)) == 0)

# ---------- Examples ----------
ok("E1", bern(4, 2, R(1, 2)) == R(3, 8) == R(6, 16))
ok("E2 coefficient", C(5, 2) == 10 == R(120, 2 * 6))
ok("E2", bern(5, 2, R(1, 6)) == R(625, 3888) == 10 * R(125, 7776))
ok("E3 parts", bern(4, 3, R(8, 10)) == R(4096, 10000) and bern(4, 4, R(8, 10)) == R(4096, 10000))
ok("E3 terms", 4 * R(512, 1000) * R(2, 10) == R(4096, 10000))
ok("E3", bern(4, 3, R(8, 10)) + bern(4, 4, R(8, 10)) == R(8192, 10000))
ok("E4.1", 1 - R(7, 10) ** 5 == R(83193, 100000) and R(7, 10) ** 5 == R(16807, 100000))
ok("E4.2 table", R(7, 10) ** 6 == R(117649, 10**6) and R(7, 10) ** 7 == R(823543, 10**7))
ok("E4.2 n", min(n for n in range(1, 50) if 1 - R(7, 10) ** n > R(9, 10)) == 7)

# Example 5: summer 2024 A, Q3 a-b
solP = sp.real_roots(sp.Eq(1 - p**5, R(83193, 100000)).lhs - R(83193, 100000))
ok("E5a", solP == [R(7, 10)] and 1 - R(83193, 100000) == R(16807, 100000))
ok("E5a at most 4", sum(bern(5, k, R(7, 10)) for k in range(5)) == R(83193, 100000))
ok("E5b", bern(5, 3, R(7, 10)) == R(3087, 10000) == 10 * R(343, 1000) * R(9, 100))

third = R(1, 3)
ok("E6.1", bern(5, 2, third) == R(80, 243))
first_two = brute(5, third, lambda w: w == (1, 1, 0, 0, 0))
ok("E6.2", first_two == R(8, 243))
ok("E6.3", first_two / bern(5, 2, third) == R(1, 10))

# ---------- Practice A ----------
ok("A1", (C(5, 2), C(6, 3), C(7, 0), C(8, 7)) == (10, 20, 1, 8))
ok("A2", bern(5, 3, R(1, 2)) == R(5, 16) == R(10, 32))
ok("A3", bern(3, 1, R(2, 10)) == R(384, 1000) == 3 * R(2, 10) * R(64, 100))
ok("A4", R(9, 10) ** 4 == R(6561, 10000) and R(1, 10) ** 4 == R(1, 10000))
ok("A5", bern(6, 3, R(1, 2)) == R(5, 16) == R(20, 64))

# ---------- Practice B ----------
q = R(4, 10)
ok("B1 parts", bern(5, 0, q) == R(7776, 100000) and bern(5, 1, q) == R(2592, 10000)
   and R(6, 10) ** 4 == R(1296, 10000))
ok("B1", bern(5, 0, q) + bern(5, 1, q) == R(33696, 100000))
ok("B2.1", 1 - R(5, 6) ** 4 == R(671, 1296) and R(5, 6) ** 4 == R(625, 1296))
ok("B2.2", bern(4, 2, R(1, 6)) == R(25, 216) == 6 * R(25, 1296))
ok("B3", bern(3, 2, R(3, 11)) == R(216, 1331) == 3 * R(9, 121) * R(8, 11))
v = R(8, 10)
ok("B4 powers", v**5 == R(32768, 100000) and (1 - v) ** 5 == R(32, 100000))
ok("B4", 1 - v**5 - (1 - v) ** 5 == R(672, 1000)
   == brute(5, v, lambda w: 0 < sum(w) < 5))
ok("B5.1", sp.real_roots(p**3 - R(64, 1000)) == [R(4, 10)])
ok("B5.2", bern(3, 2, R(4, 10)) == R(288, 1000))

# ---------- Practice C ----------
# C1: summer 2022 A, Q3 b-c (p lose = 1/6, win = 1/2)
lose = sp.symbols("lose", positive=True)
sol = sp.solve(sp.Eq(1 - (1 - 3 * lose) ** 2, R(9, 2) * lose), lose)
ok("C1 given p", sol == [R(1, 6)] and 3 * R(1, 6) == R(1, 2))
h = R(1, 2)
ok("C1b", sum(bern(5, k, h) for k in (3, 4, 5)) == R(1, 2) == R(10 + 5 + 1, 32))
ok("C1c", brute(5, h, lambda w: w[:3] == (1, 1, 1)) == R(1, 8))

# C2: summer 2025 A, Q3 a-b
P = sp.symbols("P")
solP = [s for s in sp.solve(sp.Eq(bern(3, 1, P), 2 * bern(3, 0, P)), P) if 0 < s < 1]
ok("C2a", solP == [R(2, 5)])
ok("C2a check", bern(3, 1, R(2, 5)) == 2 * bern(3, 0, R(2, 5)))
a4, b4 = R(2, 5) ** 4, R(3, 5) ** 4
ok("C2b parts", a4 == R(16, 625) and b4 == R(81, 625) and a4 + b4 == R(97, 625))
ok("C2b", a4 / (a4 + b4) == R(16, 97))

# C3
solp = [s for s in sp.solve(sp.Eq(bern(4, 3, p), 2 * bern(4, 4, p)), p) if 0 < s < 1]
ok("C3.1", solp == [R(2, 3)])
t = R(2, 3)
ok("C3.2 parts", bern(4, 3, t) == R(32, 81) and bern(4, 4, t) == R(16, 81))
ok("C3.2", bern(4, 3, t) + bern(4, 4, t) == R(16, 27) == R(48, 81))
ok("C3.3", bern(4, 4, t) / (bern(4, 3, t) + bern(4, 4, t)) == R(1, 3))

# ---------- Self-check ----------
ok("Q1", C(4, 2) == 6)
ok("Q2", bern(3, 1, R(1, 2)) == R(3, 8))
ok("Q3", bern(2, 1, R(1, 10)) == R(18, 100))
ok("Q4", 1 - R(1, 2) ** 10 == R(1023, 1024))
# Q5: without replacement the second-draw probability depends on the first draw
ok("Q5", R(1, 4) != R(2, 4))
ok("Q6", R(1, 2) ** 4 == R(625, 10000))

print(f"\n{count} checks passed")
