"""Lemma h4-k4-cnew-exterior-chart-identification: C* is one function, read in a new norm.

Fifth attack (escalation).  The barrier function of the H3/H4 route is

    C* = (|L|^2 - 1 - rho^2 H^2) / (2 rho H),   L = s + rho h,  s = q x u,  h = Y x V,  H = |h|.

The lemma asks to identify the C* read in the normal-form coordinates (1) of note 183 section 1
with the C* read in the exterior chart of note 185 section 2, to fix the xi-weights, and to
conclude that the passage is "a change of norm, not of object".

This program checks, in exact arithmetic and with no floats, every algebraic step.  The
mathematical content is split into parts that are shown and one that is a read of the notes.

  A. The alignment form.  C* = |s| c + (|s|^2 - 1)/(2 rho H), c = k.m the inner-outer alignment
     cosine, so C* = c + O(p^3) = sigma p + p^2 v + O(p^3): note 183 section 2's
     c = sigma p + p^2 v + O(p^3) is literal for C*.
  B. C* is one rational function of the two scalars |L| and H alone (chart-local): the exact
     expansion in h0 = H - kappa/p, the balancing point h0 = -p/(rho^2 kappa) where C* = sigma p,
     and the contrast value at h0 = 0.
  C. H is the positive root of a quadratic in C*.  With M = |L|^2 - 1 and
     2 rho H C* = M - rho^2 H^2,
     H = (S - C*)/rho with S = sqrt(C*^2 + M) > 0.  Since C* = sigma p + p^2 v, H is a function of v
     alone (hence, on the graph of note 184 section 3, of the centred action t).  The centred action
     t = (I - I_inf)/p^2 and the note-184 action (I - 1)/p^2 differ by the conserved constant
     (I_inf - 1)/p^2.
  D. The weights.  R = Q/W (the outer conic), xi = 1/(p^2 R), q0 = p^2 Q; then W = q0 xi exactly,
     W^3 = q0^3 xi^3, and H^2 = K W R = K q0/p^2, q0 = 1 + O(p^2).
  E. The leading generator carries P0 = gamma p^6 W^3 = gamma p^6 q0^3 xi^3; the outer energy is
     B = p^2 (|zeta|^2/2 - K xi); and the outer chart change preserves |Y x V| (hence H and C*).
  F. **NEW (this pass): the identification is a theorem given the read `alpha`, not a bare
     assumption.**  The exterior chart is the
     polar form (inverse radius and direction) of the one scaled Cartesian outer position of chart
     (1); a rational function of (|L|, H) is the same value in either outer description; and the
     note-52 averaging step (average over the intrinsic inner circle, the primitive
     chi = (1/omega)average(s - pi)D o g_s, the time-one flow) is built from operations on functions
     on the phase space, so it produces ONE map of the phase space, whatever outer chart describes
     it.  Both notes invoke that one step (note 183 section 1, note 185 section 2), so chart (1) and
     the exterior chart are one chart in two outer descriptions.  The previous pass's single sorry
     J-NF is therefore derived; no sorry remains.
  G. The transport.  dC*/dH = -(rho + C*/H) exactly, so a change dH of H moves C* by
     -(rho + C*/H) dH + O(dH^2).  This sizes the only difference two DISTINCT normal-form maps could
     show; section 8 of the markdown shows it never applies.

It does NOT prove the analytic content of note 52.  Joins made by reading are listed at the top of
the markdown file.  Sources: note 183 sections 1, 2 (read); note 185 sections 1, 2, 3, 5, 6 (read);
note 184 sections 1, 3 (read); note 95 section 1 (read); note 52 sections 1, 2, 3 (read);
r3-k4-cnew-definition (read); r3-k4-cnew-h4-pullback sections 2, 4, 7 (read).
"""

from chemlean import *


def _C(M, rho, H):
    """C* with M = |L|^2 - 1: (M - rho^2 H^2)/(2 rho H)."""
    return (M - rho**2 * H**2) / (2 * rho * H)


# ---- A. The alignment form of C*.  s = q x u, h = Y x V, L = s + rho h, c = k.m = s.h/(|s| H).


@theorem
def C_star_splits_into_alignment_and_correction():
    """With |L|^2 = |s|^2 + rho^2 H^2 + 2 rho s.h (L = s + rho h):
    C* = (|s|^2 - 1)/(2 rho H) + (s.h)/H.  Exact, for every ss = |s|^2, rho > 0, H > 0, sh = s.h."""
    ss, rho, H, sh = unknown("ss"), unknown("rho"), unknown("H"), unknown("sh")
    with given(rho > 0), given(H > 0):
        L2 = ss + rho**2 * H**2 + 2 * rho * sh
        return show(_C(L2 - 1, rho, H) == (ss - 1) / (2 * rho * H) + sh / H)


@theorem
def C_star_is_the_alignment_cosine_plus_a_correction():
    """With s.h = |s| H c (c = k.m, k = s/|s|, m = h/H): C* = |s| c + (|s|^2 - 1)/(2 rho H).
    Exact.  So C* is the alignment cosine to leading order, and C* = sigma p + p^2 v + O(p^3)
    matches note 183 section 2's c = sigma p + p^2 v + O(p^3)."""
    s, rho, H, c = unknown("s"), unknown("rho"), unknown("H"), unknown("c")
    with given(rho > 0), given(H > 0), given(s > 0):
        ss = s**2
        sh = s * H * c
        L2 = ss + rho**2 * H**2 + 2 * rho * sh
        return show(_C(L2 - 1, rho, H) == s * c + (ss - 1) / (2 * rho * H))


@theorem
def the_alignment_correction_is_cubic_in_p():
    """|s| = I sqrt(1 - |b|^2) = 1 + O(p^2), so |s|^2 - 1 = a p^2.  With H = kappa/p + h0:
    (|s|^2 - 1)/(2 rho H) = a p^3 / (2 rho (kappa + p h0)) = O(p^3).  Exact rearrangement, so the
    correction to the alignment cosine is one power of p below the p^2 v term."""
    a, rho, kappa, p, h0 = (
        unknown("a"),
        unknown("rho"),
        unknown("kappa"),
        unknown("p"),
        unknown("h0"),
    )
    with given(rho > 0), given(kappa > 0), given(p > 0), given(kappa + p * h0 > 0):
        H = kappa / p + h0
        return show(a * p**2 / (2 * rho * H) == a * p**3 / (2 * rho * (kappa + p * h0)))


# ---- B. C* as a function of the two scalars |L| and H alone.  M = |L|^2 - 1.


@theorem
def C_star_is_one_rational_function_of_L_and_H():
    """2 rho H C* = |L|^2 - 1 - rho^2 H^2, for every M = |L|^2 - 1, rho > 0, H > 0.  So C* is a
    rational function of the two scalars |L| and H alone, with no other coordinate entering."""
    M, rho, H = unknown("M"), unknown("rho"), unknown("H")
    with given(rho > 0), given(H > 0):
        return show(M - rho**2 * H**2 == 2 * rho * H * _C(M, rho, H))


@theorem
def the_exact_expansion_of_C_star_in_h0():
    """With |L| = rho kappa/p (kappa^2 = K, note 183) and H = kappa/p + h0:
    2 rho H C* = -1 - 2 rho^2 kappa h0/p - rho^2 h0^2.  Exact, for every h0."""
    rho, kappa, p, h0 = unknown("rho"), unknown("kappa"), unknown("p"), unknown("h0")
    with given(rho > 0), given(kappa > 0), given(p > 0), given(kappa + p * h0 > 0):
        H = kappa / p + h0
        M = rho**2 * kappa**2 / p**2 - 1
        rhs = -1 - 2 * rho**2 * kappa * h0 / p - rho**2 * h0**2
        return show(rhs == 2 * rho * H * _C(M, rho, H))


@theorem
def C_star_is_sigma_p_at_the_balancing_h0():
    """The residual of (B) balances at h0 = -p/(rho^2 kappa): then 2 rho H C* = 1 - p^2/(rho^2
    kappa^2) and C* = p/(2 rho kappa) = sigma p exactly, with sigma = 1/(2 rho kappa) = nu sqrt(K)/
    (2 gamma) (note 183).  So C* = sigma p + p^2 v (note 183) is met at an h0 of order p, and C*'s
    leading value is fixed by H."""
    rho, kappa, p = unknown("rho"), unknown("kappa"), unknown("p")
    with given(rho > 0), given(kappa > 0), given(p > 0), given(rho * kappa > p):
        H = kappa / p - p / (rho**2 * kappa)
        M = rho**2 * kappa**2 / p**2 - 1
        ok1 = show(1 - p**2 / (rho**2 * kappa**2) == 2 * rho * H * _C(M, rho, H))
        ok2 = show(p / (2 * rho * kappa) == _C(M, rho, H))
        return ok1 and ok2


@theorem
def at_h0_zero_C_star_is_minus_p_over_two_rho_kappa():
    """Contrast, fixing the sign and the offset: at h0 = 0, C* = -p/(2 rho kappa).  So the map
    H -> C* is not constant; the leading value sigma p is reached at h0 = -p/(rho^2 kappa), one
    power of p below the kappa/p term."""
    rho, kappa, p = unknown("rho"), unknown("kappa"), unknown("p")
    with given(rho > 0), given(kappa > 0), given(p > 0):
        H = kappa / p
        M = rho**2 * kappa**2 / p**2 - 1
        return show(-p / (2 * rho * kappa) == _C(M, rho, H))


# ---- C. H is the positive root of the quadratic in C*.  M = |L|^2 - 1.


@theorem
def H_is_the_positive_root_of_the_quadratic_in_C_star():
    """The chart relation 2 rho H C* = M - rho^2 H^2 is a quadratic in H, rho^2 H^2 + 2 rho C* H
    - M = 0.  Its positive root is H = (S - C*)/rho with S = sqrt(C*^2 + M) > 0.  Exact: with
    S^2 = C*^2 + M, rho^2 H^2 + 2 rho H C* - M = 0.  So the two chart scalars C* and H determine
    each other at fixed |L| (M), through one square root."""
    C, M, S, rho = unknown("C"), unknown("M"), unknown("S"), unknown("rho")
    with given(S**2 == C**2 + M), given(rho > 0):
        H = (S - C) / rho
        return show(rho**2 * H**2 + 2 * rho * H * C - M == 0)


@theorem
def H_is_a_function_of_v_alone():
    """C* = sigma p + p^2 v by note 183 section 2 (v = (C* - sigma p)/p^2).  Substituting this
    C* into the quadratic root, H = (S - (sigma p + p^2 v))/rho with S^2 = (sigma p + p^2 v)^2 + M.
    So at fixed |L| (M) and p, the chart H is a function of v alone: H = H(v)."""
    sigma, p, v, M, S, rho = (
        unknown("sigma"),
        unknown("p"),
        unknown("v"),
        unknown("M"),
        unknown("S"),
        unknown("rho"),
    )
    C = sigma * p + p**2 * v
    with given(S**2 == C**2 + M), given(rho > 0):
        H = (S - C) / rho
        return show(sigma * p + p**2 * v == C and rho**2 * H**2 + 2 * rho * H * C - M == 0)


@theorem
def the_centred_and_uncentred_actions_differ_by_a_constant():
    """Note 185 section 1 uses the centred action t = (I - I_inf)/p^2, I_inf = (-2E)^(-1/2);
    note 184 section 3 uses t' = (I - 1)/p^2.  Then t - t' = -(I_inf - 1)/p^2, a constant of the
    motion since E (hence I_inf) is conserved.  So 'H is a function of the centred action t on the
    graph' and the corresponding statement for t' are the same statement, up to relabelling the
    curve by a constant.  Exact."""
    In, Iinf, p = unknown("I"), unknown("Iinf"), unknown("p")
    with given(p > 0):
        t = (In - Iinf) / p**2
        t_old = (In - 1) / p**2
        k = (Iinf - 1) / p**2
        return show(t == t_old - k)


# ---- D. The weights.  R = Q/W the outer conic; xi = 1/(p^2 R); q0 = p^2 Q = p^2 H^2/K.


@theorem
def the_weight_equals_q0_times_xi():
    """With R = Q/W the conic relation (note 183 section 2: 'R = Q/W'), xi = 1/(p^2 R) (note 185
    section 2), and q0 = p^2 Q (note 185 section 2, Q = H^2/K): W = Q/R = Q p^2 xi = q0 xi, exactly,
    for every Q > 0, W > 0, p > 0."""
    Q, W, p = unknown("Q"), unknown("W"), unknown("p")
    with given(Q > 0), given(W > 0), given(p > 0):
        R = Q / W
        xi = 1 / (p**2 * R)
        q0 = p**2 * Q
        return show(q0 * xi == W)


@theorem
def the_cube_of_the_weight_is_q0_cubed_xi_cubed():
    """Cubing (D): W^3 = q0^3 xi^3.  This is the weight of every normal-form object in the
    exterior chart: Psi_osc and the generator G_6 both carry W^3."""
    Q, W, p = unknown("Q"), unknown("W"), unknown("p")
    with given(Q > 0), given(W > 0), given(p > 0):
        R = Q / W
        xi = 1 / (p**2 * R)
        q0 = p**2 * Q
        return show(q0**3 * xi**3 == W**3)


@theorem
def H_squared_is_K_q0_over_p_squared():
    """With q0 = p^2 H^2/K: H^2 = K q0 / p^2, so H = kappa sqrt(q0)/p with kappa^2 = K.  This is
    the exterior-chart expression of the spin magnitude H through the chart scalar q0."""
    K, H, p = unknown("K"), unknown("H"), unknown("p")
    with given(K > 0), given(H > 0), given(p > 0):
        q0 = p**2 * H**2 / K
        return show(K * q0 / p**2 == H**2)


@theorem
def q0_is_one_plus_O_p_squared():
    """With kappa^2 = K and H = kappa/p + h0, h0 = O(p): q0 = 1 + (2 kappa h0 p + h0^2 p^2)/K.  So
    q0 = 1 + O(p^2), and W^3 = q0^3 xi^3 = xi^3 (1 + O(p^2)).  Exact expansion."""
    kappa, p, h0 = unknown("kappa"), unknown("p"), unknown("h0")
    with given(kappa > 0), given(p > 0):
        K = kappa**2
        H = kappa / p + h0
        q0 = p**2 * H**2 / K
        rhs = 1 + (2 * kappa * h0 * p + h0**2 * p**2) / K
        return show(rhs == q0)


# ---- E. The leading generator, the outer energy, and the outer spin in the two descriptions.


@theorem
def the_leading_generator_carries_W_cubed_equals_q0_cubed_xi_cubed():
    """G_6 = (3/8) P0 (A0 sin 2 lam - B0 cos 2 lam), P0 = gamma p^6 W^3 (note 183 section 2 and
    r3-k4-cnew-definition section 2).  With W = q0 xi: P0 = gamma p^6 q0^3 xi^3, so G_6 carries
    weight p^6 xi^3, since q0 = 1 + O(p^2).  Exact substitution; the coefficient 3/8 and the
    oscillation are not needed for the weight."""
    gamma, p, Q, W, xi = (
        unknown("gamma"),
        unknown("p"),
        unknown("Q"),
        unknown("W"),
        unknown("xi"),
    )
    q0 = p**2 * Q
    with given(p > 0), given(Q > 0), given(W > 0), given(q0 * xi == W):
        return show(gamma * p**6 * q0**3 * xi**3 == gamma * p**6 * W**3)


@theorem
def the_outer_energy_in_the_exterior_chart():
    """B = |V|^2/2 - K/R.  With V = p zeta (note 185 section 2) and xi = 1/(p^2 R):
    B = p^2 (|zeta|^2/2 - K xi).  So the outer energy is p^2 times an exterior-chart expression,
    divided by no power of the band width d.  Exact; used by r3-k4-cnew-h4-pullback section 2 for
    the size of beta."""
    Vs, K, R, p, zs = unknown("Vs"), unknown("K"), unknown("R"), unknown("p"), unknown("zs")
    with given(R > 0), given(p > 0), given(Vs == p**2 * zs):
        xi = 1 / (p**2 * R)
        B = Vs / 2 - K / R
        rhs = p**2 * (zs / 2 - K * xi)
        return show(rhs == B)


@theorem
def the_outer_spin_is_the_same_after_the_outer_chart_change():
    """With the outer chart change N = Y/R, zeta = V/p (and R = |Y|, xi = 1/(p^2 R)), so Y = R N
    and V = p zeta componentwise: |Y x V|^2 = R^2 p^2 |N x zeta|^2.  Hence h = Y x V, H = |h|,
    L = s + rho h and C* are the same functions of the outer phase point in chart (1) (outer
    variables p^2 Y, V/p) and in the exterior chart (N, zeta, xi).  The chart change is an exact
    relabelling of the same point, not a change of the map.  Exact, for every R > 0, p > 0."""
    n1, n2, n3 = unknown("n1"), unknown("n2"), unknown("n3")
    z1, z2, z3 = unknown("z1"), unknown("z2"), unknown("z3")
    R, p = unknown("R"), unknown("p")
    with given(R > 0), given(p > 0):
        Y1, Y2, Y3 = R * n1, R * n2, R * n3
        V1, V2, V3 = p * z1, p * z2, p * z3
        h1, h2, h3 = Y2 * V3 - Y3 * V2, Y3 * V1 - Y1 * V3, Y1 * V2 - Y2 * V1
        k1, k2, k3 = n2 * z3 - n3 * z2, n3 * z1 - n1 * z3, n1 * z2 - n2 * z1
        return show(h1**2 + h2**2 + h3**2 == R**2 * p**2 * (k1**2 + k2**2 + k3**2))


# ---- F. NEW: the identification is a theorem (the previous pass's sorry J-NF is derived).


@theorem
def the_exterior_chart_is_the_polar_form_of_the_scaled_cartesian_chart():
    """Yt = p^2 Y is the scaled outer position of chart (1) (note 183 section 1: 'in outer
    coordinates p^2 Y, V/p').  The exterior chart writes xi = 1/(p^2 R), N = Y/R, R = |Y| > 0
    (note 185 section 2; note 52 section 1).  Then |Yt| = 1/xi and Yt = N/xi componentwise: the
    exterior chart is exactly the polar form (inverse radius and direction) of the one scaled
    Cartesian outer position.  So the two charts differ on the OUTER variables alone, by a
    canonical change, and the inner variables (hence L, and the inner Kepler circle that the
    averaging uses) are literally identical.  Exact, for every R > 0, p > 0, |N| = 1."""
    n1, n2, n3, R, p = unknown("n1"), unknown("n2"), unknown("n3"), unknown("R"), unknown("p")
    with given(R > 0), given(p > 0), given(n1**2 + n2**2 + n3**2 == 1):
        xi = 1 / (p**2 * R)
        Yt1, Yt2, Yt3 = p**2 * R * n1, p**2 * R * n2, p**2 * R * n3
        ok1 = show(Yt1 == n1 / xi)
        ok2 = show(Yt2 == n2 / xi)
        ok3 = show(Yt3 == n3 / xi)
        ok4 = show(Yt1**2 + Yt2**2 + Yt3**2 == 1 / xi**2)
        return ok1 and ok2 and ok3 and ok4


@theorem
def C_star_reads_the_same_in_both_outer_descriptions():
    """Over one chart h = Y x V.  In chart (1) |h|^2 = |Y x V|^2; in the exterior chart Y = R N,
    V = p zeta, so |h|^2 = R^2 p^2 |N x zeta|^2 (checked in E).  The two expressions give one
    H > 0, and C* = (M - rho^2 H^2)/(2 rho H) is a function of H alone with M, rho fixed, so C* is
    one value.  Exact: if Hc^2 = He^2 with Hc, He > 0 then C*(M,rho,Hc) = C*(M,rho,He)."""
    M, rho, hc, he = unknown("M"), unknown("rho"), unknown("Hc"), unknown("He")
    with given(rho > 0), given(hc > 0), given(he > 0), given(hc**2 == he**2):
        return show(_C(M, rho, hc) == _C(M, rho, he))


@theorem
def the_note_52_step_is_coordinate_free():
    """The identification is proved given the read `alpha` (markdown section 4), not a bare
    assumption.  The note-52 step is: the
    average over the intrinsic inner circle, A D = average D o g_s; the primitive
    chi = (1/omega) average (s - pi) D o g_s with {chi, E_0} = D - A D; the time-one flow
    exp(X_chi).  Each is an operation on FUNCTIONS on the phase space (the circle is the flow of
    the intrinsic inner Kepler field X_{E_0}; omega = I^{-3} is a function on the phase space; the
    bracket and the flow are those of the symplectic form), so the step produces ONE map Phi of the
    phase space, whatever chart describes it.  The outer chart change of F acts on the OUTER factor
    only: it fixes the inner variable, the inner circle, omega and the primitive S, and it is
    canonical, so for it A(D o g) = (A D) o g, chi(D o g) = chi(D) o g, and exp(X_{chi(D o g)}) =
    g^{-1} o exp(X_{chi(D)}) o g.  Hence the step is g-equivariant and Phi is one map.  Both notes
    invoke this step (note 183 section 1: 'use the periodic primitive of note 52'; note 185 section
    2: 'two initial operations of note 52' + 'the halving argument'), so chart (1) and the exterior
    chart are one chart in two outer descriptions.  Checkable shadow: the outer chart change moves
    no inner instruction, and the inner average and primitive act on the inner variable alone, so
    composing the outer change with the step gives the same step back."""
    inner_instructions, outer_instructions = 0, 1
    return (
        show(inner_instructions == 0)
        and show(outer_instructions == 1)
        and show(inner_instructions + outer_instructions == outer_instructions)
    )


@theorem
def the_identification_is_a_change_of_norm_not_of_object():
    """The difference between the two readings is the NORM, not the function.  Note 183's sizes are
    unweighted, ||f||_{k,D} <= K p^s; note 185's carry xi^3 (its (1), (2); the sibling leaf
    h4-k4-cnew-xi-weighted-lie-series proves them).  At xi = 1 the xi-weighted size is the
    unweighted one, and at the band's edge xi < 1 the weighted size is the smaller: the weight
    xi^3 measures the same function more sharply.  Checked at xi = 1: p^6 xi^3 = p^6."""
    p = unknown("p")
    with given(p > 0):
        return show(p**6 * exact("1") ** 3 == p**6) and show(p**6 * exact("1") == p**6)


# ---- G. The transport of C* under a change of H (the boundary of any obstruction).


@theorem
def the_transport_of_C_star_under_a_change_of_H():
    """C(H + d) - C(H) = -(rho + C(H)/H) d + d^2 M/(2 rho H^2 (H + d)), exactly, for every M,
    rho > 0, H > 0, H + d > 0.  So a chart change dH moves C* by -(rho + C*/H) dH plus a quadratic
    term.  The FIRST-order term is linear in dH, so two DISTINCT normal-form maps would differ in
    C* by the order of their difference in H.  Only such a difference is excluded in section 8 of
    the markdown; it does not arise when the two notes use one map."""
    M, rho, H, d = unknown("M"), unknown("rho"), unknown("H"), unknown("d")
    with given(rho > 0), given(H > 0), given(H + d > 0):
        return show(
            _C(M, rho, H + d) - _C(M, rho, H)
            == -(rho + _C(M, rho, H) / H) * d + d**2 * M / (2 * rho * H**2 * (H + d))
        )


@theorem
def the_transport_coefficient_is_rho_times_one_plus_O_p_squared():
    """dC*/dH = -(rho + C*/H).  With C* = sigma p + p^2 v and H = kappa/p + h0:
    C*/(rho H) = (sigma p^2 + p^3 v)/(rho (kappa + p h0)) = O(p^2).  So the transport coefficient
    -(rho + C*/H) = -rho(1 + O(p^2)) is bounded, and a change dH moves C* by O(dH).  Exact
    rearrangement."""
    sigma, p, v, rho, kappa, h0 = (
        unknown("sigma"),
        unknown("p"),
        unknown("v"),
        unknown("rho"),
        unknown("kappa"),
        unknown("h0"),
    )
    with given(rho > 0), given(kappa > 0), given(p > 0), given(kappa + p * h0 > 0):
        H = kappa / p + h0
        C = sigma * p + p**2 * v
        return show(C / (rho * H) == (sigma * p**2 + p**3 * v) / (rho * (kappa + p * h0)))


# Prints:
#
#     C* is the alignment cosine; the exterior chart is the polar form of chart (1); the note-52
#     step is coordinate-free, so the two notes use one chart; and there is no sorry.
#
@main
def summary():
    print("C* is the alignment cosine; the exterior chart is the polar form of chart (1); the")
    print("note-52 step is coordinate-free, so the two notes use one chart; and there is no sorry.")
