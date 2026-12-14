"""Micro-obligation g3659 for consumer H42R-08 (`h42-exact-reduced-return`).

Canonical micro-obligation g3659, serving the child h42-exact-reduced-return (a leaf under H4
in LEAF_B.md), ledger row H42R-08 in
m1-extract-h42-exact-reduced-return.md.  Exact hypotheses: J = l; s_v = -lift_v.
Exact conclusion: P + J s_v = P - l lift_v.  Single step: substitute J = l and s_v = -lift_v.

Read the conclusion as the scalar component of the rotation chain rule it serves.  In the
child program's word for row H42R-08, Phi(x) = R_{s(x)} Phi~(x) with s = -lift, and its
derivative along a tangent v is R_s (dPhi~ v) + X_J s_v.  The alpha-value of the first term is
P (the component of Phi~*alpha along v); the alpha-value of the second is J s_v, because alpha
of X_J is J.  On the level J = l and with s_v = -lift_v, that second component is -l lift_v, so
the sum is P - l lift_v.  This file checks only that scalar substitution.

The program states two things, both under exactly the two given hypotheses:
  * `the_spin_times_the_lifted_angle_is_minus_l_lift_v`: J s_v == -l lift_v.  Substituting
    J = l and s_v = -lift_v into the product gives l (-lift_v), which is -l lift_v.
  * `g3659_rotation_back_subtracts_spin_times_the_lifted_angle`: P + J s_v == P - l lift_v.
    The same substitution inside the sum, with P carried on both sides.

What this program does NOT claim:
  * It does not prove the rotation chain rule dG = R_s dPhi~ + X_J ds itself (D-H42R-17), nor
    the conservation J(Gx) = J(x) (D-H42R-16), nor restriction/pullback naturality (D-H42R-18).
    The hypotheses J = l and s_v = -lift_v are the conclusions of those dropped joins and are
    taken here as given, exactly as the micro-implication states them.
  * No `sorry`, no cited source, no definite integral (A06), no trigonometry (A15), no
    wave-integral composition, and no float.  Every number is an exact real unknown.

Joins made by reading: none.  The antecedents are the two stated equalities; the single step
is substitution in the product J s_v and the sum P + J s_v.  Nothing else is assumed.
"""

from chemlean import *

# The four scalar components along the tangent v, plus the lift value.  Each is a real
# unknown: P is the alpha-value of Phi~*alpha along v, J is the angular momentum component,
# ell is the level l = |L|, lift_v the derived lifted angle, and s_v its derivative along v.
# The Python name `ell` avoids ruff's ambiguous-name warning; the printed unknown is `l`.
P, J, ell, lift_v, s_v = (unknown(n) for n in ("P", "J", "l", "lift_v", "s_v"))


@theorem
def the_spin_times_the_lifted_angle_is_minus_l_lift_v():
    """J s_v == -l lift_v, substituting J = l and s_v = -lift_v into the product."""
    with given(J == ell, s_v == -lift_v):  # noqa: SIM300 (the obligation states J = l)
        return show(J * s_v == -ell * lift_v)


@theorem
def g3659_rotation_back_subtracts_spin_times_the_lifted_angle():
    """P + J s_v == P - l lift_v.

    Under exactly J = l and s_v = -lift_v: J s_v is -l lift_v by the product theorem, and
    adding P to both sides gives the conclusion.
    """
    with given(J == ell, s_v == -lift_v):  # noqa: SIM300 (the obligation states J = l)
        return show(P + J * s_v == P - ell * lift_v)
