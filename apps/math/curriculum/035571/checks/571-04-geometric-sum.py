"""Checks for lesson 04 (571-04-geometric-sum.md). Run: python3 -I 571-04-geometric-sum.py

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


def S(first, ratio, m):
    """Sum of the first m terms, by the formula-sheet formula."""
    return sp.nsimplify(first) * (sp.nsimplify(ratio) ** m - 1) / (sp.nsimplify(ratio) - 1)


def direct(first, ratio, m):
    return sum(geo(sp.nsimplify(first), sp.nsimplify(ratio), m))


# ---------- Explanation ----------
t = geo(3, 2, 4)
ok("explain: partial sums 3, 9, 21, 45", [sum(t[: i + 1]) for i in range(4)] == [3, 9, 21, 45])
ok("explain: partial sums not geometric", R(9, 3) != R(21, 9))
ok("explain: formula equals direct sum (symbolic)",
   all(sp.cancel(sum(A(i) for i in range(1, m + 1)) - a1 * (q**m - 1) / (q - 1)) == 0 for m in range(1, 9)))
ok("explain: q S_n - S_n = a1 q^n - a1",
   all(sp.expand((q - 1) * sum(A(i) for i in range(1, m + 1)) - (a1 * q**m - a1)) == 0 for m in range(1, 9)))
ok("explain: equivalent form", all(sp.cancel(a1 * (q**m - 1) / (q - 1) - a1 * (1 - q**m) / (1 - q)) == 0 for m in range(1, 9)))
ok("explain: (-2)^6 = 64", (-2) ** 6 == 64 and -(2**6) == -64)
ok("explain: q=1 gives n a1", all(sum(geo(a1, 1, m)) == m * a1 for m in range(1, 9)))
ok("explain: power table of 2", [2**i for i in range(1, 11)] == [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024])
ok("explain: power table of 3", [3**i for i in range(1, 11)] == [3, 9, 27, 81, 243, 729, 2187, 6561, 19683, 59049])
ok("explain: block count 5..10 is 6", len(range(5, 11)) == 6 == 10 - 5 + 1)
ok("explain: shifted sum = q^j * sum",
   all(sp.expand(sum(A(i + j) for i in range(1, m + 1)) - q**j * sum(A(i) for i in range(1, m + 1))) == 0
       for m in range(1, 6) for j in range(1, 5)))
ok("explain: a3 + a4 = q^2 (a1 + a2)", sp.expand(A(3) + A(4) - q**2 * (A(1) + A(2))) == 0)

# ---------- Solved examples ----------
ok("ex1: S_8 = 765", S(3, 2, 8) == 765 == direct(3, 2, 8) and 2**8 - 1 == 255)
ok("ex1: listed terms", geo(3, 2, 8) == [3, 6, 12, 24, 48, 96, 192, 384])

ok("ex2: (-1/3)^5", R(-1, 3) ** 5 == R(-1, 243))
ok("ex2: numerator and denominator", 81 * (R(-1, 243) - 1) == R(-244, 3) and R(-1, 3) - 1 == R(-4, 3))
ok("ex2: S_5 = 61", S(81, R(-1, 3), 5) == 61 == 81 - 27 + 9 - 3 + 1)

ns = [m for m in range(1, 40) if S(2, 3, m) == 728]
ok("ex3: n = 6", ns == [6] and 3**6 == 729 and 2 + 6 + 18 + 54 + 162 + 486 == 728)

Sn = lambda m: 3**m - 1
ok("ex4.1: 2, 6, 18", [Sn(1), Sn(2) - Sn(1), Sn(3) - Sn(2)] == [2, 6, 18] and (Sn(2), Sn(3)) == (8, 26))
ok("ex4.2: a_n = 2*3^(n-1)", all((Sn(m) - Sn(m - 1) if m > 1 else Sn(1)) == 2 * 3 ** (m - 1) for m in range(1, 15)))

ok("ex5: way A", S(1, 2, 10) - S(1, 2, 4) == 1008 and (S(1, 2, 10), S(1, 2, 4)) == (1023, 15))
ok("ex5: way B", 2**4 == 16 and S(16, 2, 6) == 1008 == 16 * 63)
ok("ex5: direct", sum(2 ** (i - 1) for i in range(5, 11)) == 1008)

# ex6: Bagrut summer 2024 B, Q2 a
ok("ex6: q^2 = 4, positive root 2", [v for v in sp.solve(x**2 - 4, x) if v > 0] == [2])
found = []
for qv in (R(1, 2), 2, 3, 4):
    for nv in range(1, 12):
        tt = geo(sp.Integer(1), sp.nsimplify(qv), 2 * nv + 1)
        if sum(tt[2:]) == 4 * sum(tt[:-2]) and sum(tt[nv + 1:]) == 256 * sum(tt[:nv]):
            found.append((qv, nv))
ok("ex6: only q=2, n=7", found == [(2, 7)])
tt = geo(1, 2, 15)
ok("ex6: check sums 127 and 32512", sum(tt[:7]) == 127 and sum(tt[8:]) == 32512 == 256 * 127 and tt[7] == 128)
ok("ex6: 2^8 = 256, terms 256..16384", 2**8 == 256 and tt[8] == 256 and tt[14] == 16384)
ok("ex6: both sums have 2n-1 terms", all(len(range(3, 2 * m + 2)) == 2 * m - 1 == len(range(1, 2 * m)) for m in range(1, 10)))

# ---------- Practice ----------
ok("A1: 635", S(5, 2, 7) == 635 == direct(5, 2, 7) and 2**7 - 1 == 127)
ok("A2: 63/8", S(4, R(1, 2), 6) == R(63, 8) == direct(4, R(1, 2), 6) and R(63, 8) == 7 + R(7, 8))
ok("A3: 140", sum(geo(7, 1, 20)) == 140)
ok("A4: -21", S(1, -2, 6) == -21 == 1 - 2 + 4 - 8 + 16 - 32)
S4 = lambda m: 4**m - 1
ok("A5: 3, 12, 48", [S4(1), S4(2) - S4(1), S4(3) - S4(2)] == [3, 12, 48] and (S4(2), S4(3)) == (15, 63))

ok("B1: n = 10", [m for m in range(1, 40) if S(3, 2, m) == 3069] == [10] and R(3069, 3) == 1023)
ok("B2: a1 = 5", sp.solve(sp.Eq(x * (3**4 - 1) / (3 - 1), 200), x) == [5] and 5 + 15 + 45 + 135 == 200)
sol = sp.solve([sp.Eq(A(1) + A(2), 12), sp.Eq(A(3) + A(4), 108)], [a1, q], dict=True)
pos = [s for s in sol if s[q] > 0]
ok("B3: q=3, a1=3", pos == [{a1: 3, q: 3}])
ok("B3: S_6 = 1092", S(3, 3, 6) == 1092 and 3**6 - 1 == 728)
ok("B4: 1008", S(2, 2, 9) - S(2, 2, 3) == 1008 and (S(2, 2, 9), S(2, 2, 3)) == (1022, 14))
ok("B4: way B", 2 * 2**3 == 16 and S(16, 2, 6) == 1008 and sum(2 * 2 ** (i - 1) for i in range(4, 10)) == 1008)
ok("B5: 1,048,575", S(1, 2, 20) == 1048575 and 1024**2 == 1048576)

# B6: Bagrut winter 2025, Q2 a
ok("B6: q^4 = 16 -> q = +-2", sorted(v for v in sp.solve(x**4 - 16, x) if v.is_real) == [-2, 2])
for mv in (5, 6, 9):
    tt = geo(sp.Integer(-3), 2, mv)
    ok(f"B6 (m={mv}): last m-4 sum is 16 times first m-4 sum", sum(tt[4:]) == 16 * sum(tt[: mv - 4]))
tt = geo(-3, 2, 10)
ok("B6: decreasing, all negative", all(tt[i + 1] < tt[i] for i in range(9)) and all(v < 0 for v in tt))
tt = geo(-3, -2, 10)
ok("B6: q=-2 gives mixed signs", any(v > 0 for v in tt))

# C1: Bagrut winter 2023, Q2 d
qq = R(2, 3)
ok("C1: b_n/a_n = q^(n-1)", all(sp.cancel(A(i) * q ** (i - 1) / A(i) - q ** (i - 1)) == 0 for i in range(1, 8)))
ok("C1: sum = 3(1-(2/3)^n)", all(sum(qq**i for i in range(m)) == 3 * (1 - qq**m) for m in range(1, 12)))
ok("C1: n = 7", [m for m in range(1, 40) if sum(qq**i for i in range(m)) == R(2059, 729)] == [7])
ok("C1: steps", R(2059, 729) / 3 == R(2059, 2187) and 1 - R(2059, 2187) == R(128, 2187) and 2**7 == 128 and 3**7 == 2187)

# C2: Bagrut summer 2024 A, Q2 d
qq = R(-1, 3)
a_ = lambda i: qq ** (i - 1)
b_ = lambda i: a_(i) * a_(i + 2)
c_ = lambda i: a_(i) / b_(i)
ok("C2: b_n = q^(2n)", all(b_(i) == qq ** (2 * i) for i in range(1, 12)))
ok("C2: c_n = (-3)^(n+1)", all(c_(i) == (-3) ** (i + 1) for i in range(1, 12)) and c_(3) == 81)
ok("C2: m = 9", [m for m in range(3, 40) if sum(c_(i) for i in range(3, m + 1)) == 44307] == [9])
ok("C2: steps", R(-4 * 44307, 81) == -2188 and (-3) ** 7 == -2187)
ok("C2: block has m-2 terms", all(len(range(3, m + 1)) == m - 2 for m in range(3, 12)))

# C3: Bagrut winter 2026, Q2 d
ok("C3: sum = (16^n - 1)/15", all(sum(16 ** (i - 1) for i in range(1, m + 1)) == R(16**m - 1, 15) for m in range(1, 15)))

# C4: Bagrut summer 2026 B, Q2 d
cn = lambda i: (A(i) + A(i + 1) + A(i + 2)) / (4 * A(i))
ok("C4: c_n = (1+q+q^2)/4", all(sp.cancel(cn(i) - (1 + q + q**2) / 4) == 0 for i in range(1, 8)))
ok("C4: c_n = 0.49", (1 + R("0.6") + R("0.6") ** 2) / 4 == R("0.49") and R("0.6") ** 2 == R("0.36"))
ok("C4: k = 71", sp.solve(sp.Eq(R("0.49") * x, R("34.79")), x) == [71])

# ---------- Common mistakes ----------
ok("mistakes: S_10 - S_5 loses a_5", S(1, 2, 10) - S(1, 2, 5) == 1008 - 16)

# ---------- Comprehension check ----------
ok("Q1: 121", S(1, 3, 5) == 121 and 3**5 - 1 == 242)
ok("Q2: 100", sum(geo(4, 1, 25)) == 100)
ok("Q3: 32", 62 - 30 == 32)
ok("Q4: 9", len(range(4, 13)) == 9)
tt = geo(5, 2, 5)
ok("Q5: 4 times", sum(tt[2:5]) == 4 * sum(tt[0:3]))
ok("Q6: n = 5", [m for m in range(1, 40) if S(2, 3, m) == 242] == [5] and 3**5 == 243)

print(f"\n{count} checks passed")
