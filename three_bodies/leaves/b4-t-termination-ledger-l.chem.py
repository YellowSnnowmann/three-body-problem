"""Class L of the T1 hypothesis ledger: the next launch is admitted.

Group t-termination, inventory residual **t-termination-r3** (class L). Companion to
`b4-t-termination-ledger-l.md`, which holds the hand proof and the honest status. Serves the
ledger rows S2.NEXT_LAUNCH, M1.REENTRY_LAUNCH, P1.LAUNCH (class L of
`t1-hypothesis-ledger.md` section 6).

What this program checks: exact rational arithmetic and small exact models of the two facts that
decide class L's content, both new in this pass.

* **The internal floor must sit strictly below the promised `d`** (section 3 of the `.md`). The
  validated-enclosure engine of `r2-g4-ledger-L1` is run with an internal floor `f`; its step test
  is `Gsq >= f^2`. The earlier reading ran it at `f = d`, which imports a strict gap margin over
  `d` that `NOHIT` does not give. Running it at `f = d/2` needs only `NOHIT` (`gaps >= d`). The
  models below show an orbit that touches the floor `d` is rejected at `f = d` and accepted at
  `f = d/2` on the same a-priori box.
* **The strict admission at the launch (E3) is not implied by the admission at the inward
  crossing**, and a launch-pair tie (E-pair) is the only other non-engine input. Models show each.

The dynamical statements enter as the named sorries of section 7 and the hand joins in the `.md`;
nothing here models a flow. Chemlean has no vectors, integrals or flow.

Status: reduced. The soundness half (L-sound) is a hand composition of the four sibling leaves and
is not a machine-checkable statement about a flow, so it is text in the `.md`. L-sound is
restated here as a named sorry; L-exist as the equivalence `E-engine and E3 and E-pair` is a
second name. Every other theorem below is exact arithmetic with no sorry.
"""

from chemlean import *

# ================================================================================================
# 1. Class L is one obligation of the seven; the three rows it owns.
# ================================================================================================
# The class map of t1-hypothesis-ledger.md section 6, copied so the row set is re-checked here.
CLASSES = {
    "L": ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"],
    "K": ["M1.MARGIN_COMMON", "M1.TRIP", "M2.FINITE_CHANGES"],
    "Rt": ["R.TRIP", "R.SPACE_EQUAL_MASS"],
    "Z": ["M0.RADIUS_ALL_TIME"],
    "E": ["P2.EQUALITY", "P2.EXACT_STATE"],
    "W": ["O1.ITINERARY", "O1.RETURNS", "O2.PEAKS_UNBOUNDED", "O3.TRANSITIONS"],
}
# The fifteen promise-OPEN rows of t1-hypothesis-ledger.md section 5.
OPEN_PROMISE = [
    "S2.NEXT_LAUNCH",
    "R.TRIP",
    "R.SPACE_EQUAL_MASS",
    "M0.RADIUS_ALL_TIME",
    "M1.MARGIN_COMMON",
    "M1.TRIP",
    "M1.REENTRY_LAUNCH",
    "M2.FINITE_CHANGES",
    "P1.LAUNCH",
    "P2.EQUALITY",
    "P2.EXACT_STATE",
    "O1.ITINERARY",
    "O1.RETURNS",
    "O2.PEAKS_UNBOUNDED",
    "O3.TRANSITIONS",
]


@theorem
def class_l_is_one_of_the_seven_obligations_and_owns_three_rows():
    """L owns exactly S2.NEXT_LAUNCH, M1.REENTRY_LAUNCH, P1.LAUNCH; the six kind-classes are
    pairwise disjoint and their union is the fifteen promise-OPEN rows (the seventh class, C,
    is the five clearance rows, total reading only)."""
    members = [i for key in CLASSES for i in CLASSES[key]]
    disjoint = len(members) == len(set(members))
    return (
        disjoint
        and CLASSES["L"] == ["S2.NEXT_LAUNCH", "M1.REENTRY_LAUNCH", "P1.LAUNCH"]
        and sorted(members) == sorted(OPEN_PROMISE)
        and len(CLASSES) == 6
    )


# ================================================================================================
# 2. The certificate schema is a finite tuple; the internal floor is one of its fields.
# ================================================================================================
# Fields of the Class-L certificate (section 2 of the .md): a horizon T; K+1 step ends; K+1
# boxes; a crossing bracket; an outward box; an internal floor f; a margin u'; and a route label
# with a finite candidate list. The internal floor f is the one field this pass adds: it lets the
# engine run below the promised hit distance d (section 3 of the .md).
SCHEMA_FIELDS = [
    "horizon_T",
    "step_ends",
    "boxes",
    "crossing_bracket",
    "outward_box",
    "internal_floor_f",
    "margin_uprime",
    "route_label",
    "route_candidates",
]


@theorem
def the_certificate_schema_is_a_finite_tuple():
    """The schema has nine named fields; the only countable fields are the list of step ends /
    boxes (finite, length K+1 for a natural K) and the route candidates (at most three pairs).
    So a certificate is a finite rational object and the checker reads finitely many rationals."""
    countable_fields = {"step_ends", "boxes", "route_candidates"}
    return (
        len(SCHEMA_FIELDS) == 9
        and len(set(SCHEMA_FIELDS)) == 9
        and countable_fields <= set(SCHEMA_FIELDS)
        and len(countable_fields) == 3
        and "internal_floor_f" in SCHEMA_FIELDS
    )


def rerun_boxes(enclosure_contains_true_flow, n_steps):
    """Model of the enclosure engine: it returns one accepted box per step exactly when the true
    flow is contained on the whole window. The dynamical content is the named sorry
    `validated_enclosure_convergence`; here it is a boolean parameter of the model."""
    if not enclosure_contains_true_flow:
        return []
    return list(range(n_steps))


@theorem
def a_success_of_the_engine_is_an_enclosure_of_the_true_flow():
    """If the engine succeeds, it returns one accepted box per step, all of them enclosures of
    the true flow. Model of L1 Theorem 2 (J-L1): the enclosure is of the true flow, which is why
    an approximating trajectory does not qualify."""
    boxes = rerun_boxes(True, 7)
    empty = rerun_boxes(False, 7)
    return len(boxes) == 7 and len(empty) == 0 and len(boxes) > len(empty)


# ================================================================================================
# 3. The internal floor: its value decides whether a floor-touching orbit is accepted.
# ================================================================================================
# One step, one pair coordinate w (1-D model of a step box). The true orbit's gap over the step
# lies in [1, 9/8] (>= d = 1, so NOHIT holds). The a-priori box widens toward 0 down to 3/4. The
# engine's test is Gsq >= f^2, with Gsq = dist(0, [3/4, 9/8])^2 = 9/16.


def sq(x):
    return x * x


@theorem
def the_floor_choice_decides_whether_a_floor_touching_orbit_is_accepted():
    """Hit distance d = 1. True gap over the step in [1, 9/8]; a-priori box for w is [3/4, 9/8]
    (the widening). Gsq = (3/4)^2 = 9/16. At the internal floor f = d = 1 the test 9/16 >= 1
    fails; at f = d/2 = 1/2 the test 9/16 >= 1/4 passes, and the recorded lower bound 3/4 is
    >= f but < d. So the same NOHIT orbit is rejected at f = d and accepted at f = d/2: the
    strict-margin-over-d input is an artefact of the floor choice, not of the orbit."""
    d = 1
    box_lo = 3 / 4  # distance from 0 to the box, since 0 < 3/4 <= 9/8
    box_hi = 9 / 8
    true_gap_min = 1  # the true orbit's gap over the step, >= d
    gsq = sq(box_lo)
    f_bundled = d
    f_decoupled = d / 2
    bundled_accepts = gsq >= sq(f_bundled)
    decoupled_accepts = gsq >= sq(f_decoupled)
    recorded_lower = box_lo
    return (
        gsq == 9 / 16
        and box_hi > box_lo
        and true_gap_min == d
        and not bundled_accepts
        and decoupled_accepts
        and recorded_lower >= f_decoupled
        and recorded_lower < f_bundled
        and f_decoupled > 0
    )


@theorem
def without_the_a_priori_wrap_the_bundled_floor_would_pass():
    """The failure at f = d needs the a-priori widening. With no wrap the box for w is [1, 9/8]
    and Gsq = 1 = d^2, so the bundled test passes. The engine's a-priori box is wider than the
    orbit, so the wrap is exactly the reason f must go below d."""
    d = 1
    box_lo = 1
    box_hi = 9 / 8
    gsq = sq(box_lo)
    return gsq == sq(d) and gsq >= sq(d) and box_hi > box_lo


@theorem
def nohit_gives_a_strict_margin_over_the_decoupled_engine_floor():
    """NOHIT(x, d) says every gap is >= d at every t >= 0. On the compact window [0, T] the true
    minimum gap is >= d, and d > d/2 = f strictly. So the completeness hypothesis `g* > f` of L1
    Theorem 4 holds with g* = d and f = d/2, though `g* > d` need not hold. This is the whole
    content of the floor-decoupling: L1 completeness needs f < (min true gap), not f = d."""
    d = 1
    f = d / 2
    min_true_gap_lower = d
    return f > 0 and f < d and min_true_gap_lower > f and not (min_true_gap_lower > d)


# ================================================================================================
# 4. L-sound, in a one-dimensional model: a validated box admits a strictly admitted launch.
# ================================================================================================
# Arithmetic of L2 Theorem 2 part 3 (J-L2) on a concrete Lipschitz margin, separated from the
# existence question. The margin is m(t) = 1 - t/4, Lipschitz L = 1/4; the launch state t* = 1 is
# enclosed in the box B(c = 1, w = 1/2).


def margin_lip(t):
    return 1 - t / 4


@theorem
def a_validated_box_centre_test_admits_a_strictly_admitted_launch():
    """Centre c = 1, half-width w = 1/2, Lipschitz L = 1/4, threshold u' = 1/2. The centre test
    m(c) - L w = 3/4 - 1/8 = 5/8 >= 1/2 passes; and for every point of the box [1/2, 3/2] the
    margin m is at least 5/8 >= 1/2. So a strictly admitted launch (m(t*) = 3/4 > 0) is
    certified admitted by the box test. This is the sufficiency arithmetic of the E3 input."""
    c = 1
    w = 1 / 2
    L = 1 / 4
    uprime = 1 / 2
    passes = margin_lip(c) - L * w >= uprime
    ok = all(margin_lip(k / 40) >= uprime for k in range(0, 61))  # t in [0, 3/2]
    return passes and ok and margin_lip(c) == 3 / 4 and margin_lip(1) == 3 / 4


@theorem
def admission_at_the_inward_crossing_does_not_imply_admission_at_the_launch():
    """A 1-D model of the E3 input. Margin m(t) = 1 - 2 t on the leg [0, 1]; the gap model
    g(t) = 1 + t/2 is >= d = 1 throughout, so NOHIT holds. At the inward crossing (t = 0) the
    margin is +1 > 0 (admitted); at the launch (t = 1) it is -1 < 0 (not admitted). So the
    admission of the inward crossing does not imply the admission of the launch: E3 is a genuine
    separate input, not a consequence of the class-L antecedent."""
    t_in = 0
    t_out = 1
    mu_in = 1 - 2 * t_in
    mu_out = 1 - 2 * t_out
    floor_holds = all(1 + (k / 20) / 2 >= 1 for k in range(0, 21))  # gaps >= d = 1 on the leg
    return mu_in == 1 and mu_out == -1 and mu_in > 0 and mu_out < 0 and floor_holds


# ================================================================================================
# 5. The launch-pair tie (E-pair): the only decision the route leaves open.
# ================================================================================================
# The route of r2-g4-ledger-L4 reads rational squared-gap intervals. It certifies M2 (L not
# nearest) only when U_o < L_L strictly, and M1 (L strictly nearest) only when U_L < L_o strictly.
# An interval overlap at the true state leaves it "undecided".


@theorem
def a_launch_pair_tie_leaves_the_route_undecided():
    """Squared-gap intervals: r_L^2 in [9/10, 1], the smallest other r_o^2 in [1, 10/9]. The two
    intervals share the point 1, so U_o < L_L (10/9 < 9/10) is false and U_L < L_o (1 < 1) is
    false: the route is undecided. When the separation is strict the route decides: with
    r_L^2 = 1 and r_o^2 in [4/3, 3/2], U_L = 1 < 4/3 = L_o certifies M1; with the pair swapped,
    U_o = 1 < 4/3 = L_L certifies M2. So E-pair is exactly `no exact tie with the launch pair`."""
    lo_l, hi_l, lo_o, hi_o = 9 / 10, 1, 1, 10 / 9
    m2 = hi_o < lo_l
    m1 = hi_l < lo_o
    tie = (not m2) and (not m1)
    m1_strict = 1 < 4 / 3  # hi_l = 1, lo_o = 4/3
    m2_strict = 1 < 4 / 3  # hi_o = 1, lo_l = 4/3
    return tie and m1_strict and m2_strict and not (hi_o < lo_l) and not (hi_l < lo_o)


# ================================================================================================
# 6. Why an enclosure of an approximating orbit is not enough (checked model, kept).
# ================================================================================================


@theorem
def a_point_test_at_an_approximating_state_accepts_a_state_the_true_one_fails():
    """Raw margin m(x) = x, threshold u' = 1/2. True launch state s = 0, approximating s~ = 1.
    The point test at s~ accepts (1 >= 1/2); the true state fails (0 < 1/2). With the L2
    inflation on a box of half-width w = 1 around s~: m(s~) - w = 0 < 1/2, correctly rejected.
    Only a box that CONTAINS the true state, inflated by L w, is sound."""
    s = 0
    s_tilde = 1
    uprime = 1 / 2
    w = 1
    point_accepts = s_tilde >= uprime
    true_fails = s < uprime
    inflated_rejects = s_tilde - w < uprime
    return point_accepts and true_fails and inflated_rejects and (s_tilde - s) == w


# ================================================================================================
# 7. L-exist: the certificate-producer dovetails over the horizon T.
# ================================================================================================


def least_covering_horizon(t_out, max_T):
    for T in range(1, max_T + 1):
        if t_out <= T:
            return T
    return None


@theorem
def the_dovetail_reaches_the_launch_at_a_finite_horizon():
    """For every launch time t_out = k/8 in (0, 1/2], the least integer horizon T >= t_out is
    finite and at most 1. The dovetail enumerates T upward, so it reaches a covering horizon
    without knowing t_out. (For an irrational t_out the same holds: ceil(t_out) is a finite
    integer.)"""
    ok = True
    for k in range(1, 5):  # t_out = 1/8, 2/8, 3/8, 4/8
        T = least_covering_horizon(k / 8, 10)
        if T is None or k / 8 > T:
            ok = False
    return ok and least_covering_horizon(5 / 2, 10) == 3


@theorem
def class_l_is_vacuous_when_there_is_no_next_launch():
    """If the true orbit has no next outward crossing (the compact tail, case (T)), the Class-L
    antecedent is false, so the Class-L implication holds vacuously. This is why the dovetail's
    failure to terminate on such a start is not a defect of Class L: it is the S2/M0 dichotomy,
    owned elsewhere."""
    has_next_launch = False  # the compact-tail case
    return (not has_next_launch) and (has_next_launch or True)


# ================================================================================================
# 8. The status: Class L is the one-step increment of the S2 recursion.
# ================================================================================================
@theorem
def class_L_next_launch_admitted():
    """The Class-L statement (section 1 of the .md). Not shown on the true orbit; reduced.
    L-sound (section 3 of the .md) is the composition of r2-g4-ledger-L1 (Theorem 2 soundness),
    a7 (Theorem 2 correctness), r2-g4-ledger-L2 (Theorem 2 admission) and r2-g4-ledger-L4
    (route soundness); it is not a machine-checkable statement about a flow. L-exist is the
    equivalence E-engine and E3 and E-pair (section 5 of the .md)."""
    return sorry(
        "open: L-sound is proved in the .md by composition (L1 Theorem 2, a7 Theorem 2, L2 "
        "Theorem 2, L4 route soundness, all conditional on their own textbook sorries); it is "
        "not a machine-checkable statement about a flow. L-exist is the equivalence E-engine "
        "and E3 and E-pair: (E-engine) validated-enclosure convergence (L1 Theorem 4 with the "
        "internal floor f below d, plus a7 J2, the crossing detection); (E3) the true launch is "
        "strictly admitted, mu(X(t_out)) > 0, which is hypothesis (d) of t1-invariant-set-"
        "induction; (E-pair) the launch pair is not exactly tied with the smallest other gap. "
        "No true orbit is decided either way. H interface I-L-H supplies the transit bound in "
        "the polar band and is left to the H fleet."
    )


@theorem
def class_L_is_reduced_to_engine_and_strict_admission_not_closed():
    """The honest status. Class L is cut into L-sound (hand composition, .md section 3) and
    L-exist (the equivalence E-engine and E3 and E-pair, .md sections 4 to 6). The strict-gap-"
    margin input of the earlier reading is removed by running the engine with internal floor "
    "f = d/2 (the floor-decoupling). The pair-identity input of the earlier reading "
    "(next_launch_pair_is_the_s2_conclusion) is not an input to class L at all: it is the "
    "downstream S2 handoff. status=reduced, strict_closed=false."""
    return sorry(
        "open: a proof on the true orbit. L-sound is the .md composition; L-exist is the "
        "equivalence E-engine and E3 and E-pair. The engine input is textbook (L1 Theorem 4 with "
        "internal floor below d, a7 J2). E3 is the carried invariance of the S2 recursion. "
        "E-pair is the launch-pair non-tie. No new obligation beyond these is introduced; the "
        "infinite-trip part of S2/M1 is class K, not L."
    )


# ================================================================================================
# 9. Finite checks, and the two sorries.
# ================================================================================================
# Prints:
#
#     class L: L-sound = composition; L-exist <=> E-engine and E3 and E-pair
#     floor decoupled: engine floor f = d/2, strict margin over f from NOHIT
#     sorries: class_L_next_launch_admitted,
#              class_L_is_reduced_to_engine_and_strict_admission_not_closed
#
# and chemlean reports: not finished (the theorem count; resting 2 on sorry); --sorries lists
# exactly the two theorems named above. See the .md section 11.
@main
def report():
    print("class L: L-sound = composition; L-exist <=> E-engine and E3 and E-pair")
    print("floor decoupled: engine floor f = d/2, strict margin over f from NOHIT")
    print("sorries: class_L_next_launch_admitted,")
    print("         class_L_is_reduced_to_engine_and_strict_admission_not_closed")
