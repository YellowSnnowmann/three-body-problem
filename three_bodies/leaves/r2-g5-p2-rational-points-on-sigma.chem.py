"""Exact algebra behind r2-g5-p2-rational-points-on-sigma.md.

Checked here (polynomial or rational identities, planar components):
 - the radial speed v = Y.V/S is rational iff S is rational (when Y.V != 0);
 - the Lagrange split |V|^2 = (Y.V)^2/R^2 + (Y x V)^2/R^2, so F(0) = v^2 + b^2/S^2 - 2K/S;
 - the translation identity behind "a C^1 graph can be moved onto or off a rational point";
 - a rational Kepler (zero-tide) start with F(0) = 0 exists, e.g. K = 5, S = 10, v = 3/5,
   |b|/S = 4/5. It is NOT claimed to lie on Sigma.
Joins by reading (no program checks them): H16 and the C^1 graph structure of Sigma (note 16,
hand proof, needs review); the global reading; Pila-Wilkie and Bombieri-Pila (named, not read);
any transcendence statement. Named sorries below stand for those.
Nothing here is a float run. No outside source was read.
"""

from fractions import Fraction as Q  # F is fluorine in chemlean

from chemlean import *


@theorem
def the_radial_speed_squared_is_rational_for_a_rational_start():
    """Plane. R^2 = Y.Y > 0, v = (Y.V)/R. Then v^2 = (Y.V)^2/(Y.Y), rational in the data.
    So for rational Y, V: v is rational iff R is rational (when Y.V != 0)."""
    y1, y2, v1, v2, rr = (unknown(name) for name in ("Y1", "Y2", "V1", "V2", "R"))
    with given(rr > 0, rr * rr == y1 * y1 + y2 * y2):
        v = (y1 * v1 + y2 * v2) / rr
        return show(v * v == (y1 * v1 + y2 * v2) ** 2 / (y1 * y1 + y2 * y2))


@theorem
def the_speed_splits_into_radial_and_angular_parts():
    """Plane. R^2 = Y.Y > 0. |V|^2 = (Y.V)^2/R^2 + h^2/R^2 with h = Y1 V2 - Y2 V1
    (Lagrange identity). With v = Y.V/R and |b| = |h| this is |V|^2 = v^2 + b^2/S^2 at R = S."""
    y1, y2, v1, v2, rr = (unknown(name) for name in ("Y1", "Y2", "V1", "V2", "R"))
    with given(rr > 0, rr * rr == y1 * y1 + y2 * y2):
        h = y1 * v2 - y2 * v1
        return show(v1 * v1 + v2 * v2 == (y1 * v1 + y2 * v2) ** 2 / rr**2 + h * h / rr**2)


@theorem
def the_outer_energy_at_the_section_in_radial_and_angular_form():
    """F(0) = |V|^2 - 2K/S = v^2 + b^2/S^2 - 2K/S, from the Lagrange identity."""
    v, b, s, k = (unknown(name) for name in ("v", "b", "S", "K"))
    with given(s > 0):
        return show((v * v + b * b / (s * s)) - 2 * k / s == v * v + b * b / s**2 - 2 * k / s)


@theorem
def translating_a_graph_moves_it_onto_or_off_a_point():
    """For a function value fx = f(x0) and any target y0, the translate f + c with
    c = y0 - fx takes the value y0 at x0. Conversely f(x0) + c == y0 holds only for that c.
    So the set of translations c for which the graph of f + c meets a given point is a single
    value, and for a countable set of points it is countable."""
    fx, y0, c = (unknown(name) for name in ("fx", "y0", "c"))
    with given(c == y0 - fx):
        return show(fx + c == y0)


@theorem
def a_rational_zero_tide_start_with_zero_outer_energy_exists():
    """K = 5 (m1 = m2 = 1, m3 = 3), S = 10, v = 3/5, b/S = 4/5: F(0) = v^2 + (b/S)^2 - 2K/S
    = 9/25 + 16/25 - 1 = 0. The Kepler level has rational parabolic starts. This is NOT a point
    of Sigma: Sigma needs F(0) = -int F', which the tide makes nonzero in general."""
    return show(Q(3, 5) ** 2 + Q(4, 5) ** 2 - 2 * Q(1 + 1 + 3, 10) == 0)


@theorem
def the_equality_at_a_rational_start_is_a_rational_number_equal_to_a_tidal_integral():
    """Delta = 0 iff F(0) = -int_0^inf 2 V.W dt (r2-g5-p2-equality-as-exact-energy-integral,
    Theorem 1). For a rational start with S rational, F(0) is rational. So Sigma meets the
    rational starts exactly where a rational number equals an infinite-time integral of
    an algebraic vector field along its own orbit."""
    return sorry(
        "Theorem 1 of the energy-integral leaf: rests on H16, Theorem A, r1 tidal bounds, J4"
    )


@theorem
def sigma_is_a_c1_graph_over_the_data_and_the_class_is_closed_under_small_translation():
    """H16 (e): Sigma = graph of a C^1 function v* with values in [1/sqrt S, 3/sqrt S). The
    class of such functions with a slack in the bracket is closed under translation by small c
    (hand, section 2). That Sigma is in this class at all is H16."""
    return sorry("H16 (note 16, hand proof, needs review), strict slack in the bracket")


@theorem
def sigma_has_a_rational_point_or_has_none():
    """The question itself: exists rational x in Sigma, S >= S0, K a family of H16? Neither
    direction is shown. Existence would need a rational root of an infinite-time functional.
    Non-existence would need a transcendence theorem for stable-manifold values of an
    N-body flow; none is known to the author."""
    return sorry("open: arithmetic fork T3; no existence proof, no transcendence argument")


@theorem
def pila_wilkie_does_not_apply_without_definability_and_gives_only_a_count():
    """If Sigma were definable in an o-minimal structure, Pila-Wilkie would bound the rational
    points of height <= H in its transcendental part by O(H^eps). It would not exclude a finite
    set, and says nothing on its algebraic part. Definability of v* is open (AN open)."""
    return sorry("Pila-Wilkie / Bombieri-Pila (named, not read); definability of v* not shown")
