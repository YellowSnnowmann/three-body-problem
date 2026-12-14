"""Leaf m2-g1235: the coordinatewise grid error from the R3G-02 hypotheses.

Canonical micro-obligation g1235, consumer R3G-02 (child r3-grid-approximation, under
parent R).  Ledger entry: undefined; the statement is the one supplied with the leaf, and it
is row R3G-02 of `m1-extract-r3-grid-approximation.md`.

Exact hypotheses:
    B >= 0;   x in [-B, B]^k;   integers p_i with |Q x_i - p_i| <= 1/2 for each i;
    integer Q >= 1.
Exact conclusion:
    for every i,   |x_i - p_i / Q| <= 1 / (2 Q).
Single step:
    apply R3G-01 to e_i = x_i - p_i / Q, once per coordinate.

How the claim is carried.  The coordinate index i is arbitrary, so one theorem in the free
reals x, p (and the free reals B, Q) is the claim for each i: the hypotheses are stated
coordinatewise and the conclusion is the same formula with (x_i, p_i) put for (x, p).  No
coordinate is special, so a proof for a generic coordinate is a proof for every i.  The box
condition -B <= x <= B and B >= 0 are carried as givens although the inequality does not use
them; they are part of the micro-implication and are not dropped.

Integer-ness.  chemlean carries every symbol as a real.  The implication
|Q x - p| <= 1/2 and Q >= 1  ==>  |x - p/Q| <= 1/(2Q) holds for every real Q >= 1 and every
real p, so it holds in particular when p and Q are integers.  Proving it for all reals is
therefore stronger than the stated claim for integers, not a weakening; integrality is not
used, and the integer case is a special case of the theorem below.

JOINS MADE BY READING: none.  The one step is R3G-01, restated and proved below as
`r3g01_for_one_coordinate`, and applied with `using`.  No A06 (definite integral), no A15
(trigonometry), no wave-integral composition, no cited source, no other leaf, and no float is
used.  The exact rational instance at the end is a check, not the proof.  No `sorry`.
"""

from chemlean import *


@theorem
def r3g01_for_one_coordinate():
    """R3G-01 with e = x - p/Q: Q > 0 and |Q x - p| <= 1/2 give |x - p/Q| <= 1/(2Q).

    With e = x - p/Q, Q e = Q x - p because Q > 0 is nonzero, so the ledger's hypothesis
    |Q e| <= 1/2 is exactly |Q x - p| <= 1/2.  The two-sided bound -1/2 <= Q x - p <= 1/2,
    divided by Q > 0, gives -1/(2Q) <= x - p/Q <= 1/(2Q), which is the conclusion.  These are
    exactly R3G-01's antecedents with e substituted.
    """
    Q, x, p = (unknown(name) for name in ("Q", "x", "p"))
    with given(Q > 0, abs(Q * x - p) <= exact("1/2")):
        return show(abs(x - p / Q) <= 1 / (2 * Q))


@theorem
def g1235_coordinatewise_grid_error():
    """R3G-02: B >= 0, x in [-B, B], |Q x - p| <= 1/2, Q >= 1 ==> |x - p/Q| <= 1/(2Q).

    The antecedents are exactly the micro-implication's for one coordinate: B >= 0 and the
    box bounds -B <= x <= B on the left, the rounding bound |Q x - p| <= 1/2, and Q >= 1.
    The conclusion is |x - p/Q| <= 1/(2Q).  The proof applies R3G-01, restated above, with
    e = x - p/Q; Q >= 1 supplies the Q > 0 that R3G-01 needs.  Because the coordinate is
    arbitrary, the same theorem is the claim for every i.  No desired conclusion appears among
    the givens; the box facts are not used by the inequality but are kept as stated.
    """
    B, Q, x, p = (unknown(name) for name in ("B", "Q", "x", "p"))
    with given(
        B >= 0,
        x >= -B,
        x <= B,
        abs(Q * x - p) <= exact("1/2"),
        Q >= 1,
    ):
        return show(abs(x - p / Q) <= 1 / (2 * Q), using=[r3g01_for_one_coordinate()])


@theorem
def a_strict_instance_satisfies_the_hypotheses_and_conclusion():
    """B = 1, Q = 2, x = 3/4, p = 1: every antecedent and the conclusion hold.

    |Q x - p| = |3/2 - 1| = 1/2 and |x - p/Q| = |3/4 - 1/2| = 1/4 = 1/(2Q).  Written with
    exact rationals and cleared denominators.  This is non-vacuity evidence, not a different or
    weaker claim.
    """
    B0, Q0, x0, p0 = exact("1"), exact("2"), exact("3/4"), exact("1")
    return (
        B0 >= 0
        and x0 >= -B0
        and x0 <= B0
        and 2 * abs(Q0 * x0 - p0) <= 1
        and Q0 >= 1
        and 2 * Q0 * abs(x0 - p0 / Q0) <= 1
    )
