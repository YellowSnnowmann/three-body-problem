"""Scalar and exponent checks for lemma h4-k4-cnew-d-uniform-a1 (see the .md).

Setting.  H3's A1 is the statement that the traverse enters a fixed neighbourhood of the
approximate graph z_*(t) on the section, in the norm of h44-tube-entry-growth.  The four normal
coordinates are (u1, u2, phi, v); the base is (lambda, t).  The task asks for A1 "in the
xi-weighted norm" with every constant free of d = p^s.

The previous pass read h44 section 5's auxiliary block paragraph as forcing the fast weight
w = Theta(p^-5), called A1 a pinning to order p^5, and reduced A1 to a new dynamical statement
S-graph.  This file checks the scalar and exponent bookkeeping of the corrected analysis:

  T1  the lower-left block b_sf is NOT pinned by the sources.  Note 184 section 3 says it is
      "bounded" (an upper bound, O(1)) and, in the same section's final form, that all
      off-diagonal parts are inside r with C^1 norm O_d(p^12).  Three readings give three
      weights: b_sf = Theta(1) -> w = Theta(p^-5); b_sf = p^2 -> w = Theta(p^-3); b_sf = C p^12
      -> w = O(1) works.  So the weight, hence A1's fast row, is not pinned by the sources.
  T2  the final-form reading needs no weight: the product condition 576 b_fs b_sf <= a^2 holds
      for p below a fixed threshold when both blocks carry p^12.
  T3  a fixed box does not give the pinning row: with a fast weight w >= 24 b_sf/a and b_sf >= B,
      A1's fast row reads |delta u| <= (rho kappa/(24 B)) p^5, which is the box half-width 2r
      times the factor (rho kappa/(48 B r)) p^5 -> 0.  The box and the pinning differ by p^5.
  T4  the unweighted A1 follows from the box: |u - u_*| <= |u| + |u_*| <= 2r, and the slow rows
      are <= 2r; so A1 holds with radius rho = 2r, free of d.
  T5  the direction of h44's growth: a stable row decays forward, so a bound at a later node does
      not bound the first node; an unstable row grows forward, so the far-node bound controls the
      unstable component of the first node.  Hence A1's pinning reading needs a first-node input.
  T6  the xi-weighted inner weight xi^-3 is not h44's fast weight p^-5: they agree only at s = 5/3.
  T7  h44's A4 budget: the O_d(p^12) remainder of note 184's final form is d-uniform only as
      C p^m xi^b with C free of d; then eps <= C p^12 xi^4 <= a/24 is a d-free condition.
  T8  a finite list of d-free positive thresholds has a positive minimum (the assembly budget).
  T9  the exterior chart's xi^3 tide removes H32's R1 ceiling.  H32's R1 comes from h311's
      condition p^4 <= d/C, which exists to keep the unweighted tide C p^6 below the band level
      d p^2; for d = p^s that is C p^{4-s} <= 1, a ceiling s < 4.  The exterior chart measures the
      same tide as C p^6 xi^3 with xi = Theta(d) = Theta(p^s) (note 185 (1)), so the comparison
      C p^6 xi^3 <= d p^2 reads C p^{4+2s} <= 1, a bound on p alone for every s > 0.  So the chart
      removes the power ceiling in H32's R1.

Joins by reading (no program checks these; named sorries at the end): H32, Jgraph, C-xi, S-xi,
S-dyn, W-AMB, ENTRY, SCALE, and (recorded only, not used) S-graph.  ENTRY separates the entry node
from h323's central portion; SCALE is the reading of A1 in note 183 (2)'s divided-row units, not
note 184's p^12-scaled y; S-dyn is open because h332's M1, M2 depend on eps(d) (not d-free).
"""

from chemlean import *


# ---------------------------------------------------------------- T1
@theorem
def the_three_readings_of_the_lower_left_block_give_three_weights():
    """The coupling balance 24 b_sf/a <= w (a = kappa p^5).  b_sf = Theta(1) gives
    w = 24 b_sf/a = (24/kappa) p^-5; b_sf = Theta(p^2) gives (24/kappa) p^-3.  The two differ by
    p^2, so the weight is not pinned by note 184's word "bounded" (an upper bound, O(1))."""
    p, kappa = unknown("p"), unknown("kappa")
    with given(p > 0, p < 1, kappa > 0, example=[p == exact("1/2"), kappa == 1]):
        a = kappa * p**5
        return (
            show(24 * 1 / a == (24 / kappa) * p**-5)
            and show(24 * p**2 / a == (24 / kappa) * p**-3)
            and show(p**-3 < p**-5)
        )


# ---------------------------------------------------------------- T2
@theorem
def the_final_form_needs_no_weight():
    """Note 184 section 3's final form y+ = D y + r has both coupling blocks inside r, C^1 norm
    O(p^12).  With b_fs = C p^12, b_sf = C1 p^12 the product condition 576 b_fs b_sf <= a^2 reads
    576 C C1 p^14 <= kappa^2, a condition on p alone (both C are free of d up to the O_d question
    of T7); then w = 1 works and A1's fast row is the unweighted one."""
    C, C1, kappa, p = (unknown(n) for n in ("C", "C1", "kappa", "p"))
    with given(
        C > 0,
        C1 > 0,
        kappa > 0,
        p > 0,
        576 * C * C1 * p**14 <= kappa**2,
        example=[C == 1, C1 == 1, kappa == 1, p == exact("1/2")],
    ):
        a = kappa * p**5
        return show(576 * (C * p**12) * (C1 * p**12) <= a * a)


# ---------------------------------------------------------------- T3
@theorem
def a_fixed_box_leaves_a_p_fifth_gap_to_the_pinning():
    """A1's fast row in a norm with fast weight w >= 24 b_sf/a and b_sf >= B is
    |delta u| <= rho/w <= (rho kappa/(24 B)) p^5 — a pinning to order p^5.  The box half-width is
    2r.  The ratio pinning/(2r) = (rho kappa/(48 B r)) p^5 -> 0, so the box does not imply the
    pinning: they differ by a relative gap 1 - O(p^5)."""
    p, kappa, B, rho, r = (unknown(n) for n in ("p", "kappa", "B", "rho", "r"))
    with given(
        p > 0,
        p < 1,
        kappa > 0,
        B > 0,
        rho > 0,
        r > 0,
        example=[p == exact("1/2"), kappa == 1, B == 1, rho == 1, r == 1],
    ):
        a = kappa * p**5
        w = 24 * B / a
        return (
            show(rho / w == (rho * kappa / (24 * B)) * p**5)
            and show(
                (rho * kappa / (24 * B)) * p**5 / (2 * r) == (rho * kappa / (48 * B * r)) * p**5
            )
            and show(p**5 < 1)
        )


# ---------------------------------------------------------------- T4
@theorem
def the_unweighted_A1_follows_from_the_box():
    """H32's box gives |u| <= r and (Jgraph, u_* = O(p)) |u_*| <= r.  Then |u - u_*| <= 2r, and
    the slow rows are <= 2r by the box, phi_* in pi Z and v_* = O(p).  So A1 holds in the
    unweighted eigenbasis norm with radius rho = 2r, free of d."""
    u, us, r = (unknown(n) for n in ("u", "us", "r"))
    with given(r > 0, -r <= u, u <= r, -r <= us, us <= r, example=[u == 0, us == 0, r == 1]):
        return show(u - us <= 2 * r) and show(-2 * r <= u - us)


# ---------------------------------------------------------------- T5
@theorem
def a_stable_row_decays_forward_so_the_first_node_is_free():
    """A stable row has |d_s| <= 1-a; v_{j+1} = d_s v_j with v_0 = V gives v_1 = (1-a)V < V.  So a
    bound at node 1 does not bound V = v_0.  A1's pinning at the traverse entry is a first-node
    statement, and H3's box is a statement about every node in the unweighted norm only."""
    V, a = unknown("V"), unknown("a")
    with given(V > 0, a > 0, a < 1, example=[V == 1, a == exact("1/2")]):
        return show((1 - a) * V < V) and show((1 - a) * V > 0)


@theorem
def an_unstable_row_grows_forward_so_the_far_node_bounds_it():
    """An unstable row has |d_u| >= 1+a; v_{j+1} >= (1+a) v_j for v_j > 0.  So the far-node value
    m_n <= rho bounds the unstable component at node 0 by rho (1+a)^{-n} (h44's entry count).
    Only the unstable component is bounded this way; the stable one is free."""
    V, a = unknown("V"), unknown("a")
    with given(V > 0, a > 0, a < 1, example=[V == 1, a == exact("1/2")]):
        return show((1 + a) * V > V)


# ---------------------------------------------------------------- T6
@theorem
def the_xi_weight_and_h44s_fast_weight_agree_only_at_s_five_thirds():
    """xi = Theta(d) = Theta(p^s) (note 185 (2): W = q0 xi, W = 1 - e = O(t), t in [2d, 5d]).
    The xi-weighted inner weight xi^-3 is p^(-3s); h44's auxiliary fast weight is p^-5.  They
    agree only at s = 5/3; at s = 1 they are p^-3 and p^-5."""
    p = unknown("p")
    with given(p > 0, p < 1, example=[p == exact("1/2")]):
        return show(3 * exact("5/3") == 5) and show(p**-3 < p**-5)


# ---------------------------------------------------------------- T7
@theorem
def the_exterior_remainder_is_d_uniform_with_a_xi_weight():
    """h44's A4 needs eps_c <= a/24 with a = kappa p^5.  Note 184's final form gives the remainder
    with an O_d constant; the exterior chart (note 185 (1), (2)) gives it as C p^m xi^b with C
    free of d.  With the remainder at p^12 xi^4 and 24 C p^7 xi_max^4 <= kappa, the condition
    24 C p^12 xi^4 <= kappa p^5 holds, and the hypothesis on p is free of d (xi_max fixed)."""
    C, kappa, p, xi, ximax = (unknown(n) for n in ("C", "kappa", "p", "xi", "ximax"))
    with given(
        C > 0,
        kappa > 0,
        p > 0,
        p < 1,
        xi >= 0,
        ximax > 0,
        xi <= ximax,
        xi**4 <= ximax**4,
        24 * C * p**7 * ximax**4 <= kappa,
        example=[C == 1, kappa == 1, p == exact("1/2"), xi == exact("1/4"), ximax == exact("1/2")],
    ):
        return show(24 * C * p**12 * xi**4 <= kappa * p**5)


# ---------------------------------------------------------------- T8
@theorem
def finite_d_free_budget():
    """A finite list of d-free positive thresholds has a positive minimum; that minimum is the
    p-threshold of the assembly, and it depends only on the masses and xi_max."""
    p1, p2, p3 = (unknown(n) for n in ("p1", "p2", "p3"))
    with given(p1 > 0, p2 > 0, p3 > 0, example=[p1 == 1, p2 == 2, p3 == 3]):
        return show(p1 / 2 > 0) and show(p1 / 2 <= p1) and show(p1 * p2 * p3 > 0)


# ---------------------------------------------------------------- T9
@theorem
def the_xi_weight_removes_the_p_four_ceiling_in_h32s_R1():
    """H32's R1 is h311's condition p^4 <= d/C, taken so that the unweighted tide C p^6 stays below
    the band level d p^2; for d = p^s that is C p^{4-s} <= 1, i.e. a ceiling s < 4.  The exterior
    chart (note 185 (1)) measures the same tide as C p^6 xi^3 with xi = Theta(d) = Theta(p^s), so
    the comparison C p^6 xi^3 <= d p^2 reads C p^{4+2s} <= 1, a bound on p alone for every s > 0.
    The weighted tide exponent 6+3s exceeds the band exponent s+2 by 4+2s > 0."""
    p, C, s = unknown("p"), unknown("C"), unknown("s")
    with given(p > 0, p < 1, C > 0, s > 0, example=[p == exact("1/2"), C == 1, s == 1]):
        return show(6 + 3 * s > s + 2) and show(4 + 2 * s > 0) and show(4 - s < 4)


# ---------------------------------------------------------------- joins
@theorem
def joins_of_the_d_uniform_A1():
    """Steps that rest on reading, named so --sorries lists them."""
    return (
        sorry(
            "H32: the alignment box of h323 J8 (for every fixed r and every d <= d_U there is "
            "p*(d, r) with the central traverse in U(r): |u1|, |u2| < r, |v| < r, "
            "dist(phi, pi Z) < r, in one component).  Supplies A1's slow pair and the box of T4.  "
            "A read join (its J1 to J9); its p* depends on d."
        )
        and sorry(
            "Jgraph: the graph value satisfies u_* = O(p) (note 183 section 4: the fast "
            "equilibrium is u1 = 0, u2 = -w Y1/8 with Y1* = 0 at the alignment, so u_* = 0; the "
            "O(p) form is h24 section 2, only the upper bound).  Used by T4.  Read."
        )
        and sorry(
            "C-xi: h44's A4 error budget in the exterior-chart norm — eps_c, eps_t, eps_n each "
            "<= a/24 with a = kappa p^5, where each error is C p^m xi^b with C FREE OF d (note "
            "185 (1), (2): the remainder is O(p^12 xi^3), the change O(p^6 xi^3)/O(p^7 xi^4)).  "
            "This is what makes h44's lemma d-uniform.  Read, not rederived; it is the "
            "exterior-chart form of the O_d remainders of note 184 section 3."
        )
        and sorry(
            "S-xi: the exterior-chart change of note 185 (2), with xi-weights and constants free "
            "of d (inner O(p^6 xi^3); N, zeta O(p^7 xi^4); xi O(p^7 xi^5)).  Supplied "
            "proved-conditional by the sibling leaf h4-k4-cnew-xi-weighted-lie-series on two "
            "textbook inputs T-Cauchy and T-Flow.  Read, not rederived."
        )
        and sorry(
            "S-dyn: the exterior-chart slow rates |D0 C| <= (M1 + eta) p^4 and "
            "|D0 phi - (C - sigma p)| <= (M2 + eta) p^3.  h332 section 1 states M1, M2 depend on "
            "eps(d) ~ d and DECLINES the d-free claim (M1, M2 ~ 1/W ~ 1/d); note 185 section 3's "
            "'uniformly bounded derivatives' is not a d-free pair.  No leaf read here supplies "
            "one, so this join is OPEN, not read as d-free."
        )
        and sorry(
            "W-AMB: which norm h44 section 5 intends.  Its auxiliary block paragraph gives the "
            "weighted reading (w >= 24 b_sf/a, w of order p^-5 if b_sf = Theta(1)); its own "
            "remark and note 184 section 3's final form (b_fs, b_sf inside r, C^1 norm O_d(p^12)) "
            "give the unweighted reading (T2, T4).  A textual/structural reading, not a "
            "derivation; the two readings give different A1."
        )
        and sorry(
            "ENTRY: h323's box U(r) holds on the central portion n1 < n < n2 (h323 section 3), "
            "where n1 is the last node with t_{n1} >= 5d.  A1 as posed is at the entry, the node "
            "where t first reaches 5d, which is n1 (or adjacent) and is NOT in n1 < n < n2.  "
            "Extending the box by that node is not stated by h323; h44 section 6 lets H44 run on "
            "a sub-prefix, which is a restriction of A1 as posed.  Read, and recorded, not taken "
            "silently."
        )
        and sorry(
            "SCALE: h323's box coordinates (u1,u2,phi,v) are note 183 (2)'s divided rows (normal "
            "displacement).  h44's A1 is 'scaled as in note 184 section 3', which also defines "
            "T = t/p^12, y = (normal displacement)/p^12.  This leaf reads A1 in the divided-row "
            "(v) units (as map-h33-transfer and transfer-two-ends do); if A1 were in the "
            "p^12-scaled y, a physical box |u| < r would give |y| < r/p^12, not <= rho <= 1, and "
            "T4 would fail.  A reading join."
        )
        and sorry(
            "S-graph (recorded, not used by this leaf): the pinning reading's entry condition "
            "|u - u_*(t)| = O(p^6 xi^3), constants free of d.  Not proved, and no cited source "
            "states it.  It is the necessary entry input of the weighted reading (T5); under the "
            "final-form reading (T4) it is not needed."
        )
    )
