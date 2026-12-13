"""One induction over trips (leaf t1-invariant-set-induction of LEAF_B.md).

Joins by reading (no program checks them):
  1. The abstract statement is the hand proof in t1-invariant-set-induction.md. The
     flow, the sets K and the maps Phi are not modelled here. The steps below are
     only the arithmetic of the bookkeeping, shown with chemlean's `repeats`.
  2. `each` in a `repeats` is assumed, not shown. Below it is exactly what the leaves
     S, R and M must deliver for one trip (see the md, section 4). That they do is open.
  3. `the_induction_over_real_states` is a named sorry: it stands for the whole
     abstract argument on the flow.
No outside source was read. Note 108 and LEAF_B.md section B were read in part.
"""

from chemlean import *

# --- bookkeeping 1: with a least trip time, the trips cover all of time -----------------

T, n = unknown("T"), unknown("n")
tau, tau0 = unknown("tau"), unknown("tau0", above=0)


@theorem
def the_time_reached_grows_with_the_number_of_trips():
    """T_n >= n tau0. So T_n -> infinity: no Zeno gap, every time lies in some trip."""
    return repeats(
        [(T, T + tau), (n, n + 1)],
        start=[(T, 0), (n, 0)],
        keeps=[T >= n * tau0],
        new=[tau],
        each=[tau >= tau0],  # delivered by S/R (a least trip time): hypothesis (b2)
    )


# --- bookkeeping 2: trip times that shrink can add up to a finite time ------------------

s, h = unknown("s"), unknown("h")


@theorem
def trip_times_that_halve_add_up_to_less_than_two():
    """tau_n = 2^-n: the sum is s_n = 2 - 2 h_n < 2 for every n. This is why (b2) is needed."""
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


# --- the abstract statement -------------------------------------------------------------


@theorem
def the_induction_over_real_states():
    """OPEN as a program; shown by hand in the md. K a set of REAL states, Phi: K -> K,
    floor d on each trip, least trip time or a final trip, margin u >= u0 on K."""
    return sorry(
        "hand join: sections 3 and 4 of t1-invariant-set-induction.md. Induction on the trip"
        " index over real states, chi_K evaluated only at the rational start. The flow, the"
        " continuation of solutions and the sets K are not modelled in chemlean here"
    )


@theorem
def the_unseen_inputs_are_the_leaves():
    """S (floor), R (return or bounded tail), M (invariance and margin) are not shown here."""
    return sorry(
        "OPEN: these are the leaves S, R, M of LEAF_B.md. This file only says what they must"
        " deliver; it proves none of them"
    )
