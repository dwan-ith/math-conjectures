"""Arb and exact-integer checks supporting the proposed proof in proof.md.

This is not a Lean formalization of the analytic argument.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / '.research-deps'))
from flint import fmpz_series, fmpz_poly, arb, acb, acb_poly, ctx
from math import isqrt


def shift(series, n, precision):
    return fmpz_series([0]*n + series.coeffs()[:precision-n], prec=precision)


def theta(a, precision):
    value = fmpz_series([1], prec=precision)-a
    derivative = fmpz_series([-1], prec=precision)
    power = a
    largest = (1+isqrt(1+8*(precision-1)))//2
    for k in range(2, largest+1):
        offset = k*(k-1)//2
        derivative += (-1)**k * k * shift(power, offset, precision)
        power *= a
        value += (-1)**k * shift(power, offset, precision)
    return value, derivative


def exact_root(precision, second=False):
    a = fmpz_series([1], prec=1)
    current = 1
    while current < precision:
        current = min(2*current, precision)
        ctx.cap = current
        a = fmpz_series(a.coeffs(), prec=current)
        f, df = theta(a, current)
        if second:
            f, df = a*f-fmpz_series([0,1], prec=current), f+a*df
        a -= f/df
    return a


def symmetric_coefficients(degree):
    precision = degree+1
    a = exact_root(precision)
    c = exact_root(precision, second=True)
    s = shift(a, 1, precision)+c
    d = s*s-4*shift(a*c, 1, precision)
    return a, s, d


def certify_analytic_data(degree=512, samples=2048):
    ctx.prec = 160
    a, s, d = symmetric_coefficients(degree)
    assert theta(a,degree+1)[0].length() == 0
    c = s-shift(a,1,degree+1)
    assert (c*theta(c,degree+1)[0]-fmpz_series([0,1],prec=degree+1)).length() == 0
    dc = d.coeffs()
    polynomial = acb_poly(dc)
    radius = arb(8)/25
    outer = arb(1)/3
    t = radius/outer
    tail = 12*t**(degree+1)/(1-t)
    derivative = sum(k*abs(arb(dc[k]))*radius**(k-1) for k in range(1,len(dc)))
    derivative += 12/outer*t**degree*((degree+1)/(1-t)+t/(1-t)**2)
    step = 2*arb.pi()/samples
    motion = derivative*radius*step
    values = [polynomial(acb(0,step*k).exp()*radius) for k in range(samples)]
    assert all(v.abs_lower() > motion+tail for v in values)
    winding_angle = sum((values[(k+1)%samples]/values[k]).arg() for k in range(samples))
    winding = winding_angle/(2*arb.pi())
    assert winding.contains(1) and winding.lower() > arb('0.99') and winding.upper() < arb('1.01')

    # D has one zero inside radius; opposite real signs enclose that zero.
    lo = arb('0.3092493386000')
    hi = arb('0.3092493386002')
    def real_value(x):
        return polynomial(acb(x)).real
    def real_tail(x):
        return 12*(3*x)**(degree+1)/(1-3*x)
    assert real_value(lo) > real_tail(lo)
    assert real_value(hi) < -real_tail(hi)
    rho = (lo+hi)/2 + arb(0, (hi-lo)/2)
    # h_j = [z^j] sqrt(D(rho*z)/(1-z)).
    h = [arb(1)]
    partial = arb(1)
    rho_power = arb(1)
    for n in range(1,degree+1):
        rho_power *= rho
        partial += arb(dc[n])*rho_power
        h.append((partial-sum(h[j]*h[n-j] for j in range(1,n)))/2)
    r = arb(31)/32
    tail0 = 20*r**(degree+1)/(1-r)
    tail1 = 20*r**(degree+1)*((degree+1)/(1-r)+r/(1-r)**2)
    mass = sum(abs(v) for v in h)+tail0
    first_moment = sum(j*abs(v) for j,v in enumerate(h))+tail1
    at_one = sum(h)
    assert mass < 2
    assert first_moment < 2
    assert at_one-tail0 > arb(7)/5
    print('winding',winding,'rho',rho,flush=True)
    print('mass bound',mass,'first moment bound',first_moment,
          'G(rho) lower',at_one-tail0,flush=True)
    return {
        'degree': degree, 'samples': samples, 'working_precision_bits': ctx.prec,
        'winding': str(winding), 'rho': str(rho),
        'mass_upper_enclosure': str(mass),
        'first_moment_upper_enclosure': str(first_moment),
        'G_rho_lower_enclosure': str(at_one-tail0),
        'discriminant_coefficients': list(map(int,dc)),
    }


def certify_finite_range(limit=4001):
    a = exact_root(limit+1)
    residual,_ = theta(a,limit+1)
    assert residual.length() == 0
    from explore import coefficients
    assert list(map(int,a.coeffs()[:129])) == coefficients(128)
    gaps = [a[n-1]*a[n+1]-a[n]*a[n] for n in range(1,limit)]
    assert all(gap >= 0 for gap in gaps)
    equalities = [n for n,gap in enumerate(gaps,1) if gap == 0]
    assert equalities == [2]
    digest = hashlib.sha256('\n'.join(str(v) for v in a.coeffs()).encode()).hexdigest()
    print(f'Finite range 1..{limit-1}: PASS; equality only at 2.',flush=True)
    return {'coefficient_degree':limit,'checked_indices':[1,limit-1],
            'equalities':equalities,'coefficient_sha256':digest}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O: assertions are certificate checks.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--analytic-only',action='store_true')
    args = parser.parse_args()
    report = certify_analytic_data()
    Path('analytic_certificate.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    if not args.analytic_only:
        report = certify_finite_range()
        Path('finite_certificate.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
