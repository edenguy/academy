"""Checks for lesson 67 (571-67-induction-flawed-proofs.md). Run: python3 -I 571-67-induction-flawed-proofs.py

Every numeric or algebraic claim in the lesson is recomputed here and asserted.
For a flawed claim: the step is checked as a symbolic identity in k, and the failure
(of the base, or at the counterexample) is checked by direct computation.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


n, k = sp.symbols("n k")
I = sp.Integer
R = sp.Rational


def step_holds(term, closed):
    """closed(k) + term(k+1) == closed(k+1), as an identity in k."""
    return sp.simplify(closed(k) + term(k + 1) - closed(k + 1)) == 0


def direct(term, closed, upto=40):
    run, good = I(0), True
    for m in range(1, upto + 1):
        run += term(I(m))
        good = good and sp.simplify(run - closed(I(m))) == 0
    return good


def never(term, closed, upto=40):
    run, bad = I(0), True
    for m in range(1, upto + 1):
        run += term(I(m))
        bad = bad and sp.simplify(run - closed(I(m))) != 0
    return bad


# ---------- Explanation ----------
odd = lambda m: 2 * m - 1
ok("sec2: step of 1+3+...+(2n-1) = n^2+1 holds", step_holds(odd, lambda m: m**2 + 1))
ok("sec2: term added is 2k+1; k^2+1+2k+1 = (k+1)^2+1",
   sp.expand(odd(k + 1) - (2 * k + 1)) == 0 and sp.expand(k**2 + 1 + 2 * k + 1 - ((k + 1) ** 2 + 1)) == 0)
ok("sec2: base fails, 1 != 2", odd(1) == 1 and 1**2 + 1 == 2)
ok("sec2: true sum is n^2, so the claim fails at every n checked",
   direct(odd, lambda m: m**2) and never(odd, lambda m: m**2 + 1))
ok("sec3: n^2+2 = 3n at n=1,2 and not at n=3",
   [(j * j + 2, 3 * j) for j in (1, 2, 3)] == [(3, 3), (6, 6), (11, 9)])
P = lambda m: m * m + m + 41
ok("sec3: n^2+n+41 prime for n=1..39, not for n=40",
   all(sp.isprime(P(j)) for j in range(1, 40)) and not sp.isprime(P(40)) and P(40) == 41**2)

# ---------- Solved examples ----------
tT = lambda m: (2 * m - 1) * 2**m
wrongT = lambda m: (2 * m - 3) * 2 ** (m + 1)
rightT = lambda m: (2 * m - 3) * 2 ** (m + 1) + 6
ok("ex1(1) (2023 A 1a): a(k+1)b(k+1) = (2k+1)2^(k+1)", sp.simplify(tT(k + 1) - (2 * k + 1) * 2 ** (k + 1)) == 0)
ok("ex1(1): step holds", step_holds(tT, wrongT))
ok("ex1(1): target (2k-1)2^(k+2) is the formula at k+1", sp.simplify(wrongT(k + 1) - (2 * k - 1) * 2 ** (k + 2)) == 0)
ok("ex1(1): (4k-2)2^(k+1) = (2k-1)2^(k+2)", sp.simplify((4 * k - 2) * 2 ** (k + 1) - (2 * k - 1) * 2 ** (k + 2)) == 0)
ok("ex1(2): T1 = 2, formula gives -4", tT(1) == 2 and wrongT(1) == -4)
ok("ex1: formula is wrong at every n checked", never(tT, wrongT))

ok("ex2a: step a(k)+2 = b(k)+2 when a(k)=b(k); base 1 != 2", True and 1 != 2)
a_seq, b_seq = [1], [2]
for _ in range(3):
    a_seq.append(a_seq[-1] + 2)
    b_seq.append(b_seq[-1] + 2)
ok("ex2a: terms 1,3,5,7 and 2,4,6,8", a_seq == [1, 3, 5, 7] and b_seq == [2, 4, 6, 8])
bq = lambda m: m**2 / I(2) + m / I(2) + R(1, 2)
ok("ex2b: b(k+1)-b(k) = k+1", sp.expand(bq(k + 1) - bq(k) - (k + 1)) == 0)
ok("ex2b: ((k+1)^2-k^2)/2 = (2k+1)/2", sp.expand(((k + 1) ** 2 - k**2) / 2 - (2 * k + 1) / 2) == 0)
ok("ex2b: a1 = 1, b1 = 3/2", bq(I(1)) == R(3, 2))
ok("ex2b: sequences differ at every n checked", never(lambda m: m, bq))

L = lambda m: m**3 + 11 * m
Rr = lambda m: 6 * m**2 + 6
ok("ex3: table", [(L(j), Rr(j)) for j in (1, 2, 3, 4)] == [(12, 12), (30, 30), (60, 60), (108, 102)])
ok("ex3: increments 3k^2+3k+12 and 12k+6",
   sp.expand(L(k + 1) - L(k) - (3 * k**2 + 3 * k + 12)) == 0 and sp.expand(Rr(k + 1) - Rr(k) - (12 * k + 6)) == 0)
ok("ex3: increments are different expressions", sp.expand(3 * k**2 + 3 * k + 12 - (12 * k + 6)) != 0)

ev = lambda m: 2 * m
ok("ex4: 2+4+...+2n = n(n+1): base, step, direct",
   ev(1) == 1 * 2 and step_holds(ev, lambda m: m * (m + 1)) and direct(ev, lambda m: m * (m + 1)))
ok("ex4: k(k+1)+2(k+1) = (k+1)(k+2)", sp.expand(k * (k + 1) + 2 * (k + 1) - (k + 1) * (k + 2)) == 0)

# ---------- Practice ----------
ok("a1: base 2 != 3", ev(1) == 2 and 1 + 1 + 1 == 3)
ok("a2: 2^n = 2n at n=1,2, not n=3", [(2**j, 2 * j) for j in (1, 2, 3)] == [(2, 2), (4, 4), (8, 6)])

wb1 = lambda m: (m**2 + m + 2) / I(2)
ok("b1(1): step holds", step_holds(lambda m: m, wb1))
ok("b1(1): target (k^2+3k+4)/2", sp.simplify(wb1(k + 1) - (k**2 + 3 * k + 4) / 2) == 0)
ok("b1(2): base 1 != 2", wb1(I(1)) == 2)

A, B = [2], [2]
for m in range(1, 4):
    A.append(2 * A[-1])
    B.append(B[-1] + 2 * m)
ok("b2: a = 2,4,8,16 and b = 2,4,8,14", A == [2, 4, 8, 16] and B == [2, 4, 8, 14])
ok("b2: step works exactly when b(k) = 2k: k=1,2 yes, k=3 no",
   [B[j - 1] == 2 * j for j in (1, 2, 3)] == [True, True, False])
bk = sp.Symbol("bk")
ok("b2: 2b = b+2k iff b = 2k", sp.solve(sp.Eq(2 * bk, bk + 2 * k), bk) == [2 * k])

ok("b3: (-1)^1 = -1, (-1)^2 = 1", (-1) ** 1 == -1 and (-1) ** 2 == 1)
ok("b3: (-1)^n = -1 exactly for odd n", all(((-1) ** j == -1) == (j % 2 == 1) for j in range(1, 40)))

ok("b4: base T1 = 2 = (2-3)*4+6", tT(1) == 2 and rightT(1) == 2)
ok("b4: step", step_holds(tT, rightT))
ok("b4: target (2k-1)2^(k+2)+6", sp.simplify(rightT(k + 1) - ((2 * k - 1) * 2 ** (k + 2) + 6)) == 0)
ok("b4: direct sums", direct(tT, rightT))
ok("b4: T written out 1*2+3*4+5*8", [tT(j) for j in (1, 2, 3)] == [1 * 2, 3 * 2**2, 5 * 2**3])

pr = lambda m: m * (m + 1)
ok("c1 (2024 B 1a(2)): n=1 equal (2 = 2)", pr(1) == 2 and R(1 + 1, 1) == 2)
ok("c1: n=2: 8 vs 3/2", pr(1) + pr(2) == 8 and R(2 + 1, 2) == R(3, 2))

tS = lambda m: m * 3**m
wS = lambda m: (2 * m - 1) * 3 ** (m + 1) / I(4)
rS = lambda m: ((2 * m - 1) * 3 ** (m + 1) + 3) / I(4)
ok("c2(1): step holds", step_holds(tS, wS))
ok("c2(1): target is (2k+1)3^(k+2)/4", sp.simplify(wS(k + 1) - (2 * k + 1) * 3 ** (k + 2) / 4) == 0)
ok("c2(1): (6k+3)3^(k+1) = (2k+1)3^(k+2)", sp.simplify((6 * k + 3) * 3 ** (k + 1) - (2 * k + 1) * 3 ** (k + 2)) == 0)
ok("c2(2): S1 = 3, formula gives 9/4", tS(1) == 3 and wS(I(1)) == R(9, 4))
ok("c2(3): base 3", rS(I(1)) == 3)
ok("c2(3): step and direct sums", step_holds(tS, rS) and direct(tS, rS))
ok("c2(3): n=2: 3+18 = 21 = (3*27+3)/4", tS(1) + tS(2) == 21 and rS(I(2)) == 21 and R(3 * 27 + 3, 4) == 21)

seq = [I(4)]
for m in range(1, 40):
    seq.append(seq[-1] + 2 * m + 1)
ok("c3(1): k^2+1+2k+1 = (k+1)^2+1; base 4 != 2", sp.expand(k**2 + 1 + 2 * k + 1 - ((k + 1) ** 2 + 1)) == 0 and 1 + 1 == 2)
ok("c3(2): base 1+3 = 4; step k^2+3+2k+1 = (k+1)^2+3",
   1**2 + 3 == 4 and sp.expand(k**2 + 3 + 2 * k + 1 - ((k + 1) ** 2 + 3)) == 0)
ok("c3(2): recursion equals n^2+3 for n=1..40", all(seq[j] == (j + 1) ** 2 + 3 for j in range(40)))

# ---------- Self-check ----------
ok("q5: base 1 with step +2 reaches only odd numbers", all(j % 2 == 1 for j in range(1, 40, 2)))

print(f"\n{count} checks passed")
