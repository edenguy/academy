"""Checks for lesson 01 (571-01-sequences-intro.md). Run: python3 -I 571-01-sequences-intro.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


n, k = sp.symbols("n k")
R = sp.Rational


def rec(first, step, m):
    """First m terms of a one-step recursion a_{i+1} = step(a_i, i)."""
    out = [first]
    for i in range(1, m):
        out.append(step(out[-1], i))
    return out


def nat_roots(expr):
    return sorted(r for r in sp.solve(expr, n) if r.is_integer and r > 0)


# ---------- Explanation ----------
a = n**2 + 1
ok("explain: n^2+1 first terms", [a.subs(n, i) for i in range(1, 6)] == [2, 5, 10, 17, 26])
ok("explain: a_10 = 101", a.subs(n, 10) == 101)
ok("explain: 50 is at place 7", nat_roots(a - 50) == [7])
ok("explain: 60 is not a term", nat_roots(a - 60) == [])
ok("explain: recursion 3,5,9,17", rec(3, lambda x, i: 2 * x - 1, 4) == [3, 5, 9, 17])
ok("explain: same rule from 1 is constant", rec(1, lambda x, i: 2 * x - 1, 4) == [1, 1, 1, 1])
ok("explain: a_{n+1}-a_n = 2n+1", sp.expand(a.subs(n, n + 1) - a - (2 * n + 1)) == 0)
ok("explain: n-3 signs", [i - 3 for i in range(1, 6)] == [-2, -1, 0, 1, 2])

# ---------- Solved examples ----------
a = n**2 - 3 * n
ok("ex1: first five terms", [a.subs(n, i) for i in range(1, 6)] == [-2, -2, 0, 4, 10])
ok("ex1: 40 at place 8", nat_roots(a - 40) == [8] and sp.factor(a - 40) == (n - 8) * (n + 5))
ok("ex1: 20 not a term (disc 89)", nat_roots(a - 20) == [] and sp.discriminant(a - 20, n) == 89)
ok("ex1: a_6 = 18, a_7 = 28", (a.subs(n, 6), a.subs(n, 7)) == (18, 28))

t = rec(3, lambda x, i: 2 * x - 1, 10)
ok("ex2: first five terms", t[:5] == [3, 5, 9, 17, 33])
ok("ex2: formula 2^n+1 matches", all(t[i - 1] == 2**i + 1 for i in range(1, 11)))
ok("ex2: step 2(2^n+1)-1 = 2^(n+1)+1", sp.simplify(2 * (2**n + 1) - 1 - (2 ** (n + 1) + 1)) == 0)
ok("ex2: a_10 = 1025", t[9] == 1025)

a = (2 * n + 1) / (n + 1)
ok("ex3: difference = 1/((n+1)(n+2))", sp.simplify(a.subs(n, n + 1) - a - 1 / ((n + 1) * (n + 2))) == 0)
ok("ex3: first terms", [a.subs(n, i) for i in range(1, 5)] == [R(3, 2), R(5, 3), R(7, 4), R(9, 5)])

ok("ex4: (-1)^n n", [(-1) ** i * i for i in range(1, 5)] == [-1, 2, -3, 4])
b = [1, 2]
while len(b) < 100:
    b.append(b[-1] - b[-2])
ok("ex4: eight terms", b[:8] == [1, 2, 1, -1, -2, -1, 1, 2])
ok("ex4: period 6", all(b[i] == b[i + 6] for i in range(94)))
ok("ex4: 100 = 6*16+4, b_100 = -1", 100 == 6 * 16 + 4 and b[99] == b[3] == -1)

a = n**2 - 6 * n
ok("ex5: first three", [a.subs(n, i) for i in range(1, 4)] == [-5, -8, -9])
ok("ex5: difference 2n-5", sp.expand(a.subs(n, n + 1) - a - (2 * n - 5)) == 0)
ok("ex5: minimum is a_3 = -9", min(a.subs(n, i) for i in range(1, 50)) == a.subs(n, 3) == -9)

# ---------- Practice ----------
a = n**2 + 2 * n
ok("A1", [a.subs(n, i) for i in range(1, 5)] == [3, 8, 15, 24] and a.subs(n, 20) == 440)
ok("A2", rec(2, lambda x, i: x + 3 * i, 5) == [2, 5, 11, 20, 32])
ok("A3", [R(12, i) for i in range(1, 5)] == [12, 6, 4, 3] and R(12, 16) == R(3, 4))
ok("A4", [(-2) ** i for i in range(1, 5)] == [-2, 4, -8, 16])
a = 20 - n**2
ok("A5: points", [a.subs(n, i) for i in range(1, 6)] == [19, 16, 11, 4, -5])
ok("A5: first below -100 is n=11", a.subs(n, 10) >= -100 and a.subs(n, 11) == -101)

a = n**2 - 8 * n + 3
ok("B1.1: 23 at n=10", nat_roots(a - 23) == [10])
ok("B1.2: -13 at n=4", nat_roots(a + 13) == [4])
ok("B1.3: 0 not a term (disc 52)", nat_roots(a) == [] and sp.discriminant(a, n) == 52)

a = (3 * n - 1) / (n + 2)
ok("B2.1: difference 7/((n+2)(n+3))", sp.simplify(a.subs(n, n + 1) - a - 7 / ((n + 2) * (n + 3))) == 0)
ok("B2.2: 3 - a_n = 7/(n+2)", sp.simplify(3 - a - 7 / (n + 2)) == 0)

ok("B3.1", rec(sp.Integer(1), lambda x, i: x / (x + 1), 4) == [1, R(1, 2), R(1, 3), R(1, 4)])
ok("B3.2: step keeps 1/n", sp.simplify((1 / n) / (1 / n + 1) - 1 / (n + 1)) == 0)

a4 = [(-1) ** i * R(i + 1, i) for i in range(1, 7)]
ok("B4.1", a4[:4] == [-2, R(3, 2), R(-4, 3), R(5, 4)])
ok("B4.3: even places decrease", a4[1] > a4[3] > a4[5] and a4[5] == R(7, 6))

a = n**2 - 10 * n
ok("B5.1: difference 2n-9", sp.expand(a.subs(n, n + 1) - a - (2 * n - 9)) == 0)
ok("B5.2: minimum a_5 = -25", min(a.subs(n, i) for i in range(1, 60)) == a.subs(n, 5) == -25)

c = rec(k, lambda x, i: sp.expand(3 - x), 50)
ok("C1.1", c[:4] == [k, 3 - k, k, 3 - k])
ok("C1.2: constant for k=1.5", sp.solve(sp.Eq(3 - k, k), k) == [R(3, 2)])
ok("C1.4: sum of 50 terms is 75", sp.expand(sum(c)) == 75)

a = (n + 4) / (2 * n - 1)
ok("C2.1: difference -9/((2n+1)(2n-1))", sp.simplify(a.subs(n, n + 1) - a + 9 / ((2 * n + 1) * (2 * n - 1))) == 0)
ok("C2.2: a_n - 1/2 = 9/(2(2n-1))", sp.simplify(a - R(1, 2) - 9 / (2 * (2 * n - 1))) == 0)
ok("C2.3: a_23 = 0.6, a_24 = 28/47 < 0.6", a.subs(n, 23) == R(3, 5) and a.subs(n, 24) == R(28, 47) < R(3, 5))

t = rec(sp.Integer(4), lambda x, i: x / 2 + 1, 12)
ok("C3.1", t[:4] == [4, 3, R(5, 2), R(9, 4)])
ok("C3.2: formula 2+2^(2-n)", all(t[i - 1] == 2 + R(2) ** (2 - i) for i in range(1, 13)))
ok("C3.3: difference -2^(1-n)", sp.simplify((2 + 2 ** (1 - n)) - (2 + 2 ** (2 - n)) + 2 ** (1 - n)) == 0)

# ---------- Comprehension check ----------
a = 3 * n**2 - 1
ok("Q2", a.subs(n, 4) == 47 and nat_roots(a - 74) == [5])
ok("Q3", rec(5, lambda x, i: 10 - 2 * x, 3) == [5, 0, 10])
a = n**2 - 6 * n + 15
ok("Q4", [a.subs(n, i) for i in range(1, 5)] == [10, 7, 6, 7])
ok("Q5", [(-1) ** (i + 1) * 3 for i in range(1, 5)] == [3, -3, 3, -3])
ok("Q6", 30 == 4 * 7 + 2 and [5, 1, -2, 0][(30 - 1) % 4] == 1)

print(f"\n{count} checks passed")
