"""Standard-library-only interval and finite-prefix audit for Conjecture 1.4.

No saved certificate, floating point, FLINT or Arb is used. The full finite
range through n=4000 is checked separately by verify.py.
"""
import sys
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt

SHARED = Path(__file__).resolve().parent.parent/'sokal-log-convexity'
sys.path.insert(0,str(SHARED))
from explore import coefficients
from independent_certificate import Interval as I, SCALE, evaluate

ZERO,ONE = I.rational(0),I.rational(1)


def root_data(degree):
    largest = (1+isqrt(1+8*degree))//2
    powers = [[1]+[0]*degree for _ in range(largest+2)]
    c = powers[1]
    for n in range(1,degree+1):
        c[n] = (-sum(c[j]*c[n-j] for j in range(1,n))
                +sum((-1)**k*powers[k+1][n-k*(k-1)//2]
                     for k in range(2,largest+1) if k*(k-1)//2<=n)-int(n==1))
        for k in range(2,largest+2):
            powers[k][n] = sum(c[j]*powers[k-1][n-j] for j in range(n+1))
    a = coefficients(degree)
    s = [c[n]+(a[n-1] if n else 0) for n in range(degree+1)]
    q = [sum(a[j]*c[n-j] for j in range(n+1)) for n in range(degree+1)]
    d = [sum(s[j]*s[n-j] for j in range(n+1))-(4*q[n-1] if n else 0)
         for n in range(degree+1)]
    return a,s,d,q


def multiply(a,b,length):
    out = [ZERO]*length
    for j,x in enumerate(a[:length]):
        if x.lo == x.hi == 0:
            continue
        for k,y in enumerate(b[:length-j]):
            if y.lo != 0 or y.hi != 0:
                out[j+k] = out[j+k]+x*y
    return out


def inverse(a,length):
    assert a[0].lo == a[0].hi == SCALE
    out = [ONE]
    while len(out)<length:
        size = min(2*len(out),length)
        residual = [ZERO-v for v in multiply(a[:size],out,size)]
        residual[0] = residual[0]+I.rational(2)
        out = multiply(out,residual,size)
    return out


def check():
    degree = 769
    a,s,d,q = root_data(degree)
    radius = Q(8,25)
    t = 3*radius
    def tail(bound):
        return bound*t**(degree+1)/(1-t)
    def derivative_tail(bound):
        return 3*bound*t**degree*((degree+1)/(1-t)+t/(1-t)**2)
    for data,bound,target in ((s,4,3),(d,12,8),(q,9,5)):
        assert sum(k*abs(data[k])*radius**(k-1) for k in range(1,degree+1))+derivative_tail(bound)<target
    assert sum(abs(q[k])*radius**k for k in range(1,degree+1))+tail(9)<Q(3,4)
    error = tail(12)+sum(abs(d[k])*radius**k for k in range(21,degree+1))
    count = 512
    motion = 8*2*radius/count
    vertices = []
    for quadrant in range(4):
        for j in range(count):
            u = Q(j,count)
            z = (radius*(1-u*u)/(1+u*u),radius*2*u/(1+u*u))
            for _ in range(quadrant):
                z = (-z[1],z[0])
            value = evaluate(d[:21],z)
            assert value[0]**2+value[1]**2 > (Q(1,16)+motion+error)**2
            vertices.append(value)
    winding = 0
    for x,y in zip(vertices,vertices[1:]+vertices[:1]):
        cross = x[0]*y[1]-x[1]*y[0]
        if x[1]<=0<y[1] and cross>0:
            winding += 1
        elif y[1]<=0<x[1] and cross<0:
            winding -= 1
    assert winding == 1
    lo,hi = Q('0.3092493386000'),Q('0.3092493386002')
    for point,sign in ((lo,1),(hi,-1)):
        assert sign*evaluate(d,(point,Q(0)))[0] > 12*(3*point)**(degree+1)/(1-3*point)
    print('Independent boundary, zero count and root bracket: PASS.',flush=True)
    rho = I(I.rational(lo).lo,I.rational(hi).hi)
    rp = [ONE]
    for _ in range(degree):
        rp.append(rp[-1]*rho)
    S = [rp[k].times_integer(s[k]) for k in range(degree+1)]
    D = [rp[k].times_integer(d[k]) for k in range(degree+1)]
    QQ = [rp[k].times_integer(q[k]) for k in range(degree+1)]
    G = [ONE]
    partial = ONE
    for n in range(1,degree+1):
        partial = partial+D[n]
        square = ZERO
        for j in range(1,n):
            square = square+G[j]*G[n-j]
        G.append((partial-square).half())
    length = degree
    sp = [rp[k].times_integer((k+1)*s[k+1]) for k in range(length)]
    dp = [rp[k].times_integer((k+1)*d[k+1]) for k in range(length)]
    first,second = multiply(sp,D,length),multiply(S,dp,length)
    numerator = [x.times_integer(2)-y for x,y in zip(first,second)]
    denom_inverse = inverse(multiply(QQ,G,length),length)
    V = [v.half().half().half() for v in multiply(numerator,denom_inverse,length)]
    r = Q(31,32)
    tail0 = 512*r**length/(1-r)
    tail1 = 512*r**length*(length/(1-r)+r/(1-r)**2)
    assert Q(sum(v.absolute_upper() for v in V),SCALE)+tail0<1
    assert Q(sum(k*v.absolute_upper() for k,v in enumerate(V)),SCALE)+tail1<1
    assert Q(sum(v.lo for v in V),SCALE)-tail0>Q(499,1000)
    assert Q(sum(v.hi for v in V),SCALE)+tail0<Q(501,1000)
    for n in (4000,4001):
        assert 137600*n*n*(n+1)**2*31**(n//2)<32**(n//2)
    print('Independent normalized-factor and tail bounds: PASS.',flush=True)
    # Compute n*[q^n]log A without polynomial division or FLINT.
    tcoeff = [0]*(degree+1)
    for n in range(1,degree+1):
        tcoeff[n]=n*a[n]-sum(tcoeff[j]*a[n-j] for j in range(1,n))
    c=[0]*(degree+1)
    for n in range(1,degree+1):
        numerator=tcoeff[n]-sum(j*c[j] for j in range(1,n) if n%j==0)
        assert numerator%n==0
        c[n]=numerator//n
    row=c[1:]
    for order in range(5):
        assert all(v>=0 for v in row)
        if order in (0,2):
            assert all(v>0 for v in row)
        row=[y-x for x,y in zip(row,row[1:])]
    print('Independent finite-difference prefix through n=765: PASS.',flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O.')
    check()
