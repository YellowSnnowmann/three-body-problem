"""Leaf r2-g4-exactness-period-join: the scalar steps.

Joins by reading, not checked here (listed in the .md file): J1, J2, J4, J5 and Claims A, B, C of
h42-exact-reduced-return (read, not redone); the slice bound along segments of
r2-g3-slice-not-parallel-to-L-along-segments (read); Stokes and homology invariance of
periods of closed forms (textbook). Differential forms are not in chemlean, so those are
named `sorry`. Checked below: the period algebra c = -2 pi |l| w, the equivalence c = 0 iff
w = 0, and a toy area-preserving twist with nonzero flux, which has an essential circle
disjoint from its image.
"""

from chemlean import *


@theorem
def period_of_the_defect_is_minus_two_pi_l_times_the_winding():
    """Phi*theta - theta = dW - |l| dpsi. dW has period 0 (W single valued); dpsi has period 2 pi w.

    So c = 0 - |l| (2 pi w).
    """
    c, W_per, l, pi, w = (unknown(n) for n in ("c", "W_per", "l", "pi", "w"))
    with given(W_per == 0, c == W_per - l * (2 * pi * w)):
        return show(c == -2 * pi * l * w)


@theorem
def flux_vanishes_exactly_when_the_winding_vanishes():
    """With |l| > 0 (J4) and pi > 0: c = -2 pi |l| w gives c = 0 iff w = 0."""
    c, l, pi, w = (unknown(n) for n in ("c", "l", "pi", "w"))
    with given(l > 0, pi > 0, c == -2 * pi * l * w, w == 0):
        forward = show(c == 0)
    with given(l > 0, pi > 0, c == -2 * pi * l * w, c == 0):
        backward = show(w == 0)
    return forward and backward


@theorem
def a_nonzero_winding_gives_a_nonzero_flux():
    """w >= 1 (one extra turn) gives c <= -2 pi |l| < 0. First the product bound m w >= m for m > 0, w >= 1."""
    m, w, c = unknown("m"), unknown("w"), unknown("c")
    with given(m > 0, w >= 1, c == -2 * (m * w)):
        return show(m * w >= m) and show(c <= -2 * m) and show(c < 0)


@theorem
def a_closed_one_form_added_to_the_primitive_does_not_change_the_flux():
    """kappa closed with period P on the generator. F_* C = C in H_1, so the period of F*kappa is P too.

    The change in c is P - P = 0, so c is a property of omega and F, not of the primitive.
    """
    P_C, P_FC = unknown("P_C"), unknown("P_FC")
    with given(P_FC == P_C):
        return show(P_FC - P_C == 0)


@theorem
def a_shear_with_constant_shift_preserves_area_and_has_flux_epsilon():
    """F(lam, r) = (lam + g + r, r + e), alpha = r dlam, omega = dr ^ dlam.

    Jacobian det = 1 * 1 - 1 * 0 = 1, so F*omega = omega. On C = {r = r0}, the image is {r = r0 + e}
    traversed once in lam, so int_{F(C)} alpha - int_C alpha = (r0 + e) - r0 = e.
    F(C) is disjoint from C when e != 0, so (b) fails and so does the intersection property.
    """
    e, r0 = unknown("e"), unknown("r0")
    det_ok = show(1 * 1 - 1 * 0 == 1)
    flux = show((r0 + e) * 1 - r0 * 1 == e)
    with given(e != 0):
        disjoint = show(r0 + e != r0)
    return det_ok and flux and disjoint


@theorem
def the_defect_form_is_closed_whenever_the_return_preserves_omega():
    """d(Phi*theta - theta) = Phi*omega - omega, and Phi*theta - theta = dW - |l| dpsi has d = 0 - |l| d(dpsi) = 0."""
    return sorry(
        "d^2 = 0 and naturality of d on forms; chemlean has no differential forms. Proved in words in section 3 of the .md"
    )


@theorem
def a_closed_one_form_has_equal_periods_on_homologous_loops():
    """Two simple closed curves of winding 1 in the annulus are homologous (H_1 = Z, the class is the winding), so Stokes on a 2-chain gives equal periods."""
    return sorry(
        "homology invariance of periods of closed forms and H_1(annulus) = Z via the winding number; textbook, section 2 of the .md"
    )


@theorem
def the_circle_valued_angle_has_zero_winding_when_the_segments_stay_in_the_slice_domain():
    """Homotopy (x, t) -> theta_g(phi^{t tau(x)} x) on C x [0,1] from the constant 0 to psi o C."""
    return sorry(
        "homotopy invariance of the winding number of a map of a circle to a circle; textbook, section 4 of the .md"
    )
