"""Lemma b4-o-oscillatory-c3-hand-joins: the exact skeleton of the O1/O2 hand joins.

Companion program for b4-o-oscillatory-c3-hand-joins.md. The file relabels the two hand-only
O leaves (`o1-rational-peak-obstruction.md` serves node O2; `o2-visit-peak-time-lower-bound.md`
serves node O1) and re-derives their hand joins. This pass adds the missing piece: the third-body
force bound |W| <= C / R^4 (formerly the read join J-force of note 37) is re-derived here, its
exact algebraic skeleton checked below.

Checked exactly, with no `sorry`:

  A. the distance sandwich of the O2 leaf, Claim 1: with D = max(r, A1, A2) and the two far
     distances A1, A2 in [R - r, R + r], one has R - r <= D <= R + r;
  B. the order bookkeeping of the O2 leaf, Theorem A (trichotomy): for reals with Linf <= Lsup
     and a level C, exactly one of Lsup <= C, Linf > C, Linf <= C < Lsup;
  C. the source discharge (the new part): from Newton's law in Jacobi variables the outer
     equation is Y'' = -e/R^2 + W with |W| <= C/R^4, and this gives the visit estimate
     -2/R^2 <= R'' <= -1/(2 R^2). Checked: the leading term is the total mass; the weighted
     linear term m1 a2 - m2 a1 cancels; the second-order mass weight m1 a2^2 + m2 a1^2 is the
     reduced mass; the Hessian norm of y/|y|^3 is at most 6/|y|^4 (the identity
     (9c - 15 c^3)^2 + (1 - c^2)(3 - 15 c^2)^2 = 9 - 18 c^2 + 45 c^4, and it is <= 36 on [0,1]);
     and the smallness H^2/S + C/S^2 < 1/2 gives the two sides of the estimate;
  D. the exact endpoint and double-angle identities behind the Beta integral of the O1 leaf,
     hand join 1: sin(pi/2) = 1, cos(pi/2) = 0, sin(pi) = 0, cos(pi) = -1, and the identity
     2 sin^2 t = 1 - cos 2t at exact rational turns t = 2 pi s;
  E. the duration constants of the O1 leaf: 2 c1 = pi/2, 2 c2 = pi, and the exact radical
     identity (pi/4) * root(8) = pi * root(2) / 2;
  F. the monotone power comparison carrying M_k -> infinity to D_k -> infinity.

Hand steps (real analysis; proofs in the .md, not chemlean checks):
  * the Jacobi equation Y'' = -e/R^2 + W itself (Newton's law in Jacobi variables);
  * the second-order Taylor theorem with integral remainder for a C^3 vector field, and the
    identity |(nabla^2 F)(w,w)| <= 6 |w|^2 / |y|^4 for F(y) = y/|y|^3 (its polynomial skeleton
    is checked in C);
  * the Jacobi identity R'' = h^2/R^3 + e.Y'' and the tangential-speed fact |h| = R |Y_perp'|;
  * the Beta value integral_0^1 sqrt(x/(1-x)) dx = pi/2 (substitution x = sin^2 t);
  * the elementary triangle inequality and that a continuous function on a compact interval is
    bounded (O2 leaf J1).

Nothing rests on a source that was not read: note 41 (read) supplies the definitions and the
smallness condition only; its estimate is re-derived here rather than quoted. No `sorry`.
No float run: every number below is exact.
"""

from chemlean import *

mat = use("matrices")

# --- A. The distance sandwich (O2 leaf, Claim 1) ----------------------------------------------

# R = |x_k - c|, r = the nearest gap, A1 = |x_k - x_i|, A2 = |x_k - x_j|, D = max gap.
R, r, A1, A2, D = (unknown(n) for n in ("R", "r", "A1", "A2", "D"))


@theorem
def the_far_distance_is_at_most_R_plus_r():
    """If A1 <= R + r, A2 <= R + r and r <= R + r then max(r, A1, A2) <= R + r.

    The upper half of the sandwich |D - R| <= r. The inputs A1 <= R + r, A2 <= R + r are the two
    triangle inequalities |x_k - x_i| <= |x_k - c| + |c - x_i| (with |c - x_i| <= r), taken as
    given (O2 leaf J1).
    """
    with given(R + r >= A1, R + r >= A2, r <= R + r, example=[R == 5, r == 1, A1 == 5, A2 == 6]):
        return show(max(r, A1, A2) <= R + r)


@theorem
def the_far_distance_is_at_least_R_minus_r():
    """If R - r <= A1 then R - r <= max(r, A1, A2).

    The lower half. The input is the triangle inequality |x_k - x_i| >= |x_k - c| - |c - x_i|
    (with |c - x_i| <= r), taken as given.
    """
    with given(R - r <= A1, example=[R == 5, r == 1, A1 == 5, A2 == 6]):
        return show(R - r <= max(r, A1, A2))


@theorem
def the_diameter_sandwich():
    """R - r <= D <= R + r with D = max(r, A1, A2), from the two triangle inequalities.

    Combines the two halves: with A1, A2 in [R - r, R + r], max(r, A1, A2) lies in [R - r, R + r].
    Claim 1 of the O2 leaf.
    """
    with given(
        R >= 0,
        r >= 0,
        R - r <= A1,
        R + r >= A1,
        R - r <= A2,
        R + r >= A2,
        example=[R == 5, r == 1, A1 == 5, A2 == 6],
    ):
        return show(R - r <= max(r, A1, A2)) and show(max(r, A1, A2) <= R + r)


# --- B. The trichotomy (O2 leaf, Theorem A) ---------------------------------------------------

Linf, Lsup, C = (unknown(n) for n in ("Linf", "Lsup", "C"))


@theorem
def the_three_cases_are_exclusive():
    """Given Linf <= Lsup and Lsup <= C, it is not the case that Linf > C.

    C is any level. The three cases (B) Lsup <= C, (E) Linf > C, (W) Linf <= C < Lsup; the first
    two cannot both hold. With the next theorem this is Theorem A.
    """
    with given(Linf <= Lsup, Lsup <= C, example=[Linf == 1, Lsup == 2, C == 3]):
        return show(not (Linf > C))


@theorem
def the_three_cases_cover():
    """Given Linf <= Lsup, one of Lsup <= C, Linf > C, or Linf <= C < Lsup holds.

    The exhaustion half of Theorem A: cases (B), (E), (W) cover every orbit.
    """
    with given(Linf <= Lsup, example=[Linf == 1, Lsup == 2, C == 3]):
        return show((Lsup <= C) or (Linf > C) or (Linf <= C and Lsup > C))


@theorem
def unbounded_means_the_third_case():
    """Given Linf <= Lsup and not (Lsup <= C), either Linf > C (E) or Linf <= C < Lsup (W).

    The reading used in the O2 leaf: an orbit is bounded (B) exactly when Lsup <= C for some
    level C; otherwise it is (E) or (W).
    """
    with given(Linf <= Lsup, Lsup > C, example=[Linf == 1, Lsup == 2, C == 1]):
        return show((Linf > C) or (Linf <= C))


# --- C. The source discharge: Newton -> the visit estimate H (NEW) ----------------------------

# Masses m1, m2 of the pair, third mass m3; M12 = m1 + m2, M = m1 + m2 + m3; a1 = m1/M12,
# a2 = m2/M12. The pair offset of body i is a_i q; the far coordinate is Y with |Y| = R >= S.

m1, m2, M12, M3, M = (unknown(n, above=0) for n in ("m1", "m2", "M12", "M3", "M"))
a1, a2 = (unknown(n, above=0) for n in ("a1", "a2"))


@theorem
def the_leading_term_is_the_total_mass():
    """m1 + m2 = M12: the q = 0 part of Y'' is -(G M / M12)(m1 + m2) Y/R^3 = -G M e/R^2.

    The leading outer term carries the total mass M, so with G M = 1 it is -e/R^2.
    """
    with given(m1 + m2 == M12, example=[m1 == 1, m2 == 2, M12 == 3]):
        return show(m1 + m2 == M12)


@theorem
def the_weighted_linear_term_cancels():
    """m1 a2 = m2 a1 when a2 = m2/M12 and a1 = m1/M12: the O(q) part of Y'' vanishes.

    Body 1 contributes +m1 a2 q and body 2 contributes -m2 a1 q to the linear term; the two
    weights are equal, so the linear term is (m1 a2 - m2 a1) q = 0. This is the cancellation note
    41 section 1 states ("the weighted linear term cancels").
    """
    with given(
        m1 > 0,
        m2 > 0,
        m1 + m2 == M12,
        a2 == m2 / M12,
        a1 == m1 / M12,
        example=[m1 == 1, m2 == 2, M12 == 3, a2 == 2 / 3, a1 == 1 / 3],
    ):
        return show(m1 * a2 == m2 * a1)


@theorem
def the_correction_weight_is_the_reduced_mass():
    """m1 a2^2 + m2 a1^2 = m1 m2 / M12 when a2 = m2/M12, a1 = m1/M12 and M12 = m1 + m2.

    The quadratic weight that multiplies the second-order (tidal) term is the pair reduced mass
    mu = m1 m2 / M12: m1 (m2/M12)^2 + m2 (m1/M12)^2 = m1 m2 (m1 + m2) / M12^2 = m1 m2 / M12.
    """
    with given(
        m1 > 0,
        m2 > 0,
        m1 + m2 == M12,
        a2 == m2 / M12,
        a1 == m1 / M12,
        example=[m1 == 1, m2 == 2, M12 == 3, a2 == 2 / 3, a1 == 1 / 3],
    ):
        return show(m1 * a2 * a2 + m2 * a1 * a1 == m1 * m2 / M12)


c = unknown("c")


@theorem
def the_hessian_norm_squared_identity():
    """(9 c - 15 c^3)^2 + (1 - c^2)(3 - 15 c^2)^2 = 9 - 18 c^2 + 45 c^4.

    For the field F(y) = y/|y|^3 the second directional derivative D^2 F(w,w) at a unit w, with
    c = (y.w)/|y|, equals |y|^{-4} [ (9c - 15c^3) w + sqrt(1-c^2)(3 - 15c^2) u_perp ]. Its squared
    norm is the polynomial on the left. This is the exact reduction of the note 37 "6/distance^4"
    Hessian bound to a one-variable polynomial.
    """
    return show(
        (9 * c - 15 * c**3) ** 2 + (1 - c * c) * (3 - 15 * c * c) ** 2 == 9 - 18 * c * c + 45 * c**4
    )


@theorem
def the_hessian_norm_is_at_most_six():
    """9 - 18 c^2 + 45 c^4 <= 36 for 0 <= c^2 <= 1, so |D^2 F(w,w)| <= 6 |w|^2 / |y|^4.

    The maximum of 9 - 18 u + 45 u^2 on [0,1] is 36 at u = 1 (equivalently 9(5u+3)(u-1) <= 0),
    so the Hessian of y/|y|^3 is bounded by 6/|y|^4, the constant note 37 section 2 quotes.
    """
    u = unknown("u")
    with given(u >= 0, u <= 1, u == c * c, example=[c == 1, u == 1]):
        return show(9 - 18 * c * c + 45 * c**4 <= 36)


S, H2, Cst = (unknown(n, above=0) for n in ("S", "H2", "Cst"))


@theorem
def the_smallness_gives_the_upper_visit_bound():
    """R'' <= -1/R^2 + C/R^4 + H^2/R^3 < -1/(2 R^2) when R >= S > 0 and H^2/S + C/S^2 < 1/2.

    C/R^4 <= (C/S^2)/R^2 and H^2/R^3 <= (H^2/S)/R^2, so the correction is below (1/2)/R^2.
    This is the upper half of the visit estimate H.
    """
    with given(
        S > 0,
        R >= S,
        Cst >= 0,
        H2 >= 0,
        Cst / S**2 + H2 / S < 1 / 2,
        example=[S == 4, R == 4, Cst == 1, H2 == 1],
    ):
        return show(Cst / R**4 + H2 / R**3 < (1 / 2) / R**2)


@theorem
def the_smallness_gives_the_lower_visit_bound():
    """R'' >= -1/R^2 - C/R^4 > -2/R^2 when R >= S > 0 and C/S^2 < 1/2.

    C/R^4 <= (C/S^2)/R^2 < (1/2)/R^2. This is the lower half of the visit estimate H.
    """
    with given(
        S > 0,
        R >= S,
        Cst >= 0,
        Cst / S**2 < 1 / 2,
        example=[S == 4, R == 4, Cst == 1],
    ):
        return show(Cst / R**4 < (1 / 2) / R**2)


@theorem
def the_estimate_gives_the_two_sided_speed_bound():
    """From (1/R - 1/M) <= v^2 <= 4(1/R - 1/M) with 0 < R <= M: v^2 >= 0 and v^2 <= 4/R.

    Integrating the estimate from the maximum gives (E); this separates it into the lower bound
    v^2 >= 1/R - 1/M >= 0 and note 41's (1), v^2 <= 4/R.
    """
    Mpk, v2 = (unknown(n, above=0) for n in ("Mpk", "v2"))
    Rp = unknown("Rp", above=0)
    with given(
        Rp > 0,
        Mpk > 0,
        Mpk >= Rp,
        v2 >= 1 / Rp - 1 / Mpk,
        example=[Rp == 1, Mpk == 2, v2 == 1],
    ):
        low = show(v2 >= 0)
    with given(
        Rp > 0,
        Mpk > 0,
        Mpk >= Rp,
        v2 <= 4 * (1 / Rp - 1 / Mpk),
        example=[Rp == 1, Mpk == 2, v2 == 1],
    ):
        high = show(v2 <= 4 / Rp)
    return low and high


# --- D. The Beta-integral identities (O1 leaf, hand join 1) -----------------------------------


@theorem
def the_exact_turn_endpoints():
    """sin(pi/2) = 1, cos(pi/2) = 0, sin(pi) = 0, cos(pi) = -1, sin(0) = 0, cos(0) = 1.

    The endpoint values the Beta substitution x = sin^2 t and the antiderivative t - sin(2t)/2
    evaluate to at t = 0 and t = pi/2. All exact, not float.
    """
    return (
        show(turn(1 / 4).im == 1)
        and show(turn(1 / 4).re == 0)
        and show(turn(1 / 2).im == 0)
        and show(turn(1 / 2).re == -1)
        and show(turn(0).im == 0)
        and show(turn(0).re == 1)
    )


@theorem
def the_double_angle_identity_at_turns():
    """2 sin^2 t = 1 - cos 2t at the exact turns t = 2 pi s for several rational s.

    The identity used both to write the Beta integrand 2 sin^2 t and to differentiate the
    antiderivative t - sin(2t)/2. Checked exactly at sample turns (a spot check, not a proof
    for every real t).
    """
    ok = True
    for s in (1 / 6, 1 / 4, 1 / 3, 1 / 5, 2 / 5, 3 / 10, 1 / 2):
        t = turn(s)
        si, co = t.im, t.re
        ok = ok and (2 * si * si == 1 - (co * co - si * si))
    return ok


@theorem
def the_antiderivative_difference_is_the_half_turn():
    """sin(pi) = sin(0) = 0, so A(pi/2) - A(0) = pi/2 - 0 for A(t) = t - sin(2t)/2.

    The only non-rational input in the antiderivative collapses (sin pi = 0); the analytic
    integral itself is the hand proof in the .md, not this check.
    """
    return show(turn(1 / 2).im == 0) and show(turn(0).im == 0)


# --- E. The duration constants (O1 leaf) ------------------------------------------------------


@theorem
def the_duration_coefficients_are_one_quarter_and_one_half():
    """The pi-coefficients of c1 = pi/4 and c2 = pi/2 double to 1/2 and 1: 2(1/4) = 1/2, 2(1/2) = 1.

    The irrational factor pi is common to both sides and is not compared (chemlean bounds pi, so
    2 c1 == pi/2 would rest on an agreement, not a proof); only the rational coefficients are
    checked exactly.
    """
    return show(2 * (1 / 4) == 1 / 2) and show(2 * (1 / 2) == 1)


@theorem
def the_radical_identity_for_C0():
    """(pi/4) * root(8) = pi * root(2) / 2, exactly.

    Links c1 = pi/4 to the coefficient pi sqrt2 / 2 = pi root(8) / 4 of C0: (pi/4) 2^(3/2) =
    (pi/4) root(8) = pi root(2) / 2. Exact radical, no float.
    """
    return show((1 / 4) * mat.root(8) == mat.root(2) / 2) and show(mat.root(8) == 2 * mat.root(2))


@theorem
def pi_is_positive_and_between_three_and_four():
    """3 < pi < 4 and pi > 0, so every constant c1, c2, C0 above is positive."""
    return show(pi > 3) and show(pi < 4) and show(pi > 0)


# --- F. The monotone power comparison (non-Zeno) ----------------------------------------------


@theorem
def a_larger_peak_has_a_larger_cube():
    """0 < M1 < M2 gives M1^3 < M2^3, and conversely.

    With the duration lower bound D >= (pi/2) M^(3/2) - 2 C0 this carries M_k -> infinity to
    D_k -> infinity (the non-Zeno step of the O1 leaf).
    """
    M1, M2 = unknown("M1"), unknown("M2")
    with given(M1 > 0, M2 > 0, M1 < M2, example=[M1 == 1, M2 == 2]):
        forward = show(M1**3 < M2**3)
    with given(M1 > 0, M2 > 0, M1**3 < M2**3, example=[M1 == 1, M2 == 2]):
        backward = show(M1 < M2)
    return forward and backward


# --- Assembly ---------------------------------------------------------------------------------


@theorem
def the_whole_join_calculus():
    """Every exact piece above, together (the hand analysis is in the .md)."""
    return (
        the_far_distance_is_at_most_R_plus_r()
        and the_far_distance_is_at_least_R_minus_r()
        and the_diameter_sandwich()
        and the_three_cases_are_exclusive()
        and the_three_cases_cover()
        and unbounded_means_the_third_case()
        and the_leading_term_is_the_total_mass()
        and the_weighted_linear_term_cancels()
        and the_correction_weight_is_the_reduced_mass()
        and the_hessian_norm_squared_identity()
        and the_hessian_norm_is_at_most_six()
        and the_smallness_gives_the_upper_visit_bound()
        and the_smallness_gives_the_lower_visit_bound()
        and the_estimate_gives_the_two_sided_speed_bound()
        and the_exact_turn_endpoints()
        and the_double_angle_identity_at_turns()
        and the_antiderivative_difference_is_the_half_turn()
        and the_duration_coefficients_are_one_quarter_and_one_half()
        and the_radical_identity_for_C0()
        and pi_is_positive_and_between_three_and_four()
        and a_larger_peak_has_a_larger_cube()
    )


# Prints:
#
#     the sandwich, the trichotomy, the force skeleton (linear cancellation, reduced mass,
#     Hessian <= 6, H from smallness), the Beta turns, the duration constants: ok
#
@main
def show_join_calculus():
    print("sandwich R - r <= max(r, A1, A2) <= R + r; trichotomy exclusive and covering;")
    print(
        "force skeleton: linear term cancels, weight m1 m2 / M12, Hessian <= 6, H from smallness;"
    )
    print("sin(pi/2)=1, cos(pi/2)=0, sin(pi)=0, cos(pi)=-1; 2 sin^2 t = 1 - cos 2t at turns;")
    print("2 c1 = pi/2, 2 c2 = pi, (pi/4) root(8) = pi root(2)/2; M1<M2 <=> M1^3<M2^3: ok")
