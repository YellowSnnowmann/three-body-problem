"""S+ for the three composites: the soundness side is the witness format, not the seven classes.

Group **t-termination**, inventory residual **t-termination-r2** ("soundness S+; the task's S(V) is
not enough"). Companion proof and honest status: `b4-t-termination-soundness-ledger.md`, written
beside this file. This program **supersedes** the finite kernel of the earlier
`b4-t-termination-soundness-ledger.chem.py`, which reduced `S+(V)` to the conjunction of the seven
true-orbit classes `L, K, Rt, Z, E, W, C` and stopped. The correction proved here:

* `S+(V)` is a **soundness** statement. For a composite `V` it decomposes as `sigma(V)` (every
  component's *acceptance* implies its *claimed property* on `x`: format soundness) together with
  `alpha(V)` (the claimed properties jointly imply `x in X` and its kind). `sigma` is a property of
  the verifier's code; the seven classes are properties of the *true orbit of x*. They are not the
  same object, and neither implies the other (checked).
* Completeness (`EX`: every good start has an accepted witness) is **independent** of `S+`: the
  reject-all verifier has `S+` and not `EX`; the accept-everything verifier has `EX` and not `S+`.
  So the seven classes, which are existence, are **not** the residual of `S+`; they are T3's.
* The lemma's premise "`S+` needs all of `S, R, M` sound plus clearance" is **false**: `S+` needs a
  *sound certification of the conclusion*, not every component sound. A composite with a redundant
  unsound support component still satisfies `S+` (checked).
* The single genuine format obstruction is the **osculating floor** `S1.TRUE_ORBIT`: a floor
  certificate for the osculating ellipse accepts a confined-but-hitting start, so `C` and `S+`
  **fail**. With a validated-enclosure format `sigma` holds and `S+` follows.

chemlean has no vectors, no sets of reals and no flow, so the dynamics enter only as an abstract
finite **state model** of exact starts (kinds, promise, hitting, escape) and as `given`/`sorry`
hypotheses; every `show` is a proven implication over that model, not a proof of the dynamics.

Joins no program checks (they are listed with sources in the .md): the state model is an
abstraction of exact starts, not a flow; the 40-row ledger statuses are a reading of LEAF_B.md and
the sibling leaves (`t1-hypothesis-ledger`); `NOHIT(x, d)` is `r12, r13, r23 >= d` for every
`t >= 0` (the_end_state.chem.py line 11, negative_energy_tree.chem.py line 9, read); that the
witness formats of `t2-finite-checkability-of-witnesses` are sound, and that each component's
acceptance is a check of such a format, is read from `t2` (its three textbook sorries are its own);
the assembly "the conclusion-asserting property gives the kind" is section 6 below.
"""

from chemlean import *

# ================================================================================================
# 0. Helpers.
# ================================================================================================


def _subsets(items):
    """Every subset of a finite iterable, as a tuple of frozensets."""
    items = tuple(items)
    return tuple(
        frozenset(items[i] for i in range(len(items)) if (mask >> i) & 1)
        for mask in range(2 ** len(items))
    )


def _accept(*sets):
    """The set of states a composite accepts: the intersection of its components' accept sets."""
    out = None
    for s in sets:
        out = s if out is None else (out & s)
    return frozenset() if out is None else out


# ================================================================================================
# 1. The state model of exact starts.
# ================================================================================================
# A start is modelled by one of six states, each an exact start class. KIND_OF records the kind of a
# start of X; a state not in KIND_OF is outside X (a hit, a positive-speed escape, or energy >= 0).
# "B0 a promise start of kind B" means E < 0, NOHIT(x, d) for all t, no positive-speed escape, and
# limsup of the size finite. "H1 is E < 0 and **confined** (bounded) yet it HITS": it is outside X
# only through NOHIT, so a confinement certificate accepts it and a true-flow floor rejects it.
STATES = ("B0", "P0", "O0", "H1", "E0", "Z0")
KIND_OF = {"B0": "B", "P0": "P", "O0": "O"}
X_SET = frozenset(s for s in STATES if s in KIND_OF)
HITS = frozenset({"H1"})
ESCAPES = frozenset({"E0"})


def _good(k):
    """The starts of X whose kind is k. This is the conclusion set of S+(V_k)."""
    return frozenset(s for s in STATES if KIND_OF.get(s) == k)


GOOD = {"B": _good("B"), "P": _good("P"), "O": _good("O")}


@theorem
def the_state_model_separates_the_promise_the_hit_the_escape_and_positive_energy():
    """The six states cover the cases S+ quantifies over: three promise starts (one of each kind),
    a confined start that hits (outside X through NOHIT only), a positive-speed escape, and an
    energy >= 0 start. The promise set is the three and the good set of each kind is its start."""
    return (
        len(STATES) == len(set(STATES)) == 6
        and frozenset({"B0", "P0", "O0"}) == X_SET
        and frozenset({"H1"}) == HITS
        and frozenset({"E0"}) == ESCAPES
        and frozenset() == (X_SET & HITS)
        and frozenset() == (X_SET & ESCAPES)
        and GOOD["B"] == frozenset({"B0"})
        and GOOD["P"] == frozenset({"P0"})
        and GOOD["O"] == frozenset({"O0"})
    )


# ================================================================================================
# 2. The statement and its two halves. S+(V_k): every accepted pair has x in X of kind k.
# ================================================================================================
# A composite V for the answer k is given by its components. Component i has an accept set A_i (a
# subset of STATES: the starts on which it accepts some witness) and a claimed property Q_i (a
# subset of STATES: the starts whose true orbit has the property that the component asserts). Then
#   sigma(V) = all_i A_i <= Q_i        format soundness: acceptance implies the claimed property;
#   alpha(V) = (intersection of the Q_i) <= GOOD[k]   the assembly;
#   S+(V_k)   = (intersection of the A_i) <= GOOD[k].
# These are three different objects: sigma speaks of the verifier, alpha and S+ of the starts.


@theorem
def the_soundness_decomposes_into_format_soundness_and_the_assembly():
    """sigma and alpha imply S+, on a four-state universe and two components, for the kinds B and P.
    (intersection A_i) <= (intersection Q_i) because every A_i <= Q_i, and (intersection Q_i) <=
    GOOD[k] is alpha. Exhaustive over all accept sets and property sets: no counterexample."""
    u4 = ("B0", "P0", "H1", "Z0")
    good = {"B": frozenset({"B0"}), "P": frozenset({"P0"})}
    subs = _subsets(u4)
    for k in ("B", "P"):
        for a1 in subs:
            for q1 in subs:
                for a2 in subs:
                    for q2 in subs:
                        sigma = (a1 <= q1) and (a2 <= q2)
                        alpha = (q1 & q2) <= good[k]
                        s_plus = (a1 & a2) <= good[k]
                        if sigma and alpha and not s_plus:
                            return False
    return True


@theorem
def the_assembly_alone_does_not_give_soundness_the_previous_reductions_hypotheses():
    """The previous reduction consumed the classes as **true-orbit properties** and concluded S+.
    Those properties already pin the kind (alpha holds here: the two claimed properties intersect to
    {B0}), yet the verifier accepts H1 and P0 outside the kind, because a component's format accepts
    more than its property (sigma fails). So alpha alone does not give S+; the missing step is
    sigma. This is the earlier reduction's gap, made exact."""
    a1, q1 = frozenset({"B0", "H1"}), frozenset({"B0"})
    a2, q2 = frozenset({"B0", "H1", "P0"}), frozenset({"B0", "P0"})
    alpha = (q1 & q2) <= GOOD["B"]
    sigma = (a1 <= q1) and (a2 <= q2)
    s_plus = (a1 & a2) <= GOOD["B"]
    return alpha and (not sigma) and (not s_plus)


# ================================================================================================
# 3. Completeness (the seven classes) is independent of S+.
# ================================================================================================


def _completeness(a, k):
    """EX: every good start of kind k has an accepted witness (a witness exists)."""
    return GOOD[k] <= a


def _sound(a, k):
    """S+(V_k): every accepted start is in X of kind k."""
    return a <= GOOD[k]


@theorem
def soundness_and_completeness_are_independent_over_every_verifier():
    """For every one of the 64 accept sets and all three kinds, record the pair (S+, EX). All four
    combinations occur: a verifier may be sound without being complete and complete without being
    sound. So the seven classes, which are the existence half (the *completeness* of the method on
    X), are neither implied by nor imply S+, and they are not the residual of the lemma."""
    seen = set()
    for k in ("B", "P", "O"):
        for a in _subsets(STATES):
            seen.add((_sound(a, k), _completeness(a, k)))
    return seen == {(True, True), (True, False), (False, True), (False, False)}


@theorem
def the_reject_all_verifier_has_soundness_and_no_completeness():
    """V = accept nothing. S+(V) holds vacuously (no accepted pair), and EX fails (no good start has
    a witness). So S+ alone is satisfiable with no requirement on the flow, and completeness is a
    separate obligation: this is why the seven classes are T3, not T1."""
    v_none = frozenset()
    return all(_sound(v_none, k) for k in ("B", "P", "O")) and all(
        not _completeness(v_none, k) for k in ("B", "P", "O")
    )


@theorem
def the_accept_everything_verifier_has_completeness_and_no_soundness():
    """V = accept every state. EX holds for any kind (every good start has a witness: the empty
    one), and S+ fails for every kind, since it accepts P0, O0, H1, E0 and Z0. So the seven classes
    are met here while S+ fails: the classes cannot be the S+ residual."""
    v_all = frozenset(STATES)
    return all(_completeness(v_all, k) for k in ("B", "P", "O")) and all(
        not _sound(v_all, k) for k in ("B", "P", "O")
    )


# ================================================================================================
# 4. The lemma's premise "S+ needs all of S, R, M sound" is false.
# ================================================================================================


@theorem
def a_redundant_unsound_support_component_does_not_break_soundness():
    """V_STAY has a conclusion-asserting component (confinement -> kind B) and a floor component,
    both sound, and a support component (the L/K/Rt machinery: the next launch, the common margin,
    R at every crossing) that accepts **every** start, so it is unsound for its claimed property.
    The composite still satisfies S+_B: what it accepts is the intersection, {B0} <= {B0}. So S+
    does not need every component sound; a redundant unsound component is harmless for soundness
    (it costs only completeness, i.e. the step the support component is really for)."""
    a_conf, q_conf = frozenset({"B0", "H1"}), frozenset({"B0", "H1"})  # confinement (H1 confined)
    a_floor, q_floor = frozenset({"B0", "P0", "O0"}), frozenset({"B0", "P0", "O0"})  # NOHIT
    a_support, q_support = frozenset(STATES), frozenset({"B0"})  # L/K/Rt: accepts all, claims {B0}
    sigma = (a_conf <= q_conf) and (a_floor <= q_floor) and (a_support <= q_support)
    accepted = _accept(a_conf, a_floor, a_support)
    return (not sigma) and (accepted <= GOOD["B"]) and accepted == frozenset({"B0"})


@theorem
def an_unsound_conclusion_asserting_component_breaks_soundness():
    """The converse, and the direction that matters: if the component that asserts the *conclusion*
    (its property is exactly the kind) accepts a start outside the kind, S+ fails. Here the
    confinement component accepts H1, which is outside kind B, so the composite accepts H1 and S+
    fails. So the residual of S+ is exactly the format soundness of the conclusion-asserting (and
    floor) components."""
    a_conf, q_conf = frozenset({"B0", "H1"}), frozenset({"B0"})
    a_floor, q_floor = frozenset({"B0", "H1", "P0", "O0"}), frozenset({"B0", "P0", "O0"})
    alpha = (q_conf & q_floor) <= GOOD["B"]
    accepted = _accept(a_conf, a_floor)
    return alpha and (not (accepted <= GOOD["B"])) and ("H1" in accepted)


# ================================================================================================
# 5. The obstruction: the osculating floor format of S1. S+ for V_STAY as specified.
# ================================================================================================


@theorem
def the_osculating_floor_format_breaks_clearance_and_so_soundness():
    """The floor component (`S1.TRUE_ORBIT`, `t1` says "the S1 bounds are for the osculating
    ellipse, no bound to the true flow"). state H1 is E < 0 and confined yet it hits: its true gaps
    dip below d, so H1 is not NOHIT. An **osculating** bound is positive at H1, so a floor
    certificate read off the osculating ellipse accepts H1: A_floor = {B0,P0,O0,H1} is larger than
    the true property {B0,P0,O0}. The confinement component is sound and accepts H1 (it is
    confined). So V_STAY accepts H1, which hits: C (accept => NOHIT) fails, hence S+ fails. A
    **validated-enclosure** format instead has A_floor equal to the true property, so sigma holds
    and S+ follows (section 2). So S+ for V_STAY is a property of the format, and with the
    osculating format as specified it is FALSE."""
    q_floor = frozenset({"B0", "P0", "O0"})
    a_val = frozenset({"B0", "P0", "O0"})
    a_osc = frozenset({"B0", "P0", "O0", "H1"})
    a_conf = frozenset({"B0", "H1"})
    val_s_plus = _accept(a_conf, a_val) <= GOOD["B"]
    osc_s_plus = _accept(a_conf, a_osc) <= GOOD["B"]
    osc_unsound = not (a_osc <= q_floor)
    return (
        val_s_plus
        and (not osc_s_plus)
        and (a_val <= q_floor)
        and osc_unsound
        and ("H1" in _accept(a_conf, a_osc))
    )


# ================================================================================================
# 6. The assembly alpha: the kind comes from one conclusion-asserting property, not from support.
# ================================================================================================


@theorem
def the_assembly_of_each_composite_is_carried_by_its_conclusion_asserting_property_alone():
    """For each composite, the property its conclusion-asserting component checks already lies in
    the kind: confinement in B, returns-with-peaks in O, departure in P. If that one property lies
    in the kind, then the conjunction of it with any support properties still lies in the kind.
    Exhaustive: the support components `L, K, Rt` cannot add to the kind; they matter only for
    completeness. So alpha needs the asserting property, and sigma needs its format - never the
    support classes."""
    subs = _subsets(STATES)
    for k in ("B", "O", "P"):
        for q_assert in subs:
            for q_support in subs:
                if q_assert <= GOOD[k] and not ((q_assert & q_support) <= GOOD[k]):
                    return False
    return True


@theorem
def each_composites_kind_is_forced_by_one_asserting_property_among_the_feasible_fates():
    """A fate is read by the pair (limsup of the size finite?, liminf finite?). Since
    liminf <= limsup, (finite, infinite) is impossible, and the three feasible patterns are
    B = (finite, finite), O = (infinite, finite), P = (infinite, infinite). The asserting property
    of each composite holds exactly on its own pattern: confinement (limsup finite) is B;
    returning (liminf finite) and diverging peaks (limsup infinite) is O; departure (liminf
    infinite) is P."""
    patterns = [(True, True), (False, True), (False, False)]
    kind = {(True, True): "B", (False, True): "O", (False, False): "P"}
    confinement = {p: p[0] for p in patterns}
    departure = {p: (not p[1]) for p in patterns}
    swings = {p: ((not p[0]) and p[1]) for p in patterns}
    return (
        len(patterns) == 3
        and [kind[p] for p in patterns] == ["B", "O", "P"]
        and confinement[(True, True)]
        and (not confinement[(False, True)])
        and (not confinement[(False, False)])
        and swings[(False, True)]
        and (not swings[(True, True)])
        and (not swings[(False, False)])
        and departure[(False, False)]
        and (not departure[(True, True)])
        and (not departure[(False, True)])
    )


# ================================================================================================
# 7. The honest status: the residual of S+ is sigma (the format), which is t2; the classes are T3.
# ================================================================================================


@theorem
def the_residual_of_soundness_is_the_witness_format_not_the_seven_true_orbit_classes():
    """Shown here: the decomposition S+ <= sigma and alpha; sigma is a property of the verifier, the
    seven classes are properties of the true orbit; S+ and completeness are independent (all four
    pairs occur); a redundant unsound support component does not break S+; an unsound
    conclusion-asserting component or an osculating floor format does; the assembly is carried by
    the conclusion-asserting property alone. NOT shown: sigma for the repo's composites. sigma is
    supplied by the format-soundness theorems of `t2-finite-checkability-of-witnesses` (accepted
    Taylor chains enclose the true flow; barrier/certificate forms give all-time claims),
    conditional on t2's three textbook sorries, and on each component checking such a format (t2
    does not show this of the repo's integrator). So S+ for the three composites follows from sigma
    and the assembly, is FALSE for V_STAY with the osculating S1, and is proved-conditional - never
    reduced to the seven classes, which are T3."""
    return sorry(
        "open: sigma, that the repo's three composites implement sound formats. The seven "
        "true-orbit classes L,K,Rt,Z,E,W,C are completeness (T3), independent of S+ (checked). The "
        "single format obstruction is the osculating floor (S1.TRUE_ORBIT): with it S+(V_STAY) is "
        "FALSE; with the t2 validated enclosure it follows, conditional on t2's three textbook "
        "sorries (Taylor recurrence, Picard-Lindeloef, interval arithmetic) and on t2 J6. "
        "status=proved-conditional, strict_closed=false"
    )
