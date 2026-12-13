"""Leaf b4-s1-excursions-final-tail-p-interface: final-leg TAIL and the P2/P3 interface.

Node S1 of LEAF_B.md. Residuals s1-excursions-r9 (final-leg TAIL) and s1-excursions-r10
(the P2/P3 interface at J_infinity = 0).

This program checks only the SCALAR content of the lemma:

  * the additive loss Loss = 2 s_max T_s + kappa d^2 T_a / a_lo^2, that it is non-negative, and
    that it scales as S^(-3/2) when the tail integrals do;
  * the sign of the strict-margin hand-over r - d >= (j_l - Loss)/(2 kappa), and the fact that a
    non-positive surplus j_l - Loss gives no strict margin;
  * the two outer growth constants: the parabolic R = (9K/2)^(1/3) t^(2/3) keeps R R'^2 = 2K, and
    the hyperbolic R = v_inf t has constant radial speed;
  * the tail exponents: int R^-3 dt over a parabolic tail is S^(-3/2), and that dominates the
    hyperbolic S^(-2);
  * the identity J = kappa (p - d)(P - d)/a, so J_infinity = 0 says exactly p_infinity = d
    (limiting periapse equals the floor).

The analysis itself (the true perturbed outer arc, its clock integrals via the radial clock
dt/R^2 = dw/Lambda, and the reduction of T_tail to int R^-3 dt) is a hand proof in the .md beside
this file. The two analytic steps that are not shown are named sorries at the bottom.
"""

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The additive loss and its S^(-3/2) scaling.
#
# Loss = 2 s_max T_s + kappa d^2 T_a / a_lo^2, the form of s1-escape section 3, where
# T_a = int |a'| dt, T_s = int |d|s|/dt| dt over the leg. It is non-negative, and if both
# integrals are at most C_T u with u = S^(-3/2) then Loss is at most C_L u.
# ---------------------------------------------------------------------------


@theorem
def loss_is_nonnegative():
    """Loss = 2 s_max T_s + kappa d^2 T_a / a_lo^2 >= 0 for nonnegative s_max, T_s, T_a."""
    smax, Ts, kappa, d, Ta, alo = [unknown(n) for n in ("smax", "Ts", "kappa", "d", "Ta", "alo")]
    with given(smax >= 0, Ts >= 0, kappa > 0, d > 0, Ta >= 0, alo > 0):
        loss = 2 * smax * Ts + kappa * d**2 * Ta / alo**2
        return show(loss >= 0)


@theorem
def loss_scales_by_the_tail_unit():
    """T_a, T_s <= C_T u, s_max <= s_hi, a_lo >= a_0 > 0  ==>  Loss <= C_L u with u = S^(-3/2).

    u stands for S^(-3/2).  The two terms are bounded separately: the spin term by 2 s_hi C_T u,
    the axis term by kappa d^2 C_T u / a_0^2, using a_lo >= a_0.
    """
    smax, Ts, Ta, kappa, d, alo, CT, u, shi, a0 = [
        unknown(n) for n in ("smax", "Ts", "Ta", "kappa", "d", "alo", "CT", "u", "shi", "a0")
    ]
    with given(
        smax >= 0,
        smax <= shi,
        Ts >= 0,
        Ts <= CT * u,
        Ta >= 0,
        Ta <= CT * u,
        kappa > 0,
        d > 0,
        alo >= a0,
        a0 > 0,
        CT >= 0,
        u >= 0,
    ):
        loss = 2 * smax * Ts + kappa * d**2 * Ta / alo**2
        return show(loss <= (2 * shi + kappa * d**2 / a0**2) * CT * u)


@theorem
def loss_vanishes_with_the_tail_unit():
    """The loss tends to 0 with u = S^(-3/2): for every eps > 0, u <= eps once S is large, and then
    Loss <= C_L u <= C_L eps.  Modelled as Loss <= C_L u and u <= eps giving Loss <= C_L eps."""
    CL, u, eps, loss = [unknown(n) for n in ("CL", "u", "eps", "loss")]
    with given(CL >= 0, u >= 0, u <= eps, loss <= CL * u):
        return show(loss <= CL * eps)


# ---------------------------------------------------------------------------
# 2. The hand-over margin and its sign.
# ---------------------------------------------------------------------------


@theorem
def strict_margin_from_positive_surplus():
    """j_l > Loss and kappa > 0 give (j_l - Loss)/(2 kappa) > 0."""
    kappa, jl, loss = [unknown(n) for n in ("kappa", "jl", "loss")]
    with given(kappa > 0, jl > loss):
        return show((jl - loss) / (2 * kappa) > 0)


@theorem
def clearance_is_strictly_above_d():
    """d + (j_l - Loss)/(2 kappa) > d when kappa > 0 and j_l > Loss."""
    d, kappa, jl, loss = [unknown(n) for n in ("d", "kappa", "jl", "loss")]
    with given(kappa > 0, d > 0, jl > loss):
        return show(d + (jl - loss) / (2 * kappa) > d)


@theorem
def no_strict_margin_when_surplus_nonpositive():
    """j_l <= Loss and kappa > 0 give (j_l - Loss)/(2 kappa) <= 0: no strictly positive margin."""
    kappa, jl, loss = [unknown(n) for n in ("kappa", "jl", "loss")]
    with given(kappa > 0, jl <= loss):
        return show((jl - loss) / (2 * kappa) <= 0)


@theorem
def surplus_nonpositive_from_the_tail_limit():
    """If J(t) >= j_l - Loss for all large t and J(t) <= eps for every eps > 0, then j_l <= Loss.

    Modelled as: from j_l - Loss <= J and J <= eps, conclude j_l - Loss <= eps.  Passing eps -> 0
    is the hand step (J(t) -> J_infinity = 0).
    """
    jl, loss, J, eps = [unknown(n) for n in ("jl", "loss", "J", "eps")]
    with given(jl - loss <= J, eps >= J, eps >= 0):
        return show(jl - loss <= eps)


# ---------------------------------------------------------------------------
# 3. The two outer growth constants (Kepler clocks).
# ---------------------------------------------------------------------------


@theorem
def parabolic_growth_keeps_RR_prime_squared():
    """For R = (9K/2)^(1/3) t^(2/3) one has R R'^2 = 2K.

    Write R = (3/2) c t^(2/3) with c^3 = 4K/3.  Then R' = c t^(-1/3) and R R'^2 = (3/2) c^3
    = (3/2)(4K/3) = 2K; and ((3/2) c)^3 = (27/8)(4K/3) = 9K/2 fixes the leading constant.
    """
    K = unknown("K", above=0)
    c = unknown("c", above=0)
    with given(c**3 == 4 * K / 3):
        return show(exact("3/2") * c * c**2 == 2 * K) and show((exact("3/2") * c) ** 3 == 9 * K / 2)


@theorem
def parabolic_tail_dominates_hyperbolic():
    """Put x = S^(-1/2) in (0, 1].  The parabolic tail is S^(-3/2) = x^3 and the hyperbolic tail is
    S^(-2) = x^4, and x^3 >= x^4 since x^3 (1 - x) >= 0.  So the zero-speed (parabolic) tail is the
    larger of the two, and its exponent S^(-3/2) covers the positive-speed case."""
    x = unknown("x", above=0)
    with given(x <= 1, x >= 0):
        return show(x**3 >= x**4)


# ---------------------------------------------------------------------------
# 4. Tail exponents.
#
# int_S^infinity R^(-5/2) dR = (2/3) S^(-3/2), because 5/2 - 1 = 3/2 and 1/(5/2 - 1) = 2/3.
# With the parabolic clock dt = dR / v and v^2 = 2K/R, int_S^infinity R^-3 dt is of the same
# order S^(-3/2).  The hyperbolic tail is int_S^infinity R^-3 dR / v_inf = S^(-2)/(2 v_inf),
# strictly smaller.
# ---------------------------------------------------------------------------


@theorem
def parabolic_tail_antiderivative():
    """int R^(-5/2) dR = -(2/3) R^(-3/2): 5/2 - 1 = 3/2 and 1/(5/2 - 1) = 2/3."""
    return show(exact("5/2") - 1 == exact("3/2")) and show(exact("2/3") == 1 / exact("3/2"))


# ---------------------------------------------------------------------------
# 5. The J-identity: J_infinity = 0 says exactly p_infinity = d.
#
# J = kappa a (1 - e^2) - kappa d (2 - d/a) = kappa (p - d)(P - d) / a, with p = a(1-e),
# P = a(1+e).  Since kappa (P - d) / a > 0 as soon as P > d, the vanishing of J is the same as
# the limiting periapse sitting exactly at the floor d.
# ---------------------------------------------------------------------------


@theorem
def J_factorisation():
    """J a = kappa (p - d)(P - d), with p = a(1-e), P = a(1+e): the s1-far-gaps identity."""
    kappa, a, d, e = [unknown(n) for n in ("kappa", "a", "d", "e")]
    with given(a > 0):
        J = kappa * a * (1 - e**2) - kappa * d * (2 - d / a)
        return show(J * a == kappa * (a * (1 - e) - d) * (a * (1 + e) - d))


@theorem
def J_zero_gives_pericentre_at_floor():
    """If kappa (p - d)(P - d) = 0 with kappa > 0 and P > d then p = d."""
    kappa, p, d, P = [unknown(n) for n in ("kappa", "p", "d", "P")]
    with given(kappa > 0, d < P), given(kappa * (p - d) * (P - d) == 0):
        return show(p == d)


@theorem
def pericentre_at_floor_gives_J_zero():
    """If p = d then kappa (p - d)(P - d) = 0."""
    kappa, p, d, P = [unknown(n) for n in ("kappa", "p", "d", "P")]
    with given(p == d):
        return show(kappa * (p - d) * (P - d) == 0)


@theorem
def apocentre_stays_above_the_floor():
    """P = a(1+e) with a >= d and e >= 0 gives P >= d, so P - d >= 0; with a > d it is P > d."""
    a, d, e = [unknown(n) for n in ("a", "d", "e")]
    with given(a > d, d > 0, e >= 0):
        P = a * (1 + e)
        return show(d < P)


# ---------------------------------------------------------------------------
# Named sorries: the two analytic steps not shown (see the .md).
# ---------------------------------------------------------------------------


@theorem
def true_outer_arc_tail_join():
    """The true perturbed outer arc has the same clock integrals as the Kepler arc used above:
    R -> infinity with the applicable zero- or positive-speed asymptotic, R R'^2 -> 2K (parabolic)
    or R' -> v_inf > 0 (hyperbolic), and int_t^infinity R^-3 dt finite and -> 0, uniformly in the
    launch speed and the outer energy.  (r2-g1 section 7: a bootstrap, not carried out.)"""
    return sorry(
        "true perturbed outer arc has the Kepler clock integrals and asymptotic (r2-g1 section 7)"
    )


@theorem
def final_leg_exists_with_the_P_asymptotic():
    """A rational start of kind P has a last outward leg with R -> infinity and R' -> 0, and the
    outer constant h bounded, so that (P-arc) of the .md holds.  This is P1's job, not S1's; S1
    consumes it as an input."""
    return sorry("existence of the final leg with the P1 asymptotic (node P1, not S1)")


# ---------------------------------------------------------------------------
# Assembly: TAIL and the hand-over, resting on the two named sorries above.
# ---------------------------------------------------------------------------


@theorem
def final_leg_TAIL_and_handover():
    """Given the true-arc asymptotic (sorry), both tail integrals are at most C_T u, u = S^(-3/2),
    so Loss <= C_L u; and if j_l > Loss then the whole final leg clears the floor by
    (j_l - Loss)/(2 kappa) > 0.  When j_l <= Loss (the J_infinity = 0 case) S1 claims nothing."""
    return (
        true_outer_arc_tail_join()
        and final_leg_exists_with_the_P_asymptotic()
        and loss_scales_by_the_tail_unit()
        and strict_margin_from_positive_surplus()
        and clearance_is_strictly_above_d()
        and no_strict_margin_when_surplus_nonpositive()
    )


# ---------------------------------------------------------------------------
# Prints:
#
#     final-leg TAIL and the P2/P3 interface checked
# ---------------------------------------------------------------------------
@main
def show_it():
    print("final-leg TAIL and the P2/P3 interface checked")
