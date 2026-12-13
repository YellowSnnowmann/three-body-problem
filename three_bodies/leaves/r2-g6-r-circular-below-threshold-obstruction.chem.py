"""Lemma r2-g6-r-circular-below-threshold-obstruction (see the .md of the same name).

Question. Can the arithmetic obstruction of notes 132, 178, 182 be extended to zero-speed
departures with a circular limit binary, where the record has e(R) ~ C R^(-5/2) (d != 0) or
R^(-3) (equal masses)?

What this file checks, exactly (Fractions, no floats):
  1. The exponent table: which hypothesis of which note fails, and by how much.
  2. Order bookkeeping in the variable s = R^(-1/2): the H-dependent orders of the note 182
     table against the last order (difference 6) that the circular descent of notes 129, 130
     uses.
  3. The degeneracy that stops the circular descent on a radial outer orbit: the pole
     functions R^-3 and Y3^2/R^5 coincide on a radial orbit, and differ at relative order s
     on a parabola of semi-latus rectum p, with the explicit first coefficient.
  4. The equal-mass vanishing of the odd mass moment M_l = alpha (-gamma)^l + gamma alpha^l.
  5. The arithmetic of the coefficient C^2 of r6 on samples, and that e^2 = C^2 R^-5 is
     rational for integer R, so e is algebraic of degree <= 2 over the field of the masses.

Joins by reading, checked by no program here (listed again in the .md):
  J1. The statements of notes 129, 130, 181, 182 (their hypotheses and conclusions) as read.
  J2. The structure of the descent of note 129 sections 4 and 5, in particular the form of (3),
      (4), (5), as read. Nothing there is re-derived here.
  J3. Note 41's rate |e - e_inf| <= c R^(-3/2) (read only as quoted in 132 section 4 and 182
      section 3). r6 sorries A, B (the exact order R^(-5/2)) are taken as stated in r6.
  J4. The clock order p of notes 125, 131 is existential (no bound), as r2-g6-r-ch-exponent-chain
      reads it.
Named sorries below stand for what is not shown. The open core is `radial_circular_first_leg`.
"""

from fractions import Fraction as Frac

from chemlean import *

# ---------------------------------------------------------------------------------------
# 1. Exponent table.  A record has e(R) ~ R^(-x).  x = 5/2 (d != 0), 3 (equal masses).
#    Note 182 needs e >= R^(-1/2 - delta) with 0 < delta < 1/2 (it "may be taken smaller
#    than 1/2"), note 132 and 178 need e >= eta > 0 (x = 0), note 130 allows
#    e <= C R^(-1 - eps).  Note 41 gives e - e_inf = O(R^(-3/2)), so e_inf = 0 gives x >= 3/2.
# ---------------------------------------------------------------------------------------

X_FORCED = Frac(5, 2)
X_EQUAL = Frac(3)
X_NOTE41 = Frac(3, 2)


@theorem
def note_182_threshold_fails_by_at_least_two_for_unequal_masses():
    """5/2 - (1/2 + delta) = 2 - delta > 3/2 for every delta < 1/2."""
    delta = unknown("delta", above=0)
    with given(delta < Frac(1, 2)):
        return show(X_FORCED - (Frac(1, 2) + delta) > Frac(3, 2))


@theorem
def note_182_threshold_fails_by_at_least_five_halves_for_equal_masses():
    delta = unknown("delta", above=0)
    with given(delta < Frac(1, 2)):
        return show(X_EQUAL - (Frac(1, 2) + delta) > Frac(2))


@theorem
def even_the_crude_note_41_rate_is_below_the_182_threshold():
    """3/2 > 1/2 + delta for delta < 1: so e_inf = 0 alone, with no r6 input, falls below 182."""
    delta = unknown("delta", above=0)
    with given(delta < Frac(1)):
        return show(X_NOTE41 > Frac(1, 2) + delta)


@theorem
def the_circular_limit_lies_inside_the_130_ceiling():
    """Note 130 allows e <= C R^(-1-eps) for every fixed eps > 0.  3/2 >= 1 + eps iff eps <= 1/2,
    and 5/2 >= 1 + eps iff eps <= 3/2.  So the exponent is not what blocks note 130."""
    eps = unknown("eps", above=0)
    with given(eps <= Frac(1, 2)):
        return show(X_NOTE41 >= 1 + eps) and show(X_FORCED >= 1 + eps)


# ---------------------------------------------------------------------------------------
# 2. Order bookkeeping.  s = R^(-1/2), s = t^b, H = s^(nu/b), written as orders in t.
#    Note 182 section 2 lists these degrees for the H-dependent competitors:
#        3 nu, b + nu, 2 b + nu, b + 2 nu       (and 2 b + 2 nu from the division by U1).
#    The circular descent (notes 129, 130) stops at difference 6 (in units of b), with the
#    last two functions of pole order 5 and 3.
# ---------------------------------------------------------------------------------------


def h_dependent_orders(nu, b):
    return [3 * nu, b + nu, 2 * b + nu, b + 2 * nu, 2 * b + 2 * nu]


@theorem
def forced_circular_eccentricity_has_order_five_in_s():
    """e = C R^(-5/2) = C s^5, so nu = 5 b (unequal masses); e = R^(-3) = s^6, nu = 6 b (equal)."""
    b = Frac(1)
    return (Frac(5, 2) * 2 * b == 5 * b) and (Frac(3) * 2 * b == 6 * b)


@theorem
def every_h_dependent_order_is_at_least_the_last_circular_order():
    """For nu >= 5 b every listed degree is >= 6 b, with equality only for b + nu at nu = 5 b."""
    b = Frac(1)
    ok = True
    for nu in (Frac(5), Frac(6), Frac(7), Frac(10)):
        orders = h_dependent_orders(nu * b, b)
        ok = ok and all(o >= 6 * b for o in orders)
    ok = ok and (min(h_dependent_orders(5 * b, b)) == 6 * b)
    ok = ok and (min(h_dependent_orders(6 * b, b)) == 7 * b)
    return ok


@theorem
def in_the_182_regime_nu_le_b_the_cubic_term_is_first():
    """nu <= b gives 3 nu <= 3 b < b + 2 nu + b = 2 b + 2 nu iff nu < ... checked on a grid."""
    b = Frac(1)
    ok = True
    for k in range(1, 11):
        nu = Frac(k, 10) * b
        orders = h_dependent_orders(nu, b)
        ok = ok and (orders[0] == min(orders[0], orders[3], orders[4]))
    return ok


@theorem
def below_one_third_of_the_circular_depth_no_h_term_can_reach_degree_6():
    """3 nu >= 6 b iff nu >= 2 b.  So for nu >= 2 b the cubic competitor of 182 is already out of range,
    and the target degree of note 182 (b N_j + 3 nu) must be replaced by the circular one."""
    nu, b = unknown("nu", above=0), unknown("b", above=0)
    with given(nu >= 2 * b):
        return show(3 * nu >= 6 * b)


# ---------------------------------------------------------------------------------------
# 3. The degeneracy on a radial orbit.
#    Along an outer Kepler parabola with semi-latus rectum p, true anomaly f, Y = R (cos f, sin f)
#    in the orbital plane.  Let n = (n1, n2) be the projection on that plane of the unit normal
#    of the inner binary plane.  Then Y3 = R (n1 cos f + n2 sin f) and
#        R^3 * (Y3^2 / R^5) = (n1 cos f + n2 sin f)^2 = g(f).
#    Put f = pi - x, x = arccos(1 - p/R)... the relevant x is small for large R:
#        R = p / (1 + cos f) = p / (2 sin^2(x/2)),  so  x = sqrt(2p/R) (1 + O(p/R)).
#    g(pi - x) = (n2 sin x - n1 cos x)^2.
#    Radial orbit: p = 0, x = 0, g = n1^2 constant, so Y3^2/R^5 = n1^2 R^-3: the same function
#    as C_sigma / R^3.  On a parabola g(pi - x) = n1^2 - 2 n1 n2 x + (n2^2 - n1^2) x^2 + ...
# ---------------------------------------------------------------------------------------


def series_g(n1, n2, order=6):
    """Coefficients of (n2 sin x - n1 cos x)^2 in x, up to x^(order-1), as Fractions.
    sin x = x - x^3/6 + x^5/120, cos x = 1 - x^2/2 + x^4/24."""
    sin = [Frac(0), Frac(1), Frac(0), Frac(-1, 6), Frac(0), Frac(1, 120)]
    cos = [Frac(1), Frac(0), Frac(-1, 2), Frac(0), Frac(1, 24), Frac(0)]
    lin = [n2 * sin[k] - n1 * cos[k] for k in range(6)]
    out = [Frac(0)] * order
    for i in range(6):
        for j in range(6):
            if i + j < order:
                out[i + j] += lin[i] * lin[j]
    return out


@theorem
def the_pole_function_coincides_with_r_cubed_inverse_on_a_radial_orbit():
    """At x = 0 (p = 0): g = n1^2, so Y3^2/R^5 = n1^2 / R^3."""
    c = series_g(Frac(3, 5), Frac(4, 5))
    return c[0] == Frac(9, 25)


@theorem
def the_first_difference_is_linear_in_x_with_coefficient_minus_two_n1_n2():
    c = series_g(Frac(3, 5), Frac(4, 5))
    return c[1] == -2 * Frac(3, 5) * Frac(4, 5) and c[1] == Frac(-24, 25)


@theorem
def the_second_coefficient_is_n2_squared_minus_n1_squared():
    c = series_g(Frac(3, 5), Frac(4, 5))
    return c[2] == Frac(16, 25) - Frac(9, 25)


@theorem
def the_third_coefficient_matches_the_expansion():
    """(n2 sin x - n1 cos x)^2 = (n2^2 - n1^2)... x^3 coefficient: (2/3) n1 n2 ... checked exactly."""
    n1, n2 = Frac(3, 5), Frac(4, 5)
    c = series_g(n1, n2)
    # lin = -n1 + n2 x + (n1/2) x^2 - (n2/6) x^3 ; coefficient of x^3 in lin^2 is
    # 2 (-n1)(-n2/6) + 2 (n2)(n1/2) = n1 n2 / 3 + n1 n2 = 4 n1 n2 / 3
    return c[3] == Frac(4, 3) * n1 * n2


@theorem
def one_power_of_s_separates_the_two_functions_on_a_parabola():
    """x = sqrt(2p/R) = s sqrt(2p) with s = R^(-1/2).  The first correction is -2 n1 n2 sqrt(2p) s, so
    the independence of the two pole functions appears one power of s later than the
    order at which note 129 uses it.  A radial orbit has p = 0 (angular momentum zero): no correction.
    Here we check only the rational identity p -> x^2 = 2 p / R at the leading order."""
    p, R = unknown("p", above=0), unknown("R", above=0)
    x2 = 2 * p / R
    with given(x2 > 0):
        return show(x2 * R == 2 * p)


# ---------------------------------------------------------------------------------------
# 4. Equal masses.  Mass moments of note 129 section 3: M_l = alpha (-gamma)^l + gamma alpha^l,
#    alpha + gamma = 1.  Equal masses alpha = gamma = 1/2.
# ---------------------------------------------------------------------------------------


def moment(alpha, gamma, l):
    return alpha * (-gamma) ** l + gamma * alpha**l


@theorem
def odd_mass_moments_vanish_at_equal_masses():
    a = Frac(1, 2)
    return all(moment(a, a, l) == 0 for l in (1, 3, 5, 7, 11, 13, 101))


@theorem
def even_mass_moments_do_not_vanish_at_equal_masses():
    a = Frac(1, 2)
    return all(moment(a, a, l) == 2 * a ** (l + 1) for l in (2, 4, 6, 8))


@theorem
def odd_mass_moments_are_nonzero_at_unequal_masses_on_samples():
    """M_1 = 0 for all masses (centre of mass), so l = 1 is excluded; l >= 3 odd is nonzero."""
    a, g = Frac(1, 4), Frac(3, 4)
    return moment(a, g, 1) == 0 and all(moment(a, g, l) != 0 for l in (3, 5, 7, 11, 13))


@theorem
def odd_moment_formula_gives_alpha_gamma_times_alpha_to_the_l_minus_1_minus_gamma_to_the_l_minus_1():
    """For odd l: M_l = alpha gamma (alpha^(l-1) - gamma^(l-1)), zero iff alpha = gamma."""
    a, g = Frac(1, 4), Frac(3, 4)
    return all(moment(a, g, l) == a * g * (a ** (l - 1) - g ** (l - 1)) for l in (1, 3, 5, 7, 9))


@theorem
def fermat_gives_p_divides_the_numerator_of_m_p_on_a_sample():
    """For alpha = 1/4, gamma = 3/4: M_p = (3^... ) the numerator of 4^(p+1) M_p is divisible by p.
    Checked for small primes p (Fermat: -3^p + 3 ... )."""
    ok = True
    for p in (5, 7, 11, 13, 17, 19):
        num = 4 ** (p + 1) * moment(Frac(1, 4), Frac(3, 4), p)
        ok = ok and (num.denominator == 1) and (int(num) % p == 0)
    return ok


# ---------------------------------------------------------------------------------------
# 5. The coefficient of r6, and the algebraic degree of e for integer R.
#    C^2 = (9/128) (m1 - m2)^2 m3^2 / (m^3 (m + m3))  (r6 (5.1)), in units a_inf = 1, G = 1.
#    e(R)^2 = C^2 R^-5: rational for integer R.
# ---------------------------------------------------------------------------------------


def c_squared(m1, m2, m3):
    m = m1 + m2
    return Frac(9, 128) * (m1 - m2) ** 2 * m3**2 / (m**3 * (m + m3))


@theorem
def sample_coefficients_agree_with_r6():
    return c_squared(Frac(1), Frac(2), Frac(3)) == Frac(1, 256) and c_squared(Frac(2), Frac(2), Frac(5)) == 0


@theorem
def e_squared_is_rational_for_integer_r():
    """e^2 = C^2 R^-5 is a rational number for integer R and rational masses, so e lies in a field of
    degree <= 2 over Q.  A real algebraic record curve of degree <= D contains such e."""
    c2 = c_squared(Frac(1), Frac(3), Frac(5))
    return all(isinstance(c2 / Frac(R) ** 5, Frac) for R in (10, 11, 12)) and c2 == Frac(25, 2048)


@theorem
def height_of_e_squared_is_a_fixed_power_of_r():
    """C^2 R^-5 = 25 / (2048 R^5) before reduction; reduced, numerator <= 25 and denominator <= 2048 R^5."""
    c2 = c_squared(Frac(1), Frac(3), Frac(5))
    R = 1000
    v = c2 / Frac(R) ** 5
    return v.numerator <= 25 and v.denominator <= 2048 * R**5 and v * 2048 * R**5 == 25


# ---------------------------------------------------------------------------------------
# 6. Named unshown steps.
# ---------------------------------------------------------------------------------------


@theorem
def radial_circular_first_leg():
    return sorry(
        "STATEMENT P (open core). Unequal inner masses, compact family with spin slack, the velocity box of note 125, "
        "polynomial input height, outer data radial at leading order (|e x z|^2 = O(1/R), |Proj e| >= eta, e3 not zero), "
        "and NO lower bound on the eccentricity (H >= 0). Then one fixed clock order separates permanent fast escape "
        "from a turn and re-entry for all large R. Notes 129, 130, 181 prove this only with |e x z|^2 >= R^(-beta) for "
        "small beta (tilted, non-radial); note 182 proves it only for H >= s^(1+gamma). The union is not proved."
    )


@theorem
def note_41_rate_for_e_inf_zero():
    return sorry(
        "note 41: |e(R) - e_inf| <= c R^(-3/2) on a zero-speed departure. Read only as quoted in note 132 section 4 and "
        "note 182 section 3; not re-derived here."
    )


@theorem
def beta_may_be_taken_at_least_one_in_129_and_181():
    return sorry(
        "Notes 129 and 181 state the tilt conditions with 'some beta > 0' and the proof takes beta to 0 along a diagonal "
        "sequence. A radial departure has |e x z|^2 = |H0|^2 / R, which needs beta >= 1. Not shown that beta >= 1 is allowed."
    )


@theorem
def transfer_of_the_first_leg_statement_to_records():
    return sorry(
        "The step of note 132 section 3 with P in place of the eccentric first-leg theorem: reconstruct V2, V1 from the "
        "algebraic four-tuple (or the six numbers in space), compare |J_p| > 2 error_p, choose C > p + 3 (planar) or "
        "p + 4 (space). Also needs the rational-to-algebraic extension of the descent (r2-g6-r-note179-sec5 section 5)."
    )


@theorem
def clock_order_is_existential():
    return sorry(
        "note 125: 'No effective p or R0 is obtained by the descent'. Hence C(H) = p(H) + 4 has no explicit form; "
        "r2-g6-r-ch-exponent-chain shows C(H) > 2H + 5 in any case."
    )
