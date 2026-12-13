"""Lemma b4-x-integration-gmps-sources: extracting U (uniform control) and LS (large symbol
=> far excursion) from the GMPS construction.

Source: L. Garcia-Naranjo?  no -- A. Guardia, P. Martin, A. Paradela, T. M. Seara,
"Hyperbolic dynamics and oscillatory motions in the 3 Body Problem", arXiv:2207.14351.
The full text (sections 1-12 and Appendices A, B, C) was READ for this leaf through the
ar5iv rendering of that arXiv id. Nothing here rests on a source that was only quoted.

What is checked below is the exact arithmetic of the reduction (cleared of divisions),
in exact rational form:

  1. the scaled/Cartesian dictionary at the second section: (q, p) = ((x-y)/2, (x+y)/2)
     gives x = q + p, y = q - p, hence x^2 - y^2 = 4 q p;
  2. the normal form L = L0 + (x^2 - y^2)/(2 nu) + rem gives L = L0 + 2 a p / nu + rem at
     the section {q = a};
  3. the pair distance stays in a fixed annulus: (1/8) L0^2 <= |q| <= 4 L0^2 (c1 = 1/8,
     c2 = 4) from the eccentricity bound e <= 1/2 and L in [L0/2, 3 L0/2];
  4. the far body is at least twice as far: |Q| >= 2 |q| from |Q| = r / kappa,
     |q| = rho / (mu1 m0 m1), r >= G0^2/2, rho <= P, G0^2 mu1 m0 m1 >= 4 kappa P;
  5. the mass constants N2, N3 of GMPS (33)-(34): N3 vanishes exactly when m0 = m1;
  6. the uniform Lipschitz strip bound of Props 6.4/6.5 gives a bounded apocentre width
     over each strip: |A(u) - A(v)| <= Lip |u - v| and |u - v| <= 2 t_n give
     A(u) - A(v) <= 2 Lip t_n.

Joins made by reading, checked by no program here (each is a named `sorry` where used):
  - `U_uniform_control_for_all_time_and_all_symbols`: GMPS sections 5-7. L = L0 + O(rho^2)
    on V_rho, energy is conserved, so the annulus and the ratio are uniform in t and in the
    symbol. Pieces 3 and 4 are the arithmetic; the quantifiers are the join.
  - `LS_a_large_symbol_means_a_far_excursion`: GMPS Prop 5.4 (parabolic Lambda lemma) +
    Prop 6.4 (uniform, in n, Lipschitz bound). The strips H_n -> {p = 0} = W^u cap Sigma_2
    and the apocentre on W^u is infinite at the tip; continuity gives r_-(n) -> infinity.
  - `GMPS_thresholds_are_existential_not_effective`: the first (and only) non-effective step.
  - `the_repo_section_radius_beyond_S1_is_not_supplied_by_GMPS`: the SEC gap.
  - `the_equal_mass_T4_interface_needs_m0_ne_m1`: why the construction needs m0 != m1.

Sources read for this leaf: GMPS arXiv:2207.14351 (read in full, ar5iv HTML);
leaves c2-m1-a2, c2-m1-a3, c2-m1-a4, c2-m1-a5, c1-c1, c1-c2, c1-c5, c5-s2tail-A1,
c5-s2tail-A2 (read); LEAF_B.md, CONTINUE.md, CORE-c2-m1.md, CORE-c5-s2tail.md (read).
"""

from chemlean import *

# --- 1. the scaled / Cartesian dictionary at the section -----------------------------------

q, p, x, y = (unknown(n) for n in ("q", "p", "x", "y"))


@theorem
def cartesian_radial_squared_is_four_q_p():
    """(q, p) = ((x - y)/2, (x + y)/2) gives x = q + p, y = q - p, so x^2 - y^2 = 4 q p.

    GMPS (181): the symplectic change of variables. Checked by substitution.
    """
    with given(x == q + p, y == q - p):
        return show(x**2 - y**2 == 4 * q * p)


a, nu, L0, L, rem = (unknown(n) for n in ("a", "nu", "L0", "L", "rem"))


@theorem
def the_normal_form_gives_L_on_the_second_section():
    """At Sigma_2 = {q = a}: x = a + p, y = a - p, so L = L0 + (x^2 - y^2)/(2 nu) + rem
    = L0 + 2 a p / nu + rem.

    GMPS section 5.1: L = L0 + (1/(2 nu)) (x^2 - y^2) + O_2(x^2, y^2), even in (x, y).
    """
    with given(
        2 * nu * (L - L0 - rem) == x**2 - y**2,
        x == a + p,
        y == a - p,
    ):
        return show(2 * nu * (L - L0 - rem) == 4 * a * p)


# --- 2. the pair distance stays in a fixed annulus (U, first half) --------------------------

Lb, e, cE, qd = (unknown(n) for n in ("Lb", "e", "cE", "qd"))


@theorem
def the_pair_distance_has_a_uniform_upper_bound():
    """|q| = L^2 (1 - e cos E), L <= (3/2) L0, 0 <= e <= 1/2, cos E in [-1, 1]
    => |q| <= 4 L0^2.  (c2 = 4.)

    L is bounded near L0 on V_rho (GMPS section 5.1); e -> 0 on the local stable/unstable
    manifolds (GMPS Thm 4.3). Both are uniform in t and in the symbol.
    """
    with given(
        L0 > 0,
        qd >= 0,
        qd == Lb * Lb * (1 - e * cE),
        Lb >= 0,
        Lb <= 3 * L0 / 2,
        e >= 0,
        e <= 1 / 2,
        cE >= -1,
        cE <= 1,
    ):
        return show(qd <= 4 * L0**2)


@theorem
def the_pair_distance_has_a_uniform_lower_bound():
    """Same hypotheses, L >= (1/2) L0 => |q| >= (1/8) L0^2.  (c1 = 1/8.)

    So c1 L0^2 <= |q| <= c2 L0^2 with c1 = 1/8, c2 = 4: a fixed annulus.
    """
    with given(
        L0 > 0,
        qd >= 0,
        qd == Lb * Lb * (1 - e * cE),
        Lb >= L0 / 2,
        Lb <= 3 * L0 / 2,
        e >= 0,
        e <= 1 / 2,
        cE >= -1,
        cE <= 1,
    ):
        return show(qd >= L0**2 / 8)


# --- 3. the far body is at least twice as far (U, second half) -----------------------------

Q, qd2, rt, rho, kappa, mu1, m0, m1, P, G0 = (
    unknown(n) for n in ("Q", "qd2", "rt", "rho", "kappa", "mu1", "m0", "m1", "P", "G0")
)


@theorem
def the_far_body_is_at_least_twice_as_far():
    """|Q| = r / kappa, |q| = rho / (mu1 m0 m1), r >= G0^2/2, rho <= P, and
    G0^2 mu1 m0 m1 >= 4 kappa P, all data positive => |Q| >= 2 |q|.

    Cleared of the divisions: kappa Q = r and mu1 m0 m1 q = rho, so Q >= 2 q is
    kappa Q mu1 m0 m1 >= 2 kappa rho. The far threshold G0 = Theta - 3 (GMPS (23)) is what
    makes the ratio uniform. The threshold inequality is the join to Theta >= Theta*.
    """
    with given(kappa * Q == rt, rt >= G0**2 / 2):
        a = show(kappa * Q >= G0**2 / 2)
    with given(kappa * Q >= G0**2 / 2, mu1 * m0 * m1 > 0):
        b = show(
            kappa * Q * mu1 * m0 * m1 >= G0**2 * mu1 * m0 * m1 / 2,
            using=[(mu1 * m0 * m1) * (kappa * Q) >= (mu1 * m0 * m1) * (G0**2 / 2)],
        )
    with given(G0**2 * mu1 * m0 * m1 >= 4 * kappa * P):
        c = show(G0**2 * mu1 * m0 * m1 / 2 >= 2 * kappa * P)
    with given(rho <= P, kappa > 0):
        d = show(2 * kappa * P >= 2 * kappa * rho, using=[2 * kappa * rho <= 2 * kappa * P])
    with given(mu1 * m0 * m1 * qd2 == rho, kappa > 0):
        e = show(
            2 * kappa * rho == 2 * kappa * mu1 * m0 * m1 * qd2,
            using=[rho == mu1 * m0 * m1 * qd2],
        )
    with given(
        kappa * Q * mu1 * m0 * m1 >= G0**2 * mu1 * m0 * m1 / 2,
        G0**2 * mu1 * m0 * m1 / 2 >= 2 * kappa * P,
        2 * kappa * P >= 2 * kappa * rho,
        2 * kappa * rho == 2 * kappa * mu1 * m0 * m1 * qd2,
    ):
        f = show(kappa * Q * mu1 * m0 * m1 >= 2 * kappa * mu1 * m0 * m1 * qd2)
    with given(
        kappa * Q * mu1 * m0 * m1 >= 2 * kappa * mu1 * m0 * m1 * qd2,
        kappa > 0,
        mu1 * m0 * m1 > 0,
    ):
        g = show(
            2 * qd2 <= Q,
            using=[kappa * mu1 * m0 * m1 * Q >= kappa * mu1 * m0 * m1 * (2 * qd2)],
        )
    return a and b and c and d and e and f and g


# --- 4. the mass constants N2, N3 (GMPS (33)-(34)) -----------------------------------------

m2, N2, N3 = (unknown(n) for n in ("m2", "N2", "N3"))


@theorem
def equal_masses_kill_the_leading_correction():
    """N3 = m2^6 (m0+m1)^7 (m1 - m0) / (m0^5 m1^5); at m0 = m1 the cleared numerator is 0,
    so N3 = 0.  Hence the construction needs m0 != m1, and the equal-mass T4 interface is
    outside the GMPS regime.
    """
    with given(
        N3 * m0**5 * m1**5 == m2**6 * (m0 + m1) ** 7 * (m1 - m0),
        m0 == m1,
        m0 > 0,
        m1 > 0,
        m2 > 0,
    ):
        return show(N3 * m0**5 * m1**5 == 0)


@theorem
def the_N3_cleared_product_has_the_sign_of_m1_minus_m0():
    """For m1 > m0 the leading factor (m0+m1)^7 (m1-m0) is positive, so the cleared N3,
    m2^6 (m0+m1)^7 (m1 - m0), is positive. Hence N3 has the sign of m1 - m0."""
    with given(m0 > 0, m1 > 0, m2 > 0, m1 > m0):
        return show((m0 + m1) ** 7 * (m1 - m0) > 0)


@theorem
def the_N2_cleared_product_is_positive():
    """N2 = m2^4 (m0+m1)^5 / (m0^3 m1^3): the cleared numerator is positive for positive
    masses."""
    with given(m0 > 0, m1 > 0, m2 > 0):
        return show((m0 + m1) ** 5 > 0)


# --- 5. the uniform Lipschitz strip bound (Props 6.4 / 6.5) --------------------------------

Lip, tn, Au, Av, duv = (unknown(n) for n in ("Lip", "tn", "Au", "Av", "duv"))


@theorem
def a_uniform_lipschitz_strip_bound_gives_a_bounded_apocentre_width():
    """If |A(u) - A(v)| <= Lip |u - v| (Prop 6.4: sup_n Lip < infinity, uniform in n) and
    two points of strip H_n are at distance |u - v| <= 2 t_n, then A(u) - A(v) <= 2 Lip t_n:
    the apocentre spread over H_n is bounded by the strip thickness. Uniform in n.
    """
    with given(
        Au - Av <= Lip * duv,
        duv <= 2 * tn,
        Lip >= 0,
        tn >= 0,
    ):
        return show(Au - Av <= 2 * Lip * tn)


# --- 6. the named joins: the analytic content of GMPS, and the gaps -------------------------


@theorem
def U_uniform_control_for_all_time_and_all_symbols():
    """U (GMPS uniform control). There are 0 < c1 <= c2 and Theta_U with: for EVERY orbit of
    the invariant set X and EVERY real t, c1 L0^2 <= |q(t)| <= c2 L0^2 and |Q(t)| >= 2 |q(t)|.

    Assembled from `the_pair_distance_has_a_uniform_upper_bound`,
    `the_pair_distance_has_a_uniform_lower_bound` (c1 = 1/8, c2 = 4),
    `the_far_body_is_at_least_twice_as_far`, and GMPS energy conservation on V_rho
    (sections 5-7). The constants depend only on the masses, L0, nu and the section data,
    not on t and not on the symbol: the quantifiers are the join.
    """
    return sorry(
        "U: GMPS sections 5-7 (arXiv:2207.14351, read); L = L0 + O(rho^2) on V_rho and "
        "energy is conserved, so the annulus and the ratio are uniform in t and in the symbol"
    )


@theorem
def LS_a_large_symbol_means_a_far_excursion():
    """LS (large symbol => far excursion). There are increasing r_-, r_+ : N -> (0, infinity)
    with r_-(n) -> infinity, such that the apocentre on the n-th return lies in
    [r_-(n), r_+(n)].

    GMPS Prop 5.4 (parabolic Lambda lemma) makes the strips H_n -> {p = 0} = W^u cap Sigma_2,
    whose tip is at infinity; the apocentre functional is continuous there, and Prop 6.4
    bounds the spread over H_n by the (shrinking) strip thickness, so the apocentre over H_n
    tends to infinity.
    """
    return sorry(
        "LS: GMPS Prop 5.4 and Prop 6.4 (arXiv:2207.14351, read); the strips H_n -> "
        "{p = 0} and the apocentre on W^u is infinite at the tip"
    )


@theorem
def GMPS_thresholds_are_existential_not_effective():
    """The first, and only, non-effective step. Every GMPS threshold is stated existentially:
    Theta* >> 1 (Thm 1.3), rho_*, delta_0 (Thm 5.2), kappa_0 (Thm 4.7), M(kappa),
    C(i, j), C(i, j, k) (Thm 4.3, Prop 4.2, App B). No numeric value appears.

    So U and LS hold for Theta >= Theta_U, but Theta_U is not a number: no exact rational
    start is decided, and no numeric Theta_U can be read off. This is an obstruction to
    EFFECTIVENESS, not a failure of uniformity.
    """
    return sorry(
        "ineffectiveness: GMPS state every threshold existentially (arXiv:2207.14351 "
        "Thm 1.3, 4.7, 5.2, 4.3, Prop 4.2); no numeric value is given"
    )


@theorem
def the_repo_section_radius_beyond_S1_is_not_supplied_by_GMPS():
    """SEC. The repo's S1 (the pair turning in a fixed annulus) is not GMPS's section. To
    read a GMPS orbit as a repo orbit one needs a radius comparison GMPS does not state.
    Unproved here and not supplied by the paper.
    """
    return sorry("SEC: c2-m1-a2-gmps-dictionary section_radius_exceeds_S1; not in GMPS")


@theorem
def the_equal_mass_T4_interface_needs_m0_ne_m1():
    """GMPS require m0 != m1 (N3 = 0 at equal masses). The equal-mass T4 interface is
    therefore outside the regime in which U and LS are proved. No uniform control is
    claimed there."""
    return sorry(
        "T4 interface: GMPS need m0 != m1; N3 = 0 at equal masses "
        "(equal_masses_kill_the_leading_correction)"
    )


# Prints:
#
#     done
@main
def run():
    print("done")
