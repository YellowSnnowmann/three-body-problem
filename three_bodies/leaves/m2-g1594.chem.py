"""Micro-obligation g1594 for consumer R-E09 (child R, "Exclude a last outward leg with no
return"), whose ledger row is in m1-extract-r.md.

The exact claim (the `gid = g1594` entry of shard-1.json):

    H: R > 0;  r >= 0;  d_i <= R + r;  d_j <= R + r;  m_i, m_j, m_k > 0;
       B_k = m_k (m_i + m_j);  pot = m_k (m_i/d_i + m_j/d_j).
    C: pot >= B_k / (R + r).
    Step: 1/d_i >= 1/(R + r) and 1/d_j >= 1/(R + r); multiply by the positive masses and add.

The theorem `the_far_side_potential_is_at_least_the_bound` below is the micro-obligation
itself, with exactly the antecedents listed above.  The other two theorems are the two steps
it names, so the program shows the whole argument rather than one leap.

WHY d_i AND d_j ARE DECLARED ABOVE ZERO.  The ledger writes `1/d_i`, so d_i is not zero; and
the step `1/d_i >= 1/(R + r)` is true only when d_i > 0.  The quantity `d_i` is a distance,
from body k to body i, so it is positive by what the name means.  This is the same reading the
parent consumer makes: in b4-r-return-bounded-diameter-equivalence.chem.py the far-side
distances `dik`, `djk` and the potential `pot` are all declared `above=0`.  The positivity is
therefore written into the symbols as their type (a distance), not added as a new equation in
the antecedent list.  Without it the statement is not merely unproved but false: for negative
d_i the quotient m_i/d_i is negative and `pot` can be below the positive bound.  chemlean also
refuses the division outright when d_i may be zero.  See m2-g1594.md, "Joins made by reading".

JOINS MADE BY READING (no program checks them):
  J-dist   d_i and d_j are the distances from body k to bodies i and j, and so are positive.
           The symbols declare this (`above=0`); the values are not otherwise used.
  J-defs   B_k = m_k(m_i + m_j) and pot = m_k(m_i/d_i + m_j/d_j) are the definitions of those
           two names, not free-standing equations about a second B_k or pot.
No source is used, no float is used, there is no definite integral (A06), no trigonometry
(A15), no wave-integral or other composition, and no `sorry`.
"""

from chemlean import *

# The far-side distances are positive by their meaning; see J-dist above.
_di = unknown("d_i", above=0)
_dj = unknown("d_j", above=0)
_R = unknown("R")
_r = unknown("r")
_mi = unknown("m_i", above=0)
_mj = unknown("m_j", above=0)
_mk = unknown("m_k", above=0)
_bk = unknown("B_k")
_pot = unknown("pot")


@theorem
def a_reciprocal_distance_within_the_sum_is_at_least():
    """If d_i <= R + r with R > 0 and r >= 0, then 1/(R + r) <= 1/d_i.

    R + r is positive, and d_i is positive by J-dist.  Over positive denominators a smaller
    denominator gives a larger reciprocal, which is the quotient case of the term-by-term
    order: the two numerators are both 1, the top does not shrink, and the bottom d_i is at
    most R + r and above zero.
    """
    with given(
        _R > 0,
        _r >= 0,
        _di <= _R + _r,
        example=[_R == 1, _r == 0, _di == 1],
    ):
        return show(1 / _di >= 1 / (_R + _r))


@theorem
def the_two_far_reciprocals_carry_their_masses():
    """m_i/d_i + m_j/d_j >= (m_i + m_j)/(R + r).

    Each reciprocal 1/d_i, 1/d_j is at least 1/(R + r) (the previous theorem, for i and j),
    and m_i, m_j are positive, so m_i/d_i >= m_i/(R + r) and m_j/d_j >= m_j/(R + r).
    Adding the two gives m_i/d_i + m_j/d_j >= (m_i + m_j)/(R + r).  This is the multiply-and-add
    step, with the common denominator R + r positive.
    """
    with given(
        _R > 0,
        _r >= 0,
        _di <= _R + _r,
        _dj <= _R + _r,
        _mi > 0,
        _mj > 0,
        example=[_R == 1, _r == 0, _di == 1, _dj == 1, _mi == 1, _mj == 1],
    ):
        return show(
            _mi / _di + _mj / _dj >= (_mi + _mj) / (_R + _r),
            using=[a_reciprocal_distance_within_the_sum_is_at_least.where([])],
        )


@theorem
def the_far_side_potential_is_at_least_the_bound():
    """The micro-obligation g1594, exactly.

    For all reals R, r, d_i, d_j, m_i, m_j, m_k with R > 0, r >= 0, d_i <= R + r,
    d_j <= R + r, m_i, m_j, m_k > 0, and distances d_i, d_j > 0, and with
    B_k = m_k(m_i + m_j) and pot = m_k(m_i/d_i + m_j/d_j):

        pot >= B_k / (R + r).

    The two far-side reciprocals are at least 1/(R + r) (the previous theorem), so
    m_i/d_i + m_j/d_j >= (m_i + m_j)/(R + r).  Multiplying by the positive mass m_k gives
    pot = m_k(m_i/d_i + m_j/d_j) >= m_k(m_i + m_j)/(R + r) = B_k/(R + r).  This is exactly row
    R-E09 of the ledger for the child R.
    """
    with given(
        _R > 0,
        _r >= 0,
        _di <= _R + _r,
        _dj <= _R + _r,
        _mi > 0,
        _mj > 0,
        _mk > 0,
        _bk == _mk * (_mi + _mj),
        _pot == _mk * (_mi / _di + _mj / _dj),
        example=[
            _R == 1,
            _r == 0,
            _di == 1,
            _dj == 1,
            _mi == 1,
            _mj == 1,
            _mk == 1,
            _bk == 2,
            _pot == 2,
        ],
    ):
        return show(
            _pot >= _bk / (_R + _r),
            using=[the_two_far_reciprocals_carry_their_masses.where([])],
        )
