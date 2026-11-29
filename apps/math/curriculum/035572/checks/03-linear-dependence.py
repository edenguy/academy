"""Checks for lesson 03 (03-linear-dependence): linear dependence and uniqueness.

Run:  python3 -I apps/math/curriculum/035572/checks/03-linear-dependence.py

u, v, w are treated as independent symbols, so two combinations are equal
exactly when their coefficients are equal (this is the uniqueness the lesson
teaches). Each claim is also checked on one concrete non-degenerate numeric
instance, where independence is confirmed by a non-zero determinant.
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), f"FAILED: {label}"
    count += 1
    print(f"ok  {label}")


u, v, w = sp.symbols("u v w")
R = sp.Rational
BASIS = (u, v, w)


def coeffs(e):
    e = sp.expand(e)
    return [e.coeff(b) for b in BASIS]


def same(x, y):
    return sp.expand(x - y) == 0


def solve_combo(target, gens, names):
    """Solve target = sum(names[i]*gens[i]) by comparing coefficients of u, v, w."""
    expr = sp.expand(target - sum(n * g for n, g in zip(names, gens)))
    eqs = [expr.coeff(b) for b in BASIS]
    return sp.solve(eqs, names, dict=True)


# numeric instance: a skew, non-degenerate frame
NUM = {u: sp.Matrix([2, 0, 0]), v: sp.Matrix([1, 3, 0]), w: sp.Matrix([1, 1, 4])}
ok("numeric frame is independent (det != 0)",
   sp.Matrix.hstack(NUM[u], NUM[v], NUM[w]).det() != 0)


def num(e):
    c = coeffs(e)
    return c[0] * NUM[u] + c[1] * NUM[v] + c[2] * NUM[w]


def rank(*es):
    return sp.Matrix.hstack(*[num(e) for e in es]).rank()


s, t, r, x, y, z, k, a, b, lam, al, be, ga = sp.symbols("s t r x y z k a b lam alpha beta gamma")

# ---------- explanation ----------
# two vectors: 2u - 4v and -3u + 6v are dependent (factor -3/2)
ok("expl: -3u+6v = -3/2 (2u-4v)", same(-3*u + 6*v, R(-3, 2) * (2*u - 4*v)))
# three in a plane: u+v, u-v, 3u+v ; 3u+v = 2(u+v) + (u-v)
ok("expl: 3u+v = 2(u+v) + 1(u-v)", same(3*u + v, 2*(u + v) + (u - v)))
# trivial-combination lemma, numeric: only zero solution of s u + t v + r w = 0
ok("expl: s u + t v + r w = 0 only for s=t=r=0",
   solve_combo(0*u, [u, v, w], [s, t, r]) == [{s: 0, t: 0, r: 0}])
# four in space: p = u+2v+3w in terms of u, v, w (trivially) and the set is dependent
ok("expl: rank of {u,v,w,u+2v+3w} is 3 (<4) in the numeric frame", rank(u, v, w, u + 2*v + 3*w) == 3)
# uniqueness example: (x-1)u + 2y v = 3u + (x+y) v -> x = 4, y = 4
ok("ex3: (x-1)u+2y v = 3u+(x+y)v -> x=4, y=4",
   sp.solve([x - 1 - 3, 2*y - (x + y)], [x, y]) == {x: 4, y: 4})

# ---------- Example 1: which sets are dependent (box AB=u, AD=v, AA'=w) ----------
ok("ex1a: {u, v} independent (rank 2)", rank(u, v) == 2)
ok("ex1b: AC = u+v depends on u, v (rank 2)", rank(u, v, u + v) == 2)
ok("ex1c: {u, v, w} independent (rank 3)", rank(u, v, w) == 3)
ok("ex1d: {u, v, w, AC'} dependent (rank 3 < 4)", rank(u, v, w, u + v + w) == 3)
ok("ex1e: {AB, C'D'} = {u, -u} dependent", rank(u, -u) == 1)

# ---------- Example 2: p=2u-v, q=u+3v, r=4u-9v ----------
p, q, rr = 2*u - v, u + 3*v, 4*u - 9*v
sol = solve_combo(rr, [p, q], [s, t])
ok("ex2: 4u-9v = 3p - 2q (unique)", sol == [{s: 3, t: -2}])
ok("ex2: p, q not parallel (2/1 != -1/3)", rank(p, q) == 2)

# ---------- Example 4 [Bagrut 2026 moed A Q2 c]: box, AD=u, AB=v, AA'=w ----------
EA = -v - R(1, 2)*w
EC = u - R(1, 2)*w
EM = R(1, 6)*u - R(2, 3)*v - R(5, 12)*w
sol = solve_combo(EM, [EA, EC], [a, b])
ok("ex4: EM = a EA + b EC -> a=2/3, b=1/6", sol == [{a: R(2, 3), b: R(1, 6)}])
ok("ex4: w-coefficient consistent: -(a+b)/2 = -5/12", -(R(2, 3) + R(1, 6)) / 2 == R(-5, 12))
ok("ex4: M in plane AEC (numeric rank of EA, EC, EM is 2)", rank(EA, EC, EM) == 2)

# ---------- Example 5: parallelogram, BE = t BC, F midpoint of CD, EF || BD ----------
EF = (1 - t)*v - R(1, 2)*u          # EC + CF
BD = v - u
sol = solve_combo(EF, [BD], [lam])
ok("ex5: EF = lam BD -> t = 1/2, lam = 1/2",
   sp.solve([sp.expand(EF - lam*BD).coeff(u), sp.expand(EF - lam*BD).coeff(v)], [t, lam]) == {t: R(1, 2), lam: R(1, 2)})

# ---------- Example 6: box AB=u, AD=v, AA'=w; C' not in plane AB'D' ----------
ABp, ADp, ACp = u + w, v + w, u + v + w
ok("ex6: AC' = s AB' + t AD' has no solution", solve_combo(ACp, [ABp, ADp], [s, t]) == [])
ok("ex6: numeric rank of AB', AD', AC' is 3", rank(ABp, ADp, ACp) == 3)

# ---------- Practice A ----------
ok("A1a: {u, 3u} dependent", rank(u, 3*u) == 1)
ok("A1b: {u, v, u-v} dependent", rank(u, v, u - v) == 2)
ok("A1c: {u, v, w} independent", rank(u, v, w) == 3)
ok("A1d: {u, v, w, u+v+w} dependent", rank(u, v, w, u + v + w) == 3)
ok("A1e: {u+v, w} independent", rank(u + v, w) == 2)
ok("A1f: {u, v, 0}: 0 = 0u + 0v", same(0*u, 0*u + 0*v))

ok("A2(1): x u + 3v = 2u + (y-1)v -> x=2, y=4", sp.solve([x - 2, 3 - (y - 1)], [x, y]) == {x: 2, y: 4})
ok("A2(2): (x+y)u + (x-y)v = 5u + v -> x=3, y=2", sp.solve([x + y - 5, x - y - 1], [x, y]) == {x: 3, y: 2})
ok("A2(3): (2x-1)u + (y+2)v = 0 -> x=1/2, y=-2", sp.solve([2*x - 1, y + 2], [x, y]) == {x: R(1, 2), y: -2})

e = sp.expand(3*u + k*v - lam*(u + 2*v))
ok("A3: u+2v, 3u+kv dependent -> k = 6 (lam = 3)", sp.solve([e.coeff(u), e.coeff(v)], [k, lam]) == {k: 6, lam: 3})

sol = solve_combo(3*u + v, [u + v, u - v], [s, t])
ok("A4: 3u+v = 2(u+v) + 1(u-v)", sol == [{s: 2, t: 1}])

BP = (x - 1)*u + R(1, 4)*v
e = sp.expand(BP - lam*(v - u))
ok("A5: AP = x u + 1/4 v on line BC -> x = 3/4 (lam = 1/4)",
   sp.solve([e.coeff(u), e.coeff(v)], [x, lam]) == {x: R(3, 4), lam: R(1, 4)})

# ---------- Practice B ----------
# B1: tetrahedron, AP = 1/2 u + 1/3 v + k w in plane BCD
BPb = R(-1, 2)*u + R(1, 3)*v + k*w
e = sp.expand(BPb - s*(v - u) - t*(w - u))
ok("B1: P in plane BCD -> k = 1/6 (s=1/3, t=1/6)",
   sp.solve([e.coeff(b_) for b_ in BASIS], [s, t, k]) == {s: R(1, 3), t: R(1, 6), k: R(1, 6)})
ok("B1: coefficients sum to 1", R(1, 2) + R(1, 3) + R(1, 6) == 1)

# B2: u+v, u-v independent when u, v independent
ok("B2: {u+v, u-v} independent (rank 2)", rank(u + v, u - v) == 2)
e = sp.expand(u + v - lam*(u - v))
ok("B2: u+v = lam(u-v) has no solution", sp.solve([e.coeff(u), e.coeff(v)], [lam]) == [])

# B3: 4u+3v+5w in terms of u+v, v+w, u+w
sol = solve_combo(4*u + 3*v + 5*w, [u + v, v + w, u + w], [x, y, z])
ok("B3: 4u+3v+5w = 1(u+v) + 2(v+w) + 3(u+w)", sol == [{x: 1, y: 2, z: 3}])

# B4: box AB=u, AD=v, AA'=w; M midpoint A'D', P on BB' (BP = t BB'), MP || plane A'BD
AM = R(1, 2)*v + w
AP = u + t*w
MP = sp.expand(AP - AM)
ok("B4: MP = u - 1/2 v + (t-1) w", same(MP, u - R(1, 2)*v + (t - 1)*w))
e = sp.expand(MP - s*(u - w) - r*(v - w))
ok("B4: MP || plane A'BD -> t = 1/2 (s=1, r=-1/2)",
   sp.solve([e.coeff(b_) for b_ in BASIS], [s, r, t]) == {s: 1, r: R(-1, 2), t: R(1, 2)})

# B5: parallelogram ABCD, M midpoint of BC, P = AM ∩ BD
e = sp.expand(s*(u + R(1, 2)*v) - (u + t*(v - u)))
solb5 = sp.solve([e.coeff(u), e.coeff(v)], [s, t])
ok("B5: AP = 2/3 AM, BP = 1/3 BD", solb5 == {s: R(2, 3), t: R(1, 3)})
ok("B5: AP:PM = 2:1 and BP:PD = 1:2", (R(2, 3) / R(1, 3), R(1, 3) / R(2, 3)) == (2, R(1, 2)))

# ---------- Practice C ----------
# C1 [Bagrut 2023 moed B Q2 a-b]: AB=u, AC=v, CD=w
AD_ = v + w
AE_ = R(1, 2)*AD_
DB_ = u - AD_
DC_ = -w
DF_ = k/2*DB_ + k*DC_
EF_ = sp.expand(AD_ + DF_ - AE_)
ok("C1a: EF = k/2 u + (1/2 - k/2) v + (1/2 - 3k/2) w",
   same(EF_, k/2*u + (R(1, 2) - k/2)*v + (R(1, 2) - 3*k/2)*w))
ok("C1b: EF || plane ABC -> k = 1/3", sp.solve(EF_.coeff(w), k) == [R(1, 3)])
ok("C1b: then EF = 1/6 u + 1/3 v", same(EF_.subs(k, R(1, 3)), R(1, 6)*u + R(1, 3)*v))

# C2: box, diagonal AC' meets plane A'BD at P: AP = t AC'
ApP = sp.expand(t*(u + v + w) - w)
e = sp.expand(ApP - s*(u - w) - r*(v - w))
ok("C2: t = 1/3 (s = r = 1/3)",
   sp.solve([e.coeff(b_) for b_ in BASIS], [s, r, t]) == {s: R(1, 3), r: R(1, 3), t: R(1, 3)})
ok("C2: AP:PC' = 1:2", R(1, 3) / (1 - R(1, 3)) == R(1, 2))

# C3 [programme appendix 2, ex. 11]: cube, edges u, v, w from one vertex, face diagonals
v1, v2, v3 = u + v, v + w, u + w
ok("C3(1): v3 = alpha v1 + beta v2 has no solution", solve_combo(v3, [v1, v2], [al, be]) == [])
sol = solve_combo(u + v + w, [v1, v2, v3], [al, be, ga])
ok("C3(2): w_diag = 1/2 (v1+v2+v3), unique", sol == [{al: R(1, 2), be: R(1, 2), ga: R(1, 2)}])
ok("C3: v1, v2, v3 independent (numeric rank 3)", rank(v1, v2, v3) == 3)

# ---------- Quiz ----------
ok("Q2: {u, v, 2u-3v} dependent", rank(u, v, 2*u - 3*v) == 2)
ok("Q4: (x-2)u + (y+1)v = 0 -> x=2, y=-1", sp.solve([x - 2, y + 1], [x, y]) == {x: 2, y: -1})
e = sp.expand(u + 2*v + 3*w - s*u - t*v)
ok("Q5: u+2v+3w is not a combination of u, v", sp.solve([e.coeff(b_) for b_ in BASIS], [s, t]) == [])
ok("Q6: 2u-4v and -u+2v dependent", same(2*u - 4*v, -2*(-u + 2*v)))

print(f"\n{count} checks passed")
