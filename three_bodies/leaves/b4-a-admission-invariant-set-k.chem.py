"""Leaf b4-a-admission-invariant-set-k: the invariant-set admission for the tail, attacked directly.

Residual `a-admission-r9` (invariant-set admission K5/t1; invariant set K for the tail).

This program checks the arithmetic and the bookkeeping of the two theorems of the `.md`:

  * the measure step and the component count of the robust no-go (Theorem N),
  * the set measure of the non-strict escalation (Lemma T), and
  * the exact energy-budget arithmetic of the counterexample that kills the shrink path of
    Lemma N2 (the open join J-N2).

It does NOT model the flow, the section `Sigma'`, the trip map `F`, the flux measure `nu`, or the
real sets `K`, `Gamma`. Exactly one deep external input is named as a `sorry`
(`the_first_return_map_keeps_the_flux_measure_and_is_injective`, the textbook Liouville / Poincare
flux step, `J-LIOUVILLE` of the `.md`). The two set facts J4a and J4b are proved by hand in the
`.md`, not spent as `sorry`. Lemma N2 (noncompact components) is an OPEN join (`J-N2`) in the
`.md`: the shrink-pair proof does not work in general (energy budget can be negative), so it is
not a program theorem either. The tail floor is the H interface, named as the second `sorry`; it is
outside this leaf.

No outside source was read.
"""

from chemlean import *

# --- 1. the measure step of Theorem N (robust no-go) -----------------------------------
# Gamma = I(C) is compact, F(Gamma) lies inside the interior of Gamma (robust accept).
# vG = nu(Gamma), vFG = nu(F(Gamma)), vInt = nu(int Gamma), vmiss = nu(int Gamma \ F(Gamma)).

vG, vFG, vInt, vmiss = unknown("vG"), unknown("vFG"), unknown("vInt"), unknown("vmiss")


@theorem
def the_strict_image_misses_no_open_measure():
    """F keeps nu (vFG = vG); int Gamma is F(Gamma) plus the open missed part (vInt = vFG +
    vmiss); the missed part lies in Gamma (vInt <= vG) and its measure is not below zero.
    Then vmiss = 0: the missed open part has zero measure, so (J4a) it is empty. Hence
    int Gamma = F(Gamma), which is compact."""
    with given(vFG == vG, vInt == vFG + vmiss, vInt <= vG, vmiss >= 0):
        return show(vmiss == 0)


# --- 2. the same step for the non-strict escalation (Lemma T) --------------------------
# K is compact (so wInt = nu(int K) <= nu(K) is finite), F(K) subset K. int K under F:
# wInt = nu(int K), wFInt = nu(F(int K)), wmiss = nu(int K \ F(int K)).

wInt, wFInt, wmiss = unknown("wInt"), unknown("wFInt"), unknown("wmiss")


@theorem
def the_exactly_invariant_interior_misses_no_open_measure():
    """F is an open map (a local diffeomorphism), so F(int K) is open, and F(int K) subset
    int K. K is compact, so wInt <= nu(K) is finite and the subtraction is defined. F keeps
    nu (wFInt = wInt). The missed part int K \\ F(int K) is open, of measure
    wmiss, and wmiss = wInt - wFInt = 0. So (J4a) it is empty, i.e. F(int K) = int K."""
    with given(wFInt == wInt, wInt == wFInt + wmiss, wmiss >= 0):
        return show(wmiss == 0)


# --- 2b. the shrink budget of the exact counterexample (Lemma N2, open join J-N2) ------
# Unit masses, G = S = 1, Y = (3/5, 4/5), V = (1, 1), q0 = (-24/25, -32/25), u0 = 0,
# q-hat = (-3/5, -4/5) = -Y.  Energy E = (1/2)(2/3)|V|^2 - 5/8 - 5 - 5/9 = -397/72.
# Along q(s) = -s Y the distances are |1 - s/2| and 1 + s/2, so the budget is
# Phi(s) = -445/72 + 1/s + 1/(1 - s/2) + 1/(1 + s/2).


@theorem
def the_shrink_budget_of_the_counterexample_goes_negative():
    """Phi(8/5) = 0 (so the family contains z_0 with u_0 = 0) but Phi(1) = -181/72 < 0, so
    |u(1)|^2 = (2/mu) Phi(1) is negative: the fixed-direction shrink family has no state at
    s = 1. This is exact rational arithmetic; it does not model the flow, only the energy
    budget that kills the would-be path of Lemma N2."""
    return (
        show(exact("-397/72") == 2 / 3 - 5 / 8 - 5 - 5 / 9)
        and show(-445 / 72 + 5 / 8 + 5 + 5 / 9 == 0)
        and show(exact("-181/72") == -445 / 72 + 1 + 2 + 2 / 3)
        and show(exact("-181/72") < 0)
    )


# --- 3. the counting of a compact open set (Theorem N) ---------------------------------
# comp = number of components of Sigma' met by int Gamma (>= 1, int Gamma open and nonempty);
# compc = number of those that are compact (== comp, since int Gamma is compact; == 0 by J-N2).

comp, compc = unknown("comp"), unknown("compc")


@theorem
def a_compact_open_set_has_no_component_when_none_is_compact():
    """int Gamma is compact and open, hence closed (Sigma' is Hausdorff), so clopen; a clopen
    set is the union of the components it meets (comp = compc; each such component is closed in
    the compact int Gamma, hence compact). J3 says no component is compact (compc = 0). Then
    comp = 0: int Gamma meets no component, so int Gamma is empty."""
    with given(comp == compc, compc == 0):
        return show(comp == 0)


@theorem
def a_nonempty_open_set_meets_at_least_one_component():
    """int Gamma is nonempty (F(Gamma) is nonempty), so it meets at least one component:
    comp >= 1. With comp = 0 above this is the contradiction that ends Theorem N."""
    with given(comp >= 1):
        return show(comp > 0)


# --- 4. the boundary is null, so the interior carries the measure (Lemma T) ------------
# For a rational-inequality K, the boundary is a lower-dimensional semialgebraic set, so
# nu(boundary K) = 0 (given here); then nu(K) = nu(int K).

vK, vKint, vKbdry = unknown("vK"), unknown("vKint"), unknown("vKbdry")


@theorem
def a_null_boundary_leaves_the_measure_to_the_interior():
    """nu(K) = nu(int K) + nu(boundary K) and nu(boundary K) = 0 give nu(K) = nu(int K)."""
    with given(vK == vKint + vKbdry, vKbdry == 0):
        return show(vK == vKint)


# --- 5. a least trip time from a finite cover (hypothesis (b2), no Zeno) ---------------

lo1, lo2, t0 = unknown("lo1"), unknown("lo2"), unknown("t0")


@theorem
def a_finite_cover_gives_a_least_trip_time():
    """Each returning box has a positive lower bound lo_i on its trip time; the smaller of two
    is a least trip time t0 > 0 for the cover (the step is the same for n boxes, by induction
    on the list)."""
    with given(lo1 > 0, lo2 > 0, t0 <= lo1, t0 <= lo2, t0 >= 0), given(t0 == lo1):
        return show(t0 > 0) and show(t0 <= lo2)


T, k = unknown("T"), unknown("k")
tau, tau0 = unknown("tau"), unknown("tau0", above=0)


@theorem
def a_least_trip_time_covers_all_time():
    """With tau >= tau0 at every trip, T_k >= k tau0, so T_k -> infinity: the trips cover all
    of [0, infinity) and there is no Zeno gap. This is what hypothesis (b2) buys."""
    return repeats(
        [(T, T + tau), (k, k + 1)],
        start=[(T, 0), (k, 0)],
        keeps=[k * tau0 <= T],
        new=[tau],
        each=[tau >= tau0],
    )


@theorem
def trip_times_that_halve_sum_to_less_than_two():
    """tau_n = 2^-n: the sum is s_n = 2 - 2 h_n < 2 for every n. This is why (b2) is needed:
    without a least trip time the hypotheses (a)-(c) cover only [0, 2)."""
    s, h = unknown("s"), unknown("h")
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


# --- 6. the named gaps: the one deep external theorem, and the H interface -------------


@theorem
def the_first_return_map_keeps_the_flux_measure_and_is_injective():
    """J-LIOUVILLE (textbook; not read here). The Hamiltonian flow keeps the phase volume, so
    the first-return map F of a transversal section keeps the induced flux measure nu; nu is
    positive on nonempty open sets and finite on compacta; and F is injective and a local
    diffeomorphism at an outward crossing. This is the single deep input of Theorem N."""
    return sorry(
        "hand join: J-LIOUVILLE of the .md. Liouville (the flow keeps phase volume) plus the"
        " Poincare return map gives nu(F(A)) = nu(A) for Borel A in Dom F; the previous outward"
        " crossing is unique, so F is injective; a transversal crossing makes F a local"
        " diffeomorphism (hence open). Textbook; a sorry here, a sorry in r2-g4-ledger-K5,"
        " t1-invariant-set-induction, b4-a-admission-tight-invariant-admission, m0-tail-spin-floor"
    )


@theorem
def the_tail_floor_is_the_open_h_interface():
    """The only robust absorbing part is a tail (C4); its floor for all time is the M0 / S2
    pair-spin floor, which is not a finite invariance check. The H dependence is named only."""
    return sorry(
        "OPEN: this is M0.RADIUS_ALL_TIME and S2.FLOOR_TAIL (the pair-spin floor on an infinite"
        " compact tail), the H dependency. Named as the interface; not proved here"
    )
