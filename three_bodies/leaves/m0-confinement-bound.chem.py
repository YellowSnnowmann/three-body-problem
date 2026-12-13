"""Leaf m0-confinement-bound: the energy bound on the smallest gap, and the size of the tail.

G = 1. Masses m1, m2, m3 > 0 and total energy E < 0; write e = -E > 0. Units: length m, mass products
(m_i m_j) in kg^2, so a potential m_i m_j / r is in kg^2 m^-1, and so is e.

Joins made by reading (no program here checks them):
- U = T - E >= e, as T >= 0 in the centre frame (energy is T - U, with U the sum of m_i m_j / r_ij).
- The distance of a pair body from the pair centre is at most the gap (a mass-weighted point of a
  segment), and the triangle inequality for the third body. Shown here on numbers, not on vectors.
- The choice of the nearest pair at a tie: the claim holds for whichever pair is chosen.
Sources: Lagrange-Jacobi / energy bound, textbook; not read in a text, derived here by hand.
"""

from chemlean import *

_e = unknown("e", "kg^2 m^-1", above=0)
_P = unknown("P", "kg^2", above=0)
_a = unknown("a", "m", above=0)
_g = unknown("g", "m", above=0)  # the smallest gap
_U = unknown("U", "kg^2 m^-1", above=0)
_p1, _p2, _p3 = (unknown(n, "kg^2", above=0) for n in ("p12", "p13", "p23"))
_r1, _r2, _r3 = (unknown(n, "m", above=0) for n in ("r12", "r13", "r23"))


@theorem
def the_potential_is_at_most_P_over_the_smallest_gap():
    """U = p12/r12 + p13/r13 + p23/r23 <= P / g, since each r_ij >= g > 0 and P = p12 + p13 + p23."""
    with given(_r1 >= _g, _r2 >= _g, _r3 >= _g, _P == _p1 + _p2 + _p3):
        a1 = show(_p1 / _r1 <= _p1 / _g)
        a2 = show(_p2 / _r2 <= _p2 / _g)
        a3 = show(_p3 / _r3 <= _p3 / _g)
    return a1 and a2 and a3


@theorem
def the_smallest_gap_is_below_any_a_above_P_over_e():
    """If e <= U <= P / g and a e > P then g < a. The first needs U = T + e, T >= 0 (hand join)."""
    with given(_e <= _U, _U <= _P / _g, _a * _e > _P):
        return show(_g * _e <= _P) and show(_g < _a)


_R = unknown("R", "m", above=0)
_s1 = unknown("S1", "m", above=0)
_d_ij, _d_ik, _d_jk = (unknown(n, "m", above=0) for n in ("dij", "dik", "djk"))
_ci, _cj, _ck = (unknown(n, "m", above=0) for n in ("ci", "cj", "ck"))


@theorem
def the_whole_is_within_S1_plus_a():
    """Pair i,j with gap g < a, third body k at distance R <= S1 from the pair centre c.

    |x_i - c| and |x_j - c| are at most g (c lies on the segment), so by the triangle inequality the
    distances d_ik, d_jk are at most R + g, and d_ij = g. So the diameter is at most S1 + a (< S1 + a
    if the strict forms are used). The triangle inequality, and that the diameter is the largest of the three
    distances, are hand joins.
    """
    with given(
        _g < _a, _R <= _s1, _ci <= _g, _cj <= _g, _d_ij == _g, _d_ik <= _R + _ci, _d_jk <= _R + _cj
    ):
        return (
            show(_d_ij < _s1 + _a)
            and show(_d_ik < _s1 + _a)
            and show(_d_jk < _s1 + _a)
        )


@theorem
def the_whole_lemma():
    """(a) and (b) together, up to the named hand joins above."""
    return (
        the_potential_is_at_most_P_over_the_smallest_gap()
        and the_smallest_gap_is_below_any_a_above_P_over_e()
        and the_whole_is_within_S1_plus_a()
    )
