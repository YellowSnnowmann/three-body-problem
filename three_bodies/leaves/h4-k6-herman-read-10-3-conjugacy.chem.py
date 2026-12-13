"""Scalar checks for h4-k6-herman-read-10-3-conjugacy (see the markdown beside it).

The lemma is Herman, Asterisque 144 (1986), VII.10.3: f in D^{3,2}(T) with rho(f)=alpha and
y = (1/gamma)||D^2 Log Df||_{L2} <= c1 is f = h o R_alpha o h^-1 with h in D^{2,2}, h(0)=0, plus the
a priori bound (2) and the bounds (1), (3).  The printed proof (pp. 163-167) is transcribed in the
markdown: the a priori inequality, the openness/closedness of U and V, the connectedness of B, the
smooth approximation and the compactness limit.  This program checks the scalar algebra and the
constants only.

What THIS pass changed (the escalation).  The previous pass pinned the existence half of 10.3 to
LOCAL, the local conjugacy near R_alpha, read as the Annexe of Publ. IHES 49 (1979) Corollaire
(2.3) and reduced there (Annexe section 7) to ARNOLD's theorem (5.2), a Nash-Moser/KAM
implicit-function theorem whose ~30 printed pages were not opened.  Reading Asterisque 103-104
(1983) shows this floor is removable: Herman proves LOCAL by the SCHAUDER-TYCHONOFF fixed point
theorem in chapter IV, Theoreme 4.2 (proof 4.3-4.7, pp. 185-188), whose only analytic input is the
one-derivative loss of the linearised equation 3.8.1 (p. 164).  10.3 remark 2 names exactly this
("cf. IV, 4.2"), and the chapter introduction says the Schauder method is "infiniment plus simple"
than the rapid-iteration methods (it gives a worse c1, which is irrelevant for LOCAL).  So the deep
Nash-Moser input is replaced by STANDARD analysis: Schauder-Tychonoff, the difference-equation
estimate 3.8.1, the composition estimates 2.7, Ascoli/Morrey compactness, and Arnold's uniqueness.

Joins made by reading (no program here checks them; the seven `sorry` below):
  SCH    Schauder-Tychonoff fixed point theorem (textbook).
  LDE    Asterisque 103-104, 3.8.1: L_alpha = (I - .oR_alpha)^{-1} on C^{r+beta} loses EXACTLY one
         derivative, with constant C_beta gamma^{-1} independent of alpha.  The load-bearing input.
  CMP    the same book's 2.5/2.6 (blocks, approximation operators), 2.7.2/2.7.3 (product and
         composition estimates in C^{r+beta}), and 3.7 (the multiplier bound).
  ASC    K_{r-1+beta} = {h: ||h-Id||_{C^{r-1+beta}} <= 1} is compact in C^{r-1} (Ascoli/Morrey).
  AUN    [H,III.4.1.1]: rho(R_mu o g) = rho(g) = alpha irrational implies mu = 0.
  R3     the rotation-number shift parametrisation F_alpha^infinity = D^infinity(T,0).
  R4     Rellich-Kondrachov: W^{2,2}(T) embeds compactly in C^1(T).

All other steps are proved in the markdown by hand: 8.2/8.3 (Fourier inversion and the Diophantine
bound giving 1/(8 pi r gamma)), the second-derivative chain rule giving the h0^{3/2} term, the
Green's-function bound 1/(2 sqrt 3), the two-arc bound 1/2, the a priori chain, the path g_t giving
connectedness of B, the H-bootstrap, the C^{r+beta} Schauder proof 4.2-4.7 of LOCAL, the D^{3,2}
compactness pass, and the uniqueness of h.  Nothing below uses a float run as proof.
"""

from chemlean import *

R3 = sqrt(exact(3))  # sqrt 3
E13 = exp(exact(-1) / 3)  # e^{-1/3}
E23 = exp(exact(-2) / 3)  # e^{-2/3}


# ------------------------------------------------------- the one-dimensional inequalities


@theorem
def green_kernel_squared_norm_is_one_twelfth():
    """(1.3). For each theta, int_0^1 G(theta,t)^2 dt = int_{-1/2}^{1/2} v^2 dv = 1/12 with
    G(theta,t) = 1/2 - {theta-t}.  Antiderivative v^3/3: (1/8)/3 + (1/8)/3 = 1/12.  Hence
    ||u||_C0 <= (1/(2 sqrt 3))||Du||_L2, and (2 sqrt 3)^2 = 4*3 = 12."""
    return show(exact(1) / 8 / 3 + exact(1) / 8 / 3 == exact(1) / 12) and show(2 * 2 * 3 == 12)


@theorem
def two_arc_constant_is_one_half():
    """(1.5). For v vanishing at theta_0, |v(theta)| <= (1/2) int_T |Dv| <= (1/2)||Dv||_L2: the two
    arcs of a unit circle each have total length 1, so the smaller is at most half the whole."""
    return show(exact(1) / 2 + exact(1) / 2 == 1)


# ------------------------------------------------------- the constants of 8.2, 10.2, 10.3


@theorem
def difference_equation_constant_at_lambda_one():
    """8.2: C <= 1/(4 pi (1+lambda_-) r gamma).  At lambda = 1, 1+lambda_- = 2, so
    C <= 1/(8 pi r gamma).  The scalar content is 4*2 = 8."""
    return show(1 + 1 == 2) and show(4 * 2 == 8)


@theorem
def chain_rule_gives_h0_y_over_s():
    """(1.7). (1/(8 pi r gamma)) * (1/(2 sqrt 3)) = 1/(16 pi sqrt 3 r) = 1/s, since
    s = 16 pi sqrt 3 r.  The scalar content is 8*2 = 16."""
    return show(8 * 2 == 16) and show(2 * 8 == 16)


@theorem
def exponent_arithmetic_h0_three_halves():
    """(1.8). h0 <= e^{2/3} gives h0^{3/2} <= e; the exponent arithmetic is (2/3)*(3/2) = 1."""
    return show(exact(2) / 3 * exact(3) / 2 == 1)


@theorem
def k_identity_gives_two_thirds():
    """10.2/10.3.  With t = e^{-1/3} and k = 2t/(2t + 3 sqrt 3), the cleared identity
    k(2t + 3 sqrt 3) = 2t gives 3 sqrt 3 k = 2t(1 - k).  Dividing by 3t(1-k) gives
    sqrt 3 e^{1/3} k/(1-k) = 2/3.  This is linear in k once t and sqrt 3 are symbols."""
    t, S3, kk = unknown("t"), unknown("S3"), unknown("k")
    with given(t > 0, S3 > 0, kk * (2 * t + 3 * S3) == 2 * t, 1 - kk > 0):
        return show(3 * S3 * kk == 2 * t - 2 * t * kk) and show(3 * S3 * kk == 2 * t * (1 - kk))


@theorem
def final_constant_is_two_thirds():
    """The same identity on the actual bounded number t = e^{-1/3}:
    sqrt 3 e^{1/3} k/(1-k) = 2/3."""
    kk = 2 * E13 / (2 * E13 + 3 * R3)
    v = R3 * (1 / E13) * kk / (1 - kk)
    return show(v > exact("0.666666666")) and show(v < exact("0.666666667"))


@theorem
def c1_and_golden_ratio_constants():
    """10.2 and 10.3 remark 1.  c1/r = 16 pi sqrt 3 k e^{-2/3} = 9.6628...; for the golden ratio
    alpha = (sqrt 5 - 1)/2 the Markoff constant is g0 = (3 - sqrt 5)/2 and ||alpha|| = g0, so
    r = sin(pi g0)/(2 g0) = 1.22005...  and c1 = c1/r * r = 11.7891..."""
    kk = 2 * E13 / (2 * E13 + 3 * R3)
    c1_over_r = 16 * pi * R3 * kk * E23
    g0 = (3 - sqrt(exact(5))) / 2
    rr = sin(pi * g0) / (2 * g0)
    c1 = c1_over_r * rr
    return (
        show(c1_over_r > exact("9.6628"))
        and show(c1_over_r < exact("9.6629"))
        and show(g0 > exact("0.38196"))
        and show(g0 < exact("0.38197"))
        and show(rr > exact("1.22004"))
        and show(rr < exact("1.22006"))
        and show(c1 > exact("11.7890"))
        and show(c1 < exact("11.7892"))
    )


@theorem
def threshold_product_is_one():
    """10.3 side condition.  y <= c1(1-epsilon) = s k e^{-2/3}(1-epsilon) and h0 < e^{2/3} give
    h0 y/s <= k(1-epsilon) < 1, because e^{2/3} * e^{-2/3} = 1.  The product is checked on the
    actual bounded numbers to within 1e-9."""
    m = exp(exact(2) / 3) * exp(exact(-2) / 3)
    return show(m > exact("0.999999999")) and show(m < exact("1.000000001"))


# ------------------------------------------- the Schauder-Tychonoff route to LOCAL (this pass)


@theorem
def derivative_loss_is_exactly_one():
    """Asterisque 103-104, 3.8.1 / 4.4: L_alpha = (I - .oR_alpha)^{-1} maps C^{r+beta} into
    C^{r-1+beta}, i.e. it loses exactly ONE derivative, and it is this that makes the estimate of
    4.4 close.  Exponent bookkeeping at r = 3, beta = 1/2: the input exponent is r+beta = 7/2, the
    output exponent is r-1+beta = 5/2, and (r-1+beta) + 1 = r+beta."""
    return show((exact(2) + exact(1) / 2) + 1 == exact(3) + exact(1) / 2)


@theorem
def schauder_beta_range():
    """4.2 fixes 0 < beta < 1.  Checked at beta = 1/2.  (beta = 0 is excluded: then the loss in
    3.8.1 exceeds one unit and the method fails; 10.3 remark 2.)"""
    return show(exact(1) / 2 > 0) and show(exact(1) / 2 < 1)


@theorem
def schauder_tychonoff_fixed_point():
    """(SCH) A continuous self-map of a compact convex subset of a locally convex topological
    vector space has a fixed point.  Textbook (Schauder 1930 / Tychonoff 1935).  Used at 4.7 to
    close the local conjugacy.  Read (quoted), not reproved."""
    return sorry("Schauder-Tychonoff fixed point theorem (textbook, quoted)")


@theorem
def linear_difference_equation_3_8_1():
    """(LDE) Asterisque 103-104, 3.8.1 (p. 164), read: for alpha of constant type with Markoff
    constant gamma, r in N and 0 < beta < 1, there is C_beta > 0 (depending only on beta) such that
    for every mean-zero eta in C^{r+beta}(T) the equation phi - phi o R_alpha = eta has a unique
    mean-zero solution phi in C^{r-1+beta}(T), with |D^{r-1} phi|_beta <= C_beta gamma^{-1}
    |D^r eta|_beta.  The loss is EXACTLY one derivative, with constant independent of alpha (only
    through gamma).  Proof (read): Fourier, phi = mu * Deta, the multiplier bound 3.7
    sup_k ||mu_k||_{L2} <= C_2 gamma^{-1}, then Young.  The L^2 analogue 8.3/9.3 is proved in the
    sibling leaf read-9-3-9-6-c1."""
    return sorry("3.8.1: L_alpha loses exactly one C^{r+beta} derivative (read: Ast. 103-104)")


@theorem
def composition_estimates_2_7():
    """(CMP) Asterisque 103-104, 2.5/2.6 (approximation operators and Littlewood-Paley blocks
    Delta_k), 2.7.2 (products in C^{r+beta}), 2.7.3 (the corollary for phi with phi(0)=0), and 3.7
    (the multiplier bound).  Read; standard Holder/Bernstein analysis."""
    return sorry("composition/product estimates 2.7.2/2.7.3, blocks 2.5/2.6 and 3.7 (read)")


@theorem
def compactness_of_K_ascoli_morrey():
    """(ASC) K_{r-1+beta} = {h in D^{r-1+beta}(T,0): ||h-Id||_{C^{r-1+beta}} <= 1} is convex and
    compact in C^{r-1}, hence metrizable.  Ascoli/Arzela plus Morrey.  Textbook.  Used at 4.3."""
    return sorry("K_{r-1+beta} is compact in C^{r-1} (Ascoli/Morrey, textbook)")


@theorem
def arnold_uniqueness_rotation_shift():
    """(AUN) [H,III.4.1.1] (Publ. IHES 49): if rho(R_mu o g) = rho(g) = alpha with alpha irrational
    then mu = 0.  Used at the end of 4.7 and in 10.3 remark 3.  Proved by hand in the sibling leaf
    h4-k6-herman-read-publ-ihes-ix-ii Part A.3."""
    return sorry("rho(R_mu o g) = rho(g) = alpha irrational implies mu = 0 ([H,III.4.1.1])")


@theorem
def local_conjugacy_near_the_rotation_via_schauder():
    """(LOCAL, proved by the Schauder route) The local conjugacy near the rotation: for alpha of
    constant type and every eta > 0 there is delta > 0 such that if f in D^infinity(T) has
    rho(f) = alpha and ||f - R_alpha||_{C^{3+beta}} <= delta (a single r = 3 suffices; the
    H-bootstrap then upgrades the resulting W^{2,2} conjugacy to D^infinity, since f is C^infinity),
    then f = h o R_alpha o h^-1 with h in D^infinity(T,0) and ||Log Dh||_C0 < eta.  This replaces
    the previous pass's Annexe/Arnold (5.2) floor (a 30-page Nash-Moser theorem) by Asterisque
    103-104 IV.4.2 (4.3-4.7), whose residual inputs are SCH, LDE, CMP, ASC, AUN.  The
    derivative-loss bookkeeping is the scalar theorem derivative_loss_is_exactly_one."""
    return (
        derivative_loss_is_exactly_one()
        and schauder_beta_range()
        and schauder_tychonoff_fixed_point()
        and linear_difference_equation_3_8_1()
        and composition_estimates_2_7()
        and compactness_of_K_ascoli_morrey()
        and arnold_uniqueness_rotation_shift()
    )


# ------------------------------------------------------- the steps that are read, not proved


@theorem
def rotation_number_shift_parametrisation():
    """(R3) For g in D^infinity(T,0) there is a unique lambda_alpha(g) with rho(R_{lambda_alpha(g)}
    o g) = alpha, and g -> R_{lambda_alpha(g)} o g is a homeomorphism of D^infinity(T,0) onto
    F_alpha^infinity.  Used for the connectedness of B.  Supplied by a hand proof in
    h4-k6-herman-read-publ-ihes-ix-ii Part A (from [H,II] and [H,III.4], read)."""
    return sorry(
        "rotation-number shift lambda_alpha exists, is unique and continuous (read: [H,II], "
        "[H,III.4]; proved in the sibling leaf)"
    )


@theorem
def sobolev_compactness_rellich():
    """(R4) Rellich-Kondrachov: W^{2,2}(T) embeds compactly in C^1(T).  Textbook, quoted.  Used to
    pass from the smooth conjugacies h_n to h in D^{2,2}."""
    return sorry("Rellich-Kondrachov: W^{2,2}(T) compactly embeds in C^1(T) (textbook)")


# ------------------------------------------------------- assembly


@theorem
def local_conjugacy_10_3():
    """Herman 10.3, proved in the markdown: f in D^{3,2}(T), rho(f)=alpha, y <= c1 implies a unique
    h in D^{2,2}(T), h(0)=0, f = h o R o h^-1, with (1) 1 <= h0 <= e^{2/3}, (2) the a priori bound
    ||D Log Dh|| <= y h0^{3/2}/(8 pi r (1-h0 y/s)), (3) ||Log Dh||_C0 <= (1/2)||D Log Dh||_L2.
    All analytic and algebraic steps are shown; the existence half comes from LOCAL by the
    Schauder-Tychonoff route (local_conjugacy_near_the_rotation_via_schauder), and the residual
    read inputs are SCH, LDE, CMP, ASC, AUN, R3, R4."""
    return (
        green_kernel_squared_norm_is_one_twelfth()
        and two_arc_constant_is_one_half()
        and difference_equation_constant_at_lambda_one()
        and chain_rule_gives_h0_y_over_s()
        and exponent_arithmetic_h0_three_halves()
        and k_identity_gives_two_thirds()
        and final_constant_is_two_thirds()
        and c1_and_golden_ratio_constants()
        and threshold_product_is_one()
        and local_conjugacy_near_the_rotation_via_schauder()
        and rotation_number_shift_parametrisation()
        and sobolev_compactness_rellich()
    )


# Prints the constants of 10.2 and 10.3 (see the markdown):
#
#     k = 0.216173...   c1/r = 9.662819...   r(golden) = 1.220046...   c1(golden) = 11.789087...
#
@main
def report():
    kk = 2 * E13 / (2 * E13 + 3 * R3)
    c1_over_r = 16 * pi * R3 * kk * E23
    g0 = (3 - sqrt(exact(5))) / 2
    rr = sin(pi * g0) / (2 * g0)
    print("k =", kk)
    print("c1/r =", c1_over_r)
    print("r(golden) =", rr)
    print("c1(golden) =", c1_over_r * rr)
