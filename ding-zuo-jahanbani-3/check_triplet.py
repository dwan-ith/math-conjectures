"""Additional finite checks of the analytic proof. Requires NetworkX.

All index comparisons use certified integer intervals for square roots.
The arbitrary-order proof is in triplet-proof.md.
"""
from collections import Counter
from itertools import combinations
from math import isqrt
import networkx as nx

SCALE = 10**12


def index_interval(graph):
    degrees = dict(graph.degree())
    radicands = Counter()
    for center in graph:
        for a, b in combinations(graph[center], 2):
            radicands[degrees[center]**2+degrees[a]**2+degrees[b]**2] += 1
    lower = upper = 0
    for radicand, count in radicands.items():
        floor = isqrt(radicand*SCALE*SCALE)
        lower += count*floor
        upper += count*(floor+1)
    return lower, upper


def broom(n, degree):
    graph = nx.star_graph(degree)
    previous = degree
    for v in range(degree+1, n):
        graph.add_edge(previous, v)
        previous = v
    return graph


def pendant_path(graph, center, neighbor):
    path = [neighbor]
    previous, current = center, neighbor
    while graph.degree(current) == 2:
        following = next(v for v in graph[current] if v != previous)
        previous, current = current, following
        path.append(current)
    return path if graph.degree(current) == 1 else None


def main():
    trees_checked = operations_checked = 0
    for n in range(6, 15):
        targets = {d:broom(n,d) for d in range(3,n)}
        intervals = {d:index_interval(g) for d,g in targets.items()}
        for tree in nx.nonisomorphic_trees(n):
            degree = max(dict(tree.degree()).values())
            if degree < 3:
                continue
            lower, _ = index_interval(tree)
            for d in {3, degree}:
                if not nx.isomorphism.tree_isomorphism(tree, targets[d]):
                    assert lower > intervals[d][1]
            trees_checked += 1
            if n > 11:
                continue
            for center in tree:
                if tree.degree(center) < 3:
                    continue
                paths = [pendant_path(tree,center,v) for v in tree[center]]
                paths = [path for path in paths if path is not None]
                for first, second in combinations(paths,2):
                    if len(first) < len(second):
                        first, second = second, first
                    changed = tree.copy()
                    changed.remove_edge(center,second[0])
                    changed.add_edge(first[-1],second[0])
                    assert nx.is_tree(changed)
                    assert lower > index_interval(changed)[1]
                    operations_checked += 1
    print(f'Exact interval checks passed for {trees_checked} nonpath trees.')
    print(f'Exact interval checks passed for {operations_checked} pendant-path operations.')


if __name__ == '__main__':
    main()
