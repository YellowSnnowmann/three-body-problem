"""Finite graph ranks used by note 92.

The joins by reading are the construction of this graph from the flow and the
identification of marked edges with returns in that flow. No outside
source is used.
"""

from collections.abc import Iterable, Sequence

Edge = tuple[int, int, bool]


def _validated_graph(size: int, start: int, edges: Iterable[Edge]) -> tuple[Edge, ...]:
    """Validate graph inputs and return the edges as a tuple."""
    if isinstance(size, bool) or not isinstance(size, int) or size < 0:
        raise ValueError("size must be a nonnegative integer")
    if isinstance(start, bool) or not isinstance(start, int) or not 0 <= start < size:
        raise ValueError("start must be a node in the graph")
    result = tuple(tuple(edge) for edge in edges)
    for edge in result:
        if len(edge) != 3:
            raise ValueError("each edge must be a (src, dst, marked) tuple")
        src, dst, marked = edge
        if (
            isinstance(src, bool)
            or not isinstance(src, int)
            or not 0 <= src < size
            or isinstance(dst, bool)
            or not isinstance(dst, int)
            or not 0 <= dst < size
            or not isinstance(marked, bool)
        ):
            raise ValueError("edge endpoints must be nodes and marked must be bool")
    return result


def finite_rank(size: int, start: int, edges: Iterable[Edge]) -> tuple[int | None, ...] | None:
    """Return maximum marked-edge path counts, or None for a marked cycle.

    Unreachable nodes receive None. A reachable cycle is harmless when all its
    edges are unmarked; a reachable cycle containing a marked edge makes the
    path counts unbounded and causes this function to return None.
    """
    graph = _validated_graph(size, start, edges)
    reachable = {start}
    changed = True
    while changed:
        changed = False
        for src, dst, _ in graph:
            if src in reachable and dst not in reachable:
                reachable.add(dst)
                changed = True

    ranks = [0] * size
    for _ in range(len(reachable)):
        changed = False
        for src, dst, marked in graph:
            if src in reachable:
                candidate = ranks[dst] + int(marked)
                if candidate > ranks[src]:
                    ranks[src] = candidate
                    changed = True
        if not changed:
            return tuple(ranks[i] if i in reachable else None for i in range(size))
    return None


def verify_rank(
    size: int,
    start: int,
    edges: Iterable[Edge],
    ranks: Sequence[int | None],
) -> bool:
    """Check a finite ranking certificate without checking that it is tight.

    Non-None entries must include every node reachable from ``start`` and form
    a set closed under outgoing edges. Every edge in that set must weakly lower
    the rank, and marked edges must lower it strictly.
    """
    try:
        graph = _validated_graph(size, start, edges)
    except (TypeError, ValueError):
        return False
    if len(ranks) != size:
        return False
    for rank in ranks:
        if rank is not None and (isinstance(rank, bool) or not isinstance(rank, int) or rank < 0):
            return False
    if ranks[start] is None:
        return False

    rated = {node for node, rank in enumerate(ranks) if rank is not None}
    for src, dst, marked in graph:
        if src in rated:
            if dst not in rated:
                return False
            if ranks[src] < ranks[dst] + int(marked):
                return False
    return True
