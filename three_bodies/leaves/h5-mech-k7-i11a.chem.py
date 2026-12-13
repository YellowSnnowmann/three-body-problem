"""K7-I11a: the window integral of cos^2, exactly, up to the missing FTC2 certificate.

K7-I11 of three_bodies/leaves/K7-MICRO-LEDGER.md (old gap
`sorry_integral_of_cos_squared_over_a_period`, h4-k7-clock-lifted-hit.chem.py line 280):

    With sin^2 t + cos^2 t = 1 and F11(t) = t/2 + sin(t) cos(t)/2,
        F11'(t) = cos^2 t,
    and on the window W = [theta0, 2 pi k] of length L = 2 pi k - theta0 < 2 pi,
        int_W cos^2 t dt = F11(2 pi k) - F11(theta0)
                         = L/2 - sin(theta0) cos(theta0)/2
                         <= pi + 1/4,
    since L/2 < pi and -sin(theta0) cos(theta0)/2 <= 1/4.

What chemlean checks here, with no assumptions beyond the stated givens and no float:

  * `f11_derivative_is_cos_squared`: the exact derivative identity, by `change` under
    the trig rates (sin t)' = cos t, (cos t)' = -sin t, with sin^2 + cos^2 = 1.
  * `endpoint_product_le_quarter`: -s0 c0/2 <= 1/4 from s0^2 + c0^2 = 1, exact.
  * `endpoint_evaluation`: F11(b) - F11(a) = L/2 - s0 c0/2 from sin(b) = 0 and L = b - a,
    exact algebra.
  * `endpoint_increment_at_most_pi_plus_quarter`: the rational inequality
    F11(b) - F11(a) <= p + 1/4 from L < 2 p and s0^2 + c0^2 = 1, exact.  It fits the two
    endpoint lemmas with `show(..., using=[...])`, so chemlean also checks that they share
    their unknowns and hypotheses before their conclusions are joined.

What chemlean cannot check, and is left open as a named gap:

  * `integral_of_cos_squared_over_the_window`: the FTC2 evaluation
    int_W cos^2 t dt = F11(2 pi k) - F11(theta0).  chemlean has no term former for a
    definite integral, so this rests on the smallest missing certificate: an integral
    term former `int_a^b f` with the fundamental theorem of calculus (K7-A06, FTC2),
    applied to the C1 antiderivative F11.  K7-A15 supplies the trig derivative and the
    endpoint value sin(2 pi k) = 0.  The stated conclusion `int_W cos^2 t dt <= pi + 1/4`
    cannot be written either, so `window_integral_at_most_pi_plus_quarter` records the
    sorry together with the endpoint bound, and attaching the one to the other is by
    reading (see the last join below).

Joins by reading (no program checks these):

  * The window length hypothesis is exactly `L < 2 pi`; it is supplied here as the
    hypothesis `L < 2 * p`, where the unknown `p` stands for the real number pi, because
    chemlean's `pi` is an inexact quantity and cannot enter a symbolic polynomial proof.
    The join is `p = pi`.  `p` is constrained only by `L < 2 p`; it is otherwise free, so
    the bound proved for every such `p` gives the instance `p = pi`.
  * The unknowns `st`, `ct` stand for `sin t`, `cos t`, and the declared rates
    `t' = 1`, `st' = ct`, `ct' = -st` are the physical derivatives of `t`, `sin t`, `cos t`.
    That this identification is the real one is K7-A15 (the trig rates); `change` checks
    only that F11 changes as the declared rates say.  This is not re-derived here.
  * The endpoint value sin(2 pi k) = 0 is supplied as the hypothesis `sb = 0` with
    `sb = sin(b)`, `b = 2 pi k`; it is K7-A15 (period 2 pi) and is not re-derived here.
  * `s0 = sin(theta0)`, `c0 = cos(theta0)`, with s0^2 + c0^2 = 1 stated as a given.
  * FTC2 (K7-A06) is the gap named in `integral_of_cos_squared_over_the_window`; it
    needs the definite-integral term former that chemlean does not have.  The theorem
    `window_integral_at_most_pi_plus_quarter` attaches that integral equality to the
    endpoint bound; chemlean cannot state `int_W` here, so it does not check that the
    `F11`, `theta0` and `2 pi k` of the sorry are the same ones as in the endpoint bound.
    The endpoint algebra itself is composed by `show(..., using=[...])`, which does check
    that its lemmas share their unknowns and hypotheses; only the integral attachment is
    by reading.

No `sorry` is hidden: `--sorries` lists the one gap and the theorem that waits on it.
"""

from chemlean import *

QUARTER = exact("1/4")

# One set of unknowns for all the theorems, so that `show(..., using=[...])` can fit the
# endpoint lemmas together and check that they speak of the same numbers.
t, st, ct = unknown("t"), unknown("st"), unknown("ct")
a, b, L, p, s0, c0, sb, cb = (
    unknown("a"),
    unknown("b"),
    unknown("L"),
    unknown("p"),
    unknown("s0"),
    unknown("c0"),
    unknown("sb"),
    unknown("cb"),
)


# --------------------------------------------------------- the antiderivative derivative


@theorem
def f11_derivative_is_cos_squared():
    """F11(t) = t/2 + sin(t) cos(t)/2 has F11'(t) = cos^2 t.

    With the rates t' = 1, sin(t)' = cos(t), cos(t)' = -sin(t),
        change(F11) = 1/2 + (cos^2 t - sin^2 t)/2 = (1 + cos^2 t - sin^2 t)/2 = cos^2 t,
    the last step by sin^2 t + cos^2 t = 1.  That `st`, `ct` are `sin t`, `cos t` and that
    these rates are the physical trig derivatives is the K7-A15 join by reading, not checked.
    """
    with given(st * st + ct * ct == 1, example=[st == 0, ct == 1, t == 0]):
        f11 = t / 2 + st * ct / 2
        rates = [(t, 1), (st, ct), (ct, -st)]
        return show(change(f11, rates) == ct * ct)


# --------------------------------------------------------------- the endpoint product


@theorem
def endpoint_product_le_quarter():
    """s0^2 + c0^2 = 1 gives -s0 c0/2 <= 1/4.

    From (s0 + c0)^2 = s0^2 + 2 s0 c0 + c0^2 = 1 + 2 s0 c0 >= 0, so -s0 c0 <= 1/2.
    """
    with given(s0 * s0 + c0 * c0 == 1, example=[s0 == 0, c0 == 1]):
        return show(-s0 * c0 / 2 <= QUARTER, using=[(s0 + c0) ** 2])


# ------------------------------------------------------------- the endpoint evaluation


@theorem
def endpoint_evaluation():
    """F11(b) - F11(a) = L/2 - s0 c0/2, when sin(b) = 0 and L = b - a.

    F11(b) = b/2 + sin(b) cos(b)/2 = b/2 because sin(b) = 0, so the difference is
    (b - a)/2 - s0 c0/2 = L/2 - s0 c0/2.  `endpoint_increment_at_most_pi_plus_quarter`
    fits this lemma in with `show(..., using=[endpoint_evaluation, ...])`.
    """
    with given(
        sb == 0,
        b - a == L,
        s0 * s0 + c0 * c0 == 1,
        example=[a == 0, b == 3, L == 3, s0 == 0, c0 == 1, sb == 0, cb == 1],
    ):
        f11_b = b / 2 + sb * cb / 2
        f11_a = a / 2 + s0 * c0 / 2
        return show(f11_b - f11_a == L / 2 - s0 * c0 / 2)


# --------------------------------------------------- the rational trust-region inequality


@theorem
def endpoint_increment_at_most_pi_plus_quarter():
    """L/2 - s0 c0/2 <= p + 1/4, when L = b - a, L < 2 p and s0^2 + c0^2 = 1.

    L < 2 p gives L/2 < p.  `endpoint_evaluation` gives F11(b) - F11(a) = L/2 - s0 c0/2 and
    `endpoint_product_le_quarter` gives -s0 c0/2 <= 1/4; adding them gives the bound (strict,
    hence non-strict).  The two lemmas are fitted here by `show(..., using=[...])`, which checks
    that their hypotheses follow from the ones below and that they speak of the same unknowns.
    Here `p` stands for the real number pi (see the joins at the top).
    """
    with given(
        sb == 0,
        b - a == L,
        2 * p > L,
        s0 * s0 + c0 * c0 == 1,
        example=[a == 0, b == 3, L == 3, p == 2, s0 == 0, c0 == 1, sb == 0, cb == 1],
    ):
        f11_b = b / 2 + sb * cb / 2
        f11_a = a / 2 + s0 * c0 / 2
        return show(
            f11_b - f11_a <= p + QUARTER,
            using=[endpoint_evaluation, endpoint_product_le_quarter],
        )


# ------------------------------------------------------------ the missing FTC2 step


@theorem
def integral_of_cos_squared_over_the_window():
    """int_W cos^2 t dt = F11(2 pi k) - F11(theta0).  NOT SHOWN: FTC2 certificate.

    K7-A06 (FTC2) says int_a^b F' = F(b) - F(a) for C1 F.  With W = [theta0, 2 pi k],
    F = F11, and F11' = cos^2 t (checked above), it gives
        int_W cos^2 t dt = F11(2 pi k) - F11(theta0).
    chemlean has no term former for a definite integral, so the equality cannot be
    written, let alone checked.  This is the smallest missing certificate.  K7-A15
    supplies the endpoint sin(2 pi k) = 0 used on the right-hand side.
    """
    return sorry(
        "FTC2 on W = [theta0, 2 pi k] for the C1 antiderivative F11: "
        "int_W cos^2 t dt = F11(2 pi k) - F11(theta0), needing a definite-integral "
        "term former"
    )


@theorem
def window_integral_at_most_pi_plus_quarter():
    """int_W cos^2 t dt <= pi + 1/4 for a window of length L < 2 pi.  NOT CHECKED AS STATED.

    chemlean cannot state `int_W cos^2 t dt <= pi + 1/4`, because it has no definite-integral
    term former.  What this theorem records is the FTC2 equality (the named sorry) together with
    the exact endpoint bound `F11(b) - F11(a) <= p + 1/4` proved in
    `endpoint_increment_at_most_pi_plus_quarter`.  Attaching that bound to `int_W` through
    `int_W cos^2 t dt = F11(2 pi k) - F11(theta0)` is a hand join: chemlean does not check that
    the `F11`, `theta0` and `2 pi k` of the sorry are the ones in the endpoint bound.  The
    endpoint algebra itself is checked, and so is the composition of its two lemmas.
    """
    return integral_of_cos_squared_over_the_window() and (
        endpoint_increment_at_most_pi_plus_quarter()
    )
