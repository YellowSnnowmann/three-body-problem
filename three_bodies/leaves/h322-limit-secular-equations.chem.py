"""Limit secular equations on the central band (leaf h322, serves H32).

Joins by reading, checked by no program here (all listed in the markdown file):
  * J1  the circuit laws (a) to (e) of the markdown, uniform over the band: they are
        read from notes 95 (6), 100 (3) and (5) and 183 sec 2, with constants that depend
        only on the masses and the compact band;
  * J2  every node of the central portion has a forward window of secular length
        T + 1/(M p) inside the wide band (note 184 sec 1, note 183 (1));
  * J3  |b| <= C d p^2 on the wide band (note 184 sec 1, note 89 (3)), so z = b/p^2 is O(d).
This file checks only the real algebra and the budgets of the hand proof. It does not check
the circuit laws, the compactness argument, Gronwall's lemma, or any float run.
"""

from chemlean import *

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
        show(2 * s > exact("0.958"))
        and show(2 * s < exact("0.959"))
        and show(exact("0.958") * exact("0.99") > exact("0.94"))
        and show(4 - exact("0.959") ** 2 >= 3)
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


@theorem
def h322_limit_secular_equations():
    """Conditional statement. Everything below the three sorries is checked above or shown by hand."""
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
        and sorry("J3: |b| <= C d p^2 on the wide band, so sup|z| <= C d (note 184 sec 1 with note 89 (3), read)")
        and sorry("H1: Arzela-Ascoli and the Riemann-sum limit k' = c k x m on a fixed window (hand, markdown sec 4)")
        and sorry("H2: rotation of (P,Q) at speed c, so P and Q cannot both vanish on a window (hand, markdown sec 4)")
        and sorry("H3: Gronwall comparison of k_j with the rotation about m_0 on a window of length 1/|c_0| (hand, markdown sec 5)")
    )
