"""Scalar checks for the corrected Kepler fall (leaf h4-k9-uc-kepler-fall-corrected).

The proof is a hand bootstrap in the markdown beside this file. This program checks the exact
arithmetic of its constants and the Kepler identities it compares with. It does not check the
ODE argument, the Taylor/calculus bounds, or the continuity (bootstrap) step; those are written
out by hand in markdown sections 1 and 3 to 7.

Joins made by hand, not by this program:
 H1  Jacobi coordinates, the outer equation Y'' = -K Y/R^3 + F and the energy law
     E = eps + rho B - Psi. Re-derived by hand in markdown sec 1; the same convention as
     note 95 sec 1, which I did not read (quoted through r2-g6b-low-spin-plunge-Uc sec 1).
 H2  Taylor/calculus bounds |F| <= 12 K r^2/R^4 and |Psi| <= 8 gamma r^2/R^3 for r <= R/2
     (indeed |F| <= 2 K r^2/R^4 here since r/R <= 20/P <= 1/1500; the tidal term carries the
     factor K). Proved by hand in markdown sec 1 from the second derivative of f = y/|y|^3 and of
     1/|y|; not read.
 H3  The continuity (bootstrap) argument closing (a), (b), (c) up to t1. Hand proof,
     markdown sec 3 to 5. This program checks only its numbers.
 H4  NOHIT on [0, t1]: the solution exists and the inner pair does not collide. Discharged in
     markdown sec 9 for every launch with 1 - e_in(0) >= 1.1e-4, which includes the circular
     launch of the falsity clause; Part 7 checks the constants of the discharge. It is kept as
     a hypothesis only for inner eccentricity within 1.1e-4 of parabolic.
 H5  The exponentially small net kick exp(-c P^(3/2)) is quoted from
     r3-k9-uc-uc-kick-formula-and-sign (reduced, not proved). It is used only in the
     consequence paragraph of markdown sec 8, never in the upper bounds.
 H6  The falsity clause (LOW-B, markdown sec 8): the multipole expansion of the exact
     tidal force, the radial/tangential quadrupole components, the vanishing of the
     phase average of the tangential and odd-multipole parts, and the
     integration-by-parts bound. All proved by hand in markdown sec 8; the program
     checks only the arithmetic of the constants. No float run is used as proof.
There is no named sorry; the lower bound of LOW-B is proved by hand in markdown sec 8.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. Kepler identities the corrected statement compares with.
# ---------------------------------------------------------------------------


@theorem
def kepler_eccentricity_is_K_minus_T_over_K():
    """e0^2 = 1 + 2 B0 h0^2/K^2 = ((K-T)/K)^2 with B0 = T/(2S) - K/S and h0^2 = S T."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T > 0, T < K):
        e2 = 1 + 2 * (T / (2 * S) - K / S) * (S * T) / K**2
        return show(e2 == ((K - T) / K) ** 2)


@theorem
def kepler_pericentre_is_h_squared_over_K_one_plus_e():
    """h0^2/(K (1+e0)) = S T/(2K-T), with e0 = (K-T)/K."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T > 0, T < K):
        return show((S * T) / (K * (1 + (K - T) / K)) == S * T / (2 * K - T))


@theorem
def kepler_pericentre_is_half_P_up_to_T_over_K():
    """S T/(2K-T) = (P/2)/(1 - T/(2K)) with P = S T/K."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T > 0, T < K):
        P = S * T / K
        return show(S * T / (2 * K - T) == (P / 2) / (1 - T / (2 * K)))


@theorem
def apocentre_binding_is_at_least_minus_K_over_S():
    """B0 = T/(2S) - K/S >= -K/S, and B0 < 0 for T < 2K."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T >= 0, T < 2 * K):
        B0 = T / (2 * S) - K / S
        return all([show(B0 >= -K / S), show(B0 < 0)])


# ---------------------------------------------------------------------------
# Part 2. The Taylor/calculus constants (derivation in markdown sec 1, not by program).
#   nu <= 1/4.  G = sum_i m_i f(Y-x_i) - f(Y) has |G| <= (9/2) nu r^2/R^4 + tiny,
#   and |F| = K |G| <= 2 K r^2/R^4 <= 12 K r^2/R^4.
#   |Psi| <= gamma r^2/R^3 + tiny <= 8 gamma r^2/R^3.
#   r <= 8 gives |F| <= 768 K R^-4 and |h'| <= 768 K R^-3.
# ---------------------------------------------------------------------------


@theorem
def force_and_potential_constants():
    """nu = m1 m2 <= 1/4. (9/2) nu <= 9/8; plus the third-order remainder below 1/1500
    gives |G| <= 2 r^2/R^4, so |F| = K |G| <= 2 K r^2/R^4 <= 12 K r^2/R^4 since K >= 1.
    The potential bound is 1 <= 8."""
    nu, K = unknown("nu"), unknown("K")
    with given(
        nu > 0,
        nu <= 1 / 4,
        K >= 1,
        example=[nu == 1 / 4, K == 2],
    ):
        return all(
            [
                show(exact("9/2") * nu <= exact("9/8")),
                show(exact("9/8") + exact("1/1000") <= 2),
                show(12 * K >= 2),
                show(1 <= 8),
            ]
        )


@theorem
def inner_radius_over_outer_radius_is_tiny():
    """r <= 8 and R >= 0.4 P, P >= 30000 give r/R <= 20/P <= 1/1500, the smallness used
    to bound the third-order Taylor remainder by 1/1500 of the second-order term."""
    return all(
        [
            show(exact("8") / (exact("4/10") * exact("30000")) <= exact("1/1500")),
            show(exact("20") / exact("30000") == exact("1/1500")),
        ]
    )


@theorem
def force_at_r_eight_is_768():
    """r <= 8 makes |F| <= 12 K r^2/R^4 <= 768 K R^-4, and |h'| = |Y x F| <= R|F| = 768 K R^-3."""
    return show(12 * 64 == 768)


@theorem
def item_two_partial_integral_constant():
    """For radii >= R the partial integral is at most (2/3)(0.434)^(-1/2) K^(-1/2) R^(-3/2).
    Squaring, (4/9)/0.434 <= 1.02^2, so the factor is <= 1.02. Then 768*1.02 <= 784, and
    784 <= 4.5*10^5, so item 2 holds with the stated constant."""
    return all(
        [
            show(exact("4/9") / exact("434/1000") <= exact("102/100") ** 2),
            show(768 * exact("102/100") <= 784),
            show(784 <= 450_000),
        ]
    )


# ---------------------------------------------------------------------------
# Part 3. Margins of the bootstrap (hypotheses a, b, c; markdown sec 3).
#   (a) h^2 in [0.96, 1.05] K P     (b) |B - B0| <= K/(40 R)     (c) eps <= -1/8, r <= 8.
# ---------------------------------------------------------------------------


@theorem
def h_tolerance_gives_h_squared_window():
    """|h - h0| <= h0/50 gives h^2/h0^2 in [(49/50)^2, (51/50)^2], inside [0.96, 1.05]."""
    lo = exact("49/50") ** 2
    hi = exact("51/50") ** 2
    return all([show(lo >= exact("96/100")), show(hi <= exact("105/100"))])


@theorem
def radius_stays_above_two_fifths_of_P():
    """R'^2 >= 0 and (a), (b) give h^2 <= 2 K R + 2 B R^2 <= (2 + 1/20) K R,
    so R >= 0.96 P/2.05 >= 0.4 P."""
    return show(exact("96/100") / exact("205/100") >= exact("4/10"))


@theorem
def apocentre_zone_acceleration_is_negative():
    """For R >= S/4 >= 250 P: R'' <= (1.05 P/R + 768/R^2 - 1) K/R^2 <= -K/(2R^2).
    Worst case P/R = 1/250 and R >= 0.4 P >= 12000."""
    worst = exact("105/100") / 250 + exact("768") / exact("12000") ** 2
    return show(worst <= exact("1/2"))


@theorem
def middle_zone_radial_speed_squared_at_least_K_over_R():
    """8P <= R <= S/4: R'^2 K^-1 R >= 2 - 1/20 (B) - 1/2 (B0) - 105/800 (h) >= 1."""
    margin = 2 - exact("1/20") - exact("1/2") - exact("105/800")
    return show(margin >= 1)


@theorem
def inner_zone_A_radial_speed_squared():
    """0.7 P <= R <= 8 P, S >= 1000 P: R'^2 R/K >= 2 - 1/20 - 16/1000 - 1.05/0.7 >= 0.434."""
    margin = 2 - exact("1/20") - exact("16/1000") - exact("105/100") / exact("7/10")
    return show(margin >= exact("434/1000"))


@theorem
def inner_zone_B_convexity():
    """0.4 P <= R <= 0.7 P: R'' R^2/K >= 0.96/0.7 - 1 - 768/R^2 >= 0.3 if R >= 110."""
    m = exact("96/100") / exact("7/10") - 1 - exact("768") / exact("110") ** 2
    return show(m >= exact("3/10"))


@theorem
def inner_zone_B_turning_time_constant():
    """R'' >= 0.3 K/R^2 >= 0.612 K/P^2; entry speed^2 <= 2.05/0.7 K/P <= 1.72^2 K/P;
    the time to R' = 0 is at most 1.72/0.612 <= 2.82 P^(3/2)/sqrt(K)."""
    return all(
        [
            show(exact("3/10") / exact("49/100") >= exact("612/1000")),
            show(exact("205/100") / exact("7/10") <= exact("172/100") ** 2),
            show(exact("172/100") / exact("612/1000") <= exact("282/100")),
        ]
    )


@theorem
def time_in_zones_A_and_B_is_at_most_37_3():
    """Zone A: (2/3) (8P)^(3/2)/sqrt(0.434 K) <= 34.3 P^(3/2)/sqrt(K); plus zone B 2.82.
    Sum <= 37.3."""
    return all(
        [
            show(exact("43/10") ** 2 >= exact("8") / exact("434/1000")),
            show(8 * exact("43/10") + exact("282/100") <= exact("373/10")),
        ]
    )


# ---------------------------------------------------------------------------
# Part 4. Closure of (a), (b), (c) and the final constants, for P >= P0 = 3 * 10^4.
# ---------------------------------------------------------------------------


@theorem
def closure_of_h_tolerance():
    """int R^-3 dt <= 37.3 (5/2)^3 + tails <= 583 P^(-3/2) K^(-1/2);
    |h - h0| <= 768 K * that <= 447 744 sqrt(K) P^(-3/2); need <= sqrt(K P)/50,
    i.e. P^2 >= 768*583*50, true at P0 = 3e4."""
    c3 = exact("373/10") * exact("5/2") ** 3
    P0 = exact("30000")
    return all(
        [
            show(c3 + exact("1/10") <= 583),
            show(P0**2 >= 768 * 583 * 50),
            show(768 * 583 <= 450000),
        ]
    )


@theorem
def closure_of_B_tolerance_in_the_inner_zone():
    """int |V| R^-4 dt <= 1.432 * 37.3 (5/2)^(9/2) P^-3 <= 3310 P^-3 and
    |dB| <= 768 * 3310 K P^-3 <= 2.55e6 K P^-3.
    Need <= K/(40 R) >= K/(320 P) for R <= 8P: P^2 >= 320 * 2.55e6."""
    P0 = exact("30000")
    return all(
        [
            show(exact("1432/1000") ** 2 >= exact("205/100")),
            show(exact("5/2") ** 9 <= exact("618/10") ** 2),
            show(exact("1432/1000") * exact("373/10") * exact("618/10") + 1 <= 3310),
            show(768 * 3310 <= 2_550_000),
            show(P0**2 >= 320 * 2_550_000),
        ]
    )


@theorem
def closure_of_B_tolerance_outside_the_inner_zone():
    """R >= 8P >= 240000. Middle zone: 768 * 1.432/3 R^-3 K <= 367 K R^-3. Apocentre zone:
    |V| <= 2*1.432 sqrt(K/S), |F| <= 768*256 K S^-4, time <= 1.75 S^(3/2)/sqrt(K):
    total <= 10^6 K S^-3, and <= 1.6e4 K R^-3 once R <= S/4. The whole is
    <= 10^6 K R^-3 <= K/(40R) iff R^2 >= 4e7."""
    return all(
        [
            show(768 * exact("1432/1000") / 3 <= 367),
            show(2 * exact("1432/1000") * 768 * 256 * exact("175/100") <= 1_000_000),
            show(exact("1000000") / 64 + 367 <= 16_400),
            show(exact("240000") ** 2 >= 40 * 1_000_000),
        ]
    )


@theorem
def closure_of_inner_energy():
    """Delta eps <= rho |dB| + |Psi(t)| + |Psi(0)| <= (2.55e6 gamma/nu + 8001 gamma) P^-3;
    need <= 1/8. Psi: 8 gamma r^2/R^3 with r <= 8, R >= 0.4 P gives 8*64/0.064 = 8000.
    The mass condition P0^3 >= 2.1e7 gamma/nu + 7e4 gamma gives the strict margin."""
    return all(
        [
            show(exact("8") * 64 / exact("64/1000") == 8000),
            show(8 * 8001 <= 70000),
            show(8 * 2_550_000 <= 21_000_000),
        ]
    )


@theorem
def eccentricity_vector_constant():
    """|A'| <= |F||h| + |V||h'| <= 768*1.02 sqrt(KP) R^-4 + 1.432 sqrt(K/R) * 768 R^-3.
    I4 <= 1460 P^(-5/2) K^(-1/2), I7 <= 922 P^-2 K^(-1/2). The two terms are at most
    1.144e6 K P^-2 and 1.014e6 K P^-2; the sum is at most 2.2e6 K P^-2."""
    first = exact("768") * exact("102/100") * 1460
    second = exact("1432/1000") * 768 * 922
    return all(
        [
            show(first <= 1_144_000),
            show(second <= 1_014_000),
            show(first + second <= 2_200_000),
        ]
    )


@theorem
def final_constant_for_pericentre():
    """With delta_h = 447744/P^2 (relative), delta_B*h^2*2/K^2 <= 5.4e6/P^2, P/S <= P^-2:
    r_p/(P/2) - 1 is within 3e6 P^-2. Pieces: 2d + d^2 <= 9.0e5 P^-2 for h^2;
    (sqrt(1+x)-1)/2 <= 0.26|x| for |x| <= 0.01 gives <= 1.41e6 P^-2; the Kepler factor
    1/(1-T/2K) adds at most 1e5 P^-2 (in fact P/S <= P^-2)."""
    return all(
        [
            show(2 * 447744 + exact("447744") ** 2 / exact("30000") ** 2 <= 900_000),
            show(exact("26/100") * 5_400_000 <= 1_410_000),
            show(900_000 + 1_410_000 + 100_000 <= 3_000_000),
        ]
    )


# ---------------------------------------------------------------------------
# Part 5. The falsity clause: the arithmetic of "not relative O(P^-2)".
# ---------------------------------------------------------------------------


@theorem
def relative_change_is_not_O_P_minus_two():
    """|B0| <= K/S <= K P^-3 because S >= P^3. If |B(t1)-B0| >= c K P^-3, then
    |B(t1)-B0|/|B0| >= c (the K and P^-3 cancel). So for every C > 0, at every P with
    P^2 >= C/c the relative change exceeds C P^-2: it is not O(P^-2)."""
    c, C, P = unknown("c"), unknown("C"), unknown("P")
    with given(c > 0, C > 0, P > 0, P**2 * c >= C, example=[c == 1, C == 1, P == 2]):
        return show(c * P**2 >= C)


# ---------------------------------------------------------------------------
# Part 6. The falsity clause, proved (LOW-B, markdown sec 8). The first-plunge
# drift of the osculating outer energy is at least c0 nu P^-3: on the inbound
# leg the phase-averaged radial quadrupole tide does positive mean work, and the
# oscillatory part is smaller by a factor P^(-3/2). Refutation launch: circular
# coplanar inner orbit of semi-major axis 1. Constants:
# P0ref = max(3*10^4, 5*10^6 K^(1/3), P0), c0 = 1/32. The P0 in the max carries
# the mass condition of markdown sec 2 (P0^3 >= 2.1e7 gamma/nu + 7e4 gamma), so
# P >= P0ref supplies the closure of (c) as well as the drift thresholds; without
# it the drift threshold alone does not imply P0 (the leaf's earlier gap).
# ---------------------------------------------------------------------------


@theorem
def mean_tide_work_is_above_a_sixteenth_nu_over_P_cubed():
    """Phase-averaged radial tide work on the inbound leg:
    mean = K(3nu/4) int a^2 |R'| R^-4 dt >= K(3nu/4) a_min^2 int_{R(t1)}^S R^-4 dR, with
    int_{R(t1)}^S R^-4 dR = (1/3)(R(t1)^-3 - S^-3). The fast average of the radial quadrupole
    is -K(3nu/4) <r^2> R^-4 and <r^2> >= a^2. The launch has circular a_0 = 1 and (item 5 c)
    |Delta eps| <= 1/8, so a in [4/5, 4/3], hence a >= 2/5 (indeed a >= 4/5). Item 6
    gives R(t1) <= 0.51 P and S >= P^3, so S^-3 <= P^-9 is negligible: mean >=
    K(3/4)(4/25)(1/3)((0.51 P)^-3 - P^-9) >= (1/16) K nu P^-3. The subtracted P^-9 is at most
    c*(3*10^4)^-6 P^-3 (c = (3/4)(4/25)(1/3) = 1/25), which the exact rational margin covers."""
    c = exact("3") / exact("4") * (exact("2") / exact("5")) ** 2 * exact("1") / exact("3")
    return show(
        c * (exact("100") / exact("51")) ** 3 - exact("1") / exact("16") >= c / exact("30000") ** 6
    )


@theorem
def oscillatory_work_is_below_a_sixtyfourth_nu_over_P_cubed():
    """Every cos/sin piece of int B' is an oscillatory integral with phase rate
    |omega| >= 1/10, bounded by (amplitude)/(rate) plus an integrated-derivative term.
    Collecting the quadrupole (radial and tangential) and odd-multipole amplitudes,
    including the eccentricity-induced radial-velocity term of amplitude
    e <= 10^5 m3 P^(-3/2)/sqrt(K) (so e P^(3/2) <= 10^5 K), gives
    osc <= C nu (r^2 + r^3) K^(3/2) P^(-9/2), C = 10^6; a in [4/5,4/3] and e <= 1/2 give
    r <= 2. With P^3 >= 10^20 K: C^2 (r^2+r^3)^2 K <= (1/64)^2 P^3, i.e. osc <= (1/64) K nu P^-3."""
    K, P = unknown("K"), unknown("P")
    C = exact("10") ** 6
    r23 = 2**2 + 2**3  # 12
    with given(K >= 1, P > 0, P**3 >= 10**20 * K, example=[K == 1, P == 5000000]):
        return show(C**2 * r23**2 * K <= (exact("1") / exact("64")) ** 2 * P**3)


@theorem
def inner_phase_rate_and_outer_term():
    """omega = theta_in' - Theta_out' on the circular coplanar orbit: theta_in' = a^(-3/2)
    with a <= 4, so >= 1/8; |Theta_out'| = |h_out|/R^2 <= sqrt(1.05 K)/(0.16 P^(3/2))
    <= 1/100 for P^3 >= 10^20 K. Hence |omega| >= 1/8 - 1/100 >= 1/10."""
    K, P = unknown("K"), unknown("P")
    with given(K >= 1, P > 0, P**3 >= 10**20 * K, example=[K == 1, P == 5000000]):
        outer_sq = all(
            [
                show(
                    exact("105") / exact("100") * exact("10000") / exact("256") * K
                    <= exact("1") / exact("10000") * P**3
                ),
            ]
        )
    return all(
        [
            outer_sq,
            show(exact("1") / exact("8") - exact("1") / exact("100") >= exact("1") / exact("10")),
        ]
    )


@theorem
def inner_eccentricity_stays_below_a_half():
    """Tidal bound |r'' + r/|r|^3| <= 16 m3 |r|/R^3 (escape leaf (T)) gives
    |dA_in/dt| <= |a_tide|(|s| + |u||x|) <= 32 m3 r^2 |u|/R^3, and r <= 2, |u| <= 2,
    so |de| <= 128 m3 I3 <= 128 m3 * 583 P^(-3/2)/sqrt(K) = 10^5 m3 P^(-3/2)/sqrt(K)
    (rounded up). m3 <= K and P^3 >= 10^20 K give (10^6)^2 m3^2 <= (1/2)^2 K P^3,
    i.e. |de| <= 1/2."""
    K, P, m3 = unknown("K"), unknown("P"), unknown("m3")
    with given(
        K >= 1,
        m3 > 0,
        m3 <= K,
        P > 0,
        P**3 >= 10**20 * K,
        example=[K == 1, m3 == 1, P == 5000000],
    ):
        return show((10**6) ** 2 * m3**2 <= (exact("1") / exact("2")) ** 2 * K * P**3)


@theorem
def inner_eccentricity_is_below_1_1e_minus_3():
    """Sharper than inner_eccentricity_stays_below_a_half: |de| <= 10^5 m3 P^{-3/2}/sqrt(K)
    <= 10^5 sqrt(K) P^{-3/2} (m3 <= K). With P >= 5*10^6 K^{1/3}, i.e.
    P^3 >= (5*10^6)^3 K = 1.25*10^20 K, we have (10^5)^2 K <= (1.1*10^-3)^2 P^3
    (since 1.25*10^20 * 1.21*10^-6 = 1.5125*10^14 >= 10^10), so |de| <= 1.1*10^-3."""
    K, P = unknown("K"), unknown("P")
    with given(
        K >= 1,
        P > 0,
        P**3 >= (5 * 10**6) ** 3 * K,
        example=[K == 1, P == 5000000],
    ):
        return show((exact("11") / exact("10000")) ** 2 * P**3 >= (10**5) ** 2 * K)


@theorem
def p0ref_gives_the_oscillatory_threshold():
    """P >= 5*10^6 K^{1/3} gives P^3 >= (5*10^6)^3 K = 1.25*10^20 K >= 10^20 K, the
    threshold used in oscillatory_work_is_below_a_sixtyfourth and
    inner_phase_rate_and_outer_term."""
    return all(
        [
            show((5 * 10**6) ** 3 == 125 * 10**18),
            show(125 * 10**18 >= 10**20),
        ]
    )


@theorem
def first_plunge_drift_is_at_least_a_thirtysecond_nu_over_P_cubed():
    """mean >= 1/16 nu P^-3 and |osc| <= 1/64 nu P^-3 give, with the signed drift
    B(t1) - B0 = mean + osc, the lower bound B(t1) - B0 >= 3/64 nu P^-3 >= (1/32) nu P^-3."""
    return show(exact("1") / exact("16") - exact("1") / exact("64") >= exact("1") / exact("32"))


@theorem
def drift_lower_bound_refutes_the_literal_relative_bound():
    """|B0| = (2K - T)/(2S) <= 2K/(2S) = K/S <= K P^-3 (S >= P^3). With
    B(t1) - B0 >= (1/32) nu P^-3, the relative change is >= (nu/(32K))(S/P^3) >= nu/(32K),
    a fixed positive constant. For every C > 0 it exceeds C P^-2 once P^2 nu >= 32 C K,
    i.e. P large. So the literal relative-O(P^-2) claim is false."""
    nu, K, C, P, S = (unknown(s) for s in ("nu", "K", "C", "P", "S"))
    with given(
        nu > 0,
        K >= 1,
        C > 0,
        P > 0,
        S >= P**3,
        P**2 * nu >= 32 * C * K,
        example=[nu == 1, K == 1, C == 1, P == 10, S == 1000],
    ):
        return show(exact("1") / exact("32") * nu / K * (S / P**3) >= C * P**-2)


# ---------------------------------------------------------------------------
# Part 7. Discharging NOHIT (join H4, markdown sec 9): the inner eccentricity
# drift is small enough to keep the inner pair bound, so it cannot collide.
#   |dA_in/dt| <= 32 gamma r^2 |u| / R^3,   r^2 |u| <= sqrt(2) r^{3/2} (eps <= 0),
#   sup r <= 8, so |Delta e_in| <= 32 sqrt(2) 8^{3/2} * 583 gamma P^{-3/2}/sqrt K
#   = 596992 gamma P^{-3/2}/sqrt K <= 6*10^5 sqrt(K) P^{-3/2}.
# ---------------------------------------------------------------------------


@theorem
def inner_eccentricity_drift_constant():
    """32*sqrt(2)*8^{3/2}. Both sides squared: sqrt(2)*8^{3/2} = 32 because 2*512 = 1024 =
    32^2. So 32 sqrt2 8^{3/2} = 32*32 = 1024, and 1024*583 = 596992 <= 6*10^5. Hence
    |Delta e_in| <= 596992 gamma P^{-3/2}/sqrt K <= 6*10^5 sqrt(K) P^{-3/2} (gamma <= K)."""
    return all(
        [
            show(2 * 512 == 32 * 32),
            show(32 * 32 * 583 == 596992),
            show(596992 <= 6 * 10**5),
        ]
    )


@theorem
def nohit_threshold_from_the_drift_bound():
    """|Delta e_in| <= 6*10^5 sqrt(K) P^{-3/2} (eq 9.2). With Q := P^{3/2} and
    Q >= 2*6*10^5 sqrt(K)/(1-e0), |Delta e_in| <= (1-e0)/2, so the invariant
    (E) 1 - e_in >= 1 - e0 - |Delta e_in| >= 1 - (1-e0)/2 = (1+e0)/2 closes. Equivalently
    P >= (2*6*10^5)^{2/3} K^{1/3}/(1-e0)^{2/3}."""
    Q, w, e0 = unknown("Q"), unknown("w"), unknown("e0")
    with given(
        Q > 0,
        w > 0,
        1 - e0 > 0,
        2 * 6 * 10**5 * w <= (1 - e0) * Q,
        example=[Q == 10**7, w == 1, e0 == 0],
    ):
        return show(6 * 10**5 * w / Q <= (1 - e0) / 2)


@theorem
def nohit_threshold_constants():
    """(2*6*10^5)^{2/3} <= 1.2*10^4: 12000^3 = 1.728*10^12 >= (1.2*10^6)^2 = 1.44*10^12. So
    P0N = max(P0, 1.2*10^4 K^{1/3}) gives P^{3/2} >= 1.2*10^6 sqrt(K) >= 2*6*10^5 sqrt(K), and
    for the circular launch (e0 = 0) the NOHIT threshold is 1.2*10^4 K^{1/3} <= P0ref."""
    return show(12000**3 >= (12 * 10**5) ** 2)


@theorem
def total_energy_is_negative_at_launch():
    """E is conserved. At t=0: E = eps(0) + rho B0 - Psi(0), with eps(0) = -1/(2a0) <= -1/4
    (a0 <= 2), |rho B0| = gamma |B0|/(K nu) <= gamma/(nu S) <= gamma/(nu P^3) (|B0| <= K/S), and
    |Psi(0)| <= 512 gamma P^{-9} (r <= 8, S >= P^3). The mass condition P^3 >= 2.1e7 gamma/nu
    gives gamma/(nu P^3) <= 1/2.1e7, so E <= -1/4 + 1/2.1e7 + tiny < 0. This is a consistency
    check only: the exclusion of a noncollision singularity in markdown sec 9 is the direct
    compactness/continuation argument (bounded state on [0,T_max)), not the sign of E (E < 0 does
    not by itself prevent one body escaping while the other two form a tight binary). A
    finite-time loss of the solution is then a collision, which sec 9 rules out on [0,t1]."""
    return show(-1 / 4 + 1 / 21_000_000 + 1 / 1_000_000 < 0)
