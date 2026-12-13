"""H4 K1: corrected outer arc chart and the one-shot Cartesian tube.

The hand proof is in h4-k1-data-majorant-arc-chart.md.  This program checks
only the exact scalar algebra used there.  It does not sample a continuum and
does not turn the analytic estimates into numerical experiments.

Two genuine inputs remain, and only those are named by sorry: J-arc (the exact
arc lies in the explicit set A) and J-NF (existence of the one-shot normal form
on its Cartesian tube).  The chart dictionary and elementary analysis are
proved in the markdown, not deferred to a textbook join.
"""

from fractions import Fraction as Rat

from chemlean import *

SAMPLES = [(Rat(3), Rat(1), Rat(2)), (Rat(5), Rat(2), Rat(7))]


def mass_constants(m1, m2, m3):
    """Return K and rho from exact rational masses."""
    mm = m1 + m2
    nu = m1 * m2 / (mm * mm)
    gamma = m3 / mm
    k = 1 + gamma
    return k, gamma / (k * nu)


@theorem
def the_arc_lambda_band_needs_no_new_smallness():
    """On A, Lambda_-=sqrt(K)/2 and Lambda_+=3sqrt(K)/2.

    L=s+rho h gives Lambda=p|L-s|/rho<=sqrt(K)+11p/(10rho).
    The arc already has p<=5rho sqrt(K)/11, hence the upper end 3sqrt(K)/2.
    The squared ratio is (9K/4)/(K/4)=9, independent of K and d.
    """
    ok = 11 * Rat(5, 11) / 10 == Rat(1, 2)
    ok = ok and 1 + Rat(1, 2) == Rat(3, 2)
    ok = ok and Rat(9, 4) / Rat(1, 4) == 9
    return ok


@theorem
def the_outer_eccentricity_gap_has_constant_one_eighth():
    """1-e>=c1*d with c1=1/(8rho K), using 1+e<=2 and tau>=d/2."""
    ok = Rat(1, 2) * Rat(1, 4) == Rat(1, 8)
    # e^2>=1/2 follows from 1-e^2<=(117/4)d/(rho K)<=1/2.
    ok = ok and Rat(117, 4) * Rat(1, 72) == Rat(117, 288)
    ok = ok and Rat(117, 288) <= Rat(1, 2)
    return ok


@theorem
def the_forward_constants_are_collected():
    """The forward coefficient simplifications of section 3.

    C_A=(252/5)(3/2)+12(9/4)=513/5.  C_m=5C_h/Lambda_-=42sqrt(rho).
    The binding smallness Lambda_-/(12C_h) is 5/(504sqrt(rho K)).
    """
    assert Rat(252, 5) * Rat(3, 2) + 12 * Rat(9, 4) == Rat(513, 5)
    assert 5 * Rat(21, 5) * 2 == 42
    assert Rat(1, 2) / (12 * Rat(21, 5)) == Rat(5, 504)
    # C_sin combines 24sqrt2*C_e with 2803/20; C_z adds 26sqrt2*C_e.
    assert 1 + 2 * Rat(513, 5) + Rat(2803, 20) == Rat(6927, 20)
    assert 2 * Rat(6927, 20) == Rat(6927, 10)
    # The d-free inverse position factor 4/3.
    assert 1 / (1 - Rat(1, 4)) == Rat(4, 3)
    # The velocity denominator 11/12 is positive.
    assert 1 - Rat(1, 12) == Rat(11, 12)
    ok = True
    for m1, m2, m3 in SAMPLES:
        k, rho = mass_constants(m1, m2, m3)
        c_tau = 29 * rho * k
        c_h2 = Rat(21, 5) ** 2 * rho * k * k
        c1 = 1 / (8 * rho * k)
        c_ehat_threshold_sq = Rat(5, 504) ** 2 / (rho * k)
        ok = ok and c_tau > 0 and c_h2 > 0 and c1 > 0
        ok = ok and c_ehat_threshold_sq > 0
    return ok


@theorem
def the_inverse_weight_identities_hold_symbolically():
    """The exact identities behind the inverse angle and velocity bounds.

    In the first identity x=cos(nu0), E=e0:
      (1+Ex)^2-(1-E^2)(1-x^2)=(E+x)^2.
    In the second, S0^2=(E+x)^2+(1-x^2)=(1-E)^2+2E(1+x).
    Finally the coefficient cross term 2A+B at A=sin,B=E+cos equals
    (E+cos+sin)^2-(E+cos)^2-sin^2.
    """
    for e in (Rat(1, 2), Rat(7, 10), Rat(9, 10)):
        for x in (Rat(-1), Rat(-1, 3), Rat(0), Rat(2, 5), Rat(1)):
            lhs = (1 + e * x) ** 2 - (1 - e * e) * (1 - x * x)
            ok1 = lhs == (e + x) ** 2
            speed = (e + x) ** 2 + (1 - x * x)
            ok2 = speed == (1 - e) ** 2 + 2 * e * (1 + x)
            if not (ok1 and ok2):
                return False
    for a, b in ((Rat(3), Rat(4)), (Rat(-5), Rat(2)), (Rat(1), Rat(-7))):
        if 2 * a * b != (b + a) ** 2 - b * b - a * a:
            return False
    return True


@theorem
def the_forward_and_inverse_thresholds_are_mass_only():
    """All displayed thresholds are positive expressions of K,rho only."""
    for m1, m2, m3 in SAMPLES:
        k, rho = mass_constants(m1, m2, m3)
        lam_minus = k / 4  # squared
        lam_plus = 9 * k / 4  # squared
        c_tau = 29 * rho * k
        # D_e = d_e_rational_part + 54 sqrt(K)/(rho K^2), and both parts
        # are positive; no floating square root is needed for this check.
        d_e_rational_part = 2 * (lam_plus + 9) / (rho * k * k)
        d_e_root_coefficient = 36 * Rat(3, 2)
        c_w_lower = 4
        sigma_i_sq = min(Rat(1, 10000), lam_minus / 144, 1 / (16 * c_w_lower * c_w_lower))
        sigma_f_sq = min(
            Rat(1, 100),
            1 / (c_tau * c_tau),
            Rat(5, 504) ** 2 / (rho * k),
            Rat(5, 8208) ** 2 / (rho * k) ** 2,
        )
        if not (d_e_rational_part > 0 and d_e_root_coefficient == 54):
            return False
        if not (sigma_i_sq > 0 and sigma_f_sq > 0):
            return False
    return True


@theorem
def the_correct_embedding_direction():
    """The inclusion is Psi(T_s) into the Cartesian tube, not T_s itself.

    c_m>=sqrt(2K) converts |v|<=sqrt(2K)|y|^-1/2.  With s_NF<=tau0/(2C_*),
    C_*s_NF<=tau0/2.  The scalar arithmetic checked here is 1/2<1 and 2K/K=2.
    """
    ok = Rat(1, 2) < 1
    for m1, m2, m3 in SAMPLES:
        k, _ = mass_constants(m1, m2, m3)
        ok = ok and 2 * k / k == 2
    return ok


@theorem
def the_complex_angle_has_unit_square():
    """Polynomial form of cos(nu)^2+sin(nu)^2=1, checked on exact vectors.

    With r=|Y|, Q=Y.V and Lambda=|Y x V|, the left side is
    (Lambda^2/(Kr)-1)^2+(Lambda Q/(Kr))^2.  The samples test the displayed
    rational algebra; the markdown proves the identity for every case from
    r^2 V.V=Lambda^2+Q^2.
    """
    for k, rho, r, v1, v2 in (
        (Rat(2), Rat(3), Rat(1), Rat(1), Rat(2)),
        (Rat(3), Rat(2), Rat(2), Rat(-1), Rat(3)),
        (Rat(5), Rat(7), Rat(4), Rat(2), Rat(-1)),
    ):
        vv = v1 * v1 + v2 * v2
        q = r * v1
        lam2 = r * r * v2 * v2
        tau = rho * (k / r - vv / 2)
        e2 = 1 - 2 * tau * lam2 / (rho * k * k)
        lhs = (lam2 / (k * r) - 1) ** 2 + lam2 * q * q / (k * k * r * r)
        if lhs != e2:
            return False
    return True


@theorem
def the_two_remaining_inputs():
    """Only the dynamical arc inclusion and the separate normal-form theorem remain."""
    return sorry(
        "J-arc: the exact arc lies in the explicit set A of section 1 (h41 section 3, read)"
    ) and sorry(
        "J-NF: the one-shot normal form exists on T_tau0(c) (sibling majorant-data leaf, read)"
    )


# Prints exact rational mass data; no float is constructed.
@main
def show():
    for m1, m2, m3 in SAMPLES:
        k, rho = mass_constants(m1, m2, m3)
        print(
            "masses",
            m1,
            m2,
            m3,
            " K =",
            k,
            " rho =",
            rho,
            " Lambda^2 in",
            (k / 4, 9 * k / 4),
            " c1 =",
            1 / (8 * rho * k),
        )
