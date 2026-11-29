"""Checks for lesson 26 (hyperbola: positions and loci). Run: python3 -I checks/26-hyperbola-positions-loci.py"""
from sympy import *

count = 0
def ok(label, cond):
    global count
    assert cond, "FAILED: " + label
    count += 1

x, y, m, k, a, b, t, r = symbols('x y m k a b t r', real=True)

def H(a2, b2):           # b2*x^2 - a2*y^2 - a2*b2 = 0
    return b2*x**2 - a2*y**2 - a2*b2

def real_pts(eqs):
    sols = solve(eqs, [x, y], dict=True)
    pts = set()
    for s in sols:
        if s[x].is_real and s[y].is_real:
            pts.add((simplify(s[x]), simplify(s[y])))
    return pts

def line_count(a2, b2, mm, kk):
    return len(real_pts([H(a2, b2), y - mm*x - kk]))

def vline_count(a2, b2, x0):
    return len(real_pts([H(a2, b2), x - x0]))

# ---------- section 1: substitution, discriminant ----------
quad = expand(b**2*x**2 - a**2*(m*x + k)**2 - a**2*b**2)
ok("quadratic form", simplify(quad - ((b**2 - a**2*m**2)*x**2 - 2*a**2*m*k*x - a**2*(k**2 + b**2))) == 0)
A_, B_, C_ = b**2 - a**2*m**2, -2*a**2*m*k, -a**2*(k**2 + b**2)
ok("discriminant/4 = a^2 b^2 (k^2+b^2-a^2 m^2)",
   simplify((B_**2 - 4*A_*C_)/4 - a**2*b**2*(k**2 + b**2 - a**2*m**2)) == 0)

# parallel to asymptote, b^2 = a^2 m^2 : single root x = -(k^2+b^2)/(2mk)
am = symbols('am', positive=True)
bm = symbols('bm', positive=True)
mm_ = bm/am
lin = (b**2 - a**2*m**2).subs({m: mm_, a: am, b: bm})
ok("b^2-a^2m^2 = 0 for m=b/a", simplify(lin) == 0)

# ---------- example 1: H1 = x^2/9 - y^2/16 = 1 ----------
a2, b2 = 9, 16
ok("E1 (i) y=x+1 two points", line_count(a2, b2, 1, 1) == 2)
ok("E1 (i) a^2m^2-b^2 = -7", a2*1 - b2 == -7)
ok("E1 (ii) y=2x+4 none", line_count(a2, b2, 2, 4) == 0 and 4**2 < a2*4 - b2)
ok("E1 a^2m^2-b^2=20 for m=2", a2*4 - b2 == 20)
ok("E1 (iii) y=2x+2sqrt5 tangent, one point", line_count(a2, b2, 2, 2*sqrt(5)) == 1 and (2*sqrt(5))**2 == 20)
pt = list(real_pts([H(a2, b2), y - 2*x - 2*sqrt(5)]))[0]
ok("E1 tangent point x=-9sqrt5/5", simplify(pt[0] + 9*sqrt(5)/5) == 0)
ok("E1 tangent point y=-8sqrt5/5", simplify(pt[1] + 8*sqrt(5)/5) == 0)
ok("E1 point on H1", simplify(pt[0]**2/9 - pt[1]**2/16 - 1) == 0)
ok("E1 (iv) y=4/3x+1 one point", line_count(a2, b2, Rational(4, 3), 1) == 1)
p4 = list(real_pts([H(a2, b2), y - Rational(4, 3)*x - 1]))[0]
ok("E1 (iv) x=-51/8", p4[0] == Rational(-51, 8))
ok("E1 (iv) y=-17/2+... y=4/3*(-51/8)+1 = -15/2", p4[1] == Rational(-15, 2))
ok("E1 (iv) formula x=-(k^2+b^2)/(2mk)", -Rational(1 + 16)/(2*Rational(4, 3)*1) == Rational(-51, 8))
ok("E1 (v) asymptote y=4/3x none", line_count(a2, b2, Rational(4, 3), 0) == 0)
ok("E1 (vi) x=5 two points", vline_count(a2, b2, 5) == 2)
ok("E1 x=5 points y=+-16/3", real_pts([H(a2, b2), x - 5]) == {(5, Rational(16, 3)), (5, Rational(-16, 3))})
ok("E1 x=3 one point", vline_count(a2, b2, 3) == 1)
ok("E1 x=2 none", vline_count(a2, b2, 2) == 0)

# ---------- example 2: tangent at a point, H1 ----------
ok("E2 (5,16/3) on H1", Rational(25, 9) - Rational(256, 9)/16 == 1)
tang = Rational(5, 9)*x - Rational(16, 3)*y/16 - 1
ok("E2 tangent 5x-3y=9", simplify(tang*9 - (5*x - 3*y - 9)) == 0)
ok("E2 tangent one common point", line_count(a2, b2, Rational(5, 3), -3) == 1 and real_pts([H(a2, b2), y - Rational(5, 3)*x + 3]) == {(5, Rational(16, 3))})
ok("E2 k^2 = a^2m^2-b^2", (-3)**2 == a2*Rational(25, 9) - b2)
# proof of tangent formula, general point: y0 != 0
x0, y0 = symbols('x0 y0', real=True)
mm0 = b**2*x0/(a**2*y0)
kk0 = -b**2/y0
cons = x0**2 - a**2*(1 + y0**2/b**2)       # = 0 on the hyperbola
expr = kk0**2 - (a**2*mm0**2 - b**2)
ok("tangent formula: k^2-(a^2m^2-b^2) = 0 on H",
   simplify(expr.subs(x0, sqrt(a**2*(1 + y0**2/b**2)))) == 0)
ok("tangent formula: point on line", simplify((y0 - mm0*x0 - kk0)*y0*a**2 - (a**2*y0**2 - b**2*x0**2 + a**2*b**2)) == 0)
# vertex tangents
ok("E2 vertex tangent x=3", vline_count(a2, b2, 3) == 1)

# ---------- example 3: tangents from P(6,7) to H1 ----------
x1, y1 = 6, 7
ok("E3 P outside: 36/9-49/16 < 1", Rational(x1**2, 9) - Rational(y1**2, 16) < 1)
quadm = (x1**2 - a2)*m**2 - 2*x1*y1*m + y1**2 + b2
ok("E3 quadratic 27m^2-84m+65=0", expand(quadm - (27*m**2 - 84*m + 65)) == 0)
ok("E3 slopes 5/3, 13/9", set(solve(27*m**2 - 84*m + 65, m)) == {Rational(5, 3), Rational(13, 9)})
ok("E3 tangent 1: y=5/3x-3", 7 - Rational(5, 3)*6 == -3 and line_count(a2, b2, Rational(5, 3), -3) == 1)
ok("E3 tangent 2: y=13/9x-5/3", 7 - Rational(13, 9)*6 == Rational(-5, 3) and line_count(a2, b2, Rational(13, 9), Rational(-5, 3)) == 1)
p2 = list(real_pts([H(a2, b2), y - Rational(13, 9)*x + Rational(5, 3)]))[0]
ok("E3 tangent 2 touches at (9*13/(5)... computed)", simplify(p2[0]**2/9 - p2[1]**2/16 - 1) == 0)
ok("E3 x=6 not tangent, two points", vline_count(a2, b2, 6) == 2)
# tangency with k via equal-root check: k^2 = a^2 m^2 - b^2
for mm, kk in [(Rational(5, 3), -3), (Rational(13, 9), Rational(-5, 3))]:
    ok("E3 k^2 = a^2m^2-b^2 for m=%s" % mm, kk**2 == a2*mm**2 - b2)
# P(3,4) on asymptote: spurious slope 4/3
q = (3**2 - a2)*m**2 - 2*3*4*m + 4**2 + b2
ok("E3 remark P(3,4): -24m+32 = 0", expand(q - (-24*m + 32)) == 0)
ok("E3 remark m=4/3 line y=4/3x is the asymptote, no points", line_count(a2, b2, Rational(4, 3), 0) == 0)
ok("E3 remark x=3 tangent at vertex", vline_count(a2, b2, 3) == 1)

ok("E3 tangent 2 touches at (39/5,48/5)", real_pts([H(a2, b2), y - Rational(13, 9)*x + Rational(5, 3)]) == {(Rational(39, 5), Rational(48, 5))})
ok("E3 tangent 1 touches at (5,16/3)", real_pts([H(a2, b2), y - Rational(5, 3)*x + 3]) == {(5, Rational(16, 3))})
ok("E6 P(-5,16/3): PO1=16/3, R=13/3, PO2=34/3=R+7", Rational(16, 3) - 1 == Rational(13, 3) and sqrt(100 + Rational(256, 9)) == Rational(34, 3) and Rational(34, 3) == Rational(13, 3) + 7)

q0 = (0 - a2)*m**2 - 0 + 0 + b2
ok("E3 remark origin: -9m^2+16=0, m=+-4/3 only (asymptotes) -> no tangent", set(solve(q0, m)) == {Rational(4, 3), -Rational(4, 3)} and line_count(a2, b2, Rational(4, 3), 0) == 0 and line_count(a2, b2, -Rational(4, 3), 0) == 0 and vline_count(a2, b2, 0) == 0)

# ---------- example 4: circle (x-5)^2+y^2=r^2 vs H1 ----------
def circ_count(a2_, b2_, cx, cy, rr):
    return len(real_pts([H(a2_, b2_), (x - cx)**2 + (y - cy)**2 - rr**2]))
ok("E4 algebra: 25x^2-90x+81=9r^2", expand(((x - 5)**2 + 16*x**2/9 - 16 - r**2)*9 - (25*x**2 - 90*x + 81 - 9*r**2)) == 0)
ok("E4 (5x-9)^2 = 25x^2-90x+81", expand((5*x - 9)**2 - (25*x**2 - 90*x + 81)) == 0)
for rr, want in [(1, 0), (2, 1), (3, 2), (5, 2), (8, 3), (9, 4), (12, 4), (Rational(3, 2), 0), (Rational(15, 2), 2), (Rational(17, 2), 4)]:
    ok("E4 r=%s -> %d points" % (rr, want), circ_count(9, 16, 5, 0, rr) == want)
ok("E4 r=2 point (3,0)", real_pts([H(9, 16), (x - 5)**2 + y**2 - 4]) == {(3, 0)})
pts8 = real_pts([H(9, 16), (x - 5)**2 + y**2 - 64])
ok("E4 r=8: x values -3, 33/5", {p[0] for p in pts8} == {-3, Rational(33, 5)} and len(pts8) == 3)
ok("E4 r=5 x = 24/5", {p[0] for p in real_pts([H(9, 16), (x - 5)**2 + y**2 - 25])} == {Rational(24, 5)})
ok("E4 x=(9+3r)/5 >=3 iff r>=2", all(((9 + 3*rr)/5 >= 3) == (rr >= 2) for rr in [1, 2, 3, 7]))
ok("E4 x=(9-3r)/5 <= -3 iff r>=8", all(((9 - 3*rr)/5 <= -3) == (rr >= 8) for rr in [1, 7, 8, 9]))
ok("E4 c-a=2, c+a=8", 5 - 3 == 2 and 5 + 3 == 8)
# circle at origin x^2+y^2=r^2 vs H1
for rr, want in [(2, 0), (3, 2), (4, 4), (10, 4), (Rational(5, 2), 0)]:
    ok("E4' origin r=%s -> %d" % (rr, want), circ_count(9, 16, 0, 0, rr) == want)
ok("E4' x^2>=9 iff r>=3", all((Rational(9)*(rr**2 + 16)/25 >= 9) == (rr >= 3) for rr in [1, 2, 3, 4]))

# ---------- example 5: locus, product of slopes = 16/9, A(-3,0), B(3,0) ----------
ok("E5 y^2/(x^2-9)=16/9 <=> 16x^2-9y^2=144 (x!=+-3)", expand(9*y**2 - 16*(x**2 - 9) + (16*x**2 - 9*y**2 - 144)) == 0)
xs, ys = symbols('xs ys', real=True)
for (px, py) in [(5, Rational(16, 3)), (-5, Rational(16, 3)), (6, 4*sqrt(3)), (Rational(9, 2), 4*sqrt(Rational(5, 4)))]:
    ok("E5 point %s on H" % ((px, py),), simplify(16*px**2 - 9*py**2 - 144) == 0)
    ok("E5 product of slopes 16/9 at %s" % ((px, py),), simplify((py/(px + 3))*(py/(px - 3)) - Rational(16, 9)) == 0)
ok("E5 equivalence y^2 = 16/9 (x^2-9)", simplify(expand(16*x**2 - 9*y**2 - 144) + 9*(y**2 - Rational(16, 9)*(x**2 - 9))) == 0)

# ---------- example 6: tangent circles, C1: (x+5)^2+y^2=1, C2: (x-5)^2+y^2=49 ----------
ok("E6 d=10 > 1+7 = 8", 10 > 8)
ok("E6 PO2-PO1 = 6 => a=3, c=5, b=4", 5**2 - 3**2 == 4**2 and 2*3 == 7 - 1)
vtx = (-3, 0)
ok("E6 vertex (-3,0): PO1=2, R=1 >= 1", abs(vtx[0] + 5) == 2 and abs(vtx[0] + 5) - 1 == 1)
# numeric instances of left branch points
for (px, py) in [(-5, Rational(16, 3)), (-3 - 1, 4*sqrt(Rational(7, 9))*1), (-6, 4*sqrt(3))]:
    ok("E6 point %s on left branch" % ((px, py),), simplify(16*px**2 - 9*py**2 - 144) == 0 and px <= -3)
    O1 = (-5, 0); O2 = (5, 0)
    d1 = sqrt((px + 5)**2 + py**2); d2 = sqrt((px - 5)**2 + py**2)
    ok("E6 PO2 - PO1 = 6 at %s" % ((px, py),), simplify(d2 - d1 - 6) == 0)
    R = d1 - 1
    ok("E6 R >= 1 and tangent to C2 externally at %s" % ((px, py),), simplify(R) >= 1 and simplify(d2 - (R + 7)) == 0)
# right branch point does not work (would give PO1 - PO2 = 6)
ok("E6 right branch point (5,16/3): PO1-PO2=6", simplify(sqrt((5 + 5)**2 + Rational(256, 9)) - sqrt(Rational(256, 9)) - 6) == 0)
# squaring route: |PO2|-|PO1|=6 equivalent to 16x^2-9y^2=144 with x<=-3
sq = expand(((x - 5)**2 + y**2) - ((x + 5)**2 + y**2))
ok("E6 PO2^2-PO1^2 = -20x", sq == -20*x)
ok("E6 PO1 = (-10x/3 - 6)/2 = -5x/3 - 3 ; at x=-3 gives 2", (-Rational(5, 3)*(-3) - 3) == 2)
ok("E6 PO1^2 = (5x/3+3)^2 gives 16x^2-9y^2=144", simplify(expand((Rational(5, 3)*x + 3)**2 - ((x + 5)**2 + y**2)) - (Rational(16, 9)*x**2 - y**2 - 16)) == 0)

# ================= exercises =================
# H2: 9x^2 - 4y^2 = 36  <=> x^2/4 - y^2/9 = 1 (a=2,b=3)
# A1
ok("A1 y=x+1 two points", line_count(4, 9, 1, 1) == 2 and 4*1 - 9 == -5)
ok("A1 y=2x+1 none", line_count(4, 9, 2, 1) == 0 and 1 < 4*4 - 9)
ok("A1 y=2x+sqrt7 tangent", line_count(4, 9, 2, sqrt(7)) == 1 and 7 == 4*4 - 9)
ok("A1 y=3/2x+2 one point (parallel to asymptote)", line_count(4, 9, Rational(3, 2), 2) == 1)
ok("A1 y=3/2x none", line_count(4, 9, Rational(3, 2), 0) == 0)
ok("A1 y=-3/2x+1 one point", line_count(4, 9, -Rational(3, 2), 1) == 1)
# A2: tangent to H3 x^2/16 - y^2/9 = 1 at (5, 9/4)
ok("A2 (5,9/4) on H3", Rational(25, 16) - Rational(81, 16)/9 == 1)
ok("A2 tangent 5x-4y=16", simplify((5*x/16 - Rational(9, 4)*y/9 - 1)*16 - (5*x - 4*y - 16)) == 0)
ok("A2 one common point", line_count(16, 9, Rational(5, 4), -4) == 1 and (-4)**2 == 16*Rational(25, 16) - 9)
ok("A2 other: (4,0) tangent x=4", vline_count(16, 9, 4) == 1)
ok("A2 point (-5,-9/4) tangent -5x+4y=16? -> 5x-4y=-16", line_count(16, 9, Rational(5, 4), 4) == 1)
# A3 vertical lines x=k on H3: two if |k|>4, one if |k|=4, none if |k|<4
for kk, want in [(5, 2), (-6, 2), (4, 1), (-4, 1), (3, 0), (0, 0)]:
    ok("A3 x=%s -> %d" % (kk, want), vline_count(16, 9, kk) == want)
# A4 circle at origin vs H3
for rr, want in [(3, 0), (4, 2), (5, 4), (Rational(7, 2), 0)]:
    ok("A4 r=%s -> %d" % (rr, want), circ_count(16, 9, 0, 0, rr) == want)
ok("A4 x^2 = 16(r^2+9)/25 >= 16 iff r>=4", all((Rational(16)*(rr**2 + 9)/25 >= 16) == (rr >= 4) for rr in [1, 3, 4, 5]))
ok("A4 r=5: x^2=16*34/25 -> check sample", len(real_pts([H(16, 9), x**2 + y**2 - 25])) == 4)
ok("A4 r=5 x=+-4*sqrt(34)/5", {simplify(p[0]**2) for p in real_pts([H(16, 9), x**2 + y**2 - 25])} == {Rational(16*34, 25)})
# A5 y=3/4x+k one point k!=0 ; tangent? never
for kk in [1, -2, 5]:
    ok("A5 k=%s one point, x=-(k^2+9)/(2*3/4*k)" % kk,
       line_count(16, 9, Rational(3, 4), kk) == 1 and list(real_pts([H(16, 9), y - Rational(3, 4)*x - kk]))[0][0] == -Rational(kk**2 + 9)/(2*Rational(3, 4)*kk))
ok("A5 k=0 none", line_count(16, 9, Rational(3, 4), 0) == 0)

# B1: line y=mx+1 vs H3 (a^2=16,b^2=9)
ok("B1 tangent m^2=10/16", 1 == 16*Rational(10, 16) - 9)
for mm, want in [(0, 2), (Rational(1, 2), 2), (Rational(3, 4), 1), (-Rational(3, 4), 1), (Rational(79, 100), 0 if (16*Rational(79, 100)**2 - 9) > 1 else 2), (1, 0), (sqrt(10)/4, 1), (-sqrt(10)/4, 1), (Rational(7, 10), 2)]:
    ok("B1 m=%s -> %d" % (mm, want), line_count(16, 9, mm, 1) == want)
ok("B1 sqrt10/4 > 3/4", sqrt(10)/4 > Rational(3, 4))
ok("B1 0.79^2*16-9 = 0.9856 < 1 so m=0.79 -> two", 16*Rational(79, 100)**2 - 9 < 1)
# B2: tangents from P(0,4) to H3, then from P(8,6)
q2 = (0 - 16)*m**2 - 0 + 16 + 9
ok("B2 -16m^2+25=0", expand(q2 - (-16*m**2 + 25)) == 0)
ok("B2 m=+-5/4", set(solve(q2, m)) == {Rational(5, 4), -Rational(5, 4)})
for mm in [Rational(5, 4), -Rational(5, 4)]:
    ok("B2 y=%sx+4 tangent" % mm, line_count(16, 9, mm, 4) == 1)
ok("B2 P(0,4) outside: 0-16/9 < 1", 0 - Rational(16, 9) < 1)
ok("B2 x=0 not a tangent (|0|<4, none)", vline_count(16, 9, 0) == 0)
q3 = (64 - 16)*m**2 - 2*8*6*m + 36 + 9
ok("B2b 48m^2-96m+45=0", expand(q3 - (48*m**2 - 96*m + 45)) == 0)
ok("B2b roots 5/4, 3/4", set(solve(q3, m)) == {Rational(5, 4), Rational(3, 4)})
ok("B2b P(8,6) on asymptote y=3/4x", 6 == Rational(3, 4)*8)
ok("B2b m=5/4: y=5/4x-4 tangent", 6 - Rational(5, 4)*8 == -4 and line_count(16, 9, Rational(5, 4), -4) == 1)
ok("B2b m=3/4: line y=3/4x is asymptote, none", 6 - Rational(3, 4)*8 == 0 and line_count(16, 9, Rational(3, 4), 0) == 0)
ok("B2b x=8: two points, no tangent", vline_count(16, 9, 8) == 2)
# B3: circle (x-3)^2+y^2=r^2 vs H3
ok("B3 algebra 25x^2/16-6x = r^2", expand((x - 3)**2 + 9*x**2/16 - 9 - r**2 - (25*x**2/16 - 6*x - r**2)) == 0)
for rr, want in [(Rational(1, 2), 0), (1, 1), (2, 2), (6, 2), (7, 3), (8, 4), (10, 4)]:
    ok("B3 r=%s -> %d" % (rr, want), circ_count(16, 9, 3, 0, rr) == want)
ok("B3 distances from (3,0) to vertices: 1 and 7", abs(4 - 3) == 1 and abs(-4 - 3) == 7)
ok("B3 r=1 point (4,0); r=7 includes (-4,0)", real_pts([H(16, 9), (x - 3)**2 + y**2 - 1]) == {(4, 0)} and (-4, 0) in real_pts([H(16, 9), (x - 3)**2 + y**2 - 49]))
ok("B3 x=4: 25-24=1=r^2; x=-4: 25+24=49", 25*16/16 - 6*4 == 1 and 25*16/16 + 24 == 49)
# B4: midpoint of OP, P on H3
X, Y = symbols('X Y', real=True)
ok("B4 image X^2/4 - 4Y^2/9 = 1", simplify(((2*X)**2/16 - (2*Y)**2/9 - 1) - (X**2/4 - 4*Y**2/9 - 1)) == 0)
ok("B4 a=2, b=3/2, c=5/2", sqrt(4 + Rational(9, 4)) == Rational(5, 2))
ok("B4 foci of image are midpoints of OF: (+-5/2,0)", Rational(5, 2) == 5/Integer(2))
ok("B4 numeric: P(5,9/4) midpoint (5/2, 9/8) on image", Rational(25, 4)/4 - 4*Rational(81, 64)/9 == 1)
# B5: product of distances to y=x and y=-x equals 2
for (px, py) in [(2, 0), (0, 2), (3, sqrt(5)), (sqrt(5), 3), (-2, 0), (0, -2)]:
    d1 = abs(px - py)/sqrt(2); d2 = abs(px + py)/sqrt(2)
    ok("B5 point %s product 2" % ((px, py),), simplify(d1*d2 - 2) == 0)
ok("B5 not on locus: (1,1)", abs(1 - 1)*abs(1 + 1)/2 != 2)
ok("B5 (0,0) not on locus", 0 != 2)

# C1: product of distances from foci to a tangent is b^2
mq = symbols('mq', real=True)
kq = symbols('kq', real=True)
cq = sqrt(a**2 + b**2)
dprod = (m*cq + k)*(-m*cq + k)       # signed product |mc+k||-mc+k|/(m^2+1) up to sign
ok("C1 (k^2 - m^2 c^2) on tangent line = -b^2(1+m^2)",
   simplify((k**2 - m**2*(a**2 + b**2)).subs(k**2, a**2*m**2 - b**2) + b**2*(1 + m**2)) == 0)
# numeric: H3, tangents y=+-5/4 x+-... , c=5
for (mm, kk) in [(Rational(5, 4), 4), (Rational(5, 4), -4), (Rational(5, 4), 4), (2, sqrt(16*4 - 9)), (1, sqrt(7))]:
    f1 = abs(mm*5 + kk)/sqrt(mm**2 + 1)
    f2 = abs(-mm*5 + kk)/sqrt(mm**2 + 1)
    ok("C1 numeric m=%s k=%s: product = 9" % (mm, kk), simplify(f1*f2 - 9) == 0 and line_count(16, 9, mm, kk) == 1)
# C2: centres of circles through A(5,0) tangent to C: (x+5)^2+y^2=36
ok("C2 A outside C: d=10>6", 10 > 6)
# right branch points: external tangency; left branch: containing C
for (px, py) in [(5, Rational(16, 3)), (6, 4*sqrt(3)), (3, 0)]:
    R = sqrt((px - 5)**2 + py**2)
    PO = sqrt((px + 5)**2 + py**2)
    ok("C2 right branch %s: PO = R+6 (external)" % ((px, py),), simplify(PO - R - 6) == 0 and R > 0)
for (px, py) in [(-5, Rational(16, 3)), (-6, 4*sqrt(3)), (-3, 0)]:
    R = sqrt((px - 5)**2 + py**2)
    PO = sqrt((px + 5)**2 + py**2)
    ok("C2 left branch %s: PO = R-6 (internal, C inside), R>=6" % ((px, py),), simplify(PO - (R - 6)) == 0 and R >= 6)
ok("C2 min R right branch = c-a = 2 > 0; min R left = c+a = 8 >= 6", 5 - 3 == 2 and 5 + 3 == 8)
ok("C2 PO external: PO-PA = 6, internal: PA-PO = 6 -> |PA-PO|=6, a=3,b=4", 5**2 - 3**2 == 16)

# C3: tangent segment between asymptotes bisected by the tangency point
u, v = symbols('u v', positive=True)
x0s, y0s = symbols('x0s y0s', real=True)
uu = x0s/a - y0s/b
vv = x0s/a + y0s/b
ok("C3 uv = x0^2/a^2 - y0^2/b^2", simplify(uu*vv - (x0s**2/a**2 - y0s**2/b**2)) == 0)
ok("C3 (a v + a u)/2 = x0", simplify((a*vv + a*uu)/2 - x0s) == 0)
ok("C3 (b v - b u)/2 = y0", simplify((b*vv - b*uu)/2 - y0s) == 0)
# numeric: H3 at (5,9/4): tangent 5x-4y=16
I1 = solve([5*x - 4*y - 16, y - Rational(3, 4)*x], [x, y])
I2 = solve([5*x - 4*y - 16, y + Rational(3, 4)*x], [x, y])
ok("C3 intersections (8,6) and (2,-3/2)", (I1[x], I1[y]) == (8, 6) and (I2[x], I2[y]) == (2, Rational(-3, 2)))
ok("C3 midpoint (5,9/4)", ((8 + 2)/Integer(2), (6 - Rational(3, 2))/2) == (5, Rational(9, 4)))
ok("C3 numeric: a*v, b*v with a=4,b=3,(x0,y0)=(5,9/4): u=5/4-3/4=1/2, v=2", Rational(5, 4) - Rational(9, 4)/3 == Rational(1, 2) and Rational(5, 4) + Rational(9, 4)/3 == 2)

# ================= quiz =================
ok("Q1 x=2 vs H1 none", vline_count(9, 16, 2) == 0)
ok("Q2 y=4/3x+5 one point, not tangent (b^2=a^2m^2)", line_count(9, 16, Rational(4, 3), 5) == 1 and 16 - 9*Rational(16, 9) == 0)
ok("Q3 tangent to H3 at (4,0): x=4", vline_count(16, 9, 4) == 1)
# Q4: y = x + k tangent to x^2/25 - y^2/9 = 1 : k^2 = 25-9 = 16
ok("Q4 y=x+-4 tangent to x^2/25-y^2/9", line_count(25, 9, 1, 4) == 1 and line_count(25, 9, 1, -4) == 1 and 25*1 - 9 == 16)
ok("Q4 y=x+3 two? k^2=9<16 -> none", line_count(25, 9, 1, 3) == 0)
# Q5: circles at origin vs H1
for rr, want in [(2, 0), (3, 2), (5, 4)]:
    ok("Q5 r=%s -> %d" % (rr, want), circ_count(9, 16, 0, 0, rr) == want)
# Q6: slopes product 2, A(-1,0), B(1,0)
ok("Q6 y^2=2(x^2-1) <=> 2x^2-y^2=2", expand(2*x**2 - y**2 - 2 + (y**2 - 2*(x**2 - 1))) == 0)
ok("Q6 sample point (2, sqrt6): slopes sqrt6/3 and sqrt6, product 2", simplify((sqrt(6)/3)*sqrt(6) - 2) == 0 and 2*4 - 6 == 2)
# Q7: why |x|>=a
ok("Q7 roots of (5x-9)^2=9 are 12/5 and 6/5", set(solve((x - 5)**2 + Rational(16, 9)*x**2 - 16 - 1, x)) == {Rational(12, 5), Rational(6, 5)})
ok("Q7 both roots rejected: y^2 = -144/25 and -336/25", 16*(Rational(12, 5)**2/9 - 1) == Rational(-144, 25) and 16*(Rational(6, 5)**2/9 - 1) == Rational(-336, 25))
ok("Q7 no common points", real_pts([H(9, 16), (x - 5)**2 + y**2 - 1]) == set())

# ---- added in review: answers that had no assertion ----
R_ = Rational
ok("E2b y=5/3x+3 touches at (-5,-16/3)", real_pts([H(9, 16), y - R_(5, 3)*x - 3]) == {(-5, R_(-16, 3))})
ok("E3 P(6,7) not on an asymptote", R_(4, 3)*6 != 7)
ok("E4 PF2 = 5x1/3 - 3 = r", simplify(R_(5, 3)*(9 + 3*r)/5 - 3 - r) == 0)
ok("E6 small circle at vertex touches C1 at (-4,0) and C2 at (-2,0)", abs(-3 - (-4)) == 1 and abs(-5 - (-4)) == 1 and abs(-3 - (-2)) == 1 and abs(5 - (-2)) == 7)
ok("A1(3) tangency point", real_pts([H(4, 9), y - 2*x - sqrt(7)]) == {(-8*sqrt(7)/7, -9*sqrt(7)/7)})
ok("A1(4) point (-13/6,-5/4)", real_pts([H(4, 9), y - R_(3, 2)*x - 2]) == {(R_(-13, 6), R_(-5, 4))})
ok("A1(6) point (10/3,-4)", real_pts([H(4, 9), y + R_(3, 2)*x - 1]) == {(R_(10, 3), -4)})
ok("A2(3) tangent 5x-4y=-16 touches at (-5,-9/4)", real_pts([H(16, 9), 5*x - 4*y + 16]) == {(-5, R_(-9, 4))})
ok("A3 x=5 points (5,+-9/4)", real_pts([H(16, 9), x - 5]) == {(5, R_(9, 4)), (5, R_(-9, 4))})
ok("A4 r=5 y=+-9/5", {p[1] for p in real_pts([H(16, 9), x**2 + y**2 - 25])} == {R_(9, 5), R_(-9, 5)})
ok("A4 r=4 the two vertices", real_pts([H(16, 9), x**2 + y**2 - 16]) == {(4, 0), (-4, 0)})
for kk, pt in [(1, (R_(-20, 3), -4)), (-2, (R_(13, 3), R_(5, 4))), (5, (R_(-68, 15), R_(8, 5)))]:
    ok("A5 k=%s point %s" % (kk, pt), real_pts([H(16, 9), y - R_(3, 4)*x - kk]) == {pt})
ok("B2a tangency points (-5,-9/4) and (5,-9/4)", real_pts([H(16, 9), y - R_(5, 4)*x - 4]) == {(-5, R_(-9, 4))} and real_pts([H(16, 9), y + R_(5, 4)*x - 4]) == {(5, R_(-9, 4))})
ok("B2b tangency point (5,9/4)", real_pts([H(16, 9), y - R_(5, 4)*x + 4]) == {(5, R_(9, 4))})
ok("B3 r=7 roots 196/25 and -4", set(solve(25*x**2 - 96*x - 16*49, x)) == {R_(196, 25), -4})
ok("B5 (3,sqrt5): product 2 and on x^2-y^2=4", simplify((3 - sqrt(5))*(3 + sqrt(5))/2 - 2) == 0 and 9 - 5 == 4)
ok("C1 numeric distances sqrt41 and 9/sqrt41", simplify((R_(25, 4) + 4)/sqrt(R_(25, 16) + 1) - sqrt(41)) == 0 and simplify(abs(-R_(25, 4) + 4)/sqrt(R_(25, 16) + 1) - 9/sqrt(41)) == 0)
ok("C2 examples: PA=16/3, PO=34/3 and reversed", sqrt(100 + R_(256, 9)) == R_(34, 3) and R_(34, 3) - R_(16, 3) == 6)
ok("Q2 point x=-123/40", real_pts([H(9, 16), y - R_(4, 3)*x - 5]) == {(R_(-123, 40), R_(9, 10))})
ok("Q5 r=5: x^2 = 9*41/25", {simplify(p[0]**2) for p in real_pts([H(9, 16), x**2 + y**2 - 25])} == {R_(9*41, 25)})
# section 4: number of tangents through a point (H: a2=9, b2=16)
def tangents_through(a2, b2, x1, y1):
    out = [mm for mm in solve(expand((y1 - m*x1)**2 - a2*m**2 + b2), m) if mm.is_real and mm**2 != R_(b2, a2)]
    out = [mm for mm in out if line_count(a2, b2, mm, y1 - mm*x1) == 1]
    return len(out) + (1 if x1**2 == a2 else 0)
for (px, py), want in [((6, 7), 2), ((0, 4), 2), ((3, 1), 2), ((3, 4), 1), ((6, 8), 1), ((0, 0), 0), ((10, 1), 0)]:
    ok("sec.4 tangents through %s: %d" % ((px, py), want), tangents_through(9, 16, px, py) == want)

print(f"\n{count} checks passed")
