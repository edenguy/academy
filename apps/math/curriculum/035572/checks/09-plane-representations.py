"""Checks for lesson 09 (09-plane-representations): a plane in space, parametric form and equation.

Run (from apps/math/curriculum/035572):  python3 -I checks/09-plane-representations.py

Vectors are sympy Matrix columns. A plane is stored as (point, u, v). The helpers:
  normal(u, v)    a non-zero n with n.u = n.v = 0 (null space of the 2x3 system, as in the lesson)
  eq(P, u, v)     (a, b, c, d) with ax+by+cz=d, using the normal and the point P
  on_plane(X,..)  the point X satisfies the equation
"""
import sympy as sp

count = 0


def ok(label, cond):
    global count
    assert bool(cond), f"FAILED: {label}"
    count += 1
    print(f"ok  {label}")


R = sp.Rational


def V(*c):
    return sp.Matrix(c)


def sub(a, b):
    return a - b


def dot(a, b):
    return (a.T * b)[0]


def indep(u, v):
    """Two vectors in space are independent iff neither is a multiple of the other (rank 2)."""
    return sp.Matrix.hstack(u, v).rank() == 2


def normal(u, v):
    ns = sp.Matrix([list(u), list(v)]).nullspace()
    assert len(ns) == 1
    n = ns[0]
    den = sp.ilcm(*[sp.fraction(x)[1] for x in n])
    n = n * den
    g = sp.igcd(*[int(x) for x in n])
    n = n / g
    # sign: first non-zero entry positive
    for x in n:
        if x != 0:
            if x < 0:
                n = -n
            break
    return n


def eq(P, u, v):
    n = normal(u, v)
    return (n[0], n[1], n[2], dot(n, P))


def on_eq(X, e):
    return e[0] * X[0] + e[1] * X[1] + e[2] * X[2] == e[3]


def on_param(X, P, u, v):
    s, t = sp.symbols("s t")
    sol = sp.solve(list(P + s * u + t * v - X), [s, t], dict=True)
    return sol[0] if sol else None


# ---------- Explanation: the normal-vector argument ----------
u, v = V(2, 1, -1), V(1, 2, 3)
n = normal(u, v)
ok("normal of (2,1,-1),(1,2,3) is (5,-7,3)", list(n) == [5, -7, 3])
ok("n.u = 0 and n.v = 0", dot(n, u) == 0 and dot(n, v) == 0)
# u, v, n independent (determinant non-zero): the step in the justification
ok("u, v, n independent (det != 0)", sp.Matrix.hstack(u, v, n).det() != 0)
# any w with n.w = 0 is a combination of u and v (numeric instance)
w = V(3, 1, -4)  # n.w = 15-7-12... check below
w = V(7, 5, 0)   # 35-35+0 = 0
ok("w=(7,5,0) has n.w=0", dot(n, w) == 0)
s_, t_ = sp.symbols("s t")
sol = sp.solve(list(w - s_ * u - t_ * v), [s_, t_], dict=True)[0]
ok("w = s u + t v with s=3, t=1", sol[s_] == 3 and sol[t_] == 1)
# eliminating the parameters: x=1+2s+t, y=2s... cross-check example 1 below
# explicit solution of n.w = 0 for c != 0 (section 5)
a, b, c, d = sp.symbols("a b c d")
s, t = sp.symbols("s t")
Pg = V(0, 0, d / c)
ug = V(1, 0, -a / c)
vg = V(0, 1, -b / c)
X = Pg + s * ug + t * vg
ok("general: (0,0,d/c)+s(1,0,-a/c)+t(0,1,-b/c) satisfies ax+by+cz=d",
   sp.simplify(a * X[0] + b * X[1] + c * X[2] - d) == 0)
ok("general: the two directions are independent", indep(V(1, 0, -R(1, 2)), V(0, 1, -R(1, 3))))
# intercepts: ax+by+cz=d has x-intercept d/a
ok("intercept form: x/2+y/3+z/6=1 is 3x+2y+z=6", sp.expand(6 * (sp.Symbol('x') / 2 + sp.Symbol('y') / 3 + sp.Symbol('z') / 6 - 1)
   - (3 * sp.Symbol('x') + 2 * sp.Symbol('y') + sp.Symbol('z') - 6)) == 0)

# ---------- Solved examples ----------
# Example 1: through A(1,0,2), B(3,1,1), C(2,2,5)
A, B, C = V(1, 0, 2), V(3, 1, 1), V(2, 2, 5)
u, v = B - A, C - A
ok("Ex1 AB = (2,1,-1), AC = (1,2,3)", list(u) == [2, 1, -1] and list(v) == [1, 2, 3])
ok("Ex1 A, B, C not collinear", indep(u, v))
e = eq(A, u, v)
ok("Ex1 plane 5x-7y+3z=11", e == (5, -7, 3, 11))
ok("Ex1 B, C on the plane", on_eq(B, e) and on_eq(C, e))

# Example 2 [bagrut]: summer 2024 A, Q2 section g, k=2
k = 2
u1, u2 = V(-1, 3, 0), V(0, k, 1)
O = V(0, 0, 0)
ok("Ex2 l1 passes through the origin (t=0)", 0 * u1 == O and on_eq(O, eq(O, u1, u2)))
ok("Ex2 directions independent", indep(u1, u2))
e = eq(O, u1, u2)
ok("Ex2 plane 3x+y-2z=0", e == (3, 1, -2, 0))
A2 = V(1, -3, 0)
ok("Ex2 A(1,-3,0) (point of l2 with m=0) on the plane", on_eq(A2, e))
ok("Ex2 point of l2 with m=1: (1,-1,1) on the plane", on_eq(V(1, -3 + k, 1), e))
ok("Ex2 point of l1 with t=1: (-1,3,0) on the plane", on_eq(V(-1, 3, 0), e))
ok("Ex2 A is the intersection of l1,l2: t=-1, m=0", V(-1, 3, 0) * (-1) == V(1, -3, 0))
# part (a) of exam: for general k the plane depends on k, one more check of the method
kk = sp.Symbol("k")
nn = sp.Matrix([[-1, 3, 0], [0, kk, 1]]).nullspace()[0]
ok("Ex2 general k: normal (3, 1, -k) up to scale", sp.simplify(nn[0] / nn[1]) == 3 and sp.simplify(nn[2] / nn[1] + kk) == 0)

# Example 3: 2x-y+4z=8 to parametric
e3 = (2, -1, 4, 8)
P3, u3, v3 = V(0, -8, 0), V(1, 2, 0), V(0, 4, 1)
ok("Ex3 P3 on plane", on_eq(P3, e3))
ok("Ex3 directions orthogonal to normal", 2 * 1 - 2 + 0 == 0 and -4 + 4 == 0)
ok("Ex3 directions independent", indep(u3, v3))
ok("Ex3 points s=2,t=-1: (2,0,-1) on plane", on_eq(P3 + 2 * u3 - v3, e3))
ok("Ex3 intercepts (4,0,0), (0,-8,0), (0,0,2)", all(on_eq(X, e3) for X in (V(4, 0, 0), V(0, -8, 0), V(0, 0, 2))))
ok("Ex3 equation recovered from the parametric form", eq(P3, u3, v3) == (2, -1, 4, 8))

# Example 4: point test and parameter, plane of example 1
P4, u4, v4 = V(1, 0, 2), V(2, 1, -1), V(1, 2, 3)
ok("Ex4 (3,-1,4) not on the plane via the system", on_param(V(3, -1, 4), P4, u4, v4) is None)
ok("Ex4 (3,-1,4): 15+7+12=34 != 11", 5 * 3 - 7 * (-1) + 3 * 4 == 34)
sol = sp.solve(list(P4 + s * u4 + t * v4 - V(4, 3, 4)), [s, t], dict=True)
ok("Ex4 (4,3,4) is s=1,t=1", sol and sol[0][s] == 1 and sol[0][t] == 1)
sol4 = sp.solve([1 + 2 * s + t - 3, s + 2 * t + 1], [s, t], dict=True)[0]
ok("Ex4 (a) first two equations give s=5/3, t=-4/3; third gives -11/3 != 4",
   sol4[s] == R(5, 3) and sol4[t] == R(-4, 3) and 2 - sol4[s] + 3 * sol4[t] == R(-11, 3))
kq = sp.Symbol("k")
ok("Ex4 (k,1,3): 5k-7+9=11 gives k=9/5", sp.solve(5 * kq - 7 * 1 + 3 * 3 - 11, kq) == [R(9, 5)])
# the same system from the parametric form: x=1+2s+t, y=s+2t=1, z=2-s+3t=3
sol = sp.solve([s + 2 * t - 1, 2 - s + 3 * t - 3], [s, t], dict=True)[0]
ok("Ex4 y=1,z=3 give s=1/5,t=2/5 and x=9/5", sol[s] == R(1, 5) and sol[t] == R(2, 5) and 1 + 2 * sol[s] + sol[t] == R(9, 5))

# Example 5 [bagrut]: summer 2025 B, Q2, sections b and g
E_, A5, O5 = V(0, 1, 6), V(4, 0, 0), V(0, 0, 0)
bq, h = sp.symbols("b h", positive=True)
Op = V(0, 0, h)
Bq = V(0, bq, 0)
Ee = Op + R(1, 3) * (Bq - Op)
sol = sp.solve(list(Ee - E_), [bq, h], dict=True)[0]
ok("Ex5 E=(0,b/3,2h/3) gives b=3, h=9 (E divides O'B at one third from O')", sol[bq] == 3 and sol[h] == 9)
B5, Op5 = V(0, 3, 0), V(0, 0, 9)
Ap5, Bp5 = V(4, 0, 9), V(0, 3, 9)   # A' = A + OO', B' = B + OO'
K5 = (A5 + B5) / 2
ok("Ex5 K = (2, 3/2, 0)", list(K5) == [2, R(3, 2), 0])
N5 = A5 + R(3, 4) * (E_ - A5)
ok("Ex5 N = (1, 3/4, 9/2)", list(N5) == [1, R(3, 4), R(9, 2)])
ok("Ex5 AE = (-4,1,6)", list(E_ - A5) == [-4, 1, 6])
ok("Ex5 right angle at O", dot(A5 - O5, B5 - O5) == 0)
u5, v5 = Ap5 - K5, Bp5 - K5
ok("Ex5 KA' = (2,-3/2,9), KB' = (-2,3/2,9)", list(u5) == [2, -R(3, 2), 9] and list(v5) == [-2, R(3, 2), 9])
ok("Ex5 K, A', B' not collinear", indep(u5, v5))
e5 = eq(K5, u5, v5)
ok("Ex5 plane 3x+4y=12", e5 == (3, 4, 0, 12))
ok("Ex5 A', K, B' on the plane", all(on_eq(X, e5) for X in (Ap5, K5, Bp5)))
ok("Ex5 plane contains the vertical direction (0,0,1)", dot(V(3, 4, 0), V(0, 0, 1)) == 0)
ok("Ex5 plane meets the axes at (4,0,0), (0,3,0) only", on_eq(V(4, 0, 0), e5) and on_eq(V(0, 3, 0), e5) and not on_eq(V(0, 0, 0), e5))
ok("Ex5 N is not on the plane (3+9/2*0... : 3+3=6 != 12)", not on_eq(N5, e5))
# elimination alternative: x = 2+2s-2t, y = 3/2 - 3/2 s + 3/2 t -> 3x+4y = 6+6 = 12
xs = 2 + 2 * s - 2 * t
ys = R(3, 2) - R(3, 2) * s + R(3, 2) * t
ok("Ex5 elimination: 3x+4y = 12 for all s,t", sp.expand(3 * xs + 4 * ys) == 12)

# Example 6: plane through a line and a point
A6, u6, P6 = V(1, 1, 0), V(1, 0, 1), V(0, 3, 2)
w6 = P6 - A6
ok("Ex6 AP = (-1,2,2)", list(w6) == [-1, 2, 2])
ok("Ex6 P not on the line (AP not a multiple of u)", indep(u6, w6))
e6 = eq(A6, u6, w6)
ok("Ex6 plane 2x+3y-2z=5", e6 == (2, 3, -2, 5))
ok("Ex6 A, P and the point of the line t=3: (4,1,3) on the plane", on_eq(A6, e6) and on_eq(P6, e6) and on_eq(V(4, 1, 3), e6))

# ---------- Exercises, level a ----------
# a1
A, B, C = V(0, 0, 1), V(2, 1, 1), V(1, 3, 0)
u, v = B - A, C - A
ok("a1 AB=(2,1,0), AC=(1,3,-1)", list(u) == [2, 1, 0] and list(v) == [1, 3, -1])
ok("a1 independent", indep(u, v))
ok("a1 equation x-2y-5z=-5", eq(A, u, v) == (1, -2, -5, -5))
# a2
P, u, v = V(2, 0, 1), V(1, 1, 0), V(0, 1, 1)
ok("a2 plane x-y+z=3", eq(P, u, v) == (1, -1, 1, 3))
ok("a2 point s=1,t=2: (3,3,3) on plane", on_eq(P + u + 2 * v, (1, -1, 1, 3)))
# a3
e = (3, 2, 6, 12)
ok("a3 intercepts 4, 6, 2", [R(e[3], e[0]), R(e[3], e[1]), R(e[3], e[2])] == [4, 6, 2])
Pa, ua, va = V(4, 0, 0), V(-4, 6, 0), V(-4, 0, 2)
ok("a3 (4,0,0)+s(-4,6,0)+t(-4,0,2) on plane", on_eq(Pa, e) and 3 * -4 + 2 * 6 == 0 and 3 * -4 + 6 * 2 == 0)
ok("a3 independent", indep(ua, va))
ok("a3 s=1,t=0 gives (0,6,0); s=0,t=1 gives (0,0,2)", list(Pa + ua) == [0, 6, 0] and list(Pa + va) == [0, 0, 2])
# a4
e = (2, 1, -3, 2)
ok("a4 P(2,1,1) on, Q(0,3,0) off, R(1,1,1) off",
   on_eq(V(2, 1, 1), e) and not on_eq(V(0, 3, 0), e) and not on_eq(V(1, 1, 1), e))
ok("a4 values 2, 3, 0", [2 * 2 + 1 - 3, 3, 2 + 1 - 3] == [2, 3, 0])
# a5 special positions: normal (a,b,c) and e1,e2,e3
ok("a5 (1) z=5: contains directions (1,0,0),(0,1,0)", dot(V(0, 0, 1), V(1, 0, 0)) == 0 and dot(V(0, 0, 1), V(0, 1, 0)) == 0)
ok("a5 (2) 2x-y=0: origin on plane, direction (0,0,1) in plane", on_eq(O, (2, -1, 0, 0)) and dot(V(2, -1, 0), V(0, 0, 1)) == 0)
ok("a5 (3) x+y+z=0: origin on plane", on_eq(O, (1, 1, 1, 0)))
ok("a5 (4) 2x+3z=6: direction (0,1,0) in plane, x-int 3, z-int 2, y never",
   dot(V(2, 0, 3), V(0, 1, 0)) == 0 and R(6, 2) == 3 and R(6, 3) == 2)

# ---------- Exercises, level b ----------
# b1
A, B, C = V(1, 2, 0), V(3, 2, 1), V(0, 0, 2)
u, v = B - A, C - A
ok("b1 AB=(2,0,1), AC=(-1,-2,2)", list(u) == [2, 0, 1] and list(v) == [-1, -2, 2])
ok("b1 independent", indep(u, v))
e = eq(A, u, v)
ok("b1 plane 2x-5y-4z=-8", e == (2, -5, -4, -8))
ok("b1 B, C on plane", on_eq(B, e) and on_eq(C, e))
# b2
kq = sp.Symbol("k")
ok("b2 (a) point (k,k+1,2k) on x+2y-z=4 gives k=2",
   sp.solve(kq + 2 * (kq + 1) - 2 * kq - 4, kq) == [2])
ok("b2 (a) the point is (2,3,4) and 2+6-4=4", on_eq(V(2, 3, 4), (1, 2, -1, 4)))
ok("b2 (b) vector (1,k,3) parallel to plane: 1+2k-3=0 gives k=1", sp.solve(1 + 2 * kq - 3, kq) == [1])
ok("b2 (b) with k=1 the vector (1,1,3) is orthogonal to n=(1,2,-1)", dot(V(1, 2, -1), V(1, 1, 3)) == 0)
# b3
A, u, P = V(2, 0, 1), V(1, 2, -1), V(1, 1, 1)
w = P - A
ok("b3 AP=(-1,1,0), independent of u", list(w) == [-1, 1, 0] and indep(u, w))
e = eq(A, u, w)
ok("b3 plane x+y+3z=5", e == (1, 1, 3, 5))
ok("b3 P and line point t=2: (4,4,-1) on plane", on_eq(P, e) and on_eq(A + 2 * u, e))
# b4
Pi, d1, d2 = V(2, 1, 3), V(1, 0, 2), V(0, 1, -1)
ok("b4 l1: (1,1,1)+t(1,0,2) passes through (2,1,3) at t=1", list(V(1, 1, 1) + d1) == [2, 1, 3])
solb4 = sp.solve(list(V(1, 1, 1) + s * d1 - Pi - t * d2), [s, t], dict=True)
ok("b4 the lines meet only at t=1, m=0, i.e. at (2,1,3)", solb4 == [{s: 1, t: 0}])
ok("b4 directions independent", indep(d1, d2))
e = eq(Pi, d1, d2)
ok("b4 plane 2x-y-z=0", e == (2, -1, -1, 0))
ok("b4 (1,1,1) on plane and origin on plane", on_eq(V(1, 1, 1), e) and on_eq(O, e))
# b5
e = (1, -1, 1, 3)
P1, a1, a2 = V(1, 1, 3), V(1, 1, 0), V(0, 1, 1)
P2, b1_, b2_ = V(2, 0, 1), V(1, 0, -1), V(1, 2, 1)
ok("b5 first form: point and two directions satisfy the equation",
   on_eq(P1, e) and dot(V(1, -1, 1), a1) == 0 and dot(V(1, -1, 1), a2) == 0)
ok("b5 second form: point and two directions satisfy the equation",
   on_eq(P2, e) and dot(V(1, -1, 1), b1_) == 0 and dot(V(1, -1, 1), b2_) == 0)
ok("b5 both pairs independent", indep(a1, a2) and indep(b1_, b2_))
sol = sp.solve(list(P2 - P1 - s * a1 - t * a2), [s, t], dict=True)[0]
ok("b5 P2 = P1 + s a1 + t a2 with s=1, t=-2", sol[s] == 1 and sol[t] == -2)
sol = sp.solve(list(b1_ - s * a1 - t * a2), [s, t], dict=True)[0]
ok("b5 b1 = s a1 + t a2 with s=1, t=-1", sol[s] == 1 and sol[t] == -1)
sol = sp.solve(list(b2_ - s * a1 - t * a2), [s, t], dict=True)[0]
ok("b5 b2 = s a1 + t a2 with s=1, t=1", sol[s] == 1 and sol[t] == 1)

# ---------- Exercises, level c ----------
# c1 [bagrut] summer 2023 A, Q2, sections g, d, h
D, Cc = V(0, 0, 0), V(3, 4, 0)
nn_, pp_ = sp.symbols("n p")
Aq = V(4, nn_, pp_)
ok("c1 DC.DA = 0 gives n=-3", sp.solve(dot(Cc - D, Aq - D), nn_) == [-3])
ok("c1 |DA|=|DC|=5 gives p=0", sp.solve(dot(V(4, -3, pp_), V(4, -3, pp_)) - 25, pp_) == [0])
A1 = V(4, -3, 0)
ok("c1 |DC| = 5", dot(Cc, Cc) == 25)
B1 = A1 + Cc - D
ok("c1 B = (7,1,0)", list(B1) == [7, 1, 0])
ok("c1 BC = DA (square)", list(Cc - B1) == list(D - A1))
zq = sp.Symbol("z", positive=True)
ok("c1 C'=(3,4,5): CC' = (0,0,z) with z^2 = 25", sp.solve(zq ** 2 - 25, zq) == [5])
Cp = V(3, 4, 5)
ok("c1 CC' orthogonal to DA, DC", dot(Cp - Cc, A1 - D) == 0 and dot(Cp - Cc, Cc - D) == 0)
dl = Cp - B1
ok("c1 BC' = (-4,3,5)", list(dl) == [-4, 3, 5])
ok("c1 |BC'| = 5*sqrt(2)", dot(dl, dl) == 50)
# B and C' in both planes BC'D and BCC'B'
for nm, pts in (("BC'D", (B1, Cp, D)), ("BCC'B'", (B1, Cc, Cp))):
    ok(f"c1 {nm}: B and C' are among its points", B1 in pts and Cp in pts)
ok("c1 the two planes differ (D not in plane BCC'B')",
   not on_eq(D, eq(B1, Cc - B1, Cp - Cc)))
e = eq(B1, dl, V(1, 0, 0))
ok("c1 (h) plane 5y-3z=5", e == (0, 5, -3, 5))
ok("c1 (h) B, C' on plane, (1,0,0) direction", on_eq(B1, e) and on_eq(Cp, e) and dot(V(0, 5, -3), V(1, 0, 0)) == 0)
ok("c1 (h) the x axis: points (x,0,0) give 0 != 5", all(not on_eq(V(x, 0, 0), e) for x in range(-3, 4)))
ok("c1 the l and x axis directions independent", indep(dl, V(1, 0, 0)))
# why a plane through l with direction (1,0,0): l meets the x axis? l: (7-4s, 1+3s, 5s): y=z=0 impossible
ss = sp.Symbol("s")
ok("c1 l does not meet the x axis (y=0 gives s=-1/3, z=-5/3)",
   sp.solve(1 + 3 * ss, ss) == [R(-1, 3)] and 5 * R(-1, 3) != 0)
ok("c1 parametric from the answer: s=1,t=2 gives (5,4,5) on plane", on_eq(B1 + dl + 2 * V(1, 0, 0), e))
# c2
A, Bq_, Cq_ = V(2, 0, 0), V(0, 3, 0), V(0, 0, kq)
ok("c2 plane x/2+y/3+z/k=1 contains A, B, C", all(sp.simplify(X[0] / 2 + X[1] / 3 + X[2] / kq - 1) == 0 for X in (A, Bq_, Cq_)))
Dp = V(1, 1, 1)
ok("c2 1/2+1/3+1/k=1 gives k=6", sp.solve(R(1, 2) + R(1, 3) + 1 / kq - 1, kq) == [6])
e = eq(A, Bq_ - A, V(0, 0, 6) - A)
ok("c2 plane 3x+2y+z=6", e == (3, 2, 1, 6))
ok("c2 A, B, C(0,0,6), D(1,1,1) on plane", all(on_eq(X, e) for X in (A, V(0, 3, 0), V(0, 0, 6), Dp)))
ok("c2 normal for general k: (3,2,6/k), d=6", all(sp.simplify(3 * X[0] + 2 * X[1] + 6 / kq * X[2] - 6) == 0 for X in (A, Bq_, Cq_)))
nk = sp.Matrix([[-2, 3, 0], [-2, 0, kq]]).nullspace()[0]
ok("c2 general k: normal proportional to (3,2,6/k)",
   sp.simplify(nk[0] / 3 - nk[1] / 2) == 0 and sp.simplify(nk[2] / nk[0] - 2 / kq) == 0)
# c3 cube of side 4: A origin, AB x, AD y, AA' z
Ap, Bq3, Cq3, Dq3 = V(0, 0, 4), V(4, 0, 0), V(4, 4, 0), V(0, 4, 0)
A3 = V(0, 0, 0)
Bp3, Cp3, Dp3 = V(4, 0, 4), V(4, 4, 4), V(0, 4, 4)
K3, L3 = (A3 + Bq3) / 2, (A3 + Dq3) / 2
ok("c3 K=(2,0,0), L=(0,2,0)", list(K3) == [2, 0, 0] and list(L3) == [0, 2, 0])
u, v = L3 - K3, Cp3 - K3
ok("c3 KL=(-2,2,0), KC'=(2,4,4)", list(u) == [-2, 2, 0] and list(v) == [2, 4, 4])
e = eq(K3, u, v)
ok("c3 plane 2x+2y-3z=4", e == (2, 2, -3, 4))
vals = {nm: e[0] * X[0] + e[1] * X[1] + e[2] * X[2] for nm, X in
        dict(A=A3, B=Bq3, C=Cq3, D=Dq3, Ap=Ap, Bp=Bp3, Cp=Cp3, Dp=Dp3).items()}
ok("c3 only C' of the eight vertices is on the plane",
   [nm for nm, val in vals.items() if val == 4] == ["Cp"])
ok("c3 vertex values 0,8,16,8,-12,-4,4,-4", list(vals.values()) == [0, 8, 16, 8, -12, -4, 4, -4])
zz = sp.Symbol("z")
ok("c3 BB': (4,0,z): 8-3z=4 gives z=4/3 (inside 0..4)", sp.solve(2 * 4 - 3 * zz - 4, zz) == [R(4, 3)])
ok("c3 DD': (0,4,z): 8-3z=4 gives z=4/3", sp.solve(2 * 4 - 3 * zz - 4, zz) == [R(4, 3)])
ok("c3 AA': (0,0,z): -3z=4 gives z=-4/3 (outside the edge)", sp.solve(-3 * zz - 4, zz) == [R(-4, 3)])

# ---------- Comprehension check ----------
ok("Q2 normal of 4x-3y+z=7 is (4,-3,1): perpendicular to directions of the plane",
   dot(V(4, -3, 1), V(3, 4, 0)) == 0 and dot(V(4, -3, 1), V(0, 1, 3)) == 0 and 4 * 0 - 3 * 0 + 1 * 7 == 7)
ok("Q3 normal (2,0,-1) through (1,2,3): 2x-z=-1", 2 * 1 - 3 == -1)
ok("Q4 (2,4,6) = 2 (1,2,3): not independent", not indep(V(2, 4, 6), V(1, 2, 3)))
ok("Q5 5y=10 is y=2", R(10, 5) == 2)
ok("Q6 x+y+z=1: (1,0,0)+s(-1,1,0)+t(-1,0,1)", on_eq(V(1, 0, 0), (1, 1, 1, 1)) and dot(V(1, 1, 1), V(-1, 1, 0)) == 0
   and dot(V(1, 1, 1), V(-1, 0, 1)) == 0 and indep(V(-1, 1, 0), V(-1, 0, 1)))
ok("Q7 (0,0,0),(1,1,1),(2,2,2) are collinear", not indep(V(1, 1, 1), V(2, 2, 2)))
ok("Q8 plane 6x-3y+2z=12 (equation scaled): 12x-6y+4z=24 same plane",
   all((6 * x - 3 * y + 2 * z == 12) == (12 * x - 6 * y + 4 * z == 24) for x, y, z in [(2, 0, 0), (0, -4, 0), (1, 1, 4), (1, 1, 1)]))

print(f"\n{count} checks passed")
