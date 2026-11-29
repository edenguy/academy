"""Checks for lesson 47 (square roots of complex numbers and the quadratic equation).
Run from the course folder: python3 -I checks/47-complex-quadratic.py
Every numeric/algebraic answer in the lesson is recomputed with sympy."""
import sympy as sp
R = sp.Rational
I = sp.I
count = 0
def ok(label, cond):
    global count
    assert bool(cond), label
    count += 1
    print(f"ok  {label}")
def eq(a, b):
    return sp.simplify(sp.expand(a - b)) == 0
def is_root(z, coeffs):
    a, b, c = coeffs
    return eq(a*z**2 + b*z + c, 0)
def sqrts(w):
    """all complex z with z^2=w, via real system x^2-y^2=Re, 2xy=Im"""
    x, y = sp.symbols('x y', real=True)
    w = sp.expand(w)
    sol = sp.solve([x**2 - y**2 - sp.re(w), 2*x*y - sp.im(w)], [x, y], dict=True)
    return {sp.simplify(s[x] + I*s[y]) for s in sol}
def same_set(A, B):
    A = list(A); B = list(B)
    return len(A) == len(B) and all(any(eq(a, b) for b in B) for a in A)

# ---- Explanation
ok("s2: (i*sqrt(a))^2=-a", eq((I*sp.sqrt(7))**2, -7))
ok("s2: (2i)(3i)=-6", eq(2*I*3*I, -6))
ok("s3: (2+i)^2=3+4i", eq((2+I)**2, 3+4*I))
m, n = sp.symbols('m n', real=True)
x, y = sp.symbols('x y', real=True)
ok("s3: (x+yi)^2 parts", eq((x+y*I)**2, (x**2-y**2)+2*x*y*I))
# s4 existence proof: t0=(m+sqrt(m^2+n^2))/2 solves t^2-mt-n^2/4=0, and x^2-y^2=m with y=n/(2x)
t0 = (m + sp.sqrt(m**2+n**2))/2
ok("s4: t0 root of t^2-mt-n^2/4", sp.simplify(t0**2 - m*t0 - n**2/4) == 0)
ok("s4: t0 - m - n^2/(4 t0) = 0 (n!=0 instance)", sp.simplify((t0 - m - n**2/(4*t0)).subs({m: 3, n: 4})) == 0)
ok("s4: numeric instance m=-5,n=12", sp.simplify((t0).subs({m:-5, n:12})) == 4)  # x=±2, y=n/(2x)=±3
ok("s4: disc of t-eq is m^2+n^2", sp.expand(m**2 - 4*(-n**2/4)) == m**2+n**2)
a, b, c = sp.symbols('a b c')
Dl = b**2 - 4*a*c
ok("s6: (2az+b)^2 = 4a(az^2+bz+c)+Delta", sp.expand((2*a*sp.Symbol('z')+b)**2 - 4*a*(a*sp.Symbol('z')**2+b*sp.Symbol('z')+c) - Dl) == 0)
s_ = sp.Symbol('s')
ok("s7: Vieta sum", sp.simplify((-b+s_)/(2*a) + (-b-s_)/(2*a) + b/a) == 0)
ok("s7: Vieta product", sp.simplify(((-b+s_)/(2*a))*((-b-s_)/(2*a)) - c/a).subs(s_**2, Dl) == 0 or
   sp.simplify(sp.expand(((-b+s_)*(-b-s_))/(4*a**2)).subs(s_**2, Dl) - c/a) == 0)
ok("s5 example: z^2-4z+13 roots 2±3i", all(is_root(z, (1,-4,13)) for z in (2+3*I, 2-3*I)) and (16-52) == -36)

# reviewer additions: general statements that had only instances behind them
xs = sp.Symbol('xs', positive=True); ns = sp.Symbol('ns', real=True, nonzero=True); ms = sp.Symbol('ms', real=True)
t0s = (ms + sp.sqrt(ms**2+ns**2))/2
ok("s4: symbolic, x=sqrt(t0), y=n/(2x) gives x^2-y^2=m",
   sp.simplify(sp.radsimp(t0s - ns**2/(4*t0s)) - ms) == 0)
ok("s4: product of t-roots is -n^2/4", sp.simplify(t0s*((ms - sp.sqrt(ms**2+ns**2))/2) + ns**2/4) == 0)
A_, B_, C_ = sp.symbols('A_ B_ C_', real=True)
Dr = B_**2 - 4*A_*C_
zr = (-B_ + I*sp.sqrt(-Dr))/(2*A_)
ok("s5: z=(-b+i sqrt(-D))/(2a) solves az^2+bz+c=0 identically", sp.simplify(sp.expand(A_*zr**2 + B_*zr + C_)) == 0)
kp = sp.Symbol('kp', positive=True)   # k = 1 + kp > 1
ok("a4.3: symbolic, 1±i sqrt(k-1) solve z^2-2z+k for k>1",
   all(sp.expand((1+sg*I*sp.sqrt(kp))**2 - 2*(1+sg*I*sp.sqrt(kp)) + 1 + kp) == 0 for sg in (1, -1)))

# ---- Solved examples
ok("ex1a", same_set(sqrts(25), {5, -5}))
ok("ex1b", same_set(sqrts(-25), {5*I, -5*I}))
ok("ex1c", eq((3*sp.sqrt(2)*I)**2, -18) and sp.sqrt(18) == 3*sp.sqrt(2))
ok("ex1d", same_set(sqrts(0), {0}))
ok("ex2a: sqrt(-5+12i)=±(2+3i)", same_set(sqrts(-5+12*I), {2+3*I, -2-3*I}))
ok("ex2b: sqrt(5-12i)=±(3-2i)", same_set(sqrts(5-12*I), {3-2*I, -3+2*I}))
ok("ex2a: (2+3i)^2", eq((2+3*I)**2, -5+12*I))
ok("ex2b: (3-2i)^2", eq((3-2*I)**2, 5-12*I))
ok("ex3: sqrt(i)=±(sqrt2/2)(1+i)", same_set(sqrts(I), {sp.sqrt(2)/2*(1+I), -sp.sqrt(2)/2*(1+I)}))
ok("ex3: check square", eq((sp.sqrt(2)/2*(1+I))**2, I))
ok("ex4a: roots 1±i sqrt5", all(is_root(z, (1,-2,6)) for z in (1+I*sp.sqrt(5), 1-I*sp.sqrt(5))) and 4-24 == -20)
ok("ex4a: Vieta product 6", eq((1+I*sp.sqrt(5))*(1-I*sp.sqrt(5)), 6))
ok("ex4b: roots -1/2±3/2 i", all(is_root(z, (2,2,5)) for z in (-R(1,2)+R(3,2)*I, -R(1,2)-R(3,2)*I)) and 4-40 == -36)
ok("ex4b: product 5/2", eq((-R(1,2)+R(3,2)*I)*(-R(1,2)-R(3,2)*I), R(5,2)))
# ex5 Bagrut
D5 = sp.expand((2+2*I)**2 - 4*4*I)
ok("ex5: Delta=-8i", eq(D5, -8*I))
ok("ex5: (2-2i)^2=-8i", eq((2-2*I)**2, -8*I))
ok("ex5: sqrts of -8i", same_set(sqrts(-8*I), {2-2*I, -2+2*I}))
ok("ex5: roots 2 and 2i", all(is_root(z, (1, -(2+2*I), 4*I)) for z in (2, 2*I)))
sol5 = sp.solve(sp.Symbol('z')**2 - (2+2*I)*sp.Symbol('z') + 4*I, sp.Symbol('z'))
ok("ex5: sympy solve = {2, 2i}", same_set(sol5, {2, 2*I}))
ok("ex5: Vieta", eq(2+2*I, 2+2*I) and eq(2*2*I, 4*I))
# locus |z|=|z-(2+2i)|  <=>  x+y=2
X, Y = sp.symbols('X Y', real=True)
ok("ex5: locus is x+y=2", sp.expand((X**2+Y**2) - ((X-2)**2+(Y-2)**2)) == sp.expand(4*X+4*Y-8))
ok("ex5: A(2,0), B(0,2) on x+y=2", 2+0 == 2 and 0+2 == 2)
ok("ex5: |A|=|A-(2+2i)|", abs(complex(2)) == abs(complex(2)-complex(2,2)) and abs(complex(0,2)) == abs(complex(0,2)-complex(2,2)))
ok("ex6: Delta=-2i", eq((3+I)**2 - 4*(2+2*I), -2*I))
ok("ex6: (1-i)^2=-2i", eq((1-I)**2, -2*I))
ok("ex6: roots 2, 1+i", all(is_root(z, (1, -(3+I), 2+2*I)) for z in (2, 1+I)))
ok("ex6: Vieta", eq(2+(1+I), 3+I) and eq(2*(1+I), 2+2*I))
# ex7
t = sp.Symbol('t'); z = sp.Symbol('z')
ok("ex7a: t=3,-5", set(sp.solve(t**2+2*t-15, t)) == {3, -5})
ok("ex7a: roots", all(eq(zz**4+2*zz**2-15, 0) for zz in (sp.sqrt(3), -sp.sqrt(3), I*sp.sqrt(5), -I*sp.sqrt(5))))
ok("ex7b: t=-1,-2", set(sp.solve(t**2+3*t+2, t)) == {-1, -2})
ok("ex7b: roots", all(eq(zz**4+3*zz**2+2, 0) for zz in (I, -I, I*sp.sqrt(2), -I*sp.sqrt(2))))
ok("ex7b: z=i sqrt2: z^4=4, 3z^2=-6", eq((I*sp.sqrt(2))**4, 4) and eq(3*(I*sp.sqrt(2))**2, -6))

# ---- Exercises level A
ok("a1: 49", same_set(sqrts(49), {7, -7}))
ok("a1: -49", same_set(sqrts(-49), {7*I, -7*I}))
ok("a1: -12", same_set(sqrts(-12), {2*sp.sqrt(3)*I, -2*sp.sqrt(3)*I}) and eq((2*sp.sqrt(3)*I)**2, -12))
ok("a1: 0", same_set(sqrts(0), {0}))
ok("a1: -1/9", same_set(sqrts(-R(1,9)), {I/3, -I/3}))
for w, r, lab in [(8+6*I, 3+I, "a2.1"), (-3+4*I, 1+2*I, "a2.2"), (21-20*I, 5-2*I, "a2.3"), (-15-8*I, 1-4*I, "a2.4")]:
    ok(f"{lab}: sqrt {w}", same_set(sqrts(w), {r, -r}) and eq(r**2, w))
ok("a3.1", same_set(sp.solve(z**2+16, z), {4*I, -4*I}))
ok("a3.2", same_set(sp.solve(z**2-6*z+10, z), {3+I, 3-I}))
ok("a3.3", same_set(sp.solve(z**2+2*z+2, z), {-1+I, -1-I}))
ok("a3.4", same_set(sp.solve(2*z**2-2*z+5, z), {R(1,2)+R(3,2)*I, R(1,2)-R(3,2)*I}))
ok("a3.5", same_set(sp.solve(z**2+z+1, z), {-R(1,2)+sp.sqrt(3)/2*I, -R(1,2)-sp.sqrt(3)/2*I}))
ok("a3 discriminants", (36-40, 4-8, 4-40, 1-4) == (-4, -4, -36, -3))
k = sp.Symbol('k', real=True)
ok("a4.1: k=5", same_set(sp.solve(z**2-2*z+5, z), {1+2*I, 1-2*I}))
ok("a4.2: Delta=4-4k, real iff k<=1", sp.expand((-2)**2-4*k) == 4-4*k and sp.solve(4-4*k >= 0, k) == (k <= 1))
ok("a4.2: k=1 double root 1", sp.solve(z**2-2*z+1, z) == [1])
ok("a4.3: k=2 gives 1±i", same_set(sp.solve(z**2-2*z+2, z), {1+I, 1-I}) and
   all(is_root(zz, (1,-2,10)) for zz in (1+3*I, 1-3*I)))  # k=10 -> 1±i sqrt9
ok("a5.1", sp.expand((z-(3+2*I))*(z-(3-2*I))) == z**2-6*z+13)
ok("a5.2", sp.expand((z-5*I)*(z+5*I)) == z**2+25)
ok("a5.3", eq(sp.expand((z-I)*(z-(2-I))), z**2-2*z+(1+2*I)) and eq(I**2-2*I+1+2*I, 0) and eq((2-I)**2-2*(2-I)+1+2*I, 0))

# ---- Level B
for w, r, lab in [(7+24*I, 4+3*I, "b1.1"), (18*I, 3+3*I, "b1.2"), (2*I, 1+I, "b1.3"), (-3-4*I, 1-2*I, "b1.4")]:
    ok(f"{lab}: sqrt {w}", same_set(sqrts(w), {r, -r}) and eq(r**2, w))
ok("b2: Delta=-8+6i", eq((5+I)**2-4*(8+I), -8+6*I))
ok("b2: (1+3i)^2", eq((1+3*I)**2, -8+6*I))
ok("b2: roots 3+2i, 2-i", all(is_root(zz, (1, -(5+I), 8+I)) for zz in (3+2*I, 2-I)))
ok("b2: Vieta", eq((3+2*I)+(2-I), 5+I) and eq((3+2*I)*(2-I), 8+I))
ok("b3: Delta=-16", eq((2*I)**2-12, -16))
ok("b3: roots i, -3i", all(is_root(zz, (1, 2*I, 3)) for zz in (I, -3*I)))
ok("b3: sympy", same_set(sp.solve(z**2+2*I*z+3, z), {I, -3*I}))
p, q = sp.symbols('p q', real=True)
e = sp.expand((1+2*I)**2 + p*(1+2*I) + q)
ok("b4: re/im parts", sp.re(e) == -3+p+q and sp.im(e) == 4+2*p)
ok("b4: p=-2,q=5", sp.solve([sp.re(e), sp.im(e)], [p, q]) == {p: -2, q: 5})
ok("b4: other root 1-2i", eq(2-(1+2*I), 1-2*I) and eq((1+2*I)*(1-2*I), 5))
ok("b4: roots of z^2-2z+5", same_set(sp.solve(z**2-2*z+5, z), {1+2*I, 1-2*I}))
ok("b5.1", same_set(sp.solve(z**4+5*z**2+4, z), {I, -I, 2*I, -2*I}))
ok("b5.2: t", same_set(sp.solve(t**2-6*t+25, t), {3+4*I, 3-4*I}) and 36-100 == -64)
ok("b5.2: z", same_set(sp.solve(z**4-6*z**2+25, z), {2+I, -2-I, 2-I, -2+I}))
ok("b5.2: (2-i)^2=3-4i", eq((2-I)**2, 3-4*I))

# b6, b7 (syllabus appendix 2, examples 1.5, 1.6, 2a)
ok("b6.5: z^2-1 has real coefficients, roots 1,-1 not conjugate to each other",
   same_set(sp.solve(z**2-1, z), {1, -1}) and sp.conjugate(sp.Integer(1)) != -1)
ok("b6.6: i z^2 - i = 0 has real roots 1,-1", same_set(sp.solve(I*z**2-I, z), {1, -1}))
ok("b7: other root 1-i, equation x^2-2x+2", sp.expand((z-(1+I))*(z-(1-I))) == z**2-2*z+2
   and same_set(sp.solve(z**2-2*z+2, z), {1+I, 1-I}))
bb, cc = sp.symbols('bb cc', real=True)
e7 = sp.expand((1+I)**2 + bb*(1+I) + cc)
ok("b7: second way, parts (b+c) and (2+b) give b=-2, c=2",
   sp.re(e7) == bb+cc and sp.im(e7) == bb+2 and sp.solve([sp.re(e7), sp.im(e7)], [bb, cc]) == {bb: -2, cc: 2})

# ---- Level C
w0 = 3+4*I; z0 = 2+I
ok("c1: instance z0, -z0", eq(z0**2, w0) and eq((-z0)**2, w0) and sp.simplify(z0+z0) != 0)
ok("c1: factorization", sp.expand((z-z0)*(z+z0)) == sp.expand(z**2-z0**2))
zz1 = (-b+s_)/(2*a); zz2 = (-b-s_)/(2*a)
ok("c2.1: sum", sp.simplify(zz1+zz2 + b/a) == 0)
ok("c2.1: product", sp.simplify(sp.expand(zz1*zz2).subs(s_**2, b**2-4*a*c) - c/a) == 0)
ar, br, cr = sp.symbols('ar br cr', real=True)
ok("c2.2: (i sqrt(-D))^2 = D", sp.simplify((I*sp.sqrt(-(4-4*5)))**2 - (4-4*5)) == 0)
ok("c2.2: numeric instance 1,−2,5", is_root(1+2*I, (1,-2,5)) and is_root(1-2*I, (1,-2,5)))
ok("c3.1: other root 1-i", eq((2+2*I)-(1+3*I), 1-I))
kk = sp.expand((1+3*I)*(1-I))
ok("c3.1: k=4+2i", eq(kk, 4+2*I))
ok("c3.1: root check", is_root(1+3*I, (1, -(2+2*I), 4+2*I)) and is_root(1-I, (1, -(2+2*I), 4+2*I)))
ok("c3.1: (1+3i)^2=-8+6i and -(2+2i)(1+3i)=4-8i", eq((1+3*I)**2, -8+6*I) and eq(-(2+2*I)*(1+3*I), 4-8*I))
ok("c3.2: k=2i double root", eq((2+2*I)**2, 8*I) and eq(8*I/4, 2*I) and is_root(1+I, (1, -(2+2*I), 2*I))
   and eq((1+I)**2, 2*I))
ok("c3.2: sympy", sp.solve(z**2-(2+2*I)*z+2*I, z) == [1+I])
ok("c3.3: factorization", sp.expand((z-2)*(z-2*I)) == sp.expand(z**2-(2+2*I)*z+4*I))

# ---- Common mistakes
ok("m2: (2i)(3i)=-6", eq(2*I*3*I, -6))
ok("m5: (2-3i)^2 != -5+12i", not eq((2-3*I)**2, -5+12*I))
ok("m12: 1^2!=i, i^2!=i", not eq(1, I) and not eq(I**2, I))

# ---- Comprehension check
ok("q1", same_set(sp.solve(z**2+36, z), {6*I, -6*I}))
ok("q2: sqrt(-7+24i)=±(3+4i)", same_set(sqrts(-7+24*I), {3+4*I, -3-4*I}) and eq((3+4*I)**2, -7+24*I))
ok("q3: z^2-2z+17", same_set(sp.solve(z**2-2*z+17, z), {1+4*I, 1-4*I}) and 4-68 == -64)
ok("q4: Delta=-2i", eq((1+3*I)**2 - 4*(-2+2*I), -2*I))
ok("q4: roots 1+i, 2i", all(is_root(zz, (1, -(1+3*I), -2+2*I)) for zz in (1+I, 2*I)))
ok("q4: Vieta", eq((1+I)+2*I, 1+3*I) and eq((1+I)*(2*I), -2+2*I))
ok("q5: z^2-4z+5", sp.expand((z-(2-I))*(z-(2+I))) == z**2-4*z+5)
ok("q7: z^4-16", same_set(sp.solve(z**4-16, z), {2, -2, 2*I, -2*I}))

print(f"\n{count} checks passed")
