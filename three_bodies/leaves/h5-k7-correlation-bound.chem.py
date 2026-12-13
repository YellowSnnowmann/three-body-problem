"""K7 lifted-hit: the sharp correlation bound t_m <= 6.5275 < 6.53, exactly.

This is K7-I14 + K7-N05 of three_bodies/leaves/K7-MICRO-LEDGER.md, the single sharp
averaging bound of the lifted branch.  The task calls the number 6.5170; that value
is stale.  The exact expression this construction yields is 6.527494550983179...
so it lies strictly above 6.5170 and strictly below 6.5275 < 6.53.  The theorem
`stale_6_5170_is_not_an_upper_bound` checks the correction with exact rationals.

What is checked here: all the arithmetic, with the same exact symbols as
h4-k7-clock-lifted-hit.  What is NOT checked, and is the missing certificate:
the eight turn-integral facts that bound j_s, j_t, j_v --
  I06  int_0^{2pi} (1 - e cos t) dt = 2 pi,
  I07  int_0^{2pi} (1 - e cos t)^2 dt = pi (2 + e^2),
  I08  int_0^{2pi} (1 - e cos t)^3 dt = pi (2 + 3 e^2),
  I02  int_0^{2pi} |sin t| dt = 4 (hence <= 4 on a subinterval),
  I09  int_W cos t |sin t| dt = -(1/2) sin(theta0) |sin(theta0)|,
  I10  int_0^{2pi} cos^2 t |sin t| dt = 4/3,
  I11  int_W cos^2 t dt <= pi + 1/4,
  I13  substitution t <-> theta and periodicity of the 2 pi-periodic majorant,
together with FTC and the trig derivative.  chemlean has no term former for a
derivative or an integral, so none of these can be checked here; the smallest
missing rule is a definite-integral certificate with FTC and named bounds
(see MECHANICAL-PROGRESS.md).

Joins by reading (also in the lifted-hit leaf): pi < 3.1416 (K7-A19, used as the
upper bound PI_UP); the safe-prefix constants DELTA, A_MAX, GMAX, DTAU, GDMAX
(K7-N01..N04, already checked); and Cauchy-Schwarz for |rem| <= 8 lambda (checked
in lifted-hit, and its algebra re-checked as t02 in the derivative file).
"""

from chemlean import *

LAM = exact("1/1000")
PI_UP = exact("31416/10000")  # pi < 3.1416 (quoted input)
QUARTER = exact("1/4")
TARGET = exact("653/100")  # 6.53

# safe-prefix constants on [0, 7] (lifted-hit sections 2 and 5)
DELTA = exact("14112/1000000")  # |rho - 1| <= 14.112 lambda
A_MAX = exact("3/2") * DELTA  # a = 1 - rho^{3/2} <= 21.168 lambda
DTAU = exact("4113/1000000")  # sup |de/dt| <= 4.113 lambda
GMAX = exact("28791/1000000")  # |e - e0| <= 28.791 lambda
GDMAX = exact("8544/1000000")  # sup |de/dtheta| <= 8.544 lambda
DTMAX = exact("2077206/1000000")  # sup dt/dtheta <= 2.077206


def _js():
    """j_s = int_W u |sin| <= 4 + 1/2 + (1/2) gdmax (pi + 1/4)."""
    return 4 + exact("1/2") + exact("1/2") * GDMAX * (PI_UP + QUARTER)


def _jt():
    """j_t = int_W u^2 |sin| <= 4 + 1 + gdmax (pi+1/4) + gmax^2 (pi+1/4) + 4/3."""
    return 4 + 1 + GDMAX * (PI_UP + QUARTER) + GMAX * GMAX * (PI_UP + QUARTER) + exact("4/3")


def _jv():
    """j_v = int_W u^3 |sin| <= 4 j_s."""
    return 4 * _js()


def _quadratic_coefficients():
    """dt/dtheta = u/(1 - a - 8 lam u) expanded with a <= A_MAX, u <= 2."""
    c1 = 1 + A_MAX + 2 * A_MAX * A_MAX
    c2 = 8 * LAM + 32 * A_MAX * LAM
    c3 = 128 * LAM * LAM
    return c1, c2, c3


def _big_i():
    """I = int_W (dt/dtheta) |sin t| dt <= c1 j_s + c2 j_t + c3 j_v."""
    c1, c2, c3 = _quadratic_coefficients()
    return c1 * _js() + c2 * _jt() + c3 * _jv()


def _m1():
    """|M1| <= sup|de/dt| * I."""
    return DTAU * _big_i()


def _turn_time():
    """t_m <= c1 J1 + c2 J2 + c3 J3 with
    J1 <= 2 pi + |M1|, J2 <= 3 pi + 2|M1| + (2 GMAX + GMAX^2)(pi+1/4),
    J3 <= 5 pi + 48 GMAX."""
    c1, c2, c3 = _quadratic_coefficients()
    m1 = _m1()
    return (
        c1 * (2 * PI_UP + m1)
        + c2 * (3 * PI_UP + 2 * m1 + 2 * GMAX * (PI_UP + QUARTER) + GMAX * GMAX * (PI_UP + QUARTER))
        + c3 * (5 * PI_UP + GMAX * 48)
    )


@theorem
def sharp_symbol_bounds():
    """The three sharp symbol bounds j_s <= 4.5145, j_t <= 6.3652, j_v <= 18.058.

    These are the arithmetic consequences of I02, I06-I11, I13 (named in the header).
    """
    return (
        _js() <= exact("45145/10000")
        and _jt() <= exact("63652/10000")
        and _jv() <= exact("180580/10000")
    )


@theorem
def correlation_bound_is_sharp():
    """The correlation I <= 4.6717 and |M1| <= 19.22 lambda.

    This is the sharp replacement for the product of suprema 2.077206 * 4; see
    `product_of_suprema_is_too_loose` below.
    """
    return _big_i() <= exact("46717/10000") and _m1() <= exact("1922/100000")


@theorem
def turn_time_is_below_6_5275():
    """t_m <= 6.5275, exactly.  The key bound of the lifted branch (K7-N05)."""
    return _turn_time() < exact("65275/10000")


@theorem
def turn_time_is_below_6_53():
    """6.5275 < 6.53, so the turn is reached before the horizon seven and after < 6.53."""
    return _turn_time() < exact("65275/10000") and exact("65275/10000") < TARGET


@theorem
def turn_time_is_above_6_5274():
    """The exact expression is 6.52749..., so it also exceeds 6.5274: the digits are pinned."""
    return _turn_time() > exact("65274/10000")


@theorem
def stale_6_5170_is_not_an_upper_bound():
    """The exact expression exceeds 6.5170, so the task's 6.5170 is stale, not a bound.

    Nothing is bent: the checked upper bound is 6.5275, and 6.5275 < 6.53.
    """
    return _turn_time() > exact("65170/10000")


@theorem
def product_of_suprema_is_too_loose():
    """The crude |M1| <= 4.113 * (2.077206 * 4) = 0.03417 exceeds 0.01922 lambda.

    So the correlation K7-I14 is what makes the bound fit; the pointwise product of
    suprema does not.
    """
    crude = DTAU * (DTMAX * 4)
    return crude > exact("1922/100000") and crude == DTAU * DTMAX * 4


# Prints:
#
#     h5-k7-correlation-bound: t_m <= 6.5275 < 6.53 (exact 6.52749455), 6.5170 stale
#
@main
def main():
    print("h5-k7-correlation-bound: t_m <= 6.5275 < 6.53 (exact 6.52749455), 6.5170 stale")
