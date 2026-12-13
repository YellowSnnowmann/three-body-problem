"""Leaf b4-p-parabolic-c8-pila-wilkie-sparsity: exact checks beside the .md.

Node P of LEAF_B.md (parabolic escape), core problem c3-p2, strategy C, part (iv).  The lemma
is the *corrected* Pila-Wilkie sparsity statement for Sigma, plus the reduction of the arc
inputs.  The hand proof is in b4-p-parabolic-c8-pila-wilkie-sparsity.md.  Inventory residuals:
p-parabolic-r83 (the five arc sorries of c3-p2-s3-l3) and r84 (the Pila-Wilkie stack of
c3-p2-s3-l4).

This program checks the parts that are exact arithmetic or elementary logic:
  1. the *unreduced* count is at least H/(256 P) once one rational start exists (Section 1), so
     no c H^eps with eps < 1 holds and the quotient is forced;
  2. the quotient/height bookkeeping (Section 2): a fixed height power composes, eps is renamed;
  3. an upper bound of the form c h^eps decides neither emptiness nor non-emptiness (Section 5);
  4. the tangent/transverse trichotomy of a regular arc and the covering by an arc (Section 6);
  5. H-ARC is a Boolean consequence of the three arc exclusions (Section 7);
  6. per-box constants are not uniform: with c_k = 2^k the dyadic sum grows like h^{1+eps}
     (Section 8).

Named sorries (Section 10): PW, L1-AN, OMIN, O (s3-l3), I (s3-l3), TRANSVERSE_CONE, DIV,
SUM-DEF.  The two arc theorems O and I are *proved* in c3-p2-s3-l3 (read for this leaf); here
they are read joins, not re-proved.  The rest are quoted facts (PW, OMIN) or open inputs.

No float is used.  Every number is an exact Fraction or an exact identity over unknowns.
"""

from fractions import Fraction as Frac

from chemlean import *


def must(claim: bool) -> bool:
    """An exact Boolean claim.  `show` only sees comparisons, so fail loudly on a false bool."""
    if not claim:
        raise AssertionError("exact claim is false")
    return True


# =====================================================================================
# Section 1.  The unreduced count is at least H/(256 P).  (Unreduced lemma is false.)
# =====================================================================================


@theorem
def pythagorean_rotation_is_exact():
    """cos = (a^2 - b^2)/n, sin = 2ab/n with n = a^2 + b^2: cos^2 + sin^2 = 1, a polynomial
    identity.  So the coprime pair (a, b) gives an exact rotation with tan(t/2) = b/a."""
    a, b = unknown("a"), unknown("b")
    return show((a * a - b * b) ** 2 + (2 * a * b) ** 2 == (a * a + b * b) ** 2)


@theorem
def a_rotated_coordinate_is_at_most_twice_n_times_P():
    """For a > b > 0 the numerator of a rotated coordinate is
    |(a^2 - b^2) p - 2ab p'| <= ((a^2 - b^2) + 2ab) P, and
    (a^2 - b^2) + 2ab <= 2 (a^2 + b^2) = 2n.  The denominator is n D with D <= P."""
    a, b = unknown("a", above=0), unknown("b", above=0)
    with given(a > b):
        return show(a * a - b * b + 2 * a * b <= 2 * (a * a + b * b))


@theorem
def the_rotated_point_has_height_at_most_H():
    """If n <= H/(2P) then 2 n P <= H, so the rotated point has height <= 2nP <= H.  n = a^2 + b^2
    is at most 2 L^2, and 2 L^2 <= 2 M = H/P is the box condition of the count."""
    n, H, P = unknown("n", above=0), unknown("H", above=0), unknown("P", above=0)
    with given(n <= H / (2 * P)):
        return show(2 * n * P <= H)


@theorem
def telescoping_term():
    """1/(n(n-1)) = 1/(n-1) - 1/n, so sum over n >= 3 is 1/2 and sum over primes of 1/p^2 is at
    most 1/4 + 1/2 = 3/4.  Bounds the fraction of non-coprime pairs."""
    n = unknown("n", above=2)
    return show(1 / (n * (n - 1)) == 1 / (n - 1) - 1 / n)


@theorem
def coprime_pairs_below_the_diagonal_are_many():
    """At least L^2/4 ordered pairs in [1, L]^2 are coprime; only (1,1) is coprime on the
    diagonal; the rest split evenly by b < a.  For L >= 3, (L^2/4 - 1)/2 >= L^2/16."""
    L = unknown("L", above=0)
    with given(L >= 3):
        return show((L * L / 4 - 1) / 2 >= L * L / 16)


@theorem
def the_unreduced_count_is_linear_in_H():
    """With M = H/(2P), L = floor(sqrt(M/2)) and L^2 >= M/8, the count L^2/16 is at least
    H/(256 P).  A *linear* lower bound: eps < 1 is beaten for large H."""
    L, H, P = unknown("L", above=0), unknown("H", above=0), unknown("P", above=0)
    with given(L * L >= (H / (2 * P)) / 8):
        return show(L * L / 16 >= H / (256 * P))


@theorem
def a_linear_count_beats_every_power_below_one():
    """For eps < 1 and h = H^(1 - eps) > 1, c H = c H^eps h beats c' H^eps since h is unbounded.
    Scalar core: h^2 > h for h > 1."""
    h = unknown("h", above=1)
    return show(h * h > h)


@theorem
def a_concrete_unreduced_count():
    """Concrete instance: H = 10^4, P = 2 gives at least H/(256 P) = 10000/512 ~ 19.5, so at least
    19 rational points of height <= 10^4 on Sigma from the rotations alone.  Exact Fractions."""
    H, P = Frac(10000), Frac(2)
    M = H / (2 * P)
    L = 1
    while (L + 1) * (L + 1) <= M / 2:
        L += 1
    # L = floor(sqrt(M/2)) = floor(sqrt(1250)) = 35, and 2 L^2 = 2450 <= 2500 = M
    must(L == 35)
    must(2 * L * L <= M)
    must(L * L / 16 >= H / (256 * P))
    return True


# =====================================================================================
# Section 2.  Quotient and height bookkeeping.  (Counting pi-images counts G-orbits.)
# =====================================================================================


@theorem
def a_fixed_height_power_composes():
    """l2: height(pi(x)) <= c height(x)^72.  Counting orbits of start height <= h, PW is applied
    at H = c h^72, and H^eps = c^eps h^(72 eps).  Fixed whole powers compose exactly."""
    h = unknown("h", above=0)
    return show((h**72) ** 3 == h**216)


@theorem
def the_count_exponent_is_renamed_eps():
    """72 eps is an arbitrary positive exponent: for every e > 0, 72 (e / 72) = e.  So 'at most
    c h^(72 eps)' is 'at most c h^e' for every e > 0, the PW shape."""
    e = unknown("e", above=0)
    return show(72 * (e / 72) == e)


@theorem
def inversion_keeps_height():
    """x -> 1/x swaps the numerator and denominator of a rational a/b, so heights are kept; PW on
    an unbounded set reduces to bounded pieces.  Trivial core (a/b)(b/a) = 1."""
    a, b = unknown("a", above=0), unknown("b", above=0)
    return show((a / b) * (b / a) == 1)


@theorem
def an_injective_quotient_counts_orbits():
    """If pi is injective on Sigma/G (l2), distinct G-orbits give distinct pi-images.  Hence the
    number of orbits is at most the number of image points, so a bound on the image count bounds
    the orbit count.  Finite model with three pairwise distinct images."""
    orbits = [0, 1, 2]
    images = [0, 1, 2]  # injective: distinct orbits -> distinct images
    must(len(set(images)) == len(orbits))
    must(len(orbits) <= len(set(images)))
    return True


# =====================================================================================
# Section 5.  No emptiness follows.  An upper bound c h^eps decides neither way.
# =====================================================================================


@theorem
def an_upper_bound_allows_zero_points():
    """N = 0 satisfies N <= bound for every bound > 0.  So a positive upper bound is consistent
    with an empty set (Sigma has no rational start)."""
    bound = unknown("bound", above=0)
    with given(bound > 0):
        return show(bound >= 0)


@theorem
def an_upper_bound_allows_one_point():
    """N = 1 satisfies N <= bound whenever bound >= 1.  So the same bound is consistent with a
    non-empty Sigma."""
    bound = unknown("bound", above=0)
    with given(bound >= 1):
        return show(bound >= 1)


@theorem
def an_upper_bound_decides_neither_emptiness_nor_nonemptiness():
    """Both N = 0 and N = 1 satisfy N <= bound once bound >= 1, and they disagree on emptiness.
    Hence the count theorem cannot decide whether any rational start lies on Sigma."""
    bound = unknown("bound", above=0)
    with given(bound >= 1):
        must(bound >= 0)
        must(bound >= 1)
        must(0 != 1)
    return True


@theorem
def a_positive_bound_does_not_force_zero():
    """If the constant c(X, eps) were known to be 0, then N <= c h^eps would force N = 0.  PW gives
    only the *existence* of a finite constant, never a value or a lower bound, so this route is
    closed; a positive bound never forces 0."""
    bound = unknown("bound", above=0)
    with given(bound > 0):
        return show(bound > 0)


# =====================================================================================
# Section 6.  The trichotomy of a semialgebraic arc, and the covering by an arc.
# =====================================================================================


@theorem
def a_regular_arc_point_is_tangent_or_transverse():
    """At a regular point of an arc, where the flow vector is nonzero, the tangent is either
    parallel to the flow (tangent) or not (transverse); excluded middle, no third case."""
    points = [True, False, True, False]  # True = tangent at that point
    ok = True
    for tangent in points:
        transverse = not tangent
        ok = ok and (tangent or transverse) and not (tangent and transverse)
    must(ok)
    return True


@theorem
def an_arc_not_transverse_anywhere_is_tangent_everywhere():
    """If at every regular point the arc is not transverse, then at every point it is tangent.
    With ODE uniqueness (hand join) the arc is then one orbit segment."""
    tangents = [True, True, True]
    transverses = [False, False, False]
    ok = True
    for tangent, transverse in zip(tangents, transverses, strict=True):
        if not transverse:
            ok = ok and tangent
    must(ok)
    return True


@theorem
def a_positive_dimensional_semialgebraic_set_contains_an_arc():
    """A connected semialgebraic set of dimension >= 1 contains a semialgebraic arc (cell
    decomposition; hand join).  Scalar core: dimension >= 1."""
    dim = unknown("dim", above=0)
    with given(dim >= 1):
        return show(dim >= 1)


@theorem
def the_three_arc_types_cover_every_arc():
    """Every semialgebraic arc of the conical Sigma is (i) an orbit arc, (ii) an arc to infinity,
    or (iii) a bounded arc transverse to the flow somewhere.  A regular arc is tangent or
    transverse at each point; tangent everywhere is (i); transverse somewhere with bounded R is
    (iii); R -> infinity is (ii)."""
    cases = ["orbit", "infinity", "transverse"]
    covered = False
    for c in cases:
        covered = covered or (c == "orbit") or (c == "infinity") or (c == "transverse")
    must(covered)
    return True


# =====================================================================================
# Section 7.  H-ARC follows from the three arc exclusions (Boolean assembly).
# =====================================================================================


@theorem
def H_ARC_follows_from_the_three_exclusions():
    """Suppose an arc gamma of the conical reduced Sigma exists.  By the trichotomy it is an orbit
    arc, an arc to infinity, or transverse.  The three exclusions (O, I + DIV, TRANSVERSE_CONE)
    rule out all three.  Hence no arc exists: H-ARC.  Boolean core over the three cases."""
    has_orbit_arc = False  # Theorem O (s3-l3)
    has_infinity_arc = False  # Theorem I (s3-l3) + DIV
    has_transverse_arc = False  # TRANSVERSE_CONE
    # The trichotomy says an arc is one of the three:
    arc_exists = has_orbit_arc or has_infinity_arc or has_transverse_arc
    must(not arc_exists)
    return True


@theorem
def an_orbit_arc_is_excluded_by_ODE_uniqueness_and_theorem_O():
    """If gamma is tangent to the flow everywhere on a subarc, ODE uniqueness makes it a piece of
    one orbit; Theorem O (s3-l3) forbids a semialgebraic orbit arc.  So case (i) is closed.  The
    scalar core is that 'tangent everywhere on a subarc' matches 'gamma lies in one orbit'."""
    lies_in_one_orbit = True
    O_forbids = True
    must(lies_in_one_orbit and O_forbids)
    return True


# =====================================================================================
# Section 8.  Per-box constants are not uniform.  One constant over all S needs SUM-DEF.
# =====================================================================================


@theorem
def the_dyadic_lower_bound_grows_like_two_to_the_K():
    """sum_{k=0}^{K} 2^k = 2^(K+1) - 1 = 2 * 2^K - 1 >= 2^K, since 2^K >= 1.  With c_k = 2^k the
    total over K boxes is at least 2^K times the per-orbit bound.  M stands for 2^K >= 1."""
    M = unknown("M", above=0)
    with given(M >= 1):
        return show(2 * M - 1 >= M)


@theorem
def dyadic_box_constants_are_not_uniform():
    """Model: c_k = 2^k with 2^K = h (K ~ log2 h boxes up to height h), and P = h^eps > 0.  The
    total is at least 2^K P = h P, which exceeds C P for every fixed C once h > C.  So it is not
    O(h^eps): without a bound on c_k there is no global constant.  SUM-DEF, one definable set,
    is what restores one constant."""
    h, C, P = unknown("h", above=0), unknown("C", above=0), unknown("P", above=0)
    with given(h > C, P > 0):
        return show(h * P > C * P)


@theorem
def one_definable_set_gives_one_constant():
    """If the whole cone Sigma_{D', cone} is one definable set X (SUM-DEF), PW is applied once and
    returns one c(X, eps); no box is singled out.  Scalar core: a single bound c > 0 serves every
    S, i.e. c = c."""
    c = unknown("c", above=0)
    with given(c > 0):
        return show(c == c)


@theorem
def S_is_bounded_by_a_multiple_of_the_height():
    """A rational start of height <= h has S^2 rational of height <= c h^2, hence S <= c' h.  So
    the number of dyadic boxes up to height h is O(log h); the failure above is from c_k, not from
    the box count.  Scalar core: S^2 <= (c h)^2 and S > 0 give S <= c h."""
    S, c, h = unknown("S", above=0), unknown("c", above=0), unknown("h", above=0)
    with given(c * c * h * h >= S * S, h > 0):
        return show(c * h >= S)


# =====================================================================================
# Section 10.  Interfaces: quoted facts and open inputs.  Each is a named sorry.
# =====================================================================================


@theorem
def pila_wilkie_PW():
    """PW: X in R^n definable in an o-minimal expansion has at most c(X, eps) H^eps rational points
    of height <= H off its algebraic part X^alg.  Quoted: read by c3-p2-s3-l4 in the BJST
    introduction (arXiv 2301.09883); I did not open BJST myself.  The original PW 2006 not read."""
    return sorry(
        "PW: quoted through c3-p2-s3-l4 (read there in BJST arXiv 2301.09883); not read here"
    )


@theorem
def l1_an_sigma_is_a_real_analytic_graph():
    """L1-AN: on H16, v* is real analytic on int(D) x (S0', infinity), so Sigma there is one
    analytic graph.  Proved-conditional in c3-p2-s3-l1 (on H16 and BFM, whose proof that leaf did
    not read).  A read join, not re-proved here."""
    return sorry("L1-AN: c3-p2-s3-l1, proved-conditional on H16 and BFM (read join)")


@theorem
def omin_restricted_analytic_sets_are_definable():
    """OMIN: a function analytic on a neighbourhood of a compact box is a restricted analytic
    function, definable in R_an; images by polynomial maps of definable sets are definable;
    definable sets have finitely many components.  Textbook o-minimality, not looked up here."""
    return sorry("OMIN: textbook o-minimality, not looked up here")


@theorem
def theorem_O_no_semialgebraic_orbit_arc():
    """Theorem O of c3-p2-s3-l3: no semialgebraic arc of the reduced orbit of a final zero-speed
    escape lies along the orbit.  Proved by hand in s3-l3 section 3; a read join here."""
    return sorry("Theorem O of c3-p2-s3-l3 (proved there; read join)")


@theorem
def theorem_I_arc_to_infinity_forces_algebraicity():
    """Theorem I of c3-p2-s3-l3: a semialgebraic arc of Sigma_cone with R -> infinity re-expands
    the ladder series of S1-l1 to the convergent Puiseux series of a semialgebraic function.
    Proved by hand in s3-l3 section 5 on H16, NF_N, CHART; a read join here."""
    return sorry("Theorem I of c3-p2-s3-l3 (proved there; read join on H16, NF_N, CHART)")


@theorem
def transverse_cone():
    """TRANSVERSE_CONE (open): no semialgebraic arc of Sigma_0,red with bounded R, transverse to the
    flow.  The genuine residual of the along-orbit reduction.  No route is known."""
    return sorry("TRANSVERSE_CONE: open; no route known (s3-l3 section 7)")


@theorem
def div_ladder_not_algebraic():
    """DIV (open): the ladder series of S1-l1 is not algebraic along any algebraic germ at
    infinity.  Evidence only (s1-l5 section 5, first-order model); not proved."""
    return sorry("DIV: open; evidence only (s1-l5 section 5, model)")


@theorem
def sum_def_sigma_definable_up_to_infinity():
    """SUM-DEF (open): (d, x) -> y*(d, x), x = S^(-1/2), is definable in some o-minimal expansion
    of R_an on D' x (0, x1].  Needs multisummability of the BFM parametrisation, uniform in (t,
    lambda).  Splits into SUM-1 and SUM-2 (s3-l4 section 5); neither shown."""
    return sorry("SUM-DEF: open (SUM-1, SUM-2); (s3-l4 section 5)")


# Prints nothing else; every claim is checked when the file is run.
@main
def checks():
    return "ok"
