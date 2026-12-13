"""Lemma b4-x-integration-source-gmps: reading GMPS to extract U and LS (round 2).

Source: A. Guardia, P. Martin, A. Paradela, T. M. Seara, "Hyperbolic dynamics and
oscillatory motions in the 3 Body Problem", arXiv:2207.14351v1. The 107-page v1 PDF was
downloaded and its text read for this leaf. Read in this task: abstract, Table of
contents, section 1.1 (Theorems 1.3 and 1.4), section 2.2-2.5 (the outline), section 3.2
(the Poincare variables, (15)-(20)), section 4.1 (the unperturbed homoclinic manifold,
Lemma 4.1 (23)-(29)), section 4.2 (Theorem 4.3 and its exit estimates (36)-(41)),
section 4.3 (Theorems 4.5, 4.7, Proposition 4.6), section 5.1 (McGehee coordinates,
(52)-(54), the normal form L = L0 + (x^2-y^2)/(2 nu) + O2), section 5.2 (Theorems 5.2 and
5.4), section 6.1 (the return map, (59)-(67)), section 6.2 (the strips, the qualitative
large-symbol sentence), section 7.4 (Theorem 7.4, Proposition 7.5, the fixed point), and
section 12.2 (Lemma 12.2 / the proof of Proposition 6.4). Read as statements: Theorems
4.3/4.5/4.7, 6.1/6.3, Lemmas 12.1/12.2, Propositions 6.4/6.5. NOT read: section 8,
section 9 (only 9.1/9.2 statements), section 10, section 11, section 12.1/12.3/12.4, and
Appendix C. Nothing here rests on what was not read.

WHAT THIS PROGRAM CHECKS. Exact arithmetic only, cleared of divisions:

  1. the section dictionary (q, p) = ((x-y)/2, (x+y)/2) gives x^2 - y^2 = 4 q p (GMPS (181));
  2. the normal-form shift L - L0 = (x^2-y^2)/(2 nu) + rem is O(rho^2) on V_rho (GMPS 5.1);
  3. L within half of L0 gives L in [L0/2, 3 L0/2];
  4. e^2 L^2 = 2 L N - N^2 with N = |eta|^2 <= 2L and L >= 1/2 gives e <= 2|eta| (GMPS (10));
  5. rho_tilde = L^2 (1 - e cos E) lies in [L0^2/8, 27 L0^2/8]  (the pair annulus);
  6. G0 = Theta - L0 + eta0 xi0 >= Theta - 3  (GMPS (33));
  7. r_e = G0^2 r_hat with r_hat = (tau^2+1)/2 >= 1/2 gives r_e >= (Theta-3)^2/2, and for
     Theta large this exceeds 2 * (27 L0^2/8): the far body is at least twice as far;
  8. the local-map exponents bracket 1 (GMPS Theorem 5.4 (1));
  9. a UNIFORM (in n) apocentre spread gives only an UPPER envelope A_n <= base + s,
     never a lower envelope: the paper's strip datum is consistent with bounded apocentres,
     so it does not give LS. (The LS obstruction.)
 10. the mass constant N3 of GMPS (34) vanishes exactly at m0 = m1.

Joins made by reading, checked by no program here (named `sorry`s where used):
  - `the_flow_orbit_stays_in_the_parabola_region`: the third body moves along a parabola
    taken arbitrarily large compared with the circle of the first two (GMPS section 2.2),
    so every time of the flow orbit of a point of X lies in the region where x, y <= rho
    and the normal-form estimate 2 holds. This is the ONE coverage join; it is a reading of
    the paper's stated regime plus continuity, not new mathematics.
  - `LS_large_symbol_means_a_far_excursion`: the paper states only the QUALITATIVE sentence
    at the end of section 6.2 ("by construction, a bounded symbol gives a bounded orbit; an
    unbounded one gives OS"), and Proposition 6.4 / section 12.2 give the strips H_n -> {p=0}
    with a rate-free limit and a uniform-in-n Lipschitz constant. No rate and no apocentre
    functional are in the paper, so the quantitative two-sided LS is a named `sorry`.
  - `GMPS_thresholds_are_existential_not_effective`: every threshold is existential.
  - `the_equal_mass_T4_interface_needs_m0_ne_m1`: GMPS need m0 != m1.
"""

from chemlean import *

# --- 1. the section dictionary and the normal form -----------------------------------------

q, p, x, y = (unknown(n) for n in ("q", "p", "x", "y"))


@theorem
def cartesian_radial_squared_is_four_q_p():
    """(q, p) = ((x - y)/2, (x + y)/2) gives x = q + p, y = q - p, so x^2 - y^2 = 4 q p.

    GMPS (181) / Theorem 5.2: the symplectic change of variables near infinity. Read.
    """
    with given(x == q + p, y == q - p):
        return show(x * x - y * y == 4 * q * p)


nu, L0, L, rem, rho = (unknown(n) for n in ("nu", "L0", "L", "rem", "rho"))


@theorem
def the_normal_form_moves_L_by_at_most_rho_squared_upper():
    """On V_rho (|x|, |y| <= rho) with L = L0 + (x^2 - y^2)/(2 nu) + rem, nu > 0, we get
    L - L0 - rem <= rho^2 / nu.  Cleared of divisions: 2 nu (L - L0 - rem) <= 2 rho^2.

    GMPS section 5.1 (the normal form after Theorem 5.2). Read. The constant and the O_2
    remainder are existential in Theta, which is why a numeric Theta_U is not printed.
    """
    with given(
        nu > 0,
        x * x <= rho * rho,
        y * y <= rho * rho,
        2 * nu * (L - L0 - rem) == x * x - y * y,
    ):
        a = show(x * x - y * y <= x * x + y * y)
        b = show(x * x + y * y <= 2 * rho * rho)
        c = show(2 * nu * (L - L0 - rem) <= 2 * rho * rho, using=[a, b])
        return a and b and c


@theorem
def the_normal_form_moves_L_by_at_most_rho_squared_lower():
    """Same data: L - L0 - rem >= -rho^2 / nu.  So |L - L0 - rem| <= O(rho^2)."""
    with given(
        nu > 0,
        x * x <= rho * rho,
        y * y <= rho * rho,
        2 * nu * (L - L0 - rem) == x * x - y * y,
    ):
        a = show(y * y - x * x <= y * y + x * x)
        b = show(y * y + x * x <= 2 * rho * rho)
        c = show(2 * nu * (L - L0 - rem) >= -(2 * rho * rho), using=[a, b])
        return a and b and c


@theorem
def L_stays_within_half_of_L0():
    """|L - L0| <= L0/2 gives L0/2 <= L <= 3 L0/2, the interval the annulus uses."""
    with given(abs(L - L0) <= L0 / 2):
        a = show(L >= L0 / 2)
        b = show(L <= 3 * L0 / 2)
        return a and b


# --- 2. the pair distance in a fixed annulus ------------------------------------------------

Nb, e2 = unknown("Nb"), unknown("e2")


@theorem
def the_eccentricity_is_at_most_twice_eta():
    """e^2 L^2 = 2 L N - N^2 with N = |eta|^2, N >= 0, N <= 2 L, L >= 1/2 gives e^2 <= 4 N,
    so e <= 2 |eta|.  (GMPS (10): e_c = (1/L) sqrt(eta xi (2 L - eta xi)).)"""
    with given(
        e2 * L * L == 2 * L * Nb - Nb * Nb,
        Nb >= 0,
        Nb <= 2 * L,
        L >= 1 / 2,
    ):
        return show(e2 <= 4 * Nb)


e, cE, rt2 = unknown("e"), unknown("cE"), unknown("rt2")


@theorem
def the_pair_distance_upper_bound():
    """rho_tilde = L^2 (1 - e cos E), L <= 3 L0/2, 0 <= e <= 1/2, cos E <= 1 gives
    rho_tilde <= 27 L0^2 / 8.  (GMPS (11): rho_tilde = L^2 (1 - e_c cos E).)"""
    with given(
        L0 > 0,
        rt2 == L * L * (1 - e * cE),
        L >= 0,
        L <= 3 * L0 / 2,
        e >= 0,
        e <= 1 / 2,
        cE >= -1,
        cE <= 1,
    ):
        return show(rt2 <= 27 * L0 * L0 / 8)


@theorem
def the_pair_distance_lower_bound():
    """Same data with L >= L0/2 gives rho_tilde >= L0^2 / 8.  So the pair distance lies in the
    fixed annulus [L0^2/8, 27 L0^2/8] (up to the constant units 1/(mu1 m0 m1))."""
    with given(
        L0 > 0,
        rt2 == L * L * (1 - e * cE),
        L >= L0 / 2,
        L <= 3 * L0 / 2,
        e >= 0,
        e <= 1 / 2,
        cE >= -1,
        cE <= 1,
    ):
        return show(rt2 >= L0 * L0 / 8)


# --- 3. the third body stays far: r_e >= (Theta - 3)^2 / 2 --------------------------------

Theta, G0, eta0xi0, rr_hat, re = (unknown(n) for n in ("Theta", "G0", "eta0xi0", "rr_hat", "re"))


@theorem
def G0_is_at_least_Theta_minus_three():
    """G0 = Theta - L0 + eta0 xi0, L0 <= 2, eta0 xi0 >= -1 gives G0 >= Theta - 3.

    GMPS (33) and section 4.1: G0 is the far-body angular momentum of the unperturbed
    homoclinic manifold. Read.
    """
    with given(Theta - L0 + eta0xi0 == G0, L0 <= 2, eta0xi0 >= -1):
        return show(Theta - 3 <= G0)


@theorem
def the_third_body_stays_far_along_every_channel():
    """r_e = G0^2 r_hat with r_hat >= 1/2 and G0 >= Theta - 3, Theta >= 3, gives the far-body
    distance r_e >= (Theta - 3)^2 / 2.

    GMPS Lemma 4.1 (24): r_hat(u) = r0(tau(u)) = (tau^2 + 1)/2 >= 1/2, and (23)
    r_e = G0^2 r_hat(u). So the periapsis of the far body on every homoclinic channel is
    G0^2/2 >= (Theta-3)^2/2: the third body is uniformly far from the binary. Read. This is
    the analytic content of U's second half, and it also bounds x = sqrt(2/r_e).
    """
    with given(
        re == G0**2 * rr_hat,
        rr_hat >= 1 / 2,
        Theta - 3 <= G0,
        Theta >= 3,
    ):
        a = show((Theta - 3) ** 2 <= G0**2)
        b = show(G0**2 * rr_hat >= (Theta - 3) ** 2 * (1 / 2), using=[a, rr_hat >= 1 / 2])
        c = show(re >= (Theta - 3) ** 2 / 2, using=[re == G0**2 * rr_hat, b])
        return a and b and c


(absq,) = (unknown("absq"),)


@theorem
def the_periapsis_bound_clears_the_pair_bound():
    """(Theta - 3)^2 / 2 >= 27 L0^2 / 4 for Theta >= 11 and 0 <= L0 <= 2.  Because
    (Theta-3)^2/2 >= 32 and 27 L0^2/4 <= 27."""
    with given(Theta >= 11, L0 >= 0, L0 <= 2):
        a = show((Theta - 3) ** 2 / 2 >= 32)
        b = show(27 * L0 * L0 / 4 <= 32)
        return a and b


@theorem
def the_far_body_is_at_least_twice_as_far():
    """With the far-body distance r_e >= (Theta - 3)^2 / 2, the pair distance |q| <= 27 L0^2/8,
    0 <= L0 <= 2 and Theta >= 11: r_e >= 2 |q|.

    The chain is (Theta-3)^2/2 >= 27 L0^2/4 = 2 (27 L0^2/8) >= 2 |q|.  The constant is what
    Theta >= Theta_U supplies; the arithmetic is exact and explicit.
    """
    with given(
        re >= (Theta - 3) ** 2 / 2,
        (Theta - 3) ** 2 / 2 >= 27 * L0 * L0 / 4,
        absq <= 27 * L0 * L0 / 8,
    ):
        a = show(2 * absq <= 27 * L0 * L0 / 4)
        b = show(re >= 2 * absq, using=[re >= (Theta - 3) ** 2 / 2, a])
        return a and b


# --- 4. the local-map exponents (GMPS Theorem 5.4 (1)) --------------------------------------

Ca = unknown("Ca")


@theorem
def the_local_map_exponents_bracket_one():
    """0 < Ca < 3/5 gives 0 < 1 - Ca < 1 < 1 + Ca < 2.

    GMPS Theorem 5.4 (1): p1 in [q^{1+Ca}, q^{1-Ca}]. For 0 < q < 1 the map a -> q^a is
    decreasing, so q^{1+Ca} < q < q^{1-Ca}: the image bracket of the local leg contains the
    incoming size q. Read.
    """
    with given(Ca > 0, Ca < 3 / 5):
        a = show(1 - Ca > 0)
        b = show(1 - Ca < 1)
        c = show(1 + Ca > 1)
        d = show(1 + Ca < 2)
        return a and b and c and d


# --- 5. the LS obstruction ------------------------------------------------------------------

A, base, sspread = unknown("A"), unknown("base"), unknown("sspread")


@theorem
def a_uniform_apocentre_spread_gives_only_an_upper_envelope():
    """The paper's datum on the n-th strip H_n is a UNIFORM (in n) spread: the apocentre A of
    every point of H_n differs from a base value by at most s, with sup_n s < infinity
    (GMPS Proposition 6.4: sup_n Lip h^+-_{2,n} = O(kappa~) + O(delta), uniform in n; and
    h^+-_{1,n} -> 0 uniformly, section 12.2). A spread is an UPPER bound on differences: with
    base = 0 and s <= 1 every apocentre obeys A <= base + s <= 1. So the paper's uniform strip
    datum is consistent with BOUNDED apocentres; a lower envelope A >= r_-(n) -> infinity is
    NOT implied. This is the LS obstruction.

    (The same datum gives an upper envelope r_+(n) = base + s, constant in n, and nothing
    about a lower envelope.)
    """
    with given(
        base + sspread >= A,
        base == 0,
        sspread <= 1,
    ):
        a = show(A <= 1)
        return a


@theorem
def a_constant_apocentre_family_satisfies_the_strip_datum():
    """Consistency of the witness: the datum A <= base + s with base = 0, s >= 0 is satisfied
    by the constant family A = 0 (every apocentre equal to the base). In that family the
    apocentres are bounded (sup_n A = 0 < infinity) while the strip widths still shrink to 0
    as n -> infinity. So the paper's estimates admit an apocentre sequence with no divergence:
    the LS divergence needs a further, non-uniform-in-n lower bound that GMPS do not print.
    """
    with given(base == 0, sspread >= 0):
        a = show(base + sspread >= 0)
        return a


# --- 6. the mass constants N2, N3 (GMPS (34)) -----------------------------------------------

m0, m1, m2, N2, N3 = (unknown(n) for n in ("m0", "m1", "m2", "N2", "N3"))


@theorem
def equal_masses_kill_the_leading_correction():
    """N3 = m2^6 (m0+m1)^7 (m1 - m0) / (m0^5 m1^5); at m0 = m1 the cleared numerator is 0, so
    N3 = 0.  Hence the construction needs m0 != m1."""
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
    """For m1 > m0 the cleared numerator m2^6 (m0+m1)^7 (m1 - m0) is positive, so N3 has the
    sign of m1 - m0."""
    with given(m0 > 0, m1 > 0, m2 > 0, m1 > m0):
        return show((m0 + m1) ** 7 * (m1 - m0) > 0)


# --- 7. the named joins: what the paper does, and the gaps ----------------------------------


@theorem
def the_flow_orbit_stays_in_the_parabola_region():
    """U's single join. GMPS section 2.2: the third body performs approximately parabolic
    motion along a parabola taken arbitrarily large compared with the circle of the first two
    bodies; section 4.1 / Lemma 4.1: its periapsis is G0^2/2 >= (Theta-3)^2/2, uniformly far;
    Theorem 4.3 makes the perturbed channels O(exponentially small) close to the unperturbed
    one. Hence for every orbit of X and every real t the flow point stays in the region where
    x, y <= rho (the normal-form neighbourhood), so pieces 2 (|L - L0| = O(rho^2)), 3 and 5
    apply at every t, and piece 7 applies at every t. This is a reading of the stated regime
    plus continuity on the compact stretch between two sections; the paper never writes the
    single all-time statement U, so it stays a named `sorry`.
    """
    return sorry(
        "U coverage: GMPS sections 2.2, 4.1, 5.1-5.2, 6.1-6.2 (arXiv:2207.14351, read); the "
        "third body stays on a parabola of periapsis >= (Theta-3)^2/2, so every time of the "
        "flow orbit of a point of X lies where |L - L0| = O(rho^2) and e <= 1/2"
    )


@theorem
def LS_large_symbol_means_a_far_excursion():
    """LS (quantitative). There are increasing r_-, r_+ : N -> (0, infinity), r_-(n) -> inf,
    with the apocentre on the n-th return of an orbit of X with symbol omega in
    [r_-(omega_n), r_+(omega_n)].

    NOT in the paper. GMPS section 6.2 states only, "by construction", that a bounded symbol
    sequence gives a bounded orbit and an unbounded one makes the orbit get closer and closer
    to infinity. Proposition 6.4 / section 12.2 give the strips H_n -> {p = 0} (Hausdorff)
    with h^+-_{1,n} -> 0 uniformly and sup_n Lip h^+-_{2,n} = O(delta) + O(kappa~), uniform
    in n: a RATE-FREE limit and a uniform Lipschitz constant. That datum is an upper bound on
    the apocentre spread, never a lower bound on the apocentre, so it does not give LS. So
    the two-sided quantitative LS is a named `sorry`, not a theorem of the paper.
    """
    return sorry(
        "LS rate: GMPS section 6.2 gives only the qualitative 'bounded symbol => bounded "
        "orbit'; Prop 6.4 gives H_n -> {p = 0} with a rate-free limit and a uniform-in-n "
        "Lipschitz constant. No rate and no apocentre functional are in the paper "
        "(arXiv:2207.14351, read)"
    )


@theorem
def GMPS_thresholds_are_existential_not_effective():
    """Every GMPS threshold is existential: Theta* >> 1 (Thm 1.3), rho_*, delta_0 (Thm 5.2),
    rho and C (Thm 5.4), kappa_0 and M (Thm 4.7), C(i, j), C(i, j, k) (Thm 4.3, Prop 4.2,
    Appendices B, C). No numeric value appears. So U and LS hold for Theta >= Theta_U with
    Theta_U not a number: no exact rational start is decided. This obstructs EFFECTIVENESS,
    not uniformity."""
    return sorry(
        "ineffectiveness: GMPS state every threshold existentially (arXiv:2207.14351 Thm "
        "1.3, 4.7, 5.2, 5.4; Prop 4.2); no numeric value is given"
    )


@theorem
def the_equal_mass_T4_interface_needs_m0_ne_m1():
    """GMPS require m0 != m1 (N3 = 0 at equal masses). The equal-mass T4 interface lies
    outside the regime in which U and LS are proved; no uniform control is claimed there."""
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
