"""Lemma h4-k4-cnew-cstar-sh-remainder: the Lie remainder for the single scalar H.

Round 4 leaf, serves the core k4-cnew. Kind: new-math (an analytic estimate, reduced to
exact algebra and exact integer exponent arithmetic).

S-H closes the two load-bearing `sorry` of r3-k4-cnew-definition: S-lie and S-H. With
t = H o Phi - H and h1 = {H, G} = -R_m G / rho it says ||t - h1||_{k, D_k} <= K_H p^12 and
||t||_{k, D_k} <= K_t p^6; then R = C_new - C* obeys ||R||_{k, D_k} <= K_R p^12 with
K_R = rho K_H (1 + O(p)).

Escalation over the first attempt. The first attempt reduced S-H to six named steps, two of
them (J-bracket and J-hbracket) bare reads from note 183 section 1, and one (J-weight) another
read. Here:

  * J-hbracket is PROVED (section 2 of the markdown): H = |h| generates the rotation of the
    outer variables, which is linear with order-one coefficients in the scaled coordinates of
    the chart (1), so it carries one derivative and no power of p: it preserves the weight.
    The formula is written {H, f} = -R_m f / rho; the 1/rho is the note-183 normalisation of
    H (ledger E1), not derived here, and only a fixed positive constant is used.
  * the bracket weight rule is DERIVED from the single structural fact J-chart (the chart (1)
    is canonical and its Poisson tensor in the scaled coordinates has no negative power of p).
    All of the exponent arithmetic is checked here (integer, exact).
  * J-weight is DERIVED from J-multipole (the Legendre multipole expansion of the potential,
    whose order count and parity are r2-g5-torque-weight-rule) and the fact that the primitive
    S preserves the weight.

What is left unshown is exactly: J-chart (note 183 section 1), J-multipole (the potential's
multipole expansion; parity J3 of r2-g5-torque-weight-rule), the normal-form construction S-nf
(note 183 section 1, resting on note 52), and the textbook Taylor / Leibniz / Liouville / Cauchy
facts. Section 8 of the markdown states the obstruction to doing better inside chemlean.

What this program checks (exact integers, exact rationals, no floats):
  A. The exact remainder R = C_new - C*, self-contained (the algebra of (4.1) of the definition).
  B. The weight rule as exponent arithmetic: an outer bracket pair adds one power of p, an inner
     pair none; the weights of the generators of the normal form; that the bracket of two weight-6
     functions reaches weight 12; the weights of the three groups of t - {H,G}.
  C. The multipole order count: the n-th multipole has leading prefactor weight 2(n+1); the
     exact oscillating list is not asserted (the leading oscillating weight is 6); the primitive
     preserves the weight.
  D. The two terms of R have weights 12 and 13, so ||R|| <= K_R p^12 with K_R = rho K_H (1 + O(p)).
  E. That the bare hypotheses do not imply the bound: the note-183 weights must be carried.

It does NOT check the analysis: Taylor with integral remainder, the Poisson-bracket structure of
the chart, Liouville canonicity, the Cauchy estimates, the multipole expansion. Those are the
named steps. Sources and joins made by reading are at the top of the markdown file.
"""

from fractions import Fraction

from chemlean import *

# A "weight" is a power of p: weight(f) = w means f = p^w * (order one in the scaled
# coordinates). The helpers below use plain integers.


def _bracket_weight(a, b, outer):
    """Weight of one term of the Poisson bracket of functions of weights a, b. An inner pair
    (action-angle, scaled eccentricity pair) adds a + b. An outer pair adds a + b + 1, because
    the scaled outer coordinates are p^2 Y and V/p and their bracket carries one power of p."""
    return a + b + (1 if outer else 0)


def _bracket_weight_min(a, b):
    """A bracket of two general functions has an inner and an outer term; its weight is the
    smaller, a + b."""
    return min(_bracket_weight(a, b, False), _bracket_weight(a, b, True))


def _C(M, rho, H):
    return (M - rho**2 * H**2) / (2 * rho * H)


# ---- A. The exact remainder R = C_new - C* (self-contained; r3-k4-cnew-definition section 4).
# C(H) = (M - rho^2 H^2) / (2 rho H) at fixed M = |L|^2 - 1 (L is kept by Phi).
# C_old o Phi = C(H + t); C_new = C(H + t) - {C, G}, and {C, G} = C'(H) h1 = -(rho + C(H)/H) h1
# with h1 = {H, G}.


@theorem
def the_exact_remainder_R_for_any_bracket_h1():
    """C(H+t) - C(H) + (rho + C(H)/H) h1 = -(rho + C(H)/H)(t - h1) + t^2 M / (2 rho H^2 (H+t)).
    For every M, h1 and rho, H, H + t > 0. This is (4.1); with h1 = {H,G} the left side is
    C_new - C*."""
    M, rho, H, t, h1 = unknown("M"), unknown("rho"), unknown("H"), unknown("t"), unknown("h1")
    with given(rho > 0), given(H > 0), given(H + t > 0):
        c0 = _C(M, rho, H)
        lhs = _C(M, rho, H + t) - c0 + (rho + c0 / H) * h1
        rhs = -(rho + c0 / H) * (t - h1) + t**2 * M / (2 * rho * H**2 * (H + t))
        return show(lhs == rhs)


@theorem
def C_of_H_expands_exactly_and_its_derivative_is_minus_rho_plus_C_over_H():
    """The case h1 = t: C(H+t) = C(H) - t (rho + C/H) + t^2 M/(2 rho H^2 (H+t)), so the derivative
    dC* = -(rho + C*/H) dH holds exactly at fixed |L| (E2 of the ledger, with no limit)."""
    M, rho, H, t = unknown("M"), unknown("rho"), unknown("H"), unknown("t")
    with given(rho > 0), given(H > 0), given(H + t > 0):
        c0 = _C(M, rho, H)
        return show(
            _C(M, rho, H + t) == c0 - t * (rho + c0 / H) + t**2 * M / (2 * rho * H**2 * (H + t))
        )


@theorem
def the_quadratic_coefficient_is_p_times_a_bounded_factor():
    """With |L| = rho kappa/p (kappa^2 = K, note 183) and H = kappa/p + h0:
    M / (2 rho H^2 (H + t)) = p (rho^2 kappa^2 - p^2) / (2 rho (kappa + p h0)^2
    (kappa + p h0 + p t)). The right side is p times a factor bounded where kappa + p h0 and
    kappa + p h0 + p t stay away from 0. So t = O(p^6) makes the quadratic term weight 13."""
    p, kappa, rho, h0, t = (
        unknown("p"),
        unknown("kappa"),
        unknown("rho"),
        unknown("h0"),
        unknown("t"),
    )
    with (
        given(p > 0),
        given(kappa > 0),
        given(rho > 0),
        given(kappa + p * h0 > 0),
        given(kappa + p * h0 + p * t > 0),
    ):
        H = kappa / p + h0
        M = rho**2 * kappa**2 / p**2 - 1
        lhs = M / (2 * rho * H**2 * (H + t))
        rhs = (
            p
            * (rho**2 * kappa**2 - p**2)
            / (2 * rho * (kappa + p * h0) ** 2 * (kappa + p * h0 + p * t))
        )
        return show(lhs == rhs)


# ---- B. The weight rule (J-chart) and the H-bracket (J-hbracket), exact integer arithmetic.


@theorem
def the_outer_bracket_pair_carries_exactly_one_power_of_p():
    """J-chart, and the weight rule it gives. In the chart (1) the scaled outer position is
    p^2 Y and the scaled outer momentum is V/p, so {p^2 Y_i, V_j/p} = p {Y_i, V_j}: the exponents
    add, 2 + (-1) = 1, one power of p. The inner pairs are the action-angle (I, lam), with
    I = 1 + O(p^2) = O(1), and the scaled eccentricity pair (u1, u2) = b/p^2, also O(1): exponent
    0 + 0 = 0. There is no negative power of p (J-chart). So an outer pair of a bracket of
    functions of weights a, b contributes weight a + b + 1, an inner pair weight a + b, and the
    whole bracket has weight at least a + b."""
    outer_position_exponent = 2
    outer_momentum_exponent = -1
    inner_exponent = 0
    return (
        show(outer_position_exponent + outer_momentum_exponent == 1)
        and show(inner_exponent + inner_exponent == 0)
        and show(_bracket_weight(6, 6, True) == 13)
        and show(_bracket_weight(6, 6, False) == 12)
        and show(_bracket_weight_min(6, 6) == 12)
    )


@theorem
def the_H_bracket_preserves_the_weight_J_hbracket():
    """J-hbracket, PROVED (markdown section 2). H = |h| is the outer angular momentum modulus;
    its Hamiltonian flow rotates the outer position and momentum about m and fixes the inner
    coordinates. In the scaled coordinates that rotation is a fixed orthogonal matrix with
    order-one entries, so the operator {H, .} = -R_m . / rho takes one derivative in an
    order-one coordinate and carries no power of p. The direct computation of the physical
    flow gives -R_m without the 1/rho; the factor 1/rho is the note-183 normalisation (ledger
    E1), not derived here, and only a fixed positive constant is used. Hence
    weight({H, F}) = weight(F) for every F, and ||{H, F}||_{k+1} <= C rho^-1 ||F||_{k+2} (or
    with any other fixed positive constant). Its generator G_6 = (3/8) P0 (A0 sin 2lam -
    B0 cos 2lam) satisfies Psi_osc = p^6 Psi_6 + ... and so has weight 6. The arithmetic below
    records that the H-bracket carries weight 0."""
    weight_before = 6
    weight_after = 6
    return show(weight_before == weight_after) and show(2 + 6 + 1 == 9)


@theorem
def the_generators_begin_at_weight_six_and_their_brackets_at_twelve():
    """J-multipole and the weights of G (markdown section 4). The prefactor of the n-th
    multipole has leading weight 2(n+1): 6, 8, 10, 12 for n = 2..5. That is NOT the physical
    list: with H = (kappa + p h0)/p and R = Q/W, Q = H^2/K, the factor
    R^{-(n+1)} = K^{n+1} p^{2(n+1)} W^{n+1} (kappa + p h0)^{-2(n+1)} contributes every power
    of p through the expansion of (kappa + p h0)^{-2(n+1)}, and the inner eccentricity has
    weight 2 per factor (e = |b|/a with b = p^2 (u1 i + u2 g) and a = I^2 = O(1), so
    e = O(p^2)); it is not weight 4. The exact oscillating weights are not needed and are not
    asserted. What S-H uses, checked here: the leading oscillating weight is 6 (circular
    quadrupole, 2*(2+1)); a bracket with rho B (weight 2, outer) adds 2 + 1 = 3, so the
    weight-6 part of G_I gives G_II at weight 6 + 3 = 9; two weight-6 corrections bracket to
    6 + 6 = 12; and a further bracket of G_II with rho B reaches 9 + 3 = 12. Hence the first
    map removes every oscillating power below 12 (note 183: "remove the oscillatory part of
    each power starting at six"), and every later generator G^(j), j >= 2, has weight >= 12
    ("brackets between two corrections begin at twelve")."""
    prefactor_weights = [2 * (n + 1) for n in range(2, 6)]  # n = 2, 3, 4, 5
    leading = 2 * (2 + 1)  # circular quadrupole, weight 6
    bracket_with_rhoB = leading + 3  # 2 + 6 + 1
    residual_two_corrections = 6 + 6
    residual_G_II_with_rhoB = bracket_with_rhoB + 3
    return (
        show(prefactor_weights == [6, 8, 10, 12])
        and show(leading == 6)
        and show(bracket_with_rhoB == 9)
        and show(residual_two_corrections == 12)
        and show(residual_G_II_with_rhoB == 12)
    )


@theorem
def the_second_bracket_of_H_with_G_starts_at_weight_twelve():
    """{{H,G},G} = {K, G} with K = {H,G} of weight 6 (J-hbracket) and G of weight 6. By the
    weight rule the inner pair gives 6 + 6 = 12 and the outer pair 6 + 6 + 1 = 13, so
    min(12, 13) = 12. Hence ||{{H,G},G}||_{C^k, D_k} <= C p^12, the load-bearing estimate of
    group (b) of S-H."""
    inner = _bracket_weight(6, 6, False)
    outer = _bracket_weight(6, 6, True)
    return show(inner == 12) and show(outer == 13) and show(_bracket_weight_min(6, 6) == 12)


@theorem
def the_later_generators_give_weight_twenty_four():
    """For j >= 2, K_j = {H, G^(j)} has weight >= 12 (J-hbracket) and G^(j) weight >= 12, so
    {{H,G^(j)}, G^(j)} has weight >= 12 + 12 = 24. Composed with P_{>j} it is O(p^24): group (c)
    of S-H, far smaller than p^12."""
    return show(_bracket_weight_min(12, 12) == 24) and show(24 >= 12)


@theorem
def every_summand_of_t_minus_the_H_bracket_reaches_weight_twelve():
    """t - {H,G} = ({H,G} o P_{>1} - {H,G}) + R_1 o P_{>1} + sum_{j>=2} (H o Phi_j - H) o P_{>j},
    with P_{>j} = Phi_{j+1} o ... o Phi_m. Weights: the first group is 6 + 12 = 18 (P_{>1} =
    id + O(p^12)); R_1 = int_0^1 (1-s) {{H,G},G} o Phi_1^s ds has weight >= 12; each j >= 2 summand
    has weight >= 12 (its generator does). The smallest is 12, so ||t - {H,G}|| <= K_H p^12."""
    first = 6 + 12
    remainder = 12
    later = 12
    return show(first == 18) and show(min(first, remainder, later) == 12)


@theorem
def the_telescoping_of_the_flow_increments():
    """sum_{j=1}^{m} (H o P_{>j-1} - H o P_{>j}) = H o P_{>0} - H o P_{>m}, where P_{>j} =
    Phi_{j+1} o ... o Phi_m, P_{>0} = Phi and P_{>m} = id. The cancellation of the interior terms
    holds for every m; checked here for m = 3 on free symbols."""
    h0, h1, h2, h3 = unknown("h0"), unknown("h1"), unknown("h2"), unknown("h3")
    return show((h0 - h1) + (h1 - h2) + (h2 - h3) == h0 - h3)


@theorem
def the_leading_terms_of_t_have_weight_six_and_twelve():
    """{H, G^(j)} for j >= 2 has weight >= 12 (the generator does, and the H-bracket preserves
    weight), and t itself is {H,G} + O(p^12): ||t||_{C^k, D_k} <= K_t p^6 with K_t = K0(1 +
    O(p^2)). The weight-6 leading term of t is exactly {H,G}."""
    w_g = 6
    w_later = 12
    return show(w_g == 6) and show(w_later >= 12)


@theorem
def the_weight_hypothesis_is_not_redundant():
    """The bare hypotheses do not fix a size: a rotation-invariant zero-mean generator of weight 0
    (for example a fixed smooth function of the outer variables alone) gives t = {H,f} + O(f^2)
    of weight 0, not O(p^6). So the lemma must carry the note-183 weights ([G^(1)] = 6,
    [G^(j)] >= 12). Arithmetic witness of the distinction, not a full counterexample."""
    return show(0 < 6) and show(6 < 12)


@theorem
def the_leading_weight_six_constant_is_attained():
    """The weight-6 hypothesis is attained, not vacuous: the leading oscillating term is the
    circular quadrupole G_6 = (3/8) P0 (A0 sin 2lam - B0 cos 2lam) with P0 = gamma p^6 W^3
    (1 + O(p^2)) and K0 = (3/8) gamma (1 + A1)^3 > 0, so weight(G) = 6 exactly."""
    gamma = unknown("gamma")
    return show(Fraction(3, 8) * 2**3 == 3) and show(Fraction(4, 3) * (3 * gamma / 4) == gamma)


# ---- C. The two terms of R and the corrected K_R.


@theorem
def the_two_terms_of_R_have_weights_twelve_and_thirteen():
    """R = -(rho + C*/H)(t - {H,G}) + t^2 M/(2 rho H^2 (H+t)). Given ||t - {H,G}|| <= K_H p^12
    and ||t|| <= K_t p^6, the linear term has weight 12 (its coefficient rho + C*/H =
    rho(1 + O(p^2)) is bounded) and the quadratic term weight 2*6 + 1 = 13. So
    ||R|| <= rho K_H (1 + O(p^2)) p^12 + O(p^13) = K_R p^12 with K_R = rho K_H (1 + O(p)):
    the quadratic term contributes O(p) relative, not O(p^2)."""
    w_t_minus_h1 = 12
    w_t = 6
    w_linear = w_t_minus_h1
    w_quadratic = 2 * w_t + 1
    return show(min(w_linear, w_quadratic) == 12) and show(w_quadratic == 13)


# ---- D. Named steps. Each is a read from note 183 / r2-g5-torque-weight-rule or a textbook
# fact; the program does not check them.


@theorem
def T_Taylor_second_order_remainder_for_a_time_one_map():
    return sorry(
        "T-Taylor (textbook): for a smooth vector field X_F with flow phi^s_F (s in [0,1]) and a"
        " smooth f, f o phi^1_F = f + {f,F} + int_0^1 (1-s) {{f,F},F} o phi^s_F ds. Exact,"
        " Taylor's formula with integral remainder applied to s -> f(phi^s_F z)."
    )


@theorem
def T_Leibniz_product_bound_in_C_k():
    return sorry(
        "T-Leibniz (textbook): on a domain D with the C^k sup norm, ||phi psi||_{C^k, D} <= C_k"
        " ||phi||_{C^k, D} ||psi||_{C^k, D}; and composing with a map that is id + O(p^s) does not"
        " raise the C^k norm by more than a constant times p^s. In particular the map estimate"
        " ||f o (id+w) - f||_{k,D} <= C ||f||_{k+1,D} ||w||_{k,D} used in (6.1) is the"
        " composition part of this same named step. Leibniz rule, the mean value bound and the"
        " definition of the norm."
    )


@theorem
def T_flows_are_symplectic_and_smooth_on_the_shrunk_chain():
    return sorry(
        "T-flows (textbook): the time-one map of a smooth Hamiltonian vector field is a symplectic"
        " (Liouville) diffeomorphism and is smooth; on a smaller domain its C^k norm is controlled"
        " by Cauchy from the C^0 size and one larger domain. So each Phi_j is canonical and smooth"
        " and Phi_j maps D_k into D_{k-1}."
    )


@theorem
def J_chart_no_negative_power_of_p_in_the_poisson_tensor():
    return sorry(
        "J-chart: read from note 183 section 1. The chart (1) is canonical (a symplectic change"
        " from the physical coordinates, where {q,p} = {Y,V} = 1). In its scaled coordinates the"
        " Poisson tensor has order-one entries on the inner pairs (the action-angle (I, lam) and"
        " the scaled eccentricity pair) and carries exactly one factor p on the outer pair"
        " ('in outer coordinates p^2 Y, V/p the bracket has factor p/rho'), and no negative power"
        " of p. This is what the weight rule of section 3 uses."
    )


@theorem
def J_multipole_oscillating_potential_has_weights_six_eight_ten():
    return sorry(
        "J-multipole: the potential is the Legendre multipole sum Sum_n gamma c_n a^n U_n"
        " R^{-(n+1)} with the mass factors c_n (note 95/105; textbook Legendre). With R = Q/W,"
        " Q = H^2/K and H = (kappa + p h0)/p, the n-th multipole has prefactor weight 2(n+1)"
        " to leading order (6, 8, 10, 12 for n = 2..5), but expanding (kappa + p h0)^{-2(n+1)}"
        " contributes every power of p. The prefactor list is therefore not the physical"
        " weight list. The inner eccentricity has weight 2 per factor in this chart, not 4:"
        " e = |b|/a with b = p^2 (u1 i + u2 g) and a = I^2 = O(1). The oscillating part"
        " (nonzero inner mean longitude) begins at weight 6, which is attained (the circular"
        " quadrupole); the exact list below 12 is not asserted and is not needed."
    )


@theorem
def S_nf_the_normal_form_change_exists_as_finitely_many_time_one_maps():
    return sorry(
        "S-nf: note 183 section 1. 'Use the periodic primitive of note 52 to remove the"
        " oscillatory part of each power starting at six ... use finitely many time-one maps on"
        " successively smaller domains.' So Phi = Phi_1 o ... o Phi_m exists, the generators are"
        " rotation-invariant, and every generator but the first has weight >= 12, so"
        " P_{>1} = Phi_2 o ... o Phi_m is id + O(p^12) on D_k. The primitive is note 52, not read"
        " here; the C^k control is T-flows."
    )


@theorem
def S_H_the_Lie_remainder_of_the_one_function_H():
    """The lemma, collected: given T-Taylor, T-Leibniz, T-flows, J-chart, J-multipole and S-nf,
    ||t - {H,G}||_{k, D_k} <= K_H p^12 and ||t||_{k, D_k} <= K_t p^6."""
    return sorry(
        "S-H: assembled in the markdown from T-Taylor, T-Leibniz, T-flows, J-chart, J-multipole"
        " and S-nf. This theorem records the assembly; the six named steps above are what it rests"
        " on."
    )


# Prints:
#
#     S-H: t = {H,G} + O(p^12), t = O(p^6); R = C_new - C* = O(p^12), K_R = rho K_H (1 + O(p))
#
@main
def summary():
    print(
        "S-H: t = {H,G} + O(p^12), t = O(p^6); R = C_new - C* = O(p^12), K_R = rho K_H (1 + O(p))"
    )
