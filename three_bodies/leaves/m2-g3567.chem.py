"""Micro-obligation g3567 for consumers T-M08 (child T) and T2-M03 (child T2).

Exact hypotheses: an acceptance-time table t_j(x, w) in N union {infinity}; stage s
counts an accept iff t_j(x, w) <= s; the scan set is the one of T-M07, that is stage s
scans exactly {(j, w) : 1 <= j <= min(n, s), |w| <= s} with j an index in 1 .. n.
Exact conclusion: (j, w) is found accepting at stage s iff j <= s, |w| <= s and
t_j(x, w) <= s.
Single step: unfold "scanned" from T-M07 and "accepts within s steps" from the fuel
test; the three inequalities are exactly the conjunction.

The program proves the exact iff for every acceptance time, split by its fuel outcome.

  * `the_scan_bound_is_the_stage_bound`: the arithmetic core alone, with no fuel test in
    it. It shows, in the two branches n <= s and n > s of the minimum, that the scan half
    `1 <= j <= min(n, s) and |w| <= s` is equivalent to `j <= s and |w| <= s`, for every
    n, s, j, |w| with n, s >= 1 and 1 <= j <= n.  So the core is proved independently of
    the fuel outcome, and covers both of its values.
  * `the_exact_iff_at_every_finite_acceptance_time`: the exact iff for every finite
    acceptance time t in N.  Where the fuel test accepts (`t <= s`) the argument is the
    arithmetic core with the same fuel conjunct `t <= s` on both sides; where it fails
    (`t > s`) both sides are false, and that is checked on the actual predicates
    `found_at_length` and `the_three_bounds_at_length` (the witness forms pass `len(w)` to
    them), not asserted in prose.
  * `the_exact_iff_at_an_infinite_acceptance_time`: the one infinite acceptance time is
    `None`.  The predicates are evaluated at it and both give `False`, so the iff holds.
  * `an_infinite_time_is_never_within_a_stage`: `accepts_within(None, s)` is `False` for
    every s >= 1, the local fact the previous theorem uses.

Finite cross-checks, not the proof: `the_membership_equivalence_holds_across_the_checked_window`
evaluates the actual loop on a finite window and confirms the same iff pair by pair, and
`an_exact_instance_satisfies_the_hypotheses_and_conclusion` records one concrete case.

Joins made by reading: one. A witness enters the scan only through its length: T-M07 bounds
`|w| <= s`, so `found_accepting` and `the_three_bounds` pass `len(w)` to their length forms
`found_at_length` and `the_three_bounds_at_length`. That is the scan set's own definition, not
an extra assumption. The fuel test "accepts within s steps" is read as its defining predicate,
the boolean `t <= s`, with `None` for infinity. No sorry, no cited source, no A06 integral, no
A15 trigonometry, no wave-integral composition, no float, no unlisted join, no weakening, no
dropped case, and no conclusion of g3567 placed among its givens.
"""

from chemlean import *

# --- The finite model: witnesses, scan, fuel test, found-accepting ------------------------------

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
    """The pairs stage s really scans: j = 1 .. min(n, s), then w in W_s in shortlex."""
    return [(j, w) for j in range(1, min(n, s) + 1) for w in witnesses(s)]


def accepts_within(t, s):
    """The fuel test: a finite acceptance time t accepts within s steps iff t <= s.

    `None` stands for infinity, which never accepts within any finite number of steps.
    """
    return t is not None and t <= s


def found_at_length(n, s, j, w_length, t):
    """(j, w) is found accepting at stage s, reading w only through |w|.

    The fuel test is written first so that a failing one settles the conjunction without
    consulting the scan; the value is that of the conjunction either way.
    """
    return accepts_within(t, s) and 1 <= j <= min(n, s) and w_length <= s


def the_three_bounds_at_length(j, w_length, s, t):
    """The exact right-hand side, reading |w|, with the fuel test first as above."""
    return accepts_within(t, s) and j <= s and w_length <= s


def found_accepting(n, s, j, w, t):
    """The same predicate on a witness, which the scan sees only through `len(w)`."""
    return found_at_length(n, s, j, len(w), t)


def the_three_bounds(j, w, s, t):
    """The right-hand side on a witness, which it sees only through `len(w)`."""
    return the_three_bounds_at_length(j, len(w), s, t)


# --- The arithmetic core alone, independent of the fuel test -----------------------------------

n, s, j, ell, t = (
    unknown("n", above=0),
    unknown("s", above=0),
    unknown("j", above=0),
    unknown("ell"),
    unknown("t"),
)


@theorem
def the_scan_bound_is_the_stage_bound():
    """For every n, s, j, |w| with n, s >= 1 and 1 <= j <= n:

        1 <= j <= min(n, s) and |w| <= s   iff   j <= s and |w| <= s.

    This is the arithmetic content of the iff, proved with no fuel test in it, so it holds
    for both outcomes of the fuel test.  The minimum has the two branches n <= s and n > s.
    """
    with given(n >= 1, s >= 1, j >= 1, j <= n, ell >= 0):
        if n <= s:
            # min(n, s) = n, so the scan bound is the index range j <= n.
            with given(j <= n, ell <= s):
                forward = show(j <= s) and show(ell <= s)
            with given(j <= s, ell <= s):
                backward = show(j <= n) and show(ell <= s)
            return forward and backward
        # min(n, s) = s, so the scan bound is already the conclusion's j <= s.
        with given(j <= s, ell <= s):
            forward = show(j <= s) and show(ell <= s)
            backward = show(j <= s) and show(ell <= s)
            return forward and backward


# --- The exact iff for every finite acceptance time, split by the fuel outcome ------------------


@theorem
def the_exact_iff_at_every_finite_acceptance_time():
    """The exact iff for every finite acceptance time t in N.

    Where the fuel test accepts, `t <= s`, the arithmetic core supplies the scan half iff
    the first two bounds, and the same conjunct `t <= s` is on both sides.  Where it fails,
    `t > s`, both the actual predicates are false.  Every path also checks the actual
    predicates `found_at_length` and `the_three_bounds_at_length` for equality on the case
    its block covers.
    """
    with given(n >= 1, s >= 1, j >= 1, j <= n, ell >= 0, t >= 0):
        if t <= s:
            # The fuel test accepts.  t <= s is the same conjunct on both sides.
            if n <= s:
                # min(n, s) = n: the scan half is j <= n and |w| <= s.
                with given(j <= n, ell <= s):
                    forward = show(j <= s) and show(ell <= s) and show(t <= s)
                    same = bool(found_at_length(n, s, j, ell, t)) == bool(
                        the_three_bounds_at_length(j, ell, s, t)
                    )
                with given(j <= s, ell <= s):
                    backward = show(j <= n) and show(ell <= s) and show(t <= s)
                    same = same and bool(found_at_length(n, s, j, ell, t)) == bool(
                        the_three_bounds_at_length(j, ell, s, t)
                    )
                return forward and backward and same
            # min(n, s) = s: the scan half is j <= s and |w| <= s.
            with given(j <= s, ell <= s):
                forward = show(j <= s) and show(ell <= s) and show(t <= s)
                backward = show(j <= s) and show(ell <= s) and show(t <= s)
                same = bool(found_at_length(n, s, j, ell, t)) == bool(
                    the_three_bounds_at_length(j, ell, s, t)
                )
                return forward and backward and same
        # The fuel test fails: t > s.  Both predicates are false, checked on them.
        return bool(found_at_length(n, s, j, ell, t)) == bool(
            the_three_bounds_at_length(j, ell, s, t)
        )


@theorem
def the_exact_iff_at_an_infinite_acceptance_time():
    """The one infinite acceptance time, `None`: both sides are false.

    `accepts_within(None, s)` is `False` for every stage, so both predicates return `False`
    without looking at the scan.  The equality is evaluated, not asserted.
    """
    with given(n >= 1, s >= 1, j >= 1, j <= n, ell >= 0):
        return found_at_length(n, s, j, ell, None) == the_three_bounds_at_length(j, ell, s, None)


@theorem
def an_infinite_time_is_never_within_a_stage():
    """`accepts_within(None, s)` is `False` for every s >= 1."""
    with given(s >= 1):
        return accepts_within(None, s) is False


# --- Finite cross-check of the loop, pair by pair ----------------------------------------------

TIMES = (None, *range(0, S_MAX + 3))  # include infinity and times beyond every stage


@theorem
def the_membership_equivalence_holds_across_the_checked_window():
    """For every n, s in the window, every index j and witness w, and every time t:

        (j, w) is found accepting at stage s  iff  j <= s, |w| <= s and t_j <= s,

    where infinity is `None` and fails t_j <= s. This is the same loop the symbolic
    theorems describe, evaluated exactly on the finite window.
    """
    for verifiers in range(1, N_MAX + 1):
        for stage in range(1, S_MAX + 1):
            for j in range(1, verifiers + 1):
                for w in witnesses(S_MAX + 1):
                    for time in TIMES:
                        left = found_accepting(verifiers, stage, j, w, time)
                        right = the_three_bounds(j, w, stage, time)
                        if left != right:
                            return False
    return True


@theorem
def the_scanned_first_coordinates_are_the_verifier_window():
    """The pairs scanned at stage s have first coordinates exactly 1 .. min(n, s)."""
    for verifiers in range(1, N_MAX + 1):
        for stage in range(1, S_MAX + 1):
            seen = {j for j, _ in scan(verifiers, stage)}
            if seen != set(range(1, min(verifiers, stage) + 1)):
                return False
    return True


# --- Non-vacuity: an exact instance ------------------------------------------------------------

N0, S0, J0 = 4, 2, 1
M0 = len(witnesses(S0))
K0 = min(N0, S0)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """n = 4, s = 2: min = 2, |W_s| = 7, 14 scanned pairs; one finds an acceptance at 1."""
    t0 = 1
    return (
        N0 >= 1
        and S0 >= 1
        and 1 <= J0 <= N0
        and M0 == 7
        and K0 == 2
        and len(scan(N0, S0)) == K0 * M0 == 14
        and accepts_within(t0, S0)
        and found_accepting(N0, S0, J0, "", t0)
        and the_three_bounds(J0, "", S0, t0)
    )


# Prints:
#
#     n = 4, s = 2: min = 2, |W_s| = 7, scanned pairs = 14
#
@main
def show_the_scan_window():
    """Print the two factors of the scan set at the exact instance."""
    print(f"n = {N0}, s = {S0}: min = {K0}, |W_s| = {M0}, scanned pairs = {len(scan(N0, S0))}")
