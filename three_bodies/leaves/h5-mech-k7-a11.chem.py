"""K7-A11: the mean value theorem and its consequences A12 and A13, at the machine boundary.

The obligation (K7-MICRO-LEDGER.md, rows A11, A12, A13) is the mean value theorem itself:

    if F is continuous on [a, b] and C^1 on (a, b), there is c in (a, b) with
    F'(c) = (F(b) - F(a)) / (b - a),

together with (A12) a C^1 function whose derivative is zero on an interval is constant, and
(A13) |F(b) - F(a)| <= sup |F'| (b - a), for scalar and for vector F.

Chemlean cannot state any of these three as a theorem.  Its universe is exact numbers and
formulas in unknowns; `change(formula, rates)` differentiates a *formula* in unknowns by the
chain rule, and `lasts`/`gronwall` propagate a *declared* rate.  There is no term former for a
function of a real variable, no continuity or differentiability predicate, no derivative of an
arbitrary function, and no supremum.  So the whole obligation is carried as one named `sorry`,
`mean_value_theorem_is_the_open_obligation`, and `--sorries` lists it.  The program also checks
the boundary that makes the `sorry` unavoidable: no surface name denotes a derivative,
continuity or a function type, and `change` only echoes a rate that the caller declares.

What the program does carry, exactly and with no `sorry`, is the part that is algebra once the
MVT certificate is granted: the certificate gives, for one pair a < b, a slope d = F'(c) with

    F(b) - F(a) = d (b - a),      |d| <= M,

and A12 and A13 follow from those two lines alone.  The MVT equality is passed in explicitly as
a `given` hypothesis of each such theorem, so those theorems are conditional on it.  The
certificate itself is the open obligation; it is named in the markdown beside this file and is
not replaced by a case check.

Every number is exact.  No float appears.  No new rule, no claim bent.
"""

import chemlean
from chemlean import *

FUNCTION_NAMES = (
    "derivative",
    "differentiate",
    "continuous",
    "continuous_on",
    "differentiable",
    "differentiable_on",
    "supremum",
    "sup",
    "function",
    "function_type",
)


# --------------------------------------------------------------- the open obligation, named


@theorem
def mean_value_theorem_is_the_open_obligation():
    """A11 to A13: MVT on [a,b], zero derivative gives constant, and the mean value inequality.

    The statement needs a function F, an interval, a continuity hypothesis and a derivative of
    an arbitrary function.  The proof needs the MVT certificate.  Neither exists in chemlean, so
    the row stays open and this is the whole named `sorry`, not a reduction or a case.
    """
    return sorry(
        "K7-A11-A13: for F continuous on [a,b] and C^1 on (a,b) there is c in (a,b) with "
        "F'(c) = (F(b)-F(a))/(b-a); hence a C^1 function with F' = 0 is constant, and "
        "|F(b)-F(a)| <= sup|F'| (b-a) for scalar and vector F.  chemlean has no function type, "
        "no continuity or differentiability predicate, no derivative of an arbitrary function "
        "and no supremum, so the statement cannot be written, let alone proved; the missing "
        "rule is one scalar-and-vector MVT certificate"
    )


@theorem
def there_is_no_function_or_derivative_name_to_call():
    """No name on chemlean's surface denotes a derivative, continuity, a supremum or a function."""
    surface = set(chemlean.__all__)
    return all(name not in surface for name in FUNCTION_NAMES)


@theorem
def change_echoes_a_declared_rate_and_derives_no_mean_value():
    """`change(F, [(F, d)]) == d`: the rate is what the caller declared, not a derivative.

    Declaring F' = d is assuming the slope the MVT certificate would supply; it is the circular
    step the row must not take.  `change` maps a formula to a formula along declared rates.
    """
    big_f, slope = unknown("F"), unknown("d")
    return change(big_f, [(big_f, slope)]) == slope


# ------------------------------------------------------------------ A12: zero slope is constant


@theorem
def zero_slope_gives_equal_values():
    """A12, per pair: if F(b) - F(a) = d (b - a) with d = 0, then F(b) = F(a).

    The MVT certificate supplies d = F'(c) and the equality; d = 0 is what "F' = 0 on the
    interval" gives at the witness c.  Nothing about b - a is needed when d is zero.
    """
    fa, fb, a, b, d = (unknown(n) for n in ("fa", "fb", "a", "b", "d"))
    with given(fb - fa == d * (b - a), d == 0):
        return show(fb == fa)


@theorem
def zero_slope_gives_constant():
    """A12, in the form the clock uses: the certificate at two arbitrary pairs, with d = 0,
    gives F(b) = F(a) and F(y) = F(x).

    The quantifier "for every pair" is the certificate applied once per pair, not a finite
    check; what is machine-checked is that each application yields an equal pair.
    """
    fa, fb, a, b = (unknown(n) for n in ("fa", "fb", "a", "b"))
    fx, fy, x, y = (unknown(n) for n in ("fx", "fy", "x", "y"))
    d = unknown("d")
    with given(fb - fa == d * (b - a), fy - fx == d * (y - x), d == 0):
        return show(fb == fa) and show(fy == fx)


# ----------------------------------------------------------- A13 scalar: the mean value inequality


@theorem
def scalar_mean_value_inequality():
    """A13 for scalar F: if F(b) - F(a) = d (b - a), |d| <= M and b > a, then
    |F(b) - F(a)| <= M (b - a).

    Both signs are shown, which is the absolute value:
        F(b) - F(a) = d (b - a) <= M (b - a)     since d <= M and b - a > 0,
        F(a) - F(b) = -d (b - a) <= M (b - a)    since -d <= M and b - a > 0.
    M = sup |F'| gives d = F'(c) with |d| <= M; M >= 0 is part of being a supremum of |F'|.
    """
    fa, fb, a, b, d, M = (unknown(n) for n in ("fa", "fb", "a", "b", "d", "M"))
    with given(b - a > 0, fb - fa == d * (b - a), d <= M, -d <= M, M >= 0):
        return show(fb - fa <= M * (b - a)) and show(fa - fb <= M * (b - a))


@theorem
def mean_value_inequality_of_a_declared_rate():
    """The inequality the clock extracts from A13, in the rate form a `gronwall` step uses.

    If a quantity g moves at a rate r with r <= M over a step of length L >= 0, then the change
    over that step is at most M L.  This is the same algebra as A13 with r = F'(c), but it is
    the exact shape (`rate`, `bound`, `length`) that K7-D07 and the first-exit drift pass to
    `lasts`/`gronwall`; it is checked here without them, so the algebra is not hidden behind a
    rate-propagation rule.
    """
    rise, rate, M, L = (unknown(n) for n in ("rise", "rate", "M", "L"))
    with given(L >= 0, M >= 0, rise == rate * L, rate <= M):
        return show(rise <= M * L)


# ------------------------------------------------------------- A13 vector: the norm inequality


@theorem
def vector_mean_value_inequality():
    """A13 for vector F, from the scalar certificate in the direction of the displacement.

    Let w = F(b) - F(a) and choose the unit vector u = w / |w| (when w != 0; for w = 0 the
    claim holds with equality).  Apply the *scalar* MVT certificate to t -> u.F(t): it gives
    u.w = (u.F)'(c) (b - a) = u.F'(c) (b - a) <= |u| sup |F'| (b - a) = M (b - a).  Since
    u.w = |w| >= 0, squaring gives |w|^2 <= (M (b - a))^2, which is the claim.

    The hypotheses below are exactly those lines: u is a unit vector, u.w is the (non-negative)
    length, u.w <= M L, and u.w squared is |w| squared.  The machine step is the squaring of a
    non-negative quantity bounded by M L >= 0.
    """
    w1, w2, w3 = unknown("w1"), unknown("w2"), unknown("w3")
    u1, u2, u3 = unknown("u1"), unknown("u2"), unknown("u3")
    M, L = unknown("M"), unknown("L")
    s = u1 * w1 + u2 * w2 + u3 * w3
    with given(
        M >= 0,
        L >= 0,
        u1 * u1 + u2 * u2 + u3 * u3 == 1,
        s * s == w1 * w1 + w2 * w2 + w3 * w3,
        s >= 0,
        s <= M * L,
    ):
        return show(
            w1 * w1 + w2 * w2 + w3 * w3 <= (M * L) ** 2,
            using=[(M * L - s), (M * L + s)],
        )


@theorem
def zero_vector_slope_gives_zero_displacement():
    """A12 for vector F, final step: if every component of F(y) - F(x) is zero, the vector is
    zero, so F(y) = F(x).

    Scalar A12 is applied to each component; this is the assembly.  It is included so the
    vector case of A12 is not left as an unstated join.
    """
    w1, w2, w3 = unknown("w1"), unknown("w2"), unknown("w3")
    with given(w1 == 0, w2 == 0, w3 == 0):
        return show(w1 * w1 + w2 * w2 + w3 * w3 == 0)


# Prints:
#
#     h5-mech-k7-a11: A12/A13 algebra checked; MVT itself is the named open obligation
#
@main
def main():
    print("h5-mech-k7-a11: A12/A13 algebra checked; MVT itself is the named open obligation")
