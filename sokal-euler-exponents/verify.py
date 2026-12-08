"""Certificates for the proposed proof of Sokal's Conjecture 1.4.

Uses the shared root-series implementation from sokal-log-convexity, but does
not assume its log-convexity conclusion. See proof.md for the analytic bridge.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

SHARED = Path(__file__).resolve().parent.parent/'sokal-log-convexity'
sys.path.insert(0,str(SHARED))
from analytic_certificate import (symmetric_coefficients, exact_root, theta,
                                  shift, certify_analytic_data)
from flint import arb, acb, acb_poly, arb_series, fmpz_series, ctx


def analytic():
    # Recheck the shared discriminant zero count and its analytic square root.
    certify_analytic_data()
    degree = 769
    ctx.prec = 192
    a,s,d = symmetric_coefficients(degree)
    c = s-shift(a,1,degree+1)
    q = a*c  # Q=P/q in the proof; this variable is a series, not the argument.
    radius = arb(8)/25
    t = 3*radius
    def tail(bound):
        return bound*t**(degree+1)/(1-t)
    def derivative_tail(bound):
        return 3*bound*t**degree*((degree+1)/(1-t)+t/(1-t)**2)
    sbound = sum(k*abs(arb(s[k]))*radius**(k-1) for k in range(1,degree+1))+derivative_tail(4)
    dbound = sum(k*abs(arb(d[k]))*radius**(k-1) for k in range(1,degree+1))+derivative_tail(12)
    qbound = sum(k*abs(arb(q[k]))*radius**(k-1) for k in range(1,degree+1))+derivative_tail(9)
    qchange = sum(abs(arb(q[k]))*radius**k for k in range(1,degree+1))+tail(9)
    assert sbound < 3 and dbound < 8 and qbound < 5 and qchange < arb(3)/4
    polynomial = acb_poly(d.coeffs())
    step = 2*arb.pi()/2048
    for k in range(2048):
        value = polynomial(radius*acb(0,step*k).exp())
        assert value.abs_lower() > arb(1)/16+dbound*radius*step+tail(12)
    rho = arb('0.3092493386001 +/- 0.0000000000001')
    S = arb_series([arb(s[k])*rho**k for k in range(degree+1)],prec=degree+1)
    D = arb_series([arb(d[k])*rho**k for k in range(degree+1)],prec=degree+1)
    Q = arb_series([arb(q[k])*rho**k for k in range(degree+1)],prec=degree+1)
    G = (D/arb_series([1,-1],prec=degree+1)).sqrt()
    V = (2*S.derivative()*D-S*D.derivative())/(8*rho*Q*G)
    assert V.prec == 769
    r = arb(31)/32
    tail0 = 512*r**769/(1-r)
    tail1 = 512*r**769*(769/(1-r)+r/(1-r)**2)
    mass = sum(abs(v) for v in V.coeffs())+tail0
    moment = sum(k*abs(V[k]) for k in range(769))+tail1
    value = sum(V.coeffs())
    assert mass < 1 and moment < 1
    assert value-tail0 > arb(499)/1000 and value+tail0 < arb(501)/1000
    print('NEW ANALYTIC CERTIFICATE: PASS',flush=True)
    print('V mass:',mass,'first moment:',moment,'value:',value,flush=True)
    return {'degree':degree,'precision_bits':ctx.prec,'V_mass_bound':str(mass),
            'V_first_moment_bound':str(moment),'V_value_enclosure':str(value),
            'V_value_tail_bound':str(tail0),
            'derivative_bounds':{'S':str(sbound),'D':str(dbound),'Q':str(qbound)},
            'Q_nonconstant_bound':str(qchange)}


def finite(limit=4004):
    a = exact_root(limit+1)
    assert theta(a,limit+1)[0].length() == 0
    derivative = fmpz_series([(k+1)*a[k+1] for k in range(limit)],prec=limit)
    logarithmic = shift(derivative/a,1,limit+1)
    remainder = [int(logarithmic[k]) for k in range(limit+1)]
    c = [0]*(limit+1)
    for n in range(1,limit+1):
        assert remainder[n]%n == 0
        c[n] = remainder[n]//n
        for multiple in range(2*n,limit+1,n):
            remainder[multiple] -= n*c[n]
    assert c[1:15] == [1,1,2,4,10,23,61,157,426,1163,3253,9172,26236,75634]
    # Independently reconstruct every logarithmic-derivative coefficient.
    reconstructed = [0]*(limit+1)
    for n in range(1,limit+1):
        for multiple in range(n,limit+1,n):
            reconstructed[multiple] += n*c[n]
    assert reconstructed == [int(logarithmic[k]) for k in range(limit+1)]
    differences = c[1:]
    equalities = {}
    for order in range(5):
        assert all(x >= 0 for x in differences)
        equalities[order] = [n for n,x in enumerate(differences,1) if x == 0]
        if order in (0,2):
            assert not equalities[order]
        differences = [y-x for x,y in zip(differences,differences[1:])]
    assert equalities == {0:[],1:[1],2:[],3:[1],4:[2]}
    digest = hashlib.sha256('\n'.join(map(str,c[1:])).encode()).hexdigest()
    print('FINITE DIFFERENCES THROUGH n=4000: PASS;',equalities,flush=True)
    return {'coefficient_degree':limit,'common_checked_indices':[1,4000],
            'equalities':equalities,'exponent_sha256':digest,'first_100':c[1:101]}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O.')
    parser = argparse.ArgumentParser()
    parser.add_argument('--analytic-only',action='store_true')
    args = parser.parse_args()
    result = analytic()
    Path('analytic_certificate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    if not args.analytic_only:
        result = finite()
        Path('finite_certificate.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
