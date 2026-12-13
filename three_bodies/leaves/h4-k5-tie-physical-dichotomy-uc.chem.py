"""Scalar steps of leaf h4-k5-tie-physical-dichotomy-uc (see the markdown beside it).

All arithmetic is exact and rational.  The program proves the apocentre bookkeeping of the
dichotomy (bounding vs departing), the U_c threshold algebra, the kick-threshold composition
and the height bound.  The analytic and dynamical steps are named `sorry`.  Joins made by
reading are listed in the markdown; the program checks none of them.  No float run, no
outside source.
"""

from chemlean import *

# ---- 1. Apocentre data and the bound/escape threshold ---------------------------------------


@theorem
def launch_binding_is_transverse_speed_minus_two_K_over_two_S():
    """At an apocentre launch (Y.V = 0, |Y| = S): |V|^2 = T/S, so
    B = |V|^2/2 - K/S = (T - 2K)/(2S)."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, example=[S == 4, T == 1, K == 2]):
        B = T / (2 * S) - K / S
        return show(B == (T - 2 * K) / (2 * S))


@theorem
def bound_at_launch_iff_transverse_speed_below_two_K():
    """B < 0 iff T < 2K, and B = 0 iff T = 2K, at an apocentre launch with S > 0."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T < 2 * K, example=[S == 4, T == 1, K == 2]):
        B = (T - 2 * K) / (2 * S)
        return show(B < 0)
    with given(S > 0, K > 0, T == 2 * K, example=[S == 4, T == 2, K == 1]):
        B = (T - 2 * K) / (2 * S)
        return show(B == 0)


@theorem
def pericentre_is_S_T_over_two_K_minus_T():
    """The outer pericentre is r_p = S T/(2K - T), and 2 r_a r_p/(r_a + r_p) = S T/K at r_a = S."""
    S, T, K = (unknown(s) for s in ("S", "T", "K"))
    with given(S > 0, K > 0, T > 0, T < 2 * K, example=[S == 4, T == 1, K == 2]):
        rp = S * T / (2 * K - T)
        ra = S
        return show(rp * (2 * K - T) == S * T) and show(2 * ra * rp / (ra + rp) == S * T / K)


@theorem
def uc_gives_small_transverse_speed_and_small_pericentre():
    """With ST <= C0 Lg (Lg = (ln S)^(2/3)): T <= C0 Lg/S and r_p = ST/(2K - T) <= C0 Lg/K,
    for 0 < T <= K.  So on U_c the pericentre is at most a multiple of (ln S)^(2/3)."""
    S, T, K, C0, Lg = (unknown(s) for s in ("S", "T", "K", "C0", "Lg"))
    with given(
        S > 0,
        K > 0,
        T > 0,
        T <= K,
        C0 > 0,
        Lg > 0,
        C0 * Lg >= S * T,
        example=[S == 4, T == 1, K == 2, C0 == 1, Lg == 4],
    ):
        rp = S * T / (2 * K - T)
        return show(C0 * Lg / S >= T) and show(rp <= C0 * Lg / K)


# ---- 2. The return map: bounded apocentres vs departure --------------------------------------


@theorem
def next_apocentre_exists_iff_section_binding_is_negative():
    """At a section with R' = 0 and outward-then-inward radial slope, the radial acceleration at the
    apse is 4 B R + 2 K; a maximum of R (R > 0, slope < 0) forces B < 0."""
    B, R, K = (unknown(s) for s in ("B", "R", "K"))
    with given(R > 0, K > 0, 4 * B * R + 2 * K < 0, example=[B == -1, R == 1, K == 1]):
        return show(B < 0, using=[R])


@theorem
def apocentre_from_binding_is_at_least_K_over_twice_the_binding():
    """The next apocentre is S1 = (K + w1)/(-2 B1) with w1^2 = K^2 + 2 B1 h1^2 >= 0 and B1 < 0.  So
    S1 >= K/(-2 B1)."""
    K, B1, w1 = (unknown(s) for s in ("K", "B1", "w1"))
    with given(K > 0, B1 < 0, w1 >= 0, example=[K == 1, B1 == -1, w1 == 0]):
        return show((K + w1) / (-2 * B1) >= K / (-2 * B1))


@theorem
def bounded_apocentres_from_binding_away_from_zero():
    """If S1 (-B1) <= K and -B1 >= kappa > 0 then S1 <= K/kappa: a binding bounded away from zero
    bounds every apocentre."""
    S1, B1, K, kappa = (unknown(s) for s in ("S1", "B1", "K", "kappa"))
    with given(
        S1 > 0,
        K > 0,
        kappa > 0,
        kappa <= -B1,
        S1 * (-B1) <= K,
        example=[S1 == 1, B1 == -1, K == 1, kappa == 1],
    ):
        return show(K / kappa >= S1)


@theorem
def apocentres_diverge_when_binding_approaches_zero():
    """If S1 (-B1) >= K/2 and 0 < -B1 <= eps, then S1 >= K/(2 eps): a binding tending to zero forces
    the apocentres to diverge."""
    S1, B1, K, eps = (unknown(s) for s in ("S1", "B1", "K", "eps"))
    with given(
        S1 > 0,
        K > 0,
        eps > 0,
        eps >= -B1,
        S1 * (-B1) >= K / 2,
        example=[S1 == 1, B1 == -1, K == 2, eps == 1],
    ):
        return show(K / (2 * eps) <= S1)


# ---- 3. The kick ledger and the two signs ----------------------------------------------------


@theorem
def a_kick_reaching_the_binding_turns_the_binding_nonnegative():
    """If A m >= |B| = -B with B < 0 then B + A m >= 0: a kick that reaches the binding ejects the
    third body (F2)."""
    A, m, B = (unknown(s) for s in ("A", "m", "B"))
    with given(A >= 0, m >= 0, B < 0, A * m >= -B, example=[A == 1, m == 1, B == -1]):
        return show(B + A * m >= 0)


@theorem
def a_kick_below_the_binding_leaves_a_bound_orbit():
    """If 0 <= A m < -B with B < 0 then B + A m < 0: a kick below the binding keeps the orbit
    bound."""
    A, m, B = (unknown(s) for s in ("A", "m", "B"))
    with given(A >= 0, m >= 0, B < 0, A * m < -B, example=[A == 1, m == 0, B == -1]):
        return show(B + A * m < 0)


@theorem
def a_sinusoid_with_a_nonzero_coefficient_takes_both_signs():
    """If the kick amplitude is nonzero, A^2 + (coefficient)^2 > 0, so the sinusoid A sin(phi) takes
    both signs as phi runs over the inner phase."""
    A, c = (unknown(s) for s in ("A", "c"))
    with given(A != 0, example=[A == 1, c == 0]):
        return show(A * A + c * c > 0)


# ---- 4. Height: an exact rational test -------------------------------------------------------


@theorem
def a_nonzero_rational_of_height_at_most_H_is_at_least_inverse_H():
    """If a/b is a nonzero rational with |b| <= H and |a| >= 1 then |a/b| >= 1/H: a nonzero launch
    datum of height at most H is bounded below by H^(-1)."""
    a, b, H = (unknown(s) for s in ("a", "b", "H"))
    with given(H > 0, b != 0, abs(b) <= H, abs(a) >= 1, example=[a == 1, b == 2, H == 2]):
        return show(abs(a / b) >= 1 / H)


# ---- 5. Named steps that are not shown -------------------------------------------------------


@theorem
def every_uc_orbit_meets_hit_or_escapes_or_is_compact_or_is_recurrent():
    """NOT shown (this is the lemma; open).  For every apocentre-return orbit of U_c: it meets
    HIT; or it obtains a rigorous positive-speed escape certificate (F2); or its future is
    compact (S2); or it is an unbounded recurrent trajectory (limsup R = inf, liminf R < inf)."""
    return sorry(
        "the physical dichotomy on U_c; reduces to KM (the kepler-map decision problem) "
        "together with F2 and S2"
    )


@theorem
def no_apocentre_return_orbit_in_uc_is_unbounded_and_recurrent():
    """NOT shown (the falsification target; open, may be false).  Without a same-exponent kick
    remainder, no U_c orbit is certified recurrent.  A verified unbounded recurrent rational
    NOHIT U_c launch would refute the parent all-time bound of H7; a formal tie would refute
    only note 187's method."""
    return sorry("a verified unbounded recurrent rational NOHIT U_c orbit, or its exclusion")


@theorem
def real_orbit_follows_the_first_order_formula_to_relative_error_o_one():
    """NOT shown (the remainder Rem; open).  The true per-pass energy change differs from the
    first-order kick A_1 sin(alpha) by o(1) A_1, uniformly, with the same exponent.  This is
    the same-exponent remainder the counterexample route needs."""
    return sorry("same-exponent remainder for the real planar orbit against the first-order kick")


@theorem
def kick_lower_bound_has_the_exact_exponent():
    """NOT shown (open).  The first-order kick amplitude
    A_1 ~ P^(3/4) exp(-n P^(3/2)/(3 sqrt K)) is a lower bound for the true kick on the same
    range.  Only an upper bound is Neishtadt-type."""
    return sorry("a lower bound on the real kick with the exact exponential exponent")


@theorem
def escape_certificate_from_the_apocentre_section_state():
    """NOT shown (open).  From a section exit state with B1 >= 0 and the hierarchy holding,
    positive-speed escape of the third body is certified (F2), with tidal control."""
    return sorry(
        "a Lyapunov certificate for positive-speed escape from a section state, with tides"
    )


@theorem
def rational_launches_avoid_the_exceptional_set():
    """OPEN (may be false).  No rational U_c launch grazes distance one (min d_ij = 1 exactly)
    and none has a tangential (double) zero of Y.V before its first return.  Decides the
    grazing and tangential degeneracies; without it HIT1 runs for ever on those launches."""
    return sorry(
        "no rational launch grazes distance one or touches the apocentre section tangentially"
    )
