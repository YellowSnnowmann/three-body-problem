"""Finite bounds for the work of the distant mass, in the units of note 17.

Joins by reading: Newton's equation for the relative coordinates, tensor norm
bounds by counting contractions, Taylor's formula on the pair segment, and
integration along an outward leg. The radial and angular derivatives refer
to the same outer vector. This file checks coefficients and error allowances.
"""

from chemlean import *


@theorem
def the_two_offsets_cancel():
    """The weighted first moment vanishes, the second gives nu. The sum
    of the absolute third moments is no larger than the second."""
    w = unknown("first mass share")
    with given(w >= 0, w <= 1):
        v = 1 - w
        return (
            show(w * v - v * w == 0)
            and show(w * v**2 + v * w**2 == w * v)
            and show(w * v**3 + v * w**3 <= w * v, using=[2 * w**2 * v**2 >= 0])
        )


@theorem
def derivatives_of_inverse_distance():
    """Differentiate along any straight line. At Y+t q the inverse length
    is u, its dot product with q is z, and |q|^2 is fixed."""
    u, z, b = (
        unknown("inverse distance", above=0),
        unknown("dot"),
        unknown("length squared", above=0),
    )
    rates = [(u, -z * u**3), (z, b)]
    second = change(change(u, rates), rates)
    third = change(second, rates)
    fourth = change(third, rates)
    return (
        show(second == 3 * z**2 * u**5 - b * u**3)
        and show(third == 9 * z * b * u**5 - 15 * z**3 * u**7)
        and show(fourth == 9 * b**2 * u**5 - 90 * z**2 * b * u**7 + 105 * z**4 * u**9)
    )


@theorem
def taylor_remainders():
    """Constants for Psi, its Y gradient, and its q gradient respectively.
    In the last two claims after these, bound the full Y gradient and q dot T error."""
    third, fourth = 9 + 15, 9 + 90 + 105
    lower = 9 / 10
    return (
        third * 5**3 / (6 * lower**4) < 10**4
        and fourth * 5**3 / (6 * lower**5) < 10**5
        and third * 5**2 / (2 * lower**4) < 500
        and third * 5**2 / (2 * lower**4) < 1000
        and 5 * 500 < 10**4
    )


@theorem
def subtracting_the_tide_leaves_only_outer_work():
    """E'=q' dot T. Psi' includes the same term plus outer work."""
    energy, potential = unknown("pair energy"), unknown("tidal potential")
    inner, outer = unknown("inner work rate"), unknown("outer work rate")
    return show(change(energy - potential, [(energy, inner), (potential, inner + outer)]) == -outer)


@theorem
def the_inverse_square_integral():
    """Split at speed 1/sqrt(S). Integrate R'/R² first, then -2R''."""
    root = unknown("sqrt(S)", above=0)
    fast, slow = unknown("fast integral"), unknown("slow integral")
    with given(fast <= root / root**2, slow <= 2 / root):
        return show(fast + slow <= 3 / root)


@theorem
def the_radial_weight_falls():
    """The positive integration weight is minus the rate of (S/R)^3."""
    S, R = unknown("section", above=0), unknown("distance", above=0)
    v, b = unknown("speed"), unknown("acceleration")
    rates = [(R, v), (v, b)]
    weight = 3 * S**3 * v / R**4
    with given(v >= 0, b <= 0):
        return show(change((S / R) ** 3, rates) == -weight) and show(change(weight, rates) <= 0)


@theorem
def the_terminal_potential_is_small():
    """lambda/(L-5) <= 2 eta/10^5 by lambda=gamma/nu and L=10^5 S^3/nu."""
    L, lam, eta = (unknown(k, above=0) for k in ("last radius", "mass ratio", "eta"))
    with given(L >= 10, L * eta == 10**5 * lam):
        return show(lam / (L - 5) <= 2 * eta / 10**5, using=[L - 5 >= L / 2])


@theorem
def energy_error_in_units_of_eta():
    """Use S >= 10^16 and H/sqrt(S)<=10^-8. The terminal quadrupole
    is at most 25/100^3 since L>=100S. Both Taylor endpoints are charged."""
    section = 10**16
    upper = (
        1 / 1000
        + 2 / 10**5
        + 25 / 100**3
        + 2 * 10**4 / section
        + 10**5 / (4 * section)
        + 3000 / 10**8
    )
    return upper < 1 / 100


@theorem
def the_energy_ceiling_during_the_leg():
    """A first estimate using |F|<=50, the radial weight has mass at most one."""
    energy, local, future = unknown("scaled energy excess"), unknown("local"), unknown("integral")
    with given(energy <= (local - future) / 2 + 1 / 100, local <= 50, future >= -50):
        return show(energy <= 51)
