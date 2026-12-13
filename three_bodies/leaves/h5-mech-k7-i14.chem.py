"""K7-I14: integration by parts for M1, exactly as far as chemlean can state it.

Obligation (K7-I14 in three_bodies/leaves/K7-MICRO-LEDGER.md; source
`h4-k7-clock-lifted-hit.chem.py` line 287, the named sorry
`sorry_integration_by_parts_for_M1`):

    for e in C^1 and W = [theta0, 2 pi k], with e(theta0) = e0 and sin(2 pi k) = 0,
        int_W (e - e0) cos t dt = -int_W (de/dt) sin t dt.

The proof is the product rule for F(t) = (e(t) - e0) sin t, then FTC part 2:

    F'(t) = (e(t) - e0) cos t + (de/dt) sin t,
    int_W F' = F(2 pi k) - F(theta0)
             = (e(2 pi k) - e0) * 0 - (e0 - e0) * sin(theta0) = 0,
    so int_W (e - e0) cos t dt = -int_W (de/dt) sin t dt.

What this program checks, exactly and unconditionally:
  * `product_rule_for_the_boundary_primitive`: the chain-rule identity
        d/dt ((e - e0) st) = (e - e0) ct + edot st
    under the DECLARED rates dt = 1, de = edot, dst = ct, dct = -st, where
    e0 has no rate.  This is `change`/`show`, a rational identity, not a measurement.
  * `boundary_term_is_zero_at_theta0`: e(theta0) = e0 gives (e_a - e0) st_a = 0.
  * `boundary_term_is_zero_at_two_pi_k`: sin(2 pi k) = 0 gives (e_b - e0) st_b = 0.
  * `whole_boundary_term_vanishes`: with both, F(b) - F(a) = 0.
  * `rearrangement_gives_the_minus_sign`: A + B = 0 gives A = -B, the last algebraic
    step that turns the vanishing boundary into the minus sign of the obligation.
  * `the_endpoint_sine_is_zero_at_whole_turns`: sin(2 pi k) = 0 at the exact turns
    k = 0, 1, 2, 3, read from `turn(k).im`.

What this program does NOT check, and cannot: the two definite integrals themselves.
The language has no integral term former, so `int_W (e - e0) cos t dt` cannot be
written; `integral`, `integrate`, `antiderivative` are not names, and an `integral`
atom is refused (witnessed below).  The step from the pointwise derivative identity
to the integral equality is K7-A06 (FTC part 2) together with linearity of the
integral, and the endpoint value sin(2 pi k) = 0 is K7-A15 (trig circle); neither
certificate exists in chemlean.  The complete hand proof, conditional on those two
certificates, is in h5-mech-k7-i14.md.  The obligation stays open at the machine
level and is recorded as the named sorry below: no claim is weakened and no rule is
added.

Joins by reading (also stated in the .md beside this file):
  * K7-A09: the product rule (f g)' = f' g + f g', checked as the `change` identity
    above for the particular product (e - e0) sin t.  A general function e is not a
    chemlean object; its rate edot = de/dt is DECLARED, which is exactly the
    hypothesis "e in C^1 with derivative de/dt".  No other property of e is used.
  * K7-A06: int_a^b F' = F(b) - F(a) for C^1 F (FTC part 2), plus linearity of the
    integral.  Applied by hand between the checked boundary arithmetic and the sorry;
    no term former exists.
  * K7-A15: (sin t)' = cos t, (cos t)' = -sin t, and sin(2 pi k) = 0 for a whole
    number of turns k.  The rates are declared; the symbolic endpoint is the join
    (checked here only at k = 0, 1, 2, 3).
  * K7-A07 (Leibniz) is NOT used by this obligation: integration by parts here is the
    product rule plus FTC2, not differentiation under an integral sign.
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


# ------------------------------------- the pointwise product rule (K7-A09)


@theorem
def product_rule_for_the_boundary_primitive():
    """F = (e - e0) st has rate edot st + (e - e0) ct under dt = 1, de = edot, dst = ct.

    `change` is the exact chain rule over the unknowns: d/dt ((e - e0) st) is the
    partial in e times edot plus the partial in st times ct, because e0 has no rate.
    This is the derivative of the boundary primitive F(t) = (e(t) - e0) sin t; it is
    a rational identity, with the rates declared exactly as the C^1 hypothesis gives
    them.
    """
    e, e0, st, ct, edot = (unknown(name) for name in ("e", "e0", "st", "ct", "edot"))
    return show(
        change((e - e0) * st, [(e, edot), (st, ct), (ct, -st)]) == edot * st + (e - e0) * ct
    )


# ------------------------------------- the boundary term vanishes (K7-A15 + e(theta0) = e0)


@theorem
def boundary_term_is_zero_at_theta0():
    """e(theta0) = e0, so (e_a - e0) st_a = 0 at the lower endpoint."""
    e_a, e0, st_a = (unknown(name) for name in ("e_a", "e0", "st_a"))
    with given(e_a == e0):
        return show((e_a - e0) * st_a == 0)


@theorem
def boundary_term_is_zero_at_two_pi_k():
    """sin(2 pi k) = 0, so (e_b - e0) st_b = 0 at the upper endpoint, for any e_b."""
    e_b, e0, st_b = (unknown(name) for name in ("e_b", "e0", "st_b"))
    with given(st_b == 0):
        return show((e_b - e0) * st_b == 0)


@theorem
def whole_boundary_term_vanishes():
    """F(b) - F(a) = (e_b - e0) st_b - (e_a - e0) st_a = 0 once e_a = e0 and st_b = 0."""
    e_a, e_b, e0, st_a, st_b = (unknown(name) for name in ("e_a", "e_b", "e0", "st_a", "st_b"))
    with given(e_a == e0, st_b == 0):
        return show((e_b - e0) * st_b - (e_a - e0) * st_a == 0)


# ------------------------------------- the final rearrangement, and the endpoint values


@theorem
def rearrangement_gives_the_minus_sign():
    """A + B = 0 gives A = -B: the step from int F' = 0 to int (e-e0) cos = -int edot sin.

    This is only the algebra of the last line; the two sums A, B are the two integrals,
    which chemlean cannot form.
    """
    a, b = unknown("a"), unknown("b")
    with given(a + b == 0):
        return show(a == -b)


@theorem
def the_endpoint_sine_is_zero_at_whole_turns():
    """sin(2 pi k) = 0 for the whole turns k = 0, 1, 2, 3, read from `turn(k).im`.

    `turn(k)` is the exact point (cos 2 pi k, sin 2 pi k); its imaginary part is exactly
    0 and carries no error bound.  The general symbolic k is the join (K7-A15).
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

    The documented atom kinds are `unknown`, `root` and `inverse`; reading an `integral`
    atom fails with "nothing is known of atoms of the kind integral".  So
    `int_W (e - e0) cos t dt` cannot be built: the missing certificate is an integral
    term former plus FTC2 and linearity.
    """
    surface = set(chemlean.__all__)
    absent = all(
        name not in surface for name in ("integral", "integrate", "antiderivative", "primitive")
    )
    refused = "nothing is known of atoms of the kind integral" in _message(
        lambda: _read_atoms([{"integral": []}])
    )
    return absent and refused


@theorem
def a_wave_of_an_unknown_angle_is_refused():
    """sin and cos of a symbolic angle are refused before a term is built.

    The integrands `(e - e0) cos t` and `(de/dt) sin t` need the waves of the variable
    t.  In this file they are carried as the unknowns st, ct with declared rates, but
    the equality of the integral itself also needs `sin` and `cos` as functions of the
    integration variable; `turn` is exact only at rational shares of a whole turn, not
    at a symbolic angle.  This is the K7-A15 boundary.
    """
    st = unknown("st")
    return all("not an exact number or quantity" in _message(lambda f=f: f(st)) for f in (sin, cos))


# ------------------------------------- the one still-missing step, named


@theorem
def sorry_integration_by_parts_for_M1():
    """int_W (e - e0) cos t dt = -int_W (de/dt) sin t dt, W = [theta0, 2 pi k].

    Proved by hand in h5-mech-k7-i14.md: F = (e - e0) sin t is C^1 with
    F' = (e - e0) cos t + (de/dt) sin t (the first theorem above), FTC2 (K7-A06) gives
    int_W F' = F(2 pi k) - F(theta0) = 0 (the boundary theorems above, using
    e(theta0) = e0 and sin(2 pi k) = 0, K7-A15), and linearity of the integral splits
    int_W F' into the two integrals, whose sum is zero; the last theorem then gives the
    minus sign.  Named sorry only because chemlean cannot state an integral.
    """
    return sorry("int_W (e-e0) cos t dt = -int_W (de/dt) sin t dt (by parts, boundary 0)")
