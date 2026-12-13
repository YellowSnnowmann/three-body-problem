"""Assembly of the inner energy floor (b') from two leaf statements (r3-k7-clock-inner-floor-assembly).

Joins by reading, which no program here checks (see the markdown beside it):
(A1) HIT-TEST LEAF, taken as hypothesis: at every anchor t0 whose forward window [t0, t0 + W(t0)],
W = 7 a^(3/2) < 19.9, lies in [0,T]: a(1-e) >= 1 - th with th <= C0 p^3 (th = 2512 gamma a^4/R^3 and
the cubic bound of r2-g6a-inner-floor-from-periapsis, program-checked there). Here it is a `given`
at the anchor, with the anchor an unknown.
(A2) ENERGY-DRIFT LEAF, taken as hypothesis: for t0 <= t in [0,T] with t - t0 <= 19.9,
eps(t) >= eps(t0) - (199/10) K3 p^3, K3 = 128 gamma C1 sqrt(2 kappa)/c1^3. A `given` here.
(A3) The quantifier over times and anchors (that the hypotheses are used at the anchor t0 chosen by
the case) is read, not programmed: a theorem here is about one pair (t, anchor).
(A4) h12 (i), (ii) at t = 0: |E + 1/2| <= eta p^2, -rho B(0) >= b0 p^2 >= 0, |Psi| <= C p^2, a <= 2.
Every number is exact. Nothing here is a float run.
"""

from chemlean import *

r2 = use("r2-g6a-inner-floor-from-periapsis")


@theorem
def the_floor_at_an_anchor():
    """(A1): a > 0, e >= 0, a(1-e) >= 1-th, 0 <= th <= C0 P3, C0 P3 <= 1/3, 2 a w = 1, eps = -w
    give eps >= -1/2 - C0 P3 (P3 = p^3). Only e >= 0 is used (no drift in e)."""
    a, e, th, w, eps, C0, P3 = (unknown(n) for n in ("a", "e", "th", "w", "eps", "C0", "P3"))
    with given(
        a > 0,
        e >= 0,
        a * (1 - e) >= 1 - th,
        th >= 0,
        th <= C0 * P3,
        C0 * P3 <= exact("1/3"),
        w > 0,
        2 * a * w == 1,
        eps == -w,
        example=[a == 1, e == 0, th == 0, w == exact("1/2"), eps == -exact("1/2"), C0 == 0, P3 == 0],
    ):
        return show(eps >= -exact("1/2") - C0 * P3, using=[a * e, w * (a - 1 + th), w * e * a])


@theorem
def case_one_t_is_its_own_anchor():
    """Case 1 (t + 19.9 <= T): the anchor is t; eps(t) >= -1/2 - C0 p^3 >= -1/2 - C' p^2."""
    et, C0, eta, C, K3, p, Cp = (unknown(n) for n in ("et", "C0", "eta", "C", "K3", "p", "Cp"))
    with given(
        p > 0,
        p <= 1,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + exact("199/10") * K3,
        et >= -exact("1/2") - C0 * p * p * p,
        example=[et == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(et >= -exact("1/2") - Cp * p * p, using=[C0 * p * p * (1 - p), eta * p * p, C * p * p, K3 * p * p])


@theorem
def case_two_anchor_t_minus_19_9():
    """Case 2 (T >= 19.9, t > T-19.9): anchor t0 = T - 19.9 has eps(t0) >= -1/2 - C0 p^3 (A1),
    drift (A2) with 0 <= t - t0 <= 19.9 gives eps(t) >= -1/2 - (C0 + 19.9 K3) p^3 >= -1/2 - C' p^2."""
    et, e0, C0, eta, C, K3, p, Cp = (unknown(n) for n in ("et", "e0", "C0", "eta", "C", "K3", "p", "Cp"))
    with given(
        p > 0,
        p <= 1,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + exact("199/10") * K3,
        e0 >= -exact("1/2") - C0 * p * p * p,
        et >= e0 - exact("199/10") * K3 * p * p * p,
        example=[et == 0, e0 == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(
            et >= -exact("1/2") - Cp * p * p,
            using=[(C0 + exact("199/10") * K3) * p * p * (1 - p), eta * p * p, C * p * p],
        )


@theorem
def case_three_short_prefix_anchor_zero():
    """Case 3 (T < 19.9): anchor t0 = 0. eps(0) = E - rho B + Psi >= -1/2 - (eta + C) p^2 (A4), then
    drift (A2): eps(t) >= -1/2 - (eta + C) p^2 - 19.9 K3 p^3 >= -1/2 - C' p^2 (C0 >= 0 is slack)."""
    et, e0, E, nrB, Psi, b0, C0, eta, C, K3, p, Cp = (
        unknown(n) for n in ("et", "e0", "E", "nrB", "Psi", "b0", "C0", "eta", "C", "K3", "p", "Cp")
    )
    with given(
        p > 0,
        p <= 1,
        b0 >= 0,
        C0 >= 0,
        eta >= 0,
        C >= 0,
        K3 >= 0,
        Cp == C0 + eta + C + exact("199/10") * K3,
        E >= -exact("1/2") - eta * p * p,
        nrB >= b0 * p * p,
        Psi >= -C * p * p,
        e0 == E + nrB + Psi,
        et >= e0 - exact("199/10") * K3 * p * p * p,
        example=[et == 0, e0 == 0, E == 0, nrB == 0, Psi == 0, b0 == 0, C0 == 0, eta == 0, C == 0, K3 == 0, p == 1, Cp == 0],
    ):
        return show(
            et >= -exact("1/2") - Cp * p * p,
            using=[b0 * p * p, exact("199/10") * K3 * p * p * (1 - p), C0 * p * p],
        )


@theorem
def the_three_cases_cover_every_time():
    """0 <= t <= T: t + 19.9 <= T, or (T >= 19.9 and t > T - 19.9), or T < 19.9. Cases 2 and 3 split
    on T >= 19.9; the three are exhaustive."""
    t, T = unknown("t"), unknown("T")
    with given(t >= 0, t <= T):
        if t + exact("199/10") <= T:
            return show(t + exact("199/10") <= T)
        elif T >= exact("199/10"):
            return show(t > T - exact("199/10"))
        else:
            return show(T < exact("199/10"))


@theorem
def the_anchor_window_in_case_two_ends_before_T():
    """Case 2: t0 = T - 19.9 >= 0 and W(t0) < 19.9 give t0 + W < T. So the anchor needs its own
    window, and it fits (strictly) inside [0,T]; that is the (A1) hypothesis at t0."""
    T, t0, W = unknown("T"), unknown("t0"), unknown("W")
    with given(T >= exact("199/10"), t0 == T - exact("199/10"), W >= 0, W < exact("199/10")):
        return show(t0 >= 0 and t0 + W < T)


@theorem
def p0_implies_the_five_conditions():
    """p0 = min of the five smallness conditions: p <= 1, p <= c1/(4 C1) (so p <= q1), C p^2 <= 1/4
    and C0 p^3 <= 1/3 (each from p <= its own bound, here given as p <= b2, p <= b3), p <= p00
    (hypothesis-check's p0). Shown: p <= min of the bounds gives each bound."""
    p, q1, b2, b3, p00 = (unknown(n) for n in ("p", "q1", "b2", "b3", "p00"))
    with given(p > 0, p < 1, p < q1, p < b2, p < b3, p < p00):
        return show(p <= 1 and p <= q1 and p <= b2 and p <= b3 and p <= p00)


@theorem
def p_bound_from_quadratic_condition():
    """C p^2 <= 1/4 holds for p <= b2 when C b2^2 <= 1/4, C >= 0, 0 < p <= b2."""
    p, b2, C = unknown("p"), unknown("b2"), unknown("C")
    with given(C >= 0, p > 0, p <= b2, C * b2 * b2 <= exact("1/4")):
        return show(C * p * p <= exact("1/4"), using=[C * (b2 - p) * (b2 + p)])


@theorem
def p_bound_from_cubic_condition():
    """C0 p^3 <= 1/3 holds for p <= b3 when C0 b3^3 <= 1/3, C0 >= 0, 0 < p <= b3."""
    p, b3, C0 = unknown("p"), unknown("b3"), unknown("C0")
    with given(C0 >= 0, p > 0, p <= b3, C0 * b3 * b3 * b3 <= exact("1/3")):
        return show(
            C0 * p * p * p <= exact("1/3"),
            using=[C0 * (b3 - p) * b3 * b3, C0 * (b3 - p) * b3 * p, C0 * (b3 - p) * p * p],
        )


@theorem
def the_inner_floor_assembly():
    """(b') for every T >= 0 and t in [0,T], from (A1) and (A2) as hypotheses and the h12 data at 0."""
    return (
        the_three_cases_cover_every_time()
        and the_anchor_window_in_case_two_ends_before_T()
        and the_floor_at_an_anchor()
        and case_one_t_is_its_own_anchor()
        and case_two_anchor_t_minus_19_9()
        and case_three_short_prefix_anchor_zero()
        and p0_implies_the_five_conditions()
        and p_bound_from_quadratic_condition()
        and p_bound_from_cubic_condition()
        and r2.the_window_is_below_19_9()
        and r2.the_axis_is_at_least_the_periapsis()
        and r2.the_periapsis_defect_is_cubic_in_p()
        and r2.the_distance_to_the_third_body_is_half_the_scale()
    )
