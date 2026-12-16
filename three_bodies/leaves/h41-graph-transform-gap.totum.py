"""Scalar steps of the graph transform for H41 (leaf h41-graph-transform-gap).

Joins by reading (also listed in h41-graph-transform-gap.md): the Faa di Bruno
count that bounds each composition, the bounds on F, D, r taken from note 184
section 3, the extension to the whole cylinder, and the Arzela-Ascoli step.
This file checks only the p-power arithmetic. It proves no dynamical claim.

Notation: q = p^M, w = p^N, a = 1 - kappa p^5 + C p^9 is the one-step factor.
"N > M+6" is used as w <= q p^6 (p^N = p^M p^(N-M), N-M >= 6, p < 1); this is J7, shown below
for every 0 < p < 1 and integers N >= M + 6 (`monotone_powers_of_a_small_base`).
"""

from totum import *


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
def open_joins():
    """Steps resting on reading, named so --sorries lists them (J1 to J6), and J7, which is shown."""
    return (
        sorry("J1: Faa di Bruno count: ||g o phi||_{C^6} <= (1 + C p^9)||g||_{C^6} when D phi = I + O(p^9) and D^m phi = O(p^9), 2<=m<=6, with C depending only on the order and the dimension")
        and sorry("J2: derivatives of phi = f_h^{-1} up to order 6 are O(p^9), by differentiating the inverse identity inductively")
        and sorry("J3: hypotheses on F, D, r are those of note 184 section 3, extended to the whole cylinder S^1 x R_T by the constant-t extension; not rechecked here")
        and sorry("J4: C^6-bounded sequence converging in C^0 has a C^5 limit with the same bound (Arzela-Ascoli, interpolation)")
        and sorry("J5: the invariant-graph equations are equivalent to invariance of the graph of h under the map")
        and sorry("J6: change from the weighted eigenbasis back to original coordinates costs bounded factors in C^5, uniformly in d")
        and monotone_powers_of_a_small_base()
    )
