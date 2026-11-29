"""Checks for lesson 06 (571-06-series-operations.md). Run: python3 -I 571-06-series-operations.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


n, q, p, a1, b1, x, k, c = sp.symbols("n q p a1 b1 x k c")
R = sp.Rational
N = range(1, 9)


def geo(first, ratio, m):
    return [first * ratio**i for i in range(m)]


def A(i):
    return a1 * q ** (i - 1)


def B(i):
    return b1 * p ** (i - 1)


def const_ratio(f, expected):
    """f(i+1)/f(i) equals `expected` for i = 1..8 (symbolic in a1, q, b1, p)."""
    return all(sp.cancel(f(i + 1) / f(i) - expected) == 0 for i in N)


def Sinf(first, ratio):
    """Infinite sum by the formula-sheet formula, cross-checked against partial sums."""
    first, ratio = sp.nsimplify(first), sp.nsimplify(ratio)
    assert -1 < ratio < 1, "ratio outside (-1, 1)"
    s = first / (1 - ratio)
    part = sum(geo(first, ratio, 30))
    assert part == first * (1 - ratio**30) / (1 - ratio)
    assert abs(sp.N(s - first * (1 - ratio**3000) / (1 - ratio), 30)) < sp.Float("1e-9")
    return s


def not_geometric(t):
    return R(t[1], t[0]) != R(t[2], t[1])


# ---------- Explanation ----------
ok("explain 2: c*a_n ratio q, first c*a1", const_ratio(lambda i: c * A(i), q))
ok("explain 2: 1/a_n ratio 1/q", const_ratio(lambda i: 1 / A(i), 1 / q))
ok("explain 2: a_n^2 ratio q^2, first a1^2", const_ratio(lambda i: A(i) ** 2, q**2) and A(1) ** 2 == a1**2)
ok("explain 2: a_n*b_n ratio q*p", const_ratio(lambda i: A(i) * B(i), q * p))
ok("explain 2: a_n/b_n ratio q/p", const_ratio(lambda i: A(i) / B(i), q / p))
ok("explain 2: a_n*a_(n+1) ratio q^2, first a1^2 q",
   const_ratio(lambda i: A(i) * A(i + 1), q**2) and sp.expand(A(1) * A(2) - a1**2 * q) == 0)
ok("explain 2: a_n + a_(n+1) = a_n(1+q), ratio q",
   all(sp.expand(A(i) + A(i + 1) - A(i) * (1 + q)) == 0 for i in N) and const_ratio(lambda i: A(i) + A(i + 1), q))
ok("explain 2: q=-1 gives zeros", all((A(i) + A(i + 1)).subs(q, -1) == 0 for i in N))

ok("explain 3: 3,6,12 plus 1 -> 4,7,13 not geometric",
   [v + 1 for v in geo(3, 2, 3)] == [4, 7, 13] and not_geometric([4, 7, 13]))
ok("explain 3: adding c keeps geometric only if c=0 or q=1",
   sp.factor((A(2) + c) ** 2 - (A(1) + c) * (A(3) + c)) == sp.factor(-a1 * c * (q - 1) ** 2))
ok("explain 3: 2,5,13 not geometric",
   [u + v for u, v in zip(geo(1, 2, 3), geo(1, 3, 3))] == [2, 5, 13] and not_geometric([2, 5, 13]))
ok("explain 3: same ratio sum is geometric", all(sp.expand(A(i) + b1 * q ** (i - 1) - (a1 + b1) * q ** (i - 1)) == 0 for i in N))

ok("explain 4: odd places first a1 ratio q^2", const_ratio(lambda i: A(2 * i - 1), q**2) and A(1) == a1)
ok("explain 4: even places first a1 q ratio q^2", const_ratio(lambda i: A(2 * i), q**2) and A(2) == a1 * q)
ok("explain 4: every k-th place first a1 q^(k-1) ratio q^k",
   all(const_ratio(lambda i, kk=kk: A(kk * i), q**kk) and A(kk) == a1 * q ** (kk - 1) for kk in range(2, 7)))
odd, even = a1 / (1 - q**2), a1 * q / (1 - q**2)
ok("explain 4: even = q * odd", sp.cancel(even - q * odd) == 0)
ok("explain 4: odd + even = S", sp.cancel(odd + even - a1 / (1 - q)) == 0)
ok("explain 4: counts among 2n and 2n+1 terms",
   all(len([i for i in range(1, 2 * m + 1) if i % 2]) == m == len([i for i in range(1, 2 * m + 1) if i % 2 == 0])
       and len([i for i in range(1, 2 * m + 2) if i % 2]) == m + 1 for m in range(1, 12)))

ok("explain 5: sign change on even places: ratio -q", const_ratio(lambda i: (-1) ** (i - 1) * A(i), -q))
ok("explain 5: sign change on odd places: first -a1, ratio -q",
   const_ratio(lambda i: (-1) ** i * A(i), -q) and (-1) ** 1 * A(1) == -a1)
ok("explain 5: sum a1/(1+q) = odd - even", sp.cancel(a1 / (1 + q) - (odd - even)) == 0)

t = [1, 2]
while len(t) < 10:
    t.append(3 * t[-2])
ok("explain 7: 1,2,3,6,9,18,27,54", t[:8] == [1, 2, 3, 6, 9, 18, 27, 54] and R(2, 1) != R(3, 2))
ok("explain 7: odd and even places geometric with ratio 3", t[0::2] == geo(1, 3, 5) and t[1::2] == geo(2, 3, 5))

ok("explain 8: q^2, q^k, -q stay inside (-1,1)",
   all(-1 < f < 1 for qv in (R(-9, 10), R(-1, 3), R(1, 2), R(9, 10)) for f in (qv**2, qv**3, qv**5, -qv)))
ok("explain 8: reciprocal ratio outside (-1,1)", all(not (-1 < 1 / qv < 1) for qv in (R(-9, 10), R(-1, 3), R(1, 2), R(9, 10))))
ok("explain 8: 3 * 1/6 = 1/2", 3 * R(1, 6) == R(1, 2))

# ---------- Solved examples ----------
an = lambda i: 3 * 2 ** (i - 1)
ok("ex1.1: squares 9*4^(n-1), ratio 4", all(an(i) ** 2 == 9 * 4 ** (i - 1) for i in range(1, 15)) and an(1) ** 2 == 9)
ok("ex1.2: reciprocals ratio 1/2, first 1/3", all(R(1, an(i + 1)) / R(1, an(i)) == R(1, 2) for i in range(1, 15)) and R(1, an(1)) == R(1, 3))
ok("ex1.3: 4, 7, 13 not geometric", [an(i) + 1 for i in (1, 2, 3)] == [4, 7, 13] and not_geometric([4, 7, 13]))
ok("ex1.3: decimals", R(7, 4) == R("1.75") and abs(R(13, 7) - R("1.86")) < R(1, 200))

tt = geo(sp.Integer(1), R(1, 2), 6)
ok("ex2: listed terms", tt[0::2] == [1, R(1, 4), R(1, 16)] and tt[1::2] == [R(1, 2), R(1, 8), R(1, 32)])
ok("ex2: odd 4/3, even 2/3", Sinf(1, R(1, 4)) == R(4, 3) and Sinf(R(1, 2), R(1, 4)) == R(2, 3))
ok("ex2: total 2 and even = odd/2", Sinf(1, R(1, 2)) == 2 == R(4, 3) + R(2, 3) and R(2, 3) == R(1, 2) * R(4, 3))

ok("ex3: 16, -8, 4, -2", [(-1) ** i * v for i, v in enumerate(geo(16, R(1, 2), 4))] == [16, -8, 4, -2])
ok("ex3: sum 32/3", Sinf(16, R(-1, 2)) == R(32, 3))
ok("ex3: second way", Sinf(16, R(1, 4)) == R(64, 3) and Sinf(8, R(1, 4)) == R(32, 3) and R(64, 3) - R(32, 3) == R(32, 3))

ok("ex4.1: a3 = 3, ratios 2 and 3/2", t[2] == 3 and R(t[1], t[0]) == 2 and R(t[2], t[1]) == R(3, 2))
ok("ex4.2: 121 + 242 = 363",
   R(1 * (3**5 - 1), 3 - 1) == 121 == sum(t[0::2]) and R(2 * (3**5 - 1), 3 - 1) == 242 == sum(t[1::2]) and sum(t) == 363)
ok("ex4.2: listed terms", t == [1, 2, 3, 6, 9, 18, 27, 54, 81, 162])

# ex5: Bagrut summer 2022 A, Q2 c-e
qq = R(1, 3)
sol = sp.solve(sp.Eq(x * qq / (1 - qq**2), 12), x)
ok("ex5 c: b1 = 32", sol == [32] and qq / (1 - qq**2) == R(3, 8))
ok("ex5 c: even-place sum is 12", Sinf(32 * qq, qq**2) == 12)
ok("ex5 c: b5 = 32/81, ratio 1/243", 32 * qq**4 == R(32, 81) and qq**5 == R(1, 243))
ok("ex5 c: sum 48/121", Sinf(R(32, 81), R(1, 243)) == R(48, 121) == R(96, 242))
b5 = 32 * qq**4
ok("ex5 d: ratio 2", b5 / Sinf(b5 * qq, qq) == 2 == (1 - qq) / qq)
ok("ex5 e: a_m / tail = (1-q)/q for every m",
   all(sp.cancel(A(m) / (A(m + 1) / (1 - q)) - (1 - q) / q) == 0 for m in range(1, 10)))
ok("ex5 e: numeric, several places and ratios",
   all(geo(sp.Integer(7), qv, 12)[m] / Sinf(geo(sp.Integer(7), qv, 12)[m + 1], qv) == (1 - qv) / qv
       for qv in (R(1, 3), R(-1, 2), R(3, 4)) for m in range(6)))

# ex6: Bagrut summer 2025 A, Q2 b-d
sol = sp.solve([sp.Eq(A(4) / A(2), 4), sp.Eq(2 * A(2) + 8, A(4))], [a1, q], dict=True)
ok("ex6: q = +-2, a2 = 4, a4 = 16",
   sorted(s[q] for s in sol) == [-2, 2] and all((s[a1] * s[q], s[a1] * s[q] ** 3) == (4, 16) for s in sol))
ok("ex6: a3 = +-8", sorted(s[a1] * s[q] ** 2 for s in sol) == [-8, 8])
a_ = lambda i: -2 * (-2) ** (i - 1)
ok("ex6: q=-2 -> a1=-2, neither increasing nor decreasing", a_(1) == -2 and a_(2) == 4 and a_(2) > a_(1) and a_(3) < a_(2))
b_ = lambda i: R(1, a_(i) * a_(i + 1))
ok("ex6 b: symbolic ratio 1/q^2", const_ratio(lambda i: 1 / (A(i) * A(i + 1)), 1 / q**2))
ok("ex6 b: ratio 1/4, b1 = -1/8", all(b_(i + 1) / b_(i) == R(1, 4) for i in range(1, 12)) and b_(1) == R(-1, 8))
c_ = lambda i: k / (a_(2 * i - 1) * a_(2 * i))
ok("ex6 c1: C = k * odd places of B, ratio 1/16",
   all(sp.simplify(c_(i) - k * b_(2 * i - 1)) == 0 and sp.simplify(c_(i + 1) / c_(i) - R(1, 16)) == 0 for i in range(1, 8)))
ok("ex6 c2: first -k/8; increasing iff k > 0",
   sp.simplify(c_(1) + k / 8) == 0
   and all(c_(i + 1).subs(k, kv) > c_(i).subs(k, kv) for kv in (R(1, 2), 3, 10) for i in range(1, 8))
   and all(c_(i + 1).subs(k, kv) < c_(i).subs(k, kv) for kv in (R(-1, 2), -3) for i in range(1, 8)))
SB = Sinf(R(-1, 8), R(1, 4))
SC = (-k / 8) / (1 - R(1, 16))
ok("ex6 d: S_B = -1/6, S_C = -2k/15", SB == R(-1, 6) and sp.simplify(SC + 2 * k / 15) == 0)
ok("ex6 d: k = 5", sp.solve(sp.Eq(SC, 4 * SB), k) == [5] and Sinf(R(-5, 8), R(1, 16)) == 4 * SB == R(-2, 3))

# ---------- Practice ----------
ok("A1: first 25, ratio 4", all((5 * 2 ** (i - 1)) ** 2 == 25 * 4 ** (i - 1) for i in range(1, 12)))
ok("A2: 3/8", Sinf(R(1, 4), R(1, 3)) == R(3, 8) and [R(1, v) for v in geo(4, 3, 3)] == geo(R(1, 4), R(1, 3), 3))
tt = geo(2, 3, 8)
ok("A3: first 6, ratio 9", tt[:4] == [2, 6, 18, 54] and tt[1::2] == geo(6, 9, 4))
ok("A4: 81/8", Sinf(9, R(1, 9)) == R(81, 8))
an = lambda i: 2 * 3 ** (i - 1)
ok("A5: 8, 24, b_n = 4 a_n, ratio 3",
   (an(1) + an(2), an(2) + an(3)) == (8, 24) and all(an(i) + an(i + 1) == 4 * an(i) == 8 * 3 ** (i - 1) for i in range(1, 12)))

cn = lambda i: an(i) * 5 * R(1, 6) ** (i - 1)
ok("B1.1: c_n = 10 (1/2)^(n-1)", all(cn(i) == 10 * R(1, 2) ** (i - 1) for i in range(1, 15)))
ok("B1.2: sum 20", Sinf(10, R(1, 2)) == 20)
cn = lambda i: 2 ** (i - 1) + 3 ** (i - 1)
ok("B2: 2, 5, 13 not geometric", [cn(1), cn(2), cn(3)] == [2, 5, 13] and R(5, 2) == R("2.5") and R(13, 5) == R("2.6"))
tt = geo(sp.Integer(64), R(1, 2), 12)
ok("B3: a3 = 16, ratio 1/8", tt[2] == 16 and tt[2::3] == geo(sp.Integer(16), R(1, 8), 4))
ok("B3: 128/7", Sinf(16, R(1, 8)) == R(128, 7))

# B4: Bagrut summer 2022 B, Q2 e
Bt = [R(1, v) for v in geo(5, 3, 8)]
Ct = [(-1) ** (i + 1) * v for i, v in enumerate(Bt)]
ok("B4: C = -1/5, 1/15, -1/45, ratio -1/3",
   Ct[:3] == [R(-1, 5), R(1, 15), R(-1, 45)] and Ct == geo(R(-1, 5), R(-1, 3), 8))
ok("B4: sum -3/20", Sinf(R(-1, 5), R(-1, 3)) == R(-3, 20))

# B5: Bagrut winter 2025, Q2 e
ok("B5: given data consistent", Sinf(R(-27, 4), R(1, 4)) == -9)
tt = geo(R(-27, 4), R(1, 4), 12)
ok("B5: b3 = -27/64, ratio 1/64", tt[2] == R(-27, 64) and tt[2::3] == geo(R(-27, 64), R(1, 64), 4))
ok("B5: deleted sum -3/7", Sinf(R(-27, 64), R(1, 64)) == R(-3, 7) == R(-27, 63))
ok("B5: remaining -60/7", -9 - R(-3, 7) == R(-60, 7))
rest = Sinf(tt[0], R(1, 64)) + Sinf(tt[1], R(1, 64))
ok("B5: remaining, second way (two subsequences)", rest == R(-60, 7))

# B6: Bagrut summer 2025 B, Q2 d
ok("B6: even - odd = -a1/(1+q)", sp.cancel(even - odd + a1 / (1 + q)) == 0)
sol = sp.solve(sp.Eq(5 / (1 + x), 4), x)
ok("B6: q = 1/4", sol == [R(1, 4)])
ok("B6: check -16/3, -4/3, difference 4",
   Sinf(-5, R(1, 16)) == R(-16, 3) and Sinf(R(-5, 4), R(1, 16)) == R(-4, 3) and R(-4, 3) - R(-16, 3) == 4)
tt = geo(sp.Integer(-5), R(1, 4), 8)
ok("B6: sequence is increasing", all(tt[i + 1] > tt[i] for i in range(7)))

# C1: Bagrut summer 2024 B, Q2 b-c
A2 = lambda i: a1 * 2 ** (i - 1)
bk = lambda i: 1 / (A2(i) + A2(i + 1)) ** 2
ok("C1 b: b_k = 1/(9 a_k^2), ratio 1/4",
   all(sp.cancel(bk(i) - 1 / (9 * A2(i) ** 2)) == 0 and sp.cancel(bk(i + 1) / bk(i) - R(1, 4)) == 0 for i in N))
oddB = b1 / (1 - R(1, 16))
evenB = (2 * b1 * R(1, 4)) / (1 - R(1, 16))
ok("C1 c: 16b1/15 and 8b1/15", sp.simplify(oddB - 16 * b1 / 15) == 0 and sp.simplify(evenB - 8 * b1 / 15) == 0)
ok("C1 c: b1 = 1/16", sp.solve(sp.Eq(oddB - evenB, R(1, 30)), b1) == [R(1, 16)])
sol = [v for v in sp.solve(sp.Eq(1 / (9 * x**2), R(1, 16)), x) if v > 0]
ok("C1 c: a1 = 4/3", sol == [R(4, 3)])
bb = [R(1, 1) / (R(4, 3) * 2**i + R(4, 3) * 2 ** (i + 1)) ** 2 for i in range(6)]
ok("C1 c: full check with a1 = 4/3",
   bb == geo(R(1, 16), R(1, 4), 6) and Sinf(bb[0], R(1, 16)) - Sinf(2 * bb[1], R(1, 16)) == R(1, 30))

# C2: Bagrut summer 2023 A, Q2 a, b, d
ok("C2 a: ratio q_A/q_B", const_ratio(lambda i: A(i) / B(i), q / p))
ok("C2 b1: negative over positive is negative", all(qa / qb < 0 for qa in (R(-1, 2), R(-1, 15)) for qb in (R(1, 5), R(9, 10))))
ok("C2 b2: 0<q<1 increasing only with negative first term",
   all((all(geo(f, qb, 8)[i + 1] > geo(f, qb, 8)[i] for i in range(7))) == (f < 0)
       for f in (sp.Integer(-3), sp.Integer(3)) for qb in (R(1, 5), R(9, 10))))
ok("C2 b2: negative ratio never increasing",
   all(not all(geo(f, qb, 8)[i + 1] > geo(f, qb, 8)[i] for i in range(7)) for f in (sp.Integer(-3), sp.Integer(3)) for qb in (R(-1, 5), R(-9, 10))))
qA = R(-1, 15)
lhs = 1 / (1 - qA / x)
rhs = (1 - x) / (1 - qA)
ok("C2 d: left side q_B/(q_B - q_A)", sp.cancel(1 / (1 - q / p) - p / (p - q)) == 0)
ok("C2 d: quadratic 15x^2 + 2x - 1", sp.expand(sp.numer(sp.together(lhs - rhs))) in (15 * x**2 + 2 * x - 1, -(15 * x**2 + 2 * x - 1))
   or sp.solve(sp.Eq(lhs, rhs), x) == sp.solve(15 * x**2 + 2 * x - 1, x))
ok("C2 d: roots 1/5 and -1/3", sorted(sp.solve(sp.Eq(lhs, rhs), x)) == [R(-1, 3), R(1, 5)] and 4 + 60 == 64)
ok("C2 d: expansion step", sp.expand((1 - x) * (15 * x + 1) - (15 * x + 1 - 15 * x**2 - x)) == 0)
ok("C2 d: positive root 1/5; new ratio -1/3", qA / R(1, 5) == R(-1, 3))
ok("C2 d: both sides 3/4 with real sequences",
   Sinf(R(2, -3), R(-1, 3)) == (Sinf(2, qA) / Sinf(-3, R(1, 5))) and 1 / (1 + R(1, 3)) == R(3, 4) == R(4, 5) / R(16, 15))

# C3: Bagrut winter 2026, Q2 a-c
ok("C3 a: T/R = 1/q", sp.cancel(odd / even - 1 / q) == 0)
ok("C3 a: q = +-1/4", sorted(sp.solve(sp.Eq(1 / x**2, 16), x)) == [R(-1, 4), R(1, 4)])
ok("C3 a: check T^2/R^2 = 16", (Sinf(1, R(1, 16)) / Sinf(R(1, 4), R(1, 16))) ** 2 == 16)
b1expr = (1 + R(1, 4)) / (x * x * R(1, 4))
ok("C3 b: b1 = 5/a1^2, a1 = sqrt(5)",
   sp.simplify(b1expr - 5 / x**2) == 0 and [v for v in sp.solve(sp.Eq(b1expr, 1), x) if v > 0] == [sp.sqrt(5)])
aa = lambda i: sp.sqrt(5) * R(1, 4) ** (i - 1)
ok("C3 b: decreasing", all(aa(i + 1) < aa(i) for i in range(1, 8)))
ok("C3 c: b_n = 16^(n-1)", all(sp.simplify(R(5, 4) / (aa(i) * aa(i + 1)) - 16 ** (i - 1)) == 0 for i in range(1, 10)))

# C4: Bagrut summer 2026 B, Q2 e
ok("C4: given data consistent", 71 * R("0.49") == R("34.79"))
ct = [(-1) ** i * R("0.49") for i in range(71)]
ok("C4: sum 0.49", sum(ct) == R("0.49") and sum(ct[:70]) == 0 and ct[70] == R("0.49") and 70 // 2 == 35)

# ---------- Common mistakes ----------
ok("mistakes: 36 odd and 35 even places among 71",
   len([i for i in range(1, 72) if i % 2]) == 36 and len([i for i in range(1, 72) if i % 2 == 0]) == 35)
ok("mistakes: squares ratio q^2, not 2q", sp.cancel(A(2) ** 2 / A(1) ** 2 - 2 * q) != 0)

# ---------- Comprehension check ----------
ok("Q1: q^3", const_ratio(lambda i: A(i) ** 3, q**3))
tt = geo(2, 3, 8)
ok("Q2: first 6, ratio 9", tt[1::2] == geo(6, 9, 4))
ok("Q3: 7, 9, 13 not geometric", [2**i + 5 for i in (1, 2, 3)] == [7, 9, 13] and not_geometric([7, 9, 13]))
ok("Q4: 20/3", Sinf(10, R(-1, 2)) == R(20, 3))
ok("Q5: reciprocal ratio 2", 1 / R(1, 2) == 2)
ok("Q6: 3 times", Sinf(1, R(1, 9)) / Sinf(R(1, 3), R(1, 9)) == 3)

print(f"\n{count} checks passed")
