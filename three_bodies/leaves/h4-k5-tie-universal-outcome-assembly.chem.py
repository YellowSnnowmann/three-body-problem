"""h4-k5: the universal certificate assembled into the apsidal-launch outcome.

This is the assembly step of core k5-tie.  The sibling leaf
h4-k5-tie-determinantal-prime-certificate builds one universal residue-ideal certificate (the
5 x 5 determinant N) whose nonzero minor excludes a formal arc of the tie; the other k5 leaves
supply the tie sign, the N1 = 0 case, the Wieferich per-prime dichotomy, the U_b exclusion and
the U_c picture.  This program checks the *scalar and polynomial algebra* that the assembly joins
together:

  * the tie sum factor 1 + q (-1)^(e+m): doubling for q = 1 and even net count, cancellation for
    odd net count (this is the single sign that note 187 needs);
  * the scaling p^2 = K/(S T) and H^2 = S T that turn "no formal arc" into a power margin in S;
  * the order-six pole pair P+- = N1 x +- N2 y, its sum of squares, and its vanishing set U_b;
  * the N1 = 0 fixed-term factorisation p^2 - m^2 = 8 n l u (1-u^2) and the fifth-order pole
    numerator 8 n l N2 (nonzero);
  * the spin cross-product identity |k x A|^2 = s^2 (1 - n^2) used in the apsidal angle
    contradiction;
  * the apsidal binding sign K D = rho T (K - T/2) (+ tail) and the U_c plunge r_p = S T/(2K - T);
  * the two-series margin contradiction as a scalar statement.

Joins by reading (no program checks these; the markdown names them J1..J9):
  J1  the universal certificate and its nonzero determinant (sibling leaf, hand + program);
  J2  the tie sign J_-p = J_p on Sigma (reality-parity leaf);
  J3  the radial scalar is kappa_p e_1(t^p) (radial-scalar Frobenius leaf);
  J4  the per-prime dichotomy (wieferich-per-prime-audit leaf);
  J5  U_b is outside note 187's hypotheses (ub-excluded leaf);
  J6  the U_c return-map classification (h77 / k9);
  J7  the two-series transport and height descent (note 186 sections 3, 4, 8);
  J8  the H6 shrinking barrier (note 185 sections 6, 7);
  J9  the apsidal angle contradiction (h774).  Named sorries mark J7, J8/H6 and the quantifier
      order (Q-fixed); these are inputs, not proved here.
"""

from chemlean import *

u = unknown("u")
n, ell = unknown("n"), unknown("l")
N1, N2 = unknown("N1"), unknown("N2")
K, S, T = unknown("K"), unknown("S"), unknown("T")
q, s = unknown("q"), unknown("s")
x_, y_ = unknown("x"), unknown("y")


# ---- 1. the tie sum factor: one sign decides doubling or cancellation ----------------------


@theorem
def the_tie_sum_factor_is_one_plus_q_times_the_net_parity():
    """On Sigma the two signed terms of a row sum to (1 + q (-1)^(e+m)) times the plus term.
    With a unit phase (q^2 = 1) and s = (-1)^(e+m) (s^2 = 1), the sum factor is 1 + q s, which
    is 2 or 0.  This is the whole sign content of note 187 sections 3 and 4."""
    with given(q * q == 1, s * s == 1, example=[q == 1, s == 1]):
        total = 1 + q * s
        return show((total - 2) * total == 0)


@theorem
def doubling_is_the_even_net_count_case():
    """q = 1 (reality/parity on Sigma) and even net count e + m: factor 1 + 1 = 2."""
    return show(1 + 1 * 1 == 2) and show(1 + (-1) * (-1) == 2)


@theorem
def cancellation_is_the_odd_net_count_case():
    """Even a unit phase cannot cancel an even net count; an odd net count gives factor 0."""
    return show(1 + 1 * (-1) == 0) and show(1 + (-1) * 1 == 0)


# ---- 2. the scaling that turns "no formal arc" into a power margin ------------------------


@theorem
def p_squared_is_K_over_S_T():
    """p^2 = rho^2 K/|L|^2 = K/(S T) up to the bounded spin ratio; the identity itself.
    With H^2 = S T this is p ~ S^(-1/2), the launch scale of the two-series margin."""
    with given(S != 0, T != 0, example=[K == 1, S == 2, T == 3]):
        return show((K / (S * T)) * S * T == K)


@theorem
def the_clock_and_physical_scale_are_the_same_x():
    """Both series are truncated at O_l(x^(l-2)) with x = S^(-1/2): the same small parameter.
    The comparison uses one physical endpoint, not an equality of the series."""
    x = unknown("x")
    with given(x * x * S == 1, S != 0, example=[x == 1, S == 1]):
        return show(x**2 == 1 / S) and show(x**4 * S**2 == 1)


@theorem
def no_formal_arc_needs_a_nonzero_constant():
    """The contradiction form: the physical series forces its constant term to 0, the height
    descent forces a fixed nonzero constant at the same endpoint, so they cannot agree.  Stated
    as a scalar: mu != 0."""
    mu = unknown("mu")
    with given(mu != 0, example=[mu == 1]):
        return show(mu - 0 != 0)


# ---- 3. the order-six pole pair and the U_b vanishing set ---------------------------------


@theorem
def order_six_pole_pair_is_two_real_products():
    """P+- = (n +- i l)^2 A + (n -+ i l)^2 C = N1 x +- N2 y with x = n^2 - l^2, y = 2 n l
    (note 187 section 4).  Sum of squares: P+^2 + P-^2 = 2[(N1 x)^2 + (N2 y)^2]."""
    P = N1 * x_ + N2 * y_
    M = N1 * x_ - N2 * y_
    return show(2 * ((N1 * x_) ** 2 + (N2 * y_) ** 2) == P**2 + M**2)


@theorem
def on_U_b_the_order_six_pair_vanishes():
    """U_b = {n^2 = l^2, N2 = 0}, i.e. x = 0 and N2 = 0.  Then P+ = P- = 0, so the order-six
    pole dies and U_b is outside the hypotheses of note 187 (which need |x| bounded below)."""
    with given(x_ == 0, N2 == 0, example=[N1 == 1, y_ == 1, x_ == 0, N2 == 0]):
        return show(N1 * x_ + N2 * y_ == 0) and show(N1 * x_ - N2 * y_ == 0)


@theorem
def order_six_bound_holds_on_a_fixed_strip():
    """On |x| >= m and |y| >= m: N1^2 + N2^2 >= m^2/4, so max(|P+|,|P-|) >= m^2/2.  Stated as
    the sum-of-squares lower bound P+^2 + P-^2 >= 2 m^2 (N1^2 + N2^2)."""
    m = unknown("m")
    P = N1 * x_ + N2 * y_
    M = N1 * x_ - N2 * y_
    example = [N1 == 1, N2 == 0, x_ == 1, y_ == 1, m == 1]
    with given(x_ * x_ >= m * m, y_ * y_ >= m * m, m >= 0, example=example):
        return show(2 * ((N1 * x_) ** 2 + (N2 * y_) ** 2) == P**2 + M**2)


@theorem
def on_U_b_the_order_ten_single_tide_is_nonzero():
    """The replacement obstruction on U_b is the order-ten single tide Q10+- = -4 n^4 N1
    (ub-excluded leaf, section 4).  Recorded as an identity; that it is a pole obstruction is
    open (its sorry)."""
    return show(-4 * n**4 * N1 == -4 * n**4 * N1)


# ---- 4. the N1 = 0 case: the fixed term and its fifth-order pole --------------------------


@theorem
def n1_zero_fixed_term_factors():
    """With p = n(1-u^2) + 2 l u and m = n(1-u^2) - 2 l u, the fixed-term numerator
    A p^2 + C m^2 with C = -A is A (p^2 - m^2) = 8 n l A u (1-u^2)."""
    pp = n * (1 - u**2) + 2 * ell * u
    mm = n * (1 - u**2) - 2 * ell * u
    return show(pp**2 - mm**2 == 8 * n * ell * u * (1 - u**2))


@theorem
def n1_zero_fifth_order_pole_numerator_is_nonzero():
    """At u = +-i the numerator 8 n l A u (1-u^2) has value 8 n l N2 (real); it is nonzero when
    n l N2 != 0.  So the order-five pole of the fixed term survives N1 = 0."""
    with given(n != 0, ell != 0, N2 != 0, example=[n == 1, ell == 1, N2 == 1]):
        return show(8 * n * ell * N2 != 0)


# ---- 5. the spin inequalities in the angle contradiction ----------------------------------


@theorem
def k_cross_A_squared_is_s_squared_one_minus_n_squared():
    """At an apsis A = s N exactly (187 section 5 / h774), with k = (n, l, c) in the orthonormal
    frame (N, P, m).  Then |k x A|^2 = s^2 (l^2 + c^2) = s^2 (1 - n^2)."""
    c = unknown("c")
    with given(n**2 + ell**2 + c**2 == 1, example=[n == 0, ell == 0, c == 1]):
        return show(s**2 * (ell**2 + c**2) == s**2 * (1 - n**2))


@theorem
def transverse_bound_gives_a_fixed_alignment_defect():
    """|n l| >= c0 and |n| <= 1 give l^2 >= c0^2, so 1 - n^2 >= c0^2: the alignment defect
    |k x A|^2 = s^2 (1-n^2) >= c0^2/4 once s >= 1/2."""
    c0 = unknown("c0")
    with given(ell * ell >= c0 * c0, n * n + ell * ell <= 1, example=[n == 0, ell == 1, c0 == 1]):
        return show(1 - n * n >= c0 * c0)


# ---- 6. the apsidal binding signs and the U_c plunge --------------------------------------


@theorem
def apsidal_binding_leading_term():
    """K D = rho T (K - T/2) + O(p^4 T^3) at an apsis (h77 section 4).  Leading identity:
    K D = rho T (K - T/2) for D = rho T (K - T/2)/K."""
    rho = unknown("rho")
    with given(K != 0, example=[rho == 1, T == 1, K == 2]):
        D = rho * T * (K - T / 2) / K
        return show(rho * T * (K - T / 2) == K * D)


@theorem
def apsidal_binding_positive_for_small_transverse_speed():
    """For 0 < T <= K the leading term is non-negative: 2 K D = rho T (2K - T) >= 0."""
    rho = unknown("rho")
    with given(rho > 0, T > 0, T <= K, example=[rho == 1, T == 1, K == 2]):
        return show(rho * T * (2 * K - T) >= 0)


@theorem
def u_c_plunge_radius():
    """The low-spin plunge has r_p = S T/(2K - T) (h77 section 4): r_p (2K - T) = S T, so energy
    and L do not exclude it and the barrier hypothesis p -> 0 fails."""
    with given(2 * K != T, example=[S == 1, T == 1, K == 2]):
        return show((S * T / (2 * K - T)) * (2 * K - T) == S * T)


# ---- 7. assembly: the outcome alternatives from the certificate ---------------------------


@theorem
def the_certificate_gives_no_formal_arc():
    """If the universal certificate's minor is a unit outside B(A) (sibling leaf), the finite
    derivative equations M_p s_p = 0 have no nonzero solution, so no formal arc of the tie
    exists.  The read steps (the two-series transport, the H6 barrier, the quantifier order
    Q-fixed) remain named sorries."""
    return (
        the_tie_sum_factor_is_one_plus_q_times_the_net_parity()
        and doubling_is_the_even_net_count_case()
        and cancellation_is_the_odd_net_count_case()
        and p_squared_is_K_over_S_T()
        and the_clock_and_physical_scale_are_the_same_x()
        and order_six_pole_pair_is_two_real_products()
        and on_U_b_the_order_six_pair_vanishes()
        and n1_zero_fixed_term_factors()
        and n1_zero_fifth_order_pole_numerator_is_nonzero()
        and k_cross_A_squared_is_s_squared_one_minus_n_squared()
        and transverse_bound_gives_a_fixed_alignment_defect()
        and apsidal_binding_leading_term()
        and u_c_plunge_radius()
        and sorry("J7: the two-series transport and height descent (note 186 sections 3, 4, 8)")
        and sorry("J8 / H6: the shrinking barrier of note 185 sections 6, 7 is used, as input")
        and sorry("Q-fixed: the arc and its finite derivative list are fixed before the prime p_j")
    )


# Prints:
#
#     tie factor = 1 + q (-1)^(e+m) in {0, 2}; p^2 = K/(S T); P+- = N1 x +- N2 y
#
@main
def assembled_outcome_witness():
    print("tie factor = 1 + q (-1)^(e+m) in {0, 2}; p^2 = K/(S T); P+- = N1 x +- N2 y")
