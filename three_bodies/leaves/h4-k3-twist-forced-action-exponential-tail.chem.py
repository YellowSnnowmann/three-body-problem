"""Scalar checks for lemma h4-k3-twist-forced-action-exponential-tail (see the .md next to it).

The lemma reproduces note 185 (6) (the "G6" join) by the two-point-action route, and shows the Gronwall
horizon is the fixed angular circuit, not the physical return time.  This file checks the scalar algebra:
the exact F=0 skew product, the Kepler action identity, Hamilton's principle first variation, the
finite-power perturbation integral, the fixed-circuit linearised flow, the nondegenerate twist, the t-drift
power count, the fixed-horizon comparison, and the width/exponential arithmetic.

Joins by reading or by hand, not checked here (named in the last theorem):
  U-A     U = p^6 xi^3 u with u smooth, C^10 bounds free of p and d, through xi = 0; a fixed complex tube
          round xi = 0.  Read: note 185 (1), note 52 s.1,3,4.
  CHART   q0 = p^2 H^2/K and the frame (f, g, m) smooth in the slow state for |c| <= 1/2; q0 = 1 + O(p).
  RATES   the h62 table (r2-g6c-h62-perturbation-rates-xi3, read): a term M xi^3 g gives per-chi rows
          M xi/(s p^3), M/(s p^2), M xi^2/(s p^2); the C^9 form is differentiated.
  KIN     h22 E1, E3 and phi' = (X A'.g - Y1 A'.f)/e^2 - Omega (exact, read).
  F-EXP   F = O(exp(-b0 u) xi^3) with C^9-bounded derivatives (u = 1/p^3).  Read: note 185 (1), section 4.
  JACOBI  Jacobi's theorem (the action and the action-angle dictionary) and Hamilton's principle of
          stationary action.  Textbook; the Kepler limit is checked below.
  DUHAMEL, FDB, IFT  textbook; the quantitative content is md sections 5 and 6.
Floats are not used.  This file checks scalar and polynomial identities and bounds only.
"""

from chemlean import *


@theorem
def the_unforced_circuit_fixes_the_action_and_advances_the_longitude():
    """F = 0: dI/dchi = -dE/dlambda = 0, so t is constant (j' = j); lambda advances by omega(j,z) and z
    by zeta(j,z).  The circuit map is exactly the skew product P0(lambda,j,z) = (lambda+omega, j, z+zeta)."""
    lam, om, j, z, ze = (unknown(v) for v in ("lam", "om", "j", "z", "ze"))
    with given(example=[lam == 0, om == 1, j == 2, z == 0, ze == 0]):
        lam1, j1, z1 = lam + om, j, z + ze
        return show(lam1 - om == lam) and show(j1 == j) and show(z1 - ze == z)


@theorem
def the_kepler_action_of_one_inner_revolution_is_two_pi_i():
    """A = 2 pi I is the exact inner Kepler action over one revolution.  E = -1/(2 I^2) gives dE/dI = I^-3,
    so dI/dE = I^3 and the period is T = 2 pi I^3 (Kepler's third law).  Exact identities, no pi needed."""
    big_i = unknown("I", above=0)
    de_di = big_i**-3
    di_de = big_i**3
    return show(de_di * big_i**3 == 1) and show(di_de * de_di == 1) and show(di_de == 1 / de_di)


@theorem
def hamiltons_principle_first_variation_is_minus_the_integral_of_F():
    """A(H0 + F) - A(H0) = -integral F dtime + O(F^2).  Finite model A(e) = A0 - e g: the e-derivative at
    zero is -g, whatever A0.  The linearised flow does not enter the leading difference."""
    a0, g, e = (unknown(v) for v in ("A0", "g", "e"))
    with given(e != 0, example=[a0 == 5, g == 2, e == 1]):
        a_e = a0 - e * g
        return show((a_e - a0) / e == -g) and show(a_e - (a0 - e * g) == 0)


@theorem
def the_perturbed_action_integral_is_a_finite_power_not_an_exponential():
    """|integral_0^T F dtime| <= T sup|F|.  T <= Ct p^-3 d^-3/2 (note 185 section 4) and supF <= Cf E with
    E = exp(-b0 u).  Since 0 < d <= 1, d^-3/2 <= d^-3: write d32 = d^(3/2) in (0,1], so 1/d32 <= 1/d32^2.
    The period is a multiplicative finite power, never an exponent."""
    ct, cf, p, big_e, d32 = (unknown(v, above=0) for v in ("Ct", "Cf", "p", "E", "d32"))
    with given(d32 <= 1, p <= 1, cf >= 1,
               example=[ct == 1, cf == 1, p == 1, big_e == 1, d32 == 1]):
        period = ct * p**-3 / d32
        period3 = ct * p**-3 / d32**2
        return show(period <= period3) and show(period3 * big_e <= ct * cf * p**-3 / d32**2 * big_e)


@theorem
def the_linearised_unforced_flow_over_a_fixed_circuit_stays_bounded():
    """Over 0 <= chi <= 2 pi + O(p^4) the F=0 field is O(p), so |D Phi_0| <= exp(2 pi p M) <= 1/(1-y) for
    y = 2 pi p M in [0, 1/2).  Checked: 1 + y <= 1/(1-y) (the first two terms of the series), and
    1/(1-y) <= 2.  The factor is O(1) free of p and d.  (exp(y) = sum y^n/n! <= sum y^n = 1/(1-y) is the
    standard bound it stands for.)"""
    y = unknown("y")
    with given(y >= 0, y <= exact("1/2"), example=[y == 0]):
        return show(1 + y <= 1 / (1 - y)) and show(1 / (1 - y) <= 2)


@theorem
def the_twist_is_bounded_below_so_the_transform_is_nondegenerate():
    """d omega_0/dj = -(3/2) K (rho/2)^(3/2) d^-3/2 j^-5/2 g(j)^-3/2 (1 + O(p^4)) on j in [1,6].  All
    factors except d^-3/2 are bounded below by positive constants on the band, so |d omega_0/dj| >= c0 d^-3/2
    with c0 > 0 free of p and d.  Write wj = -c0/d32, d32 = d^(3/2) > 0: then wj < 0, so D^2 A_0 is
    invertible and the Legendre transform is nondegenerate."""
    c0, d32 = (unknown(v, above=0) for v in ("c0", "d32"))
    with given(c0 >= 1, d32 > 0, example=[c0 == 1, d32 == 1]):
        wj = -c0 / d32
        return show(wj < 0) and show(wj * d32 == -c0)


@theorem
def the_t_drift_divides_by_the_clock_and_gives_p_to_the_minus_five():
    """dI/dtime = -d_lambda F = O(E xi^2) with E = exp(-b0 u).  dchi/dtime = s p^3 xi^2 (EXACT_CHI).  So
    dI/dchi = O(E/p^3): the xi^2 cancels.  dt = dI/p^2 = O(p^-5 E).  No 1/d survives, because the xi^2
    cancels exactly."""
    big_e, xi, s, p = (unknown(v, above=0) for v in ("E", "xi", "s", "p"))
    with given(xi > 0, s > 0, example=[big_e == 1, xi == 1, s == 1, p == 1]):
        di_dtime = big_e * xi**2
        dchi_dtime = s * p**3 * xi**2
        di_dchi = di_dtime / dchi_dtime
        dt = di_dchi / p**2
        return show(di_dchi == big_e / (s * p**3)) and show(dt == big_e / (s * p**5)) and show(p**-3 * p**-2 == p**-5)


@theorem
def the_horizon_is_the_fixed_circuit_not_the_physical_period():
    """The circuit is chi in [0, 2 pi + O(p^4)], a fixed interval; the physical period is T = O(p^-3 d^-3/2).
    The Gronwall factor is exp(O(p)) = O(1), not exp(O(T)).  Checked: p^-5 <= eps^-5 and p^-3 d^-3/2 <= eps^-3
    for 0 < p <= 1, 0 < d <= 1, eps = p d.  Write d32 = d^(3/2); since 3 <= 3/2 + 3/2, d32 >= d^3 for d <= 1."""
    p, d, d32 = (unknown(v, above=0) for v in ("p", "d", "d32"))
    with given(p <= 1, d <= 1, d32 >= d**3, example=[p == 1, d == 1, d32 == 1]):
        return show(p**-5 <= (p * d) ** -5) and show(p**-3 / d32 <= (p * d) ** -3)


@theorem
def the_width_power_is_absorbed_by_the_exponential_above_the_floor():
    """eps = p d, L = log d, u = 1/p^3, d >= exp(-a u).  Then -B L - b0 u <= -(b0 - a B) u: the power loss
    in the width is absorbed by the exponential, and the exponent stays negative once a B < b0.  For the C^8
    derivative losses take B large enough (a B < b0 keeps the sign)."""
    big_l, u, a, b, b0 = (unknown(v) for v in ("L", "u", "a", "B", "b0"))
    with given(b > 0, u > 0, big_l >= -a * u, example=[big_l == 0, u == 1, a == 1, b == 1, b0 == 2]):
        return show(-b * big_l - b0 * u <= -(b0 - a * b) * u)


@theorem
def joins_of_the_remaining_steps():
    """Steps not shown here, named so --sorries lists them.  All are reads or textbook analysis by hand."""
    return (
        sorry(
            "U-A (read): U = p^6 xi^3 u, u smooth with C^10 bounds free of p and d through xi = 0; a fixed "
            "complex tube round xi = 0.  Note 185 (1), note 52 s.1,3,4"
        )
        and sorry(
            "CHART (read): q0 = p^2 H^2/K and the frame (f, g, m) smooth in the slow state for |c| <= 1/2, "
            "q0 = 1 + O(p).  Note 185 section 3, h62 J3"
        )
        and sorry(
            "RATES (read, h62): a term M xi^3 g gives per-chi rows M xi/(s p^3), M/(s p^2), M xi^2/(s p^2); "
            "the C^9 form is differentiated (md section 1)"
        )
        and sorry("KIN (read): h22 E1 (R = Q/W), E3 (theta' = 1 - Omega), and phi' = (X A'.g - Y1 A'.f)/e^2 - Omega")
        and sorry(
            "F-EXP (read): F = O(exp(-b0 u) xi^3), u = 1/p^3, with C^9-bounded derivatives.  Note 185 (1) and "
            "section 4.  The one input that is a hand argument rather than a textbook fact"
        )
        and sorry(
            "JACOBI (textbook): the two-point action, its first variation (Hamilton's principle) and the "
            "action-angle/Legendre dictionary for a return map.  The Kepler limit is checked above"
        )
        and sorry(
            "DUHAMEL, FDB, IFT (textbook): the first-variation formula for a perturbed flow, the Faa di Bruno "
            "recursion through order eight, and the qualitative inverse/implicit function theorems.  Their "
            "quantitative content is md sections 5 and 6"
        )
    )


# Prints, on `uv run chemlean three_bodies/leaves/h4-k3-twist-forced-action-exponential-tail.chem.py`:
#
#     not finished (10 theorems; resting 1 on sorry, 7 on assumptions)
#
# and `--sorries` lists exactly U-A, CHART, RATES, KIN, F-EXP, JACOBI, DUHAMEL/FDB/IFT.
