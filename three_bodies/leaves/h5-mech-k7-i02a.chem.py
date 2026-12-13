"""K7-I02a: the checkable halves of int_0^{2 pi} |sin t| dt = 4, and the open certificate.

This is K7-I02 of three_bodies/leaves/K7-MICRO-LEDGER.md, the |sin| turn integral used
by the lifted-hit correlation bound.  The obligation has two parts:

  (1) int_0^{2 pi} |sin t| dt = 4;
  (2) int_0^tau |sin u| du <= 4 for 0 <= tau <= 2 pi.

What this program checks, exactly and for every case:

  * the sign pieces of the antiderivative, with |x| native to the language:
        where sin t >= 0,  d/dt(-cos t) = sin t = |sin t|;
        where sin t <= 0,  d/dt( cos t) = -sin t = |sin t|;
    `change` is chemlean's exact chain rule, so these are rational identities, not
    analytic ones: the rates cos' = -sin and sin' = cos are *declared*, not derived;
  * the endpoint arithmetic of the FTC2 split at t = pi: with cos 0 = cos 2 pi = 1
    and cos pi = -1, (cos 0 - cos pi) + (cos 2 pi - cos pi) = 4;
  * the order arithmetic of the subinterval bound: a nonnegative accumulator with
    J(tau) <= J(2 pi) and J(2 pi) = 4 has J(tau) <= 4.

What this program does NOT check, and cannot check, is parts (1) and (2) themselves.
chemlean has no term former for a definite integral: an atom is a `name`, `root` or
`inverse` only (certificates.py `_read_atoms`), and no step or rule introduces
`int_a^b f`.  So there is no formula that says `int_0^{2 pi} |sin t| dt = 4` for this
program to prove.  The gap is carried as the named sorry below and reported in the
markdown.  Nothing is weakened: the sorry has exactly the ledger's statement.

Joins by reading, which no program here checks:

  * the declared rates (cos)' = -sin, (sin)' = cos are K7-A15's trig derivative,
    assumed as the rates of the motion and not derived.  K7-A15 is itself open;
  * the sign of sin on the half-periods, sin t >= 0 on [0, pi] and sin t <= 0 on
    [pi, 2 pi], is a reading fact that chooses which derivative piece applies.  It is
    neither checked here nor expressible: sin of a symbolic variable is not a chemlean
    formula (boundary B-T).  The two derivative theorems take st >= 0 / st <= 0 as
    givens, so the program does not overclaim, but the sign fact is one more missing
    piece beside the four constructs this file names;
  * cos 0 = 1 is exact in chemlean and is checked below as `cos_zero_is_one`;
    cos pi = -1 is not checkable: cos of a number is an inexact error ball, so
    `cos(pi) == -1` is an error.  Hence cos pi = -1 enters the endpoint theorem
    only as a given, and the theorem is conditional on it;
  * FTC2 and additivity at t = pi are K7-A06, and monotonicity of the integral of a
    nonnegative function is K7-I05.  All three are among the ledger's BLOCKERs.
"""

from chemlean import *


@theorem
def derivative_of_minus_cos_is_abs_sin_where_sin_is_nonnegative():
    """Where st >= 0: d/dt(-ct) = st = |st|."""
    ct, st = unknown("ct"), unknown("st")
    with given(st >= 0):
        return show(change(-ct, [(ct, -st), (st, ct)]) == abs(st))


@theorem
def derivative_of_cos_is_abs_sin_where_sin_is_nonpositive():
    """Where st <= 0: d/dt(ct) = -st = |st|."""
    ct, st = unknown("ct"), unknown("st")
    with given(st <= 0):
        return show(change(ct, [(ct, -st), (st, ct)]) == abs(st))


@theorem
def abs_sign_cases_agree_at_zero():
    """abs(st) is st where st >= 0 and -st where st <= 0, the two pieces meeting at 0."""
    st = unknown("st")
    if st >= 0:
        return show(abs(st) == st)
    else:
        return show(abs(st) == -st)


@theorem
def cos_zero_is_one():
    """cos 0 = 1 exactly (the one circular endpoint chemlean can evaluate exactly)."""
    return cos(0) == 1


@theorem
def the_two_sign_pieces_give_the_endpoint_difference():
    """With c0 = 1, cp = -1, c2 = 1: (c0 - cp) + (c2 - cp) = 4.

    This is the arithmetic of the FTC2 split at pi:
      int_0^{pi} |sin| = (-cos pi) - (-cos 0) = c0 - cp = 2,
      int_pi^{2 pi} |sin| = cos(2 pi) - cos(pi) = c2 - cp = 2.
    """
    c0, cp, c2 = unknown("c0"), unknown("cp"), unknown("c2")
    with given(c0 == 1, cp == -1, c2 == 1):
        return show((c0 - cp) + (c2 - cp) == 4)


@theorem
def a_nonnegative_accumulator_is_bounded_by_its_full_period_value():
    """0 <= tau <= tp, J(tau) <= J(tp), J(tp) = 4 give J(tau) <= 4.

    The order step of the subinterval bound, with tp standing for 2 pi.
    """
    tau, tp, jt, jp = (unknown(n) for n in ("tau", "tp", "jt", "jp"))
    with given(tau >= 0, tau <= tp, jt <= jp, jp == 4):
        return show(jt <= 4)


@theorem
def sorry_integral_of_abs_sin_over_a_period():
    """int_0^{2 pi} |sin t| dt = 4, and int_0^tau |sin u| du <= 4 for 0 <= tau <= 2 pi.

    Not expressible in chemlean: no integral atom, no FTC2 step, no additive
    interval rule, and no exact value of cos(pi).  Named sorry, the whole of K7-I02.
    """
    return sorry(
        "int_0^{2 pi} |sin t| dt = 4 and int_0^tau |sin| <= 4 for 0 <= tau <= 2 pi: "
        "no definite-integral term former or FTC2 certificate in chemlean (K7-I02)"
    )
