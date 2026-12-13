"""K7 I09: the antiderivative of cos t |sin t|, exactly as far as chemlean can state it.

Obligation (K7-I09 in K7-MICRO-LEDGER.md; source `h4-k7-clock-lifted-hit.chem.py` line 267,
the named sorry `sorry_integral_of_cos_times_abs_sin`):

    int_W cos t |sin t| dt = -(1/2) sin(theta0) |sin(theta0)|,   W = [theta0, 2 pi k],
    with sin(2 pi k) = 0.

What this program checks, with chemlean's exact chain rule:

  * Where st = sin t is not zero, dF9/dt = ct |st| for F9 = (1/2) st |st|.  This is a rational
    identity: `abs(st)` is `sqrt(st^2)`, and under st != 0 the root rule gives ct |st|.
  * Where st = 0, both F9 and ct |st| are 0, for every ct with ct^2 + st^2 = 1.  That is a
    symbolic statement about a whole family of cases, not the concrete 0 = 0.  That F9 is C1
    at the corner, with derivative 0 there, is the join J-C1: it needs a difference quotient,
    which has no chemlean rule.
  * sin(2 pi k) = 0 at the whole turns k = 0, 1, 2, 3, read from `turn(k).im`.

The integral itself cannot be written in chemlean.  There is no integral term former: the atom
kinds are `unknown`, `root` and `inverse` only (an `integral` atom is refused), and sin/cos of
an unknown angle are refused, so `cos t |sin t|` and `sin(theta0)|sin(theta0)|` have no
formula.  The integral is the named sorry below.  It is proved BY HAND in
`h5-mech-k7-i09a.md`, from the derivative identity here, FTC2 (K7-A06) and the endpoint
sin(2 pi k) = 0 (K7-A15).  `K7_I09_assembled` states the whole obligation, resting on those
checked parts and on the one named step.

Joins by reading (no program checks them; the .md carries each proof):
  J-C1    g(s) = (1/2) s|s| is C1 on R with g'(s) = |s|, including at s = 0 by the difference
          quotient (1/2)|h| -> 0; so F9(t) = g(sin t) is C1 and F9' = |sin t| cos t everywhere.
          Not machine-checked: at the corner the root rule would divide by |sin t| = 0.
  J-RATE  d(sin t)/dt = cos t, d(cos t)/dt = -sin t, and sin^2 t + cos^2 t = 1  (K7-A15 rates).
  J-TURN  sin(2 pi k) = 0 for a whole number of turns k  (K7-A15 endpoint).  Checked below only
          at the exact turns k = 0,1,2,3; the symbolic k is not a chemlean object.
  J-FTC2  For C1 F on [a,b], int_a^b F' = F(b) - F(a)  (K7-A06; no term former in chemlean).

No float appears.  Every number is exact.  No claim is weakened and no rule is added.
"""

import chemlean
from chemlean import *
from chemlean.certificates import _read_atoms


def _message(call):
    """The message of the error a call raises, or an empty string if it raises none."""
    try:
        call()
    except Exception as error:
        return str(error)
    return ""


# ------------------------------------- the antiderivative, checked as an exact chain rule


@theorem
def the_antiderivative_has_the_right_derivative():
    """F9 = (1/2) st |st|, with st = sin t, ct = cos t (rates ct, -st), ct^2 + st^2 = 1.

    Where st != 0, dF9/dt = ct |st|.  `abs(st)` is `sqrt(st^2)`, so `change` applies its exact
    root rule: the computed rate is (1/2 st^2 ct + 1/2 ct sqrt(st^2)^2) / sqrt(st^2), which is
    ct sqrt(st^2) = ct |st| under st^2 > 0.
    """
    st, ct = unknown("st"), unknown("ct")
    with given(ct * ct + st * st == 1, st != 0, example=[st == 1, ct == 0]):
        return show(change(st * abs(st) / 2, [(st, ct), (ct, -st)]) == ct * abs(st))


@theorem
def the_two_sides_vanish_where_st_is_zero():
    """Where st = 0, F9 = 0 and ct |st| = 0, for every ct with ct^2 + st^2 = 1.

    The hypothesis st = 0 is symbolic, so this covers every point with sin t = 0, not just one
    value: F9 and the right side of the derivative identity take the same value, 0.  That the
    derivative itself exists there and is 0 is the join J-C1, by the difference quotient; the
    root rule cannot reach the corner because it divides by |st|.
    """
    st, ct = unknown("st"), unknown("ct")
    with given(st == 0, ct * ct + st * st == 1, example=[st == 0, ct == 1]):
        return show(st * abs(st) / 2 == 0) and show(ct * abs(st) == 0)


@theorem
def the_endpoint_sine_is_zero_at_whole_turns():
    """sin(2 pi k) = 0 for the whole turns k = 0, 1, 2, 3, read from `turn(k).im`.

    `turn(k)` is the exact point (cos 2 pi k, sin 2 pi k); its imaginary part is exactly 0.  The
    general symbolic k is the join J-TURN.  `turn` is exact at every rational share of a whole
    turn; a symbolic integer k is not a chemlean object, so no single theorem can cover all k.
    """
    return (
        turn(exact(0)).im == 0
        and turn(exact(1)).im == 0
        and turn(exact(2)).im == 0
        and turn(exact(3)).im == 0
    )


# ------------------------------------- the integral cannot be stated: the missing certificate


@theorem
def the_language_has_no_integral_term_former():
    """Witness, not a proof step: no integral name exists, and an `integral` atom is refused.

    The documented atom kinds are `unknown`, `root` and `inverse`; reading an `integral` atom
    fails with "nothing is known of atoms of the kind integral".  So `int_W ...` cannot be built:
    the missing certificate is an integral term former plus an FTC2 rule that would turn a
    pointwise identity dF/dt = f into int f = F(b) - F(a).  This theorem is evidence about the
    language, not a step of the K7-I09 proof.
    """
    surface = set(chemlean.__all__)
    absent = all(name not in surface for name in ("integral", "integrate", "antiderivative"))
    refused = "nothing is known of atoms of the kind integral" in _message(
        lambda: _read_atoms([{"integral": []}])
    )
    return absent and refused


@theorem
def a_wave_of_an_unknown_angle_is_refused():
    """Witness, not a proof step: sin and cos of a symbolic angle are refused.

    The integrand `cos t |sin t|` and the value `(1/2) sin(theta0)|sin(theta0)|` both need the
    wave of a variable, which the language does not have; `turn` is exact only at rational
    shares of a whole turn, not at a symbolic angle.  This is the second half of the block.
    This theorem is evidence about the language, not a step of the K7-I09 proof.
    """
    st = unknown("st")
    return all("not an exact number or quantity" in _message(lambda f=f: f(st)) for f in (sin, cos))


# ------------------------------------- the one still-missing step, named


@theorem
def sorry_integral_of_cos_times_abs_sin():
    """int_W cos t |sin t| dt = -(1/2) sin(theta0)|sin(theta0)|, W = [theta0, 2 pi k].

    Proved by hand in h5-mech-k7-i09a.md: F9 above is a C1 antiderivative of cos t |sin t|, so
    FTC2 (K7-A06) gives int_W = F9(2 pi k) - F9(theta0) = 0 - (1/2) sin(theta0)|sin(theta0)|,
    using sin(2 pi k) = 0 (K7-A15).  Named sorry only because chemlean cannot state an integral.
    """
    return sorry(
        "int_W cos t |sin t| dt = -(1/2) sin(theta0)|sin(theta0)| (FTC2 + sin(2 pi k) = 0)"
    )


@theorem
def K7_I09_assembled():
    """The obligation K7-I09, assembled from its checked parts and the one named step.

    Everything except the FTC2 evaluation is proved above: the derivative identity where
    st != 0, the value agreement where st = 0, and the endpoint at whole turns.  This theorem
    states the whole claim and rests on the named gap, so `--sorries` reports exactly one open
    step.  The joins J-C1, J-RATE, J-TURN and J-FTC2 stay joins; none is a chemlean step.
    """
    return (
        the_antiderivative_has_the_right_derivative()
        and the_two_sides_vanish_where_st_is_zero()
        and the_endpoint_sine_is_zero_at_whole_turns()
        and sorry_integral_of_cos_times_abs_sin()
    )
