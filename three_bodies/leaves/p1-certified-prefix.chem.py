"""Lemma p1-certified-prefix: the exact scalar bounds under a validated finite-time enclosure.

G = 1 (any rational G only rescales the three bounds below). Hit distance d > 0 rational.

Joins by reading, not checked by this program (see also p1-certified-prefix.md):
- A box enclosure B of the state with all pair gaps >= d (outer rounding) is a box of the 18
  phase variables; the accelerations are the sums of m_j (x_j - x_i) / r_ij^3. The bounds here
  are scalar, one pair at a time. The vector step is |x_j - x_i| / r_ij^3 <= 1 / r_ij^2.
- Kinetic energy T >= 0 and T = E + U, with U the sum of m_i m_j / r_ij (note 41 form, as in
  `m0-confinement-bound.chem.py`).
- Spatial Kustaanheimo-Stiefel regularisation is not checked. The planar Levi-Civita algebra is
  checked in `s2-validated-segment-floor.chem.py`.
Sources: Picard-Lindelof and Gronwall, Moore interval analysis, Lohner AWA: textbook, NOT read.
"""

from chemlean import *

d, P, E, T, U = [unknown(s) for s in ("d", "P", "E", "T", "U")]
r12, r13, r23 = [unknown(s) for s in ("r12", "r13", "r23")]
p12, p13, p23 = [unknown(s) for s in ("p12", "p13", "p23")]
V, F, rho, h, Time, steps = [unknown(s) for s in ("V", "F", "rho", "h", "Time", "steps")]
mj, M, A, L = [unknown(s) for s in ("mj", "M", "A", "L")]


@theorem
def the_potential_is_bounded_while_all_gaps_are_at_least_d():
    """U = p12/r12 + p13/r13 + p23/r23 <= P/d when each gap >= d > 0 and P = p12 + p13 + p23."""
    with given(
        d > 0, r12 >= d, r13 >= d, r23 >= d, p12 > 0, p13 > 0, p23 > 0, P == p12 + p13 + p23,
        example=[d == 1, r12 == 2, r13 == 2, r23 == 2, p12 == 1, p13 == 1, p23 == 1, P == 3],
    ):
        a1 = show(p12 / r12 <= p12 / d)
        a2 = show(p13 / r13 <= p13 / d)
        a3 = show(p23 / r23 <= p23 / d)
    return a1 and a2 and a3


@theorem
def the_kinetic_energy_is_bounded_on_the_floor():
    """T = E + U and U <= P/d give T <= E + P/d. So every speed is bounded a priori (T >= 0)."""
    with given(d > 0):
        with given(T == E + U, U <= P / d, T >= 0, example=[d == 1, T == 1, E == 0, U == 1, P == 1]):
            return show(T <= E + P / d)


@theorem
def one_pull_is_at_most_mass_over_gap_squared():
    """|a| <= m_j / r^2 <= m_j / d^2 for r >= d > 0 (the pull of one body)."""
    with given(d > 0, r12 >= d, mj > 0, example=[d == 1, r12 == 2, mj == 1]):
        return show(mj / r12**2 <= mj / d**2)


@theorem
def the_acceleration_bound_is_the_sum_of_the_pulls():
    """Two pulls on one body, each at most (mass)/d^2, sum to at most (ma + mb)/d^2."""
    ma, mb, a1, a2 = [unknown(s) for s in ("ma", "mb", "a1", "a2")]
    with given(d > 0):
        with given(ma > 0, mb > 0, a1 <= ma / d**2, a2 <= mb / d**2,
                   example=[d == 1, ma == 1, mb == 1, a1 == 1, a2 == 1]):
            return show(a1 + a2 <= (ma + mb) / d**2)


@theorem
def a_box_that_Picard_maps_into_itself_needs_eps_plus_h_F_at_most_rho():
    """If X0 has radius eps, |f| <= F on B of radius rho, and eps + h F <= rho, then X0 + [0,h] f(B)
    lies inside B. (With h F <= rho alone it need not: the start box already uses up eps.)
    The existence theorem on B is the named sorry below."""
    eps = unknown("eps")
    with given(F > 0, rho > 0, h > 0, eps >= 0):
        with given(h <= (rho - eps) / F, example=[F == 1, rho == 2, h == 1, eps == 1]):
            return show(eps + h * F <= rho)


@theorem
def the_count_of_steps_is_finite_and_explicit():
    """A fixed step h > 0 covers [0, Time] in at most Time/h + 1 steps (steps h >= Time - h)."""
    with given(h > 0, Time > 0):
        with given(steps * h >= Time, (steps - 1) * h < Time, example=[h == 1, Time == 2, steps == 2]):
            return show(steps < Time / h + 1)


@theorem
def a_gap_that_enclosure_leaves_above_d_is_a_real_gap_above_d():
    """If the true gap g lies in [lo, hi] and lo > d, then g > d. This is the soundness of the floor."""
    lo, g = unknown("lo"), unknown("g")
    with given(g >= lo, lo > d, example=[g == 3, lo == 2, d == 1]):
        return show(g > d)


@theorem
def transversal_crossing_is_unique_when_the_derivative_is_positive():
    """f' >= c > 0 on [a,b] and f(a) < 0 imply f(t) > f(a) + c (t - a), so f has at most one zero.
    Scalar form: if f(t1) = 0 = f(t2) with t1 < t2 and f(t2) - f(t1) >= c (t2 - t1) then 0 >= c (t2 - t1) > 0, a contradiction."""
    c, t1, t2, f1, f2 = [unknown(s) for s in ("c", "t1", "t2", "f1", "f2")]
    with given(c > 0, t2 > t1, f1 == 0, f2 == 0, example=[c == 1, t1 == 0, t2 == 1, f1 == 0, f2 == 0]):
        return show(not (f2 - f1 >= c * (t2 - t1)))


@theorem
def validated_step_existence_and_inclusion():
    """Picard-Lindelof on a box B with x0 + [0,h] f(B) in B: a unique solution exists on [0,h] and
    stays in B. Textbook. Hand proof in the md."""
    return sorry("validated_step_existence_and_inclusion")


@theorem
def enclosure_width_tends_to_zero_as_precision_grows():
    """Completeness: if the true prefix has min gap > d + delta on [0,T], then for large enough order,
    small enough step and fine enough rounding the procedure succeeds. Gronwall: width <= exp(L T) (eps
    + C h^p T). Hand proof in the md."""
    return sorry("enclosure_width_tends_to_zero_as_precision_grows")


@theorem
def spatial_kustaanheimo_stiefel_identities():
    """KS regularisation of the spatial pair (the planar case is checked in s2-validated-segment-floor)."""
    return sorry("spatial_kustaanheimo_stiefel_identities")


@theorem
def interval_newton_isolates_the_crossing_time():
    """Transversal crossing, f' enclosure positive: interval Newton gives one root in a shrinking box."""
    return sorry("interval_newton_isolates_the_crossing_time")
