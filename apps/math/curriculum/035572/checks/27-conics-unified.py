"""Checks for lesson 27 (27-conics-unified.md). Run: python3 -I 27-conics-unified.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
Canonical forms are checked by expanding them back to the general equation (up to a constant
factor), so the checks do not depend on the completing-the-square procedure they test.
"""
import sympy as sp

x, y = sp.symbols("x y")
A, B, C, D, E = sp.symbols("A B C D E")
R = sp.Rational
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def same(p, q):
    return sp.expand(p - q) == 0


def prop(p, q):
    """p equals q up to a non-zero constant factor."""
    r = sp.cancel(sp.expand(p) / sp.expand(q))
    return r.is_number and r != 0


def gen(a, b, c, d, e):
    return a * x**2 + b * y**2 + c * x + d * y + e


def shift_form(a, b, c, d, e):
    """h, k, T with a(x-h)^2 + b(y-k)^2 = T."""
    return R(-c, 2 * a), R(-d, 2 * b), R(c**2, 4 * a) + R(d**2, 4 * b) - e


def stretch(f, k):
    """Image of f(x,y)=0 under (x,y)->(x,k*y): f(x, y/k)."""
    return f.subs(y, y / k)


# ---------- Explanation ----------
h_, k_ = -C / (2 * A), -D / (2 * B)
T_ = C**2 / (4 * A) + D**2 / (4 * B) - E
ok("sec4 A(x-h)^2+B(y-k)^2-T equals the general equation",
   same(A * (x - h_)**2 + B * (y - k_)**2 - T_, A * x**2 + B * y**2 + C * x + D * y + E))
ok("sec4 A=B=1: T = (C^2+D^2-4E)/4 (lesson 18 condition)",
   sp.simplify(T_.subs({A: 1, B: 1}) - (C**2 + D**2 - 4 * E) / 4) == 0)
hp, kp, cp = -C / (2 * A), (C**2 - 4 * A * E) / (4 * A * D), -D / A
ok("sec4 B=0: A((x-h)^2 - c(y-k)) equals Ax^2+Cx+Dy+E with h=-C/2A, c=-D/A, k=(C^2-4AE)/(4AD)",
   same(A * ((x - hp)**2 - cp * (y - kp)), A * x**2 + C * x + D * y + E))
ok("sec2 shifted circle (x-3)^2+(y+2)^2=25 is x^2+y^2-6x+4y-12=0",
   same((x - 3)**2 + (y + 2)**2 - 25, x**2 + y**2 - 6 * x + 4 * y - 12))
a_, k = sp.symbols("a_ k", positive=True)
ok("sec3 exact: stretched circle equals a^2*(x^2/a^2 + y^2/(k a)^2 - 1)",
   sp.simplify(stretch(x**2 + y**2 - a_**2, k) - a_**2 * (x**2 / a_**2 + y**2 / (k * a_)**2 - 1)) == 0)
ok("sec3 parabola y=x^2/(2q) stretched: y=k x^2/(2q)",
   sp.simplify(stretch(y - x**2 / (2 * sp.Symbol("q")), k) * k - (y - k * x**2 / (2 * sp.Symbol("q")))) == 0)
# the order matters (example 5 numbers)
shift_then_stretch = stretch((x - 1)**2 + (y - 2)**2 - 9, R(1, 3))
stretch_then_shift = stretch(x**2 + y**2 - 9, R(1, 3)).subs({x: x - 1, y: y - 2}, simultaneous=True)
ok("sec3 order matters: shift-then-stretch differs from stretch-then-shift",
   not same(shift_then_stretch, stretch_then_shift))

# ---------- Solved examples ----------
# Ex 1
ok("ex1 centre (2,-1), T=36", shift_form(4, 9, -16, 18, -11) == (2, -1, 36))
ok("ex1 (x-2)^2/9+(y+1)^2/4=1 expands to the given equation",
   prop(gen(4, 9, -16, 18, -11), (x - 2)**2 / 9 + (y + 1)**2 / 4 - 1))
ok("ex1 c=sqrt5, vertices (5,-1),(-1,-1)", sp.sqrt(9 - 4) == sp.sqrt(5) and 2 + 3 == 5 and 2 - 3 == -1)
# Ex 2
ok("ex2 centre (-3,1), T=16", shift_form(1, -4, 6, 8, -11) == (-3, 1, 16))
ok("ex2 (x+3)^2/16-(y-1)^2/4=1 expands to the given equation",
   prop(gen(1, -4, 6, 8, -11), (x + 3)**2 / 16 - (y - 1)**2 / 4 - 1))
ok("ex2 c=sqrt(20)=2sqrt5, slope b/a=2/4=1/2", sp.sqrt(16 + 4) == 2 * sp.sqrt(5) and R(2, 4) == R(1, 2))
# Ex 3
ok("ex3 (y-2)^2=8(x-2) is y^2-4y-8x+20", same((y - 2)**2 - 8 * (x - 2), y**2 - 4 * y - 8 * x + 20))
ok("ex3 focus (4,2), directrix x=0: c/4=2", R(8, 4) == 2 and 2 + 2 == 4 and 2 - 2 == 0)
ok("ex3 (4,6) on curve", (6 - 2)**2 == 8 * (4 - 2))
ok("ex3 (4,6): distance to focus (4,2) equals distance to x=0",
   sp.sqrt((4 - 4)**2 + (6 - 2)**2) == abs(4 - 0))
# Ex 4
ok("ex4a centre (1,-1), T=0", shift_form(1, -4, -2, -8, -3) == (1, -1, 0))
ok("ex4a (x-2y-3)(x+2y+1) = x^2-4y^2-2x-8y-3", same((x - 2 * y - 3) * (x + 2 * y + 1), gen(1, -4, -2, -8, -3)))
ok("ex4a lines meet at (1,-1)", (1 - 2 * (-1) - 3 == 0) and (1 + 2 * (-1) + 1 == 0))
ok("ex4b centre (-1,1), T=-3", shift_form(2, 3, 4, -6, 8) == (-1, 1, -3))
ok("ex4b 2x^2+3y^2+4x-6y+8 = 2(x+1)^2+3(y-1)^2+3", same(gen(2, 3, 4, -6, 8), 2 * (x + 1)**2 + 3 * (y - 1)**2 + 3))
# Ex 5
g = stretch((x - 1)**2 + (y - 2)**2 - 9, R(1, 3))
ok("ex5 image is x^2+9y^2-2x-12y-4=0", same(g, gen(1, 9, -2, -12, -4)))
ok("ex5 canonical (x-1)^2/9+(y-2/3)^2=1", same(g, 9 * ((x - 1)**2 / 9 + (y - R(2, 3))**2 - 1)))
ok("ex5 centre y = 2/3 = (1/3)*2", R(1, 3) * 2 == R(2, 3))
ok("ex5 other order: x^2+9y^2=9 then shift (1,2): centre (1,2)",
   same(stretch_then_shift, (x - 1)**2 + 9 * (y - 2)**2 - 9))
ok("ex5 shifting by (1,2/3) after stretching gives the same curve as shift-then-stretch",
   same(stretch(x**2 + y**2 - 9, R(1, 3)).subs({x: x - 1, y: y - R(2, 3)}, simultaneous=True), g))
# Ex 6: Bagrut winter 2023, Q1 section C
t = sp.Symbol("t")
ok("ex6 square F1D1F2D2: b=c and c^2=9-b^2 give b^2=9/2", sp.solve(t - (9 - t), t) == [R(9, 2)])
ok("ex6 c^2=9-9/2=9/2, c=3/sqrt2", sp.sqrt(9 - R(9, 2)) == 3 / sp.sqrt(2))
ok("ex6 F1M=F1E+EF2=2a=6", 2 * 3 == 6)
circ = (x + 3 / sp.sqrt(2))**2 + y**2 - 36
moved = circ.subs(x, x - 3 / sp.sqrt(2))
ok("ex6 moved right by 3/sqrt2: x^2+y^2=36", same(moved, x**2 + y**2 - 36))
fin = stretch(moved, R(2, 3))
ok("ex6 after y*2/3: x^2/36+y^2/16=1", same(fin, 36 * (x**2 / 36 + y**2 / 16 - 1)))
ok("ex6 semi-axis 4 = (2/3)*6", R(2, 3) * 6 == 4)
ok("ex6 check point (0,6)->(0,4) and (3sqrt3,3)->(3sqrt3,2) on the ellipse",
   R(16, 16) == 1 and R(27, 36) + R(4, 16) == 1)

# ---------- Exercises ----------
# A1
ok("A1 centre (1,-2), T=36", shift_form(9, 4, -18, 16, -11) == (1, -2, 36))
ok("A1 (x-1)^2/4+(y+2)^2/9=1 expands back", prop(gen(9, 4, -18, 16, -11), (x - 1)**2 / 4 + (y + 2)**2 / 9 - 1))
ok("A1 c=sqrt5", sp.sqrt(9 - 4) == sp.sqrt(5))
# A2
ok("A2 centre (2,-1), T=16", shift_form(-1, 4, 4, 8, -16) == (2, -1, 16))
ok("A2 (y+1)^2/4-(x-2)^2/16=1 expands back", prop(gen(-1, 4, 4, 8, -16), (y + 1)**2 / 4 - (x - 2)**2 / 16 - 1))
ok("A2 c=sqrt(4+16)=2sqrt5, slope a/b=1/2", sp.sqrt(4 + 16) == 2 * sp.sqrt(5) and R(2, 4) == R(1, 2))
# A3
ok("A3 (x-3)^2=12(y+1) is x^2-6x-12y-3", same((x - 3)**2 - 12 * (y + 1), gen(1, 0, -6, -12, -3)))
ok("A3 formula: h=3, k=(C^2-4AE)/(4AD)=-1, c=-D/A=12",
   (R(6, 2) == 3) and (R(36 + 12, 4 * 1 * -12) == -1) and (-R(-12, 1) == 12))
ok("A3 focus (3,2), directrix y=-4", -1 + R(12, 4) == 2 and -1 - R(12, 4) == -4)
# A4
ok("A4.1 point: T=0 with A=B=1", shift_form(1, 1, -2, 4, 5) == (1, -2, 0))
ok("A4.2 empty: T=-9", shift_form(3, 2, -6, 8, 20) == (1, -2, -9))
ok("A4.2 3(x-1)^2+2(y+2)^2+9 expands to the equation", same(gen(3, 2, -6, 8, 20), 3 * (x - 1)**2 + 2 * (y + 2)**2 + 9))
ok("A4.3 T=0, centre (1,-1)", shift_form(1, -1, -2, -2, 0) == (1, -1, 0))
ok("A4.3 (x+y)(x-y-2) = x^2-y^2-2x-2y", same((x + y) * (x - y - 2), gen(1, -1, -2, -2, 0)))
# A5
ok("A5 x^2/8+y^2/4=1 is 2x^2+4y^2=16", prop(2 * x**2 + 4 * y**2 - 16, x**2 / 8 + y**2 / 4 - 1))
ok("A5 a=2sqrt2, c=sqrt(8-4)=2, circle centre (2,0) is the right focus",
   sp.sqrt(8) == 2 * sp.sqrt(2) and sp.sqrt(8 - 4) == 2)
# B1
tt = sp.Symbol("tt")
h, k0, T = shift_form(1, 2, -4, 8, tt)
ok("B1 centre (2,-2), T=12-t", (h, k0) == (2, -2) and sp.simplify(T - (12 - tt)) == 0)
ok("B1 t=0: (x-2)^2/12+(y+2)^2/6=1 expands back", prop(gen(1, 2, -4, 8, 0), (x - 2)**2 / 12 + (y + 2)**2 / 6 - 1))
ok("B1 a=sqrt12=2sqrt3", sp.sqrt(12) == 2 * sp.sqrt(3))
# B2
ok("B2 (x-1)^2=12(y-2) is x^2-2x-12y+25", same((x - 1)**2 - 12 * (y - 2), gen(1, 0, -2, -12, 25)))
ok("B2 directrix distance 3 -> q=6, c=12, focus (1,5)", 2 - (-1) == 3 and 2 * 3 == 6 and 2 + R(12, 4) == 5)
# B3
ok("B3 centre (2,-1), c=5, b^2=25-9=16", (R(-6 + 4, 2) == -1) and (4 - (-1) == 5) and (25 - 9 == 16))
ok("B3 16(y+1)^2-9(x-2)^2-144 = -9x^2+16y^2+36x+32y-164",
   same(16 * (y + 1)**2 - 9 * (x - 2)**2 - 144, gen(-9, 16, 36, 32, -164)))
ok("B3 canonical equals the general form up to factor 144",
   prop(gen(-9, 16, 36, 32, -164), (y + 1)**2 / 9 - (x - 2)**2 / 16 - 1))
# B4
c1 = (x**2 - y**2 - 4).subs({x: x - 3, y: y - 2}, simultaneous=True)
c2 = stretch(c1, R(1, 2))
ok("B4 after the shift: (x-3)^2-(y-2)^2=4", same(c1, (x - 3)**2 - (y - 2)**2 - 4))
ok("B4 after y*1/2: x^2-4y^2-6x+8y+1=0", same(c2, gen(1, -4, -6, 8, 1)))
ok("B4 canonical (x-3)^2/4-(y-1)^2=1", same(c2, 4 * ((x - 3)**2 / 4 - (y - 1)**2 - 1)))
ok("B4 centre (3,1), T=4", shift_form(1, -4, -6, 8, 1) == (3, 1, 4))
# B5
ok("B5 y=2x^2-8x+5 is 2(x-2)^2-3", same(2 * x**2 - 8 * x + 5, 2 * (x - 2)**2 - 3))
ok("B5 (x-2)^2=(1/2)(y+3) is the same curve", same(2 * ((x - 2)**2 - R(1, 2) * (y + 3)), 2 * x**2 - 8 * x + 5 - y))
ok("B5 focus (2,-23/8), directrix y=-25/8", -3 + R(1, 8) == R(-23, 8) and -3 - R(1, 8) == R(-25, 8))
# C1
m = sp.Symbol("m")
ok("C1 (x-1)^2+m(y-2/m)^2 = 1+4/m is x^2+my^2-2x-4y=0 rearranged",
   sp.simplify(((x - 1)**2 + m * (y - 2 / m)**2 - (1 + 4 / m)) - (x**2 + m * y**2 - 2 * x - 4 * y)) == 0)
ok("C1 m=1 circle (x-1)^2+(y-2)^2=5", same((x - 1)**2 + (y - 2)**2 - 5, gen(1, 1, -2, -4, 0)))
ok("C1 m=0 parabola (x-1)^2=4(y+1/4)", same((x - 1)**2 - 4 * (y + R(1, 4)), gen(1, 0, -2, -4, 0)))
ok("C1 m=-4: T=0 and (x-1)^2-4(y+1/2)^2 = x^2-4y^2-2x-4y",
   1 + R(4, -4) == 0 and same((x - 1)**2 - 4 * (y + R(1, 2))**2, gen(1, -4, -2, -4, 0)))
ok("C1 m=-8: T=1/2>0 (x-term positive, horizontal axis)", 1 + R(4, -8) == R(1, 2))
ok("C1 m=-2: T=-1<0, T/m=1/2>0 (y-term positive, vertical axis)", 1 + R(4, -2) == -1 and R(-1, -2) == R(1, 2))
ok("C1 T>0 for m<-4 and T<0 for -4<m<0 (samples)",
   all(1 + R(4, mm) > 0 for mm in (-5, -8, -100)) and all(1 + R(4, mm) < 0 for mm in (R(-7, 2), -2, R(-1, 10))))
# C2
ok("C2 circle (x-3)^2+(y+2)^2=4", same((x - 3)**2 + (y + 2)**2 - 4, x**2 + y**2 - 6 * x + 4 * y + 9))
img2 = stretch((x - 3)**2 + (y + 2)**2 - 4, 2)
ok("C2 image times 4: 4x^2+y^2-24x+8y+36=0", same(4 * img2, gen(4, 1, -24, 8, 36)))
ok("C2 canonical (x-3)^2/4+(y+4)^2/16=1", same(img2, 4 * ((x - 3)**2 / 4 + (y + 4)**2 / 16 - 1)))
ok("C2 a=4, b=2, c=sqrt12=2sqrt3, centre y=2*(-2)=-4",
   sp.sqrt(16 - 4) == 2 * sp.sqrt(3) and 2 * -2 == -4 and 2 * 2 == 4)
# C3
a1, b1 = sp.symbols("a1 b1")
sol = sp.solve([16 * a1 + 4 * b1, 4 * a1 + 2 * b1 + 4], [a1, b1])
ok("C3 a=1, b=-4", sol == {a1: 1, b1: -4})
ok("C3 y=x^2-4x is (x-2)^2=y+4", same(x**2 - 4 * x - y, (x - 2)**2 - (y + 4)))
ok("C3 focus (2,-15/4), directrix y=-17/4", -4 + R(1, 4) == R(-15, 4) and -4 - R(1, 4) == R(-17, 4))

# ---------- Quiz ----------
ok("Q1 (x-1)^2/9+(y+1)^2/3=1 expands back", prop(gen(1, 3, -2, 6, -5), (x - 1)**2 / 9 + (y + 1)**2 / 3 - 1))
ok("Q1 centre (1,-1), T=9", shift_form(1, 3, -2, 6, -5) == (1, -1, 9))
ok("Q2 centre (-3,-2), T=-3", shift_form(1, -3, 6, -12, 0) == (-3, -2, -3))
ok("Q2 (y+2)^2-(x+3)^2/3=1 expands back", prop(gen(1, -3, 6, -12, 0), (y + 2)**2 - (x + 3)**2 / 3 - 1))
ok("Q3 T = 4+9-20 = -7", shift_form(1, 1, -4, 6, 20) == (2, -3, -7) and 16 + 36 - 80 < 0)
ok("Q4 c=4, foci (-2,-1),(6,-1)", sp.sqrt(25 - 9) == 4 and 2 - 4 == -2 and 2 + 4 == 6)
ok("Q5 x^2-y^2/9=1 and asymptote slope 3", same(stretch(x**2 - y**2 - 1, 3), x**2 - y**2 / 9 - 1))
ok("Q6 (y-3)^2=4(x-2) is y^2-6y-4x+17", same((y - 3)**2 - 4 * (x - 2), y**2 - 6 * y - 4 * x + 17))
ok("Q6 focus (3,3), directrix x=1", 2 + R(4, 4) == 3 and 2 - R(4, 4) == 1)

# ---------- Added in review ----------
# Section 6, way A: the locus "distance to F(1,5) = distance to y=-1" (squaring is an equivalence)
ok("sec6 locus (x-1)^2+(y-5)^2=(y+1)^2 is (x-1)^2=12(y-2)",
   same((x - 1)**2 + (y - 5)**2 - (y + 1)**2, (x - 1)**2 - 12 * (y - 2)))
ok("sec6 (y+1)^2-(y-5)^2 = 12y-24", same((y + 1)**2 - (y - 5)**2, 12 * y - 24))
ok("sec6 focus (1,5) and directrix y=-1 read back from c=12", 2 + R(12, 4) == 5 and 2 - R(12, 4) == -1)
# A5: the syllabus system has m^2 on the right
mm = sp.Symbol("mm", real=True)
ok("A5 right side m^2>=0: radius |m|, single point (2,0) only for m=0",
   sp.sqrt(mm**2) == sp.Abs(mm) and sp.solve(mm**2, mm) == [0])
# A6: syllabus appendix 2, example 1 (p.27)
rhs = (x - 2)**2 / 9
ok("A6.1 y^2-1=(x-2)^2/9 is y^2-(x-2)^2/9=1", same(y**2 - 1 - rhs, y**2 - (x - 2)**2 / 9 - 1))
ok("A6.2 y^2+1=(x-2)^2/9 is (x-2)^2/9-y^2=1", same(-(y**2 + 1 - rhs), (x - 2)**2 / 9 - y**2 - 1))
ok("A6.3 y^2=(x-2)^2/9 factors into the two lines y=+-(x-2)/3",
   same(y**2 - rhs, (y - (x - 2) / 3) * (y + (x - 2) / 3)))
ok("A6.3 the lines meet at (2,0)", sp.solve([y - (x - 2) / 3, y + (x - 2) / 3], [x, y]) == {x: 2, y: 0})
ok("A6.4 -y^2+1=(x-2)^2/9 is (x-2)^2/9+y^2=1", same(-(-y**2 + 1 - rhs), (x - 2)**2 / 9 + y**2 - 1))
ok("A6.5 y-1=(x-2)^2/9 is (x-2)^2=9(y-1)", same(9 * (rhs - (y - 1)), (x - 2)**2 - 9 * (y - 1)))
ok("A6.1/2 both hyperbolas minus their constant term reduce to the line pair of A6.3",
   same((y**2 - (x - 2)**2 / 9 - 1) + 1, y**2 - rhs) and same(-((x - 2)**2 / 9 - y**2 - 1) - 1, y**2 - rhs))


# Foci checked from the definitions, independently of the c-formulas
def dist(P, Q):
    return sp.sqrt((P[0] - Q[0])**2 + (P[1] - Q[1])**2)


def on_curve_points(f):
    out = []
    for x0 in [R(i, 7) for i in range(-60, 60)]:
        for r in sp.solve(f.subs(x, x0), y):
            if r.is_real:
                out.append((x0, r))
        if len(out) >= 3:
            break
    return out


def focal_sum(f, F1, F2, total):
    P = on_curve_points(f)
    return bool(P) and all(abs(sp.N(dist(q, F1) + dist(q, F2) - total)) < 1e-12 for q in P)


def focal_diff(f, F1, F2, total):
    P = on_curve_points(f)
    return bool(P) and all(abs(sp.N(abs(dist(q, F1) - dist(q, F2)) - total)) < 1e-12 for q in P)


s5 = sp.sqrt(5)
ok("ex1 foci (2+-sqrt5,-1): distance sum 2a=6", focal_sum(gen(4, 9, -16, 18, -11), (2 + s5, -1), (2 - s5, -1), 6))
ok("ex2 foci (-3+-2sqrt5,1): distance difference 2a=8",
   focal_diff(gen(1, -4, 6, 8, -11), (-3 + 2 * s5, 1), (-3 - 2 * s5, 1), 8))
ok("A1 foci (1,-2+-sqrt5): distance sum 6", focal_sum(gen(9, 4, -18, 16, -11), (1, -2 + s5), (1, -2 - s5), 6))
ok("A2 foci (2,-1+-2sqrt5): distance difference 2a=4",
   focal_diff(gen(-1, 4, 4, 8, -16), (2, -1 + 2 * s5), (2, -1 - 2 * s5), 4))
ok("A5 foci (+-2,0): distance sum 2a=4sqrt2", focal_sum(2 * x**2 + 4 * y**2 - 16, (2, 0), (-2, 0), 4 * sp.sqrt(2)))
ok("B3 foci (2,-6),(2,4): distance difference 2a=6", focal_diff(gen(-9, 16, 36, 32, -164), (2, -6), (2, 4), 6))
ok("C2 foci (3,-4+-2sqrt3): distance sum 2a=8",
   focal_sum(gen(4, 1, -24, 8, 36), (3, -4 + 2 * sp.sqrt(3)), (3, -4 - 2 * sp.sqrt(3)), 8))
ok("ex6 section B numerically: M built from E lies on (x+3/sqrt2)^2+y^2=36, and its image on x^2/36+y^2/16=1",
   all(abs(sp.N(v)) < 1e-12 for th in (R(3, 10), R(11, 10), R(5, 2), 4) for v in (lambda E, F1, F2: (
       lambda M: ((M[0] + 3 / sp.sqrt(2))**2 + M[1]**2 - 36,
                  (M[0] + 3 / sp.sqrt(2))**2 / 36 + (R(2, 3) * M[1])**2 / 16 - 1))(
       (E[0] + (E[0] - F1[0]) / dist(E, F1) * dist(E, F2), E[1] + (E[1] - F1[1]) / dist(E, F1) * dist(E, F2))))(
       (3 * sp.cos(th), sp.sqrt(R(9, 2)) * sp.sin(th)), (-3 / sp.sqrt(2), 0), (3 / sp.sqrt(2), 0))))

print(f"{count} checks passed")
