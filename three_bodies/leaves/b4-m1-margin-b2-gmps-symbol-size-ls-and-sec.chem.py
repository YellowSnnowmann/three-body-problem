"""b4-m1-margin-b2 (escalation): the GMPS symbol-size law (LS) and the corrected SEC.

Group m1-margin (node M1 outside H; residual id m1-margin-r11).  The parent is the M1 route of
LEAF_B.md; CORE-c2-m1.md section 6 states the lemma as
c2-m1-a6-gmps-uniform-control-and-symbol-size.  This leaf supersedes the first b2 leaf.  Three
things changed, one a correction:

  * The two Lemma-11.1 joins of the first leaf become ONE: the flow bounds (203),(204),(209) and the
    exit law (202) are the same theorem, GMPS Lemma 11.1.
  * The corrected SEC is stated for ONE FIXED PAIR.  The repo concavity lemma needs the far body
    pulled by a single pair, so the first leaf's statement "for the far body" is too wide.
  * The obstruction to strict closure is named (section 6 of the .md): chemlean has no rule for the
    solution of the GMPS ODE (55), so the four GMPS facts are necessarily source reads.

The named joins drop from ten to eight.  Nothing here weakens a claim.

SOURCE.  A. Guardia, P. Martin, A. Paradela, T. M. Seara, "Hyperbolic dynamics and oscillatory
motions in the 3 Body Problem", arXiv:2207.14351v1.  Read in full from the local pdftotext copy
/home/ubuntu/gmps-src/gmps.txt (7597 lines).  Sections read line by line for this leaf:
5.1 (McGehee coordinates, r tilde = 2/x^2), 5.2 (Theorem 5.2 normal form, Theorem 5.4(1)),
6.1 (return map, (60)-(67)), 6.2 (Theorem 6.1, Prop 6.4, the paragraph after Theorem 6.5),
10.2 (the change (q,p) = ((x-y)/2,(x+y)/2,z)), 11 (Lemma 11.1, (200)-(209)),
12.2 (Lemma 12.2, (240)-(253)).  Nothing rests on a source only quoted.

WHAT IS CHECKED BELOW (exact arithmetic, no float):
  * the AM-GM dip: on one local passage x = q + p >= 2 sqrt(q p), so r tilde = 2/x^2 <= 1/(2 a q0);
  * the monotone sandwich in the case A = 1/(2 a q0): a bound on the entry q0 becomes a bound in
    the strip edges h^-, h^+ (the general exponents theta_-, theta_+ are the same monotonicity);
  * the crossing scalar core: a concave excursion at the level S1 at both ends stays >= S1;
  * the Archimedes step: unbounded symbol forces unbounded apocentres.

WHAT IS A NAMED JOIN (a `sorry`, read from GMPS or the repo, not machine-checked):
  * gmps_lemma_11_1_flow_bounds_and_exit_law  (GMPS Lemma 11.1: (203),(204),(209) AND (202))
  * gmps_theorem_5_2_normal_form              (GMPS Theorem 5.2 + 10.2: r tilde = 2/x^2, x = q+p+O2)
  * gmps_prop_6_4_strips                      (GMPS Prop 6.4: H_n, h^+-_{1,n} -> 0)
  * gmps_theorem_6_1_conjugacy                (GMPS Theorem 6.1 / 1.4: h o F = sigma o h)
  * increasing_majorant_and_minorant_exist    (elementary real analysis)
  * beyond_S1_the_far_radius_is_strictly_concave  (repo, fact_what_is_left.chem.py)
  * strict_concavity_gives_one_maximum_and_two_crossings  (elementary calculus)
  * LS_symbol_size_and_the_corrected_crossing (the assembly)

Sources read for this leaf: GMPS (read in full); c2-m1-a2, c2-m1-a3, c2-m1-a4, c2-m1-a5,
CORE-c2-m1.md, LEAF_B.md, CONTINUE.md, leaves/README.md, ROUND2.md (read);
b4-m1-margin-b1-gmps-uniform-control-u, b4-m1-margin-b3-gmps-dictionary-and-real-planar-start,
b4-m1-margin-local-08-gmps-control, b4-o-oscillatory-real-gmps-control (read).
"""

from chemlean import *

# --- 1. the McGehee radius on one local passage: the dip is the apocentre scale ---------------

a, q0, q, p, x = (unknown(n) for n in ("a", "q0", "q", "p", "x"))


@theorem
def the_dip_radius_is_the_apocentre_scale():
    """On the local passage q p = a q0 (leading order, GMPS (200) with q' = q(1+O1), p' = -p(1+O1))
    and x = q + p (GMPS section 10.2, (q,p) = ((x-y)/2,(x+y)/2,z)), the McGehee radius
    r tilde = 2/x^2 obeys 2/x^2 <= 1/(2 a q0): the maximum over the passage is at most 1/(2 a q0).

    AM-GM: x = q + p >= 2 sqrt(qp) = 2 sqrt(a q0).  Checked exactly.
    """
    with given(q > 0, p > 0, a > 0, q0 > 0, q * p == a * q0, x == q + p):
        return show(2 / x**2 <= 1 / (2 * a * q0))


@theorem
def the_apocentre_scale_is_attained_at_the_dip():
    """At q = p (the interior minimum of x = q + p) the bound is an equality: x = 2q and
    q^2 = a q0, so 2/x^2 = 1/(2 a q0).  Checked exactly."""
    with given(q > 0, p > 0, a > 0, q0 > 0, q == p, q * p == a * q0, x == q + p):
        return show(2 / x**2 == 1 / (2 * a * q0))


hp, hq, q0b, ab, A_apo = (unknown(n) for n in ("hp", "hq", "q0b", "ab", "A"))


@theorem
def a_power_of_the_entry_passes_to_the_strip_edges():
    """0 < hq <= q0 <= hp and A = 1/(2 a q0) give 1/(2 a hp) <= A <= 1/(2 a hq).  So a two-sided
    bound of the apocentre in the entry q0 becomes a two-sided bound in the strip edges, here in
    the case A = 1/(2 a q0) (power 1): the upper end uses 0 < q0 <= hp, the lower end uses
    0 < hq <= q0.  The general exponents theta_-, theta_+ of section 3.3 are the same
    monotonicity of q0 |-> q0^{-theta}, but this claim does not check them.  Checked exactly."""
    with given(
        hq > 0,
        hp > 0,
        ab > 0,
        q0b > 0,
        hq <= q0b,
        q0b <= hp,
        A_apo * 2 * ab * q0b == 1,
        example=[hq == 1, hp == 1, ab == 1, q0b == 1, A_apo == 1 / 2],
    ):
        low = show(A_apo >= 1 / (2 * ab * hp))
        high = show(A_apo <= 1 / (2 * ab * hq))
    return low and high


# --- 2. the corrected crossing scalar core (the SEC witness) ----------------------------------

R1, R2, Rmid, S1 = (unknown(n) for n in ("R1", "R2", "Rmid", "S1"))


@theorem
def a_strictly_concave_excursion_stays_above_the_level():
    """If R = S1 at both ends of an interval and R is concave there (R(mid) >= (R1 + R2)/2), then
    R >= S1 at the middle.  So a maximal interval with R >= S1 has R = S1 at both ends: both
    crossings of the level exist.  Checked exactly."""
    with given(R1 == S1, R2 == S1, Rmid >= (R1 + R2) / 2):
        return show(Rmid >= S1)


# --- 3. the Archimedes step: unbounded symbol forces unbounded apocentres ---------------------

count = unknown("1 over h n", above=0)
B, c = unknown("B"), unknown("c")


@theorem
def unbounded_symbols_force_unbounded_apocentres():
    """Let the apocentre on the n-th return be A(n) >= c/h(n) = c * count with c > 0, and let
    count = 1/h(n) pass every bound (h(n) -> 0).  If A(n) <= B for every n, then c * count <= B
    for each n; but count passes 2B/c, so c <= 0, a contradiction.  Hence no finite B bounds the
    apocentres (Archimedes).  Checked (`for_each_n`)."""
    if c > 0:
        return for_each_n(
            count,
            c <= 0,
            each=[c * count <= B],
            large=[c * count - 2 * B >= 0],
            example=[c == 1, count == 2, B == 4],
        )
    return show(c <= 0)


# --- 4. the named joins: the analytic content read from GMPS, and the elementary steps --------


@theorem
def gmps_lemma_11_1_flow_bounds_and_exit_law():
    """GMPS Lemma 11.1 (section 11, read).  ONE source theorem carries both halves that LS needs.

    Flow bounds.  In the rescaled time s with dt/ds = (q+p)^{-3} (section 11, before (200)), for
    w = (q0, p0, z0, t0) in V_rho x K x T the solution obeys (203),(204):

        q0 e^{(1-C rho) s} <= q(s) <= q0 e^{(1+C rho) s},
        p0 e^{-(1+C rho) s} <= p(s) <= p0 e^{-(1-C rho) s},

    and the exit time s* to q = a obeys (209), with c_a = C a and C rho < 3/5:

        log(a/q0) / (1 + c_a) <= s* <= log(a/q0) / (1 - c_a).

    Exit law (202).  If w = (q0, a, z0, t0) is in Lambda^-_{a,delta}(K) and Psi_loc(w) =
    (a, p1, z1, t1), then q0^{1+c_a} <= p1 <= q0^{1-c_a}.

    Together.  p0 = a gives q p in [a q0 e^{-2 C rho s}, a q0 e^{2 C rho s}]; with s <= s* and
    beta = 2 C rho / (1 - c_a) this is the two-sided power law

        max_s 2/x(s)^2 in [(1/(2 a q0)) (q0/a)^beta, (1/(2 a q0)) (a/q0)^beta],

    of section 3.1 of the .md, and (202) is section 3.2.  Machine-checked: the AM-GM dip and the
    monotone sandwich in the case A = 1/(2 a q0) (the general exponents are the same monotonicity).
    The flow bound and the exponent law are this ONE join.

    The first b2 leaf split this into two joins (its `...apocentre_is_a_power_of_the_entry_q` and
    its `...entry_q_is_a_power_of_the_strip_coordinate`); both are (202) and (204) of the one
    lemma, so the split double-counted a source theorem."""
    return sorry("GMPS Lemma 11.1: flow bounds (203),(204),(209) AND exit law (202)")


@theorem
def gmps_theorem_5_2_normal_form():
    """GMPS Theorem 5.2 and section 10.2 (read).  The C^N change Phi in Theorem 5.2 sends (x, y)
    to (q, p) = (A (x,y)^T, z, t) + O2(x,y); in section 10.2 the first matrix is made explicit,
    (q, p, z) = ((x - y)/2, (x + y)/2, z), so x = q + p + O2(q, p).  The McGehee radius is
    r tilde = 2/x^2 (section 5.1, "we introduce the classical McGehee coordinates r tilde = 2/x^2").
    On V_rho = {|q|, |p| < rho} the O2 term is at most C (q+p)^2, so the factor (1 + O(rho)) folds
    into the two constants of the power law."""
    return sorry("GMPS Theorem 5.2 + section 10.2: r tilde = 2/x^2 and x = q + p + O2(q,p)")


@theorem
def gmps_prop_6_4_strips():
    """GMPS Proposition 6.4 (section 6.2, read; proof in section 12.2).  There are horizontal
    rectangles

        H_n = {h^-_{1,n}(tau,phi) <= p <= h^+_{1,n}(tau,phi), h^-_{2,n} <= J <= h^+_{2,n}}

    in Q^2_delta, pairwise disjoint, with 0 < h^-_{1,n} <= h^+_{1,n} and
    h^-_{1,n}, h^+_{1,n} -> 0 uniformly in (tau,phi) as n -> infinity.  So the symbol n is the
    p-level of the strip, and
    the strip accumulates on {p = 0} = W^u cap Sigma_2.  H_n -> {p = 0} is also hypothesis H1,
    which Proposition 6.4 verifies for Psi tilde."""
    return sorry("GMPS Prop 6.4: H_n has p in [h^-_{1,n}, h^+_{1,n}], 0 < h^- <= h^+ -> 0")


@theorem
def gmps_theorem_6_1_conjugacy():
    """GMPS Theorem 6.1 and Theorem 1.4 (read).  There is a subset X of Q^2_delta and a
    homeomorphism h : X -> N^Z with h o F = sigma o h.  The k-th coordinate omega_k of h(x) is the
    symbol of the strip H_{omega_k} that contains F^k(x).  So

        p_k = pi_p F^k(x) in [h^-_{1,omega_k}(tau_k, phi_k), h^+_{1,omega_k}(tau_k, phi_k)].

    The paragraph after Theorem 6.5 (read) says, in the paper's words, "the larger the symbol the
    closer the strip is to the invariant manifolds", which is the qualitative half of LS."""
    return sorry("GMPS Theorem 6.1 / 1.4: h : X -> N^Z, h o F = sigma o h, F^k(x) in H_{omega_k}")


@theorem
def increasing_majorant_and_minorant_exist():
    """Elementary.  If h(n) > 0 for every n and h(n) -> 0, then r_-(n) := inf_{m >= n} c/h(m) is
    increasing, r_-(n) <= c/h(n), and r_-(n) -> infinity; and r_+(n) := sup_{m <= n} C/h'(m) is
    increasing, finite for each n, and r_+(n) >= C/h'(n).  So increasing r_-, r_+ : N -> (0, inf)
    with r_-(n) -> infinity exist.  Not expressible in the checker's fragment (an infimum over
    n), so it is a join; it is standard real analysis, no idea from GMPS."""
    return sorry(
        "elementary: an increasing majorant of a sequence tending to infinity, and a minorant"
    )


@theorem
def beyond_S1_the_far_radius_is_strictly_concave():
    """Repo lemma (fact_what_is_left.chem.py, read; c2-m1-a2 section 4.4).  WHILE THE SAME PAIR
    {0,1} IS THE NEAREST ONE, for R >= S1 = max(8 rho, 2 C / K) the pull of that pair on the far
    body obeys R'' <= -K/(2 R^2) < 0.  So R is strictly concave on every interval with R > S1 on
    which the pair does not change.  The pair hypothesis is essential: R'' is computed from the
    pull of one pair, with C = 6 K rho + jm^2 for that pair."""
    return sorry("repo: R'' <= -K/(2 R^2) < 0 beyond S1, while one fixed pair stays nearest")


@theorem
def strict_concavity_gives_one_maximum_and_two_crossings():
    """Elementary calculus.  A strictly concave real function on an interval has a strictly
    decreasing derivative, so at most one interior critical point, and it is a maximum.  Hence, on
    an interval where R > S1 and where the pair is fixed, a concave excursion with R = S1 at both
    ends has exactly one interior maximum and its superlevel set {R > S1} is an interval whose two
    ends are the crossings R = S1 (transversal, because R' is not zero there)."""
    return sorry("elementary calculus: strict concavity -> one maximum and two level crossings")


# --- 5. the assembly: LS and the corrected crossing -------------------------------------------


@theorem
def LS_symbol_size_and_the_corrected_crossing():
    """LS (GMPS symbol-size law).  There are increasing r_-, r_+ : N -> (0, infinity) with
    r_-(w) -> infinity such that, for every orbit of X and every k, the far-body apocentre A_k on
    the k-th return lies in [r_-(omega_k), r_+(omega_k)].

    Proof.  Take p_k = pi_p F^k(x) and, from (202), q0 in [p_k^{1/(1+c_a)}, p_k^{1/(1-c_a)}]; and
    from (203),(204),(209), A_k/2 in [(1/(2 a q0)) (q0/a)^beta, (1/(2 a q0)) (a/q0)^beta] with
    beta = 2 C rho / (1 - c_a), taken in (0, 1) by choosing rho small enough.  The flow bounds are
    (1 +/- C rho) factors, so C rho is the relative error and C rho < 1/3 gives beta < 1; GMPS's
    rho is an existentially small parameter (Theorem 5.4), so this is a choice, not a new
    hypothesis.  beta < 1 is needed: it makes theta_- positive.  A_k is decreasing in q0 in both
    halves, so the lower half is
    smallest at q0 = p_k^{1/(1+c_a)} and the upper half is largest at q0 = p_k^{1/(1-c_a)}:

        c_- p_k^{-theta_-} <= A_k <= c_+ p_k^{-theta_+},
        c_- = (1/(2a)) a^{-beta}, c_+ = (1/(2a)) a^{beta},
        theta_- = (1-beta)/(1+c_a) > 0, theta_+ = (1+beta)/(1-c_a).

    With p_k in [h^-_{1,omega_k}, h^+_{1,omega_k}] and x -> x^{-theta} decreasing,
    r_-(n) := kappa c_- (h^+_{1,n})^{-theta_-} and r_+(n) := kappa c_+ (h^-_{1,n})^{-theta_+}
    bound A_k.  Make them increasing as in the join.  The machine-checked theorems of sections 1
    to 3 are the AM-GM dip, the sandwich in the A = 1/(2 a q0) case, the crossing core and the
    Archimedes step.

    Corrected SEC (fixed pair).  Let TWO CONSECUTIVE apocentres of the far body both exceed S1,
    and suppose the nearest pair is the same one on the interval between them.  Then R'' < 0
    there (the repo join), so R is strictly concave on {R >= S1}; if R stayed at or above S1
    between the two maxima, R' would be strictly decreasing while going from below zero to above
    zero, which is impossible.  So R dips below S1 and crosses it once each way; each maximal
    interval with R > S1 has one apocentre and two crossings (the calculus join).

    SEC (the GMPS section radius exceeding S1) is NOT needed.  SEC was the hypothesis of the
    stronger form (c) of c2-m1-a2, that EVERY excursion of X crosses S1.  (c) is false for small
    symbols, and c2-m1-a2's (c') uses only that INFINITELY MANY excursions cross S1, which LS
    supplies whenever the symbol is unbounded.

    Assembly of the joins above; the arithmetic is checked in sections 1 to 3."""
    arithmetic = (
        the_dip_radius_is_the_apocentre_scale()
        and the_apocentre_scale_is_attained_at_the_dip()
        and a_power_of_the_entry_passes_to_the_strip_edges()
        and a_strictly_concave_excursion_stays_above_the_level()
    )
    joins = (
        gmps_lemma_11_1_flow_bounds_and_exit_law()
        and gmps_theorem_5_2_normal_form()
        and gmps_prop_6_4_strips()
        and gmps_theorem_6_1_conjugacy()
        and increasing_majorant_and_minorant_exist()
        and beyond_S1_the_far_radius_is_strictly_concave()
        and strict_concavity_gives_one_maximum_and_two_crossings()
    )
    assembly = sorry(
        "the assembly: LS from the power law, and the corrected SEC for one fixed pair"
    )
    return arithmetic and joins and assembly


# Prints:
#
#     done
@main
def run():
    print("done")
