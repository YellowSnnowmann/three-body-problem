"""Scalar checks for r2-g3-slice-not-parallel-to-L-along-segments.

Hand joins (not checked here; the markdown lists them as G1 to G6 and J-chart):
  - G1..G4: the working band U (notes 183 s2, 184 s1): |eps0 + 1/2| <= eta p^2, |b0| <= C_b p^2,
    |C - sigma p| <= V p^2, |A0| <= a_max < 1;
  - G5: one circuit means the angle chi grows by at most 4 pi between x and its return;
  - J-hess: sup of |D^2 (1/|x|)| is 2/|x|^3 (eigenvalues 2, -1, -1 of (3 x x^T/|x|^2 - I)/|x|^3);
  - J-lip: |x/|x| - y/|y|| <= 2|x - y|/|x| (triangle inequality, shown in the markdown);
  - J-boot: the continuity (bootstrap) argument itself, shown in the markdown.
Checked below: the exact identity for c, the exact outer identities for R and |A|, the arithmetic of the
rate bounds and constants, and the final numeric condition.
"""

from chemlean import *


@theorem
def c_is_a_function_of_the_two_lengths_only():
    """L = s + rho h gives |L|^2 = sn^2 + 2 rho c sn H + rho^2 H^2, so 2 rho H sn c = Lsq - sn^2 - rho^2 H^2."""
    sn, H, c, rho, Lsq = (unknown(n) for n in ("sn", "H", "c", "rho", "Lsq"))
    with given(Lsq == sn * sn + 2 * rho * c * sn * H + rho * rho * H * H):
        return show(2 * rho * H * sn * c == Lsq - sn * sn - rho * rho * H * H)


@theorem
def c_at_the_start_is_C_plus_a_small_term():
    """With 2 rho H C = Lsq - 1 - rho^2 H^2 (the definition of C): 2 rho H sn c = 2 rho H C + (1 - sn^2)."""
    sn, H, c, C, rho, Lsq = (unknown(n) for n in ("sn", "H", "c", "C", "rho", "Lsq"))
    with given(
        2 * rho * H * sn * c == Lsq - sn * sn - rho * rho * H * H,
        2 * rho * H * C == Lsq - 1 - rho * rho * H * H,
    ):
        return show(2 * rho * H * sn * c == 2 * rho * H * C + (1 - sn * sn))


@theorem
def outer_energy_identity_for_the_eccentricity_vector():
    """|A|^2 = 1 + 2 H^2 B / K^2, from A = V x h/K - N, V perp h, |V x h|^2 = |V|^2 H^2, N.(V x h) = H^2/R.

    Write V2 = |V|^2, B = V2/2 - K/R.
    """
    V2, H2, K, R, B, A2 = (unknown(n) for n in ("V2", "H2", "K", "R", "B", "A2"))
    with given(K > 0, R > 0):
        with given(B == V2 / 2 - K / R, A2 == V2 * H2 / (K * K) - 2 * H2 / (K * R) + 1):
            return show(A2 == 1 + 2 * H2 * B / (K * K))


@theorem
def outer_distance_is_squeezed_by_the_eccentricity():
    """1/R = K (1 + A.N)/H^2 with |A.N| <= a < 1 gives P/(1+a) <= R <= P/(1-a), P = H^2/K.

    Cleared of division: with y = 1/R, K(1-a) <= H^2 y <= K(1+a).
    """
    K, H2, y, an, a = (unknown(n) for n in ("K", "H2", "y", "an", "a"))
    with given(K > 0, H2 > 0, 0 <= a, a < 1, -a <= an, an <= a, H2 * y == K * (1 + an)):
        return show(H2 * y >= K * (1 - a)) and show(H2 * y <= K * (1 + a))


@theorem
def tidal_bounds_at_the_bootstrap_limits():
    """r <= 5/2, 2R >= P give 16 gamma r^2/R^3 <= 800 gamma/P^3 and 8 gamma r^2/R^3 <= 400 gamma/P^3.

    Without division: 16 gamma r^2 P^3 <= 800 gamma R^3 when r^2 <= 25/4 and P^3 <= 8 R^3.
    """
    g, r, R, P = (unknown(n) for n in ("g", "r", "R", "P"))
    with given(g > 0, r > 0, R > 0, P > 0, 2 * r <= 5, P <= 2 * R):
        return (
            show(r * r <= exact("25/4"))
            and show(P * P * P <= 8 * R * R * R)
            and show(16 * g * r * r * P * P * P <= 800 * g * R * R * R)
        )


@theorem
def speed_bound_in_the_bootstrap():
    """|u|^2 <= 2 (eps + 1/r) <= 2/r <= 2/0.405 < 2.23^2, using eps <= 0 and r >= |s|^2/2 >= 0.405."""
    r = unknown("r")
    with given(r >= exact("0.405")):
        return (
            show(2 <= exact("2.23") * exact("2.23") * r)
            and show(exact("2.23") * 16 * exact("2.5") * 8 <= 714)
        )


@theorem
def constants_of_the_time_and_rate_integration():
    """T <= 15 P0^(3/2)/(sqrt K (1-a+)^2), then rate * time <= 1.7e4 gamma/(sqrt K (1-a+)^2) P0^(-3/2).

    Pieces: 4 pi <= 12.6; 1.1^(3/2) <= 1.154 (since 1.154^2 >= 1.1^3); 12.6 * 1.154 <= 15;
    0.9^(-3) <= 1.372; 800 * 1.372 * 15 <= 1.7e4; 714 * 1.372 * 15 <= 1.7e4.
    """
    return (
        show(exact("1.154") * exact("1.154") >= exact("1.1") ** 3)
        and show(exact("12.6") * exact("1.154") <= 15)
        and show(exact("0.9") ** 3 * exact("1.372") >= 1)
        and show(800 * exact("1.372") * 15 <= 17000)
        and show(714 * exact("1.372") * 15 <= 17000)
    )


@theorem
def margin_of_the_eccentricity_bootstrap():
    """With a+ = (1 + a_max)/2: a+^2 - a_max^2 = (1 - a_max)(1 + 3 a_max)/4 > 0 for 0 <= a_max < 1."""
    a = unknown("a")
    with given(a >= 0, a < 1):
        ap = (1 + a) / 2
        return show(ap * ap - a * a == (1 - a) * (1 + 3 * a) / 4) and show((1 - a) * (1 + 3 * a) / 4 > 0)


@theorem
def change_of_c_over_the_segment():
    """|k(t)-k(0)| <= 2 ds/|s0|, |m(t)-m(0)| <= 2 ds/(rho H0), |s0| >= 0.95, rho H0 >= 20:
    |c(t)-c(0)| <= 2 ds (1/0.95 + 1/20) <= 2.21 ds.
    """
    return show(2 * (1 / exact("0.95") + exact("1/20")) <= exact("2.21"))


@theorem
def pi_versus_p():
    """pi = P0^(-1/2) = sqrt K / H0 and rho H0 >= |L| - |s0|, |L| = rho sqrt K / p.

    If 1.05 p <= rho sqrt K / 21 then pi <= 1.05 p and pi^3 <= 1.158 p^3.
    Scalar part: 1/(1 - 1/21) = 21/20 = 1.05; 1.05^3 = 1.157625 <= 1.158.
    """
    return show(1 / (1 - exact("1/21")) == exact("21/20")) and show(exact("21/20") ** 3 <= exact("1.158"))


@theorem
def final_numeric_condition():
    """|c| <= sigma p (1 + z p^2) + Vp^2 (1 + z p^2) + w p^3 <= 1/2 whenever sigma p <= 1/4 and
    the second order part D = sigma p z p^2 + V p^2 (1 + z p^2) + w p^3 is <= 1/4.

    Here z = varsigma_2 of the markdown; the scalar claim is the sum.
    """
    sp, D, c = (unknown(n) for n in ("sp", "D", "c"))
    with given(sp <= exact("1/4"), D <= exact("1/4"), c <= sp + D):
        return show(c <= exact("1/2"))


@theorem
def circuit_bound_with_only_crude_slice():
    """For J6 as used in the leaf h42 only |c| < 1 is needed: sigma p + D < 1 suffices, so sigma p1 < 1/2 and D <= 1/2."""
    sp, D, c = (unknown(n) for n in ("sp", "D", "c"))
    with given(sp < exact("1/2"), D <= exact("1/4"), c <= sp + D):
        return show(c < 1)


@theorem
def slice_not_parallel_to_L_along_segments():
    """Every step shown except the two hand lemmas named in the sorry strings."""
    return (
        c_is_a_function_of_the_two_lengths_only()
        and c_at_the_start_is_C_plus_a_small_term()
        and outer_energy_identity_for_the_eccentricity_vector()
        and outer_distance_is_squeezed_by_the_eccentricity()
        and tidal_bounds_at_the_bootstrap_limits()
        and speed_bound_in_the_bootstrap()
        and constants_of_the_time_and_rate_integration()
        and margin_of_the_eccentricity_bootstrap()
        and change_of_c_over_the_segment()
        and pi_versus_p()
        and final_numeric_condition()
        and sorry(
            "J-hess: |D^2 (1/|x|)| = 2/|x|^3 (eigenvalues 2, -1, -1); used for |grad_q Psi| <= 16 gamma r/R^3 "
            "and |Psi| <= 8 gamma r^2/R^3 when 2r <= R; shown in the markdown"
        )
        and sorry(
            "J-boot: continuity argument that the four bootstrap bounds hold on all of [0, tau] "
            "(the set of good times is closed, contains 0, and is open by the strict improvements); "
            "shown in the markdown, not a program step"
        )
    )
