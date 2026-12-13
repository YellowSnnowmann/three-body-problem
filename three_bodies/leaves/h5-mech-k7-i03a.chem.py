"""K7-I03a: the derivative, sign and boundary kernel of int_0^{2 pi} |cos t| dt = 4,
and of int_0^{2 pi} cos t dt = 0.

The parent obligation is K7-I03 in three_bodies/leaves/K7-MICRO-LEDGER.md, the named
sorry `sorry_integral_of_abs_cos_over_a_period` at h4-k7-clock-lifted-hit.chem.py
line 261.  The intended elementary proof is the sign split the task names:

  * on [0, pi/2] and [3 pi/2, 2 pi], cos t >= 0 and d(sin t)/dt = cos t = |cos t|;
  * on [pi/2, pi] and [pi, 3 pi/2], cos t <= 0 and d(-sin t)/dt = -cos t = |cos t|;
  * FTC2 and additivity at the quarter turns turn the four pieces into
    sin(pi/2) - sin(0), -sin(pi) + sin(pi/2), -sin(3 pi/2) + sin(pi),
    sin(2 pi) - sin(3 pi/2); with the A15 endpoint values
    0, 1, 0, -1, 0 each piece is 1, and the sum is 4;
  * separately d(sin t)/dt = cos t and sin(2 pi) - sin(0) = 0 - 0 = 0 give
    int_0^{2 pi} cos t dt = 0.

What this program checks, exactly and with no float:

  * `d_sin_is_cos`: change(st, [(st, ct), (ct, -st)]) == ct.  The chain rule over
    the declared A15 rates, a polynomial identity.
  * `d_minus_sin_is_minus_cos`: change(-st, ...) == -ct.  The same identity with the
    outer sign.
  * `on_the_nonnegative_piece_the_derivative_of_sin_is_abs_cos`: with ct >= 0 and
    act an absolute value of ct (act >= 0, act^2 = ct^2), change(st, ...) == act.
    This is `d(sin t)/dt = cos t = |cos t|` where cos is not negative.
  * `on_the_nonpositive_piece_the_derivative_of_minus_sin_is_abs_cos`: with ct <= 0
    and act as above, change(-st, ...) == act.  This is
    `d(-sin t)/dt = -cos t = |cos t|` where cos is not positive.
  * `abs_cos_equals_cos_where_cos_is_nonnegative` and
    `abs_cos_equals_minus_cos_where_cos_is_nonpositive`: the two
    definitional absolute-value steps act = ct and act = -ct, checked from
    act >= 0, act^2 = ct^2 and the sign of ct.  These are the steps that turn
    the derivative of the chosen antiderivative into |cos t|.
  * `each_abs_cos_piece_is_one`: the four boundary differences, each written
    with the antiderivative selected on its interval, are each 1 at the A15
    endpoint values: the per-piece form of the four-way split.
  * `the_cos_integral_boundary_difference_vanishes`: st(0) = st(2 pi) = 0 gives
    st(2 pi) - st(0) = 0: the whole boundary arithmetic of int cos t dt = 0.
  * `the_abs_cos_boundary_sum_is_four`: the five A15 endpoint values
    0, 1, 0, -1, 0 give (st1 - st0) + (-st2 + st1) + (-st3 + st2) + (st4 - st3) = 4:
    the whole boundary arithmetic of the four-piece |cos| integral.

What this program does NOT check, and cannot: the two definite integrals themselves.
chemlean has no definite-integral term former, so neither `int_0^{2 pi} |cos t| dt`
nor `int_0^{2 pi} cos t dt` can be written in the language.  The two steps that turn
the identities above into those values are K7-A06 (FTC2 and additivity over the
quarter-turn splits) and K7-A15 (the trig rates and the quarter-turn endpoint
values); both are BLOCKER rows of the ledger, not checkable facts.  They are left
open below as two named sorries, `sorry_abs_cos_integral_needs_an_integral_term_former`
and `sorry_cos_integral_needs_an_integral_term_former`, and the assembled theorem
`I03_assembled` states the whole row so `--sorries` reports exactly what is missing.
Nothing is weakened, no axiom is added, and no number is a float.

One correction to the task text.  It says "d(-st)/dt = ct".  With st = sin t (the
source's lifted angle has Z = e sin theta), the correct identity is d(st)/dt = ct,
equivalently d(-st)/dt = -ct.  The antiderivative named in the same sentence is st,
which is right for cos; only the sign in the first identity is a slip.  Both
identities are proved below, and st is used as the antiderivative of cos.

Joins by reading (also stated in the .md beside this file; no program checks them):

  * J1.  st and ct are sin t and cos t.  In `change` they are separate unknowns;
        the rates dst/dt = ct and dct/dt = -st, and the circle relation
        ct^2 + st^2 = 1, are K7-A15.  This file checks what those rates force; it
        does not derive the trig derivatives.
  * J2.  The sign of cos t on each of the four intervals (>= 0 on [0, pi/2] and
        [3 pi/2, 2 pi], <= 0 on the other two) is a trig fact.  It is part of
        K7-A15 and is not derived here.
  * J3.  |ct| is represented by an atom `act` with act >= 0 and act^2 = ct^2.  On
        the nonnegative piece it equals ct; on the nonpositive piece it equals -ct.
        That identification is the definition of the absolute value, not an
        analytic input; once act >= 0, act^2 = ct^2 and the sign of ct are given,
        the two equalities act = ct and act = -ct are checked exactly below.
  * J4.  The endpoint values sin(0) = 0, sin(pi/2) = 1, sin(pi) = 0,
        sin(3 pi/2) = -1, sin(2 pi) = 0 are hypotheses (`given`) of the boundary
        theorem.  They are K7-A15, not proved here.
  * J5.  The identification of t with the eccentric-anomaly angle, and of ct, st
        with its cosine and sine, is the lifted-hit leaf's setup, not re-derived.
  * J6.  pi is not an exact constant of chemlean.  The program never needs its
        value: the quarter turns enter only through the A15 endpoint values of J4.
        Naming those angles pi/2 and so on is part of J4.
  * J7.  The interval-to-antiderivative linkage: on [0, pi/2] and [3 pi/2, 2 pi]
        the integrand |cos t| is cos t = d(st)/dt, and on [pi/2, pi] and
        [pi, 3 pi/2] it is -cos t = d(-st)/dt.  Turning those four sign facts and
        the two derivatives into four integrals and adding them is A06's
        additivity at pi/2, pi, 3 pi/2 together with FTC2 on each piece.  The
        boundary differences A06 produces are checked (`each_abs_cos_piece_is_one`,
        `the_abs_cos_boundary_sum_is_four`); the integrals themselves cannot be
        written, so the linkage stays a join and is not a theorem.

On A05.  The ledger lists K7-I03's dependencies as A05, A06 and A15.  A05 is FTC
part 1, H(x) = int_a^x h is C1 with H' = h; it is the same missing certificate
family as A06 (the A06 leaf records A05 as its dependency, and both need only an
integral term former).  A05 is not applied independently here: the antiderivatives
st and -st are exhibited explicitly, so evaluating a fixed definite integral of an
exhibited derivative uses FTC2 (A06) alone.  The certificate below therefore names
A05 and A06 together: one integral term former serves both rows.
"""

from chemlean import *


@theorem
def d_sin_is_cos():
    """With dst/dt = ct, dct/dt = -st: d(st)/dt = ct.

    `change` is the exact chain rule over the unknowns along the declared rates.
    No calculus is assumed beyond the rates; the result is the polynomial identity
    ct = ct.
    """
    st, ct = unknown("st"), unknown("ct")
    return show(change(st, [(st, ct), (ct, -st)]) == ct)


@theorem
def d_minus_sin_is_minus_cos():
    """With dst/dt = ct, dct/dt = -st: d(-st)/dt = -ct.

    The same chain rule with the outer sign.  This is the antiderivative identity
    for -cos t, used on the intervals where cos t <= 0.
    """
    st, ct = unknown("st"), unknown("ct")
    return show(change(-st, [(st, ct), (ct, -st)]) == -ct)


@theorem
def on_the_nonnegative_piece_the_derivative_of_sin_is_abs_cos():
    """Where ct >= 0, d(st)/dt = act = |ct|, with act >= 0 and act^2 = ct^2.

    The derivative is ct by `change`; act = ct follows from act >= 0, ct >= 0 and
    act^2 = ct^2.  Exact polynomial reasoning in st, ct, act.
    """
    st, ct, act = unknown("st"), unknown("ct"), unknown("act")
    with given(
        ct >= 0,
        act >= 0,
        act * act == ct * ct,
        example=[ct == 1, act == 1, st == 0],
    ):
        return show(change(st, [(st, ct), (ct, -st)]) == act)


@theorem
def on_the_nonpositive_piece_the_derivative_of_minus_sin_is_abs_cos():
    """Where ct <= 0, d(-st)/dt = act = |ct|, with act >= 0 and act^2 = ct^2.

    The derivative of -st is -ct by `change`; act = -ct follows from act >= 0,
    ct <= 0 and act^2 = ct^2.  Exact polynomial reasoning in st, ct, act.
    """
    st, ct, act = unknown("st"), unknown("ct"), unknown("act")
    with given(
        ct <= 0,
        act >= 0,
        act * act == ct * ct,
        example=[ct == -1, act == 1, st == 0],
    ):
        return show(change(-st, [(st, ct), (ct, -st)]) == act)


@theorem
def abs_cos_equals_cos_where_cos_is_nonnegative():
    """Where ct >= 0, an absolute value act of ct (act >= 0, act^2 = ct^2) is ct.

    This is the definitional step |ct| = ct on the nonnegative piece, checked
    exactly: act^2 = ct^2 factors as (act - ct)(act + ct) = 0, and both act and
    ct are nonnegative, so act = ct.
    """
    ct, act = unknown("ct"), unknown("act")
    with given(
        ct >= 0,
        act >= 0,
        act * act == ct * ct,
        example=[ct == 1, act == 1],
    ):
        return show(act == ct)


@theorem
def abs_cos_equals_minus_cos_where_cos_is_nonpositive():
    """Where ct <= 0, an absolute value act of ct (act >= 0, act^2 = ct^2) is -ct.

    This is the definitional step |ct| = -ct on the nonpositive piece, checked
    exactly: act^2 = ct^2 factors as (act - (-ct))(act + (-ct)) = 0, with act >= 0
    and -ct >= 0, so act = -ct.
    """
    ct, act = unknown("ct"), unknown("act")
    with given(
        ct <= 0,
        act >= 0,
        act * act == ct * ct,
        example=[ct == -1, act == 1],
    ):
        return show(act == -ct)


@theorem
def each_abs_cos_piece_is_one():
    """Each of the four |cos| pieces is 1 at the A15 endpoint values.

    The four boundary differences, written with the antiderivative selected on
    each interval -- st on [0, pi/2] and [3 pi/2, 2 pi], -st on [pi/2, pi] and
    [pi, 3 pi/2] -- are st1 - st0, -st2 + st1, -st3 + st2, st4 - st3.  With the
    endpoint values 0, 1, 0, -1, 0 each is 1.  Exact rational substitution; the
    endpoint values are K7-A15 (join J4).
    """
    st0, st1, st2, st3, st4 = (unknown(n) for n in ("st0", "st1", "st2", "st3", "st4"))
    with given(
        st0 == 0,
        st1 == 1,
        st2 == 0,
        st3 == -1,
        st4 == 0,
        example=[st0 == 0, st1 == 1, st2 == 0, st3 == -1, st4 == 0],
    ):
        return show(
            st1 - st0 == 1
            and -st2 + st1 == 1
            and -st3 + st2 == 1
            and st4 - st3 == 1
        )


@theorem
def the_cos_integral_boundary_difference_vanishes():
    """If st(0) = st(2 pi) = 0 then st(2 pi) - st(0) = 0.

    This is the entire FTC2 boundary arithmetic of int_0^{2 pi} cos t dt = 0,
    once `change` has given d(st)/dt = ct.  The integral symbol itself is not part
    of the language (K7-A06 is the open step).
    """
    sta, stb = unknown("sta"), unknown("stb")
    with given(sta == 0, stb == 0, example=[sta == 0, stb == 0]):
        return show(stb - sta == 0)


@theorem
def the_abs_cos_boundary_sum_is_four():
    """With the A15 endpoint values 0, 1, 0, -1, 0 at 0, pi/2, pi, 3 pi/2, 2 pi,
    the four signed boundary differences sum to 4.

    The pieces, from d(st)/dt = ct on the nonnegative intervals and
    d(-st)/dt = -ct on the nonpositive ones, are
        (st1 - st0) + (-st2 + st1) + (-st3 + st2) + (st4 - st3),
    which is 1 + 1 + 1 + 1 = 4 at the endpoint values.  Exact rational arithmetic;
    the endpoint values themselves are K7-A15 (join J4), assumed here as hypotheses.
    """
    st0, st1, st2, st3, st4 = (unknown(n) for n in ("st0", "st1", "st2", "st3", "st4"))
    with given(
        st0 == 0,
        st1 == 1,
        st2 == 0,
        st3 == -1,
        st4 == 0,
        example=[st0 == 0, st1 == 1, st2 == 0, st3 == -1, st4 == 0],
    ):
        return show((st1 - st0) + (-st2 + st1) + (-st3 + st2) + (st4 - st3) == 4)


@theorem
def sorry_abs_cos_integral_needs_an_integral_term_former():
    """int_0^{2 pi} |cos t| dt = 4.  Open.

    Missing certificate: a definite-integral term former, with FTC2 on each of the
    four sign pieces and additivity over the splits at pi/2, pi, 3 pi/2 (K7-A06;
    the same term former is what A05 needs), plus the trig rates, the signs of cos
    on those pieces, and the quarter-turn endpoint values sin = 0, 1, 0, -1, 0
    (K7-A15), and an exact pi to name the bounds.  The derivative and the boundary
    arithmetic are checked above; the integral equality cannot be written in
    chemlean, so it is left open here.
    """
    return sorry(
        "int_0^{2 pi} |cos t| dt = 4 needs a definite-integral term former with "
        "FTC2 and additivity at pi/2, pi, 3 pi/2 (K7-A06), the trig rates, signs "
        "and quarter-turn endpoints (K7-A15), and an exact pi"
    )


@theorem
def sorry_cos_integral_needs_an_integral_term_former():
    """int_0^{2 pi} cos t dt = 0.  Open.

    Missing certificate: a definite-integral term former with FTC2 (K7-A06; the
    same term former is what A05 needs), applied to the antiderivative st, plus the
    endpoint values sin(0) = sin(2 pi) = 0 (K7-A15).  The boundary arithmetic is
    checked above.
    """
    return sorry(
        "int_0^{2 pi} cos t dt = 0 needs a definite-integral term former with FTC2 "
        "(K7-A06) and the endpoint values st(0) = st(2 pi) = 0 (K7-A15)"
    )


@theorem
def I03_assembled():
    """The K7-I03 row, assembled from its checked kernel and the two open steps.

    Everything except the two integral evaluations is proved above; this theorem
    states the whole obligation, resting on the named gaps, so `--sorries` reports
    exactly two open steps and no third obligation hides between them.
    """
    return (
        d_sin_is_cos()
        and d_minus_sin_is_minus_cos()
        and on_the_nonnegative_piece_the_derivative_of_sin_is_abs_cos()
        and on_the_nonpositive_piece_the_derivative_of_minus_sin_is_abs_cos()
        and abs_cos_equals_cos_where_cos_is_nonnegative()
        and abs_cos_equals_minus_cos_where_cos_is_nonpositive()
        and each_abs_cos_piece_is_one()
        and the_cos_integral_boundary_difference_vanishes()
        and the_abs_cos_boundary_sum_is_four()
        and sorry_abs_cos_integral_needs_an_integral_term_former()
        and sorry_cos_integral_needs_an_integral_term_former()
    )
