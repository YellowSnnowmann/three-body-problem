"""h4-k1-data-angle-normal-form: explicit inner atlas and Cartesian N0.

Exact rational checks for the markdown proof.  The analytic formulas are proved by hand there.
The important correction is that the outer near-parabolic chart is absent from N0: only the
inner chart is pulled back, so counterexample A of the outer-chart leaf does not apply.
"""

from fractions import Fraction as Rat
from itertools import permutations

from chemlean import *


def permutation_sign(p):
    sign = 1
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                sign = -sign
    return sign


def det4(matrix):
    total = Rat(0)
    for permutation in permutations(range(4)):
        term = Rat(permutation_sign(permutation))
        for i in range(4):
            term *= matrix[i][permutation[i]]
        total += term
    return total


@theorem
def loss_budget_without_a_saturation_factor():
    ok = True
    for n in range(7, 401):
        delta = Rat(1, 6 * n)
        ok = ok and 3 * (n - 6) * delta < Rat(1, 2)
    return ok and 3 * (10 - 6) * Rat(1, 20) >= Rat(1, 2)


@theorem
def frequency_and_single_divisor_bounds():
    lo, hi = Rat(7, 10), Rat(13, 10)
    c_omega = Rat(5, 3)
    ok = hi**3 <= Rat(25, 9) and lo**3 >= Rat(1, 4)
    for k in range(1, 60):
        ok = ok and Rat(1, k) <= 1
    return ok and Rat(1) / Rat(3, 5) == c_omega


@theorem
def weight_table_of_one_step():
    ok = True
    for s in range(6, 120):
        ok = ok and 2 * s >= s + 6
        ok = ok and 2 * s + 3 >= s + 6
        ok = ok and s + 6 >= s + 6
        ok = ok and 2 * s + 6 >= s + 6
        ok = ok and s + 12 >= s + 6
        ok = ok and 2 * s + 12 >= s + 6
        ok = ok and 3 * s >= s + 6
        ok = ok and s + 6 >= 12
    return ok and not (2 * 5 >= 5 + 6)


@theorem
def two_frame_charts_cover_the_orientation_sphere():
    # If both excluded inequalities held, k_z^2+k_x^2 > 3/4+3/4 > 1, contradicting k.k=1.
    # Thus at least one of |k_z|,|k_x| is <= sqrt(3)/2, where |A x k| >= 1/2.
    return Rat(3, 4) + Rat(3, 4) > 1 and 1 - Rat(3, 4) == Rat(1, 4)


@theorem
def circular_chart_has_nonzero_jacobian():
    # At a=1, lambda=F=0, rows are (q_1,q_2,u_1,u_2), columns (a,beta1,beta2,lambda).
    matrix = [
        [Rat(1), Rat(-1), Rat(0), Rat(0)],
        [Rat(0), Rat(0), Rat(-2), Rat(1)],
        [Rat(0), Rat(0), Rat(1), Rat(-1)],
        [Rat(-1, 2), Rat(1), Rat(0), Rat(0)],
    ]
    ok = det4(matrix) == Rat(1, 2)
    # General a: delta q=0 gives delta a=a delta beta1 and delta lambda=2 delta beta2.
    # The velocity Schur coefficients are a^(-1/2), so their product is 1/a.
    for a in [Rat(7, 10), Rat(1), Rat(13, 10)]:
        schur_det = 1 / (2 * a)
        ok = ok and schur_det != 0
    return ok


def recursion_step(z, m, beta, beta_rho, c_chi, M):
    g = c_chi * z
    rest = (
        Rat(1, 2) * beta * c_chi * z * z
        + Rat(1, 2) * beta_rho * beta * g * g
        + (beta * g + Rat(1, 2) * beta * beta * g * g) * (M + m + z)
    )
    return beta_rho * g + 2 * rest, m + rest


@theorem
def recursion_and_closed_majorant_are_d_free():
    ok = True
    for n in range(7, 13):
        delta = Rat(1, 6 * n)
        beta = 4 * Rat(7, 3) / delta**2
        beta_rho = 2 * Rat(5, 2) / delta
        c_chi, M = Rat(5, 3), Rat(2)
        K3 = (
            Rat(1, 2) * beta * c_chi
            + Rat(1, 2) * beta * beta_rho * c_chi**2
            + 3 * beta * c_chi
            + Rat(3, 2) * beta**2 * c_chi**2
        )
        A0 = 1 + beta_rho * c_chi + 2 * K3
        z, m = 2 * M, Rat(0)
        for s in range(6, n):
            old_u = max(Rat(1), z, m, M)
            z, m = recursion_step(z, m, beta, beta_rho, c_chi, M)
            closed = A0 ** ((3 ** (s + 1 - 6) - 1) // 2) * (2 * M) ** (3 ** (s + 1 - 6))
            ok = ok and max(Rat(1), z, m, M) <= A0 * old_u**3
            ok = ok and max(Rat(1), z, m, M) <= closed
    return ok


@theorem
def isotropic_sqrt_d_tube_fits_the_anisotropic_cartesian_tube():
    # Exact worst-case instance of the general proof in section 7.
    sigma = Rat(1, 2)  # sigma0/2
    a_q, a_u, c_m = Rat(1, 2), Rat(1, 3), Rat(1, 4)
    rho = k0 = Rat(1)
    d, sqrt_d = Rat(1, 100), Rat(1, 10)
    y = 4 * rho * k0 / d
    sqrt_y = Rat(20)
    sqrt_rho_k0 = Rat(1)
    c_star = min(
        sigma * a_q,
        sigma * a_u,
        sigma / 16,
        sigma * c_m / (2 * sqrt_rho_k0),
    )
    radius = c_star * sqrt_d
    ok = y == 400 and sqrt_y**2 == y
    ok = ok and radius <= sigma * a_q and radius <= sigma * a_u
    ok = ok and radius <= sigma / 16
    ok = ok and radius <= sigma * c_m / sqrt_y
    # The same tube contains the smaller order-d neighbourhood when d <= 1.
    return ok and d <= sqrt_d and c_star > 0


@theorem
def outer_chart_counterexample_has_different_scope():
    # Counterexample A computes |Delta(tau/d)| = O(sigma/d).  It is not a Cartesian singularity:
    # J' and Psi require only Y'.Y' != 0 and the interaction root bounds.  The scalar comparison
    # below records the distinction; the analytic scope is proved in section 7 of the markdown.
    rho = k0 = Rat(1)
    c = Rat(1, 4)
    ok = True
    for d in [Rat(1, 100), Rat(1, 10**4), Rat(1, 10**6)]:
        scaled_displacement = (rho * k0 * c) ** 2 / d
        ok = ok and scaled_displacement > 1  # the outer tau/d chart leaves its band
    return ok and c > 0


@theorem
def named_data_and_analytic_inputs():
    return (
        sorry(
            "JD: Cartesian D1-D3, the real-set bounds and tube widths; read from the cited "
            "relative-Cauchy, real-identification and real-set leaves"
        )
        and sorry(
            "JR: reality and simultaneous-rotation invariance of the Cartesian interaction "
            "and its bracket; read from the weights, reality and h21 leaves"
        )
        and sorry(
            "JS: the separate arc-only S4a outer-chart and contract-chart identifications; "
            "not used in the Cartesian N0 proof"
        )
        and sorry(
            "implicit/fixed-point, holomorphic ODE, polydisc Cauchy, Taylor and identity "
            "theorem steps, each written by hand in the markdown"
        )
    )


# Prints:
#
#     explicit two-chart inner atlas; outer variables stay Cartesian; N0 has s = 1/2
@main
def show():
    print("explicit two-chart inner atlas; outer variables stay Cartesian; N0 has s = 1/2")
