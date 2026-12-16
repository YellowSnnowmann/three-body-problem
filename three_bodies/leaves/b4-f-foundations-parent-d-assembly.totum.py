"""Leaf b4-f-foundations-parent-d-assembly: the parent D, its cover, and its three joins.

Residual ids f-foundations-r10 (the parent D sorry `what_is_left_is_open`), f-foundations-r50
(the invariants read join), f-foundations-r51 (the answer-set read join), f-foundations-r52
(the assembly hand joins). The hand proof is in the `.md`.

This supersedes the earlier pass, which read the assembly as an implication `(F1 and F2 and F3)
=> D` among independent Boolean letters and refuted it propositionally. That refutation is correct
about the letter schema and does not touch D's content. In the repository D = F u Q u T is a union
node (the dag writes D = (F or Q) and T): either way D *is* a truth function of F, Q, T. The union
identity is bookkeeping; it is a proof of D only because F, Q, T cover every start (the spine
`b4-x-integration-spine.totum.py` section 2, `b4-x-integration-assemble-top.totum.py` J3). D's
content is an *effective* cover plus the clearance C (assemble-top J3/J4). This file states the
cover, splits the domain by the energy sign (F decides the E = 0 class, Q the E < 0 classes), and
checks:

  1. The domain splits into the F leg {zero} and the Q leg {B, P, O}; the two cover it and are
     disjoint (section 1). The assigned clause `(F1 and F2 and F3) => D` fails in the content
     model, and its failure is the wholly undecided negative-energy leg Q -- not a missing T letter
     (T is folded into D's words "a finite calculation that tells").
  2. The corrected assembly `(F1 & F2 & F3) & Q => D` holds over every assignment; and the cover
     is load bearing: a class outside F_leg u Q_leg makes the content D fail even with F and Q
     (section 1).
  3. Join (ii): the output labels of `what_happens_to -> _search -> ask/_walk`, read from the code
     as a small control-flow graph, are the six the theorem lists (section 3).
  4. Join (iii): the case splits of `the_method_ends_by_logic`, re-checked over every truth
     assignment (section 4).
  5. Join (i): the circle's arithmetic, and -- new -- the *non-circularity* as a simultaneous
     induction on an abstract finite model of the two-claim dependency (section 2), with the
     precise obstruction named: the real join is a code read, not a totum rule (`joined` is
     linear, `lasts` assumes `throughout`).
  6. The open residuals, named: the parent D, F1's exact-sign decider, the F3 clearance, the Q and
     T branches, and the refuted sufficiency of a positive-speed escape for NOHIT (section 5).

Joins made by reading (no program checks them; named in the `.md`):
  J1. D = F u Q u T is a union node (a truth function of the node letters), and the union identity
      is bookkeeping: it proves D only because F, Q, T cover every start (spine J2, assemble-top
      J3). D's content -- an effective cover and the clearance C -- is open. The program checks the
      cover's arithmetic, not the reading.
  J2. The domain's fate classes: E = 0 is one class, E < 0 is the Chazy trichotomy B/P/O
      (`fact_what_is_left.totum.py`, `LEAF_B.md`). Read, not proved here.
  J3. On the residual (NOHIT, no positive-speed escape) F2 is vacuous, so the F node's decision
      content is the E = 0 class plus F1's sign routing. Read from `general_theorem.totum.py`.
  J4. Join (i): `what_is_final_is_true`'s use of `the_invariants_give_r_r_prime_at_most_z_u`; the
      formula r r' <= z u is the `fact` of `_loose_claims`, and `lasts` takes claims in `using`.
      Read from `for_ever_parting.totum.py`.
  J5. Join (ii): the control-flow graph of `_search` and `ask` (and `_walk`) is the code of
      `any_start.totum.py` lines 195-235 and `settled_by.totum.py` `_walk`, line for line.
"""

from itertools import product

from totum import *

# =====================================================================================
# 1. The domain, the cover, and the corrected assembly.  (Joins J1, J2, J3.)
# =====================================================================================

# The residual domain: exact rational starts with E <= 0, NOHIT(d) at every time, and no
# positive-speed escape. Its fate classes, read from `fact_what_is_left.totum.py` and `LEAF_B.md`:
#   E = 0 : one class `zero` (the classification, with the clearance comparison of the F3 leaf).
#   E < 0 : the Chazy trichotomy B (bounded), P (leaves, speed -> 0), O (swings out for ever).
DOMAIN = ("zero", "B", "P", "O")
F_LEG = ("zero",)  # F1 & F2 & F3 decide the E = 0 class of the residual
Q_LEG = ("B", "P", "O")  # Q = B or P or O decides the E < 0 classes
OUTSIDE = ("outside",)  # a control class, outside the cover F_leg u Q_leg


def f_leg_decided(d):
    """On the residual, F1 & F2 & F3 decide the E = 0 class (`zero`).

    F1 routes by the exact energy sign; F2 (a hit or a positive-speed escape) is vacuous on the
    residual, where there is no hit and no escape; F3 classifies `E = 0`. So the F node's decision
    content on the domain is the `zero` class. (Join J3.)
    """
    return all(d[c] for c in F_LEG)


def q_leg_decided(d):
    """Q = B or P or O decides the E < 0 classes."""
    return all(d[c] for c in Q_LEG)


def D_decided(d):
    """D's content: the method decides every class of the residual domain.

    This is the content reading (`(F and Q and cover) -> D`), not the bookkeeping union
    `D = F u Q u T`; on the union the identity `(F or Q) -> (F or Q or T)` is a tautology.
    """
    return all(d[c] for c in DOMAIN)


def all_assignments(keys):
    """Every truth assignment to the given class names."""
    return [
        dict(zip(keys, values, strict=True)) for values in product([False, True], repeat=len(keys))
    ]


@theorem
def the_domain_splits_into_the_f_leg_and_the_q_leg():
    """The residual domain is {zero} u {B, P, O}: the F leg and the Q leg.

    F_leg and Q_leg are disjoint and their union is the domain, and both are nonempty. This is
    the cover the spine (J2) and assemble-top (J3) require: the two legs are the two energy
    signs of the residual, and nothing else is in the domain.
    """
    f, q = set(F_LEG), set(Q_LEG)
    return (
        not f & q
        and f | q == set(DOMAIN)
        and len(f) > 0
        and len(q) > 0
        and set(DOMAIN).isdisjoint(OUTSIDE)
    )


@theorem
def the_assigned_clause_fails_on_the_negative_leg():
    """The assigned `(F1 and F2 and F3) => D` fails in the content model: the Q leg is undecided.

    Witness (a residual start with E < 0, no hit, no positive-speed escape): the E = 0 class is
    decided (F holds) but the classes B, P, O are not (Q fails), so the content D fails. The
    failing part is exactly the Q leg, not a missing T letter. Non-vacuous: the same witness meets
    F1 & F2 & F3. This is the content reading; the union schema `(F or Q) -> (F or Q or T)` is a
    tautology and is not what these numbers test.
    """
    witness = {"zero": True, "B": False, "P": False, "O": False}
    return f_leg_decided(witness) and not q_leg_decided(witness) and not D_decided(witness)


@theorem
def the_corrected_assembly_holds():
    """(F1 & F2 & F3) & Q => D, over every assignment of the four domain classes.

    With both legs decided, every domain class is decided, so D holds. Ranges over all 2^4
    assignments; non-vacuous because the antecedent is met (e.g. all four true).
    """
    seen = 0
    for d in all_assignments(DOMAIN):
        if f_leg_decided(d) and q_leg_decided(d):
            seen += 1
            if not D_decided(d):
                return False
    return seen > 0


@theorem
def the_cover_is_load_bearing_not_a_tautology():
    """The cover F_leg u Q_leg = DOMAIN is needed: a class outside it breaks the content D.

    Add one class `outside` to the domain. Then F and Q both hold while the content D fails, so D
    is not a consequence of F and Q alone: the *cover* (that the two legs are the whole domain) is
    a premise, and it is the named sorry `f_and_q_cover_every_start` of the spine. This is the
    content reading the earlier pass's letter schema missed; the union identity alone is a
    tautology.
    """
    wider = DOMAIN + OUTSIDE
    witness = {"zero": True, "B": True, "P": True, "O": True, "outside": False}
    return (
        f_leg_decided(witness)
        and q_leg_decided(witness)
        and not all(witness[c] for c in wider)
        and all(witness[c] for c in DOMAIN)
    )


# =====================================================================================
# 2. Join (i): the circle.  (Join J4.)
# =====================================================================================


@theorem
def the_cover_bound_follows_from_the_pair_speed_bound():
    """The circle's arithmetic core: r <= z, B >= 0, I >= 0, m (r r')^2 <= 2 (B r^2 + I r), and
    B z^2 + I z <= m u^2 z^2 / 2 give r r' <= z u.

    This is what `the_invariants_give_r_r_prime_at_most_z_u` proves from
    `the_energy_that_the_leaver_leaves_the_pair_is_at_most_B`,
    `the_pair_moves_at_most_as_fast_as_the_energy_allows` and `the_cover_outgrows_the_pair`. That
    this formula is the `fact` of `_loose_claims`, and that `lasts` takes it as a claim, is J4.
    """
    r, rp = unknown("r", "m"), unknown("r'", "m/s")
    z, u = unknown("z", "m"), unknown("u", "m/s")
    m = unknown("m", "kg", above=0)
    B = unknown("B", "kg m^2 s^-2", above=0)
    inner = unknown("I", "kg m^3 s^-2", above=0)
    with given(
        r >= 0,
        rp >= 0,
        z >= 0,
        u >= 0,
        m > 0,
        B >= 0,
        inner >= 0,
        r <= z,
        m * (r * rp) ** 2 <= 2 * (B * r**2 + inner * r),
        B * z**2 + inner * z <= m * u**2 * z**2 / 2,
    ):
        square = show(
            m * (r * rp) ** 2 <= m * (z * u) ** 2,
            using=[B * r**2 + inner * r <= B * z**2 + inner * z],
        )
        nonneg = show(z * u + r * rp >= 0)
        return (
            square
            and nonneg
            and show(
                r * rp <= z * u,
                using=[
                    m * (r * rp) ** 2 <= m * (z * u) ** 2,
                    z * u + r * rp >= 0,
                    (z * u - r * rp) * (z * u + r * rp) >= 0,
                ],
            )
        )


@theorem
def the_last_orbit_test_is_the_factor_identity():
    """With level = -h > 0, q > d and Q >= q: -2 level d^2 + 2 hold d < square.

    Here hold = level (q + Q) = g and square = 2 level q Q = c^2, so this is
    P(d) = 2 h d^2 + 2 g d - c^2 < 0, the local claim of the theorem
    `general_theorem.a_later_hit_is_decided_too`, from
    (q - d)(Q - d) = qQ - (q + Q) d + d^2 > 0.
    """
    level = unknown("minus h", "m^2 s^-2", above=0)
    d, q, far = unknown("d", "m", above=0), unknown("q", "m"), unknown("Q", "m")
    hold, square = level * (q + far), 2 * level * q * far
    with given(q > d, far >= q):
        return show(
            -2 * level * d**2 + 2 * hold * d < square,
            using=[(q - d) * (far - d) > 0],
        )


# The circle's mutual dependency, on an abstract finite model. Two claims, each preserved by a
# step only because the other holds, are kept together by one simultaneous induction -- which is
# why the "first moment at which fact fails" cannot exist. The step v -> 10 - v is the smallest
# step for which keeping v <= 10 needs v >= 0 and keeping v >= 0 needs v <= 10. This models the
# two-claim dependency only; it does not encode the repository's actual `lasts` semantics (a
# `throughout` that holds only up to the first failure of `never_falls`).
@theorem
def the_circle_is_a_simultaneous_induction_not_a_circle():
    """A claim kept only with its companion, and the companion kept only with it, are both kept.

    Keeping `v <= 10` under `v -> 10 - v` needs `v >= 0`; keeping `v >= 0` needs `v <= 10`. One
    induction with both as `keeps` shows both at every step. This is an abstract finite model of
    the two-claim mutual dependency behind `the_invariants_give_r_r_prime_at_most_z_u`: it shows
    the two claims can be carried together. It does not encode the real `lasts` (a `throughout`
    held only up to the first failure of `never_falls`); the real join stays a code read (J4), with
    the obstruction named in the `.md`.
    """
    v = unknown("v")
    return repeats(
        [(v, 10 - v)],
        start=[(v, 5)],
        keeps=[v <= 10, v >= 0],
    )


# =====================================================================================
# 3. Join (ii): the answer set of `what_happens_to`.  (Join J5.)
# =====================================================================================

# The six answers `by_any_time_there_is_an_answer` lists. `leaves` is split by `final`.
ANSWERS = ("stay", "part", "leaves_final", "leaves_open", "hit", "together")


def search_labels():
    """The output labels of `what_happens_to -> _search`, from the code's control-flow graph.

    Read from `any_start.totum.py` lines 146-246 and `settled_by.totum.py` `_walk` (lines 314-334):
    `what_happens_to` returns `stay` before the search, or a first-step `hit`; `_search` returns
    an `ask` answer (`part`, `leaves` with `within` final, `leaves` without `first`, or None), a
    `_walk` hit, or, on the horizon with a leaver and no pair floor, a `leaves` that is not final,
    or `together`. This walks the graph and collects every terminal label.
    """
    # node -> list of (condition label, next node or terminal label)
    graph = {
        "enter": [("least found and above near", "stay"), ("otherwise", "first_hit")],
        "first_hit": [("a pair within 1.01 near", "hit"), ("otherwise", "walk")],
        "walk": [
            ("_advance reports a hit", "hit"),
            ("sample returns an answer", "ask"),
            ("horizon, leaver, no pair floor", "leaves_open"),
            ("horizon, otherwise", "together"),
        ],
        "ask": [
            ("all_part says yes", "part"),
            ("first and a leaver", "leaves_open"),
            ("never_this_near says yes", "leaves_final"),
            ("otherwise", "walk"),
        ],
    }
    labels, seen = set(), set()

    def walk(node):
        if node in seen:
            return
        seen.add(node)
        for _, nxt in graph[node]:
            if nxt in graph:
                walk(nxt)
            else:
                labels.add(nxt)

    walk("enter")
    return labels


@theorem
def the_search_returns_only_the_six_answers():
    """The terminals of the search's control-flow graph are exactly the six answers.

    `search_labels()` walks the graph read from the code and collects the labels; the check is
    equality with the six, so nothing outside them is produced and each of the six is a terminal.
    """
    return search_labels() == set(ANSWERS)


@theorem
def the_six_answers_are_listed_once():
    """The listed answers are hit, stay, part, leaves-final, leaves-open, together."""
    return len(ANSWERS) == 6 and len(set(ANSWERS)) == 6


@theorem
def a_hit_before_the_time_forces_the_hit_answer():
    """On the six kinds, a hit at T0 < T forces the answer `hit`.

    A final answer (stay, part, leaves-final) excludes a hit ever; a before-time answer
    (leaves-open, together) excludes a hit before T; a hit answer asserts both. Enumerates the
    whole consistent truth table of (hit ever, hit before T) over the six kinds. This is the
    truth content of `after_a_hit_the_answer_for_a_later_time_is_a_hit`.
    """

    def final_answer(a):
        return a in ("stay", "part", "leaves_final")

    def before_time_answer(a):
        return a in ("leaves_open", "together")

    checked = 0
    for a in ANSWERS:
        for hit_ever in (False, True):
            for hit_before in (False, True):
                consistent = True
                if hit_before and not hit_ever:
                    consistent = False
                if final_answer(a) and hit_ever:
                    consistent = False
                if before_time_answer(a) and hit_before:
                    consistent = False
                if a == "hit" and not (hit_ever and hit_before):
                    consistent = False
                if not consistent:
                    continue
                checked += 1
                if hit_before and a != "hit":
                    return False
    return checked > 0


# =====================================================================================
# 4. Join (iii): the method-ends case splits.  (Join J6.)
# =====================================================================================


def everywhere(names, premises, conclusion):
    """Whether `conclusion` holds for every assignment meeting `premises`, non-vacuously."""
    cases = [
        dict(zip(names, values, strict=True))
        for values in product([False, True], repeat=len(names))
    ]
    meets = [c for c in cases if all(p(c) for p in premises)]
    return bool(meets) and all(conclusion(c) for c in meets)


def implies(a, b):
    return (not a) or b


@theorem
def the_method_ends_case_split():
    """With no T: a hit, or kind 1, 2 or 3 of `fact_someone_leaves`, covers every E > 0 start,
    and each ends it. With `first` the method ends if D or L; without, if D or kind 3. The
    control: without kind 3 the `first` conclusion fails.

    This is `the_method_ends_by_logic.a_kind_that_is_found_ends_it`, re-checked on every one of
    the 2^6 truth assignments. The identification of the letters with the motion theorems is J6.
    """
    names = ("hit", "k1", "k2", "k3", "D", "L")
    split = [
        lambda c: implies(not c["hit"], c["k1"] or c["k2"] or c["k3"]),
        lambda c: implies(c["hit"], c["D"]),
        lambda c: implies(c["k1"], c["D"]),
        lambda c: implies(c["k2"] and not c["hit"], c["D"]),
        lambda c: implies(c["k3"] and not c["hit"], c["L"]),
    ]
    with_first = everywhere(names, split, lambda c: c["D"] or c["L"])
    without = everywhere(names, split, lambda c: c["D"] or c["k3"])
    refused = not everywhere(names, split[:-1], lambda c: c["D"] or c["L"])
    return with_first and without and refused


@theorem
def a_hit_or_a_leaver_of_a_bound_pair_ends_it_case_split():
    """At any energy: a hit, or a leaver of two that are bound (kind 2), ends the method.

    `a_kind_that_is_found_ends_it` with kind 2 only, and no use of E. The control: with no
    premise on kind 2 it does not follow. Re-checked on every assignment.
    """
    names = ("hit", "k2", "D")
    split = [
        lambda c: implies(c["hit"], c["D"]),
        lambda c: implies(c["k2"] and not c["hit"], c["D"]),
    ]
    only = everywhere(names, split, lambda c: implies(c["hit"] or c["k2"], c["D"]))
    refused = not everywhere(names, split[:1], lambda c: implies(c["hit"] or c["k2"], c["D"]))
    return only and refused


@theorem
def the_b_n_f_split_is_exhaustive_and_exclusive():
    """At a late moment exactly one of B, N, F holds.

    B: P_t(d) < -Delta_t; N: not B and P_t(d1) small; F: neither. Two comparisons of numbers, so
    no tie (`a_later_hit_is_decided_too`).
    """

    def bnf(below, small):
        if below:
            return "B"
        return "N" if small else "F"

    outcomes = {
        (below, small): bnf(below, small) for below in (False, True) for small in (False, True)
    }
    return set(outcomes.values()) == {"B", "N", "F"} and len(outcomes) == 4


@theorem
def in_the_non_b_cases_a_hit_is_said():
    """1.002 d < 1.003 d, so the N and F distances are seen by the step test.

    The step test (`a_step_that_is_passed_never_came_within_1003_thousandths`) says a hit from
    1.003 d on; N gives r < 1.002 d now and F gives r <= 1.002 d within a time.
    """
    d = unknown("d", "m", above=0)
    return show(exact("1002/1000") * d < exact("1003/1000") * d, using=[d > 0])


@theorem
def the_far_leaver_loss_tends_to_zero():
    """G m3 A^2 / (w L^2) is below any margin once L is large.

    From L >= 1 and L * margin > G m3 A^2 / w. This is
    `for_ever_parting.what_a_far_leaver_can_still_do_is_as_small_as_asked`.
    """
    size = unknown("G m3 A^2 over w", above=0)
    margin, room = unknown("margin", above=0), unknown("L", above=0)
    with given(room >= 1, room * margin > size):
        return show(size / room**2 < margin, using=[room**2 * margin >= room * margin])


# =====================================================================================
# 5. The open residuals, named.
# =====================================================================================


@theorem
def parent_d_sorry_r10():
    """OPEN. The parent D sorry `what_is_left_is_open` (general_theorem.totum.py line 328)."""
    return sorry(
        "r10 parent D: a finite calculation that tells, for every exact start with energy 0 or"
        " below, whether the three stay within some size, or one leaves with no speed to spare,"
        " or one swings out for ever"
    )


@theorem
def f1_exact_sign_decider_is_open():
    """OPEN. F1's exact-sign decider, an open input atom of the F premise (assemble-top J2).

    The a1-a4 field-sign programme: a1 `sqrt_independence`, a2-a4 the multiquadratic reduction,
    a6 Tarski-Seidenberg, a7 validated enclosure. Carried as `F1_DECIDER` and not called. Since
    F1 & F2 & F3 is the antecedent of the corrected assembly, this is the premise's own open
    input; the F3 clearance is inside the domain, so both are named.
    """
    return sorry(
        "F1 exact-sign decider (a1-a4 field-sign programme: a1 sqrt_independence, a2-a4"
        " multiquadratic, a6 Tarski-Seidenberg, a7 validated enclosure; F1_DECIDER, not called)"
    )


@theorem
def f3_clearance_of_parabolic_orbits():
    """OPEN. The F3 clearance at E = 0, carried from the F3 leaf, not closed.

    On the E = 0 branch the whole verdict is the gap comparison m(x) vs d
    (b4-f-foundations-f3-clearance-of-parabolic-orbits, Theorem R); deciding it is r38/O1 + r37.
    """
    return sorry(
        "f3 clearance (b4-f-foundations-f3-clearance-of-parabolic-orbits): decide m(x) > d for"
        " every exact rational E = 0 start with no positive-speed escape (r38/O1 plus r37)"
    )


@theorem
def q_branch_is_open():
    """OPEN. Q = B or P or O at E < 0; M1's extern node H is stated, not used."""
    return sorry(
        "Q branch: B needs A, S1, S2, R, M0, M1, M2 (M1's polar-band H is the extern interface,"
        " not used here); P needs P1, P2, P3; O needs O1, O2, O3. None is closed"
    )


@theorem
def t_branch_is_open():
    """OPEN. T1 soundness of every accepted certificate; T2 finite validation; T3 coverage."""
    return sorry(
        "T branch: T1 soundness of every accepted certificate; T2 finite enumeration and"
        " validation; T3 coverage of every rational input (the hard core c4). T is folded into"
        " D's words 'a finite calculation that tells'"
    )


@theorem
def a_positive_speed_escape_is_not_a_nohit_certificate():
    """The refuted sufficiency, read from the repo; a parent consequence, not a closure.

    `for_ever_parting.leaves_a_loose_pair` says a yes is "one leaves for good, unless two of them
    hit"; `fact_zero_one_leaves` assumes no hit. So the escape certificate alone cannot decide
    NOHIT at E = 0, and D's E = 0 branch cannot use it. No new orbit is exhibited here.
    """
    return sorry(
        "refuted sufficiency (read from for_ever_parting and the F3 clearance leaf): a"
        " positive-speed escape certificate excepts a hit and is not a NOHIT certificate; a"
        " parent consequence, not a closure"
    )


@theorem
def the_parent_consequence_d_is_unclosed():
    """D is unclosed: F1's decider, the F3 clearance, Q and T are open, and the cover is a premise.

    Assembled from the two legs (section 1) and the three joins (sections 2 to 4): D holds once
    F1 & F2 & F3 and Q hold, given the cover `f_and_q_cover_every_start`, with T folded into D;
    none of F1's exact-sign decider, the F3 clearance, Q, T is shown, and the cover is a named
    sorry of the spine. This is a status theorem, not a step of new dynamics.
    """
    return (
        parent_d_sorry_r10()
        and f1_exact_sign_decider_is_open()
        and f3_clearance_of_parabolic_orbits()
        and q_branch_is_open()
        and t_branch_is_open()
    )


# Prints:
#
#     D cover checked; F leg {zero}, Q leg {B,P,O}; assigned clause fails on the Q leg
#     joins (i)-(iii): circle arithmetic + simultaneous induction; six labels; two case splits
#     six open names
#
@main
def show_it():
    print("D cover checked; F leg {zero}, Q leg {B,P,O}; assigned clause fails on the Q leg")
    print("joins (i)-(iii): circle arithmetic + simultaneous induction; six labels; two splits")
    print("six open names")
