"""K3/K7 I02 + I12: the |sin| period integral, its subinterval bound, and the substitution.

This is one obligation with three parts, taken from K7-MICRO-LEDGER.md rows K7-I02 and K7-I12
and from section 8 of h4-k7-clock-direct-sundman-oscillator.md.  The old gap is the named sorry
`sorry_integral_of_abs_sin_over_a_period` at h4-k7-clock-lifted-hit.chem.py line 254 plus the
hand substitution of that section 8:

  (1) int_0^{2 pi} |sin t| dt = 4;
  (2) for 0 <= tau <= 2 pi, int_0^tau |sin t| dt <= 4;
  (3) for 0 <= tau <= 2 pi, int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du.

What this program checks, exactly and for every value of its unknowns, with no float:

  * the sign pieces of the antiderivative, with |x| native to the language:
        where sin t >= 0,  d/dt(-cos t) = sin t = |sin t|;
        where sin t <= 0,  d/dt( cos t) = -sin t = |sin t|;
    `change` is chemlean's exact chain rule, so each is a rational identity; the rates
    cos' = -sin and sin' = cos are declared, not derived;
  * the endpoint arithmetic of the FTC2 split at t = pi: with cos 0 = cos 2 pi = 1 and
    cos pi = -1, (cos 0 - cos pi) + (cos 2 pi - cos pi) = 4;
  * the order step of part (2): a nonnegative accumulator with J(tau) <= J(2 pi) and
    J(2 pi) = 4 has J(tau) <= 4;
  * the algebraic skeleton of the substitution: z |-> tau - z is an involution, swaps the
    endpoints, keeps [0, tau], has slope -1, and the two sign flips of the oriented form
    cancel.  This is the whole algebra of part (3).

What this program does NOT check, and cannot check, is any of (1), (2), (3) themselves.
chemlean has no term former for a definite integral: an atom is `name`, `root` or `inverse`
only (certificates.py `_read_atoms`), and no certificate step or motion rule introduces
`int_a^b f`.  There is no exact sine of a variable either: `sin(u)` for an unknown `u` is
refused.  So no formula of the language states the three claims, and the two still-missing
steps are carried as named sorries with the task's exact statements; the K7-MICRO-LEDGER
row writes the same bound with the slightly wider `tau <= 2 pi`, which also covers negative
tau (there the integral is non-positive).  The complete hand proofs are in
h5-mech-k3-k7-i02-i12.md, sections 2 to 4.  Nothing is weakened and no axiom is added.

Joins by reading, which no program here checks:

  * J-FTC2   the second fundamental theorem: d/dt F = f on [a, b] gives int_a^b f = F(b) - F(a);
  * J-ADD    additivity of the definite integral at an interior point;
  * J-MONO   a nonnegative integrand has a nonnegative integral, hence monotonicity in the
             upper limit;
  * J-COV    the change-of-variables theorem for a definite integral;
  * J-CIRC   the exact circular values cos 0 = cos 2 pi = 1 and cos pi = -1 (cos 0 = 1 is
             exact in chemlean and is checked below; cos pi and cos 2 pi are inexact error
             balls, so their values enter only as givens);
  * J-TRIG   sin and cos continuity, and the exact derivatives (sin)' = cos, (cos)' = -sin;
  * J-C1     phi(z) = tau - z is C1 on [0, tau] with phi'(z) = -1.
These are classical one-variable real-analysis facts.  They are joins, not reads from any
source; the source proof is read for the statement and the route only.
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


# ------------------------------------------------- part (1): the sign pieces of the antiderivative


@theorem
def derivative_of_minus_cos_is_abs_sin_where_sin_is_nonnegative():
    """Where st >= 0: d/dt(-ct) = st = |st|, the |sin| = sin piece on [0, pi]."""
    ct, st = unknown("ct"), unknown("st")
    with given(st >= 0):
        return show(change(-ct, [(ct, -st), (st, ct)]) == abs(st))


@theorem
def derivative_of_cos_is_abs_sin_where_sin_is_nonpositive():
    """Where st <= 0: d/dt(ct) = -st = |st|, the |sin| = -sin piece on [pi, 2 pi]."""
    ct, st = unknown("ct"), unknown("st")
    with given(st <= 0):
        return show(change(ct, [(ct, -st), (st, ct)]) == abs(st))


@theorem
def abs_sign_cases_agree_at_zero():
    """abs(st) is st where st >= 0 and -st where st <= 0; the two pieces meet at 0."""
    st = unknown("st")
    if st >= 0:
        return show(abs(st) == st)
    else:
        return show(abs(st) == -st)


@theorem
def cos_zero_is_one():
    """cos 0 = 1 exactly: the one circular endpoint chemlean can settle."""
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


# --------------------------------------- part (2): the order step over a subinterval


@theorem
def a_nonnegative_accumulator_is_bounded_by_its_full_period_value():
    """0 <= tau <= tp, J(tau) <= J(tp), J(tp) = 4 give J(tau) <= 4.

    The order step of part (2), with tp standing for 2 pi and J for the running integral of
    a nonnegative integrand (so J is non-decreasing).
    """
    tau, tp, jt, jp = (unknown(n) for n in ("tau", "tp", "jt", "jp"))
    with given(tau >= 0, tau <= tp, jt <= jp, jp == 4):
        return show(jt <= 4)


# ----------------------------------------- part (3): the algebra of the reflection u = tau - z


@theorem
def the_reflection_is_an_involution():
    """z |-> tau - z applied twice is z, so it is a bijection of the line onto itself.

    In particular it carries [0, tau] onto itself.
    """
    tau, z = unknown("tau"), unknown("z")
    with given(example=[tau == 3, z == 1]):
        return show(tau - (tau - z) == z)


@theorem
def the_reflection_swaps_the_endpoints():
    """The substitution sends the bounds 0, tau to tau, 0."""
    tau = unknown("tau")
    with given(example=[tau == 3]):
        return show(tau - 0 == tau) and show(tau - tau == 0)


@theorem
def the_reflection_keeps_the_interval():
    """0 <= z <= tau gives 0 <= tau - z <= tau: the image of [0, tau] is [0, tau]."""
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

    The image of [lo, hi] under R is [tau - hi, tau - lo], of oriented length
    (tau - hi) - (tau - lo) = lo - hi.  Times R' = -1 that is hi - lo, the oriented length
    of the source.  So the minus from dz = -du and the minus from swapping the bounds are
    the same minus and neither survives.
    """
    tau, hi, lo, slope = unknown("tau"), unknown("hi"), unknown("lo"), unknown("slope")
    with given(slope == -1, example=[tau == 3, hi == 3, lo == 0, slope == -1]):
        return show(((tau - hi) - (tau - lo)) * slope == hi - lo)


# ---------------------------------- the expressiveness boundaries, machine-witnessed


@theorem
def the_language_has_no_integral_term_former():
    """No chemlean name is an integral, and an `integral` atom is refused (K7-A05).

    The documented atom kinds are `unknown`, `root` and `inverse`; reading an `integral`
    atom fails with "nothing is known of atoms of the kind integral".  So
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

    The twelve steps and the five motion rules are the closed lists the checker dispatches
    on.  Neither list, nor the vocabulary, has a substitution or a change of variables, so
    an integral term former alone would not give part (3): substitution is a second missing
    certificate, distinct from FTC2 (K7-A06).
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

    The integrands |sin(tau - z)| and |sin u| both need the sine of a variable.  `turn` is
    exact only at a rational share of a whole turn, not at a symbolic angle, and `pi` carries
    an error, so neither integrand has a formula in the exact language.
    """
    u = unknown("u")
    return all(
        "not an exact number or quantity" in _message(lambda f=f: f(u)) for f in (sin, cos)
    ) and ("not an exact number or quantity" in _message(lambda: abs(sin(u))))


@theorem
def cos_pi_and_cos_two_pi_have_no_exact_value():
    """cos(pi) == -1 and cos(2 pi) == 1 are refused: their error bounds overlap 1 exactly.

    So the endpoint values needed by part (1) are inexact numbers, not theorems, and the
    endpoint arithmetic theorem takes them as givens.  `agrees` would only say the bounds are
    consistent, which is not a proof for every case.
    """
    return "their bounds overlap" in _message(
        lambda: cos(pi) == -1
    ) and "their bounds overlap" in _message(lambda: cos(2 * pi) == 1)


# ------------------------------------------------ the two still-missing steps, named


@theorem
def sorry_integral_of_abs_sin_over_a_period():
    """int_0^{2 pi} |sin t| dt = 4, and int_0^tau |sin t| dt <= 4 for 0 <= tau <= 2 pi.

    Parts (1) and (2) of K7-I02.  Not expressible in chemlean: no definite-integral term
    former, no FTC2, additive-interval or monotonicity certificate, and no exact cos(pi).
    Named sorry, carrying the period-integral statements of the task and the K7-MICRO-LEDGER
    row.  The old sorry at h4-k7-clock-lifted-hit.chem.py line 254 states the same period
    integral and, in addition, the bound over any interval of length at most 2 pi; that extra
    clause is a separate statement, not one of the three obligations here.
    """
    return sorry(
        "int_0^{2 pi} |sin t| dt = 4, and int_0^tau |sin t| dt <= 4 for 0 <= tau <= 2 pi: "
        "no definite-integral term former or FTC2 certificate in chemlean (K7-I02)"
    )


@theorem
def sorry_substitution_u_eq_tau_minus_z():
    """For 0 <= tau <= 2 pi, int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du.

    Part (3), K7-I12.  Proved by hand in h5-mech-k3-k7-i02-i12.md, section 4, from the
    change-of-variables theorem for a definite integral.  Named sorry because chemlean can
    state neither an integral nor a sine of a variable, so the theorem has no formula here.
    """
    return sorry(
        "substitution u = tau - z: int_0^tau |sin(tau - z)| dz = int_0^tau |sin u| du, "
        "needing an integral term former with a change-of-variables rule and an exact sine "
        "of a variable (K7-I12)"
    )
