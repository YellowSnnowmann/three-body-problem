"""Bookkeeping behind r2-g4-ledger-L3-p1-launch-finite-chain.md (reduction).

Joins by reading (no program checks them):
  1. The flow, the crossings, L1 (enclosure to the next outward crossing) and L2 (admission)
     are not modelled. Their one-step output is the `each` of a `repeats` below: assumed,
     not shown. That L1 and L2 can deliver it is open (they are other leaves of round 2).
  2. The abstract soundness statement is the hand proof in the md (section 3). It is the
     named sorry `the_chain_claim_on_real_orbits`.
  3. Sources: LEAF_B.md (P1 row) and t1-hypothesis-ledger.md section 5 and 6: read.
     p1-certified-prefix.md: header only. Nothing here rests on an unread source.
"""

from chemlean import *

e, n, adm, tau = (unknown(s) for s in ("e", "n", "adm", "tau"))


@theorem
def a_chain_of_steps_admits_exactly_its_launches_and_moves_time_forward():
    """Each step has the next crossing strictly later (tau > 0, from the ordered witness times) and admits one
    launch. After n steps: n launches admitted, one per step, and the end time e >= 0. The
    count is the witness length k = n; no bound on n is used."""
    return repeats(
        [(e, e + tau), (n, n + 1), (adm, adm + 1)],
        start=[(e, 0), (n, 0), (adm, 0)],
        keeps=[adm == n, e >= 0],
        new=[tau],
        each=[tau > 0],  # delivered by the strictly ordered witness times (t_{i-1} < t_i)
    )


s, h = unknown("s"), unknown("h")


@theorem
def the_length_of_a_chain_is_not_bounded_by_the_time_it_reaches():
    """If trip times may shrink (tau_i = 2^-i), n steps reach only s_n < 2. So a finite
    time t_k does not bound k, and k cannot be fixed in advance. It is part of the witness."""
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


@theorem
def a_chain_with_a_least_trip_time_has_length_at_most_time_over_that_time():
    """If every step takes at least tau0 > 0 then e >= n tau0, so n <= e / tau0. This is the
    only case where k is bounded by t_k. It needs a least trip time (hypothesis, not shown)."""
    tau0 = unknown("tau0", above=0)
    return repeats(
        [(e, e + tau), (n, n + 1)],
        start=[(e, 0), (n, 0)],
        keeps=[e >= n * tau0],
        new=[tau],
        each=[tau >= tau0],
    )


@theorem
def the_chain_claim_on_real_orbits():
    """OPEN as a program; shown by hand in the md, section 3. Induction on i over the true
    orbit of x: enclosure of [0, t_i], all launches up to i admitted, from L1 and L2."""
    return sorry(
        "hand join: section 3 of the md. Concatenation of validated enclosures of the true"
        " flow, with L1 and L2 as hypotheses. The flow and the admitted set are not modelled"
    )


@theorem
def l1_and_l2_themselves():
    """Not shown here. They are other leaves of round 2 (class L)."""
    return sorry(
        "OPEN: L1 (validated enclosure to the next outward crossing, with existence) and L2"
        " (admission of that crossing) are hypotheses of this lemma, not results of it"
    )
