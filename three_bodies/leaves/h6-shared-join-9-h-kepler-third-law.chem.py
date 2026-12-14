"""Scalar checks for the shared join h6-shared-join-9-h-kepler-third-law (see the .md beside it).

The join is the Kepler mean-motion law for the normalized two-body problem of the consumer
h4-k3-twist-fixed-tube-majorant.  With the semimajor axis a = -mu/(2E), energy E = H_inner < 0,
and the Delaunay action I = mu sqrt(a), the mean motion is

    omega = a**(-3/2) = (-2 E / mu)**(3/2) = mu**3 / I**3,

and E = -mu**3/(2 I**2), so dE/dI = mu**3/I**3 = omega.  The proof, which derives the period
T = 2 pi a**(3/2) from energy and angular-momentum conservation and the radial integral, is in
the .md.  This program checks only the scalar algebra in the p-free, d-free constants mu, E, a,
I, and the normalization factor.

The fractional powers are checked in their exact positive form: every quantity below is positive,
so an equality of squares (or of cubes, with the common sign) is the same as the equality of the
root.  `tp` stands for 2 pi, a positive constant; nothing below uses its value.

Joins made by reading (no program checks them): none.  The conservation laws, the radial integral
and its substitution r = a (1 - e cos xi) are the hand proof.  No float run is made.  There is
no named sorry.
"""

from chemlean import *

mu = unknown("mu", above=0)
E = unknown("E")
a = unknown("a", above=0)
I = unknown("I", above=0)  # noqa: E741
T = unknown("T", above=0)
omega = unknown("omega", above=0)
tp = unknown("tp", above=0)
kappa = unknown("kappa", above=0)
p = unknown("p")
d = unknown("d")


# ---------------------------------------------------------------- the axis and the energy ratio


@theorem
def the_semimajor_axis_is_positive_and_reciprocal_to_the_energy_ratio():
    """E < 0 and 2 a E = -mu give a > 0 and a (-2 E/mu) = 1, i.e. 1/a = -2E/mu.

    This is the sign and reciprocal step behind a**(-3/2) = (-2E/mu)**(3/2)."""
    ex = [mu == 2, E == -1, a == 1]
    with given(E < 0, 2 * a * E == -mu, example=ex):
        return show(a > 0) and show(a * (-2 * E / mu) == 1)


@theorem
def the_inverse_cube_of_the_axis_is_the_cube_of_the_energy_ratio():
    """With 2 a E = -mu, a**-3 = (-2 E/mu)**3.

    Both sides are positive, so this is exactly a**(-3/2) = (-2E/mu)**(3/2) after taking the
    positive square root."""
    ex = [mu == 2, E == -1, a == 1]
    with given(E < 0, 2 * a * E == -mu, example=ex):
        return show(a**-3 == (-2 * E / mu) ** 3)


# ---------------------------------------------------------------- the Delaunay action


@theorem
def the_delaunay_action_squares_to_the_mass_squared_times_the_axis():
    """I = mu sqrt(a) gives I**2 = mu**2 a and mu**6 / I**6 = a**-3, i.e. mu**3/I**3 = a**(-3/2)."""
    ex = [mu == 2, a == 1, I == 2]
    with given(mu * sqrt(a) == I, example=ex):
        return show(mu**2 * a == I**2) and show(mu**6 / I**6 == a**-3)


@theorem
def the_square_root_form_is_the_delaunay_ratio():
    """a**(-3/2), written exactly as sqrt(a**-3), equals mu**3/I**3 when I = mu sqrt(a)."""
    ex = [mu == 2, a == 4, I == 4]
    with given(mu * sqrt(a) == I, example=ex):
        return show(sqrt(a**-3) == mu**3 / I**3)


@theorem
def the_energy_is_minus_mu_cubed_over_twice_the_action_squared():
    """E = -mu/(2a), I**2 = mu**2 a give E = -mu**3/(2 I**2), equivalently 2 E I**2 = -mu**3."""
    ex = [mu == 2, E == -1, a == 1, I == 2]
    with given(E < 0, 2 * a * E == -mu, mu * sqrt(a) == I, example=ex):
        return show(-(mu**3) / (2 * I**2) == E) and show(-(mu**3) == 2 * E * I**2)


# ---------------------------------------------------------------- Kepler's third law and omega


@theorem
def the_period_and_mean_motion_satisfy_the_third_law():
    """omega T = tp (tp = 2 pi) and T = tp a**(3/2) give omega**2 = a**-3.

    This is the mean-motion form of Newton's third law: T = 2 pi a**(3/2) means omega = a**(-3/2).
    The value of tp is never used."""
    ex = [a == 4, T == 8, omega == 1 / 8, tp == 1]
    with given(omega * T == tp, tp * sqrt(a**3) == T, example=ex):
        return show(omega**2 == a**-3) and show(tp**2 * a**3 == T**2)


@theorem
def the_mean_motion_squared_is_the_energy_ratio_cubed():
    """omega**2 = a**-3 and 2 a E = -mu give omega**2 = (-2 E/mu)**3, the square of
    omega = (-2E/mu)**(3/2) for the positive omega."""
    ex = [mu == 2, E == -1, a == 1, omega == 1]
    with given(E < 0, 2 * a * E == -mu, omega**2 == a**-3, example=ex):
        return show(omega**2 == (-2 * E / mu) ** 3)


@theorem
def the_mean_motion_squared_is_the_inverse_delaunay_action_cubed():
    """omega**2 = a**-3 and I = mu sqrt(a) give omega**2 = mu**6/I**6, i.e. omega = mu**3/I**3."""
    ex = [mu == 2, a == 1, I == 2, omega == 1]
    with given(mu * sqrt(a) == I, omega**2 == a**-3, example=ex):
        return show(omega**2 == mu**6 / I**6)


@theorem
def the_hamiltonian_derivative_is_the_mean_motion():
    """H(I) = -mu**3/(2 I**2) has dH/dI = mu**3/I**3, which is omega.  This is the consumer's
    dH_inner/dI = omega, i.e. dI/dH_inner = 1/omega."""
    ex = [mu == 2, I == 1]
    with given(I > 0, mu > 0, example=ex):
        return show(change(-(mu**3) / (2 * I**2), [(I, 1)]) == mu**3 / I**3)


@theorem
def the_mean_motion_carries_no_outer_parameters():
    """mu**3/I**3 has no p or d: differentiating it in either outer parameter gives exactly 0.

    The consumer needs every constant free of p and d; this is the scalar shadow of that."""
    ex = [mu == 2, I == 1, p == 0, d == 0]
    with given(I > 0, example=ex):
        return show(change(mu**3 / I**3, [(p, 1)]) == 0) and show(
            change(mu**3 / I**3, [(d, 1)]) == 0
        )


@theorem
def a_nonunit_gravitational_parameter_leaves_its_square_in_the_law():
    """If the period is T = tp sqrt(a**3/kappa) (GM_eff = kappa) and omega T = tp, then
    omega**2 a**3 = kappa.  The consumer's kappa = 1 is exactly what makes omega = a**(-3/2)
    and hence omega = mu**3/I**3; a general kappa leaves the factor sqrt(kappa)."""
    ex = [a == 4, kappa == 4, T == 4, omega == 1 / 4, tp == 1]
    with given(omega * T == tp, tp * sqrt(a**3 / kappa) == T, example=ex):
        return show(omega**2 * a**3 == kappa)
