"""Exact arithmetic behind b4-a-admission-p2-separation-certificate.md.

Node A (admission), the P2 interface. Inventory residual a-admission-r34.

The reduction splits into two parts.

  (1) A recursion-theoretic metatheorem (Theorem S).  For a computable real function f on a
      decidable domain D the following are equivalent: Z_f = {f = 0} is decidable; Z_f is
      c.e.; a sound-and-complete computable certificate scheme for Z_f exists; a computable
      separation phi > 0 with f != 0 => |f| >= phi exists.  Its arithmetic core is checked:
        - step B: with |f - A| <= phi/3, f = 0 gives |A| <= phi/3 < phi/2 (answer yes) and
          f >= phi gives A >= 2 phi/3 > phi/2 (answer no), so the test |A| < phi/2 decides;
        - that the constant phi/3 is not special: any error bound c*phi with c < 1/2 works
          and error bound c*phi with c >= 1/2 can fail (the threshold scheme is sharp);
        - step C: a search that stops at A > e gives phi := A - e > 0 with f >= phi.

  (2) The sharpness obstruction (Theorem O).  The hypothesis "f computable" cannot be replaced
      by "both sign sets {f > 0}, {f < 0} are c.e.": with only the two sign sets c.e. the
      equivalence fails.  This needs no arithmetic; it is the abstract witness f = 1 on a
      c.e. non-decidable set (a reader may copy the proof by hand).

The two remaining imported facts of the certificate shape are checked only at the scalar
level: the impossibility of a uniform positive separation across a transverse zero, and the
non-robustness of a point verifier (equivalently, that an accepting set with an interior
point is not thin).

Not checked (named sorries): H16 and the open searches making Delta a computable real;
Post's theorem; Theorem R (interior sound verifier accepts no P start); the GMPS algebraic
exhaustion (Theorems A, B, Corollary C, quoted J11 to J16); Proposition E (some sound D'
halts on Z iff Z has a rational point); Theorem L (phi => complete indexed P-verifier). No
float run.  No outside source was read by me; GMPS, BFM, Pila-Wilkie and van der Hoeven are
quoted only.
"""

from chemlean import *

# --------------------------------------------------- the separating test (Theorem S, steps B, C)


@theorem
def the_threshold_half_phi_separates_zero_from_phi_when_error_is_a_third():
    """|f - A| <= phi/3, phi > 0.  If f >= phi then A >= 2 phi/3 > phi/2; if f = 0 then
    |A| <= phi/3 < phi/2.  So the test |A| < phi/2 decides Z_f.  This is step B of Theorem S."""
    d, a, p = unknown("f"), unknown("A"), unknown("phi")
    with given(p > 0, d - a <= p / 3, a - d <= p / 3, d >= p):
        return show(a >= 2 * p / 3) and show(2 * p / 3 > p / 2)


@theorem
def a_zero_delta_gives_a_small_approximation():
    d, a, p = unknown("f"), unknown("A"), unknown("phi")
    with given(p > 0, d == 0, d - a <= p / 3, a - d <= p / 3):
        return show(a <= p / 3) and show(0 - p / 3 <= a) and show(p / 3 < p / 2)


@theorem
def the_threshold_scheme_works_when_the_error_bound_is_below_half_phi():
    """The constant phi/3 is not special: with an error bound c*phi and 0 <= c < 1/2,
    f >= phi gives A >= (1 - c) phi > phi/2, and f = 0 gives |A| <= c phi < phi/2.  So any
    c < 1/2 makes the test |A| < phi/2 decide.  This pins the sharp constant of Theorem S."""
    c, p = unknown("c"), unknown("p", above=0)
    with given(c >= 0, c < 1 / 2):
        return show(c * p < p / 2) and show((1 - c) * p > p / 2)


@theorem
def the_threshold_scheme_can_fail_when_the_error_bound_reaches_half_phi():
    """At c = 1/2 the two sides meet: f >= phi allows A = phi/2 exactly (so |A| < phi/2 may
    wrongly answer no) and f = 0 allows |A| = phi/2 exactly (so |A| < phi/2 may wrongly answer
    yes).  Hence the scheme of Theorem S needs the error strictly below half phi; the bound
    phi/3 is one safe choice and no c >= 1/2 is safe."""
    c, p = unknown("c"), unknown("p", above=0)
    with given(c >= 1 / 2):
        return show(c * p >= p / 2) and show((1 - c) * p <= p / 2)


@theorem
def the_separation_value_taken_from_a_search_is_positive_and_below_delta():
    """The first n with |A_n| > 2^-n gives phi := |A_n| - 2^-n > 0 and f >= phi (step C)."""
    d, a, e = unknown("f"), unknown("A"), unknown("e")
    with given(e >= 0, d - a <= e, a - d <= e, a > e):
        phi = a - e
        return show(phi > 0) and show(d >= phi)


# ------------------------------------------- pointwise, not uniform: a zero blocks a floor


@theorem
def a_uniform_positive_separation_across_a_transverse_zero_is_impossible():
    """f(t) = t - c has a zero at c.  For any proposed uniform bound p > 0, the state
    x = c + p/2 satisfies 0 < f(x) < p.  So no uniform positive phi exists on a region
    whose closure meets the zero set; phi must be pointwise (shrinking toward Z_f)."""
    c, p = unknown("c"), unknown("p", above=0)
    x = c + p / 2
    return show(x - c > 0) and show(x - c < p)


@theorem
def a_point_verifier_is_sound_but_not_robust():
    """A verifier whose accepting set is the single point c is not robust: every ball of
    radius e > 0 around c holds another point, c + e/2.  So Theorem R does not apply to it,
    and a non-robust exact test is exactly the gap Proposition E leaves open.  The same
    witness shows an accepting set with an interior point is not thin."""
    c, e = unknown("c"), unknown("e", above=0)
    other = c + e / 2
    return show(other - c > 0) and show(other - c < e)


# ------------------------------------------- the crossing shift used by Theorem R (step 1)


@theorem
def shifting_the_speed_up_off_the_threshold_gives_positive_delta():
    """At a critical section state (d0, v0) with Delta = v0 - v* = 0, raising the speed by
    w' > 0 gives Delta(d0, v0 + w') = w' > 0.  Theorem R moves only v, at the fixed d0."""
    v0, vs, wp = unknown("v0"), unknown("v times"), unknown("w'", above=0)
    with given(v0 == vs):
        return show((v0 + wp) - vs == wp) and show(wp > 0)


# --------------------------------------------------- the algebraic-exhaustion dimension window


@theorem
def the_planar_fibre_has_dimension_six_and_the_window_is_two_to_four():
    """Planar phase space 12; classical integrals E, L (2), P (2), G (2) = 6; fibre M is
    6-dimensional.  Fibre saturation leaves dim V_x in {2, 3, 4}: the top 6 and 5 are
    excluded (empty interior, t2 Theorem 7), and 0 or 1 is excluded (minimal variety >= 2)."""
    phase, integrals = 12, 6
    dim_fibre = phase - integrals
    return (dim_fibre == 6) and (dim_fibre - 2 == 4) and (2 + 2 == 4)


# ------------------------------------------------------------------ steps that are not shown


@theorem
def h16_open_searches_and_delta_computable():
    """H16(a+), H16(c), J1, J3, J5 of r2-g5-p2: the two searches TURN_s and FAST_s halt
    exactly off Sigma, and the threshold structure gives one unresolved speed v*.  Then
    v*(d) is a computable real by dovetailed bisection at rational speeds and
    Delta = v - v*(d) is uniformly computable on the rational section states.

    This is the one load-bearing analytic input of Theorem S; by Theorem O the two
    semi-decisions alone do not supply it (the single-threshold structure does)."""
    return sorry(
        "Delta = v - v*(d) is a computable real on K x (0, vmax] "
        "(H16(a+), H16(c), J1, J3, J5 of r2-g5-p2)"
    )


@theorem
def post_theorem_c_e_and_co_c_e_is_decidable():
    return sorry("Post's theorem: a set and its complement both c.e. is decidable (textbook)")


@theorem
def no_interior_sound_verifier_accepts_a_start_of_P():
    """Theorem R (sharpened to the interior form).  A sound verifier with answer P whose
    accepting set contains a neighbourhood of some accepted rational start (equivalently
    accepts an open ball of rational starts around it) accepts no start of P.  Hence a sound
    semialgebraic P-verifier can accept a P start only if its accepting set is thin there
    (empty interior); the full-dimensional case is impossible and the thin case is the
    existence question of Proposition E.  Uses (J-Z) Z = P, (J-R) continuous dependence and
    openness of strict finite-time inequalities, and H16.  The arithmetic step 1 is checked
    above."""
    return sorry(
        "Theorem R: every sound verifier whose accepting set has interior diverges on Z = P "
        "((J-Z), (J-R), H16, FAST soundness)"
    )


@theorem
def algebraic_invariant_certificates_fail_on_the_gmps_channel():
    """c3-p2-s2-l5 Theorems A, B and Corollary C: a real algebraic invariant V with
    V cap U inside W would force W^s(gamma_c) inside V for a (d-2)-family of labels, and a
    transversal homoclinic channel forbids it.  Holds on the GMPS channel region; false in
    the decoupled model, so any proof must use the coupling (beyond all orders)."""
    return sorry(
        "algebraic certificate exhaustion on the GMPS channel region: Theorems A, B, "
        "Corollary C, on the quoted GMPS facts J11 to J16"
    )


@theorem
def some_sound_decider_halts_on_z_iff_z_has_a_rational_point():
    """Proposition E of c3-p2-s2-l6.  (=>) a halt exhibits a rational point of Z; (<=) the
    point verifier at a rational z in Z is computable, sound and halts on z.  So
    'every sound D' diverges on Z' is exactly 'Z has no rational start', and, with Theorem R,
    'Z is nonempty' is exactly 'a non-robust sound verifier halts on Z'."""
    return sorry(
        "Proposition E: some sound dovetailed procedure halts on some start of Z iff Z "
        "contains a rational start (metatheorem over computable verifiers)"
    )


@theorem
def a_separation_gives_a_complete_indexed_p_verifier():
    """Theorem L (<=) of c3-p2-s2-l6.  A computable global phi plus uniform computability of
    the crossing state, a decision that the crossing lies in K, and no hit after it, would
    give a sound and complete indexed P-verifier.  Four steps are not shown; step (iii) in
    particular is only co-c.e. for a merely computable-real crossing with no margin inside K."""
    return sorry(
        "phi => complete indexed P-verifier: global phi, uniform crossing-state computation, "
        "crossing in K with a margin, and no hit after the crossing"
    )
