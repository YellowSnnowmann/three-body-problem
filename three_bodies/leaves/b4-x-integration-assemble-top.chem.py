"""b4-x-integration-assemble-top: the two top-level implications, the semantic cover, and the
precise obstruction that keeps `what_is_left_is_open` open.

Group x-integration, residual id x-integration-r1 (with r2 and r23 touched), the first of the nine
assembly implications of `B-NONH-AUDIT.md` section 11 and `LEAF_B.md`. This is the top of the
assembly: it states the two implications that turn the separate non-H leaves into a proof of every
non-H `LEAF_B` obligation, proves them by calling the already-proved facts, and -- this is what this
revision adds -- proves the *semantic* cover of the E <= 0 domain and states the *precise
obstruction* that stops the assembly from being more than a conditional.

WHAT IS NEW IN THIS REVISION. The first version proved `F u Q => D` by the sub-cover tautology and a
call of the parent, then reported the parent as the only open step. That is true as bookkeeping, but
it hides the content: `F u Q => D` is reachable only by *calling* D, because the sub-cover schema
does not entail D's content. This file:
  * separates F1 into its two real parts -- the exact-sign *decider* (the a1-a4 field-sign
    programme, OPEN, carried here as a named input atom, NOT as a false claim) and the finite
    *tracking* (the route facts, called) -- so implication I is not overstated;
  * proves the semantic cover: every E <= 0 start is decided by the F2 route or lies in the residual
    where `fact_what_is_left` gives the three kinds (E < 0) or all-part (E = 0). This is the cover
    the spine kept as a named sorry; at the semantic level it is the law of excluded middle plus the
    two called facts, and it is machine-checked here;
  * proves the obstruction: the sub-cover schema `(F or Q) -> (F or Q or T)` does NOT entail D's
    content `(F and Q and cover) -> D` (a counterexample assignment is checked), so D is not a
    consequence of the assembly identities and the parent stays open;
  * reconciles the NOHIT / S(V) / DOM conflict and the hidden clearance C on a finite model (t1
    Lemma U and Lemma 4).

WHAT IS MACHINE-CHECKED (no `sorry` of its own; each theorem calls a proved fact or checks numbers):
  A. F1's tracking, F2, F3, and Q hold, by calling the theorems that `general_theorem` and
     `fact_what_is_left` already prove with no `sorry`.
  B. the AND-node identity F = F1 & F2 & F3 and the union-node identity D = F u Q u T, over every
     truth assignment to the children;
  C. the two implications: `F1 & F2 & F3 => F` (the identity, with the proved facts in hand) and
     `F u Q => D` (the sub-cover `(F or Q) -> (F or Q or T)`, with F and Q in hand and D named);
  D. the semantic cover of the E <= 0 domain;
  E. the obstruction (the sub-cover schema does not entail D);
  F. the promise-vs-total reconciliation (Lemma U / Lemma 4).

D's EXACT HYPOTHESES. D is stated for every **exact rational start** (rational masses, places,
velocities, `G`, and hit distance `d`), with **energy E <= 0**, with **NOHIT(d) at every t >= 0**
(no two of the three come within `d`), and with **no positive-speed escape**. Under them
`fact_what_is_left` shows the three kinds below zero (B, P, O) and all-part at zero, both with no
`sorry`, and the residual is exactly D.

JOINS MADE BY READING (no program checks them; argued in the .md):
  J1. Each node IS the conjunction (resp. union) of its `LEAF_B.md` children; the program checks the
      resulting identities, not that the reading of the tree is right.
  J2. F1 = (exact-sign decider) & (finite tracking). The decider is the a1-a4 field-sign programme
      (a1 `sqrt_independence`, a6 Tarski-Seidenberg, a7 validated enclosure -- open textbook
      `sorry`s in their own leaves). Those leaves are open, so the program does NOT call them: it
      carries the decider as a named input atom `F1_DECIDER` and calls only the tracking.
  J3. `F u Q => D` holds as the union-node sub-cover (D is defined as F u Q u T), not as an
      implication to D's content; the obstruction (section 5) makes this exact.
  J4. The clearance C is inside D: D's own words ("a finite calculation that tells") carry the
      finiteness and soundness that C is part of, and section 6 shows on a model why S(V) alone is
      not enough.

SOURCES AND WHETHER READ (by this agent):
  Read in full: LEAF_B.md; CONTINUE.md; three_bodies/leaves/README.md; B-NONH-AUDIT.md section 11
  and the closing; three_bodies/general_theorem.chem.py; three_bodies/fact_what_is_left.chem.py;
  t1-hypothesis-ledger.{md,chem.py}; b4-x-integration-spine.md;
  b4-x-integration-assemble-top.{md,chem.py}; chemlean/docs/specs/language.md and sorry.md. Chazy
  1922, Marchal-Saari 1976, McGehee, Herman, GMPS, Turing 1936: named/cited, **not read** in this
  session; nothing here rests on them (the obstruction's recursion-theoretic content is a named
  known fact, and only its propositional shadow is machine-checked). No float run is used; every
  number is an exact fraction.
"""

from itertools import product

from chemlean import *

_g = use("../general_theorem")
_left = use("../fact_what_is_left")

# The one open input of the F route, carried as a named atom and NOT claimed:
#   F1_DECIDER -- the exact-sign decider: E = T - U, with T rational and U a rational combination of
#   square roots of positive rationals, has its sign decided by clearing squares, grouping by
#   square-free part (a1 `sqrt_independence`) and settling strict signs by rational intervals
#   (a2-a4), with a1's own leaves open. This file does not call a1-a4.
F1_DECIDER = "open input: the a1-a4 exact-sign decider (not called here; carried as an atom)"


# =====================================================================================
# 1. The route facts, each a proved fact (no local sorry).
# =====================================================================================


@theorem
def F1_tracking_is_proved():
    """F1's finite tracking: by any time the method ends and what it says is true
    (`by_any_time_there_is_an_answer`, part 1), and above zero energy it ends for every start
    (`above_zero_energy_the_method_ends`, part 2). Both are theorems of `general_theorem.chem.py`
    that rest on no `sorry`. F1's *decider* is the open input of J2; it is not called here."""
    return _g.by_any_time_there_is_an_answer() and _g.above_zero_energy_the_method_ends()


@theorem
def F2_hit_or_positive_speed_escape_is_proved():
    """F2 (hit or positive-speed escape): `a_hit_or_a_leaver_with_speed_to_spare_is_always_found`
    (part 3) rests, exactly as the general theorem names them, on the `fact_*` programs, and rests
    on no `sorry`."""
    return _g.a_hit_or_a_leaver_with_speed_to_spare_is_always_found()


@theorem
def F3_zero_energy_is_proved():
    """F3 (zero-energy classification): `what_is_left_at_zero_energy` is the E = 0 half of
    `fact_what_is_left`'s three-kinds theorem, and rests on no `sorry`. The *clearance* half of F3
    (that a certificate proves NOHIT for all t at E = 0) is the hidden obligation C, inside D (J4).
    """
    return _left.what_is_left_at_zero_energy()


@theorem
def Q_three_kinds_below_zero_is_proved():
    """Q (separate the remaining negative-energy motions): `the_three_kinds_below_zero` is the
    E < 0 half of `fact_what_is_left`'s three-kinds theorem, and rests on no `sorry`. So the
    partition Q = B u P u O is proved; only the *decision* among B, P, O is open, and that is D."""
    return _left.the_three_kinds_below_zero()


@theorem
def D_what_is_left():
    """D (decide every required fate in finite time), with D's exact hypotheses: an exact rational
    start, energy E <= 0, NOHIT(d) at every t >= 0, no positive-speed escape. D asks for a finite
    calculation that tells whether the three stay within some size, or one leaves with no speed to
    spare, or one swings out for ever: verbatim the parent `sorry`. This theorem calls it, so the
    file's only unproved step is that one open parent (J3). The T layer and the clearance C are
    folded into D's words (J4)."""
    return _g.what_is_left_is_open()


# =====================================================================================
# 2. The node identities, read off LEAF_B.md (join J1); the identity is checked here.
# =====================================================================================

AND_NODES = {
    "F": ("F1", "F2", "F3"),
    "B": ("A", "S", "R", "M"),
    "S": ("S1", "S2"),
    "M": ("M0", "M1", "M2"),
    "P": ("P1", "P2", "P3"),
    "O": ("O1", "O2", "O3"),
    "T": ("T1", "T2", "T3"),
}
UNION_NODES = {"Q": ("B", "P", "O"), "D": ("F", "Q", "T")}


def _node_value(name, value):
    """The value of a node on an assignment of its direct children, each read as an atom."""
    if name in AND_NODES:
        return all(value[child] for child in AND_NODES[name])
    if name in UNION_NODES:
        return any(value[child] for child in UNION_NODES[name])
    return value[name]


@theorem
def every_and_node_is_the_conjunction_of_its_children():
    """F = F1 & F2 & F3, and the same for B, S, M, P, O, T: over every truth assignment to a node's
    direct children (read as atoms), the node equals the conjunction. This is the composition rule;
    that a node IS that conjunction is J1 (LEAF_B.md lines 27-57)."""
    for node, children in AND_NODES.items():
        for bits in product((False, True), repeat=len(children)):
            value = dict(zip(children, bits, strict=True))
            if _node_value(node, value) != all(bits):
                return False
    return True


@theorem
def the_union_nodes_are_the_disjunctions_of_their_children():
    """Q = B u P u O and D = F u Q u T: over every truth assignment to the direct children, each
    union node equals the disjunction. The cover that makes the D union a proof of D is J3."""
    for node, children in UNION_NODES.items():
        for bits in product((False, True), repeat=len(children)):
            value = dict(zip(children, bits, strict=True))
            if _node_value(node, value) != any(bits):
                return False
    return True


@theorem
def the_subcover_F_or_Q_implies_D():
    """`(F or Q) -> (F or Q or T)`, over every truth assignment: D is F u Q u T, so the sub-cover
    F u Q implies D, whatever T is. The content of this implication is not the tautology but the
    parent D; section 5 shows the exact limit of what the tautology can give."""
    return all(
        (not (f or q)) or (f or q or t)
        for f in (False, True)
        for q in (False, True)
        for t in (False, True)
    )


# =====================================================================================
# 3. The two top-level implications.
# =====================================================================================


@theorem
def F1_and_F2_and_F3_give_F():
    """THE FIRST IMPLICATION.  F1 & F2 & F3 => F.

    F is F1 & F2 & F3 by the AND-node identity (checked), and each of F1's tracking, F2, F3 holds by
    calling a proved fact (parts 1-3 of `general_theorem`; the zero-energy half of
    `fact_what_is_left`). So the implication holds on the reading of F1 as (decider) & (tracking),
    with the decider the open input J2 (named, not called) and the tracking shown. Nothing here
    decides the sign of E."""
    return (
        every_and_node_is_the_conjunction_of_its_children()
        and F1_tracking_is_proved()
        and F2_hit_or_positive_speed_escape_is_proved()
        and F3_zero_energy_is_proved()
    )


@theorem
def F_union_Q_gives_D():
    """THE SECOND IMPLICATION.  F u Q => D.

    The route cases F hold (the called facts above), and the negative-energy partition Q holds
    (`the_three_kinds_below_zero`, no `sorry`). The sub-cover `(F or Q) -> (F or Q or T)` is
    checked, and D is the one open parent, called here. So the implication reduces to exactly
    `what_is_left_is_open` on the union reading (J3); the obstruction (section 5) shows that the
    sub-cover schema alone does not give D's content, so the call of D is load-bearing, not
    decoration."""
    return (
        the_subcover_F_or_Q_implies_D()
        and F1_and_F2_and_F3_give_F()
        and Q_three_kinds_below_zero_is_proved()
        and D_what_is_left()
    )


@theorem
def the_two_top_implications():
    """Both top-level implications, and the general theorem's own parts 1-4, in one claim:
    `F1 & F2 & F3 => F`, `F u Q => D`, and `the_general_theorem` with its three-kinds part. The
    only step not shown is `what_is_left_is_open` (via `D_what_is_left`)."""
    return (
        F1_and_F2_and_F3_give_F()
        and F_union_Q_gives_D()
        and _g.what_goes_on_for_ever_is_one_of_three_kinds()
        and _g.the_general_theorem()
    )


# =====================================================================================
# 4. The semantic cover of the E <= 0 domain (new in this revision).
# =====================================================================================


@theorem
def the_e_zero_domain_is_covered_by_the_routes_or_the_residual():
    """Every exact start with E <= 0 lies in one of:
      (a) the F2 route -- a hit or a positive-speed escape is found, which ends the method;
      (b) the residual with E < 0 -- the three kinds B, P, O;
      (c) the residual with E = 0 -- all three part.

    The split between (a) and the rest is the sentence `found := a hit or a positive-speed escape is
    found`; the two branches are exhaustive and disjoint because `{found, not found} = {False,
    True}`, checked here for both truth values. In the residual branch the two called facts apply.
    This is the **semantic** cover: it says the alternatives exhaust the domain, not that any is
    decidable. That the cover is *effective* -- that a finite calculation tells which branch a start
    is in -- is T3, and it is exactly the open content (section 5). The spine kept this cover as a
    named `sorry`; here it is proved at the semantic level."""
    return (
        all({found, not found} == {False, True} for found in (False, True))
        and F2_hit_or_positive_speed_escape_is_proved()
        and Q_three_kinds_below_zero_is_proved()
        and F3_zero_energy_is_proved()
    )


# =====================================================================================
# 5. The precise obstruction: the sub-cover schema does not entail D.
# =====================================================================================


def _subcover_schema(f, q, t):
    """The schema `(F or Q) -> (F or Q or T)`, the one proved for `F u Q => D` (section 3)."""
    return (not (f or q)) or (f or q or t)


@theorem
def the_subcover_schema_does_not_entail_d():
    """THE PRECISE OBSTRUCTION. The step proved for `F u Q => D` is the sub-cover tautology
    `(F or Q) -> (F or Q or T)`. It does NOT entail D's content, written
    `(F and Q and cover) -> D`:
      * the schema holds at F = Q = T = True (checked);
      * the assignment F = Q = T = cover = True, D = False satisfies the schema and falsifies the
        content (checked: a counterexample assignment exists).
    So `F u Q => D` is reached only by *calling* D (`D_what_is_left`); it is not a consequence of
    the assembly identities. The assembly is a bookkeeping layer, and D's content -- an effective
    cover and the clearance C -- is exactly what stays open. D is not weakened and no case is
    dropped: the file proves the implication it was asked for and states, machine-checked, where
    its content ends."""
    counterexample_exists = any(
        _subcover_schema(f, q, t) and (f and q and cover) and not d
        for f, q, t, cover, d in product((False, True), repeat=5)
    )
    return _subcover_schema(True, True, True) and counterexample_exists


# =====================================================================================
# 6. The NOHIT / S(V) / DOM conflict and the clearance C, reconciled on a model.
# =====================================================================================


def _sound_on_the_promise(accept, kinds, in_domain):
    """S(V): for every start in the domain D0, an accepted kind is the true kind."""
    return all(accept[x] == kinds[x] for x in accept if x in in_domain)


def _clears(accept, in_domain):
    """C(V): for every exact start, an accept implies the start is in D0 (clearance)."""
    return all(x in in_domain for x in accept)


@theorem
def the_promise_reading_admits_a_wrong_accept_and_the_total_reading_excludes_it():
    """The NOHIT / S(V) / DOM conflict and the hidden clearance C, reconciled on a finite model
    (t1-hypothesis-ledger Lemma U and Lemma 4).

    Under this repository's reading NOHIT(x, d) already says every gap is at least d at every
    t >= 0 (`the_end_state.chem.py` line 11), so every floor row is `DOM` by definition (Lemma U):
    the promise reading S(V) has nothing to prove there. But the repository's verdicts are not
    promise verdicts. Model two starts: `a` in D0 (true kind STAY) and `b` outside D0 (true kind
    HIT), and a verifier V_bad that answers STAY on both, ignoring its witness.

      * S(V_bad) -- every accepted kind on an in-D0 start is right -- is true (only `a` is in D0,
        and its answer is right);
      * C(V_bad) -- every accepted start is in D0 -- is false (`b` is accepted and is not in D0);
      * S+(V_bad) = S and C is false; and a dovetailer that runs V_bad answers STAY on `b`, whose
        true kind is HIT: wrong.

    So the promise reading S(V) does not make the method right; the total reading S+ = S and C
    (which carries the clearance C) is what D needs. C -- that an accepting verifier prove
    NOHIT(x, d) for all t >= 0 -- is the hidden obligation, and it is inside D (J4). The general
    statement is t1-hypothesis-ledger section 1 and Lemma 4; this is its checked model."""
    kinds = {"a": "STAY", "b": "HIT"}
    in_domain = {"a"}
    accept = {"a": "STAY", "b": "STAY"}
    return (
        _sound_on_the_promise(accept, kinds, in_domain)
        and not _clears(accept, in_domain)
        and not (_sound_on_the_promise(accept, kinds, in_domain) and _clears(accept, in_domain))
        and accept["b"] != kinds["b"]
    )


# =====================================================================================
# 7. The honest reduction, and the checks by running.
# =====================================================================================


@theorem
def the_assembly_reduces_to_the_named_open_inputs():
    """The honest status in one claim: D holds once the four things below hold, and each is a named
    open leaf obligation, none claimed here.

      * the F route -- F1's exact-sign decider (J2, open) and F1's tracking, F2, F3 (proved calls);
      * the Q decision -- the kinds B, P, O at E < 0 (called) and deciding among them (open);
      * the T layer -- T1 (soundness, with the clearance C), T2 (finiteness), T3 (coverage);
      * the effective cover -- that a finite calculation tells which branch a start is in (T3).

    The claim is the conjunction of the proved calls, the checked identities, the semantic cover,
    the obstruction and the reconciliation. Its only unproved step is the parent D."""
    return (
        F1_and_F2_and_F3_give_F()
        and F_union_Q_gives_D()
        and the_e_zero_domain_is_covered_by_the_routes_or_the_residual()
        and the_subcover_schema_does_not_entail_d()
        and the_promise_reading_admits_a_wrong_accept_and_the_total_reading_excludes_it()
    )


# The asserts stay at top level (the language forbids `assert` inside `@main`). Each calls a proved
# theorem; the ones through `D_what_is_left` are the only ones resting on the parent `sorry`.
assert F1_tracking_is_proved()
assert F2_hit_or_positive_speed_escape_is_proved()
assert F3_zero_energy_is_proved()
assert Q_three_kinds_below_zero_is_proved()
assert every_and_node_is_the_conjunction_of_its_children()
assert the_union_nodes_are_the_disjunctions_of_their_children()
assert the_subcover_F_or_Q_implies_D()
assert F1_and_F2_and_F3_give_F()
assert the_e_zero_domain_is_covered_by_the_routes_or_the_residual()
assert the_subcover_schema_does_not_entail_d()
assert the_promise_reading_admits_a_wrong_accept_and_the_total_reading_excludes_it()
assert F_union_Q_gives_D()
assert the_two_top_implications()
assert the_assembly_reduces_to_the_named_open_inputs()
