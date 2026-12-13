"""Scalar and topology steps of leaf h4-k6-herman-direct-band-separation.

The transported invariant circle Gamma of k6 is the graph t = t(lambda) over the
circle, with 3d < t(lambda) < 4d, on the invariant surface M. This leaf shows, by
the shear homeomorphism Psi(lambda, t) = (lambda, t - t(lambda)), that
(M cap {2d < t < 5d}) minus Gamma has exactly two components, one per end, and
that the exact return map G = P|_M, a homeomorphism of M with G(Gamma) = Gamma,
keeps every return orbit on M on one side.

Joins by reading, which no program checks (listed in the .md file):
  J1  Gamma is the graph t = t(lambda) of a continuous t with 3d < t(lambda) < 4d
      (r3-k6-herman-conclusion-transport Claims 2, 3; uniform-exact-transport (C), (D)).
  J2  M is a cylinder and (lambda, t) are global coordinates on it; G = P|_M is a homeomorphism
      of M (note 184 sec 3; h4-k6-herman-uniform-exact-transport (A), (B)).
  J2b G(Gamma) = Gamma as sets (exact-return invariance; h4-k6-herman-output-graph-invariance).
  J4  G moves t by at most B: |t(G x) - t(x)| <= B (note 184 sec 3).

Checked here: the arithmetic of the shear, of the band, and of the side test. The six
point-set topology steps are `sorry`, each proved in words in the .md file from T1
(continuity), T2 (connectedness) and T3 (component placement).
"""

from chemlean import *


@theorem
def the_shear_map_and_its_inverse_cancel():
    """Psi(lambda,t)=(lambda, t - t(lambda)); its inverse is (lambda,s)->(lambda, s + t(lambda)).
    Both composites are the identity."""
    tt, cc = unknown("t"), unknown("tlam")
    return show((tt - cc) + cc == tt) and show((tt + cc) - cc == tt)


@theorem
def the_shear_sends_the_sides_to_the_sign_of_s():
    """t > t(lambda) iff s = t - t(lambda) > 0; t < t(lambda) iff s < 0; t = t(lambda) iff s = 0."""
    tt, cc = unknown("t"), unknown("tlam")
    up = True
    with given(tt > cc):
        up = show(tt - cc > 0)
    down = True
    with given(tt < cc):
        down = show(tt - cc < 0)
    eq = True
    with given(tt == cc):
        eq = show(tt - cc == 0)
    return up and down and eq


@theorem
def the_band_edges_straddle_the_axis():
    """3d < t(lambda) < 4d gives 2d - t(lambda) < -d < 0 and 5d - t(lambda) > d > 0."""
    dd, cc = unknown("d"), unknown("tlam")
    with given(dd > 0, cc > 3 * dd, cc < 4 * dd):
        return (
            show(2 * dd - cc < -dd)
            and show(2 * dd - cc < 0)
            and show(5 * dd - cc > dd)
            and show(5 * dd - cc > 0)
        )


@theorem
def the_lower_edge_lies_between_minus_two_d_and_minus_d():
    """3d < t(lambda) < 4d gives -2d < 2d - t(lambda) < -d."""
    dd, cc = unknown("d"), unknown("tlam")
    with given(dd > 0, cc > 3 * dd, cc < 4 * dd):
        return show(2 * dd - cc > -2 * dd) and show(2 * dd - cc < -dd)


@theorem
def the_upper_edge_lies_between_d_and_two_d():
    """3d < t(lambda) < 4d gives d < 5d - t(lambda) < 2d."""
    dd, cc = unknown("d"), unknown("tlam")
    with given(dd > 0, cc > 3 * dd, cc < 4 * dd):
        return show(5 * dd - cc > dd) and show(5 * dd - cc < 2 * dd)


@theorem
def the_upper_slice_rescales_to_the_unit_interval():
    """0 < s < 5d - t(lambda), with 5d - t(lambda) > 0, give 0 < s/(5d - t(lambda)) < 1."""
    ss, ww = unknown("s"), unknown("w")
    with given(ww > 0, ss > 0, ss < ww):
        return show(ss / ww > 0) and show(ss / ww < 1)


@theorem
def the_lower_slice_rescales_to_the_unit_interval():
    """For a point of the lower piece, s < 0 and s > 2d - t(lambda) with 2d - t(lambda) < 0; write
    w = 2d - t(lambda) and u = s/w. Then 0 < u < 1."""
    ss, ww = unknown("s"), unknown("w")
    with given(ww < 0, ss < 0, ss > ww):
        return show(ss / ww > 0) and show(ss / ww < 1)


@theorem
def a_mid_band_point_maps_above_the_circle():
    """A point x with t(x) = 9d/2 and |t(G x) - t(x)| = tau with tau >= -d/3 moves to
    t(G x) = 9d/2 + tau > 4d, and t(lambda) < 4d, so G x is in U+."""
    dd, cc, tau = unknown("d"), unknown("tlam"), unknown("tau")
    with given(dd > 0, tau >= -dd / 3, cc < 4 * dd):
        return show(9 * dd / 2 + tau > 4 * dd) and show(4 * dd > cc)


@theorem
def the_shear_is_a_homeomorphism():
    """Psi and its inverse are continuous, so Psi is a homeomorphism of the cylinder T x R."""
    return the_shear_map_and_its_inverse_cancel() and sorry(
        "Psi(lambda,t) = (lambda, t - t(lambda)) and (lambda,s) -> (lambda, s + t(lambda)) "
        "are continuous: sums and composites of continuous maps, t continuous (T1). J1, J2."
    )


@theorem
def the_transported_circle_is_the_axis_in_the_shear_chart():
    """Psi carries Gamma = {t = t(lambda)} to {s = 0}, U+ = {t > t(lambda)} to {s > 0},
    and U- = {t < t(lambda)} to {s < 0}."""
    return the_shear_sends_the_sides_to_the_sign_of_s() and sorry(
        "Psi is a bijection (the identity above) and sends the three level sets of t - t(lambda) "
        "to the three sign sets (T1). Join J1."
    )


@theorem
def the_band_minus_the_circle_has_exactly_two_components():
    """Psi carries M cap {2d<t<5d} to the region between the graphs 2d - t(lambda) and
    5d - t(lambda); the axis s = 0 cuts it into exactly two components, one accumulating on
    each end."""
    return (
        the_band_edges_straddle_the_axis()
        and the_lower_edge_lies_between_minus_two_d_and_minus_d()
        and the_upper_edge_lies_between_d_and_two_d()
        and the_upper_slice_rescales_to_the_unit_interval()
        and the_lower_slice_rescales_to_the_unit_interval()
        and sorry(
            "the upper piece {0 < s < 5d - t(lambda)} is the image of (0,1) x S^1 under a "
            "homeomorphism, hence open connected nonempty (T1, T2); the lower piece likewise; "
            "they are disjoint with union (band minus Gamma), so they are exactly its two "
            "components (T3). Joins J1, J2."
        )
    )


@theorem
def the_return_map_permutes_the_two_sides():
    """G is a bijection of M with G(Gamma) = Gamma, so it permutes U+ and U- (the two components
    of M minus Gamma)."""
    return sorry(
        "G = P|_M is a bijection of M with G(Gamma) = Gamma (join J2, J2b); a bijection sending a "
        "set to itself permutes the components of its complement. T1, T2, T3."
    )


@theorem
def the_return_map_keeps_each_side():
    """Some x in M has t(x) = 9d/2; its image G x is in U+ (side test), so G(U+) meets U+;
    G(U+) is connected and misses Gamma, so G(U+) = U+; then G(U-) = U-."""
    return a_mid_band_point_maps_above_the_circle() and sorry(
        "the image of the connected U+ is connected (T2) and lies in M minus Gamma = U+ u U- "
        "(J2), so in one side (T3); it contains G x in U+ (side test), so G(U+) = U+; G is a "
        "bijection, so G(U-) = U-. Joins J2, J2b, J4; T1, T2, T3."
    )


@theorem
def no_return_orbit_on_M_crosses_the_circle():
    """An orbit x_{k+1} = G(x_k) on M with x_0 in U+ stays in U+ for every k, so it never reaches
    the lower end t = 2d; likewise for U-."""
    return the_return_map_keeps_each_side() and sorry(
        "induction on k: x_0 in U+ and G(U+) = U+ give every x_k in U+; and every point of U+ has "
        "t > t(lambda) > 3d, so the orbit never has t <= 2d (T1)."
    )
