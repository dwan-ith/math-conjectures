"""Exact baseline for Sokal's Conjecture 1.6 (2011/2012).

Finite verification is not a proof. All calculations use Python integers.
"""
import argparse
import json
from math import isqrt
from pathlib import Path


def coefficients(limit):
    """Solve Theta(-A(q),q)=0 coefficient by coefficient.

    a[n] = sum_{k>=2} (-1)^k [q^(n-k(k-1)/2)] A(q)^k.
    All powers used on the right depend only on earlier coefficients.
    """
    largest = (1 + isqrt(1 + 8*limit)) // 2
    powers = [[1] + [0]*limit for _ in range(largest+1)]
    a = powers[1]
    for n in range(1, limit+1):
        a[n] = sum((-1)**k * powers[k][n-k*(k-1)//2]
                   for k in range(2, largest+1) if k*(k-1)//2 <= n)
        for k in range(2, largest+1):
            powers[k][n] = sum(a[j]*powers[k-1][n-j] for j in range(n+1))
    return a


def multiply(a, b, limit):
    result = [0]*(limit+1)
    for i, x in enumerate(a):
        for j, y in enumerate(b[:limit+1-i]):
            result[i+j] += x*y
    return result


def check_defining_equation(a):
    """Independent polynomial multiplication, without the stored power table."""
    limit = len(a)-1
    power = [1] + [0]*limit
    residual = [0]*(limit+1)
    k = 0
    while k*(k-1)//2 <= limit:
        shift = k*(k-1)//2
        for n in range(shift, limit+1):
            residual[n] += (-1)**k * power[n-shift]
        power = multiply(power, a, limit)
        k += 1
    assert not any(residual)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--limit', type=int, default=256)
    parser.add_argument('--output', default='baseline.json')
    args = parser.parse_args()
    if args.limit < 5:
        parser.error('--limit must be at least 5')
    a = coefficients(args.limit)
    assert a[:10] == [1, 1, 2, 4, 9, 21, 52, 133, 351, 948][:len(a)]
    check_defining_equation(a)
    gaps = [a[n-1]*a[n+1]-a[n]**2 for n in range(1, args.limit)]
    # Shifted 3x3 Hankel determinant: a Stieltjes moment strengthening fails.
    determinant = (a[1]*(a[3]*a[5]-a[4]**2)
                   - a[2]*(a[2]*a[5]-a[3]*a[4])
                   + a[3]*(a[2]*a[4]-a[3]**2))
    assert determinant == -1
    result = {
        'status': 'FINITE CHECK ONLY; CONJECTURE UNSOLVED HERE',
        'coefficient_degree': args.limit,
        'checked_indices': [1, args.limit-1],
        'violations': [n for n, gap in enumerate(gaps, 1) if gap < 0],
        'equalities': [n for n, gap in enumerate(gaps, 1) if gap == 0],
        'shifted_hankel_3_determinant': determinant,
        'coefficients': a,
    }
    Path(args.output).write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(f'Equation verified through degree {args.limit}; '
          f'log-convexity violations: {result["violations"]}; '
          f'equality indices: {result["equalities"]}; '
          f'shifted Hankel determinant: {determinant}.')


if __name__ == '__main__':
    main()
