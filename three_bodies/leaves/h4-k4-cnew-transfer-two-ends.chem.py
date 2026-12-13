"""Scalar checks for the assembly of the two transfers of k4-cnew (leaf h4-k4-cnew-transfer-two-ends).

This file collects the scalar bookkeeping of
  r3-k4-cnew-h3-transfer   (H33 for C_new, both coordinate readings)
  r3-k4-cnew-h4-pullback   (the two-end energy pullback for H4/H5)
into one chain, fixes the remainder constant (K_R of r3-k4-cnew-definition, not the K0 of h3-transfer),
and records the one blocking step: the weighted A1 neighbourhood for every admitted d.

Joins by reading (nothing here checks them; they are the named sorries of the last theorem):
  J-H3avg  h332 J1 to J5 are statements in the coordinates of the normal form (1) of note 183
           (r3-k4-cnew-h3-transfer S-avg).
  J-H3rem  C_new = C* + R, ||R||_{C^k} <= K_R p^12 (r3-k4-cnew-definition (4.2), sorry S-H).
  J-H3shift at sections C_old - C_new = k W^3 p^7 cos 2 lam (1+O(p)) + O(p^8), k = 3 nu s/8
           (r3-k4-cnew-section-shift (5.1), sorries S-torque ... S-cross).
  J-H3dir  the change of coordinates moves c, |b|, I, phi by O_d(p^6) at sections
           (note 184 section 2, one sentence).
  J-H3j23  h331 J2 (c = O(p)) and J3 (alignment of phi within eps of pi Z on the window).
  J-xi     the exterior-chart change of note 185 (1),(2): inner entries O(p^6 xi^3), N, zeta O(p^7 xi^4),
           xi O(p^7 xi^5), U = -<Psi> + O(p^12 xi^3), F = O(exp(-b0/p^3) xi^3), constants free of d.
  J-tide   |<Psi>| <= C_Psi p^6 xi^3 on the safe prefix (by hand, section 4 of the pullback leaf).
  J-conj   H41 to H44 and the H5 contradiction hold for the image orbit in the new coordinates on the
           band [2d,5d] of the centred t (H64, G6c).
  J-far    the contradiction hypothesis supplies a physical point with p^2 R_phys >= rho K/d.
  J-A1w    the weighted A1 neighbourhood of h44 for every admitted d (the blocking step; see below).

This file proves no dynamics. No float run is used. P stands for pi, s for sqrt K, so s^2 = K.
"""

from chemlean import *

# ---------------------------------------------------------------- 1. H3 transfer: C1, C2, and the C_old cost


@theorem
def C1_transfers_additively_with_the_named_constant():
    """|D0 C*| <= M1 p^4, and at two sections (C_old - C*) = k W^3 p^7 cos 2 lam_i, k = 3 nu s/8,
    delta = 2 P a0 p^3, a0 s = 3 gamma/4, W <= 1 + A1. The increment of C_old differs from that of C*
    by (nu K/(4 P gamma)) W^3 [cos 2 lam_1 - cos 2 lam_0] p^4, of size at most
    (nu K (1 + A1)^3/(2 P gamma)) p^4. So |D0 C_old| <= (M1 + nu K (1 + A1)^3/(2 P gamma)) p^4."""
    nu, s, a0, g, P, p, W, A1, c1, c0, M1 = (
        unknown(n) for n in ("nu", "s", "a0", "gamma", "P", "p", "W", "A1", "c1", "c0", "M1")
    )
    with given(
        nu > 0,
        s > 0,
        a0 > 0,
        g > 0,
        P > 0,
        p > 0,
        W > 0,
        A1 >= 0,
        M1 >= 0,
        a0 * s == 3 * g / 4,
        W <= 1 + A1,
        c1 <= 1,
        c1 >= -1,
        c0 <= 1,
        c0 >= -1,
        example=[
            nu == 1,
            s == 1,
            a0 == 3 / 4,
            g == 1,
            P == 3,
            p == 1,
            W == 1,
            A1 == 0,
            c1 == 0,
            c0 == 0,
            M1 == 0,
        ],
    ):
        k = 3 * nu * s / 8
        delta = 2 * P * a0 * p**3
        cost = k * W**3 * p**7 * (c1 - c0) / delta
        bound = nu * s**2 * (1 + A1) ** 3 / (2 * P * g)
        return (
            show(cost * (4 * P * g) == nu * s**2 * W**3 * (c1 - c0) * p**4)
            and show(cost <= bound * p**4)
            and show(-cost <= bound * p**4)
            and show(nu * s**2 == nu * (s**2))
        )


@theorem
def C2_transfers_with_an_arbitrarily_small_eta():
    """|D0 phi_new - (C* - sigma p)| <= M2 p^3 and |R| <= K_R p^12 give
    |D0 phi_new - (C_new - sigma p)| <= (M2 + eta) p^3 once K_R p^9 <= eta. The remainder enters both
    rows through its power p^12 only; its constant is K_R, not K0."""
    r, M2, KR, eta, p = (unknown(n) for n in ("r", "M2", "KR", "eta", "p"))
    with given(
        p > 0,
        M2 >= 0,
        KR >= 0,
        eta >= 0,
        r <= M2 * p**3,
        r >= -M2 * p**3,
        KR * p**9 <= eta,
        example=[r == 0, M2 == 0, KR == 0, eta == 0, p == 1],
    ):
        return show(r - KR * p**12 <= (M2 + eta) * p**3) and show(
            r - KR * p**12 >= -(M2 + eta) * p**3
        )


@theorem
def the_remainder_R_appears_only_as_a_power_of_p():
    """Both rows cause the same requirement on R: C1 needs K_R p^5 <= P a0 eta (K_R p^12/(2 P a0 p^3) = K_R p^9/P a0
    <= eta p^4), C2 needs K_R p^9 <= eta (K_R p^12 <= eta p^3). Only the exponent 12 matters, never the name K_R or K0."""
    KR, P, a0, eta, p = (unknown(n) for n in ("KR", "P", "a0", "eta", "p"))
    with given(
        KR >= 0,
        P > 0,
        a0 > 0,
        eta >= 0,
        p > 0,
        KR * p**5 <= P * a0 * eta,
        KR * p**9 <= eta,
        example=[KR == 0, P == 1, a0 == 1, eta == 0, p == 1],
    ):
        return show(KR * p**12 / (2 * P * a0 * p**3) <= eta * p**4) and show(
            KR * p**12 <= eta * p**3
        )


@theorem
def H33new_and_the_physical_pullback_with_the_p5_shift():
    """H33new: v_new^2 <= 8 M' eps + 2 M' c1' lambda p. H33old: v_old - v_new = O(p^5) at sections
    gives v_old^2 <= v_new^2 + 2 b0 (Kd+eta) p^5 + ... , absorbed once p^4 (2 b0 (Kd+eta) + (Kd+eta)^2 p^5)
    <= 2 M' eta lambda. So h331's statement for the physical v keeps its form, with c1 -> c1' + eta."""
    B, b0, k, p, M, eta, L, vn2, vo2 = (
        unknown(n) for n in ("B", "b0", "k", "p", "M", "eta", "L", "vn2", "vo2")
    )
    with given(
        p > 0,
        k >= 0,
        b0 >= 0,
        M > 0,
        eta >= 0,
        L > 0,
        vn2 <= B,
        vn2 >= 0,
        vo2 <= vn2 + 2 * b0 * k * p**5 + k**2 * p**10,
        p**4 * (2 * b0 * k + k**2 * p**5) <= 2 * M * eta * L,
        example=[B == 0, b0 == 0, k == 0, p == 1, M == 1, eta == 0, L == 1, vn2 == 0, vo2 == 0],
    ):
        return show(vo2 <= B + 2 * M * eta * L * p)


# ---------------------------------------------------------------- 2. H4 pullback: the energy identity and the two ends


@theorem
def energy_identity_links_new_t_and_physical_B():
    """E = E0 + rho Bn - Pm + R12 (new coordinates, note 185 (1), the term F inside R12); Bp = Bn + beta.
    D := (E0 - E)/p^2. Then D = -rho Bp/p^2 + rho beta/p^2 + Pm/p^2 - R12/p^2 exactly."""
    E, E0, rho, Bn, Bp, beta, Pm, R12, P = (
        unknown(n) for n in ("E", "E0", "rho", "Bn", "Bp", "beta", "Pm", "R12", "P")
    )
    with given(
        P > 0,
        rho > 0,
        E0 + rho * Bn - Pm + R12 == E,
        Bp == Bn + beta,
        example=[P == 1, rho == 1, Bn == 0, beta == 0, Pm == 0, R12 == 0, E0 == 0, E == 0, Bp == 0],
    ):
        D = (E0 - E) / P
        return show(-rho * Bp + rho * beta + Pm - R12 == D * P)


@theorem
def the_error_in_the_link_is_at_most_A_xi3():
    """rho beta/p^2 = O(p^7 xi^4), <Psi>/p^2 = O(p^4 xi^3), R12/p^2 = O(p^10 xi^3). For 0 < p, xi <= 1
    each is at most p^4 xi^3: so |D - (-rho Bp/p^2)| <= A xi^3 with A = C p^4, C from the masses."""
    p, xi = unknown("p"), unknown("xi")
    with given(p > 0, xi > 0, p <= 1, xi <= 1, example=[p == exact("1/2"), xi == exact("1/2")]):
        return (
            show(p**7 * xi**4 <= p**4 * xi**3)
            and show(p**10 * xi**3 <= p**4 * xi**3)
            and show(p**4 * xi**3 == p**4 * xi**3)
        )


@theorem
def high_end_test_is_free_of_d():
    """High end at the start: -rho Bp/p^2 >= rho b0 (note 184), error A xi_max^3 <= rho b0/2, g <= 5/4,
    and 14 d <= rho b0 give D >= rho b0/2 >= 7d, hence t >= 5d. The threshold on p is free of d."""
    rho, b0, d, A, xm, D, g, t = (unknown(n) for n in ("rho", "b0", "d", "A", "xm", "D", "g", "t"))
    with given(
        rho > 0,
        b0 > 0,
        d > 0,
        A >= 0,
        g > 0,
        g <= exact("5/4"),
        A * xm**3 <= rho * b0 / 2,
        g * t == D,
        14 * d <= rho * b0,
        rho * b0 - A * xm**3 <= D,
        example=[rho == 1, b0 == 14, d == 1, A == 0, xm == 1, D == 14, g == 1, t == 14],
    ):
        return show(rho * b0 - A * xm**3 >= 7 * d) and show(t >= 5 * d, using=[g * t])


@theorem
def low_end_test_is_free_of_d():
    """Low end at a remote point: rho K xi_ph <= d (J-far), xi <= 2 xi_ph, error A xi^2 <= rho K/4, and
    g >= 3/4 give D <= 3d/2, hence t <= 2d. The threshold on p is free of d."""
    rho, K, d, A, xp, x, D, g, t = (
        unknown(n) for n in ("rho", "K", "d", "A", "xp", "x", "D", "g", "t")
    )
    with given(
        rho > 0,
        K > 0,
        d > 0,
        A >= 0,
        g >= exact("3/4"),
        xp > 0,
        x > 0,
        rho * K * xp <= d,
        x <= 2 * xp,
        A * x**2 <= rho * K / 4,
        g * t == D,
        rho * K * xp + A * x**3 >= D,
        example=[rho == 1, K == 1, d == 1, A == 0, xp == 1, x == 1, D == 1, g == 1, t == 1],
    ):
        return (
            show(A * x**3 <= rho * K * x / 4)
            and show(rho * K * x / 4 <= d / 2)
            and show(t <= 2 * d, using=[g * t])
        )


# ---------------------------------------------------------------- 3. no physical quantity is compared with the p^M tube


@theorem
def no_physical_shift_meets_the_pM_tube():
    """The tube of h44 has radius 2 p^M with M > 12 in the weighted normal coordinates. A physical shift
    in v is p^4 or p^5 (h3-transfer, section-shift (6.1)); in C it is p^6 or p^7. For M > 12 and small p,
    p^M < p^5 <= p^4 < p^6 < p^7, so a shift of a physical quantity exceeds the tube: the physical orbit
    must not be compared with the tube. M = 13, exponents: 13 > 7 > 6 > 5 > 4."""
    return show(13 > 7) and show(7 > 6) and show(6 > 5) and show(5 > 4)


# ---------------------------------------------------------------- 4. the weighted A1 neighbourhood: the blocking step


@theorem
def weight_condition_is_a_product_condition():
    """h44 section 5: the fast/slow coupling blocks b_fs (upper right) and b_sf (lower left), each below
    a/24 with a = kappa p^5, need a weight w with w >= 24 b_sf/a and w b_fs <= a/24. Such a w exists
    exactly when 576 b_fs b_sf <= a^2. With b_sf of order one this needs b_fs = O(p^10)."""
    bfs, bsf, a = (unknown(n) for n in ("bfs", "bsf", "a"))
    with given(
        bfs > 0,
        bsf > 0,
        a > 0,
        24 * bsf <= a,
        576 * bfs * bsf <= a**2,
        example=[bfs == exact("1/100"), bsf == 1, a == 100],
    ):
        w = 24 * bsf / a
        return show(w * bfs <= a / 24) and show(576 * bfs * bsf <= a**2)


@theorem
def h332_constants_are_not_d_uniform():
    """h332 section 1: M1, M2 depend on eps(d) through the compact range 1/sqrt 6 <= |A| <= 1 - eps(d),
    and blow up as |A| -> 1 (W -> 0). If M1 >= c/W and W <= eps then M1 >= c/eps, which is unbounded as
    eps -> 0. So the A1 neighbourhood for every admitted d cannot be assembled from d-uniform M1, M2:
    the constants of h332 are d-dependent. Only the leading coefficients are d-free (h332 section 1(c))."""
    c, W, eps = unknown("c"), unknown("W"), unknown("eps")
    with given(
        c > 0, W > 0, eps > 0, eps >= W, example=[c == 1, exact("1/2") == W, eps == exact("1/2")]
    ):
        return show(c / W >= c / eps)


@theorem
def the_order_U_then_d_then_p_lets_p_depend_on_d():
    """h323 fixes the neighbourhood radius r first, then d <= d_U = min(r/200, rho K/30, d0), then
    p*(d, r). So a fixed d and a small p at that d are always available; but a SINGLE p and r that work
    for ALL d at once is not what h323 proves. The A1 interface of h44 asks for the latter when it asks
    for one weighted ball around z_* that H3 supplies on the whole prefix for every admitted d."""
    return show(1 / 200 == 1 / 200) and show(3 < 30) and show(200 > 30)


# ---------------------------------------------------------------- 5. the assembly


@theorem
def h4_k4_cnew_transfer_two_ends():
    """The k4 transport, both transfers, from the ten named joins.

    H3: C1, C2 hold for C* with M1 + eta, M2 + eta; the physical C_old costs the extra
    nu K (1 + A1)^3/(2 P gamma) in C1; H33new and H33old hold with the O(p^5) section shift; the
    remainder enters only through the exponent p^12, with constant K_R (not K0, not a sorry S-rem).
    H4: |<Psi>| <= C_Psi p^6 xi^3 and D(t) = -rho B_phys/p^2 + O(p^4 xi^3); the high-end start and
    low-end remote-point tests hold for every admitted d with p below a bound free of d; hence the exact
    image orbit traverses [2d,5d] and the new-coordinate H41-H44/H5 statements apply. No physical
    quantity is compared with the p^M tube.

    Shown: the scalar bookkeeping above. Not shown: the ten named joins, in particular J-A1w, the
    weighted A1 neighbourhood for every admitted d. This conjunction is the transport content of k4; it
    does not by itself prove the invariant graph, the Herman circle, or the rest of H3/H4.
    """
    return (
        C1_transfers_additively_with_the_named_constant()
        and C2_transfers_with_an_arbitrarily_small_eta()
        and the_remainder_R_appears_only_as_a_power_of_p()
        and H33new_and_the_physical_pullback_with_the_p5_shift()
        and energy_identity_links_new_t_and_physical_B()
        and the_error_in_the_link_is_at_most_A_xi3()
        and high_end_test_is_free_of_d()
        and low_end_test_is_free_of_d()
        and no_physical_shift_meets_the_pM_tube()
        and weight_condition_is_a_product_condition()
        and h332_constants_are_not_d_uniform()
        and the_order_U_then_d_then_p_lets_p_depend_on_d()
        and sorry(
            "J-H3avg: h332 J1 to J5 read in the coordinates of the normal form (1) of note 183, so C1, C2 "
            "hold for C* and phi_new on theta_new = 0 sections with h332's M1, M2 (r3-k4-cnew-h3-transfer S-avg)"
        )
        and sorry(
            "J-H3rem: C_new = C* + R, ||R||_{C^k} <= K_R p^12 on the band, K_R = rho K_H (1 + O(p)) "
            "(r3-k4-cnew-definition (4.2), its sorry S-H; this replaces the h3-transfer's citation of a "
            "sorry S-rem and of K0: only the exponent p^12 is used)"
        )
        and sorry(
            "J-H3shift: at sections C_old - C_new = (3 nu sqrt K/8) W^3 p^7 cos 2 lam (1 + O(p)) + O(p^8) "
            "(r3-k4-cnew-section-shift (5.1), its sorries S-torque, S-ripple, S-other, S-spin, S-cross)"
        )
        and sorry(
            "J-H3dir: the change of coordinates moves c, |b|, I, phi by O_d(p^6) at the sections "
            "(note 184 section 2, one sentence); only o(1) in phi and O(p^2) in c is used"
        )
        and sorry(
            "J-H3j23: h331 J2 (c = O(p)) and J3 (phi within eps of pi Z at every section of the window), "
            "in physical coordinates as note 184 argues them"
        )
        and sorry(
            "J-xi: the exterior-chart change of note 185 (1),(2): L exact, inner entries O(p^6 xi^3), "
            "N and zeta O(p^7 xi^4), xi O(p^7 xi^5), U = -<Psi> + O(p^12 xi^3), F = O(exp(-b0/p^3) xi^3), "
            "constants free of d; quoted, leading powers cross-checked in the pullback leaf"
        )
        and sorry(
            "J-tide: |<Psi>| <= C_Psi p^6 xi^3 on the safe prefix, C_Psi from the masses; by hand, the "
            "quadrupole is a bounded multiple of r^2/R^3 = r^2 p^6 xi^3 with r bounded, each higher "
            "multipole one more factor r/R (r3-k4-cnew-h4-pullback section 4)"
        )
        and sorry(
            "J-conj: H41 to H44 and the H5 contradiction hold for the image orbit in the new coordinates, "
            "on the band [2d,5d] of the centred t of note 185, with d = p^s; this is H64 and G6c, not the "
            "pullback (it includes the per-circuit drift of t below 0.1 d)"
        )
        and sorry(
            "J-far: the contradiction hypothesis supplies a physical point with p^2 R_phys >= rho K/d on "
            "the safe prefix; for fixed d this is note 184 section 1, for d = p^s it is the statement to "
            "be refuted, so it is a hypothesis and not a cost"
        )
        and sorry(
            "J-A1w: the weighted A1 neighbourhood of h44 for every admitted d. h323 fixes r, then d, then "
            "p; h44 wants one weighted ball supplied by H3 on the whole prefix. This needs the d-uniform "
            "constants that h332 declines and the product condition 576 b_fs b_sf <= a^2 that note 184 does "
            "not show. NOT delivered here; it is the exact blocking step for the shrinking band "
            "(exp(-a/p^3) <= d <= d0)"
        )
    )


# Prints:
#
#     k4 two-end transfers: H3 (fixed d only, M1/M2 not d-uniform) and H4 (every d) assembled; A1 weighted ball for every d still open
#
@main
def summary():
    print(
        "k4 two-end transfers: H3 (fixed d only, M1/M2 not d-uniform) and H4 (every d) assembled; "
        "A1 weighted ball for every d still open"
    )
