"""Limit secular equations on the central band (leaf h322, serves H32).

Joins by reading, checked by no program here (all listed in the markdown file):
  * J1  the circuit laws (a) to (e) of the markdown, uniform over the band: they are
        read from notes 95 (6), 100 (3) and (5) and 183 sec 2, with constants that depend
        only on the masses and the compact band;
  * J2  every node of the central portion has a forward window of secular length
        T + 1/(M p) inside the wide band (note 184 sec 1, note 183 (1));
  * J3  |b| <= C d p^2 on the wide band (note 184 sec 1, note 89 (3)), so z = b/p^2 is O(d).
        Since 2026-12-18 not a sorry of its own: `j3_b_is_order_d_p_squared_on_the_wide_band`
        calls leaf h311, which proves exactly this lemma of note 184 sec 1 from note 89 (3) (its
        J1, a named sorry, also h14's and h12's) and h11 (its J4). Read as J3': a node of the
        wide band (d <= t <= 6 d, t = (I - 1)/p^2) has x = -rho B/p^2 = t - off with
        |off| <= d/2 for p small (note 184 sec 1: off = (E + 1/2)/p^2 + O_d(p^2), E + 1/2 =
        o(p^2), as in leaf h16), so x is in [d', 6 d'] for d' = d/2 or d' = 13 d/12 (checked
        here); it lies in the safe prefix with a forward window of 7 inner units inside it (J2's
        window of secular length T + 1/(M p)), and |E + 1/2| <= d' p^2, p^4 <= d'/C for p small;
        so h311's lemma at d' gives |b| <= 60 d' p^2 <= 65 d p^2 (h311's checked
        `eccentricity_is_order_d_p_squared`), and sup |z| <= 65 d. Read without the window, J3
        would be false (leaf r3-k7-clock-apoapsis-counterexample: e = 1/2 at a point of a short
        safe prefix); every node that h322 uses has J2's window;
  * H2 (a) the limit of H1 on its window [0, T], T > 0, written in the frame m = e3 of Step 3
        (k = (x, y, c), A = (a1, a2, 0), c, m and A fixed), is a motion with the rates `_turn`:
        t the time, t0 = 0 its start, s the angle turned since then (s = 0 at t0, rate c);
  * H2 (b) W = 0 at every moment gives F Q = 0 and G P = 0 at every moment: Step 3's algebra
        (`residual_in_the_frame_of_m`, `a_vanishing_residual_forces_the_two_components_to_vanish`),
        applied at each moment, since 0 < |c| < 1;
  * H2 (c) F, G and r2 of the H2 theorems are the numbers (1 - 5c^2)/4, (11 - 15c^2)/4 and
        (1 - c^2)|A|^2 of Step 3, and r2 is P^2 + Q^2 at the start (x^2 + y^2 = 1 - c^2), so
        `the_numbers_of_step_3_meet_what_the_turn_is_given` gives their given;
  * H2 (d) t = t0 at every moment says that the window has no length, against T > 0.
This file checks the real algebra, the budgets of the hand proof, and H2 (a motion, with
`lasts` and `joined`). It does not check the circuit laws, the compactness argument,
Gronwall's lemma, or any float run.
"""

from totum import *

_h311 = use("h311-floor-small-eccentricity")

BETA = 5 / 2


def cross(p, q):
    return (
        p[1] * q[2] - p[2] * q[1],
        p[2] * q[0] - p[0] * q[2],
        p[0] * q[1] - p[1] * q[0],
    )


def dot(p, q):
    return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]


@theorem
def residual_in_the_frame_of_m():
    """m=e3, A=(a1,a2,0), k=(x,y,c), x^2+y^2=l^2=1-c^2.
    With P = x a1 + y a2 and Q = x a2 - y a1:
    l^2 W = c [ -F Q (x,y,0) + (F + (5/2) l^2) P (-y,x,0) ] + l^2 F Q e3."""
    x, y, c, a1, a2 = (unknown(n) for n in ("x", "y", "c", "a1", "a2"))
    F = (1 - 5 * c**2) / 4
    A = (a1, a2, 0)
    k = (x, y, c)
    m = (0, 0, 1)
    l2 = x**2 + y**2
    kA = dot(k, A)
    X = tuple(F * A[i] + BETA * kA * (k[i] - c * m[i]) for i in range(3))
    W = cross(k, X)
    P = x * a1 + y * a2
    Q = x * a2 - y * a1
    G = F + BETA * l2
    with given(l2 == 1 - c**2):
        return (
            show(l2 * W[0] == c * (-F * Q * x - G * P * y))
            and show(l2 * W[1] == c * (-F * Q * y + G * P * x))
            and show(l2 * W[2] == l2 * F * Q)
        )


@theorem
def the_two_multipliers_never_vanish_together():
    """G = F + (5/2)(1-c^2) = (11-15c^2)/4 and G - F = (5/2)(1-c^2) > 0 for |c| < 1."""
    c = unknown("c")
    F = (1 - 5 * c**2) / 4
    G = (11 - 15 * c**2) / 4
    with given(c**2 < 1):
        return (
            show(F + BETA * (1 - c**2) == G)
            and show(G - F > 0)
        )


@theorem
def a_vanishing_residual_forces_the_two_components_to_vanish():
    """For 0<|c|<1: W = 0 gives F Q = 0 and G P = 0; with F, G not both zero
    and (P, Q) a nonzero rotating pair this is impossible (rotation step by hand)."""
    F, G, P, Q, c, l2 = (unknown(n) for n in ("F", "G", "P", "Q", "c", "l2"))
    with given(
        c != 0,
        l2 > 0,
        l2 * F * Q == 0,
        c * (-F * Q) == 0,
        c * G * P == 0,
    ):
        return show(F * Q == 0) and show(G * P == 0)


@theorem
def the_pole_case_is_not_a_zero():
    """|c| = 1: k = c e3, F = -1 and W = k x (-A) = -c (m x A), |W|^2 = |A|^2 > 0."""
    a1, a2 = unknown("a1"), unknown("a2")
    k = (0, 0, 1)
    A = (a1, a2, 0)
    F = (1 - 5) / 4
    X = tuple(F * A[i] for i in range(3))
    W = cross(k, X)
    return show(F == -1) and show(dot(W, W) == a1**2 + a2**2)


@theorem
def zero_c_leaves_only_k_cross_A():
    """c = 0: W = (1/4) k x A for k unit with k.m = 0, i.e. W = k x [A/4 + (5/2)(k.A) k] = (1/4) k x A."""
    x, y, a1, a2 = (unknown(n) for n in ("x", "y", "a1", "a2"))
    k = (x, y, 0)
    A = (a1, a2, 0)
    kA = dot(k, A)
    X = tuple(A[i] / 4 + BETA * kA * k[i] for i in range(3))
    W = cross(k, X)
    kxA = cross(k, A)
    return all(show(W[i] == kxA[i] / 4) for i in range(3))


@theorem
def sum_over_a_window_beats_a_lipschitz_residual():
    """Lemma A arithmetic. Let mu = |W(j*)|, L the Lipschitz constant, Dl the node spacing,
    lam = mu/(2L) the length of a sub-window on which W.u >= mu/2.
    If mu > 4 L Dl then lam - Dl >= lam/2, and mu (lam - Dl)/2 <= e1 gives mu^2 <= 8 L e1."""
    mu, L, Dl, e1 = (unknown(n) for n in ("mu", "L", "Dl", "e1"))
    with given(mu > 0, L > 0, Dl > 0, e1 > 0, mu > 4 * L * Dl):
        lam = mu / (2 * L)
        with given(mu * (lam - Dl) / 2 <= e1):
            return show(lam - Dl >= lam / 2) and show(mu**2 <= 8 * L * e1)


@theorem
def a_long_subwindow_is_ruled_out():
    """If the whole window T is used (mu >= 2 L T) and mu (T - Dl)/2 <= e1 with Dl <= T/2,
    then e1 >= L T^2 / 2: impossible once e1 < L T^2 / 2."""
    mu, L, Dl, e1, T = (unknown(n) for n in ("mu", "L", "Dl", "e1", "T"))
    with given(L > 0, T > 0, Dl > 0, Dl <= T / 2, mu >= 2 * L * T, mu * (T - Dl) / 2 <= e1):
        return show(e1 >= L * T**2 / 2, using=[mu * (T - Dl) - L * T * (T - Dl) * 2])


@theorem
def unit_vector_near_a_line_is_near_a_signed_unit():
    """k, u unit, x = |k x u|, t = |k.u|: t^2 + x^2 = 1, 0<=t<=1 gives min |k -+ u|^2 = 2 - 2t <= 2 x^2."""
    t, x = unknown("t"), unknown("x")
    with given(t >= 0, t <= 1, t**2 + x**2 == 1):
        return show(2 - 2 * t <= 2 * x**2, using=[t * (1 - t)])


@theorem
def the_chord_of_one_radian():
    """2 sin(1/2) lies in [0.958, 0.959]; with sqrt(1-c^2) >= 0.99 (|c| <= 0.1, since 0.99^2 < 1-0.01) the chord is >= 0.94,
    and 4 - chord^2 >= 3 so the antipodal distance is >= 1.7."""
    s = sin(exact("0.5"))
    return (
        (2 * s > exact("0.958"))
        and (2 * s < exact("0.959"))
        and (exact("0.958") * exact("0.99") > exact("0.94"))
        and (4 - exact("0.959") ** 2 >= 3)
    )


@theorem
def the_budget_of_the_divergence_contradiction():
    """Lemma C budget, with e = e1/alpha and r = C/alpha. If e <= 1/10 and M >= 2 (4 r + C4)
    then 2 sqrt(2) e + (4 r + C4)/M <= 0.283 + 0.5 < 0.94 (2 sqrt(2) < 2.83)."""
    e, r, C4, M = (unknown(n) for n in ("e", "r", "C4", "M"))
    with given(e > 0, r > 0, C4 > 0, M > 0, e <= exact("0.1"), M >= 2 * (4 * r + C4)):
        return (
            show(exact("2.83") * e <= exact("0.283"))
            and show(4 * r + C4 <= M / 2)
            and show((4 * r + C4) / M <= exact("0.5"), using=[M])
            and show(exact("0.283") + exact("0.5") < exact("0.94"))
        )


@theorem
def the_relative_change_of_c_is_small():
    """Lemma C: |c_0| >= M p, |Dc| <= C p^2, window S <= 2/|c_0|: |c_j - c_0| <= 2 C p^2/|c_0| <= (2C/M^2)|c_0|."""
    c0, M, p, C = (unknown(n) for n in ("c0", "M", "p", "C"))
    with given(p > 0, M > 0, C > 0, c0 >= M * p):
        return show(2 * C * p**2 / c0 <= (2 * C / M**2) * c0, using=[c0 - M * p])


@theorem
def c_is_order_p_but_not_smaller():
    """sigma = nu sqrt(K)/(2 gamma) and rho = gamma/(K nu) give sigma = 1/(2 rho sqrt(K)): c = sigma p is not o(p)."""
    nu, gam, K, rho, sig, rK = (unknown(n) for n in ("nu", "gamma", "K", "rho", "sigma", "rK"))
    with given(nu > 0, gam > 0, K > 0, rK > 0, rK**2 == K, rho * K * nu == gam, sig * 2 * gam == nu * rK,
        example=[nu == 1, gam == 4, K == 4, rK == 2, rho == 1, sig == 1 / 4]):
        return show(sig * 2 * rho * rK == 1)


# --- H2: the pair (P, Q) turns at the speed c (2026-12-17) ---------------------------------------
# The frame of Step 3: m = e3, k = (x, y, c), A = (a1, a2, 0), P = x a1 + y a2, Q = x a2 - y a1.
# On the window of H1, c, m and A are fixed and k' = c k x m. t is the time, t0 its value at the
# start of the window, and s the angle turned since then (rate c). F, G and r2 are fixed numbers.

_x, _y, _t, _s = unknown("x"), unknown("y"), unknown("t"), unknown("s")
_c, _a1, _a2, _t0 = unknown("c"), unknown("a1"), unknown("a2"), unknown("t0")
_ff, _gg, _r2 = unknown("F"), unknown("G"), unknown("r2")
_pp = _x * _a1 + _y * _a2
_qq = _x * _a2 - _y * _a1
_turn = [(_t, 1), (_s, _c), (_x, _c * _y), (_y, -_c * _x)]
_one_turning_state = [
    _x == 1,
    _y == 0,
    _a1 == 0,
    _a2 == 1,
    _c == 1 / 2,
    _t == 0,
    _t0 == 0,
    _s == 0,
    _r2 == 1,
    _ff == 0,
    _gg == 1,
]


@theorem
def the_limit_spin_turns_about_m_at_the_speed_c():
    """H2, the motion. With m = e3 and k = (x, y, c), c k x m = (c y, -c x, 0): k' = c k x m moves
    x at c y and y at -c x, and keeps c = k.m. Then P' = -c Q and Q' = c P, so (P, Q) turns at the
    speed c, and P^2 + Q^2 = (x^2 + y^2)(a1^2 + a2^2), which is l^2 |A|^2, does not change."""
    pull = cross((_x, _y, _c), (0, 0, 1))
    return (
        show(_c * pull[0] == _c * _y)
        and show(_c * pull[1] == -_c * _x)
        and show(change(_pp, _turn) == -_c * _qq)
        and show(change(_qq, _turn) == _c * _pp)
        and show(change(_pp**2 + _qq**2, _turn) == 0)
        and show(_pp**2 + _qq**2 == (_x**2 + _y**2) * (_a1**2 + _a2**2))
    )


@theorem
def the_two_products_carry_the_turned_angle():
    """H2, by `lasts`. If F Q = 0 and G P = 0 at every moment, then F Q - F P s, G P + G Q s,
    P^2 + Q^2 and s - c (t - t0) keep their values, as their rates are c F Q s, c G P s, 0 and 0.
    They start at 0, 0, r2 and 0 (s = 0 at t = t0), so F P s = 0 and G Q s = 0 at every moment."""
    with given((_ff**2 + _gg**2) * _r2 > 0):
        return lasts(
            _turn,
            always=[],
            never_falls=[
                _ff * _qq - _ff * _pp * _s >= 0,
                _ff * _pp * _s - _ff * _qq >= 0,
                _gg * _pp + _gg * _qq * _s >= 0,
                -_gg * _pp - _gg * _qq * _s >= 0,
                _pp**2 + _qq**2 - _r2 >= 0,
                _r2 - _pp**2 - _qq**2 >= 0,
                _s - _c * (_t - _t0) >= 0,
                _c * (_t - _t0) - _s >= 0,
            ],
            throughout=[_ff * _qq == 0, _gg * _pp == 0],
            so=[_ff * _pp * _s == 0, _gg * _qq * _s == 0],
            example=_one_turning_state,
        )


@theorem
def the_pair_does_not_turn_while_both_products_are_zero():
    """H2: a window on which F Q = 0 and G P = 0 at every moment has no length.

    For every fixed c, a1, a2, F, G, r2 with (F^2 + G^2) r2 > 0, and every motion of k' = c k x m
    (m = e3) that starts at t = t0 with s = 0 and P^2 + Q^2 = r2: if F Q = 0 and G P = 0 at every
    moment, then s = 0 and c (t - t0) = 0 at every moment. The step: s^2 (F^2 + G^2)(P^2 + Q^2) is
    (F P s)^2 + (G Q s)^2 + s^2 (F Q)^2 + s^2 (G P)^2 = 0, and (F^2 + G^2)(P^2 + Q^2) > 0.
    """
    with given((_ff**2 + _gg**2) * _r2 > 0):
        return joined(
            [the_two_products_carry_the_turned_angle],
            _turn,
            always=[_s == 0, _c * (_t - _t0) == 0],
            start=[_s == 0, _t == _t0, _pp**2 + _qq**2 == _r2],
            throughout=[_ff * _qq == 0, _gg * _pp == 0],
            using=[
                _s**2 * (_ff**2 + _gg**2) * (_pp**2 + _qq**2) == 0,
                (_ff**2 + _gg**2) * (_pp**2 + _qq**2) > 0,
                _s == 0,
            ],
            example=_one_turning_state,
        )


@theorem
def no_time_passes_at_a_speed_that_is_not_zero():
    """H2, the end: c (t - t0) = 0 with c != 0 gives t = t0, for either sign of c."""
    c, t, t0 = unknown("c"), unknown("t"), unknown("t0")
    with given(c * (t - t0) == 0):
        if c > 0:
            return show(t == t0)
        with given(c < 0):
            return show(t == t0)


@theorem
def the_numbers_of_step_3_meet_what_the_turn_is_given():
    """H2, the givens. For c^2 < 1 and |A|^2 = a1^2 + a2^2 > 0, F = (1 - 5c^2)/4 and
    G = (11 - 15c^2)/4 are not both zero (G - F = (5/2)(1 - c^2) > 0), so (F^2 + G^2) r2 > 0 for
    r2 = (1 - c^2)(a1^2 + a2^2) = l^2 |A|^2, the value of P^2 + Q^2 when x^2 + y^2 = 1 - c^2."""
    c, a1, a2 = unknown("c"), unknown("a1"), unknown("a2")
    F = (1 - 5 * c**2) / 4
    G = (11 - 15 * c**2) / 4
    with given(c**2 < 1, a1**2 + a2**2 > 0):
        return show(
            (F**2 + G**2) * ((1 - c**2) * (a1**2 + a2**2)) > 0,
            using=[G - F > 0, F**2 + G**2 > 0, (1 - c**2) * (a1**2 + a2**2) > 0],
        )


@theorem
def h2_the_pair_turns_so_both_products_cannot_vanish_on_a_window():
    """H2 of section 4, shown (it was a named sorry until 2026-12-17): on a window of length T > 0
    of the limit motion with 0 < |c| < 1 and |A| > 0, F Q and G P cannot both be 0 at every moment.

    The joins by reading are H2 (a) to (d) of the module docstring: the limit of H1 is such a motion
    in the frame m = e3; W = 0 gives F Q = 0 and G P = 0 at every moment (Step 3); F, G, r2 are the
    numbers of Step 3; t = t0 at every moment is a window of no length, not T > 0.
    """
    return (
        the_limit_spin_turns_about_m_at_the_speed_c()
        and the_two_products_carry_the_turned_angle()
        and the_pair_does_not_turn_while_both_products_are_zero()
        and no_time_passes_at_a_speed_that_is_not_zero()
        and the_numbers_of_step_3_meet_what_the_turn_is_given()
    )


@theorem
def a_node_of_the_wide_band_lies_in_a_band_of_h311():
    """J3': t in [d, 6 d] and x = t - off with |off| <= d/2 put x in [d', 6 d'] with d' = d/2 when
    x <= 3 d and d' = 13 d/12 when x > 3 d; in both cases 60 d' P <= 65 d P (P = p^2)."""
    d, t, off, pp = unknown("d"), unknown("t"), unknown("off"), unknown("P")
    with given(d > 0, t >= d, t <= 6 * d, off >= -d / 2, off <= d / 2, pp > 0):
        x = t - off
        if x <= 3 * d:
            low = d / 2
            return show(x >= low) and show(x <= 6 * low) and show(60 * low * pp <= 65 * d * pp)
        high = 13 * d / 12
        return show(x >= high) and show(x <= 6 * high) and show(60 * high * pp <= 65 * d * pp)


@theorem
def j3_b_is_order_d_p_squared_on_the_wide_band():
    """J3: |b| <= C d p^2 on the wide band, so sup |z| <= C d (C = 65), at the nodes that h322 uses
    (each has J2's forward window). It is leaf h311's lemma (note 184 sec 1 from note 89 (3)):
    its J1 (a named sorry), J2, J3 and J4 (h11's lemma), and the scalar steps of its sections 2 to
    4, with the band of the node checked above. The readings are J3' of the module docstring."""
    return (
        _h311.j1_periapsis_against_actual_distance()
        and _h311.j2_tide_is_order_p6_and_binding_changes_slowly()
        and _h311.j3_traverse_has_a_seven_unit_window()
        and _h311.j4_a_priori_bounds_on_pair_size_and_spin()
        and _h311.outer_distance_from_spin_and_nonpositive_binding()
        and _h311.inner_axis_is_one_plus_order_x()
        and _h311.note_89_condition_1_holds_for_large_R()
        and _h311.the_note_89_constants_fit()
        and _h311.periapsis_inequality_bounds_a_times_e()
        and _h311.eccentricity_is_order_d_p_squared()
        and a_node_of_the_wide_band_lies_in_a_band_of_h311()
    )


@theorem
def h322_limit_secular_equations():
    """Conditional statement. All but the four named sorries is checked above (H2 since 12-17;
    J3 since 12-18 is leaf h311's lemma, which rests on h311's J1 and on h11)."""
    return (
        residual_in_the_frame_of_m()
        and the_two_multipliers_never_vanish_together()
        and a_vanishing_residual_forces_the_two_components_to_vanish()
        and the_pole_case_is_not_a_zero()
        and zero_c_leaves_only_k_cross_A()
        and sum_over_a_window_beats_a_lipschitz_residual()
        and a_long_subwindow_is_ruled_out()
        and unit_vector_near_a_line_is_near_a_signed_unit()
        and the_chord_of_one_radian()
        and the_budget_of_the_divergence_contradiction()
        and the_relative_change_of_c_is_small()
        and c_is_order_p_but_not_smaller()
        and sorry("J1: circuit laws (a)-(e) of the markdown hold with constants uniform over the wide band (notes 95 (6), 100 (3),(5), 183 sec 2 read, not rederived)")
        and sorry("J2: each node of the central portion has a forward window of secular length T + 1/(M p) inside the wide band (note 184 sec 1 and the t-drift O_d(p^N) of note 183 (1), read)")
        and j3_b_is_order_d_p_squared_on_the_wide_band()
        and sorry("H1: Arzela-Ascoli and the Riemann-sum limit k' = c k x m on a fixed window (hand, markdown sec 4)")
        and h2_the_pair_turns_so_both_products_cannot_vanish_on_a_window()
        and sorry("H3: Gronwall comparison of k_j with the rotation about m_0 on a window of length 1/|c_0| (hand, markdown sec 5)")
    )
