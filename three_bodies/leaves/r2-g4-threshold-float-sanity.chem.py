"""Exact and bounded checks for r2-g4-threshold-float-sanity (see the markdown beside it).

Joins by reading, which no program here checks:
- the constants c = 14, C2 = 0.097 (Herman 11.11 A.1), 5.8 / 0.081 (A.2), 5.04 / 0.153 (A.4) and the
  norm (|mean psi|^2 + ||D^3 psi||_L2^2)^(1/2) are copied from the leaves r2-g4-herman-second-source and
  r2-g4-herman-statement-read, which read Herman (Asterisque 144) and Lazzarini-Marco-Sauzin 3.6;
- zeta(6) = pi^6 / 945 (Euler; textbook, not looked up in this run);
- the float runs of the markdown (golden circle, Greene residues) are evidence, not proof, and nothing
  here rests on them.
Every claim below is exact arithmetic, or arithmetic with chemlean's bounded pi, sin and sqrt.
"""

from chemlean import *

two_pi = 2 * pi
K4_per_k = two_pi**3  # K4(k) = k (2 pi)^3 for phi = (k / 2pi) sin 2pi(theta + gamma0 + r)
gamma0 = (sqrt(5) - 1) / 2
golden_markoff = (3 - sqrt(5)) / 2  # inf over q of q |q gamma0 - p|, attained at q = p = 1


@theorem
def the_literal_family_is_not_area_preserving():
    """F(theta, r) = (theta + gamma0 + r, r + (k/2pi) sin 2pi theta) has Jacobian [[1, 1], [k cos 2pi theta, 1]],
    so det = 1 - k cos 2pi theta. At theta = 0 this is 1 - k, which is not 1 for k > 0."""
    k = unknown("k")
    with given(k > 0):
        return show(1 * 1 - 1 * k < 1)


@theorem
def threshold_in_k_for_the_lms_constant():
    """K4(k) = (2pi)^3 k <= 7/8 iff k <= 7 / (8 (2pi)^3), which lies in (0.003527, 0.003529)."""
    kstar = exact("7/8") / K4_per_k
    return show(kstar > exact("0.003527")) and show(kstar < exact("0.003529"))


@theorem
def thresholds_in_k_for_the_other_constants():
    """Gamma = 1/4: A.2 gives 29/80, A.4 gives 63/200. At the true golden constant (3 - sqrt5)/2 the A.1 value
    14 Gamma^2 gives k up to about 0.00824. All are below 0.0083, far under the float break-up 0.9716."""
    a2 = exact("29/80") / K4_per_k
    a4 = exact("63/200") / K4_per_k
    true_a1 = 14 * golden_markoff**2 / K4_per_k
    return (
        show(a2 > exact("0.00146"))
        and show(a2 < exact("0.00147"))
        and show(a4 > exact("0.00126"))
        and show(a4 < exact("0.00128"))
        and show(true_a1 > exact("0.00823"))
        and show(true_a1 < exact("0.00824"))
        and show(true_a1 * 100 < exact("0.9716"))
    )


@theorem
def the_test_family_has_hermans_periodic_weights():
    """phi = (k/2pi) sin 2pi(theta + gamma0 + r) is periodic in r. Its seminorm of orders 1..m is k (2pi)^(m-1).
    So ||phi||_{C^3}/||phi||_{C^4} = 1/(2pi) <= 1/4, ||phi||_{C^2}/||phi||_{C^4} = 1/(2pi)^2 <= 1/32 and
    ||phi||_{C^1}/||phi||_{C^4} = 1/(2pi)^3 <= 1/192. These are the weights u of Herman 11.11 A.1, so the pair
    (14, 0.097) is licensed for this family (unlike for the general phi of h43)."""
    return show(two_pi >= 4) and show(two_pi**2 >= 32) and show(two_pi**3 >= 192)


@theorem
def the_embedding_constant_twelve_sqrt_210_is_the_cauchy_schwarz_constant():
    """For mean-zero psi on T: |psi(x)| <= sum_{n != 0} |c_n| <= ||D^3 psi||_L2 (sum_{n != 0} (2 pi n)^-6)^(1/2),
    and sum_{n != 0} (2 pi n)^-6 = 2 zeta(6) / (2 pi)^6 = 2 / (945 * 64) = 1 / 30240 (zeta(6) = pi^6/945, a join).
    And (12 sqrt 210)^2 = 144 * 210 = 30240. So the constant of (3.56)'s first step is exactly the
    Cauchy-Schwarz constant, and it is sharp (equality for c_n proportional to n^-6 at x = 0)."""
    return show(2 * exact("1/945") / 2**6 == 1 / exact("30240")) and show(144 * 210 == 30240)


@theorem
def mean_plus_oscillation_gives_six_sqrt_210():
    """If psi vanishes somewhere, |mean psi| <= ||psi - mean||_C0 <= d/(12 s), so ||psi||_C0 <= 2 d/(12 s)
    = d/(6 s), with d = ||D^3 psi||_L2 <= ||psi||_W32 and s = sqrt 210."""
    m, o, d, s, w = (unknown(n) for n in ("m", "o", "d", "s", "w"))
    with given(s > 0, d >= 0, w >= d, m >= 0, o >= 0, m <= o, o * (12 * s) <= d):
        return show((m + o) * (6 * s) <= w)


@theorem
def linear_ratio_of_sobolev_norm_to_k4():
    """First order in k: psi1(theta + gamma0) - psi1(theta) = eps sin 2pi(theta + gamma0), eps = k/2pi, so
    psi1 = eps A sin(2pi theta + c) with A = 1/(2 sin pi gamma0). Then sup psi1 = k/(4 pi sin pi gamma0) and
    ||D^3 psi1||_L2 / K4 = 1/(4 sqrt2 pi sin pi gamma0), in (0.0603, 0.0604). The float circle gives 0.0604."""
    s = sin(pi * gamma0)
    sup_per_k = 1 / (4 * pi * s)
    ratio = 1 / (4 * sqrt(2) * pi * s)
    return (
        show(sup_per_k > exact("0.0853"))
        and show(sup_per_k < exact("0.0854"))
        and show(ratio > exact("0.0603"))
        and show(ratio < exact("0.0604"))
    )


@theorem
def hermans_c2_over_gamma_exceeds_the_linear_ratio():
    """(3.55) needs ||psi||_W32 <= (C2 / Gamma) K4. To first order the left side is 0.0604 K4 (above). The printed
    C2 / Gamma for (0.097, 1/4), (0.097, true golden constant), (0.081, 1/4), (0.153, 1/4) all exceed 4 times
    0.0604 = 0.2416. So the stated bound is not contradicted at small k, and is loose by a factor above 4."""
    lin = exact("0.0604")
    return (
        show(exact("0.097") / exact("1/4") > 4 * lin)
        and show(exact("0.097") / golden_markoff > 4 * lin)
        and show(exact("0.081") / exact("1/4") > 4 * lin)
        and show(exact("0.153") / exact("1/4") > 4 * lin)
    )


@theorem
def any_valid_c2_for_golden_gamma_is_at_least_0_023():
    """Necessary condition (to first order in k): if (3.55) holds with Gamma = true golden constant for this family
    for all small k, then C2 >= Gamma * lim ||psi||_W32 / K4 = Gamma / (4 sqrt2 pi sin pi gamma0) > 0.023.
    The limit is the first-order step, which rests on psi = k psi1 + O(k^2); that is the sorry below."""
    sorry("psi_k = k psi1 + O(k^2) in W^{3,2} for the golden circle of the test family (standard KAM/Herman fact; float-checked only)")
    bound = golden_markoff / (4 * sqrt(2) * pi * sin(pi * gamma0))
    return show(bound > exact("0.023")) and show(bound < exact("0.0231"))


@theorem
def bound_on_sup_at_the_lms_threshold():
    """C2 c1 Gamma / (6 sqrt 210) with (0.097, 14, 1/4) is in (0.0039, 0.00391). The first-order sup norm of the
    circle at k = 0.003529 is below 0.0854 * 0.003529 < 0.000302, so 12 times below the bound."""
    b = exact("0.097") * 14 * exact("1/4") / (6 * sqrt(210))
    return show(b > exact("0.0039")) and show(b < exact("0.00391")) and show(exact("0.0854") * exact("0.003529") * 12 < b)
