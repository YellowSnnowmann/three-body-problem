"""h5-mech-k3-k7-i06: K7-I06,  int_0^{2 pi} (1 - e cos t) dt = 2 pi.

The obligation is the named sorry `sorry_integral_of_u_over_a_turn` at
h4-k7-clock-lifted-hit.chem.py line 236, row K7-I06 of K7-MICRO-LEDGER.md.  Its
elementary proof is

  F(t) = t - e sin t,   F'(t) = 1 - e cos t,
  int_a^b F' = F(b) - F(a)                      (FTC part 2),
  sin(0) = sin(2 pi) = 0,
  so F(2 pi) - F(0) = 2 pi - 0 = 2 pi.

This program separates that proof at the tool boundary and checks exactly what
chemlean can express:

  * `derivative_of_t_minus_e_sin`: d/dt (t - e st) = 1 - e ct, an exact chain
    rule identity under the declared rates dt = 1, de = 0, dst = ct, dct = -st.
  * `boundary_terms_vanish_at_zero_sines`: if st(a) = st(b) = 0 then
    F(b) - F(a) = b - a, the integral-free boundary arithmetic of FTC part 2.
  * `full_and_zero_turn_amplitudes_have_zero_imaginary_part`: the exact turn
    amplitudes at share 0 and share 1 have zero imaginary part, exactly.

Then the boundary theorems witness, at the level of the running prover, that
the integral equality itself cannot be written or proved here: the certificate
atom kinds are exactly unknown/root/inverse (an `integral` atom is refused),
the certificate steps contain no integral rule, no exported name is an integral
or an antiderivative, a wave of the integration variable is refused, and
`sin(2 pi)` is an inexact band, not an exact zero.  These are Python-level
facts about the tool, the same kind of check as h4-k7-clock-no-integral-rule.

Nothing here is weakened to a float or a numeric check: every check is an exact
identity or an exact comparison of names and kinds.

Joins by reading, which no program here checks:
  * K7-A15: st' = ct, ct' = -st, and the reading of st, ct as sin t, cos t.
    The rates are DECLARED here; `change` consumes them, it does not derive them.
  * K7-A06: int_a^b F' = F(b) - F(a) for C1 F (FTC part 2).  No term former for
    the integral exists, so its application is by hand, recorded in the .md.
  * The turn amplitudes turn(0), turn(1) are the exact complex points at share
    0 and share 1 of a whole turn; identifying their imaginary parts with the
    real numbers sin(0), sin(2 pi) is the read join to the real sine.
"""

import inspect
import re

import chemlean
from chemlean import *
from chemlean.certificates import _STEPS, _read_atoms

x = unknown("x")

INTEGRAL_NAMES = (
    "int",
    "integral",
    "integrate",
    "antiderivative",
    "primitive",
    "quadrature",
)
DOCUMENTED_STEPS = {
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


def _message(call):
    """The message of the error a call raises, or an empty string if it raises none."""
    try:
        call()
    except Exception as error:
        return str(error)
    return ""


def _ball(*values):
    """Whether any of these values carries an error bound (so it is inexact)."""
    return any(getattr(value, "ball", None) is not None for value in values)


# ---- the two exact pieces of the proof that chemlean can carry ----


@theorem
def derivative_of_t_minus_e_sin():
    """Under the declared rates dt = 1, de = 0, dst = ct, dct = -st and st^2 + ct^2 = 1:
    d/dt (t - e st) = 1 - e ct.

    `change` is the prover's exact chain rule over the unknowns.  Declaring
    dst = ct is the read statement that st is sin t (K7-A15); the program does
    not derive that rate, it consumes it.  The identity itself is rational:
    the partial in t times 1, plus the partial in st times ct, with de = 0.
    """
    e, t, st, ct = (unknown(name) for name in ("e", "t", "st", "ct"))
    with given(ct * ct + st * st == 1):
        rates = [(t, 1), (e, 0), (st, ct), (ct, -st)]
        return show(change(t - e * st, rates) == 1 - e * ct)


@theorem
def boundary_terms_vanish_at_zero_sines():
    """F(t) = t - e st.  If st(a) = st(b) = 0 then F(b) - F(a) = b - a.

    The integral-free boundary arithmetic of FTC part 2.  At a = 0 and
    b = 2 pi, both endpoint sines are zero (K7-A15), so F(2 pi) - F(0) = 2 pi
    once the integral exists (K7-A06).  What is checked here is the exact
    subtraction (b - e st(b)) - (a - e st(a)) = b - a under the two zeros; the
    integral symbol is not part of the language.
    """
    e, ta, tb, sta, stb = (unknown(name) for name in ("e", "ta", "tb", "sta", "stb"))
    with given(sta == 0, stb == 0):
        return show((tb - e * stb) - (ta - e * sta) == tb - ta)


@theorem
def full_and_zero_turn_amplitudes_have_zero_imaginary_part():
    """turn(0).im == 0 and turn(1).im == 0, exactly, with no error bound.

    The exact circular values at rational shares: a whole turn and no turn.
    These are exact complex points, not the inexact real `sin`.  The join that
    reads their imaginary parts as sin 0 and sin 2 pi is stated in the .md; it
    is what supplies the two zero endpoint values, exactly, without a float.
    """
    return (
        turn(exact(0)).im == 0
        and turn(exact(1)).im == 0
        and getattr(turn(exact(1)), "ball", None) is None
    )


# ---- why the integral equality itself cannot be stated or proved here ----


@theorem
def the_vocabulary_has_no_integral_former():
    """No attribute of chemlean, exported or internal, is an integral or antiderivative.

    `dir(chemlean)` covers the whole module surface, not only `__all__`, so an
    internal helper named `integral` or `antiderivative` would be caught too.
    """
    surface = set(chemlean.__all__) | set(dir(chemlean))
    return all(name not in surface for name in INTEGRAL_NAMES)


@theorem
def the_certificate_atoms_are_exactly_unknown_root_and_inverse():
    """`_read_atoms` accepts exactly unknown, root, inverse, and refuses `integral`.

    Two checks, so that "exactly" does not rest on a sample list.  By reading
    the source of `_read_atoms`, the only `kind in (...)` dispatch accepts
    exactly `root` and `inverse` (one such branch), and the only other accepted
    form is a `name` atom; no third branch exists, so a newly accepted atom kind
    cannot slip past this theorem.  By running it, four atoms parse to the
    expected kinds, and an `integral` atom is refused with "nothing is known of
    atoms of the kind integral", so no certificate can even name a definite
    integral.
    """
    source = inspect.getsource(_read_atoms)
    dispatches = re.findall(r"kind in \(([^)]*)\)", source)
    accepted = (
        {kind.strip().strip('"') for kind in dispatches[0].split(",")}
        if len(dispatches) == 1
        else None
    )
    read = _read_atoms(
        [
            {"name": "a"},
            {"name": "b", "above": "0"},
            {"root": [["1", []]]},
            {"inverse": [["1", []]]},
        ]
    )
    kinds = [atom.kind for atom in read]
    elsewhere = _message(lambda: _read_atoms([{"integral": []}]))
    return (
        len(dispatches) == 1
        and accepted == {"root", "inverse"}
        and '"name" in one' in source
        and kinds == ["unknown", "unknown", "root", "inverse"]
        and "nothing is known of atoms of the kind integral" in elsewhere
    )


@theorem
def the_certificate_steps_are_exactly_the_documented_ones_with_no_integral():
    """`_STEPS` is the twelve documented steps, and none of them is an integral rule.

    There is no step that adds a definite integral, an antiderivative, a
    net change over an interval, or a value for one.  So even with an atom kind,
    no proof step could establish the equality.
    """
    return (
        set(_STEPS) == DOCUMENTED_STEPS
        and "integral" not in _STEPS
        and "integrate" not in _STEPS
        and not any(name in _STEPS for name in INTEGRAL_NAMES)
    )


@theorem
def a_wave_of_the_integration_variable_is_refused():
    """`sin` and `cos` of an unknown are refused before a term is built.

    The integrand `1 - e cos t` has a wave of the variable `t`; the language
    refuses `cos t`, so the integrand cannot be formed, let alone integrated.
    """
    return all("not an exact number or quantity" in _message(lambda f=f: f(x)) for f in (sin, cos))


@theorem
def pi_and_the_sine_at_the_full_turn_are_inexact():
    """`pi` carries an error and `sin(2 pi) == 0` is an error, not a zero.

    `pi` has a ball, so `2 pi` is not an exact certificate number.  `sin(2 pi)`
    is a band around zero whose bounds overlap 0, so the comparison settles
    neither way.  The exact zero used in the proof is the turn amplitude of
    `full_and_zero_turn_amplitudes_have_zero_imaginary_part`, not this wave.
    """
    sine = sin(2 * chemlean.pi)
    return _ball(chemlean.pi, 2 * chemlean.pi, sine) and "bounds overlap" in _message(
        lambda: sine == 0
    )


@theorem
def the_obligation_is_refused_at_three_independent_boundaries():
    """The integral equality fails for three independent reasons, none implying another.

    (1) no integral atom/step/name, so the term `int_0^{2 pi}` cannot be built;
    (2) no wave of a variable, so the integrand `1 - e cos t` cannot be built;
    (3) no exact `2 pi`, so the right-hand number cannot be built.  Adding any
    one of these does not remove the other two.
    """
    no_integral = (
        "nothing is known of atoms of the kind integral"
        in _message(lambda: _read_atoms([{"integral": []}]))
        and not any(name in set(chemlean.__all__) | set(dir(chemlean)) for name in INTEGRAL_NAMES)
        and "integral" not in _STEPS
    )
    no_wave = all(
        "not an exact number or quantity" in _message(lambda f=f: f(x)) for f in (sin, cos)
    )
    no_two_pi = _ball(chemlean.pi) and "bounds overlap" in _message(
        lambda: sin(2 * chemlean.pi) == 0
    )
    return no_integral and no_wave and no_two_pi


# Prints:
#
#     h5-mech-k3-k7-i06: derivative half and FTC2 boundary arithmetic checked; integral stays open
#
@main
def main():
    print(
        "h5-mech-k3-k7-i06: derivative half and FTC2 boundary arithmetic checked; "
        "integral stays open"
    )
