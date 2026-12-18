"""Real-sequence core of the zero-threshold two-sided decay (leaf h5).

Joins by reading (also listed in h5-two-sided-zero-threshold-decay.md): the glue
over the nodes 0..n, as the inductions speak of states and not of nodes: which
node a state is, that each node with M_j > 0 is unstable or stable, and which
half a node is in. This glue and J3's fixed-band antecedents are the named
sorry `the_glue_over_every_index_and_the_fixed_band_antecedents` (2026-12-17).
Also: that the rows of note 184 s.5 give the stable and unstable maximum
inequalities with growth factor 1+a, a ~ kappa1 p^5; that the base map differs
from the graph map at node j by at most bD |w_j|; that the graph map is
(1+bL)-Lipschitz in the comparison coordinates with bL ~ p^9 < a. This file
checks the one-step facts, the inductions that carry them to every length n,
and, with j and n unknowns and powers of an unknown, the envelope and the
shadow error at each node, J4 ((1+a)^(-t) <= exp(-kappa t), kappa = a/(1+a),
for every t >= 0) and the middle-node bookkeeping J5. It proves no dynamical
claim.

The first theorems are stated for unknowns and positive constants, with no n.
"""

from totum import *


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


# --- The envelope at every node, with powers of an unknown (2026-12-17) ----------------------
# j and n are unknowns with 0 <= j <= n, so every whole node is a case; min(j, n-j) is `least`,
# and (1+a)**(-t) is exp(-t log(1+a)) (ADR 61). The glue over the nodes is the named sorry.


@theorem
def the_log_of_one_plus_a_is_at_least_kappa():
    """log(1+a) >= kappa = a/(1+a) for a > 0: the line under J4, from the rate.

    f(u) = log(1+u) - u/(1+u) is 0 at u = 0, and its rate u/(1+u)^2 is not below zero for
    0 <= u <= a, so f(a) >= 0 (`increases`). Section 7 of the .md found this step blocked, as the
    reciprocal log was not found; the rate gives it with no reciprocal.
    """
    a, u = unknown("a"), unknown("u")
    with given(a > 0):
        with given(u >= 0, u <= a):
            # u is between the ends only to write log(1 + u) and 1 / (1 + u).
            f = log(1 + u) - u / (1 + u)
        grows = increases(f, by=u, start=0, end=a)
        return show(grows) and show(log(1 + a) >= a / (1 + a), using=[grows])


@theorem
def the_geometric_decay_beats_the_exponential_for_every_power():
    """J4: (1+a)^(-t) <= exp(-kappa t), kappa = a/(1+a), for every a > 0 and every t >= 0.

    So also for every whole m >= 0. (1+a)^(-t) is exp(-t log(1+a)), and t log(1+a) >= t kappa
    by the log line. For a <= 1, kappa >= a/2, so kappa2 = kappa1/2 as in the note.
    """
    a, u, t = unknown("a"), unknown("u"), unknown("t")
    with given(a > 0):
        kappa = a / (1 + a)
        with given(u >= 0, u <= a):
            f = log(1 + u) - u / (1 + u)
        grows = increases(f, by=u, start=0, end=a)
        with given(t >= 0):
            decay = show(
                (1 + a) ** (-t) <= exp(-kappa * t), using=[grows, t * log(1 + a) >= t * kappa]
            )
        with given(a <= 1):
            half = show(kappa >= a / 2)
        return decay and half


@theorem
def the_closed_form_of_the_chain_meets_its_start_and_its_step():
    """G_k = c0 (1+a)^(-k) has G_0 = c0 and (1+a) G_(k+1) = G_k, for every k.

    These are the start and the step of
    `a_growing_chain_bounds_the_start_by_the_end_for_every_length` (with Gnext = G_(k+1)). That
    its G after k steps is G_k, the same start and step at every k, is read: it is part of the
    glue, as `repeats` takes no power of an unknown.
    """
    a, c0, k = unknown("a"), unknown("c0"), unknown("k")
    with given(a > 0):
        start = show(c0 * (1 + a) ** 0 == c0)
        step = show((1 + a) * (c0 * (1 + a) ** (-(k + 1))) == c0 * (1 + a) ** (-k))
        return start and step


@theorem
def the_envelope_at_every_node_that_meets_its_chain():
    """Part A at one node: M_j <= C (1+a)^(-mu) <= C exp(-kappa mu), mu = min(j, n-j).

    For every j, n with 0 <= j <= n, every a > 0, M_0, M_n >= 0 and every C >= M_0, M_n (so
    C = max(M_0, M_n) is one). A node with M_j = 0 meets it. An unstable node meets its chain to
    n, M_j <= M_n (1+a)^(-(n-j)); a stable node meets its chain to 0, M_j <= M_0 (1+a)^(-j).
    Either gives the envelope, as n - j >= mu, j >= mu and 1 + a > 1. The second form is J4 at
    t = mu >= 0.
    """
    a, u, j, n = unknown("a"), unknown("u"), unknown("j"), unknown("n")
    M, M0, Mn, C = unknown("M"), unknown("M0"), unknown("Mn"), unknown("C")
    with given(a > 0, j >= 0, j <= n, M >= 0, M0 >= 0, Mn >= 0, M0 <= C, Mn <= C):
        mu = least(j, n - j)
        kappa = a / (1 + a)
        with given(u >= 0, u <= a):
            f = log(1 + u) - u / (1 + u)
        grows = increases(f, by=u, start=0, end=a)
        with given(M <= 0):
            zero = show(C * (1 + a) ** (-mu) >= M)
        with given(Mn * (1 + a) ** (-(n - j)) >= M):
            unstable = show(
                C * (1 + a) ** (-mu) >= M,
                using=[log(1 + a) > 0, (n - j) * log(1 + a) >= mu * log(1 + a)],
            )
        with given(M0 * (1 + a) ** (-j) >= M):
            stable = show(
                C * (1 + a) ** (-mu) >= M,
                using=[log(1 + a) > 0, j * log(1 + a) >= mu * log(1 + a)],
            )
        decays = show(
            C * (1 + a) ** (-mu) <= C * exp(-kappa * mu),
            using=[
                grows,
                mu >= 0,
                mu * log(1 + a) >= mu * kappa,
                (1 + a) ** (-mu) <= exp(-kappa * mu),
                C >= 0,
            ],
        )
        return zero and unstable and stable and decays


@theorem
def the_shadow_error_at_every_node_from_the_envelope():
    """Part B at one node, with the middle-node bookkeeping J5, mu = min(j, n-j).

    For every j, n with 0 <= j <= n, a > 0, bD, C >= 0, g > 0, and M_j >= 0 under the envelope
    M_j <= C (1+a)^(-mu). Forward half, j at or above the middle node m = floor(n/2), that is
    2j >= n - 1: mu >= n-1-j, so eps_j = bD M_j <= Z_j = bD C (1+a)^(-(n-1-j)); Z_(j+1) =
    (1+a) Z_j; and g d_j <= Z_j (Part C) gives d_j <= bD C (1+a)/g. Backward half, 2j <= n:
    mu >= j, so eps_j <= Z_j = bD C (1+a)^(-j); Z_(j-1) = (1+a) Z_j; and d_j <= bD C/g.
    """
    a, j, n = unknown("a"), unknown("j"), unknown("n")
    M, C, bD, g, d = unknown("M"), unknown("C"), unknown("bD"), unknown("g"), unknown("d")
    with given(a > 0, j >= 0, j <= n, bD >= 0, C >= 0, g > 0, M >= 0):
        mu = least(j, n - j)
        grow = log(1 + a) > 0
        with given(2 * j >= n - 1):
            up = (1 + a) ** (-(n - 1 - j))
            past = mu * log(1 + a) >= (n - 1 - j) * log(1 + a)
            forward_min = show(mu >= n - 1 - j)
            forward_step = show((1 + a) ** (-(n - 1 - (j + 1))) == (1 + a) * up)
            with given(C * (1 + a) ** (-mu) >= M):
                forward_defect = show(
                    bD * M <= bD * C * up,
                    using=[
                        grow,
                        mu >= n - 1 - j,
                        past,
                        (1 + a) ** (-mu) <= up,
                        C * (1 + a) ** (-mu) <= C * up,
                        C * up >= M,
                    ],
                )
            with given(g * d <= bD * C * up):
                forward_distance = show(
                    d <= bD * C * (1 + a) / g,
                    using=[
                        grow,
                        (n - 1 - j) * log(1 + a) >= -log(1 + a),
                        up <= 1 + a,
                        bD * C >= 0,
                        bD * C * up <= bD * C * (1 + a),
                    ],
                )
        with given(2 * j <= n):
            down = (1 + a) ** (-j)
            backward_min = show(mu >= j)
            backward_step = show((1 + a) ** (-(j - 1)) == (1 + a) * down)
            with given(C * (1 + a) ** (-mu) >= M):
                backward_defect = show(
                    bD * M <= bD * C * down,
                    using=[
                        grow,
                        mu >= j,
                        mu * log(1 + a) >= j * log(1 + a),
                        (1 + a) ** (-mu) <= down,
                        C * (1 + a) ** (-mu) <= C * down,
                        C * down >= M,
                    ],
                )
            with given(g * d <= bD * C * down):
                backward_distance = show(
                    d <= bD * C / g,
                    using=[
                        grow,
                        j * log(1 + a) >= 0,
                        down <= 1,
                        bD * C >= 0,
                        bD * C * down <= bD * C,
                    ],
                )
    forward = forward_min and forward_step and forward_defect and forward_distance
    backward = backward_min and backward_step and backward_defect and backward_distance
    return forward and backward


@theorem
def the_glue_over_every_index_and_the_fixed_band_antecedents():
    """What joins the steps above over the nodes 0..n, and J3's fixed-band antecedents."""
    return sorry(
        "h5 envelope glue over every index: the language has no family M_0..M_n of any length, "
        "and repeats takes no power of an unknown, so the inductions speak of states and not of "
        "nodes. Not shown: that each node with M_j > 0 is unstable or stable; that from an "
        "unstable node j every node up to n is unstable and grows by 1+a (Step 1 by induction on "
        "the index), so the chain induction reaches node n after n-j steps with G = M_n "
        "(1+a)^(-(n-j)), and the mirror to node 0; that the Part B and C inductions run from the "
        "middle node m = floor(n/2), node m+k or m-k after k steps, with Z as in Part B, and that "
        "a node at or above m has 2j >= n-1 and one at or below m has 2j <= n; and J3's "
        "fixed-band (D1)/(G1) antecedents, which are source joins"
    )


@theorem
def the_pointwise_envelope_over_every_index():
    """Part A for every node: M_j <= C (1+a)^(-min(j, n-j)) <= C exp(-kappa min(j, n-j)),
    C = max(M_0, M_n), joined over every index with Parts B and C.

    Built from the one-step facts, the chain and error inductions, the closed form of the
    chain, the envelope and the shadow error at each node, and J4 for every power. The glue
    over the nodes and J3's fixed-band antecedents are the named sorry.
    """
    return (
        unstable_maximum_stays_unstable_on_the_next_node()
        and stable_maximum_stays_stable_on_the_previous_node()
        and a_growing_chain_bounds_the_start_by_the_end_for_every_length()
        and the_closed_form_of_the_chain_meets_its_start_and_its_step()
        and the_envelope_at_every_node_that_meets_its_chain()
        and the_geometric_decay_beats_the_exponential_for_every_power()
        and accumulated_error_stays_below_a_fixed_multiple_of_the_envelope()
        and the_shadow_error_at_every_node_from_the_envelope()
        and the_glue_over_every_index_and_the_fixed_band_antecedents()
    )
