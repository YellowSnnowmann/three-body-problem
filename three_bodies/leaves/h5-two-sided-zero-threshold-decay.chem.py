"""Real-sequence core of the zero-threshold two-sided decay (leaf h5).

Joins by reading (also listed in h5-two-sided-zero-threshold-decay.md): that the
rows of note 184 s.5 give the stable and unstable maximum inequalities with
growth factor 1+a, a ~ kappa1 p^5; that the base map differs from the graph
map at node j by at most bD |w_j|; that the graph map is (1+bL)-Lipschitz in
the comparison coordinates with bL ~ p^9 < a; that (1+a)^(-m) <= exp(-kappa m)
with kappa = a/(1+a) (textbook); and the index bookkeeping from the middle node
(min(j,n-j) >= n-1-j on the upper half, >= j on the lower half). This file
checks only the one-step facts and the inductions that carry them to every
length n. It proves no dynamical claim.

Every theorem is stated for unknowns and positive constants; n never appears.
"""

from chemlean import *


@theorem
def unstable_maximum_stays_unstable_on_the_next_node():
    """If U_j >= S_j, U_j > 0 and U grows by 1+a, a stable row at j+1 stays below U.

    The stable inequality at j+1 (S_j >= (1+a) S_(j+1)) then gives S_(j+1) < U_(j+1), so S
    is not the maximum there: a stable maximum at j+1 would need the inequality and S_(j+1) >= U_(j+1).
    """
    a, U, S, U1, S1 = (unknown(n) for n in ("a", "U", "S", "U1", "S1"))
    with given(a > 0, U > 0, S >= 0, S <= U, S1 >= 0, U1 >= (1 + a) * U, S >= (1 + a) * S1):
        return show(S1 < U1)


@theorem
def stable_maximum_stays_stable_on_the_previous_node():
    """The mirror: S_j >= U_j, S_j > 0 and S grows by 1+a going down, so U_(j-1) < S_(j-1)."""
    a, U, S, U0, S0 = (unknown(n) for n in ("a", "U", "S", "U0", "S0"))
    with given(a > 0, S > 0, U >= 0, U <= S, U0 >= 0, S0 >= (1 + a) * S, U >= (1 + a) * U0):
        return show(U0 < S0)


@theorem
def a_growing_chain_bounds_the_start_by_the_end_for_every_length():
    """If M_(i+1) >= (1+a) M_i at every step then M_i <= M_n (1+a)^(-(n-i)).

    Run down from node n. G is M_n times (1+a)^(-k) after k steps, written as
    G (1+a) = the previous G, so no power and no n appears. c0 is M_n, any value >= 0.
    """
    a, M, G, Mnext, Gnext, c0 = (unknown(n) for n in ("a", "M", "G", "Mnext", "Gnext", "c0"))
    with given(c0 >= 0):
        return repeats(
            [(M, Mnext), (G, Gnext)],
            start=[(M, c0), (G, c0)],
            keeps=[M <= G, G >= 0, M >= 0],
            new=[Mnext, Gnext],
            each=[
                a > 0,
                (1 + a) * Mnext <= M,
                (1 + a) * Gnext == G,
                Mnext >= 0,
            ],
        )


@theorem
def accumulated_error_stays_below_a_fixed_multiple_of_the_envelope():
    """d' <= (1+bL) d + eps, eps <= Z, Z' = (1+a) Z, a = g + bL: then g d <= Z always.

    d is the base-to-graph distance at the current node. Z = bD C F is the largest
    base defect allowed at the current node, F the envelope weight
    ((1+a)^(-(n-1-j)) going up), so Z grows by 1+a per step. eps is the actual
    defect, different at every step. d starts at 0. g = a - bL is the gap between
    the growth rate and the Lipschitz excess. The same bound holds at every
    step, however many there are.
    """
    g, bL, d, Z, dnext, Znext, eps = (
        unknown(n) for n in ("g", "bL", "d", "Z", "dnext", "Znext", "eps")
    )
    Z0 = unknown("Z0")
    with given(g > 0, bL >= 0, Z0 >= 0):
        return repeats(
            [(d, dnext), (Z, Znext)],
            start=[(d, 0), (Z, Z0)],
            keeps=[g * d <= Z, Z >= 0],
            new=[dnext, Znext, eps],
            each=[
                Znext == (1 + g + bL) * Z,
                eps >= 0,
                eps <= Z,
                dnext <= (1 + bL) * d + eps,
            ],
        )


@theorem
def sharpness_needs_the_lipschitz_excess_below_the_growth_rate():
    """With bL = a the normalised error e = d/Z climbs by r = 1/(1+a) at every step.

    d' = (1+a) d + Z and Z' = (1+a) Z give e' = e + r. So e = k r after k steps:
    no length-free bound, and (a-bL) d <= Z (which says 0 <= Z) carries none.
    """
    a, r, e, k = (unknown(n) for n in ("a", "r", "e", "k"))
    with given(a > 0, r * (1 + a) == 1, r > 0):
        return repeats(
            [(e, e + r), (k, k + 1)],
            start=[(e, 0), (k, 0)],
            keeps=[e == k * r, k >= 0],
        )


@theorem
def explicit_constants_give_p_to_the_four():
    """a = k p^5, bL = bD = c p^9, c p^4 <= k/2, a <= 1  give  k bD (1+a) <= 4 c p^4 (a-bL).

    Hence bD (1+a)/(a-bL) <= 4 (c/k) p^4.
    """
    p, k, c, a, bL, bD = (unknown(n) for n in ("p", "k", "c", "a", "bL", "bD"))
    with given(
        p > 0,
        k > 0,
        c > 0,
        a == k * p**5,
        bL == c * p**9,
        bD == c * p**9,
        2 * c * p**4 <= k,
        a <= 1,
        example=[p == 1, k == 1, c == 1 / 2, a == 1, bL == 1 / 2, bD == 1 / 2],
    ):
        return show(bL <= a / 2) and show(k * bD * (1 + a) <= 4 * c * p**4 * (a - bL))


@theorem
def the_log_is_at_most_the_excess():
    """log(1+a) <= a for a > 0: the upper side of the textbook log inequality."""
    a = unknown("a")
    with given(a > 0):
        return show(log(1 + a) <= a)


@theorem
def the_log_of_the_reciprocal_is_at_most_the_negative_excess():
    """log(1/(1+a)) <= -a/(1+a): the log bound taken at 1/(1+a).

    This is the reciprocal side that J4 needs. Reaching log(1+a) >= a/(1+a) from it
    needs log(1/(1+a)) = -log(1+a), which the exp/log feature does not supply: an exp
    atom is a name the search does not rewrite, so a sum known to be zero does not make
    its exponential one. That join stays open (see the markdown, J4).
    """
    a = unknown("a")
    with given(a > 0):
        return show(log(1 / (1 + a)) <= -a / (1 + a))


@theorem
def one_step_of_the_geometric_decay_beats_the_exponential():
    """(1+a)^(-1) <= exp(-kappa) with kappa = a/(1+a): J4 with m = 1."""
    a = unknown("a")
    with given(a > 0):
        kappa = a / (1 + a)
        return show((1 + a) ** (-1) <= exp(-kappa))


@theorem
def two_steps_of_the_geometric_decay_beats_the_exponential():
    """(1+a)^(-2) <= exp(-2 kappa): J4 with m = 2, squared from the one-step bound."""
    a = unknown("a")
    with given(a > 0):
        kappa = a / (1 + a)
        return show(
            (1 + a) ** (-2) <= exp(-2 * kappa),
            using=[
                (1 + a) ** (-1) <= exp(-kappa),
                (1 + a) ** (-2) == (1 + a) ** (-1) * (1 + a) ** (-1),
                exp(-2 * kappa) == exp(-kappa) * exp(-kappa),
                exp(-kappa) > 0,
                (1 + a) ** (-1) > 0,
            ],
        )


@theorem
def three_steps_of_the_geometric_decay_beats_the_exponential():
    """(1+a)^(-3) <= exp(-3 kappa): J4 with m = 3, multiplied from the lower steps."""
    a = unknown("a")
    with given(a > 0):
        kappa = a / (1 + a)
        return show(
            (1 + a) ** (-3) <= exp(-3 * kappa),
            using=[
                (1 + a) ** (-1) <= exp(-kappa),
                (1 + a) ** (-2) <= exp(-2 * kappa),
                (1 + a) ** (-2) == (1 + a) ** (-1) * (1 + a) ** (-1),
                (1 + a) ** (-3) == (1 + a) ** (-2) * (1 + a) ** (-1),
                exp(-2 * kappa) == exp(-kappa) * exp(-kappa),
                exp(-3 * kappa) == exp(-2 * kappa) * exp(-kappa),
                exp(-kappa) > 0,
                exp(-2 * kappa) > 0,
                (1 + a) ** (-1) > 0,
                (1 + a) ** (-2) > 0,
            ],
        )
