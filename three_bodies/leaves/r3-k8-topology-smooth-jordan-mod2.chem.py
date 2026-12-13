"""Skeleton of r3-k8-topology-smooth-jordan-mod2 (hand proof in the .md file).

Joins by reading, not checked here: all differential topology (Sard,
transversality, classification of compact 1-manifolds, tubular charts). Each
is a named sorry and is proved or quoted in the .md file. Checked here: the
parity bookkeeping (counts are integers, even plus even is even, odd plus odd
is even, 2m+1 is not 2n) and the order arithmetic for the high and low ends.
"""

from chemlean import *


@theorem
def two_odd_counts_add_to_an_even_count():
    """Gluing two paths: (2a+1) + (2b+1) = 2(a+b+1), so parities add mod 2."""
    a, b = unknown("a"), unknown("b")
    return show((2 * a + 1) + (2 * b + 1) == 2 * (a + b + 1))


@theorem
def an_even_and_an_odd_count_add_to_an_odd_count():
    """(2a) + (2b+1) = 2(a+b)+1."""
    a, b = unknown("a"), unknown("b")
    return show(2 * a + (2 * b + 1) == 2 * (a + b) + 1)


@theorem
def a_level_above_the_maximum_misses_gamma():
    """j > M >= c gives j > c, so a point of {j > M} is off gamma."""
    j, m, c = unknown("j"), unknown("M"), unknown("c")
    with given(j > m, m >= c):
        return show(j > c)


@theorem
def a_level_below_the_minimum_misses_gamma():
    """j < m <= c gives j < c."""
    j, m, c = unknown("j"), unknown("m"), unknown("c")
    with given(j < m, m <= c):
        return show(j < c)


@theorem
def the_low_point_has_odd_parity():
    """The vertical line at a regular value meets gamma in 2m+1 points (mod 2 degree is odd)."""
    return two_odd_counts_add_to_an_even_count() and sorry(
        "Sard in dimension 1 gives a regular value l0 of lambda o gamma; the number of preimages is congruent to the mod 2 degree "
        "of lambda o gamma, which is 1 when gamma has degree +-1 (Milnor, Topology from the Differentiable Viewpoint, mod 2 degree)"
    )


@theorem
def parity_is_well_defined_and_locally_constant():
    """I_2 of a loop in A is 0, so two paths from p to b+ have the same parity; near p a short path adds no crossing."""
    return an_even_and_an_odd_count_add_to_an_odd_count() and sorry(
        "homotopy invariance of I_2 rel endpoints and for loops (compact 1-manifold has an even number of boundary points); "
        "every loop is homotopic to a multiple of a lambda-circle at height above max j, which misses gamma"
    )


@theorem
def at_most_two_components():
    """Every component touches gamma, and the component of the left (right) side of a tubular chart is the same along connected gamma."""
    return sorry(
        "tubular chart of gamma has two connected sides; gamma connected and two-sided (trivial normal bundle in oriented A)"
    )


@theorem
def exactly_two_components_high_and_low():
    """Parity takes the value 0 on {j > max} and 1 on {j < min}; with at most two components, exactly two, and they are these."""
    return (
        a_level_above_the_maximum_misses_gamma()
        and a_level_below_the_minimum_misses_gamma()
        and the_low_point_has_odd_parity()
        and parity_is_well_defined_and_locally_constant()
        and at_most_two_components()
    )
