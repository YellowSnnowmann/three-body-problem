"""R3 K1: the outer relative chart of the nearly parabolic outer Kepler orbit (task: r3-k1-data-outer-relative-chart).

The claim as given (fixed relative width sigma, chart tube of width sigma' with tau-hat = tau/d and a d-free
outer angle, d-free Jacobians in relative norms) is FALSE. This program checks, in exact rationals, the
facts the .md uses. Nothing is a float.

Notation (rho, k0 > 0 mass constants; k0 is the K of the outer force, not the real set): tau = rho (k0/|Y| - |V|^2/2),
Lambda = |Y x V|, p = Lambda^2/k0, e^2 = 1 - 2 tau Lambda^2/(rho k0^2), and the explicit inverse
    Y = r (cos th, sin th, 0),   r = p/(1 + e cos th),   V = (k0/Lambda) (-sin th, e + cos th, 0)
in the orbit frame (e-hat, n-hat, m-hat) = standard basis.

Checked:
  1. the explicit inverse is a right inverse of the chart: Y x V = Lambda m, ecc vector = e e-hat, energy = tau.
  2. orbit identities used for the weights: (1+ec)^2 - (1-c^2)(1-e^2) = (e+c)^2 and
     |V|^2 (Lambda/k0)^2 = (e+c)^2 + s^2 = (1-e)^2 + 2e(1+c)  (so |V| >= (k0/Lambda)(1-e)).
  3. Counterexample A (tau-hat): a real centre with |y| = Lambda0^2/k0 in K; Y' = y(1+z) moves tau by
     -rho k0 z/(1+z); at sigma = 1/24 and d <= rho k0/48 the tube contains real points with tau < 0.
  4. Counterexample B (Lambda, m, c): a real far centre whose relative tube of width sigma contains the real
     radial point Y x V = 0 once d <= sigma^2 rho k0^2/(2 Lambda0^2).
  5. Counterexample C (outer angle): at apoapsis |d V/d th| / |V| = 1/(1-e) >= rho k0^2/(2 tau Lambda^2).
  6. Forward constants: 2 sigma + sigma^2 <= 21/100, (79/100)^3 >= (7/10)^2, 58 >= 16 (3/2 + 21/10),
     |y||v| <= sqrt(8 rho) k0 / sqrt(d) as 2 k0 |y| <= 8 rho k0^2/d.

Named by sorry: the match of this chart with the Hamiltonian chart of h21/h41 (not re-read); the Lambda band
of the family; the inner part of the chart (a, b) and c = k.m beyond what is stated; the explicit values of
the constants C in the inverse direction (the inequalities are shown in the .md, not collected here).
"""

from fractions import Fraction as Rat

from chemlean import *

RHOS = (Rat(1, 2), Rat(1), Rat(3))
K0S = (Rat(1, 4), Rat(1), Rat(5, 2))
# rational points (c, s) on the unit circle
CIRCLE = ((Rat(3, 5), Rat(4, 5)), (Rat(-3, 5), Rat(4, 5)), (Rat(-5, 13), Rat(12, 13)), (Rat(-1), Rat(0)), (Rat(1), Rat(0)))
ES = (Rat(1, 2), Rat(3, 5), Rat(9, 10), Rat(99, 100), Rat(999, 1000))
LAMS = (Rat(1, 2), Rat(1), Rat(2))


@theorem
def the_explicit_inverse_is_a_right_inverse_of_the_chart():
    ok = True
    for rho in RHOS:
        for k0 in K0S:
            for lam in LAMS:
                p = lam * lam / k0
                for e in ES:
                    for c, s in CIRCLE:
                        r = p / (1 + e * c)
                        y1, y2 = r * c, r * s
                        v1, v2 = (k0 / lam) * (-s), (k0 / lam) * (e + c)
                        # Y x V has only a z component
                        ok = ok and y1 * v2 - y2 * v1 == lam
                        # V x (Y x V) / k0 - Y/|Y| = (e, 0): V x (0,0,L) = (v2 L, -v1 L, 0)
                        ex = v2 * lam / k0 - c
                        ey = -v1 * lam / k0 - s
                        ok = ok and ex == e and ey == 0
                        # energy: k0/|Y| - |V|^2/2 = tau/rho with tau = rho k0^2 (1-e^2)/(2 lam^2)
                        tau = rho * k0 * k0 * (1 - e * e) / (2 * lam * lam)
                        ok = ok and k0 / r - (v1 * v1 + v2 * v2) / 2 == tau / rho
                        # |Y|^2 = r^2
                        ok = ok and y1 * y1 + y2 * y2 == r * r
    return ok


@theorem
def the_orbit_weights_are_exact_identities():
    ok = True
    for e in ES:
        for c, s in CIRCLE:
            ok = ok and (1 + e * c) ** 2 - (1 - c * c) * (1 - e * e) == (e + c) ** 2
            ok = ok and (e + c) ** 2 + s * s == (1 - e) ** 2 + 2 * e * (1 + c)
            ok = ok and (e + c) ** 2 + s * s >= (1 - e) ** 2
            # 1 + e cos th >= 1 - e
            ok = ok and 1 + e * c >= 1 - e
    return ok


@theorem
def counterexample_a_tau_hat_has_jacobian_one_over_d_at_periapsis_scale_points():
    """Real centre |y| = Lambda0^2/k0 >= 1/16 with tau0 = d. Y' = y (1+z), V' = v. tau(z) = d + rho k0 (1/(1+z) - 1)."""
    ok = True
    for rho in RHOS:
        for k0 in K0S:
            for lam0 in (Rat(1, 2), Rat(1), Rat(3, 2)):
                y = lam0 * lam0 / k0
                if y < Rat(1, 16):
                    continue
                v2 = lam0 / y  # = k0 / lam0
                for d in (Rat(1, 1000), Rat(1, 200), Rat(1, 50)):
                    v_sq = 2 * (k0 - d / rho)
                    if v_sq < v2 * v2:
                        continue  # no real velocity with this Lambda0 at this d
                    # the real centre exists: v1^2 = v_sq - v2^2 >= 0, Lambda = y v2 = lam0, tau = rho (k0/y - v_sq/2)... check with |y| = y
                    # tau(0) must equal d only if k0/y - v_sq/2 = d/rho: that is the DEFINITION of v_sq at |y| = 1.
                    # So test the derivative form at the general |y|: d tau/dz at z = 0 equals -rho k0 / y (exact, rational function).
                    def tau_of(z, y=y, v_sq=v_sq, rho=rho, k0=k0):
                        return rho * (k0 / (y * (1 + z)) - v_sq / 2)

                    t0 = tau_of(Rat(0))
                    # difference quotient is exactly -rho k0/(y (1+h))
                    for h in (Rat(1, 7), Rat(1, 24), Rat(1, 1000)):
                        ok = ok and (tau_of(h) - t0) / h == -rho * k0 / (y * (1 + h))
                    # relative-norm Jacobian of tau-hat = tau/d at z = 0: rho k0 / (y d) >= rho k0 / (y * d), unbounded as d -> 0
                    ok = ok and rho * k0 / (y * d) * d == rho * k0 / y
                    # at sigma = 1/24, d <= rho k0 / 48, the tube reaches tau < 0 when |y| = Lambda0^2/k0 and tau0 = d
                    if d <= rho * k0 / 48 and y == 1:
                        tau0 = d
                        zz = Rat(1, 24)
                        ok = ok and tau0 - rho * k0 * zz / (1 + zz) < 0
    return ok


@theorem
def counterexample_a_negative_tau_inside_the_data_tube():
    """tau(z) = d - rho k0 z/(1+z) < 0 at z = 1/24 iff d < rho k0/25. Holds for all d <= rho k0/48."""
    ok = True
    for rho in RHOS:
        for k0 in K0S:
            zz = Rat(1, 24)
            for d in (rho * k0 / 48, rho * k0 / 1000, rho * k0 / 100000):
                # the real centre exists: |y| = 1, Lambda0^2 = k0, |v|^2 = 2 (k0 - d/rho) >= k0 (radial part >= 0), tau0 = d exactly
                v_sq = 2 * (k0 - d / rho)
                ok = ok and v_sq >= k0 and rho * (k0 - v_sq / 2) == d
                ok = ok and d - rho * k0 * zz / (1 + zz) < 0 and rho * k0 * zz / (1 + zz) == rho * k0 / 25
    return ok


@theorem
def counterexample_b_the_relative_tube_contains_a_real_radial_point():
    """Far real centre: R = rho k0/(2d), |v|^2 = 2d/rho, so tau = d. v2 = Lambda0/R. Setting V' = (v1, 0, 0) gives
    Y' x V' = 0 with |V' - v| = v2, and v2^2/|v|^2 = 2 d Lambda0^2/(rho k0^2)."""
    ok = True
    for rho in RHOS:
        for k0 in K0S:
            for lam0 in LAMS:
                for sigma in (Rat(1, 24), Rat(1, 100)):
                    d = sigma * sigma * rho * k0 * k0 / (2 * lam0 * lam0)  # the threshold value
                    for dd in (d, d / 4, d / 100):
                        R = rho * k0 / (2 * dd)
                        v_sq = 2 * dd / rho
                        v2 = lam0 / R
                        v1_sq = v_sq - v2 * v2
                        ok = ok and R >= Rat(1, 16) and R <= 4 * rho * k0 / dd
                        ok = ok and k0 / R - v_sq / 2 == dd / rho  # tau = dd exactly
                        ok = ok and v1_sq > 0  # the centre velocity is real
                        ok = ok and v2 * v2 / v_sq == 2 * dd * lam0 * lam0 / (rho * k0 * k0)
                        ok = ok and v2 * v2 <= sigma * sigma * v_sq  # radial point is inside the relative tube
    return ok


@theorem
def counterexample_c_the_velocity_changes_by_a_unit_for_a_d_small_angle_step_at_apoapsis():
    """At th = pi: V = (k0/Lambda) (0, e-1), dV/dth = (k0/Lambda)(1, 0). Ratio = 1/(1-e) >= 1/(1-e^2) = rho k0^2/(2 tau Lambda^2)."""
    ok = True
    for rho in RHOS:
        for k0 in K0S:
            for lam in LAMS:
                for e in ES:
                    tau = rho * k0 * k0 * (1 - e * e) / (2 * lam * lam)
                    v_norm = (k0 / lam) * (1 - e)
                    dv_norm = k0 / lam
                    ratio = dv_norm / v_norm
                    ok = ok and ratio == 1 / (1 - e) and ratio >= 1 / (1 - e * e) == rho * k0 * k0 / (2 * tau * lam * lam)
                    # apoapsis radius p/(1-e) <= rho k0 / tau: so the point lies in the band |Y'| <= 4 rho k0/d when tau >= d/4
                    r_apo = lam * lam / (k0 * (1 - e))
                    ok = ok and r_apo <= rho * k0 / tau
    return ok


@theorem
def the_forward_constants():
    ok = True
    # |eta| <= 2 sigma + sigma^2 <= 21/100 for sigma <= 1/10 (increasing in sigma)
    ok = ok and 2 * Rat(1, 10) + Rat(1, 100) == Rat(21, 100)
    # (1 - |eta|)^(3/2) >= 7/10 : (79/100)^3 >= (7/10)^2
    ok = ok and Rat(79, 100) ** 3 >= Rat(7, 10) ** 2
    # |(1+eta)^(-1/2) - 1| <= |eta| / (2 (1-|eta|)^(3/2)) <= (5/7) |eta| <= 3/2 sigma  (5/7 * 21/10 = 3/2)
    ok = ok and Rat(5, 7) * Rat(21, 10) == Rat(3, 2)
    # |d tau| <= rho sigma (3/2 k0/|y| + 21/10 * |v|^2/2 * ...) <= rho k0 sigma/|y| (3/2 + 21/10), |v|^2 <= 2 k0/|y|
    # so with |y| >= 1/16: C_tau = 16 (3/2 + 21/10) = 288/5 <= 58
    ok = ok and 16 * (Rat(3, 2) + Rat(21, 10)) == Rat(288, 5) and Rat(288, 5) <= 58
    for rho in RHOS:
        for k0 in K0S:
            for d in (Rat(1, 1000), Rat(1, 10)):
                ymax = 4 * rho * k0 / d
                # |y||v| <= sqrt(2 k0 |y|) and 2 k0 ymax = 8 rho k0^2/d
                ok = ok and 2 * k0 * ymax == 8 * rho * k0 * k0 / d
    return ok


@theorem
def the_joins_no_program_checks():
    return (
        sorry("the outer chart here equals the (tau, theta, ...) of h21/h41 (those files not re-read)")
        and sorry("the family keeps Lambda = |Y' x V'| in a band [Lambda_-, Lambda_+] on the real set K (only Lambda >= sqrt(K)/2 on the arc is read)")
        and sorry("inner variables (a, b) and c = k.m: the inner Kepler chart is the saturated-tube lemma's; c adds the Jacobian of m")
        and sorry("the constant C of the inverse direction (estimates are in the .md, constants not collected)")
        and sorry("textbook: identity theorem, holomorphic composition and the principal square root")
    )


@main
def show():
    print("A: tau-hat Jacobian rho k0/(y d); B: Lambda=0 inside the tube for d <= sigma^2 rho k0^2/(2 Lambda0^2); C: 1/(1-e)")
