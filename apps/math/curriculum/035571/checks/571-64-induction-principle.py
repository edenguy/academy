"""Checks for lesson 64 (571-64-induction-principle.md). Run: python3 -I 571-64-induction-principle.py

Every numeric or algebraic claim in the lesson is recomputed here and asserted.
For each identity: the base case, the inductive step (as a symbolic identity in k)
and a direct numeric comparison for many n.
"""
import sympy as sp
from fractions import Fraction as F

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


n, k = sp.symbols("n k", positive=True)


def sum_identity(label, term, closed, upto=60):
    """term(n) is the n-th term, closed(n) the claimed sum of the first n terms."""
    ok(f"{label}: base n=1", sp.simplify(term(sp.Integer(1)) - closed(sp.Integer(1))) == 0)
    ok(f"{label}: step closed(k)+term(k+1)=closed(k+1)",
       sp.simplify(closed(k) + term(k + 1) - closed(k + 1)) == 0)
    run = sp.Integer(0)
    good = True
    for m in range(1, upto + 1):
        run += term(sp.Integer(m))
        good = good and sp.simplify(run - closed(sp.Integer(m))) == 0
    ok(f"{label}: direct sums n=1..{upto}", good)


def prod_identity(label, factor, closed, upto=60):
    ok(f"{label}: base n=1", sp.simplify(factor(sp.Integer(1)) - closed(sp.Integer(1))) == 0)
    ok(f"{label}: step closed(k)*factor(k+1)=closed(k+1)",
       sp.simplify(closed(k) * factor(k + 1) - closed(k + 1)) == 0)
    run = sp.Integer(1)
    good = True
    for m in range(1, upto + 1):
        run *= factor(sp.Integer(m))
        good = good and sp.simplify(run - closed(sp.Integer(m))) == 0
    ok(f"{label}: direct products n=1..{upto}", good)


# ---------- Explanation ----------
ok("sec1: n^2+n = n(n+1)", sp.expand(n**2 + n - n * (n + 1)) == 0)
ok("sec1: n^2+n even for n=1..200", all((m * m + m) % 2 == 0 for m in range(1, 201)))
ok("sec2: values 43, 47, 53", [m * m + m + 41 for m in (1, 2, 3)] == [43, 47, 53])
ok("sec2: n^2+n+41 prime for n=1..39", all(sp.isprime(m * m + m + 41) for m in range(1, 40)))
ok("sec2: n=40 gives 1681 = 41^2", 40**2 + 40 + 41 == 1681 == 41**2)
ok("sec2: 1681 not prime", not sp.isprime(1681))
sum_identity("sec4: 1+3+..+(2n-1)=n^2", lambda m: 2 * m - 1, lambda m: m**2)
ok("sec4: k^2+2k+1=(k+1)^2", sp.expand(k**2 + 2 * k + 1 - (k + 1) ** 2) == 0)
ok("sec5: last term 2(k+1)-1 = 2k+1", sp.expand(2 * (k + 1) - 1 - (2 * k + 1)) == 0)
ok("prior: n=3 gives 1+3+5", sum(2 * m - 1 for m in (1, 2, 3)) == 1 + 3 + 5 == 9)

# ---------- Solved examples ----------
sum_identity("ex1: 1+2+..+n=n(n+1)/2", lambda m: m, lambda m: m * (m + 1) / 2)
ok("ex1: (k+1)(k/2+1)=(k+1)(k+2)/2",
   sp.simplify((k + 1) * (k / 2 + 1) - (k + 1) * (k + 2) / 2) == 0)

prod_identity("ex2: prod (1-1/(n+1)) = 1/(n+1)",
              lambda m: 1 - sp.Integer(1) / (m + 1), lambda m: sp.Integer(1) / (m + 1))
ok("ex2: 1-1/(k+2) = (k+1)/(k+2)", sp.simplify(1 - 1 / (k + 2) - (k + 1) / (k + 2)) == 0)

sum_identity("ex3 (2024 B 1a(1)): sum 1/(n(n+1)) = n/(n+1)",
             lambda m: sp.Integer(1) / (m * (m + 1)), lambda m: m / (m + 1))
ok("ex3: k(k+2)+1 = (k+1)^2", sp.expand(k * (k + 2) + 1 - (k + 1) ** 2) == 0)

sum_identity("ex4: 3+7+..+(4n-1)=n(2n+1)", lambda m: 4 * m - 1, lambda m: m * (2 * m + 1))
ok("ex4: new term 4(k+1)-1 = 4k+3", sp.expand(4 * (k + 1) - 1 - (4 * k + 3)) == 0)
ok("ex4: rhs (k+1)(2(k+1)+1) = (k+1)(2k+3)",
   sp.expand((k + 1) * (2 * (k + 1) + 1) - (k + 1) * (2 * k + 3)) == 0)
ok("ex4: the wrong statement fails already at k=1 (3+2 != 2*5)", 3 + (1 + 1) != (1 + 1) * (2 + 3))

# ---------- Practice ----------
ok("a1: n=1,2,3 both sides 2, 6, 12",
   [sum(2 * j for j in range(1, m + 1)) for m in (1, 2, 3)] == [2, 6, 12] == [m * (m + 1) for m in (1, 2, 3)])
sum_identity("a2: 5+9+..+(4n+1)=n(2n+3)", lambda m: 4 * m + 1, lambda m: m * (2 * m + 3))
ok("a2: new term 4k+5, rhs (k+1)(2k+5)",
   sp.expand(4 * (k + 1) + 1 - (4 * k + 5)) == 0
   and sp.expand((k + 1) * (2 * (k + 1) + 3) - (k + 1) * (2 * k + 5)) == 0)
ok("a3(1): 3(k+1)-2 = 3k+1", sp.expand(3 * (k + 1) - 2 - (3 * k + 1)) == 0)
ok("a3(2): (2(k+1)-1)(2(k+1)+1) = (2k+1)(2k+3)",
   sp.expand((2 * (k + 1) - 1) * (2 * (k + 1) + 1) - (2 * k + 1) * (2 * k + 3)) == 0)
sum_identity("b1: 2+4+..+2n=n(n+1)", lambda m: 2 * m, lambda m: m * (m + 1))
sum_identity("b2: 1+4+..+(3n-2)=n(3n-1)/2", lambda m: 3 * m - 2, lambda m: m * (3 * m - 1) / 2)
ok("b2: 3k^2+5k+2 = (k+1)(3k+2)", sp.expand(3 * k**2 + 5 * k + 2 - (k + 1) * (3 * k + 2)) == 0)
ok("b2: k(3k-1)+2(3k+1) = 3k^2+5k+2", sp.expand(k * (3 * k - 1) + 2 * (3 * k + 1) - (3 * k**2 + 5 * k + 2)) == 0)
sum_identity("b3: 2+..+2^n=2^(n+1)-2", lambda m: sp.Integer(2) ** m, lambda m: sp.Integer(2) ** (m + 1) - 2)
ok("b4: n^2-n+11 prime for n=1..10", all(sp.isprime(m * m - m + 11) for m in range(1, 11)))
ok("b4: n=11 gives 121 = 11^2, not prime", 11**2 - 11 + 11 == 121 == 11**2 and not sp.isprime(121))

prod_identity("c1 (2022 winter 1b(1)): prod (1+1/n) = n+1",
              lambda m: 1 + sp.Integer(1) / m, lambda m: m + 1)
p = F(1)
for j in range(2, 100):
    p *= 1 + F(1, j)
ok("c1(2): product from 1+1/2 to 1+1/99 equals 50", p == 50 == F(100, 2))

sum_identity("c2 (2024 A 1a): 4+13+..+(5n^2+3n)/2 = n(n+1)(5n+7)/6",
             lambda m: (5 * m**2 + 3 * m) / sp.Integer(2), lambda m: m * (m + 1) * (5 * m + 7) / sp.Integer(6))
ok("c2: first two terms are 4 and 13", [(5 * m * m + 3 * m) // 2 for m in (1, 2)] == [4, 13])
ok("c2: new term (k+1)(5k+8)/2",
   sp.expand(5 * (k + 1) ** 2 + 3 * (k + 1) - (k + 1) * (5 * k + 8)) == 0)
ok("c2: k(5k+7)+3(5k+8) = 5k^2+22k+24 = (k+2)(5k+12)",
   sp.expand(k * (5 * k + 7) + 3 * (5 * k + 8) - (5 * k**2 + 22 * k + 24)) == 0
   and sp.expand(5 * k**2 + 22 * k + 24 - (k + 2) * (5 * k + 12)) == 0)

print(f"\n{count} checks passed")
