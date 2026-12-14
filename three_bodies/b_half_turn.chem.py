"""Algebra for the half-turn radial comparison.

Joins by reading: the scaled variables satisfy I=(r^2-1)/2, 1<=r<=a,
I''=2 E_pair+1/r+q dot T, and the stated decompositions of E_pair+1/2
and q dot T. The decomposition remainders are combined algebraically here;
their sizes and the force projection are not proved. In the half-turn integral,
x=cos(t) changes the integrand to the stated polynomial; that change of
variables and the use of the fundamental theorem of calculus are hand joins.
The polynomial derivative is checked with chemlean's change operator and its
endpoint difference is checked below. The inertia remainder parametrizes
r=1+s with s>=0, so the boundary r=1 is included.
"""

from chemlean import *


@theorem
def inverse_radius_controls_inertia():
    """For 1<=r<=a, 1-1/r >= 2I/(a(a+1)), where I=(r^2-1)/2."""
    r, a = unknown("r", above=0), unknown("a", above=0)
    with given(r >= 1, a >= r):
        numerator = (r - 1) * (a - r) * (a + r + 1)
        return show(numerator >= 0) and show(1 - 1 / r >= (r**2 - 1) / (a * (a + 1)))


@theorem
def radial_inertia_remainder_is_quadratic():
    """For r>=1, 0<=I-(1-1/r)<=2I^2, with I=(r^2-1)/2."""
    s = unknown("r minus 1")
    r = s + 1
    with given(s >= 0):
        remainder = (r**2 - 1) / 2 - (1 - 1 / r)
        inertia = (r**2 - 1) / 2
        return show(remainder >= 0) and show(remainder <= 2 * inertia**2)


@theorem
def perturbation_identity_for_inertia():
    """The E_pair and tidal decompositions give I''+I=eps(2F-Fbar)+remainder."""
    eps, F, Fbar = unknown("eps"), unknown("F"), unknown("Fbar")
    energy_remainder = unknown("energy remainder")
    force_remainder = unknown("force remainder")
    E_pair, tidal = unknown("E_pair"), unknown("q dot T")
    radial_remainder = unknown("I minus 1 minus 1 over r")
    I_second_plus_I, total_remainder = (
        unknown(name) for name in ("I'' plus I", "combined remainder")
    )
    with given(
        E_pair + 1 / 2 == eps * (F - Fbar) / 2 + energy_remainder,
        tidal == eps * F + force_remainder,
        I_second_plus_I == 2 * E_pair + 1 + radial_remainder + tidal,
        total_remainder == 2 * energy_remainder + force_remainder + radial_remainder,
    ):
        return show(I_second_plus_I == eps * (2 * F - Fbar) + total_remainder)


@theorem
def half_turn_polynomial_integral():
    """The changed integrand has integral p-2 from -1 to 1, at most -1."""
    p = unknown("p")
    Fbar = unknown("Fbar")
    with given(p >= 0, p <= 1, Fbar == 3 * p / 2 - 1):
        x = unknown("x")
        primitive = Fbar * x + 2 * p * x**3 - 3 * p * x
        integrand = Fbar + 3 * p * (2 * x**2 - 1)
        derivative = change(primitive, [(x, 1)])
        at_one = Fbar + 2 * p - 3 * p
        at_minus_one = -Fbar - 2 * p + 3 * p
        integral = at_one - at_minus_one
        return show(derivative == integrand) and show(integral == p - 2) and show(p - 2 <= -1)


@theorem
def half_turn_with_finite_error_margin():
    """For p<=101/100 the same integral is at most -99/100."""
    p = unknown("p")
    Fbar = unknown("Fbar")
    with given(p >= 0, p <= 101 / 100, Fbar == 3 * p / 2 - 1):
        x = unknown("x")
        primitive = Fbar * x + 2 * p * x**3 - 3 * p * x
        integrand = Fbar + 3 * p * (2 * x**2 - 1)
        derivative = change(primitive, [(x, 1)])
        at_one = Fbar + 2 * p - 3 * p
        at_minus_one = -Fbar - 2 * p + 3 * p
        integral = at_one - at_minus_one
        return (
            show(derivative == integrand) and show(integral == p - 2) and show(p - 2 <= -99 / 100)
        )


@theorem
def positive_sine_kernel_derivative():
    """For the oscillator identities, (v s - omega I c)'=(b+omega^2 I)s."""
    inertia, v, b, sine, cosine, omega = (
        unknown(name) for name in ("I", "v", "b", "s", "c", "omega")
    )
    kernel = v * sine - omega * inertia * cosine
    derivative = change(
        kernel,
        [(inertia, v), (v, b), (sine, omega * cosine), (cosine, -omega * sine)],
    )
    return show(derivative == (b + omega**2 * inertia) * sine)


@theorem
def positive_kernel_endpoint_bound():
    """Nonnegative endpoints and mean bound give I0<=32*153*eta."""
    I0, I1, eta = unknown("I0"), unknown("I1"), unknown("eta")
    with given(I0 >= 0, I1 >= 0, eta >= 0, 8 * 153 * eta >= (I0 + I1) / 4):
        return show(32 * 153 * eta >= I0)
