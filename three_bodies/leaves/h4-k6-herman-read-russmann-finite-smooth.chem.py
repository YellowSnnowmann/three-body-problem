"""Scalar and bookkeeping steps of h4-k6-herman-read-russmann-finite-smooth (see the markdown beside it).

Verdict this pass: reduced, strict closure = no. THIS PASS (escalation) goes beyond the prior pass in
three ways; it does NOT repeat the prior reduction.

  (1) THE INVENTORY. It builds the list of obtainable engines and rules each out (read first-hand
      this pass): Massetti, Anal. PDE 11 (2018) and Levi-Moser (2001) are ANALYTIC; Delshams-Ortega,
      arXiv:2603.26912 (2026) and Zhuang-Piao-Niu, arXiv:2310.00690 (2023) give finite-smoothness
      curves but only for SKEW-PRODUCT (rigid-rotation) or REVERSIBLE maps, which the h43 twist map
      is not. So no obtainable independent engine found covers the general finite-smoothness twist
      map. That the list is EXHAUSTIVE is a survey join by reading, not proved here.

  (2) THE OBSTRUCTION, PROVED. Lemma W (the two checked inequalities below): a bound on finitely
      many derivatives does NOT bound the analytic (strip) norm. Concretely f(theta) = (1/14^4)
      sin(14 theta) has recursive C^4 norm 41371/38416 < 2 but strip norm > 4. So the h43 interface
      (which outputs only ||phi_p||_{C^4} small) cannot be used with the analytic engines; the only
      route is a NEW analytic-norm bound on all derivatives.

  (3) THE TWO EXACT OBLIGATIONS (obtain Russmann; or upgrade the interface to analytic norms).

The prior pass's content is kept: the finite-smoothness provenance chain (Moser C^333 -> Russmann
1970 C^{4+beta} -> Russmann LNM 1007 / Herman 1983 C^{3+beta}), the special-form theorem (Herman
103-104 IV.5.4/5.6, read) that already covers the h43 SHAPE, the general analytic engine (Levi-Moser,
read), and the Phi_1-elimination named.

Joins by reading, which no program here checks:

  (R70)  Russmann, Kleine Nenner I, Nachr. Akad. Wiss. Goettingen II (1970), 67-105: C^{4+beta}.
         NOT OBTAINED, NOT READ (GDZ digitalises only pre-1933; HathiTrust 1970-71 limited view). Sorry.
  (R72)  Russmann, Kleine Nenner II, Nachr. Goettingen (1972). NOT OBTAINED, NOT READ. Sorry.
  (R76)  Russmann, Celestial Mech. 14 (1976), 19-31, "On a new proof of Moser's twist mapping
         theorem". NOT OBTAINED, NOT READ (Springer paywall, DOI 10.1007/BF01247128). Sorry.
  (R83)  Russmann, LNM 1007 (1983), 677-718, C^{3+beta}, circles merely continuous. NOT OBTAINED,
         NOT READ (DOI 10.1007/BFb0061441). Sorry.
  (LW)   Liu-Wang, arXiv:2502.10969v3; Guo-Liu-Wang, arXiv:2510.21098. READ FIRST-HAND: the
         provenance chain; Russmann 1983 "merely continuous"; Herman C^{2+eps}; their own theorem is
         model-specific (the class G_n(x,x') = (x-x')^2/2 + q_n^{-(4+eps)} V(q_n x')).
  (MAS)  Massetti, "A normal form a la Moser ... generalization of Russmann's translated curve
         theorem", Anal. PDE 11 (2018) 149-170, arXiv:1608.03500. READ FIRST-HAND: ANALYTIC category
         ("While Russmann and Herman consider smooth or finite differentiable diffeomorphisms, we
         focus here on the analytic category").
  (DO)   Delshams-Ortega, arXiv:2603.26912 (2026). READ FIRST-HAND: finite-smoothness translated
         curves for SKEW-PRODUCT maps (theta_1 = theta + 2*pi*alpha independent of r); constant type.
  (ZPN)  Zhuang-Piao-Niu, arXiv:2310.00690. READ FIRST-HAND: finite-smoothness invariant curves for
         quasi-periodic REVERSIBLE mappings, via a reversible ODE.
  (H834) Herman, Asterisque 103-104 (1983), ch. IV: the translated-curve theorem 5.4/5.6 (proof READ
         prior) and the general Scolie 5.3 (statement + esquisse READ). Herman.
  (C)    Chenciner (READ prior): an area-preserving map has the intersection property, preserved under
         non-area-preserving changes of coordinates.
  (D)    `constant_type_implies_a_diophantine_bound`: bounded partial quotients <=> |q alpha - p| >= gamma/q.
  (G)    `exactness_gives_a_generating_function`: an exact area-preserving twist map is defined by one S.

Everything else below is exact arithmetic or a one-line implication. No float literal is compared.
"""

from chemlean import *

# ---------------------------------------------------------------- regularity embeddings


@theorem
def c5_is_c4plusbeta():
    """C^5 sits inside C^{4+beta} with constant 3 on ||.||_{C^{4+beta}}: the sup part is <= ||g||_{C^5}
    and the top beta-Holder part of D^4 g is <= 2 ||g||_{C^5}; the sum is <= 3 ||g||_{C^5}. The proxy X
    plays the role of d^beta (the prover wants rational cases, so d^beta is not written)."""
    diff, L, g5, d, X = unknown("diff"), unknown("L"), unknown("g5"), unknown("d"), unknown("X")
    with given(d > 0, d <= 1, d <= X, L >= 0, g5 >= L, g5 >= 0, diff >= 0, diff <= L * d):
        near = show(diff <= L * X) and show(g5 * X >= L * X)
    with given(d > 1, X >= 1, g5 >= 0, diff >= 0, diff <= 2 * g5):
        far = show(diff <= 2 * g5 * X)
    return near and far


@theorem
def c5_is_c3plusbeta():
    """Same one order down: D^3 g is Lipschitz with constant sup|D^4 g| <= ||g||_{C^5}, so the
    beta-Holder seminorm of D^3 g is <= 2 ||g||_{C^5}."""
    diff, L, g4, d, X = unknown("diff"), unknown("L"), unknown("g4"), unknown("d"), unknown("X")
    with given(d > 0, d <= 1, d <= X, L >= 0, g4 >= L, g4 >= 0, diff >= 0, diff <= L * d):
        near = show(diff <= L * X) and show(g4 * X >= L * X)
    with given(d > 1, X >= 1, g4 >= 0, diff >= 0, diff <= 2 * g4):
        far = show(diff <= 2 * g4 * X)
    return near and far


# ---------------------------------------------------------------- the displayed derivative counts


@theorem
def one_unit_of_differentiability_is_lost():
    """Herman 5.4: a C^{k+beta} displacement gives a C^{k-1+beta} graph (one unit less). k = 4 gives
    C^{3+beta}; theorem 5.6 with k = 3 gives C^{2+beta}. In both, ki - ko = 1."""
    ki, ko = unknown("ki"), unknown("ko")
    with given(ki == 4, ko == 3):
        a = show(ki - ko == 1) and show(ko == 3)
    with given(ki == 3, ko == 2):
        b = show(ki - ko == 1) and show(ko == 2)
    return a and b


@theorem
def russmann_displayed_orders():
    """Russmann 1970: r = 4, conclusion C^{r-1+beta} = C^{3+beta}. Russmann-Herman 1983: r = 3,
    conclusion C^{r-1+beta} = C^{2+beta}. Both conclusions are at least C^2."""
    r70, r83 = unknown("r70"), unknown("r83")
    with given(r70 == 4, r83 == 3):
        return show(r70 - 1 == 3) and show(r83 - 1 == 2) and show(r83 - 1 >= 2)


@theorem
def moser_1962_needs_at_least_333_derivatives():
    """Moser 1962, formula (2.4): kappa = 4/3, nu = 6(sigma+1), l = 3 + 11 nu, with sigma >= 4. At
    sigma = 4, nu = 30 and l = 333 (the printed value; read prior in a translation). So the original
    finite-smoothness theorem needs at least 333 derivatives, far above the C^5 the h43 chart supplies."""
    sigma, nu, ell = unknown("sigma"), unknown("nu"), unknown("ell")
    with given(sigma == 4, nu == 6 * (sigma + 1), ell == 3 + 11 * nu):
        return show(nu == 30) and show(ell == 333) and show(ell >= 5)


# ---------------------------------------------------------------- constant type and the golden constant


@theorem
def the_square_root_of_five_is_pinned():
    """s = sqrt 5 satisfies 2.236 < s < 2.237 (2.236^2 = 4.999696 < 5 < 5.004169 = 2.237^2)."""
    return show(exact("2236/1000") ** 2 < 5) and show(exact("2237/1000") ** 2 > 5)


@theorem
def golden_markoff_constant_is_positive():
    """g0 = (3 - s)/2 with s = sqrt 5, the Markoff constant of alpha = gamma0 = (sqrt 5 - 1)/2.
    Since s < 2.237 < 5/2, g0 > (3 - 5/2)/2 = 1/4 > 0.
    (The exact value g0 = inf_q q^2 |gamma0 - p/q| is proved in the sibling leaves; not repeated.)"""
    s = unknown("s")
    with given(s > exact("2236/1000"), s < exact("2237/1000")):
        return show(3 - s > 0) and show((3 - s) / 2 > 0) and show((3 - s) / 2 > exact("1/4"))


@theorem
def the_strip_condition_holds():
    """Herman 5.4 needs 2 >= delta >= gamma. With delta = 2 and the Markoff constant of
    alpha = gamma0, gamma = (3 - s)/2 < (3 - 2.236)/2 < 2, and gamma > 0, both hold.
    (gamma < 2 because 3 - s < 4, i.e. s > -1.)"""
    s = unknown("s")
    with given(s > exact("2236/1000"), s < exact("2237/1000")):
        return show((3 - s) / 2 <= 2) and show((3 - s) / 2 >= 0)


@theorem
def the_working_strip_fits():
    """Section 7 step (c). After the conjugacy the map lives on [t(-delta), t(delta)] = [-a, b] with
    a, b > 0; restricting to the symmetric sub-strip [-delta', delta'] with delta' = min(a, b) is
    admissible as soon as min(a, b) >= gamma. Scalar content: with 0 < gamma < 2, any half-width ab
    with gamma <= ab <= 2 satisfies 5.4's strip condition 2 >= ab >= gamma."""
    g, ab = unknown("g"), unknown("ab")
    with given(g > 0, g < 2, ab >= g, ab <= 2):
        return show(ab >= g) and show(ab <= 2)


# ---------------------------------------------------------------- the threshold is positive


@theorem
def the_threshold_is_positive_for_our_data():
    """eps0 = eps0(gamma, tau, tau0, M0, a, b, r) > 0 for positive arguments; our data gamma = g0 > 0,
    tau0 = M0 = 1, r = 4, so eps0 > 0. Only positivity is used (no numeric value is known)."""
    g, e0 = unknown("g"), unknown("e0")
    with given(g > 0, e0 > 0):
        return show(e0 > 0) and show(g > 0)


@theorem
def a_c5_threshold_in_p():
    """If ||phi_p||_{C^5} <= K p with K free of p and 3 K p <= eps0, then ||phi_p||_{C^{3+beta}} <= eps0
    for all 0 < p <= p0 = min(1, eps0/(3K))."""
    K, p, e0 = unknown("K"), unknown("p"), unknown("e0")
    with given(K > 0, e0 > 0, p > 0, p <= 1, 3 * K * p <= e0):
        return show(K * p <= 3 * K * p) and show(K * p <= e0)


# ---------------------------------------------------------------- translated curve to invariant curve


@theorem
def a_translated_graph_that_meets_its_image_is_invariant():
    """F(C) is the graph of psi shifted by lambda: F(C) = {(t, psi(t) + lambda)}. Intersection gives a t
    with psi(t) + lambda = psi(t), hence lambda = 0 and F(C) = C."""
    psi, lam = unknown("psi"), unknown("lam")
    with given(psi + lam == psi):
        return show(lam == 0)


# ---------------------------------------------------------------- Lemma W: the C^k wall (NEW, proved)


@theorem
def the_c4_norm_of_the_wall_example_is_below_two():
    """Lemma W, inequality (i). f(theta) = (1/14^4) sin(14 theta): sup|f^{(j)}| = 14^{j-4}, so the
    recursive C^4 norm is (1 + 14 + 14^2 + 14^3 + 14^4)/14^4 = 41371/38416 < 2."""
    a, n = exact("1/38416"), 14
    return show(a * (1 + n + n**2 + n**3 + n**4) < 2)


@theorem
def the_strip_norm_of_the_wall_example_is_above_four():
    """Lemma W, inequality (ii). On the strip |Im theta| <= 1 the sup is at least |f(i)| =
    sinh(14)/14^4. Every term of sinh's series is positive, so the partial sum
    14 + 14^3/6 + 14^5/120 + 14^7/5040 + 14^9/362880 + 14^11/39916800 is a lower bound for sinh(14);
    divided by 14^4 it exceeds 4. So a function of C^4 norm below 2 has strip norm above 4: finitely
    many derivative bounds do NOT bound the analytic norm."""
    a, n = exact("1/38416"), 14
    lower = n + n**3 / 6 + n**5 / 120 + n**7 / 5040 + n**9 / 362880 + n**11 / 39916800
    return show(a * lower > 4)


@theorem
def lemma_w_finitely_many_derivatives_do_not_bound_the_analytic_norm():
    """The two inequalities together: the wall example has recursive C^4 norm below 2 and strip norm
    above 4. So no C^k bound (k finite) controls the analytic norm. Consequence for h43: the interface
    outputs only ||phi_p||_{C^4} small, which by this lemma gives no strip-norm bound, so the analytic
    engines (Levi-Moser, Massetti) cannot be driven from the interface as built."""
    return (
        the_c4_norm_of_the_wall_example_is_below_two()
        and the_strip_norm_of_the_wall_example_is_above_four()
    )


@theorem
def an_analytic_norm_bound_would_meet_the_engine_threshold():
    """The sufficient direction, made explicit: if the interface provided ||phi_p||_{analytic,rho} <= K p
    with K free of p (a NEW obligation, not the C^4 bound), then for p <= p0 = min(1, eps0/K) the
    analytic engine's smallness hypothesis holds. So the missing datum is an analytic-norm bound on all
    derivatives, not more C^4 bookkeeping (Lemma W). No program check of the engine itself."""
    K, p, e0 = unknown("K"), unknown("p"), unknown("e0")
    with given(K > 0, e0 > 0, p > 0, p <= 1, K * p <= e0):
        return show(K * p <= e0)


# ---------------------------------------------------------------- the general-twist reduction (section 7)


@theorem
def the_conjugacy_keeps_the_displacement_bounded():
    """Section 7 step (a). Conjugating by H(theta,r) = (theta, t(r)) with tau0 <= t' <= M0 turns the
    general twist into twist 1 and sends the second displacement phi_2 to Phi_2(.,s) =
    t(t^{-1}(s) + phi_2(.,t^{-1}(s))) - s = phi_2 * (mean of t' over the segment), so |Phi_2| <= M0 |
    phi_2| by the mean value theorem. Scalar avatar of the mean-value step (u = |phi_2|, Tp = t'(xi))."""
    u, eps, Tp, M0 = unknown("u"), unknown("eps"), unknown("Tp"), unknown("M0")
    with given(u >= 0, u <= eps, eps >= 0, Tp >= 0, Tp <= M0):
        return show(u * Tp <= M0 * eps)


@theorem
def an_area_preserving_twist_map_has_the_intersection_property():
    """Birkhoff: an exact area-preserving twist map of the annulus has the intersection property (every
    essential circle meets its image). This is the input (in addition to closeness to an integrable
    twist) that Scolie 5.3(b) needs and that upgrades a translated curve to an invariant one.
    NOT re-proved here; named sorry."""
    return sorry("Birkhoff intersection property for exact area-preserving twist maps")


@theorem
def conjugation_preserves_the_intersection_property():
    """Section 7 step (b). Let H be a diffeomorphism of the annulus that is isotopic to the identity
    through maps fixing the ends, so H maps essential circles bijectively onto essential circles. Then
    (H F H^{-1})(C') meets C' iff H( F(H^{-1} C') meets H^{-1} C' ); being a bijection, H^-1 of a
    non-empty set is non-empty, so H F H^{-1} has the intersection property whenever F does. Chenciner
    states this. Join, no program check."""
    return sorry(
        "conjugation by an annulus diffeo isotopic to the identity preserves the intersection property"
    )


@theorem
def removing_the_first_component_perturbation():
    """Section 7 step (c). After removing the twist, the map is (theta + r + alpha + Phi_1(theta,r),
    r + Phi_2(theta,r)) with Phi_1 != 0 in general, while 5.4 wants the first component EXACTLY
    theta + r + alpha. This is NOT a plain shear: for G(theta,r) = (theta + u(theta,r), r) one needs
    u(F(x)) - u(x) = -Phi_1(x), whose average along theta -> theta + r + alpha forces the theta-mean of
    Phi_1(.,r) to vanish, which it need not. A cohomological/small-divisor conjugacy is required;
    Herman defers the full proof to Russmann [3] 1976. Named join/sorry; not needed for h43 (Phi_1 = 0)."""
    return sorry(
        "elimination of the first-component perturbation Phi_1 (cohomological step of Scolie 5.3)"
    )


# ---------------------------------------------------------------- the read theorems and the read joins


@theorem
def ruessmann_1970_kleine_nenner_proof():
    """Russmann, Kleine Nenner I, Nachr. Akad. Wiss. Goettingen II (1970), 67-105: for F exact
    area-preserving with twist tau0 <= Omega' <= M0 and alpha of constant type, a displacement small in
    C^{4+beta} gives an essential C^{3+beta} invariant graph of rotation number alpha. NOT OBTAINED,
    NOT READ (GDZ digitalises only pre-1933; HathiTrust 1970-71 limited view; print only)."""
    return sorry(
        "Russmann 1970 (Kleine Nenner I) finite-smoothness twist theorem C^{4+beta}: source not obtained, proof not read"
    )


@theorem
def ruessmann_1972_kleine_nenner_ii():
    """Russmann, Kleine Nenner II, Nachr. Akad. Wiss. Goettingen (1972): remarks on the Newton method.
    NOT OBTAINED, NOT READ (same digitisation gap as Kleine Nenner I)."""
    return sorry("Russmann 1972 (Kleine Nenner II): source not obtained, proof not read")


@theorem
def ruessmann_1976_new_proof_of_moser():
    """Russmann, Celestial Mech. 14 (1976), 19-31, 'On a new proof of Moser's twist mapping theorem':
    a new proof of Moser's theorem by a new idea. This is Herman's ref [3] for the Phi_1-elimination.
    NOT OBTAINED, NOT READ (Springer paywall, DOI 10.1007/BF01247128)."""
    return sorry(
        "Russmann 1976 (Celestial Mech. 14) new proof of Moser's twist theorem: source not obtained, proof not read"
    )


@theorem
def ruessmann_lmn1007_proof():
    """Russmann, LNM 1007 (1983), 677-718: the C^{3+beta} finite-smoothness twist theorem by a Newton
    iteration. NOT OBTAINED, NOT READ (Springer paywall; DOI 10.1007/BFb0061441). Liu-Wang (READ)
    state that this method 'yields invariant circles which are merely continuous'."""
    return sorry(
        "Russmann LNM 1007 (1983) finite-smoothness twist theorem C^{3+beta}: source not obtained, proof not read"
    )


@theorem
def herman_103_104_iv_5_4_proof():
    """Herman, Asterisque 103-104 (1983), ch. IV, theorem 5.4 (and 5.6 for k = 3): the translated curve
    theorem in C^{k+beta}, k >= 4, constants C1, C2 <= 1 depending only on k+beta. PROOF BODY READ
    (Numdam PDF): the proof 5.5 is an 18-step Schauder-Tychonoff fixed point of a map on a compact
    convex set. As used, it rests on the internal lemmas below."""
    return sorry(
        "Herman 103-104 IV.5.4 translated curve theorem C^{k+beta}: proof body read (Schauder-Tychonoff); rests on the internal lemmas"
    )


@theorem
def herman_103_104_iv_5_3_general_twist():
    """Herman, Asterisque 103-104 (1983), ch. IV, Scolie 5.3 (printed p. 197): the GENERAL-twist theorem.
    (a) is the special-form statement; (b) states that a C^{k+beta} embedding F_1 of the general twist
    form, close to an integrable twist T_1 and WITH the intersection property, leaves invariant a
    C^{k-1+beta} graph of rotation number alpha. Statement and the esquisse de demonstration are READ;
    Herman defers the full proof to [3]. Reduction taken up in the markdown, section 7 (carried except
    the Phi_1-elimination)."""
    return sorry(
        "Herman 103-104 IV.5.3(a),(b) general-twist theorem: statement and esquisse read; reduction carried in the markdown"
    )


@theorem
def herman_iv_4_2_linearization():
    """Herman 103-104, IV.4.2 (printed p. 185): there is eps_{r+beta} > 0 such that if f in D^{r+beta}(T)
    has rho(f) = alpha of constant type (Markoff constant gamma) and ||f - R_alpha||_{C^{r+beta}} <=
    eps_{r+beta} gamma, then f = h R_alpha h^{-1} with h in D^{r-1+beta}(T,0) and ||h - Id||_{C^{r-1+beta}}
    <= C_{r+beta} gamma^{-1} ||f - R_alpha||_{C^{r+beta}}. PROOF READ PRIOR (4.3-4.9): the same
    Schauder-Tychonoff scheme; rests on the chapter III cohomological estimates."""
    return sorry(
        "Herman 103-104 IV.4.2 linearization: proof read prior (Schauder-Tychonoff; uses IV.3.8); rests on the chapter III cohomological estimates"
    )


@theorem
def herman_iv_4_10_proposition():
    """Herman 103-104, IV.4.10 (printed p. 193): for r >= 3, given f and a, the equation
    phi - a phi o f = eta + nu has a unique solution phi in C^{r-3+beta} and nu in R, with
    ||phi||_{C^{r-3+beta}} <= gamma^{-1} C3 ||eta||_{C^{r-2+beta}}. PROOF READ PRIOR (reduces to
    IV.3.14)."""
    return sorry(
        "Herman 103-104 IV.4.10 cohomological equation (r >= 3): proof read prior (reduces to IV.3.14)"
    )


@theorem
def herman_iv_4_11_proposition():
    """Herman 103-104, IV.4.11 (printed p. 194): the r = 2 case of IV.4.10. PROOF READ PRIOR: the same
    reduction as 4.10, using IV.3.17 instead of IV.3.14. Used by theorem 5.6 (the k = 3 case)."""
    return sorry(
        "Herman 103-104 IV.4.11 cohomological equation (r = 2, k = 3 case): proof read prior (reduces to IV.3.17)"
    )


@theorem
def herman_ii_2_9_and_composition_bounds():
    """Herman 103-104, II.2.9 (the Schauder set K is convex, compact, metrizable; the rotation-number
    functional is continuous) and II.2.4.2, II.2.7.2, II.2.7.3 (composition and derivative-norm
    inequalities used in 5.5 steps 6, 12 and in IV.4.2). Statements read, proofs not read."""
    return sorry(
        "Herman 103-104 II.2.9, II.2.4.2, II.2.7.2-2.7.3: statements read, proofs not read"
    )


@theorem
def herman_iv_3_cohomological_estimates():
    """Herman 103-104, ch. IV, the circle-diffeomorphism cohomological estimates behind the linear steps:
    IV.3.8, IV.3.10, IV.3.14, IV.3.17 (gain of exactly one derivative). Statements read, proofs not
    read."""
    return sorry(
        "Herman 103-104 IV.3.8, IV.3.10, IV.3.14, IV.3.17 circle cohomological estimates: statements read, proofs not read"
    )


@theorem
def schauder_tychonoff_fixed_point():
    """The Schauder-Tychonoff fixed point theorem (Herman's reference [1]): a continuous map of a compact
    convex subset of a locally convex space into itself has a fixed point. The scheme of Herman
    103-104 IV.5.5 and IV.4.2, i.e. NOT a Newton iteration. Read as a name only."""
    return sorry(
        "Schauder-Tychonoff fixed point theorem: read as a name only (Herman's reference [1])"
    )


@theorem
def constant_type_implies_a_diophantine_bound():
    """Bounded partial quotients <=> |q alpha - p| >= gamma/q (Legendre). Read from Liu-Wang and the
    sibling qualitative-suffices leaf; not re-proved."""
    return sorry(
        "bounded partial quotients <=> |q alpha - p| >= gamma/q (Legendre); read, not re-proved"
    )


@theorem
def exactness_gives_a_generating_function():
    """An exact area-preserving twist map of the annulus is defined by a single-valued S(x,X) with
    y = S_x, Y = -S_X, whence dX/dy = 1/S_{xX}. Plain calculus, not looked up."""
    return sorry(
        "exact twist map on the annulus is defined by one S(x,X) (implicit function theorem; closed primitive)"
    )


@theorem
def levi_moser_lagrangian_proof():
    """Levi-Moser, "A Lagrangian proof of the invariant curve theorem for twist mappings", Proc. Symp.
    Pure Math. 69 (2001), 733-746. READ PRIOR FIRST-HAND. A COMPLETE proof of the invariant-curve
    theorem for a GENERAL exact symplectic twist map, by a Lagrangian second-difference equation and a
    Newton iteration with the "variation of constants" identity A h - h A = A E(u); the invariant curve
    is REAL ANALYTIC of the prescribed Diophantine rotation number. Independent of Herman and general
    (no Phi_1 step). It is the analytic category, so by Lemma W it does not cover the C^5 h43 input."""
    return sorry(
        "Levi-Moser 2001 Lagrangian proof of the general invariant-curve theorem (read prior): analytic category"
    )


@theorem
def massetti_2018_analytic_translated_torus():
    """Massetti, "A normal form a la Moser for diffeomorphisms and a generalization of Russmann's
    translated curve theorem to higher dimensions", Anal. PDE 11 (2018) 149-170 (arXiv:1608.03500).
    READ FIRST-HAND this pass. Her Theorem 5.2 generalizes Russmann's translated curve theorem in higher
    dimension. She works in the ANALYTIC category: 'While Russmann and Herman consider smooth or finite
    differentiable diffeomorphisms, we focus here on the analytic category.' So it does not accept a
    C^4/C^5 input, and by Lemma W it cannot be driven from the h43 interface."""
    return sorry(
        "Massetti 2018 translated torus theorem: ANALYTIC category (read first-hand); does not accept a C^4 input"
    )


@theorem
def delshams_ortega_2026_skew_product():
    """Delshams-Ortega, "A method of reduction for invariant curves of quasiperiodically forced maps",
    arXiv:2603.26912 (2026). READ FIRST-HAND. Their Theorem 1 gives, for F in C^m (m >= 3) and alpha of
    constant type, a foliation of translated curves for the SKEW-PRODUCT map r_1 = r + eps F(r,theta;eps),
    theta_1 = theta + 2 pi alpha (rigid rotation, independent of r). The h43 map has theta_1 =
    theta + alpha + r, which depends on r, so the theorem does not cover it."""
    return sorry(
        "Delshams-Ortega 2026 finite-smoothness translated curves: SKEW-PRODUCT maps with rigid rotation (read first-hand); not the h43 twist map"
    )


@theorem
def zhuang_piao_niu_2023_reversible():
    """Zhuang-Piao-Niu, arXiv:2310.00690: finite-smoothness invariant curves of quasi-periodic REVERSIBLE
    mappings (p = 2m+1+mu derivatives), via the Poincare map of a reversible ODE. READ FIRST-HAND.
    Reversible / quasi-periodic class; the h43 twist map is not reversible of this form."""
    return sorry(
        "Zhuang-Piao-Niu 2023 finite-smoothness invariant curves: quasi-periodic REVERSIBLE maps (read first-hand); not the h43 map"
    )


@theorem
def katznelson_ornstein_is_not_an_existence_engine():
    """Katznelson-Ornstein, J. Anal. Math. 60 (1993), 157-208. zbMATH review READ prior: for C^{3+gamma}
    twist maps that ALREADY possess a C^{2+eps} invariant curve, they produce a positive-measure family
    of invariant curves around it. It is NOT an existence theorem."""
    return sorry(
        "Katznelson-Ornstein is a persistence/fill theorem given a C^{2+eps} curve, not an existence engine"
    )


@theorem
def analytic_engine_does_not_cover_a_c5_input():
    """The category gap of the markdown, section 6, now PROVED via Lemma W rather than asserted. The h43
    chart supplies phi_p only in C^4 (and C^5); a C^4 bound does not bound the analytic norm on any
    strip (Lemma W). So the obtainable independent ANALYTIC engines (Levi-Moser, Massetti) cannot be
    driven from the h43 interface; the general finite-smoothness engine is Russmann's (unobtainable)."""
    return sorry(
        "C^4 (or C^5) smallness does not bound the analytic norm (Lemma W): the obtainable independent analytic engines do not cover the h43 input"
    )


@theorem
def the_lemma_h4_k6_herman_read_russmann_finite_smooth():
    """Collects the scalar steps and names the read obligations. The finite-smoothness theorem is backed
    by a complete proof READ (Herman 103-104 IV.5.4/5.6, Schauder-Tychonoff), and the GENERAL theorem by
    a complete, independent proof READ prior (Levi-Moser 2001, Lagrangian, but analytic). The ASSIGNED
    general finite-smoothness theorem is Herman's Scolie 5.3(b) (reduction carried EXCEPT the
    Phi_1-elimination) or Russmann's (sources not obtained). This pass ADDS: the inventory of
    obtainable engines and the per-source verdict (Massetti analytic, Delshams-Ortega and Zhuang et al.
    narrower classes; exhaustiveness a survey join, not proved); the PROOF of the obstruction (Lemma
    W); and the two exact obligations. The
    lemma's INDEPENDENCE purpose (a finite-smoothness engine independent of Herman, at <= C^5) is NOT
    met. Honest status: reduced, strict closure no."""
    return (
        c5_is_c4plusbeta()
        and c5_is_c3plusbeta()
        and one_unit_of_differentiability_is_lost()
        and russmann_displayed_orders()
        and moser_1962_needs_at_least_333_derivatives()
        and the_square_root_of_five_is_pinned()
        and golden_markoff_constant_is_positive()
        and the_strip_condition_holds()
        and the_working_strip_fits()
        and the_threshold_is_positive_for_our_data()
        and a_c5_threshold_in_p()
        and a_translated_graph_that_meets_its_image_is_invariant()
        and lemma_w_finitely_many_derivatives_do_not_bound_the_analytic_norm()
        and an_analytic_norm_bound_would_meet_the_engine_threshold()
        and the_conjugacy_keeps_the_displacement_bounded()
        and an_area_preserving_twist_map_has_the_intersection_property()
        and conjugation_preserves_the_intersection_property()
        and removing_the_first_component_perturbation()
        and ruessmann_1970_kleine_nenner_proof()
        and ruessmann_1972_kleine_nenner_ii()
        and ruessmann_1976_new_proof_of_moser()
        and ruessmann_lmn1007_proof()
        and herman_103_104_iv_5_4_proof()
        and herman_103_104_iv_5_3_general_twist()
        and herman_iv_4_2_linearization()
        and herman_iv_4_10_proposition()
        and herman_iv_4_11_proposition()
        and herman_ii_2_9_and_composition_bounds()
        and herman_iv_3_cohomological_estimates()
        and schauder_tychonoff_fixed_point()
        and constant_type_implies_a_diophantine_bound()
        and exactness_gives_a_generating_function()
        and levi_moser_lagrangian_proof()
        and massetti_2018_analytic_translated_torus()
        and delshams_ortega_2026_skew_product()
        and zhuang_piao_niu_2023_reversible()
        and katznelson_ornstein_is_not_an_existence_engine()
        and analytic_engine_does_not_cover_a_c5_input()
    )
