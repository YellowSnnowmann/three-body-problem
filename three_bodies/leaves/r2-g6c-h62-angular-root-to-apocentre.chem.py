"""Scalar checks for leaf r2-g6c-h62-angular-root-to-apocentre (note 185 s.3).

Joins by reading, not checked here (all listed in the markdown): the form of U
(hypothesis HU: U = p^6 xi^3 u with u smooth, bounded with fixed finitely many
derivatives, all variables); the closed form B = -K p^2 (1-e^2)/(2 q0); the
perturbation rates of note 185 s.3; the frame rate Omega of note 183 s.2;
smoothness of q0 in (p, C). This file checks only algebra and exponent counts.
The implicit function theorem and Taylor expansion are textbook and are named
sorries, not programs.
"""

from chemlean import *


@theorem
def energy_identity_gives_e_squared():
    """-p^2 D = rho B + U with rho B = -rho K p^2 (1-e^2)/(2 q0) gives (3) without F."""
    rho, K, p, q0, e, D, U = (unknown(n) for n in ("rho", "K", "p", "q0", "e", "D", "U"))
    with given(rho > 0, K > 0, p > 0, q0 > 0):
        with given(-p**2 * D == -rho * K * p**2 * (1 - e**2) / (2 * q0) + U):
            return show(e**2 == 1 - 2 * q0 * D / (rho * K) - 2 * q0 * U / (rho * K * p**2))


@theorem
def potential_term_is_p_fourth_w_cubed():
    """U = p^6 xi^3 u, xi = W/q0: 2 q0 U/(rho K p^2) = (2/(rho K q0^2)) p^4 W^3 u."""
    rho, K, p, q0, W, u = (unknown(n) for n in ("rho", "K", "p", "q0", "W", "u"))
    with given(rho > 0, K > 0, p > 0, q0 > 0):
        U = p**6 * (W / q0) ** 3 * u
        return show(2 * q0 * U / (rho * K * p**2) == 2 * p**4 * W**3 * u / (rho * K * q0**2))


@theorem
def e_difference_from_squares():
    """e^2 - e0^2 = -eta, e + e0 >= 1: |e - e0| <= |eta| (two signs of eta)."""
    e, e0, eta = (unknown(n) for n in ("e", "e0", "eta"))
    with given(e + e0 >= 1, e**2 - e0**2 == -eta, eta >= 0):
        return show(e0 - e <= eta) and show(e0 - e >= 0)


@theorem
def e_difference_from_squares_other_sign():
    e, e0, eta = (unknown(n) for n in ("e", "e0", "eta"))
    with given(e + e0 >= 1, e**2 - e0**2 == eta, eta >= 0):
        return show(e - e0 <= eta) and show(e - e0 >= 0)


@theorem
def e0_between_one_minus_two_x_and_one_minus_x():
    """e0^2 = 1-2x, 0 <= x <= 1/8, e0 > 0: 1-2x <= e0 <= 1-x. So 1-e0 is between x and 2x."""
    e0, x = unknown("e0"), unknown("x")
    with given(x >= 0, x <= 1 / 8, e0 > 0, e0**2 == 1 - 2 * x):
        return show(e0 <= 1 - x) and show(e0 >= 1 - 2 * x)


@theorem
def w0_comparable_upper():
    """c in [-1,1], 0 <= dl <= 1/4: W0 = 1 + c - dl c <= 2 (dl + 1 + c)."""
    c, dl = unknown("c"), unknown("dl")
    with given(c >= -1, c <= 1, dl >= 0, dl <= 1 / 4):
        return show(1 + c - dl * c <= 2 * (dl + 1 + c))


@theorem
def w0_comparable_lower():
    """Same range: W0 = 1 + c - dl c >= (dl + 1 + c)/4."""
    c, dl = unknown("c"), unknown("dl")
    with given(c >= -1, c <= 1, dl >= 0, dl <= 1 / 4):
        return show(1 + c - dl * c >= (dl + 1 + c) / 4)


@theorem
def w_fixed_point_form():
    """W = W0 + s W^3 g c (from W = W0 + (e-e0) cos psi, e-e0 = s W^3 g) gives W (1 - s W^2 g c) = W0."""
    W, W0, s, g, c = (unknown(n) for n in ("W", "W0", "s", "g", "c"))
    with given(W == W0 + s * W**3 * g * c):
        return show(W * (1 - s * W**2 * g * c) == W0)


@theorem
def inverse_factor_bound():
    """0 <= a <= 1/4: (1+2a)(1-a) >= 1, so 1/(1-a) <= 1+2a; and 1/(1-a) >= 1."""
    a = unknown("a")
    with given(a >= 0, a <= 1 / 4):
        return show((1 + 2 * a) * (1 - a) >= 1) and show((1 - a) * 1 <= 1)


@theorem
def inverse_factor_bound_negative():
    """-1/4 <= a <= 0: 1+2a <= 1/(1-a) <= 1-2a."""
    a = unknown("a")
    with given(a >= -1 / 4, a <= 0):
        return show((1 + 2 * a) * (1 - a) <= 1) and show((1 - 2 * a) * (1 - a) >= 1)


@theorem
def rate_exponents():
    """M = p^6. Extra N rate p M xi^4 over chi rate p^3 xi^2 is p^4 xi^2. dA rate p M xi^3 over it is p^4 xi."""
    p, xi = unknown("p"), unknown("xi")
    with given(p > 0, xi > 0):
        M = p**6
        return (
            show(p * M * xi**4 / (p**3 * xi**2) == p**4 * xi**2)
            and show(p * M * xi**3 / (p**3 * xi**2) == p**4 * xi)
        )


@theorem
def frame_rate_exponent():
    """Omega = -2 a0 p^3 c W x^2 with c = c1 p, |c1|,|W|,|x| bounded: |Omega| <= 2 a0 |c1| |W| p^4."""
    a0, p, c1, W = (unknown(n) for n in ("a0", "p", "c1", "W"))
    with given(a0 > 0, p > 0):
        return show(2 * a0 * p**3 * (c1 * p) * W == 2 * a0 * c1 * W * p**4)


@theorem
def ift_derivative_in_e_bounded_below():
    """dF/de = 2 e + r, |r| <= 1/4 and e >= 3/4 gives dF/de >= 5/4."""
    e, r = unknown("e"), unknown("r")
    with given(e >= 3 / 4, r >= -1 / 4):
        return show(2 * e + r >= 5 / 4)


@theorem
def hypothesis_form_of_U():
    """HU. U = p^6 xi^3 u(xi, N, zeta, z, p) with u and fixed finitely many derivatives bounded, e-slot included."""
    return sorry("HU: multipole expansion of the averaged tide plus the p^12 xi^3 remainder of note 185 (1) with derivative bounds; H61, read not derived")


@theorem
def implicit_function_theorem_and_taylor():
    """IFT gives a C^k root with the stated bounds; Taylor of w-1 in s."""
    return sorry("textbook IFT with parameters and Taylor remainder; hypotheses checked in the markdown, theorem not formalised")


@theorem
def frame_and_perturbation_rates():
    """dtheta/dchi, dpsi/dchi are 1+O(p^4): Omega from note 183 s.2 and the perturbation rates of note 185 s.3."""
    return sorry("Poisson bracket scalings (bracket factor p/rho, scaled variables) of note 52; frame rate Omega of note 183 s.2; read, not re-derived")
