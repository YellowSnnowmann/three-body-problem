"""Scalar checks for lemma r3-k3-twist-N185-3-smooth-slow-flow (see the .md next to it).

Joins by reading or by hand, not checked here (each is a named sorry in the last theorem):
  U-A      U = p^6 xi^3 u with u smooth, C^10 bounds free of p and d, through xi = 0; U has no inner
           longitude.  Read: note 185 section 2 (1), and the U-A join of r3-k3-twist-N185-4-all-orders.
  CHART    q0 = p^2 H^2/K and the frame (f, g, m) are smooth in the slow state, |c| <= 1/2.  Read (same leaf).
  RATES    the h62 table (r2-g6c-h62-perturbation-rates-xi3, proved-conditional, read): a term M xi^3 g
           gives physical-time rates M xi^3 (inner, h), p M xi^3 (A), with explicit smooth quotients.
           The C^9 form is the same formulas differentiated (by hand, md section 3).
  KIN      h22 E1, E3 and the phi' formula of its section 6 (exact kinematics, read).
  LOCK     h22 (L): the apse increment over one theta-circuit is 2 pi a0 p^5 v + O(p^6) (read).
           Used only for the remark that delta is O(p^5) at C^0; nothing else rests on it.
  FRAME-LON  (by hand, md section 5 (d)) the frame-referenced inner longitude equals the canonical mean
           longitude plus beta(k, g), a function of the directions only.  No source states it.
  FLOW     the mixed-rate Gronwall lemma and the inverse function step (md section 4, by hand).
Floats are not used.  This file checks scalar algebra only and proves no dynamics.
"""

from chemlean import *


@theorem
def the_outer_angle_rate_is_exactly_s_p3_xi_squared():
    """dchi/dtime = H/R^2 with R = 1/(p^2 xi), H = s/p, s^2 = K q0.  Then H/R^2 = s p^3 xi^2 exactly."""
    p, q0, xi, s, K = (unknown(v) for v in ("p", "q0", "xi", "s", "K"))
    with given(p > 0, q0 > 0, xi > 0, K > 0, s > 0, s * s == K * q0, example=[p == 1, q0 == 1, xi == 1, K == 1, s == 1]):
        H = s / p
        R = 1 / (p * p * xi)
        return show(H / (R * R) == s * p**3 * xi * xi)


@theorem
def the_frozen_integrand_in_psi_has_q0_three_halves_over_sqrt_k_w_squared():
    """Turns of the inner longitude per unit chi: (1/I^3)/(s p^3 xi^2), xi = W/q0.
    It equals u/(p^3 I^3 W^2) with u = q0^2/s, and u^2 K = q0^3 (u = q0^(3/2)/sqrt K)."""
    q0, W, s, K, I, p, u = (unknown(v) for v in ("q0", "W", "s", "K", "I", "p", "u"))
    with given(
        q0 > 0, W > 0, K > 0, s > 0, I > 0, p > 0, s * s == K * q0, u * s == q0 * q0,
        example=[q0 == 1, W == 1, K == 1, s == 1, I == 1, p == 1, u == 1],
    ):
        xi = W / q0
        return show((1 / I**3) / (s * p**3 * xi * xi) == u / (p**3 * I**3 * W * W)) and show(u * u * K == q0**3)


@theorem
def the_frame_term_cancels_in_psi_exactly():
    """theta' = 1 - Om + k and phi' = a - Om give psi' = 1 - a + k, with no Om (k: the canonical-velocity term)."""
    Om, a, k, th, ph = (unknown(v) for v in ("Om", "a", "k", "th", "ph"))
    with given(th == 1 - Om + k, ph == a - Om, example=[Om == 0, a == 0, k == 0, th == 1, ph == 0]):
        return show(th - ph == 1 - a + k)


@theorem
def the_psi_rate_defect_is_at_most_the_eccentricity_rate_over_e():
    """a = (X g - Y f)/e^2, e^2 = X^2 + Y^2, (f, g) = in-plane A'.  Lagrange identity, so a^2 e^2 <= |A'|^2."""
    X, Y, f, g, a, e2 = (unknown(v) for v in ("X", "Y", "f", "g", "a", "e2"))
    with given(
        e2 == X * X + Y * Y, e2 > 0, a * e2 == X * g - Y * f,
        example=[X == 1, Y == 0, f == 0, g == 0, a == 0, e2 == 1],
    ):
        return show(e2 * (f * f + g * g) - (X * g - Y * f) ** 2 == (X * f + Y * g) ** 2) and show(a * a * e2 <= f * f + g * g)


@theorem
def the_psi_range_defect_is_minus_the_apse_increment():
    """psi = theta - phi.  Over a theta-circuit theta gains exactly 2 pi (written tp), so the psi range is
    tp - (phi_end - phi_0): delta = -Delta phi exactly, whatever Omega does."""
    th0, th1, ph0, ph1, tp = (unknown(v) for v in ("th0", "th1", "ph0", "ph1", "tp"))
    with given(th1 == th0 + tp, example=[th0 == 0, th1 == 1, ph0 == 0, ph1 == 0, tp == 1]):
        return show((th1 - ph1) - (th0 - ph0) == tp - (ph1 - ph0))


@theorem
def the_apse_increment_is_at_most_its_rate_bound_times_the_circuit():
    """|phi'| <= x on the circuit and 0 < chi* <= 13 (> 4 pi): |Delta phi| <= 13 x.  Scalar form."""
    w, x, chi = (unknown(v) for v in ("w", "x", "chi"))
    with given(chi > 0, chi <= 13, x >= 0, w <= x * chi, w >= -x * chi, example=[w == 0, x == 0, chi == 1]):
        return show(w <= 13 * x) and show(w >= -13 * x)


@theorem
def in_the_band_the_p4_means_of_the_frame_and_the_apse_cancel():
    """h22: mean Om = -a0 p^3 c, mean a = -(3 nu/8) p^4 (leading terms), 3 nu/8 = a0 sigma, c = sigma p + p^2 v.
    Then mean(a - Om) = a0 p^5 v: the p^4 parts cancel, and delta = -Delta phi is O(p^5) at C^0 (LOCK)."""
    a0, p, c, nu, sg, v = (unknown(n) for n in ("a0", "p", "c", "nu", "sg", "v"))
    with given(3 * nu == 8 * a0 * sg, c == sg * p + p * p * v, example=[a0 == 3, p == 1, c == 2, nu == 8, sg == 1, v == 1]):
        mean_om = -a0 * p**3 * c
        mean_a = -(3 * nu / 8) * p**4
        return show(mean_a - mean_om == a0 * p**5 * v)


@theorem
def a_circuit_with_c_of_size_one_costs_p_cubed_not_p_fourth():
    """For c = c1 of order one the mean of Om is -a0 p^3 c1, and 2 pi a0 p^3 c1 exceeds C p^4 once p C < 2 pi a0 c1."""
    a0, c1, p, C, pi2 = (unknown(v) for v in ("a0", "c1", "p", "C", "pi2"))
    with given(a0 > 0, c1 > 0, p > 0, C > 0, pi2 > 0, p * C < pi2 * a0 * c1, example=[a0 == 1, c1 == 1, p == 1, C == 1, pi2 == 2]):
        return show(C * p**4 < pi2 * a0 * c1 * p**3)


@theorem
def the_spin_cosine_rate_p3_is_a_v_rate_p():
    """v = (C - sigma p)/p^2 with sigma, p fixed.  If C' = p^3 w then v' = p w: v is not a p^3-slow variable."""
    p, w, Cd, vd = (unknown(n) for n in ("p", "w", "Cd", "vd"))
    with given(p > 0, Cd == p**3 * w, vd * p**2 == Cd, example=[p == 1, w == 0, Cd == 0, vd == 0]):
        return show(vd == p * w)


@theorem
def the_drift_of_q0_is_p_to_the_fourth_when_h_drifts_by_p_cubed():
    """q0 = p^2 H^2/K, p H0 = b0, dH = m p^3 r: K (q0 - q_f) = p^4 m r (2 b0 + p^4 m r)."""
    K, p, H0, dH, b0, m, r = (unknown(v) for v in ("K", "p", "H0", "dH", "b0", "m", "r"))
    with given(K > 0, p > 0, p * H0 == b0, dH == m * p**3 * r, example=[K == 1, p == 1, H0 == 1, dH == 0, b0 == 1, m == 1, r == 0]):
        q0 = p * p * (H0 + dH) ** 2 / K
        qf = p * p * H0**2 / K
        return show(K * (q0 - qf) == p**4 * m * r * (2 * b0 + p**4 * m * r))


@theorem
def the_conic_identity_in_the_outer_plane():
    """A = h J V/K - Y/R (J V = (v2, -v1)), h = y1 v2 - y2 v1, R^2 = |Y|^2: |A|^2 = 1 + 2 h^2 B/K^2, B = |V|^2/2 - K/R."""
    y1, y2, v1, v2, R, K = (unknown(n) for n in ("y1", "y2", "v1", "v2", "R", "K"))
    with given(R > 0, K > 0, R * R == y1 * y1 + y2 * y2, example=[y1 == 1, y2 == 0, v1 == 0, v2 == 1, R == 1, K == 1]):
        h = y1 * v2 - y2 * v1
        A1 = h * v2 / K - y1 / R
        A2 = -h * v1 / K - y2 / R
        B = (v1 * v1 + v2 * v2) / 2 - K / R
        return show(A1 * A1 + A2 * A2 == 1 + 2 * h * h * B / (K * K))


@theorem
def the_energy_gives_note_185_three_and_the_root_form():
    """rho B = -p^2 D - U (F omitted), B = K (e^2 - 1)/(2 Q), Q = q0/p^2, U = p^6 (W/q0)^3 u, e0^2 = 1 - 2 q0 D/(rho K).
    Then e^2 - e0^2 = -2 p^4 W^3 u/(rho K q0^2), and with e + e0 = sg > 0: e - e0 = p^4 W^3 g, g = -2u/(rho K q0^2 sg)."""
    rho, K, p, q0, e, e0, D, W, u, B, sg = (unknown(n) for n in ("rho", "K", "p", "q0", "e", "e0", "D", "W", "u", "B", "sg"))
    with given(rho > 0, K > 0, p > 0, q0 > 0, sg > 0):
        with given(
            sg == e + e0,
            B == K * (e * e - 1) * p * p / (2 * q0),
            rho * B == -p * p * D - p**6 * (W / q0) ** 3 * u,
            e0 * e0 == 1 - 2 * q0 * D / (rho * K),
            example=[rho == 1, K == 1, p == 1, q0 == 1, e == 1, e0 == 1, D == 0, W == 0, u == 0, B == 0, sg == 2],
        ):
            return show(e * e - e0 * e0 == -2 * p**4 * W**3 * u / (rho * K * q0 * q0)) and show(
                e - e0 == p**4 * W**3 * (-2 * u / (rho * K * q0 * q0 * sg))
            )


@theorem
def the_root_slope_is_bounded_below_everywhere_on_the_circuit():
    """G(e) = e^2 - e0^2 + p^4 W(e)^3 v(e): G_e = 2 e + p^4 r with |r| <= M (W <= 2, v in C^1).
    With e >= 1/2 and p^4 M <= 1/2: G_e >= 1/2.  No condition on psi or on W, so no trouble at W ~ d."""
    e, p4, r, M = (unknown(n) for n in ("e", "p4", "r", "M"))
    with given(e >= exact("1/2"), p4 >= 0, M >= 0, p4 * M <= exact("1/2"), r <= M, r >= -M, example=[e == 1, p4 == 0, r == 0, M == 0]):
        return show(2 * e + p4 * r >= exact("1/2"))


@theorem
def a_rate_per_chi_of_size_p3_xi_is_a_rate_per_time_of_size_p6_xi_cubed():
    """Frame angular velocity per chi = p^3 xi G (h62 with M = p^6); dchi/dtime = s p^3 xi^2.  Product: p^6 s xi^3 G.
    The quadrupole frame term Om = p^4 W go with W = q0 xi gives p^7 s q0 xi^3 go: also a xi^3, not a xi^2."""
    p, xi, G, s, q0, go = (unknown(n) for n in ("p", "xi", "G", "s", "q0", "go"))
    with given(p > 0, xi >= 0, s > 0, q0 > 0, example=[p == 1, xi == 1, G == 1, s == 1, q0 == 1, go == 1]):
        W = q0 * xi
        return show((p**3 * xi * G) * (s * p**3 * xi**2) == p**6 * s * xi**3 * G) and show(
            (p**4 * W * go) * (s * p**3 * xi**2) == p**7 * s * q0 * xi**3 * go
        )


@theorem
def the_canonical_velocity_correction_to_theta_rate_is_p10_xi_squared():
    """theta' gains R (n . dY')/H with R = 1/(p^2 xi), dY' = p^11 xi^3 y (remainder M = p^12), H = s/p.  It is p^10 xi^2 y/s."""
    p, xi, y, s = (unknown(n) for n in ("p", "xi", "y", "s"))
    with given(p > 0, xi > 0, s > 0, example=[p == 1, xi == 1, y == 0, s == 1]):
        R = 1 / (p * p * xi)
        H = s / p
        return show(R * (p**11 * xi**3 * y) / H == p**10 * xi**2 * y / s)


@theorem
def the_endpoint_weight_is_at_least_one_when_cos_psi_is_not_negative():
    """W_f = 1 + e cos psi >= 1 - x when cos psi >= -x, 0 <= e <= 1, and >= 1/2 for x <= 1/2."""
    e, c, x = (unknown(v) for v in ("e", "c", "x"))
    with given(e >= 0, e <= 1, c >= -x, c <= 1, x >= 0, x <= exact("1/2"), example=[e == 0, c == 0, x == 0]):
        return show(1 + e * c >= 1 - x) and show(1 + e * c >= exact("1/2"))


@theorem
def t_is_exactly_conserved_when_the_hamiltonian_has_no_inner_angle():
    """dI/dtime = -dE/dlambda = 0, so t = (I - Iinf)/p^2 has zero rate."""
    dEdl, rate, p = (unknown(v) for v in ("dEdl", "rate", "p"))
    with given(p > 0, dEdl == 0, rate == -dEdl, example=[p == 1, dEdl == 0, rate == 0]):
        return show(rate / (p * p) == 0)


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them.  All are reads or textbook analysis by hand."""
    return (
        sorry(
            "U-A + CHART (read): with F omitted, U = p^6 xi^3 u, u smooth with C^10 bounds free of p and d through "
            "xi = 0, U free of the inner longitude; q0 and the frame smooth in the slow state for |c| <= 1/2. "
            "Note 185 section 2 (1), and the U-A and CHART joins of r3-k3-twist-N185-4-all-orders"
        )
        and sorry(
            "RATES (read, h62-perturbation-rates-xi3, proved-conditional): explicit smooth quotients for the rates of "
            "a term M xi^3 g; their C^9 form is the same formulas differentiated, by hand in md section 3"
        )
        and sorry("KIN (read): h22 E1 (R = Q/W), E3 (theta' = 1 - Omega), and phi' = (X A'.g - Y1 A'.f)/e^2 - Omega")
        and sorry(
            "FRAME-LON (by hand, md section 5 (d)): the longitude measured from g in the inner plane is the canonical "
            "mean longitude plus beta(k, g), with beta a function of the directions k, g alone; no source states it"
        )
        and sorry(
            "FLOW (by hand, md section 4): S' = e_theta + G1(S, chi), ||G1||_{C^9} <= p M on 0 <= chi <= 4 pi, gives the "
            "flow C^8 in S0 with ||Phi_i - S0_i - chi delta_i,theta||_{C^8} <= C p^m for each row with ||G1_i||_{C^9} <= p^m M; "
            "and the inverse function step chi(psi; S0).  Textbook Gronwall, Faa di Bruno, inverse function theorem"
        )
    )
