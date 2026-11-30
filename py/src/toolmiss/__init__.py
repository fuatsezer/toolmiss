"""toolmiss: measure how often an AI agent misses the right tool.

A "tool miss" is any call where the tool an agent used differs from the tool
it should have used, including the case where it called no tool at all.
"""

from __future__ import annotations

from collections import Counter
from typing import Iterable, Optional, Tuple

__version__ = "0.0.1"
__all__ = ["miss_rate", "confusions"]

Pair = Tuple[str, Optional[str]]


def miss_rate(pairs: Iterable[Pair]) -> float:
    """Return the share of calls where the called tool is not the expected one.

    Each pair is ``(expected_tool, called_tool)``. Use ``None`` as the called
    tool when the agent answered without calling any tool.
    """
    items = list(pairs)
    if not items:
        raise ValueError("pairs is empty")
    misses = sum(1 for expected, called in items if expected != called)
    return misses / len(items)


def confusions(pairs: Iterable[Pair]) -> list[tuple[Pair, int]]:
    """Return the mismatched ``(expected, called)`` pairs, most frequent first."""
    counts = Counter((expected, called) for expected, called in pairs if expected != called)
    return counts.most_common()
