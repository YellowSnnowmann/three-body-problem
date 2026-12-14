"""Micro-obligation g1594 for consumer R-E09 (child R, "Exclude a last outward leg with no
return"), whose ledger row is in m1-extract-r.md and whose exact entry is `gid = g1594` in
shard-1.json.

The claim the ledger's `hypotheses` line prints:

    H: R > 0;  r >= 0;  d_i <= R + r;  d_j <= R + r;  m_i, m_j, m_k > 0;
       B_k = m_k (m_i + m_j);  pot = m_k (m_i/d_i + m_j/d_j).
    C: pot >= B_k / (R + r).
    Step: 1/d_i >= 1/(R + r) and 1/d_j >= 1/(R + r); multiply by the positive masses and add.

THAT LINE, READ WITH NO FURTHER HYPOTHESIS, IS FALSE.  Take

    R = 1, r = 0, m_i = m_j = m_k = 1, d_i = d_j = -1.

Every printed hypothesis holds: d_i = -1 <= 1 = R + r, the same for d_j, and the masses are
positive.  But pot = 1*(1/(-1) + 1/(-1)) = -2 and B_k/(R + r) = 1*(1 + 1)/1 = 2, so the
conclusion reads -2 >= 2, which is false.  No proof of the printed line can exist.

The missing premise is in the ledger's own setting, not in its hypothesis line: NOHIT(d) says
every pair distance is at least `d > 0`, and R-E03 defines d_i = |x_i - x_k| and
d_j = |x_j - x_k|.  So d_i and d_j are positive distances.  The row's hypothesis line must add

    d_i > 0;  d_j > 0.

Every theorem below states those two as explicit `given` hypotheses.  They are not carried as a
hidden `above=0` domain on the symbols: there is no `above=` declaration anywhere in this file.
The literal quotient definition of `pot` is used, in an inner `given` nested inside the outer
positivity hypotheses so that its divisions are well-formed.  The program therefore proves the
corrected row with no hand join.  The printed row in m1-extract-r.md still needs the same
correction; that edit is outside this leaf.

JOINS MADE BY READING: none.  Every assumption is an explicit `given`.  The reading that the
setting's distances meet `d_i > 0`, `d_j > 0` is the parent's business (NOHIT and R-E03); it is
not a join of this program.  No source is used, no float is used, there is no definite integral
(A06), no trigonometry (A15), no wave-integral or other composition, and no `sorry`.
"""

from chemlean import *

_di = unknown("d_i")
_dj = unknown("d_j")
_R = unknown("R")
_r = unknown("r")
_mi = unknown("m_i")
_mj = unknown("m_j")
_mk = unknown("m_k")
_bk = unknown("B_k")
_pot = unknown("pot")


@theorem
def a_reciprocal_distance_within_the_sum_is_at_least():
    """If d_i > 0, d_i <= R + r, R > 0 and r >= 0, then 1/(R + r) <= 1/d_i.

    R + r is positive because R > 0 and r >= 0, and d_i is positive by the explicit
    hypothesis.  Over positive denominators a smaller denominator gives a larger reciprocal:
    the quotient case of term-by-term order.
    """
    with given(
        _R > 0,
        _r >= 0,
        _di > 0,
        _di <= _R + _r,
        example=[_R == 1, _r == 0, _di == 1],
    ):
        return show(1 / _di >= 1 / (_R + _r))


@theorem
def the_two_far_reciprocals_carry_their_masses():
    """m_i/d_i + m_j/d_j >= (m_i + m_j)/(R + r).

    Each reciprocal 1/d_i, 1/d_j is at least 1/(R + r) (the previous theorem, for i and j),
    and m_i, m_j are positive, so m_i/d_i >= m_i/(R + r) and m_j/d_j >= m_j/(R + r).
    Adding the two gives m_i/d_i + m_j/d_j >= (m_i + m_j)/(R + r).  This is the
    multiply-and-add step, with the common denominator R + r positive.
    """
    with given(
        _R > 0,
        _r >= 0,
        _di > 0,
        _dj > 0,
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
    """The micro-obligation g1594, with the two positivity hypotheses the row omits.

    For all reals R, r, d_i, d_j, m_i, m_j, m_k with R > 0, r >= 0, d_i > 0, d_j > 0,
    d_i <= R + r, d_j <= R + r, m_i, m_j, m_k > 0, and with
    B_k = m_k(m_i + m_j) and pot = m_k(m_i/d_i + m_j/d_j):

        pot >= B_k / (R + r).

    The two far-side reciprocals are at least 1/(R + r) (the previous theorem), so
    m_i/d_i + m_j/d_j >= (m_i + m_j)/(R + r).  Multiplying by the positive mass m_k gives
    pot = m_k(m_i/d_i + m_j/d_j) >= m_k(m_i + m_j)/(R + r) = B_k/(R + r).

    The first `given` holds the ledger's hypotheses plus `d_i > 0`, `d_j > 0`; the second,
    evaluated after it, holds the literal definition of `pot`, whose divisions are therefore
    well-formed.
    """
    with (
        given(
            _R > 0,
            _r >= 0,
            _di > 0,
            _dj > 0,
            _di <= _R + _r,
            _dj <= _R + _r,
            _mi > 0,
            _mj > 0,
            _mk > 0,
            _bk == _mk * (_mi + _mj),
            example=[
                _R == 1,
                _r == 0,
                _di == 1,
                _dj == 1,
                _mi == 1,
                _mj == 1,
                _mk == 1,
                _bk == 2,
            ],
        ),
        given(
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
        ),
    ):
        return show(
            _pot >= _bk / (_R + _r),
            using=[the_two_far_reciprocals_carry_their_masses.where([])],
        )
