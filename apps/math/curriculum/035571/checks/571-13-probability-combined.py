"""Checks for lesson 13 (571-13-probability-combined.md). Run: python3 -I 571-13-probability-combined.py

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


def bern(n, k, p):
    return sp.binomial(n, k) * p**k * (1 - p) ** (n - k)


def brute(n, p, event):
    """Sum over all success/failure paths (1 = success) that satisfy event."""
    total = sp.Integer(0)
    for w in product((1, 0), repeat=n):
        if event(w):
            s = sum(w)
            total += p**s * (1 - p) ** (n - s)
    return total


def multi(n, probs, event):
    """Sum over all paths with several outcomes per trial; probs maps outcome -> probability."""
    total = sp.Integer(0)
    for w in product(probs, repeat=n):
        if event(w):
            pr = sp.Integer(1)
            for x in w:
                pr *= probs[x]
            total += pr
    return total


# ---------- Explanation ----------
ok("T3 conditional p", R(3, 10) / R(3, 5) == R(1, 2))
for n_, p_ in ((3, R(2, 5)), (6, R(1, 2))):
    ok(f"T4 formula n={n_}", 1 - p_**n_ - (1 - p_) ** n_
       == brute(n_, p_, lambda w: 0 < sum(w) < len(w)))
p5 = R(1, 3)
ok("T4 two of each", brute(5, p5, lambda w: sum(w) >= 2 and 5 - sum(w) >= 2)
   == bern(5, 2, p5) + bern(5, 3, p5))
p = R(3, 5)
ok("T5 fixed place", bern(4, 2, p) * p == brute(5, p, lambda w: sum(w) == 3 and w[-1] == 1))
p = R(1, 4)
ok("T7 until first success", (1 - p) ** 3 * p == brute(4, p, lambda w: w == (0, 0, 0, 1)))

# ---------- Example 1: summer 2023 A, Q3 c-d ----------
p = R(5, 12)
a_for, a_against, b_for, b_against = R(8, 10) * p, 1 - R(18, 10) * p, R(2, 10) * p, R(8, 10) * p
ok("E1 table", (a_for, a_against, b_for, b_against) == (R(1, 3), R(1, 4), R(1, 12), R(1, 3)))
ok("E1 margins", a_for + a_against == R(7, 12) and b_for + b_against == R(5, 12)
   and a_for + b_for == R(5, 12) and a_against + b_against == R(7, 12))
ok("E1 given data", a_for == b_against and a_for / (a_for + b_for) == R(8, 10))
ok("E1c", R(5, 12) + R(5, 12) - R(1, 12) == R(3, 4) == 1 - a_against)
q = b_for / (b_for + b_against)
ok("E1d p", q == R(1, 5))
ok("E1d terms", bern(5, 2, q) == R(640, 3125) and bern(5, 3, q) == R(160, 3125))
ok("E1d", bern(5, 2, q) + bern(5, 3, q) == R(32, 125)
   == brute(5, q, lambda w: sum(w) >= 2 and 5 - sum(w) >= 2))

# ---------- Example 2: winter 2024, Q3 c-d ----------
half = R(1, 2)
ok("E2c", 1 - 2 * half**6 == R(31, 32) == brute(6, half, lambda w: 0 < sum(w) < 6))
y = R(3, 5)
ok("E2d P4(2)", bern(4, 2, y) == R(216, 625))
ok("E2d", bern(4, 2, y) * y == R(648, 3125)
   == brute(5, y, lambda w: sum(w) == 3 and w[-1] == 1))

# ---------- Example 3: conditioning on the number of successes ----------
ok("E3.1 parts", bern(4, 2, half) == R(6, 16) and 1 - half**4 == R(15, 16))
ok("E3.1", bern(4, 2, half) / (1 - half**4) == R(2, 5)
   == brute(4, half, lambda w: sum(w) == 2) / brute(4, half, lambda w: sum(w) >= 1))
adj = lambda w: sum(w) == 2 and any(w[i] == 1 and w[i + 1] == 1 for i in range(3))
ok("E3.2 count", len([w for w in product((1, 0), repeat=4) if adj(w)]) == 3
   and sp.binomial(4, 2) == 6)
ok("E3.2", brute(4, half, adj) / bern(4, 2, half) == R(1, 2))

# ---------- Practice A ----------
p = R(4, 10)
ok("A1", 1 - p**3 - (1 - p) ** 3 == R(72, 100) == brute(3, p, lambda w: 0 < sum(w) < 3))
ok("A1 parts", p**3 == R(64, 1000) and (1 - p) ** 3 == R(216, 1000))
ok("A2 p", R(1, 10) / R(4, 10) == R(1, 4))
ok("A2", R(1, 4) ** 2 == R(1, 16))
ok("A3", bern(3, 1, half) * half == R(3, 16)
   == brute(4, half, lambda w: sum(w) == 2 and w[-1] == 1))
ok("A3 P3(1)", bern(3, 1, half) == R(3, 8))
ok("A4 condition", bern(3, 2, half) + bern(3, 3, half) == R(4, 8))
ok("A4", bern(3, 3, half) / R(4, 8) == R(1, 4))

# ---------- Practice B ----------
game = {"W": R(1, 2), "D": R(1, 3), "L": R(1, 6)}
ok("B1 data", sum(game.values()) == 1 and game["W"] == 3 * game["L"]
   and 1 - (1 - game["W"]) ** 2 == R(45, 10) * game["L"])
no_loss = multi(5, game, lambda w: "L" not in w)
ok("B1 (1)", no_loss == R(5, 6) ** 5 == R(3125, 7776))
ok("B1 (2) condition", 1 - no_loss == R(4651, 7776))
target = lambda w: w[:3] == ("W", "W", "W") and w[4] == "D" and "L" in w
ok("B1 (2) numerator", multi(5, game, target) == R(1, 2) ** 3 * R(1, 6) * R(1, 3) == R(1, 144))
ok("B1 (2)", multi(5, game, target) / (1 - no_loss) == R(54, 4651))


def candy(strawberry, mint, draws):
    """All paths: list of (sequence, probability). Strawberry is eaten, mint is returned."""
    if draws == 0:
        return [("", sp.Integer(1))]
    out = []
    total = strawberry + mint
    if strawberry:
        for seq, pr in candy(strawberry - 1, mint, draws - 1):
            out.append(("T" + seq, R(strawberry, total) * pr))
    for seq, pr in candy(strawberry, mint, draws - 1):
        out.append(("M" + seq, R(mint, total) * pr))
    return out


box = candy(3, 2, 3)
ok("B2 one box", dict(box)["TTT"] == R(1, 10) and dict(box)["MMM"] == R(8, 125))
both = sum(p1 * p2 for s1, p1 in box for s2, p2 in box
           if s1.count("T") + s2.count("T") == 3 and 0 in (s1.count("T"), s2.count("T")))
ok("B2", both == 2 * R(1, 10) * R(8, 125) == R(8, 625))

apple = R(3 + 5, 10 + 12)
ok("B3 p", apple == R(4, 11) and 1 - apple == R(7, 11))
ok("B3d terms", bern(6, 4, apple) == R(188160, 1771561) and bern(6, 0, apple) == R(117649, 1771561))
ansd = bern(6, 4, apple) + bern(6, 0, apple)
ok("B3d", ansd == R(305809, 1771561) == brute(6, apple, lambda w: sum(w) in (4, 0))
   and 11**6 == 1771561)
ok("B3d approx", round(float(ansd), 4) == 0.1726)
run4 = lambda w: sum(w) == 4 and any(all(w[i:i + 4]) for i in range(3))
ok("B3e count", len([w for w in product((1, 0), repeat=6) if run4(w)]) == 3
   and sp.binomial(6, 4) == 15)
ok("B3e", brute(6, apple, run4) / bern(6, 4, apple) == R(1, 5))

pp = R(2, 5)
haifa_late, ta_late = pp / 4, R(9, 25)
late = haifa_late + ta_late
ok("B4 late", haifa_late == R(1, 10) and late == R(23, 50))
h, t = haifa_late / late, ta_late / late
ok("B4 conditional", h == R(5, 23) and t == R(18, 23))
ok("B4c", t * h == R(90, 529))
ok("B4d terms", bern(6, 5, h) == R(337500, 148035889) and bern(6, 6, h) == R(15625, 148035889))
ans = 1 - bern(6, 5, h) - bern(6, 6, h)
ok("B4d", ans == 1 - R(353125, 148035889) == brute(6, h, lambda w: sum(w) <= 4)
   and 23**6 == 148035889)
ok("B4d approx", round(float(ans), 4) == 0.9976)

# ---------- Practice C ----------
P = R(7, 10)
ok("C1 data", 1 - P**5 == R(83193, 100000))
points = lambda w: sum(i + 1 for i, x in enumerate(w) if x)
ok("C1 max", points((1, 1, 1, 1, 1)) == 15)
ok("C1c parts", P**5 == R(16807, 100000) and (1 - P) * P**4 == R(7203, 100000))
ok("C1c", P**5 + (1 - P) * P**4 == R(2401, 10000) == brute(5, P, lambda w: points(w) >= 14))
six = [w for w in product((1, 0), repeat=5) if points(w) == 6]
ok("C1d sets", sorted(tuple(i + 1 for i, x in enumerate(w) if x) for w in six)
   == [(1, 2, 3), (1, 5), (2, 4)])
ok("C1d parts", P**2 * (1 - P) ** 3 == R(1323, 100000) and P**3 * (1 - P) ** 2 == R(3087, 100000))
ok("C1d", brute(5, P, lambda w: points(w) == 6) == R(5733, 100000))
ok("C1e", brute(5, P, lambda w: points(w) == 6 and sum(w) == 3) / bern(5, 3, P) == R(1, 10)
   and bern(5, 3, P) == R(3087, 10000) and sp.binomial(5, 3) == 10)

yv = sp.symbols("y")
soly = sp.solve(sp.Eq(R(15, 100) * yv + R(6, 10) * (1 - yv), R(4, 10)), yv)
ok("C2c", soly == [R(4, 9)])
ok("C2c column B", R(85, 100) * R(4, 9) + R(4, 10) * R(5, 9) == R(3, 5))
a_, b_ = R(15, 100), R(85, 100)
ok("C2d paths", a_**4 * b_ == R(4303125, 10**10) and b_**4 * a_ == R(783009375, 10**10))


def stops_at(w):
    """Index (1-based) of the call after which both parties have appeared, else None."""
    for i in range(1, len(w) + 1):
        if len(set(w[:i])) == 2:
            return i
    return None


ok("C2d", multi(5, {"A": a_, "B": b_}, lambda w: stops_at(w) == 5)
   == a_**4 * b_ + b_**4 * a_ == R(7873125, 10**8))
ok("C2d approx", round(float(R(7873125, 10**8)), 4) == 0.0787)

orange = sp.sqrt(R(4096, 10000))
ok("C3a", orange == R(64, 100) and 1 - orange == R(36, 100))
e = sp.symbols("e")
sole = sp.solve(sp.Eq(R(3, 5) * e + R(11, 15) * (1 - e), R(64, 100)), e)
ok("C3b", sole == [R(7, 10)])
ev = R(7, 10)
exp_lemon, non_lemon = R(2, 5) * ev, R(4, 15) * (1 - ev)
ok("C3b lemons", exp_lemon == R(28, 100) and non_lemon == R(8, 100)
   and exp_lemon + non_lemon == R(36, 100))
le = exp_lemon / R(36, 100)
ok("C3c p", le == R(7, 9))
ok("C3c", bern(2, 1, le) == R(28, 81))
ok("C3d parts", 1 - (1 - ev) ** 4 == R(9919, 10000)
   and 1 - (1 - ev) ** 4 - ev**4 == R(7518, 10000))
ansd = brute(4, ev, lambda w: 1 <= sum(w) <= 3) / brute(4, ev, lambda w: sum(w) >= 1)
ok("C3d", ansd == R(7518, 9919))
ok("C3d approx", round(float(ansd), 3) == 0.758)

# ---------- Self-check ----------
ok("Q3", 1 - 2 * half**3 == R(75, 100))
ok("Q4", bern(3, 1, half) * half == R(1875, 10000) and bern(3, 1, half) == R(375, 1000))
ok("Q5", brute(4, R(1, 3), lambda w: w == (1, 0, 0, 0)) / bern(4, 1, R(1, 3)) == R(1, 4))
ok("Q6", R(8, 10) ** 2 * R(2, 10) == R(128, 1000))

print(f"\n{count} checks passed")
