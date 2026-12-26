# SPDX-License-Identifier: Apache-2.0
"""H33. One reported companion category does not identify an episode's dimensions."""
from itertools import product


def classify(companion, dimensions):
    """First the survey category, then independent evidence (leisure, close ties, participation)."""
    if type(companion) is not int or not 1 <= companion <= 6:
        raise ValueError("companion")
    if type(dimensions) is not list or len(dimensions) != 3 or any(
        x is not None and type(x) is not bool for x in dimensions
    ):
        raise ValueError("dimensions")
    worlds = [bits for bits in product((False, True), repeat=3)
              if all(x is None or x == bit for x, bit in zip(dimensions, bits))]
    counts = list(map(sum, worlds))
    # A separate coarse companion grouping, never substituted for the observations.
    group = ("alone", "close", "close", "organized", "organized", None)[companion-1]
    return dict(group=group, possible=["".join(str(int(x)) for x in w) for w in worlds],
                lower=min(counts), upper=max(counts), overlap=[min(counts)>=2, max(counts)>=2])


def compare(row):
    """Signed integer ticks of 0.0001 as displayed. No renormalization."""
    if type(row) is not list or len(row) != 3 or any(type(x) is not int or abs(x)>10000 for x in row):
        raise ValueError("ticks")
    return dict(direction=[(x>0)-(x<0) for x in row], residual=sum(row))
