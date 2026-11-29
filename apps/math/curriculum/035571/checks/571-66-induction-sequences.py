"""Checks for lesson 66 (571-66-induction-sequences.md). Run: python3 -I 571-66-induction-sequences.py

Every numeric or algebraic claim in the lesson is recomputed here and asserted.
For each "recursion equals formula" claim: the base case, the inductive step (as a
symbolic identity in k) and a direct run of the recursion against the formula for many n.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


n, k, q, a1, A = sp.symbols("n k q a1 A")
I = sp.Integer
R = sp.Rational


def run(first, rule, terms):
    """First `terms` terms of the sequence x_1 = first, x_{m+1} = rule(x_m, m)."""
    out = [sp.nsimplify(first)]
    for m in range(1, terms):
        out.append(sp.simplify(rule(out[-1], I(m))))
    return out


def equiv(label, first, rule, formula, upto=40):
    """Sequence x_1 = first, x_{m+1} = rule(x_m, m) against formula(m)."""
    ok(f"{label}: base", sp.simplify(first - formula(I(1))) == 0)
    ok(f"{label}: step rule(formula(k), k) = formula(k+1)",
       sp.simplify(rule(formula(k), k) - formula(k + 1)) == 0)
    seq = run(first, rule, upto)
    ok(f"{label}: recursion equals formula for n=1..{upto}",
       all(sp.simplify(seq[j] - formula(I(j + 1))) == 0 for j in range(upto)))


# ---------- Explanation ----------
f1 = lambda m: m**2 + 1
r1 = lambda x, m: x + 2 * m + 1
ok("sec1: first terms 2, 5, 10, 17", run(I(2), r1, 4) == [2, 5, 10, 17] and [f1(j) for j in (1, 2, 3, 4)] == [2, 5, 10, 17])
equiv("sec2: a1=2, a(n+1)=a(n)+2n+1 -> n^2+1", I(2), r1, f1)
ok("sec2: k^2+1+2k+1 = (k+1)^2+1", sp.expand(k**2 + 1 + 2 * k + 1 - ((k + 1) ** 2 + 1)) == 0)
ok("sec3: a1*q^0 = a1", a1 * q**0 == a1)
ok("sec3: a1*q^(k-1)*q = a1*q^k", sp.simplify(a1 * q ** (k - 1) * q - a1 * q**k) == 0)
for qq, aa in ((I(2), I(3)), (R(1, 2), I(5)), (I(-3), R(2, 7))):
    equiv(f"sec3: geometric a1={aa}, q={qq}", aa, lambda x, m, qq=qq: x * qq, lambda m, qq=qq, aa=aa: aa * qq ** (m - 1), upto=15)
g = lambda m: m**2 + 2 * m
ok("sec5: a1 = 3", g(1) == 3)
ok("sec5: a(n+1)-a(n) = 2n+3", sp.expand(g(n + 1) - g(n) - (2 * n + 3)) == 0)

# ---------- Solved examples ----------
rb = lambda x, m: x + 2 * m + 3
ok("ex1: a1, a2, a5 = 3, 8, 35", [g(j) for j in (1, 2, 5)] == [3, 8, 35])
ok("ex1: b1..b5 = 3, 8, 15, 24, 35", run(I(3), rb, 5) == [3, 8, 15, 24, 35])
ok("ex1: increments 5, 7, 9, 11", [2 * j + 3 for j in (1, 2, 3, 4)] == [5, 7, 9, 11])
equiv("ex1 (appendix ex. 3)", I(3), rb, g)
ok("ex1: k^2+2k+2k+3 = k^2+4k+3 = (k+1)^2+2(k+1)",
   sp.expand(k**2 + 2 * k + 2 * k + 3 - (k**2 + 4 * k + 3)) == 0 and sp.expand(g(k + 1) - (k**2 + 4 * k + 3)) == 0)

equiv("ex2: a1=1, a(n+1)=2a(n)+1 -> 2^n-1", I(1), lambda x, m: 2 * x + 1, lambda m: 2**m - 1)
ok("ex2: first terms 1, 3, 7, 15", run(I(1), lambda x, m: 2 * x + 1, 4) == [1, 3, 7, 15])
ok("ex2: 2(2^k-1)+1 = 2^(k+1)-1", sp.simplify(2 * (2**k - 1) + 1 - (2 ** (k + 1) - 1)) == 0)

h = lambda m: m / (m + 1)
ok("ex3a: a1 = 1/2", h(I(1)) == R(1, 2))
ok("ex3a: a(n+1)-a(n) = 1/((n+1)(n+2))", sp.simplify(h(n + 1) - h(n) - 1 / ((n + 1) * (n + 2))) == 0)
ok("ex3a: (n+1)^2 - n(n+2) = 1", sp.expand((n + 1) ** 2 - n * (n + 2)) == 1)
equiv("ex3b", R(1, 2), lambda x, m: x + 1 / ((m + 1) * (m + 2)), h)
ok("ex3b: k(k+2)+1 = (k+1)^2", sp.expand(k * (k + 2) + 1 - (k + 1) ** 2) == 0)
ok("ex3: b_n is the sum of 1/(j(j+1))",
   all(sum(R(1, j * (j + 1)) for j in range(1, m + 1)) == h(I(m)) for m in range(1, 30)))

S = lambda m: a1 * (q**m - 1) / (q - 1)
ok("ex4: base S1 = a1", sp.simplify(S(1) - a1) == 0)
ok("ex4: step S(k)+a1 q^k = S(k+1)", sp.simplify(S(k) + a1 * q**k - S(k + 1)) == 0)
ok("ex4: numerator q^k-1+q^(k+1)-q^k = q^(k+1)-1",
   sp.simplify((q**k - 1) + q**k * (q - 1) - (q ** (k + 1) - 1)) == 0)
ok("ex4: direct sums for q=3, a1=2",
   all(sum(2 * I(3) ** (j - 1) for j in range(1, m + 1)) == S(m).subs({a1: 2, q: 3}) for m in range(1, 20)))

# ---------- Practice ----------
ra = lambda x, m: x + 2 * m + 1
ok("a1: first five terms 1, 4, 9, 16, 25", run(I(1), ra, 5) == [1, 4, 9, 16, 25])
ok("a1: increments 3, 5, 7, 9", [2 * j + 1 for j in (1, 2, 3, 4)] == [3, 5, 7, 9])
ok("a2: base 3^1+2 = 5", 3**1 + 2 == 5)
p = lambda m: m**2 + 3 * m
ok("a3: a1 = 4 and a(n+1)-a(n) = 2n+4", p(1) == 4 and sp.expand(p(n + 1) - p(n) - (2 * n + 4)) == 0)
ok("a4: 3, 6, 12, 24 both ways",
   run(I(3), lambda x, m: 2 * x, 4) == [3, 6, 12, 24] and [3 * 2 ** (j - 1) for j in (1, 2, 3, 4)] == [3, 6, 12, 24])

equiv("b1: n^2", I(1), ra, lambda m: m**2)
equiv("b2: 3^n+2", I(5), lambda x, m: 3 * x - 4, lambda m: 3**m + 2)
ok("b2: 3(3^k+2)-4 = 3^(k+1)+2", sp.simplify(3 * (3**k + 2) - 4 - (3 ** (k + 1) + 2)) == 0)
equiv("b3: 1/(n+1)", R(1, 2), lambda x, m: x / (x + 1), lambda m: 1 / (m + 1))
ok("b3: 1/(k+1)+1 = (k+2)/(k+1)", sp.simplify(1 / (k + 1) + 1 - (k + 2) / (k + 1)) == 0)
tri = lambda m: m * (m + 1) / I(2)
equiv("b4(1): n(n+1)/2", I(1), lambda x, m: x + m + 1, tri)
ok("b4(1): k(k+1)/2+(k+1) = (k+1)(k/2+1)", sp.simplify(tri(k) + (k + 1) - (k + 1) * (k / 2 + 1)) == 0)
ok("b4(2): b100 = 5050", run(I(1), lambda x, m: x + m + 1, 100)[-1] == 5050 and tri(100) == 5050)

cA = lambda m: A * (1 - 1 / I(2) ** m)
ok("c1 (2023 B 1a): base A/2", sp.simplify(A / 2 - cA(1)) == 0)
ok("c1: step", sp.simplify(cA(k) + A / 2 ** (k + 1) - cA(k + 1)) == 0)
ok("c1: 1/2^k = 2/2^(k+1)", sp.simplify(1 / 2**k - 2 / 2 ** (k + 1)) == 0)
ok("c1: direct sums for n=1..30",
   all(sp.simplify(sum(A / I(2) ** j for j in range(1, m + 1)) - cA(m)) == 0 for m in range(1, 31)))
ok("c1: ratio of neighbours 1/2", sp.simplify((A / 2 ** (n + 1)) / (A / 2**n)) == R(1, 2))
ok("c1: geometric sum formula gives A(1-1/2^n)",
   sp.simplify((A / 2) * (R(1, 2) ** n - 1) / (R(1, 2) - 1) - A * (1 - R(1, 2) ** n)) == 0)
ok("c1: A=0 gives 0 on both sides", cA(5).subs(A, 0) == 0)

rc = lambda x, m: 3 * x + 2
equiv("c2(1): 3^n-1", I(2), rc, lambda m: 3**m - 1)
ok("c2(1): 3(3^k-1)+2 = 3^(k+1)-1", sp.simplify(3 * (3**k - 1) + 2 - (3 ** (k + 1) - 1)) == 0)
ok("c2(2): b(n+1)/b(n) = 3, b1 = 3", sp.simplify(3 ** (n + 1) / 3**n) == 3 and run(I(2), rc, 1)[0] + 1 == 3)
six = run(I(2), rc, 6)
ok("c2(3): terms 2, 8, 26, 80, 242, 728", six == [2, 8, 26, 80, 242, 728])
ok("c2(3): 3^6-1 = 728, b-sum 1092, answer 1086",
   3**6 - 1 == 728 and I(3) * 728 / 2 == 1092 and sum(six) == 1086 and sum(x + 1 for x in six) == 1092)

# ---------- Self-check ----------
ok("q3: formula gives 3, not 4", g(1) == 3 and sp.expand(g(k) + 2 * k + 3 - g(k + 1)) == 0)
ok("q4: 5*2^(n-1): a1 = 5, ratio 2", 5 * 2**0 == 5 and sp.simplify(5 * 2**n / (5 * 2 ** (n - 1))) == 2)

print(f"\n{count} checks passed")
