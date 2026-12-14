"""Leaf m1-f-f2-05: the near-test quadratic is strictly negative.

Serves F2-05 of the extraction ledger `m1-extract-f.md`, under child F ("Route cases
with a finite witness or a settled energy sign") of parent D. This is the scalar test
`nearer` in the program `a_later_hit_is_decided_too`: for a positive level and a gap
`d` below both `q` and `far`, the quadratic in `d` lies below the value `square` it
takes at the far end.

Joins by reading (no program here checks them): none. The statement is one algebraic
factorization, shown directly by chemlean's prover:

    square - (-2 level d^2 + 2 hold d)
        = 2 level q far + 2 level d^2 - 2 level (q + far) d
        = 2 level (q - d)(far - d) > 0.

Sources: none needed. The extraction ledger `m1-extract-f.md` was read; no literature
is used, and nothing here rests on a cited source.
"""

from chemlean import *

_level = unknown("level", above=0)
_q = unknown("q", above=0)
_d = unknown("d", above=0)
_far = unknown("far", above=0)
_hold = unknown("hold")
_square = unknown("square")


@theorem
def the_near_test_quadratic_is_negative():
    """level > 0, q > d > 0, far >= q, hold = level (q + far), square = 2 level q far:
    -2 level d^2 + 2 hold d < square, since the difference is 2 level (q - d)(far - d)."""
    with given(
        _q > _d,
        _far >= _q,
        _hold == _level * (_q + _far),
        _square == 2 * _level * _q * _far,
    ):
        return show(-2 * _level * _d**2 + 2 * _hold * _d < _square)
