"""Scalar steps and named textbook sorries of the lemma r3-k6-herman-topology-sources (see the markdown beside it).

Round 3. The eight quoted statements of r2-g4-annulus-topology (JCT, ARC, COV, IFT, WS, C1M, ST, CL) are replaced by
citations that were checked against real texts (Hatcher, Milnor, Lee, Hirsch, Willard). COV is no longer a sorry
of its own: the markdown shows it from unique path lifting. CL is dropped, because h43 does not use it.

Joins by reading, which no program here checks: each sorry below (a textbook theorem, cited with its number), the
hand derivation of the boundary part of the Jordan curve theorem, the passage from loops in T x R to straight-line
homotopies in R^2, and the conventions that match Lee's boundary orientation to the one of r2-g4-annulus-topology.

Orientation: omega = d lambda ^ d r, omega(u, v) = u_lambda v_r - u_r v_lambda. Outward normal first.
"""

from chemlean import *

# ---------------------------------------------------------------- COV: straight-line homotopy in the cover


@theorem
def the_straight_line_homotopy_keeps_both_ends_fixed():
    """Two lifts g, h of loops of degree k, both starting at p. Put H(s, t) = (1 - t) g(s) + t h(s).

    At s = 0: (1 - t) p + t p = p. At s = 1: g(1) = h(1) = p + k, so H(1, t) = p + k. So every H(., t) is a path from p
    to p + k, and its projection to T x R is a loop. (Base point fixed, so this is a based homotopy.)
    """
    p, k, t = unknown("p"), unknown("k"), unknown("t")
    return show((1 - t) * p + t * p == p) and show((1 - t) * (p + k) + t * (p + k) == p + k)


@theorem
def the_straight_line_homotopy_commutes_with_translation():
    """H is built from lifts, and a deck translation by j acts on both. (1 - t)(x + j) + t (y + j) = ((1 - t) x + t y) + j.

    So H descends to a map into T x R = R^2 / Z, and the homotopy is well defined downstairs.
    """
    x, y, j, t = unknown("x"), unknown("y"), unknown("j"), unknown("t")
    return show((1 - t) * (x + j) + t * (y + j) == ((1 - t) * x + t * y) + j)


@theorem
def degree_zero_means_the_lift_closes_up():
    """Degree 0: the lift runs from p to p + 0 = p. Then the straight-line homotopy to the constant lift p stays in R^2
    and the end points agree for all t: (1 - t) p + t p = p. So a loop of degree 0 is null-homotopic.
    """
    p, t = unknown("p"), unknown("t")
    return show(p + 0 == p) and show((1 - t) * p + t * p == p)


@theorem
def the_degree_of_a_lift_is_the_line_integral_of_d_lambda():
    """For a smooth loop with lift g(s) = (x(s), y(s)): the integral of d lambda along the loop is x(1) - x(0).

    With g(1) = g(0) + (k, 0) this is k. (Fundamental theorem of calculus, pulled back by the covering.)
    """
    x0, k = unknown("x0"), unknown("k")
    return show((x0 + k) - x0 == k)


@theorem
def a_homotopy_of_loops_cannot_change_the_degree():
    """The end point of the lift of H(., t) is p_t + k_t, with k_t in Z, continuous in t, and k_t = k_0 for the first slice.

    Integer valued and continuous means constant; the check here is only the arithmetic of the difference:
    if |k_t - k_0| < 1 and both are integers then k_t = k_0.
    """
    d = unknown("d")
    with given(d**2 < 1, d * (d - 1) * (d + 1) == 0):
        return show(d == 0)


# ---------------------------------------------------------------- ST: the boundary orientation of Lee matches r2


@theorem
def lee_outward_normal_first_matches_the_orientation_used_in_r2():
    """On the half plane H = {y >= 0} the outward normal is (0, -1). Lee orients dH so that (N, v) is positive.

    omega((0, -1), (1, 0)) = 0 * 0 - (-1) * 1 = 1 > 0, so the boundary runs in the direction of growing x.
    This is the 'side rule' of r2: a region on the +n side of an upward-oriented curve gives sign +1.
    """
    return show(0 * 0 - (-1) * 1 == 1)


@theorem
def stokes_on_the_half_plane_for_a_dx():
    """alpha = a dx. Then d alpha = - a_y dx ^ dy. The y-integral of -a_y over y >= 0 is a(x, 0) when a vanishes at infinity.

    So the integral of d alpha over H is the integral of a(x, 0) dx, the boundary integral with growing x: no stray sign.
    """
    a0, ainf = unknown("a0"), unknown("ainf")
    with given(ainf == 0):
        return show(-(ainf - a0) == a0)


# ---------------------------------------------------------------- WS: the closeness bookkeeping, with Hirsch 2.2.6


@theorem
def a_constant_tolerance_is_a_strong_neighbourhood_on_every_chart():
    """Hirsch's strong basic neighbourhood asks |g - f| < eps_i on the compact piece K_i of chart i, for every i.

    Take every eps_i = delta/3. The pieces K_i cover Z, so |g - f| < delta/3 everywhere. Then, with a regular value
    |c| < delta/3 and |f| < delta on the part of the curve {g = c}: |f| <= |f - g| + |g - c| + |c| < delta/3 + 0 + delta/3.
    """
    delta, df, dc = unknown("delta"), unknown("df"), unknown("dc")
    with given(delta > 0, df < delta / 3, dc < delta / 3):
        return show(df + dc < 2 * delta / 3) and show(2 * delta / 3 < delta)


# ---------------------------------------------------------------- the named textbook statements (sorries)
# Each says which text and number it rests on, and whether the statement was read there.


@theorem
def jordan_curve_theorem_two_components():
    """Sorry JCT(a): Hatcher, Algebraic Topology, Prop. 2B.1(b), p. 169, with n = 2, k = 1, and the paragraph after it.

    An embedded S^1 in S^2 has a complement with exactly two path components, which are the components.
    """
    return sorry("Hatcher Prop 2B.1(b) p.169: statement and the paragraph after it read; proof of (b) not read")


@theorem
def complement_of_an_arc_in_the_sphere_is_connected():
    """Sorry JCT(b'): Hatcher Prop. 2B.1(a), p. 169: for an embedding h of D^1 in S^2, S^2 minus the arc is connected.

    With the hand argument of the markdown (section 2) it gives that J is the frontier of each component.
    """
    return sorry("Hatcher Prop 2B.1(a) p.169: statement read, and the induction step of its proof read")


@theorem
def path_connected_open_sets_in_a_surface_and_arcs():
    """Sorry ARC: Willard, General Topology, Thm 27.5 (connected + locally path connected => path connected) and

    Cor. 31.6 (a Hausdorff space is path connected iff it is arcwise connected). Open sets of Z are locally path connected.
    """
    return sorry("Willard 27.5 (read in full with proof), 31.2 and 31.6 (statements read; proof of 31.5 not read)")


@theorem
def unique_path_and_homotopy_lifting_for_a_covering():
    """Sorry COV-lift: Hatcher Prop. 1.30, p. 60 (homotopy lifting, unique), and Thm 1.7, p. 29 (pi_1(S^1) = Z).

    R^2 -> T x R is a covering because it is a product of the coverings R -> T and R -> R (the identity).
    """
    return sorry("Hatcher Prop 1.30 p.60 and Thm 1.7 p.29: statements read; proof of 1.30 refers to 1.7 and was not read")


@theorem
def inverse_function_theorem_milnor():
    """Sorry IFT: Milnor, Topology from the Differentiable Viewpoint, section 1, p. 4: f smooth from U open in R^k to R^k,

    df_x nonsingular => f maps some open U' around x diffeomorphically onto an open set f(U')."""
    return sorry("Milnor p.4: statement read; Milnor sends the proof to Apostol p.144 and Dieudonne p.268, not read")


@theorem
def smooth_functions_are_dense_in_the_strong_topology():
    """Sorry WS(a): Hirsch, Differential Topology, Ch. 2, Thm 2.6, p. 49: for C^s manifolds M, N, 1 <= s <= infinity,

    C^s(M, N) is dense in C^r_S(M, N) for 0 <= r < s. Here M = Z, N = R, s = infinity, r = 0.
    """
    return sorry("Hirsch Thm 2.2.6 p.49: statement and the strong topology read; the proof was not read")


@theorem
def regular_values_are_dense_sard_brown():
    """Sorry WS(b): Milnor p. 10 (Sard) and p. 11 (Corollary, A. B. Brown): the regular values of a smooth map M -> N are dense.

    Also Lee, Introduction to Smooth Manifolds, 2nd ed., Thm 6.10 (Sard).
    """
    return sorry("Milnor p.10-11 statements read; proof of Sard (Milnor section 3) not read; Lee 6.10 statement read")


@theorem
def regular_level_and_sublevel_sets():
    """Sorry WS(c): Milnor Lemma 1 (p. 11): preimage of a regular value is a smooth manifold of dimension m - n.

    Milnor Lemma 3 (p. 12): for g: M -> R with 0 a regular value and M without boundary, {g >= 0} is a smooth manifold
    with boundary g^{-1}(0). Lee Prop. 5.47(a), p. 121: the sublevel set of a regular value is a regular domain.
    """
    return sorry("Milnor Lemma 1 (with proof, read), Lemma 3 (statement read, 'proof is just like Lemma 1'); Lee 5.47 statement read")


@theorem
def compact_one_manifolds_are_finite_unions_of_circles():
    """Sorry C1M: Milnor, Appendix p. 55: a smooth connected 1-manifold is diffeomorphic to S^1 or to an interval.

    Compact without boundary: finitely many components (they are open); each is compact, so S^1 (a compact interval has
    boundary points). Milnor p. 14, in the proof of Lemma 5, says the same for compact 1-manifolds with boundary.
    """
    return sorry("Milnor Appendix p.55-57: statement and most of the proof read; the last step of the proof was skimmed")


@theorem
def stokes_theorem_on_an_oriented_manifold_with_boundary():
    """Sorry ST: Lee, Introduction to Smooth Manifolds, 2nd ed., Thm 16.11, p. 411: M oriented smooth n-manifold with

    boundary, w a compactly supported smooth (n-1)-form: integral over M of dw = integral over dM of w, with the
    induced orientation of Prop. 15.24 (outward-pointing vector first). Prop. 16.6(c) gives positivity.
    """
    return sorry("Lee Thm 16.11 and its proof read; Prop 15.24 and Prop 16.6(c) statements read")
