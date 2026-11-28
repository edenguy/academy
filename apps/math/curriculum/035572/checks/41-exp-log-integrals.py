"""Checks for lesson 41 (41-exp-log-integrals.md). Run: python3 -I 41-exp-log-integrals.py

Every antiderivative in the lesson is verified by differentiating it (symbolically,
evaluated at sample points inside the stated domain); every definite integral is
compared with numerical integration and with the stated closed form.
"""
import math
import sympy as sp

R = sp.Rational
x = sp.Symbol("x", real=True)
k = sp.Symbol("k", positive=True)
E = sp.E
L = sp.log
count = 0


def ok(label, cond):
    global count
    assert bool(cond), "FAIL: " + label
    count += 1
    print(f"ok  {label}")


def anti(F, f, pts):
    """F' == f at every sample point (exact derivative, evaluated numerically)."""
    d = sp.diff(F, x)
    return all(abs(float(sp.N(d.subs(x, p) - f.subs(x, p), 30))) < 1e-12 for p in pts)


def definite(F, f, a, b, value):
    """F(b)-F(a) equals the stated value and the numerical integral of f."""
    byF = sp.N(F.subs(x, b) - F.subs(x, a), 30)
    num = sp.Integral(f, (x, a, b)).evalf(25)
    return abs(float(byF - sp.N(value, 30))) < 1e-12 and abs(float(byF - num)) < 1e-9


POS = [R(1, 3), 1, 2, R(7, 2), 5]
NEG = [-5, R(-7, 2), -2, -1, R(-1, 3)]
ANY = NEG + POS

# ---------------------------------------------------------------- Explanation
# 2. the three basic antiderivatives
ok("e^x", anti(sp.exp(x), sp.exp(x), ANY))
for a in (2, 3, 5, R(1, 2)):
    ok(f"a^x / ln a, a={a}", anti(sp.Rational(a) ** x / L(a), sp.Rational(a) ** x, ANY))
ok("ln|x| on x>0 and x<0", anti(L(sp.Abs(x)), 1 / x, ANY))
ok("(ln(-x))' = 1/x for x<0", anti(L(-x), 1 / x, NEG))
ok("ln|3x| is an antiderivative of 1/x", anti(L(sp.Abs(3 * x)), 1 / x, ANY))
ok("ln|3x| = ln3 + ln|x|", all(abs(float(L(sp.Abs(3 * p)) - L(3) - L(sp.Abs(p)))) < 1e-12 for p in ANY))
ok("integral 1/x over [-3,-1] = -ln 3", definite(L(sp.Abs(x)), 1 / x, -3, -1, -L(3)))

# 3. sum
ok("5e^x + 2/x - 3x^2", anti(5 * sp.exp(x) + 2 * L(sp.Abs(x)) - x ** 3, 5 * sp.exp(x) + 2 / x - 3 * x ** 2, ANY))

# 4. linear inner function, general formulas (numeric k, b)
for kk, bb in ((3, -1), (-1, 0), (R(-1, 2), 4), (5, 2)):
    ok(f"e^(kx+b)/k, k={kk}, b={bb}", anti(sp.exp(kk * x + bb) / kk, sp.exp(kk * x + bb), ANY))
    ok(f"a^(kx+b)/(k ln a), a=7, k={kk}, b={bb}", anti(7 ** (kk * x + bb) / (kk * L(7)), 7 ** (kk * x + bb), ANY))
    pts = [p for p in ANY if kk * p + bb != 0]
    ok(f"ln|kx+b|/k, k={kk}, b={bb}", anti(L(sp.Abs(kk * x + bb)) / kk, 1 / (kk * x + bb), pts))
ok("e^(3x-1) -> e^(3x-1)/3", anti(sp.exp(3 * x - 1) / 3, sp.exp(3 * x - 1), ANY))
ok("e^-x -> -e^-x", anti(-sp.exp(-x), sp.exp(-x), ANY))
ok("1/(2x+5) -> (1/2) ln|2x+5|", anti(R(1, 2) * L(sp.Abs(2 * x + 5)), 1 / (2 * x + 5), ANY))

# 5. f'/f
ok("2(3x^2+1)/(x^3+x) -> 2 ln|x^3+x|", anti(2 * L(sp.Abs(x ** 3 + x)), (6 * x ** 2 + 2) / (x ** 3 + x), [p for p in ANY if p != 0]))
ok("(2x+3)/(x^2+3x+5) -> ln(x^2+3x+5)", anti(L(x ** 2 + 3 * x + 5), (2 * x + 3) / (x ** 2 + 3 * x + 5), ANY))
ok("x^2+3x+5 has negative discriminant (positive everywhere)", 9 - 4 * 5 < 0 and all((p ** 2 + 3 * p + 5) > 0 for p in ANY))
fgen = sp.Function("f")
ok("(ln|f|)' = f'/f symbolically (f>0 branch)", sp.simplify(sp.diff(L(fgen(x)), x) - sp.diff(fgen(x), x) / fgen(x)) == 0)
ok("(ln(-f))' = f'/f", sp.simplify(sp.diff(L(-fgen(x)), x) - sp.diff(fgen(x), x) / fgen(x)) == 0)

# 6. product with inner derivative
ok("x e^(x^2) -> e^(x^2)/2", anti(sp.exp(x ** 2) / 2, x * sp.exp(x ** 2), ANY))
ok("ln x / x -> (ln x)^2/2", anti(L(x) ** 2 / 2, L(x) / x, POS))

# 7. rational combos
ok("(x^2+3x+2)/x = x+3+2/x", sp.simplify((x ** 2 + 3 * x + 2) / x - (x + 3 + 2 / x)) == 0)
ok("(x^2+3x+2)/x -> x^2/2+3x+2 ln x", anti(x ** 2 / 2 + 3 * x + 2 * L(x), (x ** 2 + 3 * x + 2) / x, POS))
ok("(1+ln x)/(x ln x) = 1/(x ln x) + 1/x", sp.simplify((1 + L(x)) / (x * L(x)) - 1 / (x * L(x)) - 1 / x) == 0)
ok("(x ln x)' = ln x + 1", sp.simplify(sp.diff(x * L(x), x) - (L(x) + 1)) == 0)

# 8. definite
ok("int_0^1 e^2x = (e^2-1)/2", definite(sp.exp(2 * x) / 2, sp.exp(2 * x), 0, 1, (E ** 2 - 1) / 2))

# ------------------------------------------------------------ Solved examples
# Example 1
f1 = 3 * 2 ** x + 7 / x - sp.exp(x)
ok("ex1", anti(3 * 2 ** x / L(2) + 7 * L(x) - sp.exp(x), f1, POS))
# Example 2
ok("ex2a e^(3x-1)/3", anti(sp.exp(3 * x - 1) / 3, sp.exp(3 * x - 1), ANY))
ok("ex2b -4^(1-x)/ln4", anti(-(4 ** (1 - x)) / L(4), 4 ** (1 - x), ANY))
ok("ex2c (5/2) ln(2x-6) on x>3", anti(R(5, 2) * L(2 * x - 6), 5 / (2 * x - 6), [R(7, 2), 4, 9]))
# Example 3
ok("ex3a", anti(L(x ** 2 + 3 * x + 5), (2 * x + 3) / (x ** 2 + 3 * x + 5), ANY))
ok("ex3b", anti(L(sp.exp(x) + 4), sp.exp(x) / (sp.exp(x) + 4), ANY))
ok("ex3c (1/3) ln(x^3-1) on x>1", anti(L(x ** 3 - 1) / 3, x ** 2 / (x ** 3 - 1), [R(3, 2), 2, 5]))
ok("ex3d x + ln x", anti(x + L(x), (x + 1) / x, POS))
# Example 4
ok("ex4a e^(x^2)/2 times", anti(sp.exp(x ** 2) / 2, x * sp.exp(x ** 2), ANY))
ok("ex4b (ln x)^2/2", anti(L(x) ** 2 / 2, L(x) / x, POS))

# Example 5 [Bagrut summer 2025 moed B, Q5 ה(1)]
integrand5 = 1 / (x * L(x)) + 1 / x
ok("ex5: integrand = (1+ln x)/(x ln x) = g", sp.simplify(integrand5 - (1 + L(x)) / (x * L(x))) == 0)
p5 = x * L(x)
ok("ex5 route B antiderivative ln(x ln x)", anti(L(p5), integrand5, [R(7, 2), 4, 10]))
G5 = L(L(x)) + L(x)
ok("ex5 route A antiderivative ln(ln x)+ln x", anti(G5, integrand5, [R(7, 2), 4, 10]))
ok("ex5 f*g = 1", sp.simplify((x * L(x) / (1 + L(x))) * ((1 + L(x)) / (x * L(x))) - 1) == 0)
for kv in (R(3, 2), 2, 3, 5):
    val = sp.N(sp.Integral(integrand5, (x, sp.exp(kv), sp.exp(2 * kv))).evalf(25))
    ok(f"ex5 numeric k={kv}: integral = k + ln 2", abs(float(val - (kv + L(2)))) < 1e-8)
    ok(f"ex5 route A = route B = k+ln2 at k={kv}", abs(float(sp.N(G5.subs(x, sp.exp(2 * kv)) - G5.subs(x, sp.exp(kv)) - kv - L(2)))) < 1e-12)
ok("ex5 symbolic: ln(2k)+2k-ln k-k = k + ln 2", sp.simplify(sp.expand_log(L(2 * k) + 2 * k - L(k) - k, force=True) - (k + L(2))) == 0)
ok("ex5 symbolic: ln(2k e^(2k)) - ln(k e^k) = k + ln 2", sp.simplify(sp.expand_log(L(2 * k * sp.exp(2 * k)) - L(k * sp.exp(k)), force=True) - (k + L(2))) == 0)
ok("ex5 I wrong: k+ln k = k+ln2 only at k=2", sp.solve(sp.Eq(L(k), L(2)), k) == [2])
ok("ex5 k=3: II ~ 3.693, I ~ 4.099", abs(float(3 + L(2)) - 3.693) < 1e-3 and abs(float(3 + L(3)) - 4.099) < 1e-3)

# Example 6
ok("ex6a", definite(sp.exp(2 * x) / 2 + 3 ** x / L(3), sp.exp(2 * x) + 3 ** x, 0, 1, (E ** 2 - 1) / 2 + 2 / L(3)))
ok("ex6b", definite(L(sp.Abs(x)), 1 / x, -3, -1, -L(3)))
ok("ex6c", definite(L(x ** 2 + 1), 2 * x / (x ** 2 + 1), 0, 1, L(2)))

# --------------------------------------------------------------------- Practice A
ok("a1a", anti(sp.exp(x) + 2 * x ** 2, sp.exp(x) + 4 * x, ANY))
ok("a1b", anti(3 * 5 ** x / L(5), 3 * 5 ** x, ANY))
ok("a1c", anti(6 * L(sp.Abs(x)) - 2 * sp.exp(x), 6 / x - 2 * sp.exp(x), ANY))
ok("a1d", anti(x ** 3 / 3 - L(sp.Abs(x)) + 2 ** x / L(2), x ** 2 - 1 / x + 2 ** x, ANY))
ok("a2a", anti(sp.exp(4 * x) / 4, sp.exp(4 * x), ANY))
ok("a2b", anti(-sp.exp(2 - x), sp.exp(2 - x), ANY))
ok("a2c", anti(R(1, 2) * L(sp.Abs(2 * x + 5)), 1 / (2 * x + 5), ANY))
ok("a2d", anti(3 ** (2 * x) / (2 * L(3)), 3 ** (2 * x), ANY))
ok("a2e", anti(-L(sp.Abs(1 - x)), 1 / (1 - x), [p for p in ANY if p != 1]))
ok("a3a", definite(sp.exp(2 * x) / 2, sp.exp(2 * x), 0, 1, (E ** 2 - 1) / 2))
ok("a3b", definite(L(x), 1 / x, 1, E, 1))
ok("a3c", definite(2 ** x / L(2), 2 ** x, 0, 1, 1 / L(2)))
ok("a3d", definite(L(x) / 2, 1 / (2 * x), 1, 3, L(3) / 2))
# a4
ok("a4a F=e^2x/2+1 is an antiderivative of e^2x", anti(sp.exp(2 * x) / 2 + 1, sp.exp(2 * x), ANY))
ok("a4b G=ln|3x| antiderivative of 1/x", anti(L(sp.Abs(3 * x)), 1 / x, ANY))
Hh = sp.exp(x ** 2) / (2 * x)
ok("a4c H' = e^(x^2) - e^(x^2)/(2x^2)", all(abs(float(sp.N(sp.diff(Hh, x).subs(x, p) - (sp.exp(p ** 2) - sp.exp(p ** 2) / (2 * p ** 2))))) < 1e-12 for p in ANY if p != 0))
ok("a4c H is not an antiderivative of e^(x^2)", not anti(Hh, sp.exp(x ** 2), [p for p in ANY if p != 0]))
ok("a4d K=2^x is not an antiderivative of 2^x", not anti(2 ** x, 2 ** x, ANY))
ok("a4d (2^x)' = 2^x ln2 exactly", sp.simplify(sp.diff(2 ** x, x) - 2 ** x * L(2)) == 0)
ok("a5a", anti(L(x ** 2 + 1), 2 * x / (x ** 2 + 1), ANY))
ok("a5b", anti(L(sp.exp(x) - 1), sp.exp(x) / (sp.exp(x) - 1), POS))
ok("a5c", anti(L(x ** 4 + 2), 4 * x ** 3 / (x ** 4 + 2), ANY))

# --------------------------------------------------------------------- Practice B
ok("b1a", anti((sp.exp(3 * x) + sp.exp(-3 * x)) / 3, sp.exp(3 * x) - sp.exp(-3 * x), ANY))
ok("b1b", anti(2 ** (x + 1) / L(2) + R(1, 2) * L(2 * x - 1), 2 ** (x + 1) + 1 / (2 * x - 1), [1, 2, R(7, 2), 5]))
ok("b1c", anti(-10 * sp.exp(-x / 2), 5 * sp.exp(-x / 2), ANY))
ok("b2a", anti(x ** 2 / 2 + 3 * x + 2 * L(x), (x ** 2 + 3 * x + 2) / x, POS))
ok("b2b", sp.simplify((sp.exp(2 * x) + 1) / sp.exp(x) - (sp.exp(x) + sp.exp(-x))) == 0)
ok("b2b antiderivative", anti(sp.exp(x) - sp.exp(-x), (sp.exp(2 * x) + 1) / sp.exp(x), ANY))
ok("b2c split", sp.simplify((x + 1) ** 2 / x - (x + 2 + 1 / x)) == 0)
ok("b2c antiderivative", anti(x ** 2 / 2 + 2 * x + L(x), (x + 1) ** 2 / x, POS))
ok("b3a", anti(2 * L(x ** 3 + x), (6 * x ** 2 + 2) / (x ** 3 + x), POS))
ok("b3b", anti(L(sp.exp(x) + sp.exp(-x)), (sp.exp(x) - sp.exp(-x)) / (sp.exp(x) + sp.exp(-x)), ANY))
ok("b3b numerator is derivative of denominator", sp.simplify(sp.diff(sp.exp(x) + sp.exp(-x), x) - (sp.exp(x) - sp.exp(-x))) == 0)
ok("b3c", anti(L(L(x)), 1 / (x * L(x)), [R(3, 2), 2, 5]))
ok("b4a", anti(sp.exp(x ** 2 + 1) / 2, x * sp.exp(x ** 2 + 1), ANY))
ok("b4b (e^x+1)^2/2", anti((sp.exp(x) + 1) ** 2 / 2, sp.exp(x) * (sp.exp(x) + 1), ANY))
ok("b4b expanded form", anti(sp.exp(2 * x) / 2 + sp.exp(x), sp.exp(x) * (sp.exp(x) + 1), ANY))
ok("b4b the two differ by 1/2", sp.simplify((sp.exp(x) + 1) ** 2 / 2 - (sp.exp(2 * x) / 2 + sp.exp(x)) - R(1, 2)) == 0)
ok("b4c", anti(sp.exp(x ** 3), 3 * x ** 2 * sp.exp(x ** 3), ANY))
ok("b4d", anti(-sp.exp(1 / x), sp.exp(1 / x) / x ** 2, POS))
ok("b5a", definite(sp.exp(x ** 2) / 2, x * sp.exp(x ** 2), 0, 1, (E - 1) / 2))
ok("b5b", definite(L(3 * x - 1) / 3, 1 / (3 * x - 1), 1, 2, L(R(5, 2)) / 3))
ok("b5c", definite(3 * L(sp.Abs(x)), 3 / x, -4, -2, -3 * L(2)))
ok("b5c = 3 ln(1/2)", abs(float(3 * L(2) - 3 * L(4) - 3 * L(R(1, 2)))) < 1e-12)
ok("b5d", definite(L(x) ** 2 / 2, L(x) / x, 1, E, R(1, 2)))

# --------------------------------------------------------------------- Practice C
# c1: winter 2024, Q4
a = sp.Symbol("a", real=True)
g = (x + 1) ** 2 / sp.exp(x)
fa = (a - x ** 2) / sp.exp(x)
gp = sp.simplify(sp.diff(g, x))
ok("c1 g' = (1-x^2)/e^x", sp.simplify(gp - (1 - x ** 2) / sp.exp(x)) == 0)
ok("c1 f = g' for all x iff a = 1", sp.solve(sp.Eq(sp.simplify((fa - gp) * sp.exp(x)), 0).subs(x, 0), a) == [1])
ok("c1 f=g' for a=1", sp.simplify(fa.subs(a, 1) - gp) == 0)
integrand_c1 = (sp.exp(2 * x) / (x + 1) ** 4) * ((x ** 2 - 1) / sp.exp(x))
ok("c1 integrand = -g'/g^2", sp.simplify(integrand_c1 + gp / g ** 2) == 0)
ok("c1 1/g antiderivative", anti(1 / g, integrand_c1, [p for p in ANY if p != -1]))
ok("c1 derivative of e^x/(x+1)^2 = e^x(x^2-1)/(x+1)^4", sp.simplify(sp.diff(sp.exp(x) / (x + 1) ** 2, x) - sp.exp(x) * (x ** 2 - 1) / (x + 1) ** 4) == 0)
u = sp.Symbol("u", positive=True)
ok("c1 fits section 6 with H(u)=1/u: H'(g)*g' = integrand", sp.diff(1 / u, u) == -1 / u ** 2 and sp.simplify((-1 / g ** 2) * gp - integrand_c1) == 0)
ok("c1 value e^2/9 - e/4", definite(1 / g, integrand_c1, 1, 2, E ** 2 / 9 - E / 4))
ok("c1 value ~ 0.1414", abs(float(E ** 2 / 9 - E / 4) - 0.1414) < 5e-4)
# c2
f2 = sp.exp(2 * x) / (sp.exp(2 * x) + 1)
ok("c2 antiderivative", anti(L(sp.exp(2 * x) + 1) / 2, f2, ANY))
ok("c2 integral in terms of k", sp.simplify(sp.expand_log(L(sp.exp(2 * k) + 1) / 2 - L(2) / 2, force=True) - sp.log((sp.exp(2 * k) + 1) / 2) / 2) == 0)
k2 = L(7) / 2
ok("c2 e^(2k) = 7", sp.simplify(sp.exp(2 * k2) - 7) == 0)
ok("c2 integral from 0 to ln7/2 equals ln 2", definite(L(sp.exp(2 * x) + 1) / 2, f2, 0, k2, L(2)))
ok("c2 k ~ 0.973", abs(float(k2) - 0.973) < 1e-3)
ok("c2 solution unique", sp.solve(sp.Eq(sp.exp(2 * k) + 1, 8), k) == [L(7) / 2])
# c3
f3 = (sp.exp(x) + 1) / (sp.exp(x) + x)
ok("c3 denominator derivative = numerator", sp.simplify(sp.diff(sp.exp(x) + x, x) - (sp.exp(x) + 1)) == 0)
ok("c3 e^x + x >= 1 on [0,1]", all(sp.exp(p) + p >= 1 for p in (0, R(1, 2), 1)))
ok("c3a", definite(L(sp.exp(x) + x), f3, 0, 1, L(E + 1)))
f3b = (sp.exp(x) + x) * (sp.exp(x) + 1)
ok("c3b antiderivative", anti((sp.exp(x) + x) ** 2 / 2, f3b, ANY))
ok("c3b value (e^2+2e)/2", definite((sp.exp(x) + x) ** 2 / 2, f3b, 0, 1, (E ** 2 + 2 * E) / 2))
ok("c3b ((e+1)^2-1)/2 = (e^2+2e)/2", sp.simplify(((E + 1) ** 2 - 1) / 2 - (E ** 2 + 2 * E) / 2) == 0)

# --------------------------------------------------------- Common mistakes
ok("m2 (e^2x)' = 2e^2x", sp.simplify(sp.diff(sp.exp(2 * x), x) - 2 * sp.exp(2 * x)) == 0)
ok("m5 (ln(x^2+1))' = 2x/(x^2+1)", sp.simplify(sp.diff(L(x ** 2 + 1), x) - 2 * x / (x ** 2 + 1)) == 0)
ok("m5 ln(x^2+1) is not an antiderivative of 1/(x^2+1)", not anti(L(x ** 2 + 1), 1 / (x ** 2 + 1), ANY))
ok("m6 1/(x+1) != 1/x + 1", not all(abs(float(1 / (p + 1) - 1 / p - 1)) < 1e-9 for p in POS))
ok("m6 ln|x+1|", anti(L(sp.Abs(x + 1)), 1 / (x + 1), [p for p in ANY if p != -1]))
ok("m1 ln x undefined on x<0 (complex)", sp.im(sp.N(L(sp.Integer(-3)))) != 0)

# ------------------------------------------------------ Comprehension check
ok("q1", anti(2 ** x / L(2), 2 ** x, ANY))
ok("q1 ln2 ~ 0.69", abs(float(L(2)) - 0.693) < 1e-3)
ok("q2", anti(-L(4 - x), 1 / (4 - x), [-3, 0, 1, 2, R(7, 2)]))
ok("q3 not an antiderivative", not anti(L(x ** 2 + 1), 1 / (x ** 2 + 1), ANY))
ok("q4 1/x undefined at 0 inside [-1,1]", sp.limit(1 / x, x, 0, "+") == sp.oo and sp.limit(1 / x, x, 0, "-") == -sp.oo)
ok("q5", anti(L(1 + sp.exp(x)), sp.exp(x) / (1 + sp.exp(x)), ANY))
ok("q6", anti(L(x * L(x)), (1 + L(x)) / (x * L(x)), [R(3, 2), 2, 5]))

print(f"\n{count} checks passed")
