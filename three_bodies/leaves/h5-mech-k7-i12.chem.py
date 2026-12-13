"""K7 I12: the substitution u = tau - z in the |sin| integral, as far as chemlean can say it.

Obligation (K7-I12 in K7-MICRO-LEDGER.md, section 8 of
h4-k7-clock-direct-sundman-oscillator.md):

    for real tau with 0 <= tau <= 2 pi,
        int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du.

The substitution is u = tau - z, dz = -du, and the bounds 0, tau become tau, 0.

What this program checks exactly, with no float:

  * `the_reflection_is_an_involution`: z |-> tau - z applied twice is z.
  * `the_reflection_swaps_the_endpoints`: 0 |-> tau and tau |-> 0.
  * `the_reflection_keeps_the_interval`: 0 <= z <= tau gives 0 <= tau - z <= tau.
  * `the_reflection_has_slope_minus_one`: `change(tau - z, [(z, 1)]) == -1`.
  * `the_jacobian_has_magnitude_one`: |tau - z|' = -1 has |slope| = 1, the factor that becomes
    `|phi'|` in the substitution.
  * `the_two_sign_flips_of_the_substitution_cancel`: the oriented length of the image,
    (0 - tau), times the slope -1, equals the oriented length tau of the source (0, tau).  This
    is the algebra by which the reversed orientation and the Jacobian -1 cancel.

What this program cannot write, and machine-witnesses instead:

  * `the_language_has_no_integral_term_former`: no name of chemlean is an integral, and an
    `integral` atom is refused ("nothing is known of atoms of the kind integral").  So
    `int_0^tau ...` cannot be built.  This is K7-A05.
  * `there_is_no_substitution_step_or_rule`: the certificate steps and motion rules are exactly
    the documented twelve and five, and none is a change of variables.  So even given an integral
    term former, the substitution law is a second missing certificate, not K7-A06.
  * `a_wave_of_a_variable_is_refused`: `sin(u)`, `cos(u)` and `abs(sin(u))` for an unknown `u`
    are refused ("not an exact number or quantity").  The integrand `|sin(tau - z)|` has no
    formula.

The identity is therefore left as the named sorry below.  It is proved completely and exactly
in `h5-mech-k7-i12.md`, section 2, from the substitution theorem for a definite integral, and
that hand proof was independently reviewed for missing cases, unjustified hypotheses and gaps;
none was found.  The program's checked algebra is the whole exact skeleton that chemlean can
express, and the analytic step is the join J-COV.

Joins by reading (no program checks them; the .md carries each proof):
  J-COV   the change-of-variables theorem for a definite integral: for C1 phi with phi' never
          zero and f continuous, int_a^b f(phi(z)) |phi'(z)| dz = int f over the image (K7-A05
          term former plus a substitution rule; K7-A06 is FTC2 and is not this rule).
  J-TRIG  exact sin and abs(sin) of a real variable, and the continuity of |sin| on R, hence its
          integrability on [0, tau].  The language has neither an exact wave of a variable nor a
          continuity/integrability predicate.
  J-C1    phi(z) = tau - z is C1 on [0, tau] with phi'(z) = -1, and is its own inverse.

No claim is weakened and no rule is added.
"""

import chemlean
from chemlean import *
from chemlean.certificates import _MOTIONS, _STEPS, _read_atoms


def _message(call):
    """The message of the error a call raises, or an empty string if it raises none."""
    try:
        call()
    except Exception as error:
        return str(error)
    return ""


# ------------------------------------- the algebra of the reflection, checked exactly


@theorem
def the_reflection_is_an_involution():
    """The reflection R(z) = tau - z applied twice is z, for every tau and z.

    R(R(z)) = tau - (tau - z) = z, so R is a bijection of the line onto itself; in particular
    it carries [0, tau] onto itself.
    """
    tau, z = unknown("tau"), unknown("z")
    with given(example=[tau == 3, z == 1]):
        return show(tau - (tau - z) == z)


@theorem
def the_reflection_swaps_the_endpoints():
    """R(0) = tau and R(tau) = 0: the substitution sends the bounds 0, tau to tau, 0."""
    tau = unknown("tau")
    with given(example=[tau == 3]):
        return show(tau - 0 == tau) and show(tau - tau == 0)


@theorem
def the_reflection_keeps_the_interval():
    """If 0 <= z <= tau then 0 <= tau - z <= tau: the image of [0, tau] is [0, tau]."""
    tau, z = unknown("tau"), unknown("z")
    with given(tau >= 0, z >= 0, z <= tau, example=[tau == 3, z == 1]):
        return show(tau - z >= 0) and show(tau - z <= tau)


@theorem
def the_reflection_has_slope_minus_one():
    """R(z) = tau - z with tau fixed has R'(z) = -1, the dz = -du of the substitution."""
    tau, z = unknown("tau"), unknown("z")
    with given(example=[tau == 3, z == 1]):
        return show(change(tau - z, [(z, 1)]) == -1)


@theorem
def the_jacobian_has_magnitude_one():
    """The slope -1 has magnitude 1, so the factor |phi'| of the substitution is 1."""
    slope = unknown("slope")
    with given(slope == -1, example=[slope == -1]):
        return show(abs(slope) == 1) and show(slope * slope == 1)


@theorem
def the_two_sign_flips_of_the_substitution_cancel():
    """The reversed image and the Jacobian -1 cancel in the oriented interval length.

    The image of [lo, hi] under R is [tau - hi, tau - lo], whose oriented length is
    (tau - hi) - (tau - lo) = lo - hi.  Multiplying by R' = -1 gives hi - lo, the oriented
    length of the source.  So `int_0^tau f(R(z)) dz` and `int_0^tau f(u) du` have the same
    sign: the minus from dz = -du and the minus from swapping the bounds are the same minus.
    """
    tau, hi, lo, slope = unknown("tau"), unknown("hi"), unknown("lo"), unknown("slope")
    with given(slope == -1, example=[tau == 3, hi == 3, lo == 0, slope == -1]):
        return show(((tau - hi) - (tau - lo)) * slope == hi - lo)


# ------------------------------- the two boundaries, machine-witnessed (not weakened)


@theorem
def the_language_has_no_integral_term_former():
    """No chemlean name is an integral, and an `integral` atom is refused.

    This is K7-A05.  The documented atom kinds are `unknown`, `root` and `inverse`; reading an
    `integral` atom fails with "nothing is known of atoms of the kind integral".  So
    `int_0^tau |sin(tau - z)| dz` cannot be built, let alone checked.
    """
    surface = set(chemlean.__all__)
    absent = all(
        name not in surface for name in ("integral", "integrate", "antiderivative", "quadrature")
    )
    refused = "nothing is known of atoms of the kind integral" in _message(
        lambda: _read_atoms([{"integral": []}])
    )
    return absent and refused


@theorem
def there_is_no_substitution_step_or_rule():
    """The certificate steps and motion rules are exactly the documented ones, and none is a
    change of variables.

    The twelve steps of `certificates.md` and the five motion rules are the closed lists the
    checker dispatches on.  None of them carries a substitution or a change of variables, and
    the vocabulary has no such name.  So an integral term former alone would not give the
    substitution: the change-of-variables law is a second missing certificate, distinct from
    FTC2 (K7-A06).
    """
    documented_steps = {
        "given",
        "moving",
        "above",
        "exists",
        "sum",
        "absurd",
        "equal",
        "nonzero",
        "factors",
        "square",
        "use",
        "kept",
    }
    documented_motions = ("lasts", "happens", "settles", "joined", "reaches")
    surface = set(chemlean.__all__)
    return (
        set(_STEPS) == documented_steps
        and tuple(_MOTIONS) == documented_motions
        and all(
            name not in surface
            for name in ("substitution", "substitute", "change_of_variables", "jacobian")
        )
    )


@theorem
def a_wave_of_a_variable_is_refused():
    """`sin`, `cos` and `abs(sin)` of an unknown are refused before a term is built.

    The integrand `|sin(tau - z)|` and the right-hand `|sin u|` both need the sine of a
    variable.  `turn` is exact only at a rational share of a whole turn, not at a symbolic
    angle, and `pi` carries an error, so neither side has a formula in the exact language.
    """
    u = unknown("u")
    return all(
        "not an exact number or quantity" in _message(lambda f=f: f(u)) for f in (sin, cos)
    ) and ("not an exact number or quantity" in _message(lambda: abs(sin(u))))


# ------------------------------------- the one still-missing step, named


@theorem
def sorry_substitution_for_the_abs_sine_integral():
    """For 0 <= tau <= 2 pi, int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du.

    Proved by hand in h5-mech-k7-i12.md, section 2: with phi(z) = tau - z, a C1 bijection of
    [0, tau] with phi'(z) = -1 and |phi'| = 1, the substitution theorem for a definite integral
    gives int_0^tau |sin(phi(z))| |phi'(z)| dz = int_{phi(0)}^{phi(tau)} |sin u| du, i.e.
    int_0^tau |sin(tau - z)| dz = int_tau^0 |sin u| du = int_0^tau |sin u| du.  Named sorry
    only because chemlean cannot state an integral and has no exact wave of a variable.
    """
    return sorry(
        "substitution u = tau - z in a definite integral: "
        "int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du, needing an integral term former "
        "with a change-of-variables rule and an exact sine of a variable"
    )
