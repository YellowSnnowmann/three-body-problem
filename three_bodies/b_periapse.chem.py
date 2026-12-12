"""Scalar checks for the averaged periapse map in note 20.

Joins by reading include the canonical changes of coordinates, Hamilton's
equations, the regular time change, analytic bounds on the two truncations,
the exactness and continuation of the return map and its identification
with physical passages. The family comparison is asymptotic in 1/n.
"""

from chemlean import *


@theorem
def the_reduced_energy_is_constant():
    """The partials are those of B + t^4 w^3 U/f, with j=C-tG/f substituted.

    The regular time change multiplies the vector field by 1/(t^3 w^2).
    Denote U_g and its reduced G derivative by x and y respectively.
    """
    x, y, w, t, j, f = (unknown(name) for name in ("x", "y", "w", "t", "j", "f"))
    bw, bp = unknown("energy_w"), unknown("energy_p")
    with given(f > 0):
        bg = t**4 * w**3 * x / f
        bG = -t * j * w**2 / f + t**4 * w**3 * y / f
        G_rate = -(t**3) * w * x
        g_rate = -j + t**3 * w * y
        return show(bw * (-bp) + bp * bw + bg * g_rate + bG * G_rate == 0)


@theorem
def the_trace_generates_a_strict_twist():
    """The leading generator is -D times tr M for a positive D."""
    D, a, L, G = (unknown(name, above=0) for name in ("D", "a", "L", "G"))
    trace = a**2 * (1 + 3 * (1 - G**2 / L**2) / 2)
    first = change(-D * trace, [(G, 1)])
    return (
        show(first == 3 * D * a**2 * G / L**2)
        and show(first > 0)
        and show(change(first, [(G, 1)]) > 0)
    )


@theorem
def an_approximate_integral_limits_the_spin_change():
    """A generator within d of its leading term, with total drift <=d."""
    initial, final, first, last = (
        unknown(name) for name in ("initial", "final", "leading initial", "leading final")
    )
    d = unknown("tolerance", above=0)
    with given(last <= final + d, final <= initial + d, initial <= first + d):
        return show(last - first <= 3 * d)


@theorem
def the_rational_families_are_on_the_parabolic_conic():
    n = unknown("n", above=0)
    r, v = 3 * n**2, 2 / n
    return show(v**2 / 2 - 6 / r == 0) and show(r * v / n == 6)


@theorem
def the_two_directions_have_opposite_leading_signs():
    """The inner binary has unit separation, transverse speed 5/2 and kappa=4."""
    energy = (5 / 2) ** 2 / 2 - 4
    a = -2 / energy
    offset = a - 1
    xx = a**2 / 2 + 2 * offset**2
    yy = (a**2 - offset**2) / 2
    factor = -6 * (3 / 16) / (2 * 3**3)
    return (
        a == 16 / 7
        and offset == 9 / 7
        and factor * (2 * xx - yy) == -985 / 4704
        and factor * (2 * yy - xx) == 115 / 2352
    )
