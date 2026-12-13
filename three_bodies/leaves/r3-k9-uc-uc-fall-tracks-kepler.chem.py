"""Scalar checks for the fall-tracks-Kepler lemma (leaf r3-k9-uc-uc-fall-tracks-kepler).

The proof is a hand bootstrap in the markdown beside this file. This program checks the exact
arithmetic of its margins and constants and the Kepler identities it compares with. It does
not check the ODE argument.

Joins by reading or by hand (no program here checks them):
 J1  Units, Jacobi coordinates and the energy law E = eps + rho B - Psi are derived by hand in
     markdown sec 1 (the same law is note 95 sec 1, read in r2-g6b-low-spin-plunge-Uc).
 J2  |F| <= 12 K r^2/R^4 and |Psi| <= 8 gamma r^2/R^3 for r <= R/2: Taylor to second order plus
     |D^3 (1/|x|)| <= 6/|x|^4 (Legendre P_3 bound and Banach's polarisation for symmetric
     forms; textbook, not read). A float scan of 2*10^4 random configurations gave a largest
     ratio of 7.4 for |F| R^4/(K nu r^2) (bound 48) and 1.9 for |Psi| R^3/(gamma r^2) (bound 8).
 J3  The bootstrap (continuity) argument, the region-by-region time bounds and the closure
     of each hypothesis are hand proofs in markdown sec 4 to 6; the checks below cover only the
     numbers in them.
 J4  The inner pair has no collision on [0, t1] (NOHIT); not shown here.
Float runs (markdown sec 8) are evidence only. Run with --sorries to list unshown steps.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# Part 1. Kepler identities the lemma compares with.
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
# Part 2. Margins of the bootstrap (hypotheses a, b, c; sec 4 of the markdown).
#   (a) h^2 in [0.96, 1.05] K P     (b) |B - B0| <= K/(40 R)     (c) r <= 8.
# Every number is an exact rational. "R >= 0.4 P" etc. are the markdown's region names.
# ---------------------------------------------------------------------------


@theorem
def h_tolerance_gives_h_squared_window():
    """|h - h0| <= h0/50 gives h^2/h0^2 in [(49/50)^2, (51/50)^2], inside [0.96, 1.05]."""
    lo = exact("49/50") ** 2
    hi = exact("51/50") ** 2
    return all([show(lo >= exact("96/100")), show(hi <= exact("105/100"))])


@theorem
def radius_stays_above_two_fifths_of_P():
    """Ṙ^2 >= 0 and (a), (b) give h^2 <= 2 K R + 2 B R^2 <= (2 + 1/20) K R, so R >= 0.96 P/2.05 >= 0.4 P."""
    return show(exact("96/100") / exact("205/100") >= exact("4/10"))


@theorem
def apocentre_zone_acceleration_is_negative():
    """For R >= S/4 >= 250 P and R >= 16: R'' <= (1.05 P/R + 768/R^2 - 1) K/R^2 <= -K/(2R^2).
    Worst case: P/R = 1/250 and R >= 0.4 P >= 12000 (the markdown shows R >= 0.4 P first)."""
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
    """R'' >= 0.3 K/R^2 >= 0.3 K/(0.49 P^2) >= 0.612 K/P^2; entry speed^2 <= 2.05/0.7 K/P <= 1.72^2 K/P;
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
    """Zone A: (2/3) (8P)^(3/2)/sqrt(0.434 K) <= 8 P * 4.3 P^(1/2)/sqrt(K) (4.3^2 >= 8/0.434);
    plus zone B 2.82. Sum <= 34.4 + 2.82 <= 37.3."""
    return all(
        [
            show(exact("43/10") ** 2 >= exact("8") / exact("434/1000")),
            show(8 * exact("43/10") + exact("282/100") <= exact("373/10")),
        ]
    )


# ---------------------------------------------------------------------------
# Part 3. Closure of (a), (b), (c) and the final constants, for P >= P0 = 3 * 10^4.
# ---------------------------------------------------------------------------


@theorem
def closure_of_h_tolerance():
    """int R^-3 dt <= 37.3 (5/2)^3 + tails <= 583 P^(-3/2) K^(-1/2);
    |h - h0| <= 768 K * that <= 447 744 sqrt(K) P^(-3/2); need <= sqrt(K P)/50, i.e. P^2 >= 768*583*50."""
    c3 = exact("373/10") * exact("5/2") ** 3
    P0 = exact("30000")
    return all(
        [
            show(c3 + exact("1/10") <= 583),
            show(768 * 583 * 50 <= P0**2),
            show(768 * 583 <= 447744 + 0),
        ]
    )


@theorem
def closure_of_B_tolerance_in_the_inner_zone():
    """int |V| R^-4 dt <= 1.432 * 37.3 (5/2)^(9/2) P^-3 <= 3310 P^-3 and |dB| <= 768 * 3310 K P^-3 <= 2.55e6 K P^-3.
    Need <= K/(40 R) >= K/(320 P) for R <= 8P: P^2 >= 320 * 2.55e6."""
    P0 = exact("30000")
    return all(
        [
            show(exact("1432/1000") ** 2 >= exact("205/100")),
            show(exact("5/2") ** 9 <= exact("618/10") ** 2),
            show(exact("1432/1000") * exact("373/10") * exact("618/10") + 1 <= 3310),
            show(768 * 3310 <= 2_550_000),
            show(320 * 2_550_000 <= P0**2),
        ]
    )


@theorem
def closure_of_B_tolerance_outside_the_inner_zone():
    """R >= 8P >= 240000. Middle zone: 768 * 1.432/3 R^-3 K <= 367 K R^-3. Apocentre zone (R >= S/4):
    |V| <= 2*1.432 sqrt(K/S), |F| <= 768*256 K S^-4, time <= 1.75 S^(3/2)/sqrt(K): total <= 10^6 K S^-3,
    and <= 1.6e4 K R^-3 once R <= S/4. So the whole is <= 10^6 K R^-3 <= K/(40R) iff R^2 >= 4e7."""
    return all(
        [
            show(768 * exact("1432/1000") / 3 <= 367),
            show(2 * exact("1432/1000") * 768 * 256 * exact("175/100") <= 1_000_000),
            show(exact("1000000") / 64 + 367 <= 16_400),
            show(40 * 1_000_000 <= exact("240000") ** 2),
        ]
    )


@theorem
def closure_of_inner_energy():
    """Delta eps <= rho |dB| + |Psi(t)| + |Psi(0)| <= (2.55e6 gamma/nu + 8001 gamma) P^-3; need <= 1/8.
    Gives P^3 >= 8 (2.55e6 gamma/nu + 8001 gamma), implied by P^3 >= 2.1e7 gamma/nu + 7e4 gamma.
    Psi: 8 gamma r^2/R^3 with r <= 8, R >= 0.4 P: 8*64/0.064 = 8000."""
    return all(
        [
            show(exact("8") * 64 / exact("64/1000") == 8000),
            show(8 * 8001 <= 70000),
            show(8 * 2_550_000 <= 21_000_000),
        ]
    )


@theorem
def final_constant_for_pericentre():
    """With delta_h = 447744/P^2 (relative), delta_B*h^2*2/K^2 <= 5.4e6/P^2, P/S <= P^-2:
    r_p/(P/2) - 1 is within 3e6 P^-2. The pieces: 2 d + d^2 <= 9.0e5 P^-2 for h^2;
    (sqrt(1+x)-1)/2 <= 0.26 |x| for |x| <= 0.01 gives <= 1.4e6 P^-2; the Kepler factor 1/(1-T/2K) adds P/S."""
    return all(
        [
            show(2 * 447744 + exact("447744") ** 2 / exact("30000") ** 2 <= 900_000),
            show(exact("26/100") * 5_400_000 <= 1_410_000),
            show(900_000 + 1_410_000 + 100_000 <= 3_000_000),
        ]
    )


# ---------------------------------------------------------------------------
# Part 4. What is not shown.
# ---------------------------------------------------------------------------


@theorem
def taylor_bounds_on_force_and_potential():
    """NOT shown. |F| <= 48 K nu r^2/R^4 and |Psi| <= 8 gamma r^2/R^3 for r <= R/2 (join J2)."""
    return sorry("second-order Taylor remainder of 1/|x| and x/|x|^3: |D^3 (1/|x|)| <= 6/|x|^4")


@theorem
def bootstrap_continuity_argument():
    """NOT shown by program. The continuity argument that the hypotheses (a), (b), (c) hold up to t1
    (markdown sec 4 to 6). The program checks only its numbers."""
    return sorry("continuity (bootstrap) argument closing hypotheses (a), (b), (c) up to the first pericentre")


@theorem
def osculating_energy_deviation_is_attained():
    """NOT shown. The literal claim that osculating B (hence a, 1-e) stays within relative O(P^-2)
    is not implied; |B - B0| <= 2.55e6 K P^-3 is only an upper bound and exceeds |B0| ~ K/(2S) for
    S >= P^3. That B really deviates by order P^-3 is seen in float runs (markdown sec 8) only."""
    return sorry("lower bound |B(t1) - B0| >= c K P^-3 for generic inner phase, hence the literal claim fails")
