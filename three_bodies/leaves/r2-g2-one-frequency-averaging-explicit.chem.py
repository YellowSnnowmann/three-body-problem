"""r2-g2-one-frequency-averaging-explicit: the exact parts of the one-step averaging lemma.

Checked in exact arithmetic (pi is only used through the bounds 3.1415 < pi < 3.1416):
  * The pull-back identity of one step, for one slow variable (m = 1): with the two homological
    equations Om v_mu = Pm + Om' u and Om u_mu = Py as givens, the field of the new chart is
    V_0 + (D Phi)^-1 Q, with Q the explicit list of second-order terms of the markdown (section 4).
  * The numeric constants of the markdown: 1 + 2 pi <= 8; the two brackets of kappa have
    coefficients at most 2200; 4 * 2200 <= 9000; the smallness condition 9000 m^2 L n^2 delta/tau <= 1/32
    gives every side condition used (N * varpi_0 <= 1/2, M <= omega0/8, sums of the corrections).
  * The width budget: x loses 2 d per step with d = sigma/(4n), lambda loses e per step with
    e = tau/(2n); after n steps both have lost exactly half.
  * The geometric sums: ratio at most 1/32 gives sum at most 32/31.

NOT checked here (hand joins, all listed in the markdown): the kernel K (|K g| <= pi/2,
d_mu K g = g - <g>), the Cauchy inequalities and the Taylor estimates by a disc, the weighted
Neumann series, injectivity of the chart, the composition of the n charts.
"""

from fractions import Fraction as Rat

from chemlean import *

PI_UP = Rat(31416, 10000)
PI_LO = Rat(31415, 10000)


@theorem
def the_pulled_back_field_is_v0_plus_q():
    """(D Phi) V_0 + Q = V o Phi, one slow variable. Hence W = (D Phi)^-1 V o Phi = V_0 + (D Phi)^-1 Q."""
    Om, Om1, F, F1 = unknown("Om"), unknown("Om1"), unknown("F"), unknown("F1")
    u, uy, umu = unknown("u"), unknown("uy"), unknown("umu")
    vy, vmu = unknown("vy"), unknown("vmu")
    Pm, Py, PmPhi, PyPhi = unknown("Pm"), unknown("Py"), unknown("PmPhi"), unknown("PyPhi")
    OmPhi, FPhi = unknown("OmPhi"), unknown("FPhi")
    with given(Om * vmu == Pm + Om1 * u):
        with given(Om * umu == Py):
            Tmu = OmPhi - Om - Om1 * u
            Ty = FPhi - F - F1 * u
            Qmu = Tmu + (PmPhi - Pm) - vy * F
            Qy = Ty + (PyPhi - Py) + F1 * u - uy * F
            first = (1 + vmu) * Om + vy * F + Qmu == OmPhi + PmPhi
            second = umu * Om + (1 + uy) * F + Qy == FPhi + PyPhi
            return show(first) and show(second)


@theorem
def the_numeric_constants_of_the_one_step_lemma():
    """The constants of sections 4 and 5, with pi at either end of its interval."""
    for p in (PI_LO, PI_UP):
        if not 1 + 2 * p <= 8:
            return False
        first = 64 * p**2 + 384 * p  # coefficient of m^2 L n^2 delta / tau in the first bracket
        second = 128 * p**2 + 256 * p + 16 * p  # second bracket (delta^2 <= delta)
        if not (first <= 1900 and second <= 2200):
            return False
        if not 4 * 2200 <= 9000:
            return False
        # N * varpi_0 with N <= 2m: 2 * 128 pi = 256 pi, in units of Theta_* = m^2 L n^2 delta / tau
        if not 256 * p <= 810:
            return False
        # sum of the changes of the frequency: 8.4 * kappa * delta * tau, kappa <= 2200 Theta_*
        theta_star = Rat(1, 288000)  # Theta_hat <= 1/32 and Theta_hat = 9000 Theta_*
        if not 9000 * theta_star <= Rat(1, 32):
            return False
        kappa = 2200 * theta_star
        if not Rat(84, 10) * kappa * theta_star <= Rat(1, 8):
            return False
        if not Rat(42, 10) * kappa <= 1:  # slow rate changes by at most M
            return False
        # sums of the displacements: (32/31) * 64/... pi sigma delta (x) and (32/31)*2048/32 ... (lambda)
        # sum of |u_j| <= (32/31) d q_0 = (64/31) pi sigma delta <= 6.5 sigma delta
        if not Rat(64, 31) * p <= Rat(13, 2):
            return False
        # sum of |v_j| <= (32/31) e varpi_0 = (32/31) 64 pi m L n delta <= 208 m L n delta
        if not Rat(32, 31) * 64 * p <= 208:
            return False
    return True


@theorem
def the_width_budget_is_half_for_every_n():
    """x loses 2d = sigma/(2n) per step, lambda loses e = tau/(2n) per step, for n steps."""
    for n in range(1, 2001):
        d = Rat(1, 4 * n)
        e = Rat(1, 2 * n)
        if not (2 * d * n == Rat(1, 2) and e * n == Rat(1, 2)):
            return False
        if not d <= e:  # sigma <= tau used as d <= e
            return False
    return True


@theorem
def the_geometric_sum_with_ratio_at_most_one_thirty_second():
    """sum_j r^j <= 1/(1-r) <= 32/31 for 0 <= r <= 1/32 (monotone), and r^n term is the last."""
    r = Rat(1, 32)
    return 1 / (1 - r) == Rat(32, 31)


@theorem
def the_trivial_range_is_covered_by_the_identity_chart():
    """For delta >= tau/(288000 m^2 L n^2) the bound 2M <= C_n delta^n M with C_n = 2 (288000 m^2 L n^2/tau)^n holds."""
    for n in range(1, 40):
        for m in (1, 2, 3):
            for L in (1, 2, 5):
                for tau in (Rat(1), Rat(1, 2), Rat(1, 10)):
                    d0 = tau / (288000 * m * m * L * n * n)
                    C = 2 * (1 / d0) ** n
                    if not C * d0**n >= 2:
                        return False
    return True


@theorem
def one_frequency_averaging_with_constants():
    """The exact parts hold; the analytic parts are named below."""
    return (
        the_pulled_back_field_is_v0_plus_q()
        and the_numeric_constants_of_the_one_step_lemma()
        and the_width_budget_is_half_for_every_n()
        and the_geometric_sum_with_ratio_at_most_one_thirty_second()
        and the_trivial_range_is_covered_by_the_identity_chart()
        and sorry(
            "kernel: K g(mu) = (1/2pi) int_0^{2pi} (s-pi) g(mu+s) ds satisfies d_mu K g = g - <g>, <K g> = 0, "
            "|K g| <= (pi/2) sup|g| on a strip (integration by parts; real shifts keep the strip)"
        )
        and sorry(
            "Cauchy inequalities in the weighted polydisc (x radius d, lambda radius e), the weighted operator "
            "norm bound ||D phi||_w <= N max(u~, v~), the Neumann series ||(D Phi)^-1||_w <= 2, and the disc "
            "estimates |g(1)-g(0)| <= 2 theta sup|g|, |g(1)-g(0)-g'(0)| <= 2 theta^2 sup|g| for theta <= 1/2"
        )
        and sorry(
            "injectivity of Phi = id + phi on the margin domain (Lipschitz 1/2 along short segments), holomorphy "
            "of the pullback, and composition Phi_n = Phi_1 o ... o Phi_n with the domain chain U_j"
        )
    )


@main
def show_the_theorem():
    print("one-step ratio Theta = 9000 m^2 L n^2 delta / tau; R_n^x <= 2 M Theta^n, R_n^lambda <= 4 (tau/sigma) M Theta^n")
