"""Micro-obligation g2675 for consumer A7E-11 (child a7-section-propagation).

Exact hypotheses: a rational interval [a, b]; rationals r and s with s != 0.
Exact conclusion: a+r, b+r, a*r, b*r, a/s, b/s are rational, and any order comparison
between them is decided.
Single step: Q is a field closed under +, -, * and division by a nonzero element, and is
totally ordered.

HOW "RATIONAL" IS CARRIED.  chemlean's arithmetic is exact rational arithmetic on concrete
data, but it has no rational sort and no integrality predicate: an `unknown` is a real.  So
each rational is carried the standard way, as a quotient of an integer representative by a
positive integer denominator, exactly as in m2-g1341:

    a = A / qa,   b = B / qb,   r = R / qr,   s = S / qs,
    qa, qb, qr, qs > 0,   S != 0.

`a <= b` is the endpoint order of the rational interval [a, b].  It is part of the stated
hypothesis and is never used: every identity and every comparison below holds for all a, b,
so the arithmetic does not depend on the interval being nonempty.

The denominators are positive by the representation of a rational (n/d with d != 0, both
signs flipped if d < 0).  `S != 0` is the representation of `s != 0` with qs > 0: an integer
representative of a nonzero rational over a positive denominator is nonzero, and conversely.
It is needed syntactically because the division checker does not chain s = S/qs to S != 0.
No rational s is excluded and no extra case is admitted: s = S/qs with qs > 0 is nonzero
exactly when S is nonzero.

The six values are written over one common positive denominator

    D = qa * qb * qr * S * S.

The numerators are integer expressions in the integer representatives (sums and products of
A, B, R, S and the denominators qa, qb, qr, qs):

    a + r = qb S^2 (A qr + R qa) / D
    b + r = qa S^2 (B qr + R qb) / D
    a * r = A R qb S^2 / D
    b * r = B R qa S^2 / D
    a / s = A qs qb qr S / D
    b / s = B qs qa qr S / D

Each identity and D > 0 is machine-checked in `g2675`.  The program does
not check the tags "A, B, R, S, qa, qb, qr, qs are integers": the language has no integer
sort.  It checks the algebraic identities and the positivity of D, which are what the field
closure of Q gives; integrality enters only through reading the representatives as integers.
This encoding limit is stated plainly in m2-g2675.md, not hidden.

HOW "DECIDED" IS CARRIED.  All six share the positive denominator D, so comparing any two of
them is comparing their exact numerators.  `common_denominator_order_is_decided` proves, for
arbitrary reals P1, P2, Den, V1, V2 with Den > 0 and V1 Den = P1, V2 Den = P2, the trichotomy:
P1 < P2 gives V1 < V2, P1 > P2 gives V1 > V2, and otherwise P1 = P2 and V1 = V2.  The three
tests exhaust every case by the total order of exact arithmetic.  The three direction lemmas
below carry the branches one at a time.

Each of the fifteen unordered pairs of the six values has its own theorem,
`order_<first>_against_<second>_is_decided`.  It takes the common-denominator identities of the
pair and one sign of the numerator difference, and shows the corresponding comparison of the
actual values by instantiating a direction lemma through `.where(...)`.  The three sign cases
are the three blocks of the theorem, and they are the antecedent cases of the pair.  For the
pairs that run the other way when s < 0, the sign of s is taken first by an `if`, so the
representation of 1/s has a known sign; both paths are checked.  So every comparison between
any two of the six values is decided by a checked instance, not by prose.

JOINS MADE BY READING (no program checks them): none of mathematical content.  The two
definitional readings are (1) a rational is an integer quotient over a positive denominator,
and (2) exact comparison of two integer expressions is the primitive total order.  No source
is cited, no float is used, no other leaf is composed, and there is no A06 integral, no A15
trigonometry, no wave-integral composition, and no `sorry`.
"""

from chemlean import *

# The integer representatives and positive denominators of a = A/qa, b = B/qb, r = R/qr,
# s = S/qs.  Positivity of the four denominators is given below, not asserted here.
A = unknown("A")
B = unknown("B")
R = unknown("R")
S = unknown("S")
qa = unknown("qa")
qb = unknown("qb")
qr = unknown("qr")
qs = unknown("qs")

# The four rational values themselves.  They are linked to the representatives by `given`.
a = unknown("a")
b = unknown("b")
r = unknown("r")
s = unknown("s")


def common_d():
    """D = qa qb qr S^2, the common positive denominator of the six values."""
    return qa * qb * qr * S * S


def n_a_plus_r():
    """Numerator of a+r over D: qb S^2 (A qr + R qa)."""
    return qb * S * S * (A * qr + R * qa)


def n_b_plus_r():
    """Numerator of b+r over D: qa S^2 (B qr + R qb)."""
    return qa * S * S * (B * qr + R * qb)


def n_a_times_r():
    """Numerator of a*r over D: A R qb S^2."""
    return A * R * qb * S * S


def n_b_times_r():
    """Numerator of b*r over D: B R qa S^2."""
    return B * R * qa * S * S


def n_a_over_s():
    """Numerator of a/s over D: A qs qb qr S."""
    return A * qs * qb * qr * S


def n_b_over_s():
    """Numerator of b/s over D: B qs qa qr S."""
    return B * qs * qa * qr * S


# --- 1. The six combinations are quotients over one positive denominator --------------------


@theorem
def common_denominator_is_positive():
    """qa, qb, qr > 0 and S != 0 give D = qa qb qr S^2 > 0.

    D is the common denominator of all six values.  S != 0 is the representative form of
    s != 0 (with qs > 0), so S^2 > 0.
    """
    with given(qa > 0, qb > 0, qr > 0, S != 0):
        return show(common_d() > 0)


@theorem
def a_plus_r_is_its_fraction():
    """a = A/qa and r = R/qr give a + r = qb S^2 (A qr + R qa) / D, a rational.

    The numerator is an integer expression and D > 0 is the common denominator.
    """
    with given(qa > 0, qb > 0, qr > 0, S != 0), given(a == A / qa, r == R / qr):
        return show(a + r == n_a_plus_r() / common_d())


@theorem
def b_plus_r_is_its_fraction():
    """b = B/qb and r = R/qr give b + r = qa S^2 (B qr + R qb) / D, a rational."""
    with given(qa > 0, qb > 0, qr > 0, S != 0), given(b == B / qb, r == R / qr):
        return show(b + r == n_b_plus_r() / common_d())


@theorem
def a_times_r_is_its_fraction():
    """a = A/qa and r = R/qr give a r = A R qb S^2 / D, a rational."""
    with given(qa > 0, qb > 0, qr > 0, S != 0), given(a == A / qa, r == R / qr):
        return show(a * r == n_a_times_r() / common_d())


@theorem
def b_times_r_is_its_fraction():
    """b = B/qb and r = R/qr give b r = B R qa S^2 / D, a rational."""
    with given(qa > 0, qb > 0, qr > 0, S != 0), given(b == B / qb, r == R / qr):
        return show(b * r == n_b_times_r() / common_d())


@theorem
def a_over_s_is_its_fraction():
    """a = A/qa, s = S/qs, qs > 0, s != 0 give a / s = A qs qb qr S / D, a rational.

    a/s = A qs/(qa S); multiplying numerator and denominator by qb qr S gives the common D.
    The hypothesis s != 0 is exactly the antecedent, and S != 0 is its numerator form; without
    it the quotient would be undefined and D would be zero.
    """
    with (
        given(qa > 0, qb > 0, qr > 0, qs > 0, S != 0, s != 0),
        given(a == A / qa, s == S / qs),
    ):
        return show(a / s == n_a_over_s() / common_d())


@theorem
def b_over_s_is_its_fraction():
    """b = B/qb, s = S/qs, qs > 0, s != 0 give b / s = B qs qa qr S / D, a rational."""
    with (
        given(qa > 0, qb > 0, qr > 0, qs > 0, S != 0, s != 0),
        given(b == B / qb, s == S / qs),
    ):
        return show(b / s == n_b_over_s() / common_d())


@theorem
def g2675():
    """The micro-obligation's rationality half, with exactly its antecedents.

    Hypotheses: a, b, r, s rational with positive denominators, s != 0 (as S != 0 with
    qs > 0), and the interval order a <= b.  Conclusion: D > 0 and the six values are the
    fractions above over D, so each is rational and in the common-denominator form
    V = P/D that the comparison lemma consumes.

    a <= b is the endpoint order of the rational interval and is not used by any identity; it
    is carried because it is part of the stated hypothesis.  No conclusion is assumed: the six
    identities are derived from a = A/qa, b = B/qb, r = R/qr, s = S/qs.
    """
    with (
        given(qa > 0, qb > 0, qr > 0, qs > 0, S != 0, s != 0),
        given(
            a == A / qa,
            b == B / qb,
            r == R / qr,
            s == S / qs,
            a <= b,
            example=[
                A == 1,
                B == 2,
                R == 3,
                S == 1,
                qa == 1,
                qb == 1,
                qr == 1,
                qs == 1,
                a == 1,
                b == 2,
                r == 3,
                s == 1,
            ],
        ),
    ):
        return (
            show(common_d() > 0)
            and show(a + r == n_a_plus_r() / common_d())
            and show(b + r == n_b_plus_r() / common_d())
            and show(a * r == n_a_times_r() / common_d())
            and show(b * r == n_b_times_r() / common_d())
            and show(a / s == n_a_over_s() / common_d())
            and show(b / s == n_b_over_s() / common_d())
        )


# --- 2. Order comparisons over one positive denominator are decided ---------------------------

# The reduction.  P1 and P2 are the exact numerators of two values over the same positive
# denominator Den; V1 and V2 are the values, V * Den = P.  The three tests P1 < P2, P1 > P2
# and "neither" (which is P1 = P2) exhaust every case by the total order of exact arithmetic.
P1 = unknown("P1")
P2 = unknown("P2")
Den = unknown("Den")
V1 = unknown("V1")
V2 = unknown("V2")


@theorem
def common_denominator_order_is_decided():
    """For every Den > 0 and V1 Den = P1, V2 Den = P2, the order of V1 and V2 is decided.

    The exact test is the sign of P1 - P2: P1 < P2 gives V1 < V2; P1 > P2 gives V1 > V2;
    otherwise P1 = P2 and V1 = V2.  The three branches exhaust all cases, so every order
    comparison (<, =, >, and hence <= and >=) is decided.  No outcome is assumed in advance.
    """
    with given(Den > 0), given(V1 * Den == P1, V2 * Den == P2):
        if P1 < P2:
            return show(V1 < V2)
        if P1 > P2:
            return show(V1 > V2)
        return show(V1 == V2)


@theorem
def below_over_a_positive_denominator():
    """Den > 0, V1 Den = P1, V2 Den = P2 and P1 < P2 give V1 < V2.

    The branch of the trichotomy that the sign P1 < P2 selects.
    """
    with given(Den > 0), given(V1 * Den == P1, V2 * Den == P2, P1 < P2):
        return show(V1 < V2, using=[common_denominator_order_is_decided.where([])])


@theorem
def above_over_a_positive_denominator():
    """Den > 0, V1 Den = P1, V2 Den = P2 and P1 > P2 give V1 > V2."""
    with given(Den > 0), given(V1 * Den == P1, V2 * Den == P2, P1 > P2):
        return show(V1 > V2, using=[common_denominator_order_is_decided.where([])])


@theorem
def equal_over_a_positive_denominator():
    """Den > 0, V1 Den = P1, V2 Den = P2 and P1 = P2 give V1 = V2."""
    with given(Den > 0), given(V1 * Den == P1, V2 * Den == P2, P1 == P2):
        return show(V1 == V2, using=[common_denominator_order_is_decided.where([])])


# The obligation's antecedents as claims: the four positive denominators, s != 0, and the four
# representations, written by multiplication because qa, qb, qr, qs > 0.  The order theorems
# below take exactly these, so each is an instance with the stated hypotheses and no other.
ANTECEDENTS = [
    qa > 0,
    qb > 0,
    qr > 0,
    qs > 0,
    S != 0,
    s != 0,
    a * qa == A,
    b * qb == B,
    r * qr == R,
    s * qs == S,
    a <= b,
]

# One model of the antecedents, for `given` to know the hypotheses are not empty.
_BASE_CASE = [
    A == 1,
    B == 2,
    R == 3,
    S == 1,
    qa == 1,
    qb == 1,
    qr == 1,
    qs == 1,
    a == 1,
    b == 2,
    r == 3,
    s == 1,
]


def _common_denominator_facts(left, left_numerator, right, right_numerator):
    """The two common-denominator identities of a pair, and D > 0, as claims."""
    return [
        left * common_d() == left_numerator,
        right * common_d() == right_numerator,
        common_d() > 0,
    ]


def _pair_placements(left, left_numerator, right, right_numerator):
    """The formulas that put the reduction in for one pair: P1, P2, Den, V1 and V2."""
    return [
        (P1, left_numerator),
        (P2, right_numerator),
        (Den, common_d()),
        (V1, left),
        (V2, right),
    ]


def _hbelow(left, left_numerator, right, right_numerator):
    """The reduction at one pair, for the case where the left numerator is below the right."""
    return below_over_a_positive_denominator.where(
        _pair_placements(left, left_numerator, right, right_numerator)
    )


def _habove(left, left_numerator, right, right_numerator):
    """The reduction at one pair, for the case where the left numerator is above the right."""
    return above_over_a_positive_denominator.where(
        _pair_placements(left, left_numerator, right, right_numerator)
    )


def _hequal(left, left_numerator, right, right_numerator):
    """The reduction at one pair, for the case where the two numerators are equal."""
    return equal_over_a_positive_denominator.where(
        _pair_placements(left, left_numerator, right, right_numerator)
    )


def _case(a0, b0, r0, sign):
    """A model of the antecedents with qa = qb = qr = qs = 1 and S = s = sign."""
    return [
        A - a0 == 0,
        B - b0 == 0,
        R - r0 == 0,
        S - sign == 0,
        qa - 1 == 0,
        qb - 1 == 0,
        qr - 1 == 0,
        qs - 1 == 0,
        a - a0 == 0,
        b - b0 == 0,
        r - r0 == 0,
        s - sign == 0,
    ]


@theorem
def order_a_plus_r_against_b_plus_r_is_decided():
    """The order between a + r and b + r is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.

    Here n_a_plus_r() is at most n_b_plus_r(), as a <= b, so the two values can never stand
    the other way; that is `the_plus_r_values_never_stand_the_other_way` below.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        with given(
            *_common_denominator_facts(a + r, n_a_plus_r(), b + r, n_b_plus_r()),
            n_a_plus_r() < n_b_plus_r(),
            example=_case(0, 1, -10, 1),
        ):
            below = show(a + r < b + r, using=[_hbelow(a + r, n_a_plus_r(), b + r, n_b_plus_r())])
        with given(
            *_common_denominator_facts(a + r, n_a_plus_r(), b + r, n_b_plus_r()),
            n_a_plus_r() == n_b_plus_r(),
            example=_case(0, 0, -10, 1),
        ):
            same = show(a + r == b + r, using=[_hequal(a + r, n_a_plus_r(), b + r, n_b_plus_r())])
    return below and same


@theorem
def order_a_plus_r_against_a_times_r_is_decided():
    """The order between a + r and a * r is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        with given(
            *_common_denominator_facts(a + r, n_a_plus_r(), a * r, n_a_times_r()),
            n_a_plus_r() < n_a_times_r(),
            example=_case(0, 0, -10, 1),
        ):
            below = show(a + r < a * r, using=[_hbelow(a + r, n_a_plus_r(), a * r, n_a_times_r())])
        with given(
            *_common_denominator_facts(a + r, n_a_plus_r(), a * r, n_a_times_r()),
            n_a_plus_r() == n_a_times_r(),
            example=_case(0, 0, 0, 1),
        ):
            same = show(a + r == a * r, using=[_hequal(a + r, n_a_plus_r(), a * r, n_a_times_r())])
        with given(
            *_common_denominator_facts(a + r, n_a_plus_r(), a * r, n_a_times_r()),
            n_a_plus_r() > n_a_times_r(),
            example=_case(0, 0, 1, 1),
        ):
            above = show(a + r > a * r, using=[_habove(a + r, n_a_plus_r(), a * r, n_a_times_r())])
    return below and same and above


@theorem
def order_a_plus_r_against_b_times_r_is_decided():
    """The order between a + r and b * r is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        with given(
            *_common_denominator_facts(a + r, n_a_plus_r(), b * r, n_b_times_r()),
            n_a_plus_r() < n_b_times_r(),
            example=_case(0, 0, -10, 1),
        ):
            below = show(a + r < b * r, using=[_hbelow(a + r, n_a_plus_r(), b * r, n_b_times_r())])
        with given(
            *_common_denominator_facts(a + r, n_a_plus_r(), b * r, n_b_times_r()),
            n_a_plus_r() == n_b_times_r(),
            example=_case(0, 0, 0, 1),
        ):
            same = show(a + r == b * r, using=[_hequal(a + r, n_a_plus_r(), b * r, n_b_times_r())])
        with given(
            *_common_denominator_facts(a + r, n_a_plus_r(), b * r, n_b_times_r()),
            n_a_plus_r() > n_b_times_r(),
            example=_case(0, 0, 1, 1),
        ):
            above = show(a + r > b * r, using=[_habove(a + r, n_a_plus_r(), b * r, n_b_times_r())])
    return below and same and above


@theorem
def order_a_plus_r_against_a_over_s_is_decided():
    """The order between a + r and a / s is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.

    The two cases s > 0 and s <= 0 (with s != 0, so s < 0) are taken first, as the
    representation of 1/s depends on the sign of s; each case then covers every sign of the
    numerator difference.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        if s > 0:
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), a / s, n_a_over_s()),
                n_a_plus_r() < n_a_over_s(),
                example=_case(0, 0, -10, 1),
            ):
                below = show(
                    a + r < a / s, using=[_hbelow(a + r, n_a_plus_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), a / s, n_a_over_s()),
                n_a_plus_r() == n_a_over_s(),
                example=_case(0, 0, 0, 1),
            ):
                same = show(
                    a + r == a / s, using=[_hequal(a + r, n_a_plus_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), a / s, n_a_over_s()),
                n_a_plus_r() > n_a_over_s(),
                example=_case(0, 0, 1, 1),
            ):
                above = show(
                    a + r > a / s, using=[_habove(a + r, n_a_plus_r(), a / s, n_a_over_s())]
                )
            return below and same and above
        else:
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), a / s, n_a_over_s()),
                n_a_plus_r() < n_a_over_s(),
                example=_case(0, 0, -10, -1),
            ):
                below = show(
                    a + r < a / s, using=[_hbelow(a + r, n_a_plus_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), a / s, n_a_over_s()),
                n_a_plus_r() == n_a_over_s(),
                example=_case(0, 0, 0, -1),
            ):
                same = show(
                    a + r == a / s, using=[_hequal(a + r, n_a_plus_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), a / s, n_a_over_s()),
                n_a_plus_r() > n_a_over_s(),
                example=_case(0, 0, 1, -1),
            ):
                above = show(
                    a + r > a / s, using=[_habove(a + r, n_a_plus_r(), a / s, n_a_over_s())]
                )
            return below and same and above


@theorem
def order_a_plus_r_against_b_over_s_is_decided():
    """The order between a + r and b / s is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.

    The two cases s > 0 and s <= 0 (with s != 0, so s < 0) are taken first, as the
    representation of 1/s depends on the sign of s; each case then covers every sign of the
    numerator difference.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        if s > 0:
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), b / s, n_b_over_s()),
                n_a_plus_r() < n_b_over_s(),
                example=_case(0, 0, -10, 1),
            ):
                below = show(
                    a + r < b / s, using=[_hbelow(a + r, n_a_plus_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), b / s, n_b_over_s()),
                n_a_plus_r() == n_b_over_s(),
                example=_case(0, 0, 0, 1),
            ):
                same = show(
                    a + r == b / s, using=[_hequal(a + r, n_a_plus_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), b / s, n_b_over_s()),
                n_a_plus_r() > n_b_over_s(),
                example=_case(0, 0, 1, 1),
            ):
                above = show(
                    a + r > b / s, using=[_habove(a + r, n_a_plus_r(), b / s, n_b_over_s())]
                )
            return below and same and above
        else:
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), b / s, n_b_over_s()),
                n_a_plus_r() < n_b_over_s(),
                example=_case(0, 0, -10, -1),
            ):
                below = show(
                    a + r < b / s, using=[_hbelow(a + r, n_a_plus_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), b / s, n_b_over_s()),
                n_a_plus_r() == n_b_over_s(),
                example=_case(0, 0, 0, -1),
            ):
                same = show(
                    a + r == b / s, using=[_hequal(a + r, n_a_plus_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(a + r, n_a_plus_r(), b / s, n_b_over_s()),
                n_a_plus_r() > n_b_over_s(),
                example=_case(0, 0, 1, -1),
            ):
                above = show(
                    a + r > b / s, using=[_habove(a + r, n_a_plus_r(), b / s, n_b_over_s())]
                )
            return below and same and above


@theorem
def order_b_plus_r_against_a_times_r_is_decided():
    """The order between b + r and a * r is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        with given(
            *_common_denominator_facts(b + r, n_b_plus_r(), a * r, n_a_times_r()),
            n_b_plus_r() < n_a_times_r(),
            example=_case(0, 0, -10, 1),
        ):
            below = show(b + r < a * r, using=[_hbelow(b + r, n_b_plus_r(), a * r, n_a_times_r())])
        with given(
            *_common_denominator_facts(b + r, n_b_plus_r(), a * r, n_a_times_r()),
            n_b_plus_r() == n_a_times_r(),
            example=_case(0, 0, 0, 1),
        ):
            same = show(b + r == a * r, using=[_hequal(b + r, n_b_plus_r(), a * r, n_a_times_r())])
        with given(
            *_common_denominator_facts(b + r, n_b_plus_r(), a * r, n_a_times_r()),
            n_b_plus_r() > n_a_times_r(),
            example=_case(0, 0, 1, 1),
        ):
            above = show(b + r > a * r, using=[_habove(b + r, n_b_plus_r(), a * r, n_a_times_r())])
    return below and same and above


@theorem
def order_b_plus_r_against_b_times_r_is_decided():
    """The order between b + r and b * r is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        with given(
            *_common_denominator_facts(b + r, n_b_plus_r(), b * r, n_b_times_r()),
            n_b_plus_r() < n_b_times_r(),
            example=_case(0, 0, -10, 1),
        ):
            below = show(b + r < b * r, using=[_hbelow(b + r, n_b_plus_r(), b * r, n_b_times_r())])
        with given(
            *_common_denominator_facts(b + r, n_b_plus_r(), b * r, n_b_times_r()),
            n_b_plus_r() == n_b_times_r(),
            example=_case(0, 0, 0, 1),
        ):
            same = show(b + r == b * r, using=[_hequal(b + r, n_b_plus_r(), b * r, n_b_times_r())])
        with given(
            *_common_denominator_facts(b + r, n_b_plus_r(), b * r, n_b_times_r()),
            n_b_plus_r() > n_b_times_r(),
            example=_case(0, 0, 1, 1),
        ):
            above = show(b + r > b * r, using=[_habove(b + r, n_b_plus_r(), b * r, n_b_times_r())])
    return below and same and above


@theorem
def order_b_plus_r_against_a_over_s_is_decided():
    """The order between b + r and a / s is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.

    The two cases s > 0 and s <= 0 (with s != 0, so s < 0) are taken first, as the
    representation of 1/s depends on the sign of s; each case then covers every sign of the
    numerator difference.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        if s > 0:
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), a / s, n_a_over_s()),
                n_b_plus_r() < n_a_over_s(),
                example=_case(0, 0, -10, 1),
            ):
                below = show(
                    b + r < a / s, using=[_hbelow(b + r, n_b_plus_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), a / s, n_a_over_s()),
                n_b_plus_r() == n_a_over_s(),
                example=_case(0, 0, 0, 1),
            ):
                same = show(
                    b + r == a / s, using=[_hequal(b + r, n_b_plus_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), a / s, n_a_over_s()),
                n_b_plus_r() > n_a_over_s(),
                example=_case(0, 0, 1, 1),
            ):
                above = show(
                    b + r > a / s, using=[_habove(b + r, n_b_plus_r(), a / s, n_a_over_s())]
                )
            return below and same and above
        else:
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), a / s, n_a_over_s()),
                n_b_plus_r() < n_a_over_s(),
                example=_case(0, 0, -10, -1),
            ):
                below = show(
                    b + r < a / s, using=[_hbelow(b + r, n_b_plus_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), a / s, n_a_over_s()),
                n_b_plus_r() == n_a_over_s(),
                example=_case(0, 0, 0, -1),
            ):
                same = show(
                    b + r == a / s, using=[_hequal(b + r, n_b_plus_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), a / s, n_a_over_s()),
                n_b_plus_r() > n_a_over_s(),
                example=_case(0, 0, 1, -1),
            ):
                above = show(
                    b + r > a / s, using=[_habove(b + r, n_b_plus_r(), a / s, n_a_over_s())]
                )
            return below and same and above


@theorem
def order_b_plus_r_against_b_over_s_is_decided():
    """The order between b + r and b / s is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.

    The two cases s > 0 and s <= 0 (with s != 0, so s < 0) are taken first, as the
    representation of 1/s depends on the sign of s; each case then covers every sign of the
    numerator difference.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        if s > 0:
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), b / s, n_b_over_s()),
                n_b_plus_r() < n_b_over_s(),
                example=_case(0, 0, -10, 1),
            ):
                below = show(
                    b + r < b / s, using=[_hbelow(b + r, n_b_plus_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), b / s, n_b_over_s()),
                n_b_plus_r() == n_b_over_s(),
                example=_case(0, 0, 0, 1),
            ):
                same = show(
                    b + r == b / s, using=[_hequal(b + r, n_b_plus_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), b / s, n_b_over_s()),
                n_b_plus_r() > n_b_over_s(),
                example=_case(0, 0, 1, 1),
            ):
                above = show(
                    b + r > b / s, using=[_habove(b + r, n_b_plus_r(), b / s, n_b_over_s())]
                )
            return below and same and above
        else:
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), b / s, n_b_over_s()),
                n_b_plus_r() < n_b_over_s(),
                example=_case(0, 0, -10, -1),
            ):
                below = show(
                    b + r < b / s, using=[_hbelow(b + r, n_b_plus_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), b / s, n_b_over_s()),
                n_b_plus_r() == n_b_over_s(),
                example=_case(0, 0, 0, -1),
            ):
                same = show(
                    b + r == b / s, using=[_hequal(b + r, n_b_plus_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(b + r, n_b_plus_r(), b / s, n_b_over_s()),
                n_b_plus_r() > n_b_over_s(),
                example=_case(0, 0, 1, -1),
            ):
                above = show(
                    b + r > b / s, using=[_habove(b + r, n_b_plus_r(), b / s, n_b_over_s())]
                )
            return below and same and above


@theorem
def order_a_times_r_against_b_times_r_is_decided():
    """The order between a * r and b * r is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        with given(
            *_common_denominator_facts(a * r, n_a_times_r(), b * r, n_b_times_r()),
            n_a_times_r() < n_b_times_r(),
            example=_case(0, 1, 1, 1),
        ):
            below = show(a * r < b * r, using=[_hbelow(a * r, n_a_times_r(), b * r, n_b_times_r())])
        with given(
            *_common_denominator_facts(a * r, n_a_times_r(), b * r, n_b_times_r()),
            n_a_times_r() == n_b_times_r(),
            example=_case(0, 0, -10, 1),
        ):
            same = show(a * r == b * r, using=[_hequal(a * r, n_a_times_r(), b * r, n_b_times_r())])
        with given(
            *_common_denominator_facts(a * r, n_a_times_r(), b * r, n_b_times_r()),
            n_a_times_r() > n_b_times_r(),
            example=_case(0, 1, -10, 1),
        ):
            above = show(a * r > b * r, using=[_habove(a * r, n_a_times_r(), b * r, n_b_times_r())])
    return below and same and above


@theorem
def order_a_times_r_against_a_over_s_is_decided():
    """The order between a * r and a / s is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.

    The two cases s > 0 and s <= 0 (with s != 0, so s < 0) are taken first, as the
    representation of 1/s depends on the sign of s; each case then covers every sign of the
    numerator difference.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        if s > 0:
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), a / s, n_a_over_s()),
                n_a_times_r() < n_a_over_s(),
                example=_case(1, 1, -10, 1),
            ):
                below = show(
                    a * r < a / s, using=[_hbelow(a * r, n_a_times_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), a / s, n_a_over_s()),
                n_a_times_r() == n_a_over_s(),
                example=_case(0, 0, -10, 1),
            ):
                same = show(
                    a * r == a / s, using=[_hequal(a * r, n_a_times_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), a / s, n_a_over_s()),
                n_a_times_r() > n_a_over_s(),
                example=_case(1, 1, 2, 1),
            ):
                above = show(
                    a * r > a / s, using=[_habove(a * r, n_a_times_r(), a / s, n_a_over_s())]
                )
            return below and same and above
        else:
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), a / s, n_a_over_s()),
                n_a_times_r() < n_a_over_s(),
                example=_case(1, 1, -10, -1),
            ):
                below = show(
                    a * r < a / s, using=[_hbelow(a * r, n_a_times_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), a / s, n_a_over_s()),
                n_a_times_r() == n_a_over_s(),
                example=_case(0, 0, -10, -1),
            ):
                same = show(
                    a * r == a / s, using=[_hequal(a * r, n_a_times_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), a / s, n_a_over_s()),
                n_a_times_r() > n_a_over_s(),
                example=_case(1, 1, 0, -1),
            ):
                above = show(
                    a * r > a / s, using=[_habove(a * r, n_a_times_r(), a / s, n_a_over_s())]
                )
            return below and same and above


@theorem
def order_a_times_r_against_b_over_s_is_decided():
    """The order between a * r and b / s is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.

    The two cases s > 0 and s <= 0 (with s != 0, so s < 0) are taken first, as the
    representation of 1/s depends on the sign of s; each case then covers every sign of the
    numerator difference.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        if s > 0:
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), b / s, n_b_over_s()),
                n_a_times_r() < n_b_over_s(),
                example=_case(0, 1, -10, 1),
            ):
                below = show(
                    a * r < b / s, using=[_hbelow(a * r, n_a_times_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), b / s, n_b_over_s()),
                n_a_times_r() == n_b_over_s(),
                example=_case(0, 0, -10, 1),
            ):
                same = show(
                    a * r == b / s, using=[_hequal(a * r, n_a_times_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), b / s, n_b_over_s()),
                n_a_times_r() > n_b_over_s(),
                example=_case(1, 1, 2, 1),
            ):
                above = show(
                    a * r > b / s, using=[_habove(a * r, n_a_times_r(), b / s, n_b_over_s())]
                )
            return below and same and above
        else:
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), b / s, n_b_over_s()),
                n_a_times_r() < n_b_over_s(),
                example=_case(1, 1, -10, -1),
            ):
                below = show(
                    a * r < b / s, using=[_hbelow(a * r, n_a_times_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), b / s, n_b_over_s()),
                n_a_times_r() == n_b_over_s(),
                example=_case(0, 0, -10, -1),
            ):
                same = show(
                    a * r == b / s, using=[_hequal(a * r, n_a_times_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(a * r, n_a_times_r(), b / s, n_b_over_s()),
                n_a_times_r() > n_b_over_s(),
                example=_case(0, 1, -10, -1),
            ):
                above = show(
                    a * r > b / s, using=[_habove(a * r, n_a_times_r(), b / s, n_b_over_s())]
                )
            return below and same and above


@theorem
def order_b_times_r_against_a_over_s_is_decided():
    """The order between b * r and a / s is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.

    The two cases s > 0 and s <= 0 (with s != 0, so s < 0) are taken first, as the
    representation of 1/s depends on the sign of s; each case then covers every sign of the
    numerator difference.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        if s > 0:
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), a / s, n_a_over_s()),
                n_b_times_r() < n_a_over_s(),
                example=_case(0, 1, -10, 1),
            ):
                below = show(
                    b * r < a / s, using=[_hbelow(b * r, n_b_times_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), a / s, n_a_over_s()),
                n_b_times_r() == n_a_over_s(),
                example=_case(0, 0, -10, 1),
            ):
                same = show(
                    b * r == a / s, using=[_hequal(b * r, n_b_times_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), a / s, n_a_over_s()),
                n_b_times_r() > n_a_over_s(),
                example=_case(0, 1, 1, 1),
            ):
                above = show(
                    b * r > a / s, using=[_habove(b * r, n_b_times_r(), a / s, n_a_over_s())]
                )
            return below and same and above
        else:
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), a / s, n_a_over_s()),
                n_b_times_r() < n_a_over_s(),
                example=_case(0, 1, -10, -1),
            ):
                below = show(
                    b * r < a / s, using=[_hbelow(b * r, n_b_times_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), a / s, n_a_over_s()),
                n_b_times_r() == n_a_over_s(),
                example=_case(0, 0, -10, -1),
            ):
                same = show(
                    b * r == a / s, using=[_hequal(b * r, n_b_times_r(), a / s, n_a_over_s())]
                )
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), a / s, n_a_over_s()),
                n_b_times_r() > n_a_over_s(),
                example=_case(0, 1, 1, -1),
            ):
                above = show(
                    b * r > a / s, using=[_habove(b * r, n_b_times_r(), a / s, n_a_over_s())]
                )
            return below and same and above


@theorem
def order_b_times_r_against_b_over_s_is_decided():
    """The order between b * r and b / s is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.

    The two cases s > 0 and s <= 0 (with s != 0, so s < 0) are taken first, as the
    representation of 1/s depends on the sign of s; each case then covers every sign of the
    numerator difference.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        if s > 0:
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), b / s, n_b_over_s()),
                n_b_times_r() < n_b_over_s(),
                example=_case(0, 1, -10, 1),
            ):
                below = show(
                    b * r < b / s, using=[_hbelow(b * r, n_b_times_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), b / s, n_b_over_s()),
                n_b_times_r() == n_b_over_s(),
                example=_case(0, 0, -10, 1),
            ):
                same = show(
                    b * r == b / s, using=[_hequal(b * r, n_b_times_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), b / s, n_b_over_s()),
                n_b_times_r() > n_b_over_s(),
                example=_case(0, 1, 2, 1),
            ):
                above = show(
                    b * r > b / s, using=[_habove(b * r, n_b_times_r(), b / s, n_b_over_s())]
                )
            return below and same and above
        else:
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), b / s, n_b_over_s()),
                n_b_times_r() < n_b_over_s(),
                example=_case(0, 1, -10, -1),
            ):
                below = show(
                    b * r < b / s, using=[_hbelow(b * r, n_b_times_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), b / s, n_b_over_s()),
                n_b_times_r() == n_b_over_s(),
                example=_case(0, 0, -10, -1),
            ):
                same = show(
                    b * r == b / s, using=[_hequal(b * r, n_b_times_r(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(b * r, n_b_times_r(), b / s, n_b_over_s()),
                n_b_times_r() > n_b_over_s(),
                example=_case(0, 1, 0, -1),
            ):
                above = show(
                    b * r > b / s, using=[_habove(b * r, n_b_times_r(), b / s, n_b_over_s())]
                )
            return below and same and above


@theorem
def order_a_over_s_against_b_over_s_is_decided():
    """The order between a / s and b / s is decided by their exact numerators.

    With the antecedents of g2675, each possible sign of the numerator difference is carried
    by the corresponding order of the two values, through the checked reductions over the
    common positive denominator D.

    The two cases s > 0 and s <= 0 (with s != 0, so s < 0) are taken first, as the
    representation of 1/s depends on the sign of s; each case then covers every sign of the
    numerator difference.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        if s > 0:
            with given(
                *_common_denominator_facts(a / s, n_a_over_s(), b / s, n_b_over_s()),
                n_a_over_s() < n_b_over_s(),
                example=_case(0, 1, -10, 1),
            ):
                below = show(
                    a / s < b / s, using=[_hbelow(a / s, n_a_over_s(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(a / s, n_a_over_s(), b / s, n_b_over_s()),
                n_a_over_s() == n_b_over_s(),
                example=_case(0, 0, -10, 1),
            ):
                same = show(
                    a / s == b / s, using=[_hequal(a / s, n_a_over_s(), b / s, n_b_over_s())]
                )
            the_rest_never_happens = show(n_a_over_s() <= n_b_over_s())
            return below and same and the_rest_never_happens
        else:
            with given(
                *_common_denominator_facts(a / s, n_a_over_s(), b / s, n_b_over_s()),
                n_a_over_s() > n_b_over_s(),
                example=_case(0, 1, -10, -1),
            ):
                above = show(
                    a / s > b / s, using=[_habove(a / s, n_a_over_s(), b / s, n_b_over_s())]
                )
            with given(
                *_common_denominator_facts(a / s, n_a_over_s(), b / s, n_b_over_s()),
                n_a_over_s() == n_b_over_s(),
                example=_case(0, 0, -10, -1),
            ):
                same = show(
                    a / s == b / s, using=[_hequal(a / s, n_a_over_s(), b / s, n_b_over_s())]
                )
            the_rest_never_happens = show(n_a_over_s() >= n_b_over_s())
            return above and same and the_rest_never_happens


@theorem
def the_plus_r_values_never_stand_the_other_way():
    """n_a_plus_r() is at most n_b_plus_r(), because a <= b and the denominators are positive.

    n_b_plus_r() - n_a_plus_r() = S^2 qr qa qb (b - a) >= 0.  So for this pair the > case
    cannot arise, and the two remaining cases decide its order.
    """
    with given(*ANTECEDENTS, example=_BASE_CASE):
        return show(n_a_plus_r() <= n_b_plus_r())


# --- 3. Controls: the hypotheses are load bearing, and the antecedents have a model ----------


@theorem
def dropping_s_nonzero_makes_the_common_denominator_zero():
    """If S = 0 then D = qa qb qr S^2 = 0, so the common denominator fails.

    S = 0 is the representative form of s = 0 (with qs > 0).  This is why s != 0 is the
    load-bearing hypothesis for division by s: without it a/s is undefined and there is no
    positive common denominator.  It also shows S != 0 is not removable.
    """
    with given(qa > 0, qb > 0, qr > 0), given(S == 0):
        return show(common_d() == 0)


@theorem
def the_antecedents_have_a_model():
    """Non-vacuity: a = 1, b = 2, r = 3, s = 1 over positive denominators meets every antecedent.

    The representatives are A = 1, B = 2, R = 3, S = 1, qa = qb = qr = qs = 1.  Then a <= b,
    s != 0, and the six values are 1+3 = 4, 2+3 = 5, 1*3 = 3, 2*3 = 6, 1/1 = 1, 2/1 = 2, all
    rational.  So the implication is not true only because nothing meets its hypotheses.
    """
    with (
        given(qa > 0, qb > 0, qr > 0, qs > 0, S != 0, s != 0),
        given(
            a == 1,
            b == 2,
            r == 3,
            s == 1,
            a <= b,
            example=[
                qa == 1,
                qb == 1,
                qr == 1,
                qs == 1,
                S == 1,
                s == 1,
                a == 1,
                b == 2,
                r == 3,
            ],
        ),
    ):
        return (
            show(a + r == 4)
            and show(b + r == 5)
            and show(a * r == 3)
            and show(b * r == 6)
            and show(a / s == 1)
            and show(b / s == 2)
        )


@theorem
def an_exact_instance_decides_the_order():
    """A concrete rational instance decides order comparisons in both outcomes.

    a = 1, b = 2, r = 1/2, s = 1/3:  a*r = 1/2, b*s = 2/3, so a*r < b*s; and a+r = 3/2,
    a/s = 3, so a+r < a/s.  Both are exact rational comparisons, decided by exact arithmetic.
    """
    a0 = exact("1")
    b0 = exact("2")
    r0 = exact("1/2")
    s0 = exact("1/3")
    return (
        a0 * r0 == exact("1/2")
        and b0 * s0 == exact("2/3")
        and a0 * r0 < b0 * s0
        and a0 + r0 == exact("3/2")
        and a0 / s0 == exact("3")
        and a0 + r0 < a0 / s0
    )
