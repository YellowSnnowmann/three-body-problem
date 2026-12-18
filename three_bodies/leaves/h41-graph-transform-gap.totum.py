"""Scalar steps of the graph transform for H41 (leaf h41-graph-transform-gap).

Joins by reading (also listed in h41-graph-transform-gap.md): the Faa di Bruno
count that bounds each composition, the bounds on F, D, r taken from note 184
section 3, the extension to the whole cylinder, and the Arzela-Ascoli step.
Since 2026-12-17 J5 is shown, with this reading (G1 to G3):
  G1  n_s(h)(f_h(x)) = D_s h_s(x) + r_s(x, h(x)), as f_h^-1(f_h(x)) = x, and
      D_u n_u(h)(x) = h_u(f_h(x)) - r_u(x, h(x)), by the definition of n (section 5);
  G2  the map sends (x, h(x)) to (f_h(x), D h(x) + r(x, h(x))), which is on the graph
      exactly when D h(x) + r(x, h(x)) = h(f_h(x)) (the definition of invariance);
  G3  f_h = id + G_h, with G_h periodic in lambda and |D G_h| <= |D_x Phi| + |D_y Phi| |Dh|
      <= 2 C p^9 < 1 (A2, the chain rule, p small), so Lip(G_h) < 1 on the convex plane:
      f_h is a bijection of the cylinder by `a_contraction_displacement_gives_an_invertible_map`
      of leaf h43-herman-hypotheses-and-separation (its onto half, the Banach fixed point, is a
      sorry there), and each point is f_h(x) for one x.
This file checks only the p-power arithmetic, and the algebra of J5. It proves no dynamical claim.

Notation: q = p^M, w = p^N, a = 1 - kappa p^5 + C p^9 is the one-step factor.
"N > M+6" is used as w <= q p^6 (p^N = p^M p^(N-M), N-M >= 6, p < 1); this is J7, shown below
for every 0 < p < 1 and integers N >= M + 6 (`monotone_powers_of_a_small_base`).
"""

from totum import *

_h43_hyp = use("h43-herman-hypotheses-and-separation")


@theorem
def shear_term_is_half_the_contraction_margin():
    """If C p^4 <= kappa/2 then C p^9 <= kappa p^5 / 2, so a <= 1 - kappa p^5 / 2."""
    C, k, p = unknown("C"), unknown("k"), unknown("p")
    with given(p > 0, C > 0, k > 0, C * p**4 <= k / 2):
        return show(C * p**9 <= k * p**5 / 2)


@theorem
def ball_maps_into_itself():
    """a <= 1 - kappa p^5/2, w' <= C q p^6 and C p <= kappa/2 give a q + w' <= q."""
    a, q, k, p, C, w = (unknown(n) for n in ("a", "q", "k", "p", "C", "w"))
    with given(p > 0, q > 0, k > 0, C > 0, C * p <= k / 2, a <= 1 - k * p**5 / 2, w <= C * q * p**6):
        return show(a * q + w <= q)


@theorem
def fixed_point_is_small():
    """x <= a x + e with a <= 1 - kappa p^5/2 gives (kappa p^5/2) x <= e."""
    x, a, e, k, p = (unknown(n) for n in ("x", "a", "e", "k", "p"))
    with given(p > 0, k > 0, x >= 0, a <= 1 - k * p**5 / 2, x <= a * x + e):
        return show(k * p**5 / 2 * x <= e)


@theorem
def one_step_difference_contracts():
    """|dh_new| <= (a0 + b) |dh| with a0 <= 1 - kappa p^5 and the cross terms b <= C p^9 + C p^12 + C p^(9+M)
    summed as b <= 3 C p^9: the C^0 factor is at most 1 - kappa p^5/2 when 3 C p^4 <= kappa/2."""
    a0, b, C, k, p, d, dn = (unknown(n) for n in ("a0", "b", "C", "k", "p", "d", "dn"))
    with given(
        p > 0, p < 1, k > 0, C > 0, d >= 0,
        a0 <= 1 - k * p**5, b <= 3 * C * p**9, 3 * C * p**4 <= k / 2,
        dn <= (a0 + b) * d,
    ):
        return show(dn <= (1 - k * p**5 / 2) * d)


@theorem
def leading_factor_of_a_sixth_derivative():
    """(1+e)^6 <= 1 + 7 e for 0 <= e <= 1/100: the factor (I + O(p^9))^k in the top Faa di Bruno term."""
    e = unknown("e")
    with given(e >= 0, e <= 1 / 100):
        return show((1 + e) ** 6 <= 1 + 7 * e)


@theorem
def distance_exponent_after_rescaling():
    """Graph size p^(N-5) in y, times p^(-60) for five t derivatives
    (t = p^12 T), no unscaling gain assumed: exponent N-65.  Identity of powers for p > 0."""
    p, u = unknown("p"), unknown("u")
    with given(p > 0, u > 0):
        return show(p ** 5 * (u * p ** (-60)) == u * p ** (-55))


@theorem
def monotone_powers_of_a_small_base():
    """J7: p^N <= p^M p^6 for 0 < p < 1 and integers N >= M + 6 (monotone powers).

    p ** N is exp(N log p) for an integer N (ADR 61). log p < 0 and N >= M + 6 give
    N log p <= (M + 6) log p, so p^N <= p^(M+6), and p^(M+6) = p^M p^6. p > 0 is the band's.
    """
    p = unknown("p")
    N, M = integer("N"), integer("M")
    with given(p > 0, p < 1, N >= M + 6):
        same = show(p**M * p**6 == p ** (M + 6))
        lower = show(
            p**N <= p ** (M + 6),
            using=[log(p) < 0, N * log(p) <= (M + 6) * log(p)],
        )
        return same and lower and show(p**N <= p**M * p**6, using=[p**M * p**6 == p ** (M + 6)])


@theorem
def the_graph_equations_say_the_graph_is_invariant():
    """J5: the invariant-graph equations h = n(h) hold exactly when the graph of h is invariant.

    One entry at a time (G1, G2): hs, hu are entries of h at x and hsf, huf at f_h(x); ds, du are
    entries of D at x, with du >= 1/(1 - kappa p^5) > 0 (A3); rs, ru are entries of r(x, h(x));
    ns is the stable entry of n(h) at f_h(x), and nu the unstable entry of n(h) at x. Stable:
    ns = hsf exactly when ds hs + rs = hsf. Unstable: nu = hu exactly when du hu + ru = huf. The
    right sides are the invariance at the graph point (x, h(x)). Each point is f_h(x) for one x
    (G3, the bijection of leaf h43), so the stable equation at every point is the invariance at
    every x.
    """
    hs, hsf, rs, ns, ds = (unknown(v) for v in ("hs", "hsf", "rs", "ns", "ds"))
    hu, huf, ru, nu, du = (unknown(v) for v in ("hu", "huf", "ru", "nu", "du"))
    with given(ns == ds * hs + rs):
        with given(ns == hsf):
            stable = show(ds * hs + rs == hsf)
        with given(ds * hs + rs == hsf):
            stable = stable and show(ns == hsf)
    with given(du > 0, du * nu == huf - ru):
        with given(nu == hu):
            unstable = show(du * hu + ru == huf)
        with given(du * hu + ru == huf):
            unstable = unstable and show(nu == hu)
    return (
        stable
        and unstable
        and _h43_hyp.a_contraction_displacement_gives_an_invertible_map()
    )


@theorem
def open_joins():
    """Steps resting on reading, named so --sorries lists them (J1 to J6), and J7, which is shown.

    J5 is shown since 2026-12-17 (`the_graph_equations_say_the_graph_is_invariant`).
    """
    return (
        sorry("J1: Faa di Bruno count: ||g o phi||_{C^6} <= (1 + C p^9)||g||_{C^6} when D phi = I + O(p^9) and D^m phi = O(p^9), 2<=m<=6, with C depending only on the order and the dimension")
        and sorry("J2: derivatives of phi = f_h^{-1} up to order 6 are O(p^9), by differentiating the inverse identity inductively")
        and sorry("J3: hypotheses on F, D, r are those of note 184 section 3, extended to the whole cylinder S^1 x R_T by the constant-t extension; not rechecked here")
        and sorry("J4: C^6-bounded sequence converging in C^0 has a C^5 limit with the same bound (Arzela-Ascoli, interpolation)")
        and the_graph_equations_say_the_graph_is_invariant()
        and sorry("J6: change from the weighted eigenbasis back to original coordinates costs bounded factors in C^5, uniformly in d")
        and monotone_powers_of_a_small_base()
    )
