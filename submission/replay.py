"""High-precision checks on fixed-end action differences and periodic Hessians."""
import mpmath as mp
mp.mp.dps=110
D=mp.mpf(2)**-100
r=mp.mpf('1.5')
pi=mp.pi
def quant(x,d):
    co=mp.cospi(2*x)
    si=mp.sinpi(2*x)
    v=(co/2-mp.mpf('.25'))/(mp.mpf('1.25')-co)
    vx=-mp.mpf('.75')*pi*si/(mp.mpf('1.25')-co)**2
    u=d-r
    h=-mp.expm1(-u*u)
    hp=2*u*mp.exp(-u*u)
    return h*v,hp*v,h*vx

def pin(n,m,s):
    c=mp.mpf(m)/n
    X=[s+t*c for t in range(n+1)]
    Y=X[:]
    for _ in range(5):
        d=[Y[i+1]-Y[i] for i in range(n)]
        vals=[quant(Y[i],d[i]) for i in range(n)]
        g=[vals[i-1][1]-vals[i][1]+vals[i][2] for i in range(1,n)]
        err=max(abs(d[i-1]-d[i]+D*g[i-1]) for i in range(1,n))
        if err < mp.mpf('1e-94'):
            assert sum((di-r)**2 for di in d)<1/mp.mpf(n)
            return sum((di-c)**2/2 for di in d)+D*sum(v[0] for v in vals)
        # Solve the Dirichlet second difference by summing increments.
        inc=-D*sum((n-i)*g[i-1] for i in range(1,n))/n
        t=mp.mpf(0)
        for i in range(1,n):
            t+=inc
            Y[i]=X[i]+t
            inc+=D*g[i-1]
    raise ArithmeticError('fixed-end residual')

print('n  direction   pinned difference    ratio to leading term')
for n in (3,5,9,17,33,51,67):
    for sign in (-1,1):
        m=(3*n+sign)//2
        diff=pin(n,m,0)-pin(n,m,mp.mpf(1)/(2*n))
        h=-mp.expm1(-mp.mpf(1)/(4*n*n))
        leading=D*2*n*h*mp.mpf(2)**(-n)/(1-mp.mpf(2)**(-2*n))
        assert diff>D/(4*n*2**n)-D**2*n*(2+13*n)**2/2>0
        assert abs(diff-leading)<D**2*n*(2+13*n)**2/2
        print(n,sign,mp.nstr(diff,11),mp.nstr(diff/leading,9))

# The Hessian of the one-step principal action comes from the transfer matrix.
# Test both stationary phases, including the single-edge and double-edge cases.
for q in range(1,41):
    for scale in (mp.mpf('.75'),mp.mpf(1)):
        a=mp.mpf('1e-10')*scale*mp.exp(-q)
        L=2*pi*q*mp.sqrt(a)
        for phase in (0,1):
            C,S=(mp.cosh(L),mp.sinh(L)/L) if phase==0 else (mp.cos(L),mp.sin(L)/L)
            hess=[2*(C-mp.cospi(mp.mpf(2)*j/q))/S for j in range(q)]
            assert sum(x<0 for x in hess)==phase and all(hess)
            determinant=mp.fprod(hess)
            tr=2*(mp.cos(q*L) if phase else mp.cosh(q*L))
            assert mp.almosteq(determinant*S**q,tr-2,rel_eps=mp.mpf('1e-75'))
print('160 periodic Hessian index and monodromy determinant checks passed.')
