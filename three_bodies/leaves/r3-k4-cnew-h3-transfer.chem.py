"""Scalar checks for the transfer of H33 (h331, h332) to C_new (leaf r3-k4-cnew-h3-transfer).

Joins by reading (nothing here checks them; they are the named sorries of the last theorem):
  S-avg   h332 J1 to J5 are statements in the coordinates of the normal form (1) of note 183,
          so h332 C1, C2 hold for (C*, phi_new) on the sections theta_new = 0 with M1, M2.
  S-rem   C_new = C* + R with |R| <= K0 p^12 (r3-k4-cnew-definition, its sorry S-rem).
  S-shift at sections, C_old - C_new = k W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8),
          k = 3 nu sqrt K / 8 (r3-k4-cnew-section-shift (5.1), resting on its five sorries).
  S-dir   the change of coordinates moves c, k and the direction of A by O_d(p^6)
          (note 184 section 2, one sentence, read; no leaf shows it).
  J23     h331 J2 (c = O(p)) and J3 (alignment of phi within eps of pi Z on the window).
This file proves no dynamics. No float run is used. P is the number pi, a positive unknown;
s stands for sqrt K, so s^2 = K.
"""

from chemlean import *


@theorem
def the_averaged_slope_is_false_for_C_old_at_the_section():
    """Why h332 is a proof for C_new and not for C_old (section 2 of the md).

    h332 (3.1) says dC/dtheta = Lambda W x y up to relative O(p^4), so |dC/dtheta| <= K p^7 at
    y = 0. For C_old the section-shift leaf section 5 finds an oscillating part
    2 a0 p^3 W c sin 2 lam = (3 nu/4) W p^4 sin 2 lam there. Both cannot hold once K p^3 < 3 nu W/4.
    """
    a0, sg, nu, W, p, K = (unknown(n) for n in ("a0", "sigma", "nu", "W", "p", "K"))
    with given(
        a0 > 0,
        nu > 0,
        W > 0,
        p > 0,
        K >= 0,
        a0 * sg == 3 * nu / 8,
        K * p**3 < 3 * nu * W / 4,
        example=[a0 == 1, sg == 3 / 8, nu == 1, W == 1, p == 1 / 2, K == 1],
    ):
        return show(2 * a0 * p**3 * W * (sg * p) == (3 * nu / 4) * W * p**4) and show(
            K * p**7 < (3 * nu / 4) * W * p**4
        )


@theorem
def the_remainder_R_is_invisible_in_both_rows():
    """|R| <= K0 p^12 at two sections: D0 moves by at most (K0/(P a0)) p^9, which is <= eta p^4
    once K0 p^5 <= P a0 eta; and R itself is <= eta p^3 in the phi row once K0 p^9 <= eta."""
    K0, a0, p, P, eta = (unknown(n) for n in ("K0", "a0", "p", "P", "eta"))
    with given(
        K0 >= 0, a0 > 0, p > 0, P > 0, eta >= 0, K0 * p**5 <= P * a0 * eta, K0 * p**9 <= eta
    ):
        return (
            show(2 * K0 * p**12 / (2 * P * a0 * p**3) == (K0 / (P * a0)) * p**9)
            and show((K0 / (P * a0)) * p**9 <= eta * p**4)
            and show(K0 * p**12 <= eta * p**3)
        )


@theorem
def C1_with_an_additive_constant():
    """|D0 C_a| <= m1 p^4 and |D0 C_a - D0 C_b| <= k p^4 give |D0 C_b| <= (m1 + k) p^4.
    Used twice: C* to C_new (k = eta), and C_new to C_old (k = nu K (1 + A1)^3/(2 P gamma) + eta)."""
    w, u, m1, k, p = (unknown(n) for n in ("w", "u", "m1", "k", "p"))
    with given(
        p > 0,
        m1 >= 0,
        k >= 0,
        w <= m1 * p**4,
        w >= -m1 * p**4,
        w - u <= k * p**4,
        w - u >= -k * p**4,
    ):
        return show(u <= (m1 + k) * p**4) and show(u >= -(m1 + k) * p**4)


@theorem
def the_cost_of_going_to_C_old_is_the_ledger_J():
    """Two sections, each C_old - C_new = k W^3 p^7 cos 2 lam_i, k = 3 nu s/8, divided by
    Delta = 2 P a0 p^3, with a0 s = 3 gamma/4: the increment differs by
    (nu K/(4 P gamma)) W^3 [cos 2 lam_1 - cos 2 lam_0] p^4, the J of the ledger, of size at most
    (nu K/(2 P gamma)) W^3 p^4."""
    nu, s, a0, g, P, p, W, c1, c0 = (
        unknown(n) for n in ("nu", "s", "a0", "gamma", "P", "p", "W", "c1", "c0")
    )
    with given(
        nu > 0,
        s > 0,
        a0 > 0,
        g > 0,
        P > 0,
        p > 0,
        W > 0,
        a0 * s == 3 * g / 4,
        c1 <= 1,
        c1 >= -1,
        c0 <= 1,
        c0 >= -1,
        example=[nu == 1, s == 1, a0 == 3 / 4, g == 1, P == 3, p == 1, W == 1, c1 == 0, c0 == 0],
    ):
        k = 3 * nu * s / 8
        J = (k * W**3 * p**7 * (c1 - c0)) / (2 * P * a0 * p**3)
        return (
            show(J * (4 * P * g) == nu * s**2 * W**3 * (c1 - c0) * p**4)
            and show(nu * s**2 * W**3 * (c1 - c0) <= 2 * nu * s**2 * W**3)
            and show(nu * s**2 * W**3 * (c1 - c0) >= -2 * nu * s**2 * W**3)
        )


@theorem
def C2_with_a_tiny_addition():
    """r_a = D0 phi - (C_a - sigma p), |r_a| <= M2 p^3, |C_a - C_b| <= Kd p^7, Kd p^4 <= eta:
    then |r_b| <= (M2 + eta) p^3. (Used for C* to C_new; for C_old it also needs the phi shift.)"""
    r, rn, M2, Kd, eta, p, e = (unknown(n) for n in ("r", "rn", "M2", "Kd", "eta", "p", "e"))
    with given(
        p > 0,
        M2 >= 0,
        Kd >= 0,
        eta >= 0,
        r <= M2 * p**3,
        r >= -M2 * p**3,
        e <= Kd * p**7,
        e >= -Kd * p**7,
        rn == r - e,
        Kd * p**4 <= eta,
    ):
        return show(rn <= (M2 + eta) * p**3) and show(rn >= -(M2 + eta) * p**3)


@theorem
def D0_v_is_lipschitz_in_s():
    """Delta = 2 P a0 p^3; one section moves s = p^2 tau by p^2 Delta; |D0 C| <= M p^4 gives
    |v_{n+1} - v_n| = Delta |D0 C| / p^2 <= M p^2 Delta: Lipschitz constant M in s. Size only."""
    M, a0, p, P = (unknown(n) for n in ("M", "a0", "p", "P"))
    with given(M >= 0, a0 > 0, p > 0, P > 0):
        Delta = 2 * P * a0 * p**3
        return show(Delta * (M * p**4) / p**2 == M * (p**2 * Delta))


@theorem
def the_phi_error_is_c1_p_per_unit_s():
    """Step (c) of h331: |E| <= M2 p^3 (m Delta) = c1 p (p^2 m Delta) with c1 = M2. Size only."""
    M2, p, m, Delta = (unknown(n) for n in ("M2", "p", "m", "Delta"))
    with given(M2 >= 0, p > 0, m >= 0, Delta > 0):
        return show(M2 * p**3 * (m * Delta) == M2 * p * (p**2 * (m * Delta)))


@theorem
def the_alignment_moves_into_new_coordinates():
    """|phi_old - j P| <= eps and |phi_new - phi_old| <= d give |phi_new - j P| <= eps + d."""
    po, pn, j, P, eps, d = (unknown(n) for n in ("po", "pn", "j", "P", "eps", "d"))
    with given(eps >= 0, d >= 0, po - j * P <= eps, j * P - po <= eps, pn - po <= d, po - pn <= d):
        return show(pn - j * P <= eps + d) and show(j * P - pn <= eps + d)


@theorem
def the_alignment_shift_is_absorbed_into_c1():
    """With eps' = eps + Kf p^6 the bound 8 M eps' + 2 M c1 lambda p is at most
    8 M eps + 2 M (c1 + eta) lambda p once 4 Kf p^5 <= eta lambda."""
    M, eps, Kf, p, c1, L, eta = (unknown(n) for n in ("M", "eps", "Kf", "p", "c1", "L", "eta"))
    with given(M > 0, eps >= 0, Kf >= 0, p > 0, c1 >= 0, L > 0, eta >= 0, 4 * Kf * p**5 <= eta * L):
        return show(
            8 * M * (eps + Kf * p**6) + 2 * M * c1 * L * p
            <= 8 * M * eps + 2 * M * (c1 + eta) * L * p
        )


@theorem
def case_B_is_excluded_by_explicit_thresholds():
    """With eps <= M lam^2/4 and q = c1 p <= M lam/2, the travel bound lam V/2 - q lam <= 2 eps
    forces V <= 2 M lam (Case B of h331 section 4 does not occur)."""
    V, M, lam, eps, q = (unknown(n) for n in ("V", "M", "lam", "eps", "q"))
    with given(
        M > 0,
        lam > 0,
        V > 0,
        eps >= 0,
        q >= 0,
        eps <= M * lam**2 / 4,
        q <= M * lam / 2,
        lam * V / 2 - q * lam <= 2 * eps,
    ):
        return show(V <= 2 * M * lam)


@theorem
def final_bound_in_lambda():
    """Case A with lam = lambda/2: V^2 <= 8 M eps + 4 M q lam is 8 M eps + 2 M c1 lambda p for
    q = c1 p. The thresholds M lam^2/4 and M lam/2 are M lambda^2/16 and M lambda/4."""
    V, M, eps, c1, p, L = (unknown(n) for n in ("V", "M", "eps", "c1", "p", "L"))
    with given(L > 0, M > 0, c1 >= 0, p > 0, V * V <= 8 * M * eps + 4 * M * (c1 * p) * (L / 2)):
        return (
            show(V * V <= 8 * M * eps + 2 * M * c1 * L * p)
            and show(M * (L / 2) ** 2 / 4 == M * L**2 / 16)
            and show(M * (L / 2) / 2 == M * L / 4)
        )


@theorem
def the_physical_v_obeys_the_same_form_of_bound():
    """|v_new| <= b0, v_new^2 <= B, |v_old - v_new| <= k p^5, and p^4 (2 b0 k + k^2 p^5) <= 2 M eta lambda
    give v_old^2 <= B + 2 M eta lambda p. So h331's claim for the physical v holds in the same
    form, with c1 replaced by c1 + eta, not only up to a factor 2."""
    vo, vn, B, b0, k, p, M, eta, L = (
        unknown(n) for n in ("vo", "vn", "B", "b0", "k", "p", "M", "eta", "L")
    )
    with given(
        p > 0,
        k >= 0,
        b0 >= 0,
        M > 0,
        eta >= 0,
        L > 0,
        vn <= b0,
        vn >= -b0,
        vn * vn <= B,
        vo - vn <= k * p**5,
        vn - vo <= k * p**5,
        p**4 * (2 * b0 * k + k**2 * p**5) <= 2 * M * eta * L,
    ):
        return show(vo * vo <= B + 2 * b0 * k * p**5 + k**2 * p**10) and show(
            vo * vo <= B + 2 * M * eta * L * p
        )


@theorem
def h3_transfer_to_C_new():
    """H33 for C_new with M1 + eta, M2 + eta and the explicit thresholds; the physical v obeys
    h331's bound with c1 + eta; the cost nu K (1 + A1)^3/(2 P gamma) appears only for D0 C_old.

    Shown: the scalar bookkeeping above. Not shown: the named joins below.
    """
    return (
        the_averaged_slope_is_false_for_C_old_at_the_section()
        and the_remainder_R_is_invisible_in_both_rows()
        and C1_with_an_additive_constant()
        and the_cost_of_going_to_C_old_is_the_ledger_J()
        and C2_with_a_tiny_addition()
        and D0_v_is_lipschitz_in_s()
        and the_phi_error_is_c1_p_per_unit_s()
        and the_alignment_moves_into_new_coordinates()
        and the_alignment_shift_is_absorbed_into_c1()
        and case_B_is_excluded_by_explicit_thresholds()
        and final_bound_in_lambda()
        and the_physical_v_obeys_the_same_form_of_bound()
        and sorry(
            "S-avg: h332 J1 to J5 read in the coordinates of the normal form (1) of note 183, so C1, C2 hold for C* and phi_new on theta_new sections with h332's M1, M2"
        )
        and sorry(
            "S-rem: C_new = C* + R, |R| <= K0 p^12 on the band (r3-k4-cnew-definition, sorry S-rem)"
        )
        and sorry(
            "S-shift: at sections C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8) (r3-k4-cnew-section-shift (5.1), its sorries S-torque, S-ripple, S-other, S-spin, S-cross)"
        )
        and sorry(
            "S-dir: the change of coordinates moves c, |b|, I and phi by O_d(p^6) at sections (note 184 section 2, one sentence); only o(1) in phi and O(p^2) in c is used"
        )
        and sorry(
            "J23: h331 J2 (c = O(p)) and J3 (phi within eps of pi Z at every section of the window), in physical coordinates as note 184 argues them"
        )
    )
