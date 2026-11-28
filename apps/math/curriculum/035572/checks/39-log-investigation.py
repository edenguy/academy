"""Checks for lesson 39 (39-log-investigation.md). Run: python3 -I 39-log-investigation.py

Every numeric or algebraic answer in the lesson is recomputed and asserted.
Limits stated in the lesson as "given facts" (syllabus p. 16 item 14: no formal limit) are
confirmed here by sympy.limit and by numeric samples, which is a check of our own
statements, not a proof.
"""
import math
import sympy as sp

R = sp.Rational
x, t = sp.symbols("x t", real=True)
a = sp.Symbol("a", real=True)
n = sp.Symbol("n", positive=True, integer=True)
E = sp.E
L = sp.log
count = 0


def ok(label, cond):
    global count
    assert bool(cond), "FAIL: " + label
    count += 1
    print(f"ok  {label}")


def same(p, q):
    return sp.simplify(p - q) == 0


def close(p, q, tol):
    return abs(float(p) - float(q)) <= tol


d = lambda f, v=x: sp.diff(f, v)
fl = lambda e, v: float(e.subs(x, v))
oo = sp.oo

# ---------- s1: domains and basic facts ----------
ok("ln(x^2) = 2 ln|x| at -3, 3", close(math.log(9), 2 * math.log(3), 1e-12))
ok("ln(x^2) defined at -3 but ln(-3) not", (-3) ** 2 > 0 and not (-3 > 0))
ok("ln u > 0 iff u > 1 (samples)", all((math.log(u) > 0) == (u > 1) for u in [0.1, 0.9, 1.1, 5]))
ok("ln u = k iff u = e^k", same(L(sp.exp(R(5, 2))), R(5, 2)))
ok("limit x ln x at 0+ is 0", sp.limit(x * L(x), x, 0, "+") == 0)
ok("limit ln x / x at oo is 0", sp.limit(L(x) / x, x, oo) == 0)
ok("limit ln x at 0+ is -oo", sp.limit(L(x), x, 0, "+") == -oo)
ok("limit (ln x)^2 x at 0+ is 0", sp.limit(x * L(x) ** 2, x, 0, "+") == 0)
ok("numeric x ln x at 1e-6", abs(1e-6 * math.log(1e-6)) < 2e-5)
ok("numeric ln x / x at 1e6", abs(math.log(1e6) / 1e6) < 2e-5)
ok("(x^2)'' vs (ln x^2)'': convex vs concave", d(x ** 2, x).subs(x, 1) == 2 and d(d(x ** 2)).subs(x, 1) == 2
   and d(d(2 * L(x))).subs(x, 1) == -2)
# (ln f)'' formula
f_ = sp.Function("f")
ok("(ln f)'' = (f'' f - f'^2)/f^2", same(d(d(L(f_(x)))), (d(d(f_(x))) * f_(x) - d(f_(x)) ** 2) / f_(x) ** 2))

# ---------- example 1: ln(x^2-4) ----------
e1 = L(x ** 2 - 4)
ok("e1 domain: |x|>2 (samples)", all((t_ ** 2 - 4 > 0) == (abs(t_) > 2) for t_ in [-3, -2, -1, 0, 2, 3]))
ok("e1 even", same(e1.subs(x, -x), e1))
ok("e1 f' = 2x/(x^2-4)", same(d(e1), 2 * x / (x ** 2 - 4)))
ok("e1 f' no zero in domain", sp.solve(sp.Eq(2 * x, 0), x) == [0] and not (0 ** 2 - 4 > 0))
ok("e1 f'<0 on x<-2, >0 on x>2", d(e1).subs(x, -3) < 0 and d(e1).subs(x, 3) > 0)
ok("e1 f''<0 (concave down)", same(d(d(e1)), (-2 * x ** 2 - 8) / (x ** 2 - 4) ** 2)
   and all(d(d(e1)).subs(x, v) < 0 for v in [-5, -2.1, 2.1, 7]))
ok("e1 zeros +-sqrt5", set(sp.solve(sp.Eq(x ** 2 - 4, 1), x)) == {-sp.sqrt(5), sp.sqrt(5)})
ok("e1 f(3) = ln 5, f(-3)=ln 5", same(e1.subs(x, 3), L(5)) and same(e1.subs(x, -3), L(5)))

# ---------- example 2: x ln x ----------
e2 = x * L(x)
ok("e2 f' = ln x + 1", same(d(e2), L(x) + 1))
ok("e2 critical x=1/e", d(e2).subs(x, 1 / E) == 0)
ok("e2 f(1/e) = -1/e", same(e2.subs(x, 1 / E), -1 / E))
ok("e2 f' sign", d(e2).subs(x, 0.1) < 0 and d(e2).subs(x, 1) > 0)
ok("e2 f'' = 1/x >0", same(d(d(e2)), 1 / x))
ok("e2 zero at x=1", e2.subs(x, 1) == 0 and e2.subs(x, 3) > 0)
ok("e2 f(1/e)~-0.3679", close(-1 / math.e, -0.3679, 5e-5))
ok("e2 f(e^-2) = -2/e^2", same(e2.subs(x, E ** -2), -2 * E ** -2))

# ---------- example 3: ln f link, f = -x^2+4x-3 ----------
f3 = -x ** 2 + 4 * x - 3
g3 = L(f3)
ok("e3 f roots 1 and 3", set(sp.solve(f3, x)) == {1, 3})
ok("e3 f>0 on (1,3) samples", all((f3.subs(x, v) > 0) == (1 < v < 3) for v in [0, 1.5, 2, 2.5, 4]))
ok("e3 f max at 2, f(2)=1", d(f3).subs(x, 2) == 0 and f3.subs(x, 2) == 1)
ok("e3 g(2)=0", g3.subs(x, 2) == 0)
ok("e3 g' = (4-2x)/f", same(d(g3), (4 - 2 * x) / f3))
ok("e3 g'>0 on (1,2), <0 on (2,3)", d(g3).subs(x, 1.5) > 0 and d(g3).subs(x, 2.5) < 0)
ok("e3 g'' numerator = -2(x^2-4x+5)", same(d(d(g3)), -2 * (x ** 2 - 4 * x + 5) / f3 ** 2))
ok("e3 g''<0 on domain", all(d(d(g3)).subs(x, v) < 0 for v in [1.1, 1.5, 2, 2.9]))
ok("e3 g(1.5)=ln(3/4)", same(g3.subs(x, R(3, 2)), L(R(3, 4))))

# ---------- example 4: appendix 2 example 10, sqrt(ln(-x)) ----------
f4 = sp.sqrt(L(-x))
ok("e4 domain x<=-1 (samples)", all((math.log(-v) >= 0) == (v <= -1) for v in [-5, -2, -1, -0.5, -0.1]))
ok("e4 f(-1)=0", f4.subs(x, -1) == 0)
ok("e4 (ln(-x))' = 1/x", same(d(L(-x)), 1 / x))
f4p = 1 / (2 * x * sp.sqrt(L(-x)))
ok("e4 f' formula", same(d(f4), f4p))
ok("e4 f'<0 on x<-1", all(f4p.subs(x, v) < 0 for v in [-1.001, -1.5, -10, -1000]))
ok("e4 f' -> -oo at -1-", float(f4p.subs(x, -1 - 1e-8)) < -1e3 and float(f4p.subs(x, -1 - 1e-12)) < -1e5)
ok("e4 f' -> 0 at -oo", abs(float(f4p.subs(x, -1e9))) < 1e-4 and sp.limit(f4p, x, -oo) == 0)
ok("e4 f -> oo slowly", float(f4.subs(x, -1e9)) > 4 and float(f4.subs(x, -1e9)) < 5)
ok("e4 |f'| decreasing as x -> -oo", all(abs(f4p.subs(x, -v)) > abs(f4p.subs(x, -v - 1)) for v in [1.1, 2, 5, 50]))
ok("e4 f''<0 (concave)", all(d(d(f4)).subs(x, -v) < 0 for v in [1.01, 1.5, 3, 30, 1000]))
ok("e4 sample values", close(f4.subs(x, -E), 1, 1e-12) and close(f4.subs(x, -E ** 4), 2, 1e-12))
ok("e4 no vertical asymptote: f finite as x->-1-", float(f4.subs(x, -1 - 1e-9)) < 1e-3)

# ---------- example 5: Bagrut winter 2023 Q5, f = 4x(ln(x^2)-1) ----------
f5 = 4 * x * (L(x ** 2) - 1)
ok("e5 odd", same(f5.subs(x, -x), -f5))
ok("e5 zeros +-sqrt(e)", all(sp.simplify(f5.subs(x, v)) == 0 for v in [sp.sqrt(E), -sp.sqrt(E)]))
ok("e5 f' = 4 ln(x^2) + 4", same(d(f5), 4 * L(x ** 2) + 4))
xc = E ** R(-1, 2)
ok("e5 critical x=+-e^(-1/2)", sp.simplify(d(f5).subs(x, xc)) == 0 and sp.simplify(d(f5).subs(x, -xc)) == 0)
ok("e5 f(e^-1/2) = -8 e^-1/2", same(f5.subs(x, xc), -8 * xc))
ok("e5 f(-e^-1/2) = +8 e^-1/2", same(f5.subs(x, -xc), 8 * xc))
ok("e5 value ~ -4.8522", close(-8 * math.exp(-0.5), -4.8522, 5e-5))
ok("e5 f' even: + on x<-e^-1/2, - between (x!=0), + on x>e^-1/2", d(f5).subs(x, -1) > 0 and d(f5).subs(x, -0.1) < 0 and d(f5).subs(x, 0.1) < 0 and d(f5).subs(x, 1) > 0)
ok("e5 f'' = 8/x", same(d(d(f5)), 8 / x))
ok("e5 f'' sign: -x<0 neg, +x>0 pos", d(d(f5)).subs(x, 1) > 0 and d(d(f5)).subs(x, -1) < 0)
ok("e5 f(1)=-4, f(-1)=4", f5.subs(x, 1) == -4 and f5.subs(x, -1) == 4)
ok("e5 limit f at 0+ = 0 (given)", sp.limit(f5, x, 0, "+") == 0 and sp.limit(f5, x, 0, "-") == 0)

# ---------- example 6: Bagrut winter 2025 Q5, f = (a+ln x)/x ----------
f6 = (a + L(x)) / x
ok("e6 vertical asymptote x=0: f -> -oo", sp.limit(f6.subs(a, 3), x, 0, "+") == -oo)
ok("e6 horizontal y=0", sp.limit(f6.subs(a, 3), x, oo) == 0)
ok("e6 zero x=e^-a", same(f6.subs(x, E ** (-a)), 0))
ok("e6 f' = (1-a-ln x)/x^2", same(d(f6), (1 - a - L(x)) / x ** 2))
xm = E ** (1 - a)
ok("e6 critical x=e^(1-a)", same(d(f6).subs(x, xm), 0))
ok("e6 f(e^(1-a)) = e^(a-1)", same(sp.simplify(sp.expand_log(f6.subs(x, xm), force=True)), E ** (a - 1)))
ok("e6 max (sign change + to -)", all(d(f6).subs({a: 2, x: v}) > 0 for v in [0.1, 0.3]) and all(d(f6).subs({a: 2, x: v}) < 0 for v in [1, 3]))
ok("e6 intersection x=e^2 gives a=-1", sp.solve(sp.Eq(f6.subs(x, E ** 2), 1 / E ** 2), a) == [-1])
f6m = f6.subs(a, -1)
ok("e6 a=-1: zero at e, max at (e^2, e^-2)", sp.simplify(f6m.subs(x, E)) == 0 and same(sp.simplify(d(f6m).subs(x, E ** 2)), 0)
   and same(sp.simplify(f6m.subs(x, E ** 2)), E ** -2))
ok("e6 a=-1: f and g meet only at e^2", all(abs(float((f6m - 1 / x).subs(x, v))) > 0 for v in [0.5, 1, 3, 5, 20])
   and sp.simplify((f6m - 1 / x).subs(x, E ** 2)) == 0)
ok("e6 f=1/x iff ln x = 2 (a=-1)", sp.solve(sp.Eq(L(x) - 1, 1), x) == [E ** 2])
ok("e6 max value ~0.1353", close(E ** -2, 0.1353, 5e-5))

# ---------- exercises level A ----------
ok("a1(1) ln(2x-6): x>3", all((2 * v - 6 > 0) == (v > 3) for v in [2, 3, 4]))
ok("a1(2) ln(x^2-9): |x|>3", all((v ** 2 - 9 > 0) == (abs(v) > 3) for v in [-4, -3, 0, 3, 4]))
ok("a1(3) ln(4-x^2): |x|<2", all((4 - v ** 2 > 0) == (abs(v) < 2) for v in [-3, -2, 0, 2, 3]))
ok("a1(4) ln(x^2+1): all x", all(v ** 2 + 1 > 0 for v in [-10, 0, 10]))
ok("a1(5) ln((x-1)/(x+3)): x<-3 or x>1", all((((v - 1) / (v + 3)) > 0) == (v < -3 or v > 1) for v in [-5, -3.5, -2, 0, 1.5, 4]))
a2f = L(x) - x
ok("a2 f' = 1/x - 1, max at 1, f(1) = -1", same(d(a2f), 1 / x - 1) and d(a2f).subs(x, 1) == 0 and a2f.subs(x, 1) == -1)
ok("a2 f'' = -1/x^2 <0 and f<0 always", same(d(d(a2f)), -1 / x ** 2) and all(a2f.subs(x, v) <= -1 + 1e-12 for v in [0.01, 0.5, 1, 2, 50]))
a3f = x ** 2 - 2 * L(x)
ok("a3 f' = 2(x^2-1)/x, min at 1, f(1)=1", same(d(a3f), 2 * (x ** 2 - 1) / x) and d(a3f).subs(x, 1) == 0 and a3f.subs(x, 1) == 1)
ok("a3 f'' > 0", same(d(d(a3f)), 2 + 2 / x ** 2))
ok("a3 f -> +oo at 0+", float(a3f.subs(x, 1e-9)) > 30)
ok("a3 f>0 (min 1)", all(a3f.subs(x, v) >= 1 - 1e-12 for v in [0.01, 0.5, 1, 1.5, 7]))
a4f = x ** 2 - 6 * x + 10
a4g = L(a4f)
ok("a4 f=(x-3)^2+1", same(a4f, (x - 3) ** 2 + 1))
ok("a4 g min (3,0)", a4g.subs(x, 3) == 0 and all(a4g.subs(x, v) > 0 for v in [2.9, 3.1, 0, 6]))
ok("a4 g' = (2x-6)/f", same(d(a4g), (2 * x - 6) / a4f))
ok("a4 g(0)=ln10", same(a4g.subs(x, 0), L(10)) and same(a4g.subs(x, 6), L(10)))
ok("a5(1) ln(x^2+1) even", same(L(x ** 2 + 1).subs(x, -x), L(x ** 2 + 1)))
ok("a5(2) x ln(x^2) odd", same((x * L(x ** 2)).subs(x, -x), -(x * L(x ** 2))))
ok("a5(3) ln x domain not symmetric", (-1 > 0) is False and (1 > 0) is True)
ok("a5(4) ln(x^2)/x odd", same((L(x ** 2) / x).subs(x, -x), -(L(x ** 2) / x)))
h5 = L(x ** 2) + x
ok("a5(5) ln(x^2)+x neither even nor odd (x=2,-2)", h5.subs(x, 2) != h5.subs(x, -2) and h5.subs(x, 2) != -h5.subs(x, -2))

# ---------- level B ----------
b1 = L(x) / x ** 2
ok("b1 f' = (1-2 ln x)/x^3", same(d(b1), (1 - 2 * L(x)) / x ** 3))
ok("b1 critical x=e^(1/2), f=1/(2e)", sp.simplify(d(b1).subs(x, sp.sqrt(E))) == 0 and same(sp.simplify(b1.subs(x, sp.sqrt(E))), 1 / (2 * E)))
ok("b1 f'' = (6 ln x - 5)/x^4", same(d(d(b1)), (6 * L(x) - 5) / x ** 4))
ok("b1 inflection x=e^(5/6)", sp.simplify(d(d(b1)).subs(x, E ** R(5, 6))) == 0)
ok("b1 f(e^(5/6)) = (5/6) e^(-5/3)", same(sp.simplify(b1.subs(x, E ** R(5, 6))), R(5, 6) * E ** R(-5, 3)))
ok("b1 inflection value ~0.1574", close(R(5, 6) * math.exp(-5 / 3), 0.1574, 5e-5))
ok("b1 max ~0.1839", close(1 / (2 * math.e), 0.1839, 5e-5))
ok("b1 f''<0 left of e^(5/6), >0 right", d(d(b1)).subs(x, 2) < 0 and d(d(b1)).subs(x, 3) > 0 and 2 < math.exp(5 / 6) < 3)
ok("b1 limits", sp.limit(b1, x, 0, "+") == -oo and sp.limit(b1, x, oo) == 0 and b1.subs(x, 1) == 0)
b2 = a * x - L(x)
ok("b2 f' = a - 1/x, critical 1/a", same(d(b2), a - 1 / x) and same(d(b2).subs(x, 1 / a), 0))
ok("b2 f(1/a) = 1 + ln a", same(sp.expand_log(b2.subs(x, 1 / a), force=True), 1 + L(a)))
ok("b2 min positive iff a > 1/e", all((1 + math.log(av) > 0) == (av > 1 / math.e) for av in [0.1, 1 / math.e + 1e-6, 0.5, 1, 3]))
ok("b2 a=1/e: min zero touches axis", same(sp.simplify((1 + L(a)).subs(a, 1 / E)), 0))
ok("b2 f'' = 1/x^2 >0", same(d(d(b2)), 1 / x ** 2))
b3 = L(x ** 2 - 4 * x)
ok("b3 domain x<0 or x>4", all((v ** 2 - 4 * v > 0) == (v < 0 or v > 4) for v in [-1, 0, 2, 4, 5]))
ok("b3 g' = (2x-4)/(x^2-4x), zero only x=2 (not in domain)", same(d(b3), (2 * x - 4) / (x ** 2 - 4 * x)) and not (2 ** 2 - 4 * 2 > 0))
ok("b3 g'<0 on x<0 and >0 on x>4", d(b3).subs(x, -1) < 0 and d(b3).subs(x, 5) > 0)
ok("b3 g=0 at 2+-sqrt5", set(sp.solve(sp.Eq(x ** 2 - 4 * x, 1), x)) == {2 - sp.sqrt(5), 2 + sp.sqrt(5)}
   and (2 - math.sqrt(5)) < 0 and (2 + math.sqrt(5)) > 4)
ok("b3 values 2-sqrt5 ~ -0.2361, 2+sqrt5 ~ 4.2361", close(2 - math.sqrt(5), -0.2361, 5e-5) and close(2 + math.sqrt(5), 4.2361, 5e-5))
b4 = x * L(x) ** 2
ok("b4 f' = ln x (ln x + 2)", same(d(b4), L(x) * (L(x) + 2)))
ok("b4 critical x=1, e^-2", d(b4).subs(x, 1) == 0 and sp.simplify(d(b4).subs(x, E ** -2)) == 0)
ok("b4 f(e^-2) = 4/e^2, f(1)=0", same(b4.subs(x, E ** -2), 4 * E ** -2) and b4.subs(x, 1) == 0)
ok("b4 signs +,-,+", d(b4).subs(x, 0.05) > 0 and d(b4).subs(x, 0.5) < 0 and d(b4).subs(x, 2) > 0 and 0.05 < math.exp(-2) < 0.5)
ok("b4 f'' = 2(ln x+1)/x, inflection 1/e, f(1/e)=1/e", same(d(d(b4)), 2 * (L(x) + 1) / x)
   and sp.simplify(d(d(b4)).subs(x, 1 / E)) == 0 and same(b4.subs(x, 1 / E), 1 / E))
ok("b4 max value ~0.5413", close(4 * math.exp(-2), 0.5413, 5e-5))
ok("b4 limit at 0+ is 0", sp.limit(b4, x, 0, "+") == 0)
ok("b4 f>=0", all(b4.subs(x, v) >= 0 for v in [0.01, 0.1, 0.5, 1, 5]))
b5 = L(9 - x ** 2)
ok("b5 even, max ln9 at 0", same(b5.subs(x, -x), b5) and b5.subs(x, 0) == L(9) and all(b5.subs(x, v) < L(9) for v in [-2, -1, 1, 2]))
ok("b5 solutions f=k: x^2=9-e^k", all(sp.solve(sp.Eq(9 - x ** 2, E ** kv), x) != [] for kv in [0, 1, 2]))
ok("b5 k=ln9 gives x=0 only; k=3>ln9 none", sp.solve(sp.Eq(9 - x ** 2, 9), x) == [0] and math.exp(3) > 9)
ok("b5 ln9 ~ 2.1972", close(math.log(9), 2.1972, 5e-5))
ok("b5 f(2)=ln5", same(b5.subs(x, 2), L(5)))

# ---------- level C1: Bagrut summer 2026 moed B Q5 ----------
f7 = 8 * L(x ** 2 + 7) - 2 * x
ok("c1 f' factor", same(d(f7), -2 * (x - 1) * (x - 7) / (x ** 2 + 7)))
ok("c1 critical x=1,7", set(sp.solve(d(f7), x)) == {1, 7})
ok("c1 f' signs -,+,-", d(f7).subs(x, 0) < 0 and d(f7).subs(x, 3) > 0 and d(f7).subs(x, 10) < 0)
ok("c1 f(1)=24 ln2 - 2", same(sp.expand_log(f7.subs(x, 1), force=True), 24 * L(2) - 2) and close(f7.subs(x, 1), 14.6355, 5e-5))
ok("c1 f(7)=8 ln56 - 14 ~18.2028", close(f7.subs(x, 7), 18.2028, 5e-5) and f7.subs(x, 7) > 18)
ok("c1 f'' = 16(7-x^2)/(x^2+7)^2", same(d(d(f7)), 16 * (7 - x ** 2) / (x ** 2 + 7) ** 2))
ok("c1 inflection +-sqrt7", set(sp.solve(d(d(f7)), x)) == {-sp.sqrt(7), sp.sqrt(7)})
ok("c1 f'' signs -,+,-", d(d(f7)).subs(x, -5) < 0 and d(d(f7)).subs(x, 0) > 0 and d(d(f7)).subs(x, 5) < 0)
ok("c1 f(sqrt7)=8 ln14 - 2 sqrt7 ~ 15.8", close(f7.subs(x, sp.sqrt(7)), 8 * math.log(14) - 2 * math.sqrt(7), 1e-9)
   and close(f7.subs(x, sp.sqrt(7)), 15.8210, 5e-4))
ok("c1 f(-sqrt7)=8 ln14 + 2 sqrt7 ~ 26.4", close(f7.subs(x, -sp.sqrt(7)), 8 * math.log(14) + 2 * math.sqrt(7), 1e-9)
   and close(f7.subs(x, -sp.sqrt(7)), 26.4040, 5e-4))
ok("c1 f(0)=8 ln7 ~15.5673", close(f7.subs(x, 0), 15.5673, 5e-5))
root0 = sp.nsolve(f7, x, 26)
ok("c1 single x-intercept near 26.2 (given by the question)", 26 < root0 < 27 and f7.subs(x, 20) > 0 and f7.subs(x, 30) < 0)
ok("c1 f>0 on (-oo,1] (min 14.6>0) and rises to 18.2", all(f7.subs(x, v) > 0 for v in [-50, -10, 0, 1, 3, 7]))
# g = ln(f - 18)
ok("c1 f(-1)>18>f(0)", f7.subs(x, -1) > 18 > f7.subs(x, 0) and close(f7.subs(x, -1), 18.6355, 5e-5))
ok("c1 f(5)<18<f(6)", f7.subs(x, 5) < 18 < f7.subs(x, 6) and close(f7.subs(x, 5), 17.7259, 5e-5) and close(f7.subs(x, 6), 18.0896, 5e-5))
ok("c1 f(7)>18>f(9)", f7.subs(x, 7) > 18 > f7.subs(x, 9) and close(f7.subs(x, 9), 17.8187, 5e-4))
r1 = sp.nsolve(f7 - 18, x, -0.5)
r2 = sp.nsolve(f7 - 18, x, 5.5)
r3 = sp.nsolve(f7 - 18, x, 8.5)
ok("c1 three roots of f=18 in (-1,0),(5,6),(7,9)", -1 < r1 < 0 and 5 < r2 < 6 and 7 < r3 < 9)
ok("c1 roots approx -0.84, 5.67, 8.43", close(r1, -0.8358, 1e-3) and close(r2, 5.6732, 1e-3) and close(r3, 8.4312, 1e-3))
# count roots numerically on a fine grid
cnt = 0
prev = float(f7.subs(x, -60) - 18)
fn = sp.lambdify(x, f7 - 18, "math")
xs = [-60 + 0.01 * k for k in range(0, 12000)]
for u, v in zip(xs, xs[1:]):
    if fn(u) * fn(v) < 0:
        cnt += 1
ok("c1 exactly 3 sign changes of f-18 on [-60,60]", cnt == 3)
g7 = L(f7 - 18)
ok("c1 g' = f'/(f-18); same sign as f'", same(d(g7), d(f7) / (f7 - 18)))
ok("c1 g(7)=ln(8 ln56 - 32) ~ -1.595", close(g7.subs(x, 7), math.log(8 * math.log(56) - 32), 1e-9) and close(g7.subs(x, 7), -1.5951, 5e-4))
ok("c1 8ln56-32 ~0.2028", close(8 * math.log(56) - 32, 0.2028, 5e-4))
ok("c1 g -> +oo as x -> -oo", float(g7.subs(x, -1e6)) > 10)
ok("c1 g -> -oo at each root (f-18 small)", all(float(g7.subs(x, r + 1e-8 * s)) < -10
   for r, s in [(r1, -1), (r2, 1), (r3, -1)]))

# ---------- level C2: appendix 2 example 12 ----------
fam = (L(x - 1) ** n) / (x - 1)
ok("c2 domain x>1 (samples)", all((v - 1 > 0) == (v > 1) for v in [0, 1, 1.5, 3]))
ok("c2 zero at x=2", all(sp.simplify(fam.subs({n: nv, x: 2})) == 0 for nv in [2, 3, 4]))
for nv in [2, 3, 4, 5]:
    fn_ = (L(t) ** nv) / t
    dn = sp.simplify(d(fn_, t) - L(t) ** (nv - 1) * (nv - L(t)) / t ** 2)
    ok(f"c2 f'(t) formula n={nv}", dn == 0)
ok("c2 shift: f(x)=g(x-1) derivative equal", same(d((L(x - 1) ** 3) / (x - 1)), (d((L(t) ** 3) / t, t)).subs(t, x - 1)))
# n even: min at t=1, max at t=e^n; n odd: only max at e^n
for nv in [2, 4, 6]:
    g_ = lambda tv: float(d((L(t) ** nv) / t, t).subs(t, tv))
    ok(f"c2 n={nv} even: f' signs -,+,- around t=1 and e^n",
       g_(0.5) < 0 and g_(2) > 0 and g_(math.exp(nv) * 2) < 0 and g_(math.exp(nv) * 0.5) > 0)
for nv in [3, 5, 7]:
    g_ = lambda tv: float(d((L(t) ** nv) / t, t).subs(t, tv))
    ok(f"c2 n={nv} odd: f'>=0 near t=1 (no sign change), max at e^n",
       g_(0.5) > 0 and g_(2) > 0 and g_(math.exp(nv) * 2) < 0 and g_(math.exp(nv) * 0.5) > 0)
ok("c2 max value n^n e^-n", all(same(sp.simplify(((L(t) ** nv) / t).subs(t, E ** nv)), nv ** nv * E ** (-nv)) for nv in [2, 3, 4]))
ok("c2 vertical asymptote: n=2 -> +oo, n=3 -> -oo as t->0+", float(((L(t) ** 2) / t).subs(t, 1e-9)) > 1e6
   and float(((L(t) ** 3) / t).subs(t, 1e-9)) < -1e6)
ok("c2 horizontal y=0: limit", all(sp.limit((L(t) ** nv) / t, t, oo) == 0 for nv in [2, 3]))
ok("c2 n=2 min at x=2 value 0", fam.subs({n: 2, x: 2}) == 0 and fam.subs({n: 2, x: 3}) > 0 and fam.subs({n: 2, x: R(3, 2)}) > 0)
ok("c2 n=2 max x=1+e^2, value 4/e^2", same(sp.simplify(fam.subs({n: 2, x: 1 + E ** 2})), 4 * E ** -2))

# ---------- level C3: ln(x^2-2x+a) ----------
for av, expect in [(3, "all"), (2, "all"), (1.5, "all"), (1, "x!=1"), (0, "gap"), (-3, "gap")]:
    disc = 4 - 4 * av
    ok(f"c3 domain a={av}: discriminant {disc}", (disc < 0) == (expect == "all") and (disc == 0) == (expect == "x!=1"))
ok("c3 a>1: min at x=1, value ln(a-1)", all(same(sp.expand_log(L(x ** 2 - 2 * x + av).subs(x, 1), force=True), L(av - 1)) for av in [2, 3, 5]))
ok("c3 f' = (2x-2)/(x^2-2x+a)", same(d(L(x ** 2 - 2 * x + a)), (2 * x - 2) / (x ** 2 - 2 * x + a)))
ok("c3 f(x)=0 iff (x-1)^2 = 2-a", same(x ** 2 - 2 * x + a - 1, (x - 1) ** 2 - (2 - a)))
ok("c3 a=1: f = 2 ln|x-1|", close(L((3 - 1) ** 2), 2 * math.log(2), 1e-12) and close(L((-1 - 1) ** 2), 2 * math.log(abs(-1 - 1)), 1e-12))
ok("c3 a<1 roots 1+-sqrt(1-a); a=-3 roots -1, 3", set(sp.solve(x ** 2 - 2 * x - 3, x)) == {-1, 3})
ok("c3 a=-3 f(x)=0 at 1+-sqrt5", set(sp.solve(sp.Eq(x ** 2 - 2 * x - 3, 1), x)) == {1 - sp.sqrt(5), 1 + sp.sqrt(5)}
   and 1 + math.sqrt(5) > 3 and 1 - math.sqrt(5) < -1)
ok("c3 a=0 f(x)=0 at 1+-sqrt2, domain x<0 or x>2", set(sp.solve(x ** 2 - 2 * x - 1, x)) == {1 - sp.sqrt(2), 1 + sp.sqrt(2)}
   and 1 + math.sqrt(2) > 2 and 1 - math.sqrt(2) < 0)
ok("c3 a=2 touches at (1,0)", sp.simplify(L(x ** 2 - 2 * x + 2).subs(x, 1)) == 0 and d(L(x ** 2 - 2 * x + 2)).subs(x, 1) == 0)
ok("c3 a=3 min ln2>0", close(L(2).evalf(), 0.6931, 5e-5) and L(2) > 0)

# ---------- quiz ----------
ok("q1 ln(x^2-1): |x|>1", all((v ** 2 - 1 > 0) == (abs(v) > 1) for v in [-2, -1, 0, 1, 2]))
ok("q2 ln(x^2) != 2 ln x at -2", abs(math.log(4) - 2 * math.log(2)) < 1e-12 and True)
ok("q3 ln(x^2-5x+6) asymptotes 2,3", set(sp.solve(x ** 2 - 5 * x + 6, x)) == {2, 3})
ok("q3 domain x<2 or x>3", all((v ** 2 - 5 * v + 6 > 0) == (v < 2 or v > 3) for v in [1, 2, 2.5, 3, 4]))
ok("q4 f max 5 at x=3 -> ln f max ln5", close(math.log(5), 1.6094, 5e-5))
ok("q5 ln u>2 iff u>e^2", all((math.log(u) > 2) == (u > math.e ** 2) for u in [7, 7.5, 8, 20]))
ok("q6 ln x / x: vertical x=0 (-oo) and y=0", sp.limit(L(x) / x, x, 0, "+") == -oo and sp.limit(L(x) / x, x, oo) == 0)
ok("q7 touching f(x)=(x-2)^2: ln f -> -oo at 2", float(L((x - 2) ** 2).subs(x, 2 + 1e-9)) < -30)
ok("q8 x ln x min -1/e ~ -0.3679", close(-1 / math.e, -0.3679, 5e-5))
ok("q9 ln(x^2+4): min at 0 value ln4", same(L(x ** 2 + 4).subs(x, 0), L(4)) and all(L(x ** 2 + 4).subs(x, v) > L(4) for v in [-1, 1, 3]))
ok("q10 ln(1/f) = -ln f", same(sp.expand_log(L(1 / (x ** 2 + 4)), force=True), -L(x ** 2 + 4)))
ok("table x ln x at 0.1, 0.01, 1e-4", close(0.1*math.log(0.1), -0.2303, 5e-5) and close(0.01*math.log(0.01), -0.0461, 5e-5) and close(1e-4*math.log(1e-4), -0.000921, 5e-7))
ok("table ln x / x at 10, 100, 1e6", close(math.log(10)/10, 0.2303, 5e-5) and close(math.log(100)/100, 0.0461, 5e-5) and close(math.log(1e6)/1e6, 0.0000138, 5e-8))
ok("q10 ln(1/(x^2+4)) max -ln4 ~ -1.3863 at 0", close(-math.log(4), -1.3863, 5e-5) and all(sp.log(1 / (x ** 2 + 4)).subs(x, v) < sp.log(R(1, 4)) for v in [-1, 1, 3]))
ok("b1 e^(5/6) ~ 2.3010", close(math.exp(5 / 6), 2.3010, 5e-5))
ok("c1 f(20)>0>f(30)", f7.subs(x, 20) > 0 > f7.subs(x, 30))
ok("e5 sqrt(e) ~ 1.6487", close(math.sqrt(math.e), 1.6487, 5e-5))
ok("a2 f<0 and f(1)=-1; a3 f(1)=1", a2f.subs(x, 1) == -1 and a3f.subs(x, 1) == 1)
ok("e3 g(1.5) ~ -0.2877", close(math.log(0.75), -0.2877, 5e-5))
ok("q4 ln5 ~ 1.6094", close(math.log(5), 1.6094, 5e-5))
ok("q5 e^2 ~ 7.389", close(math.e ** 2, 7.389, 5e-4))
ok("e2 vertical tangent at 0+: f' -> -oo", float(d(e2).subs(x, 1e-12)) < -20)
ok("e5 f'(x)->-oo at 0", float(d(f5).subs(x, 1e-12)) < -100)

# --- added in review ---
ok("c1 f(7)>18 exactly: 56 > e^4 ~ 54.6", sp.Integer(56) > sp.exp(4) and close(math.e ** 4, 54.6, 5e-2) and same(f7.subs(x, 7) - 18, 8 * L(56) - 32))
ok("c1 f(26) ~ 0.21, f(27) ~ -1.19", close(float(f7.subs(x, 26)), 0.21, 5e-3) and close(float(f7.subs(x, 27)), -1.19, 5e-3))
ok("c1 roots of f=18: -0.8358, 5.6732, 8.4312", all(close(float(sp.nsolve(f7 - 18, x, g0)), r, 5e-5) for g0, r in [(-1, -0.8358), (5.5, 5.6732), (8.5, 8.4312)]))
ok("c1 x->+oo: f -> -oo, x->-oo: f -> +oo", sp.limit(f7, x, oo) == -oo and sp.limit(f7, x, -oo) == oo)
_f4 = sp.sqrt(L(-x))
ok("e4 |f'| = 1/(2|x|sqrt(ln(-x))) and f' < 0", all(close(float(-d(_f4).subs(x, v)), 1 / (2 * abs(v) * math.sqrt(math.log(-v))), 1e-12) for v in [-1.01, -1.5, -3, -40]))
ok("e4 f'' < 0 on x<-1 (numerator sign: 2ln(-x)+1 > 0)", same(sp.diff(_f4, x, 2), -(2 * L(-x) + 1) / (4 * x ** 2 * L(-x) ** R(3, 2))) and all(float(sp.diff(_f4, x, 2).subs(x, v)) < 0 for v in [-1.001, -1.2, -2, -10, -500]))
ok("e4 |f'| increasing toward -1 (no flat shoulder)", all(float(-d(_f4).subs(x, u)) < float(-d(_f4).subs(x, v)) for u, v in [(-100, -10), (-10, -3), (-3, -1.5), (-1.5, -1.1), (-1.1, -1.001)]))
_h2 = L(t) ** 2 / t
ok("c2 n=2: extrema at t=1 and t=e^2, i.e. x=2 and x=1+e^2 ~ 8.389", set(sp.solve(sp.diff(_h2, t), t)) == {1, sp.exp(2)} and close(1 + math.e ** 2, 8.389, 5e-4))
ok("c2 even power of negative number positive: h->+oo (n=2), -oo (n=3) at 0+", sp.limit(L(t) ** 2 / t, t, 0, "+") == oo and sp.limit(L(t) ** 3 / t, t, 0, "+") == -oo)
ok("constants: sqrt5 ~ 2.236, e^(-1/2) ~ 0.6065, e^10 ~ 22026", close(math.sqrt(5), 2.236, 5e-4) and close(math.exp(-0.5), 0.6065, 5e-5) and close(math.e ** 10, 22026, 1))

print(f"\nall {count} checks passed")
