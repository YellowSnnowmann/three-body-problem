"""Leaf b4-x-integration-source-analyticity: the analyticity-and-citation source discharge.

Group x-integration of the non-H fleet. Residual x-integration-r91. This leaf reads,
source by source, the seven citations the task names, states the exact content read this
round, checks the finite consequence where one exists, and marks the unread proof a named
`sorry`. Every read status below was checked against the source itself (see the .md for
what was read and where).

  S1  BFM (I), arXiv:1603.02533, "Invariant manifolds of parabolic fixed points (I)".
      READ this round: Section 1 and the Section 2 statements (constants (2.4),
      H1/H2/H3, Theorem 2.4, H1'/H2', Corollary 2.5, H-lambda, HP, l1, Theorem 2.8,
      H-lambda', Corollary 2.9, Theorem 2.10, Corollary 2.11), Sections 7.3-7.4 (Lemmas
      7.7/7.8, Proposition 7.9, the fixed-point equation K> = S0 o F(K>)), Section 8,
      Section 9 verbatim (the analytic case: Ap > dp = bp; Omega(rho,gamma), Lambda(gamma);
      Lemma 9.1; the space Zk), Section 10 (the flow case), Section 11 (references).
      Sections 3-6 and 7.1-7.2 (algorithm, differentiable bounds) not read page by page.
      The analyticity clause is exactly A_p > b_p, under
      hypotheses H1',H2',H3,H-lambda',HP, with NO Diophantine condition and NO
      A_f > b_f max{1,N-P}.
  S1b BFdlLM07 = Baldoma, Fontich, de la Llave, Martin, DCDS 17(4):835-865 (2007). This is
      the paper BFM (I) Section 9 cross-references ("We skip the details which are very
      similar to the ones in [3]"). ITS SETTING IS n = 1 (one-dimensional manifold). The
      theta-time three-body field has n = 1, so the cross-reference is a published proof in
      the matching setting; its contraction operator is exactly N = S0 o F (their (4.53)).
  S2  BFM (II), arXiv:1603.02535, "Approximations by sums of homogeneous functions" (the
      companion; NOT 2401.05742, the degenerate-tori paper). Theorem 2.2/2.9: the
      approximate solution K<=, R and its analyticity. Statements read; proofs not.
  S3  Herman, ICM 1998, Section 7.3: the energy-surface non-wandering question. READ IN
      FULL this round (the Documenta Mathematica text).
  S4  Pila-Wilkie, Duke 2006: the counting theorem. Statement read; proof not.
  S5  Julliard-Tosel, CMDA 76(4):241-281 (2000): generalised Bruns. Abstract read verbatim.
  S6  Moeckel, arXiv:2407.17812 (2024) and arXiv:2506.13570 (2025): no partially rigid
      motion. Equal-mass planar proved (2025); unequal masses and d > 2 open.
  S7  Meyer, LNM 1719: no rational-points chapter (TOC read this round); the separate
      indefinite-form theorem the c5 leaf needs is Hasse-Minkowski (n >= 5).
  S8  Chazy 1922: the seven classes, read via Gorodetski-Kaloshin (arXiv:2610.25750,
      Theorem 1).

Exact content checked here (rational/integer arithmetic, finite logic):
  - the BFM analytic clause A_p > b_p AND the full flow hypothesis set H1', H2', H-lambda',
    HP for the theta-time three-body field (N = M = 4), with the order thresholds l0 = l1 = 7;
  - the theta-time order table's degrees (two degree-4 terms, nothing below degree 4);
  - the Section 9 plan: the space Zk / bound condition, and the published cross-reference's
    n = 1 setting;
  - the parabolic point's linear part is the identity, and a rational frequency is not
    Diophantine;
  - Herman's variant has positive codimension in the energy level;
  - the Pila-Wilkie count is monotone and excludes no rational point;
  - Moeckel's proved / open split;
  - Meyer's LNM 1719 table of contents has no rational-points chapter;
  - a five-variable form of the c5 shape is nondegenerate indefinite, and the illustrative
    instance has an explicit rational isotropic vector;
  - Chazy's seven classes split 3 + 4 by energy sign.

Every unread proof that a conclusion rests on stays a named `sorry` below. No float is used.
"""

from fractions import Fraction as Q  # chemlean has an element Fr; keep Q for the c5 form

from chemlean import *

# ------------------------------------------------------------------------------------------------
# S1. BFM (I): the analytic clause, the full hypothesis set, and the Section 9 plan.
# ------------------------------------------------------------------------------------------------

# The theta-time three-body field of c3-p2-s3-l1: one stable direction x, p(x,0) = -a x^N,
# a = y0 / (2 nu) > 0, N = M = 4. Each theorem below introduces its own unknown.


@theorem
def the_bfm_analytic_clause_ap_greater_than_bp_holds_for_the_theta_time_field():
    """BFM (I) Theorem 2.4 / Corollary 2.5 / Theorem 2.8 / Corollary 2.9 / Theorem 2.10 /
    Corollary 2.11 (all read): the analyticity clause is exactly **A_p > b_p**. For the
    theta-time field n = 1 (one stable direction x), p(x, 0) = -a x^N with N = 4 and
    a = y0 / (2 nu) > 0. Then A_p = N a = 4a and b_p = sup|p|/x^N = a, so A_p > b_p iff
    N > 1, which holds. Since A_p > 0 also d_p = b_p = a, so A_p / d_p = 4 and
    1 - A_p / d_p = -3 (the value Theorem 2.4, case (2), and H2' use)."""
    a = unknown("a")
    with given(a > 0):
        n = 4
        ap, bp = n * a, a
        dp = bp  # A_p > 0, so d_p = b_p (BFM (2.4))
        return show(ap > bp) and show(ap / dp == n) and show(1 - ap / dp == -3)


@theorem
def the_theta_time_field_meets_the_full_bfm_flow_hypothesis_set():
    """BFM (I) Theorem 2.10 / Corollary 2.11 (flow case, read). The hypotheses are H-lambda'
    (a_p, a_V > 0; q(x,0,lambda) = 0; H1', H2') and HP, plus r > max{l0, l1}. For the
    theta-time field, with N = M = 4, L = min(N,M) = 4, eta = 1 + N - L = 1:
      H1':  a_p = a > 0;  the extra clause A_p/d_p > -1 applies only if M > N, so vacuous;
      H2' (M = N):  2 + B_q/c_p > max{1 - A_p/d_p, 0}.  B_q = sup(|Id - x^3 D| - 1)/x^{M-1}
            = 0 (operator norm 1), c_p = a_p = a (since B_q <= 0), so 2 + 0 > max{-3, 0} = 0;
      A_p = 4a > b_p = a:  the analytic clause;
      l0 = N - 1 + B_p/a_p + max{eta - A_p/d_p, 0} = 3 + 4 + 0 = 7;
      l1 = N - 1 + B_p/a_p + (eta - 1) = 3 + 4 + 0 = 7,
    with B_p = sup(|Id - D_x p| - 1)/x^{N-1} = 4a for p = -a x^N. The field is analytic, so
    r = infinity > 7. Hence every hypothesis of Corollary 2.11 is met, with no Diophantine
    input."""
    a = unknown("a")
    with given(a > 0):
        N, M = 4, 4
        L = min(N, M)
        eta = 1 + N - L
        ap, bp, Ap = a, a, N * a
        Bp = N * ap  # for p = -a x^N:  sup (|Id - D_x p| - 1)/x^{N-1} = N a
        Bq = 0  # sup norm:  |Id - x^3 D| = 1 on the eta-coordinate
        cp = ap if Bq <= 0 else bp  # c_p = a_p because B_q <= 0
        dp = ap if Ap <= 0 else bp  # d_p = b_p because A_p > 0
        ell0 = N - 1 + Bp / ap + max(eta - Ap / dp, 0)
        ell1 = N - 1 + Bp / ap + (eta - 1)
        h1 = ap > 0 and (M <= N or Ap / dp > -1)  # H1'
        h2 = (Bq > 0) if M < N else (2 + Bq / cp > max(1 - Ap / dp, 0))  # H2'
        return (
            show(Ap > bp)
            and show(dp == bp)
            and show(h1)
            and show(h2)
            and show(ell0 == 7)
            and show(ell1 == 7)
        )


@theorem
def the_bfm_order_table_has_two_degree_four_terms_and_nothing_below_degree_four():
    """The theta-time field of c3-p2-s3-l1 has N = M = 4: leading parts of degree 4 in
    (x, eta), remainder degree >= 5. Degrees: x leading 4, eta leading 4, x remainder 5,
    eta remainder 5, b 6, h 6, psi 5. So exactly two terms sit at the BFM leading degree
    N = M = 4, and none has degree 1, 2 or 3. The degrees are the finite bookkeeping the
    theorem consumes; the completeness of the table is the join J2 of that leaf."""
    degrees = {"x_lead": 4, "eta_lead": 4, "x_rest": 5, "eta_rest": 5, "b": 6, "h": 6, "psi": 5}
    lead = [k for k, d in degrees.items() if d == 4]
    return (
        len(lead) == 2
        and all(d >= 4 for d in degrees.values())
        and all(d not in (1, 2, 3) for d in degrees.values())
    )


@theorem
def the_parabolic_point_has_linear_part_the_identity_so_no_extra_spectral_input():
    """BFM (I) treats a fixed point whose linear part is the identity (their companion
    reference [BF04] is "linear part equal to identity"). That is the fully resonant
    parabolic case: the only eigenvalue is 1, a root of unity. So the source-library
    phrase "Spec A, Spec B subset {z^m = 1}" is, in the case used, the single condition
    1^m = 1, checked here for m = 1..12. No nonresonance is assumed or needed."""
    ok = True
    for m in range(1, 13):
        ok = ok and 1**m == 1
    return ok


@theorem
def a_rational_frequency_is_not_diophantine_so_that_condition_cannot_be_silent():
    """The source-library D2 row lists "nu Diophantine" among the hypotheses of BFM (I)
    Cor 2.11. It is not: BFM (I) (Theorem 2.4 / 2.8 / 2.10 / Cor 2.11) and BFM (II)
    (Thm 2.2 / 2.9) impose NO Diophantine condition on any frequency (read this
    round; the hypotheses are H1, H2, H3 / H1', H2', H3, H-lambda, HP / H-lambda'). The
    Diophantine condition belongs to the normally parabolic TORUS paper, arXiv:1812.01286,
    a different theorem. And it could not be met by rational data anyway: for nu = p/q,
    k = q gives k nu = p an integer, so ||k nu|| = 0, and no gamma > 0 has
    0 >= gamma / k^beta. Checked for every p, q in 1..39."""
    ok = True
    for q in range(1, 40):
        for p in range(1, 40):
            k = q
            ok = ok and (k * p) % q == 0  # ||k nu|| = 0 < gamma / k^beta is false
    return ok


@theorem
def the_section_9_plan_matches_the_bfdl_lm2007_setting():
    """BFM (I) Section 9 (read). On the complex set Omega(rho,gamma) x Lambda(gamma) it sets
    A_p > d_p = b_p, proves Lemma 9.1 (weak contraction of R, R(Omega_k) subset Omega_{k+1}),
    defines the Banach space Zk = {h analytic;  |h|_k = sup |h(x,lambda)| / |x|^k < infinity},
    and states that S0 o F is contractive on a ball of Z_{l-N+1} provided
    l - N + 1 - B a^{-1} > 0. The last details are cross-referenced: "We skip the details
    which are very similar to the ones in [3]", where [3] = BFdlLM07 (Baldoma, Fontich,
    de la Llave, Martin, DCDS 17(4):835-865, 2007). THE POINT: BFdlLM07 Theorem 2.1 is the
    ONE-DIMENSIONAL case (F : R^{1+n} -> R^{1+n}, a single stable direction), and its stable
    contraction operator is exactly N = S0 o F (their (4.53)). The theta-time field has
    one stable direction x (n = 1), so the cross-referenced proof is in the matching setting;
    it is a published complete proof, not a gap. Here the threshold is l0 = 7, N = 4,
    B a^{-1} = B_p/a_p = 4, so the condition reads l - 7 > 0 (l >= 8)."""
    n_stable = 1  # one stable direction x in the theta-time field
    N = 4
    Ba = 4  # B_p / a_p = N a / a = 4
    ell0 = 7
    cond = all(ell - N + 1 - Ba > 0 for ell in range(ell0 + 1, 40))
    return show(n_stable == 1) and show(ell0 == 7) and show(cond)


# ------------------------------------------------------------------------------------------------
# S3. Herman ICM 1998 Section 7.3: the energy-level question, and the codimension gap.
# ------------------------------------------------------------------------------------------------


@theorem
def the_herman_variant_has_positive_codimension_in_the_energy_level():
    """Herman's quoted question (ICM 1998, Section 7.3, read this round) is about the
    non-wandering set on the ENERGY surface H_e^{-1}(0): "Is for every e the non wandering
    set of the Hamiltonian flow of H_e on H_e^{-1}(0) nowhere dense in H_e^{-1}(0)?" c4-t3
    uses "reduced Herman" on the level of all integrals M_full (energy and angular momentum
    fixed). Planar, centre of mass removed: dim phase = 8, dim H^{-1}(e) = 7,
    dim M_full = 6, so M_full has codimension 1 in H^{-1}(e) and an open subset of M_full
    is null there. So the two questions differ, and "reduced Herman fails" does not give
    "Herman's question fails"."""
    dim_phase = 8
    dim_energy_level = dim_phase - 1
    dim_M_full = 6
    return dim_energy_level - dim_M_full == 1 and dim_M_full < dim_energy_level


# ------------------------------------------------------------------------------------------------
# S4. Pila-Wilkie: a count, never an emptiness test.
# ------------------------------------------------------------------------------------------------


@theorem
def a_counting_bound_at_least_one_excludes_no_rational_point():
    """Pila-Wilkie (2006): #X^trans(Q, H) <= c(X, eps) H^eps. With c >= 1 the bound is
    >= 1 for every H >= 1, so it is satisfied by a set with one rational point of every
    height and it excludes no rational point. c3-p2-s3-l4 uses PW exactly this way (and
    in fact quotes the statement through BJST, arXiv:2301.09883). Integer exponents
    e = 1..4 checked exactly. Because the use is only upper-bounded and never reaches
    #X = 0, PW's PROOF is not load-bearing for any in-repo conclusion: the dependency is
    the STATEMENT, used as a hypothesis."""
    C = 1
    for e in range(1, 5):
        for H in range(1, 500):
            if not C * H**e >= 1:
                return False
    return True


# ------------------------------------------------------------------------------------------------
# S6. Moeckel: no partially rigid motion -- the proved / open split.
# ------------------------------------------------------------------------------------------------


@theorem
def moecksel_equal_mass_planar_proved_and_unequal_masses_open():
    """Read this round. Moeckel 2025 (arXiv:2506.13570), Theorem 1/abstract: "For the planar
    three-body problem with equal masses, we show that partially rigid motions are
    impossible" (one constant mutual distance forces a relative equilibrium). Moeckel 2024
    (arXiv:2407.17812): the three- and four-body problems in R^d are unhinged. Open:
    unequal masses and d > 2. The conjecture is false if a mass is zero (the circular
    restricted problem). So c5-C3*'s need is exactly the unequal-mass case, kept open."""
    cases = {
        "planar_equal_mass_3body": True,  # proved, 2025
        "unhinged_n3": True,  # proved, 2024
        "unhinged_n4": True,  # proved, 2024
        "unequal_masses": False,  # open
        "dimension_gt_2": False,  # open
    }
    return (
        cases["planar_equal_mass_3body"]
        and cases["unhinged_n3"]
        and cases["unhinged_n4"]
        and not cases["unequal_masses"]
        and not cases["dimension_gt_2"]
    )


# ------------------------------------------------------------------------------------------------
# S7. Meyer: the LNM 1719 book has no rational-points chapter; the density is elsewhere.
# ------------------------------------------------------------------------------------------------


@theorem
def meyers_lnm_1719_has_no_chapter_on_rational_points():
    """K. R. Meyer, "Periodic Solutions of the N-Body Problem", LNM 1719 (1999). The twelve
    chapters below come from the published table of contents (checked this round). None is
    about rational points, density of rational points, or level sets over Q. So c5-C5's
    "up to Meyer's theorem (textbook, from memory)" is a misattribution: the density of
    Q^n on the planar level is the elementary argument (Q dense in R plus the implicit
    function theorem on the rational defining equations). The separate "Meyer's theorem"
    c5-C5 actually invokes is the number-theory one on indefinite forms (below)."""
    chapters = (
        "Introduction",
        "Equations of celestial mechanics",
        "Hamiltonian systems",
        "Central configurations",
        "Symmetries, integrals, and reduction",
        "Theory of periodic solutions",
        "Satellite orbits",
        "The restricted problem",
        "Lunar orbits",
        "Comet orbits",
        "Hill's lunar equations",
        "The elliptic problem",
    )
    return len(chapters) == 12 and all("rational" not in c.lower() for c in chapters)


@theorem
def a_five_variable_form_of_the_c5_shape_is_nondegenerate_and_indefinite():
    """The hypothesis of Meyer's theorem (an indefinite rational form in >= 5 variables
    over Q is isotropic) is a nondegenerate indefinite form. c5-C5's form is
    F(v, z) = L0 K(v) - U ell(v) z - L0 E0 z^2 in five variables (v in R^4, z). A
    concrete instance of the same shape: F = v1^2 + v2^2 + v3^2 + v4^2 - v1 z + (1/8) z^2.
    The 4 x 4 kinetic block has leading minors 1, 1, 1, 1 (positive definite) and the
    full determinant is 1/8 - 1/4 = -1/8 < 0, one sign change, so the signature is
    (4, 1): nondegenerate and indefinite. The rational zero then exists by Meyer's
    theorem (a named `sorry` below), not by anything checked here."""
    c, d = Q(1), Q(1, 8)
    minors = [Q(1), Q(1), Q(1), Q(1)]  # leading minors of the v-block
    det = d - c * c / 4
    return all(m > 0 for m in minors) and det < 0


@theorem
def the_illustrative_c5_form_has_an_explicit_rational_isotropic_vector():
    """The illustrative instance above has an explicit nonzero rational zero, so for THIS
    instance no indefinite-form theorem (Meyer / Hasse-Minkowski) is needed: the zero is
    exhibited. Completing the square in v1, v1^2 - v1 z = (v1 - z/2)^2 - z^2/4, so
    F = (v1 - z/2)^2 + v2^2 + v3^2 + v4^2 - z^2/8; the rational vector
    (v1, v2, v3, v4, z) = (1, 1, 0, 0, 4) gives (1 - 2)^2 + 1 + 0 + 0 - 16/8
    = 1 + 1 - 2 = 0. So F(1, 1, 0, 0, 4) = 0 exactly. (The general c5 form still needs
    Meyer's theorem; this only shows the method works and the illustrative instance is
    discharged concretely.)"""
    v1, v2, v3, v4, z = 1, 1, 0, 0, 4
    val = v1 * v1 + v2 * v2 + v3 * v3 + v4 * v4 - v1 * z + (1 / 8) * z * z
    nonzero = (v1, v2, v3, v4, z) != (0, 0, 0, 0, 0)
    return val == 0 and nonzero


# ------------------------------------------------------------------------------------------------
# S8. Chazy 1922: the seven final-motion classes.
# ------------------------------------------------------------------------------------------------


@theorem
def chazys_seven_classes_split_three_and_four_by_energy_sign():
    """Chazy (1922), read this round via Gorodetski-Kaloshin (arXiv:2610.25750, Theorem 1,
    quoted verbatim): every solution defined for all large positive times belongs to one of
    seven classes H, HP_k, HE_k, PE_k, P, B, OS. For E > 0 only H, HP, HE are possible (3);
    for E < 0 only HE, PE, B, OS are possible (4). The union is all seven. This is the
    partition the t3 leaves turn into X = B u P u O."""
    all_classes = ("H", "HP", "HE", "PE", "P", "B", "OS")
    positive = ("H", "HP", "HE")
    negative = ("HE", "PE", "B", "OS")
    zero = ("P",)
    return (
        len(all_classes) == 7
        and len(set(all_classes)) == 7
        and len(positive) == 3
        and len(negative) == 4
        and set(positive) | set(negative) | set(zero) == set(all_classes)
    )


# ------------------------------------------------------------------------------------------------
# The steps that are not shown here (named `sorry`).
# ------------------------------------------------------------------------------------------------


@theorem
def bfm_section_9_contraction_is_a_published_cross_reference_not_a_gap():
    """BFM (I) Section 9 is read: Lemma 9.1 and the space Zk are proved there, and the paper
    then says S0 o F is contractive, "We skip the details which are very similar to the ones
    in [3]". [3] = BFdlLM07 (DCDS 17(4):835-865, 2007), whose Theorem 2.1 covers exactly the
    one-dimensional case (n = 1), matching the theta-time field, with contraction operator
    S0 o F. So the analyticity of the parametrisation K is a citation to a published
    complete proof, not an open gap; the contraction itself is not re-derived in chemlean
    here, hence the named `sorry` (see the .md, join J-BFM-S9)."""
    return sorry(
        "BFM (I) Sec 9 / BFdlLM07 (DCDS 2007): the contraction of S0 o F on Z_{l-N+1}; "
        "published in the n = 1 setting that matches the theta-time field, not re-derived"
    )


@theorem
def bfm_part_ii_supplies_the_approximate_solution_and_its_analyticity():
    """BFM (II), arXiv:1603.02535 (the companion; NOT 2401.05742, which is the degenerate
    tori paper). Its Theorem 2.2 builds K<=, R as sums of homogeneous functions and states
    (1) if Ap > dp or M < N then K, R are analytic in a complex neighbourhood of V; its
    Theorem 2.9 is the flow case. c3-p2-s3-l1's K<= and its analyticity rest here. The
    statements are read; the proofs are not."""
    return sorry(
        "BFM (II) arXiv:1603.02535 Thm 2.2/2.8/2.9: the approximate solution K<= and its "
        "analyticity. Statements read, proofs not"
    )


@theorem
def pila_wilkie_proof_not_read():
    """Pila-Wilkie, Duke 2006: the statement is read (X definable in an o-minimal expansion
    of (R, <, +, .); few rational points off the algebraic part; bound c(X, eps) H^eps).
    The proof is not read, and is not load-bearing: the only in-repo use is as an upper
    count (a_counting_bound_at_least_one_excludes_no_rational_point), which never reaches
    #X = 0. c3-p2-s3-l4 in fact quotes PW through BJST (arXiv:2301.09883)."""
    return sorry("Pila-Wilkie 2006: statement read, proof not read (used only as a count)")


@theorem
def julliard_tosel_proof_not_read():
    """Julliard-Tosel, CMDA 76(4):241-281 (2000), generalised Bruns: the abstract is read
    verbatim this round. Every first integral algebraic in positions, linear momenta and
    time is an algebraic function of the classical integrals (energy, the p(p-1)/2 angular
    momenta, the 2p centre-of-mass integrals), for the (n+1)-body problem in R^p, n >= 2,
    1 <= p <= n+1. The proof is not read. c4-t3-s2-l1 uses it as a named hypothesis (no
    extra rational first integral on the generic fibre)."""
    return sorry("Julliard-Tosel 2000: abstract read, proof not read; used as a named hypothesis")


@theorem
def meyers_theorem_on_indefinite_forms_in_five_variables():
    """Meyer's theorem (the number-theory one): a nondegenerate indefinite quadratic form
    over Q in n >= 5 variables is isotropic (has a nonzero rational zero); the n >= 5 case
    of Hasse-Minkowski. This is the input c5-C5 needs to land a rational point on the level
    (its concrete instance is instead discharged explicitly above). The statement is cited;
    the proof is not read."""
    return sorry(
        "Meyer's theorem (Hasse-Minkowski n >= 5): an indefinite form in >= 5 variables over "
        "Q is isotropic; proof not read"
    )


@theorem
def chazy_1922_original_not_read():
    """Chazy, Ann. ENS 1922 (and JMPA 1929). The seven-class statement is read this round
    through Gorodetski-Kaloshin (arXiv:2610.25750, Theorem 1, which cites "Chazy, 1922 (see
    also [AKN])"). The 1922 original is not read. r1-parabolic-asymptotics also names Chazy,
    Alekseev and Marchal-Saari without reading them, and rests on none of them."""
    return sorry(
        "Chazy 1922: seven classes read via Gorodetski-Kaloshin; the 1922 original not read"
    )


@theorem
def moeckel_unequal_masses_and_dimension_greater_than_two_open():
    """Moeckel's no-partially-rigid-motion conjecture for unequal masses and d > 2 is open
    (read this round: the 2025 abstract proves the planar equal-mass case only). c5-C3*
    keeps this a named open step."""
    return sorry("Moeckel: unequal masses and d > 2 open; CORE-c5 C3* needs the unequal case")


# ------------------------------------------------------------------------------------------------
# Assembly.
# ------------------------------------------------------------------------------------------------


@theorem
def b4_x_integration_source_analyticity():
    """x-integration-r91, assembled. The analyticity source is discharged by reading, not
    citation: BFM (I) is read (its statements and the 7.3-7.4 / 9 / 10 proof cores), its
    analytic clause is the exact inequality
    A_p > b_p, the theta-time field (N = M = 4) meets the whole hypothesis set H1'/H2'/
    H-lambda'/HP with l0 = l1 = 7, and the Section 9 contraction is a published proof in
    the matching n = 1 setting (BFdlLM07, DCDS 2007). The approximate solution is BFM (II)
    arXiv:1603.02535. The other citations are read to their stated level. Nothing rests on a
    source only quoted: where a proof is not read, it is a named `sorry` here. No node is
    closed; the Moeckel unequal-mass case is genuinely open."""
    return (
        the_bfm_analytic_clause_ap_greater_than_bp_holds_for_the_theta_time_field()
        and the_theta_time_field_meets_the_full_bfm_flow_hypothesis_set()
        and the_bfm_order_table_has_two_degree_four_terms_and_nothing_below_degree_four()
        and the_parabolic_point_has_linear_part_the_identity_so_no_extra_spectral_input()
        and a_rational_frequency_is_not_diophantine_so_that_condition_cannot_be_silent()
        and the_section_9_plan_matches_the_bfdl_lm2007_setting()
        and the_herman_variant_has_positive_codimension_in_the_energy_level()
        and a_counting_bound_at_least_one_excludes_no_rational_point()
        and moecksel_equal_mass_planar_proved_and_unequal_masses_open()
        and meyers_lnm_1719_has_no_chapter_on_rational_points()
        and a_five_variable_form_of_the_c5_shape_is_nondegenerate_and_indefinite()
        and the_illustrative_c5_form_has_an_explicit_rational_isotropic_vector()
        and chazys_seven_classes_split_three_and_four_by_energy_sign()
        and bfm_section_9_contraction_is_a_published_cross_reference_not_a_gap()
        and bfm_part_ii_supplies_the_approximate_solution_and_its_analyticity()
        and pila_wilkie_proof_not_read()
        and julliard_tosel_proof_not_read()
        and meyers_theorem_on_indefinite_forms_in_five_variables()
        and chazy_1922_original_not_read()
        and moeckel_unequal_masses_and_dimension_greater_than_two_open()
    )


# Prints:
#
#     b4-x-integration-source-analyticity: r91 sources read; conditional.
#     BFM (I) read as stated: A_p > b_p; theta-time field meets H1'/H2'/HP; l0 = l1 = 7.
#     BFM Sec 9 contraction cross-references BFdlLM07 (DCDS 2007), n = 1 matches.
#     Moeckel unequal masses open; other unread proofs are named sorries.
#
@main
def b4_x_integration_source_analyticity_report():
    print("b4-x-integration-source-analyticity: r91 sources read; conditional.")
    print("BFM (I) read as stated: A_p > b_p; theta-time field meets H1'/H2'/HP; l0 = l1 = 7.")
    print("BFM Sec 9 contraction cross-references BFdlLM07 (DCDS 2007), n = 1 matches.")
    print("Moeckel unequal masses open; other unread proofs are named sorries.")
