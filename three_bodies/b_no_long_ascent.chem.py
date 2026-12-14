"""Why an ascent through the slab in note 17 forces a hit.

The joins by reading are the Jacobi normalization and conservation laws, selecting
the ascending arc, the derivative and integral estimates in b_tidal_work, and the
two uses of the positive kernel in b_half_turn. The weights, times and phase are
identified in the note. The scalar checks do not verify the vector estimates.
"""

from chemlean import *

_work = use("b_tidal_work")
_half = use("b_half_turn")
_radial = use("b_radial")


@theorem
def a_near_pair_stays_inside_five():
    """The potential of the distant body costs at most 1/100. E <= -2/5."""
    r = unknown("pair distance", above=0)
    energy = unknown("inner specific energy")
    with given(energy <= -2 / 5 + 1 / 100, energy >= -1 / r):
        return show(r < 5)


@theorem
def the_first_kernel_applies():
    inertia, gap, excess, tidal = (
        unknown(n) for n in ("inertia", "1 minus 1 over r", "energy excess", "radial tide")
    )
    eta = unknown("eta", above=0)
    with given(inertia >= 0, gap >= inertia / 15, excess <= 51 * eta, tidal <= 51 * eta):
        return show(2 * excess - gap + tidal + inertia / 16 <= 153 * eta)


@theorem
def close_to_a_unit_oscillator():
    """For r>=1, |q-q/r^3| <= 3(r-1) and r-1 <= I."""
    r = unknown("r", above=0)
    with given(r >= 1):
        return show(r - 1 / r**2 <= 3 * (r - 1), using=[(r - 1) ** 2 * (2 * r + 1) >= 0]) and show(
            r - 1 <= (r**2 - 1) / 2, using=[(r - 1) ** 2 >= 0]
        )


@theorem
def the_projected_amplitude_changes_slowly():
    """x=q dot e0 and f=x''+x. Keep track of x^2+x'^2."""
    x, v, f = (unknown(n) for n in ("projection", "speed", "oscillator error"))
    rates = [(x, v), (v, f - x)]
    return show(change(x**2 + v**2, rates) == 2 * v * f) and show(
        2 * x**2 == x**2 + v**2 - change(x * v, rates) + x * f
    )


@theorem
def the_weighted_derivative_has_small_integral():
    """Integration by parts for w(xv)'. The endpoint and variation costs
    sum to at most 20 w(start) since |xv|<=10 and w decreases."""
    first, last = unknown("first weight"), unknown("last weight")
    with given(first >= last, last >= 0):
        return show(10 * (first + last) + 10 * (first - last) == 20 * first)


@theorem
def the_weighted_mean_error():
    """Every contribution to the error in the weighted integral, from note 17."""
    # V/S <= 10^-8, H/sqrt(S) <= 10^-8, gamma/S^(3/2) <= 10^-16.
    eta = 1 / 10**32
    drift = 80000 * 30000 / 10**16
    projection = 6 * 25 * 3 / 10**8 + 10000 * eta
    derivative = 20 * 3 / 10**8
    average = projection + 3 / 2 * (drift + derivative + 5 * 20000 * eta)
    tail = 51 / 100**3
    early_change = 3 * 7 / 10**8
    return (
        drift < 1 / 10000
        and projection < 1 / 10000
        and average + tail + early_change < 1 / 100
        and 5000 * eta + 7 * 20000 * eta < 1 / 1000
        and (1 + 1 / 1000) ** 2 < 101 / 100
    )


@theorem
def the_projected_oscillation_on_the_first_turn():
    """|x-X| <= 7*20000 eta where X is the free oscillator. The measured
    forcing is within 1/100 of the ideal one even after replacing (S/R)^3 by 1."""
    eta = 1 / 10**32
    projection = 1 / 10000
    comparison = 3 * (5 + 2) * 7 * 20000 * eta
    radius = 50 * 3 * 7 / 10**8
    return projection + comparison + radius < 1 / 100 and 2 * 5000**2 * eta < 1 / 100


@theorem
def the_final_kernel_is_strictly_negative():
    """All terms here are divided by eta. Variables name the upper bounds
    from the work estimate and the harmonic approximation in note 17."""
    local, mean, actual, ideal = (
        unknown(n) for n in ("bF", "weighted mean", "F model average", "F model")
    )
    excess, tide, rem = (unknown(n) for n in ("energy excess", "tide", "radial remainder"))
    with given(
        excess <= (local - mean) / 2 + 1 / 100,
        tide <= local + 1 / 100,
        rem <= 1 / 100,
        local <= ideal + 1 / 100,
        mean >= actual - 1 / 100,
    ):
        return show(2 * excess + tide + rem <= 2 * ideal - actual + 1 / 10)


@theorem
def the_two_endpoints_cannot_both_be_nonnegative():
    """Integral of the model is <= -99/100. Sine has integral 2."""
    start, end, model = (
        unknown(n) for n in ("I start over eta", "I end over eta", "model integral")
    )
    with given(start >= 0, model <= -99 / 100, start + end <= model + 2 / 10):
        return show(end < 0)
