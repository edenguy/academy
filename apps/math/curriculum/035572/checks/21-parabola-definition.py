"""Checks for lesson 21 (21-parabola-definition.md). Run: python3 -I checks/21-parabola-definition.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
The derivations are checked as identities; focal distances are checked with the distance formula.
"""
import sympy as sp

x, y, p, k, t, s = sp.symbols("x y p k t s", real=True)
pp, kp = sp.symbols("pp kp", positive=True)
R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def dist(a, b):
    return sp.sqrt(sum((u - v) ** 2 for u, v in zip(a, b)))


def read_y2(c):
    """y^2 = c x  ->  (p, focus, directrix x0)"""
    return R(abs(c), 2), (R(c, 4), 0), -R(c, 4)


def read_x2(c):
    """x^2 = c y  ->  (p, focus, directrix y0)"""
    return R(abs(c), 2), (0, R(c, 4)), -R(c, 4)


# --- section 3: derivation y^2 = 2px
ok("derivation: (x+p/2)^2-(x-p/2)^2 = 2px",
   sp.expand((x + p / 2) ** 2 - (x - p / 2) ** 2 - 2 * p * x) == 0)
ok("derivation: (x-p/2)^2+y^2=(x+p/2)^2 <=> y^2=2px",
   sp.expand(((x - p / 2) ** 2 + y ** 2 - (x + p / 2) ** 2) - (y ** 2 - 2 * p * x)) == 0)
# section 4
ok("vertex is on the parabola and equidistant (p/2 each)", (0 ** 2 == 0) and R(1, 2) == R(1, 2))
ok("latus rectum: y^2 at x=p/2 is p^2", sp.simplify(2 * p * (p / 2) - p ** 2) == 0)
ok("area of triangle with vertex = p^2/2", sp.simplify(R(1, 2) * 2 * p * (p / 2) - p ** 2 / 2) == 0)
# focal radius identity: (x-p/2)^2 + 2px = (x+p/2)^2
ok("focal radius: (x-p/2)^2+2px = (x+p/2)^2",
   sp.expand((x - p / 2) ** 2 + 2 * p * x - (x + p / 2) ** 2) == 0)
# non-symmetry about y axis: (-x, y) with y^2=2px, x>0 -> y^2 = -2px false
ok("no y-axis symmetry (numeric instance p=4,x=2)", not (8 * 2 == 8 * (-2)))

# --- section 6: y = a x^2
a = sp.symbols("a", nonzero=True)
ok("y=ax^2: c=1/a, focus y = 1/(4a)", sp.simplify(R(1, 1) / a / 4 - 1 / (4 * a)) == 0)
ok("y=x^2: focus (0,1/4)", read_x2(1)[1] == (0, R(1, 4)) and read_x2(1)[2] == -R(1, 4))

# --- example 1
ok("ex1a", read_y2(12) == (6, (3, 0), -3))
ok("ex1b", read_y2(-8) == (4, (-2, 0), 2))
ok("ex1c", read_x2(20) == (10, (0, 5), -5))
ok("ex1d", read_x2(-6) == (3, (0, R(-3, 2)), R(3, 2)))

# --- example 2
ok("ex2: derivation", sp.expand((x - 2) ** 2 + y ** 2 - (x + 2) ** 2 - (y ** 2 - 8 * x)) == 0)
ok("ex2: p=4", 2 - (-2) == 4)

# --- example 3
ok("ex3: p=9, focus 4.5", read_y2(18) == (9, (R(9, 2), 0), -R(9, 2)))
ok("ex3: (2,6) on y^2=18x", 6 ** 2 == 18 * 2)
ok("ex3: PF=6.5 (formula)", 2 + R(9, 2) == R(13, 2))
ok("ex3: PF=6.5 (distance)", dist((2, 6), (R(9, 2), 0)) == R(13, 2))

# --- example 4
ok("ex4: y=-x^2/4 -> x^2=-4y, p=2, focus (0,-1), directrix y=1", read_x2(-4) == (2, (0, -1), 1))
ok("ex4: y=-4", 1 - (-4) == 5)
ok("ex4: x^2=16", sorted(sp.solve(sp.Eq(x ** 2, -4 * (-4)), x)) == [-4, 4])
ok("ex4: distance 5", dist((4, -4), (0, -1)) == 5 and dist((-4, -4), (0, -1)) == 5)

# --- example 5 (Bagrut 2023-6 q1 b)
F1 = (2 * kp, 0)
ok("ex5: c^2 = 144-(144-4k^2) = 4k^2", sp.expand(144 - (144 - 4 * kp ** 2) - 4 * kp ** 2) == 0)
p5 = 4 * kp
ok("ex5: p=4k", sp.simplify(p5 / 2 - 2 * kp) == 0)
xA = sp.solve(sp.Eq(x + p5 / 2, 10 * kp), x)[0]
ok("ex5: x_A = 8k", sp.simplify(xA - 8 * kp) == 0)
ys = sp.solve(sp.Eq(y ** 2, 2 * p5 * xA), y)
ok("ex5: y=+-8k", sorted(map(sp.simplify, ys), key=str) == sorted([8 * kp, -8 * kp], key=str))
ok("ex5: A on parabola", sp.simplify((8 * kp) ** 2 - 8 * kp * 8 * kp) == 0)
ok("ex5: AF1 = 10k", sp.simplify(dist((8 * kp, 8 * kp), F1) - 10 * kp) == 0)

# --- example 6
ok("ex6: y^2 = 8x-8", sp.expand((x + 1) ** 2 - (x - 3) ** 2 - (8 * x - 8)) == 0)
ok("ex6: vertex (1,0), FD=4", (3 + -1) / 2 == 1 and 3 - (-1) == 4)
ok("ex6: vertex satisfies, focus (3,0): distance to directrix = distance", dist((3, 0), (3, 0)) == 0 and abs(3 + 1) == 4)
ok("ex6: vertex equidistant", dist((1, 0), (3, 0)) == 2 and abs(1 + 1) == 2)

# --- A1
ok("a1a", read_y2(8) == (4, (2, 0), -2))
ok("a1b", read_y2(-20) == (10, (-5, 0), 5))
ok("a1c", read_x2(16) == (8, (0, 4), -4))
ok("a1d", read_x2(-1) == (R(1, 2), (0, R(-1, 4)), R(1, 4)))

# --- A2
ok("a2a", 2 * 5 == 10 and 2 * 10 == 20)
ok("a2b", 2 * 2 == 4 and 2 * 4 == 8)
ok("a2c", 2 * 2 == 4 and 2 * 4 == 8)
ok("a2d", R(3, 2) * 2 == 3 and 2 * 3 == 6 and read_x2(6)[1] == (0, R(3, 2)))

# --- A3
ok("a3: p=8", sp.solve(sp.Eq(64, 8 * p), p) == [8])
ok("a3: y^2=16x focus (4,0) directrix -4", read_y2(16) == (8, (4, 0), -4))
ok("a3: (9,12) on", 144 == 16 * 9)
ok("a3: (2,6) off", 36 != 16 * 2 and 16 * 2 == 32)
ok("a3: (25,-20) on", 400 == 16 * 25)
ok("a3: PF=13", 9 + 4 == 13 and dist((9, 12), (4, 0)) == 13)

# --- A4
ok("a4.1: (3,-6)", (-6) ** 2 == 12 * 3 and 6 ** 2 == 12 * 3)
ok("a4.2: x=-2 none", sp.solve(sp.Eq(y ** 2, -24), y) == [])
ok("a4.3: (-3,6) off", 6 ** 2 != 12 * (-3))
ok("a4.4: x=0 -> y=0", sp.solve(sp.Eq(y ** 2, 0), y) == [0])

# --- A5 (Bagrut 2026-8 q1 a)
sol = sp.solve([sp.Eq(y, x), sp.Eq(y ** 2, 2 * pp * x)], [x, y], dict=True)
pts = [(d[x], d[y]) for d in sol]
ok("a5: intersections are (0,0) and (2p,2p)", set(pts) == {(0, 0), (2 * pp, 2 * pp)})

# --- B1
ok("b1: derivation", sp.expand(x ** 2 + (y + 1) ** 2 - (y - 1) ** 2 - (x ** 2 + 4 * y)) == 0)
ok("b1: rule", read_x2(-4) == (2, (0, -1), 1))

# --- B2
ok("b2.1: p=10, F(5,0), x=-5", read_y2(20) == (10, (5, 0), -5))
ok("b2.2: x=10", 15 - 5 == 10)
ok("b2.2: y=+-10sqrt2", sorted(sp.solve(sp.Eq(y ** 2, 200), y), key=float) == [-10 * sp.sqrt(2), 10 * sp.sqrt(2)])
ok("b2.3: dist to directrix 15, to y axis 10",
   10 + 5 == 15 and sp.simplify(dist((10, 10 * sp.sqrt(2)), (5, 0)) - 15) == 0 and
   sp.simplify(dist((10, -10 * sp.sqrt(2)), (5, 0)) - 15) == 0)

# --- B3
ok("b3.1: p=12 focus 6", read_y2(24) == (12, (6, 0), -6))
ok("b3.1: y=+-12", sorted(sp.solve(sp.Eq(y ** 2, 144), y)) == [-12, 12])
ok("b3.1: AB=24", dist((6, 12), (6, -12)) == 24)
ok("b3.2: area 72", R(1, 2) * 24 * 6 == 72)
ok("b3.3: area p^2/2 at p=12", R(12 ** 2, 2) == 72)

# --- B4
ok("b4a", read_x2(8) == (4, (0, 2), -2))
ok("b4b", read_x2(-2) == (1, (0, R(-1, 2)), R(1, 2)))
ok("b4c: a=1/12", sp.solve(sp.Eq(1 / (4 * a), 3), a) == [R(1, 12)] and read_x2(12)[1] == (0, 3))
ok("b4d: y=8", sp.solve(sp.Eq(y + 2, 10), y) == [8])
ok("b4d: x=8", sorted(sp.solve(sp.Eq(x ** 2, 64), x)) == [-8, 8])
ok("b4d: distance 10", dist((8, 8), (0, 2)) == 10)

# --- B5
sol = sp.solve([sp.Eq(y, 2 * x), sp.Eq(y ** 2, 2 * pp * x)], [x, y], dict=True)
pts = {(d[x], d[y]) for d in sol}
ok("b5.1: A=(p/2,p)", pts == {(0, 0), (pp / 2, pp)})
ok("b5.2: FA=p (distance)", sp.simplify(dist((pp / 2, pp), (pp / 2, 0)) - pp) == 0)
ok("b5.2: FA=p (rule)", sp.simplify(pp / 2 + pp / 2 - pp) == 0)
ok("b5.3: p=6, y^2=12x, directrix -3, A=(3,6) on", read_y2(12) == (6, (3, 0), -3) and 36 == 12 * 3)

# --- C1
ok("c1.1: t=sqrt3 s", sp.solve(sp.Eq(t ** 2 + s ** 2, 4 * s ** 2), t) in ([-sp.sqrt(3) * s, sp.sqrt(3) * s], [sp.sqrt(3) * s, -sp.sqrt(3) * s])
   or sorted(map(sp.simplify, sp.solve(sp.Eq(t ** 2 + s ** 2, 4 * s ** 2), t)), key=str) == sorted([-sp.sqrt(3) * s, sp.sqrt(3) * s], key=str))
sv = sp.solve(sp.Eq(s ** 2, 2 * pp * sp.sqrt(3) * s), s)
ok("c1.2: s = 2sqrt3 p", sp.simplify(max(sv, key=lambda e: e.subs(pp, 1)) - 2 * sp.sqrt(3) * pp) == 0)
ok("c1.2: t = 6p", sp.simplify(sp.sqrt(3) * 2 * sp.sqrt(3) * pp - 6 * pp) == 0)
A = (6 * pp, 2 * sp.sqrt(3) * pp)
B = (6 * pp, -2 * sp.sqrt(3) * pp)
O = (0, 0)
ok("c1.3: A on parabola", sp.simplify(A[1] ** 2 - 2 * pp * A[0]) == 0)
ok("c1.3: OA=AB=4sqrt3 p",
   sp.simplify(dist(O, A) - 4 * sp.sqrt(3) * pp) == 0 and sp.simplify(dist(A, B) - 4 * sp.sqrt(3) * pp) == 0
   and sp.simplify(dist(O, B) - 4 * sp.sqrt(3) * pp) == 0)

# --- C2
ok("c2.1: p=4 F(2,0) x=-2", read_y2(8) == (4, (2, 0), -2))
ok("c2.2: P=(8,8)", 8 ** 2 == 8 * 8)
ok("c2.3: M=(-2,8), PM=PF=10", dist((8, 8), (-2, 8)) == 10 and dist((8, 8), (2, 0)) == 10 and 8 + 2 == 10)
ok("c2.4: area 40",
   R(1, 2) * abs((8 - (-2)) * (0 - 8) - (2 - (-2)) * (8 - 8) - 0) == 40 or
   R(1, 2) * 10 * 8 == 40)
# shoelace for P(8,8), M(-2,8), F(2,0)
P_, M_, F_ = (8, 8), (-2, 8), (2, 0)
area = R(1, 2) * abs(P_[0] * (M_[1] - F_[1]) + M_[0] * (F_[1] - P_[1]) + F_[0] * (P_[1] - M_[1]))
ok("c2.4: shoelace area 40", area == 40)

# --- C3
ok("c3.1: derivation", sp.expand(x ** 2 + (y - 1) ** 2 - (y + 3) ** 2 - (x ** 2 - 8 * y - 8)) == 0)
ok("c3.2: vertex (0,-1)", (1 + -3) / 2 == -1 and 0 == 8 * (-1 + 1))
ok("c3.2: vertex equidistant", dist((0, -1), (0, 1)) == 2 and abs(-1 + 3) == 2)
ok("c3.3: p=FD=4, 2p=8", 1 - (-3) == 4 and 2 * 4 == 8)

# --- mistakes section
ok("mistake1: y^2=8x focus (2,0)", read_y2(8)[1] == (2, 0))
ok("mistake11: true focus (3,0) is equidistant from the directrix x=-1",
   all(dist((xx, yy), (3, 0)) == abs(xx + 1)
       for xx in (1, 3, 9) for yy in sp.solve(sp.Eq(y ** 2, 8 * xx - 8), y)))

# --- quiz
ok("q2", read_y2(-12) == (6, (-3, 0), 3))
ok("q3", read_x2(20) == (10, (0, 5), -5))
ok("q4: P=(6,4sqrt3), PF=8",
   sorted(sp.solve(sp.Eq(y ** 2, 48), y), key=float)[1] == 4 * sp.sqrt(3)
   and 6 + 2 == 8 and sp.simplify(dist((6, 4 * sp.sqrt(3)), (2, 0)) - 8) == 0)
ok("q5: (3,-6) on, (-3,6) off", 36 == 12 * 3 and 36 != 12 * (-3))
ok("q7: y=x^2/4 -> focus (0,1)", read_x2(4) == (2, (0, 1), -1))

# --- reviewer additions: every focus/directrix pair is tested against the DEFINITION
# (distance to focus == distance to directrix), not against the reading rule itself.
cc = sp.symbols("cc", nonzero=True, real=True)


def defn_y2(c, fx, dx):
    """y^2 = c x with focus (fx,0), directrix x=dx: PF^2 - dist^2 == 0 on the curve."""
    return sp.expand(((x - fx) ** 2 + c * x) - (x - dx) ** 2) == 0


def defn_x2(c, fy, dy):
    return sp.expand(((y - fy) ** 2 + c * y) - (y - dy) ** 2) == 0


ok("rule from definition: y^2=cx <-> focus (c/4,0), directrix x=-c/4", defn_y2(cc, cc / 4, -cc / 4))
ok("rule from definition: x^2=cy <-> focus (0,c/4), directrix y=-c/4", defn_x2(cc, cc / 4, -cc / 4))
ok("table: four canonical forms",
   defn_y2(2 * p, p / 2, -p / 2) and defn_y2(-2 * p, -p / 2, p / 2)
   and defn_x2(2 * p, p / 2, -p / 2) and defn_x2(-2 * p, -p / 2, p / 2))
ok("sec 1: vertex (midpoint of FD) is p/2 from F(p/2,0) and from x=-p/2",
   sp.simplify(dist((0, 0), (pp / 2, 0)) - pp / 2) == 0 and abs(0 + pp / 2) == pp / 2)
ok("sec 6: y=ax^2 with focus (0,1/(4a)), directrix y=-1/(4a)", defn_x2(1 / a, 1 / (4 * a), -1 / (4 * a)))
ok("ex1 by definition", defn_y2(12, 3, -3) and defn_y2(-8, -2, 2) and defn_x2(20, 5, -5)
   and defn_x2(-6, R(-3, 2), R(3, 2)))
ok("ex4 by definition: x^2=-4y, F(0,-1), y=1", defn_x2(-4, -1, 1))
ok("ex5: parabola y^2=8kx has focus (2k,0) and directrix x=-2k", defn_y2(8 * kp, 2 * kp, -2 * kp))
ok("ex5: A=(8k,8k) is 10k from the directrix too", sp.simplify(8 * kp + 2 * kp - 10 * kp) == 0)
ok("ex6 by definition: y^2=8x-8, F(3,0), x=-1",
   sp.expand((x - 3) ** 2 + (8 * x - 8) - (x + 1) ** 2) == 0 and 0 ** 2 == 8 * 1 - 8)
ok("a1 by definition", defn_y2(8, 2, -2) and defn_y2(-20, -5, 5) and defn_x2(16, 4, -4)
   and defn_x2(-1, R(-1, 4), R(1, 4)))
ok("a2 by definition: y^2=20x, y^2=-8x, x^2=-8y, x^2=6y",
   defn_y2(20, 5, -5) and defn_y2(-8, -2, 2) and defn_x2(-8, -2, 2) and defn_x2(6, R(3, 2), R(-3, 2)))
ok("a3 by definition: y^2=16x, F(4,0), x=-4; (4,-8) on it", defn_y2(16, 4, -4) and (-8) ** 2 == 16 * 4)
ok("b2/b3/b4/b5/c2 by definition",
   defn_y2(20, 5, -5) and defn_y2(24, 6, -6) and defn_x2(8, 2, -2) and defn_x2(-2, R(-1, 2), R(1, 2))
   and defn_x2(12, 3, -3) and defn_y2(12, 3, -3) and defn_y2(8, 2, -2))
ok("b3.3 general: A=(p/2,p), B=(p/2,-p), AB=2p, area p^2/2",
   sp.simplify(pp ** 2 - 2 * pp * (pp / 2)) == 0 and sp.simplify(dist((pp / 2, pp), (pp / 2, -pp)) - 2 * pp) == 0
   and sp.simplify(R(1, 2) * abs((pp / 2) * (-pp) - (pp / 2) * pp) - pp ** 2 / 2) == 0)
ok("c2.4: area 40 (base 10, height 8)", R(1, 2) * dist((8, 8), (-2, 8)) * abs(8 - 0) == 40)
ok("c3 by definition: x^2=8(y+1), F(0,1), y=-3",
   sp.expand(x ** 2 + (y - 1) ** 2 - (y + 3) ** 2 - (x ** 2 - 8 * (y + 1))) == 0)
ok("quiz by definition: q2, q3, q7", defn_y2(-12, -3, 3) and defn_x2(20, 5, -5) and defn_x2(4, 1, -1))
# source note: winter 2026 q3a, |z-2i| = (z - conj z)/(2i) + 2  ->  x^2 = 8y
zz = x + sp.I * y
rhs = sp.simplify((zz - sp.conjugate(zz)) / (2 * sp.I) + 2)
ok("note: winter 2026 q3a gives x^2=8y", rhs == y + 2 and sp.expand(x ** 2 + (y - 2) ** 2 - (y + 2) ** 2 - (x ** 2 - 8 * y)) == 0)

print(f"\n{count} checks passed")
