"""Leaf b4-r-return-q-ii-case-two: the finite-order obstruction for kind O in the frozen Case II.

Serves nodes R and M0 of LEAF_B.md (residual r-return-r12). The lemma is Q_II of
r2-g3-s2-caseII-restated-trichotomy: the named sorry `is_kind_O_empty_in_case_II` /
`m1_fixed_pair_diameter` of m2-frozen-reduces-to-M1.

This note supersedes the earlier b4-r-return-q-ii-case-two (which reduced Q_II to the open
Q_exch and carried six named steps). It does not repeat that reduction. It goes after the one
thing the reduction left open: the step of the margin over a full outer period is, at best,
bounded by the size of the margin itself, and the leg analysis gives its expansion in the small
parameter to every order. The new content here is that this expansion CANNOT decide the fate.

Setting (frozen Case II). G = 1, exact rational masses m_i > 2 m_k (necessary in Case II, L1 of
the m2 leaf), E = -W < 0, the pair {i,j} frozen by the note-107 gate so r_ij = |q| <= b on every
safe prefix, k the far body at the Jacobi distance R. No hit, no final departure (liminf R <
infinity). A turn is a time with R > S, R' = 0, R'' <= 0, S = max(S1, 6b). With E_pair the pair
Kepler energy and u = E_pair - E, at every turn (2/21) c/R <= u <= c/(R - b), c = m_k (m_i +
m_j) (trichotomy leaf, Theorem T); and u_n R_n -> c there (Theorem A).

What this program shows, exactly:

Part I  (inherited, cited, not re-derived) the margin/radius equivalence:
        inf_n u_n > 0  <=>  sup_n R_n < infinity, which is Q_II.

Part II (new) the finite-order obstruction. For every integer N >= 1 the two step laws
        L0 : u_{n+1} = u_n                 (keeps the margin)
        LN : u_{n+1} = u_n (1 - u_n^N)     (drives u_n -> 0, i.e. kind O)
        agree in the expansion in u through order N and first disagree at order N+1, and their
        fates are opposite. So the fate of a margin sequence is not a function of any finite
        number of orders of its one-step law. Checked for N = 1, 2, 3, by the Bernoulli-type
        inequality (1 - x)^(-N) >= 1 + N x and an induction on the inverse power of u; the
        general N by hand.

Part III (new, hand) two step laws that agree in EVERY order of their expansion in u and have
        opposite fates exist (a flat perturbation). With II: no argument that reads the step's
        asymptotic expansion in the small parameter can prove Q_II, or its equivalent Q_exch.

Part IV (new) the rate gap. The leg residual per step is O(S^-9/2) (trip-energy-exchange leaf);
        the compact passage is only bounded by O(S^-1) = the size of u near the section (that leaf,
        section 1). So over a full step the unresolved compact bound exceeds the leg residual by
        the fixed factor S^(7/2) > 1. Refining the leg to any order never controls the step. This
        is a reason the leg cannot close Q_exch, and hence Q_II.

Part V  the shape of the open core, and the honest status.

Joins that no program checks (each a named `sorry` below):

- note_107_gate_gives_r_ij_below_b : the gate, r_ij <= b, the width b (note 107, via the m2 leaf).
- the_trichotomy_theorem_T_of_the_neighbour_leaf : Theorem T, (U),(L), and u_n R_n -> c
  (r2-g3-s2-caseII-restated-trichotomy, on its own joins J1-J4).
- the_all_orders_flat_law_exists : Part III, a flat perturbation of the one-step law.
- q_exch_the_full_step_is_a_state_coboundary : the open Q_II itself.
- (Part IV, by reading, not a sorry) the leg residual is O(S^(-9/2)) and the compact passage is
  bounded by O(S^(-1)) (r2-g3-s2-caseII-trip-energy-exchange, section 1 and its leg residual).

Sources, read status: LEAF_B.md, CONTINUE.md, leaves/README.md, leaves/ROUND2.md (read);
CORE-c5-s2tail.md (read in full); r2-g3-s2-caseII-restated-trichotomy.md and .chem.py (read);
r2-g3-s2-caseII-trip-energy-exchange.md and .chem.py (read); m2-frozen-reduces-to-M1.md (read);
m0-dichotomy-last-trip.md (read); r2-g3-s2-tail-floor-invariant.md (read); b4-r-return-*
siblings and b4-s2-tail-* siblings (read, listed in the note). No outside paper is used and
nothing rests on an unread source. No float run is used as proof; every number here is exact.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part I. The inherited reduction (cited, not re-derived).
# ---------------------------------------------------------------------------

R, b, c, u = (unknown(n) for n in ("R", "b", "c", "u"))


@theorem
def note_107_gate_gives_r_ij_below_b():
    """On every safe prefix the note-107 gate freezes the order and gives r_ij = |q| <= b, the
    width b = B/(W - A/d). Read through m2-frozen-reduces-to-M1; note 107 not reopened here."""
    return sorry(
        "hand: note 107 freezes the nearest-pair order and gives r_ij <= b on a safe prefix (the"
        " width b), read through the m2 leaf"
    )


@theorem
def the_trichotomy_theorem_T_of_the_neighbour_leaf():
    """Theorem T, (U), (L) and u_n R_n -> c of r2-g3-s2-caseII-restated-trichotomy (read): in the
    frozen Case II, at every turn (2/21) c/R <= u <= c/(R - b), and margin iff bounded (B or O).
    Its own joins J1 to J4 are not re-proved here."""
    return sorry(
        "by reading of r2-g3-s2-caseII-restated-trichotomy Theorem T, (U), (L) and Theorem A, on"
        " its joins J1 to J4: the two turn bounds and u_n R_n -> c"
    )


@theorem
def a_common_margin_bounds_every_turn_radius():
    """The upper turn bound u (R-b) <= c with u > 0 and R - b > 0 gives R <= b + c/u. So a turn
    floor e > 0 (u_n >= e) gives R_n <= b + c/e at every turn."""
    with given(
        u > 0,
        c > 0,
        b > 0,
        R - b > 0,
        u * (R - b) <= c,
        example=[u == 1, c == 3, b == 1, R == 3],
    ):
        return show(b + c / u >= R)


@theorem
def a_small_margin_means_a_large_radius():
    """The lower turn bound (2/21) c <= u R with u > 0 gives R >= (2/21) c/u. So u_n -> 0 along
    turns forces R_n -> infinity."""
    with given(
        u > 0,
        c > 0,
        R > 0,
        (2 / 21) * c <= u * R,
        example=[u == 1, c == 21, R == 2],
    ):
        return show((2 / 21) * c / u <= R)


@theorem
def the_margin_radius_equivalence():
    """inf_n u_n > 0 holds iff sup_n R_n < infinity, on the turn bounds (2/21) c/R <= u <= c/(R-b):
    a floor e > 0 caps every turn radius at b + c/e; a ceiling rho floors every margin at
    (2/21) c/rho. This is Q_II, "a common margin for the one fixed pair"."""
    return (
        note_107_gate_gives_r_ij_below_b()
        and the_trichotomy_theorem_T_of_the_neighbour_leaf()
        and a_common_margin_bounds_every_turn_radius()
        and a_small_margin_means_a_large_radius()
    )


# ---------------------------------------------------------------------------
# Part II. The finite-order obstruction: two laws of the same order N, opposite fates.
# ---------------------------------------------------------------------------

# The margin sequence u_n, a step counter n, initial margin u0, and a small-parameter height x.
u0, nstep, x = unknown("u0"), unknown("n"), unknown("x")


@theorem
def the_zero_step_keeps_the_margin():
    """Law L0: u_{n+1} = u_n. Then u_n = u0 for every n: a positive margin that never falls. This
    is kind B for the abstract margin sequence."""
    with given(u0 > 0):
        return repeats(
            [(u, u), (nstep, nstep + 1)],
            start=[(u, u0), (nstep, 0)],
            keeps=[u == u0, u > 0],
        )


@theorem
def the_bernoulli_bound_at_the_first_orders():
    """(1 - x)^(-N) >= 1 + N x for x in (0, 1/2] and N = 1, 2, 3, 4. The core of the induction: the
    inverse power 1/u^N gains at least N per step under the law u_{n+1} = u_n (1 - u_n^N)."""
    with given(x > 0, x <= 1 / 2, example=[x == 1 / 4]):
        one = show(1 / (1 - x) >= 1 + x)
        two = show(1 / (1 - x) ** 2 >= 1 + 2 * x, using=[one])
        three = show(1 / (1 - x) ** 3 >= 1 + 3 * x, using=[two])
        four = show(1 / (1 - x) ** 4 >= 1 + 4 * x, using=[three])
        return one and two and three and four


@theorem
def the_linear_law_drives_the_inverse_up():
    """Law L1: u_{n+1} = u_n (1 - u_n), u0 in (0, 1/2]. Then 1/u_{n+1} = (1/u_n) / (1 - u_n) >=
    1/u_n + 1, so 1/u_n >= 1/u0 + n and u_n -> 0: the abstract margin falls to zero. This is
    kind O for the abstract margin sequence. (The invariant is written without a division by u:
    (1/u0 + n) u_n <= 1.)"""
    with given(u0 > 0, u0 <= 1 / 2, example=[u0 == 1 / 4]):
        return repeats(
            [(u, u * (1 - u)), (nstep, nstep + 1)],
            start=[(u, u0), (nstep, 0)],
            keeps=[u > 0, u <= 1 / 2, (1 / u0 + nstep) * u <= 1],
        )


@theorem
def the_cubic_law_drives_the_inverse_square_up():
    """Law L2: u_{n+1} = u_n (1 - u_n^2), u0 in (0, 1/2]. Then 1/u_{n+1}^2 = (1/u_n^2)/(1-u_n^2)^2
    >= 1/u_n^2 + 2, so 1/u_n^2 >= 1/u0^2 + 2 n and u_n -> 0: kind O. Same expansion as L0 through
    order 2, opposite fate. Invariant: (1/u0^2 + 2n) u_n^2 <= 1."""
    with given(u0 > 0, u0 <= 1 / 2, example=[u0 == 1 / 4]):
        return repeats(
            [(u, u * (1 - u**2)), (nstep, nstep + 1)],
            start=[(u, u0), (nstep, 0)],
            keeps=[u > 0, u <= 1 / 2, (1 / u0**2 + 2 * nstep) * u**2 <= 1],
        )


@theorem
def the_quartic_law_drives_the_inverse_cube_up():
    """Law L3: u_{n+1} = u_n (1 - u_n^3), u0 in (0, 1/2]. Then 1/u_{n+1}^3 >= 1/u_n^3 + 3, so
    1/u_n^3 >= 1/u0^3 + 3 n and u_n -> 0: kind O. Same expansion as L0 through order 3.
    Invariant: (1/u0^3 + 3n) u_n^3 <= 1."""
    with given(u0 > 0, u0 <= 1 / 2, example=[u0 == 1 / 4]):
        return repeats(
            [(u, u * (1 - u**3)), (nstep, nstep + 1)],
            start=[(u, u0), (nstep, 0)],
            keeps=[u > 0, u <= 1 / 2, (1 / u0**3 + 3 * nstep) * u**3 <= 1],
        )


@theorem
def the_two_laws_of_order_N_first_differ_at_order_N_plus_one():
    """The step of law LN, u_n (1 - u_n^N), differs from the step of L0, u_n, by -u_n^(N+1). That
    difference vanishes to every order <= N and is nonzero at order N + 1. So L0 and LN have the
    same expansion through order N. Checked for N = 1, 2, 3 as the identity u(1 - u^N) - u =
    -u^(N+1)."""
    with given(u > 0, example=[u == 1 / 4]):
        a1 = show(u * (1 - u) - u == -(u**2))
        a2 = show(u * (1 - u**2) - u == -(u**3), using=[a1])
        a3 = show(u * (1 - u**3) - u == -(u**4), using=[a2])
        return a1 and a2 and a3


@theorem
def the_finite_order_obstruction():
    """Theorem (finite-order obstruction). For each N = 1, 2, 3 the two step laws L0 and LN have
    the same expansion in the margin through order N, and L0 keeps the margin u_n = u0 > 0 while
    LN forces u_n -> 0. So the fate of a margin sequence is not a function of any finite number of
    orders of its one-step law. The general N is the hand step (1 - x)^(-N) >= 1 + N x, whose
    cases N = 1, 2, 3, 4 are checked above."""
    return (
        the_zero_step_keeps_the_margin()
        and the_bernoulli_bound_at_the_first_orders()
        and the_linear_law_drives_the_inverse_up()
        and the_cubic_law_drives_the_inverse_square_up()
        and the_quartic_law_drives_the_inverse_cube_up()
        and the_two_laws_of_order_N_first_differ_at_order_N_plus_one()
    )


# ---------------------------------------------------------------------------
# Part III. The all-orders (flat) form: no expansion at all decides the fate.
# ---------------------------------------------------------------------------


@theorem
def the_all_orders_flat_law_exists():
    """There are two one-step laws of the margin, u_{n+1} = u_n and u_{n+1} = u_n (1 - phi(u_n)),
    where phi is flat at 0 (phi = o(u^N) for every N, e.g. phi(u) = exp(-1/u)), that agree in
    EVERY order of their expansion in u and still have opposite fates: the first keeps u_n = u0,
    the second drives u_n -> 0. Hand: the flatness is the standard exp(-1/u) fact; the fate of
    the second follows because sum_n u_n phi(u_n) = sum_n u_n exp(-1/u_n) diverges."""
    return sorry(
        "hand, Part III: exp(-1/u) is flat at 0 (every derivative vanishes), so L0 and the flat"
        " law u_{n+1} = u_n(1 - exp(-1/u_n)) agree in every order; the flat law still has"
        " u_n -> 0: with v_n = 1/u_n the law is v_{n+1} = v_n + v_n exp(-v_n), so v_n strictly"
        " increases with increments bounded below on any bounded set, hence v_n -> infinity"
    )


@theorem
def no_expansion_proves_q_ii():
    """The route-refutation. Any argument that derives the fate of the margin from the step's
    asymptotic expansion in the small parameter fails: by the finite-order obstruction no finite
    order decides it, and by the flat law no infinite order does either. So Q_II, equivalently its
    Q_exch form, cannot be decided by an argument that uses only the step's power-series jet in the
    small parameter; a decision must use the exact arithmetic of the start, or a global object (an
    exact invariant, not an asymptotic one). This is a statement about that class of arguments, not
    a proof that Q_II is undecidable."""
    return the_finite_order_obstruction() and the_all_orders_flat_law_exists()


# ---------------------------------------------------------------------------
# Part IV. The rate gap: the compact passage, not the leg, sets the loss order.
# ---------------------------------------------------------------------------

S = unknown("S")


@theorem
def the_leg_residual_is_smaller_than_the_compact_term():
    """Over one full outer step the leg residual is O(S^(-9/2)) (trip-energy-exchange leaf: the
    leg drift is a coboundary to first order and the residual is S^(-9/2)); the compact passage is
    only bounded by O(S^(-1)) (its section 1, where the step is bounded by c/(S - b)). The ratio
    leg/compact has square S^(-9)/S^(-2) = S^(-7), so it is the fixed factor S^(-7/2) < 1: the
    compact bound exceeds the leg by the fixed factor S^(7/2) > 1. Refining the leg to any order
    never controls the step."""
    with given(S > 1, example=[S == 2]):
        ratio_squared = show(S ** (-9) / S ** (-2) == S ** (-7))
        return ratio_squared


@theorem
def the_cubic_step_law_is_not_known_for_the_full_step():
    """The cubic step law (D) of the trip-energy-exchange leaf, u_{n+1} >= u_n - C u_n^3, needs the
    WHOLE step (leg plus compact passage) to lose only O(u^3). The leg residual is the fixed
    S^(-9/2) (of order u^(9/2) only near the section, not decaying with the peak); the compact
    passage is only bounded by O(S^(-1)) = O(u) near the section, which is not O(u^3). So (D) is
    not known for the full step: the leading uncontrolled loss is the size of u itself, exactly the
    order at which the margin lives. This is the step the invariant-region and the state-coboundary
    routes both need, and it is Q_exch."""
    with given(
        S > 1,
        u > 0,
        c > 0,
        u * (S - b) <= c,
        b > 0,
        S - b > 0,
        example=[S == 2, u == 1 / 4, c == 1, b == 1],
    ):
        upper = show(u <= c / (S - b))
        return upper


@theorem
def the_rate_gap_refutes_leg_only_proofs():
    """Together: the leg residual is smaller than the compact bound by the fixed factor S^(7/2) > 1,
    so a leg-only estimate never bounds the step; and the full step is not known to satisfy the
    cubic law. Hence no leg-only (asymptotic) proof closes Q_exch or Q_II."""
    return (
        the_leg_residual_is_smaller_than_the_compact_term()
        and the_cubic_step_law_is_not_known_for_the_full_step()
        and no_expansion_proves_q_ii()
    )


# ---------------------------------------------------------------------------
# Part V. The open core, stated exactly.
# ---------------------------------------------------------------------------


@theorem
def q_exch_the_full_step_is_a_state_coboundary():
    """The open core, unchanged in substance by the obstructions above: for the full step in the
    frozen Case II, u - G is invariant for a state function G with |G| <= C u^3. If it held, the
    margin follows (trip-energy-exchange Theorem C) and Q_II holds. It is NOT proved and no exact
    rational kind-O start is produced. The obstructions of Parts II to IV say only that it is not
    reachable from the step's leg expansion; they do not decide it."""
    return sorry(
        "open: Q_II. The full-step state coboundary (Q_exch) would give a common margin, but it is"
        " not proved, and no rational kind-O start is made"
    )


@theorem
def q_ii_is_open_and_needs_more_than_asymptotics():
    """The honest summary: Q_II is not proved and not refuted. Parts II to IV refute the whole
    class of "read the step's expansion" arguments, for the margin sequence AND for the full step.
    What survives is Q_exch, which by Part IV is not a leg question and by Part III is not an
    order question: it needs the exact arithmetic of the start or a global exact invariant."""
    return (
        the_margin_radius_equivalence()
        and the_rate_gap_refutes_leg_only_proofs()
        and q_exch_the_full_step_is_a_state_coboundary()
    )


# Prints:
#
#     b4-r-return-q-ii-case-two: the finite-order obstruction for kind O in the frozen Case II
#
@main
def b4_r_return_q_ii_case_two():
    print(
        "b4-r-return-q-ii-case-two: the finite-order obstruction for kind O in the frozen Case II"
    )
