"""Exact algebra beside b4-p-parabolic-b5-exact-arithmetic-exclusion.md.

Residuals p-parabolic-r24 (Prop W), r25 (N2), r26 (LATER), r27 (Theorem D
exceptions are real), r90 (the first-return defect).

Checked here in exact arithmetic, no float:

  1. The tidal constant of Prop W.  The dipole cancels (m1 beta1 + m2 beta2 = 0),
     the leading coefficient is K = (1 + m3/m) m, the second moment
     sum_i m_i beta_i^2 is the inner reduced mass mu, and the Taylor bound
     (1/2)(12)(16) = 96 gives |T| <= 96 (K mu / m) a^2 / R^4.  With the power rule
     for the two integrals this gives the explicit work bound
     |D| <= C_W / S^2, C_W = 192 (K mu / m) a^2 (1/3 + 2H/7).
  2. Theorem D.  D = N/(b2 d q) with N = b2 n p - a2 d q; a nonzero N is at
     least 1, so |D| >= 1/(b2 d q); if C_W b2 d q < S^2 this contradicts the
     work bound, so Delta != 0.  For w = u^2 this is exactly "2 K S is not a
     rational square"; 12 is not one (3-adic).
  3. The exceptions are real (r27), now as a full statement: for every rational
     S the state w = 2K/S is rational with D = 0, so the D = 0 locus is exactly
     the rational curve {w = 2K/S};
     and the rational-speed locus 2 K S a rational square is exactly S = b2 t^2/a2.
  4. N2, the circular case (NEW).  For a circular inner pair with rational data
     and a rational outer direction e, the S^-2 coefficient
     d_4 = (K mu a^2/(2m))(1 - 3 (s.e)^2/(m a)) is NEVER zero.  The proof is the
     Gram determinant of the rational vectors q, s, e: it equals
     18 g^6/kappa^2 - 3 g^2 (q.e)^2 and must be a rational square, which forces
     H^2 + 3 G^2 = 18 with H, G rational, and 18 = 2 3^2 is not a sum x^2+3y^2
     of rational squares (a 2-adic parity obstruction).  So the magic-angle
     stratum {d_4 = 0} is empty on the rational circular family.
  5. N2, the eccentric in-plane stratum.  The magic angle is
     cos^2 phi = (6 eps^2 - 1)/(15 eps^2); it is nonempty over the reals
     (eps^2 = 1/3 gives cos^2 phi = 1/5) but a rational e needs a Pythagorean
     (cos phi, sin phi), and a rational A with |A|^2 = eps^2 needs eps^2 to be a
     sum of three rational squares.  Both are exact Diophantine conditions.
  6. The exact first-return identity of r90.  c Theta = J(d) - J(d2), a regrouping
     of the conserved total energy; the passage term is a definition.

Named sorries: W (the dynamical joins), N2 (the d_4 = 0 stratum for the eccentric
case), LATER (later crossings), and the r90 inputs J-E, J-PAR, H-conv, PASS, L-exp.

Joins by reading (no program checks them): H16 (note 16 sections 1, 2, 8), the
Jacobi form of the outer acceleration (J1), the second-derivative bound
|D^2 g| <= 12/|x|^4 (J2), the power rule of calculus, the 2-adic parity lemma
(X^2 + 3 Y^2 = 18 has no rational solution), and the m1 leaf for the leg bound.
Sources and read status are in the markdown.  No float is used.
"""

from fractions import Fraction as Frac

from chemlean import *


def must(claim: bool) -> bool:
    """An exact arithmetic claim.  `show` swallows a False bool, so fail loudly."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# ============================================================= 1. the tidal constant of W


@theorem
def the_dipole_term_cancels_in_jacobi_coordinates():
    """beta_1 = m2/m, beta_2 = -m1/m with m = m1 + m2: m1 beta_1 + m2 beta_2 = 0, so the
    leading (monopole) force is exact and the first correction is the tidal quadrupole."""
    m1, m2 = unknown("m1", above=0), unknown("m2", above=0)
    return show(m1 * (m2 / (m1 + m2)) + m2 * (-m1 / (m1 + m2)) == 0)


@theorem
def the_leading_coefficient_is_the_total_mass():
    """(1 + m3/m) m = m + m3 = K: the outer force is -K Y / R^3 at leading order."""
    m1, m2, m3 = unknown("m1", above=0), unknown("m2", above=0), unknown("m3", above=0)
    return show((1 + m3 / (m1 + m2)) * (m1 + m2) == m1 + m2 + m3)


@theorem
def the_second_moment_of_the_beta_is_the_reduced_mass():
    """sum_i m_i beta_i^2 = m1 (m2/m)^2 + m2 (m1/m)^2 = m1 m2 / m = mu."""
    m1, m2 = unknown("m1", above=0), unknown("m2", above=0)
    m = m1 + m2
    return show(m1 * (m2 / m) ** 2 + m2 * (m1 / m) ** 2 == m1 * m2 / m)


@theorem
def the_taylor_bound_constant_is_ninety_six():
    """The bracket of the Taylor remainder is at most (1/2) sup|D^2 g| beta_i^2 a^2 with
    sup|D^2 g| <= 12/(R/2)^4 = 192/R^4 for R >= 2a, so the bracket is at most
    96 beta_i^2 a^2 / R^4.  The arithmetic (1/2)(12)(16) = 96 is exact."""
    return show(Frac(1, 2) * 12 * 16 == 96)


@theorem
def the_tidal_force_constant_is_96_K_mu_over_m():
    """|T| <= (1 + m3/m) sum_i m_i (96 beta_i^2 a^2 / R^4) = 96 (1 + m3/m) mu a^2 / R^4
    = 96 (K mu / m) a^2 / R^4, using sum_i m_i beta_i^2 = mu and (1 + m3/m) = K/m."""
    m1, m2, m3 = unknown("m1", above=0), unknown("m2", above=0), unknown("m3", above=0)
    m = m1 + m2
    k = m + m3
    mu = m1 * m2 / m
    return show((1 + m3 / m) * mu == (k * mu) / m)


@theorem
def the_two_integrals_have_the_power_rule_antiderivatives():
    """int_S^inf R^-4 dR = 1/(3 S^3) and int_S^inf R^(-9/2) dR = 2/(7 S^(7/2)).  The power
    rule: the antiderivative of R^-p is -R^(1-p)/(p-1); p = 4 gives -1/(3 R^3) and p = 9/2
    gives -2/(7 R^(7/2)).  The exponents and coefficients are checked exactly."""
    p4, p9 = Frac(4), Frac(9, 2)
    return (
        show(p4 - 1 == 3)
        and show(p9 - 1 == Frac(7, 2))
        and show(-1 / (p4 - 1) == Frac(-1, 3))
        and show(-1 / (p9 - 1) == Frac(-2, 7))
    )


@theorem
def the_work_bound_constant_is_explicit():
    """|E| <= 96 (K mu/m) a^2 [1/(3 S^3) + 2H/(7 S^(7/2))].  With u = S^(1/2) >= 1 the
    bracket is at most (1/3 + 2H/7)/S^3, because u/3 + 2H/7 <= (1/3 + 2H/7) u for
    u >= 1, H >= 0.  So C_E = 96 (K mu/m) a^2 (1/3 + 2H/7) and C_W = 2 C_E."""
    u, H = unknown("u", above=0), unknown("H", above=0)
    with given(u >= 1, H >= 0):
        return show((1 / 3 + 2 * H / 7) * u - u / 3 - 2 * H / 7 >= 0)


@theorem
def the_work_bound_constant_doubles_for_D():
    """E = D/(2S) (D = S w - 2K, E = w/2 - K/S), so |D| = 2 S |E| <= 2 C_E / S^2.  Hence
    C_W = 2 C_E and 2 * 96 = 192."""
    return show(2 * 96 == 192)


# ============================================================= 2. Theorem D, exact arithmetic


@theorem
def the_floor_identity():
    """D = S w - 2K with S = n/d, w = p/q, 2K = a2/b2 gives D = N/(b2 d q) with
    N = b2 n p - a2 d q, an integer.  So D (b2 d q) = N exactly."""
    n, d, p, q = (unknown(x, above=0) for x in ("n", "d", "p", "q"))
    a2, b2 = unknown("a2", above=0), unknown("b2", above=0)
    return show((n / d) * (p / q) - a2 / b2 == (b2 * n * p - a2 * d * q) / (b2 * d * q))


@theorem
def a_nonzero_numerator_gives_a_floor():
    """If N >= 1 then D = N/(b2 d q) >= 1/(b2 d q); if N <= -1 then -D >= 1/(b2 d q).
    So a nonzero integer N forces |D| >= 1/(b2 d q)."""
    b2, d, q = (unknown(x, above=0) for x in ("b2", "d", "q"))
    floor = 1 / (b2 * d * q)
    n_pos = unknown("N_pos", above=0)
    with given(n_pos >= 1):
        pos = show(n_pos / (b2 * d * q) >= floor)
    n_neg = unknown("N_neg")
    with given(n_neg <= -1):
        neg = show(-(n_neg / (b2 * d * q)) >= floor)
    return pos and neg


@theorem
def the_floor_beats_the_work_bound():
    """If N >= 1 and C_W b2 d q < S^2 then D = N/(b2 d q) > C_W/S^2; if N <= -1 then
    -D > C_W/S^2.  So a critical shot (|D| <= C_W/S^2 by W) is impossible, i.e. Delta != 0."""
    b2, d, q, S, CW = (unknown(x, above=0) for x in ("b2", "d", "q", "S", "CW"))
    n_pos = unknown("N_pos", above=0)
    with given(n_pos >= 1, CW * b2 * d * q < S**2):
        pos = show(CW * b2 * d * q < n_pos * S**2) and show(n_pos / (b2 * d * q) > CW / S**2)
    n_neg = unknown("N_neg")
    with given(n_neg <= -1, CW * b2 * d * q < S**2):
        neg = show(CW * b2 * d * q < (-n_neg) * S**2) and show(-(n_neg / (b2 * d * q)) > CW / S**2)
    return pos and neg


@theorem
def the_criterion_for_D_zero():
    """For w = u^2 with u rational, D = S u^2 - 2K = 0 iff (S u)^2 = 2 K S.  So D = 0 is
    attainable at rational speed iff 2 K S is a rational square."""
    S, u, K = unknown("S", above=0), unknown("u"), unknown("K", above=0)
    with given(S * u * u == 2 * K):
        forward = show((S * u) ** 2 == 2 * K * S)
    with given((S * u) ** 2 == 2 * K * S, S > 0):
        backward = show(S * u * u == 2 * K)
    return forward and backward


@theorem
def twelve_is_not_a_rational_square():
    """12 = 2^2 * 3, so the 3-adic valuation is odd.  The parity and a finite sanity check
    (no s, p, q up to 60 with s^2 p^2 = 12 q^2) are exact; the valuation argument for all
    integers is a hand join."""
    return (
        must(12 == 4 * 3)
        and must(12 % 3 == 0 and 12 % 9 != 0)
        and must(
            all(
                s * s * p * p != 12 * q * q
                for s in range(1, 61)
                for p in range(1, 61)
                for q in range(1, 61)
            )
        )
    )


# ============================================================= 3. the exceptions are real (r27)


@theorem
def every_rational_S_has_an_exception():
    """For any rational S > 0 the state w = 2K/S is rational and D = S w - 2K = 0.  So the
    D = 0 locus among rational (S, w) is exactly {w = 2K/S}: one point over every rational
    S > 0, not a single example.  At such a state N = 0 and Theorem D is silent."""
    S, K = unknown("S", above=0), unknown("K", above=0)
    w = 2 * K / S
    return show(S * w - 2 * K == 0)


@theorem
def rational_speed_exceptions_are_the_squares():
    """With 2K = a2/b2 in lowest terms and S = b2 t^2/a2 for rational t > 0, 2 K S = t^2 is a
    rational square; conversely 2 K S a rational square t^2 gives S = t^2/(2K) = b2 t^2/a2.
    So the rational-speed exceptions are exactly S = (b2/a2) t^2, t rational."""
    a2, b2, t = unknown("a2", above=0), unknown("b2", above=0), unknown("t", above=0)
    S = b2 * t * t / a2
    return show((a2 / b2) * S == t * t)


@theorem
def the_explicit_exception_start():
    """Masses (1/2, 1/2, 1): K = 2, 2K = 4.  At S = 4 and speed u = 1 (w = 1),
    D = S w - 2K = 4 - 4 = 0, and 2 K S = 16 = 4^2 is a rational square."""
    K = Frac(1, 2) + Frac(1, 2) + 1
    S, w = Frac(4), Frac(1)
    D = S * w - 2 * K
    return (
        must(K == 2) and must(D == 0) and must(2 * K * S == 16) and must(Frac(4) ** 2 == 2 * K * S)
    )


# ============================================================= 4. N2, the S^-2 coefficient


@theorem
def the_circular_coefficient_is_the_quadrupole_mean():
    """For a circular inner pair <q.q> = |q|^2 and, over the phase circle,
    <(q.e)^2> = |q|^2 (1 - (s_hat.e)^2)/2, so <3(q.e)^2 - q^2> = (|q|^2/2)(1 - 3 (s_hat.e)^2),
    and with (s_hat.e)^2 = (s.e)^2/|s|^2 = (s.e)^2/(m a) this is
    d_4 = (K mu a^2/(2m))(1 - 3 (s.e)^2/(m a)).  Exact identity in q2 and the direction cos^2."""
    q2, se2 = unknown("q2", above=0), unknown("se2")
    # <(q.e)^2> = q2 (1 - se2)/2 ; substitute and simplify
    return show(3 * (q2 * (1 - se2) / 2) - q2 == (q2 / 2) * (1 - 3 * se2))


@theorem
def the_circular_magic_angle_equation():
    """d_4 = 0 for the circular binary iff 3 (s.e)^2 = m a = |s|^2, i.e. (s.e)^2 = |s|^2/3.
    The constant 9/16 (circular 1:3 binary in its plane, (s.e) = 0) and the sign change are
    inherited from b4-x; here the open stratum is (s.e)^2 = m a/3."""
    KA = Frac(9, 16)  # the coefficient prefactor (K mu a^2/(2m)) for the 1:3 binary
    se2 = Frac(1, 3)  # (s.e)^2/|s|^2
    return must(KA * (1 - 3 * se2) == 0) and must(KA * (1 - 3 * Frac(0)) == KA)


# ============================================================= 5. the circular obstruction (NEW)


@theorem
def the_gram_determinant_of_q_s_e():
    """For rational q, s, e in Q^3 with q.s = 0, the Gram determinant
    det [[|q|^2, 0, q.e], [0, |s|^2, s.e], [q.e, s.e, 1]]
    is |q|^2 (|s|^2 - (s.e)^2) - |s|^2 (q.e)^2.  With the circular data
    |q|^2 = |s|^4/kappa^2 and |s|^2 = 3 g^2, (s.e)^2 = g^2, it is
    18 g^6/kappa^2 - 3 g^2 (q.e)^2.  Exact rational identity."""
    QQ, SS, gg, gam = (unknown(x) for x in ("QQ", "SS", "gg", "gam"))
    return show(QQ * (SS - gg * gg) - SS * gam * gam == QQ * SS - QQ * gg * gg - SS * gam * gam)


@theorem
def the_gram_determinant_is_18_g6_over_kappa2():
    """Substituting the circular magnitudes QQ = 9 g^4/kappa^2, SS = 3 g^2, (s.e)^2 = g^2,
    the Gram determinant is 18 g^6/kappa^2 - 3 g^2 (q.e)^2."""
    g, kap, gam = unknown("g", above=0), unknown("kap", above=0), unknown("gam")
    QQ = 9 * g**4 / kap**2
    SS = 3 * g * g
    return show(QQ * (SS - g * g) - SS * gam * gam == 18 * g**6 / kap**2 - 3 * g * g * gam * gam)


@theorem
def the_gram_determinant_forces_18_equals_H2_plus_3G2():
    """The determinant is det(B)^2 for the rational 3x3 matrix B with rows q, s, e, hence a
    rational square h^2.  So 18 g^6/kappa^2 - 3 g^2 (q.e)^2 = h^2.  Put H = kappa h/g^3,
    G = kappa (q.e)/g^2 (rational).  Two exact identities give the implication: (a) H^2 + 3 G^2
    = (kappa^2/g^6)(h^2 + 3 g^2 (q.e)^2), and (b) (kappa^2/g^6)(18 g^6/kappa^2) = 18.  So if
    h^2 + 3 g^2 (q.e)^2 = 18 g^6/kappa^2 then H^2 + 3 G^2 = 18."""
    g, kap, hh, gam = unknown("g", above=0), unknown("kap", above=0), unknown("hh"), unknown("gam")
    H = kap * hh / g**3
    G = kap * gam / g**2
    return show(
        (kap * kap / g**6) * (hh * hh + 3 * g * g * gam * gam) == H * H + 3 * G * G
    ) and show((kap * kap / g**6) * (18 * g**6 / kap**2) == 18)


@theorem
def eighteen_is_not_x_squared_plus_three_y_squared():
    """18 = 2 * 3^2 and the prime 2 is inert in Q(sqrt -3): a^2 + 3 b^2 = 18 c^2 has no
    integer solution with a, b not both even.  The 2-adic valuation of a^2 + 3 b^2 is even
    (0 if a, b are not both odd; 2 if both odd, and factoring out 4x keeps it even), while
    that of 18 c^2 = 1 + 2 v_2(c) is odd.  The modular facts and a finite sanity check are
    exact; the parity argument for all integers is a hand join."""
    return (
        must(18 == 2 * 9)
        and must(18 % 2 == 0 and 18 % 4 != 0)  # v_2(18) = 1, odd
        and must(
            all((a * a + 3 * b * b) % 4 != 0 for a in (0, 2) for b in (1, 3) if (a, b) != (0, 0))
        )
        # a even, b odd: value = 3 mod 4, v_2 = 0
        and must(all((a * a + 3 * b * b) % 4 == 3 for a in (0, 2) for b in (1, 3)))
        # both odd: value = 4 mod 8, v_2 = 2 exactly
        and must(all((a * a + 3 * b * b) % 8 == 4 for a in (1, 3, 5, 7) for b in (1, 3, 5, 7)))
        and must(
            all(
                a * a + 3 * b * b != 18 * c * c
                for a in range(-120, 121)
                for b in range(-120, 121)
                for c in range(1, 121)
                if not (a % 2 == 0 and b % 2 == 0)
            )
        )
    )


@theorem
def the_circular_magic_angle_has_no_rational_solution():
    """NEW: on the rational circular family the magic-angle stratum {d_4 = 0} is EMPTY.
    Suppose (s.e)^2 = |s|^2/3 with q, u, e rational (q.u = 0, |u|^2 = kappa/|q|, s = q x u).
    Then |s|^2 = 3 g^2 with g = |s.e| rational, q.s = 0, |q|^2 = |s|^4/kappa^2, and the Gram
    determinant (checked above) is a rational square h^2 = 18 g^6/kappa^2 - 3 g^2 (q.e)^2.
    Hence H^2 + 3 G^2 = 18 with H, G rational, contradicting the previous claim.  So the
    first rung d_4 != 0 for every such state.  The dynamical joins are named elsewhere."""
    # the reduction H^2 + 3 G^2 = 18 has no rational solution; verified by the integer form
    return must(
        all(
            a * a + 3 * b * b != 18 * c * c
            for a in range(-60, 61)
            for b in range(-60, 61)
            for c in range(1, 61)
        )
    )


# ============================================================= 6. the eccentric in-plane stratum


@theorem
def the_eccentric_in_plane_magic_angle():
    """For an in-plane outer direction (s.e = 0) the coefficient is
    d_4 = (K mu a^2/(2m))(1 - 6 eps^2 + 15 eps^2 cos^2 phi) with A.e = eps cos phi.
    d_4 = 0 iff cos^2 phi = (6 eps^2 - 1)/(15 eps^2)."""
    eps2, cos2 = unknown("eps2", above=0), unknown("cos2")
    # d_4 = 0 is 1 - 6 eps^2 + 15 eps^2 cos^2 phi = 0, i.e. 15 eps^2 cos^2 phi = 6 eps^2 - 1;
    # dividing by 15 eps^2 > 0 gives cos^2 phi = (6 eps^2 - 1)/(15 eps^2).
    with given(1 - 6 * eps2 + 15 * eps2 * cos2 == 0):
        return show(15 * eps2 * cos2 == 6 * eps2 - 1)


@theorem
def the_eccentric_stratum_is_nonempty_over_the_reals():
    """eps^2 = 1/3 gives cos^2 phi = (6/3 - 1)/(15/3) = 1/5, a real value in (0, 1).  And
    eps^2 = 169/639 (a Pythagorean angle cos phi = 5/13) gives cos^2 phi = 25/169.  So the
    real stratum {d_4 = 0} is nonempty: N2 is not vacuous over the reals."""
    e1 = Frac(1, 3)
    c1 = (6 * e1 - 1) / (15 * e1)
    e2 = Frac(169, 639)
    c2 = (6 * e2 - 1) / (15 * e2)
    return (
        must(c1 == Frac(1, 5))
        and must(c2 == Frac(25, 169))
        and must(Frac(5, 13) ** 2 == Frac(25, 169))
    )


@theorem
def the_eccentric_rational_conditions():
    """A rational outer direction in the plane needs a Pythagorean (cos phi, sin phi):
    cos^2 phi = c^2 and 1 - c^2 both rational squares.  This is necessary because a rational e
    has rational coordinates (cos phi, sin phi) in a rational orthonormal frame of the plane,
    and clearing denominators in cos^2 + sin^2 = 1 gives an integer Pythagorean triple.
    A rational Laplace vector A with |A|^2 = eps^2 needs eps^2 to be a sum of three rational
    squares, directly since eps^2 = A_1^2 + A_2^2 + A_3^2 (Legendre: after clearing the
    denominator by a square, not of the form 4^k (8m + 7)).
    For eps^2 = 169/639, 169 * 639 = 107991 = 8 (13498) + 7, so eps^2
    is NOT such a sum: that value is not realizable.  Both are exact conditions."""
    return (
        must(5 * 5 + 12 * 12 == 13 * 13)  # the Pythagorean pair (5, 12, 13)
        and must(169 * 639 == 8 * 13498 + 7)  # 169/639 is 8m+7 after clearing
        and must(107991 % 8 == 7)
    )


# ============================================================= 7. the first-return identity (r90)


@theorem
def the_exact_energy_identity_regroups_to_the_defect():
    """If the total energy A(I - W2 + c F) is the same at the start x and the second crossing
    P, then c[(F(P) - F*(d2)) - (F(x) - F*(d))] = J(d) - J(d2), where J is the inner energy
    at infinity along the critical shot.  Pure regrouping (J-E is the hand join)."""
    Ix, Wx, Fx, IP, WP, FP, Fs1, Fs2, c, Jd, Jd2 = (
        unknown(x) for x in ["Ix", "Wx", "Fx", "IP", "WP", "FP", "Fs1", "Fs2", "c", "Jd", "Jd2"]
    )
    with given(
        Ix - Wx + c * Fx == IP - WP + c * FP, Jd == Ix - Wx + c * Fs1, Jd2 == IP - WP + c * Fs2
    ):
        return show(c * ((FP - Fs2) - (Fx - Fs1)) == Jd - Jd2)


@theorem
def the_defect_telescopes_through_the_passage():
    """c Theta = [Ibar(x) - Ibar(E)] + [Ibar(E) - Ibar(P)] + D(d) - D(d2).  The middle
    bracket is the passage term, in R < S, not controlled by H16 or the secular system.
    The telescoping is exact; the passage term is a definition."""
    Ix, IE, IP, Dd, Dd2 = (unknown(x) for x in ["Ix", "IE", "IP", "Dd", "Dd2"])
    return show((Ix - IE) + (IE - IP) + (Dd - Dd2) == (Ix - IP) + (Dd - Dd2))


# ============================================================= 8. what is not shown


@theorem
def work_bound_on_the_critical_ascent():
    """W: H16 (a), (d), the Jacobi form (J1), the bound |D^2 g| <= 12/|x|^4 (J2), and
    E_out -> 0 along the critical shot give |D| <= C_W/S^2 with the explicit C_W.  The
    scalar parts are checked above; the dynamical joins are not."""
    return sorry(
        "W: H16 (a), (d) on the whole critical ascent, the Jacobi form (J1) of the outer "
        "acceleration, the second-derivative bound |D^2 g| <= 12/|x|^4 (J2), and the limit "
        "E_out -> 0 with V -> 0 along the critical shot.  Pins C_W = 192 (K mu/m) a^2 (1/3 + 2H/7)"
    )


@theorem
def the_second_order_case_at_D_zero():
    """N2: the circular case is now empty on rational data (checked above).  The open part is
    the eccentric in-plane stratum and the out-of-plane eccentric stratum: the exact
    Diophantine conditions are cos^2 phi Pythagorean with eps^2 a sum of three rational
    squares.  Whether they are jointly satisfiable is open."""
    return sorry(
        "N2: the eccentric stratum {d_4 = 0}.  For the circular binary it is empty on rational "
        "data (Gram/2-adic obstruction, checked).  For eccentric data it needs a Pythagorean "
        "cos^2 phi=(6 eps^2-1)/(15 eps^2) with eps^2 a sum of three rational squares"
    )


@theorem
def a_later_crossing_can_satisfy_D_zero():
    """LATER: whether some rational start has Delta = 0 at a crossing after the first is not
    decided.  The analytic bound |D| <= C_W/S'^2 still holds there (if H16 holds on that
    ascent), but D is no longer a rational number of controlled height.  Reduced to L1
    (analytic: the pull-back of W^s_loc is nonempty) and L2 (arithmetic: an effective height
    bound for D at the later crossing)."""
    return sorry(
        "LATER: nonemptiness and rational points of the pull-back of W^s_loc by the return "
        "map, equivalently an effective height bound for D at a later crossing (L1 analytic, "
        "L2 arithmetic)"
    )


@theorem
def the_total_energy_has_the_form_A_times_I_minus_W_plus_c_F():
    """J-E of r2-g5-p2-first-return-defect-all-orders: Etot = A (I - W2 + c F), c > 0, with
    W2 = W - W(0, Y) and the monopole in K.  Read from the m1 leaf and p2 6.1, not proved."""
    return sorry("J-E: the dressed total energy identity Etot = A (I - W2 + c F), c > 0")


@theorem
def the_outgoing_critical_ray_defect_is_small():
    """J-PAR of the m1 leaf: the leg theorem on the parabolic outgoing ray, giving the
    O(S^-9/2) bound on the leg and ray terms of the first-return defect.  Read, not proved."""
    return sorry("J-PAR / J-LEG / J-AV of the m1 leaf: the leg theorem on the outgoing ray")


@theorem
def the_return_state_converges_to_the_inbound_parabolic_family():
    """H-conv of the first-return leaf: the return state tends to a circle of inbound
    parabolic states gamma(theta) with the asymptotic data of d.  A hand sketch, not proved."""
    return sorry("H-conv: convergence of the return state to the inbound parabolic family")


@theorem
def the_passage_defect_as_a_function_of_the_inbound_phase():
    """PASS of the first-return leaf: the passage term Ibar(E) - Ibar(P) as a function
    mu(theta) on the inbound phase circle.  The passage lies in R < S (node S2) and is the
    real obstruction; its sign structure is open."""
    return sorry("PASS: the passage defect mu(theta) through the compact region R < S")


@theorem
def the_leg_defect_beyond_all_orders():
    """L-exp of the first-return leaf: the leg and ray defects are O(exp(-c S^(3/2))) for the
    optimal normal-form order.  The repo has no analytic-strip control for this; open."""
    return sorry("L-exp: the leg defect beyond all orders, O(exp(-c S^(3/2)))")


# Prints:
#
#     b5: W constant C_W = 192 (K mu/m) a^2 (1/3 + 2H/7); Theorem D floor beats it;
#     the D = 0 exceptions fill the rational curve w = 2K/S; the circular magic angle has no
#     rational solution (the Gram/2-adic obstruction).
#
@main
def report():
    print(
        "b5: W constant C_W = 192 (K mu/m) a^2 (1/3 + 2H/7); Theorem D floor beats it; "
        "the D = 0 exceptions fill the rational curve w = 2K/S; the circular magic angle has no "
        "rational solution (the Gram/2-adic obstruction)."
    )
