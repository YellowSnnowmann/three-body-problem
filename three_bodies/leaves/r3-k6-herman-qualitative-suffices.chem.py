"""Scalar steps of r3-k6-herman-qualitative-suffices (see the markdown beside it).

Joins by reading, which no program here checks:
  (H4) Herman, Asterisque 103-104 (1983), ch. IV, theorem 5.4 (translated curve theorem for rotation number of
       constant type). The STATEMENT was read from the page image (PDF page 201, printed page 198). Its proof
       (Schauder-Tychonoff, sections 5.5 and on) was NOT read. It is the sorry `herman_translated_curve_theorem`.
       The constants C1, C2 <= 1 are existential: they depend only on k + beta, and no value is printed.
  (IP) The essential circle intersection property of the return map on A_1 (h43, joins E and A, open).
  (P)  ||phi||_{C^{4+beta}(A_1)} <= K p for p <= 1, with K independent of p. From h43-herman-normal-form
       (R1 to R3) and the order-5 version of the composition bound of r3-k6-herman-c4-estimates-explicit.
       Not shown here: the sorry `phi_is_small_in_c5`.
  (M)  The Markoff constant in the sense of Herman is gamma = inf over q >= 1 of q^2 |alpha - p/q|
       (Asterisque 103-104 section 3.5, read from the OCR text of the same PDF).
Everything else below is exact arithmetic or a one-line implication.
"""

from chemlean import *

DELTA = exact(1)


@theorem
def a_translated_graph_that_meets_its_image_is_invariant():
    """Herman 5.1: C = graph(psi) is translated by F of lambda: F(C) is graph(psi) lifted by lambda, that is
    F(C) = {(t, psi(t) + lam)}. The intersection property gives a point t with (t, psi(t) + lam) in C, i.e.
    psi(t) + lam = psi(t). So lam = 0 and F(C) = C. (Same step as Herman 5.3 b, last lines of its sketch.)"""
    a, lam = unknown("a"), unknown("lam")
    with given(a + lam == a):
        return show(lam == 0)


@theorem
def the_circle_and_the_shift_stay_in_the_strip():
    """Herman 5.4 (printed): C1, C2 <= 1, ||phi|| <= C1 gamma^2, ||psi||_C0 + |lam| <= C2 gamma^-1 ||phi||,
    and 2 >= delta >= gamma. Then ||psi||_C0 + |lam| <= C2 C1 gamma <= gamma <= delta, so the circle lies in A_delta
    where the intersection property is asked, and T(-lam) o F is a map into the strip's neighbourhood."""
    c1, c2, g, m, w = unknown("c1"), unknown("c2"), unknown("g"), unknown("m"), unknown("w")
    with given(
        0 < c1, c1 <= 1, 0 < c2, c2 <= 1, g > 0, g <= DELTA, m >= 0, m <= c1 * g**2, w >= 0, w * g <= c2 * m
    ):
        return show(w * g <= c2 * c1 * g**2) and show(w <= c2 * c1 * g) and show(w <= g) and show(w <= DELTA)


@theorem
def the_square_root_of_five_is_pinned():
    """s = sqrt 5 satisfies 2.236 < s < 2.237 because 2.236^2 = 4.999696 < 5 < 5.004169 = 2.237^2 and squaring is
    increasing on positives. The programs below use only this interval, since the prover wants rational cases."""
    return show(exact("2236/1000") ** 2 < 5) and show(5 < exact("2237/1000") ** 2)


@theorem
def a_qualitative_threshold_in_p():
    """The reduction itself. Let eps0 > 0 be the threshold of ANY theorem of the form 'M <= eps0 gives the
    conclusion'. If M <= K p with K > 0 (the case e = 1 of M <= K p^e, the bound for every fixed e that
    h43-herman-normal-form gives) and 0 < p <= p0 := min(1, eps0 / K), then M <= eps0. p0 depends on
    K and eps0 only."""
    M, K, p, e0 = unknown("M"), unknown("K"), unknown("p"), unknown("e0")
    with given(K > 0, e0 > 0, p > 0, p <= 1, K * p <= e0, M >= 0, M <= K * p):
        return show(K * p <= e0) and show(M <= e0)


@theorem
def threshold_for_the_golden_number_with_the_unknown_constant():
    """eps0 = C1 gamma^2 with the exact Markoff constant gamma = (3 - sqrt 5)/2 of the golden number (shown below),
    so eps0 = C1 (7 - 3 sqrt 5)/2 > 0 for every C1 > 0. Only positivity matters: no numeric C1 is known."""
    s, c1 = unknown("s"), unknown("c1")
    with given(s > exact("2236/1000"), s < exact("2237/1000"), c1 > 0):
        return show(exact("2236/1000") ** 2 < 5) and show(5 < exact("2237/1000") ** 2) and show(s < exact("7/3")) and show(7 - 3 * s > 0) and show(c1 * ((3 - s) / 2) ** 2 > 0)


@theorem
def markoff_constant_of_the_golden_number_for_q_at_least_two():
    """alpha = (s - 1)/2, s = sqrt 5, alpha' = -(1 + s)/2. For q >= 2 and p the nearest integer, e = |q alpha - p|
    <= 1/2 and v = |q alpha' - p| <= e + q s. The integer |p^2 + p q - q^2| = e v is at least 1 (alpha irrational).
    Then q e >= q/(1/2 + q s) >= 2/(1/2 + 2 s) > (3 - s)/2."""
    s, q, e, v = unknown("s"), unknown("q"), unknown("e"), unknown("v")
    with given(s > exact("2236/1000"), s < exact("2237/1000")):
        small = show(s < exact("25/11"))
    with given(s > exact("2236/1000"), s < exact("25/11"), q >= 2, e > 0, e <= exact("1/2"), v > 0, v <= e + q * s, e * v >= 1,
        example=[s == exact("9/4"), q == 2, e == exact("1/2"), v == 4],
    ):
        # e (1/2 + q s) >= e v >= 1, so q e >= q / (1/2 + q s), and q / (1/2 + q s) > (3 - s)/2 iff
        # q (7 - 3 s) > (3 - s)/2 + ... all checked below in the product form.
        return (
            small
            and show(e * (exact("1/2") + q * s) >= 1)
            and show(q * e * (exact("1/2") + q * s) >= q)
            and show(q * (7 - 3 * s) >= 2 * (7 - 3 * s))
            and show(2 * (7 - 3 * s) > (3 - s) / 2)
            and show(q * e > (3 - s) / 2)
        )


@theorem
def markoff_constant_of_the_golden_number_for_q_equal_one():
    """q = 1: the distances |alpha - p| for integer p. p <= 0 gives >= alpha = (s-1)/2 > (3-s)/2 (s > 2);
    p >= 1 gives >= 1 - alpha = (3 - s)/2. So the minimum is (3 - s)/2, attained at p = 1."""
    s, p = unknown("s"), unknown("p")
    with given(s > 2, s < 3):
        alpha = (s - 1) / 2
        return (
            show(alpha > (3 - s) / 2)
            and show(1 - alpha == (3 - s) / 2)
            and show(0 < (3 - s) / 2)
        )


@theorem
def the_strip_condition_delta_at_least_gamma_holds():
    """Herman 5.4 asks 2 >= delta >= gamma. delta = 1, gamma = (3 - s)/2 < 1/2 (s > 2)."""
    s = unknown("s")
    with given(s > 2, s < 3):
        return show((3 - s) / 2 < exact("1/2")) and show((3 - s) / 2 <= DELTA) and show(DELTA <= 2)


@theorem
def the_holder_seminorm_of_the_fourth_derivative_is_bounded_by_the_c5_norm():
    """Let g = d^i d^j phi (i + j = 4), d = |x - y| the distance of two points of A_1 (periodic in theta; any two
    points can be joined by a segment in the lift, which is convex). If d <= 1: |g(x) - g(y)| <= L d <= L d^beta,
    L = ||Dg||_C0 <= ||phi||_{C^5}. If d > 1: |g(x) - g(y)| <= 2 ||g||_C0 <= 2 ||phi||_{C^4} d^beta. So the
    beta-Holder seminorm is at most max(L, 2 ||g||_C0), i.e. at most 2 ||phi||_{C^5}. The case split is shown
    here in scalars; `d <= d^beta for d <= 1, 0 < beta <= 1` is the only real-exponent fact, given."""
    diff, L, g0, d, X = unknown("diff"), unknown("L"), unknown("g0"), unknown("d"), unknown("X")
    with given(d > 0, d <= 1, X >= d, L >= 0, diff >= 0, diff <= L * d):
        near = show(diff <= L * X)
    with given(d > 1, X >= 1, g0 >= 0, diff >= 0, diff <= 2 * g0):
        far = show(diff <= 2 * g0 * X)
    return near and far


@theorem
def herman_translated_curve_theorem():
    """Herman, Asterisque 103-104, ch. IV, 5.4, as printed on page 198 (statement read, proof not read):
    k >= 4 integer, 0 < beta < 1, alpha of constant type with Markoff constant gamma; there are C1, C2 <= 1 depending
    only on k + beta such that, if 2 >= delta >= gamma and F(theta, r) = (theta + r + alpha, r + phi(theta, r)) on
    T x [-delta, delta] is C^{k+beta} with ||phi||_{C^{k+beta}(A_delta)} <= C1 gamma^2, then there are a circle C,
    graph of psi in C^{k-1+beta}, and lam in R with F(C) = graph(psi) shifted by lam, rotation number alpha, and
    ||psi||_{C^{k-1+beta}} + |lam| <= C2 gamma^-1 ||phi||_{C^{k+beta}}."""
    return sorry(
        "Herman Asterisque 103-104 IV 5.4: translated circle for F = (theta + r + alpha, r + phi), alpha of constant"
        " type, ||phi||_{C^{4+beta}} <= C1 gamma^2 (proof, sections 5.5 ff., not read)"
    )


@theorem
def intersection_property_of_the_return_map():
    """The essential circle intersection property of F_p on A_1 (curves of A_1 only). Not a smallness fact: the
    toy map (lambda + gamma + r, r + eps) has no invariant circle at all. It is the joins E and A of h43 and the flux
    join of r2-g4-exactness-period-join. Left open here."""
    return sorry("intersection property of the exact return map on |r| <= 1 (h43 joins E and A; flux zero)")


@theorem
def phi_is_small_in_c5():
    """||phi_p||_{C^5(A_1)} <= K p for p <= 1 with K independent of p, from R1 to R3 (h43-herman-normal-form: tau and
    b are O(p^N) in C^5, W is C^5 with bounded norm, inverse chart bounded in C^5, one factor p^-3). This is the
    order-5 case of the composition and inverse bounds of r3-k6-herman-c4-estimates-explicit (done there for order 4,
    same induction). Not shown."""
    return sorry("order-5 composition and inverse bounds for the chart of h43-herman-normal-form (hand induction)")


@theorem
def the_lemma_r3_k6_herman_qualitative_suffices():
    return (
        a_translated_graph_that_meets_its_image_is_invariant()
        and the_square_root_of_five_is_pinned()
        and the_circle_and_the_shift_stay_in_the_strip()
        and a_qualitative_threshold_in_p()
        and threshold_for_the_golden_number_with_the_unknown_constant()
        and markoff_constant_of_the_golden_number_for_q_at_least_two()
        and markoff_constant_of_the_golden_number_for_q_equal_one()
        and the_strip_condition_delta_at_least_gamma_holds()
        and the_holder_seminorm_of_the_fourth_derivative_is_bounded_by_the_c5_norm()
        and herman_translated_curve_theorem()
        and intersection_property_of_the_return_map()
        and phi_is_small_in_c5()
    )
