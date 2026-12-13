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
  * `by_parts_reduction_from_ftc2_and_linearity`: the whole analytic reduction as
    one rational implication.  Given int_W F' = F(b) - F(a) (FTC part 2), F(b) = 0
    and F(a) = 0 (the boundary values), and int_W F' = A + B (linearity, with A and
    B the two integrals), it concludes A = -B, which is the obligation.  The
    hypotheses are exactly the certificate facts section 5 names; the reduction
    itself is now checked, not joined.
  * `endpoint_sine_vanishes_at_whole_turns`: sin(2 pi k) = 0 at k = 0, 1, 2, 3,
    read exactly from `turn(k).im` (no bound).

What the program does NOT check, and cannot: the definite-integral certificates
themselves.  The language has no integral term former.  `integral`, `integrate`,
`antiderivative`, `quadrature`, `primitive`, and `area` are absent from
`chemlean.__all__` and from `dir(chemlean)`, and the certificate atom reader
refuses an `integral` atom kind (`the_language_has_no_integral_term_former`).
`sin`/`cos` of a symbolic angle are refused
(`waves_of_a_symbolic_angle_are_refused`), so the integrands and the endpoint
`sin(2 pi k)` for a symbolic k cannot be built as terms.  The library program
`calculus` computes an area of a concrete callable with a numeric bound; it is not
a symbolic identity for an arbitrary C^1 e.  FTC part 2 and linearity of the
definite integral therefore cannot be stated, and the obligation is left open at
the machine level as the named sorry below, which stands for exactly that
certificate layer.  No claim is weakened, no rule is added, and nothing is hidden.

Joins by reading (also listed in the .md; no program checks them):
  * K7-A09, the product rule read as `change`: the rate operator agrees with the
    derivative of the formula (e - e0) sin t once the rates of e and sin t are
    declared as the C^1 hypothesis supplies them.
  * The reading of the reduction's hypotheses: int_W F' = F(b) - F(a) is FTC part 2
    (K7-A06); int_W F' = A + B is linearity with A = int_W (e - e0) cos t and
    B = int_W (de/dt) sin t.  The reduction theorem checks that these imply the
    identity; it cannot certify that the two integrals exist as terms.
  * K7-A15, the trig circle: (sin t)' = cos t, (cos t)' = -sin t, and
    sin(2 pi k) = 0 for a whole number k (checked here at k = 0, 1, 2, 3 only).
  * The reading `st = sin t`, `ct = cos t`, and `e0` as the constant e(theta0).
"""

import chemlean
from chemlean import *
from chemlean.certificates import _read_atoms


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


# ------------------------------------------------- the checked analytic reduction


@theorem
def by_parts_reduction_from_ftc2_and_linearity():
    """FTC2 plus the vanishing boundary plus linearity give A = -B.

    A = int_W (e - e0) cos t dt and B = int_W (de/dt) sin t dt are the two integrals;
    Fp = int_W F' is the integral of the primitive's derivative, and Fa, Fb are its
    values F(theta0), F(2 pi k).  The four hypotheses are exactly the certificate
    facts: Fp = Fb - Fa is FTC part 2, Fa = 0 and Fb = 0 are the boundary values, and
    Fp = A + B is linearity (with F' = (e - e0) cos t + (de/dt) sin t).  The
    conclusion A = -B is the obligation.  This is a rational implication, checked
    exactly; only the existence of the integrals is outside the language.
    """
    a, b, fp, fa, fb = (unknown(name) for name in ("a", "b", "fp", "fa", "fb"))
    with given(fp == fb - fa, fa == 0, fb == 0, fp == a + b):
        return show(a == -b)


# ------------------------------------------------- exact endpoint values at turns


@theorem
def endpoint_sine_vanishes_at_whole_turns():
    """sin(2 pi k) = 0 at whole turns k = 0, 1, 2, 3, exactly, from turn(k).im.

    `turn(k)` is the exact point (cos 2 pi k, sin 2 pi k) with no error bound, so
    its imaginary part is exactly 0.  The symbolic k is the join K7-A15; the
    obligation supplies sin(2 pi k) = 0 as a hypothesis for every whole k, so the
    concrete check at k = 0..3 is a witness, not a substitute for the hypothesis.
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
    """No integral name is public, and the certificate reader refuses an integral atom.

    `integral`, `integrate`, `antiderivative`, `quadrature`, `primitive`, and `area`
    are absent both from `chemlean.__all__` (the `from chemlean import *` surface)
    and from `dir(chemlean)`; and `certificates._read_atoms` refuses an atom of the
    kind `integral`, `area`, or `quadrature` with "nothing is known of atoms of the
    kind ...".  So `int_W (e - e0) cos t dt` cannot be built as a term or an atom,
    and no theorem can equate it to anything.
    """
    names = ("integral", "integrate", "antiderivative", "quadrature", "primitive", "area")
    absent_from_all = all(name not in chemlean.__all__ for name in names)
    absent_from_dir = all(name not in dir(chemlean) for name in names)
    refused = all(
        "nothing is known of atoms of the kind" in _refusal(lambda k=kind: _read_atoms([{k: []}]))
        for kind in ("integral", "area", "quadrature")
    )
    return absent_from_all and absent_from_dir and refused


@theorem
def waves_of_a_symbolic_angle_are_refused():
    """sin and cos take an exact number or quantity, not an unknown angle.

    The integrands need sin(t) and cos(t) at the integration variable and the
    endpoint needs sin(2 pi k) for symbolic k.  Both are refused here; `turn` is
    exact only at rational shares of a whole turn.
    """
    t = unknown("t")
    return all("not an exact number or quantity" in _refusal(lambda f=f: f(t)) for f in (sin, cos))


# ------------------------------------------------- the one still-missing layer


@theorem
def sorry_integration_by_parts_for_M1():
    """The definite-integral certificate layer for M1's integration by parts.

    The identity
        int_W (e - e0) cos t dt = -int_W (de/dt) sin t dt
    is reduced to four certificate facts and the reduction is machine-checked by
    `by_parts_reduction_from_ftc2_and_linearity`: int_W F' = F(b) - F(a) (FTC part 2),
    F(b) = 0, F(a) = 0 (the boundary values, themselves checked at the endpoint level
    by `boundary_terms_cancel`), and int_W F' = A + B (linearity).  What is not, and
    cannot be, checked is that those integrals exist as terms: the language has no
    definite-integral term former (`the_language_has_no_integral_term_former`) and
    refuses sin/cos of a symbolic angle (`waves_of_a_symbolic_angle_are_refused`).
    This named sorry therefore stands for exactly that certificate layer, not for the
    algebra, which is proved above.  The hand proof is complete in the .md, section 2.
    """
    return sorry(
        "a definite-integral term former with FTC part 2, linearity, "
        "and symbolic sin/cos, for an arbitrary C^1 e"
    )
