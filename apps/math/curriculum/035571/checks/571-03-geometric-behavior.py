"""Checks for lesson 03 (571-03-geometric-behavior.md). Run: python3 -I 571-03-geometric-behavior.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


n, q, a1, x = sp.symbols("n q a1 x")
R = sp.Rational


def geo(first, ratio, m):
    return [first * ratio**i for i in range(m)]


def A(i):
    return a1 * q ** (i - 1)


def kind(first, ratio, m=12):
    t = geo(sp.nsimplify(first), sp.nsimplify(ratio), m)
    if all(t[i + 1] > t[i] for i in range(m - 1)):
        return "up"
    if all(t[i + 1] < t[i] for i in range(m - 1)):
        return "down"
    if all(t[i + 1] == t[i] for i in range(m - 1)):
        return "const"
    return "neither"


def first_place(first, ratio, test, limit=200):
    """First n (1-based) whose term satisfies test."""
    for i in range(1, limit):
        if test(first * ratio ** (i - 1)):
            return i


# ---------- Explanation ----------
ok("explain: a_{n+1}-a_n = a_n(q-1)", all(sp.expand(A(i + 1) - A(i) - A(i) * (q - 1)) == 0 for i in range(1, 8)))
ok("explain: four cases", [kind(2, 3), kind(80, R(1, 2)), kind(-2, 3), kind(-80, R(1, 2))] == ["up", "down", "down", "up"])
ok("explain: q=1 constant, q<0 neither", kind(7, 1) == "const" and kind(5, -2) == "neither" and kind(-5, R(-1, 2)) == "neither")
t = geo(3, 2, 5)
ok("explain: differences of 3,6,12,24,48", [t[i + 1] - t[i] for i in range(4)] == [3, 6, 12, 24])
ok("explain: 3*2^(n-1)=96 -> n=6", first_place(3, 2, lambda v: v == 96) == 6)
ok("explain: power table of 2", [2**i for i in range(1, 11)] == [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024])
ok("explain: power table of 3", [3**i for i in range(1, 11)] == [3, 9, 27, 81, 243, 729, 2187, 6561, 19683, 59049])
ok("explain: growth factors", (1 + R(5, 100), 1 - R(20, 100)) == (R("1.05"), R("0.8")))
ok("explain: binary place values", geo(1, 2, 5) == [1, 2, 4, 8, 16])

# ---------- Solved examples ----------
ok("ex1", [kind(2, 3), kind(-2, 3), kind(-8, R(1, 2)), kind(5, R(-1, 2))] == ["up", "down", "up", "neither"])
ok("ex1: listed terms", geo(-8, R(1, 2), 3) == [-8, -4, -2] and geo(5, R(-1, 2), 3) == [5, R(-5, 2), R(5, 4)])

ok("ex2.1: 768 at n=9", R(768, 3) == 256 == 2**8 and first_place(3, 2, lambda v: v == 768) == 9)
ok("ex2.2: 1000 not a term", 1000 % 3 != 0 and 3 * 2**8 == 768 and 3 * 2**9 == 1536)

ok("ex3: first term > 10000 is a_8", first_place(5, 3, lambda v: v > 10000) == 8)
ok("ex3: a_7 = 3645, a_8 = 10935", (5 * 3**6, 5 * 3**7) == (3645, 10935) and (3**6, 3**7) == (729, 2187))

f = lambda t: 10000 * R("1.05") ** t
ok("ex4.1: 11576.25", f(3) == R("11576.25") and R("1.05") ** 3 == R("1.157625"))
ok("ex4.2: 4 years", R("1.05") ** 4 == R("1.21550625") and f(3) < 12000 < f(4) and round(float(f(4)), 2) == 12155.06)
ok("ex4: interest in year 1 and year 4", f(0) * R("0.05") == 500 and round(float(f(3) * R("0.05")), 2) == 578.81)

g = lambda t: 500 * R("0.8") ** t
ok("ex5.1: 256", g(3) == 256 and R("0.8") ** 3 == R("0.512"))
ok("ex5.2: 5 hours", R("0.8") ** 4 == R("0.4096") and R("0.8") ** 5 == R("0.32768") and g(4) == R("204.8") and g(5) == R("163.84") and g(5) < 200 < g(4))

# ex6: Bagrut summer 2022 B, Q2 b-c
ok("ex6: q^2 = 9", R(10935, 1215) == 9 and sorted(sp.solve(x**2 - 9, x)) == [-3, 3])
ok("ex6: q=-3 gives a negative a_{2k}", all(5 * (-3) ** (2 * k - 1) < 0 for k in range(1, 9)))
ks = [k for k in range(1, 30) if 5 * 3 ** (2 * k - 1) == 10935]
ok("ex6: k = 4", ks == [4] and 3**7 == 2187)
ok("ex6: a_6 = 1215, middle product", 5 * 3**5 == 1215 and (5 * 3**3) * (5 * 3**4) == 10935 * 5)
ok("ex6: increasing", kind(5, 3) == "up")

# ---------- Practice ----------
ok("A1", [kind(4, 2), kind(10, R("0.3")), kind(-1, 5), kind(-6, R(1, 3)), kind(3, -2)] == ["up", "down", "down", "up", "neither"])
ok("A1: listed terms", geo(10, R("0.3"), 3) == [10, 3, R("0.9")] and geo(-6, R(1, 3), 3) == [-6, -2, R(-2, 3)])
ok("A2: n=5", first_place(2, 5, lambda v: v == 1250) == 5 and 5**4 == 625)
ok("A3: n=7", first_place(81, R(1, 3), lambda v: v == R(1, 9)) == 7 and geo(81, R(1, 3), 7) == [81, 27, 9, 3, 1, R(1, 3), R(1, 9)])
ok("A4: 2420", 2000 * R("1.1") ** 2 == 2420)
ok("A5: 512 and 256", 2**9 == 512 and 2**8 == 256)

ok("B1: n=6", first_place(-4, -3, lambda v: v == 972) == 6 and (-3) ** 5 == -243 and R(972, -4) == -243)
ok("B2: n=11", first_place(1000, R(1, 2), lambda v: v < 1) == 11)
ok("B2: neighbours", round(float(R(1000, 512)), 2) == 1.95 and round(float(R(1000, 1024)), 2) == 0.98)
# B3: increasing with 0<q<1 forces negative terms
ok("B3: sample ratios", all(kind(-3, r) == "up" and kind(3, r) == "down" for r in (R(1, 10), R(1, 2), R(9, 10))))
# B4: decreasing with positive terms forces 0<q<1
ok("B4: sample ratios", kind(3, R(1, 2)) == "down" and kind(3, 2) == "up" and kind(3, R(-1, 2)) == "neither")
h = lambda t: 8000 * R("1.03") ** t
ok("B5.1: 8487.2", h(2) == R("8487.2"))
ok("B5.2: 4 years", R("1.03") ** 3 == R("1.092727") and R("1.03") ** 4 == R("1.12550881") and h(3) < 9000 < h(4))
ok("B5: neighbours", round(float(h(3)), 2) == 8741.82 and round(float(h(4)), 2) == 9004.07)
D = lambda i: A(i + 1) - A(i)
ok("B6: differences have ratio q", all(sp.cancel(D(i + 1) / D(i) - q) == 0 for i in range(1, 8)))

# C1: Bagrut summer 2024 A, Q2 b
for qv in (R(-1, 10), R(-1, 3), R(-9, 10)):
    Aq = lambda i: qv ** (i - 1)
    Bq = [Aq(i) * Aq(i + 2) for i in range(1, 12)]
    ev = [Aq(2 * i) for i in range(1, 12)]
    ok(f"C1 (q={qv}): I true, II false, III true",
       kind(1, qv) == "neither"
       and all(Bq[i + 1] < Bq[i] for i in range(10)) and Bq[0] == qv**2
       and all(ev[i + 1] > ev[i] for i in range(10)))

# C2: Bagrut summer 2026 A, Q2 a-c
C = lambda i: A(i) * (a1 * (2 * q) ** (i - 1))
ok("C2a: ratio 2q^2", all(sp.cancel(C(i + 1) / C(i) - 2 * q**2) == 0 for i in range(1, 8)))
ok("C2b: q = +-1/4", sorted(sp.solve(sp.Eq(C(2), R(1, 8) * a1**2), q)) == [R(-1, 4), R(1, 4)])
ok("C2c: a1 negative, both increasing", kind(-3, R(1, 4)) == "up" and kind(-3, R(1, 2)) == "up" and kind(3, R(1, 4)) == "down")
cs = [C(i).subs({a1: -3, q: R(1, 4)}) for i in range(1, 10)]
ok("C2c: c_n decreasing, ratio 1/8", cs[0] == 9 and all(cs[i + 1] == cs[i] / 8 for i in range(8)) and all(cs[i + 1] < cs[i] for i in range(8)))

ok("C3.1: q=3, a1=2", R(162, 18) == 9 and R(18, 9) == 2 and geo(2, 3, 5)[2] == 18 and geo(2, 3, 5)[4] == 162)
ok("C3.2: increasing", kind(2, 3) == "up")
ok("C3.3: n=9", first_place(2, 3, lambda v: v > 10000) == 9 and (2 * 3**7, 2 * 3**8) == (4374, 13122))

# ---------- Comprehension check ----------
ok("Q1", kind(-5, 2) == "down" and geo(-5, 2, 3) == [-5, -10, -20])
ok("Q2", kind(-3, 2) == "down" and kind(-3, R(1, 2)) == "up")
ok("Q3", kind(4, -3) == "neither" and kind(-4, R(-1, 3)) == "neither")
ok("Q4", first_place(2, 3, lambda v: v == 486) == 6)
ok("Q5", R("0.9") ** 3 == R("0.729"))
ok("Q6", first_place(1, 2, lambda v: v > 500) == 10 and (2**8, 2**9) == (256, 512))

print(f"\n{count} checks passed")
