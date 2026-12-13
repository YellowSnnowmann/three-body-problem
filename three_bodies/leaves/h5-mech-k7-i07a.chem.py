"""K7-I07a: the checkable halves of  int_0^{2 pi} (1 - e cos t)^2 dt = pi (2 + e^2).

The parent obligation is K7-I07 in three_bodies/leaves/K7-MICRO-LEDGER.md, the
named sorry `sorry_integral_of_u_squared_over_a_turn` at
h4-k7-clock-lifted-hit.chem.py line 242.  The proof route is the elementary one:

  F2(t) = t - 2 e sin t + e^2 (t/2 + sin t cos t / 2),
  F2'(t) = (1 - e cos t)^2,
  int_a^b F2' = F2(b) - F2(a),
  sin(0) = sin(2 pi) = 0, so F2(2 pi) - F2(0) = pi (2 + e^2).

What this program checks exactly:
  * `antiderivative_rate_is_u_squared`: the chain-rule identity
        d/dt F2 = (1 - e ct)^2
    under the DECLARED rates dt = 1, de = 0, dst = ct, dct = -st, and conditional
    on the unit circle st^2 + ct^2 = 1.  This is `change`/`show`, a rational
    identity, not a numerical approximation.  It is conditional on exactly that
    one given, as the run's `resting on assumptions` count reports.
  * `antiderivative_boundary_terms_vanish`: the FTC-2 boundary arithmetic
        st(a) = st(b) = 0  ==>  F2(b) - F2(a) = (b - a)(1 + e^2/2),
    because the -2 e st and e^2 st ct/2 terms vanish.  Conditional on exactly the
    two endpoint equalities sta == 0, stb == 0.
  * `a_full_turn_gives_pi_times_two_plus_e_squared`: at b - a = 2 pi,
        (2 pi)(1 + e^2/2) = pi (2 + e^2),
    exactly, and unconditional (a pure polynomial identity in two unknowns).

What this program does NOT check, and cannot: the integral equality itself.  The
language has no definite-integral term former, so the statement int_0^{2 pi}
(1 - e cos t)^2 dt = pi (2 + e^2) cannot even be written here.  The step that
turns the derivative identity into the value is K7-A06 (FTC part 2), whose
certificate does not exist in chemlean; and the endpoint value
sin(2 pi) = 0 is K7-A15, whose trig-circle certificate also does not exist.
Both are named external dependencies of this leaf, not local gaps.  With those
two certificates supplied, the theorems below are exactly the rest of the proof,
with no third obligation hiding between them.

Joins by reading (also stated in the .md beside this file):
  * K7-A15: st' = ct and ct' = -st, the circle identity st^2 + ct^2 = 1, and the
    endpoint values sin(0) = sin(2 pi) = 0.  Declared here as rates and as the
    two endpoint equalities sta == 0, stb == 0.  A certificate, not derived here.
  * K7-A06: int_a^b F' = F(b) - F(a) for C1 F (FTC part 2).  Applied between the
    theorems; no term former for the integral exists, so the application is by
    hand, recorded in the .md.
  * The physical meaning of t as the eccentric-anomaly angle and e as the
    eccentricity is the lifted-hit leaf's setup, not re-derived here.
  * p = pi: the third theorem is checked for an arbitrary unknown `p`, not for
    chemlean's `pi` (which is an inexact error-ball, so no exact identity with it
    can be stated).  Reading `p` as the constant pi is the naming convention used
    by the `.md`; the identity holds for every p, so nothing depends on it, but it
    is a join by reading and not checked.
"""

from chemlean import *


@theorem
def antiderivative_rate_is_u_squared():
    """With dt = 1, de = 0, dst = ct, dct = -st and st^2 + ct^2 = 1:
    d/dt (t - 2 e st + e^2 (t/2 + st ct/2)) = (1 - e ct)^2.

    `change` is the exact chain rule over the unknowns.  The derivative is
    1 - 2 e ct + e^2 (1/2 + (ct^2 - st^2)/2); the circle identity gives
    1 + ct^2 - st^2 = 2 ct^2, so this is 1 - 2 e ct + e^2 ct^2 = (1 - e ct)^2.
    No calculus is assumed beyond the declared rates: the identity is the rational
    identity
        change(F2, rates) == (1 - e ct)^2.
    """
    e, t, st, ct = (unknown(n) for n in ("e", "t", "st", "ct"))
    with given(ct * ct + st * st == 1, example=[ct == 1, st == 0, e == exact("1/2"), t == 0]):
        F2 = t - 2 * e * st + e * e * (t / 2 + st * ct / 2)
        return show(change(F2, [(t, 1), (e, 0), (st, ct), (ct, -st)]) == (1 - e * ct) ** 2)


@theorem
def antiderivative_boundary_terms_vanish():
    """F2(t) = t - 2 e st + e^2 (t/2 + st ct/2).  If st(a) = st(b) = 0 then
    F2(b) - F2(a) = (b - a)(1 + e^2/2).

    The boundary arithmetic of FTC part 2: the -2 e st and e^2 st ct/2 terms are
    zero at both ends because st is, so only t and e^2 t/2 survive.  At a = 0 and
    b = 2 pi k, with st(0) = st(2 pi k) = 0 (K7-A15), this is
    F2(2 pi k) - F2(0) = 2 pi k (1 + e^2/2).  The integral symbol itself is not
    part of the language; K7-A06 applies this arithmetic to the integral.
    """
    e, ta, tb, sta, stb, cta, ctb = (
        unknown(n) for n in ("e", "ta", "tb", "sta", "stb", "cta", "ctb")
    )
    with given(sta == 0, stb == 0):
        Fa = ta - 2 * e * sta + e * e * (ta / 2 + sta * cta / 2)
        Fb = tb - 2 * e * stb + e * e * (tb / 2 + stb * ctb / 2)
        return show(Fb - Fa == (tb - ta) * (1 + e * e / 2))


@theorem
def a_full_turn_gives_pi_times_two_plus_e_squared():
    """With b - a = 2 pi, (b - a)(1 + e^2/2) = 2 pi + e^2 pi = pi (2 + e^2).

    `p` stands for pi; the identity is the exact rational polynomial
        2 p (1 + e^2/2) == p (2 + e^2).
    """
    p, e = unknown("p"), unknown("e")
    return show((2 * p) * (1 + e * e / 2) == p * (2 + e * e))


# Prints:
#
#     h5-mech-k7-i07a: derivative identity and FTC2 boundary arithmetic checked
#
@main
def main():
    print("h5-mech-k7-i07a: derivative identity and FTC2 boundary arithmetic checked")
