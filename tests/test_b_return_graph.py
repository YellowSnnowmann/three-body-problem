"""Tests for the graph ranks joined by hand in note 92. No outside sources."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "three_bodies"
sys.path.insert(0, str(HERE))

import b_return_graph as graph  # noqa: E402


def _edges(*triples):
    return list(triples)


def test_finite_rank_handles_unreachable_marked_cycle():
    edges = _edges((0, 1, True), (2, 3, True), (3, 2, False))
    assert graph.finite_rank(4, 0, edges) == (1, 0, None, None)


def test_unmarked_loop_with_an_exit_has_finite_rank():
    edges = _edges((0, 0, False), (0, 1, True), (1, 2, False))
    assert graph.finite_rank(3, 0, edges) == (1, 0, 0)


def test_repeated_marked_chain_accumulates_marks():
    edges = _edges((0, 1, True), (1, 2, True), (2, 3, True))
    assert graph.finite_rank(4, 0, edges) == (3, 2, 1, 0)


def test_reachable_marked_cycle_is_unbounded():
    edges = _edges((0, 1, False), (1, 2, True), (2, 1, False))
    assert graph.finite_rank(3, 0, edges) is None


def test_duplicate_edges_do_not_change_the_rank():
    edges = _edges((0, 1, True), (0, 1, True), (1, 2, False))
    assert graph.finite_rank(3, 0, edges) == (1, 0, 0)


def test_verify_rank_accepts_a_closed_reachable_superset():
    edges = _edges((0, 1, True), (1, 2, False))
    assert graph.verify_rank(4, 0, edges, (5, 4, 4, 0))


def test_verify_rank_checks_closure_monotonicity_and_marked_strictness():
    edges = _edges((0, 1, False), (1, 2, True))
    assert graph.verify_rank(3, 0, edges, (2, 2, 1))
    assert not graph.verify_rank(3, 0, edges, (2, 1, 1))
    assert not graph.verify_rank(3, 0, edges, (1, 1, 1))
    assert not graph.verify_rank(3, 0, edges, (1, 1, None))
    assert not graph.verify_rank(3, 0, edges, (2, -1, 0))
    assert not graph.verify_rank(3, 0, edges, (2, True, 0))
    assert not graph.verify_rank(3, 0, edges, (2, 1.0, 0))
    assert not graph.verify_rank(3, 0, edges, (2, 1))


def _reference(size, start, edges):
    """Enumerate vertex-simple paths and detect marked cycles by DFS paths."""
    outgoing = [[] for _ in range(size)]
    for src, dst, marked in edges:
        outgoing[src].append((dst, marked))

    reachable = set()
    has_marked_cycle = False

    def visit(node, path, path_marks):
        nonlocal has_marked_cycle
        reachable.add(node)
        for dst, marked in outgoing[node]:
            if dst in path:
                previous = path.index(dst)
                if marked or any(path_marks[previous:]):
                    has_marked_cycle = True
                continue
            visit(dst, [*path, dst], [*path_marks, marked])

    visit(start, [start], [])
    if has_marked_cycle:
        return None

    best = [None] * size

    def max_from(node, seen):
        best_count = 0
        for dst, marked in outgoing[node]:
            if dst not in seen:
                best_count = max(
                    best_count,
                    int(marked) + max_from(dst, seen | {dst}),
                )
        return best_count

    for node in reachable:
        best[node] = max_from(node, {node})
    return tuple(best)


def test_finite_rank_matches_exhaustive_small_graphs():
    # Allow both labels on a single edge, including self-loops.
    size = 2
    choices = [
        (src, dst, marked) for src in range(size) for dst in range(size) for marked in (False, True)
    ]
    for mask in range(1 << len(choices)):
        edges = [edge for bit, edge in enumerate(choices) if mask & (1 << bit)]
        for start in range(size):
            assert graph.finite_rank(size, start, edges) == _reference(size, start, edges)
