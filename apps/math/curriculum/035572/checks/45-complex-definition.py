"""Checks for lesson 45 (complex numbers: definition and four operations).
Run: python3 -I 45-complex-definition.py   (from the course folder: python3 -I checks/45-complex-definition.py)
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
def cx(e):
    e = sp.expand(sp.simplify(e))
    return sp.re(e), sp.im(e)

# ---- Explanation
ok("expl: (3+2i)+(1-5i)=4-3i", eq((3+2*I)+(1-5*I), 4-3*I))
ok("expl: (3+2i)-(1-5i)=2+7i", eq((3+2*I)-(1-5*I), 2+7*I))
ok("expl: (3+2i)(1-5i)=13-13i", eq((3+2*I)*(1-5*I), 13-13*I))
a,b,c,d = sp.symbols('a b c d', real=True)
ok("expl: product formula", eq((a+b*I)*(c+d*I), (a*c-b*d)+(a*d+b*c)*I))
ok("expl: (c+di)(c-di)=c^2+d^2", eq((c+d*I)*(c-d*I), c**2+d**2))
ok("expl: division formula", eq((a+b*I)/(c+d*I), ((a*c+b*d)+(b*c-a*d)*I)/(c**2+d**2)))
ok("expl: 1/i=-i", eq(1/I, -I))
ok("expl: i^3=-i, i^4=1", eq(I**3, -I) and eq(I**4, 1))
ok("expl: 2027=4*506+3 and i^2027=-i", 2027 == 4*506+3 and eq(I**2027, -I))
ok("expl: i^-1=i^3", eq(I**-1, I**3))
ok("expl: (a+bi)^2", eq((a+b*I)**2, a**2-b**2+2*a*b*I))
ok("expl: Z-table 1/(3+4i)", eq(1/(3+4*I), R(3,25)-R(4,25)*I))

# ---- Solved examples
z1, z2 = 3+2*I, 1-5*I
ok("ex1b: sum", eq(z1+z2, 4-3*I))
ok("ex1b: diff", eq(z1-z2, 2+7*I))
ok("ex1b: 2z1-z2", eq(2*z1-z2, 5+9*I))
ok("ex1b: product", eq(z1*z2, 13-13*I))
ok("ex2a: i^2027=-i", eq(I**2027, -I))
ok("ex2b: sum of four powers =0", eq(I**50+I**51+I**52+I**53, 0))
ok("ex2b: residues", [50%4,51%4,52%4,53%4] == [2,3,0,1])
ok("ex2c: 1/i=-i", eq(1/I, -I))
ok("ex2c: i^-3=i", eq(I**-3, I))
ok("ex3a: (5+i)/(2-i)=(9+7i)/5", eq((5+I)/(2-I), (9+7*I)/5))
ok("ex3a: check by multiplication", eq((R(9,5)+R(7,5)*I)*(2-I), 5+I))
ok("ex3b: 1/(3+4i)", eq(1/(3+4*I), R(3,25)-R(4,25)*I))
x, y = sp.symbols('x y', real=True)
sol = sp.solve([2*x-y-4, x+3*y-9], [x, y])
ok("ex4a: x=3,y=2", sol == {x:3, y:2})
zz = (4-3*I)/(1+2*I)
ok("ex4b: z=(-2-11i)/5", eq(zz, (-2-11*I)/5))
ok("ex4b: check", eq((1+2*I)*(-R(2,5)-R(11,5)*I), 4-3*I))
ok("ex5 (bagrut): z2=-2+5i", eq((-19+4*I)/(2+3*I), -2+5*I))
ok("ex5: check product", eq((2+3*I)*(-2+5*I), -19+4*I))
ok("ex6a: (1+i)^2=2i", eq((1+I)**2, 2*I))
ok("ex6a: (1+i)^4=-4", eq((1+I)**4, -4))
ok("ex6a: (1+i)^8=16", eq((1+I)**8, 16))
zs = sp.symbols('zs')
f = lambda t: t**2-2*t+2
ok("ex6b: f(1+i)=0", eq(f(1+I), 0))
ok("ex6b: f(1-i)=0", eq(f(1-I), 0))
ok("ex6b: (1-i)^2=-2i", eq((1-I)**2, -2*I))

# ---- Exercises
Z1, Z2 = 3-4*I, -1+2*I
ok("a1: sum", eq(Z1+Z2, 2-2*I))
ok("a1: diff", eq(Z1-Z2, 4-6*I))
ok("a1: 2z1-3z2", eq(2*Z1-3*Z2, 9-14*I))
ok("a1: product", eq(Z1*Z2, 5+10*I))
ok("a2: i^7=-i", eq(I**7, -I))
ok("a2: i^100=1", eq(I**100, 1))
ok("a2: i^(4n+3)=-i for n=0..9", all(eq(I**(4*n+3), -I) for n in range(10)))
ok("a2: i^-1=-i", eq(I**-1, -I))
s = sp.solve([x+2-7, y-1-3], [x, y])
ok("a3.1: x=5,y=4", s == {x:5, y:4})
s = sp.solve([2*x+y-7, x-y+1], [x, y])
ok("a3.2: x=2,y=3", s == {x:2, y:3})
k = sp.symbols('k', real=True)
ok("a3.3: real iff k=2", sp.solve(2*k-4, k) == [2])
ok("a3.3: pure imaginary k=3, im=2", sp.solve(k-3, k) == [3] and (2*3-4) == 2)
ok("a4.1", eq(1/I, -I))
ok("a4.2", eq(1/(1+I), R(1,2)-R(1,2)*I))
ok("a4.3", eq((3+I)/(1-I), 1+2*I))
ok("a4.4", eq((2-3*I)/(4+I), (5-14*I)/17))
ok("a5: 4<7 true and 3<5 true", 4 < 7 and 3 < 5)
ok("b1.1", eq((1+2*I)*(3-I)-(2-I)**2, 2+9*I))
ok("b1.1 parts", eq((1+2*I)*(3-I), 5+5*I) and eq((2-I)**2, 3-4*I))
ok("b1.2", eq((1+I)**3, -2+2*I))
ok("b1.3", eq((1-I)**2*(1+I)**2, 4))
zb = (1+3*I)/(2-I)
ok("b2.1: z=(-1+7i)/5", eq(zb, (-1+7*I)/5))
ok("b2.2: 1/z=(-1-7i)/10", eq(1/zb, (-1-7*I)/10))
ok("b2.3: z*(1/z)=1", eq(zb*(-1-7*I)/10, 1))
ok("b3.1: z=2", eq((4+I-3*I)/(2-I), 2) and eq((2-I)*2+3*I, 4+I))
Z = sp.symbols('Z')
ok("b3.2: z=-3-2i", sp.simplify(sp.solve(Z-(3-2*I)-2*Z-4*I, Z)[0] - (-3-2*I)) == 0)
m = sp.symbols('m', real=True)
P = sp.expand((m+2*I)*(3-m*I))
ok("b4: product=5m+(6-m^2)i", eq(P, 5*m+(6-m**2)*I))
ok("b4.1: real iff m=±sqrt6", set(sp.solve(6-m**2, m)) == {sp.sqrt(6), -sp.sqrt(6)})
ok("b4.2: pure imaginary m=0 gives 6i", sp.solve(5*m, m) == [0] and eq(P.subs(m, 0), 6*I))
ok("b5.1: S=0", eq(sum(I**n for n in range(2028)), 0) and 2028 == 4*507)
ok("b5.2: 2-2i", eq(I+2*I**2+3*I**3+4*I**4, 2-2*I))
# g1 (bagrut 2023B Q3a): z3=z1 q^2, z1^3=z3 => z1(z1^2-q^2)=0
q = sp.symbols('q')
w = sp.symbols('w')
ok("g1: factorization z1^3-z1q^2 = z1(z1-q)(z1+q)", eq(w**3-w*q**2, w*(w-q)*(w+q)))
for z0 in [1+I, 2+3*I, R(1,2)+4*I]:
    ok(f"g1: numeric q=±z1 satisfies z1^3=z1 q^2 for z1={z0}",
       eq(z0**3, z0*z0**2) and eq(z0**3, z0*(-z0)**2))
ok("g2: u=u(wu')=(uw)u'=u' symbolic instance", eq((1/(2+I)), (2-I)/5) and eq((2+I)*(2-I)/5, 1))
t = sp.symbols('t', real=True)
zt = sp.simplify((1+t*I)/(1-t*I))
re_t, im_t = sp.re(sp.expand_complex(zt)), sp.im(sp.expand_complex(zt))
ok("g3.1: real part", sp.simplify(re_t - (1-t**2)/(1+t**2)) == 0)
ok("g3.1: imag part", sp.simplify(im_t - 2*t/(1+t**2)) == 0)
ok("g3.2: real iff t=0", sp.solve(2*t, t) == [0])
ok("g3.2: pure imaginary t=±1, imag nonzero", set(sp.solve(1-t**2, t)) == {1, -1}
   and sp.simplify(2*1/(1+1)) != 0)
ok("g3.2: z(1)=i and z(-1)=-i", eq((1+I)/(1-I), I) and eq((1-I)/(1+I), -I))
ok("g3.3: sum of squares =1", sp.simplify(((1-t**2)/(1+t**2))**2+(2*t/(1+t**2))**2 - 1) == 0)

# ---- Common mistakes
ok("mistake 3: (2+3i)(1+i)=-1+5i", eq((2+3*I)*(1+I), -1+5*I))
ok("mistake 9: i^10=-1", eq(I**10, -1) and 10 % 4 == 2)
ok("mistake 6: (a+bi)/(c+di) != a/c+(b/d)i example", not eq((1+I)/(1+2*I), 1+R(1,2)*I))

# ---- Comprehension check
ok("q2: (2+i)(3-2i)=8-i", eq((2+I)*(3-2*I), 8-I))
ok("q3: i^43=-i", 43 == 4*10+3 and eq(I**43, -I))
ok("q4: 1/(1+i)", eq(1/(1+I), R(1,2)-R(1,2)*I))
s = sp.solve([x+y-6, x-y-2], [x, y])
ok("q5: x=4,y=2", s == {x:4, y:2})

# ---- Order proof sanity: i^2=(-i)^2=-1
ok("order: i^2=(-i)^2=-1", eq(I**2, -1) and eq((-I)**2, -1))

# ---- Added in review: answers that had no assertion behind them
def kind(z):
    r, im = cx(z)
    return (r, im, "real" if im == 0 else ("pure" if r == 0 else "mixed"))
ok("expl table: parts of 3+4i, 3-4i, -1/2+i, 5i, 7, 0",
   [kind(v)[:2] for v in (3+4*I, 3-4*I, -R(1,2)+I, 5*I, sp.Integer(7), sp.Integer(0))]
   == [(3,4), (3,-4), (-R(1,2),1), (0,5), (7,0), (0,0)])
ok("ex1a: classification table",
   [kind(v) for v in (3-2*I, sp.Integer(5), -7*I, I, sp.Integer(0))]
   == [(3,-2,"mixed"), (5,0,"real"), (0,-7,"pure"), (0,1,"pure"), (0,0,"real")])
ok("ex2c: i^-3 * i^3 = i*(-i) = 1", eq(I**-3*I**3, 1) and eq(I*(-I), 1))
ok("ex4a: substitution check", 2*3-2 == 4 and 3+3*2 == 9)
ok("a3.3: k=2 -> real (-1), k=3 -> pure imaginary (2i)",
   kind((2-3)+(2*2-4)*I) == (-1,0,"real") and kind((3-3)+(2*3-4)*I) == (0,2,"pure"))
ok("b3.2: both sides equal -6", eq((-3-2*I)-(3-2*I), -6) and eq(2*(-3-2*I)+4*I, -6))
ok("b4.1: m=sqrt6 gives 5*sqrt6, m=-sqrt6 gives -5*sqrt6 (real)",
   eq(P.subs(m, sp.sqrt(6)), 5*sp.sqrt(6)) and eq(P.subs(m, -sp.sqrt(6)), -5*sp.sqrt(6)))
ok("b4.2: m=0 is the only root of 5m and 6-m^2 != 0 there", (6-m**2).subs(m, 0) == 6)
ok("g1: z1^2=q^2 has only q=±z1 (solve)", set(sp.solve(w**2-q**2, q)) == {w, -w})
ok("g3.2: z(0)=1", eq((1+0*I)/(1-0*I), 1))
ok("quiz1: parts of -3+4i and 5i", kind(-3+4*I)[:2] == (-3,4) and kind(5*I)[:2] == (0,5))
ok("quiz7 / zero-product: z*w=0, w!=0 => z=0 (solve instance)",
   sp.solve(Z*(2-3*I), Z) == [0])
ok("mistake 4: (a+bi)^2 != a^2+b^2 i^2 in general", not eq((1+I)**2, 1+I**2))
ok("order: (-1)(-1)=1 and 1+(-1)=0", (-1)*(-1) == 1 and 1+(-1) == 0)

print(f"\n{count} checks passed")
