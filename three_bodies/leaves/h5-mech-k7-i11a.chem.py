"""K7-I11a: the window integral of cos^2, exactly.

K7-I11 of three_bodies/leaves/K7-MICRO-LEDGER.md (old gap
`sorry_integral_of_cos_squared_over_a_period`, h4-k7-clock-lifted-hit.chem.py line 280):

    With sin^2 t + cos^2 t = 1 and F11(t) = t/2 + sin(t) cos(t)/2,
        F11'(t) = cos^2 t,
    and on the window W = [theta0, 2 pi k] of length L = 2 pi k - theta0 < 2 pi,
        int_W cos^2 t dt = F11(2 pi k) - F11(theta0)
                         = L/2 - sin(theta0) cos(theta0)/2
                         <= pi + 1/4,
    since L/2 < pi and -sin(theta0) cos(theta0)/2 <= 1/4.

The obligation is closed, exactly.  The merged chemlean at 0269143d supplies the two rules
the old leaf was waiting for:

  * A06 (#119): the definite integral `integral(F, rates, by=x, start=a, end=b)` is FTC2,
    with value `F(b) - F(a)`.
  * A15 (#120) with the wave composition (#121, #122): `angle("t")`, exact `sin` and `cos`
    at a symbolic angle, exact `pi_angle`, `integer("k")` and `whole_turn(k)` with
    `sin(whole_turn(k)) = 0` and `cos(whole_turn(k)) = 1`, and the chain rule inside the
    integral certificate.  The wave-aware path checks that the exhibited `F11` changes at
    `cos^2 t` along `t' = 1`, including the exact rates `sin(t)' = cos(t)`,
    `cos(t)' = -sin(t)`.

What this program checks, exactly, with no float and no `sorry`:

  * `integral_of_cos_squared_over_the_window`: the FTC2 evaluation, in the window-length
    form of the parent,
        int_W cos^2 t dt = L/2 - sin(theta0) cos(theta0)/2,
    with `W = [theta0, whole_turn(k)]` and `L = whole_turn(k) - theta0`.
  * `window_integral_at_most_pi_plus_quarter`: the bound
        int_W cos^2 t dt <= pi + 1/4
    for every such window with `L < 2 pi`, from `L/2 < pi` and the circle
    `sin(theta0)^2 + cos(theta0)^2 = 1`.

Retained exact algebra from the pre-integral leaf (checked, but not needed by the two
integral theorems above): the conditional derivative `change` identity for `F11`, the
endpoint product bound, the endpoint evaluation for generic placeholders, and the generic
real-`p` endpoint inequality.  The generic-`p` theorem is a statement about an arbitrary
real `p`; it makes no claim that `p` is pi, so it is not a join.

No step below is a join by reading.  The rules A06 and A15 are implemented and checked in
chemlean itself, with their certificates, tests and ADRs (0033--0035); they are not
assumptions of this leaf.  The former placeholder `p = pi`, the former hand identification
of the declared trig rates, and the former hand value `sin(2 pi k) = 0` are all now exact
terms of the language: `pi_angle` is the exact angle pi, `sin` and `cos` of an `angle` are
exact waves, and `whole_turn(k)` evaluates the endpoint waves exactly.  Every hypothesis
below is explicit: `whole_turn(k) = theta0 + length` and `length < 2 pi`.  The circle for
`theta0` is a built-in fact of the exact wave rule, not extra input.
"""

from chemlean import *

QUARTER = exact("1/4")

# One set of unknown names for the retained generic lemmas, so that
# `show(..., using=[...])` can fit the endpoint lemmas together.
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

    With the declared rates t' = 1, sin(t)' = cos(t), cos(t)' = -sin(t),
        change(F11) = 1/2 + (cos^2 t - sin^2 t)/2 = (1 + cos^2 t - sin^2 t)/2 = cos^2 t,
    the last step by sin^2 t + cos^2 t = 1.  This is a conditional rational identity about
    the declared rates; it asserts nothing about a physical sine or cosine, and it is not
    used by the integral theorems, whose wave-aware certificate checks the same derivative.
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
    (b - a)/2 - s0 c0/2 = L/2 - s0 c0/2.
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


# --------------------------------------------------- the generic endpoint inequality


@theorem
def endpoint_increment_at_most_pi_plus_quarter():
    """L/2 - s0 c0/2 <= p + 1/4, when L = b - a, L < 2 p and s0^2 + c0^2 = 1.

    L < 2 p gives L/2 < p.  `endpoint_evaluation` gives F11(b) - F11(a) = L/2 - s0 c0/2 and
    `endpoint_product_le_quarter` gives -s0 c0/2 <= 1/4; adding them gives the bound (strict,
    hence non-strict).  `p` is an arbitrary real here; this theorem makes no claim that p is
    pi.  The two lemmas are fitted by `show(..., using=[...])`, which checks that their
    hypotheses follow from the ones below and that they speak of the same unknowns.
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


# --------------------------------------------------------- the window integral, exact


@theorem
def integral_of_cos_squared_over_the_window():
    """FTC2 evaluates the exact window integral: int_W cos^2 t dt = L/2 - s0 c0/2.

    W = [theta0, whole_turn(k)] and L = whole_turn(k) - theta0.  The exhibited
    antiderivative F11(t) = t/2 + sin(t) cos(t)/2 changes at cos^2 t along t' = 1 on the
    wave-aware path, so the integral's value is F11(whole_turn(k)) - F11(theta0).  At the
    whole turn sin is 0 and cos is 1, exactly, so that value is
        whole_turn(k)/2 - theta0/2 - sin(theta0) cos(theta0)/2
      = L/2 - sin(theta0) cos(theta0)/2.
    This is the parent's `L/2 - sin(2 theta0)/4` written with sin(2 theta0) = 2 s0 c0; the
    language keeps `sin(2 theta0)` as an opaque atom, so the product form is used.
    """
    t = angle("t")
    theta0 = angle("theta0")
    k = integer("k")
    turn = whole_turn(k)
    f11 = t / 2 + sin(t) * cos(t) / 2
    area = integral(f11, [(t, 1)], by=t, start=theta0, end=turn)
    length = unknown("length")
    with given(turn == theta0 + length):
        return show(area == length / 2 - sin(theta0) * cos(theta0) / 2)


@theorem
def window_integral_at_most_pi_plus_quarter():
    """int_W cos^2 t dt <= pi + 1/4 for a window W = [theta0, whole_turn(k)] with L < 2 pi.

    `length = whole_turn(k) - theta0` is the window length and is constrained by
    `length < 2 pi` exactly.  The integral's value is `length/2 - s0 c0/2`, and the circle
    `s0^2 + c0^2 = 1` gives `-s0 c0/2 <= 1/4`, so the value is at most
    `length/2 + 1/4 < pi + 1/4`.  The inequality is checked as one exact claim about the
    integral; `pi` is the exact `pi_angle`, not an inexact number.
    """
    t = angle("t")
    theta0 = angle("theta0")
    k = integer("k")
    turn = whole_turn(k)
    f11 = t / 2 + sin(t) * cos(t) / 2
    area = integral(f11, [(t, 1)], by=t, start=theta0, end=turn)
    length = unknown("length")
    with given(turn == theta0 + length, length < 2 * pi_angle):
        return show(
            area <= pi_angle + QUARTER,
            using=[(sin(theta0) + cos(theta0)) ** 2],
        )
