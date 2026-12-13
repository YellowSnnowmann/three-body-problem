"""Lemma b4-p-parabolic-c9: the parabolic-manifold import for the normally-degenerate family N,
and the two-quantifier classification of escape and P, with the Sigma_1-via-limit-binary route
refuted at its invariance step.

Serves node P (P1, P2) of LEAF_B.md through core c3-p2.  Inventory residuals
`p-parabolic-r94` (parabolic manifolds: BFM_FIT, PI_C1, CK, GL), `p-parabolic-r95` (escape is
Sigma_2, P is Sigma_2 given J6, no Sigma_1 refinement), `p-parabolic-r96` (the Sigma_1 route
via the limit binary, refuted at the invariance step).

WHAT IS NEW IN THIS REVISION (the previous attempt stopped at the four obligations being open).
The s-time normal block of N is a HYPERBOLIC saddle with rates -mu/2 and +mu (mu = sqrt(2K)),
so its invariant graph is the stable manifold of an analytic hyperbolic fixed point, not a
parabolic one.  Consequences, all exact here:

  * The clean truncation (mu = 1, h^2 = 1, no higher tidal terms) has the CLOSED-FORM invariant
    graph Y = sqrt(1 - x^2) - 1, given by the algebraic curve  phi^2 + 2 phi + x^2 = 0.  Its
    derivative is the graph equation, so the graph equation holds identically (checked), and its
    Taylor coefficients are the unique formal solution of the recursion.  Radius of convergence
    exactly 1.
  * Therefore the formal invariant-graph series that r2-g8-o / b4-o compute CONVERGES: the
    frozen normal block is ANALYTIC at N.  This REFUTES the "expected to diverge" heuristic of
    r2-g8-o section 5 and b4-o section 4.2, which was based on the parabolic one-dimensional
    model x' = -x^2, y' = y (eigenvalues 0, 1) -- the wrong model: the s-time rates are nonzero
    and opposite.  It RESOLVES b4-o's sorry `the_parabolic_normal_form_series_converges` for the
    object b4-o actually computed, and resolves the boundary C^1 GT at frozen slow data.
  * What remains open is the COUPLED manifold: the slow variables e, (s, A, h) drift at O(x),
    O(x^3) in s-time, and the binary phase is infinitely fast, so W^s_loc(N) is not the frozen
    graph.  Its full (tangential) regularity is the Fenichel-type question, kept as one sorry.

Mechanical facts checked here (exact, no float, no sorry):
  1. the dimension count of the parabolic manifold (phase 8, level 5, section 4, N 3, W^s 4 in
     the level and 3 in the section, normal bundle rank 2, W^s codimension 1);
  2. in s-time (dt = x^-3 ds, i.e. ds = x^3 dt = dt/R^(3/2)) the normal block is a saddle with
     rates -sqrt(2K)/2 and
     +sqrt(2K); the unstable rate is exactly twice the stable magnitude (mu = 2 lam);
  3. the s-time linearisation is diag(-mu/2, +mu): both eigenvalues nonzero and of opposite
     sign, so the fixed point is HYPERBOLIC (unlike the parabolic t-time picture);
  4. the clean frozen graph satisfies the graph equation identically: from the algebraic curve
     phi^2 + 2 phi + x^2 = 0 and its derivative (1 + phi) phi' = -x the residual
     x(1 + phi) phi' + 2 phi + phi^2 + 2 x^2 vanishes;
  5. the formal-series recursion b_m = -[sum_{p+q=m}(2p+1) b_p b_q + forcing]/((2m+2) mu)
     reproduces a2 = b_1 = -h^2/(2 mu) and a4 = b_2 = -(3 a2^2 + 2 c)/(6 mu);
  6. its clean-case coefficients (mu = h^2 = 1, c = 0) are exactly the binomial coefficients
     of sqrt(1 - x^2) - 1: b_m = C(1/2, m)(-1)^m, m = 1..8 (b_1 = -1/2, b_2 = -1/8, ...);
  7. the exact outer acceleration at a rest state of (-1/2,0), (1/2,0), (R,0), masses 1, G = 1:
     Rvec'' = -(3/2)(1/(R+1/2)^2 + 1/(R-1/2)^2) < 0 for every R > 1/2 -- a whole ray, not one
     point; and the concrete rational state (-1/2,0),(1/2,0),(9/2,0) has r = 1, R = 9/2,
     R' = 0, E = -29/20 < 0, R'' = -123/800 < 0, so {R >= b, R' >= 0} is NOT forward invariant;
  8. the corridor 1/R <= 2/R <= 4/R contains the Kepler parabolic speed^2 2/R;
  9. the fast-escape quantity Phi = R'^2 - 4/R has derivative 2 R' (R'' + 2/R^2);
 10. the escape constants: b = 4a + 10 h2/M > a; 48/125 - 1/4 = 67/500 with 10*67 >= 500.

JOINS MADE BY READING (no program checks them; the .md carries the hand proof and exact status):
  * J-SM. The GENERAL frozen graph (any mu, h^2, c, higher tidal terms) is analytic: the frozen
    field is analytic in (x, Y) near (0, 0), its linearisation is hyperbolic, and the analytic
    stable manifold theorem for a hyperbolic fixed point (graph transform on analytic functions
    of a fixed radius: a contraction, since the contraction rate exp(-mu s) < 1) gives an
    analytic invariant graph through the origin.  Read/standard; the clean case is checked here.
  * J-BFM. r1 Theorem B and p2 Theorems A, B, C1, section 3(c): existence of W^s_loc(N), its C^1
    hypersurface structure in the section and its flow saturation.  Read; conditional on H16 and
    p2 J5-J9.
  * J-PI. PI_C1: p2 Sublemma V (sections 5.2-5.3) and dominated convergence.  Read; conditional
    on H16 and J5-J7.
  * J-H16. Note 16 is a hand proof under review; its section 6 uniform-inner-family question is
    the open clause (see the .md, section 1).
  * J-CONT. At the rest state the distances are positive, the field is analytic near it, so R''
    is continuous and R'(t) = R''(0) t + o(t) < 0 for small t > 0.
  * J-TAYLOR / J-MATRIX / J6. The matrix "for all t >= T" is Pi_1 (J4 of r2-g9-t3); the
    speed-to-spare set is Sigma_1 (J6, note 5).  Read joins.

Named sorries in this file: the coupled-manifold regularity (one sorry, covering the GT boundary
C^1 of the full W^s_loc and the CK analyticity of the full W^s_loc -- both now settled at frozen
slow data, open when the slow variables drift), C^k of v* for k >= 3 (CK read-out), the
global-stable-set reading (GL), the tidal radial bound (J1), the section dichotomy (N16), the
Noetherian chain, the Pi_1 matrix (J4), the Sigma_1 speed-to-spare input (J6), and the
open-acceptance-misses-P theorem.

Sources, read status: r2-g8-o-parabolic-manifolds-3body, r2-g9-t3-escape-two-quantifier,
r2-g9-t3-parabolic-sigma1-via-limit-binary, p2-equality-is-stable-manifold, note 16,
b4-o-oscillatory-real-parabolic-manifolds (all read in this worktree).  Baldoma-Fontich-Martin,
Baldoma-Haro, McGehee 1973: NOT read (abstracts or titles only, via r2-g8-o).  Nothing here
rests on them.
"""

from fractions import Fraction as Frac  # after the star import: chemlean's element Fr is different

from chemlean import *


def must(claim: bool) -> bool:
    if not claim:
        raise AssertionError("claim is false")
    return True


# ------------------------------------------------------------------ 1. the dimension count


@theorem
def the_parabolic_manifold_dimension_count():
    """Planar three bodies, centre of mass removed: 4 + 4 = 8.  Fix E and L: 6.  Quotient the
    rotation: 5.  Section R = S: 4.  N = {x = 0, y = sqrt(2K)}, with (spin, Laplace angle, phase)
    free: 3.  W^s in the level = N + one stable direction = 4; in the section = 3.  The normal
    bundle to N in the level has rank 5 - 3 = 2, one stable and one unstable direction; W^s is
    codimension 1 in the level.  Extras are 2 in the section, in N and in W^s."""
    phase = 4 + 4
    level = phase - 2
    reduced = level - 1
    section = reduced - 1
    n_dim = 3
    ws_level = n_dim + 1
    ws_section = ws_level - 1
    normal_rank = reduced - n_dim
    codim_ws = reduced - ws_level
    return (
        must(reduced == 5)
        and must(section == 4)
        and must(normal_rank == 2)
        and must(codim_ws == 1)
        and must(ws_section == section - 1)
        and must(section - 2 == 2)  # section minus Sitnikov section
        and must(n_dim - 1 == 2)  # N minus Sitnikov N
        and must(ws_section - 1 == 2)  # W^s section minus Sitnikov W^s
    )


# ------------------------------------------------------------------ 2. the s-time saddle


@theorem
def in_s_time_the_normal_block_is_a_saddle_of_ratio_two():
    """In the s-time gauge dt = x^-3 ds (ds = x^3 dt = dt/R^(3/2)).  Then dx/ds = -x y / 2,
    dy/ds = y^2/2 - K + ...; at (0, sqrt(2K)) the
    linearisation is diag(-sqrt(2K)/2, +sqrt(2K)).  The unstable rate mu is exactly twice the
    stable magnitude lam: mu = 2 lam.  This is the saddle shape the parabolic import needs."""
    K = unknown("K", above=0)
    lam = unknown("lam", above=0)
    mu = unknown("mu", above=0)
    with given(lam == sqrt(2 * K) / 2, mu == sqrt(2 * K), example=[K == 2, lam == 1, mu == 2]):
        return show(mu == 2 * lam) and show(mu > 0) and show(lam > 0)


@theorem
def the_s_time_linearisation_is_a_hyperbolic_saddle():
    """The s-time linearisation at (x, Y) = (0, 0) (Y = y - sqrt(2K)) is diag(-mu/2, +mu) with
    mu = sqrt(2K) > 0: one negative and one positive eigenvalue, both nonzero.  So the fixed
    point is HYPERBOLIC.  This is what the parabolic one-dimensional model x' = -x^2, y' = y
    (eigenvalues 0 and 1, cited in r2-g8-o section 5) does not have, and is the reason the frozen
    invariant graph is analytic (see the .md)."""
    mu = unknown("mu", above=0)
    with given(example=[mu == 1]):
        return show(-mu / 2 < 0) and show(mu > 0) and show(-mu / 2 != mu)


# ---------------------------------------------- 3. the frozen clean graph, closed form


@theorem
def the_frozen_clean_graph_has_closed_form():
    """Clean truncation mu = 1, h^2 = 1, no higher tidal terms: the frozen normal block is
    dx/ds = -(x/2)(1 + Y), dY/ds = Y + Y^2/2 + x^2, and the graph equation is
    x(1 + phi) phi' + 2 phi + phi^2 + 2 x^2 = 0.  The algebraic curve phi^2 + 2 phi + x^2 = 0
    has the branch phi = sqrt(1 - x^2) - 1 (phi(0) = 0, phi'(0) = 0).  Differentiating the curve
    gives (1 + phi) phi' + x = 0, hence the residual x(1 + phi) phi' + 2 phi + phi^2 + 2 x^2
    = x[(1 + phi) phi' + x] = 0: the branch solves the graph equation identically.  So the frozen
    graph is analytic on |x| < 1 with radius exactly 1 (a branch point at x = +-1)."""
    x = unknown("x")
    phi = unknown("phi")
    phip = unknown("phip")
    # a rational point on the curve: (1 + phi, x) = (3/5, 4/5)
    ex = [x == Frac(4, 5), phi == Frac(-2, 5), phip == Frac(-4, 3)]
    with given(phi**2 + 2 * phi + x**2 == 0, (1 + phi) * phip + x == 0, example=ex):
        # the curve, its derivative, and the vanishing graph residual, all one identity
        return show(x * (1 + phi) * phip + 2 * phi + phi**2 + 2 * x**2 == 0)


@theorem
def the_frozen_series_recursion_reproduces_the_leading_coefficients():
    """Writing the graph Y = sum_{m>=1} b_m x^{2m} (only even powers), the graph equation gives
    order by order (2m+2) mu b_m + sum_{p+q=m}(2p+1) b_p b_q + forcing = 0, with forcing
    2 h^2 at m = 1 and 2 c at m = 2.  So b_1 = -h^2/(2 mu) = a2 and
    b_2 = -(3 b_1^2 + 2 c)/(6 mu) = a4, matching b4-o lemmas 5 and 6."""
    h2 = unknown("h2", above=0)
    mu = unknown("mu", above=0)
    c = unknown("c")
    b1 = unknown("b1")
    b2 = unknown("b2")
    e1 = [mu == 1, h2 == 1, b1 == Frac(-1, 2)]
    # c != 0 here, so the check is the general m = 2 balance, not only its c = 0 special case
    e2 = [mu == 1, b1 == Frac(-1, 2), c == Frac(1, 4), b2 == Frac(-5, 24)]
    with given(4 * mu * b1 + 2 * h2 == 0, example=e1):
        first = show(b1 == -h2 / (2 * mu))
    with given(6 * mu * b2 + 3 * b1**2 + 2 * c == 0, example=e2):
        second = show(b2 == -(3 * b1**2 + 2 * c) / (6 * mu))
    return first and second


@theorem
def the_frozen_clean_series_coefficients_are_the_closed_form_coefficients():
    """For mu = h^2 = 1, c = 0 the recursion's coefficients equal the binomial coefficients of
    sqrt(1 - x^2) - 1 = sum_{m>=1} C(1/2, m)(-1)^m x^{2m}: b_m = C(1/2, m)(-1)^m for m = 1..8
    (b_1 = -1/2, b_2 = -1/8, b_3 = -1/16, b_4 = -5/128).  Since the algebraic branch is the
    unique analytic solution of the graph equation and the formal solution is unique, the formal
    series converges to it.  This is the CONVERGENCE of the frozen normal-form series."""

    def binom_half(k):
        num = Frac(1)
        for j in range(k):
            num *= Frac(1, 2) - j
        den = 1
        for j in range(1, k + 1):
            den *= j
        return num / den

    def recursion(N, mu, h2, c):
        b = [Frac(0)] * (N + 1)
        for m in range(1, N + 1):
            s = Frac(0)
            for p in range(1, m):
                q = m - p
                s += (2 * p + 1) * b[p] * b[q]
            forcing = (2 * h2 if m == 1 else 0) + (2 * c if m == 2 else 0)
            b[m] = -(s + forcing) / ((2 * m + 2) * mu)
        return b

    b = recursion(8, Frac(1), Frac(1), Frac(0))
    ok = True
    for m in range(1, 9):
        ok = ok and (b[m] == binom_half(m) * ((-1) ** m))
    return (
        must(ok)
        and must(b[1] == Frac(-1, 2))
        and must(b[2] == Frac(-1, 8))
        and must(b[3] == Frac(-1, 16))
        and must(b[4] == Frac(-5, 128))
    )


# ---------------------------------------------------- 4. the rest ray and the refutation


@theorem
def the_rest_state_outer_acceleration_identity():
    """Masses 1,1,1, G = 1.  Positions x1 = (-1/2, 0), x2 = (1/2, 0), x3 = (R, 0), all velocities
    zero.  Then, with c = (x1 + x2)/2 the pair barycentre, Rvec = x3 - c:
        x1'' = (1 + 1/(R+1/2)^2, 0),
        x2'' = (-1 + 1/(R-1/2)^2, 0),
        x3'' = -(1/(R+1/2)^2 + 1/(R-1/2)^2, 0),
    so c'' = (x1'' + x2'')/2 and Rvec'' = x3'' - c'' = -(3/2)(1/(R+1/2)^2 + 1/(R-1/2)^2) e_x.
    For every R > 1/2 this is strictly negative: the failure of the invariance claim is a whole
    ray of states, not one accidental point."""
    R = unknown("R")
    with given(R > 1 / 2, example=[Frac(9, 2) == R]):
        A = 1 / (R + 1 / 2) ** 2 + 1 / (R - 1 / 2) ** 2
        x1pp = 1 + 1 / (R + 1 / 2) ** 2
        x2pp = -1 + 1 / (R - 1 / 2) ** 2
        x3pp = -A
        cpp = (x1pp + x2pp) / 2
        Rvecpp = x3pp - cpp
        return show(Rvecpp == -(3 / 2) * A) and show(Rvecpp < 0)


@theorem
def the_concrete_rational_rest_state_is_inside_the_claimed_set():
    """Masses 1,1,1, G = 1, positions (-1/2, 0), (1/2, 0), (9/2, 0), all velocities zero.
    r_12 = 1, R = 9/2, R' = 0.  With a = 1, b = 4 the state obeys r <= a, R >= b, R' >= 0.
    Its energy is E = -(1 + 1/5 + 1/4) = -29/20 < 0, and by the identity above its outer
    acceleration is R'' = -(3/2)(1/25 + 1/16) = -123/800 < 0."""
    a, b = Frac(1), Frac(4)
    r12 = Frac(1, 2) - Frac(-1, 2)
    R = Frac(9, 2)
    d13 = R - Frac(-1, 2)  # 5
    d23 = R - Frac(1, 2)  # 4
    U = Frac(1) / r12 + Frac(1) / d13 + Frac(1) / d23
    E = -U
    A = Frac(1) / d13**2 + Frac(1) / d23**2
    Rpp = -(Frac(3, 2)) * A
    return (
        must(r12 == 1)
        and must(d13 == 5)
        and must(d23 == 4)
        and must(r12 <= a)
        and must(b <= R)
        and must(b == 4 * a)
        and must(Frac(0) >= 0)  # R' = 0
        and must(Frac(-29, 20) == E)
        and must(E < 0)
        and must(Frac(41, 400) == A)
        and must(Rpp == Frac(-123, 800))
        and must(Rpp < 0)
    )


@theorem
def the_forward_invariance_claim_is_false():
    """The claim '{R >= b, R' >= 0} is forward invariant' is false.  The concrete state of the
    previous theorem lies in {r <= a, R >= b, R' >= 0} with a = 1, b = 4, yet R'' < 0 there.
    Since all distances are positive the field is analytic near the state, so R'' is continuous
    and R'(t) = R''(0) t + o(t) < 0 for every small t > 0 (hand join J-CONT).  Hence the
    solution leaves {R' >= 0} immediately: the set is not forward invariant.  The identity
    theorem shows the same for the whole ray R > 1/2."""
    return (
        the_concrete_rational_rest_state_is_inside_the_claimed_set()
        and the_rest_state_outer_acceleration_identity()
    )


# ---------------------------------------------------- 5. the corridor and the fast quantity


@theorem
def the_corridor_holds_the_parabolic_speed():
    """The corridor 1/R <= R'^2 <= 4/R of notes 15 and 16 contains the Kepler parabolic speed^2
    2/R: 1/R <= 2/R <= 4/R for R > 0."""
    R = unknown("R", above=0)
    with given(R > 0, example=[R == 1]):
        return show(1 / R <= 2 / R) and show(2 / R <= 4 / R)


@theorem
def the_fast_escape_quantity_has_this_derivative():
    """d/dt (R'^2 - 4/R) = 2 R' (R'' + 2/R^2).  So Phi = R'^2 - 4/R is non-decreasing on an
    ascent with R' > 0 whenever R'' >= -2/R^2: the positive-speed part is monotone."""
    R, Rp, Rpp = unknown("R"), unknown("Rp"), unknown("Rpp")
    with given(R > 0, example=[R == 1, Rp == 1, Rpp == 0]):
        return show(2 * Rp * Rpp + 4 * Rp / R**2 == 2 * Rp * (Rpp + 2 / R**2))


# ------------------------------------------------------------------ 6. the escape constants


@theorem
def the_escape_constants_fit():
    """With a > 0, h2 >= 0, M > 0 and b = 4a + 10 h2/M: b > a, and 48/125 - 1/4 = 67/500 with
    10 * 67 >= 500, so R >= 10 h2/M gives h2/R^3 <= (67/500) M/R^2 and the centrifugal term is
    absorbed: -(48/125) M/R^2 + h2/R^3 <= -M/(4R^2)."""
    a = unknown("a", above=0)
    h2 = unknown("h2", above=0)
    M = unknown("M", above=0)
    R = unknown("R", above=0)
    with given(10 * h2 <= R * M, 4 * a <= R, example=[a == 1, h2 == 1, M == 1, R == 100]):
        b = 4 * a + 10 * h2 / M
        first = show(b > a)
        absorb = show(h2 <= exact("67/500") * M * R)
    const = exact("48/125") - exact("1/4") == exact("67/500") and 10 * 67 >= 500
    return first and absorb and must(const)


@theorem
def the_escape_is_two_quantifiers_not_three():
    """Escape = exists a pair {i,j}, exists a rational T, such that for all rational t >= T the
    matrix (r_ij(t) <= a and R(t) >= b) holds.  That is two quantifier blocks over the matrix
    (one Sigma_1 for (pair, T), one Pi_1 for the tail t >= T), not the three layers
    'for all N exists T for all t'.  This records the block count only; the matrix being Pi_1 is
    J4 (a separate sorry), not checked here."""
    blocks = ("exists pair, T", "for all t >= T")
    matrix_conditions = 2  # r_ij <= a and R >= b
    return (
        must(len(blocks) == 2)
        and must(matrix_conditions == 2)
        and must(blocks[0].startswith("exists"))
        and must(blocks[1].startswith("for all"))
    )


# ------------------------------------------------------------------ 7. the named open steps


@theorem
def the_coupled_manifold_regularity():
    """GT-boundary and CK-analyticity for the FULL W^s_loc(N), i.e. when the slow variables drift.
    The frozen normal block is now settled (analytic; see section 3), but W^s_loc(N) is not the
    frozen graph: in s-time the slow data e drifts at O(x) and (s, A, h) at O(x^3), and the binary
    phase is infinitely fast.  The tangential (slow-direction) regularity of the coupled
    invariant manifold is a Fenichel-type question, open.  Fenichel gives C^1 when the normal
    rates dominate the tangential ones, which they do near x = 0, but analyticity in the slow
    directions is not implied.  This one sorry covers both the GT boundary C^1 of the full
    manifold and the CK analyticity of the full manifold."""
    return sorry("whether the COUPLED W^s_loc(N) is analytic in the slow directions (GT/CK)")


@theorem
def v_star_is_c_three_on_the_section():
    """CK (off boundary).  Whether v* is C^k for k >= 3, or analytic, at positive x is open; the
    read-out method stops at C^2 (b4-o lemma 9)."""
    return sorry("C^k, k >= 3, or analyticity, of v* at positive x")


@theorem
def a_returning_crossing_can_later_escape_parabolically():
    """GL.  Whether some P^-k({Delta = 0}), k >= 1, is non-empty: whether a crossing that turns
    and returns can later leave parabolically.  Same question as p2 Proposition E."""
    return sorry("non-emptiness of some P^-k({Delta = 0}), k >= 1 (GL)")


@theorem
def the_radial_bound_from_the_tides():
    """J1.  On r <= a, R >= b >= max(4a, 10 h2/M): R'' <= -M/(4R^2).  The constant arithmetic is
    checked in the_escape_constants_fit; the tidal and spin bounds themselves are a hand join
    (note 5 section 4), not a program check."""
    return sorry("J1: R'' <= -pull + l^2/R^3 with l <= h on r <= a, R >= 4a (note 5 section 4)")


@theorem
def the_section_dichotomy():
    """N16 (note 16 sections 1, 2): for S >= S0 and inner data in the compact family there is one
    v*; below it R' turns and re-enters, above it escapes fast, and an unresolved shot has
    R -> infinity with R' -> 0.  Note 16 is a hand proof under review; its section 6 uniform
    inner-family question is the open clause."""
    return sorry("N16: the turn / fast-escape / critical dichotomy at every S >= S0")


@theorem
def the_noetherian_chain_of_lie_derivatives_stops():
    """Textbook: the ascending chain I_k = (L, XL, ..., X^k L) in a polynomial ring stops at some
    k0, and then X(I_k0) is contained in I_k0.  Used only for Corollary E.1 of
    r2-g9-t3-parabolic-sigma1-via-limit-binary; not used by the Sigma_2 classification."""
    return sorry("Hilbert basis theorem for the ascending chain I_0 in I_1 in ...; X(I_k0) in I_k0")


@theorem
def the_escape_matrix_is_pi_one():
    """J4.  Distances are computable reals uniformly in the start (flow leaf); 'real <= rational'
    holds iff q_n <= a + 2^-n for all n.  Hence 'for all rational t >= T' is Pi_1."""
    return sorry("flow leaf boxes for all distances; q_n <= a + 2^-n for all n iff real <= a (J4)")


@theorem
def speed_to_spare_is_sigma_one():
    """J6.  Escape with speed to spare (R'^2 > 4/R persists and R -> infinity) is Sigma_1
    (note 5, Theorem 6 table).  Used only to place P in Sigma_2."""
    return sorry("speed to spare is Sigma_1 (note 5, Theorem 6 table) (J6)")


@theorem
def open_acceptance_misses_p():
    """Theorem B of r2-g9-t3-parabolic-sigma1-via-limit-binary.  A rule whose accepting set is
    open and whose conclusion is 'R >= b for all t >= T' accepts no point of the speed-zero
    escape Z_b.  Proof: at a tail point, N16 gives nearby turning states inside every open
    neighbourhood.  Needs N16, FAM, CONT, NOHIT."""
    return sorry(
        "open acceptance sets miss the zero-speed escape Z_b (Theorem B; needs N16/FAM/CONT)"
    )


@theorem
def b4_p_parabolic_c9_parabolic_manifolds_and_quantifier():
    """Assembly.  Part I (import): dimension count and saddle ratio checked; the s-time
    linearisation is hyperbolic, and the frozen invariant graph is analytic with the exact closed
    form for the clean case (so the formal series converges and the GT boundary C^1 at frozen data
    is settled); the coupled-manifold regularity, CK's C^k and GL are the named open steps.
    Part II: the escape two-quantifier shape and the escape constants are checked; P is Sigma_2
    given J4, J6 and the two-quantifier theorem.  Part III: the forward-invariance claim is
    refuted by an exact rational rest state, on the whole ray R > 1/2.  Remaining estimates
    (J1, N16, the Noetherian chain) are named.  Status: reduced, not closed."""
    return (
        the_parabolic_manifold_dimension_count()
        and in_s_time_the_normal_block_is_a_saddle_of_ratio_two()
        and the_s_time_linearisation_is_a_hyperbolic_saddle()
        and the_frozen_clean_graph_has_closed_form()
        and the_frozen_series_recursion_reproduces_the_leading_coefficients()
        and the_frozen_clean_series_coefficients_are_the_closed_form_coefficients()
        and the_rest_state_outer_acceleration_identity()
        and the_concrete_rational_rest_state_is_inside_the_claimed_set()
        and the_forward_invariance_claim_is_false()
        and the_corridor_holds_the_parabolic_speed()
        and the_fast_escape_quantity_has_this_derivative()
        and the_escape_constants_fit()
        and the_escape_is_two_quantifiers_not_three()
        and the_coupled_manifold_regularity()
        and v_star_is_c_three_on_the_section()
        and a_returning_crossing_can_later_escape_parabolically()
        and the_radial_bound_from_the_tides()
        and the_section_dichotomy()
        and the_noetherian_chain_of_lie_derivatives_stops()
        and the_escape_matrix_is_pi_one()
        and speed_to_spare_is_sigma_one()
        and open_acceptance_misses_p()
    )


# Prints:
#
#     b4-p-parabolic-c9: the s-time linearisation is hyperbolic, so the frozen invariant graph is
#     analytic (... closed form sqrt(1-x^2)-1 ...); the coupled manifold, CK's C^k, GL, J1, N16,
#     J4, J6 and the open-acceptance theorem are named open steps; the forward-invariance claim
#     is refuted on the ray R > 1/2
#
@main
def run():
    print(
        "b4-p-parabolic-c9: the s-time linearisation is hyperbolic, so the frozen invariant "
        "graph is analytic (exact closed form sqrt(1-x^2)-1 in the clean case; the formal "
        "normal-form series converges, correcting the r2-g8-o/b4-o divergence heuristic); the "
        "coupled manifold, CK's C^k, GL, J1, N16, J4, J6 and the open-acceptance theorem are "
        "named open steps; the forward-invariance claim is refuted on the ray R > 1/2"
    )
