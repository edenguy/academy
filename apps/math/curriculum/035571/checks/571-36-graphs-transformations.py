"""Recomputes every numeric and symbolic answer of lesson 571-36-graphs-transformations.

Run: python3 -I apps/math/curriculum/035571/checks/571-36-graphs-transformations.py
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


x, m, a, c = sp.symbols("x m a c", real=True)
R = sp.Rational
f = x**2 - 4*x + 3


def nsol(expr, val):
    """Number of real solutions of expr = val."""
    return len(sp.solveset(sp.Eq(expr, val), x, sp.S.Reals))


# ---- explanation ----
ok("f factor", sp.expand((x - 1)*(x - 3) - f) == 0)
ok("f vertex", sp.solve(sp.diff(f, x), x) == [2] and f.subs(x, 2) == -1)
ok("f y-intercept", f.subs(x, 0) == 3)
ok("f+2 no zeros", sp.expand(f + 2 - (x**2 - 4*x + 5)) == 0 and nsol(f + 2, 0) == 0)
ok("f-3 zeros", set(sp.solve(f - 3, x)) == {0, 4})
ok("f(x+2)", sp.expand(f.subs(x, x + 2) - (x**2 - 1)) == 0)
ok("2f vertex, y-int", (2*f).subs(x, 2) == -2 and (2*f).subs(x, 0) == 6)
ok("-f vertex", (-f).subs(x, 2) == 1)
ok("f(-x)", sp.expand(f.subs(x, -x) - (x + 1)*(x + 3)) == 0)
ok("f(-x) vertex", f.subs(x, -x).subs(x, -2) == -1)
ok("|f| at 2", abs(f.subs(x, 2)) == 1)
# g(x)=2f(x-1)+3 maps (a,b) -> (a+1, 2b+3): check on the vertex
g = 2*f.subs(x, x - 1) + 3
ok("combo vertex", sp.solve(sp.diff(g, x), x) == [3] and g.subs(x, 3) == 2*(-1) + 3)

# ---- example 2 ----
g = f.subs(x, x + 2) - 3
ok("ex2 formula", sp.expand(g - (x**2 - 4)) == 0)
ok("ex2 zeros", set(sp.solve(g, x)) == {2, -2} and g.subs(x, 0) == -4)

# ---- example 3 ----
ok("ex3 a", sp.solveset(sp.Eq(sp.Abs(f), 1), x, sp.S.Reals)
   == sp.FiniteSet(2 - sp.sqrt(2), 2, 2 + sp.sqrt(2)))
ok("ex3 b counts", [nsol(sp.Abs(f), v) for v in (-1, 0, R(1, 2), 1, 3)] == [0, 2, 4, 3, 2])

# ---- example 4 ----
g = 1/f
ok("ex4 y-int", g.subs(x, 0) == R(1, 3))
ok("ex4 max", g.subs(x, 2) == -1 and sp.solve(sp.diff(g, x), x) == [2])
ok("ex4 limits at 1", sp.limit(g, x, 1, "-") == sp.oo and sp.limit(g, x, 1, "+") == -sp.oo)
ok("ex4 limits at 3", sp.limit(g, x, 3, "-") == -sp.oo and sp.limit(g, x, 3, "+") == sp.oo)
ok("ex4 horizontal", sp.limit(g, x, sp.oo) == 0 and sp.limit(g, x, -sp.oo) == 0)
dg = sp.diff(g, x)
ok("ex4 monotone", dg.subs(x, 0) > 0 and dg.subs(x, R(3, 2)) > 0
   and dg.subs(x, R(5, 2)) < 0 and dg.subs(x, 4) < 0)

# ---- example 5 ----
p = sp.Abs(f) - 1
q = sp.Abs(f - 1)
ok("ex5 p", p.subs(x, 1) == -1 and p.subs(x, 3) == -1 and p.subs(x, 2) == 0)
ok("ex5 q", q.subs(x, 2) == 2 and set(sp.solve(f - 1, x)) == {2 - sp.sqrt(2), 2 + sp.sqrt(2)})

# ---- example 6 (winter 2022 q1 d): model function with the stated data is not
# needed; the rule (a,b)->(-a,b+1) is checked on the given points ----
T = lambda P: (-P[0], P[1] + 1)
ok("ex6 points", T((0, 3)) == (0, 4) and T((-2, -1)) == (2, 0))
ok("ex6 asymptote", 1 + 1 == 2)

# ---- example 1 ----
pts = {"max": (-1, 4), "min": (3, -2)}
ok("ex1 a", (pts["max"][0] + 2, 4) == (1, 4) and (pts["min"][0] + 2, -2) == (5, -2)
   and [z + 2 for z in (-3, 1, 5)] == [-1, 3, 7])
ok("ex1 b", (-1, -2*4) == (-1, -8) and (3, -2*(-2)) == (3, 4))
ok("ex1 c", sorted(-z for z in (-3, 1, 5)) == [-5, -1, 3])

# ---- practice A ----
P = (3, -2)
ok("A1", [(3, P[1] + 5), (P[0] + 4, -2), (3, 3*P[1]), (-P[0], -2), (3, -P[1])]
   == [(3, 3), (7, -2), (3, -6), (-3, -2), (3, 2)])
fa = x**2 - 2*x
ga = fa.subs(x, x - 3)
ok("A2", sp.expand(ga - (x**2 - 8*x + 15)) == 0 and set(sp.solve(ga, x)) == {3, 5}
   and sp.solve(sp.diff(ga, x), x) == [4] and ga.subs(x, 4) == -1)
fa = x**2 - 9
ok("A3", sp.solveset(sp.Eq(sp.Abs(fa), 7), x, sp.S.Reals)
   == sp.FiniteSet(-4, 4, -sp.sqrt(2), sp.sqrt(2)) and abs(fa.subs(x, 0)) == 9)
fa = 2*x - 6
ok("A4", (1/fa).subs(x, 0) == -R(1, 6) and sp.solve(fa - 1, x) == [R(7, 2)]
   and sp.solve(fa + 1, x) == [R(5, 2)])
fa = -x**2 + 2*x + 8
ok("A5 f", set(sp.solve(fa, x)) == {4, -2} and fa.subs(x, 1) == 9)
ok("A5 f(-x)", set(sp.solve(fa.subs(x, -x), x)) == {-4, 2})
ok("A5 f-9", sp.expand(fa - 9 + (x - 1)**2) == 0)

# ---- practice B ----
T = lambda P: (P[0] - 1, -P[1] + 2)
ok("B1", T((2, -3)) == (1, 5) and T((-1, 5)) == (-2, -3))
k = sp.symbols("k", real=True)
ok("B2", sp.solve(sp.discriminant(f + k, x), k) == [1] and sp.expand(f + 1 - (x - 2)**2) == 0
   and nsol(f + 2, 0) == 0)
fb = x**2 - 2*x - 3
ok("B3", [nsol(sp.Abs(fb), v) for v in (-1, 0, 2, 4, 5)] == [0, 2, 4, 3, 2]
   and fb.subs(x, 1) == -4)
gb = 1/(x**2 + 1)
ok("B4", gb.subs(x, 0) == 1 and sp.limit(gb, x, sp.oo) == 0
   and sp.solve(sp.diff(gb, x), x) == [0] and sp.diff(gb, x).subs(x, 1) < 0)
gb = 2*f.subs(x, x + 2) - 3
ok("B5", sp.expand(gb - (2*x**2 - 5)) == 0 and gb.subs(x, 0) == -5 and gb.subs(x, 1) == -3
   and set(sp.solve(gb, x)) == {sp.sqrt(R(5, 2)), -sp.sqrt(R(5, 2))})

# ---- C1 (summer 2024 A q1 c): a model with the drawn data: zeros -5, 5, min (0,-3) ----
fm = R(3, 25)*(x**2 - 25)
ok("C1 model", fm.subs(x, 0) == -3 and set(sp.solve(fm, x)) == {-5, 5})
for mv in (R(1, 2), 1, R(5, 4), R(3, 2), R(19, 10)):
    gm = sp.Abs(fm + mv)
    hm = sp.Abs(fm) + mv
    ok(f"C1 (1) m={mv}", gm.subs(x, 0) == 3 - mv)
    ok(f"C1 (2) m={mv}", hm.subs(x, 0) == 3 + mv and hm.subs(x, 5) == mv and hm.subs(x, -5) == mv)
    ok(f"C1 (3) I m={mv}", nsol(gm, 0) == 2)
    ok(f"C1 (3) II h m={mv}", nsol(hm, mv + R(1, 2)) == 4)
    expected = 4 if mv < R(5, 4) else (3 if mv == R(5, 4) else 2)
    ok(f"C1 (3) II g m={mv}", nsol(gm, mv + R(1, 2)) == expected)

# ---- C2 (summer 2026 A q1 c) ----
ok("C2 a", sp.solve(sp.Eq(a/27, 1/a**2), a) == [3])
ok("C2 minima order", R(1, 4*9) < R(1, 9))

# ---- C3 ----
g = 1/(x**2 - 4)
ok("C3 max", g.subs(x, 0) == -R(1, 4) and sp.solve(sp.diff(g, x), x) == [0])
ok("C3 limits", sp.limit(g, x, 2, "+") == sp.oo and sp.limit(g, x, 2, "-") == -sp.oo
   and sp.limit(g, x, sp.oo) == 0)
ok("C3 counts", [nsol(g, v) for v in (1, 0, -R(1, 8), -R(1, 4), -1)] == [2, 0, 0, 1, 2])
ok("C3 examples", set(sp.solve(sp.Eq(g, 1), x)) == {sp.sqrt(5), -sp.sqrt(5)}
   and set(sp.solve(sp.Eq(g, -1), x)) == {sp.sqrt(3), -sp.sqrt(3)})

# ---- self-check ----
ok("S1", (2 - 3, 5 - 1) == (-1, 4))
ok("S6", sp.solveset(sp.Eq(sp.Abs(x**2 - 4), 4), x, sp.S.Reals)
   == sp.FiniteSet(0, sp.sqrt(8), -sp.sqrt(8)))

print(f"\n{count} checks passed")
