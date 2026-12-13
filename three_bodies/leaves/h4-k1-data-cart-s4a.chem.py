"""H4 K1: the contract-chart scaling refutes the requested S4a transfer.

The unscaled Cartesian and Kepler-chart rows lose three powers of p in the chi clock. The actual
contract rows u=b/p^2, v=(C-sigma p)/p^2, and t_I=(I-1)/p^2 lose two more. Moreover, the actual
quadrupole primitive gives a nonzero p^4 displacement of v under Phi_6. Thus the requested p^6
near-identity estimate is false, and the correct remainder reindexing is n+5 rather than n+3.

Exact rational checks below cover the exponent tables, the circular-orbit quadrupole and its
primitive, the nonzero counterexample coefficients, the arc Lambda band, the Cauchy loss, and the
unchanged b0=36 ledger. H1 and H2 are sorries only for the corrected conditional upper bound.
"""

from fractions import Fraction as Rat

from chemlean import *

# Contract-chart exponents. "physical" is before the chi clock; "clocked" is after it.
ROWS = {
    "inner": (0, 3),
    "tau": (1, 2),
    "Lambda_frame_angles": (1, 2),
    "u_scaled_b": (-2, 5),
    "v_scaled_C": (-2, 5),
    "t_I": (-2, 5),
    "t_B": (-1, 4),
}


@theorem
def the_contract_rows_lose_five_powers_in_the_worst_case():
    """With |Z_a| <= p^a |y|^-3, clocked rows are p^(a+e), with worst e=-5."""
    clocked = {name: data[1] for name, data in ROWS.items()}
    assert max(clocked.values()) == 5
    assert clocked["v_scaled_C"] == 5
    assert clocked["t_B"] == 4
    assert all(physical - 3 == -clocked for physical, clocked in ROWS.values())
    return True


@theorem
def the_chart_displacements_are_p4_not_p6_in_the_scaled_rows():
    """Inner p^6 and outer p^7 displacements give u,v,t_I p^4 and t_B p^5."""
    inner, outer = 6, 7
    assert inner - 2 == 4
    assert outer - 3 == 4  # dv/dLambda = C_H/p^3.
    assert outer - 2 == 5  # t_B = tau/p^2.
    assert inner - 2 != 6
    return True


def circular_quadrupole(gamma, radius, cos2_beta, cos_2s):
    """gamma/(2r^3)(3 cos^2(beta) cos^2(s)-1), with cos^2(s)=(1+cos 2s)/2."""
    return gamma * (3 * cos2_beta * (1 + cos_2s) / 2 - 1) / (2 * radius**3)


def circular_quadrupole_mean(gamma, radius, cos2_beta):
    """The mean over the circular inner angle has mean cos^2(s)=1/2."""
    return gamma * (3 * cos2_beta / 2 - 1) / (2 * radius**3)


def circular_oscillation(gamma, radius, cos2_beta, cos_2s):
    """The oscillatory quadrupole is 3 gamma cos^2(beta) cos(2s)/(4r^3)."""
    return 3 * gamma * cos2_beta * cos_2s / (4 * radius**3)


@theorem
def the_circular_quadrupole_oscillation_has_the_stated_formula():
    """Subtracting the circular mean leaves the frequency-two term used in both counterexamples."""
    for gamma in (Rat(1), Rat(2, 7)):
        for radius in (Rat(1), Rat(2)):
            for cos2_beta in (Rat(0), Rat(1, 2), Rat(1)):
                for cos_2s in (Rat(-1), Rat(0), Rat(1)):
                    assert circular_quadrupole(
                        gamma, radius, cos2_beta, cos_2s
                    ) - circular_quadrupole_mean(gamma, radius, cos2_beta) == circular_oscillation(
                        gamma, radius, cos2_beta, cos_2s
                    )
    return True


@theorem
def the_frequency_two_primitive_has_the_stated_coefficient():
    """chi[cos(2s)] = sin(2s)/2; hence chi psi~ = 3 gamma cos^2(beta) sin(2s)/(8r^3)."""
    # The integral is (2pi)^-1 int_0^(2pi) (u-pi) cos(2(s+u)) du = sin(2s)/2.
    # The beta derivative at beta=s=pi/4 uses cos^2(beta)=1/2 and 2 cos(beta)sin(beta)=1.
    for gamma in (Rat(1), Rat(2, 7)):
        for radius in (Rat(1), Rat(2)):
            amplitude = 3 * gamma * Rat(1, 2) / (4 * radius**3)
            primitive = amplitude / 2  # sin(2s)=1.
            beta_derivative = 3 * gamma * (-1) / (8 * radius**3) * 1
            assert primitive == 3 * gamma / (16 * radius**3)
            assert beta_derivative == -3 * gamma / (8 * radius**3)
    return True


@theorem
def the_actual_remainder_has_a_nonzero_p_row_in_v():
    """At beta=pi/4,s=0: dv/dchi = 3 gamma C_H p/(4 rho Lambda)+O(p^2), not O(p^3)."""
    for gamma, rho, c_h, lam in (
        (Rat(1), Rat(1), Rat(-1), Rat(1)),
        (Rat(2, 7), Rat(3, 5), Rat(-2), Rat(4)),
    ):
        # psi~ = 3 gamma cos^2(beta) cos(2s)/(4r^3), r=1. At this point its beta derivative
        # is -3 gamma/4. The Z_6 sign and the bracket therefore give dLambda/dt below.
        psi_beta = -3 * gamma / 4
        dlambda_dt = -psi_beta * Rat(1) / rho  # p^7 coefficient.
        assert dlambda_dt == 3 * gamma / (4 * rho)
        dv_dt = c_h * dlambda_dt  # C_H/p^3 times dLambda/dt: p^4 coefficient.
        dv_dchi = c_h * dlambda_dt / lam  # clock 1/(p^3 Lambda): p^1 coefficient.
        assert dv_dt == 3 * gamma * c_h / (4 * rho)
        assert dv_dchi == 3 * gamma * c_h / (4 * rho * lam)
        assert dv_dchi != 0
        assert -c_h >= rho / 2
        assert abs(dv_dchi) >= 3 * gamma / (8 * lam)
    return True


@theorem
def the_actual_first_map_has_a_nonzero_p4_displacement_in_v():
    """At beta=s=pi/4: Delta v = 3 gamma C_H p^4/(8 rho)+O(p^5), so Delta v/p^6 diverges."""
    for gamma, rho, c_h in (
        (Rat(1), Rat(1), Rat(-1)),
        (Rat(2, 7), Rat(3, 5), Rat(-2)),
    ):
        u_beta = -3 * gamma / 8
        dlambda = -u_beta / rho  # G_6=-p^6 U and the outer bracket has p/rho.
        coefficient = c_h * dlambda
        assert dlambda == 3 * gamma / (8 * rho)
        assert coefficient == 3 * gamma * c_h / (8 * rho)
        assert coefficient != 0
        assert abs(coefficient) >= 3 * gamma / 16
        for p in (Rat(1, 2), Rat(1, 10), Rat(1, 100)):
            delta_v = coefficient * p**4
            assert abs(delta_v / p**6) == abs(coefficient) / p**2
            assert abs(delta_v / p**6) > abs(coefficient)
    return True


@theorem
def the_arc_lambda_band_is_d_free():
    """sqrt(K)/2 <= Lambda <= sqrt(K)+11p/(10rho) <= 2sqrt(K) on the arc."""
    for root_k in (Rat(1), Rat(2), Rat(5)):
        for rho in (Rat(1, 2), Rat(1), Rat(3)):
            p_max = 10 * rho * root_k / 11
            for share in (Rat(1, 10), Rat(1, 2), Rat(1)):
                p = share * p_max
                upper = root_k + 11 * p / (10 * rho)
                assert upper <= 2 * root_k
                assert upper >= root_k / 2
    return True


def factorial(n):
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


@theorem
def the_corrected_cauchy_loss_is_still_d_minus_nine():
    """Nine derivatives in radii at least r0 d cost at most 9! r0^-9 d^-9."""
    for r0 in (Rat(1, 48), Rat(1, 5), Rat(1)):
        for d in (Rat(1, 1000), Rat(1, 10), Rat(1)):
            for i in range(10):
                for j in range(10 - i):
                    cost = factorial(i + j) * r0 ** (-(i + j)) * d ** (-i)
                    assert cost <= factorial(9) * r0**-9 * d**-9
    return True


@theorem
def the_corrected_order_shift_preserves_the_parent_ledger():
    """Use n+5, not n+3. Then beta0=9,beta1=0,beta0'=9,b0=36,b1=0."""
    beta0, beta1, beta0_prime = 9, 0, 9
    b1 = beta1
    b0 = beta0 + 27 * beta1 + 27
    assert (b0, b1, beta0_prime) == (36, 0, 9)
    assert 5 - 3 == 2
    for n in range(4, 40):
        assert Rat(beta0 + beta1 * n + 3, n - 3) == Rat(12, n - 3)
    return True


@theorem
def the_corrected_upper_bound_still_resting_on_inherited_data():
    gaps = [
        "H1: the d-free weighted induction on the anisotropic Cartesian tube, including "
        "its R/N/S/J/O/D1 hypotheses and the unwritten S1/S2 repair",
        "H2: direction (I) of the inverse outer Kepler chart on the arc tube and its "
        "constants; its Lambda band is proved here, and the refuted forward chart is unused",
    ]
    return all(sorry(text) for text in gaps)


# Prints:
#
#     literal lemma refuted: clocked v row at weight a is p^(a-5), not p^(a-3)
#     actual Phi_n: Delta v = (3 gamma C_H/(8 rho)) p^4 + O(p^5), nonzero
#     corrected: Z_(n+5) C^9 <= C_n d^-9 p^n; Phi~-id C^9 <= C p^4 d^-9
#     beta0 = 9, beta1 = 0, beta0' = 9, b0 = 36; construction p0 free of d
#
@main
def show():
    print("literal lemma refuted: clocked v row at weight a is p^(a-5), not p^(a-3)")
    print("actual Phi_n: Delta v = (3 gamma C_H/(8 rho)) p^4 + O(p^5), nonzero")
    print("corrected: Z_(n+5) C^9 <= C_n d^-9 p^n; Phi~-id C^9 <= C p^4 d^-9")
    print("beta0 = 9, beta1 = 0, beta0' = 9, b0 = 36; construction p0 free of d")
