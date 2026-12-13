"""Leaf r2-g8-o-close-encounter-transitions: O3 for infinitely many passages, uniform in the peak.

Scalar and polynomial checks for the hand proof in the .md. Plane, exact. No float.

Hand joins (no program checks them; all are in the .md):
- The drift lemma of r2-g1-drift-bootstrap-nohit (conclusions (i) to (v), the rates
  |eps'| <= K_eps/R^3, |s'| <= K_s/R^3, |h'| <= K_h/R^3, the integral of R^-3 <= c3 S^-3/2, and
  R'' <= -mt/(2 R^2) on a good interval) is the named sorry `drift_lemma_uniform_in_B`.
- The tidal theorem (|T| <= 16 m3 r/R^3, |U| <= 12 mt r^2/R^4) is inside that sorry.
- The vector steps (b' formula in 3D, N' = h x N / R^2) are read from the scalar planar identities here.
- Kepler: |u|^2 = kappa (2/r - 1/a), r <= a(1+e), |s|^2 = kappa a (1-e^2). Textbook, not looked up.
- The finite certificate of the compact passage on the phase-saturated set is the named sorry
  `compact_certificate_on_saturated_set`. Its soundness is r2-g8-o-validated-flow (named sorry
  `validated_flow_is_sound`). The gate of note 107 is `note_107_gate`.
- That the passage ends at a launch inside N (closure F(N) in N, restored margin, peak growth)
  is the named sorry `closure_of_the_passage_map`. This lemma does not prove it.
"""

from chemlean import *


@theorem
def drift_lemma_uniform_in_B():
    return sorry(
        "r2-g1-drift-bootstrap-nohit: on [t0, t1] (t1 = first return, maybe infinity) R >= S, "
        "|a - a0| <= da/2, e <= 1 - eta/2, |h| <= 2 h_max, other gaps >= 10 a_hi > r, "
        "rates K_eps, K_s, K_h over R^3, int R^-3 dt <= c3 S^-3/2, R'' <= -mt/(2R^2). "
        "No constant depends on the turn radius B. Hand proof there, tidal theorem a sorry there."
    )


@theorem
def validated_flow_is_sound():
    return sorry("r2-g8-o-validated-flow Theorem S (J1 to J3 textbook ODE, J4 interval evaluation)")


@theorem
def compact_certificate_on_saturated_set():
    return sorry(
        "a finite certificate T1 to T5 of o4 for the compact passage from every state of the "
        "phase-saturated re-entry set Q(N): all inner phases, slow data in the delta box, outer angle in the "
        "theta box, outer energy up to and including the parabolic value. Existence for real data is not shown."
    )


@theorem
def note_107_gate():
    return sorry("notes/107: on a gated level r_jk < t p inside the band max(r_ij, r_ik) <= hg p")


@theorem
def closure_of_the_passage_map():
    return sorry(
        "the exit state of the compact passage lies in N again with the launch margin restored "
        "(O1 to O4 of r2-g1-drift-uniform-S-star section 4, and N3 peak growth of the finite cycle rule)"
    )


# ---------------------------------------------------------------------------
# Part 1. The eccentricity (Laplace) vector drifts at the rate of the tide.
# ---------------------------------------------------------------------------


@theorem
def kepler_part_of_the_eccentricity_vector_cancels():
    # b = (u x s)/kappa - q/r with s = q x u. Unforced, b' = 0. The two components of the cancellation
    # (multiplied by r^3, with r^2 = q.q) are polynomial identities.
    q1, q2, u1, u2 = [unknown(n) for n in ("q1", "q2", "u1", "u2")]
    sig = q1 * u2 - q2 * u1
    r2 = q1**2 + q2**2
    first = -q2 * sig - u1 * r2 + q1 * (q1 * u1 + q2 * u2)
    second = q1 * sig - u2 * r2 + q2 * (q1 * u1 + q2 * u2)
    return show(first == 0) and show(second == 0)


@theorem
def tide_part_of_the_eccentricity_vector_is_a_double_cross_product():
    # kappa b' = T x s + u x (q x T). With s = sigma e_z and q x T = sigma_T e_z:
    # u x (sigma_T e_z) = q (u.T) - T (u.q)   (BAC-CAB), componentwise.
    q1, q2, u1, u2, T1, T2 = [unknown(n) for n in ("q1", "q2", "u1", "u2", "T1", "T2")]
    sigT = q1 * T2 - q2 * T1
    c1 = show(u2 * sigT == q1 * (u1 * T1 + u2 * T2) - T1 * (u1 * q1 + u2 * q2))
    c2 = show(-u1 * sigT == q2 * (u1 * T1 + u2 * T2) - T2 * (u1 * q1 + u2 * q2))
    return c1 and c2


@theorem
def three_terms_are_at_most_three_r_u_T():
    # |kappa b'| <= |T||s| + |q||u.T| + |T||u.q|, with |s| <= r|u|, |u.T| <= |u||T|, |u.q| <= r|u|.
    Tn, sn, r, un, ut, uq = [unknown(n) for n in ("Tn", "sn", "r", "un", "ut", "uq")]
    with given(
        Tn >= 0, r > 0, un >= 0, sn >= 0, ut >= 0, uq >= 0, sn <= r * un, ut <= un * Tn, uq <= r * un
    ):
        return show(Tn * sn + r * ut + Tn * uq <= 3 * r * un * Tn)


@theorem
def r_times_speed_is_bounded_by_the_apsidal_size():
    # |u|^2 = kappa (2/r - 1/a) <= 2 kappa / r, and r <= 2 ahi: (r |u|)^2 <= 4 kappa ahi.
    kappa, r, a, ahi, un = [unknown(n) for n in ("kappa", "r", "a", "ahi", "un")]
    with given(kappa > 0, r > 0, a > 0, ahi > 0, r <= 2 * ahi, un >= 0):
        with given(un**2 == kappa * (2 / r - 1 / a)):
            return show((r * un) ** 2 <= 4 * kappa * ahi)


@theorem
def the_eccentricity_vector_rate_constant():
    # With w = r|u| <= w_max, |T| <= 32 m3 ahi / R^3:  |b'| <= 3 w |T| / kappa <= K_b / R^3, K_b = 96 w_max m3 ahi / kappa.
    w, wmax, kappa, m3, ahi, Tn, R3 = [unknown(n) for n in ("w", "wmax", "kappa", "m3", "ahi", "Tn", "R3")]
    with given(
        kappa > 0, m3 > 0, ahi > 0, R3 > 0, w >= 0, w <= wmax, Tn >= 0, Tn * R3 <= 32 * m3 * ahi
    ):
        return show(3 * w * Tn / kappa * R3 <= 96 * wmax * m3 * ahi / kappa)


# ---------------------------------------------------------------------------
# Part 2. The outer direction and the outer energy: integrals uniform in the turn radius B.
# ---------------------------------------------------------------------------


@theorem
def the_antiderivative_for_the_angular_integral():
    # d/dx [ -2 sqrt(w) ], w = (1-x)/x, has square (dw/dx)^2 / w = 1 / (x^3 (1-x)) = (x^-3/2 (1-x)^-1/2)^2.
    x = unknown("x")
    with given(x > 0, x < 1):
        w = (1 - x) / x
        dw = -1 / x**2
        return show(dw**2 / w == 1 / (x**3 * (1 - x)))


@theorem
def the_angular_integral_is_below_the_B_free_value():
    # int_S^B dR / (R^2 sqrt(1/R - 1/B)) = 2 B^(-1/2) sqrt((B-S)/S) and its square is 4 (B-S)/(B S) <= 4/S.
    B, S = [unknown(n) for n in ("B", "S")]
    with given(S > 0, B > S):
        return show(4 * (B - S) / (B * S) <= 4 / S) and show(4 * (B - S) / (B * S) < 4 / S)


@theorem
def the_limit_B_to_infinity_keeps_the_bound():
    # The same bound 4/S holds for every B > S, so it holds at the limit. Strict for every finite B.
    B1, B2, S = [unknown(n) for n in ("B1", "B2", "S")]
    with given(S > 0, B1 > S, B2 > B1):
        return show((B2 - S) / (B2 * S) >= (B1 - S) / (B1 * S)) and show((B2 - S) / (B2 * S) < 1 / S)


@theorem
def the_swept_angle_bound():
    # Both legs: int dt/R^2 <= 2 * (1/sqrt(mt)) * 2/sqrt(S) = 4/sqrt(mt S). With |h| <= 2 h_max the angle is at most
    # theta_S = 8 h_max / sqrt(mt S).  Squared: theta_S^2 = 64 h_max^2/(mt S) <= theta0^2 iff S >= 64 h_max^2/(mt theta0^2).
    hmax, mt, S, th0 = [unknown(n) for n in ("hmax", "mt", "S", "th0")]
    with given(hmax > 0, mt > 0, th0 > 0, S * mt * th0**2 >= 64 * hmax**2):
        return show(64 * hmax**2 / (mt * S) <= th0**2)


@theorem
def the_outer_speed_square_is_at_most_four_mt_over_R():
    # R'^2 <= 3 mt / R (from Lambda <= 3/2), |h|^2 <= 4 hmax^2, R >= 16 hmax^2 / mt  give  |V|^2 = R'^2 + h^2/R^2 <= 4 mt / R.
    Rp2, h2, R, mt, hmax = [unknown(n) for n in ("Rp2", "h2", "R", "mt", "hmax")]
    with given(R > 0, mt > 0, hmax > 0):
        with given(Rp2 <= 3 * mt / R, h2 <= 4 * hmax**2, R * mt >= 16 * hmax**2):
            return show(Rp2 + h2 / R**2 <= 4 * mt / R)


@theorem
def the_outer_energy_drift_is_of_order_S_to_the_minus_3():
    # |V| |U| <= 2 sm rho * 48 mt ahi^2 rho^8 with rho = R^(-1/2), sm = sqrt(mt), mt = sm^2.
    # rho^9 = rho^6 rho^3 <= rho^6 sig^3 with sig = S^(-1/2) >= rho. So |V||U| <= 96 sm^3 ahi^2 sig^3 rho^6.
    sm, ahi, rho, sig, V, U = [unknown(n) for n in ("sm", "ahi", "rho", "sig", "V", "U")]
    with given(
        sm > 0,
        ahi > 0,
        rho > 0,
        sig >= rho,
        V >= 0,
        U >= 0,
        V <= 2 * sm * rho,
        U <= 48 * sm**2 * ahi**2 * rho**8,
    ):
        return show(V * U <= 96 * sm**3 * ahi**2 * sig**3 * rho**6)


# ---------------------------------------------------------------------------
# Part 3. The excursion floor, and transfer of the pericentre bound of o4 T5.
# ---------------------------------------------------------------------------


@theorem
def pericentre_from_the_spin_alone():
    # q = a(1-e) and s^2 = kappa a (1-e)(1+e), so q = s^2 / (kappa (1+e)) >= s^2 / (2 kappa) for 0 <= e <= 1.
    kappa, a, e, s2 = [unknown(n) for n in ("kappa", "a", "e", "s2")]
    with given(kappa > 0, a > 0, e >= 0, e < 1, s2 == kappa * a * (1 - e) * (1 + e)):
        return show(a * (1 - e) * kappa * (1 + e) == s2) and show(a * (1 - e) >= s2 / (2 * kappa))


@theorem
def the_axis_changes_at_most_in_proportion_to_the_energy():
    # a = kappa / (2 |eps|). a2 - a1 = 2 a1 a2 (|eps1| - |eps2|) / kappa.
    kappa, e1, e2 = [unknown(n) for n in ("kappa", "e1", "e2")]
    with given(kappa > 0, e1 > 0, e2 > 0):
        a1 = kappa / (2 * e1)
        a2 = kappa / (2 * e2)
        return show(a2 - a1 == 2 * a1 * a2 * (e1 - e2) / kappa)


@theorem
def pericentre_difference_splits():
    # a2 (1-e2) - a1 (1-e1) = (a2 - a1)(1 - e2) + a1 (e1 - e2).
    a1, a2, e1, e2 = [unknown(n) for n in ("a1", "a2", "e1", "e2")]
    return show(a2 * (1 - e2) - a1 * (1 - e1) == (a2 - a1) * (1 - e2) + a1 * (e1 - e2))


@theorem
def the_pericentre_loss_is_small():
    # 0 <= 1-e2 <= 1, |da| <= da_max, a1 <= ahi, |de| <= de_max:  q2 >= q1 - da_max - ahi de_max.
    q1, q2, da, de, a1, e2, damax, demax, ahi = [
        unknown(n) for n in ("q1", "q2", "da", "de", "a1", "e2", "damax", "demax", "ahi")
    ]
    with given(
        a1 > 0,
        a1 <= ahi,
        e2 >= 0,
        e2 <= 1,
        da >= -damax,
        de >= -demax,
        damax >= 0,
        demax >= 0,
        q2 - q1 == da * (1 - e2) + a1 * de,
    ):
        return show(q2 >= q1 - damax - ahi * demax)


@theorem
def the_excursion_keeps_every_gap_above_d():
    # pair gap r >= q2 > d when q1 - loss > d; the other two gaps are >= R - 2 ahi >= 10 ahi > d.
    q1, loss, d, R, ahi = [unknown(n) for n in ("q1", "loss", "d", "R", "ahi")]
    with given(d > 0, ahi > 0, q1 - loss > d, R >= 12 * ahi, d <= ahi):
        return show(q1 - loss > d) and show(R - 2 * ahi >= 10 * ahi) and show(R - 2 * ahi > d)


@theorem
def the_constants_only_improve_when_S_grows():
    # Every drift bound is C / T with T = S^(3/2) (or S^(1/2)). A larger section radius never worsens any of them.
    C, T1, T2 = [unknown(n) for n in ("C", "T1", "T2")]
    with given(C >= 0, T1 > 0, T2 >= T1):
        return show(C / T2 <= C / T1)


@theorem
def a_gated_tie_is_impossible():
    # Tie of the two gaps of a shared body at the minimum: r_ij = r_ik = p and r_jk >= p.
    # The gate (note 107, h = 1 is inside every band) gives r_jk < t p with t < 1. Contradiction.
    p, rjk, t = [unknown(n) for n in ("p", "rjk", "t")]
    # The tie state satisfies r_jk >= p > t p, so the gate inequality r_jk < t p fails.
    with given(p > 0, t < 1, t > 0, rjk >= p):
        return show(rjk > t * p)


@theorem
def the_jacobi_change_is_a_one_time_factor():
    # A change of label multiplies a box width by at most phi (< 2) once, when the image box is written in the new
    # chart. The box for the next passage is the stored box of N, not the image. Widths of image boxes do not chain.
    w, phi = [unknown(n) for n in ("w", "phi")]
    with given(w >= 0, phi > 0, phi < 2):
        return show(phi * w < 2 * w + 1)


@theorem
def uniform_passage_of_the_re_entry_set():
    """Assembly (joined by reading). Every conclusion has its constants in S and the masses only."""
    return (
        drift_lemma_uniform_in_B()
        and compact_certificate_on_saturated_set()
        and validated_flow_is_sound()
        and kepler_part_of_the_eccentricity_vector_cancels()
        and tide_part_of_the_eccentricity_vector_is_a_double_cross_product()
        and three_terms_are_at_most_three_r_u_T()
        and r_times_speed_is_bounded_by_the_apsidal_size()
        and the_eccentricity_vector_rate_constant()
        and the_antiderivative_for_the_angular_integral()
        and the_angular_integral_is_below_the_B_free_value()
        and the_swept_angle_bound()
        and the_outer_speed_square_is_at_most_four_mt_over_R()
        and the_outer_energy_drift_is_of_order_S_to_the_minus_3()
        and pericentre_from_the_spin_alone()
        and the_pericentre_loss_is_small()
        and the_excursion_keeps_every_gap_above_d()
        and the_constants_only_improve_when_S_grows()
    )
