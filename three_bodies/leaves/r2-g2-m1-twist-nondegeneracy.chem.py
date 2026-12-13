"""Lemma r2-g2-m1-twist-nondegeneracy (serves g2-m1, kind computation).

See r2-g2-m1-twist-nondegeneracy.md.  Notation as in m1o-quadrupole-secular-classification and
r2-g2-m1-secular-level-set-floor:  T = Theta = h^2,  F = Phi level,  S = 10 + 12 T - F,
c = F + 5 + 3 T,  q(x) = 9 x^2 - S x + 15 T,  R3(x) = (6 x - c) q(x),  D = S^2 - 540 T,  u = sqrt D,
w = 4 F + 5 - 3 T = 3 c - S.  Roots: x_a = c / 6,  r_pm = (S pm u) / 18.
Circulation (F < Phi_s):  T_x = K(m) / sqrt(6 u),            m = (1 + w/u) / 2.
Libration   (F > Phi_s):  T_x = K(m) / sqrt(3 (w + u)),      m = 2 u / (w + u).

Dimensionless: s = S / s0, u1 = u / s0 (u1^2 = s^2 - 1), s0^2 = 540 T, kappa = sigma / s0,
sigma = 15 (1 + T), N = 3 kappa - 4 s + u1.

JOINS BY READING (no program checks them):
  J1. The averaged quadrupole flow is the model (m1o-quadrupole-secular-classification J1).
  J3. (x')^2 = 16 eps^2 R3(x): that note, checked there as an identity.  Not re-checked here.
  J4. A regular compact level component is one periodic orbit, with period the integral of dx/|x'|.
  J6'. The Legendre form: for e1 < e2 < e3,
         integral_{e1}^{e2} dx / sqrt((x-e1)(e2-x)(e3-x)) = 2 K(m) / sqrt(e3-e1),  m = (e2-e1)/(e3-e1),
       with K(m) = integral_0^{pi/2} dphi / sqrt(1 - m sin^2 phi).  Textbook, a `sorry` below.
  J7'. The series K(m) = (pi/2) sum a_n m^n, a_n = C(2n,n)^2 / 16^n, termwise differentiable on
       [0, 1).  Textbook, a `sorry` below.
  J8'. Planar: the first-order reduced map is g' -> g' - Dphi(G) + O(S^-3/2) (planar-slow-reduction
       section 8, a hand estimate there, not proved).
No float is used as proof.  Every number is exact.
"""

from fractions import Fraction as Q

from chemlean import *

x, T, F, s = unknown("x"), unknown("T"), unknown("F"), unknown("s")
u, k, N, m, Qk = unknown("u"), unknown("kappa"), unknown("N"), unknown("m"), unknown("Qk")


def S_of(T_, F_):
    return 10 + 12 * T_ - F_


def c_of(T_, F_):
    return F_ + 5 + 3 * T_


def q_of(x_, T_, F_):
    return 9 * x_**2 - S_of(T_, F_) * x_ + 15 * T_


def w_of(T_, F_):
    return 4 * F_ + 5 - 3 * T_


def D_of(T_, F_):
    return S_of(T_, F_) ** 2 - 540 * T_


# ---------------------------------------------------------------------------------------------
# 1.  The cubic, its roots and the closed forms of the period.
# ---------------------------------------------------------------------------------------------
@theorem
def sum_of_c_and_S_is_constant():
    """c + S = 15 (1 + T): F cancels.  So the level enters the cubic only through c = F + 5 + 3T."""
    return c_of(T, F) + S_of(T, F) == 15 * (1 + T)


@theorem
def w_is_three_c_minus_S():
    """w = 4 F + 5 - 3 T = 3 c - S = 3 sigma - 4 S, sigma = 15 (1 + T)."""
    return w_of(T, F) == 3 * c_of(T, F) - S_of(T, F) and w_of(T, F) == 45 * (1 + T) - 4 * S_of(T, F)


@theorem
def cubic_leading_coefficient_is_54():
    """R3 = (6x - c) q has leading coefficient 6 * 9 = 54, and R3(1) = -(F - Phi_s)^2 / ... see below."""
    lead = (6 * x - c_of(T, F)) * q_of(x, T, F)
    return lead == 54 * x**3 - (6 * S_of(T, F) + 9 * c_of(T, F)) * x**2 + (c_of(T, F) * S_of(T, F) + 90 * T) * x - 15 * T * c_of(T, F)


@theorem
def q_at_one_and_xa_at_one_have_the_sign_of_F_minus_Phi_s():
    """q(1) = F - Phi_s and 6 (x_a - 1) = F - Phi_s, with Phi_s = 1 - 3 T.  So F < Phi_s puts 1
    between the roots of q and below x_a (circulation), and F > Phi_s puts x_a above 1 (libration)."""
    return q_of(1, T, F) == F - (1 - 3 * T) and c_of(T, F) - 6 == F - (1 - 3 * T)


@theorem
def roots_of_q_are_S_pm_u_over_18():
    """If u^2 = D then q((S + u)/18) = 0 and q((S - u)/18) = 0."""
    S = S_of(T, F)
    with given(u * u == D_of(T, F)):
        a = show(q_of((S + u) / 18, T, F) == 0)
        b = show(q_of((S - u) / 18, T, F) == 0)
        return a and b


@theorem
def root_gaps_in_terms_of_w_and_u():
    """With x_a = c/6, r_- = (S - u)/18, r_+ = (S + u)/18:
    r_+ - r_- = u/9, x_a - r_- = (w + u)/18, r_+ - x_a = (u - w)/18, hence
    54 (r_+ - r_-) = 6 u and 54 (x_a - r_-) = 3 (w + u)."""
    S, c, w = S_of(T, F), c_of(T, F), w_of(T, F)
    xa, rm, rp = c / 6, (S - u) / 18, (S + u) / 18
    return (
        rp - rm == u / 9
        and xa - rm == (w + u) / 18
        and rp - xa == (u - w) / 18
        and 54 * (rp - rm) == 6 * u
        and 54 * (xa - rm) == 3 * (w + u)
    )


@theorem
def discriminant_identity():
    """w^2 - D = 15 (F - Phi_p)(F - Phi_s), Phi_p = 3 T - 5, Phi_s = 1 - 3 T.  So |w| < u strictly
    for Phi_p < F < Phi_s (circulation, 0 < m < 1) and w > u (when w > 0) for F > Phi_s (libration)."""
    return w_of(T, F) ** 2 - D_of(T, F) == 15 * (F - (3 * T - 5)) * (F - (1 - 3 * T))


@theorem
def ends_of_the_circulation_branch():
    """At F = Phi_p: w = -(15 - 9 T) and D = (15 - 9 T)^2 (so m = 0, the coplanar pole).
    At F = Phi_s: w = 9 - 15 T and D = (9 - 15 T)^2 (so m = 1 if 15 T < 9, m = 0 if 15 T > 9)."""
    Fp, Fs = 3 * T - 5, 1 - 3 * T
    return (
        w_of(T, Fp) == -(15 - 9 * T)
        and D_of(T, Fp) == (15 - 9 * T) ** 2
        and w_of(T, Fs) == 9 - 15 * T
        and D_of(T, Fs) == (9 - 15 * T) ** 2
    )


@theorem
def kozai_level_is_where_D_vanishes():
    """D = 0 at S = s0 with s0^2 = 540 T.  S(Phi_s) = 9 + 15 T and (9 + 15 T)^2 - 540 T = (9 - 15 T)^2 >= 0,
    so S(Phi_s) >= s0, with equality only at T = 3/5.  (D > 0 on F < Phi_s: S > 9 + 15 T.)"""
    return (9 + 15 * T) ** 2 - 540 * T == (9 - 15 * T) ** 2


@theorem
def libration_roots_lie_below_one():
    """For T < 3/5 and F > Phi_s the midpoint S/18 of the roots of q is below 1 because S < 9 + 15 T < 18.
    With q(1) > 0 this puts both roots of q below 1, so the orbit range (r_-, r_+) is inside x <= 1."""
    with given(T > 0, 5 * T < 3, F > 1 - 3 * T):
        return show(S_of(T, F) < 18)


# ---------------------------------------------------------------------------------------------
# 2.  Reduction to s, u1:  the derivative identities used in the monotonicity proofs.
# ---------------------------------------------------------------------------------------------
@theorem
def circulation_modulus_derivative_numerator():
    """m = (1 + (3 kappa - 4 s)/u1)/2, u1^2 = s^2 - 1:  the numerator of dm/ds is
    -[4 (s^2 - 1) + s (3 kappa - 4 s)] = -(3 kappa s - 4)."""
    with given(u * u == s**2 - 1):
        return show(4 * (s**2 - 1) + s * (3 * k - 4 * s) == 3 * k * s - 4)


@theorem
def circulation_case_B_margin():
    """With 1 - m = (u1 - 3 kappa + 4 s)/(2 u1):  s (u1 - 3 kappa + 4 s) - (4 - 3 kappa s) = s u1 + 4 u1^2,
    which is positive.  This is the whole content of the case 3 kappa s < 4."""
    with given(u * u == s**2 - 1):
        return show(s * (u - 3 * k + 4 * s) - (4 - 3 * k * s) == s * u + 4 * u * u)


@theorem
def libration_modulus_derivative_numerator():
    """m = 2 u1/N, N = 3 kappa - 4 s + u1, du1/ds = s/u1, dN/ds = -4 + s/u1.  Then
    u1 (u1' N - u1 N') = s N - u1 (s - 4 u1) = s N + 4 u1^2 - s u1, and this is A = 3 kappa s - 4."""
    with given(u * u == s**2 - 1):
        lhs = s * (3 * k - 4 * s + u) - u * (s - 4 * u)
        return show(lhs == 3 * k * s - 4)


@theorem
def libration_A_decomposition():
    """A = 3 kappa s - 4 = s N - s u1 + 4 u1^2  (N = 3 kappa - 4 s + u1, u1^2 = s^2 - 1)."""
    with given(u * u == s**2 - 1):
        return show(3 * k * s - 4 == s * (3 * k - 4 * s + u) - s * u + 4 * u * u)


@theorem
def libration_final_identity():
    """With A = 3 kappa s - 4, N = 3 kappa - 4 s + u1, m N = 2 u1 and u1^2 = s^2 - 1:

        4 A Q + N (4 u1 - s) = N * ( s (4 Q (1 - m/2) - 1) + N m (4 Q m + 2) ).

    Q is any number (it stands for K'(m)/K(m)).  This is the identity that turns the sign of
    d ln T / d s into a sum of terms each positive once 4 Q (1 - m/2) >= 1 and Q >= 0."""
    A = 3 * k * s - 4
    Nn = 3 * k - 4 * s + u
    with given(u * u == s**2 - 1, m * Nn == 2 * u):
        lhs = 4 * A * Qk + Nn * (4 * u - s)
        rhs = Nn * (s * (4 * Qk * (1 - m / 2) - 1) + Nn * m * (4 * Qk * m + 2))
        return show(lhs == rhs)


# ---------------------------------------------------------------------------------------------
# 3.  The series for K and the two inequalities  K' >= K/4  (not needed)  and  (4 - 2m) K' >= K.
# ---------------------------------------------------------------------------------------------
def a_coeff(n):
    from math import comb

    return Q(comb(2 * n, n) ** 2, 16**n)


@theorem
def coefficient_ratio_of_K():
    """a_{n+1} / a_n = (2n+1)^2 / (4 (n+1)^2), checked for n = 0..60 exactly, and as
    C(2n+2,n+1)/C(2n,n) = 2 (2n+1)/(n+1)."""
    ok = all(a_coeff(n + 1) / a_coeff(n) == Q((2 * n + 1) ** 2, 4 * (n + 1) ** 2) for n in range(61))
    return ok and sorry("the ratio for every n: C(2n+2, n+1) (n+1)^2 = 2 (2n+1)(n+1) C(2n, n) ... a one-line factorial identity")


@theorem
def coefficient_inequality_for_4Kprime_over_K():
    """Coefficient of m^n in (4 - 2m) K' - K is (pi/2) a_n ((2n+1)^2/(n+1) - 2 n - 1) = (pi/2) a_n n (2n+1)/(n+1) >= 0."""
    n = unknown("n")
    with given(n >= 0):
        a = show((2 * n + 1) ** 2 - (2 * n + 1) * (n + 1) == n * (2 * n + 1))
        b = show(n * (2 * n + 1) >= 0)
        return a and b


@theorem
def termwise_form_of_the_series_step():
    """4 (n+1) a_{n+1} - 2 n a_n - a_n = a_n (2n+1)^2/(n+1) - (2n+1) a_n.  Exact for n = 0..60."""
    return all(
        4 * (n + 1) * a_coeff(n + 1) - 2 * n * a_coeff(n) - a_coeff(n)
        == a_coeff(n) * Q(n * (2 * n + 1), n + 1)
        for n in range(61)
    )


@theorem
def K_prime_over_K_is_at_least_a_quarter_and_the_dyadic_form():
    """4 (n+1) a_{n+1} - a_n = a_n ((2n+1)^2/(n+1) - 1) >= 0, and = 0 only for n = 0 (so K'/K >= 1/4)."""
    return all(4 * (n + 1) * a_coeff(n + 1) - a_coeff(n) >= 0 for n in range(61)) and sorry(
        "the same for every n: (2n+1)^2 - (n+1) = 4n^2 + 3n >= 0"
    )


@theorem
def textbook_legendre_and_series_for_K():
    """J6' and J7'."""
    return sorry("Legendre form of the complete elliptic integral of the first kind, and its binomial series: textbook, unread")


@theorem
def level_curve_is_one_orbit_and_period_is_the_quadrature():
    """J4 (also in the secular note and in r2-g2-m1-secular-level-set-floor)."""
    return sorry("regular compact level component of a 1-dof flow is one orbit; period = integral of dx/|x'| : textbook")


# ---------------------------------------------------------------------------------------------
# 4.  Uniform ranges used for the explicit lower bounds.
# ---------------------------------------------------------------------------------------------
@theorem
def circulation_lower_bound_uses_S_below_24():
    """S = 10 + 12 T - F < 10 + 12 T - (3 T - 5) = 15 + 9 T < 24 on circulation (F > Phi_p, T < 1)."""
    with given(T < 1, T > 0, F > 3 * T - 5):
        return show(S_of(T, F) < 24)


@theorem
def libration_lower_bound_uses_w_below_45():
    """w = 4 F + 5 - 3 T < 45 when F < 10 and T > 0.  F < Phi_K = Phi_s + 9 (1 - x*)^2 <= 10."""
    with given(T > 0, F < 10):
        return show(w_of(T, F) < 45)


# ---------------------------------------------------------------------------------------------
# 5.  Planar excursion twist: the swept angle of one outer Kepler leg.
# ---------------------------------------------------------------------------------------------
y, M0, SS, c0 = unknown("y"), unknown("M0"), unknown("SS"), unknown("c0")


@theorem
def swept_angle_monotonicity_numerator():
    """With b = 1/(M0 SS), d = (2 M0 - c0)/(M0^2 SS), y = ell^2, w^2 = (1 - b y)^2/(1 - d y):
    dw^2/dy has the sign of (d - 2 b) + b d y, and  M0^3 SS^2 * ((d - 2b) + b d y)
    = -(M0 SS c0 - y (2 M0 - c0)).  Cleared of the denominators:
        d M0^3 SS^2 = (2 M0 - c0) M0 SS,  b M0^3 SS^2 = M0^2 SS,  b d M0^3 SS^2 = 2 M0 - c0."""
    return (2 * M0 - c0) * M0 * SS - 2 * M0**2 * SS + (2 * M0 - c0) * y == -(M0 * SS * c0 - y * (2 * M0 - c0))


@theorem
def swept_angle_increases_while_ell_squared_is_small():
    """If 0 < y, 0 < c0 < M0 and 2 M0 y < M0 SS c0 (that is y < SS c0 / 2) then M0 SS c0 - y (2 M0 - c0) > 0."""
    with given(M0 > 0, SS > 0, c0 > 0, c0 < M0, y > 0, 2 * y < SS * c0):
        t1 = y * (2 * M0 - c0) < 2 * M0 * y
        return show(M0 * SS * c0 - y * (2 * M0 - c0) > 0, using=[t1])


@theorem
def energy_and_crossing_speed_relation():
    """c0 := 2 eps_o SS + 2 M0 and c := SS R'^2 at the crossing give c = c0 - ell^2/SS, since
    R'^2 = 2 (eps_o + M0/SS) - ell^2/SS^2.  Cleared:  SS * (2 (eps_o + M0/SS) - ell^2/SS^2) = c0 - ell^2/SS."""
    eo, ell2 = unknown("eps_o"), unknown("ell2")
    with given(SS > 0):
        lhs = SS * (2 * eo + 2 * M0 / SS - ell2 / SS**2)
        return show(lhs == 2 * eo * SS + 2 * M0 - ell2 / SS)


@theorem
def planar_frozen_hamiltonian_is_a_saddle_in_X_Y():
    """e^2 (1 + 5 cos 2g') = 6 X^2 - 4 Y^2 for X = e cos g', Y = e sin g'.  With cos 2g' = cos^2 - sin^2
    and cos^2 + sin^2 = 1 (cc + ss = 1):  (X^2 + Y^2)(1 + 5 (cc - ss)) = 6 X^2 - 4 Y^2 when X^2 = e2 cc, Y^2 = e2 ss."""
    e2, cc, ss = unknown("e2"), unknown("cc"), unknown("ss")
    with given(cc + ss == 1):
        return show(e2 * (1 + 5 * (cc - ss)) == 6 * (e2 * cc) - 4 * (e2 * ss))


@theorem
def planar_average_of_the_tide():
    """Planar, Y in the orbit plane, N = normal. With principal values (1 + 4 e^2)/2 along e_vec, (1 - e^2)/2
    across it in the plane, 0 along N (a = 1), tr = (2 + 3 e^2)/2:
        -(1/2)(3 Y.M2.Y - tr) = -(1/4)[1 + (3/2) e^2 + (15/2) e^2 cos 2 g']  (cos^2 g' = (1 + cos 2g')/2).
    Checked as a polynomial identity in (e2, C) with C = cos 2 g'."""
    e2, C = unknown("e2"), unknown("C")
    cg2 = (1 + C) / 2
    sg2 = (1 - C) / 2
    YMY = ((1 + 4 * e2) * cg2 + (1 - e2) * sg2) / 2
    tr = (2 + 3 * e2) / 2
    return -(3 * YMY - tr) / 2 == -(1 + 3 * e2 / 2 + 15 * e2 * C / 2) / 4


@theorem
def planar_secular_levels_cross_the_collision_circle():
    """In (G, g') the planar frozen level  (1 - G^2)(1 + 5 cos 2g') = C0 has, for 0 < C0 < 6, the point
    G = 0 on it at cos 2g' = (C0 - 1)/5, and G = +-G_max at g' = 0 with 6 (1 - G_max^2) = C0.
    So it is a closed curve around (0, 0) that meets G = 0 (e = 1).  Exact sample C0 = 3: G_max^2 = 1/2."""
    C0 = Q(3)
    gmax2 = 1 - C0 / 6
    return gmax2 == Q(1, 2) and (1 - 0) * (1 + 5 * ((C0 - 1) / 5)) == C0


@theorem
def three_unshown_joins_of_the_planar_reading():
    """J8': first-order reduced planar map (planar-slow-reduction section 8, hand estimate)."""
    return sorry("g'_1 = g'_0 - Dphi(G_0) + O(S^-3/2): hand estimate of r2-g2-m1-planar-slow-reduction, section 8, not proved")
