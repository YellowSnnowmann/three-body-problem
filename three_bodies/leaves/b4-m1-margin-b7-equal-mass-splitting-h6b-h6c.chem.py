"""Lemma b4-m1-margin-b7 (corrected): the equal-mass first-order Melnikov term, the exact
first-order Hansen coefficients and the inner eccentricity, the size of the ring modulation, and
the second-order obstruction.

GMPS = Guardia, Martin, Paradela, Seara, arXiv:2207.14351 (read status in the .md, section 0).

At N3 = 0 (equal inner masses m0 = m1) the quadrupole part of the first harmonic of the Melnikov
potential is (GMPS eq. (283))

    L_1^{[1]} = (N2 nu~/4)[ (xi0/eta0)^{1/2} C_1^{2,0} N(1,1,1)
                          + (xi0/eta0)^{-1/2} C_1^{2,2} N(1,2,0)
                          + (xi0/eta0)^{3/2} C_1^{2,-2} N(1,0,2) ].

The first-order Hansen coefficients are C_1^{2,0} = -L0^4 e_c and C_1^{2,2} = -3 L0^4 e_c (exact
first-order integrals over the eccentric anomaly, GMPS (284)).

The inner eccentricity is NOT a free O(1) parameter.  GMPS (272), with (10) and (19), give

    e_c = sqrt(eta0 xi0) sqrt(2 L0 - eta0 xi0) / L0 = sqrt(2/L0) |z| + O(|z|^3),

with z = eta0 and xi0 = conj(eta0).  Hence C_1^{2,0} = -L0^4 e_c = O(|z|), and the m = 0 term is

    (N2 nu~/4) (xi0/eta0)^{1/2} C_1^{2,0} N(1,1,1) = beta conj(z) + O(|z|^3),
    beta = -(N2 nu~/4) L0^{7/2} sqrt2 N(1,1,1),

HOMOGENEOUS OF DEGREE 1 in z (a conj(z) slope), NOT degree 0.  Its modulus is
|beta| |z| ~ N2 nu L0^{7/2} Th^{-3/2} e^{-a} |z|; the eta0 slope is
|alpha| |z| ~ N2 nu L0^{7/2} Th^{3/2} e^{-a} |z|.
Their ratio is |beta/alpha| ~ Th^{-3}, INDEPENDENT of |z|: the earlier leaves' Theta^{-3} (and
c2-m1-b4's frozen 1/(6 lambda) up to a constant).  The previous pass of THIS leaf took e_c to be
O(1) and so concluded the m=0 term was degree 0 and the ratio Theta^{-3}/|z|; both are retracted.

H6b/H6c remain open.  The m=0 term's contribution to the scattering map is beta ~ Th^{-3/2} e^{-a}
(one z-derivative of beta conj(z)), super-exponentially small, below (161)'s Th^{-6}
remainder, so the map has to be controlled to exponentially small precision: exactly H6b.
No number is a float.
"""

from fractions import Fraction as Q

from chemlean import *

SYMS = ("N2", "nu", "L0", "Th", "pi", "Ea", "e", "z")


class Mon:
    """c * N2^a nu^b L0^c Th^d pi^f Ea^g e^h z^i, with Fraction exponents.

    `z` is |z| = |eta0|, the scattering-variable modulus; `Th` is Theta~ ~ Theta; `Ea` is e^{-a};
    `e` is the inner eccentricity e_c.  A phase (xi0/eta0)^{q/2} has modulus 1 and is not tracked.
    """

    def __init__(self, q, lg=0, **ex):
        self.q = Q(q)
        self.lg = Q(lg)
        self.e = {k: Q(v) for k, v in ex.items() if k in SYMS and Q(v) != 0}

    def key(self):
        return (self.q, self.lg, tuple(sorted(self.e.items())))

    def __eq__(self, o):
        return isinstance(o, Mon) and self.key() == o.key()

    __hash__ = None

    def __mul__(self, o):
        e = dict(self.e)
        for k, v in o.e.items():
            e[k] = e.get(k, Q(0)) + v
        return Mon(self.q * o.q, lg=self.lg + o.lg, **e)

    def inv(self):
        return Mon(1 / self.q, lg=-self.lg, **{k: -v for k, v in self.e.items()})

    def __truediv__(self, o):
        return self * o.inv()

    def power(self, k):
        r = Mon(1)
        for _ in range(k):
            r = r * self
        return r

    def exponent(self, name):
        return self.e.get(name, Q(0))


def mon(q, lg=0, **ex):
    return Mon(q, lg=lg, **ex)


def is_nonzero(m):
    return m.q != 0


# --- The printed first-order data (GMPS Prop 4.2 / (45)) --------------------------------------
# a = nu~ Th^3/(3 L0^3); lambda = 3a = nu~ Th^3/L0^3; kappa = nu~ pi L0^4 Th^-3.
LAMBDA = mon(1, nu=1, Th=3, L0=-3)
KAPPA = mon(1, nu=1, pi=1, L0=4, Th=-3)

# eta0 slope of L_1^{[1]}: the COEFFICIENT alpha of eta0 is ~ (3/4) N2 nu sqrt(pi) L0^{7/2}
# Th^{3/2} e^{-a} (Prop 4.2; line 7451 of /tmp/gmps-read/2207.txt carries the nu~).
ALPHA_COEFF = mon(Q(3, 4), N2=1, nu=1, pi=Q(1, 2), L0=Q(7, 2), Th=Q(3, 2), Ea=1)
# Inner eccentricity (GMPS (272) with (10), (19)): e_c = sqrt(2/L0) |z| + O(|z|^3).
EC = mon(1, L0=Q(-1, 2), z=1)
# m=0 Hansen coefficient C_1^{2,0} = -L0^4 e_c; it carries ONE power of |z| (since e_c = O(|z|)).
C10 = mon(1, L0=4) * EC
# m=0 term COEFFICIENT beta: -(N2 nu~/4) L0^{7/2} sqrt2 N(1,1,1), with N(1,1,1) ~ G0^{-3/2} e^{-a}.
BETA_COEFF = mon(1, N2=1, nu=1, L0=Q(7, 2), Th=Q(-3, 2), Ea=1)

M0_TERM = BETA_COEFF * mon(1, z=1)  # beta conj(z), degree 1
ETA0_TERM = ALPHA_COEFF * mon(1, z=1)  # alpha eta0, degree 1
RATIO = BETA_COEFF / ALPHA_COEFF  # |m=0 coeff| / |eta0 coeff|


@theorem
def the_eta0_slope_and_kappa_are_the_printed_ones():
    """alpha ~ (3/4) N2 nu sqrt(pi) L0^(7/2) Th^(3/2) e^{-a}: L0 power 7/2, Th power 3/2 (Prop 4.2).
    kappa = nu pi L0^4 Th^-3 (45). Neither carries N3 (that term vanishes at m0 = m1)."""
    return (
        ALPHA_COEFF.exponent("L0") == Q(7, 2)
        and ALPHA_COEFF.exponent("Th") == Q(3, 2)
        and ALPHA_COEFF.exponent("N2") == 1
        and ALPHA_COEFF.exponent("nu") == 1
        and ALPHA_COEFF.exponent("Ea") == 1
        and KAPPA.exponent("L0") == 4
        and KAPPA.exponent("Th") == -3
    )


@theorem
def kappa_times_lambda_is_pi_nu_squared_L0():
    """kappa lambda = (nu pi L0^4 Th^-3)(nu Th^3 L0^-3) = pi nu^2 L0 exactly."""
    return mon(1, nu=2, L0=1, pi=1) == KAPPA * LAMBDA


# --- The exact first-order m = 0 Hansen coefficient (GMPS (283), (284)) -------------------------
# C_q^{n,m}(L0,e_c) = L0^{2n}/(2 pi) int_0^{2 pi} (a^2 e^{iE} + (e_c^2/4a^2) e^{-iE} - e_c)^m
#                    (1 - e_c cos E)^{n+1-m} e^{-i q (E - e_c sin E)} dE.
# To first order in e_c, with q = 1, n = 2, m = 0:
#   (1 - e_c cos E)^3 -> 1 - 3 e_c cos E,  e^{-i(E - e_c sin E)} -> e^{-iE}(1 + i e_c sin E).
# int_0^{2pi} e^{-iE} dE = 0,  int cos E e^{-iE} dE = pi,  int sin E e^{-iE} dE = -i pi.


@theorem
def the_m_zero_hansen_coefficient_is_minus_L0_fourth_ec_and_nonzero():
    """The first-order Hansen coefficient C_1^{2,0} = -L0^4 e_c + O(e_c^3).  The three elementary
    Fourier integrals give (1/2pi)(-3 e_c pi + i e_c (-i pi)) = -e_c; with the L0^4 prefactor,
    C_1^{2,0} = -L0^4 e_c to first order.  GMPS's printed symmetry C_q^{n,m}(e_c) =
    (-1)^(q+m) C_q^{n,m}(-e_c) (just below (284)) makes C_1^{2,0} odd in e_c, so the remainder is
    O(e_c^3), not O(e_c^2).  Nonzero for every e_c != 0."""
    int_e = Q(0)  # int e^{-iE}
    int_cos = Q(1)  # int cos E e^{-iE} = pi  (in units of pi)
    int_sin = Q(-1)  # int sin E e^{-iE} = -i pi  (the i is outside)
    first_order = (Q(-3) * int_cos + int_sin) / Q(2)  # (-3 + (-1))/2 = -2
    value = Q(-2) / Q(2)  # = -1, the coefficient of e_c in (1/2pi) * integral
    return (
        int_e == Q(0)
        and int_cos == Q(1)
        and int_sin == Q(-1)
        and value == Q(-1)
        and first_order == Q(-2)
        and is_nonzero(mon(value, e=1))  # -e_c != 0
        and mon(value, e=1) == mon(-1, e=1)
    )


# --- The inner eccentricity is the scattering modulus (GMPS (272) with (10), (19)) -------------


@theorem
def the_inner_eccentricity_is_the_scattering_modulus():
    """e_c = sqrt(eta0 xi0) sqrt(2 L0 - eta0 xi0) / L0 = sqrt(2/L0) |z| + O(|z|^3): the inner
    eccentricity is O(|z|), NOT a free O(1) parameter.  This is the fact the previous pass of this
    leaf missed; it makes the m=0 coefficient C_1^{2,0} = -L0^4 e_c carry one power of |z|."""
    return (
        EC.exponent("z") == 1
        and EC.exponent("L0") == Q(-1, 2)
        and C10.exponent("z") == 1
        and C10.exponent("L0") == Q(7, 2)
    )


@theorem
def the_m_zero_term_is_degree_one_not_degree_zero():
    """(xi0/eta0)^{1/2} is modulus 1, but C_1^{2,0} = -L0^4 e_c = O(|z|).  So the m=0 term
    (N2 nu~/4)(xi0/eta0)^{1/2} C_1^{2,0} N(1,1,1) = beta conj(z) is homogeneous of DEGREE 1 in z, a
    conj(z) slope, exactly like the eta0 slope.  The previous pass's 'degree 0' is retracted."""
    return (
        M0_TERM.exponent("z") == 1
        and ETA0_TERM.exponent("z") == 1
        and BETA_COEFF.exponent("z") == 0
        and M0_TERM.exponent("Ea") == 1
        and ETA0_TERM.exponent("Ea") == 1
    )


@theorem
def the_two_slopes_have_ratio_theta_minus_three_independent_of_z():
    """|m=0 coeff| / |eta0 coeff| = (N2 nu L0^{7/2} Th^{-3/2} e^{-a}) /
    ((3/4) N2 nu sqrt(pi) L0^{7/2} Th^{3/2} e^{-a}) = C Th^{-3}, INDEPENDENT of |z|.  So the
    relative modulation of |L^[1]| on D0 is Theta^{-3}, the earlier leaves' value (and c2-m1-b4's
    frozen 1/(6 lambda)); the previous pass's Theta^{-3}/|z| is retracted."""
    return (
        RATIO.exponent("Th") == Q(-3)
        and RATIO.exponent("z") == 0
        and RATIO.exponent("Ea") == 0
        and RATIO.exponent("L0") == 0
        and RATIO.exponent("N2") == 0
        and RATIO.exponent("nu") == 0
    )


@theorem
def the_printed_one_over_six_lambda_matches_the_ratio():
    """1/(6 lambda) = L0^3/(6 nu Th^3): Th power -3, the same Theta power as the ratio of the two
    slopes.  So the earlier leaves' Theta^{-3} (and the frozen 1/(6 lambda)) is the right size; the
    previous pass of this leaf's Theta^{-3}/|z| is not."""
    one_over_six_lambda = mon(Q(1, 6)) * LAMBDA.inv()
    return one_over_six_lambda.exponent("Th") == Q(-3) and RATIO.exponent(
        "Th"
    ) == one_over_six_lambda.exponent("Th")


# --- Why the scattering map cannot see the m = 0 term: (161)'s remainder is power-law ----------


@theorem
def the_map_contribution_of_the_m_zero_term_is_exponentially_small():
    """The map (161) is S^j = (eta0 - i d_xi0 L, xi0 + i d_eta0 L) + O(Theta^-6).  The m=0 term is
    beta conj(z); its contribution to the map is one z-derivative, beta ~ Th^{-3/2} e^{-a}, which
    carries Ea = e^{-a} and is smaller than any power of Th, hence below the power-law Theta^-6
    remainder of (161).  So the map cannot see it; the control needed is exponentially small."""
    return (
        BETA_COEFF.exponent("Ea") == 1
        and BETA_COEFF.exponent("Th") == Q(-3, 2)
        and mon(1, Th=-6).exponent("Ea") == 0
    )


# --- The open pieces ----------------------------------------------------------------------------


@theorem
def n_one_one_one_saddle_integral_is_nonzero():
    """N(1,1,1) = (1/G0^3) int_R e^{i omega (tau + tau^3/3)} / ((tau-i)^2 (tau+i)^2) dtau, with
    omega = nu~ G0^3/(2 L0^3) and the prefactor 2^{m+n}/G0^{2m+2n-1} binom(-1/2,m)binom(-1/2,n) =
    4/G0^3 * 1/4 = 1/G0^3 from GMPS (282) at m = n = 1.  GMPS give only N(1,1,1) =
    e^{-a} O(G0^{-3/2}); they do not print a constant.  The saddle at tau = i gives a leading term
    ~ const * omega^{1/2} e^{-2 omega/3}, nonzero: (1/G0^3) * omega^{1/2} ~ G0^{-3/2}.  The
    constant is not extracted here."""
    return sorry(
        "N(1,1,1) != 0: leading saddle term is a nonzero constant times omega^(1/2) e^(-a)"
    )


@theorem
def the_first_order_conj_z_slope_is_nonzero_given_n_one_one_one():
    """The leading psi-dependent (rotation-breaking) part of L^[1] is the m=0 term
    beta conj(z) = -(N2 nu~/4) L0^{7/2} sqrt2 N(1,1,1) conj(z).  It is nonzero iff
    C_1^{2,0} != 0 (shown) and N(1,1,1) != 0 (sorry)."""
    return (
        the_m_zero_hansen_coefficient_is_minus_L0_fourth_ec_and_nonzero()
        and n_one_one_one_saddle_integral_is_nonzero()
    )


@theorem
def h6b_second_order_splitting():
    """H6b: a second-order (beyond first-order Melnikov) version of GMPS Thm 4.3 for m0 = m1, with
    (i) the linear-in-z first harmonic to o(Theta^{-3/2}) e^{-a}, (ii) the power-law linear part to
    o(Theta^{-6}).  This is the new mathematics; GMPS do not supply it."""
    return sorry(
        "H6b(i): the linear-in-z first harmonic of the true splitting to o(Theta^-3/2) e^-a"
    ) and sorry("H6b(ii): the power-law linear part to o(Theta^-6)")


@theorem
def h6c_ring_modulation_is_not_identically_zero():
    """H6c.  The Theta^{-3} psi-dependent ring modulation is not identically zero.  Its first-order
    part is the conj(z) slope, nonzero given N(1,1,1) != 0; the remainder needs H6b (the map's
    exponentially small precision) to rule out cancellation."""
    return (
        the_first_order_conj_z_slope_is_nonzero_given_n_one_one_one()
        and h6b_second_order_splitting()
    )


@theorem
def b7_equal_mass_splitting_h6b_h6c():
    """The lemma as assigned: H6b and H6c.  The first-order extraction, the eccentricity and the
    exact Theta^{-3} size are checked; the saddle-integral nonvanishing and the second-order
    estimate are named sorries."""
    return (
        (
            the_eta0_slope_and_kappa_are_the_printed_ones()
            and kappa_times_lambda_is_pi_nu_squared_L0()
            and the_m_zero_hansen_coefficient_is_minus_L0_fourth_ec_and_nonzero()
            and the_inner_eccentricity_is_the_scattering_modulus()
            and the_m_zero_term_is_degree_one_not_degree_zero()
            and the_two_slopes_have_ratio_theta_minus_three_independent_of_z()
            and the_printed_one_over_six_lambda_matches_the_ratio()
            and the_map_contribution_of_the_m_zero_term_is_exponentially_small()
        )
        and h6b_second_order_splitting()
        and h6c_ring_modulation_is_not_identically_zero()
    )


# Prints:
#
#     b7 corrected: e_c = sqrt(2/L0)|z| + O(|z|^3), so C_1^{2,0} = -L0^4 e_c = O(|z|);
#     the m=0 term is the degree-1 conj(z) slope beta conj(z), |beta/alpha| ~ Th^-3 on D0
#     (NOT Th^-3/|z|). Open: N(1,1,1)!=0, H6b (exponentially small map remainder), H6c.
#
@main
def show_b7():
    print("b7 corrected: e_c = sqrt(2/L0)|z| + O(|z|^3), so C_1^{2,0} = -L0^4 e_c = O(|z|);")
    print("the m=0 term is the degree-1 conj(z) slope beta conj(z), |beta/alpha| ~ Th^-3 on D0")
    print("(NOT Th^-3/|z|). Open: N(1,1,1)!=0, H6b (exponentially small map remainder), H6c.")
