"""One induction over trips (leaf t1-invariant-set-induction of LEAF_B.md).

Joins by reading (no program checks them):
  1. The abstract statement is the hand proof in t1-invariant-set-induction.md. The
     flow, the sets K and the maps Phi are not modelled here. The steps below are
     only the arithmetic of the bookkeeping, shown with totum's `repeats`.
  2. `each` in a `repeats` is assumed, not shown. Below it is exactly what the leaves
     S, R and M must deliver for one trip (see the md, section 4). That they do is open.
  3. `the_induction_over_real_states` is the abstract argument on the flow, Theorems A
     and B of the md, sections 3.1 to 3.6. It is a hand proof, joined by reading (J-IND,
     in its docstring). Only its arithmetic step, T_n >= n tau0, is checked here.
     J-IND was read by an independent reviewer on 2026-12-16: each step of 3.1 to 3.6
     follows from hypotheses (a), (b), (b2), (c) and (d), which stay the open step
     `the_unseen_inputs_are_the_leaves`. The old step also named section 4; that section is
     a table, with no proof in it.
No outside source was read. Note 108 and LEAF_B.md section B were read in part.
"""

from totum import *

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
    """K a set of REAL states, Phi: K -> K, floor d on each trip, least trip time or a final
    trip, margin u >= u0 on K. Then the orbit of a rational x0 with chi_K(x0) true exists for
    all t >= 0, has every pair distance >= d, and, with D nonincreasing, at most D(u0).

    Checked here: T_n >= n tau0 (`the_time_reached_grows_with_the_number_of_trips`), the step
    of 3.3 that makes the trips cover all of time.

    Joined by reading (J-IND, a hand proof that no program checks; the flow, the continuation
    of solutions and the sets K are not modelled in totum). Theorem A of the md, from (a), (b),
    (b2), (c), (d) of its section 1. 3.1: y_0 = x0 is in K by (a); y_{k+1} = Phi(y_k) is in K
    by (d), while tau(y_k) is finite. 3.2: by induction on k, phi_{t_k}(x0) = y_k, with
    t_{k+1} = t_k + tau(y_k), by (b) on each trip and the group law of the autonomous flow.
    3.3: if the launches stop at N, tau(y_N) is infinite and (b) gives the flow on
    [t_N, infinity); else t_k >= k tau0 by (b2) and the line above, so t_k -> infinity and the
    trips cover [0, infinity). 3.5: each time lies in one trip, where (b) gives the floor d and
    (c) the diameter at most D(u(y_k)) <= D(u0), as u(y_k) >= u0 and D does not increase.
    3.6: Theorem B is the same with D(u_k) for D(u0). chi_K is run only at the rational x0.
    The hypotheses (a) to (d) are the open step `the_unseen_inputs_are_the_leaves`."""
    return the_time_reached_grows_with_the_number_of_trips()


@theorem
def the_unseen_inputs_are_the_leaves():
    """S (floor), R (return or bounded tail), M (invariance and margin) are not shown here."""
    return sorry(
        "OPEN: these are the leaves S, R, M of LEAF_B.md. This file only says what they must"
        " deliver; it proves none of them"
    )
