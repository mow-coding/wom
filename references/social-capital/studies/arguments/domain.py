# SPDX-License-Identifier: Apache-2.0
"""Input checks and small graph operations shared by the argument modules."""
from fractions import Fraction
from itertools import product
from math import isfinite


def require(condition):
    if not condition:
        raise ValueError("Outside the model domain")


def label(x):
    return isinstance(x, str) and bool(x)


def number(x, low=-1e9, high=1e9):
    return type(x) in (int, float) and isfinite(x) and low <= x <= high


def bit(x):
    return number(x) and x in (0, 1)


def whole(x, high=1_000_000):
    return number(x, 0, high) and x == int(x)


def share(x):
    return number(x, 0, 1)


def written(x):
    """The shortest decimal that stands for this float, as an exact number. So .3 is .2 + .1.

    Digits that a float cannot hold are lost before this, when the input is read.
    """
    return Fraction(repr(x))


def table(rows, size, key=False):
    """A list of equal-length rows. With key=True the first field is a unique label."""
    require(isinstance(rows, list) and all(isinstance(r, list) and len(r) == size for r in rows))
    if key:
        ids = [r[0] for r in rows]
        require(all(map(label, ids)) and len(set(ids)) == len(ids))
    return rows


def graph(names, ties, directed=False):
    """Neighbours of each name. Repeated or self-directed ties are rejected."""
    require(not isinstance(names, str))
    adjacent = {name: set() for name in names}
    require(all(map(label, names)) and len(adjacent) == len(names))
    seen = set()
    for a, b in table(ties, 2):
        require(label(a) and label(b) and a != b and a in adjacent and b in adjacent)
        tie = (a, b) if directed else frozenset((a, b))
        require(tie not in seen)
        seen.add(tie)
        adjacent[a].add(b)
        if not directed:
            adjacent[b].add(a)
    return adjacent


def distances(adjacent, start):
    """Shortest number of steps from one person to everyone who can be reached."""
    found, queue = {start: 0}, [start]
    for here in queue:
        for there in adjacent[here]:
            if there not in found:
                found[there] = found[here] + 1
                queue.append(there)
    return found


def components(members, adjacent):
    """Connected groups when only the given members can pass anything on."""
    left, groups = set(members), []
    while left:
        group, queue = set(), [min(left)]
        left.discard(queue[0])
        for here in queue:
            group.add(here)
            reached = adjacent[here] & left
            left -= reached
            queue.extend(reached)
        groups.append(sorted(group))
    return sorted(groups)


def mean(values):
    values = list(values)
    return sum(values) / len(values) if values else None


def varies(values):
    """Whether the values differ at all. A sum of squares can miss this by rounding."""
    return len(set(values)) > 1


def solve(rows, right, kind=float, least=1e-12):
    """Gaussian elimination. None when the equations have no single solution."""
    m = [[kind(x) for x in row] + [kind(y)] for row, y in zip(rows, right)]
    for k in range(len(m)):
        pivot = max(range(k, len(m)), key=lambda r: abs(m[r][k]))
        if abs(m[pivot][k]) <= least:
            return None
        m[k], m[pivot] = m[pivot], m[k]
        for r in range(len(m)):
            if r != k:
                f = m[r][k] / m[k][k]
                m[r] = [x - f * y for x, y in zip(m[r], m[k])]
    return [row[-1] / row[k] for k, row in enumerate(m)]


def minus(a, b):
    return None if a is None or b is None else a - b


def compare(groups):
    """Difference between two groups inside each stratum, weighted by its observed size."""
    shared = [(a, b) for a, b in groups if a and b]
    size = sum(len(a) + len(b) for a, b in shared)
    adjusted = sum((mean(a) - mean(b)) * (len(a) + len(b)) for a, b in shared) / size if size else None
    raw = minus(*(mean(x for pair in groups for x in pair[k]) for k in (0, 1)))
    return dict(raw=raw, adjusted=adjusted, strata=len(shared))


def jointly(rows, factors):
    """Each factor compared alone, and among people equal on every other factor.

    A row is [id, factor values..., outcome]. Exact matching replaces the regressions of
    the articles, so nothing is assumed about the shape of the joint relationship.
    """
    result = {}
    for k, name in enumerate(factors, 1):
        others = [j for j in range(1, len(factors) + 1) if j != k]
        result[name] = compare([[[r[-1] for r in rows if r[k] == v and [r[j] for j in others] == list(cell)]
                                 for v in (1, 0)] for cell in product((0, 1), repeat=len(others))])
    return result
