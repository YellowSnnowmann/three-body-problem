"""Scalar steps of r3-k6-herman-conclusion-transport (see the markdown beside it).

Joins by reading, which no program checks (all named as sorries or givens below):
  (S) Herman's theorem with the pair c1 = 5.8, C2 = 0.081 (Asterisque 144 VII 11.3, 11.11 A.2; statement read in
      r2-g4-herman-second-source and r2-g4-herman-statement-read, proof NOT read). Sorry `herman_theorem_a2_pair`.
  (R) The chart facts of h43-herman-normal-form: W_t >= mu on the band (sec 3), the inverse T(lambda, r) with
      T_r = p^3 / W_t and T_lambda = -b_lambda / W_t, ||b||_{C^5} <= p^K for K >= 3 (R1 to R3 of that leaf, from note
      184 sec 3, read, not rechecked). Sorry `chart_facts_r1_to_r3`.
  (E1) Note 184 sec 3, read, not rechecked: on |y| <= 1 over the working band the exact section return map, in the
      scaled eigen-coordinates x = (lambda, t / p^12), y = (z - z_*(t)) in the eigenbasis at t, divided by p^12, has the
      form x+ = F(x, y), y+ = D(T) y + r(x, y); the extension changes the coefficients only where t leaves the working
      band. Sorry `true_map_in_scaled_eigen_coordinates_on_band`.
  (E2) Note 184 sec 3, read, not rechecked: the C^5 limit h of the iteration exists, |h| <= p^M <= 1, and it solves the
      two fixed point equations at every point of the extended cylinder. Sorry `graph_solves_the_fixed_point_equations`.
  The step from (E1), (E2) to P(x, h(x)) = (f_h(x), h(f_h(x))) on the working band is shown below
  (`the_fixed_point_equations_give_invariance_of_the_graph`). The former single sorry (E) is gone.
  (L) Note 184 sec 3 says lambda is "inner mean longitude in turns", defined as the eccentric longitude minus the linear
      eccentricity term of Kepler's equation. Read. That this is exactly the mean longitude is shown below
      (`the_regular_longitude_is_exactly_the_mean_longitude`), with the angle-difference formula for sin as a given.
Everything else is exact rational arithmetic or a given that is a one-line textbook fact.
"""

from chemlean import *

W_BOUND = exact("0.1175")  # ||psi||_W for Gamma = 1/4 with the A.2 pair (r3-k6-herman-constants-rewrite)
SUP = exact("0.0046")


@theorem
def the_derivative_of_psi_is_small_so_f_prime_is_positive():
    """(1) sup |psi'| <= W * sqrt(2 S4) / (2 pi)^2 with S4 = sum k^-4 <= 4/3 (1 + integral of x^-4 from 1), 2 pi >= 6.
    sqrt(8/3) < 1.64, so sup |psi'| < 0.1175 * 1.64 / 36 < 0.0054 and f' = 1 + psi' > 0.99."""
    s, d1 = unknown("s"), unknown("d1")
    with given(s > 0, s**2 <= exact("8/3")):
        root = show(s < exact("1.64"))
    with given(d1 >= 0, d1 <= W_BOUND * exact("1.64") / 36):
        return (
            root
            and show(W_BOUND * exact("1.64") / 36 < exact("0.0054"))
            and show(d1 < exact("0.0054"))
            and show(1 - d1 > exact("0.99"))
        )


@theorem
def the_second_derivative_of_psi_is_bounded():
    """(1) sup |psi''| <= W * sqrt(2 S2) / (2 pi), S2 = sum k^-2 <= 2 (1 + integral of x^-2 from 1), so
    sqrt(2 S2) <= 2, 2 pi >= 6: sup |psi''| <= W / 3 < 0.0392. So psi is C^2, and so is the circle."""
    d2 = unknown("d2")
    with given(d2 >= 0, d2 <= W_BOUND * 2 / 6):
        return show(W_BOUND * 2 / 6 < exact("0.0392")) and show(d2 < exact("0.0392"))


@theorem
def the_circle_lies_in_the_open_window_of_the_chart():
    """(3) |psi| <= 0.0046 < 1 = delta, and < 2 (the half-width of the chart strip |r| <= 2), so the circle is in
    A_1 and in the part of the band where the chart Psi is a diffeomorphism (3d < t < 4d, h43 sec 3)."""
    return show(SUP < 1) and show(SUP < 2)


@theorem
def the_strip_window_lies_in_the_open_band():
    """(2) 3d < t < 4d implies 2d < t < 5d for d > 0."""
    d, t = unknown("d"), unknown("t")
    with given(d > 0, 3 * d < t, t < 4 * d):
        return show(2 * d < t) and show(t < 5 * d)


@theorem
def the_t_oscillation_is_at_most_p_cubed_over_mu():
    """(3) t(lambda) = T(lambda, psi(lambda)). By the mean value theorem in each slot (circle distance <= 1/2,
    osc psi <= 2 * 0.0046): osc t <= sup|T_lambda| / 2 + sup|T_r| * 0.0092 with sup|T_lambda| <= p^K / mu,
    sup|T_r| <= p^3 / mu (R). For K >= 3 and 0 < p <= 1, p^K <= p^3, so osc t <= (1/2 + 0.0092) p^3 / mu <= p^3/mu."""
    p3, pK, mu, osc = unknown("p3"), unknown("pK"), unknown("mu"), unknown("osc")
    with given(mu > 0, p3 > 0, pK > 0, pK <= p3), given(osc >= 0, osc <= pK / mu / 2 + p3 / mu * 2 * SUP):
        return (
            show(osc <= p3 / mu * (exact("1/2") + 2 * SUP))
            and show(exact("1/2") + 2 * SUP < 1)
            and show(osc <= p3 / mu)
        )


@theorem
def the_lifted_rotation_number_is_n_plus_gamma_zero():
    """(2) In the chart the lift is x -> x + gamma0 + psi(x), rotation number gamma0 (H1, m = 0). Undoing
    r = omega~ - n - gamma0 adds the integer n to every displacement: omega~(lambda, t(lambda)) = n + gamma0 + psi(lambda),
    so n turns per step more: rotation number n + gamma0, equal to gamma0 mod 1. The bound |m| < 0.684 < 1 (H1 of
    r2-g4-herman-statement-read) is the only inequality: with ||psi||_W <= 0.1175, |m| <= (1 + K) W <= 1.0067 * 0.1175 < 1/2."""
    return show(exact("1.0067") * W_BOUND < exact("1/2"))


@theorem
def herman_theorem_a2_pair():
    """Herman, Asterisque 144, VII 11.3 with 11.11 A.2 (c1 = 5.8, C2 = 0.081), delta/Gamma = 4 >= 0.123, Gamma = 1/4.
    Statement read, proof not read."""
    return sorry("Herman Asterisque 144 VII 11.3, 11.11 A.2: the invariant graph and its W^{3,2} bound; proof not read")


@theorem
def chart_facts_r1_to_r3():
    """h43-herman-normal-form R1 to R3 and its sec 3 and 4: W_t >= mu, T_r = p^3/W_t, T_lambda = -b_lambda/W_t,
    ||b||_{C^5} <= p^K, F = Psi G Psi^-1 on |r| <= 1 with |phi| <= 1/2. Read from notes 184 sec 3, 185 sec 4."""
    return sorry("R1 to R3 of h43-herman-normal-form (notes 184 sec 3, 185 sec 4), read, not rechecked")


@theorem
def true_map_in_scaled_eigen_coordinates_on_band():
    """(E1) Note 184 sec 3: on |y| <= 1, over the working band, the exact section return map reads
    x+ = F(x, y), y+ = D(T) y + r(x, y), with y in the eigenbasis at the point's own t; the extension replaces t by a
    function equal to t on the working band, so at a point whose t is in the working band it is the exact map."""
    return sorry("note 184 sec 3: form of the exact return map on |y| <= 1 over the working band; read, not rechecked")


@theorem
def graph_solves_the_fixed_point_equations():
    """(E2) Note 184 sec 3: the iteration converges to a C^5 graph h with |h| <= p^M (so |h| <= 1), f_h is invertible,
    and h_s = (D_s h_s + r_s(., h)) o f_h^-1, h_u = D_u^-1 (h_u o f_h - r_u(., h)) hold at every point."""
    return sorry("note 184 sec 3: the C^5 limit h exists and satisfies both fixed point equations; read, not rechecked")


@theorem
def the_fixed_point_equations_give_invariance_of_the_graph():
    """(2) One component of each kind, at a point x of the working band with y = h(x) and x+ = f_h(x).
    Stable: the equation, read at x+ = f_h(x), says hs_plus = Ds hs + rs, where hs_plus = h_s(x+), hs = h_s(x),
    rs = r_s(x, h(x)); the map says ys_plus = Ds ys + rs. Unstable: hu = (hu_plus - ru) / Du, that is
    Du hu = hu_plus - ru, with Du > 1, and
    yu_plus = Du yu + ru. In both, y = h(x) gives y+ = h(x+). So P(x, h(x)) = (f_h(x), h(f_h(x)))."""
    ds, hs, hsp, rs, ys, ysp = (unknown(n) for n in ("ds", "hs", "hsp", "rs", "ys", "ysp"))
    du, hu, hup, ru, yu, yup = (unknown(n) for n in ("du", "hu", "hup", "ru", "yu", "yup"))
    with given(hsp == ds * hs + rs, ysp == ds * ys + rs, ys == hs):
        stable = show(ysp == hsp)
    with given(du > 1), given(du * hu == hup - ru, yup == du * yu + ru, yu == hu):
        unstable = show(yup == hup)
    return stable and unstable


@theorem
def the_regular_longitude_is_exactly_the_mean_longitude():
    """(4) Kepler: mean anomaly = E - e sin E. With pericentre angle w, eccentric longitude F = E + w and
    (k, h) = (e cos w, e sin w), the mean longitude is F - e sin(F - w). Given the angle-difference formula
    sin(F - w) = sin F cos w - cos F sin w (textbook, a given), this is F - k sin F + h cos F: the eccentric longitude minus
    a term linear in (k, h), which is the regular longitude of note 184 sec 3. No approximation: the two are equal.
    Its F-derivative 1 - k cos F - h sin F = 1 - e cos(F - w) is at least 1 - e > 0, so it is a monotone change of angle."""
    big_f, e, sf, cf, sw, cw, sfw, k, h = (unknown(n) for n in ("F", "e", "sf", "cf", "sw", "cw", "sfw", "k", "h"))
    with given(k == e * cw, h == e * sw, sfw == sf * cw - cf * sw):
        identity = show(big_f - e * sfw == big_f - k * sf + h * cf)
    c, ecc = unknown("c"), unknown("ecc")
    with given(ecc >= 0, ecc < 1, c <= 1):
        monotone = show(1 - ecc * c > 0)
    return identity and monotone


@theorem
def the_lemma_r3_k6_herman_conclusion_transport():
    return (
        the_derivative_of_psi_is_small_so_f_prime_is_positive()
        and the_second_derivative_of_psi_is_bounded()
        and the_circle_lies_in_the_open_window_of_the_chart()
        and the_strip_window_lies_in_the_open_band()
        and the_t_oscillation_is_at_most_p_cubed_over_mu()
        and the_lifted_rotation_number_is_n_plus_gamma_zero()
        and herman_theorem_a2_pair()
        and chart_facts_r1_to_r3()
        and true_map_in_scaled_eigen_coordinates_on_band()
        and graph_solves_the_fixed_point_equations()
        and the_fixed_point_equations_give_invariance_of_the_graph()
        and the_regular_longitude_is_exactly_the_mean_longitude()
    )
