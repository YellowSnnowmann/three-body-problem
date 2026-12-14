"""Micro-obligation g0935 for consumer T-M16 (child T, see m2-g0935.md).

Canonical micro-obligation g0935, serving child T (its ledger row T-M16 in m1-extract-t.md).
Exact hypotheses, exactly those of the micro-implication:

    (S) every accepted pair on any input carries the true kind;
    (D) for every finite list and input, if some pair accepts then D halts at the finite
        stage c(x) with an accepted pair;
    (C) every rational input of the promise set has an accepting pair.

Exact conclusion:

    Every rational input of the promise set makes D halt in finitely many operations with the
    true kind.

Single step: (C) gives an accepting pair; (D) gives the finite stage c(x) and an accepted
pair; (S) labels that pair with the true kind.

Read the conclusion as the row it serves.  T-M16 is the combine step of child T: it assembles
the soundness child T1 (S), the finite dovetail child T2 (D) and the coverage child T3 (C) into
the statement that the dovetail decides every rational input of the promise set with the true
kind.  It decides no input by itself and proves none of its three children; it is the
implication from those three, and this file checks that implication.

What this program checks, exactly, at a fixed input x.  At x, the words of the obligation
reduce to five atomic facts:

    P  x is a rational input of the promise set;
    A  some pair accepts on x (an accepting pair exists);
    H  D halts at the finite stage c(x) in finitely many operations;
    R  the pair D returns at that halt is an accepted pair;
    L  the returned pair carries the true kind of x.

The three hypotheses become the three implications

    (C) at x:  P -> A
    (D) at x:  A -> (H and R)
    (S) at x:  R -> L     (S applied to the one returned pair, exactly as the step says),

and the conclusion at x is P -> (H and L).  The program enumerates all 2^5 = 32 truth
assignments of (P, A, H, R, L) and checks, on every one, that the three implications give the
conclusion.  Because every input x has one of these 32 profiles, the check covers every
rational input of the promise set; the program writes out the eight profiles that satisfy the
three hypotheses, all thirty-two assignments including the vacuous ones, and the three
witnesses that show no one of the three hypotheses is redundant.

Why the five atoms are the exact wording.  (C) gives an accepting pair, which is A.  (D)
gives, from A, the halt H and the accepted returned pair R.  (S) says every accepted pair on
any input carries the true kind; applied to the single pair R that D returns, it gives L.  The
application of a universal statement to one of its instances is not a case restriction: the
returned pair is one of the pairs (S) speaks about, whatever the input, so no case is dropped.
The second part of the file checks that universal-to-instance step on concrete pair tables.

What this program does NOT claim:
  * It does not prove S, D or C.  Those are the three open children T1, T2 and T3; here they
    are exactly the antecedents.
  * It does not model the dynamics or the concrete verifier formats.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, no float, and no hidden desired conclusion in the givens.
"""

from itertools import product

from chemlean import *

# ================================================================================================
# Part 1.  The universal-to-instance step of (S), on concrete pair tables.
# ================================================================================================

# A pair is a record (accepted, label); a label is one of the three kinds of the obligation.
KINDS = ("B", "P", "O")


def _every_accepted_pair_carries_the_true_kind(pairs, kind):
    """(S) on one input: every accepted pair in the table carries the true kind."""
    return all((not accepted) or label == kind for accepted, label in pairs)


def _the_returned_pair_carries_the_true_kind(pairs, index, kind):
    """R and L together: the pair at `index` accepts and its label is the true kind."""
    accepted, label = pairs[index]
    return accepted and label == kind


def _tables(length):
    """Every pair table of the given length over the three labels and accept/reject."""
    options = ((accepted, label) for accepted in (False, True) for label in KINDS)
    return product(options, repeat=length)


@theorem
def s_applied_to_one_pair_is_the_step_the_ledger_states():
    """(S) applied to the single returned pair: every accepted pair carrying the true kind
    labels the returned pair with the true kind.

    The returned pair is one of the pairs (S) quantifies over, so this is the ordinary
    universal-to-instance step, checked for every kind and every label.  No case is left
    out: the table has the one entry the step uses.
    """
    return all(
        _every_accepted_pair_carries_the_true_kind(((True, label),), kind) is False or label == kind
        for kind in KINDS
        for label in KINDS
    )


@theorem
def s_applied_to_a_returned_pair_works_for_every_short_table():
    """The same instance step on every table of length 0, 1, 2 and 3.

    For every pair table, every kind, every returned index and every label: if all accepted
    pairs carry the true kind, then the returned pair, if accepted, carries it.  This checks
    that (S)'s universal form reaches the returned pair whether or not other pairs occur in
    the table.
    """
    for length in range(4):
        for table in _tables(length):
            pairs = tuple(table)
            for kind in KINDS:
                if not _every_accepted_pair_carries_the_true_kind(pairs, kind):
                    continue
                for index in range(length):
                    if pairs[index][0] and not _the_returned_pair_carries_the_true_kind(
                        pairs, index, kind
                    ):
                        return False
    return True


# ================================================================================================
# Part 2.  The five atoms at a fixed input, and the three hypotheses in their exact form.
# ================================================================================================

IN_PROMISE, SOME_ACCEPTS, HALTS_FINITE, RETURNED_ACCEPTED, TRUE_LABEL = range(5)

# All thirty-two truth assignments of (P, A, H, R, L), in a fixed order.
PROFILES = tuple(product((False, True), repeat=5))


def _c_at(profile):
    """(C) at x: a rational input of the promise set has an accepting pair.  P -> A."""
    in_promise, some_accepts, _, _, _ = profile
    return (not in_promise) or some_accepts


def _d_at(profile):
    """(D) at x: if some pair accepts then D halts at finite c(x) with an accepted pair.

    A -> (H and R).
    """
    _, some_accepts, halts_finite, returned_accepted, _ = profile
    return (not some_accepts) or (halts_finite and returned_accepted)


def _s_at(profile):
    """(S) at x, applied to the one returned pair: R -> L.

    Part 1 shows this instance follows from (S)'s universal statement, for every input.
    """
    _, _, _, returned_accepted, true_label = profile
    return (not returned_accepted) or true_label


def _conclusion_at(profile):
    """The conclusion at x: D halts in finitely many operations with the true kind.

    P -> (H and L).
    """
    in_promise, _, halts_finite, _, true_label = profile
    return (not in_promise) or (halts_finite and true_label)


def _hypotheses_at(profile):
    """The three antecedents together at x."""
    return _c_at(profile) and _d_at(profile) and _s_at(profile)


# The eight profiles that satisfy the three hypotheses, written out independently of the
# filter below so `the_three_hypotheses_hold_on_exactly_eight_profiles` is a check.
EXPECTED_SATISFYING = (
    (False, False, False, False, False),
    (False, False, False, False, True),
    (False, False, False, True, True),
    (False, False, True, False, False),
    (False, False, True, False, True),
    (False, False, True, True, True),
    (False, True, True, True, True),
    (True, True, True, True, True),
)

# The three profiles that show each hypothesis is needed for the conclusion.
WITNESS_WITHOUT_S = (True, True, True, True, False)
WITNESS_WITHOUT_D = (True, True, False, False, False)
WITNESS_WITHOUT_C = (True, False, False, False, False)

# Profiles where the conclusion holds but one hypothesis fails: the conclusion is not among
# the antecedents and is not smuggled into them.
CONCLUSION_WITHOUT_S = (False, False, False, True, False)
CONCLUSION_WITHOUT_D = (False, True, False, False, False)
CONCLUSION_WITHOUT_C = (True, False, True, False, True)


# ================================================================================================
# Part 3.  The thirty-two profiles.
# ================================================================================================


@theorem
def the_thirty_two_profiles_are_all_the_truth_assignments():
    """There are exactly 32 profiles, all distinct, each a 5-tuple of booleans."""
    return (
        len(PROFILES) == 32
        and len(set(PROFILES)) == 32
        and all(len(profile) == 5 for profile in PROFILES)
        and all(isinstance(value, bool) for profile in PROFILES for value in profile)
    )


@theorem
def the_three_hypotheses_hold_on_exactly_eight_profiles():
    """The profiles satisfying (C), (D) and (S) are exactly the eight listed.

    The filter is computed from the three definitions; the expected list is written
    independently.  This writes down every profile the single step has to cover and counts
    the twenty-four where a hypothesis fails and the implication is vacuous.
    """
    satisfying = tuple(profile for profile in PROFILES if _hypotheses_at(profile))
    return satisfying == EXPECTED_SATISFYING and len(satisfying) == 8


@theorem
def every_profile_meets_the_conclusion_from_the_three_hypotheses():
    """On all 32 profiles, if (C), (D) and (S) hold then the conclusion holds.

    This is the whole propositional implication.  The twenty-four profiles with a failed
    hypothesis are included and pass vacuously; the eight satisfying profiles are the ones
    Parts 4 and 5 walk through.
    """
    return all((not _hypotheses_at(profile)) or _conclusion_at(profile) for profile in PROFILES)


# ================================================================================================
# Part 4.  The single step, one hypothesis at a time, on every profile.
# ================================================================================================


@theorem
def c_gives_an_accepting_pair_at_every_profile():
    """(C) alone gives an accepting pair for a promise input: P and P -> A give A."""
    return all(
        (not (profile[IN_PROMISE] and _c_at(profile))) or profile[SOME_ACCEPTS]
        for profile in PROFILES
    )


@theorem
def d_gives_the_finite_stage_and_an_accepted_pair_at_every_profile():
    """(D) alone, from an accepting pair, gives the finite halt and the accepted return.

    A and A -> (H and R) give H and R.
    """
    return all(
        (not (profile[SOME_ACCEPTS] and _d_at(profile)))
        or (profile[HALTS_FINITE] and profile[RETURNED_ACCEPTED])
        for profile in PROFILES
    )


@theorem
def s_labels_the_returned_pair_at_every_profile():
    """(S) alone, at the returned accepted pair, gives the true label: R and R -> L give L."""
    return all(
        (not (profile[RETURNED_ACCEPTED] and _s_at(profile))) or profile[TRUE_LABEL]
        for profile in PROFILES
    )


@theorem
def the_single_step_holds_at_every_promise_profile():
    """The three applications chained: at a promise input, C gives A, D gives H and R, S
    gives L; so the promise input halts and carries the true kind.

    On all 32 profiles: if (C), (D), (S) and P hold, then H and L hold.  This is the single
    step of the micro-implication, stated as one chain rather than three separate facts.
    """
    return all(
        (not (_hypotheses_at(profile) and profile[IN_PROMISE]))
        or (profile[HALTS_FINITE] and profile[TRUE_LABEL])
        for profile in PROFILES
    )


# ================================================================================================
# Part 5.  Non-vacuity, exactness of the antecedents, and no hidden conclusion.
# ================================================================================================


@theorem
def a_promise_input_is_consistent_with_the_three_hypotheses():
    """The conjunction has a model: (P, A, H, R, L) all true satisfies (C), (D) and (S).

    So the implication is not vacuous, and the promise profile reaches the conclusion.
    """
    alive = (True, True, True, True, True)
    return (
        alive in PROFILES
        and _hypotheses_at(alive)
        and _conclusion_at(alive)
        and alive[IN_PROMISE]
        and alive[HALTS_FINITE]
        and alive[TRUE_LABEL]
    )


@theorem
def each_of_the_three_hypotheses_is_needed():
    """Dropping any one hypothesis admits a profile where the conclusion fails.

    Without S, the first witness satisfies (C) and (D) and returns a wrongly labelled pair.
    Without D, the second satisfies (C) and (S) and never halts.  Without C, the third
    satisfies (D) and (S) and has a promise input with no accepting pair.  In each the
    conclusion is false, so no hypothesis is redundant.
    """
    return (
        (not _s_at(WITNESS_WITHOUT_S))
        and _c_at(WITNESS_WITHOUT_S)
        and _d_at(WITNESS_WITHOUT_S)
        and (not _conclusion_at(WITNESS_WITHOUT_S))
        and (not _d_at(WITNESS_WITHOUT_D))
        and _c_at(WITNESS_WITHOUT_D)
        and _s_at(WITNESS_WITHOUT_D)
        and (not _conclusion_at(WITNESS_WITHOUT_D))
        and (not _c_at(WITNESS_WITHOUT_C))
        and _d_at(WITNESS_WITHOUT_C)
        and _s_at(WITNESS_WITHOUT_C)
        and (not _conclusion_at(WITNESS_WITHOUT_C))
    )


@theorem
def the_conclusion_is_not_among_the_three_hypotheses():
    """The conclusion is not one of the givens: on each witness the conclusion holds but a
    hypothesis fails.  So the conclusion is derived, not assumed.

    The first witness is not a promise input, so the conclusion holds and (C) holds, yet (S)
    fails.  The second satisfies (C) and (S) and the conclusion holds, yet (D) fails.  The
    third satisfies (D) and (S) and the conclusion holds, yet (C) fails.
    """
    return (
        _conclusion_at(CONCLUSION_WITHOUT_S)
        and (not _s_at(CONCLUSION_WITHOUT_S))
        and _c_at(CONCLUSION_WITHOUT_S)
        and _d_at(CONCLUSION_WITHOUT_S)
        and _conclusion_at(CONCLUSION_WITHOUT_D)
        and (not _d_at(CONCLUSION_WITHOUT_D))
        and _c_at(CONCLUSION_WITHOUT_D)
        and _s_at(CONCLUSION_WITHOUT_D)
        and _conclusion_at(CONCLUSION_WITHOUT_C)
        and (not _c_at(CONCLUSION_WITHOUT_C))
        and _d_at(CONCLUSION_WITHOUT_C)
        and _s_at(CONCLUSION_WITHOUT_C)
    )


# ================================================================================================
# Part 6.  An independent continuous form: the same chain over the unit cube.
# ================================================================================================

# Each atom as a real indicator in [0, 1]: p is [P], a is [A], h is [H], r is [R], ell is [L].
# Then p <= a is (C), a <= h * r is (D) (for indicators H and R their conjunction is h * r),
# and r <= ell is (S) at the returned pair.  The conclusion p <= h * ell follows by two
# monotone products.  This contains all 32 boolean profiles as the corner points, and it shows
# the step is monotone rather than a table coincidence.
_indicators = tuple(unknown(name) for name in ("p", "a", "h", "r", "ell"))
p, a, h, r, ell = _indicators


@theorem
def the_same_chain_holds_over_the_unit_cube():
    """On the unit cube, p <= a, a <= h * r and r <= ell give p <= h * ell.

    Taking the corner points p, a, h, r, ell in {0, 1} recovers the thirty-two profiles.
    """
    with given(
        p >= 0,
        p <= 1,
        a >= 0,
        a <= 1,
        h >= 0,
        h <= 1,
        r >= 0,
        r <= 1,
        ell >= 0,
        ell <= 1,
        p <= a,
        a <= h * r,
        r <= ell,
    ):
        return show(p <= h * ell)


# ================================================================================================
# Part 7.  The micro-implication in full.
# ================================================================================================


@theorem
def g0935():
    """The micro-implication g0935 in full.

    Antecedents: exactly (S), (D) and (C), carried at an arbitrary input as the three
    implications R -> L, A -> (H and R) and P -> A.  Conclusion: P -> (H and L), that is, a
    rational promise input makes D halt in finitely many operations with the true kind.

    The proof is the single step: C gives A; D gives H and R; S gives L.  It is checked on
    all 32 profiles, so every rational input is covered, and each hypothesis is shown needed.
    """
    return (
        the_thirty_two_profiles_are_all_the_truth_assignments()
        and the_three_hypotheses_hold_on_exactly_eight_profiles()
        and every_profile_meets_the_conclusion_from_the_three_hypotheses()
        and the_single_step_holds_at_every_promise_profile()
        and a_promise_input_is_consistent_with_the_three_hypotheses()
        and each_of_the_three_hypotheses_is_needed()
        and the_conclusion_is_not_among_the_three_hypotheses()
    )


# Prints:
#
#     P  A  H  R  L     (C)    (D)    (S)    conclusion
#     ------------------------------------------------
#     False  False  False  False  False     True   True   True   True    <- satisfies all three
#     False  False  False  False  True     True   True   True   True    <- satisfies all three
#     False  False  False  True  False     True   True   False  True
#     False  False  False  True  True     True   True   True   True    <- satisfies all three
#     False  False  True  False  False     True   True   True   True    <- satisfies all three
#     False  False  True  False  True     True   True   True   True    <- satisfies all three
#     False  False  True  True  False     True   True   False  True
#     False  False  True  True  True     True   True   True   True    <- satisfies all three
#     False  True  False  False  False     True   False  True   True
#     False  True  False  False  True     True   False  True   True
#     False  True  False  True  False     True   False  False  True
#     False  True  False  True  True     True   False  True   True
#     False  True  True  False  False     True   False  True   True
#     False  True  True  False  True     True   False  True   True
#     False  True  True  True  False     True   True   False  True
#     False  True  True  True  True     True   True   True   True    <- satisfies all three
#     True  False  False  False  False     False  True   True   False
#     True  False  False  False  True     False  True   True   False
#     True  False  False  True  False     False  True   False  False
#     True  False  False  True  True     False  True   True   False
#     True  False  True  False  False     False  True   True   False
#     True  False  True  False  True     False  True   True   True
#     True  False  True  True  False     False  True   False  False
#     True  False  True  True  True     False  True   True   True
#     True  True  False  False  False     True   False  True   False
#     True  True  False  False  True     True   False  True   False
#     True  True  False  True  False     True   False  False  False
#     True  True  False  True  True     True   False  True   False
#     True  True  True  False  False     True   False  True   False
#     True  True  True  False  True     True   False  True   True
#     True  True  True  True  False     True   True   False  False
#     True  True  True  True  True     True   True   True   True    <- satisfies all three
#
#     profiles satisfying (C), (D), (S): 8
#         (False, False, False, False, False)
#         (False, False, False, False, True)
#         (False, False, False, True, True)
#         (False, False, True, False, False)
#         (False, False, True, False, True)
#         (False, False, True, True, True)
#         (False, True, True, True, True)
#         (True, True, True, True, True)
@main
def print_the_truth_table():
    print("P  A  H  R  L     (C)    (D)    (S)    conclusion")
    print("------------------------------------------------")
    for profile in PROFILES:
        p_, a_, h_, r_, l_ = profile
        print(
            f"{p_!s:<1}  {a_!s:<1}  {h_!s:<1}  {r_!s:<1}  {l_!s:<1}     "
            f"{_c_at(profile)!s:<6} {_d_at(profile)!s:<6} {_s_at(profile)!s:<6} "
            f"{_conclusion_at(profile)!s:<6}"
            + ("  <- satisfies all three" if _hypotheses_at(profile) else "")
        )
    satisfying = tuple(profile for profile in PROFILES if _hypotheses_at(profile))
    print()
    print("profiles satisfying (C), (D), (S):", len(satisfying))
    for profile in satisfying:
        print("   ", profile)
