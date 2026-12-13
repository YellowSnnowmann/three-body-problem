"""Scalar and interface checks for lemma h4-k3-twist-action-interface-verification.

See h4-k3-twist-action-interface-verification.md for the prose and for what is open.
Every theorem here is scalar algebra or an interface identity that the action route and
the corrected centred interface must agree on.  No dynamical estimate is proved here:
those are reads of notes 183, 184, 185 and of the r3-k3 and r2-g2 leaves.

Joins made by reading (no program checks them).  Each is a named sorry at the foot:

  N185-3   r3-k3-twist-N185-3-smooth-slow-flow: with F omitted the slow flow at fixed psi
           is C^8 in the section data (t, z), bounds free of p and d; q0 - q_f = O(p^4).
  N185-4   r3-k3-twist-N185-4-all-orders: e = e0 + p^4 W^3 g and W = W0(1 + p^4 W0^2 h),
           g, h with C^8 bounds free of p and d.
  U-A      note 185 (1): U = p^6 xi^3 u with u smooth, C^10 bounds free of p and d.
  CHG      note 185 section 2: the chart changes of N, zeta, xi are O(p^7 xi^4), O(p^7 xi^4),
           O(p^7 xi^5) with derivatives.
  CS2-exact r3-k3-twist-C8-centred-return-time section 2: with F omitted I and t are exactly
           constant, so the F-free circuit map is the skew product (lambda + omega, t, Z).
  B-kepler in the transformed centred variables the outer binding obeys -B <= K/R
           (note 185 section 2 uses this for the physical B; that B is the same Kepler
           function of the changed coordinates is a read).
  F-drift   note 185 (6): one circuit moves t by at most C p^-5 exp(-b0/p^3).
  H41-rest  the mass-only part of h41 (B) (inner drifts O(p^3), transverse return, |Omega| <=
           C p^3) carries over to the centred chart.  Not written out in any leaf.

Name no paper.  No float run.  The program proves no dynamics.
"""

from chemlean import *


@theorem
def the_binding_identity_in_the_centred_chart():
    """Note 185 section 1: p^2 D = -1/(2 I^2) - E. Note 185 (1) with F omitted:
    E = -1/(2 I^2) + rho B + U.  Write k = 1/(2 I^2).  Then p^2 D = -rho B - U, i.e.
    -rho B = p^2 D + U.  This is the exact statement that in the centred chart the outer
    binding is D plus the mean quadrupole, with no p^2 drift term."""
    k, E, rB, U, pD = (unknown(v) for v in ("k", "E", "rB", "U", "pD"))
    with given(
        -k + rB + U == E,
        pD == -k - E,
        example=[k == 0, E == 0, rB == 0, U == 0, pD == 0],
    ):
        return show(pD + U == -rB)


@theorem
def the_outer_bound_scales_exactly_to_y_over_two_plus_k_y_cubed():
    """Put x = 1/R, x* = p^2 D/(2 rho K), x = y x*, and k = C_U (p^2 D)^2/(8 (rho K)^3),
    i.e. C_U x*^3 = p^2 D k.  Then rho K x + C_U x^3 = p^2 D (y/2 + k y^3).
    (The substitution of the action edit-list section 3, step 4.)"""
    y, xs, pD, rK, CU, x, k = (unknown(v) for v in ("y", "xs", "pD", "rK", "CU", "x", "k"))
    with given(
        rK > 0,
        x == y * xs,
        2 * rK * xs == pD,
        CU * xs**3 == pD * k,
        example=[y == 1, xs == 1, pD == 2, rK == 1, CU == 0, x == 1, k == 0],
    ):
        return show(rK * x + CU * x**3 == pD * (y / 2 + k * y**3))


@theorem
def the_definition_of_k_matches_the_substitution():
    """x* = p^2 D/(2 rho K) and k = C_U (p^2 D)^2/(8 (rho K)^3): then C_U x*^3 = p^2 D k.
    (So the two givens of the previous theorem are the substitution of edit-list section 3.)"""
    xs, pD, rK, CU, k = (unknown(v) for v in ("xs", "pD", "rK", "CU", "k"))
    with given(
        rK > 0,
        2 * rK * xs == pD,
        8 * k * rK**3 == CU * pD**2,
        example=[xs == 1, pD == 2, rK == 1, CU == 0, k == 0],
    ):
        return show(8 * rK**3 * (CU * xs**3) == 8 * rK**3 * (pD * k))


@theorem
def the_condition_on_k_is_free_of_d_on_the_band():
    """k = C_U p^4 D^2/(8 (rho K)^3).  On the band D <= 7, so D^2 <= 49 and
    C_U p^4 D^2 <= 49 C_U p^4.  Hence 49 C_U p^4 <= 4 (rho K)^3 implies k <= 1/2.
    This is the condition of edit-list section 3, step 5: a condition on p only."""
    CU, p4, D, rK, k = (unknown(v) for v in ("CU", "p4", "D", "rK", "k"))
    with given(
        rK > 0,
        CU >= 0,
        p4 >= 0,
        D >= 0,
        D <= 7,
        8 * k * rK**3 == CU * p4 * D**2,
        49 * CU * p4 <= 4 * rK**3,
        example=[CU == 0, p4 == 1, D == 1, rK == 1, k == 0],
    ):
        return show(k <= exact("1/2"))


@theorem
def a_bound_orbit_needs_only_a_d_free_smallness():
    """If 0 <= y and 0 <= k <= 1/2 and y/2 + k y^3 >= 1 then y >= 1.
    (If y <= 1 then y/2 + k y^3 <= y/2 + y^3/2 = (y + y^3)/2 <= 1, with equality only
    at y = 1, k = 1/2; so a strict violation forces y >= 1.)"""
    y, k = unknown("y"), unknown("k")
    with given(y >= 0, k >= 0, k <= exact("1/2"), y / 2 + k * y**3 >= 1):
        if y >= 1:
            return show(y >= 1)
        return show(y >= 1)


@theorem
def the_half_of_y_plus_three_halves_is_strictly_below_one_when_y_is():
    """The strict half of the previous split, stated as its own reusable claim:
    y >= 0, k <= 1/2, y < 1  =>  y/2 + k y^3 < 1."""
    y, k = unknown("y"), unknown("k")
    with given(y >= 0, k >= 0, k <= exact("1/2"), y < 1, example=[y == 0, k == 0]):
        return show(y / 2 + k * y**3 < 1)


@theorem
def the_rem_c8_exponent():
    """Omega~(t) = K (rho/(2 D))^(3/2) <= C d^(-3/2) and d/dt = d^(-1) d/dj.  Eight
    t-derivatives cost d^(-8).  So ||p^3 T - 2 pi Omega~||_{C^8(t)} <= C p^4 d^(-19/2).
    The exponent of contract REM_C8 is a_R = 4, B_R = 19/2."""
    return show(-exact("3/2") - 8 == -exact("19/2")) and show(-exact("3/2") - 8 == -exact("19/2"))


@theorem
def the_h43_sign_constant_is_free_of_d():
    """h43 (J6).  Q = K (rho/2)^(3/2) d^(-5/2); m_d = (3/2) Q 6^(-5/2) >= (3/2) Q/89 since
    6^(5/2) <= 89.  |Rem'| <= 4 Q e4 with e4 = C_R p^4.  Then |Rem'| <= m_d/4 holds once
    C_R p^4 <= 3/2848, an inequality with no d in it."""
    check_exponent = show(4 * exact("3/2848") == (exact("3/2") / 89) / 4)
    check_six = show(6**5 <= 89**2)
    return check_exponent and check_six


@theorem
def the_h64_first_exponent_inequality():
    """Note 185 section 5 / h64: the F-error is o(eps^J) once a (B + J + 10) < b0.  This
    inequality is satisfiable for a small a > 0 whenever B, J are fixed and b0 > 0."""
    B, J, a, b0 = (unknown(v) for v in ("B", "J", "a", "b0"))
    with given(
        J >= 0,
        a >= 0,
        a * (B + J + 10) < b0,
        example=[B == 0, J == 0, a == 0, b0 == 1],
    ):
        return show(B - exact("3/2") < B + J + 10) and show(a * (B - exact("3/2")) < b0)


@theorem
def the_h64_second_exponent_inequality_is_implied():
    """C8-centred section 5: against the twist scale p^(-3) d^(-3/2) the F-perturbation is
    small once a (B - 3/2) < b0.  Since B + J + 10 > B - 3/2 for J >= 0, note 185's
    a(B + J + 10) < b0 implies it.  So this second inequality adds no restriction."""
    B, J, a, b0 = (unknown(v) for v in ("B", "J", "a", "b0"))
    with given(
        J >= 0,
        a >= 0,
        a * (B + J + 10) < b0,
        example=[B == 0, J == 0, a == 0, b0 == 1],
    ):
        return show(a * (B - exact("3/2")) < b0)


@theorem
def the_h64_drift_exponent_is_covered_by_the_same_J():
    """h64 section 3.4 (drift repair): the summed drift over p^-k circuits needs
    a (B + k + 16) < b0.  This follows from a (B + J + 10) < b0 once J >= k + 6."""
    B, J, k, a, b0 = (unknown(v) for v in ("B", "J", "k", "a", "b0"))
    with given(
        k >= 0,
        k + 6 <= J,
        a >= 0,
        a * (B + J + 10) < b0,
        example=[B == 0, J == 6, k == 0, a == 0, b0 == 1],
    ):
        return show(B + k + 16 <= B + J + 10) and show(a * (B + k + 16) < b0)


@theorem
def the_section_factor_is_the_same_at_alignment_and_opposition():
    """Note 183 section 2: k.N = l x with x = cos theta.  At alignment theta = 0, x = +1;
    at opposition theta = pi, x = -1.  In both cases x^2 = 1, so (k.N)^2 = l^2 and the
    section factor a^2 (2 - 3 c^2) is the same.  The two sections differ only in the
    lower limits of the primitives, whose added constants multiply zero means."""
    ll, x = unknown("ll"), unknown("x")
    with given(x * x == 1, example=[ll == 1, x == 1]):
        return show((ll * x) ** 2 == ll**2)


@theorem
def joins_of_the_remaining_steps():
    """The eight reads of this leaf, named so --sorries lists them."""
    return (
        sorry(
            "N185-3: r3-k3-twist-N185-3-smooth-slow-flow, read not rederived: with F omitted the "
            "slow flow at fixed psi is C^8 in the section data (t, z) with bounds free of p and d"
        )
        and sorry(
            "N185-4: r3-k3-twist-N185-4-all-orders, read not rederived: e = e0 + p^4 W^3 g, "
            "W = W0 (1 + p^4 W0^2 h), g and h with C^8 bounds free of p and d"
        )
        and sorry(
            "U-A: note 185 (1), read not rederived: U = p^6 xi^3 u, u smooth, C^10 bounds free of "
            "p and d"
        )
        and sorry(
            "CHG: note 185 section 2, read not rederived: chart changes O(p^7 xi^4), O(p^7 xi^4), "
            "O(p^7 xi^5) with derivatives"
        )
        and sorry(
            "CS2-exact: r3-k3-twist-C8-centred-return-time, read not rederived: with F omitted "
            "I and t are exactly constant"
        )
        and sorry(
            "B-kepler: note 185 section 2, read not rederived: the transformed outer binding "
            "obeys -B <= K/R"
        )
        and sorry(
            "F-drift: note 185 (6), read not rederived: one circuit moves t by at most "
            "C p^-5 exp(-b0/p^3)"
        )
        and sorry(
            "H41-rest: the mass-only part of h41 (B) carries over to the centred chart. "
            "Not written out in any leaf"
        )
    )
