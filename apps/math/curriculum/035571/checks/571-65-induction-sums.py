"""Checks for lesson 65 (571-65-induction-sums.md). Run: python3 -I 571-65-induction-sums.py

Every numeric or algebraic claim in the lesson is recomputed here and asserted.
For each sum formula: the base case, the inductive step (as a symbolic identity in k)
and a direct comparison of the running sum with the formula for many n.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


n, k, a, b, C = sp.symbols("n k a b C")
I = sp.Integer


def sum_identity(label, term, closed, start=1, stride=1, upto=60):
    """term(n): the term that belongs to n; closed(n): claimed sum of the terms for
    start, start+stride, ..., n. Checks base, symbolic step k -> k+stride, and direct sums."""
    ok(f"{label}: base n={start}", sp.simplify(term(I(start)) - closed(I(start))) == 0)
    ok(f"{label}: step closed(k)+term(k+{stride})=closed(k+{stride})",
       sp.simplify(closed(k) + term(k + stride) - closed(k + stride)) == 0)
    run = I(0)
    good = True
    m = start
    for _ in range(upto):
        run += term(I(m))
        good = good and sp.simplify(run - closed(I(m))) == 0
        m += stride
    ok(f"{label}: direct sums for {upto} values of n", good)


# ---------- Explanation ----------
ok("sec2: k(k+1)(k+2)/3+(k+1)(k+2) = (k+1)(k+2)(k+3)/3",
   sp.simplify(k * (k + 1) * (k + 2) / 3 + (k + 1) * (k + 2) - (k + 1) * (k + 2) * (k + 3) / 3) == 0)
ok("prior: 3*3^k = 3^(k+1)", sp.simplify(3 * 3**k - 3 ** (k + 1)) == 0)
ok("sec4: terms 48, 144, 288 come from n=2,4,6", [6 * m * (m + 2) for m in (2, 4, 6)] == [48, 144, 288])
ok("sec4: term added from k to k+2 is 6(k+2)(k+4)",
   sp.expand(6 * (k + 2) * ((k + 2) + 2) - 6 * (k + 2) * (k + 4)) == 0)
ok("sec6: (2n)^2 = 100^2 gives n=50", sp.solve(sp.Eq(2 * n, 100), n) == [50])

# ---------- Solved examples ----------
sq = lambda m: m * (m + 1) * (2 * m + 1) / I(6)
sum_identity("ex1 (2022 B 1a): sum of squares", lambda m: m**2, sq)
ok("ex1: target (k+1)(k+2)(2k+3)/6", sp.simplify(sq(k + 1) - (k + 1) * (k + 2) * (2 * k + 3) / 6) == 0)
ok("ex1: k(2k+1)+6(k+1) = 2k^2+7k+6 = (k+2)(2k+3)",
   sp.expand(k * (2 * k + 1) + 6 * (k + 1) - (2 * k**2 + 7 * k + 6)) == 0
   and sp.expand(2 * k**2 + 7 * k + 6 - (k + 2) * (2 * k + 3)) == 0)

t2 = lambda m: (4 * m - 2) / I(3) ** m
c2 = lambda m: 2 - (2 * m + 2) / I(3) ** m
sum_identity("ex2 (2025 B 1a): sum (4n-2)/3^n = 2-(2n+2)/3^n", t2, c2)
ok("ex2: first three terms 2/3, 6/9, 10/27",
   [t2(I(j)) for j in (1, 2, 3)] == [sp.Rational(2, 3), sp.Rational(6, 9), sp.Rational(10, 27)])
ok("ex2: new term (4k+2)/3^(k+1), target 2-(2k+4)/3^(k+1)",
   sp.simplify(t2(k + 1) - (4 * k + 2) / 3 ** (k + 1)) == 0
   and sp.simplify(c2(k + 1) - (2 - (2 * k + 4) / 3 ** (k + 1))) == 0)
ok("ex2: 6k+6-(4k+2) = 2k+4", sp.expand(6 * k + 6 - (4 * k + 2) - (2 * k + 4)) == 0)

sum_identity("ex3 (2024 winter 1a): even n, 6n(n+2) -> n(n+2)(n+4)",
             lambda m: 6 * m * (m + 2), lambda m: m * (m + 2) * (m + 4), start=2, stride=2)
ok("ex3: base 48 = 2*4*6", 6 * 2 * 4 == 48 == 2 * 4 * 6)
ok("ex3: the identity fails for odd n=1 read as a one-term sum (18 != 15) - odd n is outside the claim",
   6 * 1 * 3 != 1 * 3 * 5)

S4 = lambda m: m * (5 * m**2 - 2 * m - 1)
t4 = lambda m: (3 * m - 2) * (5 * m - 3)
sum_identity("ex4 (2023 winter 1a): given formula is true", t4, S4)
ok("ex4: terms 1*2, 4*7, 7*12 at n=1,2,3", [t4(j) for j in (1, 2, 3)] == [1 * 2, 4 * 7, 7 * 12])
ok("ex4(1): last term 58*97 is n=20", t4(20) == 58 * 97 and 3 * 20 - 2 == 58 and 5 * 20 - 3 == 97)
ok("ex4(1): S20 = 39180, S2 = 30", S4(20) == 39180 == 20 * 1959 and S4(2) == 30 == 1 * 2 + 4 * 7)
ok("ex4(1): direct sum n=3..20 is 39150", sum(t4(j) for j in range(3, 21)) == 39150 == 39180 - 30)
ok("ex4(2): (3n+1)(5n+2) is the term at n+1", sp.expand(t4(n + 1) - (3 * n + 1) * (5 * n + 2)) == 0)
ok("ex4(2): S(n+1) = (n+1)(5n^2+8n+2)", sp.expand(S4(n + 1) - (n + 1) * (5 * n**2 + 8 * n + 2)) == 0)
ok("ex4(2): C = 2 is the only value",
   sp.solve(sp.Eq(sp.expand(S4(n + 1) - (n + 1) * (5 * n**2 + 8 * n + C)), 0), C) == [2])
ok("ex4(2): n=1 check 30 = 2*(5+8+2)", 1 * 2 + 4 * 7 == 30 == 2 * (5 + 8 + 2))

# ---------- Practice ----------
p1 = lambda m: m * (m + 1) * (m + 2) / I(3)
sum_identity("a1/b1: sum n(n+1) = n(n+1)(n+2)/3", lambda m: m * (m + 1), p1)
ok("a2: S20 = 3080, S10 = 440, difference 2640",
   p1(20) == 3080 and p1(10) == 440 and sum(j * (j + 1) for j in range(11, 21)) == 2640)
ok("a3: a = 2", sp.solve(sp.Eq(1 + 5, 2 * (a * 2 - 1)), a) == [2])
sum_identity("a3 note: 1+5+..+(4n-3) = n(2n-1)", lambda m: 4 * m - 3, lambda m: m * (2 * m - 1))
sum_identity("a4/b4: even n, 4+8+..+2n = n(n+2)/2",
             lambda m: 2 * m, lambda m: m * (m + 2) / I(2), start=2, stride=2)
ok("a4: n=4 gives 4+8 = 12", 4 + 8 == 12 == 4 * 6 // 2)
ok("b4: (k+2)(k/2+2) = (k+2)(k+4)/2", sp.simplify((k + 2) * (k / 2 + 2) - (k + 2) * (k + 4) / 2) == 0)
sum_identity("b2: sum 1/((2n-1)(2n+1)) = n/(2n+1)",
             lambda m: 1 / ((2 * m - 1) * (2 * m + 1)), lambda m: m / (2 * m + 1))
ok("b2: k(2k+3)+1 = 2k^2+3k+1 = (2k+1)(k+1)",
   sp.expand(k * (2 * k + 3) + 1 - (2 * k**2 + 3 * k + 1)) == 0
   and sp.expand(2 * k**2 + 3 * k + 1 - (2 * k + 1) * (k + 1)) == 0)
sum_identity("b3: sum n*2^n = (n-1)*2^(n+1)+2",
             lambda m: m * I(2) ** m, lambda m: (m - 1) * I(2) ** (m + 1) + 2)
ok("b3: 2k*2^(k+1) = k*2^(k+2)", sp.simplify(2 * k * 2 ** (k + 1) - k * 2 ** (k + 2)) == 0)

c1 = lambda m: 2 * m * (2 * m + 1) * (m + 1) / I(3)
sum_identity("c1 (2025 A 1a(1)): sum (2n)^2 = 2n(2n+1)(n+1)/3", lambda m: (2 * m) ** 2, c1)
ok("c1: target 2(k+1)(2k+3)(k+2)/3", sp.simplify(c1(k + 1) - 2 * (k + 1) * (2 * k + 3) * (k + 2) / 3) == 0)
ok("c1(2): full sum 171700, answer 171696",
   c1(50) == 171700 and sum(j * j for j in range(4, 101, 2)) == 171696 == 171700 - 4)

ok("c2(1) (2025 winter 1a): a = 2", sp.solve(sp.Eq(8, 2 * (2 + a) * 6 / I(6)), a) == [2])
sum_identity("c2(2): even n, sum n(n+2) = n(n+2)(n+4)/6",
             lambda m: m * (m + 2), lambda m: m * (m + 2) * (m + 4) / I(6), start=2, stride=2)
ok("c2: terms 8, 24, 48 at n=2,4,6", [m * (m + 2) for m in (2, 4, 6)] == [8, 24, 48])

c3 = lambda m: m * (m + 1) / (2 * (2 * m + 1))
sum_identity("c3 (2026 A 1a): sum n^2/((2n-1)(2n+1)) = n(n+1)/(2(2n+1))",
             lambda m: m**2 / ((2 * m - 1) * (2 * m + 1)), c3)
ok("c3: k(2k+3)+2(k+1) = 2k^2+5k+2 = (2k+1)(k+2)",
   sp.expand(k * (2 * k + 3) + 2 * (k + 1) - (2 * k**2 + 5 * k + 2)) == 0
   and sp.expand(2 * k**2 + 5 * k + 2 - (2 * k + 1) * (k + 2)) == 0)

ok("c4(1) (2026 B 1a): b = 4", sp.solve(sp.Eq(1 + 8, I(4) * 9 / b), b) == [4])
sum_identity("c4(2): sum of cubes = n^2(n+1)^2/4", lambda m: m**3, lambda m: m**2 * (m + 1) ** 2 / I(4))
ok("c4: k^2+4(k+1) = (k+2)^2", sp.expand(k**2 + 4 * (k + 1) - (k + 2) ** 2) == 0)

# ---------- Self-check ----------
ok("q4: c = 1", sp.solve(sp.Eq(2 + 4 + 6, 3 * (3 + C)), C) == [1])
ok("q5: S10 - S4 = 385 - 30 = 355",
   sq(10) == 385 and sq(4) == 30 and sum(j * j for j in range(5, 11)) == 355)

print(f"\n{count} checks passed")
