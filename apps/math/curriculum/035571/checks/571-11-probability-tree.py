"""Checks for lesson 11 (571-11-probability-tree.md). Run: python3 -I 571-11-probability-tree.py

Every numeric answer in the lesson is recomputed here and asserted.
"""
from itertools import permutations, product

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


# ---------- Explanation ----------
ok("T3 branch after red", R(3 - 1, 5 - 1) == R(2, 4))

# ---------- Example 1: with replacement ----------
urn = ["r"] * 3 + ["b"] * 2
with_rep = list(product(urn, repeat=2))
paths = [R(3, 5) * R(3, 5), R(3, 5) * R(2, 5), R(2, 5) * R(3, 5), R(2, 5) * R(2, 5)]
ok("E1 paths", paths == [R(9, 25), R(6, 25), R(6, 25), R(4, 25)])
ok("E1 sum", sum(paths) == 1)
ok("E1.1", paths[0] + paths[3] == R(13, 25) == prob(lambda w: w[0] == w[1], with_rep))
ok("E1.2", 1 - paths[3] == R(21, 25) == prob(lambda w: "r" in w, with_rep))

# ---------- Example 2: without replacement ----------
no_rep = list(permutations(range(5), 2))
col = lambda i: urn[i]
paths = [R(3, 5) * R(2, 4), R(3, 5) * R(2, 4), R(2, 5) * R(3, 4), R(2, 5) * R(1, 4)]
ok("E2 paths", paths == [R(3, 10), R(3, 10), R(3, 10), R(1, 10)])
ok("E2 sum", sum(paths) == 1)
ok("E2.1", paths[1] + paths[2] == R(3, 5) == prob(lambda w: col(w[0]) != col(w[1]), no_rep))
ok("E2.2", paths[0] + paths[2] == R(3, 5) == prob(lambda w: col(w[1]) == "r", no_rep))

# ---------- Example 3: choose an urn ----------
paths = [R(1, 2) * R(2, 5), R(1, 2) * R(3, 5), R(1, 2) * R(4, 5), R(1, 2) * R(1, 5)]
ok("E3 paths", paths == [R(1, 5), R(3, 10), R(2, 5), R(1, 10)])
ok("E3.1", paths[0] + paths[2] == R(3, 5))
ok("E3.2", paths[0] / (paths[0] + paths[2]) == R(1, 3))

# ---------- Example 4: three stages, no replacement ----------
bulbs = ["g"] * 4 + ["d"] * 2
three = list(permutations(range(6), 3))
nd = lambda w: sum(1 for i in w if bulbs[i] == "d")
ok("E4.1", R(4, 6) * R(3, 5) * R(2, 4) == R(1, 5) == prob(lambda w: nd(w) == 0, three))
p3 = [R(2, 6) * R(4, 5) * R(3, 4), R(4, 6) * R(2, 5) * R(3, 4), R(4, 6) * R(3, 5) * R(2, 4)]
ok("E4.2 paths", p3 == [R(1, 5)] * 3)
ok("E4.2", sum(p3) == R(3, 5) == prob(lambda w: nd(w) == 1, three))
ok("E4.3", 1 - R(1, 5) - R(3, 5) == R(1, 5) == prob(lambda w: nd(w) == 2, three))


# ---------- Example 5: winter 2022 Q3a ----------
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


tree = dict(candy(3, 2, 3))
ok("E5 tree sums to 1", sum(tree.values()) == 1)
ok("E5 paths", (tree["TMM"], tree["MTM"], tree["MMT"]) == (R(3, 20), R(3, 25), R(12, 125)))
one = sum(pr for seq, pr in tree.items() if seq.count("T") == 1)
ok("E5 (1)", one == R(183, 500) and R(75 + 60 + 48, 500) == one)
ok("E5 (2)", tree["MTM"] / one == R(20, 61) == R(60, 183))

# ---------- Example 6: until success ----------
paths = [R(6, 10), R(4, 10) * R(6, 10), R(4, 10) ** 2 * R(6, 10), R(4, 10) ** 3]
ok("E6 paths", paths == [R(6, 10), R(24, 100), R(96, 1000), R(64, 1000)])
ok("E6 sum", sum(paths) == 1)
ok("E6.3", paths[0] + paths[1] == R(84, 100))

# ---------- Practice A ----------
coins = list(product("HT", repeat=2))
ok("A1", prob(lambda w: w.count("H") == 1, coins) == R(1, 2) and len(coins) == 4)
ok("A2 both red", R(4, 10) * R(4, 10) == R(4, 25))
ok("A2 different", R(4, 10) * R(6, 10) + R(6, 10) * R(4, 10) == R(12, 25))
ok("A3 both red", R(4, 10) * R(3, 9) == R(2, 15))
ok("A3 different", R(4, 10) * R(6, 9) + R(6, 10) * R(4, 9) == R(8, 15))
ok("A4 paths", R(3, 10) * R(6, 10) == R(18, 100) and R(7, 10) * R(2, 10) == R(14, 100))
ok("A4", R(18, 100) + R(14, 100) == R(32, 100))
ok("A5", 1 - R(25, 100) - R(35, 100) == R(4, 10))

# ---------- Practice B ----------
rain_late, dry_late = R(3, 10) * R(5, 10), R(7, 10) * R(1, 10)
ok("B1 paths", rain_late == R(15, 100) and dry_late == R(7, 100))
ok("B1.1", rain_late + dry_late == R(22, 100))
ok("B1.2", rain_late / (rain_late + dry_late) == R(15, 22))

kids = ["b"] * 5 + ["g"] * 3
pick3 = list(permutations(range(8), 3))
ng = lambda w: sum(1 for i in w if kids[i] == "g")
ok("B2.1", R(5, 8) * R(4, 7) * R(3, 6) == R(5, 28) == prob(lambda w: ng(w) == 0, pick3))
ok("B2.2 path", R(3, 8) * R(5, 7) * R(4, 6) == R(5, 28))
ok("B2.2", 3 * R(5, 28) == R(15, 28) == prob(lambda w: ng(w) == 1, pick3))
ok("B2.3", 1 - R(5, 28) == R(23, 28) == prob(lambda w: ng(w) >= 1, pick3))

ww, bw = R(2, 5) * R(2, 3), R(3, 5) * R(1, 3)
ok("B3 paths", ww == R(4, 15) and bw == R(3, 15))
ok("B3.1", ww + bw == R(7, 15))
ok("B3.2", ww / (ww + bw) == R(4, 7))

t1, t2, t3 = R(7, 10), R(3, 10) * R(5, 10), R(3, 10) * R(5, 10) * R(4, 10)
fail = R(3, 10) * R(5, 10) * R(6, 10)
ok("B4 paths", (t1, t2, t3, fail) == (R(7, 10), R(15, 100), R(6, 100), R(9, 100)))
ok("B4 sum", t1 + t2 + t3 + fail == 1)
ok("B4.1", t1 + t2 + t3 == R(91, 100))
ok("B4.2", t2 / (t1 + t2 + t3) == R(15, 91))

for n in range(1, 7):
    tr = dict(candy(3, 2, n))
    ok(f"B5 n={n}", 1 - tr["M" * n] == 1 - R(2, 5) ** n
       == sum(pr for seq, pr in tr.items() if "T" in seq))

# ---------- Practice C ----------
a, b = sp.symbols("a b", positive=True)
two_apples = R(3) / a * 6 / (b + 1)
ok("C1a", sp.simplify(two_apples - 18 / (a * (b + 1))) == 0)
apple_pear = R(3) / a * (b - 5) / (b + 1)
sol = sp.solve([sp.Eq(two_apples, R(9, 65)), sp.Eq(apple_pear, R(21, 130))], [a, b], dict=True)
ok("C1b", sol == [{a: 10, b: 12}])
ok("C1b product", 10 * (12 + 1) == 130 and 3 * (12 - 5) == 21)
ok("C1c", R(12 - 5, 12 + 1) == R(7, 13))
ok("C1 check", R(3, 10) * R(6, 13) == R(9, 65) and R(3, 10) * R(7, 13) == R(21, 130))

yy = R(1, 2) * R(15, 25) * R(14, 24)
rr_a = R(1, 2) * R(10, 25) * R(10, 25)
rr_b = R(1, 2) * 1 * 1
ok("C2a paths", (yy, rr_a, rr_b) == (R(7, 40), R(2, 25), R(1, 2)))
same = yy + rr_a + rr_b
ok("C2a same colour", same == R(151, 200) == R(35 + 16 + 100, 200))
ok("C2a", yy / same == R(35, 151))
red = R(1, 2) * R(10, 25) + R(1, 2)
ok("C2b red", red == R(7, 10) and 1 - red == R(3, 10))
ok("C2b", (1 - red) ** 5 * red == R(1701, 1000000))
k = sp.symbols("k")
solk = sp.solve(sp.Eq(R(1, 2) * (10 + k) / (25 + k) + R(1, 2), R(19, 24)), k)
ok("C2c ratio", 2 * R(19, 24) - 1 == R(7, 12))
ok("C2c k", solk == [11] and 11 > 10)

n = sp.symbols("n")
soln = [s for s in sp.solve(sp.Eq(R(4) / n * 3 / (n - 1), R(1, 6)), n) if s > 0]
ok("C3.1", soln == [9] and 9 * 8 == 72)
rb, br = R(4, 9) * R(5, 8), R(5, 9) * R(4, 8)
ok("C3.2", rb == R(5, 18) and br == R(5, 18) and rb + br == R(5, 9))
ok("C3.3", rb / (rb + br) == R(1, 2))

# ---------- Self-check ----------
ok("Q1", R(4, 10) * R(5, 10) == R(2, 10))
ok("Q2", 1 - R(3, 10) == R(7, 10))
ok("Q3", R(3, 5) * R(2, 4) == R(3, 10))
ok("Q4", R(3, 5) * R(3, 5) == R(9, 25))
pb = R(5, 10) * R(2, 10) + R(5, 10) * R(6, 10)
ok("Q5", pb == R(4, 10))
ok("Q6", R(5, 10) * R(2, 10) / pb == R(1, 4))

print(f"\n{count} checks passed")
