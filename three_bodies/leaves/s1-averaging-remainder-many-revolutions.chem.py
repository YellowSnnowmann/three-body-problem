"""Leaf s1-averaging-remainder-many-revolutions: the scalar steps of the hand proof.

Only scalar algebra is checked here. The analysis (smooth Kepler primitive on a compact set,
integration by parts along the true orbit, the outer-arc clock integral) is in the .md file
and stands as named sorries below.

Joins made by reading (no program here checks them):
- J1. The eccentric-anomaly parametrisation q = a(cosE - e) i + a sqrt(1-e^2) sinE j with time
  weight (1 - e cosE) dE / P. Taken from note 87 section 3 (read).
- J2. The mean values <cos^2 E> = 1/2, <cos E> = <cos^3 E> = <sinE cosE> = 0 over one turn.
- J3. That the diagonal moments, written with b = e*i, give the tensor (a^2/2)((1-e^2)P + 5 b b^T).
Sources: notes/87-b-grazing.md section 3 (read). No paper used.
"""

from chemlean import *

_e = unknown("e")
_h2 = unknown("h2")
_m = unknown("m")
_R = unknown("R")
_S = unknown("S")


@theorem
def moment_along_periapsis_axis():
    """<(cosE - e)^2 (1 - e cosE)> = 1/2 + 2 e^2, given the mean values of cos^k E."""
    c2 = exact("1/2")  # <cos^2 E>
    # (c-e)^2 (1-e c) = c^2 - 2ec + e^2 - e c^3 + 2 e^2 c^2 - e^3 c ; <c> = <c^3> = 0
    return c2 + _e**2 + 2 * _e**2 * c2 == exact("1/2") + 2 * _e**2


@theorem
def moment_along_perpendicular_axis():
    """<(1-e^2) sin^2E (1 - e cosE)> = (1-e^2)/2, since <sin^2 E> = 1/2 and <sin^2 E cos E> = 0."""
    return (1 - _e**2) * exact("1/2") == (1 - _e**2) / 2


@theorem
def mixed_moment_is_zero():
    """The mixed term is a multiple of <sinE cosE (1 - e cosE)> = 0 - e <sinE cos^2 E> = 0."""
    return exact("0") - _e * exact("0") == 0


@theorem
def tensor_form_has_no_singularity_at_zero_eccentricity():
    """(1/2+2e^2) - (1-e^2)/2 = 5 e^2 / 2, so <q q^T> = a^2 [ (1-e^2)/2 P + (5/2) b b^T ], b = e i.
    Nothing divides by e: the averaged tensor is smooth in b, also at e = 0."""
    return (exact("1/2") + 2 * _e**2) - (1 - _e**2) / 2 == exact("5/2") * _e**2


@theorem
def outer_radial_acceleration_is_positive():
    """For the Kepler outer arc R'' = -m/R^2 + h^2/R^3. If R >= S and S >= 2 h^2 / m then
    h^2 / R^3 <= m / (2 R^2), so w' = -R'' >= m / (2 R^2) > 0 (here m > 0, h2 = h^2 >= 0)."""
    with given(_m > 0, _h2 >= 0, _R >= _S, _S > 0, _S * _m >= 2 * _h2):
        return show(2 * _h2 <= _m * _R)


@theorem
def weight_exponents_are_dominated_by_the_fourth_power():
    """For R >= S >= 1 the two facts behind R^-6 <= S^-2 R^-4 and S^-3 <= S^-5/2: S^2 <= R^2 and S^3 >= S^2."""
    with given(_R >= _S, _S >= 1):
        a = show(_S**2 <= _R**2)
        b = show(_S**3 >= _S**2)
    return a and b


@theorem
def analysis_steps():
    """Named sorry for the analytic part, shown by hand in the .md (sections 3 to 7)."""
    return sorry(
        "W is C^1 on a compact set of Kepler phase points (zero-mean primitive of q q^T along the "
        "Kepler flow); integration by parts along the true orbit; the clock integral I_4 <= K S^(-5/2)"
    )


@theorem
def outer_arc_perturbation_join():
    """Named sorry: the outer arc is Kepler only up to the O(r^2/R^4) force of note 87 section 2;
    the hypothesis |V|^2 <= K/R and w monotone for the true arc is taken from there."""
    return sorry("true outer arc: |V|^2 <= K/R and I_2 <= K S^(-1/2), from note 87 section 2")
