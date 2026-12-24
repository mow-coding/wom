# SPDX-License-Identifier: Apache-2.0
"""Four small models with explicit inputs. All records refer to one observation window."""
from collections import defaultdict, deque
from fractions import Fraction
from itertools import combinations
from math import isfinite


def count(x):
    # Same integer domain as the JavaScript implementation.
    return type(x) is int and 0 <= x < 2**53


def graph(edges, strengths):
    """Complete observation is assumed. An omitted pair has no tie."""
    adjacency = defaultdict(dict)
    for u, v, w in edges:
        if not (count(u) and count(v) and u != v and count(w) and w > 0):
            raise ValueError("distinct integer vertices and positive integer weights required")
        if (strengths and w > 2) or v in adjacency[u]:
            raise ValueError("unknown strength or duplicate pair")
        adjacency[u][v] = adjacency[v][u] = w
    return adjacency


def alternative(adj, a, b):
    """Distance in hops when the undirected edge ab is omitted."""
    visited = {a}
    queue = deque([(a, 0)])
    while queue:
        x, length = queue.popleft()
        for y in adj[x]:
            if x == a and y == b or y in visited:
                continue
            if y == b:
                return length + 1
            visited.add(y)
            queue.append((y, length + 1))
    return "infinite"


def bridge(edges, a, b):
    """F02. Weak = 1 and strong = 2. Unlinked pairs still have overlap."""
    if not (count(a) and count(b) and a != b):
        raise ValueError("invalid pair")
    adj = graph(edges, strengths=True)
    u, v = adj[a].keys() - {b}, adj[b].keys() - {a}
    overlap = len(u & v) / len(u | v) if u | v else None
    open_strong = sum(
        y not in adj[x]
        for row in adj.values()
        for x, y in combinations([p for p in row if row[p] == 2], 2)
    )
    strength = adj[a].get(b, 0)
    span = alternative(adj, a, b) if strength else None
    companion = any(adj[x][y] == 2 for x, others in ((a, u), (b, v)) for y in others)
    return dict(strength=strength, overlap=overlap, openStrong=open_strong,
                otherStrong=companion, span=span, bridge=span == "infinite" if strength else None,
                local=span != 2 if strength else None)


def reach_loss(edges, hops):
    """F02. Loss of reachable unordered pairs when one tie at a time is removed."""
    if not count(hops) or not hops:
        raise ValueError("positive integer hop limit required")
    adj = graph(edges, strengths=True)

    def reachable(omit=None):
        total = 0
        for start in adj:
            distances = {start: 0}
            todo = deque([start])
            while todo:
                u = todo.popleft()
                if distances[u] == hops:
                    continue
                for v in adj[u]:
                    if v in distances or (u, v) == omit or (v, u) == omit:
                        continue
                    distances[v] = distances[u] + 1
                    todo.append(v)
            total += len(distances) - 1
        return total // 2

    pairs = reachable()
    losses = [pairs - reachable((i, j)) for i, j, _ in edges]

    def mean_loss(strength):
        values = [loss for (_, _, w), loss in zip(edges, losses) if w == strength]
        return sum(values) / len(values) if values else None

    return dict(pairs=pairs, losses=losses, weak=mean_loss(1), strong=mean_loss(2))


def constraint(edges, ego):
    """F08. Sum local constraints over direct contacts only."""
    if not count(ego):
        raise ValueError("invalid ego")
    adj = graph(edges, strengths=False)
    if not adj[ego]:
        return None

    def p(i, j):
        return Fraction(adj[i].get(j, 0), sum(adj[i].values()))

    terms = [(p(ego, j) + sum(p(ego, q) * p(q, j) for q in adj[ego] if q != j)) ** 2
             for j in adj[ego]]
    return float(sum(terms))


def peer_curve(n, scale, exponent):
    """F08. Flag extrapolations above one instead of clipping the power law."""
    if not count(n) or n == 0 or not all(
        type(x) in (int, float) and isfinite(x) for x in (scale, exponent)
    ) or scale <= 0 or exponent >= 0:
        raise ValueError("positive category size and scale, negative exponent required")
    raw = scale * n**exponent
    return dict(raw=raw, admissible=raw <= 1)


def capital(contacts):
    """F20. One commensurable illustrative resource, with access declared separately."""
    seen = set()
    amounts = []
    for person, available, quantity in contacts:
        if not count(person) or person in seen or type(available) is not bool or not count(quantity):
            raise ValueError("use unique IDs, explicit availability and observed amounts")
        seen.add(person)
        if available:
            amounts.append(quantity)
    if not count(sum(amounts)):
        raise ValueError("resource sum outside shared integer domain")
    return dict(size=len(amounts), amounts=sorted(amounts), additive=sum(amounts),
                largest=max(amounts, default=None))


def homophily(same_pool, other_pool, same_ties, other_ties):
    """R08. Two disjoint categories, one possible tie per eligible person."""
    # JSON numbers such as 2 and 2.0 are indistinguishable in JavaScript.
    # Accept the same safe integer values, then normalize before exact arithmetic.
    inputs = (same_pool, other_pool, same_ties, other_ties)
    if not all(type(x) in (int, float) and 0 <= x < 2**53 and int(x) == x for x in inputs):
        raise ValueError("integer counts required")
    same_pool, other_pool, same_ties, other_ties = map(int, inputs)
    if not count(same_pool + other_pool):
        raise ValueError("pool size outside shared integer domain")
    if same_ties > same_pool or other_ties > other_pool:
        raise ValueError("ties exceed eligible candidates")
    pool, ties = same_pool + other_pool, same_ties + other_ties
    baseline = Fraction(same_pool, pool) if pool else None
    observed = Fraction(same_ties, ties) if ties else None
    return dict(baseline=float(baseline) if pool else None, observed=float(observed) if ties else None,
                gapPP=float(100 * (observed - baseline)) if ties else None)


RULES = {"F02": bridge, "F02.reach": reach_loss, "F08": constraint, "F08.peers": peer_curve,
         "F20": capital, "R08": homophily}
