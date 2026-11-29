"""Recomputes every numeric and symbolic answer of lesson 571-37-polynomial-factors.

Run: python3 -I apps/math/curriculum/035571/checks/571-37-polynomial-factors.py
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


x, a = sp.symbols("x a", real=True)
R = sp.Rational
Reals = sp.S.Reals
I = sp.Interval
U = sp.Union
oo = sp.oo


def even(f):
    return sp.expand(f.subs(x, -x) - f) == 0


def odd(f):
    return sp.expand(f.subs(x, -x) + f) == 0


def signs(f, pts):
    """Signs of f at the given sample points, as a string of + and -."""
    return "".join("+" if f.subs(x, p) > 0 else "-" for p in pts)


def sol(rel):
    return sp.solve_univariate_inequality(rel, x, relational=False)


# ---- explanation ----
ok("powers pass (1,1), (0,0)", all((x**n).subs(x, 1) == 1 and (x**n).subs(x, 0) == 0 for n in range(1, 7)))
ok("even power at -1", all(((-1)**n) == 1 for n in (2, 4, 6)))
ok("odd power at -1", all(((-1)**n) == -1 for n in (1, 3, 5)))
ok("compare powers", 2**4 == 16 and 2**2 == 4 and R(1, 2)**4 == R(625, 10000) and R(1, 2)**2 == R(1, 4))
ok("x^n parity", all(even(x**n) for n in (2, 4, 6)) and all(odd(x**n) for n in (1, 3, 5)))
ok("x^2+1 no root", sp.solveset(x**2 + 1, x, Reals) == sp.S.EmptySet)
for p, lc, lm, lp in ((x**4, 1, oo, oo), (-x**4 + x, -1, -oo, -oo), (x**3 - x, 1, -oo, oo), (-x**3 + 5, -1, oo, -oo)):
    ok(f"ends {p}", sp.limit(p, x, -oo) == lm and sp.limit(p, x, oo) == lp)
f = (x + 2)*(x - 1)*(x - 4)
ok("expl f", sp.degree(f, x) == 3 and sp.LC(sp.expand(f), x) == 1 and set(sp.solve(f, x)) == {-2, 1, 4})
ok("expl f signs", signs(f, (-3, 0, 2, 5)) == "-+-+" and f.subs(x, 0) == 8)

# ---- example 1 ----
ok("ex1 a", even(x**4 - 3*x**2 + 2))
ok("ex1 b", odd(x**3 - 5*x))
h = x**2 + x
ok("ex1 c", h.subs(x, 1) == 2 and h.subs(x, -1) == 0 and not even(h) and not odd(h))
ok("ex1 d", odd(x*(x**2 - 4)**2))

# ---- example 2 ----
f = -x*(x - 3)**2
ok("ex2 ends", sp.limit(f, x, oo) == -oo and sp.limit(f, x, -oo) == oo)
ok("ex2 signs", signs(f, (-1, 1, 4)) == "+--")
crit = sp.solve(sp.diff(f, x), x)
ok("ex2 extrema", set(crit) == {1, 3} and f.subs(x, 3) == 0 and f.subs(x, 1) < 0)

# ---- example 3 ----
f = x**4 - 5*x**2 + 4
ok("ex3 even", even(f))
ok("ex3 factor", sp.expand((x - 1)*(x + 1)*(x - 2)*(x + 2) - f) == 0)
ok("ex3 signs", signs(f, (-3, -R(3, 2), 0, R(3, 2), 3)) == "+-+-+" and f.subs(x, 0) == 4)

# ---- example 4 ----
f = (x + 1)**2*(x - 2)*(x - 5)
ok("ex4 signs", signs(f, (-2, 0, 3, 6)) == "++-+")
ok("ex4 a", sol(f > 0) == U(I.open(-oo, -1), I.open(-1, 2), I.open(5, oo)))
ok("ex4 b", sol(f <= 0) == U(sp.FiniteSet(-1), I(2, 5)))

# ---- example 5 ----
f = x**3 - 4*x
ok("ex5 factor", sp.expand(x*(x - 2)*(x + 2) - f) == 0)
ok("ex5 signs", signs(f, (-3, -1, 1, 3)) == "-+-+")
ok("ex5 solution", sol(f > 0) == U(I.open(-2, 0), I.open(2, oo)))
ok("ex5 counterexample", (-3)**3 == -27 and 4*(-3) == -12 and not (-27 > -12))

# ---- example 6 (summer 2024 B q1 d(1)) ----
e1 = x*(x - 4)*(x + 6)
e2 = x*(x - 1)*(x + 3)*(x + 6)
e3 = (x - 4)*(x - 1)*(x + 3)*(x + 6)
e4 = (x - 4)*(x + 1)*(x + 3)*(x + 6)
ok("ex6 I", len(sp.solve(e1, x)) == 3 and sp.degree(e1, x) == 3)
ok("ex6 II", e2.subs(x, 0) == 0)
ok("ex6 IV", e4.subs(x, 0) == -72 and sorted(sp.solve(e4, x)) == [-6, -3, -1, 4])
ok("ex6 III", e3.subs(x, 0) == 72 and sorted(sp.solve(e3, x)) == [-6, -3, 1, 4]
   and sp.limit(e3, x, oo) == oo and sp.limit(e3, x, -oo) == oo)

# ---- practice A ----
ok("A1 f", even(x**6 - 2*x**2 + 1))
ok("A1 g", odd(x**5 + x))
h = x**3 + 1
ok("A1 h", h.subs(x, 1) == 2 and h.subs(x, -1) == 0 and not even(h) and not odd(h))
ok("A1 k", odd(x*(x**2 + 1)) and sp.expand(x*(x**2 + 1)) == x**3 + x)
f = -2*x**4 + 3*x
g = x**5 - 100*x**2
ok("A2 f", sp.limit(f, x, oo) == -oo and sp.limit(f, x, -oo) == -oo)
ok("A2 g", sp.limit(g, x, oo) == oo and sp.limit(g, x, -oo) == -oo)
f = x*(x - 1)*(x + 4)
ok("A3", signs(f, (-5, -1, R(1, 2), 2)) == "-+-+" and sol(f > 0) == U(I.open(-4, 0), I.open(1, oo)))
f = (x - 1)**2*(x + 2)
ok("A4", sol(f > 0) == U(I.open(-2, 1), I.open(1, oo)) and sol(f < 0) == I.open(-oo, -2)
   and f.subs(x, 0) == 2)
# A5: model functions with the stated data
fe = lambda P: (-P[0], P[1])
fo = lambda P: (-P[0], -P[1])
ok("A5", fe((2, 5)) == (-2, 5) and fe((3, -1)) == (-3, -1) and fo((1, 4)) == (-1, -4))
gm = 6*x - 2*x**3   # odd, max at (1,4)
ok("A5 model", odd(gm) and gm.subs(x, 1) == 4 and sp.diff(gm, x).subs(x, 1) == 0
   and sp.diff(gm, x, 2).subs(x, 1) < 0 and gm.subs(x, -1) == -4
   and sp.diff(gm, x, 2).subs(x, -1) > 0 and gm.subs(x, 0) == 0)

# ---- practice B ----
f = x**3 - x**2 - 6*x
ok("B1", sp.expand(x*(x - 3)*(x + 2) - f) == 0 and signs(f, (-3, -1, 1, 4)) == "-+-+"
   and sol(f > 0) == U(I.open(-2, 0), I.open(3, oo)))
f = (x - 1)**2*(x + 3)*(x - 4)
ok("B2", signs(f, (-4, 0, 2, 5)) == "+--+" and sol(f <= 0) == I(-3, 4))
f = x**4 - 10*x**2 + 9
ok("B3", even(f) and sp.expand((x - 1)*(x + 1)*(x - 3)*(x + 3) - f) == 0 and f.subs(x, 0) == 9
   and sol(f > 0) == U(I.open(-oo, -3), I.open(-1, 1), I.open(3, oo)))
f = a*(x + 2)**2*(x - 3)
av = sp.solve(sp.Eq(f.subs(x, 0), 12), a)
ok("B4 a", av == [-1])
f = f.subs(a, -1)
ok("B4 solution", sol(f > 0) == U(I.open(-oo, -2), I.open(-2, 3)))
f = x**4 - 9*x**2
ok("B5", sp.expand(x**2*(x - 3)*(x + 3) - f) == 0 and signs(f, (-4, -1, 1, 4)) == "+--+"
   and sol(f <= 0) == I(-3, 3))

# ---- C1 (winter 2023 q6 a-b) ----
for n in (2, 3, 4, 5, 6, 7):
    f = x**n*(x + 1)**2
    ok(f"C1 a n={n}", f.subs(x, 0) == 0 and set(sp.solve(f, x)) == {0, -1})
    if n % 2 == 0:
        ok(f"C1 b n={n}", sol(f > 0) == U(I.open(-oo, -1), I.open(-1, 0), I.open(0, oo))
           and sol(f < 0) == sp.S.EmptySet)
    else:
        ok(f"C1 b n={n}", sol(f > 0) == I.open(0, oo)
           and sol(f < 0) == U(I.open(-oo, -1), I.open(-1, 0)))

# ---- C2 ----
f = x**3*(x - 2)**2*(x + 1)
ok("C2 a", sp.degree(f, x) == 6 and sp.LC(sp.expand(f), x) == 1
   and sp.limit(f, x, oo) == oo and sp.limit(f, x, -oo) == oo)
ok("C2 b", signs(f, (-2, -R(1, 2), 1, 3)) == "+-++")
ok("C2 c", sol(f <= 0) == U(I(-1, 0), sp.FiniteSet(2)))
crit = sp.solveset(sp.diff(f, x), x, Reals)
ext = [c for c in crit if c != 0]
ok("C2 d", len(ext) == 3 and sum(1 for c in ext if -1 < c < 0) == 1
   and sum(1 for c in ext if 0 < c < 2) == 1 and 2 in ext)

# ---- C3 ----
for av_, pos, neg in ((3, I.open(3, oo), U(I.open(-oo, 2), I.open(2, 3))),
                      (0, U(I.open(0, 2), I.open(2, oo)), I.open(-oo, 0)),
                      (2, I.open(2, oo), I.open(-oo, 2))):
    f = (x - av_)*(x - 2)**2
    ok(f"C3 a a={av_}", sol(f > 0) == pos and sol(f < 0) == neg)
ok("C3 b", sp.solve(sp.Eq(((x - a)*(x - 2)**2).subs(x, 0), -12), a) == [3])

# ---- self-check ----
f = x**3 - x + 2
ok("S2", f.subs(x, 1) == 2 and f.subs(x, -1) == 2 and f.subs(x, 2) == 8 and f.subs(x, -2) == -4)
f = -x**5 + 4*x**2
ok("S3", sp.limit(f, x, oo) == -oo and sp.limit(f, x, -oo) == oo)
ok("S5", sol((x - 2)*(x + 5) < 0) == I.open(-5, 2))

print(f"\n{count} checks passed")
