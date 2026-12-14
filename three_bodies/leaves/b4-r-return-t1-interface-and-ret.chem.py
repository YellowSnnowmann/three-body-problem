"""Arithmetic and case logic of b4-r-return-t1-interface-and-ret.md.

Setting: masses m_i > 0, gravity G > 0, total energy E < 0, hit distance d > 0, and NOHIT(d)
on [0, infinity), so the motion is global.  D(t) is the diameter (largest gap), r(t) the
smallest gap, S1 the end-state section.  Beyond S1 one body is far, at distance R from the
mass centre of a strictly nearest pair of gap r; R is C^2 with R'' < 0 (a hand join).  With
e = -E, P = sum_{i<j} m_i m_j and a = 2P/e, every gap is r <= P/e < a, and |D - R| <= r, so
D < R + a.  A trip is a maximal interval of {R > S1}; a launch is a section start of a trip
(or the opening leg at t = 0 when R(0) > S1).  tau(y) is the time from the launch y to the
next launch (infinity when there is none).

What this program CHECKS, exactly (symbolic unknowns, no floats):

  1. (b2): with a least trip time tau0 > 0 the launch times T_n >= n tau0 pass every bound.
  2. the Zeno alternative (t1 D2): trip times that halve add up to less than 2.
  3. the distance sandwich of o1 Claim 1: |D - R| <= r gives R <= D + r and D <= R + r.
  4. the energy gap: the smallest gap g is below a = P / e.
  5. a return to R <= S1 bounds the diameter by S1 + a.
  6. a common margin u* bounds every turn radius: R <= P/e + B_max/u*  (K3 direction B).
  7. NO POSITIVE FLOOR: the margin sequence u_n = 1/n has no u0 > 0 below it -- for every
     u0 > 0 some n has 1/n < u0.
  8. the radius bound with a vanishing margin is unbounded: at u_n = 1/n the bound
     P/e + B_max/u_n = P/e + B_max n exceeds every L.
  9. the truth table: bounded diameter (= STAY) is RETURN *and* a positive margin, so RETURN
     alone does not determine STAY.

Named sorry steps (each stated in the .md; these are the unshown pieces the assembly rests on):

  the_flow_group_law_and_continuation - J-flow: the flow of an autonomous ODE, its group law
      phi_{a+b} = phi_a o phi_b, and "an orbit with all gaps >= d on a bounded interval
      continues" (the repo's only_a_collision_can_end_the_motion).
  a_trip_unbounded_in_time_tends_to_infinity - J-far: on a trip R'' < 0, so a trip unbounded
      in time has R -> infinity (fact_what_is_left; m0-dichotomy F3).
  return_for_a_rational_start_is_open - node R: (R), the output of node R, for a given
      rational start.  Open (r2-g6-r-ch-* refute the grid route).  By the md Theorem A this is
      equivalent to Ret(S1).
  the_uniform_margin_over_all_trips_is_open - node M / hypothesis (c): a positive margin u0
      common to every trip (r-return-r21, the hard core c1/c2: inf_n u_n > 0).  Open.
  the_compact_tail_floor_is_open - node M0 / S2: the gap floor on the infinite compact tail
      (c5, the Pi_1 statement NB(d, S1); b4-r-return-invariant-set-and-pivot-p).  Open.

Joins by reading (listed at the top of the .md): the sources there.  No float run.
"""

from chemlean import *

# ---------------------------------------- 1. (b2): a least trip time passes every bound
T, n = unknown("T"), unknown("n")
tau, tau0 = unknown("tau"), unknown("tau0", above=0)


@theorem
def the_trips_cover_all_time():
    """T_n >= n tau0.  With tau >= tau0 > 0 on every trip, T_n -> infinity: no Zeno gap,
    every time lies in some trip.  Hypothesis (b2) delivered to the induction."""
    return repeats(
        [(T, T + tau), (n, n + 1)],
        start=[(T, 0), (n, 0)],
        keeps=[n * tau0 <= T],
        new=[tau],
        each=[tau >= tau0],
    )


# ---------------------------------------- 2. why (b2) or a final trip is needed (t1 D2)
s, h = unknown("s"), unknown("h")


@theorem
def trip_times_that_halve_add_up_to_less_than_two():
    """tau_n = 2^-n: the sum is s_n = 2 - 2 h_n < 2 for every n.  Shrinking trips leave
    [2, infinity) uncovered, so (b2) -- or a final trip with tau = infinity -- is needed."""
    return repeats(
        [(s, s + h), (h, h / 2)],
        start=[(s, 0), (h, 1)],
        keeps=[s + 2 * h == 2, h > 0, s < 2],
    )


# ---------------------------------------- 3. the distance sandwich of o1 Claim 1
D = unknown("D", above=0)
R = unknown("R", above=0)
r = unknown("r", above=0)
a = unknown("a", above=0)


@theorem
def the_diameter_is_within_the_far_distance():
    """|D - R| <= r gives R <= D + r and D <= R + r.  Claim 1 of o1: triangle inequality."""
    with given(r >= D - R, r >= R - D, example=[D == 6, R == 5, r == 2]):
        return show(D + r >= R) and show(R + r >= D)


# ---------------------------------------- 4. the energy gap: the nearest gap is below a
P = unknown("P", above=0)
g = unknown("g", above=0)
e = unknown("e", above=0)
U = unknown("U", above=0)


@theorem
def the_smallest_gap_is_below_a():
    """U <= P / g (potential at most P over the smallest gap), U >= e = -E > 0, and a e > P.
    Then g < a.  Derived from the energy identity (energy is T - U)."""
    with given(
        P / g >= U,
        e <= U,
        a * e > P,
        example=[U == 1, P == 2, g == 1, e == 1, a == 3],
    ):
        return show(g < a)


# ---------------------------------------- 5. a return to R <= S1 bounds the diameter
S1 = unknown("S1", above=0)


@theorem
def the_section_return_bounds_the_diameter():
    """R <= S1, r < a and D <= R + r give D < S1 + a.  A return to the R-section at S1 is a
    return to the diameter section at S1 + a (o1 Claim 1).  The '+ a' is the only gap between
    the R-convention and the D-convention."""
    with given(R <= S1, r < a, R + r >= D, example=[R == 5, S1 == 5, r == 1, a == 2, D == 6]):
        return show(S1 + a > D) and show(S1 + a >= D)


# ---------------------------------------- 6. a common margin bounds every turn radius
u_star = unknown("u times", above=0)
Bmax = unknown("Bmax", above=0)


@theorem
def a_common_margin_bounds_every_turn_radius():
    """At a turn u <= B / (R - r) with u >= u* and r <= P / e.  Then R <= P / e + B / u*
    (K3 direction B, the (c) input).  A single positive margin u* bounds every turn radius."""
    with given(
        Bmax >= u_star * (R - r),
        r <= P / e,
        r < R,
        example=[u_star == 1, Bmax == 3, R == 2, r == 1, P == 1, e == 1],
    ):
        return show(P / e + Bmax / u_star >= R)


# ---------------------------------------- 7. the margin sequence 1/n has no positive floor
m_n, u0 = unknown("n_margin", above=0), unknown("u0", above=0)


@theorem
def the_margin_one_over_n_has_no_positive_floor():
    """The margin at trip n is u_n = 1/n > 0 for every n, but there is no u0 > 0 with 1/n >= u0
    for all n: for every u0 > 0 some n has 1/n < u0.  So a positive floor is NOT automatic."""
    with given(m_n * u0 > 1, example=[m_n == 2, u0 == 1]):
        return show(1 / m_n < u0)


# ---------------------------------------- 8. a vanishing margin leaves the bound unbounded
L = unknown("L", above=0)
k_n = unknown("n_bound", above=0)


@theorem
def the_radius_bound_from_a_vanishing_margin_is_unbounded():
    """With u_n = 1/n the section bound P/e + B_max/u_n = P/e + B_max n passes every L > 0:
    at k_n with B_max k_n > L the bound exceeds L.  So with no positive floor there is no
    uniform diameter bound D(u0): the (c) input fails, and the induction's STAY with it."""
    with given(Bmax * k_n > L, example=[Bmax == 1, k_n == 3, L == 2]):
        return show(Bmax / (1 / k_n) > L)


# ---------------------------------------- 9. RETURN alone does not determine STAY
@theorem
def return_and_a_margin_are_both_needed_for_the_bound():
    """Bounded diameter (= STAY) <=> RETURN and a positive margin 1/n >= u0 > 0.  The two rows
    with RETURN true and different margin give different STAY: (true, true, true) and
    (true, false, false).  So RETURN (node R) does not determine STAY; the margin (c) is a
    genuinely independent input.  Truth table of 'and'."""

    def stay(ret, floored):
        return ret and floored

    table = [(True, True, True), (True, False, False), (False, True, False), (False, False, False)]
    return all(stay(ret, floored) == s for ret, floored, s in table)


# --------------------------------------------------------- named unshown steps (sorry)
@theorem
def the_flow_group_law_and_continuation():
    """Named sorry, J-flow: the flow of an autonomous ODE, its group law phi_{a+b} = phi_a o
    phi_b, and "an orbit with all gaps >= d on a bounded interval continues" (the repo's
    only_a_collision_can_end_the_motion).  Textbook; the same join as t1 section 3.2."""
    return sorry(
        "J-flow: the flow of an autonomous ODE, the group law phi_{a+b} = phi_a o phi_b, and "
        "the continuation of a solution while all gaps stay >= d (only_a_collision_can_end_"
        "the_motion); a hand join (t1 join 3)"
    )


@theorem
def a_trip_unbounded_in_time_tends_to_infinity():
    """Named sorry, J-far: on a trip R'' <= -K/(2 R^2) < 0, so a trip unbounded in time has
    R -> infinity.  Read from fact_what_is_left (a_far_body_in_a_bounded_stretch_turns_back)
    via m0-dichotomy F3; a hand join."""
    return sorry(
        "J-far: beyond S1 the far distance R is C^2 with R'' < 0, so a trip unbounded in time "
        "has R -> infinity (fact_what_is_left; m0-dichotomy F3); a hand join"
    )


@theorem
def return_for_a_rational_start_is_open():
    """Named sorry, open: node R.  For a given rational start show (R) -- every launch returns,
    or the forward orbit is bounded and floored.  By the md Theorem A this is equivalent to
    Ret(S1); the grid route is refuted (r2-g6-r-ch-*).  Open; not proved here."""
    return sorry(
        "node R: (R) / Ret(S1) for a given rational start (LEAF_B.md R row; r2-g6-r-ch-* "
        "refute the grid route); open"
    )


@theorem
def the_uniform_margin_over_all_trips_is_open():
    """Named sorry, open: node M / hypothesis (c).  A positive margin u0 common to every trip,
    equivalently inf_n u_n > 0.  This is the obstruction's target: no positive floor follows
    from RETURN or from M0's confinement (the md's vanishing-margin model).  Open (r-return-r21;
    the hard core c1/c2)."""
    return sorry(
        "node M / (c): a positive margin u0 common to every trip (inf_n u_n > 0); not implied "
        "by RETURN or by M0's confinement (the vanishing-margin model); open (c1/c2)"
    )


@theorem
def the_compact_tail_floor_is_open():
    """Named sorry, open: node M0 / S2.  The gap floor on the infinite compact tail, the Pi_1
    statement NB(d, S1) (c5; b4-r-return-invariant-set-and-pivot-p reduces it to P).  M0's
    confinement is automatic from (R) (md Theorem B); this floor is M0's remaining content."""
    return sorry(
        "node M0 / S2: the gap floor on the infinite compact tail, NB(d, S1), reduces to P "
        "(c5; b4-r-return-invariant-set-and-pivot-p section 5); open"
    )


# ---------------------------------------- the assembly, each piece resting on its inputs
@theorem
def the_t1_induction_over_real_states():
    """The real-state induction (md section 3, Theorem A) on (a) to (d).  Its unshown steps are
    J-flow, (b2) and the margin (c); (a), (b), (d) are the other leaves' outputs, named in the
    md interface table.  Its conclusion STAY is a diameter bound."""
    return (
        the_flow_group_law_and_continuation()
        and the_trips_cover_all_time()
        and a_common_margin_bounds_every_turn_radius()
        and the_uniform_margin_over_all_trips_is_open()
    )


@theorem
def return_is_exactly_node_R():
    """(R) <=> RETURN <=> Ret(S1) (md Theorem A, Lemmas 1, 2, 3).  R's output (node R) is
    exactly the return statement O1, O2 and the induction need.  Built from the trip dictionary
    (J-far/J-trip), the section bridge and the distance sandwich."""
    return (
        return_for_a_rational_start_is_open()
        and a_trip_unbounded_in_time_tends_to_infinity()
        and the_section_return_bounds_the_diameter()
        and the_diameter_is_within_the_far_distance()
        and the_smallest_gap_is_below_a()
    )


@theorem
def the_obstruction_R_and_M0_are_insufficient():
    """R and M0 alone do not discharge the induction: (R) and (C) do not imply (c).  The margin
    sequence 1/n has no positive floor, and the bound it gives is unbounded.  So the interface
    needs the margin as a third, independent input."""
    return (
        the_margin_one_over_n_has_no_positive_floor()
        and the_radius_bound_from_a_vanishing_margin_is_unbounded()
        and return_and_a_margin_are_both_needed_for_the_bound()
    )


@theorem
def node_M0_confinement_and_its_tail_floor():
    """M0's confinement is automatic from (R) in the tau = infinity case (md Theorem B); M0's
    remaining content is the compact-tail floor (S2)."""
    return the_compact_tail_floor_is_open()


# Prints:
#
#     b4-r-return-t1-interface-and-ret: checked
#
# and chemlean adds its own status line:
#
#     b4-r-return-t1-interface-and-ret.chem.py: not finished (18 theorems; resting 8 on sorry,
#     10 on assumptions)
#
@main
def t1_interface_and_ret_main():
    print("b4-r-return-t1-interface-and-ret: checked")
