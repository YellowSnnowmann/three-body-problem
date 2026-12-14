"""Leaf b4-x-integration-uniform-margin: one margin for all trips outside H, assembled.

Group x-integration of the non-H fleet. The hand proof and the honest status are in
b4-x-integration-uniform-margin.md, written beside this file. Inventory residuals covered:
x-integration-r10 (H interface), x-integration-r13 (ledger K, the uniform margin),
x-integration-r52 (c1 drift), x-integration-r53 (c2 M1), x-integration-r56 (no summable
shortcut), x-integration-r57 (T_d), x-integration-r82 (t1 real-state induction).

What this program checks: exact rational arithmetic and the boolean/limsup logic only.
chemlean has no vectors, no integrals and no flow, so the analytic inputs enter as named
`sorry`s or as `given` hypotheses. Every `show` under a `given` is a proven implication over
those hypotheses, not a proof of the dynamics.

Joins no program checks (the .md lists them with sources): the turn sandwich E1/E2 and its
constant c = 275/686 (b4-m2-transfers-uniform-turn-sandwich); the turn hypotheses beyond S1
(fact_what_is_left); the flow scaling law and C^1 dependence (c1-a4); the GMPS statements of
arXiv:2207.14351 (quoted, not read); the Chazy partition (t3-necessary-semidecidability).
"""

from fractions import Fraction as Q

from chemlean import *

# The turn sandwich (b4-m2-transfers-uniform-turn-sandwich, E1/E2; re-proved in
# b4-m1-margin-positive-01): beyond S1, c B_k <= u R <= Cup B_k at every turn.
c = exact("275/686")  # about 0.4009, lower bound; only its positivity is used
Cup = exact("345/343")  # about 1.0058, upper bound


# ---------------------------------------------------------------- 1. the trichotomy logic
@theorem
def the_trichotomy_is_exhaustive_and_exclusive():
    """Per start, exactly one of B, O, P holds, from (ls < inf?, li < inf?), li <= ls.

    ls = limsup_t S(t), li = liminf_t S(t), S the largest of the three gaps. The four
    patterns of (ls < inf?, li < inf?) are cut to three by li <= ls; (ls finite, li
    infinite) is impossible. No dynamics is needed: this is the logic split of
    c2-m1-c4 Theorem 1 and b4-m1-margin-positive-01 T6.
    """
    feasible = [
        (ls_fin, li_fin)
        for ls_fin in (True, False)
        for li_fin in (True, False)
        # li <= ls: if ls is finite then li is finite
        if not (ls_fin and not li_fin)
    ]
    # (T,T) -> B, (F,T) -> O, (F,F) -> P: three, in bijection.
    return feasible == [(True, True), (False, True), (False, False)]


# ---------------------------------------------------- 2. the H-free margin numeric core
Bmin = unknown("B_min", above=0)
D = unknown("D", above=0)
R = unknown("R", above=0)
u = unknown("u", above=0)


@theorem
def the_margin_numeric_core_is_H_free():
    """A diameter bound D at a turn gives u >= c B_min / D at that turn (H not used).

    Inputs (given): u R >= c B_min (turn sandwich lower side) and R <= D (turn inside the
    ball of radius D) and D > 0. Output: u >= c B_min / D. This is b4-m1-margin-positive-01
    section 2 and 3, direction (A): H is not invoked; the diameter bound is the hypothesis.
    """
    with given(u * R >= c * Bmin, R <= D, D > 0):
        return show(u >= c * Bmin / D)


# -------------------------------- 3. one D for every trip, whatever the far body and loss
@theorem
def one_diameter_bound_gives_the_same_floor_on_consecutive_trips():
    """The same D floors u on two consecutive turns, even with a pair change (no summing).

    Turn n: far body k with B_k >= B_min; turn n+1: far body k' with B_{k'} >= B_min. Both
    turns lie in the same ball of radius D. The sandwich is c B_k <= u R <= Cup B_k at each.
    Then u_n >= c B_min / D and u_{n+1} >= c B_min / D: one common floor, obtained by reading
    each turn against D, never by adding a per-trip loss. This is the ledger-K content:
    a bound on the diameter, not a sum of losses, gives the margin (CORE-c1-drift, section 4.1).
    """
    with given(u * R >= c * Bmin, R <= D, D > 0):
        first = show(u >= c * Bmin / D)
    R2 = unknown("R_n plus 1", above=0)
    u2 = unknown("u_n plus 1", above=0)
    with given(u2 * R2 >= c * Bmin, R2 <= D, D > 0):
        second = show(u2 >= c * Bmin / D)
    return first and second


# ------------------------------------------------------- 4. per-trip losses cannot be summed
def _per_trip_step(n):
    """Abstract per-trip bound |d_n| = c / (n+1) on the margin change (R_n^3 = n+1)."""
    return c / (n + 1)


@theorem
def per_trip_losses_sum_to_infinity_for_slow_returns():
    """sum_n c/(n+1) diverges (dyadic blocks), so a per-trip loss C R_n^-3 is not summable.

    Exact finite evidence for m1o-no-summable-shortcut Theorem 1: each dyadic block
    sum_{n=N}^{2N-1} c/(n+1) >= c/2, checked for N < 400. The universal step is one line
    (N terms each >= c/(2N)); it is the named sorry below. This is why M1 needs a structural
    bound (a common diameter/margin), not a chain of trip-by-trip estimates (note 108).
    """
    for N in range(1, 400):
        block = sum(_per_trip_step(n) for n in range(N, 2 * N))
        if block < c / 2:
            return False
    return True


@theorem
def a_divergent_margin_member_is_realised_by_the_true_trip_map():
    """NOT claimed. Whether the real averaged trip map T0 carries a divergent member is open."""
    return sorry(
        "realisability of the divergent class member by the actual averaged map T0; deliberately "
        "open (m1o-no-summable-shortcut section 6). The lemma says only that the per-trip error "
        "classes cannot rule it out"
    )


# ------------------------------------------------------------------- 5. the T_d scaling law
@theorem
def tangency_scaling_puts_hit_below_and_bounded_above():
    """mu(s_lam x) = lam mu(x): lam < 1 hits, lam > 1 is B_strict with floor lam d.

    Exact finite model of c1-a4 Lemma S / Corollary: mu = inf over t of the smallest gap; the
    gap scales by lam. Checked for the exact fractions lam = 1/2, 3/4, 1, 5/4, 2 and
    mu = 1/3, 1, 2. For lam < 1, lam*mu < mu (hit at the infimum); for lam > 1 the floor is
    lam*mu > mu. So no open (start-open) test is sound for HIT, NOHIT, B_strict or T_d at a
    point of T_d (Corollary 2).
    """
    mus = [Q(1, 3), Q(1), Q(2)]
    lams = [Q(1, 2), Q(3, 4), Q(1), Q(5, 4), Q(2)]
    for mu in mus:
        for lam in lams:
            scaled = lam * mu
            if lam < 1 and not scaled < mu:
                return False
            if lam > 1 and not scaled > mu:
                return False
            if lam == 1 and scaled != mu:
                return False
    return True


@theorem
def whether_the_excursion_part_of_T_d_meets_M1():
    """OPEN. T_d contains rational points (b4-m1-margin-positive-09); does T_d^exc meet M1?"""
    return sorry(
        "whether the excursion part T_d^exc (the part of T_d whose gap tends to d along "
        "excursions) contains a rational M1 start; CORE-c1-drift section 4.1 and "
        "b4-m1-margin-positive-09 leave this open (no rational M1 start exhibited or excluded)"
    )


# --------------------------------------------------------------- 6. the induction bookkeeping
Tk, n = unknown("T"), unknown("n")
tau, tau0 = unknown("tau"), unknown("tau0", above=0)


@theorem
def the_trips_cover_every_time():
    """With a least trip time tau0 > 0, T_n >= n tau0, so the trips cover all of [0, inf).

    The real-state induction (t1-invariant-set-induction Theorem A) needs this to exclude Zeno:
    without (b2) the trip times can sum to a finite T* (their Zeno example). Here `each` is
    tau >= tau0, which S/R must deliver for one trip; that they do is open (residual r82).
    """
    return repeats(
        [(Tk, Tk + tau), (n, n + 1)],
        start=[(Tk, 0), (n, 0)],
        keeps=[Tk >= n * tau0],
        new=[tau],
        each=[tau >= tau0],
    )


# ------------------------------------------------------------------- named open inputs
@theorem
def gmps_uniform_control_U():
    """OPEN, source unread. Pair size in [c1 L0^2, c2 L0^2] and |Q| >= 2|q| on all of X."""
    return sorry(
        "GMPS arXiv:2207.14351 uniform control U; the proofs of sections 5, 7, 9-12 and "
        "Appendices A, B are unread by every leaf. Quoted, not read"
    )


@theorem
def gmps_large_symbol_ls():
    """OPEN, source unread. Bounded symbols give bounded excursions; large symbol -> far away."""
    return sorry("GMPS large-symbol excursion LS; same unread sections. Quoted, not read")


@theorem
def equal_mass_second_order_splitting_H6b():
    """OPEN, new mathematics. The second-order splitting estimate for m0 = m1 at Theta^-3/2."""
    return sorry(
        "equal inner masses: the linear-in-z first harmonic must be known to o(Theta^(-3/2)) "
        "e^(-a) and the power-law linear part to o(Theta^-6) (CORE-c2-m1 section 4, b4 H6b). "
        "GMPS do not supply it"
    )


@theorem
def equal_mass_ring_modulation_H6c():
    """OPEN, new mathematics. Is the Theta^-3 ring modulation nonzero in nu^2 L0?"""
    return sorry(
        "equal inner masses: whether the two Theta^-3 parts (which scale differently in L0) "
        "sum to a nonzero ring modulation, at most one value of nu^2 L0; not shown (H6c)"
    )


@theorem
def the_H_interface_is_left_to_the_H_fleet():
    """The polar band Z_delta and subtree H are excluded here; only the interface is named."""
    return sorry(
        "H interface (x-integration-r10): inside the polar band Z_delta the branch emits the "
        "single external obligation H_invariant_theorem. No H theorem is assumed proved here"
    )


# Prints:
#
#     b4-x-integration-uniform-margin: one margin for all trips outside H; reduced.
@main
def run():
    print("b4-x-integration-uniform-margin: one margin for all trips outside H; reduced.")
