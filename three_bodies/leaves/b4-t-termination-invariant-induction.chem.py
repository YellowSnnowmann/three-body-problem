"""Leaf b4-t-termination-invariant-induction (node T, residual `t-termination-r19`).

The t1 invariant-set ("trip") induction, supplied as a chemlean induction over the REAL launch
quantities, with the exclusion of Zeno orbits (hypothesis (b2)). The companion `.md` has the hand
proof, the corrections to the posed statement, the sources and every join.

This pass changes one thing materially. The earlier version left the flow gluing (join J-GLUE) as
"the group law phi_{t_k+s}(x0) = phi_s(y_k) of an autonomous flow plus the existence of the
maximal flow on the union of the trips". That is stronger than the proof needs. The gluing is
reduced here to two facts that use NO group law and NO uniqueness:

    * the Newtonian field is AUTONOMOUS: F = F(x), the same field on both sides of a launch;
    * the concatenation of C^1 solution pieces that agree in value at the launch point is again a
      C^1 solution (elementary calculus: the one-sided rates at a launch are both F(y_k)).

So the only input the gluing still needs is autonomy and smoothness-away-from-collision of the
field -- definitional properties of the Newtonian field -- plus an elementary lemma of calculus.
The group law and the maximal-flow/uniqueness theorem are not used at all (section 6 of the .md).

What chemlean checks here (exact arithmetic and `repeats` only):
  * the induction: after k trips the real launch time T is at least k tau0, and the real margin u
    is still at least u0. `each` is exactly the (b2) + (c)/(d) one-trip input the leaves S, R, M
    must deliver.
  * the cover of all time, and the same statement as the divergence of the launch-time sum.
  * the CONCATENATION, on the affine model y_(k+1) = y_k + c tau_k: the pieces are one motion
    y = x0 + c T with the SAME rate c throughout. This is the algebra of the gluing (no kink, one
    rate), and it is exactly what autonomy supplies; the calculus that turns it into a C^1 curve
    is the hand lemma, not modelled.
  * the uniform diameter bound on every trip, with no trip index.
  * the Zeno exclusion, both halves: with tau >= tau0 the launch times diverge (induction above);
    without a least trip time a Zeno itinerary can exist (witness tau_n = 2^-n, sum < 2).
  * a finite model of the launch sequence (Phi partial; an infinite final trip ends it), and a
    modelled row of flights glued at the events by chemlean's own `lasts`+`events` rule.

What chemlean cannot check, and the file marks (join J-GLUE, now minimal): the elementary
concatenation of the true per-trip solution curves into a C^1 curve on the union of the trips.
chemlean has no type for a C^1 curve, no flow on a state space, and no event times. The `.md`
proves this lemma by hand from autonomy alone; the one content `sorry` records that it is a hand
argument, not a program result.

No float is used. Every number is an exact fraction. No outside paper was read.
"""

from chemlean import *

# ==============================================================================================
# 1. The induction over the real launch quantities, and the cover of all time.
# ==============================================================================================
# K is a set of REAL launch states; phi the field's flow; chi_K a decidable test run once at the
# rational start x0; tau: K -> (0, oo] the trip time; Phi the return map on the finite trips; u the
# margin at a launch. Hypotheses: (a) chi_K decidable and correct for K; (b) floor d on each trip
# with phi_{tau(y)}(y) = Phi(y); (b2) a least trip time tau0 > 0; (c) u >= u0 > 0 on K;
# (d) invariance Phi(K) inside K.

T, k, u, u_next = unknown("T"), unknown("k"), unknown("u"), unknown("u_next")
tau, tau0, u0 = unknown("tau"), unknown("tau0", above=0), unknown("u0", above=0)


@theorem
def the_induction_over_the_real_launch_quantities():
    """After k trips the real launch time T is at least k tau0, and the real margin u is still at
    least u0. `each` is exactly the (b2) + (c) + (d) one-trip input from S, R, M: a trip of length
    at least tau0 whose next launch has margin at least u0. `start` is hypothesis (a): x0 is in K.

    T >= k tau0 with tau0 > 0 is the cover of all time: the launch times pass every bound, so the
    sum of the trips is infinite and there is no Zeno gap. u >= u0 is the invariance of K under
    Phi, one common margin -- the reason a trip-by-trip estimate whose errors accumulate does not
    meet this step."""
    return repeats(
        [(T, T + tau), (k, k + 1), (u, u_next)],
        start=[(T, 0), (k, 0), (u, u0)],
        keeps=[k * tau0 <= T, u >= u0],
        new=[tau, u_next],
        each=[tau >= tau0, u_next >= u0],  # (b2) and (c)+(d), one trip at a time
    )


@theorem
def with_a_least_trip_time_the_trips_cover_all_time():
    """Positive half of the Zeno exclusion, in the form the proof uses. With tau(y) >= tau0 > 0 on
    K the partial launch times satisfy t_k >= k tau0, hence t_k -> infinity: the sum of the trip
    times diverges along every orbit of K, and the intervals [t_k, t_{k+1}) cover [0, oo). (b2) is
    a sufficient, uniform way to say 'the launch times diverge'; the exact condition for the cover
    is that divergence, and (b2) implies it."""
    return the_induction_over_the_real_launch_quantities()


# ==============================================================================================
# 2. The concatenation of the launch segments (the reduced gluing).
# ==============================================================================================
# The gluing puts the per-trip pieces phi_s(y_k), s in [0, tau(y_k)], end to end into one motion.
# Modelled affinely: a real "state" y moves at the field's one rate c, and one trip carries it
# from y to y + c tau = Phi(y). If every piece has the SAME rate c (autonomy: the field does not
# depend on t) then the whole row of pieces is the one motion y = x0 + c T. That is the algebra the
# gluing needs; no group law and no uniqueness appear.

x0, c, y = unknown("x0"), unknown("c"), unknown("y")


@theorem
def the_segments_concatenate_into_one_motion_with_one_rate():
    """The affine model of the gluing. y_(k+1) = y_k + c tau_k and t_(k+1) = t_k + tau_k give
    y_k = x0 + c t_k for every k, whatever the trip times: the pieces are one motion with one rate
    c, so there is no kink at a launch. This is autonomy (one field, one rate) applied to the
    bookkeeping; the calculus that reads it off as a C^1 curve is the hand lemma (join J-GLUE)."""
    return repeats(
        [(y, y + c * tau), (T, T + tau)],
        start=[(y, x0), (T, 0)],
        keeps=[y == x0 + c * T],
        new=[tau],
    )


# ==============================================================================================
# 3. The uniform diameter bound (conclusion 3 of Theorem A).
# ==============================================================================================

diam_trip, D_of_u, D_of_u0 = unknown("diam"), unknown("D(u)"), unknown("D(u0)")


@theorem
def the_same_diameter_bound_holds_on_every_trip():
    """Hypothesis (c): D is nonincreasing and every launch has margin u >= u0, so on EVERY trip
    diam <= D(u) <= D(u0). The bound carries no trip index, so (c) excludes the O-side unbounded
    returns and gives 'diameter <= D(u0)' for all time, not on a prefix. (If D is only finite on
    the compact range of u, the same conclusion holds with D* = sup D; see the .md.)"""
    with given(diam_trip <= D_of_u, D_of_u <= D_of_u0):
        return show(diam_trip <= D_of_u0)


# ==============================================================================================
# 4. The Zeno exclusion: the negative half, as an exact witness.
# ==============================================================================================

s, h = unknown("s"), unknown("h")


@theorem
def without_a_least_trip_time_the_trips_cover_only_a_finite_span():
    """Negative half of the Zeno exclusion. With tau_n = 2^-n the running sum is s_n = 2 - 2 h_n < 2
    for every n, so all the trips lie inside [0, 2) and hypotheses (a)-(c) + (d) without (b2) say
    nothing about t >= 2. An abstract system can be built with K, Phi, floor and margin as in
    (b)-(d) and these trip times (hand join J-ZENO), so a least trip time is needed, not cosmetic.
    Note inf tau_n = 0 here, so although (b2) fails this model, the trips still fail to cover all
    time -- which is exactly the cover condition the positive half supplies."""
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


# ==============================================================================================
# 5. The launch sequence (Phi is a partial map), and the modelled row of flights.
# ==============================================================================================


def _launch_sequence(trip_times, y0):
    """The launch states y_0, y_1, ... while the trip time is finite; stop at an infinite trip.
    Phi is a partial map: a trip with tau = oo (a bounded tail, the M0 case) has no image."""
    ys, item = [y0], y0
    for t in trip_times:
        if t == "inf":
            break
        item += 1
        ys.append(item)
    return ys


@theorem
def an_infinite_final_trip_ends_the_launch_sequence():
    """Correction (D3): Phi is partial. With an all-finite itinerary the sequence is infinite (the
    O-side, where (c) then bounds every trip); with a final infinite trip it stops. A bounded tail
    is the N-finite case of Theorem A (conclusion 4)."""
    return (
        _launch_sequence([1, "inf"], 0) == [0, 1]
        and _launch_sequence(["inf"], 7) == [7]
        and _launch_sequence([1, 1, 1], 0) == [0, 1, 2, 3]
    )


_h, _v = unknown("x", "m"), unknown("v", "m/s")
_g = unknown("g", "m/s^2", above=0)
_top = unknown("top", "m")
_e = unknown("e")
_energy = _v**2 + 2 * _g * _h


@theorem
def a_modelled_row_of_flights_is_glued_by_chemleans_own_rule():
    """Chemlean's own mechanism for a glued row of flights: `lasts` with `events` keeps a claim in
    every flight, after any number of events, when one flight keeps it and the event preserves it.
    Model of the cover mechanism only, NOT of the three-body gluing: the event is assumed to happen
    when its `when` holds (`Every-case`), and `lasts` says nothing after events pile up -- so the
    cover of all time is still bought by (b2), not by this rule."""
    _flight = [(_h, _v), (_v, -_g)]
    _bounce = event([(_v, -_e * _v)], when=[_h == 0])
    with given(_e >= 0, _e <= 1):
        return lasts(
            _flight,
            always=[],
            never_falls=[_energy <= 2 * _g * _top],
            throughout=[_h >= 0],
            events=[_bounce],
        )


# ==============================================================================================
# 6. The join no program here checks, and the honest status.
# ==============================================================================================


@theorem
def the_segments_concatenate_into_the_flow_on_the_whole_union():
    """Join J-GLUE, now minimal. The per-trip curves phi_s(y_k) on [0, tau(y_k)] -- whose existence
    is hypothesis (b), supplied by S, R, M -- fit end to end into one C^1 solution on the union of
    the trips, because the Newtonian field is autonomous: at a launch y_k the rate from the left is
    F(y_k) and the rate from the right is F(y_k), the same number. Hence the concatenation has no
    kink, and by (b2) (or, exactly, by divergence of the launch times) it is defined for all
    t >= 0. NO group law and NO uniqueness of the flow are used; only autonomy and the elementary
    calculus of joining C^1 pieces at a common value. chemlean has no type for a C^1 curve, so the
    .md proves this by hand and this is the one content sorry of the file."""
    return sorry(
        "join J-GLUE (minimal): the field is autonomous, so the one-sided rates at a launch agree,"
        " and C^1 pieces with a common value join into a C^1 solution. No group law, no uniqueness."
        " Proved by hand in the .md (section 6); not modelled in chemlean (no C^1 curves, no flow)"
    )


@theorem
def this_leaf_supplies_the_induction_and_owns_t_termination_r19():
    """Status. The induction, the cover, the concatenation's algebra, the uniform diameter step,
    both halves of the Zeno exclusion, the launch-sequence model and a modelled row of flights are
    checked here. The one hand step is the elementary gluing (J-GLUE), reduced to autonomy. The
    leaf inputs (a)-(d) from A, S1, S2, R, M0, M1, M2 are open elsewhere. So this leaf supplies
    residual `t-termination-r19` (the invariant-set induction) as proved-conditional, not closed."""
    return sorry(
        "open: the elementary gluing (J-GLUE, hand) and the leaf inputs (a)-(d) from S, R, M. This"
        " leaf supplies t-termination-r19; it closes no node. status=proved-conditional,"
        " strict_closed=false"
    )


# Prints:
#
#     b4-t-termination-invariant-induction: induction carries T >= k tau0 and u >= u0 (k trips);
#     segments glue into one motion with one rate (no group law, no uniqueness); uniform diameter
#     diam <= D(u0); Zeno excluded with (b2), and possible without it
@main
def report():
    print(
        "b4-t-termination-invariant-induction: induction carries T >= k tau0 and u >= u0",
        "(k trips); segments glue into one motion with one rate (no group law, no uniqueness);",
        "uniform diameter diam <= D(u0); Zeno excluded with (b2), and possible without it",
    )
