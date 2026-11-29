"""Checks for lesson 05 (571-05-infinite-geometric-sum.md). Run: python3 -I 571-05-infinite-geometric-sum.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


n, q, a1, x, k, r = sp.symbols("n q a1 x k r")
R = sp.Rational


def geo(first, ratio, m):
    return [first * ratio**i for i in range(m)]


def A(i):
    return a1 * q ** (i - 1)


def Sn(first, ratio, m):
    return sum(geo(sp.nsimplify(first), sp.nsimplify(ratio), m))


def conv_domain(expr, var):
    """Values of var for which -1 < expr < 1."""
    return sp.Intersection(sp.solveset(expr > -1, var, sp.S.Reals), sp.solveset(expr < 1, var, sp.S.Reals))


def Sinf(first, ratio):
    """Infinite sum by the formula-sheet formula; also checked against a long partial sum."""
    first, ratio = sp.nsimplify(first), sp.nsimplify(ratio)
    assert -1 < ratio < 1
    val = first / (1 - ratio)
    partial = lambda m: first * (1 - ratio**m) / (1 - ratio)
    assert sum(first * ratio**i for i in range(30)) == partial(30)
    assert abs(val - partial(3000)) < sp.Rational(1, 10**9)
    return val


# ---------- Explanation ----------
ok("explain: first n with 8/2^(n-1) < 0.01 is 11",
   [m for m in range(1, 40) if R(8, 2 ** (m - 1)) < R(1, 100)][0] == 11 and 2**9 == 512 and 2**10 == 1024)
ok("explain: a_11 ~ 0.0078", round(float(R(8, 1024)), 4) == 0.0078)
ok("explain: partial sums table",
   [Sn(8, R(1, 2), m) for m in (1, 2, 3, 4, 5, 6, 10)] == [8, 12, 14, 15, R("15.5"), R("15.75"), R("15.984375")])
ok("explain: distances table",
   [16 - Sn(8, R(1, 2), m) for m in (1, 2, 3, 4, 5, 6, 10)] == [8, 4, 2, 1, R("0.5"), R("0.25"), R("0.015625")])
ok("explain: S = 16", Sinf(8, R(1, 2)) == 16)
ok("explain: split of S_n",
   all(sp.cancel(a1 * (1 - q**m) / (1 - q) - (a1 / (1 - q) - a1 / (1 - q) * q**m)) == 0 for m in range(1, 9)))
ok("explain: S - S_n = a1 q^n/(1-q)",
   all(sp.cancel(a1 / (1 - q) - sum(A(i) for i in range(1, m + 1)) - a1 * q**m / (1 - q)) == 0 for m in range(1, 9)))
ok("explain: 16*(1/2)^n distance", all(16 - Sn(8, R(1, 2), m) == 16 * R(1, 2) ** m for m in range(1, 15)))
ok("explain: q = -1 partial sums jump", [sum(geo(a1, -1, m)) for m in range(1, 5)] == [a1, 0, a1, 0])
ok("explain: q = 1 partial sums", [sum(geo(a1, 1, m)) for m in range(1, 4)] == [a1, 2 * a1, 3 * a1])
ok("explain: table rows", geo(-1, 2, 3) == [-1, -2, -4] and geo(-8, R(1, 2), 3) == [-8, -4, -2]
   and geo(8, R(-1, 2), 3) == [8, -4, 2])
ok("explain: 1-q^2 factor", sp.expand((1 - q) * (1 + q) - (1 - q**2)) == 0)
ok("explain: parameter domain 0<x<1",
   conv_domain(2 * x - 1, x) == sp.Interval.open(0, 1)
   and sp.solve(2 * x - 1, x) == [R(1, 2)])
ok("explain: tail sum = S - S_(m-1)",
   all(sp.cancel(A(m) / (1 - q) - (a1 / (1 - q) - sum(A(i) for i in range(1, m)))) == 0 for m in range(1, 8)))
ok("explain: 0.2727... = 27/99 = 3/11", Sinf(R(27, 100), R(1, 100)) == R(27, 99) == R(3, 11))

# ---------- Solved examples ----------
ok("ex1: 16", Sinf(8, R(1, 2)) == 16)
ok("ex2: 27/4", R(-3, 9) == R(-1, 3) and Sinf(9, R(-1, 3)) == R(27, 4) and 1 + R(1, 3) == R(4, 3))
ok("ex3.1: q = 1/3", sp.solve(sp.Eq(6 / (1 - q), 9), q) == [R(1, 3)])
ok("ex3.2: q = -1/2", sp.solve(sp.Eq(6 / (1 - q), 4), q) == [R(-1, 2)])
ok("ex3.3: q = -2, rejected", sp.solve(sp.Eq(6 / (1 - q), 2), q) == [-2])
ok("ex3: sum > 3 on sample ratios", all(Sinf(6, v) > 3 for v in (R(-99, 100), R(-1, 2), R(1, 10), R(9, 10))))
ok("ex4.2: q = 1/2, S = 6", 2 * R(3, 4) - 1 == R(1, 2) and Sinf(3, R(1, 2)) == 6)
ok("ex5: a4 = 6, tail 12", 48 * R(1, 2) ** 3 == 6 and Sinf(6, R(1, 2)) == 12)
ok("ex5: second way", Sinf(48, R(1, 2)) == 96 and Sn(48, R(1, 2), 3) == 84 == 48 + 24 + 12 and 96 - 84 == 12)
ok("ex6: 3/11 decimal", str(sp.N(R(3, 11), 12)).startswith("0.2727272727"))

# ex7: Bagrut summer 2022 A, Q2 a-b
ok("ex7 a1: q^2 = 9 r^2 -> q = +-3r", set(sp.solve(sp.Eq(q**2, 9 * r**2), q)) == {3 * r, -3 * r})
for rv in (R(1, 100), R(1, 9), R(33, 100)):
    ok(f"ex7 a2 (r={rv}): both ratios in (0,1)", 0 < 3 * rv < 1 and 0 < 9 * rv**2 < 1)
solq = sp.solve(sp.Eq(a1 / (1 - q), R(4, 3) * a1 / (1 - q**2)), q)
ok("ex7 b: q = 1/3", solq == [R(1, 3)])
ok("ex7 b: check sums and r", Sinf(1, R(1, 3)) == R(4, 3) * Sinf(1, R(1, 9)) and R(1, 3) / 3 == R(1, 9) < R(1, 3))
tII = geo(sp.Integer(1), R(1, 3), 9)
ok("ex7: series I sits on odd places of II", tII[0::2] == geo(sp.Integer(1), R(1, 9), 5))

# ex8: Bagrut winter 2023, Q2 b(2), c
t = geo(-1, 2, 8)
ok("ex8 b2: counterexample decreasing, q=2", t[:4] == [-1, -2, -4, -8] and all(t[i + 1] < t[i] for i in range(7)))
ok("ex8 c: S_B/S_A = 1/(1+q)", sp.cancel((a1 / (1 - q**2)) / (a1 / (1 - q)) - 1 / (1 + q)) == 0)
ok("ex8 c: q = 2/3", sp.solve(sp.Eq(1 / (1 + q), R(3, 5)), q) == [R(2, 3)])
ok("ex8 c: check", Sinf(1, R(4, 9)) / Sinf(1, R(2, 3)) == R(3, 5) and R(2, 3) ** 2 == R(4, 9))

# ---------- Practice ----------
ok("A1: 24", Sinf(12, R(1, 2)) == 24)
ok("A2: 4", Sinf(5, R(-1, 4)) == 4)
ok("A3: (1) and (4)", [-1 < v < 1 for v in (R("0.9"), R("-1.1"), 1, R(-1, 2))] == [True, False, False, True])
ok("A4: 4/9", Sinf(R(4, 10), R(1, 10)) == R(4, 9))
ok("A5: a1 = 5", sp.solve(sp.Eq(a1 / (1 - R(1, 2)), 10), a1) == [5])

ok("B1: q = -1/3", sp.solve(sp.Eq(4 / (1 - q), 3), q) == [R(-1, 3)])
ok("B2: a4 = 2, tail 3", 54 * R(1, 3) ** 3 == 2 and Sinf(2, R(1, 3)) == 3)
ok("B2: second way", Sinf(54, R(1, 3)) == 81 and Sn(54, R(1, 3), 3) == 78 == 54 + 18 + 6)
ok("B3.1: -5 < x < 3, x != -1",
   conv_domain((x + 1) / 4, x) == sp.Interval.open(-5, 3)
   and sp.solve((x + 1) / 4, x) == [-1])
ok("B3.2: S = 4", R(1 + 1, 4) == R(1, 2) and Sinf(2, R(1, 2)) == 4)
ok("B4: 1/6", Sinf(R(6, 100), R(1, 10)) == R(1, 15) and R(1, 10) + R(1, 15) == R(1, 6))
ok("B4: decimal", str(sp.N(R(1, 6), 12)).startswith("0.16666666666"))

# B5: Bagrut summer 2024 A, Q2 c
sol = sp.solve(sp.Eq(q**2 / (1 - q**2), R(1, 8)), q)
ok("B5: q = +-1/3 -> -1/3", sorted(sol) == [R(-1, 3), R(1, 3)] and [v for v in sol if -1 < v < 0] == [R(-1, 3)])
qq = R(-1, 3)
b1v = qq**0 * qq**2
ok("B5: check sum 1/8", b1v == R(1, 9) and Sinf(b1v, qq**2) == R(1, 8))

# B6: Bagrut winter 2025, Q2 c-d
ok("B6 c: -2 < k < 2",
   conv_domain(k / 2, k) == sp.Interval.open(-2, 2))
ok("B6 d: k = 1/2", sp.solve(sp.Eq(k / 2, R(1, 4)), k) == [R(1, 2)])
b1 = sp.solve(sp.Eq(x / (1 - R(1, 4)), -9), x)
ok("B6 d: b1 = -27/4", b1 == [R(-27, 4)])
ok("B6 d: a1 = -2/27 (negative)", R(1, 2) / R(-27, 4) == R(-2, 27))
kk, av = R(1, 2), R(-2, 27)
bs = [kk**i / (av * 2 ** (i - 1)) for i in range(1, 10)]
ok("B6 d: built sequence matches", bs[0] == R(-27, 4) and all(bs[i + 1] / bs[i] == R(1, 4) for i in range(8))
   and Sinf(bs[0], R(1, 4)) == -9)

# C1: Bagrut summer 2025 B, Q2 b-c
b1s = sp.Symbol("b1")
cn = lambda i: 2 * b1s * q ** (i - 1) - A(i)
ok("C1 b: c_n = (2b1-a1) q^(n-1), ratio q",
   all(sp.expand(cn(i) - (2 * b1s - a1) * q ** (i - 1)) == 0 and sp.cancel(cn(i + 1) / cn(i) - q) == 0 for i in range(1, 8)))
c1 = 5 + R(2, 3)
ok("C1 c: b1 = 1/3, a1 = -5", c1 == R(17, 3) and c1 / 17 == R(1, 3) and 2 * R(1, 3) - c1 == -5)
for qv in (R(1, 4), R(1, 2), R(9, 10)):
    ok(f"C1 c (q={qv}): sum of c is 17 times sum of b", Sinf(c1, qv) == 17 * Sinf(R(1, 3), qv))

# C2: Bagrut summer 2026 A, Q2 d
qv = R(1, 4)
ok("C2: ratios 1/4, 1/2, 1/8", (qv, 2 * qv, 2 * qv**2) == (R(1, 4), R(1, 2), R(1, 8)))
S1, S2, S3 = a1 / (1 - qv), a1 / (1 - 2 * qv), a1**2 / (1 - 2 * qv**2)
ok("C2: three sums", (S1, S2, sp.cancel(S3 - 8 * a1**2 / 7)) == (4 * a1 / 3, 2 * a1, 0))
ok("C2: equation", sp.expand(21 * (S1 + S2 + S3 - 434) - (24 * a1**2 + 70 * a1 - 9114)) == 0
   and sp.expand((24 * a1**2 + 70 * a1 - 9114) / 2 - (12 * a1**2 + 35 * a1 - 4557)) == 0)
ok("C2: discriminant 469^2", 35**2 + 4 * 12 * 4557 == 219961 == 469**2)
ok("C2: roots 217/12 and -21", sorted(sp.solve(12 * a1**2 + 35 * a1 - 4557, a1)) == [-21, R(217, 12)])
ok("C2: check with a1 = -21", (S1.subs(a1, -21), S2.subs(a1, -21), S3.subs(a1, -21)) == (-28, -42, 504)
   and -28 - 42 + 504 == 434)

# C3: Bagrut summer 2026 B, Q2 c
ok("C3: b1 = a1(1+q+q^2)", sp.expand(A(1) + A(2) + A(3) - a1 * (1 + q + q**2)) == 0)
sol = sp.solve(sp.Eq(1 + q + q**2, R("1.96")), q)
ok("C3: q = 0.6 or -1.6", sorted(sol) == [R("-1.6"), R("0.6")] and sp.sqrt(1 + R("3.84")) == R("2.2"))
ok("C3: check", Sinf(1 + R("0.6") + R("0.36"), R("0.6")) == R("1.96") * Sinf(1, R("0.6")))

# C4: ball
ok("C4: 40 m", 10 * R(3, 5) == 6 and Sinf(6, R(3, 5)) == 15 and 10 + 2 * 15 == 40
   and geo(sp.Integer(6), R(3, 5), 3) == [6, R("3.6"), R("2.16")])

# ---------- Common mistakes ----------
ok("mistakes: 1/(1-2) = -1", R(1, 1 - 2) == -1)
ok("mistakes: 1-(-1/3) = 4/3", 1 - R(-1, 3) == R(4, 3))

# ---------- Comprehension check ----------
ok("Q1: 12", Sinf(6, R(1, 2)) == 12 and geo(sp.Integer(6), R(1, 2), 3) == [6, 3, R("1.5")])
ok("Q2: partial sums 5, 0", [sum(geo(5, -1, m)) for m in range(1, 5)] == [5, 0, 5, 0])
ok("Q3: 2", Sinf(3, R(-1, 2)) == 2)
t = geo(-8, R(1, 2), 8)
ok("Q4: increasing and convergent", all(t[i + 1] > t[i] for i in range(7)))
ok("Q5: q = 4/5", sp.solve(sp.Eq(4 / (1 - q), 20), q) == [R(4, 5)])
ok("Q6: 1", Sinf(R(9, 10), R(1, 10)) == 1)

print(f"\n{count} checks passed")
