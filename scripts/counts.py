"""Reproduce the three type A leaf counts.  Python 3.9+, standard library only."""

from collections import Counter
from functools import cache
from math import comb, gcd


@cache
def partitions(n, bound):
    """Integer partitions of n with largest part at most bound."""
    if not n:
        return ((),)
    return tuple(
        (a,) + tail
        for a in range(1, min(n, bound) + 1)
        for tail in partitions(n - a, a)
    )


@cache
def decorations(n):
    """Count decorated set partitions by block gcd and largest eigenspace."""
    if n == 0:
        return {(0, 0): 1}
    counts = Counter()
    for b in range(1, n + 1):
        # Fix the element 1 and choose the rest of its block.
        ways = comb(n - 1, b - 1)
        for part in partitions(b, 1 if b == 1 else b - 2):
            for (d, m), number in decorations(n - b).items():
                counts[gcd(b, d), max(m, len(part))] += ways * number
    return counts


@cache
def bruhat_size(n, k):
    """Number of permutations of n with at most k crossings at each cut."""
    # At height h, there are h unmatched rows and h unmatched columns.
    states = [1] + [0] * k
    for _ in range(n):
        following = [0] * (k + 1)
        for h, number in enumerate(states):
            if h < k:
                following[h + 1] += number
            following[h] += (2 * h + 1) * number
            if h:
                following[h - 1] += h * h * number
        states = following
    return states[0]


def leaf_counts(n):
    additive = big_cell = left_t = 0
    for (d, m), number in decorations(n).items():
        additive += number
        big_cell += d * number
        left_t += d * number * bruhat_size(n, min(n // 2, n - m))
    return additive, big_cell, left_t


if __name__ == "__main__":
    print(f"{'n':>3} {'X':>9} {'Y_0':>9} {'left T in Y':>16}")
    for size in range(3, 9):
        x, y0, y = leaf_counts(size)
        print(f"{size:3d} {x:9d} {y0:9d} {y:16d}")
