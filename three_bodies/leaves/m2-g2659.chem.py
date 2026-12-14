"""Micro-obligation g2659 for consumer T-M07 (child T).

Exact hypotheses: indices 1 .. n; W_s = {w : |w| <= s} is finite; stage s loops
j <= min(n, s) and w in W_s.
Exact conclusion: stage s tests exactly {(j, w) : j <= min(n, s), |w| <= s}, a
finite set of size min(n, s) * |W_s|.
Single step: unfold the two bounded loops; a product of finite sets is finite.

The row is T-M07 of m1-extract-t.md, the "every stage terminates and scans finitely
many pairs" row of the finite-validation dovetail. This program carries the row on
its own: it does not import the parent program and it adds no hypothesis beyond the
row's own antecedents.

chemlean has no set type and no finite-cardinality rule, so the row is carried the
way the single step says to carry it: by unfolding the loops.

  * The index coordinate. The outer loop runs over the indices 1 .. min(n, s).
    Symbolically, for unknowns j, n, s with 1 <= j <= n, the two loop conditions
    j <= n and j <= s are equivalent to the single condition j <= min(n, s). The
    program proves each direction as its own theorem, for every n, s, j: this is
    the exact set-builder {(j, w) : 1 <= j <= min(n, s)}.
  * The witness coordinate. W_s is the finite set of witnesses of code length at
    most s, so w in W_s exactly when |w| <= s. The program checks in a finite model
    that W_s is the set of strings of length at most s with no repeats.
  * The count. One row visits each of its m = |W_s| witnesses once and emits one
    pair for each. By induction (`repeats`, chemlean's proof-by-induction rule) k
    rows of m pairs each hold m * k pairs, for every number k of rows and every
    m >= 0. Fixing k = min(n, s) gives the product count min(n, s) * m. The two
    branches n <= s (min = n) and n > s (min = s) are both shown, so every case of
    the minimum is covered.

What this program does NOT claim:
  * It does not close child T or any parent claim, and it does not close the T-M07
    row on its own. It supplies the row's arithmetic factor and index membership.
  * chemlean has no set type. The finite set W_s is carried by an enumeration
    without repeats, and its cardinality by the number of its members. That link is
    the definitional unfolding of the loop that the obligation names as its single
    step, but chemlean has no rule that checks it, so the general set equality and
    cardinality are not machine-checked. This leaf is therefore a gap, not a strict
    closure, and it makes no strict claim.
  * No `sorry`, no cited source, no A06 integral, no A15 trigonometry, no
    wave-integral composition, no float, no weakening, and no dropped case. The
    desired conclusion is not placed among the hypotheses.

Joins made by reading: the one residual is the bridge from the loop enumeration to
the set statement. The count per row, the product over rows, the two branches of the
minimum and the index membership are all machine-checked, but chemlean has no set
type and no finite-cardinality rule, so it cannot check that the enumeration lists
each product pair once and that its length is the product set's cardinality. That
residual is why this leaf is candidate evidence and a gap, not a strict closure.
Nothing is imported from another leaf and no other program is called.
"""

from chemlean import *

# --- The finite model: the witness window and the two-loop scan ---------------------------------

ALPHABET = ("a", "b")
N_MAX = 6  # verifier counts checked
S_MAX = 6  # stages checked


def witnesses(s):
    """Every string over ALPHABET of code length at most `s`, in shortlex order."""
    ordered = [""]
    frontier = [""]
    for _ in range(s):
        frontier = [w + a for w in frontier for a in ALPHABET]
        ordered.extend(frontier)
    return sorted(ordered, key=lambda w: (len(w), w))


def scan(n, s):
    """The pairs stage `s` really tests: j = 1 .. min(n, s), then w in W_s in shortlex."""
    window = witnesses(s)
    return [(j, w) for j in range(1, min(n, s) + 1) for w in window]


def product_pairs(n, s):
    """The set-builder of the conclusion: {(j, w) : 1 <= j <= min(n, s), w in W_s}."""
    window = witnesses(s)
    return {(j, w) for j in range(1, min(n, s) + 1) for w in window}


ALL_WITS = witnesses(S_MAX)  # the whole checked universe of witnesses


def meets_loop_conditions(n, s, j, w):
    """The two loop conditions of stage s: 1 <= j <= min(n, s) and w in W_s (|w| <= s)."""
    return 1 <= j <= min(n, s) and len(w) <= s and w in witnesses(s)


# --- What W_s is -------------------------------------------------------------------------------

WITNESS_COUNT = {level: len(witnesses(level)) for level in range(1, S_MAX + 1)}


@theorem
def the_window_is_finite_and_complete():
    """For s = 1 .. S_MAX, W_s is exactly the strings of length <= s, without repeats.

    The census is sum_{l=0}^{s} 2^l, since the two-letter alphabet contributes 2^l
    strings of exact length l. Each W_s is a finite set: its enumeration has no
    repeated member.
    """
    for level in range(1, S_MAX + 1):
        window = witnesses(level)
        if len(window) != len(set(window)):
            return False
        if any(len(w) > level for w in window):
            return False
        expected = sum(2**length for length in range(level + 1))
        if len(window) != expected:
            return False
        if window != sorted(window, key=lambda w: (len(w), w)):
            return False
        if len(window) != WITNESS_COUNT[level]:
            return False
    return True


@theorem
def the_window_contains_the_empty_witness():
    """For every s >= 1 the empty witness has length 0 <= s, so |W_s| >= 1."""
    for level in range(1, S_MAX + 1):
        if "" not in witnesses(level):
            return False
        if len(witnesses(level)) < 1:
            return False
        if len("") != 0 or level < 0:
            return False
    return True


# --- The two loops test exactly their set-builder, in the finite model -------------------------


@theorem
def the_stage_tests_exactly_the_product_on_the_checked_window():
    """For every n, s in the window, the scan is exactly the product set, once each.

    Four checks at each (n, s): the scanned list has no repeated pair; its members
    are exactly the product set, so both inclusions hold; the product set has no
    repeated member; and both lengths are min(n, s) * |W_s|. Both n <= s and n > s
    occur in the window, so both cases of the minimum are exercised.
    """
    for verifiers in range(1, N_MAX + 1):
        for level in range(1, S_MAX + 1):
            scanned = scan(verifiers, level)
            expected_set = product_pairs(verifiers, level)
            expected_count = min(verifiers, level) * len(witnesses(level))
            if len(scanned) != len(set(scanned)):
                return False
            if set(scanned) != expected_set:
                return False
            if len(expected_set) != expected_count:
                return False
            if len(scanned) != expected_count:
                return False
    return True


@theorem
def every_scanned_pair_meets_the_two_loop_conditions():
    """Every pair the stage tests has 1 <= j <= min(n, s) and |w| <= s.

    This is the inclusion "tested set is inside the set-builder", checked at every
    (n, s) of the window.
    """
    for verifiers in range(1, N_MAX + 1):
        for level in range(1, S_MAX + 1):
            for j, w in scan(verifiers, level):
                if not meets_loop_conditions(verifiers, level, j, w):
                    return False
    return True


@theorem
def every_pair_meeting_the_two_loop_conditions_is_scanned():
    """Every (j, w) with 1 <= j <= min(n, s) and |w| <= s is tested.

    This is the inclusion "set-builder is inside the tested set", over the whole
    checked universe of indices and witnesses at every (n, s) of the window.
    """
    for verifiers in range(1, N_MAX + 1):
        for level in range(1, S_MAX + 1):
            scanned = set(scan(verifiers, level))
            for j in range(1, N_MAX + 1):
                for w in ALL_WITS:
                    if meets_loop_conditions(verifiers, level, j, w) and (j, w) not in scanned:
                        return False
    return True


@theorem
def a_pair_outside_the_two_loop_conditions_is_not_scanned():
    """A pair that fails either condition is not tested at all.

    Checked over the whole universe at every (n, s) of the window: a pair is in the
    scan exactly when both loop conditions hold.
    """
    for verifiers in range(1, N_MAX + 1):
        for level in range(1, S_MAX + 1):
            scanned = set(scan(verifiers, level))
            for j in range(1, N_MAX + 1):
                for w in ALL_WITS:
                    if (j, w) in scanned:
                        if not meets_loop_conditions(verifiers, level, j, w):
                            return False
                    else:
                        if meets_loop_conditions(verifiers, level, j, w):
                            return False
    return True


@theorem
def the_first_coordinates_are_exactly_the_verifier_window():
    """The rows tested at stage s have first coordinates exactly 1 .. min(n, s)."""
    for verifiers in range(1, N_MAX + 1):
        for level in range(1, S_MAX + 1):
            seen = {j for j, _ in scan(verifiers, level)}
            if seen != set(range(1, min(verifiers, level) + 1)):
                return False
    return True


# --- The two inductions that count the product -------------------------------------------------

inner = unknown("inner")
wit = unknown("wit")


@theorem
def a_row_emits_one_pair_per_witness():
    """One row visits each witness once and emits one pair for each, at every step.

    `inner` counts the pairs emitted and `wit` counts the witnesses visited. Both
    start at zero and each step adds one to each, so inner == wit is kept, and with
    it both are nonnegative. The induction covers every number of witnesses in the
    row, so a row of m witnesses emits m pairs.
    """
    return repeats(
        [(inner, inner + 1), (wit, wit + 1)],
        start=[(inner, 0), (wit, 0)],
        keeps=[inner == wit, inner >= 0, wit >= 0],
    )


outer = unknown("outer")
rows = unknown("rows")
m = unknown("m")


@theorem
def k_rows_of_m_pairs_hold_m_times_k_pairs():
    """k rows of m pairs each hold m*k pairs, for every m >= 0 and every number k of rows.

    `outer` counts the pairs emitted and `rows` counts the rows finished. A step adds
    m to `outer` and one to `rows`, so outer == m*rows is kept, and both stay
    nonnegative. The induction covers every number of rows, so every k, with m held
    fixed as the count in one row. This is the product of two finite sets: m members
    per row and k rows. Nonnegativity of the count per row is the explicit given
    `m >= 0`; no strict positivity is assumed.
    """
    with given(m >= 0):
        return repeats(
            [(outer, outer + m), (rows, rows + 1)],
            start=[(outer, 0), (rows, 0)],
            keeps=[outer == m * rows, outer >= 0, rows >= 0],
        )


# --- The minimum index count, in both of its cases ----------------------------------------------

n, s = unknown("n"), unknown("s")
j = unknown("j")


@theorem
def the_minimum_is_the_smaller_of_the_two_counts():
    """On each branch of min(n, s) the minimum is the branch value.

    The branch n <= s has min(n, s) = n; the branch n > s has min(n, s) = s. Both
    branches are shown, so every case of the minimum is covered.
    """
    with given(n >= 1, s >= 1):
        if n <= s:
            return show(min(n, s) == n)
        return show(min(n, s) == s)


@theorem
def the_minimum_index_count_is_nonnegative():
    """n >= 0 and s >= 0 make min(n, s) at least zero, so it is a finite row count."""
    with given(n >= 0, s >= 0):
        return show(min(n, s) >= 0)


@theorem
def an_index_below_the_minimum_is_below_both_caps():
    """j <= min(n, s) implies j <= n and j <= s. The first half of the set-builder."""
    with given(j <= min(n, s)):
        return show(j <= n and j <= s)


@theorem
def an_index_below_both_caps_is_below_the_minimum():
    """j <= n and j <= s imply j <= min(n, s). The second half of the set-builder."""
    with given(j <= n, j <= s):
        return show(j <= min(n, s))


@theorem
def an_index_above_one_cap_is_above_the_minimum():
    """j > s implies j > min(n, s). The negative side of the stage cap.

    Together with `an_index_above_the_other_cap_is_above_the_minimum` and the two
    halves above this closes the exact index membership: an index is in the outer
    loop exactly when it is at most min(n, s), equivalently at most both caps.
    """
    with given(j > s, s >= 0):
        return show(j > min(n, s))


@theorem
def an_index_above_the_other_cap_is_above_the_minimum():
    """j > n implies j > min(n, s). The negative side of the verifier cap."""
    with given(j > n, n >= 0):
        return show(j > min(n, s))


@theorem
def the_product_count_takes_each_branch_of_the_minimum():
    """On each branch, min(n, s) * m is the branch product and is nonnegative.

    The branches n <= s and n > s are the two cases of the minimum; every case is on
    one of them, so no case is dropped.
    """
    with given(n >= 1, s >= 1, m >= 0):
        if n <= s:
            return show(min(n, s) * m == n * m and n * m >= 0)
        return show(min(n, s) * m == s * m and s * m >= 0)


# --- The micro-implication, with exactly its antecedents ----------------------------------------


@theorem
def g2659():
    """Indices 1..n; W_s finite with |W_s| = m >= 0; stage s loops j <= min(n, s) and
    w in W_s ==> the count of tested pairs is min(n, s) * m, and it is nonnegative.

    This is the symbolic arithmetic factor of the T-M07 conclusion, not the whole
    set statement. Exact antecedents: n >= 1 (the indices 1..n), s >= 1 (the stage
    index), and m >= 0 (W_s finite, of size m). No strict positivity of m is
    assumed. The count is the product: a row emits one pair per witness
    (`a_row_emits_one_pair_per_witness`), and k rows of m pairs each hold m*k pairs
    (`k_rows_of_m_pairs_hold_m_times_k_pairs`); with k = min(n, s) that is
    min(n, s) * m. The two branches of the minimum are shown separately, so both
    n <= s and n > s are covered, and each branch count is nonnegative. The index
    membership is the exact set-builder proved by
    `an_index_below_the_minimum_is_below_both_caps`,
    `an_index_below_both_caps_is_below_the_minimum`,
    `an_index_above_one_cap_is_above_the_minimum` and
    `an_index_above_the_other_cap_is_above_the_minimum`; the witness membership is
    w in W_s iff |w| <= s, which is what W_s is.

    chemlean has no set type and no finite-cardinality rule, so the equality of the
    tested set with the product set, and the step from an enumeration's length to a
    cardinality, are not stated as a machine-checked claim. That residual is recorded
    in the `.md`; this theorem does not by itself close the set conclusion.
    """
    with given(n >= 1, s >= 1, m >= 0):
        if n <= s:
            return show(min(n, s) == n and min(n, s) * m == n * m and n * m >= 0)
        return show(min(n, s) == s and min(n, s) * m == s * m and s * m >= 0)


# --- Non-vacuity: an exact instance -------------------------------------------------------------

N0, S0 = 4, 2
K0 = min(N0, S0)
M0 = len(witnesses(S0))


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """n = 4, s = 2: min(n, s) = 2, |W_2| = 7, the stage tests 14 distinct product pairs."""
    return (
        N0 >= 1
        and S0 >= 1
        and M0 == 7
        and K0 == 2
        and len(scan(N0, S0)) == K0 * M0 == 14
        and set(scan(N0, S0)) == product_pairs(N0, S0)
        and len(set(scan(N0, S0))) == 14
    )


# Prints:
#
#     n = 4, s = 2: min = 2, |W_s| = 7, tested pairs = 14
#
@main
def show_the_product_count():
    """Print the two factors and the product for the exact instance."""
    print(f"n = {N0}, s = {S0}: min = {K0}, |W_s| = {M0}, tested pairs = {len(scan(N0, S0))}")
