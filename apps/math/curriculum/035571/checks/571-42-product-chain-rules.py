"""Recomputes every numeric and symbolic answer of lesson 571-42-product-chain-rules.

Run: python3 -I apps/math/curriculum/035571/checks/571-42-product-chain-rules.py
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


x, a, h, k = sp.symbols("x a h k", real=True)
R = sp.Rational
Reals = sp.S.Reals
oo = sp.oo
D = lambda f: sp.diff(f, x)


def same(p, q):
    return sp.simplify(p - q) == 0


def signs(f, pts):
    return "".join("+" if f.subs(x, p) > 0 else "-" for p in pts)


def tangent(f, x0):
    return sp.expand(D(f).subs(x, x0)*(x - x0) + f.subs(x, x0))


def nsol(f, kv):
    return len(sp.real_roots(sp.Poly(f - kv, x), multiple=False))


# ---- explanation ----
ok("composition order", sp.expand((x + 1)**2) != sp.expand(x**2 + 1))
ok("(2x+1)^2 both ways", sp.expand((2*x + 1)**2) == 4*x**2 + 4*x + 1 and same(D((2*x + 1)**2), 8*x + 4)
   and same(2*(2*x + 1)*2, 8*x + 4))
b = sp.symbols("b", real=True)
ok("(ax+b)^n rule", all(same(D((a*x + b)**n), n*a*(a*x + b)**(n - 1)) for n in range(1, 7)))
ok("product x^2*x^3", D(x**2*x**3) == 5*x**4 and 2*x*3*x**2 == 6*x**3
   and sp.expand(2*x*x**3 + x**2*3*x**2) == 5*x**4)
F, G = sp.Function("F"), sp.Function("G")
lhs = (F(x + h)*G(x + h) - F(x)*G(x))/h
rhs = (F(x + h) - F(x))/h*G(x + h) + F(x)*(G(x + h) - G(x))/h
ok("product identity", sp.simplify(lhs - rhs) == 0)
f = x**2*(x - 3)**3
ok("expl combined", same(D(f), 2*x*(x - 3)**3 + x**2*3*(x - 3)**2) and same(D(f), x*(x - 3)**2*(5*x - 6))
   and set(sp.solve(D(f), x)) == {0, 3, R(6, 5)})

# ---- examples ----
ok("ex1 a", same(D((3*x - 2)**5), 15*(3*x - 2)**4))
ok("ex1 b", same(D((x**2 + 1)**4), 8*x*(x**2 + 1)**3))
ok("ex1 c", same(D((5 - x)**3), -3*(5 - x)**2))
f = (x**2 + 1)*(3*x - 4)
ok("ex2", sp.expand(f) == 3*x**3 - 4*x**2 + 3*x - 4 and same(D(f), 9*x**2 - 8*x + 3)
   and sp.expand(2*x*(3*x - 4) + (x**2 + 1)*3) == 9*x**2 - 8*x + 3)
f = (x + 1)*(x - 2)**3
ok("ex3", same(D(f), (x - 2)**2*(4*x + 1)))
f = x**2*(x - 3)**2
ok("ex4 derivative", same(D(f), 2*x*(x - 3)*(2*x - 3)))
ok("ex4 signs", signs(D(f), (-1, 1, 2, 4)) == "-+-+")
ok("ex4 values", f.subs(x, R(3, 2)) == R(81, 16) and f.subs(x, 0) == 0 and f.subs(x, 3) == 0)
ok("ex4 symmetry", same(f.subs(x, 3 - x), f))
f = (2*x - 1)**3*(x + 1)
ok("ex5", f.subs(x, 1) == 2 and D(f).subs(x, 1) == 13 and tangent(f, 1) == 13*x - 11
   and same(D(f), 6*(2*x - 1)**2*(x + 1) + (2*x - 1)**3))

# ---- example 6 (winter 2023 q6 c-d) ----
e = R(1, 1000)
for n in (2, 3, 4, 5, 6, 7):
    f = x**n*(x + 1)**2
    c = -R(n, n + 2)
    ok(f"ex6 f' n={n}", same(D(f), x**(n - 1)*(x + 1)*((n + 2)*x + n)))
    ok(f"ex6 order n={n}", -1 < c < 0 and D(f).subs(x, c) == 0)
    pts = (-2, (-1 + c)/2, c/2, 1)
    if n % 2 == 0:
        ok(f"ex6 even n={n}", signs(D(f), pts) == "-+-+" and f.subs(x, -1) == 0 and f.subs(x, 0) == 0
           and f.subs(x, c) > 0)
    else:
        ok(f"ex6 odd n={n}", signs(D(f), pts) == "+-++" and f.subs(x, -1) == 0 and f.subs(x, c) < 0
           and D(f).subs(x, 0) == 0)
f1 = x*(x + 1)**2
ok("ex6 n=1", same(D(f1), (x + 1)*(3*x + 1)) and D(f1).subs(x, 0) == 1)

# ---- practice A ----
ok("A1 a", same(D((x + 4)**6), 6*(x + 4)**5))
ok("A1 b", same(D((2*x - 5)**3), 6*(2*x - 5)**2))
ok("A1 c", same(D((1 - 3*x)**4), -12*(1 - 3*x)**3))
ok("A2", same(D((x**2 - 3*x)**5), 5*(x**2 - 3*x)**4*(2*x - 3)))
ok("A3", sp.expand(D((x**2 + 2)*(x**3 - 1))) == 5*x**4 + 6*x**2 - 2*x)
ok("A4", same(D(x*(x - 1)**4), (x - 1)**3*(5*x - 1)))
ok("A5", same(D((x**3 + 1)**7), 21*x**2*(x**3 + 1)**6))

# ---- practice B ----
f = (x - 1)**2*(x + 2)
ok("B1", same(D(f), 3*(x - 1)*(x + 1)) and signs(D(f), (-2, 0, 2)) == "+-+"
   and f.subs(x, -1) == 4 and f.subs(x, 1) == 0)
f = x**2*(x - 5)**3
ok("B2", same(D(f), 5*x*(x - 2)*(x - 5)**2) and signs(D(f), (-1, 1, 3, 6)) == "+-++"
   and f.subs(x, 0) == 0 and f.subs(x, 2) == -108)
f = (x**2 - 3)**3
ok("B3", f.subs(x, 2) == 1 and same(D(f), 6*x*(x**2 - 3)**2) and D(f).subs(x, 2) == 12
   and tangent(f, 2) == 12*x - 23)
f = (a*x + 1)**3
ok("B4", sp.solve(sp.Eq(D(f).subs(x, 0), 6), a) == [2])
f = (x - 2)**4*(x + 3)
ok("B5", f.subs(x, 0) == 48 and same(D(f), 5*(x - 2)**3*(x + 2)) and signs(D(f), (-3, 0, 3)) == "+-+"
   and f.subs(x, -2) == 256 and f.subs(x, 2) == 0 and set(sp.solve(f, x)) == {2, -3})

# ---- practice C ----
ap = sp.symbols("a", positive=True)
f = (x - ap)**2*(x + 2*ap)
ok("C1 a", same(D(f), 3*(x - ap)*(x + ap)) and same(f.subs(x, -ap), 4*ap**3) and f.subs(x, ap) == 0
   and signs(D(f).subs(ap, 1), (-2, 0, 2)) == "+-+")
f2 = f.subs(ap, 2)
ok("C1 b", [nsol(f2, v) for v in (-1, 0, 1, 31, 32, 33)] == [1, 2, 3, 3, 2, 1])
ok("C1 c", sp.solve(sp.Eq(4*ap**3, 32), ap) == [2])
f = x*(x - 4)**3
ok("C2 a", same(D(f), 4*(x - 4)**2*(x - 1)) and signs(D(f), (0, 2, 5)) == "-++")
ok("C2 b", [f.subs(x, v) for v in (0, 1, 4, 5)] == [0, -27, 0, 5]
   and sp.maximum(f, x, sp.Interval(0, 5)) == 5 and sp.minimum(f, x, sp.Interval(0, 5)) == -27)
for n in (2, 3, 4, 5, 6):
    f = (x**2 - 4)**n
    ok(f"C3 a n={n}", same(D(f), 2*n*x*(x**2 - 4)**(n - 1)))
    if n % 2 == 0:
        ok(f"C3 even n={n}", signs(D(f), (-3, -1, 1, 3)) == "-+-+" and f.subs(x, 0) == 4**n
           and f.subs(x, 2) == 0 and f.subs(x, -2) == 0)
    else:
        ok(f"C3 odd n={n}", signs(D(f), (-3, -1, 1, 3)) == "--++" and f.subs(x, 0) == -4**n)

# ---- mistakes / self-check ----
ok("M4", not same(D((x**2 + 1)**4), 4*(2*x)**3))
ok("S1", same(D((4*x + 1)**3), 12*(4*x + 1)**2))
ok("S3", same(D(x*(x + 2)**2), (x + 2)*(3*x + 2)))
ok("S4", signs(x**3*(x - 1)**2*(x + 4), (-5, -1, R(1, 2), 2)) == "+-++")
ok("S5", D(x**2 - 7*x) == 2*x - 7)

print(f"\n{count} checks passed")
