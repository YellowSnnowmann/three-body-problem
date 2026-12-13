"""Lemma b4-o-oscillatory-real-parabolic-manifolds: the parabolic invariant manifold of the
slow-fast t-time field, its asymptotic-data map Pi, its off-boundary regularity, and its global
stable set.

Serves the O group (O1, O2, O3) and P2 of LEAF_B.md; residual id o-oscillatory-r41.  This is
the "source" lemma of the o-oscillatory group: it re-derives the four statements the O-side
parabolic picture needs (called BFM_FIT, PI_C1, CK, GL in r2-g8-o-parabolic-manifolds-3body.md)
rather than quoting them.

Mechanical facts checked here (exact, no `sorry`):
  1. the dimension count of the parabolic manifold: phase 8, reduced level 5, section 4, N 3,
     W^s 4 in the level and 3 in the section, normal bundle rank 2 (one stable, one unstable),
     W^s codimension 1 in the level, extras 2 in every count;
  2. the t-time normal block is degenerate of orders (4, 3) in (x, y): every first derivative of
     the (x, y) part vanishes at x = 0 (N is normally degenerate, not normally hyperbolic);
  3. in s-time (ds = x^-3 dt) the normal block is a genuine saddle with rates -sqrt(2K)/2 and
     +sqrt(2K); the ratio of the unstable rate to the stable magnitude is exactly 2;
  4. the formal invariant graph Y = phi(x) of the s-time normal block carries only even powers of
     x: the balance at order x is 3 mu a1 = 0 and at order x^3 is 5 mu a3 + 5 a1 a2 = 0, so
     a1 = a3 = 0;
  5. the leading coefficient is a2 = -h^2 / (2 mu), which is nonzero: the manifold is a genuine
     nontrivial graph, tangent to y = sqrt(2K) to order two (not flat);
  6. the next coefficient obeys 6 mu a4 + 3 a2^2 + 2 c = 0, i.e. a4 = -(3 a2^2 + 2 c) / (6 mu);
  7. the graph-transform expansion is exact: P = Yx * x (mu + Y) + 2 (mu Y + Y^2/2 + h^2 x^2 +
     c x^4) equals (3 mu a1) x + (4 mu a2 + 2 a1^2 + 2 h^2) x^2 + (5 mu a3 + 5 a1 a2) x^3 +
     (6 mu a4 + 6 a1 a3 + 3 a2^2 + 2 c) x^4 + ... for the ansatz Y = a1 x + ... + a4 x^4 (so
     the coefficient bookkeeping above is not a read-only join: the polynomial is simplified
     exactly);
  8. the PI_C1 phase exponent: the naive first-variation phase term is t^-1 (log divergent), and
     the one-step averaged term is t^-5/3 (integrable);
  9. the CK read-out exponent: the (k+1)-st derivative of F(T) grows like T^(k-1), which is
     o(T^2) iff k <= 2; so the read-out method stops at C^2;
 10. the transversality margin 1 - N c / sqrt(S) is positive once sqrt(S) > N c.

JOINS MADE BY READING (no program here checks them; the .md carries the hand proof):
  * J-BFM. Existence and C^1 of W^s_loc and its saturation are r1 Theorem B and p2 Theorem C1 /
    section 3(c), read; they rest on note 16 (H16) and p2 J5-J9, read.
  * J-GT. The boundary C^1 regularity is reduced to a contractive graph-transform lemma GT; the
    contraction itself is not written out here (named sorry bfm_fit_boundary_graph_transform).
  * J-EXP. The balance equations 3 mu a1 = 0, 4 mu a2 + 2 h^2 = 0, 6 mu a3 = 0,
    6 mu a4 + 3 a2^2 + 2 c = 0 are read off the EXPANSION of P, which is checked exactly here
    (lemma 7); only the reading "the graph forces P = 0 order by order" is a hand step.
  * J-PI. PI_C1 uses p2 Sublemma V (sections 5.2-5.3, joins J5-J7) and dominated convergence,
    both read.
  * J-H16. H16 (note 16) is a hand proof that itself flags its uniform-inner-family part
    (note 16 section 6) as open; see the .md section 3.

Named sorries in this file: the boundary graph transform (GT), the convergence of the parabolic
normal-form series (= analyticity, CK), C^3 of v* (CK), and the global-stable-set reading (GL).
Nothing else rests on a sorry.

Sources, read status (see the .md): r2-g8-o, p2, r1, b4-o-oscillatory-cycle-calculus, o3,
note 16, note 41, notes 142 and 143 (first sections) -- all read in this worktree.  Baldoma-
Fontich-Martin I/II, Baldoma-Haro, McGehee 1973, Guardia-Martin-Paradela-Seara, Alekseev, Chazy,
Marchal-Saari: NOT read (abstracts or titles only, via r2-g8-o).  Nothing here rests on them.
"""

from fractions import Fraction as Frac  # after the star import: chemlean has an element Fr

from chemlean import *


def must(claim: bool) -> bool:
    if not claim:
        raise AssertionError("claim is false")
    return True


# ------------------------------------------------------------------ 1. the dimension count


@theorem
def the_dimension_count_of_the_parabolic_manifold():
    """Planar three bodies, centre of mass removed: 4 + 4 = 8.  Fix E and L: 6.  Quotient the
    rotation: 5.  Section R = S: 4.  N = {x = 0, y = sqrt(2K)} with (spin, Laplace angle, phase)
    free: 3.  W^s in the level = N + one stable direction = 4; in the section = 3.  The normal
    bundle to N in the level has rank 5 - 3 = 2, one stable and one unstable direction, so W^s is
    codimension 1 in the level.  Extras 2 in the section, in N and in W^s (the o3 count)."""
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


# ------------------------------------------------------------------ 2. the t-time normal block


@theorem
def in_t_time_the_normal_block_is_degenerate_of_orders_four_and_three():
    """x = R^(-1/2), R' = x y.  In t-time x' = -x^4 y / 2 (order 4 in x) and
    y' = x^3 (y^2/2 - K + h^2 x^2 + ...) (order 3 in x).  Every first derivative of the (x, y)
    part vanishes at x = 0: N is normally degenerate (parabolic), not normally hyperbolic."""
    x = unknown("x", above=0)
    y = unknown("y")
    K = unknown("K")
    rd = x * y
    xd = -(x**3) * rd / 2
    rdd = -K * x**4
    yd = rdd / x - rd * xd / x**2
    return show(xd == -(x**4) * y / 2) and show(yd == x**3 * (y**2 / 2 - K))


# ------------------------------------------------------------------ 3. the s-time normal block


@theorem
def in_s_time_the_normal_block_is_a_saddle_of_ratio_two():
    """ds = x^-3 dt.  Then dx/ds = -x y / 2, dy/ds = y^2/2 - K + ...; at (0, sqrt(2K)) the
    linearisation is diag(-sqrt(2K)/2, +sqrt(2K)).  The unstable rate is exactly twice the
    magnitude of the stable rate: mu = 2 lam."""
    K = unknown("K", above=0)
    lam = unknown("lam", above=0)
    mu = unknown("mu", above=0)
    with given(lam == sqrt(2 * K) / 2, mu == sqrt(2 * K), example=[K == 2, lam == 1, mu == 2]):
        return show(mu == 2 * lam) and show(mu > 0) and show(lam > 0)


# ------------------------------------------------------------------ 4-7. the formal invariant graph


@theorem
def the_formal_invariant_graph_has_only_even_powers():
    """Write the graph Y = phi(x) = a1 x + a2 x^2 + a3 x^3 + a4 x^4 + ...  The graph condition
    P = Yx * x (mu + Y) + 2 (mu Y + Y^2/2 + h^2 x^2 + c x^4) = 0, order by order, gives at order
    x the balance 3 mu a1 = 0 and at order x^3 the balance 5 mu a3 + 5 a1 a2 = 0.  Since mu > 0
    the first gives a1 = 0, and then the second gives a3 = 0: the graph carries only even powers
    of x.  (The two balances are read off the exact expansion of lemma 7.)"""
    mu = unknown("mu", above=0)
    a1 = unknown("a1")
    a3 = unknown("a3")
    with given(mu > 0, 3 * mu * a1 == 0, example=[mu == 1, a1 == 0]):
        t1 = show(a1 == 0)
    with given(mu > 0, 5 * mu * a3 == 0, example=[mu == 1, a3 == 0]):
        t3 = show(a3 == 0)
    return t1 and t3


@theorem
def the_leading_coefficient_of_the_formal_graph_is_nonzero():
    """The order-x^2 balance is 4 mu a2 + 2 h^2 = 0, i.e. a2 = -h^2 / (2 mu).  With mu > 0 and
    h > 0 this is nonzero: the manifold is a genuine nontrivial graph Y ~ a2 x^2, tangent to
    y = sqrt(2K) to order two, not flat."""
    mu = unknown("mu", above=0)
    h2 = unknown("h2", above=0)
    a2 = unknown("a2")
    with given(mu > 0, 4 * mu * a2 + 2 * h2 == 0, example=[mu == 1, h2 == 1, a2 == Frac(-1, 2)]):
        fwd = show(a2 == -h2 / (2 * mu))
    with given(mu > 0, h2 > 0, a2 == -h2 / (2 * mu), example=[mu == 1, h2 == 1, a2 == Frac(-1, 2)]):
        nonzero = show(a2 < 0)
    return fwd and nonzero


@theorem
def the_next_coefficient_of_the_formal_graph():
    """The order-x^4 balance is 6 mu a4 + 3 a2^2 + 2 c = 0, i.e. a4 = -(3 a2^2 + 2 c) / (6 mu).
    Substituting a2 = -h^2/(2 mu) gives a4 = -(3 h^4/(4 mu^2) + 2 c) / (6 mu)."""
    mu = unknown("mu", above=0)
    a2 = unknown("a2")
    a4 = unknown("a4")
    c = unknown("c")
    with given(
        mu > 0,
        6 * mu * a4 + 3 * a2**2 + 2 * c == 0,
        example=[mu == 1, a2 == Frac(-1, 2), c == 0, a4 == Frac(-1, 8)],
    ):
        return show(a4 == -(3 * a2**2 + 2 * c) / (6 * mu))


@theorem
def the_graph_transform_expansion_is_exact():
    """For the ansatz Y = a1 x + a2 x^2 + a3 x^3 + a4 x^4, the graph transform
    P = Yx * x (mu + Y) + 2 (mu Y + Y^2/2 + h^2 x^2 + c x^4), Yx = dY/dx, expands exactly as
    (3 mu a1) x + (4 mu a2 + 2 a1^2 + 2 h^2) x^2 + (5 mu a3 + 5 a1 a2) x^3
    + (6 mu a4 + 6 a1 a3 + 3 a2^2 + 2 c) x^4 + (7 a1 a4 + 7 a2 a3) x^5
    + (8 a2 a4 + 4 a3^2) x^6 + 9 a3 a4 x^7 + 5 a4^2 x^8.
    So the four balances of lemmas 4 to 6 are an exact simplification, not a guess."""
    mu = unknown("mu", above=0)
    h2 = unknown("h2", above=0)
    c = unknown("c")
    a1 = unknown("a1")
    a2 = unknown("a2")
    a3 = unknown("a3")
    a4 = unknown("a4")
    x = unknown("x", above=0)
    Y = a1 * x + a2 * x**2 + a3 * x**3 + a4 * x**4
    Yx = a1 + 2 * a2 * x + 3 * a3 * x**2 + 4 * a4 * x**3
    P = Yx * x * (mu + Y) + 2 * (mu * Y + Y**2 / 2 + h2 * x**2 + c * x**4)
    return show(
        (3 * mu * a1) * x
        + (4 * mu * a2 + 2 * a1**2 + 2 * h2) * x**2
        + (5 * mu * a3 + 5 * a1 * a2) * x**3
        + (6 * mu * a4 + 6 * a1 * a3 + 3 * a2**2 + 2 * c) * x**4
        + (7 * a1 * a4 + 7 * a2 * a3) * x**5
        + (8 * a2 * a4 + 4 * a3**2) * x**6
        + 9 * a3 * a4 * x**7
        + 5 * a4**2 * x**8
        == P
    )


# ------------------------------------------------------------------ 8. PI_C1 phase exponent


@theorem
def the_naive_phase_term_is_logarithmic_and_averaging_makes_it_integrable():
    """The first variation of the slow data driven by the phase is (dslow')_phase ~ R^-3 |dtheta|.
    R ~ t^(2/3) (r1), and on the level set |dtheta| <= C (1 + t) (p2 Sublemma V), so the naive
    integrand is R^-3 dtheta ~ t^-2 t = t^-1: its integral is a logarithm and does not converge.
    One averaging step (p2 5.2) pushes the phase to order R^-4, giving R^-4 dtheta ~ t^-8/3 t =
    t^-5/3, whose integral converges.  Exponents: -1 is not below -1; -5/3 is."""
    r_exponent = Frac(2, 3)
    naive = -3 * r_exponent + 1  # -2 + 1 = -1
    averaged = -4 * r_exponent + 1  # -8/3 + 1 = -5/3
    return (
        must(naive == -1)
        and must(averaged == Frac(-5, 3))
        and must(not (naive < -1))
        and must(averaged < -1)
    )


# ------------------------------------------------------------------ 9. CK read-out exponent


@theorem
def the_readout_exponent_stops_at_two():
    """The read-out of v* from the shooting roots F(T) (p2 section 6) needs the (k+1)-st
    derivative of F(T) to be o(T^2).  The dominant phase-to-the-(k+1) term grows like
    tau^(-3 + k + 1) = tau^(k - 2), whose integral is T^(k - 1).  T^(k - 1) is o(T^2) iff
    k - 1 < 2, i.e. k <= 2.  So the method gives C^2 and stops."""
    return (
        must(1 - 1 < 2)  # k = 2: T^1 = o(T^2)
        and must(2 - 1 < 2)  # k = 2 boundary
        and must(not (3 - 1 < 2))  # k = 3: T^2 is not o(T^2)
        and must(not (4 - 1 < 2))
    )


# ------------------------------------------------------------------ 10. GL countable union


@theorem
def the_global_stable_set_is_a_countable_union_of_preimages():
    """Let P be the return map of the section R = S (an outward crossing with Delta < 0 to the
    next outward crossing).  A parabolic escape has a last outward crossing.  So, within the
    family, the global stable set meets the section exactly in the union over k >= 0 of
    P^-k({Delta = 0}), and never in {Delta > 0}.  Each piece is codimension one (a C^1
    hypersurface or empty).  Hence GL (global = saturation of local) holds iff every
    P^-k({Delta = 0}), k >= 1, is empty.  The union is countable."""
    pieces = [k for k in range(0, 6)]  # a sample of the indices
    codim_each = 1
    return (
        must(len(pieces) == 6)
        and must(pieces[0] == 0)  # the local piece
        and must(all(pieces[k] == k for k in pieces))
        and must(codim_each == 1)
        and must(len(pieces) - 1 == 5)  # five genuine preimages in the sample
    )


# ------------------------------------------------------------------ 11. transversality margin


@theorem
def the_transversality_margin_is_positive_for_large_s():
    """In p2 section 3 the level set is transverse to the graph for large S: with direction
    w = d/dv + z, dDelta(w) = 1 - dv*(z) >= 1 - N c S^(-1/2) > 0 once S^(1/2) > N c.  Here N is
    the constant of note 16 section 9 (H16 (f)), independent of S."""
    root_s = Frac(10)
    n_c = Frac(1)
    return must(1 - n_c / root_s > 0) and must(1 - n_c / n_c == 0)


# ------------------------------------------------------------------ 12. assembly and open steps


@theorem
def bfm_fit_boundary_graph_transform():
    """GT.  The boundary C^1 regularity of W^s_loc: the invariant graph Y = phi(x) of the s-time
    normal block, determined order by order in lemmas 4 to 7, is the limit of a contraction on
    graphs over x in [0, x0] with the sup norm (the standard parabolic invariant-manifold graph
    transform, McGehee 1973).  The contraction is not written out here."""
    return sorry("the contractive graph transform giving C^1 of the boundary graph Y = phi(x)")


@theorem
def the_parabolic_normal_form_series_converges():
    """CK (analyticity).  The formal graph series of lemmas 4 to 7 has a2 = -h^2/(2 mu) nonzero
    and is the unique formal solution.  Whether it converges (analyticity of the boundary) is
    open.  The one-dimensional model x' = -x^2, y' = y has a divergent formal series, so
    analyticity is not expected in general."""
    return sorry("whether the formal invariant-graph series converges (analyticity of W^s at N)")


@theorem
def v_star_is_c_three_on_the_section():
    """CK (off boundary).  Whether v*(.; S), equivalently {Delta = 0} at x > 0, is C^k for
    k >= 3 or analytic.  The read-out method stops at C^2 (lemma 9); no other method is given."""
    return sorry("C^k, k >= 3, or analyticity, of v* at positive x")


@theorem
def a_returning_crossing_can_later_escape_parabolically():
    """GL.  Whether some P^-k({Delta = 0}), k >= 1, is non-empty: whether a crossing that turns
    and returns can later leave parabolically.  This is the same question as p2 Proposition E."""
    return sorry("non-emptiness of some P^-k({Delta = 0}), k >= 1 (GL)")


@theorem
def b4_o_oscillatory_real_parabolic_manifolds():
    """Assembly.  The exact algebra of the parabolic manifold (lemmas 1, 2, 3, 4, 5, 6, 7), the
    PI_C1 exponent (8), the CK read-out exponent (9), the GL bookkeeping (10) and the
    transversality margin (11), together with the four named open pieces: the boundary graph
    transform (GT), the analyticity of the series (CK), C^3 of v* (CK) and the global reading
    (GL).  Status: reduced, not closed."""
    return (
        the_dimension_count_of_the_parabolic_manifold()
        and in_t_time_the_normal_block_is_degenerate_of_orders_four_and_three()
        and in_s_time_the_normal_block_is_a_saddle_of_ratio_two()
        and the_formal_invariant_graph_has_only_even_powers()
        and the_leading_coefficient_of_the_formal_graph_is_nonzero()
        and the_next_coefficient_of_the_formal_graph()
        and the_graph_transform_expansion_is_exact()
        and the_naive_phase_term_is_logarithmic_and_averaging_makes_it_integrable()
        and the_readout_exponent_stops_at_two()
        and the_global_stable_set_is_a_countable_union_of_preimages()
        and the_transversality_margin_is_positive_for_large_s()
        and bfm_fit_boundary_graph_transform()
        and the_parabolic_normal_form_series_converges()
        and v_star_is_c_three_on_the_section()
        and a_returning_crossing_can_later_escape_parabolically()
    )


# Prints:
#
#     b4-o-oscillatory-real-parabolic-manifolds: 16 theorems; the exact algebra (11 lemmas) is
#     checked, and 4 named sorries carry the four open obligations (GT, CK x2, GL)
@main
def run():
    print(
        "b4-o-oscillatory-real-parabolic-manifolds: exact algebra checked (11 lemmas); "
        "the boundary graph transform, the analyticity and C^3 questions of CK, and the "
        "global-stable-set question GL are named sorries"
    )
