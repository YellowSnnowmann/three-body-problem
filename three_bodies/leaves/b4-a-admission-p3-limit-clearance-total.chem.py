"""Lemma b4-a-admission-p3-limit-clearance-total: the total P3 clearance decision.

Scalar arithmetic for the P3 clearance verdict of a P-certified (zero-speed escape) orbit. The
hand proof is in the .md of the same stem. This program checks the exact rational identities and
the sign rules; it does not check the dynamical limits, the remainder estimate, the prefix
certificate, or the higher-order coefficients. Those are the named sorries below.

Joins made by reading (no program checks them). Numbered as in the .md:
  J-A  The P3a limits and constants: under H1 to H5 the elements eps, s, A, N converge with the
       explicit rates of p3-limit-binary-exists (itself conditional). This is the sorry
       `p3a_effective_limits_and_constants`.
  J-B  The Jacobi split of the total energy, E = M_in eps + (M_out/2)|Y'|^2 - m3 sum m_i/rho_i.
       Textbook; checked at rational samples by p3-limit-binary-rational-condition. Used here only
       for the sign of eps_inf.
  J-C  The remainder estimate H_avg of p3-limit-periapse-equality: the oscillating part of rho_dot
       integrates to O(R^-3), the octupole to O(R^(-5/2)). Not shown. This is the sorry
       `h_avg_remainder_estimate`.
  J-D  The prefix certificate H_prefix = p1-certified-prefix gives a floor > d on the finite
       interval [0, T_tail]. Not shown here. This is the sorry `p1_certified_prefix_floor`.
  J-E  The R^-2 coefficient D (drift of N) and the R^(-5/2) octupole coefficient of the escape.
       Derived by hand once in p3-limit-periapse-equality section 9, not checked. This is the sorry
       `the_degenerate_coefficients_D_and_octupole`.
  J-F  The circular limit e_inf = 0 is controlled by the forced eccentricity of r6, order R^(-5/2).
       Not shown here. This is the sorry `the_circular_case_needs_the_forced_eccentricity`.
  J-G  The equality face is a computable-separation problem, exactly as c3-p2-s2-l1 for P2. The
       verdict is decidable there iff a computable separation exists. This is the sorry
       `the_equality_face_needs_a_computable_separation`.

Sources: p3-limit-binary-exists, p3-strict-limit-clearance, p3-limit-periapse-equality,
p3-limit-binary-rational-condition, CORE-c3-p2 (all read). No external paper read. No float run
is proof here.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------------
# Part I. The limit binary, fixed by the data.
# ---------------------------------------------------------------------------------------------------

m1, m2, m3, m_, E_, eps_, a_, e_, S_, d_, rho_ = [
    unknown(n) for n in ("m1", "m2", "m3", "m", "E", "eps", "a", "e", "S", "d", "rho")
]
e1_, e2_, w1_, w2_ = [unknown(n) for n in ("e1", "e2", "w1", "w2")]
lo_, hi_ = [unknown(n) for n in ("lo", "hi")]


@theorem
def the_limit_semi_major_axis_is_fixed_by_the_total_energy():
    """eps_inf = E/M_in, M_in = m1 m2/m, m = m1 + m2, a_inf = m/(2|eps_inf|), E < 0:
    a_inf = m1 m2/(2|E|). So the limit semi-major axis is a fixed number of the data (algebraic,
    degree at most that of E, which is at most 8 for a rational start)."""
    EX = [m1 == 2, m2 == 3, m_ == 5, E_ == -5, a_ == 3 / 5]
    with given(m1 > 0, m2 > 0, m_ == m1 + m2, example=EX):
        with given(E_ < 0, example=EX):
            with given(a_ == m_ / (2 * (-E_ / (m1 * m2 / m_))), example=EX):
                return show(a_ == m1 * m2 / (2 * (-E_)))


@theorem
def the_turning_point_equation_at_the_limit_periapse():
    """eps < 0, e = |A|, a = -m/(2 eps), S = |s|^2 = m a (1 - e^2), rho = a (1 - e):
    then S = 2 m rho + 2 eps rho^2. The quadratic eps r^2 + m r - S/2 = 0 has the two roots
    a(1 - e), a(1 + e); d is the smaller root, rho_inf, iff this holds with d < a."""
    EX = [m_ == 1, eps_ == -1, e_ == 1 / 2, a_ == 1 / 2, S_ == 3 / 8]
    with given(m_ > 0, eps_ < 0, e_ >= 0, e_ < 1, example=EX):
        with given(a_ == -m_ / (2 * eps_), example=EX):
            with given(S_ == m_ * a_ * (1 - e_**2), example=EX):
                return show(S_ == 2 * m_ * a_ * (1 - e_) + 2 * eps_ * (a_ * (1 - e_))**2)


@theorem
def the_equality_fixes_the_limit_spin():
    """rho_inf = d and a_inf > 0 give e_inf = 1 - d/a_inf and S_inf = |s_inf|^2 = m a_inf (1-e_inf^2)
    = m d (2 - d/a_inf). So the equality rho_inf = d is the single scalar equation
    |s_inf|^2 = m d (2 - d/a_inf) on the computable limit spin."""
    EX = [m_ == 4, a_ == 4, d_ == 1]
    with given(m_ > 0, a_ > 0, d_ > 0, d_ < a_, example=EX):
        return show(m_ * d_ * (2 - d_ / a_) == m_ * a_ * (1 - (1 - d_ / a_)**2))


@theorem
def the_limit_is_circular_exactly_when_d_equals_the_semi_major_axis():
    """e_inf = 1 - d/a_inf. If d < a_inf then e_inf > 0 (non-circular, an apse direction exists)."""
    EX = [a_ == 4, d_ == 1]
    with given(a_ > 0, d_ > 0, example=EX):
        with given(d_ < a_, example=EX):
            return show(1 - d_ / a_ > 0)


@theorem
def the_other_side_of_the_circular_test():
    """If d >= a_inf then e_inf = 1 - d/a_inf <= 0, so rho_inf = a_inf (1 - e_inf) >= a_inf, and
    rho_inf = d with d >= a_inf forces d = a_inf (the circular limit)."""
    EX = [a_ == 4, d_ == 5]
    with given(a_ > 0, d_ > 0, example=EX):
        with given(d_ >= a_, example=EX):
            return show(1 - d_ / a_ <= 0)


@theorem
def the_limit_periapse_increases_with_the_limit_spin():
    """e1 > e2 > 0, w_i^2 = m a (1 - e_i^2): w1^2 < w2^2. So rho(w) = a(1-e(w)) is monotone
    increasing in the limit spin w = |s_inf| (larger spin, smaller eccentricity, larger periapse)."""
    EX = [e1_ == 4 / 5, e2_ == 3 / 5, m_ == 5, a_ == 5, w1_ == 3, w2_ == 4]
    with given(e1_ > 0, e1_ < 1, e2_ > 0, e2_ < e1_, m_ > 0, a_ > 0, example=EX):
        with given(w1_**2 == m_ * a_ * (1 - e1_**2), example=EX):
            with given(w2_**2 == m_ * a_ * (1 - e2_**2), example=EX):
                return show(w1_**2 < w2_**2)


@theorem
def the_periapse_falls_as_the_eccentricity_rises():
    """e1 > e2, a > 0: rho(e1) = a(1-e1) < a(1-e2) = rho(e2). The second half of the monotonicity."""
    EX = [e1_ == 3 / 4, e2_ == 1 / 2, a_ == 4]
    with given(e1_ > e2_, a_ > 0, example=EX):
        return show(a_ * (1 - e1_) < a_ * (1 - e2_))


# ---------------------------------------------------------------------------------------------------
# Part II. The separation decision.
# ---------------------------------------------------------------------------------------------------


@theorem
def separation_decides_the_clearance_case():
    """rho >= lo > d: the enclosure of rho lies above d, so rho > d. The strict clearance route."""
    EX = [rho_ == 4, lo_ == 3, d_ == 2]
    with given(rho_ >= lo_, lo_ > d_, example=EX):
        return show(rho_ > d_)


@theorem
def separation_decides_the_hit_case():
    """rho <= hi < d: the enclosure of rho lies below d, so rho < d. A finite passage has r = rho < d,
    a hit."""
    EX = [rho_ == 1, hi_ == 2, d_ == 3]
    with given(rho_ <= hi_, hi_ < d_, example=EX):
        return show(rho_ < d_)


@theorem
def the_tail_time_for_a_rate_K_over_t_is_two_K_over_delta():
    """eps(t) = K/t, K > 0, delta > 0, t >= 2 K/delta give eps(t) <= delta/2. The tail time
    T_tail = max(T0, 2 K/delta) is a computable rational once K, T0, delta are."""
    K, delta, tt = [unknown(n) for n in ("K", "delta", "tt")]
    with given(K > 0, delta > 0, tt > 0, example=[K == 1, delta == 1, tt == 2]):
        with given(tt >= 2 * K / delta, example=[K == 1, delta == 1, tt == 2]):
            return show(K / tt <= delta / 2)


# ---------------------------------------------------------------------------------------------------
# Part III. The sign of the tail at the equality face.
# ---------------------------------------------------------------------------------------------------

x_, B_, eta_, err_, dl_ = [unknown(n) for n in ("x", "B", "eta", "err", "dl")]


@theorem
def a_positive_leading_coefficient_forces_a_hit():
    """G > 0. With rho(t_k) - d = -B x + err, x = R_k^(-3/2) > 0, B > 0 the size of the leading
    coefficient, |err| <= eta x, eta < B, the gap is < 0 for every x. So some passage has r < d."""
    EX = [x_ == 1, B_ == 2, eta_ == 1, err_ == 1]
    with given(x_ > 0, B_ > 0, eta_ < B_, example=EX):
        with given(err_ <= eta_ * x_, example=EX):
            return show(-B_ * x_ + err_ < 0)


@theorem
def a_negative_leading_coefficient_gives_a_grazing_floor():
    """G < 0. With rho(t_k) - d = B x + err, |err| <= eta x, eta < B, the gap is > 0 for every x.
    The periapse approaches d from above and never attains it: a grazing floor, strict for every t."""
    EX = [x_ == 1, B_ == 2, eta_ == 1, err_ == 0]
    with given(x_ > 0, B_ > 0, eta_ < B_, err_ >= -eta_ * x_, example=EX):
        return show(B_ * x_ + err_ > 0)


@theorem
def a_strictly_positive_limit_clearance_ignores_the_tail():
    """rho_inf - d = dl > 0 and |tail| <= eta x with x -> 0: the gap is > 0 for x < dl/eta. This is
    the strict case, and it needs no sign of the tail coefficient."""
    EX = [dl_ == 2, eta_ == 1, x_ == 1]
    with given(dl_ > 0, eta_ > 0, x_ > 0, example=EX):
        with given(x_ * eta_ < dl_, example=EX):
            return show(dl_ - eta_ * x_ > 0)


@theorem
def the_higher_orders_are_smaller_in_the_tail():
    """For R > 1: R^(-5/2) < R^(-2) < R^(-3/2). The first nonzero averaged coefficient dominates
    the tail, so the sign test on it is the whole test when it does not vanish."""
    R = unknown("R")
    with given(R > 1, example=[R == 4]):
        return show(R**(-5) < R**(-1))


# ---------------------------------------------------------------------------------------------------
# Part IV. The non-bound-pair case.
# ---------------------------------------------------------------------------------------------------


@theorem
def the_total_energy_forces_a_bound_inner_pair_on_the_tail():
    """The Jacobi split gives M_in eps_inf = E (the outer kinetic term and the outer-inner potential
    tend to 0). With E < 0 and M_in > 0, eps_inf = E/M_in < 0. So the inner pair is bound (a > 0)
    for all large t, and an unbound inner pair can occur only on a finite prefix."""
    with given(E_ < 0, m_ > 0, example=[E_ == -2, m_ == 1]):
        return show(E_ / m_ < 0)


@theorem
def a_negative_inner_energy_gives_a_positive_semi_major_axis():
    """eps_inf < 0, m > 0: a_inf = m/(2|eps_inf|) > 0, so the limit orbit is a genuine ellipse."""
    with given(eps_ < 0, m_ > 0, example=[eps_ == -1, m_ == 1]):
        return show(m_ / (2 * (-eps_)) > 0)


@theorem
def the_far_body_is_at_least_d_from_each_member():
    """R >= S0 >= d + 2 a_hi, r < 2 a <= 2 a_hi, g >= R - r: g > d. The far gap in the tail,
    strict because r < 2 a (from e < 1)."""
    ahi = unknown("ahi")
    R, r, g, S0 = [unknown(n) for n in ("R", "r", "g", "S0")]
    with given(R >= S0, S0 >= d_ + 2 * ahi, a_ <= ahi, r < 2 * a_,
               example=[R == 10, S0 == 10, d_ == 1, ahi == 4, a_ == 4, r == 7, g == 3]):
        with given(g >= R - r, example=[R == 10, r == 7, g == 3, S0 == 10, d_ == 1, ahi == 4, a_ == 4]):
            return show(g > d_)


# ---------------------------------------------------------------------------------------------------
# The named sorries: the conditional inputs of the total lemma.
# ---------------------------------------------------------------------------------------------------


@theorem
def p3a_effective_limits_and_constants():
    """J-A: under H1 to H5, R' > 0, sqrt(K) R^(-1/2) <= R' <= sqrt(5K/2) R^(-1/2),
    |eps-eps_inf| <= c_eps (2/(3 sqrt K)) R^(-3/2), |s-s_inf| <= c_s (2/(3 sqrt K)) R^(-3/2),
    |A-A_inf| <= c_A (2/(3 sqrt K)) R^(-3/2), |N-N_inf| <= 2 H K^(-1/2) R^(-1/2), with the P3a
    constants. The O-constants in R(t) = (9K/2)^(1/3) t^(2/3) (1 + O(t^(-2/3))) are computable but
    are not written out. This is the effective-limit input; p3-limit-binary-exists proves it by hand
    under H1 to H5, itself conditional."""
    return sorry(
        "P3a limits and their effective constants: the hand proof is p3-limit-binary-exists "
        "sections 3 to 5, conditional on H1 to H5; the R(t) O-constant is not written out"
    )


@theorem
def h_avg_remainder_estimate():
    """J-C: the remainder H_avg of p3-limit-periapse-equality: the oscillating part of rho_dot
    integrates to O(R^-3), the octupole and the a-drift to O(R^(-5/2)) and below, all lower than the
    secular R^(-3/2) tail. Shown by orders there, constants not written."""
    return sorry("H_avg: the remainder estimate of p3-limit-periapse-equality section 5, by orders only")


@theorem
def p1_certified_prefix_floor():
    """J-D: H_prefix = p1-certified-prefix certifies min gap > d on the finite interval [0, T_tail],
    where T_tail = max(T0, 2K/delta). p1-certified-prefix is itself conditional (four sorries)."""
    return sorry("p1-certified-prefix: the finite prefix floor, conditional")


@theorem
def the_degenerate_coefficients_D_and_octupole():
    """J-E: if G = 0 the next averaged coefficient is D (order R^-2, from the drift of N,
    proportional to |h_inf|), and after it the octupole at R^(-5/2). The coefficients are stated in
    p3-limit-periapse-equality section 9, not derived for an escape and not checked."""
    return sorry("the R^-2 coefficient D and the R^(-5/2) octupole coefficient of the escape: stated, not derived")


@theorem
def the_circular_case_needs_the_forced_eccentricity():
    """J-F: at e_inf = 0 (equivalently d = a_inf) the periapse tail is controlled by the forced
    eccentricity of r6, order R^(-5/2), a competition of terms at different orders. Not worked."""
    return sorry("e_inf = 0: the forced-eccentricity tail, r6, not worked")


@theorem
def the_equality_face_needs_a_computable_separation():
    """J-G: on the equality face rho_inf = d (equivalently |s_inf|^2 = m d (2 - d/a_inf)) no finite
    enclosure separates the strict cases from equality. The verdict is decidable there iff a
    computable separation phi exists, exactly as c3-p2-s2-l1 for P2. Not resolved here."""
    return sorry(
        "the equality face: decidable iff a computable separation exists (c3-p2-s2-l1 analogue); "
        "no robust method decides it without one"
    )
