"""Leaf m1-f-f1-09: a distance is off by at most `m` (obligation F1-09 under child F).

The scalar implication. Let `p, c, C, G, m, L > 0` be numbers, `error` and `off` any numbers,
with

    p >= c^2,   C G <= c,   c >= 1,   c m >= L,
    error <= C c p / p^8 · G,   off <= L · error.

Then `off <= m`. The single step is

    off <= L · error <= L · (C c p / p^8 · G) <= L / p^6 <= L / c <= m,

where the last two inequalities use `c m >= L` (so `L / c <= m`) and `c >= 1` (so `p >= c^2 >= 1
and `p^6 >= p >= c`). The middle bound `C c p / p^8 · G <= 1 / p^6` is obligation F1-08,
restated and checked here as `the_error_is_at_most_one_over_p_to_the_sixth`; it comes from
`C G <= c` and `p >= c^2` (obligation F1-07, `the_error_is_small_for_c_times_p`). All of it is
exact order algebra over the rationals; nothing is numerical.

Joins made by reading (no program checks them):
  J1. The reading that `off` is how far a computed distance is from the true one, `error` is
      the solver error at a step, and `m` is a margin. This file proves only the scalar
      implication; that the parent's quantities satisfy its antecedents is a hand join, kept
      open in the parent and not used here.
  J2. The names `the_error_is_small_for_c_times_p`,
      `the_error_is_at_most_one_over_p_to_the_sixth`, and
      `the_distance_is_off_by_at_most_m` are the same-named theorems of
      `three_bodies/settled_by_proof.chem.py`, section 5. The restatement here is checked on
      its own and does not import that file; the name is the join.

Sources read: this leaf's extraction rows F1-07, F1-08, F1-09 in
`three_bodies/leaves/m1-extract-f.md`; the same-named theorems in
`three_bodies/settled_by_proof.chem.py` section 5; `docs/specs/language.md` and
`docs/specs/every-case.md` of chemlean. No paper was read, and nothing here rests on one.
"""

from chemlean import *

_c, _part = unknown("c", above=0), unknown("p", above=0)
_size, _run, _margin, _scale = (unknown(n, above=0) for n in ("C", "G", "m", "L"))
_error, _off = unknown("error"), unknown("how far a distance is off")


@theorem
def the_error_is_small_for_c_times_p():
    """F1-07: C G c p <= p^2, if p >= c^2, C G <= c, and c >= 1.

    From C G <= c and c >= 1, C G c <= c^2 <= p; multiplying by p > 0 gives C G c p <= p^2.
    """
    with given(_part >= _c**2, _size * _run <= _c, _c >= 1):
        return show(
            _size * _run * _c * _part <= _part**2,
            using=[_size * _run * _c <= _c**2, _size * _run * _c <= _part],
        )


@theorem
def the_error_is_at_most_one_over_p_to_the_sixth():
    """F1-08: C c p / p^8 G <= 1 / p^6, with the same givens.

    From F1-07, C c p G <= p^2, so C c p / p^8 G <= p^2 / p^8 = 1 / p^6 since p >= c^2 >= 1.
    """
    with given(_part >= _c**2, _size * _run <= _c, _c >= 1):
        return show(
            _size * _c * _part / _part**8 * _run <= 1 / _part**6,
            using=[the_error_is_small_for_c_times_p, _part >= 1],
        )


@theorem
def the_distance_is_off_by_at_most_m():
    """F1-09: if the error is at most C c p G / p^8 and a distance is off by at most L times
    it, then the distance is off by at most m.

    With the identical givens, off <= L error <= L / p^6 <= L / c <= m: the first bound is
    F1-08, and c >= L / m (from c m >= L) gives the last.
    """
    with given(
        _part >= _c**2,
        _size * _run <= _c,
        _c >= 1,
        _c * _margin >= _scale,
        _error <= _size * _c * _part / _part**8 * _run,
        _off <= _scale * _error,
    ):
        return show(
            _off <= _margin,
            using=[
                the_error_is_at_most_one_over_p_to_the_sixth,
                _part >= 1,
                _part**6 >= _part,
                _margin * _part >= _margin * _c,
                _margin * _part**6 >= _margin * _part,
                _margin * _part**6 >= _scale,
                _scale / _part**6 <= _margin,
                _scale * _error <= _scale / _part**6,
            ],
        )
