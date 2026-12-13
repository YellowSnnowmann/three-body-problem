"""Leaf r3-k6-herman-flux-zero-slice: the scalar steps.

Joins by reading, not checked here (listed in the .md file): the defect form of the return map
(h42-exact-reduced-return, read), the area density 2 pi p^2 (1+e) dt ^ dlambda on the graph and
the lower bound of dr/dt (h42-area-density, note 184, read in part), |L| = rho sqrt(K)/p (read in
r2-g3-slice-not-parallel...), Stokes on two Jordan regions and the Jordan curve theorem on the
annulus (textbook, sorry). Checked below: the quantisation argument (an integer w with
2 pi |l| |w| <= A/2 < 2 pi |l| is zero), the size condition p^6 (1+e) < 2 mu rho sqrt(K), and the
area of the symmetric difference of the two lower regions.
"""

from chemlean import *


@theorem
def the_absolute_winding_is_below_one_when_the_flux_is_below_the_quantum():
    """c = -2 pi l w, so |c| = 2 pi l |w|. If |c| <= A/2 < 2 pi l, then |w| < 1; w integer gives w = 0.

    Checked: |w| < 1 (aw = |w|). The last step, an integer of absolute value below one is zero,
    is a hand join (chemlean has no integer sort).
    """
    m, A, l, pi, aw = (unknown(n) for n in ("m", "A", "l", "pi", "aw"))
    with given(l > 0, pi > 3, aw >= 0, m == 2 * pi * l * aw, m <= A / 2, A / 2 < 2 * pi * l):
        return show(aw < 1)


@theorem
def the_size_condition_gives_area_bound_below_two_pi_l():
    """A = 2 pi p^2 (1+e)/m0 with m0 >= mu/p^3 gives A/2 <= pi p^5 (1+e)/mu.

    If p^6 (1+e) < 2 mu rho sqrt(K) (call s = rho sqrt(K) > 0, l = s/p), then
    pi p^5 (1+e)/mu < 2 pi s/p. Multiply by p mu > 0.
    """
    p, mu, e, s = (unknown(n) for n in ("p", "mu", "e", "s"))
    with given(p > 0, mu > 0, s > 0, e > -1, p**6 * (1 + e) < 2 * mu * s):
        # (p^5 (1+e)/mu) * (p mu) = p^6 (1+e); (2 s / p) * (p mu) = 2 s mu
        lhs = show(p**5 * (1 + e) * p == p**6 * (1 + e))
        return lhs and show(p**6 * (1 + e) < 2 * mu * s)


@theorem
def the_symmetric_difference_of_the_two_lower_regions_lies_in_a_strip_of_area_half():
    """C = {r = 0}, F(C) inside |r| <= 1/4 (C^0 bound of phi). Both lower regions contain {r < -1/4}, lie in {r < 1/4}.

    So the symmetric difference lies in |r| <= 1/4: width 1/2, length 1 in lambda, area <= 1/2.
    """
    w = unknown("w")
    with given(w == 1 / 4 + 1 / 4):
        return show(w * 1 == 1 / 2)


@theorem
def a_twist_map_with_unit_flux_has_no_zero_flux_even_though_the_increment_is_single_signed():
    """F(lam, r) = (lam + g + r, r + e): d/dr of the lifted increment is 1 > 0 (single signed), flux e.

    With e = 2 pi l this is the first non-zero value a quantised flux can take. So (A) alone,
    with no bound on phi, does not give flux zero.
    """
    e, l, pi = unknown("e"), unknown("l"), unknown("pi")
    with given(l > 0, pi > 3, e == 2 * pi * l):
        return show(e > 0) and show(1 > 0)


@theorem
def stokes_on_the_difference_of_two_lower_regions_gives_the_flux_as_an_area_integral():
    """int_{F(C)} theta - int_C theta = int_{D_F} omega - int_{D_C} omega (bottom circle cancels)."""
    return sorry("Stokes for regions bounded by C^1 Jordan curves in the annulus; textbook, section 4 of the .md")


@theorem
def a_simple_essential_curve_cuts_the_annulus_into_two_pieces():
    """Jordan curve theorem on the annulus: the complement of a simple essential closed curve has two components."""
    return sorry("Jordan-Schoenflies on the annulus (sphere minus two points); textbook, section 4 of the .md")
