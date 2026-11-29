"""Checks for lesson 30 (30-logarithms.md). Run: python3 -I 30-logarithms.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Convention: log_a(b) = x means a**x == b. A claimed value x is verified by raising the base to it
(exact arithmetic), and the logarithm laws are verified on symbolic exponents.
"""
import math
import sympy as sp

R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def is_log(a, b, x):
    """True when log_a(b) = x, i.e. a**x == b (exact)."""
    return sp.simplify(sp.sympify(a) ** sp.sympify(x) - sp.sympify(b)) == 0


def lg(a, b):
    """log_a(b) as a sympy number, by change of base through natural logs, simplified."""
    return sp.simplify(sp.log(sp.sympify(b)) / sp.log(sp.sympify(a)))


def approx(val, target, tol=6e-5):
    return abs(float(val) - target) < tol


# ---------- Explanation ----------
# section 1: definition examples
ok("expl log_2 8 = 3", is_log(2, 8, 3))
ok("expl log_3 (1/9) = -2", is_log(3, R(1, 9), -2))
ok("expl log_4 2 = 1/2", is_log(4, 2, R(1, 2)))
ok("expl log_8 4 = 2/3", is_log(8, 4, R(2, 3)))
ok("expl log_(1/2) 8 = -3", is_log(R(1, 2), 8, -3))
ok("expl log_10 1000 = 3, log_10 0.01 = -2", is_log(10, 1000, 3) and is_log(10, R(1, 100), -2))
ok("expl log_a 1 = 0 and log_a a = 1 (a=7)", is_log(7, 1, 0) and is_log(7, 7, 1))
ok("expl a^(log_a b) = b: 2^(log_2 5) = 5", sp.simplify(2 ** lg(2, 5) - 5) == 0)
ok("expl log_a(a^k) = k for k=-3/2 (a=4): 4^(-3/2) = 1/8 and log_4(1/8) = -3/2", is_log(4, R(1, 8), R(-3, 2)))
# base 1 has no logarithm: 1**x is 1 for every x
ok("expl base 1: 1**x = 1 for x in {-2, 0, 3, 1/2}", all(sp.Integer(1) ** x == 1 for x in (-2, 0, 3, R(1, 2))))
# negative base: (-2)**x is not real for x=1/2
ok("expl negative base: (-2)^(1/2) is not real", not sp.sqrt(-2).is_real)

# section 3: laws (symbolic exponents x = log_a m, y = log_a n)
x, y, k, a = sp.symbols("x y k a", positive=True)
ok("expl product: a^x * a^y = a^(x+y)", sp.simplify(a**x * a**y - a ** (x + y)) == 0)
ok("expl quotient: a^x / a^y = a^(x-y)", sp.simplify(a**x / a**y - a ** (x - y)) == 0)
ok("expl power: (a^x)^k = a^(kx)", sp.simplify((a**x) ** k - a ** (k * x)) == 0)
ok("expl root: n-th root of a^x = a^(x/n), n=5, x=3 (a=2)", sp.simplify(sp.root(2**3, 5) - 2 ** R(3, 5)) == 0)
ok("expl log_a(1/m) = -log_a m: log_2(1/8) = -3", is_log(2, R(1, 8), -3))
# numeric instance of each law with base 3: m=9, n=27
ok("expl product instance: log_3(9*27) = 2+3", is_log(3, 9 * 27, 5))
ok("expl quotient instance: log_3(27/9) = 3-2", is_log(3, R(27, 9), 1))
ok("expl power instance: log_3(9^3) = 3*2", is_log(3, 9**3, 6))
ok("expl root instance: log_3(cbrt 27) = 3/3 = 1", is_log(3, sp.root(27, 3), 1))
# domain: log_3((x-1)x) vs log_3 x + log_3(x-1); at x = -2 the left is defined, the right is not
ok("expl domain: x(x-1) > 0 at x=-2 (value 6) but x-1 = -3 < 0", (-2) * (-2 - 1) == 6 and (-2 - 1) < 0)
# wrong law: log(m+n) != log m + log n
ok("expl wrong law: log_2(4+4) = 3 but log_2 4 + log_2 4 = 4", is_log(2, 8, 3) and not is_log(2, 8, 4))

# section 4: change of base, symbolic
b_, c_ = sp.symbols("b c", positive=True)
ok("expl change of base: with p=log_a b (so b=a^p), log_c b = p*log_c a, hence p = log_c b / log_c a",
   sp.simplify(sp.expand_log(sp.log(a**sp.Symbol('p', positive=True)), force=True) / sp.log(a) - sp.Symbol('p', positive=True)) == 0)
ok("expl log_a b * log_b a = 1 numeric: log_8 2 * log_2 8 = (1/3)*3", is_log(8, 2, R(1, 3)) and is_log(2, 8, 3) and R(1, 3) * 3 == 1)
ok("expl log_(a^k) b = (1/k) log_a b: log_9 27 = (1/2)*3 = 3/2", is_log(9, 27, R(3, 2)) and is_log(3, 27, 3))
ok("expl log_4 8 = 3/2 via base 2: (log_2 8)/(log_2 4) = 3/2", is_log(4, 8, R(3, 2)) and R(3, 2) == R(3) / R(2))
ok("expl calculator: log_2 5 = log10 5 / log10 2 ~ 2.3219", approx(math.log10(5) / math.log10(2), 2.3219))
ok("expl log10 2 ~ 0.30103 and log10 5 ~ 0.69897", approx(math.log10(2), 0.30103) and approx(math.log10(5), 0.69897))

# ---------- Solved examples ----------
# Ex 1 [original]: compute logarithms
ok("ex1 log_2 32 = 5", is_log(2, 32, 5))
ok("ex1 log_3 (1/27) = -3", is_log(3, R(1, 27), -3))
ok("ex1 log_25 5 = 1/2", is_log(25, 5, R(1, 2)))
ok("ex1 log_8 4 = 2/3", is_log(8, 4, R(2, 3)))
ok("ex1 log_(1/4) 8 = -3/2", is_log(R(1, 4), 8, R(-3, 2)))
ok("ex1 log_9 (cbrt 3) = 1/6", is_log(9, sp.root(3, 3), R(1, 6)))
ok("ex1 log_5 1 = 0, log_7 7 = 1", is_log(5, 1, 0) and is_log(7, 7, 1))

# Ex 2 [original]: evaluate with the laws
ok("ex2 log_6 4 + log_6 9 = 2", is_log(6, 4 * 9, 2))
ok("ex2 log_2 40 - log_2 5 = 3", is_log(2, R(40, 5), 3))
ok("ex2 2 log_3 6 - log_3 4 = 2", is_log(3, R(36, 4), 2))
ok("ex2 (1/2) log_2 36 - log_2 3 = 1", is_log(2, sp.sqrt(36) / 3, 1))
ok("ex2 log_3 sqrt(27) = 3/2", is_log(3, sp.sqrt(27), R(3, 2)))

# Ex 3 [original]: express through p = log_a 2, q = log_a 3  (a symbolic; exponents as formal variables)
p, q = sp.symbols("p q")


def expo(m):
    """log_a(m) for m = 2^i * 3^j, as a combination of p and q."""
    m = sp.Rational(m)
    num, den = m.p, m.q
    i = sp.multiplicity(2, num) - sp.multiplicity(2, den)
    j = sp.multiplicity(3, num) - sp.multiplicity(3, den)
    rest = m / (sp.Integer(2)**i * sp.Integer(3)**j)
    assert rest == 1, "not of the form 2^i 3^j"
    return i * p + j * q


ok("ex3 log_a 18 = p + 2q", sp.expand(expo(18) - (p + 2 * q)) == 0)
ok("ex3 log_a (3/2) = q - p", sp.expand(expo(R(3, 2)) - (q - p)) == 0)
ok("ex3 log_a (3/4) = q - 2p", sp.expand(expo(R(3, 4)) - (q - 2 * p)) == 0)
ok("ex3 log_a sqrt(12) = (2p+q)/2", sp.expand(expo(12) / 2 - (2 * p + q) / 2) == 0)
ok("ex3 log_a (8/9) = 3p - 2q", sp.expand(expo(R(8, 9)) - (3 * p - 2 * q)) == 0)
ok("ex3 log_a (1/(2*sqrt3)) = -p - q/2", sp.expand(-(expo(2) + expo(3) / 2) - (-p - q / 2)) == 0)
# numeric instance a = 10: p ~ 0.30103, q ~ 0.47712 ; check 18, 3/2, 3/4
P, Q = math.log10(2), math.log10(3)
ok("ex3 numeric (a=10): log 18 = p+2q", approx(math.log10(18), P + 2 * Q))
ok("ex3 numeric (a=10): log 1.5 = q-p", approx(math.log10(1.5), Q - P))
ok("ex3 numeric (a=10): log 0.75 = q-2p", approx(math.log10(0.75), Q - 2 * P))
ok("ex3 numeric (a=10): log sqrt12 = (2p+q)/2", approx(math.log10(math.sqrt(12)), (2 * P + Q) / 2))

# Ex 4 [original]: change of base
ok("ex4 log_4 32 = 5/2", is_log(4, 32, R(5, 2)) and R(5) / R(2) == R(5, 2))
ok("ex4 log_27 9 = 2/3", is_log(27, 9, R(2, 3)))
ok("ex4 log_2 3 * log_3 4 * log_4 5 * log_5 8 = 3",
   sp.simplify(lg(2, 3) * lg(3, 4) * lg(4, 5) * lg(5, 8) - 3) == 0)
ok("ex4 log_2 5 ~ 2.3219 (calculator, base 10)", approx(math.log10(5) / math.log10(2), 2.3219))
ok("ex4 2^2.3219 ~ 5", abs(2**2.3219 - 5) < 1e-3)

# Ex 5 [original]: given log_a b = 1/4
t = R(1, 4)  # log_a b
ok("ex5 log_a b^2 = 2t = 1/2", 2 * t == R(1, 2))
ok("ex5 log_(a^2) b = t/2 = 1/8", t / 2 == R(1, 8))
ok("ex5 log_b a = 1/t = 4", 1 / t == 4)
ok("ex5 log_(sqrt b) a = 1/log_a sqrt(b) = 1/(t/2) = 8", 1 / (t / 2) == 8)
# numeric instance: a = 16, b = 2 (log_16 2 = 1/4)
ok("ex5 numeric: a=16, b=2: log_16 2 = 1/4", is_log(16, 2, R(1, 4)))
ok("ex5 numeric: log_16 4 = 1/2", is_log(16, 4, R(1, 2)))
ok("ex5 numeric: log_256 2 = 1/8", is_log(256, 2, R(1, 8)))
ok("ex5 numeric: log_{sqrt 2} 16 = 8", is_log(sp.sqrt(2), 16, 8))


# Ex 6 [syllabus appendix 2, example 14]: binary search, steps = smallest k with 2^k >= n
def steps_ceil(n):
    k = 0
    while 2**k < n:
        k += 1
    return k


def steps_halve(n, rnd):
    """number of halvings until one word is left, rounding the odd case up (ceil) or down (floor)."""
    k = 0
    while n > 1:
        n = (n + 1) // 2 if rnd == "ceil" else n // 2
        k += 1
    return k


ok("ex6 2 words: 1 step", steps_ceil(2) == 1 and steps_halve(2, "ceil") == 1 and steps_halve(2, "floor") == 1)
ok("ex6 8 words: 3 steps", steps_ceil(8) == 3 and steps_halve(8, "ceil") == 3 and steps_halve(8, "floor") == 3)
ok("ex6 64 words: 6 steps", steps_ceil(64) == 6 and steps_halve(64, "ceil") == 6 and steps_halve(64, "floor") == 6)
ok("ex6 1000 words: 10 steps (ceil), 9 by floor convention", steps_ceil(1000) == 10 and steps_halve(1000, "ceil") == 10 and steps_halve(1000, "floor") == 9)
ok("ex6 10000 words: 14 steps (ceil)", steps_ceil(10000) == 14 and steps_halve(10000, "ceil") == 14)
ok("ex6 100000 words: 17 steps (ceil)", steps_ceil(100000) == 17 and steps_halve(100000, "ceil") == 17)
ok("ex6 log2 values: log2 1000 ~ 9.97, log2 10^4 ~ 13.29, log2 10^5 ~ 16.61",
   approx(math.log2(1000), 9.9658, 1e-3) and approx(math.log2(10**4), 13.2877, 1e-3) and approx(math.log2(10**5), 16.6096, 1e-3))
ok("ex6 doubling adds one step (n = 1000..1100 sample)", all(steps_ceil(2 * n) == steps_ceil(n) + 1 for n in range(1, 1200)))
ok("ex6 20 steps: n in (2^19, 2^20]", steps_ceil(2**19) == 19 and steps_ceil(2**19 + 1) == 20 and steps_ceil(2**20) == 20 and steps_ceil(2**20 + 1) == 21)
ok("ex6 2^19 = 524288, 2^20 = 1048576", 2**19 == 524288 and 2**20 == 1048576)

# ---------- Graded practice ----------
# Level A
ok("A1a log_2 64 = 6", is_log(2, 64, 6))
ok("A1b log_5 125 = 3", is_log(5, 125, 3))
ok("A1c log_3 (1/81) = -4", is_log(3, R(1, 81), -4))
ok("A1d log_7 1 = 0", is_log(7, 1, 0))
ok("A1e log_10 0.001 = -3", is_log(10, R(1, 1000), -3))
ok("A1f log_(1/2) 16 = -4", is_log(R(1, 2), 16, -4))
ok("A1g log_9 3 = 1/2", is_log(9, 3, R(1, 2)))
ok("A1h log_8 2 = 1/3", is_log(8, 2, R(1, 3)))
ok("A1i log_16 8 = 3/4", is_log(16, 8, R(3, 4)))
ok("A1j log_(sqrt 3) 9 = 4", is_log(sp.sqrt(3), 9, 4))

# A2: which are defined (a>0, a!=1, b>0)
def defined(a, b):
    return a > 0 and a != 1 and b > 0


ok("A2 log_5 0 undefined", not defined(5, 0))
ok("A2 log_1 7 undefined", not defined(1, 7))
ok("A2 log_(-2) 8 undefined", not defined(-2, 8))
ok("A2 log_3 (-9) undefined", not defined(3, -9))
ok("A2 log_10 0.01 defined = -2", defined(10, R(1, 100)) and is_log(10, R(1, 100), -2))
ok("A2 log_(1/3) 9 defined = -2", defined(R(1, 3), 9) and is_log(R(1, 3), 9, -2))
ok("A2 log_2 1 defined = 0", defined(2, 1) and is_log(2, 1, 0))
ok("A2 log_0 5 undefined", not defined(0, 5))

# A3: find the unknown
ok("A3a log_3 x = 4 -> x = 81", is_log(3, 81, 4))
ok("A3b log_x 49 = 2 -> x = 7 (x > 0)", sp.solve(sp.Symbol('x', positive=True) ** 2 - 49, sp.Symbol('x', positive=True)) == [7])
ok("A3c log_2 x = -3 -> x = 1/8", is_log(2, R(1, 8), -3))
ok("A3d log_x 27 = 3/2 -> x = 9", is_log(9, 27, R(3, 2)))
ok("A3e log_x 16 = -4 -> x = 1/2", is_log(R(1, 2), 16, -4))

# A4: evaluate with the laws
ok("A4a log_6 2 + log_6 18 = 2", is_log(6, 2 * 18, 2))
ok("A4b log_3 54 - log_3 2 = 3", is_log(3, R(54, 2), 3))
ok("A4c 3 log_2 6 - log_2 27 = 3", is_log(2, R(6**3, 27), 3))
ok("A4d log_5 sqrt(125) = 3/2", is_log(5, sp.sqrt(125), R(3, 2)))
ok("A4e log_2 12 + log_2 (4/3) = 4", is_log(2, 12 * R(4, 3), 4))

# A5: p = log_a 2, q = log_a 5
def expo25(m):
    """log_a(m) for m = 2^i * 5^j, as a combination of p (= log_a 2) and q (= log_a 5)."""
    m = sp.Rational(m)
    i = sp.multiplicity(2, m.p) - sp.multiplicity(2, m.q)
    j = sp.multiplicity(5, m.p) - sp.multiplicity(5, m.q)
    assert m == sp.Integer(2) ** i * sp.Integer(5) ** j, "not of the form 2^i 5^j"
    return i * p + j * q


ok("A5a log_a 10 = p + q", sp.expand(expo25(10) - (p + q)) == 0)
ok("A5b log_a 4 = 2p", sp.expand(expo25(4) - 2 * p) == 0)
ok("A5c log_a 2.5 = q - p", sp.expand(expo25(R(5, 2)) - (q - p)) == 0)
ok("A5d log_a 0.4 = p - q", sp.expand(expo25(R(2, 5)) - (p - q)) == 0)
ok("A5e log_a sqrt(20) = p + q/2", sp.expand(expo25(20) / 2 - (p + q / 2)) == 0)
ok("A5f log_a (1/50) = -(p + 2q)", sp.expand(expo25(R(1, 50)) + (p + 2 * q)) == 0)
# numeric instance a=10: p=log 2, q=log 5
P, Q5 = math.log10(2), math.log10(5)
ok("A5 numeric (a=10): log 10 = p+q = 1", approx(P + Q5, 1.0))
ok("A5 numeric: log 4 = 2p", approx(math.log10(4), 2 * P))
ok("A5 numeric: log 2.5 = q-p", approx(math.log10(2.5), Q5 - P))
ok("A5 numeric: log 0.4 = p-q", approx(math.log10(0.4), P - Q5))
ok("A5 numeric: log sqrt 20 = (2p+q)/2", approx(math.log10(math.sqrt(20)), (2 * P + Q5) / 2))
ok("A5 numeric: log(1/50) = -(p+2q)", approx(math.log10(1 / 50), -(P + 2 * Q5)))

# Level B
ok("B1a log_2 24 - log_2 3 + (1/2) log_2 16 = 5", is_log(2, R(24, 3) * sp.sqrt(16), 5))
ok("B1b (log_3 81 + log_3 (1/9)) / log_3 27 = 2/3", R(4 - 2, 3) == R(2, 3) and is_log(3, 81, 4) and is_log(3, R(1, 9), -2) and is_log(3, 27, 3))
ok("B1c log_5 cbrt(25) + log_5 (1/sqrt 5) = 1/6", is_log(5, sp.root(25, 3), R(2, 3)) and is_log(5, 1 / sp.sqrt(5), R(-1, 2)) and R(2, 3) - R(1, 2) == R(1, 6))
ok("B1d 2 log_3 12 - log_3 16 + log_3 (1/9)... = log_3 (144/16/9) = 0",
   is_log(3, R(144, 16) * R(1, 9), 0))

ok("B2a log_4 32 = 5/2", is_log(4, 32, R(5, 2)))
ok("B2b log_8 4 + log_4 8 = 13/6", is_log(8, 4, R(2, 3)) and is_log(4, 8, R(3, 2)) and R(2, 3) + R(3, 2) == R(13, 6))
ok("B2c log_2 3 * log_3 4 * log_4 5 * log_5 8 = 3 (telescoping)", sp.simplify(lg(2, 3) * lg(3, 4) * lg(4, 5) * lg(5, 8) - 3) == 0)
ok("B2d log_9 27 = 3/2", is_log(9, 27, R(3, 2)))
ok("B2e log_3 50 ~ 3.5609 (four decimals, both exactly and from the given 5-digit values)",
   round(math.log(50) / math.log(3), 4) == 3.5609 and round((2 - 0.30103) / 0.47712, 4) == 3.5609
   and approx(2 - 0.30103, 1.69897, 1e-9) and approx(0.30103 + 2 * 0.69897, 1.69897, 1e-9))

# B3: log_a b * log_b c * log_c a = 1, numeric instance a=2, b=8, c=32
ok("B3 numeric: log_2 8 * log_8 32 * log_32 2 = 3 * (5/3) * (1/5) = 1",
   is_log(2, 8, 3) and is_log(8, 32, R(5, 3)) and is_log(32, 2, R(1, 5)) and 3 * R(5, 3) * R(1, 5) == 1)
a_, b_, c_ = sp.symbols("a b c", positive=True)
ok("B3 identity: (ln b/ln a)(ln c/ln b)(ln a/ln c) = 1", sp.simplify((sp.log(b_) / sp.log(a_)) * (sp.log(c_) / sp.log(b_)) * (sp.log(a_) / sp.log(c_))) == 1)

# B4: domain of log_3(x^2 - 4), and the faulty split
xs = sp.Symbol("x", real=True)
dom = sp.solve_univariate_inequality(xs**2 - 4 > 0, xs, relational=False)
ok("B4 domain of log_3(x^2-4): x<-2 or x>2", dom == sp.Union(sp.Interval.open(-sp.oo, -2), sp.Interval.open(2, sp.oo)))
ok("B4 at x=-3: x^2-4 = 5 > 0 but x-2 < 0 and x+2 < 0", (-3) ** 2 - 4 == 5 and (-3 - 2) < 0 and (-3 + 2) < 0)
ok("B4 correct split: x^2-4 = |x-2||x+2| at x=-3 -> 5 = 5*1", abs(-3 - 2) * abs(-3 + 2) == 5)
ok("B4 at x=3: split is valid, 5 = 1 * 5", (3 - 2) * (3 + 2) == 5)
ok("B4 log_3(x^2) = 2 log_3|x|: at x=-3, log_3 9 = 2 = 2 log_3 3", is_log(3, 9, 2) and 2 * 1 == 2)
# B4 part: log_2(x^2) with x=-4 -> 4 (not 2*log_2(-4))
ok("B4 log_2((-4)^2) = log_2 16 = 4 = 2 log_2 4", is_log(2, 16, 4) and 2 * 2 == 4)

# B5 [syllabus appendix 2, example 15]: decibels, L = 10 log10(I / 1e-12)
I0 = sp.Rational(1, 10**12)
L = lambda I: 10 * sp.log(I / I0, 10)
ok("B5 0 dB at I0 = 1e-12", sp.simplify(L(I0)) == 0)
ok("B5 +10 dB per factor 10: L(10 I) = L(I) + 10", sp.simplify(sp.expand_log(L(10 * sp.Symbol('I', positive=True)), force=True) - sp.expand_log(L(sp.Symbol('I', positive=True)), force=True) - 10) == 0)
ok("B5 L = 10 log10 I + 120", sp.simplify(sp.expand_log(L(sp.Symbol('I', positive=True)), force=True) - (10 * sp.log(sp.Symbol('I', positive=True), 10) + 120)) == 0)
ok("B5 I(L) = 1e-12 * 10^(L/10): L = 70 -> 1e-5", sp.simplify(I0 * 10 ** R(70, 10) - R(1, 10**5)) == 0)
ok("B5 I = 1e-6 -> L = 60", sp.simplify(L(R(1, 10**6)) - 60) == 0)
ok("B5 I = 2e-9 -> L = 10(3 + log10 2) ~ 33.01", approx(10 * (3 + math.log10(2)), 33.0103, 1e-3) and abs(float(L(2 * R(1, 10**9))) - 33.0103) < 1e-3)
ok("B5 L = 85 -> I = 10^(-3.5) ~ 3.16e-4", abs(10 ** (-12 + 8.5) - 3.1623e-4) < 1e-7)
ok("B5 doubling the intensity adds 10 log10 2 ~ 3.01 dB", approx(10 * math.log10(2), 3.0103, 1e-3))

# Level C
# C1: p = log_2 3
pv = math.log2(3)
ok("C1a parts: log_2 18 = 1+2p, log_2 6 = 1+p, log_2 24 = 3+p, log_2 12 = 2+p, log_2 9 = 2p",
   all(sp.simplify(lg(2, n) - e) == 0 for n, e in ((18, 1 + 2 * lg(2, 3)), (6, 1 + lg(2, 3)), (24, 3 + lg(2, 3)), (12, 2 + lg(2, 3)), (9, 2 * lg(2, 3)))))
ok("C1 printed numbers: p ~ 1.58496, 4.16993/2.58496 ~ 1.613, 1.25527/0.77815 ~ 1.613",
   approx(pv, 1.58496) and approx(1 + 2 * pv, 4.16993) and approx(1 + pv, 2.58496) and approx(math.log10(6), 0.77815)
   and round(4.16993 / 2.58496, 3) == 1.613 and round(1.25527 / 0.77815, 3) == 1.613 and round(math.log(18) / math.log(6), 3) == 1.613)
ok("C1a numeric: log_6 18 = (1+2p)/(1+p)", approx(math.log(18, 6), (1 + 2 * pv) / (1 + pv)))
ok("C1b numeric: log_12 24 = (3+p)/(2+p)", approx(math.log(24, 12), (3 + pv) / (2 + pv)))
ok("C1c numeric: log_9 4 = 1/p", approx(math.log(4, 9), 1 / pv))
ok("C1 exact: (1+2p)/(1+p) with p=log_2 3 equals log_6 18",
   sp.simplify((1 + 2 * lg(2, 3)) / (1 + lg(2, 3)) - lg(6, 18)) == 0)
ok("C1 exact: (3+p)/(2+p) equals log_12 24", sp.simplify((3 + lg(2, 3)) / (2 + lg(2, 3)) - lg(12, 24)) == 0)
ok("C1 exact: 1/p equals log_9 4", sp.simplify(1 / lg(2, 3) - lg(9, 4)) == 0)

# C2: log_{ab} x = log_a x * log_b x / (log_a x + log_b x)
ok("C2 numeric a=2, b=4, x=64: log_2 64 = 6, log_4 64 = 3, log_8 64 = 2, 6*3/(6+3) = 2",
   is_log(2, 64, 6) and is_log(4, 64, 3) and is_log(8, 64, 2) and R(6 * 3, 6 + 3) == 2)
ok("C2 numeric a=3, b=9, x=81: log_3 = 4, log_9 = 2, log_27 = 4/3, 4*2/6 = 4/3",
   is_log(3, 81, 4) and is_log(9, 81, 2) and is_log(27, 81, R(4, 3)) and R(4 * 2, 4 + 2) == R(4, 3))
a_, b_, x_ = sp.symbols("a b x", positive=True)
ln = sp.log
lhs = ln(x_) / ln(a_ * b_)
rhs = (ln(x_) / ln(a_)) * (ln(x_) / ln(b_)) / (ln(x_) / ln(a_) + ln(x_) / ln(b_))
ok("C2 identity (symbolic, via ln)", sp.simplify(sp.expand_log(lhs - rhs, force=True)) == 0)
ok("C2 key step: 1/log_{ab} x = log_x a + log_x b, numeric a=2,b=4,x=64: 1/2 = 1/6 + 1/3", R(1, 2) == R(1, 6) + R(1, 3))

# C3: digits of 2^100 and the comparison 2^100 vs 3^63
ok("C3 2^100 has 31 digits", len(str(2**100)) == 31)
ok("C3 100*log10(2) ~ 30.103, floor + 1 = 31", approx(100 * math.log10(2), 30.103, 1e-3) and math.floor(100 * 0.30103) + 1 == 31)
ok("C3 63*log10(3) ~ 30.0586 < 30.103", 63 * 0.47712 < 100 * 0.30103 and approx(63 * math.log10(3), 30.0586, 1e-3))
ok("C3 3^63 < 2^100 (exact)", 3**63 < 2**100)
ok("C3 3^63 has 31 digits", len(str(3**63)) == 31)
ok("C3 digit rule: 10^(k-1) <= N < 10^k; for N = 2^100, k = 31", 10**30 <= 2**100 < 10**31)
ok("C3 log10 3 ~ 0.47712", approx(math.log10(3), 0.47712))
ok("C3 3^64 vs 2^101? 64*0.47712 = 30.536 -> 31 digits; 3^64 exact has 31 digits", len(str(3**64)) == 31)

# ---------- Comprehension check ----------
ok("Q1 log_a b = x iff a^x = b: log_2 16 = 4", is_log(2, 16, 4))
ok("Q2 log_5 25 + log_5 (1/5) = 1", is_log(5, 25, 2) and is_log(5, R(1, 5), -1) and 2 - 1 == 1)
ok("Q3 log_2 3 + log_2 5 = log_2 15", sp.simplify(lg(2, 3) + lg(2, 5) - lg(2, 15)) == 0)
ok("Q4 log_2(3+5) = 3 but log_2 3 + log_2 5 ~ 3.907 (not equal)", is_log(2, 8, 3) and abs(math.log2(3) + math.log2(5) - 3.9069) < 1e-3)
ok("Q5 log_4 2 = 1/2 and log_2 4 = 2 (reciprocals)", is_log(4, 2, R(1, 2)) and is_log(2, 4, 2) and R(1, 2) * 2 == 1)
ok("Q6 log_3 81 / log_3 9 = 4/2 = 2 = log_9 81", is_log(9, 81, 2) and R(4, 2) == 2)
ok("Q7 log_a b = 1/4: log_a b^3 = 3/4 and log_b a = 4 (instance a=16, b=2)",
   3 * t == R(3, 4) and 1 / t == 4 and is_log(16, 2**3, R(3, 4)) and is_log(2, 16, 4))
ok("Q8 log_2(x^2) at x=-4: 4, equals 2 log_2|x| = 4", is_log(2, 16, 4) and 2 * 2 == 4)

ok("Q9 1000 words: 10 steps (2^9 = 512 < 1000 <= 1024 = 2^10); 2000 words: 11 steps",
   2**9 == 512 and 2**10 == 1024 and steps_ceil(1000) == 10 and steps_ceil(2000) == 11)

# ---------- Remaining printed numbers (explanation, examples, common mistakes, sources) ----------
ok("expl log_2 5 lies between 2 and 3: 4 < 5 < 8", 2**2 < 5 < 2**3)
ok("expl/ex4 0.69897/0.30103 ~ 2.3219 (four decimals)", round(0.69897 / 0.30103, 4) == 2.3219 and round(math.log2(5), 4) == 2.3219)
ok("ex3 printed check: log10 18 ~ 1.25527 = 0.30103 + 0.95424", approx(math.log10(18), 1.25527) and abs(0.30103 + 2 * 0.47712 - 1.25527) < 1e-9 and abs(2 * 0.47712 - 0.95424) < 1e-9)
ok("ex6 powers: 2^13 = 8192, 2^14 = 16384, 2^16 = 65536, 2^17 = 131072", (2**13, 2**14, 2**16, 2**17) == (8192, 16384, 65536, 131072))
ok("ex6 floor reading: 20 steps for 2^20 <= n < 2^21",
   steps_halve(2**20 - 1, "floor") == 19 and steps_halve(2**20, "floor") == 20 and steps_halve(2**21 - 1, "floor") == 20 and steps_halve(2**21, "floor") == 21)
ok("ex6 doubling adds one step in the floor reading too", all(steps_halve(2 * n, "floor") == steps_halve(n, "floor") + 1 for n in range(1, 1200)))
ok("B5 two-decimal rounding: 33.01 dB, 3.01 dB, and 10^-3.5 ~ 3.2e-4 (two significant digits)",
   round(10 * (3 + math.log10(2)), 2) == 33.01 and round(10 * math.log10(2), 2) == 3.01 and round(10 ** (-3.5) * 1e4, 1) == 3.2)
ok("B5 I(L) inverts L(I): 10 log10(10^(L/10 - 12) / 10^-12) = L for L = 0, 10, 33, 85",
   all(abs(10 * math.log10(10 ** (Lv / 10 - 12) / 1e-12) - Lv) < 1e-9 for Lv in (0, 10, 33, 85)))
ok("B3b log_8 32 = 5/3 = (log_2 32)/(log_2 8)", is_log(8, 32, R(5, 3)) and R(5, 3) == R(5) / 3)
ok("C3 printed: 63*0.47712 = 30.05856 ~ 30.059 and 100*0.30103 = 30.103", round(63 * 0.47712, 3) == 30.059 and round(100 * 0.30103, 3) == 30.103)
ok("mistake 2: (log_2 8)/(log_2 4) = 3/2 = log_4 8, but log_2(8/4) = 1", is_log(4, 8, R(3, 2)) and is_log(2, R(8, 4), 1))
ok("mistake 3: log_2(8^2) = 6, not 3^2 = 9", is_log(2, 8**2, 6) and 3**2 == 9)
ok("mistake 7: 2^9 = 512 < 1000, so 9 steps are not enough", 2**9 < 1000 <= 2**10)
ok("sources: five-decimal values of log10 2, log10 3, log10 5",
   (round(math.log10(2), 5), round(math.log10(3), 5), round(math.log10(5), 5)) == (0.30103, 0.47712, 0.69897))

print(f"\n{count} checks passed")
