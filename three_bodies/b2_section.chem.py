"""Scalar energy and potential checks for the B2 section.

The variables and equations are those of the reduced map in `kam_b2_map.py`.
The derivation from Newton's equations to this section system, and continuity
of V as the section is crossed, are hand joins. Differentiation below is
checked by chemlean's formal `change` operation. No orbit integration is used.
"""

from chemlean import *

_H = exact("-22627/26250")
_COUPLING = exact("2/5")
_WEIGHT = exact("4/21")


@theorem
def the_formal_derivatives_of_the_potential():
    """Differentiate at fixed X, using D² = 1/4 + X²W²."""
    w, x, d = unknown("W", above=0), unknown("X"), unknown("D", above=0)
    with given(d**2 == exact("1/4") + x**2 * w**2):
        d_rate = x**2 * w / d
        rates = [(w, 1), (d, d_rate)]
        potential = w**2 - 2 * w - _COUPLING * w / d
        first = 2 * w - 2 - exact("1/10") / d**3
        second = 2 + exact("3/10") * w * x**2 / d**5
        return (
            show(change(d**2, rates) == 2 * x**2 * w)
            and show(change(potential, rates) == first)
            and show(change(first, rates) == second)
        )


@theorem
def the_section_energy_is_exact_at_b2():
    """At the named B2 section point, the scalar Hamiltonian is exactly H."""
    w, x, u, w_rate = exact("121/50"), exact(0), exact("11/20"), exact(0)
    d = sqrt(exact("1/4") + x**2 * w**2)
    potential = w**2 - 2 * w - _COUPLING * w / d
    h = w_rate**2 + _WEIGHT * u**2 + potential
    return d == exact("1/2") and h == _H


@theorem
def potential_at_one_is_below_minus_one():
    """For every section X, D >= 1/2, hence V(1) <= -1 < H."""
    x, d = unknown("X"), unknown("D", above=0)
    with given(d**2 == exact("1/4") + x**2):
        value = 1 - 2 - _COUPLING / d
        return show(value <= -1) and show(_H > -1)


@theorem
def negative_energy_bounds_the_section_coordinate():
    """H < 0 and nonnegative kinetic terms imply 0 < W < 14/5."""
    w, d, w_rate, u = (
        unknown("W", above=0),
        unknown("D", above=0),
        unknown("W prime"),
        unknown("U"),
    )
    with given(
        d**2 >= exact("1/4"),
        w_rate**2 + _WEIGHT * u**2 + w**2 - 2 * w - _COUPLING * w / d == _H,
    ):
        potential = w**2 - 2 * w - _COUPLING * w / d
        show(d >= exact("1/2"), using=[d**2 >= exact("1/4")])
        return (
            show(potential >= w**2 - exact("14/5") * w, using=[d >= exact("1/2")])
            and show(potential <= _H)
            and show(w < exact("14/5"))
        )


@theorem
def the_potential_is_strictly_convex_for_positive_w():
    """V'' = 2 + (3/10) W X² / D⁵ is at least 2 for W > 0."""
    w, x, d = unknown("W", above=0), unknown("X"), unknown("D", above=0)
    second = 2 + exact("3/10") * w * x**2 / d**5
    return show(second >= 2)


@theorem
def the_high_energy_root_is_above_one():
    """The high root lies between 1 and 3; strict convexity makes it unique above 1."""
    x, d1, d3 = unknown("X"), unknown("D at 1", above=0), unknown("D at 3", above=0)
    with given(
        d1**2 == exact("1/4") + x**2,
        d3**2 == exact("1/4") + 9 * x**2,
    ):
        v1 = -1 - _COUPLING / d1
        v3 = 9 - 6 - 3 * _COUPLING / d3
        return show(v1 <= -1) and show(_H > -1) and show(v3 >= exact("3/5")) and show(_H < 0)


@theorem
def the_section_equation_gives_w_double_prime():
    """The reduced equation W'' = 1 + 1/(20 D³) - W equals -V'/2."""
    w, d = unknown("W", above=0), unknown("D", above=0)
    w_accel = 1 + exact("1/20") / d**3 - w
    first = 2 * w - 2 - exact("1/10") / d**3
    return show(w_accel == -first / 2)
