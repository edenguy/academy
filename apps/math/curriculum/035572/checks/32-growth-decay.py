"""Checks for lesson 32 (32-growth-decay.md). Run: python3 -I 32-growth-decay.py

Every numeric or algebraic answer in the lesson is recomputed and asserted.
Rounded values are compared with the tolerance of the digits printed in the lesson.
Given lg values are the ones printed in the lesson (5 digits), and are checked against math.log10.
"""
import math
import sympy as sp

R = sp.Rational
lg = math.log10
x, t, a, b, T = sp.symbols("x t a b T", positive=True)
count = 0


def ok(label, cond):
    global count
    assert bool(cond), "FAIL: " + label
    count += 1
    print(f"ok  {label}")


def close(p, q, tol):
    return abs(float(p) - float(q)) <= tol


# ---------- given lg values (printed in the lesson) ----------
L2, L3, L5 = 0.30103, 0.47712, 0.69897
ok("given lg2, lg3, lg5", close(lg(2), L2, 6e-6) and close(lg(3), L3, 6e-6) and close(lg(5), L5, 6e-6))
ok("given lg1.06 = 0.02531", close(lg(1.06), 0.02531, 6e-6))
ok("given lg1.5 = 0.17609 = lg3 - lg2", close(lg(1.5), 0.17609, 6e-6) and close(L3 - L2, 0.17609, 1e-5))
ok("given lg1.05 = 0.02119", close(lg(1.05), 0.02119, 6e-6))
ok("given lg0.9 = -0.04576", close(lg(0.9), -0.04576, 6e-6))
ok("given lg0.8 = -0.09691", close(lg(0.8), -0.09691, 6e-6))
ok("given lg1.2 = 0.07918", close(lg(1.2), 0.07918, 6e-6))
ok("given lg1.025 = 0.010724, lg0.99 = -0.004365", close(lg(1.025), 0.010724, 6e-7) and close(lg(0.99), -0.004365, 6e-7))
ok("given lg1.6 = 0.20412", close(lg(1.6), 0.20412, 6e-6))

# ---------- Explanation ----------
# section 1: linear vs exponential table
lin = [3 + 2 * k for k in range(5)]
exp_ = [3 * 2**k for k in range(5)]
ok("expl linear 3,5,7,9,11", lin == [3, 5, 7, 9, 11])
ok("expl exponential 3,6,12,24,48", exp_ == [3, 6, 12, 24, 48])
ok("expl after 10 steps linear 23, exponential 3072", 3 + 2 * 10 == 23 and 3 * 2**10 == 3072)

# section 2: y(x+d)/y(x) = a^d, independent of x and b
ok("expl f(x+d)/f(x) = a^d", sp.simplify((b * a ** (x + t)) / (b * a**x) - a**t) == 0)
# relative change per unit is a-1
ok("expl (f(x+1)-f(x))/f(x) = a-1", sp.simplify((b * a ** (x + 1) - b * a**x) / (b * a**x) - (a - 1)) == 0)
# geometric-mean property
ok("expl f(x)^2 = f(x-d) f(x+d)", sp.simplify((b * a**x) ** 2 - (b * a ** (x - t)) * (b * a ** (x + t))) == 0)

# section 3: percent
ok("expl +20% then -20% gives 0.96", R(12, 10) * R(8, 10) == R(24, 25))
ok("expl +10% twice gives +21%", R(11, 10) ** 2 == R(121, 100))
ok("expl 100% growth is factor 2; 50% decrease is factor 1/2", 1 + R(100, 100) == 2 and 1 - R(50, 100) == R(1, 2))

# section 4: two points
sol_a = lambda Y1, Y2, X1, X2: (Y2 / Y1) ** (1 / (X2 - X1))
ok("expl a^(x2-x1) = y2/y1 for a=(y2/y1)^(1/(x2-x1)), numeric instance",
   close(sol_a(40, 135, 2, 5) ** 3, 135 / 40, 1e-12) and close(sol_a(7, 3, 1, 4) ** 3, 3 / 7, 1e-12))
ok("expl b = y1/a^x1 reproduces y1 (numeric instance)", close((40 / sol_a(40, 135, 2, 5) ** 2) * sol_a(40, 135, 2, 5) ** 2, 40, 1e-9))
# per-unit conversion: 3^(1/5) per year
ok("expl year factor from per-period factor: (a^(1/T))^T = a (numeric)", close((3 ** (1 / 5)) ** 5, 3, 1e-12) and close((1.06 ** (1 / 12)) ** 12, 1.06, 1e-12))

# section 5: half-life and doubling time
ok("expl half-life: a^T=1/2 gives T = lg(1/2)/lg a",
   close(lg(0.5) / lg(0.8), math.log(0.5) / math.log(0.8), 1e-12))
ok("expl half-life independent of b and of starting x",
   sp.simplify((b * a ** (x + T)).subs(T, sp.log(R(1, 2)) / sp.log(a)) - b * a**x / 2) == 0)
ok("expl y = b*(1/2)^(t/T) equals b*a^t with a=(1/2)^(1/T)", sp.simplify((R(1, 2)) ** (t / T) - ((R(1, 2)) ** (1 / T)) ** t) == 0)
ok("expl doubling time of factor 1.5 is lg2/lg1.5 = 1.7095", close(L2 / (L3 - L2), 1.7095, 2e-3) and close(lg(2) / lg(1.5), 1.7095, 5e-5))
ok("expl time to multiply by k: a^x=k gives x=lg k/lg a (k=3, a=1.2 -> 6.03)", close(L3 / 0.07918, 6.025, 2e-3) and close(lg(3) / lg(1.2), 6.0257, 5e-4))

# section 6: geometric sequence
ok("expl a_n = a_1 q^(n-1) = (a_1/q) q^n", sp.simplify(b * a ** (x - 1) - (b / a) * a**x) == 0)
ok("expl a_n = a_m q^(n-m)", sp.simplify((b * a ** (x - 1)) - (b * a ** (t - 1)) * a ** (x - t)) == 0)
ok("expl geometric 5,10,20: a_n = 5*2^(n-1) = 2.5*2^n", all(5 * 2 ** (n - 1) == R(5, 2) * 2**n for n in range(1, 8)))

# ---------- Solved examples ----------
# Ex 1 (syllabus ex 1, p.32): 6% per month on a debt of 1 shekel
ok("ex1 year: 1.06^12 = 2.0122", close(1.06**12, 2.0122, 5e-5))
ok("ex1 ten years: 1.06^120 = 1088.19", close(1.06**120, 1088.19, 5e-3))
ok("ex1 year is a growth of 101.2%, not 72%", close((1.06**12 - 1) * 100, 101.22, 5e-3))
ok("ex1 doubling time lg2/lg1.06 = 11.9 months", close(L2 / 0.02531, 11.89, 2e-2) and close(lg(2) / lg(1.06), 11.896, 5e-4))
ok("ex1 doubling check 1.06^11.9 ~ 2", close(1.06**11.8957, 2, 1e-3))

ok("ex1 estimate: simple interest 72% -> 1.72 < 1.06^12, about 2; 2^10 = 1024 near 1088", 1 + 12 * R(6, 100) == R(172, 100) and 1.72 < 1.06**12 < 2.05 and 2**10 == 1024 and abs(1024 - 1.06**120) / 1.06**120 < 0.06)

# Ex 2 (syllabus ex 2, p.32-33): doubling every hour, k = 100000
k = 100000
f = lambda xx: k * 2**xx
ok("ex2 one hour before: 50000", f(-1) == 50000)
ok("ex2 two hours before: 25000", f(-2) == 25000)
ok("ex2 three hours before: 12500", f(-3) == 12500)
ok("ex2 24 hours: 2^24 = 16,777,216", 2**24 == 16777216)
ok("ex2 half hour factor sqrt2 = 1.4142, f(x+1/2)/f(x)", close(f(5.5) / f(5), math.sqrt(2), 1e-12) and close(math.sqrt(2), 1.4142, 5e-5))
ok("ex2 quarter hour factor 2^(1/4) = 1.1892", close(f(5.25) / f(5), 2 ** 0.25, 1e-12) and close(2 ** 0.25, 1.1892, 5e-5))
ok("ex2 two quarter-hours make a half hour", close((2 ** 0.25) ** 2, math.sqrt(2), 1e-12))

# Ex 3: mould, 40 at day 2, 135 at day 5
ok("ex3 a^3 = 135/40 = 27/8", R(135, 40) == R(27, 8))
ok("ex3 a = 3/2", sp.solve(a**3 - R(27, 8), a) == [R(3, 2)])
ok("ex3 b = 40/(3/2)^2 = 160/9", R(40) / R(3, 2) ** 2 == R(160, 9))
ok("ex3 f(5) = 135", R(160, 9) * R(3, 2) ** 5 == 135)
ok("ex3 (3/2)^(x-2) = 10 gives x = 2 + lg10/lg1.5 = 7.68", close(2 + 1 / 0.17609, 7.679, 2e-3) and close(2 + 1 / lg(1.5), 7.6789, 5e-4))
ok("ex3 area at day 7.68 is about 400", close(40 * 1.5 ** (7.6789 - 2), 400, 0.05))

# Ex 4: half-life 8 days, 60 g
ok("ex4 24 days = 3 half-lives: 7.5 g", R(60) * R(1, 2) ** 3 == R(15, 2))
ok("ex4 20 days: 60*2^(-5/2) = 10.61", close(60 * 2 ** (-2.5), 10.61, 5e-3))
ok("ex4 12 = 4*3: log2 12 = (2lg2+lg3)/lg2 = 3.585", close((2 * L2 + L3) / L2, 3.585, 5e-4) and close(math.log2(12), 3.585, 5e-4))
ok("ex4 time for 5 g: 8*3.585 = 28.68 days", close(8 * (2 * L2 + L3) / L2, 28.68, 5e-3) and close(8 * math.log2(12), 28.68, 5e-3))
ok("ex4 60*2^(-t/8)=5 at t=28.68", close(60 * 2 ** (-28.6797 / 8), 5, 1e-3))
ok("ex4 daily factor 2^(-1/8) = 0.9170, loss 8.30%", close(2 ** (-1 / 8), 0.9170, 5e-5) and close((1 - 2 ** (-1 / 8)) * 100, 8.30, 5e-3))

# Ex 5 (syllabus ex 5.2, p.33): banks, 1000 shekels
ok("ex5 Shefa 2000", 1000 * 2 == 2000)
ok("ex5 Hatzlacha 1000*1.25^4 = 2441.41", close(1000 * 1.25**4, 2441.40625, 1e-9) and R(1000) * R(5, 4) ** 4 == R(1000 * 625, 256))
ok("ex5 Hatzmicha 1000*1.5^2 = 2250", R(1000) * R(3, 2) ** 2 == 2250)
ok("ex5 Hatzlacha sequence 1000, 1250, 1562.5, 1953.125, 2441.40625",
   [1000 * R(5, 4) ** n for n in range(5)] == [1000, 1250, R(3125, 2), R(15625, 8), R(625000, 256)])
ok("ex5 Hatzlacha yearly growth 144.14%", close((1.25**4 - 1) * 100, 144.14, 5e-3))

ok("ex5 estimate: same total percent (100), order Shefa < Hatzmicha < Hatzlacha", 1 * 100 == 2 * 50 == 4 * 25 and 2 < 1.5**2 < 1.25**4)

# Ex 6: geometric sequence with a_3 = 12, a_6 = 96
ok("ex6 q^3 = 96/12 = 8", R(96, 12) == 8)
ok("ex6 q = 2", sp.solve(a**3 - 8, a) == [2])
ok("ex6 a_1 = 12/q^2 = 3", R(12, 4) == 3)
ok("ex6 a_n = 3*2^(n-1) = (3/2)*2^n, a_3 = 12, a_6 = 96", all(3 * 2 ** (n - 1) == R(3, 2) * 2**n for n in range(1, 10)) and 3 * 2**2 == 12 and 3 * 2**5 == 96)
ok("ex6 first term above 10000 is a_13", 3 * 2**11 == 6144 and 3 * 2**12 == 12288 and 6144 < 10000 < 12288)
ok("ex6 log2(10000/3) = 11.70", close(math.log2(10000 / 3), 11.70, 5e-3))

# ---------- Exercises ----------
# A1 (tables)
ok("a1a 5,10,20,40: ratio 2", [10 / 5, 20 / 10, 40 / 20] == [2, 2, 2])
ok("a1b 7,10,13,16: difference 3", [10 - 7, 13 - 10, 16 - 13] == [3, 3, 3])
ok("a1c 81,27,9,3: ratio 1/3, b=81", [R(27, 81), R(9, 27), R(3, 9)] == [R(1, 3)] * 3)
ok("a1d 2,3,5,8: neither (differences 1,2,3; ratios not equal)", [3 - 2, 5 - 3, 8 - 5] == [1, 2, 3] and len({R(3, 2), R(5, 3), R(8, 5)}) == 3)
ok("a1e 100,110,121,133.1: ratio 1.1", [R(110, 100), R(121, 110), R(1331, 1210)] == [R(11, 10)] * 3)
# A2
ok("a2a +8% -> 1.08; b -12% -> 0.88", R(108, 100) == R(27, 25) and 1 - R(12, 100) == R(22, 25))
ok("a2c 1.035 -> +3.5%; d 0.6 -> -40%; e 2.5 -> +150%", R(1035, 1000) - 1 == R(35, 1000) and 1 - R(6, 10) == R(4, 10) and (R(5, 2) - 1) * 100 == 150)
ok("a2f +25% then -20%: net factor 1 (no change)", R(5, 4) * R(4, 5) == 1)
ok("a2g +10% twice then -10%: 1.1*1.1*0.9 = 1.089", R(11, 10) ** 2 * R(9, 10) == R(1089, 1000))
# A3
g = lambda xx: 300 * 1.2**xx
ok("a3 300*1.2^x values 300,360,518.4,746.496,250", close(g(0), 300, 1e-9) and close(g(1), 360, 1e-9) and close(g(3), 518.4, 1e-9) and close(g(5), 746.496, 1e-9) and close(g(-1), 250, 1e-9))
h = lambda xx: 80 * 0.5**xx
ok("a3 80*0.5^x values at 2, 4, -2 are 20, 5, 320", h(2) == 20 and h(4) == 5 and h(-2) == 320)
# A4
rem = lambda tt: 96 * 0.5 ** (tt / 6)
ok("a4 half-life 6 h from 96 g: 48,24,12,1.5", rem(6) == 48 and rem(12) == 24 and rem(18) == 12 and rem(36) == 1.5)
ok("a4 after 9 h: 96*2^(-3/2) = 33.94", close(rem(9), 33.94, 5e-3) and close(96 * 2 ** (-1.5), 33.941, 5e-3))
ok("a4 3 g after 30 h: 96/32 = 3", R(96, 32) == 3 and rem(30) == 3)
# A5
pop = lambda yy: 500 * 2 ** (yy / 4)
ok("a5 doubling every 4 years: 4, 8, 20 -> 1000, 2000, 16000", pop(4) == 1000 and pop(8) == 2000 and pop(20) == 16000)
ok("a5 10 years: 500*2^(5/2) = 2828.4; 2 years: 707.1", close(pop(10), 2828.43, 5e-3) and close(pop(2), 707.11, 5e-3))
ok("a5 8000 at 16 years (2^(t/4)=16)", pop(16) == 8000)

# B1
bal = lambda n: 8000 * 1.05**n
ok("b1a 8000*1.05^6 = 10720.77", close(bal(6), 10720.77, 5e-3))
ok("b1b simple interest 6*400 = 2400; compound gain 2720.77", 6 * 400 == 2400 and close(bal(6) - 8000, 2720.77, 5e-3))
ok("b1c lg1.5/lg1.05 = 8.31 -> 9 years", close(0.17609 / 0.02119, 8.31, 1e-2) and close(lg(1.5) / lg(1.05), 8.310, 5e-4))
ok("b1c 8 years 11819.64 < 12000 <= 12410.63 (9 years)", close(bal(8), 11819.64, 5e-3) and bal(8) < 12000 <= bal(9) and close(bal(9), 12410.63, 5e-3))
# B2
ok("b2a 0.81 = a^2, a=0.9, b=8000", sp.solve(a**2 - R(81, 100), a) == [R(9, 10)] and R(7200) / R(9, 10) == 8000 and 8000 * R(9, 10) ** 3 == R(5832))
ok("b2a 8000*0.9 = 7200 and 8000*0.9^3 = 5832", 8000 * R(9, 10) == 7200 and 8000 * R(9, 10) ** 3 == 5832)
ok("b2b 8000*0.9^10 = 2789.43", close(8000 * 0.9**10, 2789.43, 5e-3))
ok("b2b below 4000: t > lg0.5/lg0.9 = 6.58 -> 7", close(-L2 / -0.04576, 6.579, 2e-3) and close(lg(0.5) / lg(0.9), 6.5788, 5e-4) and 8000 * 0.9**6 > 4000 > 8000 * 0.9**7)
ok("b2c f(2)=12, f(5)=36: a^3 = 3, a = 3^(1/3)", sp.solve(a**3 - 3, a)[0] == sp.cbrt(3))
ok("b2c b = 12/3^(2/3) = 5.77", close(12 / 3 ** (2 / 3), 5.769, 5e-4) and sp.simplify(12 / sp.cbrt(3) ** 2 - 4 * sp.cbrt(3)) == 0)
ok("b2c f(8) = f(5)*3 = 108", sp.simplify((12 / sp.cbrt(3) ** 2) * sp.cbrt(3) ** 8 - 108) == 0)
ok("b2c f(0) = 4*3^(1/3) = 5.77", close(4 * 3 ** (1 / 3), 5.769, 5e-4))
# B3
ok("b3 128/200 = 0.64 = a^2, a = 0.8, loss 20%", R(128, 200) == R(16, 25) and sp.solve(a**2 - R(16, 25), a) == [R(4, 5)])
ok("b3 half-life lg0.5/lg0.8 = 3.11 days", close(-L2 / -0.09691, 3.106, 2e-3) and close(lg(0.5) / lg(0.8), 3.1063, 5e-4))
ok("b3 half-life from day 2 as well: 128 -> 64 after 3.11 days", close(128 * 0.8 ** 3.1063, 64, 5e-3))
ok("b3 10 g: lg0.05/lg0.8 = 13.43 days", close(-1.30103 / -0.09691, 13.425, 5e-3) and close(lg(0.05) / lg(0.8), 13.4251, 5e-4) and close(lg(0.05), -1.30103, 6e-6))
ok("b3 200*0.8^5 = 65.536", close(200 * 0.8**5, 65.536, 1e-9))
# B4
ok("b4a 3^(1/5) = 1.2457 -> 24.57% per year", close(3 ** 0.2, 1.2457, 5e-5) and close((3**0.2 - 1) * 100, 24.57, 5e-3))
ok("b4a five yearly factors give 3", close((3**0.2) ** 5, 3, 1e-12))
ok("b4b 1.02^10 = 1.2190 -> 21.90%", close(1.02**10, 1.2190, 5e-5) and close((1.02**10 - 1) * 100, 21.90, 5e-3))
ok("b4c lg(25/3) = 2lg5 - lg3 = 0.92082", close(2 * L5 - L3, 0.92082, 1e-5) and close(lg(25 / 3), 0.92082, 5e-5))
ok("b4c t = 5*0.92082/0.47712 = 9.65 years", close(5 * 0.92082 / 0.47712, 9.65, 5e-3) and close(5 * lg(25 / 3) / lg(3), 9.6497, 5e-4))
ok("b4c 12000*3^(t/5) at 9.65 is about 100000", close(12000 * 3 ** (9.6497 / 5), 100000, 20))
# B5
ok("b5a q^3 = 162/6 = 27, q = 3, a_1 = 2", R(162, 6) == 27 and sp.solve(a**3 - 27, a) == [3] and R(6, 3) == 2)
ok("b5a a_n = 2*3^(n-1)", 2 * 3**1 == 6 and 2 * 3**4 == 162)
ok("b5b f(x) = (2/3)*3^x, f(n)=a_n", all(R(2, 3) * 3**n == 2 * 3 ** (n - 1) for n in range(1, 10)) and R(2, 3) * 3**2 == 6 and R(2, 3) * 3**5 == 162)
ok("b5c first term above 10^6 is a_13", 2 * 3**11 == 354294 and 2 * 3**12 == 1062882 and 354294 < 10**6 < 1062882)
ok("b5c log3(500000) = 11.94", close(lg(500000) / L3, 11.94, 1e-2) and close(math.log(500000, 3), 11.944, 5e-4) and close(lg(5e5), 5.69897, 6e-6))

# C1 (syllabus ex 7 part 3, p.34)
Kk, bb, xx, aa, LL = sp.symbols("K b x a L", positive=True)
ok("c1 f(3) = L and g(3) = 5L/8 give a^3 = 8 b^3, a = 2b", sp.solve(sp.Eq(Kk * aa**3 * R(5, 8), 5 * Kk * bb**3), aa)[0] == 2 * bb)
ok("c1 f(x) = K (2b)^x and g(x) = 5K b^x: g(3) = (5/8) f(3)", sp.simplify(5 * Kk * bb**3 - R(5, 8) * Kk * (2 * bb) ** 3) == 0)
ok("c1 f(x)=g(x) iff 2^x = 5", sp.simplify(sp.Eq(Kk * (2 * bb) ** xx, 5 * Kk * bb**xx).lhs / sp.Eq(Kk * (2 * bb) ** xx, 5 * Kk * bb**xx).rhs - 2**xx / 5) == 0)
ok("c1 with a = 3: b = 3/2", R(3, 2) * 2 == 3)
ok("c1 with a = 3: g(3) = 16.875K = (5/8)*27K", R(5) * R(3, 2) ** 3 == R(135, 8) and R(5, 8) * 27 == R(135, 8))
# C2 two cities
A_ = lambda yy: 50000 * 1.025**yy
B_ = lambda yy: 80000 * 0.99**yy
ok("c2a after 10 years A = 64004, B = 72351", close(A_(10), 64004.23, 5e-3) and close(B_(10), 72350.57, 5e-3))
ok("c2b (1.025/0.99)^t = 1.6", sp.simplify(sp.Eq(50000 * R(41, 40) ** t, 80000 * R(99, 100) ** t).lhs / sp.Eq(50000 * R(41, 40) ** t, 80000 * R(99, 100) ** t).rhs - (R(41, 40) / R(99, 100)) ** t * R(5, 8)) == 0)
ok("c2b t = lg1.6/(lg1.025 - lg0.99) = 13.53", close(0.010724 + 0.004365, 0.015089, 1e-9) and round(0.20412 / 0.015089, 2) == 13.53 and round(lg(1.6) / (lg(1.025) - lg(0.99)), 2) == 13.53 and close(lg(1.6) / (lg(1.025) - lg(0.99)), 13.528, 5e-4))
ok("c2c year 13: A < B (68926 < 70202); year 14: A > B (70649 > 69500)", A_(13) < B_(13) and A_(14) > B_(14) and close(A_(14), 70648.69, 5e-3) and close(B_(14), 69499.67, 5e-3))
ok("c2 1.025/0.99 = 41/40*100/99", R(41, 40) / R(99, 100) == R(4100, 3960))
# C3 proofs
ok("c3a f(x+T) = f(x)/2 for T = lg(1/2)/lg(a)", sp.simplify((b * a ** (x + sp.log(R(1, 2)) / sp.log(a))) - b * a**x / 2) == 0)
ok("c3a T from a = 0.8 gives f(x+T)/f(x) = 1/2 at x=1, 7", close(0.8 ** 3.1063, 0.5, 1e-4))
ok("c3b f(n+1)/f(n) = a for the sequence u_n = f(n)", sp.simplify((b * a ** (x + 1)) / (b * a**x) - a) == 0)
ok("c3c half-life 5 years: a = 2^(-1/5) = 0.8706, loss 12.94%", close(2 ** -0.2, 0.8706, 5e-5) and close((1 - 2 ** -0.2) * 100, 12.94, 5e-3))
ok("c3c (2^(-1/5))^5 = 1/2", close((2 ** -0.2) ** 5, 0.5, 1e-12))
G = lambda xx: 100 * 2**xx
ok("c3d average rates on [0,1],[1,2],[2,3] are 100, 200, 400", G(1) - G(0) == 100 and G(2) - G(1) == 200 and G(3) - G(2) == 400)
ok("c3d average rate on [x,x+1] = f(x)(a-1)", sp.simplify((b * a ** (x + 1) - b * a**x) - b * a**x * (a - 1)) == 0)
ok("c3d relative change per hour is 100% every time", all(close((G(n + 1) - G(n)) / G(n), 1, 1e-12) for n in range(5)))

# ---------- Quiz ----------
ok("q1 2,6,18,54: 2*3^x, +200%", [2 * 3**n for n in range(4)] == [2, 6, 18, 54] and (3 - 1) * 100 == 200)
ok("q2 +10% twice = +21%", R(11, 10) ** 2 - 1 == R(21, 100))
ok("q3 80 g, half-life 3 y, 9 y: 10 g", R(80) * R(1, 2) ** 3 == 10)
ok("q4 loss of 10% of the current amount: 100, 90, 81", [100 * R(9, 10) ** n for n in range(3)] == [100, 90, 81])
ok("q5 geometric 5,10,20: f(x) = 2.5*2^x", all(R(5, 2) * 2**n == 5 * 2 ** (n - 1) for n in range(1, 8)))
ok("q6 doubling time of 1.5: 1.71", close(lg(2) / lg(1.5), 1.7095, 5e-4) and close(1.5**1.7095, 2, 1e-3))
ok("q7 20%: triples after 6.03 periods, whole periods: 7; 1.2^6 = 2.986 < 3 < 1.2^7 = 3.583", 1.2**6 < 3 < 1.2**7 and close(1.2**6, 2.986, 5e-4) and close(1.2**7, 3.583, 5e-4))
ok("q8 sequence 4, 12, 36: 4*3^(n-1), 5th term 324", 4 * 3**4 == 324)

print(f"OK: {count} checks passed")
