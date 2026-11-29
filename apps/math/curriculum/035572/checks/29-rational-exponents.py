"""Checks for lesson 29 (rational exponents): recompute every answer."""
from sympy import *

count = 0
def ok(label, cond):
    global count
    assert cond, f"FAILED: {label}"
    count += 1
def same(label, a, b):
    ok(label, simplify(a - b) == 0)

x, a, b, t, n = symbols('x a b t n', positive=True)
R = Rational

# section 2-4
ok("2^-3", R(2)**-3 == R(1,8))
ok("(2/3)^-2", R(2,3)**-2 == R(9,4))
ok("8^(2/3)", R(8)**R(2,3) == 4)
ok("16^(-3/4)", R(16)**R(-3,4) == R(1,8))
ok("(-8)^2 ^(1/6)=2", (R(64))**R(1,6) == 2)
ok("(-8)^(1/3) real root", real_root(-8,3) == -2)
ok("sqrt(-5)^2", sqrt((-5)**2) == 5)
# example 1
e1 = (2*a**3*b**-2)**3*a**-5/(4*a**-2*b**-4)
same("ex1", e1, 2*a**6/b**2)
# example 2
ok("2a", R(8)**R(2,3) == 4)
ok("2b", R(16)**R(-3,4) == R(1,8))
ok("2c", (R(27,8))**R(-2,3) == R(4,9))
ok("2d", R(1,4)**R(-1,2) == 2)
ok("2e", cbrt(4)*cbrt(16) == 4)
# example 3
ok("ex3", simplify(cbrt(9)*R(27)**R(1,2)/R(3)**R(1,6)) == 9)
# example 4
same("4a", cbrt(x**2)*sqrt(x)/x**R(1,6), x)
same("4b", sqrt(x*cbrt(x)), cbrt(x**2))
# example 5
same("5a", (4**(x+1)-2**(2*x))/2**(2*x-1), 6)
same("5b fact", exp(2*x)-5*exp(x)+4, (exp(x)-1)*(exp(x)-4))
same("5b div", (exp(2*x)-5*exp(x)+4)/(exp(x)-1), exp(x)-4)
# example 6
y = symbols('y', real=True)
ok("6a", all(sqrt((v-3)**2) == 3-v for v in [-2, 0, R(5,2)]))
ok("6b", all(real_root((v-3)**3,3) == v-3 for v in [-2,0,5]))
# exercises A
ok("a1", [R(2)**-3, R(-3)**-2, R(2,3)**-3, 5**0, -2**4, (-2)**4] == [R(1,8), R(1,9), R(27,8), 1, -16, 16])
ok("a2", [real_root(-27,3), R(81)**R(1,4), sqrt(49), real_root(-32,5), sqrt((-5)**2)] == [-3,3,7,-2,5])
ok("a3-3", simplify(sqrt(a*sqrt(a)) - a**R(3,4)) == 0)
ok("a3-4", simplify(1/(a**-6)**R(1,3) - a**2) == 0)
ok("a4", [R(27)**R(2,3), R(32)**R(3,5), R(4)**R(-3,2), R(1,16)**R(-3,4), R(1,100)**R(-1,2)] == [9,8,R(1,8),8,10])
same("a5", (a**2*b**-1)**-3/(a**-4*b**2), b/a**2)
# B
same("b1", x**R(3,4)*sqrt(x)/x**R(5,8), x**R(5,8))
ok("b2", R(8)**R(2,3)*R(9)**R(3,2)/36 == 3)
same("b3", 9**(x+1)*3**(x-2)/27**x, 1)
same("b4-1", (2**(n+3)-2**(n+1))/2**n, 6)
same("b4-2", 3**x+3**(x+1)+3**(x+2), 13*3**x)
same("b5-1", t**2-t-6, (t-3)*(t+2))
same("b5-2", (t**2-4)/(t-2), t+2)
same("b5-3", (exp(x)+exp(-x))/exp(x), 1+exp(-2*x))
# C
xs = solve(x + 1/x - 7, x)
ok("c1-1", len(xs) == 2 and all(v > 0 for v in xs))
for v in xs:
    ok("c1-2", simplify(sqrt(v)+1/sqrt(v) - 3) == 0)
    ok("c1-3", simplify(v**R(3,2)+v**R(-3,2) - 18) == 0)
    ok("c1-4", simplify(v**2+v**-2 - 47) == 0)
same("c2-1a", 9**(x+1), 9*(3**x)**2)
same("c2-1b", 27**x, (3**x)**3)
same("c2-1c", 3**(1-x), 3/3**x)
same("c2-2", t**2-4*t-45, (t-9)*(t+5))
same("c2-3", (t**2-81)/(t+9), t-9)
for v in [-3, 0, 1, 4, R(1,2)]:
    ok(f"c3-1 {v}", abs(v-1) + (v-1) == (0 if v <= 1 else 2*(v-1)))
ok("c3-2", real_root(-8,3) == -2 and R(64)**R(1,6) == 2)
for v in [2, 0, 5]:
    ok("c3-3", sqrt(v**2) == v)
ok("c3-3 neg", sqrt((-2)**2) != -2)
# quiz
ok("q1", R(2)**-3*2**5 == 4 and R(3)**5/R(3)**7 == R(1,9))
ok("q3", sqrt((-3)**2) == 3 and real_root(-27,3) == -3)
ok("q4", (1+1)**2 != 1+1)
same("q5", exp(3*x)/exp(x), exp(2*x))
ok("q5b", 2*5 != 25)
ok("q6", R(8)**R(-2,3) == R(1,4) and 5**2 == 25)
# proofs: numeric instances
ok("law1 rational", R(3)**R(1,2)*R(3)**R(1,3) - R(3)**R(5,6) == 0 or abs(N(sqrt(3)*cbrt(3)-3**R(5,6)))<1e-12)
ok("ratio rep", abs(N(R(5)**R(2,3) - R(5)**R(4,6)))<1e-12)


# ---------------------------------------------------------------------------
# Added in review: answers and claims that had no assertion behind them.
# ---------------------------------------------------------------------------
def num(label, u, v):
    """Numeric equality to 25 digits (for radicals sympy keeps unevaluated)."""
    ok(label, abs(N(u - v, 40)) < 1e-25)

y = symbols('y', real=True)
m = symbols('m', positive=True)

# section 1: integer-exponent claims
ok("s1 (2^3)^2", (2**3)**2 == 8**2 == 64 == 2**6 and 3*2 == 6)
ok("s1 2^3*3^3=6^3", 2**3*3**3 == 6**3)
ok("s1 2^3*2^4 != 4^7", 2**3*2**4 == 2**7 and 2**7 != 4**7)
same("s1 (a+b)^2", expand((a+b)**2), a**2+2*a*b+b**2)
ok("s1 (a+b)^n != a^n+b^n instance", (1+1)**3 != 1**3+1**3)
# section 2
ok("s2 5^0", R(5)**0 == 1)
ok("s2 negative exponent keeps sign", R(2)**-3 > 0)
same("s2 a^0, a^-n from law 2", a**3/a**3, 1)
same("s2 a^-n", a**0/a**3, 1/a**3)
# section 3: roots
ok("s3 roots", root(27,3) == 3 and real_root(-27,3) == -3 and (-3)**3 == -27
   and root(81,4) == 3 and real_root(-32,5) == -2)
ok("s3 even root of negative not real", sqrt(-4).is_real is False and root(-16,4).is_real is False)
ok("s3 no real b with b^4=-16", solveset(y**4 + 16, y, S.Reals) == S.EmptySet)
ok("s3 x^2=9", solveset(y**2 - 9, y, S.Reals) == FiniteSet(-3, 3))
ok("s3 sqrt(a^2)=|a|", sqrt(y**2) == Abs(y) and (y**4)**R(1,4) == Abs(y))
ok("s3 odd root of power", all(real_root(R(v)**3,3) == v and real_root(R(v)**5,5) == v
                               for v in [-4, -1, 0, 2, R(-3,2)]))
ok("s3 sqrt((-4)(-9))", sqrt((-4)*(-9)) == 6)
# root laws 1-4, instances computed through the root definition
num("s3 root law 1", root(5*7,3), root(5,3)*root(7,3))
num("s3 root law 2", root(R(5,7),4), root(5,4)/root(7,4))
num("s3 root law 3", root(root(5,3),4), root(5,12))
num("s3 root law 4 (k>0)", root(5**3,4), root(5,4)**3)
num("s3 root law 4 (k<0)", root(R(5)**-2,3), root(5,3)**-2)
same("s3 root law 1 symbolic", root(a*b,n), root(a,n)*root(b,n))
# section 4
ok("s4 (2^(1/2))^2", (R(2)**R(1,2))**2 == 2 and sqrt(2)**2 == 2)
ok("s4 8^(2/3) both orders", root(8**2,3) == 4 and root(64,3) == 4 and root(8,3)**2 == 4)
ok("s4 16^(-3/4) via root", 1/root(16,4)**3 == R(1,8))
num("s4 p/q = pk/qk", root(5**2,3), root(5**(2*4),3*4))
same("s4 table 3/5", root(a**3,5), a**R(3,5))
same("s4 table -1/2", 1/sqrt(a), a**R(-1,2))
same("s4 table -2/3", 1/root(a**2,3), a**R(-2,3))
# the negative-base warning: both sides, computed separately
ok("s4 ((-8)^2)^(1/6)", (-8)**2 == 64 and root((-8)**2, 6) == 2)
ok("s4 (-8)^(2*(1/6)) exponent", 2*R(1,6) == R(1,3) and real_root(-8,3) == -2 and (-2)**3 == -8)
ok("s4 the two differ", root((-8)**2, 6) != real_root(-8,3))
# section 5: the five laws with rational exponents, via the root definition
r_, s_ = R(2,3), R(3,4)
num("s5 law 1", root(5**2,3)*root(5**3,4), root(5**17,12))
ok("s5 law 1 exponent", r_ + s_ == R(17,12))
num("s5 law 2", root(5**3,4)/root(5**2,3), root(5,12))
num("s5 law 3", root(root(5**2,3)**3,4), root(5,2))
num("s5 law 4", root((5*7)**2,3), root(5**2,3)*root(7**2,3))
num("s5 law 5", root(R(5,7)**2,3), root(5**2,3)/root(7**2,3))
same("s5 law 1 symbolic", a**R(2,3)*a**R(3,4), a**R(17,12))
same("s5 (a^(1/m))^(1/n)", (a**(1/m))**(1/n), a**(1/(m*n)))
# section 6
ok("s6 common bases", 8 == 2**3 and R(1,4) == R(2)**-2 and R('0.25') == R(2)**-2 and 27 == 3**3)
num("s6 cbrt 9", root(9,3), R(3)**R(2,3))
# section 7 table
same("s7 a^(x+1)", a**(x+1), a*a**x)
same("s7 a^(x-2)", a**(x-2), a**x/a**2)
same("s7 a^(2x)", a**(2*x), (a**x)**2)
same("s7 a^(-x)", a**(-x), 1/a**x)
same("s7 4^x", 4**x, (2**x)**2)
same("s7 4^x b", 4**x, 2**(2*x))
same("s7 6^x", (2*3)**x, 2**x*3**x)
same("s7 e", exp(x+1), E*exp(x))
ok("s7 t^2-5t+4", factor(t**2-5*t+4) == (t-1)*(t-4))
# worked-example intermediate steps
same("ex1 step 1", (2*a**3*b**-2)**3, 8*a**9*b**-6)
same("ex1 step 2", 8*a**9*b**-6*a**-5, 8*a**4*b**-6)
ok("ex1 exponents", 4-(-2) == 6 and -6-(-4) == -2)
ok("ex2c step", root(R(8,27),3) == R(2,3))
ok("ex2e alt", R(2,3)+R(4,3) == 2)
ok("ex3 exponents", R(2,3)+R(3,2)-R(1,6) == R(12,6) == 2 and R(2,3) == R(4,6) and R(3,2) == R(9,6))
num("ex3 numeric", root(9,3)*sqrt(27)/root(3,6), 9)
ok("ex4a exponents", R(2,3)+R(1,2)-R(1,6) == 1)
ok("ex4b exponents", (1+R(1,3))*R(1,2) == R(2,3))
for v in [R(1,3), 2, 7]:
    num(f"ex4 numeric {v}", root(v**2,3)*sqrt(v)/root(v,6), v)
    num(f"ex4b numeric {v}", sqrt(v*root(v,3)), root(v**2,3))
same("ex5a numerator", 4**(x+1)-2**(2*x), 3*2**(2*x))
same("ex5b expand", expand((exp(x)-1)*(exp(x)-4)), exp(2*x)-4*exp(x)-exp(x)+4)
ok("ex6a symbolic", sqrt(factor(y**2-6*y+9)) == Abs(y-3))
ok("ex6a x<3", all(sqrt(v**2-6*v+9) == 3-v for v in [-5, 0, R(29,10)]))
# exercises A
ok("a2 fourth root of -16", root(-16,4).is_real is False)
same("a3-1", root(a**3,5), a**R(3,5))
same("a3-2", 1/root(a,4), a**R(-1,4))
same("a3-4 inner", root(a**-6,3), a**-2)
same("a3 last", a**R(-2,3), 1/root(a**2,3))
for v in [R(1,2), 3]:
    num(f"a3-3 numeric {v}", sqrt(v*sqrt(v)), root(v**3,4))
ok("a4 via roots", [root(27,3)**2, root(32,5)**3, 1/sqrt(4)**3, root(16,4)**3, sqrt(100)] == [9,8,R(1,8),8,10])
same("a5 step", (a**2*b**-1)**-3, a**-6*b**3)
# exercises B
ok("b1 exponents", R(3,4)+R(1,2)-R(5,8) == R(5,8) and R(6,8)+R(4,8)-R(5,8) == R(5,8))
for v in [R(1,3), 2, 7]:
    num(f"b1 numeric {v}", root(v**3,4)*sqrt(v)/root(v**5,8), root(v**5,8))
ok("b2 steps", root(8,3)**2 == 4 and sqrt(9)**3 == 27 and R(4*27,36) == R(108,36) == 3 and 6**2 == 36)
ok("b3 exponents", expand((2*y+2)+(y-2)-3*y) == 0)
same("b5-1 in e^x", exp(2*x)-exp(x)-6, (exp(x)-3)*(exp(x)+2))
ok("b5-1 sum/product", -3+2 == -1 and (-3)*2 == -6)
same("b5-2 in e^x", (exp(2*x)-4)/(exp(x)-2), exp(x)+2)
# exercises C
ok("c1-1 quadratic", discriminant(y**2-7*y+1, y) == 45
   and set(solve(y**2-7*y+1, y)) == {(7+sqrt(45))/2, (7-sqrt(45))/2}
   and all(v > 0 for v in solve(y**2-7*y+1, y)))
u = symbols('u', positive=True)          # u = sqrt(x)
same("c1-2 identity", expand((u+1/u)**2), u**2+2+u**-2)
same("c1-3 identity", expand((u+1/u)**3), (u**3+u**-3)+3*(u+1/u))
ok("c1 numbers", 7+2 == 9 and 3**3-3*3 == 18 and 7**2-2 == 47)
same("c2-2 in 3^x", 9**x-4*3**x-45, (3**x-9)*(3**x+5))
same("c2-3 in 3^x", (9**x-81)/(3**x+9), 3**x-9)
ok("c2-2 sum/product", -9+5 == -4 and (-9)*5 == -45)
for v in [-3, 0, 1, 4, R(1,2)]:
    ok(f"c3-1 expression {v}", sqrt((v-1)**2) + real_root((v-1)**3, 3) == (0 if v <= 1 else 2*(v-1)))
ok("c3-2 chain", R(1,3) == R(2,6) and root((-8)**2,6) == 2)
ok("c3-3 sqrt(a^2)=a only for a>=0", all((sqrt(R(v)**2) == v) == (v >= 0) for v in [-3, R(-1,2), 0, 2, 5]))
ok("c3-3 cube root for all a", all(real_root(R(v)**3,3) == v for v in [-3, R(-1,2), 0, 2, 5]))
ok("c3-3 (sqrt a)^2", all(sqrt(R(v))**2 == v for v in [0, 2, R(1,3)]) and sqrt(-2).is_real is False)
# common mistakes
ok("m1", (1+1)**2 == 4 and 1+1 == 2 and sqrt(9+16) == 5 and sqrt(9)+sqrt(16) == 7)
ok("m2", 2**3*2**4 == 2**7 != 4**7)
same("m3", 2**x+2**x, 2**(x+1))
ok("m3 not 2^(2x)", (2**x+2**x - 2**(2*x)).subs(x, 2) != 0)
same("m3 e", exp(x)*exp(x), exp(2*x))
ok("m4", (2**3)**2 == 2**6 and 2**(3**2) == 2**9 and 2**6 != 2**9)
ok("m6", R(2)**-3 == R(1,8))
ok("m9", R(9)**R(1,2) == 3 and R(9,2) == R('4.5'))
ok("m11", (2**3)**2 == 2**6 == 64 and 2**3*2 == 2**4 == 16 and 2**(3+2) == 32)
# quiz
same("q2a", a**R(3,4), root(a**3,4))
same("q2b", 1/root(a**2,5), a**R(-2,5))
ok("q5 real claim", simplify(exp(x)+exp(x) - 2*exp(x)) == 0 and (2*exp(x) - exp(2*x)).subs(x, 1) != 0)
xq = log(5, 2)                           # the x with 2^x = 5
ok("q6 real claim", simplify(2**xq - 5) == 0 and simplify(4**xq - 25) == 0)
num("q6 numeric", 4**xq, 25)

print(f"\n{count} checks passed")
