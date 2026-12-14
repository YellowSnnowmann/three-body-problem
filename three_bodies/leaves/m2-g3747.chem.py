"""Leaf m2-g3747: the window of the strip fits in the band.

Micro-obligation g3747, consumers H4-53 and H43NF-06 (the two extraction rows that
carry the same scalar step). Ledger entry: undefined.

Exact hypotheses: p > 0, mu > 0, d > 0, p^3 <= mu d / 8.

Exact conclusion: 4 p^3 / mu <= d / 2, (7/2) d - d / 2 = 3 d, (7/2) d + d / 2 = 4 d.

Single step: multiply the first inequality by 4 / mu > 0, which turns the right side
into d / 2; then expand the two arithmetic identities about the centre 7 d / 2.

Joins made by reading (no program checks them): none. Every step is exact rational
algebra on the unknowns below. No source, no float, no A06, no A15, no wave
composition and no other leaf enters. There is no sorry.
"""

from chemlean import *

# The three antecedents that are not the cube bound, carried in the domains so that
# their signs are known without a separate given.
p = unknown("p", above=0)
mu = unknown("mu", above=0)
d = unknown("d", above=0)


@theorem
def the_window_of_the_strip_fits_in_the_band():
    """p > 0, mu > 0, d > 0, p^3 <= mu d / 8 give 4 p^3 / mu <= d / 2 and both edges.

    Multiplying p^3 <= mu d / 8 by the positive 4 / mu gives
    4 p^3 / mu <= (4 / mu) (mu d / 8) = d / 2.  Then (7/2) d - d/2 = 3 d and
    (7/2) d + d/2 = 4 d are exact expansions, so the strip window [t* - delta,
    t* + delta] with t* = 7 d / 2 and delta = 4 p^3 / mu sits inside [3 d, 4 d].
    """
    with given(p**3 <= mu * d / 8):
        return (
            show(4 * p**3 / mu <= d / 2)
            and show(exact("7/2") * d - d / 2 == 3 * d)
            and show(exact("7/2") * d + d / 2 == 4 * d)
        )


# The same claim with the four antecedents written literally in a `given`, and the
# unknowns plain.  This is a cross-check on the encoding, not a different claim.
p_ = unknown("p_")
mu_ = unknown("mu_")
d_ = unknown("d_")


@theorem
def the_window_fits_under_the_stated_hypotheses():
    """The literal implication: the four stated hypotheses imply the three conclusions."""
    with given(
        p_ > 0,
        mu_ > 0,
        d_ > 0,
        p_**3 <= mu_ * d_ / 8,
    ):
        return (
            show(4 * p_**3 / mu_ <= d_ / 2)
            and show(exact("7/2") * d_ - d_ / 2 == 3 * d_)
            and show(exact("7/2") * d_ + d_ / 2 == 4 * d_)
        )


# The three conclusions one at a time, each as its own checked claim, so that a
# reader can see none of them rides on another.
@theorem
def the_delta_bound_is_at_most_half_the_gap():
    """p^3 <= mu d / 8 gives 4 p^3 / mu <= d / 2."""
    with given(p**3 <= mu * d / 8):
        return show(4 * p**3 / mu <= d / 2)


@theorem
def the_left_edge_is_three_d():
    """(7/2) d - d / 2 = 3 d."""
    return show(exact("7/2") * d - d / 2 == 3 * d)


@theorem
def the_right_edge_is_four_d():
    """(7/2) d + d / 2 = 4 d."""
    return show(exact("7/2") * d + d / 2 == 4 * d)


# Prints:
#
#     g3747 checked
#
@main
def show_it():
    print("g3747 checked")
