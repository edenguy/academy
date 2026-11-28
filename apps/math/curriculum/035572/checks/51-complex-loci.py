"""Checks for lesson 51 (51-complex-loci.md). Run: python3 -I 51-complex-loci.py

Every numeric or algebraic answer in the lesson is recomputed here and asserted.
z = x + iy with x, y real symbols. |w|^2 is computed as w * conjugate(w).
"""
import sympy as sp

x, y, t = sp.symbols("x y t", real=True)
I = sp.I
R = sp.Rational
z = x + I * y
count = 0


def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")


def absq(e):
    """|e|^2 as a real polynomial in x, y."""
    return sp.expand(sp.simplify(sp.expand(e * sp.conjugate(e))))


def same(a, b):
    return sp.expand(a - b) == 0


def circle_eq(a, r):
    """(x-p)^2+(y-q)^2 - r^2 for centre a = p+qi."""
    p, q = sp.re(a), sp.im(a)
    return sp.expand((x - p) ** 2 + (y - q) ** 2 - r ** 2)


def bisector_eq(a, b):
    """|z-a|^2 - |z-b|^2 as a polynomial in x, y (x^2, y^2 cancel)."""
    return sp.expand(absq(z - a) - absq(z - b))


def dist(a, b):
    return sp.sqrt(sp.simplify(absq(a - b)))


# ---------- Explanation ----------
# section 2: |z-a|^2 = (x-p)^2 + (y-q)^2
p, q = sp.symbols("p q", real=True)
a = p + I * q
ok("expl |z-a|^2 = (x-p)^2+(y-q)^2", same(absq(z - a), (x - p) ** 2 + (y - q) ** 2))
ok("expl conj z = x - iy", sp.conjugate(z) == x - I * y)
ok("expl (z+zbar)/2 = x", sp.simplify((z + sp.conjugate(z)) / 2 - x) == 0)
ok("expl (z-zbar)/(2i) = y", sp.simplify((z - sp.conjugate(z)) / (2 * I) - y) == 0)
ok("expl z*zbar = x^2+y^2", same(z * sp.conjugate(z), x ** 2 + y ** 2))
# section 3: |zbar - w| = |z - conj(w)|, |iz - c| = |z + ic|, |kz - b| = |k||z - b/k|
w0 = 3 - 4 * I
ok("expl |zbar - w| = |z - conj w| (w=3-4i)", same(absq(sp.conjugate(z) - w0), absq(z - sp.conjugate(w0))))
ok("expl |iz - 3| = |z + 3i|", same(absq(I * z - 3), absq(z + 3 * I)))
ok("expl |2z-b| = 2|z-b/2| (b=6-8i)", same(absq(2 * z - (6 - 8 * I)), 4 * absq(z - (3 - 4 * I))))
# section 4: general bisector 2(b1-a1)x + 2(b2-a2)y = |b|^2 - |a|^2
a1, a2, b1, b2 = sp.symbols("a1 a2 b1 b2", real=True)
A_ = a1 + I * a2
B_ = b1 + I * b2
gen = bisector_eq(A_, B_)
target = -2 * a1 * x - 2 * a2 * y + a1 ** 2 + a2 ** 2 + 2 * b1 * x + 2 * b2 * y - b1 ** 2 - b2 ** 2
ok("expl bisector: x^2,y^2 cancel, linear", same(gen, target) and sp.degree(gen, x) == 1 and sp.degree(gen, y) == 1)
ok("expl bisector passes through midpoint", sp.simplify(gen.subs({x: (a1 + b1) / 2, y: (a2 + b2) / 2})) == 0)
# parametrisation z = (a+b)/2 + t*i*(b-a) lies on the locus
zt = (A_ + B_) / 2 + t * I * (B_ - A_)
ok("expl parametrisation (a+b)/2 + t i (b-a) is on |z-a|=|z-b|", same(absq(zt - A_), absq(zt - B_)))
# dot product of normal (b1-a1,b2-a2) with direction i(b-a) = (-(b2-a2), b1-a1) is 0
ok("expl line direction i(b-a) is perpendicular to b-a",
   sp.expand((b1 - a1) * (-(b2 - a2)) + (b2 - a2) * (b1 - a1)) == 0)

# ---------- Solved examples ----------
# Ex 1(a): |z+2-i|=3
ok("ex1a circle (x+2)^2+(y-1)^2=9", same(absq(z + 2 - I) - 9, circle_eq(-2 + I, 3)))
# Ex 1(b): |2z-6+8i|=10 -> |z-(3-4i)|=5
ok("ex1b |2z-6+8i|=10 <=> |z-(3-4i)|=5", same(absq(2 * z - 6 + 8 * I) - 100, 4 * circle_eq(3 - 4 * I, 5)))
# Ex 1(c): |zbar-1-2i|=4 -> centre 1-2i
ok("ex1c |zbar-1-2i|=4 <=> (x-1)^2+(y+2)^2=16", same(absq(sp.conjugate(z) - 1 - 2 * I) - 16, circle_eq(1 - 2 * I, 4)))
# Ex 2: |z-1|=|z+3i|  -> x+3y+4=0
e2 = bisector_eq(1, -3 * I)
ok("ex2 |z-1|=|z+3i| <=> x+3y+4=0", same(e2, -2 * (x + 3 * y + 4)))
mid2 = (1 - 3 * I) / 2
ok("ex2 midpoint (1/2,-3/2) on line", R(1, 2) + 3 * R(-3, 2) + 4 == 0)
ok("ex2 midpoint equals (1+(-3i))/2", mid2 == R(1, 2) - R(3, 2) * I)
# Ex 3: |z-2|=|z-2i| and |z|=4
e3 = bisector_eq(2, 2 * I)
ok("ex3 bisector of 2 and 2i is y=x", same(e3, -4 * x + 4 * y))
sol3 = sp.solve([y - x, x ** 2 + y ** 2 - 16], [x, y], dict=True)
pts3 = {(s[x], s[y]) for s in sol3}
ok("ex3 solutions +-(2sqrt2)(1+i)", pts3 == {(2 * sp.sqrt(2), 2 * sp.sqrt(2)), (-2 * sp.sqrt(2), -2 * sp.sqrt(2))})
for (px, py) in pts3:
    zz = px + I * py
    ok("ex3 check point on both loci", sp.simplify(absq(zz - 2) - absq(zz - 2 * I)) == 0 and sp.simplify(absq(zz) - 16) == 0)
# Ex 4 (syllabus app. 2 ex. 5): vertex 4-3i, circumcentre O
V = 4 - 3 * I
ok("ex4 |4-3i|=5", sp.sqrt(absq(V)) == 5)
other = -V
ok("ex4 other acute vertex is -4+3i", other == -4 + 3 * I)
e4 = bisector_eq(V, other)
ok("ex4 bisector of diameter: 16x-12y=0", same(e4, -16 * x + 12 * y))
sol4 = sp.solve([4 * x - 3 * y, x ** 2 + y ** 2 - 25], [x, y], dict=True)
pts4 = {(s[x], s[y]) for s in sol4}
ok("ex4 right-angle vertex 3+4i or -3-4i", pts4 == {(3, 4), (-3, -4)})
for C in (3 + 4 * I, -3 - 4 * I):
    d1 = sp.expand(C - V)
    d2 = sp.expand(C - other)
    ok("ex4 isosceles: |CV|=|C(-V)|", sp.simplify(absq(d1) - absq(d2)) == 0)
    ok("ex4 right angle at C (dot product 0)",
       sp.re(d1) * sp.re(d2) + sp.im(d1) * sp.im(d2) == 0)
    ok("ex4 C on circle |z|=5", absq(C) == 25)
# Ex 5 (Bagrut winter 2024 Q3a)
ok("ex5 |10i|=10", sp.Abs(10 * I) == 10)
ok("ex5 |9+12i|=15", sp.sqrt(absq(9 + 12 * I)) == 15)
lhs = absq(6 - sp.conjugate(z) - 8 * I)
ok("ex5 |6-zbar-8i|^2 = (x-6)^2+(y-8)^2", same(lhs, (x - 6) ** 2 + (y - 8) ** 2))
ok("ex5 condition <=> circle centre 6+8i radius 5", same(lhs - 10 - 15, circle_eq(6 + 8 * I, 5)))
ok("ex5 alt: |6-zbar-8i| = |z-(6+8i)|", same(lhs, absq(z - (6 + 8 * I))))
# Ex 6 (Bagrut summer 2025 A Q3a)
e6 = bisector_eq(0, 2 + 2 * I)
ok("ex6 |z|=|z-(2+2i)| <=> x+y=2", same(e6, 4 * (x + y) - 8))
ok("ex6 midpoint 1+i on x+y=2", 1 + 1 == 2)
ok("ex6 roots 2 and 2i lie on locus (remark)",
   all(sp.simplify(absq(r) - absq(r - (2 + 2 * I))) == 0 for r in (2, 2 * I)))
ok("ex6 (z-2)(z-2i) = z^2 - z(2+2i) + 4i", sp.expand((z - 2) * (z - 2 * I) - (z ** 2 - z * (2 + 2 * I) + 4 * I)) == 0)

# ---------- Level A ----------
# A1
ok("A1.1 |z-3+2i|=4", same(absq(z - 3 + 2 * I) - 16, (x - 3) ** 2 + (y + 2) ** 2 - 16))
ok("A1.2 |z+5|=2", same(absq(z + 5) - 4, (x + 5) ** 2 + y ** 2 - 4))
ok("A1.3 |z-7i|=sqrt3", same(absq(z - 7 * I) - 3, x ** 2 + (y - 7) ** 2 - 3))
ok("A1.4 |z|=6", same(absq(z) - 36, x ** 2 + y ** 2 - 36))
# A2
r2 = sp.sqrt(absq(5 + 3 * I - (2 - I)))
ok("A2.1 radius |(5+3i)-(2-i)|=|3+4i|=5", r2 == 5)
ok("A2.1 eq (x-2)^2+(y+1)^2=25", same(circle_eq(2 - I, 5), (x - 2) ** 2 + (y + 1) ** 2 - 25))
c2 = (1 + I + 5 + 7 * I) / 2
ok("A2.2 centre 3+4i", c2 == 3 + 4 * I)
ok("A2.2 radius^2 = 13", absq(5 + 7 * I - c2) == 13 and absq(1 + I - c2) == 13)
# A3
ok("A3.1 |z-1|=|z-5| <=> x=3", same(bisector_eq(1, 5), 8 * x - 24))
ok("A3.2 |z|=|z-4i| <=> y=2", same(bisector_eq(0, 4 * I), 8 * y - 16))
ok("A3.3 |z-2|=|z+2| <=> x=0", same(bisector_eq(2, -2), -8 * x))
# A4
cen = 1 + 2 * I
d = {name: sp.sqrt(absq(pt - cen)) for name, pt in
     (("4+6i", 4 + 6 * I), ("5i", 5 * I), ("1-3i", 1 - 3 * I), ("6+i", 6 + I))}
ok("A4 4+6i on circle", d["4+6i"] == 5)
ok("A4 1-3i on circle", d["1-3i"] == 5)
ok("A4 5i inside (sqrt10<5)", d["5i"] == sp.sqrt(10) and sp.sqrt(10) < 5)
ok("A4 6+i outside (sqrt26>5)", d["6+i"] == sp.sqrt(26) and sp.sqrt(26) > 5)
# A5
ok("A5.1 |z-i|=|z+i| <=> y=0", same(bisector_eq(I, -I), -4 * y))
ok("A5.2 |z-3|=|zbar-3| holds for all z", same(absq(z - 3), absq(sp.conjugate(z) - 3)))
ok("A5.3 |z|=-2 impossible", all(sp.Abs(v) >= 0 for v in (1, -3, 2 * I)) and -2 < 0)
ok("A5.4 |z-1-i|=0 <=> (x-1)^2+(y-1)^2=0 <=> point (1,1)",
   sp.solve([x - 1, y - 1], [x, y]) == {x: 1, y: 1} and same(absq(z - 1 - I), (x - 1) ** 2 + (y - 1) ** 2))

# ---------- Level B ----------
# B1
ok("B1.1 |2z-6+8i|=14 -> |z-(3-4i)|=7", same(absq(2 * z - 6 + 8 * I) - 196, 4 * circle_eq(3 - 4 * I, 7)))
ok("B1.2 |iz-3|=6 -> |z+3i|=6", same(absq(I * z - 3) - 36, circle_eq(-3 * I, 6)))
ok("B1.3 |zbar+2-5i|=3 -> centre -2-5i", same(absq(sp.conjugate(z) + 2 - 5 * I) - 9, circle_eq(-2 - 5 * I, 3)))
# B2
e_b2 = bisector_eq(2 + I, 4 + 5 * I)
ok("B2 bisector x+2y=9", same(e_b2, 4 * (x + 2 * y - 9)))
ok("B2 midpoint 3+3i on line", 3 + 2 * 3 == 9)
ok("B2 line slope -1/2, segment slope 2, product -1", R(-1, 2) * ((5 - 1) / R(4 - 2)) == -1)
# B3
sol_b3 = sp.solve([x ** 2 + y ** 2 - 25, (x - 6) ** 2 + y ** 2 - 25], [x, y], dict=True)
ok("B3 intersection 3+-4i", {(s[x], s[y]) for s in sol_b3} == {(3, 4), (3, -4)})
ok("B3 bisector of 0 and 6 is x=3", same(bisector_eq(0, 6), 12 * x - 36))
# B4
a4, R4, w4 = 1 + I, 2, 5 + 4 * I
ok("B4 |a-w|=5", sp.sqrt(absq(a4 - w4)) == 5)
P = a4 + R4 * (w4 - a4) / 5
Qp = a4 - R4 * (w4 - a4) / 5
ok("B4 nearest point 13/5+11/5 i", sp.expand(P) == R(13, 5) + R(11, 5) * I)
ok("B4 farthest point -3/5-1/5 i", sp.expand(Qp) == R(-3, 5) - R(1, 5) * I)
ok("B4 P and Q on the circle", absq(P - a4) == 4 and absq(Qp - a4) == 4)
ok("B4 min distance 3", sp.sqrt(absq(w4 - P)) == 3)
ok("B4 max distance 7", sp.sqrt(absq(w4 - Qp)) == 7)
# B5
ok("B5 |2z-10|=4 <=> |z-5|=2", same(absq(2 * z - 10) - 16, 4 * circle_eq(5, 2)))
w_ = 2 * z - 10  # w = 2z - 10 recovers z = (w+10)/2
ok("B5 z=(w+10)/2 gives w=2z-10", sp.simplify((w_ + 10) / 2 - z) == 0)

# ---------- Level C ----------
# C1
e_c1 = bisector_eq(1 + 3 * I, 5 + I)
ok("C1 bisector 8x-4y=16 i.e. y=2x-4", same(e_c1, 8 * x - 4 * y - 16))
sol_c1 = sp.solve([y - 2 * x + 4, x ** 2 + y ** 2 - 4], [x, y], dict=True)
ok("C1 solutions 2 and 6/5-8/5 i", {(s[x], s[y]) for s in sol_c1} == {(2, 0), (R(6, 5), R(-8, 5))})
for zz in (2, R(6, 5) - R(8, 5) * I):
    ok("C1 point on both loci",
       sp.simplify(absq(zz - (1 + 3 * I)) - absq(zz - (5 + I))) == 0 and sp.simplify(absq(zz) - 4) == 0)
# C2
e_c2a = bisector_eq(0, 4)
e_c2b = bisector_eq(0, 2 + 2 * I)
ok("C2 bisector of 0,4 is x=2", same(e_c2a, 8 * x - 16))
ok("C2 bisector of 0,2+2i is x+y=2", same(e_c2b, 4 * (x + y) - 8))
sol_c2 = sp.solve([x - 2, x + y - 2], [x, y], dict=True)
ok("C2 circumcentre 2", sol_c2 == [{x: 2, y: 0}])
ok("C2 |2-0|=|2-4|=|2-(2+2i)|=2",
   absq(2) == 4 and absq(2 - 4) == 4 and absq(2 - (2 + 2 * I)) == 4)
ok("C2 right angle at 2+2i", sp.re(-2 - 2 * I) * sp.re(2 - 2 * I) + sp.im(-2 - 2 * I) * sp.im(2 - 2 * I) == 0)
# C3
ok("C3.1 w=iz: |z-(2+i)|=3 <=> |w-(-1+2i)|=3", sp.expand(I * (2 + I)) == -1 + 2 * I and
   same(absq(z - 2 - I), absq(I * z - (-1 + 2 * I))))
ok("C3.2 w=2z+1: |z-(2+i)|=3 <=> |w-(5+2i)|=6", sp.expand(2 * (2 + I) + 1) == 5 + 2 * I and
   same(4 * absq(z - 2 - I), absq(2 * z + 1 - (5 + 2 * I))))

# ---------- Quiz ----------
ok("Q2 |z+1-2i|=3 centre -1+2i", same(absq(z + 1 - 2 * I), absq(z - (-1 + 2 * I))))
ok("Q3 |z|=|z-6| <=> x=3", same(bisector_eq(0, 6), 12 * x - 36))
ok("Q5 |z-1|=|z+1| <=> x=0", same(bisector_eq(1, -1), -4 * x))
# Q6: |z-1|+|z+1|=4 is an ellipse: 2a=4 > distance between foci 2
ok("Q6 sum of distances 4 > focal distance 2", 4 > abs(1 - (-1)))
# Quiz: |z-a|=R with R=0 is a point; a=1+i, check the point (1,1) only
ok("Q4 square of non-negative sides keeps equivalence",
   all((u ** 2 == v ** 2) == (u == v) for u in (0, 1, 2, 5) for v in (0, 1, 2, 5)))

# ---------- Added in review ----------
k = sp.symbols("k", real=True, nonzero=True)
ok("expl |kz|^2 = k^2 |z|^2 for real k", same(absq(k * z), k ** 2 * absq(z)))
u1, u2, v1, v2 = sp.symbols("u1 u2 v1 v2", real=True)
ok("expl |uv|^2 = |u|^2 |v|^2 (used in the parametric proof)",
   same(absq((u1 + I * u2) * (v1 + I * v2)), (u1 ** 2 + u2 ** 2) * (v1 ** 2 + v2 ** 2)))
ok("expl z-a = (b-a)(1/2+ti), z-b = (b-a)(-1/2+ti)",
   sp.expand(zt - A_ - (B_ - A_) * (R(1, 2) + t * I)) == 0 and sp.expand(zt - B_ - (B_ - A_) * (-R(1, 2) + t * I)) == 0)
ok("expl a=0: |z|=|z-b| <=> b1 x + b2 y = |b|^2/2",
   same(bisector_eq(0, B_), 2 * (b1 * x + b2 * y - (b1 ** 2 + b2 ** 2) / 2)))
ok("expl sec 6: |z-2i| = y+2 <=> x^2 = 8y (and then y+2 > 0)", same(absq(z - 2 * I) - (y + 2) ** 2, x ** 2 - 8 * y))
ok("ex2 normal (1,3) parallel to segment (-1,-3)", 1 * (-3) - 3 * (-1) == 0)
ok("ex4 legs 1-7i and -7-i, length sqrt50",
   sp.expand(V - (3 + 4 * I)) == 1 - 7 * I and sp.expand(other - (3 + 4 * I)) == -7 - I and absq(1 - 7 * I) == 50)
ok("ex6 slope of segment 1, slope of line -1", R(2, 2) * (-1) == -1)
zc1 = R(6, 5) - R(8, 5) * I
ok("C1 differences 1/5-23/5 i and -19/5-13/5 i, |.|^2 = 530/25",
   sp.expand(zc1 - (1 + 3 * I)) == R(1, 5) - R(23, 5) * I and sp.expand(zc1 - (5 + I)) == -R(19, 5) - R(13, 5) * I
   and absq(zc1 - (1 + 3 * I)) == R(530, 25) and absq(2 - (1 + 3 * I)) == 10)
ok("C1 quadratic 5x^2-16x+12", same(x ** 2 + (2 * x - 4) ** 2 - 4, 5 * x ** 2 - 16 * x + 12))
ok("C2 isosceles: both legs sqrt8", absq(-2 - 2 * I) == 8 and absq(2 - 2 * I) == 8)
ok("B4 w-z vectors 12/5+9/5 i and 28/5+21/5 i",
   sp.expand(w4 - P) == R(12, 5) + R(9, 5) * I and sp.expand(w4 - Qp) == R(28, 5) + R(21, 5) * I)
ok("B5 centre 5 is midpoint of 0 and 10, radius halves", (0 + 10) / 2 == 5 and R(4, 2) == 2)

print(f"\n{count} checks passed")
