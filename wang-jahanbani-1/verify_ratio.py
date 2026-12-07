"""Exact certificate checker. Uses Python's standard library only."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json


def spider(n, k):
    edges = []
    next_vertex = 1
    for leg in range(k):
        previous = 0
        for _ in range((n-1)//k + (leg < (n-1) % k)):
            edges.append((previous, next_vertex))
            previous = next_vertex
            next_vertex += 1
    return edges


def data(edges, n=15):
    neighbors = [set() for _ in range(n)]
    for u, v in edges:
        if not 0 <= u < n or not 0 <= v < n or u == v or v in neighbors[u]:
            raise ValueError('invalid edge')
        neighbors[u].add(v)
        neighbors[v].add(u)
    reached = {0}
    pending = [0]
    while pending:
        for v in neighbors[pending.pop()]:
            if v not in reached:
                reached.add(v)
                pending.append(v)
    if len(reached) != n or len(edges) != n-1:
        raise ValueError('graph is not a tree')
    degrees = list(map(len, neighbors))
    return neighbors, degrees


def radical_interval(value):
    scale = 10**12
    lower = isqrt(value.numerator * scale**2 // value.denominator)
    return F(lower, scale), F(lower+1, scale)


def index_interval(edges, degrees):
    lower = upper = F(0)
    for u, v in edges:
        a, b = degrees[u], degrees[v]
        lo, hi = radical_interval(F(a*a,b*b)+F(b*b,a*a))
        lower += lo
        upper += hi
    return lower, upper


def verify():
    certificate = json.loads(Path(__file__).with_name('ratio_certificate.json').read_text())
    edges = certificate['edges']
    neighbors, degrees = data(edges)
    w = certificate['candidate_vector']
    assert len(w) == 15 and all(type(x) is int for x in w) and any(w)
    rayleigh = F(sum((w[u]+w[v])**2 for u,v in edges), sum(x*x for x in w))
    _, index_upper = index_interval(edges, degrees)
    candidate_lower = rayleigh / index_upper
    assert candidate_lower > F(21828,100000)
    print('Candidate ratio > 0.21828 (exact rational verification)')
    assert set(certificate['spider_vectors']) == {str(k) for k in range(2,15)}
    for k in range(2,15):
        edges = spider(15,k)
        neighbors, degrees = data(edges)
        w = certificate['spider_vectors'][str(k)]
        assert len(w) == 15 and all(type(x) is int and x>0 for x in w)
        spectral_upper = max(F(degrees[v]*w[v]+sum(w[u] for u in neighbors[v]),w[v]) for v in range(15))
        index_lower, _ = index_interval(edges,degrees)
        ratio_upper = spectral_upper/index_lower
        assert ratio_upper < F(21824,100000)
        assert candidate_lower > ratio_upper
    print('All 13 balanced spiders, including the path, have ratio < 0.21824.')
    print('Wang-Jahanbani Conjecture 1 is false.')


if __name__ == '__main__':
    verify()
