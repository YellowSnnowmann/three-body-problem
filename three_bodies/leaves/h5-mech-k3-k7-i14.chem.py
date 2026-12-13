"""K3 / K7-I14: integration by parts for M1, as far as chemlean can state it.

Obligation (K7-MICRO-LEDGER row K7-I14; source sorry at
h4-k7-clock-lifted-hit.chem.py line 287, `sorry_integration_by_parts_for_M1`):

    W = [theta0, 2 pi k],  e = e(theta)  with  e(theta0) = e0  and  sin(2 pi k) = 0.
    Then   M1 = int_W (e - e0) cos t dt = -int_W (de/dt) sin t dt.

The hand proof is the elementary one.  Put F(t) = (e(t) - e0) sin t.  The product
rule and (sin t)' = cos t give

    F'(t) = (e(t) - e0) cos t + (de/dt)(t) sin t,

and FTC part 2 gives int_W F' = F(2 pi k) - F(theta0).  The boundary term is zero
at both ends: at theta0 because e(theta0) = e0, at 2 pi k because sin(2 pi k) = 0.
Linearity splits int_W F' into the two integrals, whose sum is therefore zero, so
M1 is minus the second integral.  That is a complete proof for an arbitrary C^1 e,
with no case dropped and no bound needed.

What the program checks, exactly and unconditionally:
  * `product_rule_for_the_boundary_primitive`: the chain-rule identity
        d/dt ((e - e0) st) = (e - e0) ct + edot st
    under the declared rates de/dt = edot, dst/dt = ct, dct/dt = -st, with e0
    fixed.  `change` is the exact rate operator; this is a rational identity.
  * `boundary_term_vanishes_at_theta0`: e_a = e0 gives (e_a - e0) st_a = 0.
  * `boundary_term_vanishes_at_two_pi_k`: st_b = 0 gives (e_b - e0) st_b = 0.
  * `boundary_terms_cancel`: the two endpoint facts give F(b) - F(a) = 0.
  * `the_two_integral_values_sum_to_zero_gives_the_minus_sign`: A + B = 0 gives
    A = -B, the last scalar step of the conclusion.
  * `endpoint_sine_vanishes_at_whole_turns`: sin(2 pi k) = 0 at k = 0, 1, 2, 3,
    read exactly from `turn(k).im` (no bound).

What the program does NOT check, and cannot: the definite integrals themselves.
The language has no integral term former.  `integral`, `integrate`,
`antiderivative`, and `primitive` are not public names
(`the_language_has_no_integral_term_former`), and `sin`/`cos` of a symbolic angle
are refused (`waves_of_a_symbolic_angle_are_refused`), so the integrands and the
endpoint `sin(2 pi k)` for a symbolic k cannot be built as terms.  The library
program `calculus` computes an area of a concrete callable with a numeric bound;
it is not a symbolic identity for an arbitrary C^1 e.  The step from the checked
pointwise derivative to the integral equality is FTC part 2 plus linearity of the
definite integral, and neither certificate exists in chemlean.  The complete hand
proof, conditional on those certificates, is section 2 of the .md beside this
file.  The obligation is left open at the machine level as the named sorry below:
no claim is weakened, no rule is added, and nothing is hidden.

Joins by reading (also listed in the .md; no program checks them):
  * K7-A09, the product rule read as `change`: the rate operator agrees with the
    derivative of the formula (e - e0) sin t once the rates of e and sin t are
    declared as the C^1 hypothesis supplies them.
  * K7-A06, FTC part 2: int_a^b F' = F(b) - F(a) for a C^1 F.
  * Linearity of the definite integral: int(f + g) = int f + int g.
  * K7-A15, the trig circle: (sin t)' = cos t, (cos t)' = -sin t, and
    sin(2 pi k) = 0 for a whole number k (checked here at k = 0, 1, 2, 3 only).
  * The reading `st = sin t`, `ct = cos t`, and `e0` as the constant e(theta0).
"""

import chemlean
from chemlean import *


def _refusal(call):
    """The message of the error a call raises, or an empty string if it raises none."""
    try:
        call()
    except Exception as error:
        return str(error)
    return ""


# ------------------------------------------------- the pointwise product rule


@theorem
def product_rule_for_the_boundary_primitive():
    """F = (e - e0) st has rate (e - e0) ct + edot st, with de/dt = edot, dst/dt = ct.

    This is the derivative obligation for F(t) = (e(t) - e0) sin t, written as the
    exact chain rule over the unknowns.  e0 has no rate.  No property of e beyond
    its rate edot is used: e is an arbitrary C^1 function of t.
    """
    e, e0, st, ct, edot = (unknown(name) for name in ("e", "e0", "st", "ct", "edot"))
    return show(
        change((e - e0) * st, [(e, edot), (st, ct), (ct, -st)]) == (e - e0) * ct + edot * st
    )


# ------------------------------------------------- the boundary term at each end


@theorem
def boundary_term_vanishes_at_theta0():
    """At the lower end e(theta0) = e0, so F(theta0) = (e_a - e0) st_a = 0."""
    e_a, e0, st_a = (unknown(name) for name in ("e_a", "e0", "st_a"))
    with given(e_a == e0):
        return show((e_a - e0) * st_a == 0)


@theorem
def boundary_term_vanishes_at_two_pi_k():
    """At the upper end sin(2 pi k) = 0, so F(2 pi k) = (e_b - e0) * 0 = 0."""
    e_b, e0, st_b = (unknown(name) for name in ("e_b", "e0", "st_b"))
    with given(st_b == 0):
        return show((e_b - e0) * st_b == 0)


@theorem
def boundary_terms_cancel():
    """F(b) - F(a) = (e_b - e0) st_b - (e_a - e0) st_a = 0 from e_a = e0 and st_b = 0.

    This is the boundary arithmetic of FTC part 2 at the two endpoints.  Both
    endpoints are zero, so the oriented difference is zero for either order of the
    ends; here b = 2 pi k > theta0 = a.
    """
    e_a, e_b, e0, st_a, st_b = (unknown(name) for name in ("e_a", "e_b", "e0", "st_a", "st_b"))
    with given(e_a == e0, st_b == 0):
        return show((e_b - e0) * st_b - (e_a - e0) * st_a == 0)


# ------------------------------------------------- the last scalar rearrangement


@theorem
def the_two_integral_values_sum_to_zero_gives_the_minus_sign():
    """A + B = 0 gives A = -B.

    Only the final scalar rearrangement is checked.  A and B stand for the two
    definite integrals int_W (e - e0) cos t dt and int_W (de/dt) sin t dt; their sum
    is zero by FTC part 2 and linearity, which are hand joins, and neither integral
    can be formed in the language.
    """
    a, b = unknown("a"), unknown("b")
    with given(a + b == 0):
        return show(a == -b)


# ------------------------------------------------- exact endpoint values at turns


@theorem
def endpoint_sine_vanishes_at_whole_turns():
    """sin(2 pi k) = 0 at whole turns k = 0, 1, 2, 3, exactly, from turn(k).im.

    `turn(k)` is the exact point (cos 2 pi k, sin 2 pi k) with no error bound, so
    its imaginary part is exactly 0.  The symbolic k is the join K7-A15.
    """
    return (
        turn(exact(0)).im == 0
        and turn(exact(1)).im == 0
        and turn(exact(2)).im == 0
        and turn(exact(3)).im == 0
    )


# ------------------------------------------------- why the integrals are not terms


@theorem
def the_language_has_no_integral_term_former():
    """None of `integral`, `integrate`, `antiderivative`, `primitive` is a public name.

    Programs use `from chemlean import *`, so absence from `chemlean.__all__` is
    the operative fact: int_W (e - e0) cos t dt cannot be written as a term, and no
    theorem can equate it to anything.
    """
    names = ("integral", "integrate", "antiderivative", "primitive")
    return all(name not in chemlean.__all__ for name in names)


@theorem
def waves_of_a_symbolic_angle_are_refused():
    """sin and cos take an exact number or quantity, not an unknown angle.

    The integrands need sin(t) and cos(t) at the integration variable and the
    endpoint needs sin(2 pi k) for symbolic k.  Both are refused here; `turn` is
    exact only at rational shares of a whole turn.
    """
    t = unknown("t")
    return all("not an exact number or quantity" in _refusal(lambda f=f: f(t)) for f in (sin, cos))


# ------------------------------------------------- the one still-missing step


@theorem
def sorry_integration_by_parts_for_M1():
    """int_W (e - e0) cos t dt = -int_W (de/dt) sin t dt, W = [theta0, 2 pi k].

    Proved by hand in h5-mech-k3-k7-i14.md section 2: F = (e - e0) sin t is C^1,
    F' = (e - e0) cos t + (de/dt) sin t (the first theorem above), FTC part 2 gives
    int_W F' = F(2 pi k) - F(theta0) = 0 (the boundary theorems above), and
    linearity splits int_W F' into the two integrals; the last theorem then gives
    the minus sign.  Named sorry only because the language cannot form an integral:
    see `the_language_has_no_integral_term_former`.
    """
    return sorry("int_W (e-e0) cos t dt = -int_W (de/dt) sin t dt (by parts, boundary 0)")
