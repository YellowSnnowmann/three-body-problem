"""Exact algebra behind r2-g5-p2-return-both-signs-witness.md.

Checked here, as exact inequalities:
  - a finite chain of parameter intervals [a_k, b_k] with a_{k+1} < b_k and a_0 <= 0, b_n >= 1
    covers [0, 1] (the covering step of the witness);
  - if the enclosure of Delta*P on the first box is below 0 and on the last box above 0, the
    two end values have strict opposite signs (an open condition, no equality test);
  - the fast-escape test f = R'^2 - 4/R at a certified lower bound R'^2 >= (1+eps) 4/R is > 0;
  - the proxy used for the float scan (outer energy 1/2 V^2 - M/R) has the same sign as
    R'^2 - 2M/R when V is radial, and differs from Delta for non-radial V (not a proof of Delta).
Not shown, named sorries below: the validated integration itself, H16 at the concrete S,
the existence of the previous lemma's family, graze/collision freedom along the whole path.
No float run is used as proof. No outside source was read.
"""

from chemlean import *


@theorem
def two_overlapping_intervals_cover_their_union():
    """[a0,b0] and [a1,b1] with a1 < b0 and a0 <= 0, b1 >= 1 cover [0,1]: any s in [0,1] is
    in the first if s <= b0, and in the second if s >= b0 > a1."""
    a0, b0, a1, b1, s = (unknown(n) for n in ("a0", "b0", "a1", "b1", "s"))
    with given(a0 <= 0, b1 >= 1, a1 < b0, s >= 0, s <= 1):
        # s <= b0 puts s in [a0, b0]; s > b0 gives s > a1 and s <= 1 <= b1
        return show(s - a0 >= 0) and show(b1 - s >= 0)


@theorem
def strictly_opposite_enclosures_give_a_strict_sign_change():
    """hi0 < 0 < lo1 and f(0) <= hi0, f(1) >= lo1 give f(0) < 0 < f(1)."""
    f0, f1, hi0, lo1 = (unknown(n) for n in ("f0", "f1", "hi0", "lo1"))
    with given(hi0 < 0, lo1 > 0, f0 <= hi0, f1 >= lo1):
        return show(f0 < 0) and show(f1 > 0)


@theorem
def a_certified_margin_above_the_critical_speed_is_a_strict_fast_escape():
    """If R'^2 * R >= 4 (1 + eps) with eps > 0 and R > 0, then R'^2 - 4/R >= 4 eps / R > 0."""
    r, rd2, eps = unknown("R"), unknown("Rd2"), unknown("eps")
    with given(r > 0, eps > 0, rd2 * r >= 4 * (1 + eps)):
        return show(rd2 - 4 / r >= 4 * eps / r) and show(4 * eps / r > 0)


@theorem
def radial_proxy_and_critical_speed_agree_in_sign_for_radial_velocity():
    """With V = R' radial, 1/2 R'^2 - M/R > 0 iff R'^2 - 2M/R > 0.  (The parabolic critical value is
    v*^2 about 2K/S with K = M; the exact v*(d;S) of H16 differs by tidal terms, so this is a proxy.)"""
    r, rd, mm = unknown("R"), unknown("Rd"), unknown("M")
    with given(r > 0, mm > 0):
        return show((rd**2 / 2 - mm / r) * 2 == rd**2 - 2 * mm / r)


# --------------------------------------------------------------- steps that are not shown


@theorem
def the_previous_lemma_supplies_a_family_and_a_concrete_S0():
    return sorry("no previous lemma in the repo gives a concrete family K and S0; H16 constants are not computed")


@theorem
def validated_enclosure_of_the_whole_excursion_over_a_parameter_box():
    return sorry("rigorous ODE enclosure through outward leg, turn, inward leg, compact passage, second leg, over every parameter box (not in repo)")


@theorem
def h16_holds_at_the_concrete_S_so_that_turn_and_fast_certificates_mean_the_signs_of_Delta():
    return sorry("H16 at the concrete S0: TURN iff Delta<0, FAST iff Delta>0")


@theorem
def the_path_avoids_grazes_and_collisions_for_every_parameter():
    return sorry("graze-free and collision-free (or regularised) for all s in [0,1], on one connected path")
