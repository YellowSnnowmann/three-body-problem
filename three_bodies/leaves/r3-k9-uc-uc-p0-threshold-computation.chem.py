"""Exact scalar facts for the P0 threshold leaf (k9-uc, round 3).

The numbers of P0 itself come from float runs and are NOT proved. They are in the .md file.
This program shows only what is exact: the witness margin, the launch energy against the
criterion "eps > -1/4 - slack", and the launch data of the computation. Named sorries list
what a certified integrator would still have to show.

Joins by reading (no program checks them):
 1. Units, K = 1+gamma, P = S T/K, t1 = pi K S^(3/2)/(2K-T)^(3/2): from r2-g6b-low-spin-plunge-Uc
    sec 1 (read; the t1 formula is proved there as `half_period_squared_over_pi_squared`).
 2. The float runs (DOP853) are described in the .md file. Nothing here uses them.
"""

from chemlean import *


@theorem
def witness_margin_over_the_floor():
    """The witness inner orbit (a = 48/37, e = 5/32) has periapsis 81/74, so the floor
    margin mu = periapsis - 1 is 7/74 > 0. P0 is a function of mu (see the .md file)."""
    a = exact("48/37")
    e = exact("5/32")
    mu = a * (1 - e) - 1
    return all([show(mu == exact("7/74")), show(mu > 0), show(mu < exact("1/10"))])


@theorem
def launch_energy_violates_the_stated_criterion():
    """The criterion 'eps > -1/4 - slack' is false at launch unless slack > 13/96.
    eps_launch = -37/96 and -37/96 = -1/4 - 13/96. So it cannot be a no-pumping test."""
    eps = exact("-37/96")
    return all(
        [
            show(eps == exact("-1/4") - exact("13/96")),
            show(eps < exact("-1/4")),
        ]
    )


@theorem
def launch_data_of_the_scan():
    """T = K P/S, |V|^2 = T/S, r_p = S T/(2K-T) for K = 2, S = 100, P = 12:
    T = 24/100, r_p = 100 * 0.24/3.76 > 6 (point mass)."""
    K = exact("2")
    S = exact("100")
    P = exact("12")
    T = K * P / S
    rp = S * T / (2 * K - T)
    return all([show(T == exact("6/25")), show(rp > 6), show(rp < exact("6.4"))])


@theorem
def float_scan_is_a_certified_enclosure():
    """NOT shown. Interval or Taylor-model enclosure of the first plunge (time ~ S^(3/2)),
    to show min pair distance > 1 for a whole cell of (S, phi, omega, P)."""
    return sorry(
        "validated integration over t1 + one inner period with wrapping control, per cell; "
        "the float runs only give evidence"
    )


@theorem
def pmin_threshold_is_unbounded_over_inner_orbits_with_floor():
    """NOT shown. sup of P0(mu) over mu > 0 is +infinity, because the tidal change of the inner
    periapsis decays only as a power of P (float: slope -2 to -2.5), so for every P some orbit
    with mu small enough still hits. Needs the secular quadrupole change of e over a
    parabolic flyby (textbook, not read) and a lower bound for it at a nonzero phase."""
    return sorry("lower bound for the secular eccentricity change over a slow plunge, power law in P")


@theorem
def pmin_converges_as_S_grows():
    """NOT shown. P0(S, mu) has a limit as S -> infinity (float: P0 about 11.9, 12.1, 12.3
    at S = 200, 400, 800 for the witness; increments shrink)."""
    return sorry("fall tracks the Kepler fall with error vanishing in S, uniformly in phase")
