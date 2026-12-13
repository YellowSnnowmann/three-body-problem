"""K7 I09: the antiderivative of cos t |sin t|, exactly as far as chemlean can state it.

Obligation (K7-I09 in K7-MICRO-LEDGER.md; source `h4-k7-clock-lifted-hit.chem.py` line 267,
the named sorry `sorry_integral_of_cos_times_abs_sin`):

    int_W cos t |sin t| dt = -(1/2) sin(theta0) |sin(theta0)|,   W = [theta0, 2 pi k],
    with sin(2 pi k) = 0.

What this program checks, with chemlean's exact chain rule, is the one piece that is a rational
identity.  Let st = sin t, ct = cos t, with ct^2 + st^2 = 1 and the trig rates dst/dt = ct,
dct/dt = -st.  The antiderivative is

    F9 = (1/2) st |st|.

Then dF9/dt = ct |st| wherever st != 0 (`change`, via abs(st) = sqrt(st^2)), and both sides are
0 where st = 0.  The end values sin(2 pi k) = 0 are read off the exact turn points `turn(k)` at
whole numbers of turns.  So F9 is a C1 antiderivative of cos t |sin t| on the whole window.

What is NOT checked here, and cannot even be written in chemlean, is the integral itself.  The
language has no integral term former: `integral`/`integrate`/`antiderivative` are not names, the
atom kinds are `unknown`, `root` and `inverse` only (an `integral` atom is refused), and
`sin`/`cos` of an unknown angle are refused, so `cos t |sin t|` and `sin(theta0)|sin(theta0)|`
have no formula.  The integral is therefore left as the named sorry below and is proved BY HAND
in `h5-mech-k7-i09a.md`, from the derivative identity here, FTC2 (K7-A06) and the endpoint
sin(2 pi k) = 0 (K7-A15).

Joins by reading (no program checks them; the .md carries each proof):
  J-C1    g(s) = (1/2) s|s| is C1 on R with g'(s) = |s|, including at s = 0 by the difference
          quotient (1/2)|h| -> 0; so F9(t) = g(sin t) is C1 and F9' = |sin t| cos t everywhere.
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
def the_derivative_agrees_at_st_zero():
    """Where st = 0 both sides are 0: |0| = 0, so ct |0| = 0 for every ct with ct^2 = 1.

    This is the value at the corner.  That the whole identity is continuous there (F9 is C1) is
    the join J-C1; the program checks the arithmetic of the two zero sides.
    """
    ct = unknown("ct")
    with given(ct * ct == 1, example=[ct == 1]):
        return abs(exact(0)) == 0 and ct * abs(exact(0)) == 0


@theorem
def the_endpoint_sine_is_zero_at_whole_turns():
    """sin(2 pi k) = 0 for the whole turns k = 0, 1, 2, 3, read from `turn(k).im`.

    `turn(k)` is the exact point (cos 2 pi k, sin 2 pi k); its imaginary part is exactly 0.  The
    general symbolic k is the join J-TURN.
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
    """No integral name exists, and an `integral` atom kind is refused.

    The documented atom kinds are `unknown`, `root` and `inverse`; reading an `integral` atom
    fails with "nothing is known of atoms of the kind integral".  So `int_W ...` cannot be built:
    the missing certificate is an integral term former plus an FTC2 rule that would turn a
    pointwise identity dF/dt = f into int f = F(b) - F(a).
    """
    surface = set(chemlean.__all__)
    absent = all(name not in surface for name in ("integral", "integrate", "antiderivative"))
    refused = "nothing is known of atoms of the kind integral" in _message(
        lambda: _read_atoms([{"integral": []}])
    )
    return absent and refused


@theorem
def a_wave_of_an_unknown_angle_is_refused():
    """sin and cos of a symbolic angle are refused before a term is built.

    The integrand `cos t |sin t|` and the value `(1/2) sin(theta0)|sin(theta0)|` both need the
    wave of a variable, which the language does not have; `turn` is exact only at rational
    shares of a whole turn, not at a symbolic angle.  This is the second half of the block.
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
