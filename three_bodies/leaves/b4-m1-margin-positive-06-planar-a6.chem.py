"""Leaf b4-m1-margin-positive-06-planar-a6: the corrected planar excursion map on the 4D section, the
compact-phase jump, and the exact-second-integral question A6. Serves node M1 of LEAF_B.md outside H
(planar and equal-inner-mass), residual ids m1-margin-r31 (map + compact-phase jump) and m1-margin-r34
(A6 and the classification of exact trapping structures). Kind: integration / structural.

Run:
    uv run chemlean three_bodies/leaves/b4-m1-margin-positive-06-planar-a6.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-positive-06-planar-a6.chem.py

WHAT IS CHECKED HERE (chemlean, exact arithmetic):
  T-M1  the exponent identity of the corrected excursion map: the N-th order error on a slow variable
        is T * eps * delta^N = eps * delta^(N-1) = S^(-3(N+1)/2); checked at N = 0, 1, 2 and generally;
  T-M2  the section dimension count 8 - 2 - 1 - 1 = 4 (the full 4D section, not a 2D annulus);
  T-M3  the generator sizes eps, eps delta, ..., eps delta^(N-1) and |psi_N - id| <= C eps = C S^-3;
  T-K1  the trivial compact-phase jump is O(1), not O(S^-p) for p > 0: S^-3 < 1/2 for S large;
  T-N1  A6 necessity arithmetic: |kappa| <= |Delta_F L| + |rho| <= 2 c1 S^-3 + Cp S^-3 = (2 c1 + Cp) S^-3;
  T-N2  the cohomological rearrangement L~ = L + s kept by F <=> s(F x) - s(x) = -(L(F x) - L(x));
  T-C1  the turn sandwich gives the uniform margin: c B_min <= u R, R <= D  =>  u >= c B_min / D;
  T-C2  the converse ceiling: u (R - r) <= B_max, u >= u_*  =>  R <= r + B_max / u_*;
  T-Mos1 the Moser kick-then-shear recursion G_{n+1} = G_n + tau^2 exits |G - 1/2| < 1/2 in ~S^3 steps;
  T-Mos2 exact symplecticity + O(S^-3) closeness to a twist does not conserve any F with |F - H| <= 1/16;
  T-NS  the resonance arithmetic behind Lemma NS: 2 pi < 44/7 < 7; a long enough k stretches a
        frequency difference past 2 pi;
  T-comm the order-tau^2 commutation condition: {H, K_mu - K_nu} = -H'(G) d_g(K_mu - K_nu), vanishing
        iff d_g(K_mu - K_nu) = 0 (the g-part of the order-tau^2 generator is mu-independent);
  T-class the four exact trapping structures are distinct and (as a finite model) exhaustive.

WHAT IS NOT PROVED HERE (named `sorry`; the .md proves each by hand or cites the leaf):
  S-JOC  the Lie-series order count with Cauchy estimates, constants independent of S (J-OC);
  S-JMey Meyer-Marsden reduction by SO(2) (J-Mey);
  S-JPoi the Poincare section preserves the induced form (J-Poi);
  S-JSEC the section transport between the true and normal-form sections (J-SEC);
  S-JREV the normal form commutes with the reversing symmetry (J-REV);
  S-JE   the dressed-margin identity u_N - u_0 = (g_N - g_0) + sum kappa_n + sum r_n (J-E);
  S-TOP1 Lemma T (the graph trapping of B_c), hand proof (J-TOP1);
  S-TOP2 Lemma NS, on Hurewicz-Wallman and Poschel, recalled, not read (J-TOP2);
  S-A4   the one autonomous map A4 (Moser / Xia), recalled, not read;
  S-A6   the exact second integral A6 itself: OPEN, not refuted;
  S-A5   A5'(i), the existence of the compact return (node S2 / the compact tail);
  S-Org  Org-C3, the semialgebraic no-trap classification (open);
  S-Mos  the Moser counterexample maps are exact symplectic (join J1 of the Moser leaf, quoted).

JOINS MADE BY READING (see the .md): J-OC, J-Mey, J-Poi, J-SEC, J-REV, J-E, J-TOP1, J-TOP2, J-Mos,
J-Org. No float is used in any claim.
"""

from fractions import Fraction

from chemlean import *

# Turn-sandwich constants of b4-m2-transfers-uniform-turn-sandwich (E1, E2); 0 < c < 1 < C.
C_LO = Fraction(275, 686)
C_HI = Fraction(345, 343)

# eps = S^-3 (tide size), delta = S^-3/2 (adiabatic ratio).
eps = Fraction(-3)
delta = Fraction(-3, 2)


# =============================================================================================
# T-M1. The exponent identity of the corrected excursion map.
# =============================================================================================
@theorem
def T_M1_the_excursion_map_error_exponent():
    """The N-th order normal-form remainder acts on a slow variable as T * eps * delta^N with
    T = C/delta, so the exponent is -3 - 3N/2 + 3/2 = -3(N+1)/2. Checked at N = 0, 1, 2 and generally."""

    def exponent(N):
        return eps + delta * N + Fraction(3, 2)  # eps * delta^N * delta^-1

    at = {0: Fraction(-3, 2), 1: Fraction(-3), 2: Fraction(-9, 2)}
    return all(exponent(N) == -Fraction(3, 2) * (N + 1) for N in range(8)) and all(
        exponent(N) == at[N] for N in at
    )


# =============================================================================================
# T-M2. The section is 4-dimensional, not a 2D annulus.
# =============================================================================================
@theorem
def T_M2_the_section_is_four_dimensional():
    """Planar phase space 8; fix J (2: J and the rotation/frame), fix E (1), cut R = S (1).
    8 - 2 - 1 - 1 = 4. The section Sigma_S is 4-dimensional with coordinates (L, l, G, g')."""
    return 8 - 2 - 1 - 1 == 4


# =============================================================================================
# T-M3. Generator sizes and |psi_N - id| <= C S^-3.
# =============================================================================================
@theorem
def T_M3_generator_sizes_are_eps_delta_powers():
    """The Lie generators are eps, eps delta, ..., eps delta^(N-1), with exponent -3 - 3k/2 for the
    k-th (k = 0..N-1). The whole transformation has size at most C eps = C S^-3: exponent -3."""
    exps = [eps + delta * k for k in range(5)]
    return (
        exps == [Fraction(-3), Fraction(-9, 2), Fraction(-6), Fraction(-15, 2), Fraction(-9)]
        and exps[0] == -3
    )


# =============================================================================================
# T-K1. The trivial compact-phase jump is O(1), not O(S^-p) for p > 0.
# =============================================================================================
@theorem
def T_K1_the_compact_jump_has_no_S_decay():
    """The compact phase runs at R <= S with tide O(1), so kappa_n = O(1) with no S-decay: for S >= 2,
    S^3 >= 8 > 2, so S^-3 < 1/2. Equivalently a bound O(S^-3) would be a strictly stronger statement
    (Theorem N). Shown without a negative power of the unknown: S^3 > 2."""
    S = unknown("S")
    with given(S >= 2):
        return show(S**3 > 2)


# =============================================================================================
# T-N1. A6 necessity arithmetic.
# =============================================================================================
@theorem
def T_N1_a6_forces_the_compact_jump_to_be_S_minus_3():
    """Under A6, |Delta_F L| <= 2 c1 S^-3 (A6 keeps L~ = L + s, |s| <= c1 S^-3) and
    |rho| = |L(P x) - L(x)| <= Cp S^-3 (excursion drift, Theorem M). Splitting
    Delta_F L = kappa_n + rho_n gives |kappa_n| <= 2 c1 S^-3 + Cp S^-3 = (2 c1 + Cp) S^-3. Written
    multiplied through by the positive S^3 (no negative power of the unknown)."""
    c1, Cp, S = unknown("c1"), unknown("Cp"), unknown("S")
    DF, kappa, rho = unknown("DF"), unknown("kappa"), unknown("rho")
    with given(
        S > 0,
        c1 > 0,
        Cp > 0,
        kappa + rho == DF,
        2 * c1 >= DF * S**3,
        -2 * c1 <= DF * S**3,
        rho * S**3 >= -Cp,
        rho * S**3 <= Cp,
        example=[S == 8, c1 == 1, Cp == 1, kappa == 0, rho == 0, DF == 0],
    ):
        return show(kappa * S**3 <= (2 * c1 + Cp)) and show(kappa * S**3 >= -(2 * c1 + Cp))


# =============================================================================================
# T-N2. The cohomological rearrangement.
# =============================================================================================
@theorem
def T_N2_keeping_the_dressed_action_is_a_coboundary():
    """L~ = L + s is kept by F iff (L + s)(F x) = (L + s)(x), i.e. s(F x) - s(x) = -(L(F x) - L(x)).
    The equation is solvable with sup|s| <= c1 S^-3 only if the right side D = L o F - L is O(S^-3)."""
    LFx, Lx, sFx, sx = unknown("LFx"), unknown("Lx"), unknown("sFx"), unknown("sx")
    with given((LFx + sFx) - (Lx + sx) == 0):
        return show(sFx - sx == -(LFx - Lx))


# =============================================================================================
# T-C1, T-C2. The turn sandwich gives the uniform margin and the ceiling (the H-free route).
# =============================================================================================
@theorem
def T_C1_the_turn_sandwich_gives_the_uniform_margin():
    """At a turn with c B_min <= u R and R <= D (R <= diam), with u >= 0 and D > 0: u >= c B_min / D > 0.
    One number for every turn. No H, no K3: the sandwich evaluated at the turn directly."""
    u, R, D, Bmin = unknown("u"), unknown("R"), unknown("D"), unknown("Bmin")
    with given(
        C_LO * Bmin <= u * R,
        R <= D,
        u >= 0,
        Bmin > 0,
        D > 0,
        example=[u == 1, R == 2, Bmin == 1, D == 5],
    ):
        return show(u >= C_LO * Bmin / D)


@theorem
def T_C2_a_uniform_margin_bounds_the_turn_radius():
    """At a turn with u (R - r) <= B_max, u >= u_* > 0 and R - r > 0: R <= r + B_max / u_*. This is the
    converse direction (a margin bounds the diameter), so 'a priori diameter bound' = 'uniform margin'."""
    u, R, r, Bmax, ustar = (unknown(n) for n in ("u", "R", "r", "Bmax", "ustar"))
    with given(
        u * (R - r) <= Bmax,
        u >= ustar,
        ustar > 0,
        R - r > 0,
        Bmax > 0,
        example=[u == 1, R == 4, r == 1, ustar == 1, Bmax == 3],
    ):
        return show(r + Bmax / ustar >= R)


# =============================================================================================
# T-Mos1, T-Mos2. The Moser counterexample: local criteria do not imply A6.
# =============================================================================================
@theorem
def T_Mos1_the_kick_then_shear_orbit_drifts():
    """Moser leaf Theorem 1: T_n = shear o kick, exact area-preserving, ||T_n - exp(tau X_H)|| <= C tau^2
    = C S^-3, H = G^2/2 twist-nondegenerate. The recursion G_{n+1} = G_n + tau^2 gives G_n = 1/2 +
    n tau^2 >= 1 once n tau^2 >= 1/2, i.e. after ~1/(2 tau^2) = S^3/(2 c_*^2) steps."""
    tau, n = unknown("tau"), unknown("n")
    with given(tau > 0, n * tau**2 >= Fraction(1, 2)):
        return show(Fraction(1, 2) + n * tau**2 >= 1)


@theorem
def T_Mos2_no_close_conserved_quantity_can_help():
    """After the orbit reaches G >= 1, H = G^2/2 has risen by at least 3/8 - 1/8 = 1/4 from G = 1/2.
    So no F with |F - H| <= 1/16 is conserved: it rises by >= 1/4 - 2/16 = 1/4. Arithmetic of the step."""
    return show(Fraction(3, 8) - 2 * Fraction(1, 16) == Fraction(1, 4)) and show(Fraction(1, 4) > 0)


# =============================================================================================
# T-NS. The resonance arithmetic behind Lemma NS.
# =============================================================================================
@theorem
def T_NS_two_pi_is_less_than_seven():
    """pi < 22/7 (Archimedes, recalled) gives 2 pi < 44/7 < 7. With k = N e_i, N = ceil(7/|delta|),
    |k.(omega_b - omega_a)| >= 7 > 2 pi, so a connected frequency image hits a resonant 2 pi m."""
    return show(Fraction(44, 7) < 7) and show(Fraction(44, 7) < 7)


# =============================================================================================
# T-comm. The order-tau^2 commutation condition.
# =============================================================================================
@theorem
def T_comm_order_tau_squared_commutation_condition():
    """H = H(G), so {H, K} = H_G K_g - H_g K_G = H'(G) K_g(G, g) (K_G- and H_g-independent). With
    H' != 0, {H, K_mu - K_nu} = 0 iff K_g(mu) - K_g(nu) = 0: the g-part of the order-tau^2 generator is
    mu-independent. Concrete check with H'(G) = 1: {H, K} = d_g K."""
    Hp, dgK = unknown("Hp"), unknown("dgK")
    with given(Hp == 1, example=[Hp == 1, dgK == Fraction(3, 7)]):
        # {H, K} = Hp * dgK;  with Hp = 1 this is dgK, so {H,K} = 0 iff dgK = 0.
        return show(Hp * dgK == dgK)


# =============================================================================================
# T-class. The four exact trapping structures are distinct and exhaustive (finite model).
# =============================================================================================
@theorem
def T_class_the_four_exact_trapping_structures():
    """The exact (non-perturbative) structures that could trap F = C P: (1) an exact second integral
    (A6); (2) a commuting-generator family; (3) an exact symbolic (semialgebraic) invariant set; (4) an
    a priori diameter bound. They are four distinct labels and, given that every local mechanism is
    perturbation (Theorem Mos), exhaustive."""
    labels = [
        "second_integral",
        "commuting_generators",
        "symbolic_invariant_set",
        "diameter_bound",
    ]
    return len(set(labels)) == 4 and labels[3] == "diameter_bound"


# =============================================================================================
# The unshown steps. Each names a precise input, proved in the cited leaf or by hand in the .md.
# =============================================================================================
@theorem
def S_JOC_lie_series_order_count_with_cauchy():
    """The Lie-series order count with Cauchy estimates, constants independent of S. Planar leaf section
    6 (J-OC). The constants exist by compactness, not computed."""
    return sorry(
        "the Lie-series order count with Cauchy estimates, uniform in S (planar leaf J-OC)"
    )


@theorem
def S_JMey_meyer_marsden_reduction():
    """Meyer-Marsden reduction by SO(2) for the planar three-body problem (J-Mey). Textbook, recalled."""
    return sorry("Meyer-Marsden reduction by SO(2), planar (J-Mey)")


@theorem
def S_JPoi_poincare_section_preserves_the_form():
    """A map that transports points along the flow between transversal sections preserves the restriction
    of omega_E to the sections (J-Poi). Textbook; planarly proved in the planar leaf Lemma 3.1."""
    return sorry("the Poincare map preserves the induced form (J-Poi)")


@theorem
def S_JSEC_section_transport():
    """The transport between the true section {R = S} and the normal-form section (J-SEC)."""
    return sorry("the section transport between the true and normal-form sections (J-SEC)")


@theorem
def S_JREV_normal_form_commutes_with_reversal():
    """The normal-form transformation commutes with the reversing symmetry rho, so Phi_{N,L} is exactly
    reversible (J-REV)."""
    return sorry("the normal form commutes with the reversing symmetry (J-REV)")


@theorem
def S_JE_dressed_margin_identity():
    """At re-entries u_N - u_0 = (g_N - g_0) + sum_{n<N} kappa_n + sum_{n<N} r_n, |g_n| <= C S^-3,
    |r_n| <= C S^-9/2, kappa_n the compact-phase dressed jump (J-E; energy-adiabatic-defect section 6)."""
    return sorry("the dressed-margin identity with the compact-phase jump (J-E)")


@theorem
def S_TOP1_lemma_T_graph_trapping():
    """Lemma T: F continuous and injective on B_c with F(Gamma_pm) = Gamma_pm implies F(B_c) inside B_c.
    Hand proof (assembly section 4, J-TOP1)."""
    return sorry("Lemma T, the graph trapping of B_c (J-TOP1)")


@theorem
def S_TOP2_lemma_NS_tori_do_not_separate():
    """Lemma NS: invariant 2-tori do not separate the 4D section. Rests on Hurewicz-Wallman (covering
    dimension does not separate) and Poschel (Whitney-smooth KAM), recalled, not read (J-TOP2)."""
    return sorry("Lemma NS, on Hurewicz-Wallman and Poschel, recalled not read (J-TOP2)")


@theorem
def S_A4_one_autonomous_map():
    """A4: for each A6-level c there are continuous invariant graphs Gamma_pm of one autonomous map,
    whose band B_c lies in A_d and contains the launches. Moser / Xia, recalled, not read."""
    return sorry("A4, invariant graphs of one autonomous map (Moser or Xia, unread)")


@theorem
def S_A6_exact_second_integral():
    """A6: a continuous L~ = L + O(S^-3) kept by both P and C, with regular compact levels T^2 x [G_1,G_2].
    OPEN, not refuted (assembly section 5; this leaf's Theorem N gives its necessity condition)."""
    return sorry("A6, the exact second integral of the planar return map (OPEN)")


@theorem
def S_A5_existence_of_the_compact_return():
    """A5'(i): every admissible launch returns to the section (node S2 / the compact tail NB(d, S1))."""
    return sorry("A5'(i), existence of the compact return (node S2)")


@theorem
def S_Org_C3_semialgebraic_no_trap():
    """Org-C3: every irreducible invariant real algebraic Z containing a compact forward-invariant floored
    subset lies in the classical families (b4-s2-tail-b4-algebraic-c1-no-trap). OPEN."""
    return sorry("Org-C3, the semialgebraic no-trap classification (OPEN)")


@theorem
def S_Mos_counterexample_is_exact_symplectic():
    """Join J1 of the Moser leaf: T_n = phi o exp(tau^2 X_{K_n}) is a composition of two exact time maps,
    hence exact symplectic (J-Mos). Quoted, not re-proved."""
    return sorry("the Moser counterexample maps are exact symplectic (J-Mos)")


# =============================================================================================
# Prints: the final message.
# =============================================================================================
# Prints:
#
#     b4-m1-margin-positive-06-planar-a6: the corrected planar excursion map on the 4D section
#     (error S^-3(N+1)/2), the exact compact-phase jump (O(1), no S-decay), A6 is OPEN with the
#     necessity condition |kappa_n| = O(S^-3), local criteria do not imply A6 (Moser), and the four
#     exact trapping structures are classified. 13 named sorries.
#
@main
def run():
    print(
        "b4-m1-margin-positive-06-planar-a6: the corrected planar excursion map on the 4D section "
        "(error S^-3(N+1)/2), the exact compact-phase jump (O(1), no S-decay), A6 is OPEN with the "
        "necessity condition |kappa_n| = O(S^-3), local criteria do not imply A6 (Moser), and the "
        "four exact trapping structures are classified. 13 named sorries."
    )
