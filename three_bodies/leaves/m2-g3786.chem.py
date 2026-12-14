"""Micro-obligation g3786: the part of a polynomial below order k is bounded by x^k.

Consumer H72-18 under child `H72`.  The ledger entry of g3786 is undefined; the row is
H72-18 of `m1-extract-h72.md`.  Its exact hypotheses are

    0 < x <= 1,  fixed real a_0, ..., a_l,
    P(x) = sum_{j=0}^{l} a_j x^j,  Q(x) = sum_{j=0}^{k-1} a_j x^j,
    |P(x)| <= A x^(l-2),  l - 2 >= k,

and its exact conclusion is

    |Q(x)| <= (A + sum_{j=k}^{l} |a_j|) x^k.

The single step: write `P = Q + tail`, subtract, apply the triangle inequality, apply
H72-17 to the tail, and use `x^(l-2) <= x^k`.

That claim is a schema over the two integers k and l.  chemlean has no symbolic exponent
and no sum whose length is a variable, so the schema cannot be stated as a program; it is
D-SCHEMA-4 in the ledger, outside the prover's fragment.  This program does NOT prove the
schema and makes no reading join from the concrete instances below to it.  It proves four
concrete instances.  The ledger names (k, l) = (3, 5) and (5, 7), where l - 2 = k, so the
comparison x^(l-2) <= x^k is an equality.  It also proves (3, 6) and (5, 8), where
l - 2 > k, so that comparison is strict and is what carries the proof; the coefficients
are free real unknowns and 0 < x <= 1 is the only input.  The general statement for
arbitrary k and l remains open in the companion file `m2-g3786.md`.

Joins made by reading (no program checks them): none.  The program proves each concrete
implication on its own and does not join any of them to the schema; the schema is reported
open, not joined.  No source is used, no float is used, there is no definite integral
(A06), no trigonometry (A15), and no wave-integral composition.  No `sorry`.
"""

from chemlean import *

# A generic fact used to chain the triangle inequality: |u| = |(u + v) - v| <= |u + v| + |v|.
# It is stated once, for two unknowns, and placed at the concrete sums below with `.where`.
u = unknown("u")
v = unknown("v")


@theorem
def one_part_is_at_most_the_whole_plus_the_rest():
    """|u| <= |u + v| + |v| for all reals u and v."""
    return show(abs(u) <= abs(u + v) + abs(v))


x = unknown("x")
A = unknown("A")
a0, a1, a2, a3, a4, a5, a6, a7, a8 = (
    unknown(name) for name in ("a0", "a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8")
)

t3 = a3 * x**3
t4 = a4 * x**4
t5 = a5 * x**5
t6 = a6 * x**6
t7 = a7 * x**7
t8 = a8 * x**8
Q_3 = a0 + a1 * x + a2 * x**2
Q_5 = a0 + a1 * x + a2 * x**2 + a3 * x**3 + a4 * x**4
P_5 = Q_3 + t3 + t4 + t5
P_6 = Q_3 + t3 + t4 + t5 + t6
P_7 = Q_5 + t5 + t6 + t7
P_8 = Q_5 + t5 + t6 + t7 + t8

b3 = abs(a3) * x**3
b4 = abs(a4) * x**3
b5 = abs(a5) * x**3
b6_3 = abs(a6) * x**3
b5_5 = abs(a5) * x**5
b6_5 = abs(a6) * x**5
b7_5 = abs(a7) * x**5
b8_5 = abs(a8) * x**5

S_3_5 = abs(a3) + abs(a4) + abs(a5)
S_3_6 = S_3_5 + abs(a6)
S_5_7 = abs(a5) + abs(a6) + abs(a7)
S_5_8 = S_5_7 + abs(a8)


# ---------------------------------------------------------------------------------------------
# (k, l) = (3, 5).  P_5 = sum_{j=0}^{5} a_j x^j, Q_3 = sum_{j=0}^{2} a_j x^j,
# tail = a_3 x^3 + a_4 x^4 + a_5 x^5, and l - 2 = 3 = k.
# ---------------------------------------------------------------------------------------------


@theorem
def h72_17_the_tail_at_l_5_k_3():
    """|a_3 x^3 + a_4 x^4 + a_5 x^5| <= (|a_3| + |a_4| + |a_5|) x^3, given 0 < x <= 1.

    The triangle inequality splits the tail into its three monomials, and each monomial is
    bounded by its coefficient times x^3: for j = 3 this is equality, and for j = 4, 5 it
    uses x^j <= x^3, which holds because 0 < x <= 1 and j >= 3.
    """
    with given(x > 0, x <= 1):
        return show(
            abs(t3 + t4 + t5) <= S_3_5 * x**3,
            using=[
                abs(t3 + t4 + t5) <= abs(t3 + t4) + abs(t5),
                abs(t3 + t4) <= abs(t3) + abs(t4),
                abs(t3) <= b3,
                abs(t4) <= b4,
                abs(t5) <= b5,
            ],
        )


@theorem
def g3786_at_l_5_k_3():
    """|Q_3| <= (A + S_3_5) x^3, given |P_5| <= A x^3 and 0 < x <= 1.

    Here l - 2 = 3 = k, so the comparison x^(l-2) <= x^k is an equality.  The two
    polynomials are written out, so `P_5 = Q_3 + tail` is the identity used in the proof.
    `Q_3 = P_5 - tail` gives, by the triangle inequality in the form above,
    |Q_3| <= |P_5| + |tail|.  The hypothesis bounds |P_5| by A x^3, and H72-17 bounds the
    tail by (|a_3| + |a_4| + |a_5|) x^3.  Adding the two bounds gives the conclusion.  The
    tail bound is re-proved here from the same elementary facts, so this theorem does not
    depend on the separate `h72_17` theorem.
    """
    with given(abs(P_5) <= A * x**3, x > 0, x <= 1):
        return show(
            abs(Q_3) <= (A + S_3_5) * x**3,
            using=[
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_3), (v, t3)]),
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_3 + t3), (v, t4)]),
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_3 + t3 + t4), (v, t5)]),
                abs(t3) <= b3,
                abs(t4) <= b4,
                abs(t5) <= b5,
            ],
        )


# ---------------------------------------------------------------------------------------------
# (k, l) = (3, 6).  P_6 = sum_{j=0}^{6} a_j x^j, Q_3 = sum_{j=0}^{2} a_j x^j,
# tail = a_3 x^3 + ... + a_6 x^6, and l - 2 = 4 > 3 = k.  This is the strict case: the
# hypothesis is |P_6| <= A x^4 and the step to x^3 uses x^4 <= x^3 from 0 < x <= 1.
# ---------------------------------------------------------------------------------------------


@theorem
def h72_17_the_tail_at_l_6_k_3():
    """|a_3 x^3 + ... + a_6 x^6| <= (|a_3| + ... + |a_6|) x^3, given 0 < x <= 1."""
    with given(x > 0, x <= 1):
        return show(
            abs(t3 + t4 + t5 + t6) <= S_3_6 * x**3,
            using=[
                abs(t3 + t4 + t5 + t6) <= abs(t3 + t4 + t5) + abs(t6),
                abs(t3 + t4 + t5) <= abs(t3 + t4) + abs(t5),
                abs(t3 + t4) <= abs(t3) + abs(t4),
                abs(t3) <= b3,
                abs(t4) <= b4,
                abs(t5) <= b5,
                abs(t6) <= b6_3,
            ],
        )


@theorem
def g3786_at_l_6_k_3():
    """|Q_3| <= (A + S_3_6) x^3, given |P_6| <= A x^4 and 0 < x <= 1.

    Here l - 2 = 4 > 3 = k.  After the triangle inequality gives |Q_3| <= |P_6| + |tail|,
    the hypothesis bounds |P_6| by A x^4, and x^4 <= x^3 because 0 < x <= 1; since the
    hypothesis forces A >= 0 (|P_6| >= 0 and x^4 > 0), A x^4 <= A x^3.  H72-17 bounds the
    tail by (|a_3| + ... + |a_6|) x^3.  This exercises the strict comparison that the
    instances with l - 2 = k leave at equality.
    """
    with given(abs(P_6) <= A * x**4, x > 0, x <= 1):
        return show(
            abs(Q_3) <= (A + S_3_6) * x**3,
            using=[
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_3), (v, t3)]),
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_3 + t3), (v, t4)]),
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_3 + t3 + t4), (v, t5)]),
                one_part_is_at_most_the_whole_plus_the_rest.where(
                    [(u, Q_3 + t3 + t4 + t5), (v, t6)]
                ),
                abs(t3) <= b3,
                abs(t4) <= b4,
                abs(t5) <= b5,
                abs(t6) <= b6_3,
            ],
        )


# ---------------------------------------------------------------------------------------------
# (k, l) = (5, 7).  P_7 = sum_{j=0}^{7} a_j x^j, Q_5 = sum_{j=0}^{4} a_j x^j,
# tail = a_5 x^5 + a_6 x^6 + a_7 x^7, and l - 2 = 5 = k.
# ---------------------------------------------------------------------------------------------


@theorem
def h72_17_the_tail_at_l_7_k_5():
    """|a_5 x^5 + a_6 x^6 + a_7 x^7| <= (|a_5| + |a_6| + |a_7|) x^5, given 0 < x <= 1."""
    with given(x > 0, x <= 1):
        return show(
            abs(t5 + t6 + t7) <= S_5_7 * x**5,
            using=[
                abs(t5 + t6 + t7) <= abs(t5 + t6) + abs(t7),
                abs(t5 + t6) <= abs(t5) + abs(t6),
                abs(t5) <= b5_5,
                abs(t6) <= b6_5,
                abs(t7) <= b7_5,
            ],
        )


@theorem
def g3786_at_l_7_k_5():
    """|Q_5| <= (A + S_5_7) x^5, given |P_7| <= A x^5 and 0 < x <= 1.

    Here l - 2 = 5 = k, so x^(l-2) <= x^k is an equality.  The same step as the (3, 5)
    instance, one order higher: `Q_5 = P_7 - tail`, the triangle inequality gives
    |Q_5| <= |P_7| + |tail|, and the hypothesis and H72-17 bound each part.
    """
    with given(abs(P_7) <= A * x**5, x > 0, x <= 1):
        return show(
            abs(Q_5) <= (A + S_5_7) * x**5,
            using=[
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_5), (v, t5)]),
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_5 + t5), (v, t6)]),
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_5 + t5 + t6), (v, t7)]),
                abs(t5) <= b5_5,
                abs(t6) <= b6_5,
                abs(t7) <= b7_5,
            ],
        )


# ---------------------------------------------------------------------------------------------
# (k, l) = (5, 8).  P_8 = sum_{j=0}^{8} a_j x^j, Q_5 = sum_{j=0}^{4} a_j x^j,
# tail = a_5 x^5 + ... + a_8 x^8, and l - 2 = 6 > 5 = k.  The strict case one order higher.
# ---------------------------------------------------------------------------------------------


@theorem
def h72_17_the_tail_at_l_8_k_5():
    """|a_5 x^5 + ... + a_8 x^8| <= (|a_5| + ... + |a_8|) x^5, given 0 < x <= 1."""
    with given(x > 0, x <= 1):
        return show(
            abs(t5 + t6 + t7 + t8) <= S_5_8 * x**5,
            using=[
                abs(t5 + t6 + t7 + t8) <= abs(t5 + t6 + t7) + abs(t8),
                abs(t5 + t6 + t7) <= abs(t5 + t6) + abs(t7),
                abs(t5 + t6) <= abs(t5) + abs(t6),
                abs(t5) <= b5_5,
                abs(t6) <= b6_5,
                abs(t7) <= b7_5,
                abs(t8) <= b8_5,
            ],
        )


@theorem
def g3786_at_l_8_k_5():
    """|Q_5| <= (A + S_5_8) x^5, given |P_8| <= A x^6 and 0 < x <= 1.

    Here l - 2 = 6 > 5 = k.  As in the (3, 6) instance, |P_8| <= A x^6 and x^6 <= x^5,
    with A >= 0 forced by the hypothesis, give the strict step A x^6 <= A x^5; H72-17
    bounds the tail.
    """
    with given(abs(P_8) <= A * x**6, x > 0, x <= 1):
        return show(
            abs(Q_5) <= (A + S_5_8) * x**5,
            using=[
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_5), (v, t5)]),
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_5 + t5), (v, t6)]),
                one_part_is_at_most_the_whole_plus_the_rest.where([(u, Q_5 + t5 + t6), (v, t7)]),
                one_part_is_at_most_the_whole_plus_the_rest.where(
                    [(u, Q_5 + t5 + t6 + t7), (v, t8)]
                ),
                abs(t5) <= b5_5,
                abs(t6) <= b6_5,
                abs(t7) <= b7_5,
                abs(t8) <= b8_5,
            ],
        )
