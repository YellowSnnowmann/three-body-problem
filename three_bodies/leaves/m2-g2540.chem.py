"""Micro-obligation g2540 for consumer T2-M01 (child T2).

Canonical micro-obligation g2540, serving child `T2` (the `T2-M01` row of
`m1-extract-t2.md`, "stage finiteness"). Exact hypotheses: n >= 1; s >= 1;
W_s = {w : |w| <= s} is finite; stage s loops j = 1 .. min(n, s) and, for each j,
w in W_s. Exact conclusion: stage s tests exactly
{(j, w) : 1 <= j <= min(n, s), w in W_s}, a finite set of size
min(n, s) * |W_s|. Single step: unfold the two bounded loops; a product of two
finite sets is finite, and its cardinality is the product.

What this program checks, exactly, under the stated assumptions:
  * `a_row_enumerates_one_pair_per_witness`: by induction (`repeats`), scanning the
    witnesses of one row one at a time yields one pair per witness, at every step.
  * `k_rows_add_m_pairs_each`: by induction (`repeats`), k rows of m pairs each add
    up to m*k pairs, for every number k of rows and every pair count m >= 0 per row.
    Together these two count the rectangular enumeration; the step from that count to
    the set's cardinality is the join below.
  * `the_minimum_index_count_is_positive`: n >= 1 and s >= 1 make min(n, s) >= 1.
  * `the_product_count_takes_each_branch_of_the_minimum`: in each of the two cases
    n <= s and n > s, min(n, s) * m is the branch product n*m or s*m and is
    nonnegative. Every case of the minimum is on one of the two paths.
  * `the_window_is_finite_and_complete`: in the finite model, W_s over the two-letter
    alphabet is exactly the set of strings of length at most s, has no repeats, and
    has the expected finite census sum_{l=0}^{s} 2^l.
  * `the_stage_tests_exactly_the_product_on_the_checked_window`: for every n, s in the
    checked window, the list the stage actually scans equals the product set, has no
    repeated pair, and its length is min(n, s) * |W_s|.
  * `g2540`: the arithmetic factor of the symbolic implication, with exactly the
    antecedents n >= 1, s >= 1 and a finite witness window of size m >= 0. The set
    statement itself is carried by the enumeration and is not machine-checked.

What this program does NOT claim:
  * It does not close T2 or any parent claim. It supplies only the T2-M01 row.
  * chemlean has no set type and no finite-cardinality rule. A finite set is carried
    here by its explicit enumeration, and its cardinality by the length of that
    enumeration. The links "the enumeration of a finite set lists each member once"
    and "the length of that enumeration is the cardinality" are the definitional
    unfolding of the loops and of finiteness; they are not a separate chemlean rule,
    so this leaf does not self-declare a strict closure. `g2540` checks only the
    arithmetic factor of the conclusion (the minimum and the product), not the set
    statement itself.
  * No `sorry`, no cited source, no A06 integral, no A15 trigonometry, no
    wave-integral composition, no float, no weakening, and no dropped case.

Joins by reading: one. The step from the counted enumerations to the set statement --
"the scan lists exactly the product set, once per pair, so its length is that set's
cardinality" -- is read off the two bounded loops and `W_s` being a set. No chemlean
rule checks it. It is the obligation's stated single step, and it is the join that
keeps this leaf at candidate evidence. The window W_s = {w : |w| <= s} is modelled by
its concrete enumeration over a two-letter alphabet and, in the symbolic part, by its
count m >= 0. Nothing is imported from another leaf and no other program is called.
"""

from chemlean import *

# --- The finite model's alphabet and checked window ---------------------------------------------

ALPHABET = ("a", "b")
N_MAX = 6  # verifier counts checked
S_MAX = 6  # stages checked


def witnesses(s):
    """All strings over ALPHABET of code length at most s, in shortlex order."""
    ordered = [""]
    frontier = [""]
    for _ in range(s):
        frontier = [w + a for w in frontier for a in ALPHABET]
        ordered.extend(frontier)
    return sorted(ordered, key=lambda w: (len(w), w))


def scan(n, s):
    """The pairs stage s really scans: j ascending, and each j with w in W_s in shortlex."""
    window = witnesses(s)
    return [(j, w) for j in range(1, min(n, s) + 1) for w in window]


def product_pairs(n, s):
    """The set {(j, w) : 1 <= j <= min(n, s), w in W_s}."""
    window = witnesses(s)
    return {(j, w) for j in range(1, min(n, s) + 1) for w in window}


# --- The two inductions that count the product --------------------------------------------------

inner = unknown("inner")
wit = unknown("wit")


@theorem
def a_row_enumerates_one_pair_per_witness():
    """Scanning one row witness by witness gives one pair per witness, at every step.

    `inner` counts the pairs emitted and `wit` counts the witnesses visited. Both
    start at zero and each step adds one to each, so inner == wit is kept, and with
    it both are nonnegative. Induction covers every number of witnesses in the row.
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
def k_rows_add_m_pairs_each():
    """k rows of m pairs each hold m*k pairs, for every number k of rows.

    `outer` counts the pairs emitted and `rows` counts the rows finished. A step
    adds m to `outer` and one to `rows`, so outer == m*rows is kept, and both stay
    nonnegative once m >= 0 is given. The induction covers every number of rows, so
    every k, with m held fixed as the count in one row. `m >= 0` is the exact bound
    on the size of a finite window; it is not nonemptiness.
    """
    with given(m >= 0):
        return repeats(
            [(outer, outer + m), (rows, rows + 1)],
            start=[(outer, 0), (rows, 0)],
            keeps=[outer == m * rows, outer >= 0, rows >= 0],
        )


# --- The minimum index count, in both of its cases ----------------------------------------------

n, s = unknown("n"), unknown("s")


@theorem
def the_minimum_index_count_is_positive():
    """n >= 1 and s >= 1 make min(n, s) at least one.

    Both branches of min(n, s) are the smaller of two numbers at least one.
    """
    with given(n >= 1, s >= 1):
        return show(min(n, s) >= 1)


@theorem
def the_product_count_takes_each_branch_of_the_minimum():
    """In each case of min(n, s), min(n, s) * m is the branch product and is nonnegative.

    The two paths are n <= s, where min(n, s) = n, and n > s, where min(n, s) = s.
    Every case of the minimum is on one of them, so no case is dropped.
    """
    with given(n >= 1, s >= 1, m >= 0):
        if n <= s:
            return show(min(n, s) == n and min(n, s) * m == n * m and n * m >= 0)
        return show(min(n, s) == s and min(n, s) * m == s * m and s * m >= 0)


# --- The finite model: W_s is exactly the bounded-length strings --------------------------------

WITNESS_COUNT = {level: len(witnesses(level)) for level in range(1, S_MAX + 1)}


@theorem
def the_window_is_finite_and_complete():
    """For s = 1 .. S_MAX, W_s is exactly the strings of length <= s, without repeats.

    The census is the finite sum sum_{l=0}^{s} 2^l, because the two-letter alphabet
    contributes 2^l strings of exact length l. Each W_s is a finite set: its
    enumeration has no repeated member.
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


# --- The exact scan on the checked window -------------------------------------------------------


@theorem
def the_stage_tests_exactly_the_product_on_the_checked_window():
    """For every n, s in the window, the stage scans exactly the product set, once each.

    Three checks at each (n, s): the scanned list has no repeated pair; its members
    are exactly the product set, so both inclusions hold; and its length is
    min(n, s) * |W_s|. Every n has both n <= s and n > s instances in the window, so
    both cases of the minimum are exercised.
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
            if len(scanned) != expected_count:
                return False
            if len(expected_set) != expected_count:
                return False
    return True


@theorem
def the_first_coordinates_are_exactly_the_verifier_window():
    """The rows scanned at stage s have first coordinates exactly 1 .. min(n, s)."""
    for verifiers in range(1, N_MAX + 1):
        for level in range(1, S_MAX + 1):
            seen = {j for j, _ in scan(verifiers, level)}
            if seen != set(range(1, min(verifiers, level) + 1)):
                return False
    return True


@theorem
def the_window_contains_the_empty_witness():
    """For every s >= 1, the empty witness has length 0 <= s, so |W_s| >= 1."""
    for level in range(1, S_MAX + 1):
        if "" not in witnesses(level):
            return False
        if len(witnesses(level)) < 1:
            return False
        if len("") != 0 or level < 0:
            return False
    return True


# --- The micro-implication, with exactly its antecedents ----------------------------------------


@theorem
def g2540():
    """n >= 1; s >= 1; W_s = {w : |w| <= s} finite, |W_s| = m >= 0; stage s loops
    j = 1 .. min(n, s) and w in W_s  ==>  the tested set has size min(n, s) * m.

    The induction `k_rows_add_m_pairs_each` gives m pairs per row and m*k pairs over
    any k rows; `a_row_enumerates_one_pair_per_witness` gives m pairs in a row of m
    witnesses. Between them they count the enumeration after any number of rows. This
    theorem checks the arithmetic factor of the conclusion: on both branches of the
    minimum, the size min(n, s) * m is the branch product n*m or s*m and is
    nonnegative. The two paths cover every case of the minimum.

    What this theorem does not check is the reading that the counted enumeration is
    exactly the tested set, so that its length is that set's cardinality. That is the
    obligation's single definitional step, and it is the join said at the top. The
    given is exactly `n >= 1`, `s >= 1`, `m >= 0`: the count of a finite window, at
    least zero and possibly zero here. Nonemptiness (`|W_s| >= 1`, from the empty
    witness under `s >= 1`) is not assumed or used.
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
    """n = 4, s = 2: min(n, s) = 2, |W_2| = 7, the stage scans 14 distinct product pairs."""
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
#     n = 4, s = 2: min = 2, |W_s| = 7, scanned pairs = 14
#
@main
def show_the_product_count():
    """Print the two factors and the product for the exact instance."""
    print(f"n = {N0}, s = {S0}: min = {K0}, |W_s| = {M0}, scanned pairs = {len(scan(N0, S0))}")
