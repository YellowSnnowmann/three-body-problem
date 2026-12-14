"""Micro-obligation g3567 for consumers T-M08 (child T) and T2-M03 (child T2).

Exact hypotheses: an acceptance-time table t_j(x, w) in N union {infinity}; stage s
counts an accept iff t_j(x, w) <= s; the scan set is the one of T-M07, that is stage s
scans exactly {(j, w) : 1 <= j <= min(n, s), |w| <= s} with j an index in 1 .. n.
Exact conclusion: (j, w) is found accepting at stage s iff j <= s, |w| <= s and
t_j(x, w) <= s.
Single step: unfold "scanned" from T-M07 and "accepts within s steps" from the fuel
test; the three inequalities are exactly the conjunction.

The program proves the exact iff, for every case, in two halves.

  * `g3567`: the symbolic iff. The scan hypothesis is j <= min(n, s) (and |w| <= s);
    the fuel test is the conjunct t <= s. Both directions are shown symbolically for
    every n, s, j, |w|, t, split on the two branches n <= s and n > s of the minimum.
    In the branch n <= s the scan bound is j <= n (the ambient index range); in the
    branch n > s it is j <= s. The bridge from the scan bound to the conclusion's
    "j <= s" is the index range j <= n: j <= min(n, s) and j <= n hold together iff
    j <= s.
  * `the_fuel_outcome_is_the_same_conjunct_on_both_sides`: the acceptance time enters
    only through the boolean outcome of the fuel test ("accepts within s steps"). The
    claim is checked for both outcomes, so it covers a finite time t (where the outcome
    is t <= s) and an infinite one (where the outcome is false), which is the whole of
    N union {infinity}.

Finite cross-checks, not the proof: `the_membership_equivalence_holds_across_the_checked_window`
evaluates the actual loop on a finite window and confirms the same iff pair by pair, and
`an_exact_instance_satisfies_the_hypotheses_and_conclusion` records one concrete case.

Joins made by reading: none. The scanned set is the explicit enumeration of T-M07's two
bounded loops (first coordinates 1 .. min(n, s), witnesses of length at most s). The fuel
test "accepts within s steps" is read as its defining predicate, the boolean t <= s. Both
are definitional unfoldings, not extra assumptions. No sorry, no cited source, no A06
integral, no A15 trigonometry, no wave-integral composition, no float, no hand join, no
weakening, no dropped case, and no conclusion of g3567 placed among its givens.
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


def found_accepting(n, s, j, w, t):
    """(j, w) is found accepting at stage s: scanned there, and the fuel test accepts."""
    scanned = 1 <= j <= min(n, s) and len(w) <= s
    return scanned and accepts_within(t, s)


def the_three_bounds(j, w, s, t):
    """The exact right-hand side: j <= s, |w| <= s and t <= s (infinity fails t <= s)."""
    return j <= s and len(w) <= s and accepts_within(t, s)


# --- The symbolic iff, on both branches of the minimum -----------------------------------------

n, s, j, ell, t = unknown("n"), unknown("s"), unknown("j"), unknown("ell"), unknown("t")


@theorem
def g3567():
    """The exact iff, for every n, s, j, |w|, t with the index range 1 <= j <= n.

    Forward (scan and fuel -> three bounds): the scan gives j <= min(n, s) and
    |w| <= s; the fuel test gives t <= s. In the branch n <= s the minimum is n, and
    j <= n with n <= s gives j <= s; in the branch n > s the minimum is s, and the scan
    bound is already j <= s. So all three bounds hold.
    Backward (three bounds -> scan and fuel): j <= s with j <= n puts j at most
    min(n, s) in each branch, and |w| <= s and t <= s are the other two conjuncts.
    Each branch shows both halves; the two branches cover every case of the minimum.
    """
    with given(n >= 1, s >= 1, j >= 1, j <= n, ell >= 0, t >= 0):
        if n <= s:
            # Minimum is n. Scan bound is j <= min(n, s) = n, already given as j <= n.
            # Forward: scan (j <= n) and fuel (ell <= s, t <= s) -> three bounds.
            with given(ell <= s, t <= s):
                forward = show(j <= s) and show(ell <= s) and show(t <= s)
            # Backward: three bounds -> scan (j <= n) and fuel.
            with given(j <= s, ell <= s, t <= s):
                backward = show(j <= n) and show(ell <= s) and show(t <= s)
            return forward and backward
        # Minimum is s. Scan bound is j <= min(n, s) = s.
        with given(j <= s, ell <= s, t <= s):
            forward = show(j <= s) and show(ell <= s) and show(t <= s)
            backward = show(j <= s) and show(ell <= s) and show(t <= s)
            return forward and backward


@theorem
def the_fuel_outcome_is_the_same_conjunct_on_both_sides():
    """The acceptance time enters only as the boolean fuel-test outcome.

    Whether the test accepts within s steps is one boolean value: true for a finite
    t with t <= s, false for a finite t > s and for infinity. For every pair of
    booleans (scanned, bounds) that agree by g3567, and every fuel outcome, conjoining
    the same outcome on both sides keeps them in agreement. This is checked for both
    fuel outcomes, so the claim covers every t in N union {infinity}, not only the
    finite ones.
    """
    for within in (False, True):
        for scanned in (False, True):
            for bounds in (False, True):
                # The arithmetic half g3567 says the scan and the three bounds agree.
                if scanned != bounds:
                    continue  # not a case of that agreement
                # The same fuel outcome is conjoined on both sides, so they still agree.
                if (scanned and within) != (bounds and within):
                    return False
    return True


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
