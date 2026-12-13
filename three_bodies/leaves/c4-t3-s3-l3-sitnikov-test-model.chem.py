"""Lemma c4-t3-s3-l3-sitnikov-test-model: the Sitnikov problem as the smallest exact model of T3.

What this program shows (exact, no float):
  1. e = 0: the sign of the energy h is a rational test, and h = 0 reduces to the quartic
     (2 z v^2)^2 + v^4 = 16 (Part 1). The only rational point of the parabolic curve is z = 0, v = +-2
     once Fermat's theorem on x^4 - y^4 = w^2 is granted (named sorry).
  2. The Lemma E chain of inequalities for hyperbolic escape, for all real values under its hypotheses
     (Part 2).
  3. The e = 0 twist coefficient of the Duffing expansion (Part 3).
  4. The bounds that put the first-order slope c of the axis parabolic speed v_0(e) = 2 + c e + o(e)
     in [7/12, 17/12], so the rational parabolic start (0, 2) of e = 0 leaves the primary branch (Part 6).
Everything dynamical is a named sorry at the foot.

Joins by reading (no program checks them; the md lists them in full):
  J1. Fermat: x^4 - y^4 = w^2 has no solution in positive integers. Textbook, recalled, not read.
  J2. Moser twist theorem and its use for the stroboscopic Sitnikov map. Recalled, not read.
  J3. Alekseev III Thms 8, 9 and Sitnikov 1960: read as text in r2-g8-o-sitnikov-statement. Not re-read.
  J4. Figueras-Haro-Luque a posteriori KAM, Theorem 2.5: statement read in c1-b5. Proof not checked.
  J5. Martinez Alfaro and Chiralt 1993, Gorodetski and Kaloshin: seen as search snippets. NOT read.
  J6. The hand steps of the md (area argument, bootstrap, Jordan curve, the Melnikov expansion of 7.7).
  J7. Analytic dependence on e of McGehee's parabolic stable arc. Recalled, not read.
No float is used.
"""

from chemlean import *

z, v, w, a, e, s, s0, eta, k, p, q, u, big_a = [
    unknown(x) for x in ("z", "v", "w", "a", "e", "s", "s0", "eta", "k", "p", "q", "u", "A")
]


# --- Part 1. e = 0: exact sign test and the parabolic curve ---------------------------------------
@theorem
def e0_energy_negative_iff_quartic_below_16():
    """e = 0, r = 1/2. Put s = sqrt(z^2 + 1/4), so s > 0 and s^2 = z^2 + 1/4. For v > 0:
    h = v^2/2 - 1/s < 0  iff  v^2 s < 2  iff  v^4 s^2 < 4  iff  v^4 (4 z^2 + 1) < 16."""
    with given(v > 0, s > 0, s * s == z * z + exact("1/4"), v * v * s < 2):
        forward = show(v**4 * (4 * z * z + 1) < 16)
    with given(v > 0, s > 0, s * s == z * z + exact("1/4"), v**4 * (4 * z * z + 1) < 16):
        backward = show(v * v * s < 2)
    return forward and backward


@theorem
def e0_energy_zero_gives_the_fermat_form():
    """h = 0 means v^2 s = 2, so v^4 (z^2 + 1/4) = 4, so (2 z v^2)^2 + v^4 = 16."""
    with given(v > 0, s > 0, s * s == z * z + exact("1/4"), v * v * s == 2):
        return show((2 * z * v * v) ** 2 + v**4 == 16)


@theorem
def e0_energy_zero_in_integers():
    """v = p/q. Then 16 q^4 = p^4 (4 z^2 + 1), so u = 2 z p^2 satisfies u^2 + p^4 = (2 q)^4.
    A rational whose square is an integer is an integer (hand, rational root theorem)."""
    with given(q > 0, p > 0, u == 2 * z * p * p, p**4 * (4 * z * z + 1) == 16 * q**4):
        return show(u * u + p**4 == (2 * q) ** 4)


@theorem
def the_centre_start_is_on_the_parabolic_curve():
    """z = 0, v = 2 is the escape speed from the centre: v^4 (4 z^2 + 1) = 16, so h = 0. At z = 3/4,
    v = 2 the quartic is 16 * 13/4 = 52 > 16, so h > 0 (hyperbolic escape); at z = 3/4, v = 1 it is
    13/4 < 16, so h < 0 (bounded)."""
    quartic = lambda zz, vv: vv**4 * (4 * zz * zz + 1)  # noqa: E731
    return quartic(0, 2) == 16 and quartic(exact("3/4"), 2) > 16 and quartic(exact("3/4"), 1) < 16


@theorem
def fermat_quartic_descent():
    return sorry(
        "J1 (Fermat, Euler): x^4 - y^4 = w^2 has no solution in positive integers x, y, w. Used with "
        "x = 2 q, y = p, w = u: u^2 + p^4 = (2 q)^4 and p > 0 force u = 0, then p = 2 q, then q = 1 "
        "by gcd(p, q) = 1, so v = +-2 and z = 0. Not read; exhaustive search q < 1500 found only (p, q) = (2, 1)"
    )


@theorem
def e0_rational_parabolic_points_are_the_centre_starts():
    """Chain: Fermat form (Part 1), integer reduction, Fermat descent."""
    return e0_energy_zero_gives_the_fermat_form() and e0_energy_zero_in_integers() and fermat_quartic_descent()


# --- Part 2. Lemma E: the inequality chain for hyperbolic escape ------------------------------------
@theorem
def lemma_e_threshold_is_met_at_the_start():
    """Let a > 0 be the height at time T, v > w > 0 the speed, e in [0, 1). Let s0 in (0, 1/a] stand for
    (a^2 + r^2)^(-1/2), so eta = v^2/2 - s0 is the energy-like quantity h(T). If
    v^2 > w^2 + 2/a + e/(4 w a^2) then 2 eta - e/(4 w a^2) > w^2. This is the strict start of the bootstrap."""
    with given(a > 0, w > 0, v > w, e >= 0, e < 1, s0 > 0, s0 * a <= 1, v * v * (4 * w * a * a) > 4 * w**3 * a * a + 8 * w * a + e):
        # multiply the hypothesis by 1/(4 w a^2): v^2 > w^2 + 2/a + e/(4 w a^2); and 2 s0 <= 2/a.
        return show(2 * (v * v / 2 - s0) * (4 * w * a * a) - e > w * w * (4 * w * a * a))


@theorem
def lemma_e_integral_of_the_decay_rate():
    """With z(t) >= a + w (t - T), the integral of (e/4) z^-3 from T to T + S is at most
    (e/4) (1/(2 w)) (1/a^2 - 1/x^2) with x = a + w S, because d/ds [ -(a + w s)^-2 / (2 w) ] = (a + w s)^-3.
    So it stays below e/(8 w a^2). Shown here: the closed form is below the bound for every x > a > 0."""
    with given(a > 0, w > 0, e >= 0, v > a):
        # v plays x = a + w S here. (1/a^2 - 1/v^2) < 1/a^2 because 1/v^2 > 0.
        return show(1 / (2 * w) * (1 / (a * a) - 1 / (v * v)) < 1 / (2 * w * a * a))


@theorem
def lemma_e_bootstrap_and_converse():
    return sorry(
        "hand, md section 4: continuity argument that v > w on [T, inf), the limit of h by integrability of "
        "|h'| <= (e/4) z^-3, and the converse: a start with z -> inf, v -> v_inf > 0 meets the condition "
        "with w = v_inf / 2 for large T"
    )


@theorem
def lemma_e():
    return lemma_e_threshold_is_met_at_the_start() and lemma_e_integral_of_the_decay_rate() and lemma_e_bootstrap_and_converse()


# --- Part 3. e = 0 twist at the origin -----------------------------------------------------------------
@theorem
def e0_duffing_coefficients():
    """r = 1/2: z'' = -8 z (1 + 4 z^2)^(-3/2) = -8 z + 48 z^3 - ... because (1 + x)^(-3/2) = 1 - (3/2) x + ... and
    x = 4 z^2 gives 8 * (3/2) * 4 = 48. So z'' + w0^2 z + b z^3 = 0 with w0^2 = 8, b = -48, and the amplitude
    law w(A) = w0 + 3 b A^2 / (8 w0) has slope 3 b / (8 w0) < 0. Its square is 9 b^2 / (64 * 8) = 81/2."""
    w02, b = 8, -48
    slope_squared = exact("9") * b * b / (64 * w02)
    return 8 * exact("3/2") * 4 == 48 and slope_squared == exact("81/2") and 3 * b < 0


@theorem
def moser_twist_theorem_for_the_stroboscopic_map():
    return sorry(
        "J2: an analytic area-preserving map of an annulus, within e of an integrable twist map "
        "(angle, action) -> (angle + 2 pi w(action), action) with w' != 0, keeps invariant analytic circles of "
        "Diophantine rotation number, and they enclose the origin if the map fixes the origin and preserves "
        "area on the disc. The size e1 is not explicit. Recalled, not read"
    )


@theorem
def the_stroboscopic_map_is_analytic_in_e_near_zero():
    return sorry(
        "hand, md section 3: r(t; e) = (1 - e cos E)/2 with E - e sin E = t is analytic in (e, t) for |e| < 1 "
        "(implicit function theorem), the field is analytic where r > 0, solutions are global, so P_e is "
        "analytic in (e, z, v)"
    )


@theorem
def interior_of_B_is_not_empty_for_small_e():
    """Part (a), conditional. The e = 0 data are checked above; the dynamics are the two sorries."""
    return (
        e0_duffing_coefficients()
        and moser_twist_theorem_for_the_stroboscopic_map()
        and the_stroboscopic_map_is_analytic_in_e_near_zero()
    )


# --- Part 4. Invariant circle: the trapping step and the area obstruction ----------------------------
@theorem
def an_invariant_jordan_curve_encloses_a_bounded_invariant_disc():
    return sorry(
        "hand, md section 5, from the Jordan curve theorem: a homeomorphism of the plane that maps a Jordan "
        "curve C onto itself maps Int C onto Int C (it maps the bounded component of the complement to a "
        "bounded component of the complement of its image, which is the same curve)"
    )


@theorem
def no_finite_union_of_boxes_traps_strictly():
    return sorry(
        "hand, md section 6: if K is a finite union of closed boxes (so K is the closure of its interior) and "
        "P is an area-preserving homeomorphism of the plane, then P(K) inside int K is impossible: K \\ P(K) is "
        "relatively open in K and contains a boundary point of K, so it has positive area, but "
        "area(P(K)) = area(K) is finite"
    )


# --- Part 5. What is not shown ----------------------------------------------------------------------------
@theorem
def a_posteriori_kam_certificate_for_a_given_rational_e():
    return sorry(
        "J4 with the complex-strip gap of c1-b5: a validated approximate invariant circle of P_e for a named "
        "rational e, its defect, a Diophantine constant of its rotation number, and the constants of "
        "Figueras-Haro-Luque. Not done here, not even for one e"
    )


@theorem
def rational_point_on_the_stable_manifold_for_e_positive():
    return sorry(
        "OPEN (md section 7.3): for a rational e in (0, 1), is W^s_e meeting Q^2 empty? W^s_e is a countable "
        "union of compact analytic arcs P^-n(gamma); no theorem excludes a rational point and none forces an "
        "algebraic relation"
    )


@theorem
def interior_coverage_of_the_bounded_set():
    return sorry(
        "OPEN (md section 5.3): is every point of int B_e inside a certifiable analytic invariant circle? "
        "Unknown; it fails if some bounded open chaotic region has no invariant circle inside it"
    )


# --- Part 6. The axis branch of W^s: the e = 0 coincidence (0, 2) breaks at first order (md 7.7) ----------
mel_i, mel_k, mel_j, tt, ww, qq, cc = [unknown(x) for x in ("I", "K", "J", "t", "w4", "q", "c")]


@theorem
def axis_change_of_variables_constant():
    """Along the e = 0 parabolic orbit from (0, 2), v = sqrt(2) (z^2 + 1/4)^(-1/4), so
    K = int_0^inf (z0^2 + 1/4)^(-3/2) dt = (1/sqrt 2) int_0^inf (z^2 + 1/4)^(-5/4) dz, and z = u/2 gives
    K = (1/sqrt 2)(1/2) 4^(5/4) J with J = int_0^inf (1 + u^2)^(-5/4) du. Here 4^(5/4) = 4 sqrt 2; with q
    standing for sqrt 2 (any q > 0 will do for this identity): (1/q)(1/2)(4 q) = 2. So K = 2 J."""
    with given(qq > 0):
        return show(4 * qq / (2 * qq) == 2)


@theorem
def axis_integrand_below_one_on_the_unit_interval():
    """w4 stands for ((1 + u^2)^(-5/4))^4 = (1 + u^2)^(-5). For t = 1 + u^2 >= 1: w4 <= 1."""
    with given(tt >= 1, ww > 0, ww * tt**5 == 1):
        return show(ww <= 1)


@theorem
def axis_integrand_below_the_power_tail():
    """For u >= 1: (1 + u^2)^(-5) <= u^(-10), the fourth power of (1+u^2)^(-5/4) <= u^(-5/2).
    With int_0^1 1 du = 1 and int_1^inf u^(-5/2) du = 2/3 (hand), J <= 5/3."""
    with given(u >= 1, tt == 1 + u * u, ww > 0, ww * tt**5 == 1):
        return show(ww * u**10 <= 1)


@theorem
def axis_parabolic_slope_is_between_7_12_and_17_12():
    """md 7.7: v_0(e) = 2 + c e + O(e^2) with c = 1 - I/8, where I = int_0^inf sin t (z0^2+1/4)^(-3/2) dt
    and |I| <= K = 2 J <= 10/3. So 7/12 <= c <= 17/12, and c > 0."""
    with given(mel_j <= exact("5/3"), mel_k == 2 * mel_j, mel_i <= mel_k, -mel_k <= mel_i, cc == 1 - mel_i / 8):
        return show(cc >= exact("7/12")) and show(cc <= exact("17/12"))


@theorem
def axis_first_order_energy_balance():
    """Along the perturbed parabolic orbit h_inf = 0: v_0^2/2 - 2/(1-e) + (e/4) I + o(e) = 0. The e-derivative
    at e = 0, v_0 = 2: 2 v_0'(0) - 2 + I/4 = 0. Shown: this linear relation gives c = 1 - I/8; and
    d/de[-2/(1-e)] = -2/(1-e)^2 is -2 at e = 0."""
    with given(2 * cc - 2 + mel_i / 4 == 0):
        lin = show(cc == 1 - mel_i / 8)
    return lin and -2 / (1 - 0) ** 2 == -2


@theorem
def parabolic_stable_arc_is_analytic_in_e():
    return sorry(
        "J7: McGehee's stable set of parabolic infinity, with the parameter e: near the e = 0 orbit of (0, 2) the "
        "time-0 stable arc W^s_{e,0} is a graph v = g(e, z), real analytic (C^1 suffices) in (e, z) near (0, 0), "
        "and transverse to the axis z = 0, separating first-excursion escape (above) from return (below). Recalled from McGehee 1973 as read in r2-g8-o-sitnikov-statement "
        "(OCR text); the parameter dependence is not stated there and was not read"
    )


@theorem
def first_order_melnikov_for_the_axis_parabolic_speed():
    return sorry(
        "hand, md 7.7: d/de of h_inf along the perturbed parabolic orbit equals -2 + I/4, with the tail controlled "
        "by |h'| <= (e/4) |z|^-3 and z0(t) ~ (9/2)^(1/3) t^(2/3) uniformly near e = 0 (dominated convergence). "
        "Not written out in full"
    )


@theorem
def the_centre_start_leaves_the_primary_parabolic_branch():
    """For small e > 0, v_0(e) = 2 + c e + o(e) with c >= 7/12 > 0, so v_0(e) > 2: the rational start (0, 2),
    parabolic at e = 0, is not on the primary branch W^s_{e,0} for small e > 0."""
    return (
        axis_change_of_variables_constant()
        and axis_integrand_below_one_on_the_unit_interval()
        and axis_integrand_below_the_power_tail()
        and axis_parabolic_slope_is_between_7_12_and_17_12()
        and axis_first_order_energy_balance()
        and parabolic_stable_arc_is_analytic_in_e()
        and first_order_melnikov_for_the_axis_parabolic_speed()
    )


@theorem
def rational_e_with_rational_axis_parabolic_speed():
    return sorry(
        "OPEN (md 7.7, N7): is there a rational e in (0, e2) with v_0(e) rational? Equivalently, does the "
        "countable set v_0^-1(Q) meet Q? v_0 is a nonconstant real-analytic germ defined by a nonlinear flow; "
        "no transcendence tool applies"
    )
