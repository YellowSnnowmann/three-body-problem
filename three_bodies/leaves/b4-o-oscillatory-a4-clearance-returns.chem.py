"""Leaf b4-o-oscillatory-a4-clearance-returns: the clearance over the whole rule orbit is
the rule's own non-strict floor d (NOHIT), the strict floor lives on the excursions, and
the orbit returns to the section R = S1 infinitely often.

Serves the O group of LEAF_B.md (rows O1, O2, O3); inventory residuals o-oscillatory-r8
(strict floor / H1) and o-oscillatory-r13 (Ret(S1)). Program for the leaf
b4-o-oscillatory-a4-clearance-returns.md beside this file.

The rule is the first-return rule N of r2-g8-o-finite-cycle-rule ((N1) to (N5)). Its
clause (N2) already states the clearance: every pair distance of phi_s(y) is at least d
for s in [0, tau(y)], the SAME d for every y in N. NOHIT is non-strict
(negative_energy_tree and the_end_state: NOHIT(x0, d) is "for all t >= 0:
r12, r13, r23 >= d"). So the whole itinerary's floor IS the rule floor, at once, and
needs no strict margin. This program checks:

  1. trip clearance   each trip keeps gap >= d (N2)  =>  the whole itinerary keeps
                      gap >= d = NOHIT(d); no strict margin is used or claimed;
  2. excursion floor  on R >= S1 the drift leaf gives gap >= d + dl, dl > 0, peak-free;
  3. the obstruction  gap >= d does NOT give gap >= d + delta (model gap = d): the STRICT
                      whole-itinerary floor is NOT a consequence of the rule clauses; it
                      is the separate passage-strictness (HN2 / the orbit's safety);
  4. returns          the section crossings s_k = t_k + sigma_k strictly increase to inf;
  5. no Zeno          the trip times diverge (Bernoulli peaks + the o2 lower bound).

The .md carries the hand proofs of the reading joins (the drift excursion floor, the
closed-condition limit step, the group law). This version no longer rests on the HN2
compact-passage `sorry` of the earlier version: NOHIT needs no strict passage floor, and
the strict whole-itinerary floor is an extra condition, not a rule consequence (both
proved/stated in the .md, with the HN2 interface named there). No paper is used.
"""

from chemlean import *

# --- scalars of the leaf ------------------------------------------------------------------
d = unknown("d", above=0)  # hit distance
dl = unknown("dl", above=0)  # excursion floor excess, dl = mu0 - Cq y^3
delta = unknown("delta", above=0)  # a posited strict excess over d
g = unknown("g")  # a pair gap at a time of the itinerary
q = unknown("q", above=0)  # osculating pericentre of the pair on the excursion
q0 = unknown("q0", above=0)  # launch pericentre
mu0 = unknown("mu0", above=0)  # launch margin, q0 >= d + mu0 (HN1)
Cq = unknown("Cq", above=0)  # drift constant of the pericentre chain
y = unknown("y", above=0)  # y = S1^(-1/2)
S1 = unknown("S1", above=0)
tk = unknown("tk")
tauk = unknown("tauk", above=0)
sigmak = unknown("sigmak", above=0)
sk = unknown("sk")
m0 = unknown("m0", above=0)
lam = unknown("lam", above=1)
k = unknown("k", above=-1)
peak = unknown("peak", above=0)
peak_next = unknown("peak_next", above=0)
tt = unknown("tt")
s = unknown("s", above=0)
c = unknown("c", above=0)


# --- 1. NOHIT: the whole itinerary keeps the rule floor d (non-strict) ---------------------


@theorem
def the_whole_itinerary_keeps_the_rule_floor():
    """(N2): every pair distance of phi_s(y) is at least d for s in [0, tau(y)], the same
    d for every y in N. The trips [t_k, t_{k+1}] tile [t*, infinity) (Theorem R / the
    finite-cycle induction). So at every time of the itinerary the gap is >= d: NOHIT(d)
    holds, at once, with NO strict margin. NOHIT is non-strict
    (negative_energy_tree: for all t >= 0: r12, r13, r23 >= d); the gap is > 0 too, since
    d > 0."""
    with given(
        g >= d,
        d > 0,
        example=[g == 3, d == 1],
    ):
        floor = show(g >= d)
        dpos = show(d > 0)
        positive = show(g > 0, using=[floor, dpos])
        return floor and dpos and positive


# --- 2. the excursion floor is one positive number, free of the peak and the trip ----------


@theorem
def the_excursion_floor_is_a_fixed_positive_excess():
    """On the excursion (R >= S1), r >= q >= q0 - Cq y^3 (pericentre chain) with q0 >= d +
    mu0 (HN1) and Cq y^3 < mu0. So q >= d + dl with dl := mu0 - Cq y^3 > 0 strictly. dl is
    built from the masses, a_lo, a_hi, eta, h_max, mu0 and S1: it holds on every excursion
    of N, contains no peak B and no trip index, and passes to the parabolic limit
    B = infinity (the drift leaf, b4-o-oscillatory-cycle-drift sections 5 to 6)."""
    with given(
        q >= q0 - Cq * y**3,
        q0 >= d + mu0,
        Cq * y**3 < mu0,
        example=[q == 3, q0 == 4, Cq == 1, y == 1, d == 1, mu0 == 3],
    ):
        floor = show(q >= d + (mu0 - Cq * y**3))
        strict = show(mu0 - Cq * y**3 > 0)
        above = show(q > d, using=[floor, strict])
        return floor and strict and above


# --- 3. the obstruction: the strict whole-itinerary floor is not a rule consequence ---------


@theorem
def a_strict_excess_is_not_free():
    """The rule floor is non-strict (gap >= d, clause (N2)). It does NOT give gap >= d +
    delta for any delta > 0. This is a non-derivability observation, not a constructed
    counter-orbit: the scalar model gap = d (one gap value, not a flow) meets gap >= d and
    fails gap >= d + delta. So the STRICT whole-itinerary floor is not a consequence of
    (N1) to (N5); it is the separate passage-strictness (HN2 of
    r2-g8-o-close-encounter-transitions / the orbit's own safety), which this lemma does
    not claim. This is why the earlier reduction of the strict floor to a compact-passage
    certificate was not free."""
    with given(
        g == d,
        delta > 0,
        example=[g == 1, d == 1, delta == 1],
    ):
        dpos = show(d > 0)
        not_strict = show(g < d + delta)
        return dpos and not_strict


# --- 4. returns: the section crossings tile the orbit --------------------------------------


@theorem
def the_returns_lie_in_the_trips_and_strictly_increase():
    """The k-th trip is [t_k, t_k + tau_k] with t_{k+1} = t_k + tau_k, the leg ending at
    sigma_k with 0 < sigma_k <= tau_k. The section crossing s_k = t_k + sigma_k lies in
    (t_k, t_k + tau_k], where R = S1. Since sigma_k > 0, s_k > t_k; and sigma_{k+1} > 0
    with tau_k > 0 gives s_{k+1} = t_{k+1} + sigma_{k+1} > t_{k+1} >= s_k, so the s_k
    increase strictly."""
    with given(
        tauk >= sigmak,
        sigmak > 0,
        example=[tk == 1, tauk == 3, sigmak == 2],
    ):
        inside = show(tk + sigmak <= tk + tauk)
        after = show(tk + sigmak > tk)
        next_after = show((tk + tauk) + sigmak > tk + sigmak)
        return inside and after and next_after


@theorem
def the_returns_are_unbounded():
    """s_k >= t_k, and t_k >= k for all large k (the o2 lower bound summed, finite-cycle
    Theorem 1 item 6). So s_k >= k: the return times s_k tend to infinity. Ret(S1) is
    exact: R = S1 at each s_k, at times unbounded above."""
    with given(
        sk >= tk,
        tk >= k,
        example=[sk == 4, tk == 3, k == 1],
    ):
        return show(sk >= k)


# --- 5. no Zeno: the trip times diverge ----------------------------------------------------


@theorem
def one_step_of_the_bernoulli_peaks():
    """peak >= m0 (1 + k (lam - 1)) and peak_next >= lam peak give
    peak_next >= m0 (1 + (k+1)(lam - 1)). The binding contraction of r2-g8-o section 6
    supplies lam = 3 mu / 4 > 1 for mu > 4/3, so the peaks diverge."""
    with given(
        peak >= m0 * (1 + k * (lam - 1)),
        peak_next >= lam * peak,
        m0 > 0,
        lam > 1,
        k >= 0,
        example=[peak == 2, m0 == 2, k == 0, lam == 2, peak_next == 5],
    ):
        return show(peak_next >= m0 * (1 + (k + 1) * (lam - 1)))


@theorem
def the_trip_times_add_up_to_infinity():
    """If trip n takes at least s n - c (the o2 lower bound with the Bernoulli peaks), then
    t_n >= (s/2)(n^2 - n) - c n, which exceeds any bound for large n. No Zeno: the return
    times s_k >= t_k tend to infinity. This is the O1 time hypothesis."""
    return repeats(
        [(tt, tt + tauk), (k, k + 1)],
        start=[(tt, 0), (k, 0)],
        keeps=[tt >= (s / 2) * (k * k - k) - c * k, k >= 0],
        new=[tauk],
        each=[tauk >= s * k - c],
    )


# --- 6. assembly --------------------------------------------------------------------------


@theorem
def the_clearance_and_the_returns():
    """Putting the pieces together: the whole itinerary keeps the rule floor d (NOHIT(d),
    non-strict, no strict margin), the excursions keep the strict floor d + dl > d
    (peak-free, up to the parabolic limit), the section is returned to infinitely often,
    and the trip times diverge. The STRICT whole-itinerary floor is the separate
    passage-strictness (HN2 / the orbit's safety) and is not claimed here."""
    return (
        the_whole_itinerary_keeps_the_rule_floor()
        and the_excursion_floor_is_a_fixed_positive_excess()
        and a_strict_excess_is_not_free()
        and the_returns_lie_in_the_trips_and_strictly_increase()
        and the_returns_are_unbounded()
        and one_step_of_the_bernoulli_peaks()
        and the_trip_times_add_up_to_infinity()
    )


# Prints:
#
#     whole itinerary keeps the rule floor d (NOHIT(d), non-strict, no margin);
#     excursions keep the strict floor d + dl > d; returns R = S1 at s_k -> infinity
#
@main
def show_the_clearance_and_returns():
    print("whole itinerary keeps the rule floor d (NOHIT(d), non-strict, no margin);")
    print("excursions keep the strict floor d + dl > d; returns R = S1 at s_k -> infinity")
