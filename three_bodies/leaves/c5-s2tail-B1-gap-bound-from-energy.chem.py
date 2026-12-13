"""Leaf c5-s2tail-B1-gap-bound-from-energy: the smallest gap is at most mu_s / W, at every time.

G = 1. Masses m1, m2, m3 > 0, total energy E = -W < 0. Write mu_s = m1 m2 + m1 m3 + m2 m3 (kg^2).
Units: a potential m_a m_b / r is in kg^2 m^-1, and so is W.

Joins made by reading (no program here checks them):
- J1. Energy is E = T - U with T >= 0 (sum of 1/2 m v^2) and U = sum m_a m_b / r_ab. So U = T + W >= W.
- J2. The centre c of a pair {i,j} lies on the segment between x_i and x_j, so |x_i - c| and |x_j - c|
  are at most r_ij. And the triangle inequality for k.
- J3. R is defined from the closest pair: R = |x_k - c_ij|. The other reading, R = largest gap D,
  is handled in the third theorem.
- J4. gmin > 0 at every time of the flow (no collision in the domain), so U is finite.
Sources: textbook energy bound and F2 of m2-frozen-reduces-to-M1 (read). Nothing else is used.
"""

from chemlean import *

m1 = quantity("1 m")
q1 = quantity("1 kg^2/m")
_W = unknown("W", "kg^2 m^-1", above=0)
_T = unknown("T", "kg^2 m^-1")  # T >= 0 is a given below
_U = unknown("U", "kg^2 m^-1", above=0)
_mu = unknown("mu", "kg^2", above=0)
_g = unknown("g", "m", above=0)  # the smallest gap
_b = unknown("b0", "m", above=0)


@theorem
def the_smallest_gap_is_at_most_mu_over_W():
    """U = T + W >= W (J1) and U <= mu / g (each gap >= g, see m0-confinement-bound) give g <= mu / W."""
    with given(_T >= 0 * q1, _U == _T + _W, _U <= _mu / _g, example=[_T == q1, _W == q1, _U == 2 * q1, _mu == quantity("2 kg^2"), _g == quantity("1 m")]):
        a1 = show(_U >= _W)
        a2 = show(_W <= _mu / _g)
        a3 = show(_g * _W <= _mu)
        a4 = show(_g <= _mu / _W)
    return a1 and a2 and a3 and a4


_R = unknown("R", "m", above=0)
_rij, _rik, _rjk = (unknown(n, "m", above=0) for n in ("rij", "rik", "rjk"))
_ci, _cj = unknown("ci", "m", above=0), unknown("cj", "m", above=0)
_S = unknown("S", "m", above=0)


@theorem
def beyond_three_b_the_closest_pair_is_ij_and_k_is_far():
    """r_ij = g <= b0 and R > S >= 3 b0 give r_ik, r_jk >= R - b0 > 2 b0 > r_ij. So {i,j} is the
    only nearest pair (strictly), and k is the far body."""
    with given(
        _rij == _g, _g <= _b, _R > _S, _S >= 3 * _b,
        _ci <= _rij, _cj <= _rij,  # J2
        _rik >= _R - _ci, _rjk >= _R - _cj,  # triangle inequality (J2)
        example=[_g == 1 * m1, _b == 1 * m1, _rij == 1 * m1, _S == 3 * m1, _R == 4 * m1, _ci == 1 * m1, _cj == 1 * m1, _rik == 3 * m1, _rjk == 3 * m1],
    ):
        a1 = show(_rik > 2 * _b)
        a2 = show(_rjk > 2 * _b)
        a3 = show(_rik > _rij)
        a4 = show(_rjk > _rij)
    return a1 and a2 and a3 and a4


_D = unknown("D", "m", above=0)
_Rk = unknown("Rk", "m", above=0)


@theorem
def the_same_if_size_is_the_largest_gap():
    """If size means the largest gap D = r_ik > S >= 3 b0, with r_ij = g <= b0 the smallest gap, then
    k is at Rk >= D - r_ij > 2 b0 from the pair centre (r_ik <= Rk + ci, ci <= r_ij)."""
    with given(
        _rij == _g, _g <= _b, _D == _rik, _D > _S, _S >= 3 * _b,
        _ci <= _rij, _rik <= _Rk + _ci,
        example=[_g == 1 * m1, _b == 1 * m1, _rij == 1 * m1, _S == 3 * m1, _D == 4 * m1, _rik == 4 * m1, _ci == 1 * m1, _Rk == 4 * m1],
    ):
        a1 = show(_Rk > 2 * _b)
        a2 = show(_Rk > _rij)
    return a1 and a2


@theorem
def the_whole_lemma():
    """With b0 = mu / W the first theorem gives g <= b0; the other two give the far-body claim."""
    return (
        the_smallest_gap_is_at_most_mu_over_W()
        and beyond_three_b_the_closest_pair_is_ij_and_k_is_far()
        and the_same_if_size_is_the_largest_gap()
    )
