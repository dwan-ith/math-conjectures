"""Independent analytic-certificate checker using only Python's standard library.

Recomputes both root series by triangular integer recurrences. Uses rational
circle points, an exact polygon winding count, and outward-rounded dyadic
intervals. Neither FLINT, Arb, floating point, nor the saved certificate is used.
See proof.md for the analytic assumptions and the all-index argument.
"""
from fractions import Fraction as Q
from math import isqrt
from explore import coefficients


def discriminant(degree):
    largest = (1+isqrt(1+8*degree))//2
    powers = [[1]+[0]*degree for _ in range(largest+2)]
    c = powers[1]
    for n in range(1,degree+1):
        c[n] = (-sum(c[j]*c[n-j] for j in range(1,n))
                + sum((-1)**k*powers[k+1][n-k*(k-1)//2]
                      for k in range(2,largest+1) if k*(k-1)//2 <= n)
                - int(n==1))
        for k in range(2,largest+2):
            powers[k][n] = sum(c[j]*powers[k-1][n-j] for j in range(n+1))
    a = coefficients(degree)
    s = [c[n]+(a[n-1] if n else 0) for n in range(degree+1)]
    return [sum(s[j]*s[n-j] for j in range(n+1))
            -4*sum(a[j]*c[n-1-j] for j in range(n)) for n in range(degree+1)]


def complex_product(a,b):
    x,y = a
    u,v = b
    return x*u-y*v, x*v+y*u


def evaluate(coefficients,z):
    value = (Q(0),Q(0))
    for coefficient in reversed(coefficients):
        x,y = complex_product(value,z)
        value = (x+coefficient,y)
    return value


SCALE = 1 << 2048


class Interval:
    """Endpoints are integers divided by SCALE, always rounded outward."""
    def __init__(self,lo,hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi

    @classmethod
    def rational(cls,x):
        x = Q(x)*SCALE
        return cls(x.numerator//x.denominator,
                   -((-x.numerator)//x.denominator))

    def __add__(self,other):
        return Interval(self.lo+other.lo,self.hi+other.hi)

    def __sub__(self,other):
        return Interval(self.lo-other.hi,self.hi-other.lo)

    def __mul__(self,other):
        products = [a*b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return Interval(min(products)//SCALE,-((-max(products))//SCALE))

    def times_integer(self,n):
        return Interval(min(n*self.lo,n*self.hi),max(n*self.lo,n*self.hi))

    def half(self):
        return Interval(self.lo//2,-((-self.hi)//2))

    def absolute_upper(self):
        return max(abs(self.lo),abs(self.hi))


def check():
    degree = 512
    d = discriminant(degree)
    radius = Q(8,25)
    t = 3*radius
    tail = 12*t**(degree+1)/(1-t)
    derivative = sum(k*abs(d[k])*radius**(k-1) for k in range(1,degree+1))
    derivative += 36*t**degree*((degree+1)/(1-t)+t/(1-t)**2)
    assert derivative < 8
    # Retain only degree 20 for the circle evaluations; bound the discarded
    # coefficients explicitly, including the analytic tail after degree 512.
    error = tail+sum(abs(d[k])*radius**k for k in range(21,degree+1))
    per_quadrant = 256
    motion = 8*2*radius/per_quadrant
    vertices = []
    for quadrant in range(4):
        for j in range(per_quadrant):
            u = Q(j,per_quadrant)
            z = (radius*(1-u*u)/(1+u*u),radius*2*u/(1+u*u))
            for _ in range(quadrant):
                z = (-z[1],z[0])
            value = evaluate(d[:21],z)
            assert value[0]**2+value[1]**2 > (motion+error)**2
            vertices.append(value)
    winding = 0
    for a,b in zip(vertices,vertices[1:]+vertices[:1]):
        cross = a[0]*b[1]-a[1]*b[0]
        if a[1] <= 0 < b[1] and cross > 0:
            winding += 1
        elif b[1] <= 0 < a[1] and cross < 0:
            winding -= 1
    assert winding == 1
    print('Independent rational winding certificate: PASS.',flush=True)

    lo,hi = Q('0.3092493386000'),Q('0.3092493386002')
    def real_tail(x):
        return 12*(3*x)**(degree+1)/(1-3*x)
    assert evaluate(d,(lo,Q(0)))[0] > real_tail(lo)
    assert evaluate(d,(hi,Q(0)))[0] < -real_tail(hi)
    rho = Interval(Interval.rational(lo).lo,Interval.rational(hi).hi)
    one = Interval.rational(1)
    zero = Interval.rational(0)
    h = [one]
    power,partial = one,one
    for n in range(1,degree+1):
        power = power*rho
        partial = partial+power.times_integer(d[n])
        product_sum = zero
        for j in range(1,n):
            product_sum = product_sum+h[j]*h[n-j]
        h.append((partial-product_sum).half())
    r = Q(31,32)
    tail0 = 20*r**(degree+1)/(1-r)
    tail1 = 20*r**(degree+1)*((degree+1)/(1-r)+r/(1-r)**2)
    assert Q(sum(v.absolute_upper() for v in h),SCALE)+tail0 < 2
    assert Q(sum(j*v.absolute_upper() for j,v in enumerate(h)),SCALE)+tail1 < 2
    assert Q(sum(v.lo for v in h),SCALE)-tail0 > Q(7,5)
    for m in (4000,4001):
        assert 137600*m*m*(m+1)**2*31**(m//2) < 32**(m//2)
    print('Independent dyadic moment bounds and exact tail bases: PASS.',flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O: assertions are certificate checks.')
    check()
