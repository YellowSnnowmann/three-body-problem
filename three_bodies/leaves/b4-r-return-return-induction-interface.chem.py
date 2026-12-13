"""Lemma b4-r-return-return-induction-interface: the t1 induction and the RETURN interface.

The real-state argument -- the flow, the set K of launch states, the partial return map Phi and
the number of trips N -- is the complete hand proof in
`b4-r-return-return-induction-interface.md`.  chemlean does not model a flow of three bodies here.
What the program checks below is the arithmetic of that proof, in exact rational form and with no
`sorry`:

  1. with a least trip time tau0 > 0, the launch times cover every bound (t1 (b2)); the same
     induction that t1-invariant-set-induction.chem.py states, restated here for the interface;
  2. the distance sandwich of o1 Claim 1: |D - R| <= r gives R <= D + r and D <= R + r;
  3. the energy gap: with U = potential, e = -E > 0 and a > P / e, the nearest gap g is below a
     (this is m0-confinement-bound part (a), derived here from scratch);
  4. the section return at level S1 bounds the diameter by S1 + a (o1 Claim 1 at R = S1), so the
     R-section at S1 and the diameter section at S1 + a are one statement up to a;
  5. the Zeno alternative: trip times that shrink by half add up to less than 2 (t1 (D2)), which
     is why (b2) or a final trip is needed.

Joins by reading (no program checks them):
  - The flow, the group law and "a floored orbit on a bounded interval continues"
    (`only_a_collision_can_end_the_motion`).  As in t1, section 3.2.
  - The interface hypotheses (R) RETURN and (EX) no-final-exterior-leg, and the t1 inputs (a) to
    (d): these are the outputs of the leaves R, M0, S and M, stated in the md.  The program
    proves the implication from them; it does not prove them.
  - The outer-leg facts R'' < 0 and "beyond S1 the far body turns or goes out", read from
    fact_what_is_left; used only through m0-dichotomy-last-trip.md.

Sources read: t1-invariant-set-induction.md and .chem.py, o1-rational-peak-obstruction.md,
r2-g8-o-finite-cycle-rule.md, m0-dichotomy-last-trip.md, m0-confinement-bound.md,
r2-hypotheses-at-later-crossings.md, r2-g1-drift-hyperbolic-and-no-return.md,
B-NONH-AUDIT.md section 5, LEAF_B.md.  No outside paper.  No float run is used.
"""

from chemlean import *

# --- 1. with a least trip time, the trips cover all of time ----------------------------------

T, n = unknown("T"), unknown("n")
tau, tau0 = unknown("tau"), unknown("tau0", above=0)


@theorem
def the_trips_cover_all_time():
    """T_n >= n tau0.  With tau >= tau0 > 0 on every trip, T_n -> infinity: no Zeno gap, every
    time lies in some trip.  This is hypothesis (b2) delivered to the induction."""
    return repeats(
        [(T, T + tau), (n, n + 1)],
        start=[(T, 0), (n, 0)],
        keeps=[n * tau0 <= T],
        new=[tau],
        each=[tau >= tau0],
    )


# --- 2. the distance sandwich of o1 Claim 1 (arithmetic only) ----------------------------------

D = unknown("D", above=0)
R = unknown("R", above=0)
r = unknown("r", above=0)
a = unknown("a", above=0)


@theorem
def the_diameter_is_within_the_far_distance():
    """|D - R| <= r gives R <= D + r and D <= R + r.  Claim 1 of o1, triangle inequality only."""
    with given(r >= D - R, r >= R - D):
        return show(D + r >= R) and show(R + r >= D)


# --- 3. the energy gap: the nearest gap is below a = P / e (m0-confinement-bound (a)) ----------

P = unknown("P", above=0)
g = unknown("g", above=0)
e = unknown("e", above=0)
U = unknown("U", above=0)


@theorem
def the_smallest_gap_is_below_a():
    """U <= P / g (the potential is at most P over the smallest gap), U >= e = -E > 0, and
    P < a e.  Then g < a.  Derived from scratch (energy is T - U)."""
    with given(P / g >= U, e <= U, a * e > P, example=[U == 1, P == 2, g == 1, e == 1, a == 3]):
        return show(g < a)


# --- 4. the section return at level S1 bounds the diameter by S1 + a ---------------------------

S1 = unknown("S1", above=0)


@theorem
def the_section_return_bounds_the_diameter():
    """R <= S1, r < a and D <= R + r give D < S1 + a.  So a return to the R-section at S1 is a
    return to the diameter section at S1 + a (o1 Claim 1). The '+' a is the only gap between the
    R-convention and the D-convention."""
    with given(R <= S1, r < a, R + r >= D, example=[R == 5, S1 == 5, r == 1, a == 2, D == 6]):
        return show(S1 + a > D) and show(S1 + a >= D)


# --- 5. why (b2) or a final trip is needed (t1 (D2), the Zeno alternative) ----------------------

s, h = unknown("s"), unknown("h")


@theorem
def trip_times_that_halve_add_up_to_less_than_two():
    """tau_n = 2^-n: the sum is s_n = 2 - 2 h_n < 2 for every n.  So shrinking trips leave
    [2, infinity) uncovered, and (b2) -- or a final trip with tau = infinity -- is needed."""
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )
