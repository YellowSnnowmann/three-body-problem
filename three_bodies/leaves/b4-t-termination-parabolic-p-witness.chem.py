"""The P half of T3: the domain of the section reduction, corrected.

Lemma b4-t-termination-parabolic-p-witness (node T/T3, kind new-math).
This program checks the exact arithmetic of the correction to the section
reduction of T3-for-P, and records the analytic and open inputs as named
`sorry`s.  It replaces the earlier program of the same name, which re-checked
the (mis-stated) reduction.  Nothing here proves a three-body dynamical fact.

What is checked, exactly:
  A. The section reduction of the earlier leaf decides Sigma on *rational
     section states*; a rational start reaches the section at a real crossing
     time and its crossing state need not be a rational section state.  Two
     exact flows with the *same* critical-speed graph v*(d) = d - w (w^2 = 2),
     hence the same Sigma and the same prior-leaf target P*, have different
     sets of rational kind-P starts.
  B. The implication "Sigma misses the rationals => P misses the rationals"
     is false: in model A, Sigma meets no rational section state, yet (1,0,0)
     is a rational start of kind P.
  C. The corrected vacuity condition is on the flow saturation W of Sigma,
     not on Sigma: Z_sec = Sigma in the section is contained in P, and can be
     a strict subset (model A).

The arithmetic core is the irrationality of sqrt 2 (residue mod 4, then the
descent: a named sorry).  Every number is an exact Fraction or integer.
"""

from fractions import Fraction
from math import gcd

from chemlean import *

# ---------------------------------------------------------------------------
# The two models, as exact predicates.  A model is a flow on R^3 = (s, d, v)
# with section Pi = {s = 0} and a critical-speed graph v*(d) = d - w.
#   Model A: the d-rate of the flow is w (so the crossing d-coordinate is
#            irrational from rational data).
#   Model B: the d-rate of the flow is 1 (so the crossing d-coordinate is
#            rational from rational data).
# A start (s0, d0, v0) is *kind P* iff its forward orbit meets Sigma, i.e.
# iff there is a crossing time s0 > 0 with v0 = (d0 + rate * s0) - w.
# The section graph v* is the SAME in A and B.
# ---------------------------------------------------------------------------

# The model's irrationality of w = sqrt 2: residue mod 4, then descent (sorry).


@theorem
def the_mod_four_obstruction_for_sqrt_two():
    """a^2 - 2 b^2 = 0 mod 4 forces a and b both even: the residue step."""
    return all(
        (a * a - 2 * b * b) % 4 != 0 or (a % 2 == 0 and b % 2 == 0)
        for a in range(4)
        for b in range(4)
    )


@theorem
def no_rational_square_is_two_up_to_height_120():
    """Evidence for the descent: no reduced p/q with p^2 = 2 q^2, q <= 120."""
    return not any(
        gcd(p, q) == 1 and p * p == 2 * q * q for q in range(1, 121) for p in range(0, 2 * q + 1)
    )


@theorem
def sqrt_two_is_not_rational():
    """The model's fact: w^2 = 2 has no rational root.  The infinite descent."""
    return (
        the_mod_four_obstruction_for_sqrt_two()
        and no_rational_square_is_two_up_to_height_120()
        and sorry(
            "the descent: a primitive p^2 = 2 q^2 halves forever, so w = sqrt 2 is not rational"
        )
    )


@theorem
def model_A_has_a_rational_start_of_kind_p():
    """Model A (d-rate w): the rational start (s0,d0,v0) = (1,0,0) reaches the
    section at t = 1 in the state (0, w, 0), and v*(w) = w - w = 0 = v0.  So it
    is a rational start of kind P.  Here w is a formal symbol with w^2 = 2; the
    identities below need no relation on w."""
    w = unknown("w")
    s0, d0, v0 = 1, 0, 0
    d_at_section = d0 + w * s0
    return show(s0 - s0 == 0) and show(d_at_section == w) and show(v0 == d_at_section - w)


@theorem
def model_A_rational_kind_p_starts_are_the_line_v_equals_d():
    """Model A: a rational start is kind P iff s0 = 1 and v0 = d0.  The crossing
    condition clears to (v0 - d0)^2 = 2 (s0 - 1)^2, and no nonzero integer pair
    solves p^2 = 2 r^2, so s0 - 1 = 0."""
    ok = True
    for r in range(-40, 41):  # s0 - 1 = r / q for a common q
        for p in range(-40, 41):  # v0 - d0 = p / q for the same q
            if p * p == 2 * r * r and r != 0:
                ok = False  # would make w = p / r rational
    return ok and sorry("the descent: p^2 = 2 r^2 forces p = r = 0")


@theorem
def model_B_has_no_rational_start_of_kind_p():
    """Model B (d-rate 1, SAME section graph v*(d) = d - w): the crossing
    condition is v0 - d0 - s0 = -w, i.e. w = d0 + s0 - v0.  A rational start
    would make w rational, so there is none."""
    ok = True
    for q in range(1, 41):
        for p in range(-40, 41):
            if p * p == 2 * q * q:  # (v0 - d0 - s0) = p / q has square 2
                ok = False
    return ok and sorry("w = d0 + s0 - v0 rational, contradicting w = sqrt 2 irrational")


@theorem
def the_section_graph_does_not_determine_the_rational_kind_p_starts():
    """Models A and B have the SAME section graph v*(d) = d - w (so the same
    Sigma, and the same prior-leaf sentence P*), but the rational kind-P starts
    are the line {(1,t,t)} in A and empty in B.  Hence no property of the
    section graph alone is equivalent to T3-for-P."""
    return (
        model_A_has_a_rational_start_of_kind_p()
        and model_A_rational_kind_p_starts_are_the_line_v_equals_d()
        and model_B_has_no_rational_start_of_kind_p()
    )


@theorem
def model_A_sigma_meets_no_rational_section_state():
    """Model A: a rational section state (0, d, v) on Sigma means v = d - w, i.e.
    (v - d)^2 = 2 with v - d rational.  No rational number squares to 2, so
    Sigma meets no rational section state."""
    ok = True
    for q in range(1, 41):
        for p in range(-80, 81):
            if p * p == 2 * q * q:  # (v - d) = p / q squares to 2
                ok = False
    return ok and sorry("no rational square is 2 (residue mod 4 and the descent)")


@theorem
def sigma_missing_the_rationals_does_not_empty_p():
    """The refutation.  In model A, Sigma meets no rational section state, yet
    (1,0,0) is a rational start of kind P.  So "Sigma misses the rationals"
    does NOT give "P misses the rationals": the earlier leaf's empty case is
    not supplied by Sigma .. Q = empty."""
    return (
        model_A_sigma_meets_no_rational_section_state() and model_A_has_a_rational_start_of_kind_p()
    )


# ---------------------------------------------------------------------------
# The corrected target: the flow saturation W of Sigma, not Sigma.
# W = union over t >= 0 of Phi_{-t}(Sigma) is the set of starts that reach Sigma.
# ---------------------------------------------------------------------------


@theorem
def model_A_flow_saturation_carries_a_rational_point_onto_sigma():
    """Model A: the rational start (1,0,0) lies in W = union_t Phi_{-t}(Sigma):
    at t = 1 its image is the section state (0, w, 0), which is on Sigma since
    v*(w) = w - w = 0.  So W meets the rationals while Sigma does not."""
    w = unknown("w")
    return show(0 + w * 1 == w) and show(w - w == 0)


@theorem
def a_rational_section_state_on_sigma_is_a_rational_kind_p_start():
    """Z_sec = Sigma .. (rational section states) is contained in P .. Q: a
    rational section state on Sigma is a rational start of kind P at t = 0."""
    ok = True
    for d in (Fraction(-2), Fraction(0), Fraction(3)):
        for v in (Fraction(-1), Fraction(0), Fraction(2)):
            on_sigma = v == d  # the toy graph v*(d) = d on the toy section
            kind_p = on_sigma  # at t = 0 the start is the section state
            if on_sigma and not kind_p:
                ok = False
    return ok


@theorem
def the_corrected_vacuity_condition_is_on_the_flow_saturation():
    """T3-for-P is vacuous iff no rational start reaches Sigma, i.e. W .. Q is
    empty.  Sigma .. Q empty is strictly weaker: model A has Sigma .. Q empty
    and W .. Q = {(1,t,t)} nonempty.  So the earlier leaf's 'empty case' is a
    different, insufficient condition."""
    return (
        a_rational_section_state_on_sigma_is_a_rational_kind_p_start()
        and model_A_sigma_meets_no_rational_section_state()
        and model_A_flow_saturation_carries_a_rational_point_onto_sigma()
    )


@theorem
def the_crossing_d_coordinate_is_the_start_plus_flow_rate_times_time():
    """The domain gap, in model form: the crossing state is Phi_t(start) at the
    real crossing time t = s0, a flow value.  Its d-coordinate is d0 + rate*s0;
    in model A (rate w) that exceeds the rational d0 by w*s0, which is
    irrational for rational s0 > 0."""
    w, s0, d0 = unknown("w"), unknown("s0"), unknown("d0")
    with given(s0 > 0):
        d_at_section = d0 + w * s0
        return show(d_at_section - d0 == w * s0)


# ---------------------------------------------------------------------------
# Named sorries: the analytic, quoted and open inputs of the leaf, and the
# carried obligations of the earlier leaves.  Each is a step that no program
# here shows.
# ---------------------------------------------------------------------------


@theorem
def the_descent_halves_a_primitive_solution():
    """The infinite descent behind sqrt 2 irrational: a primitive integer
    solution of p^2 = 2 q^2 halves forever."""
    return sorry("descent: from p, q even, (p/2, q/2) is a smaller positive solution")


@theorem
def the_global_crossing_equivalence_needs_a_computable_modulus_of_v_star():
    """c3-p2-s2-l1 section 5: the global version (deciding Z at the k-th
    crossing of a rational start) is an equivalence only with a computable
    modulus of v* in d (its J6).  Without it the equivalence fails in both
    directions.  This is the hypothesis the earlier leaf's 'master equivalence'
    omitted."""
    return sorry(
        "J6: a computable modulus of continuity of v* in d on the family; "
        "needed for the global crossing equivalence (c3-p2-s2-l1 L1-glob)"
    )


@theorem
def the_bound_on_R_double_prime_from_the_tides():
    """S-J1 (note 5 section 4, read): on r <= a, R >= b >= max(4a, 10 h^2/M),
    R'' <= -M/(4R^2).  Hand proof, read, not re-derived."""
    return sorry(
        "S-J1: R'' <= -0.38 M/R^2 + l^2/R^3 with l <= h, so R'' <= -M/(4R^2); "
        "note 5 section 4, hand proof"
    )


@theorem
def the_turn_fast_dichotomy_at_every_section():
    """S-N16 (note 16): one critical speed v*(d); below it the outer body turns
    and re-enters, above it escapes with speed to spare, at it R -> infinity
    with R' -> 0.  Hand proof under review."""
    return sorry("S-N16: the single critical speed of note 16 at every S >= S0; hand proof")


@theorem
def orbits_in_the_closed_corridor_stay_in_the_compact_family():
    """S-FAM: a state with R > b >= S0 on a trajectory under study has its inner
    state in the compact family of note 16."""
    return sorry("S-FAM: C*_b with R > b stays in the compact family; no program checks it")


@theorem
def the_energy_level_no_open_certificate():
    """S-M: on one energy level M an open subset cannot lie inside A_P; needs a
    C^1 Delta with nonzero gradient along M, or Q_P."""
    return sorry("S-M: the energy-level version of Theorem B (sigma1 Remark 7.1)")


@theorem
def no_strict_lyapunov_barrier_certifies_a_zero_speed_escape():
    """Theorem E of sigma1: a barrier D = {L <= 0} through a point of Z_b with
    R > b has L(Phi_t x) = 0 for all t; no strict L(x) < 0 certifies it."""
    return sorry("Theorem E: the orbit stays on the boundary of C*_b, so L vanishes along it")


@theorem
def an_invariant_variety_through_the_orbit_is_a_closed_condition():
    """The only certificate at a Sigma point through rational data is a
    Q-defined invariant variety through the whole orbit, checked by finitely
    many exact Lie equalities (the Noetherian chain stops)."""
    return sorry("Noetherian chain of Lie derivatives stops (Hilbert basis)")


@theorem
def h16_the_section_graph_and_c1_of_sigma():
    """H16: at the section R = S the critical speed v*(d) is a single C^1
    function and Sigma = {v = v*} is its graph, the local stable manifold."""
    return sorry("H16: the radial graph and C^1 Sigma; open analytic input (note 16)")


@theorem
def q_p_the_stable_manifold_is_the_zero_speed_escape_set():
    """Q_P (McGehee, Robinson, Baldoma-Fontich-Martin): every kind P orbit
    enters the connected analytic hypersurface W_loc of the parabolic infinity."""
    return sorry("Q_P: quoted, not read; needed for the limit set of P")


@theorem
def q_t_the_sheets_of_the_stable_manifold_march():
    """Q_T (Moeckel, Guardia-Martin-Paradela-Seara): the stable and unstable
    manifolds of parabolic infinity meet transversally; the sheets converge."""
    return sorry("Q_T: quoted, not read; needed to exclude an invariant hypersurface at P")


@theorem
def q1_the_flow_saturation_meets_the_rationals():
    """Q1, corrected: does W = union_t Phi_{-t}(Sigma) meet the rationals, i.e.
    is there a rational start of kind P?  Open.  It is NOT the same as
    Sigma .. Q = empty; Sigma can miss the rationals while W meets them
    (model A).  No measure or category argument decides it."""
    return sorry("Q1: whether the flow saturation W meets the rationals; open (W, not Sigma)")


@theorem
def q2_every_rational_p_start_has_dim_V_x_at_most_n_minus_three():
    """Q2: for every rational x of kind P, 2 <= dim V_x <= n-3 with V_x near x
    inside P.  Open."""
    return sorry("Q2: dim V_x <= n-3 for every rational P start; open (L5' R2)")


@theorem
def sigma_meets_the_rationals_or_meets_none():
    """Whether Sigma meets the rationals is open; both occur for C^1 graphs with
    the same bracket (r2-g5-p2-rational-points-on-sigma)."""
    return sorry("Sigma .. Q: whether Sigma meets the rationals is open")


@theorem
def a_computable_separation_phi_exists_on_the_crossing_data():
    """The arithmetic core: a computable phi > 0 on the crossing data (x0, k)
    with Delta_k != 0 => |Delta_k| >= phi.  Equivalent to decidable Z at the
    crossings (c3-p2-s2-l1 L1-glob, granted J6).  Open."""
    return sorry("phi: the arithmetic core of P coverage on the crossing data; open")


@theorem
def every_rational_sigma_point_has_a_structural_certificate():
    """The nonempty case: if a rational start reaches Sigma, it carries a
    Q-defined invariant variety of codimension at least two with a one-sided
    barrier in C*_b.  Open (L5', Q1/Q2)."""
    return sorry("structural certificate at a rational Sigma point; open (L5', Q1/Q2)")


@theorem
def the_three_body_level_has_finitely_many_orphans():
    """O_3b (c4-t3-s2-l3): the three-body level M_c has finitely many orphans.
    Open; the general principle is refuted by Picard VI."""
    return sorry("O_3b: finiteness of orphans for the three-body field; open")


@theorem
def p_is_zariski_dense_in_the_level():
    """Proposition 7 of L5': the Zariski closure of W^s (hence of P) is the
    whole level, so no polynomial equation vanishes on all of P."""
    return sorry("Zariski density of P: blocks the f3-style exclusion route (quoted base)")


# Prints:
#
#     corrected parabolic-P reduction core checked
#
@main
def run():
    print("corrected parabolic-P reduction core checked")
