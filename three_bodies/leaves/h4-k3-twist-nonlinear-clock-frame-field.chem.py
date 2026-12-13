"""Scalar checks for lemma h4-k3-twist-nonlinear-clock-frame-field (see the .md next to it).

The program checks: the exact vector identities of the full nonlinear field, the Kepler
cancellations, the power counts that show no negative power of xi is created, the exact
kinematic identities theta' = 1 - Omega + kappa, phi' = a - Omega, psi' = 1 - a + kappa,
the FRAME-LON decomposition lambda_spin = lambda + beta(k, g), the lock
mean(a - Omega) = a0 p^5 v, and the domination of the nonlinear cross terms.

Joins by reading or by hand, not checked here (each is a named sorry in the last theorem):
  U-A       U = p^6 xi^3 u, u smooth with C^10 bounds free of p and d through xi = 0, U free of
            the inner longitude; -<Psi> has no V-dependence.  Read: note 185 section 2 (1) and
            note 52 (through r3-k3-twist-N185-4-all-orders).
  CHART     q0 = p^2 H^2/K and the frame (f, g, m) smooth in the slow state, |c| <= 1/2; |s| = 1 + O(p^2).
  NF        note 183 (1): the equivariant canonical change exists with O(p^6), O(p^7) displacements;
            L is exact.  Read, not rederived.
  CHG       note 185 section 2: the forward/inverse changes of N, zeta, xi are O(p^7 xi^4),
            O(p^7 xi^4), O(p^7 xi^5), with derivatives.
  N185-4    the energy root W = W0 (1 + p^4 W0^2 k), k C^9-bounded (note 185 (4); N185-4 leaf).
  KIN       h22 E1, E3 and phi' = (X A'.g - Y1 A'.f)/e^2 - Omega.
  ALIGN     note 185 section 3: the section is near periapsis, |psi_0| <= beta < pi/2.
  CANON-LONG  (by hand) note 52's canonical lambda is a mean longitude measured from a chart
            direction; the residual behind FRAME-LON that no source states.
  FLOW      the mixed-rate Gronwall lemma (N185-3 section 4, textbook).
  NF-FRAME-CALC / UNIFORM-E  (by hand, partially shown) the C^9 uniformity of the error constants
            in md sections 6 to 7.
Floats are not used.  This file checks scalar algebra only and proves no dynamics.
"""

from chemlean import *


@theorem
def kepler_acceleration_is_parallel_to_position_so_its_cross_with_Y_vanishes():
    """The Kepler term -K Y/R^3 is parallel to Y, so Y x (Kepler) = 0 componentwise."""
    y1, y2, y3, c = (unknown(v) for v in ("y1", "y2", "y3", "c"))
    with given(example=[y1 == 1, y2 == 2, y3 == 3, c == 5]):
        a1, a2, a3 = c * y1, c * y2, c * y3
        return show(y2 * a3 - y3 * a2 == 0) and show(y3 * a1 - y1 * a3 == 0) and show(y1 * a2 - y2 * a1 == 0)


@theorem
def the_full_nonlinear_rate_of_h_is_dY_cross_V_plus_Y_cross_dV():
    """In the plane, Y' = V + dY', V' = -K Y/R^3 + dV'; the two Kepler terms (V x V, Y x (K Y/R^3))
    vanish, so Y' x V + Y x V' = dY' x V + Y x dV' exactly, with no truncation in G."""
    y1, y2, v1, v2, a1, a2, b1, b2, K, R = (
        unknown(n) for n in ("y1", "y2", "v1", "v2", "a1", "a2", "b1", "b2", "K", "R")
    )
    with given(R > 0, R * R == y1 * y1 + y2 * y2, example=[y1 == 1, y2 == 0, v1 == 0, v2 == 1, a1 == 0, a2 == 1, b1 == 1, b2 == 0, K == 1, R == 1]):
        Yp1, Yp2 = v1 + a1, v2 + a2
        Vp1, Vp2 = -K * y1 / R**3 + b1, -K * y2 / R**3 + b2
        lhs = Yp1 * v2 - Yp2 * v1 + (y1 * Vp2 - y2 * Vp1)
        rhs = a1 * v2 - a2 * v1 + (y1 * b2 - y2 * b1)
        return show(lhs == rhs)


@theorem
def exterior_derivative_of_xi_cubed_keeps_smoothness():
    """xi = 1/(p^2 R): dxi/dY = -N/(p^2 R^2) = -p^2 xi^2 N.  Then d(xi^3)/dY = 3 xi^2 dxi/dY = -3 p^2 xi^4 N:
    one xi is lost and repaid by p^2 xi^2, so the quotient is xi^4 times smooth, no xi^-1."""
    p, xi, n, dx = (unknown(v) for v in ("p", "xi", "n", "dx"))
    with given(p > 0, xi > 0, dx == -(p * p) * xi * xi * n, example=[p == 1, xi == 1, n == 1, dx == -1]):
        return show(3 * xi * xi * dx == -3 * p * p * xi**4 * n)


@theorem
def physical_time_rates_are_divisible_by_xi_cubed():
    """A term M xi^3 g gives dY' = M xi^3 g_V /(rho p) and dV' = M p^2 xi^4 g_Y /rho:
    dY'/(xi^3) and dV'/(xi^4) are smooth.  With M = p^6, dY' = xi^3 times smooth, dV' = xi^3 * (p^2 xi) smooth."""
    M, xi, p, rho, gV, gY = (unknown(v) for v in ("M", "xi", "p", "rho", "gV", "gY"))
    with given(rho > 0, p > 0, xi > 0, example=[M == 1, xi == 1, p == 1, rho == 1, gV == 1, gY == 1]):
        dY = M * xi**3 * gV / (rho * p)
        dV = M * p * p * xi**4 * gY / rho
        return show(dY == xi**3 * (M * gV / (rho * p))) and show(dV == xi**3 * (M * p * p * xi * gY / rho))


@theorem
def kepler_flow_has_zero_rate_of_A_after_clearing_R_cubed():
    """A = V x h/K - Y/R; the Kepler parts cancel: R^3 dA = -(Y (Y.V) - V R^2) - (R^2 V - (Y.V) Y) = 0.
    Shown for the first component of the in-plane pair (y1, v1, R^2 = sum y^2)."""
    y1, y2, v1, v2, R, K = (unknown(n) for n in ("y1", "y2", "v1", "v2", "R", "K"))
    with given(R > 0, K > 0, R * R == y1 * y1 + y2 * y2, example=[y1 == 1, y2 == 0, v1 == 0, v2 == 1, R == 1, K == 1]):
        yv = y1 * v1 + y2 * v2
        term1 = -(y1 * yv - v1 * R * R)
        term2 = -(R * R * v1 - yv * y1)
        return show(term1 + term2 == 0)


@theorem
def the_clock_correction_Y_cross_dY_is_p_ten_xi_squared():
    """h_tilde = Y x Y' = h + Y x dY'.  |Y x dY'| <= R |dY'| = (p^-2 xi^-1)(M xi^3/p) = M xi^2/p^3;
    |h| = s/p.  Relative correction = M xi^2/(p^2 s).  For M = p^12 it is p^10 xi^2/s, matching h22 kappa."""
    M, xi, p, s = (unknown(v) for v in ("M", "xi", "p", "s"))
    with given(p > 0, xi > 0, s > 0, example=[M == 1, xi == 1, p == 1, s == 1]):
        R = 1 / (p * p * xi)
        dY = M * xi**3 / p
        H = s / p
        return show(R * dY / H == M * xi * xi / (p * p * s)) and show((p**12) * xi * xi / (p * p) == p**10 * xi * xi)


@theorem
def the_outer_angle_rate_is_exactly_s_p3_xi_squared():
    """dchi/dtime = H/R^2 with R = 1/(p^2 xi), H = s/p, s^2 = K q0: H/R^2 = s p^3 xi^2 exactly."""
    p, q0, xi, s, K = (unknown(v) for v in ("p", "q0", "xi", "s", "K"))
    with given(p > 0, q0 > 0, xi > 0, K > 0, s > 0, s * s == K * q0, example=[p == 1, q0 == 1, xi == 1, K == 1, s == 1]):
        H = s / p
        R = 1 / (p * p * xi)
        return show(H / (R * R) == s * p**3 * xi * xi)


@theorem
def a_rate_per_chi_of_size_p3_xi_is_a_rate_per_time_of_size_p6_xi_cubed():
    """A per-chi rate p^3 xi times smooth, multiplied by dchi/dtime = s p^3 xi^2, is p^6 s xi^3 smooth.
    The quadrupole Om = p^4 W go with W = q0 xi gives p^7 s q0 xi^3 go, also xi^3, not xi^2."""
    p, xi, G, s, q0, go = (unknown(n) for n in ("p", "xi", "G", "s", "q0", "go"))
    with given(p > 0, xi >= 0, s > 0, q0 > 0, example=[p == 1, xi == 1, G == 1, s == 1, q0 == 1, go == 1]):
        W = q0 * xi
        return show((p**3 * xi * G) * (s * p**3 * xi**2) == p**6 * s * xi**3 * G) and show(
            (p**4 * W * go) * (s * p**3 * xi**2) == p**7 * s * q0 * xi**3 * go
        )


@theorem
def t_is_exactly_conserved_when_the_hamiltonian_has_no_inner_angle():
    """dI/dtime = -dE/dlambda = -(dH0/dlambda + dU/dlambda); H0 and U have no lambda (F omitted),
    so the rate is zero and t = (I - I8)/p^2 is exactly constant."""
    dEdl, rate, p = (unknown(v) for v in ("dEdl", "rate", "p"))
    with given(p > 0, dEdl == 0, rate == -dEdl, example=[p == 1, dEdl == 0, rate == 0]):
        return show(rate / (p * p) == 0)


@theorem
def the_root_slope_is_bounded_below_everywhere_on_the_circuit():
    """G(e) = e^2 - e0^2 + p^4 W(e)^3 v(e): G_e = 2 e + p^4 r with |r| <= M (W <= 2, v in C^1).
    With e >= 1/2 and p^4 M <= 1/2: G_e >= 1/2.  No condition on psi or on W, so no trouble at W ~ d."""
    e, p4, r, M = (unknown(n) for n in ("e", "p4", "r", "M"))
    with given(e >= exact("1/2"), p4 >= 0, M >= 0, p4 * M <= exact("1/2"), r <= M, r >= -M, example=[e == 1, p4 == 0, r == 0, M == 0]):
        return show(2 * e + p4 * r >= exact("1/2"))


@theorem
def the_spin_cosine_rate_p3_is_a_v_rate_p():
    """v = (C - sigma p)/p^2.  If C' = p^3 w then v' = p w: v is not a p^3-slow variable (its
    pointwise rate is p, its circuit mean is smaller).  This corrects the refuted uniform p^3 rate."""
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
def the_frame_term_cancels_in_psi_exactly():
    """theta' = 1 - Om + k and phi' = a - Om give psi' = 1 - a + k, with no Om (k = the canonical-velocity term)."""
    Om, a, k, th, ph = (unknown(v) for v in ("Om", "a", "k", "th", "ph"))
    with given(th == 1 - Om + k, ph == a - Om, example=[Om == 0, a == 0, k == 0, th == 1, ph == 0]):
        return show(th - ph == 1 - a + k)


@theorem
def the_psi_rate_defect_is_at_most_the_eccentricity_rate_over_e():
    """a = (X g - Y f)/e^2, e^2 = X^2 + Y^2, (f, g) = in-plane A'.  Lagrange identity: a^2 e^2 <= |A'|^2."""
    X, Y, f, g, a, e2 = (unknown(v) for v in ("X", "Y", "f", "g", "a", "e2"))
    with given(
        e2 == X * X + Y * Y, e2 > 0, a * e2 == X * g - Y * f,
        example=[X == 1, Y == 0, f == 0, g == 0, a == 0, e2 == 1],
    ):
        return show(e2 * (f * f + g * g) - (X * g - Y * f) ** 2 == (X * f + Y * g) ** 2) and show(a * a * e2 <= f * f + g * g)


@theorem
def the_canonical_velocity_correction_to_theta_rate_is_p10_xi_squared():
    """theta' = 1 - Om + k, k = R (n . dY')/H with R = 1/(p^2 xi), dY' = p^11 xi^3 y (remainder M = p^12),
    H = s/p.  Then k = p^10 xi^2 y / s, far below p^4."""
    p, xi, y, s = (unknown(n) for n in ("p", "xi", "y", "s"))
    with given(p > 0, xi > 0, s > 0, example=[p == 1, xi == 1, y == 0, s == 1]):
        R = 1 / (p * p * xi)
        H = s / p
        return show(R * (p**11 * xi**3 * y) / H == p**10 * xi**2 * y / s)


@theorem
def the_frame_longitude_is_the_canonical_one_plus_beta():
    """lambda_spin = lambda + beta(k, g): beta is a function of the directions alone (no inner phase, no b).
    Its rate beta' = Dbeta.(k', g'); k', g' per chi are xi times smooth (thm above), so beta' per chi is
    xi times smooth and per unit time is p^6 xi^3 times smooth -- the extra rate of item 7."""
    lam, bet, lams, p, xi, s, Db = (unknown(v) for v in ("lam", "bet", "lams", "p", "xi", "s", "Db"))
    with given(lams == lam + bet, p > 0, xi > 0, s > 0, example=[lam == 0, bet == 0, lams == 0, p == 1, xi == 1, s == 1, Db == 1]):
        bet_per_chi = p**3 * xi * Db
        bet_per_time = bet_per_chi * (s * p**3 * xi * xi)
        return show(lams - lam == bet) and show(bet_per_time == p**6 * s * xi**3 * Db)


@theorem
def every_frame_rate_per_chi_is_p_cubed_xi_times_smooth():
    """k' = (s' - k(k.s'))/|s| with s' per chi of size p^3 xi; m' carries the extra factor c = sigma p + O(p^2)
    so it is p^4 xi per chi; g' is a smooth combination divided by l >= sqrt(3)/2.  So Dbeta.(k', g') per chi
    is xi times a smooth function (p^3, and p^4 = xi * p^4/xi), with no xi^-1."""
    p, xi, G, c = (unknown(v) for v in ("p", "xi", "G", "c"))
    with given(p > 0, xi > 0, example=[p == 1, xi == 1, G == 1, c == 0]):
        krate = p**3 * xi * G
        mrate = c * p**3 * xi * G
        return show(krate == xi * (p**3 * G)) and show(mrate == xi * (c * p**3 * G))


@theorem
def the_field_extends_through_xi_zero_with_no_negative_power():
    """Division by the clock p^3 xi^2 of a numerator xi^3 (or xi^4 p^2) leaves xi (or xi^2) times smooth;
    the q0, X, Y1, phi rows are p^4 = xi * (p^4/xi).  No row has a negative power of xi at xi = 0."""
    p, xi, g = (unknown(v) for v in ("p", "xi", "g"))
    with given(p > 0, xi > 0, example=[p == 1, xi == 1, g == 1]):
        inner = (p**3 * xi) / (p**3 * xi * xi)
        Arow = (p**4 * xi) / (p**3 * xi * xi)
        q0row = (p**4 * xi * g) / (p**3 * xi * xi)
        return show(inner * xi == 1) and show(Arow * xi == p) and show(q0row * xi == p * g)


@theorem
def nonlinear_cross_terms_are_dominated():
    """The largest cross term dV' x dh' has size (M p^2 xi^4)(M xi^3) = M^2 p^2 xi^7; relative to the
    retained dV' = M p^2 xi^4 it is M xi^3.  With M = p^6 and xi <= C, M xi^3 <= p^6 C^3 < 1 for small p."""
    M, p, xi, C, dh = (unknown(n) for n in ("M", "p", "xi", "C", "dh"))
    with given(M == p**6, p > 0, xi > 0, xi <= C, C > 0, p**6 * C**3 < 1, example=[M == exact("1/64"), p == exact("1/2"), xi == exact("1/2"), C == 1, dh == 1]):
        dV = M * p * p * xi**4
        cross = (M * p * p * xi**4) * (M * xi**3)
        return show(cross == (M * p * p * xi**4) * (M * xi**3)) and show(cross / dV == M * xi**3) and show(M * xi**3 < 1)


@theorem
def in_the_band_the_p4_means_of_the_frame_and_the_apse_cancel():
    """h22: mean Om = -a0 p^3 c, mean a = -(3 nu/8) p^4, 3 nu/8 = a0 sigma, c = sigma p + p^2 v.
    Then mean(a - Om) = a0 p^5 v: the p^4 parts cancel, and Delta psi - 2 pi = -Delta phi is O(p^5) at C^0."""
    a0, p, c, nu, sg, v = (unknown(n) for n in ("a0", "p", "c", "nu", "sg", "v"))
    with given(3 * nu == 8 * a0 * sg, c == sg * p + p * p * v, example=[a0 == 3, p == 1, c == 2, nu == 8, sg == 1, v == 1]):
        mean_om = -a0 * p**3 * c
        mean_a = -(3 * nu / 8) * p**4
        return show(mean_a - mean_om == a0 * p**5 * v)


@theorem
def the_endpoint_weight_is_at_least_one_when_cos_psi_is_not_negative():
    """W_f = 1 + e cos psi >= 1 - x when cos psi >= -x, 0 <= e <= 1, and >= 1/2 for x <= 1/2."""
    e, c, x = (unknown(v) for v in ("e", "c", "x"))
    with given(e >= 0, e <= 1, c >= -x, c <= 1, x >= 0, x <= exact("1/2"), example=[e == 0, c == 0, x == 0]):
        return show(1 + e * c >= 1 - x) and show(1 + e * c >= exact("1/2"))


@theorem
def the_normal_form_change_moves_the_circuit_length_by_p_fifth():
    """The circuit is 2 pi (1 + O(p^4)) in chi by E3; the normal-form-to-physical change CHG displaces
    the frame angle by O(p^6) (oscillating part of s of amplitude p^6) and the circuit length by O(p^5).
    So NF-FRAME's O(p^5) bound holds: p^5 is a ceiling on p^6."""
    p, C, nf = (unknown(n) for n in ("p", "C", "nf"))
    with given(p > 0, p <= 1, C > 0, nf == C * p**5, example=[p == 1, C == 1, nf == 1]):
        osc = C * p**6
        return show(osc <= C * p**5)


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them.  All are reads of the project's own
    notes or the two honest residuals of md sections 6 to 7."""
    return (
        sorry(
            "U-A (read): U = p^6 xi^3 u, u smooth with C^10 bounds free of p and d through xi = 0, U free of "
            "the inner longitude; -<Psi> has no V-dependence.  Note 185 section 2 (1), note 52 (through the "
            "N185-4 leaf)"
        )
        and sorry(
            "CHART (read): q0 = p^2 H^2/K and the frame (f, g, m) smooth in the slow state for |c| <= 1/2, "
            "|s| = 1 + O(p^2).  Note 185 section 3, h22 section 5"
        )
        and sorry(
            "NF (read): note 183 (1), the equivariant canonical change exists to any fixed order with O(p^6), "
            "O(p^7) displacements, L exact.  Not rederived"
        )
        and sorry(
            "CHG (read): note 185 section 2, the forward/inverse changes of N, zeta, xi are O(p^7 xi^4), "
            "O(p^7 xi^4), O(p^7 xi^5), with derivatives on a smaller domain"
        )
        and sorry(
            "N185-4 (read): the energy root W = W0 (1 + p^4 W0^2 k), k C^9-bounded (note 185 (4); "
            "r3-k3-twist-N185-4-all-orders); used only in md section 7"
        )
        and sorry("KIN (read): h22 E1, E3 and phi' = (X A'.g - Y1 A'.f)/e^2 - Omega, exact")
        and sorry("ALIGN (read): note 185 section 3, the section is near periapsis, |psi_0| <= beta < pi/2")
        and sorry(
            "CANON-LONG (by hand): note 52's canonical lambda is a mean longitude measured from a chart "
            "direction; the residual behind FRAME-LON that no source states"
        )
        and sorry(
            "FLOW (by hand): the mixed-rate Gronwall lemma of r3-k3-twist-N185-3-smooth-slow-flow section 4 "
            "(textbook Gronwall, Faa di Bruno, inverse function theorem)"
        )
        and sorry(
            "NF-FRAME-CALC / UNIFORM-E (by hand, partially shown): the C^9 uniformity of the error constants "
            "of md sections 6 to 7 in p, d and e in [1/2, 1); note 185 section 3 asserts the xi factor, this "
            "lemma rederives the factor but not the constant's uniformity"
        )
    )


# Prints:
#
#     h4-k3-twist-nonlinear-clock-frame-field: scalar and power-count checks only; see the .md
#
@main
def report():
    print("h4-k3-twist-nonlinear-clock-frame-field: scalar and power-count checks only; see the .md")
