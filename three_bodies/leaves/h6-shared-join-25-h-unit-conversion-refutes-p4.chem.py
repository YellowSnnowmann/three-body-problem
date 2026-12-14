"""Scalar checks for shared join h6-shared-join-25 (see the .md next to it).

The unit conversion of the H4 pullback, exactly. In

    v = (C - sigma p)/p^2

at fixed p and sigma: a shift delta in C moves v by delta/p^2. For the actual shift delta = p^7 this
is p^5; a tube of radius d p^2 in C is a tube of radius d in v. So the pullback test (a v-shift
against a v-tube) is p^5 <= d, while the unconverted ("literal") comparison of the p^5 shift
with the C-radius d p^2 is p^5 <= d p^2, i.e. d >= p^3.

The exponent 4 is not produced by the coordinate change. It is produced by an unweighted p^6 error
compared with the C-radius d p^2: p^6 <= d p^2 iff d >= p^4, exponent 6 - 2 = 4. That is the first
attempt's rejected test, not the shift p^7 (whose converted exponent is 7 - 2 = 5).

What is checked here (exact algebra, every case):
  1. the chart shift delta/p^2, and its specialization delta = p^7 giving p^5;
  2. the tube conversion (d p^2)/p^2 = d;
  3. the literal comparison p^5 <= d p^2 iff d >= p^3 (both directions);
  4. the unweighted comparison p^6 <= d p^2 iff d >= p^4 (both directions);
  5. the exponent bookkeeping 7-2=5, 2-2=0, 5-2=3, 6-2=4, and 7-2 != 4;
  6. the strict ordering p^5 < p^4 < p^3 for 0 < p < 1.

There is no sorry and no read join in this file. It proves no dynamics. The only step of the shared
statement outside it is the restatement d = p^s, 0 < p < 1, of the test p^5 <= d as s <= 5; that is
elementary log monotonicity, shown in section D of the .md, not read from a note.

No float literals are used.
"""

from chemlean import *


@theorem
def a_C_shift_by_delta_moves_v_by_delta_over_p2():
    """v = (C - sigma p)/p^2 at fixed p and sigma: v(C + delta) - v(C) = delta/p^2."""
    p, C, sg, dl, v1, v2 = (unknown(n) for n in ("p", "C", "sigma", "delta", "v1", "v2"))
    with given(
        p > 0,
        v1 * p**2 == C - sg * p,
        v2 * p**2 == C + dl - sg * p,
        example=[p == 1, C == 0, sg == 1, dl == 1, v1 == -1, v2 == 0],
    ):
        return show(v2 - v1 == dl / p**2)


@theorem
def a_C_shift_by_p_seven_moves_v_by_p_five():
    """The actual shift delta = p^7 in C moves v by p^7/p^2 = p^5."""
    p, C, sg, v1, v2 = (unknown(n) for n in ("p", "C", "sigma", "v1", "v2"))
    with given(
        p > 0,
        v1 * p**2 == C - sg * p,
        v2 * p**2 == C + p**7 - sg * p,
        example=[p == 1, C == 0, sg == 1, v1 == -1, v2 == 0],
    ):
        return show(v2 - v1 == p**5)


@theorem
def a_C_tube_of_radius_d_p2_is_d_in_v():
    """A tube of radius d p^2 in C has radius (d p^2)/p^2 = d in v."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, example=[p == 1, d == 1]):
        return show((d * p**2) / p**2 == d)


@theorem
def the_literal_reading_implies_d_at_least_p_cubed():
    """Comparing the p^5 v-shift with the unconverted C-radius d p^2: p^5 <= d p^2 gives
    d >= p^3."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, p**5 <= d * p**2, example=[p == 1, d == 1]):
        return show(p**3 <= d)


@theorem
def d_at_least_p_cubed_implies_the_literal_reading():
    """Conversely d >= p^3 gives p^5 <= d p^2; the literal test is exactly d >= p^3."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, p**3 <= d, example=[p == 1, d == 1]):
        return show(p**5 <= d * p**2)


@theorem
def the_unweighted_p_six_error_implies_d_at_least_p_fourth():
    """An unweighted p^6 error compared with the C-tube d p^2: p^6 <= d p^2 gives d >= p^4. This,
    not the coordinate change, is where the exponent 4 comes from."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, p**6 <= d * p**2, example=[p == 1, d == 1]):
        return show(p**4 <= d)


@theorem
def d_at_least_p_fourth_implies_the_unweighted_p_six_error():
    """Conversely d >= p^4 gives p^6 <= d p^2; the unweighted test is exactly d >= p^4."""
    p, d = unknown("p"), unknown("d")
    with given(p > 0, p**4 <= d, example=[p == 1, d == 1]):
        return show(p**6 <= d * p**2)


@theorem
def the_exponent_bookkeeping_of_the_three_readings():
    """Converted: C-shift exponent 7 minus chart exponent 2 is 5; tube exponent 2 minus 2 is 0.
    Literal: 5 minus 2 is 3. Unweighted p^6: 6 minus 2 is 4."""
    return show(7 - 2 == 5) and show(2 - 2 == 0) and show(5 - 2 == 3) and show(6 - 2 == 4)


@theorem
def the_converted_exponent_is_not_four():
    """The actual C-shift is p^7, not p^6: the converted exponent is 5, and 4 is neither 5 nor 3.
    A shift that would give p^4 in v is p^6 in C, which the pullback does not use."""
    p = unknown("p")
    with given(p > 0, p < 1, example=[p == exact("1/2")]):
        return (
            show(7 - 2 != 4)
            and show(5 != 3)
            and show(p**4 * p**2 == p**6)
            and show(p**4 * p**2 != p**7)
        )


@theorem
def the_three_thresholds_are_strictly_ordered():
    """For 0 < p < 1: p^5 < p^4 < p^3. The task's d >= p^4 is strictly stronger than the converted
    test d >= p^5 and strictly weaker than the literal test d >= p^3; all three differ."""
    p = unknown("p")
    with given(p > 0, p < 1, example=[p == exact("1/2")]):
        return show(p**5 < p**4) and show(p**4 < p**3)
