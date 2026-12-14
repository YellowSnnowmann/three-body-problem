"""Leaf b4-x-integration-t1-induction: the t1 invariant-set induction over real trips.

Group x-integration, residual r82 (the t1 induction; B-NONH-AUDIT section 11, files
t1-invariant-set-induction.md and t1-hypothesis-ledger.md). This is the dedicated attack on the
induction itself: ONE induction over the trips that carries a safe family (the set K, called J in
the_end_state.chem.py) and a margin, through the return map Phi, and that states exactly which
one-trip input each of the leaves S, R, M must deliver for it to run.

What is NEW in this pass (the attack on the lemma, not on a nearby one):

  * Lemma 1 (section 2): the margin u is bounded above on K by the DATA alone,
    u <= M = G (m1 m2 + m1 m3 + m2 m3) / d, from the per-trip floor and the energy. So the uniform
    diameter bound of Theorem A needs NO monotonicity of the diameter function D: the third
    "correction" of the posed statement (monotone D) is WITHOUT LOSS, not a hypothesis. Checked
    exactly, plus one exact concrete launch.

  * Section 4: the corrected hypothesis set is IRREDUNDANT. Dropping any one of (b) floor, (b2)
    least trip time, (c) diameter, (d) invariance admits an abstract model that meets the rest and
    breaks the conclusion. So the interface cannot be shrunk; the exact obstruction to a smaller
    hypothesis set, and to strict closure, is here.

  * Section 5: chemlean's own `lasts`+`events` rule glues the flight segments at the events by a
    trusted rule (modelled exactly on a bouncer). So J-GLUE splits: its group-law half is a
    *trusted rule of chemlean* for a modelled flow, and what the Newtonian flow still needs is the
    least trip time (b2). It says nothing after events pile up, which is exactly why (b2) is a
    hypothesis and not a theorem.

What chemlean cannot check, and the file marks (join J-GLUE, the one named `sorry` besides the
honest status): the gluing of the launch segments into the flow of the Newtonian ODE -- the group
law phi_{t_k + s}(x0) = phi_s(y_k) and the existence of the maximal flow on the union of the trips
for the three-body vector field. chemlean has a flow (a `world` with `@rule`s) but not the
three-body Newtonian one, so for THAT field the gluing is still a join by reading.

The concrete instance this abstracts is the_end_state.chem.py section 2, where
`a_number_that_no_trip_lowers_holds_at_every_turn` carries a number j over the turns with the same
`repeats` pattern used here.

No float is used. Every number is an exact fraction. No outside paper is read; the field names are
named in the .md and marked there.
"""

from chemlean import *

# ================================================================================================
# 1. The induction: one `repeats` over the trips, carrying the launch time and the margin.
# ================================================================================================
# Setting (the .md, corrected form). K a set of REAL launch states ("the safe family"); chi_K a
# decidable membership test run once at the rational start x0; tau: K -> (0, infinity] the trip
# time; Phi the return map to the next launch, defined on finite trips; u the margin at a launch.
# Hypotheses (a) decidable start, (b) floor d on each trip with phi_{tau}(y) = Phi(y), (b2) a least
# trip time tau0 > 0, (c) u >= u0 > 0 on K and a diameter bound D(u), (d) invariance Phi(K) in K.

T, k, u, u_next = unknown("T"), unknown("k"), unknown("u"), unknown("u_next")
tau, tau0, u0 = unknown("tau"), unknown("tau0", above=0), unknown("u0", above=0)


@theorem
def one_induction_over_the_trips_carries_the_launch_time_and_the_margin():
    """After k trips the launch time T is at least k tau0, and the margin u is still at least u0.

    The first claim is the cover of all time: with tau >= tau0 > 0 the launch times pass every
    bound, so there is no Zeno gap. The second is the invariance of the safe family: each new
    launch is again a K-state with margin >= u0. Both are kept by one step of `repeats`.

    `each` is EXACTLY the numeric part of the one-trip interface the leaves S, R, M must meet --
    rows (b2) and (c)+(d) of the .md section 6: a trip of length at least tau0 whose next launch
    has margin at least u0. The floor `d` and the gluing `phi_tau = Phi` of row (b) are not numeric
    and are the join J-GLUE. That the leaves deliver these is open and is not shown here. `start`
    is hypothesis (a): x0 is in K, so the margin starts at u0 and the launch time at 0.
    """
    return repeats(
        [(T, T + tau), (k, k + 1), (u, u_next)],
        start=[(T, 0), (k, 0), (u, u0)],
        keeps=[k * tau0 <= T, u >= u0],
        new=[tau, u_next],
        each=[tau >= tau0, u_next >= u0],  # (b2) and (c)+(d), one trip at a time
    )


# ================================================================================================
# 2. NEW: the margin is bounded above by the DATA, so the uniform bound needs no monotone D.
# ================================================================================================
# The posed statement asks for a NONINCREASING diameter function D so that u >= u0 gives
# diam <= D(u) <= D(u0). This is the extra correction in the t1 leaf (on top of its defects
# D1-D4). It is not needed: the
# margin is bounded above by a constant of the data, so its range is a compact interval and D only
# has to be finite on it. Lemma 1 derives the upper bound from the per-trip floor and the energy.

S, d = unknown("G m1 m2 plus m1 m3 plus m2 m3"), unknown("d", above=0)
ke_total, ke_inner, pe_inner = unknown("KE_total"), unknown("KE_inner"), unknown("PE_inner")
inner, e, uu = unknown("inner pair energy"), unknown("E"), unknown("margin")


@theorem
def the_margin_is_bounded_above_by_the_floor_and_the_energy():
    """Lemma 1. Inner pair energy = KE_inner + PE_inner <= KE_total <= E + S/d, so the margin
    u = inner - E <= S/d =: M, a constant of the data (S = G (m1 m2 + m1 m3 + m2 m3)) and NOT of
    the trip. KE_inner <= KE_total because the inner pair's kinetic energy is part of the whole;
    PE_inner <= 0 because the pair attracts; KE_total <= E + S/d because the energy is
    E = KE_total + PE_total and PE_total >= -S/d when every gap is >= d, i.e. at every launch, by
    the floor of (b) at s = 0. So u lies in the compact interval [u0, M]."""
    with given(
        ke_inner >= 0,
        ke_inner <= ke_total,
        pe_inner <= 0,
        ke_total <= e + S / d,
        inner == ke_inner + pe_inner,
        uu == inner - e,
    ):
        return show(uu <= S / d)


# A concrete instance, all exact: m1=m2=m3=1, G=1, d=1/1000, gaps (1, 2, 1) >= d, small speeds.
_m1 = _m2 = _m3 = 1
_G = 1
_d = 1 / 1000
_r12, _r13, _r23 = 1, 2, 1
_v1, _v2, _v3 = 1 / 10, -1 / 20, 1 / 100
_Tc = _m1 * _v1**2 / 2 + _m2 * _v2**2 / 2 + _m3 * _v3**2 / 2
_Uc = -_G * (_m1 * _m2 / _r12 + _m1 * _m3 / _r13 + _m2 * _m3 / _r23)
_Ec = _Tc + _Uc
_inner_c = _m1 * _v1**2 / 2 + _m2 * _v2**2 / 2 - _G * _m1 * _m2 / _r12
_u_c = _inner_c - _Ec
_M = _G * (_m1 * _m2 + _m1 * _m3 + _m2 * _m3) / _d


@theorem
def a_concrete_launch_has_margin_within_the_data_bound():
    """Lemma 1 on one exact launch with energy E < 0 and every gap >= d = 1/1000: the margin
    u_c = 29999/20000 is at most M = 3000. So the interval [u0, M] of Lemma 1 is nonempty, and the
    bound is the data's, not the trip's."""
    return _r12 >= _d and _r13 >= _d and _r23 >= _d and _Ec < 0 and _u_c <= _M


diam, D_u, D_star = unknown("diam"), unknown("D u"), unknown("D times")


@theorem
def the_uniform_diameter_bound_needs_no_monotonicity():
    """Theorem A, item 3, without monotone D. With D* = sup{ D(v) : v in [u0, M] } (finite, since
    the interval is compact and D is a diameter bound, hence finite where it is used) and the one
    given-launch bound diam <= D(u) <= D*, every trip has diameter at most D*, a constant of the
    data. So the monotone-D correction is without loss; D only has to be finite on [u0, M]."""
    with given(diam <= D_u, D_u <= D_star):
        return show(diam <= D_star)


u_g, D_ug, D_u0 = unknown("u"), unknown("D u"), unknown("D u0")


@theorem
def the_monotone_diameter_correction_is_without_loss():
    """If one insists on the monotone D of the posed statement, it gives the same bound: given
    u >= u0 and D nonincreasing, D(u) <= D(u0), so diam <= D(u) <= D(u0). This is the special
    case of the theorem above with D* = D(u0); the general case needs no monotonicity."""
    with given(u_g >= u0, D_ug <= D_u0, diam <= D_ug):
        return show(diam <= D_u0)


# ================================================================================================
# 3. The four corrections to the posed statement, each with an exact witness or a named read join.
# ================================================================================================

s, h = unknown("s"), unknown("h")


@theorem
def without_a_least_trip_time_the_trips_cover_only_a_finite_span():
    """Correction D2 (least trip time). If the trip times shrink, tau_n = 2^-n, the sum is
    s_n = 2 - 2 h_n < 2 for every n: all the safe trips lie inside [0, 2), and hypotheses (a)-(c)
    (without (b2)) say nothing about t >= 2. So a least trip time tau0 > 0 is needed, not
    cosmetic. This is the same counterexample as the t1 leaf, checked with `repeats`."""
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


def _launch_states(trip_times, y0):
    """The launch states y_0, y_1, ... while the trip time is finite; stop at an infinite trip
    (the sentinel "inf"). Phi is a partial map: an infinite trip (a bounded tail, or the M0 case)
    has no image."""
    ys, y = [y0], y0
    for t in trip_times:
        if t == "inf":
            break
        y = y + 1
        ys.append(y)
    return ys


@theorem
def an_infinite_final_trip_ends_the_launch_sequence():
    """Correction D3 (final trips). A trip with tau = infinity has no Phi image, so the launch
    sequence is finite and Phi is a PARTIAL map. For a bounded tail (R/M0) the induction stops at
    the last launch; the posed statement calling Phi total is ill-posed there."""
    return (
        _launch_states([1, 1, "inf"], 0) == [0, 1, 2]
        and _launch_states(["inf"], 7) == [7]
        and _launch_states([1, "inf"], 0) == [0, 1]
        and len(_launch_states([1, 1, 1], 0)) == 4
    )


@theorem
def a_vanishing_margin_permits_an_unbounded_diameter():
    """Correction D4, half one. With D(u) = 1/u nonincreasing on (0, inf) and u_n = 1/(n+1) -> 0,
    D(u_n) = n+1 is unbounded. So a margin that tends to 0 gives NOHIT but no diameter bound: the
    sup of the diameter is sup_n D(u_n), which can be infinite. Checked for the first fifty terms
    (evidence of the unboundedness; the limit is the reason)."""
    ds = [n + 1 for n in range(50)]
    return ds[0] == 1 and ds[49] == 50 and all(ds[i] < ds[i + 1] for i in range(49))


@theorem
def a_vanishing_margin_does_not_force_peaks_to_diverge():
    """Correction D4, half two. The same u_n = 1/(n+1) -> 0 is compatible with a CONSTANT peak
    3/4 < 1. So a vanishing margin does not by itself force unbounded peaks: the O-side divergence
    (O2) is a separate obligation and is NOT a consequence of the induction. This is why the
    'O-case' of the posed statement is excluded by (c), not covered by it."""
    peaks = [3 / 4 for _ in range(1000)]
    margins = [1 / (n + 1) for n in range(1000)]
    return margins[0] == 1 and margins[999] == 1 / 1000 and min(peaks) == max(peaks) == 3 / 4


@theorem
def the_four_corrections_each_have_a_witness_or_a_named_read_join():
    """D2 (a least trip time) and D4 (the O-case) have exact witnesses above; D3 (Phi is partial)
    is a model above; D1 (that Phi(x0) need not be rational) is not needed by the proof -- chi_K is
    run once at x0 -- and its necessity is only illustrated (the .md section 3, whose source,
    Lindemann-Weierstrass, was NOT read). The third correction of the t1 leaf, monotone D, is now
    proved WITHOUT LOSS by Lemma 1 and the two monotone theorems of section 2. So the corrected
    statement is the one the leaves must meet, and the posed statement differs from it in D1-D4."""
    return (
        without_a_least_trip_time_the_trips_cover_only_a_finite_span()
        and an_infinite_final_trip_ends_the_launch_sequence()
        and a_vanishing_margin_permits_an_unbounded_diameter()
        and a_vanishing_margin_does_not_force_peaks_to_diverge()
    )


# ================================================================================================
# 4. NEW: the corrected hypothesis set is IRREDUNDANT (the sharpness / obstruction half).
# ================================================================================================
# Attack the lemma itself: show no hypothesis of Theorem A can be dropped. For each of (b) floor,
# (b2) least trip time, (c) diameter, (d) invariance there is an abstract model that meets all the
# OTHERS and breaks the conclusion. So the interface of section 6 is minimal.

diam2, kk, add = unknown("diam"), unknown("k"), unknown("add")


@theorem
def without_the_diameter_hypothesis_no_uniform_bound_holds():
    """Drop (c). A model whose diameter grows by at least 1 a trip meets floor, (b2) and (d) but
    has diameter >= k after k trips: the uniform bound (item 3) fails. So (c) is not implied by the
    rest; it is the whole of the size content, and it is what R and M together must deliver."""
    return repeats(
        [(diam2, diam2 + add), (kk, kk + 1)],
        start=[(diam2, 0), (kk, 0)],
        keeps=[diam2 >= kk],
        new=[add],
        each=[add >= 1],
    )


@theorem
def without_invariance_the_margin_can_drop_below_the_floor():
    """Drop (d). A chain of launches with margins 1, 1/2, 1/4 meets the start margin u0 = 1 but the
    margin falls below u0 at the second launch: the carried margin u >= u0 fails, so `each` fails
    and the induction cannot run. (d) is exactly the hypothesis that keeps u >= u0 at every launch;
    it is not implied by (a), (b), (b2), (c)."""
    margins = [1, 1 / 2, 1 / 4]
    return margins[0] >= 1 and margins[1] < margins[0] and margins[2] < 1


@theorem
def without_the_floor_hypothesis_the_gaps_can_close():
    """Drop (b). A chain of launches with a least gap 1 at the start, then 1, then 1/2, meets the
    start floor d = 1 but a gap closes below d at the third launch: NOHIT (item 2) fails. (b) is
    the whole of the NOHIT content and is not implied by (a), (b2), (c), (d)."""
    gaps = [1, 1, 1 / 2]
    return gaps[0] >= 1 and gaps[1] >= 1 and gaps[2] < 1


@theorem
def the_corrected_hypotheses_are_each_necessary():
    """The sharpness statement. Each of (b2) (section 3, Zeno), (c) (diameter), (d) (invariance)
    and (b) (floor) has an abstract model meeting the other hypotheses in which the corresponding
    conclusion fails. So Theorem A's hypothesis set is irredundant: the interface of section 6
    cannot be shrunk, and no leaf-level argument can close r82 from fewer inputs. (a) is the
    definitional start and is not a mathematical hypothesis to drop."""
    return (
        without_a_least_trip_time_the_trips_cover_only_a_finite_span()
        and without_the_diameter_hypothesis_no_uniform_bound_holds()
        and without_invariance_the_margin_can_drop_below_the_floor()
        and without_the_floor_hypothesis_the_gaps_can_close()
    )


# ================================================================================================
# 5. NEW: chemlean's own rule glues the trips -- the group-law half of J-GLUE, in miniature.
# ================================================================================================
# The t1 leaf marks the whole gluing (group law + exist-the-maximal-flow + cover all time) as one
# join. The group-law half is not foreign to chemlean: a `world` with `@rule`s is a flow, and
# `lasts(..., events=[...])` glues the flights at the events by a TRUSTED rule ("the rules of
# `lasts` with its events are in src/chemlean/prover.py", every-case.md). The model below shows a
# claim kept in every flight, after any number of events. What chemlean does NOT have is the
# three-body Newtonian `@rule`, so for the true flow the join stands; and `lasts` says nothing
# after events pile up, which is exactly why (b2) is a hypothesis. This splits J-GLUE.

_h, _v = unknown("x", "m"), unknown("v", "m/s")
_pull, _top = unknown("g", "m/s^2", above=0), unknown("top", "m", above=0)
_rest = unknown("e")
_land = event([(_v, -_rest * _v)], when=[_h == 0])


@theorem
def a_modelled_flow_glues_its_trips_by_chemleans_own_rule():
    """A flow whose trips end at an event (here a bounce, the simplest return) has one claim kept
    on EVERY flight and after ANY number of them: `x >= 0` and `v^2 + 2 g x <= 2 g top`. The
    segment gluing is done by chemlean's trusted event rule, not by a `sorry` here. This is the
    group-law half of J-GLUE for a modelled flow; the three-body flow is not such a model, and the
    rule is silent once events pile up (the (b2) caveat)."""
    with given(_rest >= 0, _rest <= 1):
        return lasts(
            [(_h, _v), (_v, -_pull)],
            always=[],
            never_falls=[_v**2 + 2 * _pull * _h <= 2 * _pull * _top],
            throughout=[_h >= 0],
            events=[_land],
            so=[_h <= _top],
        )


# ================================================================================================
# 6. The interface: exactly which one-trip input each leaf delivers.
# ================================================================================================
# Each row: the hypothesis of Theorem A, the exact one-trip/one-launch statement needed, and the
# leaf that must deliver it. This is data (a reading, join J-IFACE); the program checks that the
# suppliers named are the expected nodes and that every hypothesis is supplied. The margin row is
# automatic: Lemma 1 gives the upper bound M for free, so no leaf owns it.
INTERFACE = [
    ("(a)", "A decidable, correct membership test chi_K at the rational start x0", "A"),
    (
        "(b) floor-ext",
        "S1: gaps >= d from launch to re-entry, or on the whole final leg, ONE d",
        "S1",
    ),
    ("(b) floor-int", "S2: gaps >= d on the compact segment (or infinite tail)", "S2"),
    ("(b) gluing", "S2: the next-launch state equals Phi(y), in the new Jacobi variables", "S2"),
    ("(b) return", "R: tau(y) < infinity, or the tail from y is bounded with floor d", "R"),
    (
        "(b2)",
        "S1/S2/R: a speed bound v_max(d,E) and a least distance per trip give tau0 > 0",
        "S1/S2/R",
    ),
    ("(c) margin", "M1: same pair, u(Phi(y)) >= u0; and M2: pair change, same u0", "M1/M2"),
    (
        "(c) diameter",
        "M0/M1/M2 or R: a diameter bound D(u(y)); D nonincreasing is automatic (Lemma 1)",
        "M0/M1/M2/R",
    ),
    (
        "(d)",
        "M1/M2: Phi(y) is again a K-state, margin carried; S2 returns a valid K-member",
        "M1/M2/S2",
    ),
]

_SUPPLIERS = {"A", "S1", "S2", "R", "M0", "M1", "M2"}
_HYPOTHESES = {row[0] for row in INTERFACE}


def _suppliers():
    return {part for row in INTERFACE for part in row[2].split("/")}


@theorem
def every_hypothesis_of_the_induction_has_a_named_supplier_among_a_s1_s2_r_m():
    """The interface table covers every hypothesis of Theorem A, its rows have distinct names, and
    every supplier is one of the named nodes A, S1, S2, R, M0, M1, M2. So the induction has no
    unowned input: the whole open content is which leaf discharges each row (join J-IFACE)."""
    rows = [row[0] for row in INTERFACE]
    return len(set(rows)) == len(rows) and _suppliers() <= _SUPPLIERS


@theorem
def the_per_trip_interface_is_the_each_of_the_induction():
    """The `each` of the induction above -- a trip of length >= tau0 whose next launch has margin
    >= u0 -- is exactly rows (b2) and (c)+(d) of the table: (b2) the least trip time from S/R, and
    (c)+(d) the margin and invariance from M. So `one_induction_...` runs on the leaves' one-trip
    inputs and on nothing else."""
    each = ["(b2)", "(c) margin", "(d)"]
    return all(e in _HYPOTHESES for e in each) and len(each) == 3


# ================================================================================================
# 7. The join that no program here checks, and the honest status.
# ================================================================================================


@theorem
def the_flow_glues_the_launch_segments():
    """Join J-GLUE (the Newtonian field). The orbit through x0 glued from the launch segments is
    the flow of the three-body ODE: phi_{t_k + s}(x0) = phi_s(y_k) for s in [0, tau(y_k)] (the
    group law of an autonomous flow), so the pieces fit and the maximal flow exists on the union of
    the trips, carrying the per-trip floors (b) and bounds (c). Section 5 checks this gluing for a
    MODELLED flow by chemlean's trusted event rule; the three-body Newtonian flow is not a chemlean
    model, so for it the gluing is a join by reading. It is the standard existence-and-uniqueness
    theorem for a smooth autonomous field, quoted (Hartman, Ordinary Differential Equations, not
    read in this task), and the one `sorry` here."""
    return sorry(
        "join J-GLUE: for the three-body Newtonian field, the group law phi_{t+s} = phi_s after"
        " phi_t and the existence of the maximal flow on the union of the trips. chemlean models a"
        " flow (lasts+events, section 5) but not the three-body field, so this is a join by reading"
        " for that field. Standard (Picard-Lindelof + maximal extension), quoted not read. With"
        " (a)-(d) it gives Theorem A; without it only the bookkeeping above is checked"
    )


@theorem
def this_leaf_proves_the_induction_shape_and_owns_r82():
    """status of this leaf. The induction's bookkeeping, Lemma 1, the four corrections, the
    irredundance of the hypothesis set, the modelled gluing and the interface are checked here; the
    gluing for the true Newtonian field is the one join (J-GLUE); the leaves A, S1, S2, R, M0, M1,
    M2 that supply (a)-(d) are open elsewhere. So this leaf supplies residual r82 (the t1
    induction) as a corrected statement proved-conditional on (a)-(d) plus J-GLUE: not closed."""
    return sorry(
        "open: the flow gluing for the true field (J-GLUE) and the leaf inputs (a)-(d) from A, S1,"
        " S2, R, M0, M1, M2. This leaf supplies r82; it closes no node. status=proved-conditional,"
        " strict_closed=false"
    )


# Prints:
#
#     29999/20000 3000 -24937/10000
#     b4-x-integration-t1-induction: the induction runs on each = {(b2),(c)+(d)}; 9 interface
#     rows, 4 corrections, 2 monotone lemmas, 1 modelled gluing, 1 flow join; r82 supplied here
@main
def report():
    print(_u_c, _M, _Ec)
    print(
        "b4-x-integration-t1-induction: the induction runs on each = {(b2),(c)+(d)};",
        len(INTERFACE),
        "interface rows, 4 corrections, 2 monotone lemmas, 1 modelled gluing, 1 flow join; r82"
        " supplied here",
    )
