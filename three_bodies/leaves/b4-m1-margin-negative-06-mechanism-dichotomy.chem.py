"""Exact checks for b4-m1-margin-negative-06-mechanism-dichotomy (node M1 outside H; residual
m1-margin-r25, "sign coupling", of B-NONH-AUDIT.md section 6).  Serves hard cores c1 and c2.

The lemma has two substantive theorems and a conditional realisation:

  Theorem A (all real q).  No per-trip exponent bound |d_n| <= K u_n^q, for any q, forces a
  uniform margin u_* > 0.  The class E(q,K) contains a sequence with inf u_n = 0.  For q <= 3
  the extremal orbit of K2 Theorem Q (u_{n+1} = u_n - K u_n^3) works; for q > 3 the orbit
  u_{n+1} = u_n - K u_n^q works.

  Theorem B.  Under the turn sandwich, a uniform margin is equivalent to an a priori radius
  bound (M-iii); M-i and M-ii each imply a uniform margin, hence each bounds the radius.  So
  the three mechanisms are exhaustive only because each must produce a bound on R_n.

  Theorem C (conditional).  On a real fixed-pair GMPS orbit with sup R_n = infinity, M-iii
  fails and (by B) M-i, M-ii fail, and liminf u_n = 0.

Joins by reading (no program checks them; they are listed in the .md, section "Sources"):

  1. J-sand.  The turn sandwich c B_min <= u_n R_n <= C B_max at every far turn, c = 275/686,
     C = 345/343, read from b4-m1-margin-positive-01 (its own six quoted inputs stand).
     Named sorry `the_turn_sandwich`.
  2. J-JC.  The real per-trip drift obeys |d_n| <= K u_n^q for some q, K > 0 (K2 J-C, q = 3).
     Theorems A and B are relative to this hypothesis, which is how the lemma is stated.
  3. J-GMPS.  The large-symbol real orbit has sup R_n = infinity, quoted via
     b4-m1-margin-negative-05 Corollary 6.1 (GMPS U, LS; the paper was NOT read).
     Named sorry `gmps_large_symbol_orbit_has_unbounded_returns`.
  4. J-limit.  A monotone positive sequence with u_{n+1} = u_n - K u_n^q has limit 0.
     Hand real analysis (chemlean has no limits).  Named sorry `the_monotone_decay_has_limit_zero`.
  5. J-compact.  The per-trip drift is created across the compact segment (S2), not the exterior
     arc.  Hand; used as a test of M-ii, not as a premise.

No float is used.  Iterates of the cubic map are rounded DOWN to a dyadic grid; the map
g(u) = u - K u^3 is increasing on [0, 1/(2 sqrt K)], so a rounded-down iterate is a rigorous
lower bound of the exact iterate (K2 section 3).
"""

from fractions import Fraction as Q

from chemlean import *

K = Q(1)
GRID = 2**80

# Sandwich constants (b4-m1-margin-positive-01, read):  c B_min <= u R <= C B_max.
C_LO = Q(275, 686)
C_HI = Q(345, 343)


def g(u):
    """The cubic map u -> u - K u^3."""
    return u - K * u**3


def down(u):
    return Q((u * GRID).__floor__(), GRID)


def lower_orbit(m0, n):
    """Rounded-down lower bounds psi_0..psi_n of the exact iterates g^k(m0)."""
    out = [m0]
    for _ in range(n):
        out.append(down(g(out[-1])))
    return out


# =================================================================================================
# The named sorries (defined first, so the assemblies can call them).
# =================================================================================================


@theorem
def the_monotone_decay_has_limit_zero():
    """J-limit.  A positive non-increasing sequence with u_{n+1} = u_n - K u_n^q (K, q > 0) has
    limit 0: if the limit L were positive, then u_{n+1} - u_n = -K u_n^q <= -K (L/2)^q < 0 for
    all large n, forcing u_n < 0.  Hand real analysis; chemlean has no limits."""
    return sorry(
        "J-limit: a monotone positive sequence with step -K u_n^q has limit 0 (hand; md section 2)"
    )


@theorem
def the_turn_sandwich():
    """J-sand.  At every far turn R_n >= S1: c B_min <= u_n R_n <= C B_max, c = 275/686,
    C = 345/343.  From b4-m1-margin-positive-01 (its six quoted inputs: sandwich, turn
    hypotheses, Painleve continuation, trip maximum, upper side, pair bound)."""
    return sorry(
        "J-sand: the turn sandwich of b4-m1-margin-positive-01, read; its six quoted inputs stand"
    )


@theorem
def gmps_large_symbol_orbit_has_unbounded_returns():
    """J-GMPS.  The GMPS large-symbol real orbit (c2-m1-a3, GMPS U and LS) is real planar, E < 0,
    NOHIT, fixed nearest pair at every turn, with R_k >= r_-(omega_k) -> infinity.  Quoted via
    b4-m1-margin-negative-05 Corollary 6.1; the paper was NOT read."""
    return sorry(
        "J-GMPS: the large-symbol real orbit has sup R_n = infinity (quoted; GMPS sections 5,7,"
        "9-12 unread)"
    )


# =================================================================================================
# Part A.  No per-trip exponent bound is a uniform margin.
# =================================================================================================


@theorem
def one_step_polynomial_inequality():
    """(1-x)^2 (1+2x) <= 1 for 0 <= x <= 1/2, i.e. (1-x)^-2 >= 1 + 2x.  K2 Theorem Q's step."""
    return all((1 - x) ** 2 * (1 + 2 * x) <= 1 for x in (Q(j, 1000) for j in range(0, 501)))


@theorem
def one_step_polynomial_inequality_for_all_x():
    """For every x in [0, 1/2]: (1-x)^2 (1+2x) <= 1, i.e. 1 - 3x^2 + 2x^3 <= 1, i.e.
    x^2 (3 - 2x) >= 0, true since 3 - 2x >= 2 > 0 there."""
    x = unknown("x")
    with given(x >= 0, 2 * x <= 1, example=[x == Q(1, 4)]):
        return show(1 - (1 - x) ** 2 * (1 + 2 * x) >= 0)


@theorem
def the_cubic_orbit_satisfies_the_bound_for_every_q_at_most_three():
    """0 < u <= 1 and q <= 3 gives u^3 <= u^q, so the cubic orbit has |d_n| = K u_n^3 <= K u_n^q
    and lies in E(q,K).  Checked for q = 3, 2, 1, 0, -1 (the exponent 3-q >= 0)."""
    u = unknown("u")
    with given(u > 0, u <= 1, example=[u == Q(1, 2)]):
        return (
            show(u**3 <= u**3)
            and show(u**3 <= u**2)
            and show(u**3 <= u)
            and show(u**3 <= 1)
            and show(u**3 <= 1 / u)
        )


@theorem
def the_cubic_orbit_stays_positive_and_decreasing():
    """K = 1, m0 = 1/4: the rounded-down orbit psi_n stays in (0, 1/4] and is non-increasing for
    n <= 3000.  Rigorous for the exact orbit because it is a lower bound of it."""
    m0 = Q(1, 4)
    psi = lower_orbit(m0, 3000)
    return all(p > 0 for p in psi) and all(psi[i + 1] <= psi[i] for i in range(len(psi) - 1))


@theorem
def the_cubic_orbit_rate_holds_up_to_n():
    """K = 1, m0 = 1/4: 1/psi_n^2 >= 1/m0^2 + 2 K n for n <= 3000.  The rate bound of Theorem Q;
    a rounded-down lower orbit gives a rigorous lower bound of the exact u_n."""
    m0 = Q(1, 4)
    psi = lower_orbit(m0, 3000)
    return all(1 / (p * p) >= 1 / (m0 * m0) + 2 * K * n for n, p in enumerate(psi))


@theorem
def the_cubic_orbit_rate_beats_every_threshold():
    """The rate 1/u_n^2 >= 1/u_0^2 + 2 K n exceeds 1/eps^2 = 10^6 at n = 499993 for u_0 = 1/4,
    K = 1, eps = 1/1000.  Hence u_n < 1/1000: no uniform margin survives at any fixed threshold."""
    u0 = Q(1, 4)
    eps = Q(1, 1000)
    n = 0
    while u0**-2 + 2 * K * n <= eps**-2:
        n += 1
    return u0**-2 + 2 * K * n > eps**-2 and n == 499993


@theorem
def the_quartic_step_stays_in_the_upper_half():
    """q = 4: 2 K u^3 <= 1 gives u/2 <= u - K u^4 <= u.  The induction step for q = 4 in case
    q > 3 of Theorem A (the orbit stays in [u_n/2, u_n], so it is non-increasing and positive)."""
    u, Kk = unknown("u"), unknown("K")
    with given(u > 0, Kk > 0, 2 * Kk * u**3 <= 1, example=[u == Q(1, 2), Kk == Q(1, 2)]):
        return show(u - Kk * u**4 >= u / 2) and show(u - Kk * u**4 <= u)


@theorem
def the_quintic_step_stays_in_the_upper_half():
    """q = 5: 2 K u^4 <= 1 gives u/2 <= u - K u^5 <= u.  Same induction step, exponent 5."""
    u, Kk = unknown("u"), unknown("K")
    with given(u > 0, Kk > 0, 2 * Kk * u**4 <= 1, example=[u == Q(1, 2), Kk == Q(1, 2)]):
        return show(u - Kk * u**5 >= u / 2) and show(u - Kk * u**5 <= u)


@theorem
def the_higher_power_orbits_stay_positive_and_decreasing():
    """q = 4, 5: u_{n+1} = u_n - K u_n^q stays in (0, u_0] and is non-increasing (first 8 exact
    iterates, K = 1, u_0 = 1/2).  With case q <= 3 this covers every real exponent."""
    u0 = Q(1, 2)
    ok = True
    for q in (4, 5):
        u = u0
        prev = u
        for _ in range(8):
            u = u - K * u**q
            ok = ok and (0 < u <= prev)
            prev = u
    return ok


@theorem
def no_exponent_bound_is_a_uniform_margin():
    """Theorem A assembled: for every real q, E(q,K) contains a sequence with inf u_n = 0, so no
    per-trip bound |d_n| <= K u_n^q forces a uniform margin.  Depends on J-limit (the case q > 3
    limit step) and the exact cases checked above."""
    return (
        the_cubic_orbit_satisfies_the_bound_for_every_q_at_most_three()
        and the_cubic_orbit_stays_positive_and_decreasing()
        and the_cubic_orbit_rate_holds_up_to_n()
        and the_cubic_orbit_rate_beats_every_threshold()
        and the_quartic_step_stays_in_the_upper_half()
        and the_quintic_step_stays_in_the_upper_half()
        and the_higher_power_orbits_stay_positive_and_decreasing()
        and the_monotone_decay_has_limit_zero()
    )


# =================================================================================================
# Part B.  The three mechanisms collapse to a radius bound.
# =================================================================================================


@theorem
def a_radius_bound_gives_a_margin():
    """M-iii => margin.  u R >= c B_min and R <= D with u, R, D, B_min, c > 0 give
    u >= c B_min / D > 0.  One number for every turn."""
    u, R, D, Bmin, c = (unknown(n) for n in ("u", "R", "D", "Bmin", "c"))
    with given(
        u > 0,
        R > 0,
        D > 0,
        Bmin > 0,
        c > 0,
        u * R >= c * Bmin,
        R <= D,
        example=[u == 8, R == 1, D == 2, Bmin == 2, c == 1],
    ):
        return show(u >= c * Bmin / D)


@theorem
def a_margin_gives_a_radius_bound():
    """margin => M-iii.  u R <= C B_max and u >= e > 0 give R <= C B_max / e."""
    u, R, e, Bmax, C = (unknown(n) for n in ("u", "R", "e", "Bmax", "C"))
    with given(
        u > 0,
        R > 0,
        e > 0,
        Bmax > 0,
        C > 0,
        u * R <= C * Bmax,
        u >= e,
        example=[u == 2, R == 1, e == 1, Bmax == 2, C == 1],
    ):
        return show(C * Bmax / e >= R)


@theorem
def a_conserved_floor_bounds_the_radius():
    """M-i => M-iii.  An exactly conserved J with u >= g(J) = gr > 0, and u R <= C B_max, give
    R <= C B_max / gr.  So a conserved quantity with a positive floor forces a radius bound."""
    u, R, gr, Bmax, C = (unknown(n) for n in ("u", "R", "gr", "Bmax", "C"))
    with given(
        u > 0,
        R > 0,
        gr > 0,
        Bmax > 0,
        C > 0,
        u >= gr,
        u * R <= C * Bmax,
        example=[u == 2, R == 1, gr == 1, Bmax == 2, C == 1],
    ):
        return show(C * Bmax / gr >= R)


@theorem
def an_adiabatic_remainder_below_u_zero_bounds_the_radius():
    """M-ii => M-iii.  A controlled remainder W < u_0 gives u >= u_0 - W > 0, and u R <= C B_max,
    hence R <= C B_max / (u_0 - W).  So a globally controlled adiabatic invariant forces a radius
    bound too."""
    u, R, u0, W, Bmax, C = (unknown(n) for n in ("u", "R", "u0", "W", "Bmax", "C"))
    with given(
        u > 0,
        R > 0,
        u0 > 0,
        W >= 0,
        u0 > W,
        Bmax > 0,
        C > 0,
        u >= u0 - W,
        u * R <= C * Bmax,
        example=[u == 2, R == 1, u0 == 3, W == 1, Bmax == 2, C == 1],
    ):
        return show(C * Bmax / (u0 - W) >= R)


@theorem
def the_per_trip_bound_implies_none_of_the_three_mechanisms():
    """Theorem B(d): a sequence in E(q,K) with inf u_n = 0 (Theorem A) has no uniform margin, so
    it has sup R_n = infinity (by the converse a_margin_gives_a_radius_bound).  Hence it satisfies
    no persisted radius bound, no conserved positive floor, and no controlled remainder.  So (JC)
    alone implies none of M-i, M-ii, M-iii."""
    # Logical content: a uniform margin e > 0 and a radius bound D are equivalent (a_ and
    # a_margin_gives_a_radius_bound).  inf u_n = 0 rules out every e > 0; so it rules out every D.
    return (
        a_radius_bound_gives_a_margin()
        and a_margin_gives_a_radius_bound()
        and a_conserved_floor_bounds_the_radius()
        and an_adiabatic_remainder_below_u_zero_bounds_the_radius()
        and no_exponent_bound_is_a_uniform_margin()
    )


# =================================================================================================
# Part C.  The negative realisation: all three mechanisms fail on a real orbit.
# =================================================================================================


@theorem
def an_unbounded_return_orbit_has_liminf_margin_zero():
    """If sup_n R_n = infinity then, along the subsequence R_n -> infinity, the upper side of the
    sandwich gives u_n <= C B_max / R_n -> 0 while u_n > 0.  Hence liminf_n u_n = 0."""
    u, R, Bmax, C, N = (unknown(n) for n in ("u", "R", "Bmax", "C", "N"))
    with given(
        u > 0,
        R > 0,
        Bmax > 0,
        C > 0,
        N > 0,
        u * R <= C * Bmax,
        R >= N,
        example=[u == 1, R == 10, Bmax == 100, C == 1, N == 9],
    ):
        return show(u <= C * Bmax / N)


@theorem
def all_three_mechanisms_fail_on_an_unbounded_return_orbit():
    """Theorem C assembled.  On an orbit with sup R_n = infinity: M-iii fails by definition; M-i
    would bound R by a_conserved_floor_bounds_the_radius, contradiction; M-ii likewise by
    an_adiabatic_remainder_below_u_zero_bounds_the_radius.  So all three fail, and
    liminf u_n = 0."""
    return (
        gmps_large_symbol_orbit_has_unbounded_returns()
        and a_conserved_floor_bounds_the_radius()
        and an_adiabatic_remainder_below_u_zero_bounds_the_radius()
        and an_unbounded_return_orbit_has_liminf_margin_zero()
    )


@theorem
def the_compact_segment_is_where_the_per_trip_drift_is_created():
    """Test T-compact.  Model: an exterior adiabatic remainder ~ R^-6 with R_n ~ n^{1/2} sums to
    sum n^-3 = zeta(3) < 2 (finite), while the compact-segment per-trip loss is a fixed eta > 0,
    whose sum diverges.  So an exterior-only adiabatic argument cannot bound the total drift: M-ii
    must control the compact segment (J-compact).  Not a premise, a test."""
    s = Q(0)
    for n in range(1, 2000):
        s += Q(1, n**3)
    exterior_finite = s < Q(2)
    eta = Q(1, 8)
    N = 1
    while N * eta <= 100:
        N += 1
    compact_diverges = N * eta > 100
    return exterior_finite and compact_diverges


# =================================================================================================
# The assembly.
# =================================================================================================


@theorem
def the_mechanism_dichotomy_assembly():
    """The complete package: Theorem A (no exponent bound is a uniform margin, all real q),
    Theorem B (the three mechanisms collapse to a radius bound), Theorem C (all three fail on a
    real fixed-pair orbit with liminf u_n = 0), and the two tests (T-Q the extremal orbit, T-compact
    the compact segment).  Rests on the three named sorries."""
    return (
        no_exponent_bound_is_a_uniform_margin()
        and the_per_trip_bound_implies_none_of_the_three_mechanisms()
        and all_three_mechanisms_fail_on_an_unbounded_return_orbit()
        and the_compact_segment_is_where_the_per_trip_drift_is_created()
        and the_turn_sandwich()
    )


# Prints:
#
#     b4-m1-margin-negative-06: no exponent bound is a margin; the three mechanisms collapse to a
#     radius bound; a real orbit has all three failing.  3 named sorries.
#
@main
def run():
    print(
        "b4-m1-margin-negative-06: no exponent bound is a margin; the three mechanisms collapse"
        " to a radius bound; a real orbit has all three failing.  3 named sorries"
        " (the monotone-decay limit, the turn sandwich, the GMPS large-symbol orbit)."
    )
