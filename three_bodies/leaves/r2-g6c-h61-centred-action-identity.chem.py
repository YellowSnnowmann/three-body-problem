"""Checks for r2-g6c-h61-centred-action-identity (see the markdown beside it).

Joins by reading, which no program here checks (the markdown lists them as J1 to J7):
 J1 the safe prefix lies in the fixed domain Omega (sibling leaf r2-g6c-h61-prefix-bounds);
 J2 the averaging theorem of note 52 sections 2 to 4, in its first chart with S = c p^-2
    (note 52 was read in this session, its estimates were not re-derived);
 J3 the second-order Lie series estimate (standard, stated in the markdown);
 J4 the Poisson weights of note 52 section 1: {t, f zeta} ~ eps t^2, {e, f zeta} ~ eps t;
 J5 that A{B, chi} = 0 when B is free of the inner longitude and chi has zero mean.
Each theorem checks only the real-number step that follows from such facts.
Floats are not used. Nothing here is a proof of any analytic estimate.
"""

from chemlean import *


@theorem
def the_centred_coordinate_is_an_exact_energy_difference():
    """With I = Iinf + p^2 t and D = [-1/(2 I^2) - E]/p^2, E = -1/(2 Iinf^2):
    D = t (I + Iinf) / (2 I^2 Iinf^2). Exact, no estimate."""
    p, base, t = unknown("p", above=0), unknown("base", above=0), unknown("t")
    action = base + p**2 * t
    with given(action > 0):
        energy = -1 / (2 * base**2)
        difference = (-1 / (2 * action**2) - energy) / p**2
        return show(difference == t * (action + base) / (2 * action**2 * base**2))


@theorem
def the_defining_energy_relation_gives_D_as_minus_the_correction():
    """From E = -1/(2 I^2) + c with c = rho B + U + F, the quantity
    -1/(2 I^2) - E equals -c. So D = -c/p^2. Here q stands for 1/(2 I^2)."""
    q, E, c, p = (unknown(n) for n in ("q", "E", "c", "p"))
    with given(E == -q + c, p > 0):
        return show((-q - E) == -c) and show((-q - E) / p**2 == -c / p**2)


@theorem
def the_budget_of_the_error_in_D():
    """Let u = |U|, db = |B_new - B_phys|, with u <= c1 p^6 x^3 and db <= c2 p^9 x^4,
    0 < p <= 1, 0 <= x <= X. Then (u + rho db) <= (c1 + rho c2 X) p^6 x^3, and so after
    division by p^2 the error is at most (c1 + rho c2 X) p^4 x^3."""
    u, db, c1, c2, rho, p, x, X = (unknown(n) for n in ("u", "db", "c1", "c2", "rho", "p", "x", "X"))
    with given(p > 0, p <= 1, x >= 0, x <= X, rho > 0, c2 >= 0, db >= 0, u >= 0,
               u <= c1 * p**6 * x**3, db <= c2 * p**9 * x**4):
        # p^9 x^4 <= X p^6 x^3 because p^3 <= 1 and x <= X
        first = show(p**9 * x**4 <= X * p**6 * x**3,
                     using=[p**6 * x**3 * (X - x), X * p**6 * x**3 * (1 - p**3)])
        second = show(u + rho * db <= (c1 + rho * c2 * X) * p**6 * x**3,
                      using=[rho * c2 * (X * p**6 * x**3 - p**9 * x**4)])
        return first and second


@theorem
def the_orders_of_the_displacements_by_the_poisson_weights():
    """Weights of note 52 section 1 (a join): {t, f zeta} ~ eps t^2, {e, f zeta} ~ eps t.
    The generator is eps^6 t^3. The displacements have exponents (eps, t):
    t: 1+6, 2+3 = (7, 5); zeta and e: 1+6, 1+3 = (7, 4). Exponent arithmetic only."""
    e, t = unknown("e"), unknown("t")
    return (
        show(e * e**6 == e**7)
        and show(t**2 * t**3 == t**5)
        and show(t * t**3 == t**4)
    )


@theorem
def the_first_order_bracket_of_the_outer_energy_has_order_nine():
    """B = eps^2 (z^2/2 - t) has dB/dzeta = eps^2 z. Its bracket with the generator
    eps^6 t^3 g(e) is eps^2 z * (eps t) * eps^6 t^3 g' = eps^9 t^4 z g'. Order 9, power t^4."""
    e, t = unknown("e"), unknown("t")
    return show(e**2 * e * e**6 == e**9) and show(t * t**3 == t**4)


@theorem
def the_second_order_mean_is_of_order_twelve_or_more():
    """Step 1 (loss 1/2): the quadratic part of the remainder is at most
    C (p^6)^2 = C p^12 (U has norm p^6). Later steps k >= 2 (loss delta = 1/(2N), about p^3,
    with b = p^3 the field of rho B, r_k <= p^9 / 2^(k-2)): the quadratic part is at most
    C b r_k^2 / delta^2 + C r_k^2 / delta, with exponents 3 + 18 - 6 = 15 and 18 - 3 = 15."""
    p, b, r, d = (unknown(n) for n in ("p", "b", "r", "d"))
    with given(p > 0, p <= 1, b == p**3, r == p**9, d == p**3):
        quad_b = show(b * r**2 == p**21) and show(d**2 == p**6) and show(p**21 == p**15 * p**6)
        quad_r = show(r**2 == p**18) and show(p**18 == p**15 * d)
        step1 = show(p**12 <= p**12)
        later = show(p**15 <= p**12, using=[p**12 * (1 - p**3)])
        return quad_b and quad_r and step1 and later


@theorem
def the_geometric_sum_of_squares_of_the_halved_norms():
    """If r_k <= r_2 / 2^(k-2), the squares are at most r_2^2 / 4^(k-2). A partial sum S_N of
    q^j with q = 1/4 satisfies S_N (1 - q) = 1 - q^N <= 1, so S_N <= 4/3."""
    S, qN = unknown("S"), unknown("qN")
    with given(S * (1 - exact("1/4")) == 1 - qN, qN >= 0):
        return show(S <= exact("4/3"))


@theorem
def the_number_of_halvings_gives_the_exponent_one_over_p_cubed():
    """mu = K M (b + (2+3M) d) with b = c p^3 and d <= c p^6, 0 < p <= 1: mu <= m p^3 with
    m = K M c (1 + 2 + 3M). Then N = floor(1/(4 mu)) >= 1/(4 mu) - 1 >= 1/(4 m p^3) - 1, and
    2^(-N) <= 2 * 2^(-1/(4 m p^3)), exponentially small in p^-3. Here the algebra of mu only."""
    K, M, c, p = unknown("K", above=0), unknown("M", above=0), unknown("c", above=0), unknown("p", above=0)
    with given(p <= 1):
        mu_bound = show(
            K * M * (c * p**3 + (2 + 3 * M) * c * p**6) <= K * M * c * (3 + 3 * M) * p**3,
            using=[K * M * c * (2 + 3 * M) * p**3 * (1 - p**3)],
        )
        return mu_bound


@theorem
def the_domain_ledger_of_the_halving_adds_up_to_one():
    """Note 52 section 3: one loss of 1/2 and N further losses of 1/(2N): total 1."""
    N = unknown("N", above=0)
    return show(exact("1/2") + N * (1 / (2 * N)) == 1)


@theorem
def prefix_points_lie_in_the_fixed_domain():
    """Not shown. The sibling leaf r2-g6c-h61-prefix-bounds gives, for a safe prefix with
    |E+1/2| <= eta p^2: r, |s| = O(1), H = sqrt(K)/p + O(1), R >= c p^-2, |V| = O(p), |b| = O(p^2).
    Its own proof rests on note 89 (3), a named sorry there."""
    return sorry("safe prefix with |E+1/2| <= eta p^2 lies in Omega, uniformly in small p (sibling leaf)")


@theorem
def the_averaging_theorem_of_note_52_in_the_first_chart():
    """Not shown. Note 52 sections 2 to 4 (read, not re-derived), applied with S = c p^-2,
    eps = p/sqrt(c): the pullback P is a composite of N time-one maps with N from the majorants,
    preserves rotations (so L), gives E o P = Hi + rho B + Z + D with {Hi, Z} = 0,
    Z = A U + O(p^9 t^3), D = O(p^6 exp(-c'/p^3) t^3), the displacement bounds,
    and any fixed number of derivatives on smaller domains."""
    return sorry("note 52 sections 2-4, hypotheses checked in the first chart with S = c p^-2")


@theorem
def the_second_order_lie_series_estimate():
    """Not shown. On a loss delta split in two: ||P G - G - {G, chi}|| <= (K/delta)^2 ||chi||^2 m(G),
    the same proof as note 52 (1), one more Cauchy step. A standard estimate, stated, not copied
    from a source."""
    return sorry("second-order Lie series remainder with two Cauchy losses (same proof as note 52 (1))")


@theorem
def the_mean_of_the_first_order_bracket_vanishes():
    """Not shown. A {B, chi} = {B, A chi} = 0 when g_s preserves B and chi has zero mean,
    because the circle action g_s is symplectic. J5 in the markdown; it is a one-line proof there."""
    return sorry("A{B,chi} = {B, A chi} = 0 for B invariant under g_s and A chi = 0")


@theorem
def the_centred_action_identity_of_h61():
    """The shown steps and the named sorries together give the lemma of the markdown."""
    return (
        the_centred_coordinate_is_an_exact_energy_difference()
        and the_defining_energy_relation_gives_D_as_minus_the_correction()
        and the_budget_of_the_error_in_D()
        and the_orders_of_the_displacements_by_the_poisson_weights()
        and the_first_order_bracket_of_the_outer_energy_has_order_nine()
        and the_second_order_mean_is_of_order_twelve_or_more()
        and the_geometric_sum_of_squares_of_the_halved_norms()
        and the_number_of_halvings_gives_the_exponent_one_over_p_cubed()
        and the_domain_ledger_of_the_halving_adds_up_to_one()
        and prefix_points_lie_in_the_fixed_domain()
        and the_averaging_theorem_of_note_52_in_the_first_chart()
        and the_second_order_lie_series_estimate()
        and the_mean_of_the_first_order_bracket_vanishes()
    )
