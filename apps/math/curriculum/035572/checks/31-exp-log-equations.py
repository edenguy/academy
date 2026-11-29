# Check for lesson 31: exponential and logarithmic equations and inequalities.
import math
import sympy as sp

R = sp.Rational
n_ok = 0


def ok(label, cond):
    global n_ok
    assert cond, "FAIL: " + label
    n_ok += 1


def close(a, b, tol=6e-5):
    return abs(float(a) - float(b)) < tol


lg = math.log10
x, t = sp.symbols('x t', real=True)
L2, L3, L5 = 0.30103, 0.47712, 0.69897

# --- Explanation
ok("8^(x-1)=4^x -> x=3", 8**(3 - 1) == 4**3)
ok("4^x-3*2^x-4 roots", sp.solve(t**2 - 3*t - 4, t) == [-1, 4])
ok("3^(x+1)+3^(x-1)=30 at x=2", 3**3 + 3**1 == 30)
ok("log2(x^2-9)=4 -> x^2=25", sp.solve(x**2 - 9 - 16, x) == [-5, 5])
ok("x=5 in domain, value 4", math.log2(8) + math.log2(2) == 4)
ok("log2(x^2)=6 -> +-8", math.log2(64) == 6 and math.log2(8) == 3)
ok("(1/2)^3 > (1/2)^5", R(1, 2)**3 > R(1, 2)**5)

# --- Example 1
ok("1a", 3**(2*R(5, 2) - 1) == 81)
ok("1b", 4**3 == 8**2)
ok("1c", R(1, 2)**(-5) == 32)
ok("1d", sp.simplify(sp.Integer(2)**R(5, 3)*sp.Integer(4)**(R(5, 3)+1) - 128) == 0)
ok("1e", close((2*L2 + L3)/L5, 1.5440, 6e-4) and close(math.log(12, 5), 1.5440, 1e-4))
ok("1f", close(L3/(L3 - L2), 2.7095, 6e-4) and close(2**2.7095, 3**1.7095, 2e-3))

# --- Example 2
ok("2a", sp.solve(t**2 - 3*t - 4, t) == [-1, 4])
ok("2b", sp.Integer(3)**(2 + 1) + sp.Integer(3)**(2 - 1) == 30)
ok("2c roots", sp.solve(t**2 - 6*t + 8, t) == [2, 4])
ok("2c x=1", 2 + 8*R(1, 2) == 6)
ok("2c x=2", 4 + 8*R(1, 4) == 6)

# --- Example 3
ok("3a boundary", 2**(3*2 - 1) == 32)
ok("3b", R(1, 3)**3 == R(1, 27) and R(1, 3)**4 < R(1, 27) and R(1, 3)**2 >= R(1, 27))
ok("3c", close(1/L3, 2.0959, 6e-4) and close(math.log(10, 3), 2.0959, 1e-4))
ok("3e", sp.solve(t**2 - 5*t + 4, t) == [1, 4])
ok("3e test x=1", 4**1 - 5*2 + 4 < 0 and 4**3 - 5*8 + 4 > 0 and 4**-1 - 5*0.5 + 4 > 0)

# --- Example 4
ok("4b roots", sp.solve(x**2 - 5*x + 4, x) == [1, 4])
ok("4b x=4", math.log(4, 4) == 1 and math.log2(2) == 1)
ok("4c", 2**1 == 2 and 2**2 == 4 and sp.solve(t**2 - 3*t + 2, t) == [1, 2])
ok("4d", 2**6 == 64 and (-8)**2 == 64)

# --- Example 5
ok("5a", 2**3 == 8)
ok("5b", close(math.log(1/8, 0.5), 3))
ok("5b x=1/2", close(math.log(0.5, 0.5), 1) and 1 < 2)
ok("5c roots", sp.factor(x**2 - 2*x - 3) == (x - 3)*(x + 1))
ok("5c x=3", math.log(3, 3) + math.log(1, 3) == 1)
ok("5d", sp.factor(x**2 - x - 6) == (x - 3)*(x + 2))

# --- Example 6 (Sleepy)
ok("6 1h", close(4*0.84, 3.36))
ok("6 6h", close(4*0.84**6, 1.4052, 1e-3))
ok("6 24h", close(4*0.84**24, 0.0609, 1e-3))
ok("6 lg0.84", close(lg(0.84), -0.07572, 1e-5))
ok("6 lg0.025", close(lg(0.025), -1.60206, 1e-5) and close(lg(1/40), -1.60206, 1e-5))
ok("6 t>21.16", close(lg(0.025)/lg(0.84), 21.157, 2e-3))
ok("6 t=20 above", 4*0.84**20 > 0.1 and 4*0.84**24 < 0.1)
ok("6 t=20 value", close(4*0.84**20, 0.122, 1e-3))
ok("6 half life", close(lg(0.5)/lg(0.84), 3.9755, 2e-3))

# --- Level A
ok("a1a", 2**7 == 128)
ok("a1b", 3**(5 - 2) == 27)
ok("a1c", 5**(2*1 + 1) == 125)
ok("a1d", R(1, 2)**(-4) == 16)
ok("a1e", 4**3 == 2**(3 + 3))
ok("a1f", R(1, 10)**3 == R(1, 1000))
ok("a1g", sp.simplify(sp.Integer(27)**R(2, 3) - 9) == 0)
ok("a2c", sp.Integer(5)**-2 == R(1, 25))
ok("a2e", 2**3 + 3 == 11)
ok("a3a", close((1 + L2)/L3, 2.7268, 6e-4) and close(math.log(20, 3), 2.7268, 1e-4))
ok("a3b", close((L3 - 1)/L2, -1.7370, 6e-4) and close(math.log(0.3, 2), -1.7370, 1e-4))
ok("a3c", close(L2/L5, 0.4307, 6e-4) and close(math.log(2, 5), 0.4307, 1e-4))
ok("a4a", 2**4 == 16)
ok("a4b", 3**4 == 81)
ok("a4c", R(1, 2)**-3 == 8 and R(1, 2)**-4 > 8)
ok("a4d", R(1, 5)**3 == R(1, 125) and R(1, 5)**4 < R(1, 125))
ok("a5a", math.log2(32) == 5)
ok("a5b", math.log(9, 3) == 2 and 10 - 1 == 9)
ok("a5c", 4**3 == 64)
ok("a5d", close(math.log(11, 5), math.log(2*4 + 3, 5)))
ok("a5e", R(1, 2)**-3 == 8)
ok("a5f", sp.solve(x + 1 - (3*x - 5), x) == [3] and math.log2(4) == 2)

# --- Level B
ok("b1a", sp.solve(t**2 - 6*t + 8, t) == [2, 4])
ok("b1b", sp.solve(t**2 - 10*t + 9, t) == [1, 9])
ok("b1c", 2**(2 + 2) + 2**2 == 20)
ok("b1d", sp.solve(t**2 - 4*t - 5, t) == [-1, 5] and 25 - 4*5 - 5 == 0)
ok("b1e", sp.solve(t**2 - 9*t + 8, t) == [1, 8] and 1 + 8 == 9 and 8 + 1 == 9)
ok("b2a", close(L5/(L5 - L2), 1.7565, 6e-4) and close(2**1.7565, 5**0.7565, 1e-2))
ok("b2b", close((3*L2 - L3)/(L3 - L2), 2.4190, 6e-4) and close(3**3.4190, 2**5.4190, 1e-1))
ok("b2c", 6**2 == 36)
ok("b3a", R(1, 2)**3 == R(1, 8) and 2*2 - 1 == 3)
ok("b3b", sp.solve(t**2 - 4*t + 3, t) == [1, 3])
ok("b3c", close(0.84510/L2, 2.8074, 6e-4) and close(math.log2(7), 2.8074, 1e-4))
ok("b3d", R(2, 3)**-2 == R(9, 4) and R(2, 3)**-3 > R(9, 4))
ok("b4a", sp.solve(x**2 - 2*x - 8, x) == [-2, 4] and math.log2(4) + math.log2(2) == 3)
ok("b4b", sp.solve((x - 1)**2 - (x + 5), x) == [-1, 4] and 2*math.log(3, 3) == math.log(9, 3))
ok("b4c", 4**2 == 16 and (-4)**2 == 16)
ok("b4d", sp.solve(t**2 - t - 2, t) == [-1, 2] and 3**2 == 9)
ok("b4e", sp.solve(2*t**2 - 5*t + 2, t) == [R(1, 2), 2] and close(math.log(2, 4) + math.log(4, 2), 2.5) and close(math.log(2, math.sqrt(2)) + math.log2(math.sqrt(2)), 2.5))
ok("b5a", 3**2 == 9 and 2*5 - 1 >= 9 and 2*4 - 1 < 9)
ok("b5b", R(1, 2)**-2 == 4)
ok("b5c", sp.factor(x**2 - 3*x - 4) == (x - 4)*(x + 1))
ok("b5d num", 2 - 1 >= 0 and 4 - 1 >= 2*4 - 5 and 5 - 1 < 2*5 - 5)

# --- Level C
ok("c1 sec1", sp.simplify(sp.Rational(5, 8)*sp.Symbol('a')**3 - 5*(sp.Symbol('a')/2)**3 ) == 0)
ok("c1 sec2", close(L5/L2, 2.3219, 6e-4) and close(math.log2(5), 2.3219, 1e-4))
ok("c1 interval", 2 < math.log2(5) < 3)
ok("c2 Lishon", close(lg(0.5)/lg(0.97), 22.757, 1e-2) and close(-0.30103/-0.01323, 22.757, 1e-2))
ok("c2 lg0.97", close(lg(0.97), -0.01323, 1e-5))
ok("c2 Numon", 0.5**1 == 0.5)
ok("c2 Tnuma", all(1.15**s >= 1 for s in range(0, 50)))
ok("c3 domain f", sp.factor(x**2 - 3*x) == x*(x - 3))
ok("c3 roots", sp.solve(x**2 - 4*x - 5, x) == [-1, 5])
ok("c3 x=5", 25 - 15 == 5 + 5)
ok("c3 x=-1", 1 + 3 == -1 + 5)
ok("c3 ineq tests", all((s*s - 3*s < s + 5) == v for s, v in [(-0.5, True), (4, True), (6, False), (-2, False), (-4, False)]))
ok("c4a", close(L2/lg(1.04), 17.673, 5e-2) and 1.04**17 < 2 <= 1.04**18)
ok("c4a approx", close(lg(1.04), 0.01703, 1e-5))
ok("c4b", close(L3/lg(1.04), 28.011, 5e-2) and 1.04**28 < 3 <= 1.04**29)
ok("c4c", close(2**0.1, 1.0718, 1e-4) and close(100*(2**0.1 - 1), 7.18, 1e-2))

# --- Quiz
ok("q1", 5**(2 + 1) == 125)
ok("q2", 2**3 + 0 == 8 and 3 - 7 == -4)
ok("q3", sp.solve(t**2 - 4*t + 3, t) == [1, 3])
ok("q4", R(1, 2)**3 < R(1, 4))
ok("q5", 2**3 == 8 and 8 + 1 == 9)
ok("q6", sp.solve(x**2 - 8*x - 9, x) == [-1, 9] and math.log(9, 3) + math.log(1, 3) == 2)
ok("q7", close(math.log(R(1, 4), R(1, 3)) , 1.2619, 1e-3) and math.log(R(1, 3), R(1, 3)) == 1)
ok("q8 1/16", 0.5**4 == 1/16)
ok("q8 1/10", close(-1/lg(0.5), 3.3219, 1e-3))

# --- Reviewer additions: solution sets of every inequality, by sampling, and
# --- equations whose roots were only checked by substitution.
def lb(b, v):
    return math.log(v)/math.log(b)


def truth_set(f, lo=-12.0, hi=12.0, n=4801):
    """Sample f on a grid of step 0.005; return the maximal runs where it holds."""
    runs, start, prev = [], None, None
    for i in range(n):
        v = lo + (hi - lo)*i/(n - 1)
        try:
            r = bool(f(v))
        except (ValueError, ZeroDivisionError):
            r = False
        if r and start is None:
            start = v
        if not r and start is not None:
            runs.append((start, prev))
            start = None
        prev = v
    if start is not None:
        runs.append((start, prev))
    return runs


def same(runs, expected, tol=0.011):
    return len(runs) == len(expected) and all(
        abs(a - c) < tol and abs(b - d) < tol for (a, b), (c, d) in zip(runs, expected))


E = 1e-9
INEQ = [
    ("3a x<2", lambda v: 2**(3*v - 1) < 32, [(-12, 2)]),
    ("3b x<=3", lambda v: (1/3)**v >= 1/27 - 1e-15, [(-12, 3)]),
    ("3c x>log3(10)", lambda v: 3**v > 10, [(2.0959, 12)]),
    ("3d all x", lambda v: 2**v > -5, [(-12, 12)]),
    ("3e 0<x<2", lambda v: 4**v - 5*2**v + 4 < 0, [(0, 2)]),
    ("5a 1<x<9", lambda v: math.log2(v - 1) < 3, [(1, 9)]),
    ("5b 0<x<=1/4", lambda v: lb(0.5, v) >= 2 - E, [(0, 0.25)]),
    ("5c 2<x<=3", lambda v: lb(3, v) + lb(3, v - 2) <= 1 + E, [(2, 3)]),
    ("5d x<-2 or x>3", lambda v: math.log2(v*v - v - 6) is not None, [(-12, -2), (3, 12)]),
    ("a4a x<4", lambda v: 2**v < 16, [(-12, 4)]),
    ("a4b x>=3", lambda v: 3**(v + 1) >= 81 - E, [(3, 12)]),
    ("a4c x<-3", lambda v: 0.5**v > 8, [(-12, -3)]),
    ("a4d x>=3", lambda v: 0.2**v <= 1/125 + 1e-15, [(3, 12)]),
    ("a4e all x", lambda v: 2**v > -3, [(-12, 12)]),
    ("b3a x>=2", lambda v: 0.5**(2*v - 1) <= 1/8 + 1e-15, [(2, 12)]),
    ("b3b 0<x<1", lambda v: 9**v - 4*3**v + 3 < 0, [(0, 1)]),
    ("b3c x>=log2(7)", lambda v: 2**v >= 7, [(2.8074, 12)]),
    ("b3d x<-2", lambda v: (2/3)**v > 9/4 + E, [(-12, -2)]),
    ("b5a x>=5", lambda v: lb(3, 2*v - 1) >= 2 - E, [(5, 12)]),
    ("b5b -1<x<3", lambda v: lb(0.5, v + 1) > -2, [(-1, 3)]),
    ("b5c 3<x<4", lambda v: math.log2(v) + math.log2(v - 3) < 2, [(3, 4)]),
    ("b5d 5/2<x<=4", lambda v: lb(0.5, v - 1) <= lb(0.5, 2*v - 5) + E, [(2.5, 4)]),
    ("c3a domain f", lambda v: math.log2(v*v - 3*v) is not None, [(-12, 0), (3, 12)]),
    ("c3c -1<x<0 or 3<x<5", lambda v: math.log2(v*v - 3*v) < math.log2(v + 5), [(-1, 0), (3, 5)]),
    ("q4 x>2", lambda v: 0.5**v < 0.25, [(2, 12)]),
    ("q7 0<x<1/3", lambda v: lb(1/3, v) > 1, [(0, 1/3)]),
    ("q8 t>4", lambda v: 0.5**v < 1/16, [(4, 12)]),
]
for label, f, expected in INEQ:
    ok("set " + label, same(truth_set(f), expected))

# equations solved outright (not only substituted)
ok("1a solve", sp.solve(sp.Eq(3**(2*x - 1), 81), x) == [R(5, 2)])
ok("1d solve", sp.solve(sp.Eq(2**x*4**(x + 1), 128), x) == [R(5, 3)])
ok("2c solve", sp.solve(sp.Eq(2**x + 8*2**(-x), 6), x) == [1, 2])
ok("2a solve", sp.solve(sp.Eq(4**x - 3*2**x - 4, 0), x) == [2])
ok("b1d solve", sp.solve(sp.Eq(25**x - 4*5**x - 5, 0), x) == [1])
ok("1g/a2 no solution", all(3**s > 0 and 2**s > 0 for s in range(-40, 40)))
ok("a2d", 2 - 3 == -1)
ok("4a only x=5 in domain", 5 > 3 and not (-5 > 3))
ok("4b x=1 outside domain", not (1 > 2) and 4 > 2)
ok("b4d x=1/3", close(lb(3, 1/3)**2 - lb(3, 1/3) - 2, 0, 1e-9))
ok("q6 x=-1 outside domain", not (-1 > 8))
ok("section 7 zeros of 4^x-5*2^x+4", 4**0 - 5*2**0 + 4 == 0 and 4**2 - 5*2**2 + 4 == 0)
# quiz 9: log2(x^2) = 2*log2|x| for x != 0, and 2*log2(x) undefined for x < 0
ok("q9", all(close(math.log2(s*s), 2*math.log2(abs(s)), 1e-9) for s in (-8, -0.5, 3)))
# C1: at x = log2(5) the two cultures are equal for any K and b (a = 2b)
ok("c1 equal counts", all(close(K*(2*b)**math.log2(5), 5*K*b**math.log2(5), 1e-6*K*b**3)
                          for K in (1, 300) for b in (0.7, 1.3, 2)))
ok("c1 second measurement", all(close(5*K*b**3, R(5, 8)*K*(2*b)**3, 1e-9) for K in (1, 300) for b in (R(7, 10), 2)))
ok("c4 with the given lg values", close(L2/0.01703, 17.68, 6e-3) and close(L3/0.01703, 28.02, 6e-3))
ok("c2 Lishon rounds to 22.8", round(-0.30103/-0.01323, 1) == 22.8 and round(lg(0.5)/lg(0.97), 1) == 22.8)
ok("6 rounded given values", close(-1.60206/-0.07572, 21.16, 6e-3) and close(-0.30103/-0.07572, 3.98, 6e-3))

print("OK: %d checks passed" % n_ok)
