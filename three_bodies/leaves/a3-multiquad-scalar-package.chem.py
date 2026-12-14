"""Standalone universal scalar identities used by leaf a3.

Joins made by reading (no program checks them):
  J1  In applications the q_ij and the coefficients produced from them are rational. The
      scalar identities themselves are over positive real unknowns and do not state rationality.
  J2  The 64 identities below are only the pairwise multiplication table for eight written
      monomials. Extending them to every finite Q-linear combination, and hence proving span
      closure, is a hand induction; it is not checked by this package.
  J3  The triple-product identities assume s23 = s12*s13 only. A general rank-two square-class
      merge has s23 = s12*s13/gcd(s12,s13)^2 and needs an additional reduction not stated here.
  J4  The wrappers in a3-multiquad-reduction.chem.py expose these same six theorem functions
      through `use`; their application to the d-form algorithm is read in that leaf.

Sources: a3-multiquad-reduction.chem.py and its md report (read); chemlean
docs/specs/language.md (read). Notes 79 and 117 were not read; nothing here rests on them.
No float, random check, assertion, or `sorry` is used.
"""

from chemlean import *


@theorem
def inverse_distance_is_a_rational_multiple_of_the_root():
    """For every q = s m^2 > 0 with r = m u and u^2 = s, 1/r = u/(m s).

    This is Section 2's formula 1/r_ij = sqrt(s_ij)/(m_ij s_ij), for every datum, not a
    grid. The squarefree property of s is not used and stays a join (a1, Section 2).
    """
    s = unknown("s", above=0)
    m = unknown("m", above=0)
    u = unknown("u", above=0)
    r = unknown("r", above=0)
    with given(
        u**2 == s,
        r == m * u,
        example=[s == 4, m == 3, u == 2, r == 6],
    ):
        return show(1 / r == u / (m * s))


@theorem
def same_class_inverse_distances_are_rational():
    """For every s, m12, m13, u > 0 with u^2 = s and r12 = m12 u, r13 = m13 u,
    (1/r12)(1/r13) = 1/(s m12 m13). This is the original merged-class claim, for all data.

    The old file checked a 7 x 5 x 5 grid. Here every positive s, m12, m13 is covered.
    """
    s = unknown("s", above=0)
    m12 = unknown("m12", above=0)
    m13 = unknown("m13", above=0)
    u = unknown("u", above=0)
    r12 = unknown("r12", above=0)
    r13 = unknown("r13", above=0)
    with given(
        u**2 == s,
        r12 == m12 * u,
        r13 == m13 * u,
        example=[s == 4, m12 == 3, m13 == 5, u == 2, r12 == 6, r13 == 10],
    ):
        return show((1 / r12) * (1 / r13) == 1 / (s * m12 * m13))


@theorem
def square_root_product_rule():
    """For every positive d, e, g, d', e' with d = g d', e = g e' and
    u^2 = d, v^2 = e, w^2 = d'e', u v = g w.

    Fact 1 of Section 3, with g = gcd(d, e). The identity needs only d e = g^2 d'e';
    it does not need g to be the gcd, so the gcd itself is not assumed here.
    """
    d = unknown("d", above=0)
    e = unknown("e", above=0)
    g = unknown("g", above=0)
    dp = unknown("dp", above=0)
    ep = unknown("ep", above=0)
    u = unknown("u", above=0)
    v = unknown("v", above=0)
    w = unknown("w", above=0)
    with given(
        d == g * dp,
        e == g * ep,
        u**2 == d,
        v**2 == e,
        w**2 == dp * ep,
        example=[d == 4, e == 9, g == 1, dp == 4, ep == 9, u == 2, v == 3, w == 6],
    ):
        return show(u * v == g * w)


def _monomial(roots, exponents):
    out = 1
    for root, e in zip(roots, exponents, strict=True):
        out = out * root**e
    return out


def _reduce_exponents(qs, exponents):
    """Write r^e as a rational (here q^floor(e/2)) times a parity monomial."""
    coefficient = 1
    parity = []
    for q, e in zip(qs, exponents, strict=True):
        coefficient = coefficient * q ** (e // 2)
        parity.append(e % 2)
    return coefficient, tuple(parity)


_MONOMIAL_EXPONENTS = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]


@theorem
def the_eight_monomials_span_is_closed_under_products():
    """Check the 64 pairwise products of eight monomials for every positive q_ij = r_ij^2.

    The eight are 1, r12, r13, r23, r12 r13, r12 r23, r13 r23, r12 r13 r23. This checks
    all 8 x 8 = 64 pairs, a complete multiplication table, so it covers every pair and is
    not a sample. Each entry uses r_ij^2 = q_ij, a rational in the application. Despite the
    historical function name, these pairwise identities alone do not check closure of the
    full Q-span under products of arbitrary finite linear combinations; that extension is J2.
    """
    qs = [unknown("q12", above=0), unknown("q13", above=0), unknown("q23", above=0)]
    roots = [unknown("r12", above=0), unknown("r13", above=0), unknown("r23", above=0)]
    with given(
        roots[0] ** 2 == qs[0],
        roots[1] ** 2 == qs[1],
        roots[2] ** 2 == qs[2],
        example=[qs[0] == 4, qs[1] == 9, qs[2] == 25, roots[0] == 2, roots[1] == 3, roots[2] == 5],
    ):
        ok = True
        for left in _MONOMIAL_EXPONENTS:
            for right in _MONOMIAL_EXPONENTS:
                exponents = tuple(left[i] + right[i] for i in range(3))
                coefficient, parity = _reduce_exponents(qs, exponents)
                target = coefficient * _monomial(roots, parity)
                ok = show(_monomial(roots, left) * _monomial(roots, right) == target) and ok
    return ok


@theorem
def triple_root_product_in_rank_two():
    """For s23 = s12*s13 only: if u1^2 = s12, u2^2 = s13, u3^2 = s23,
    then u1 u2 u3 = s23, with all six unknowns positive.

    This special triple-product relation does not cover a general rank-two merge, whose
    square-class relation is s23 = s12*s13/gcd(s12,s13)^2. That general reduction is J3.
    """
    s12 = unknown("s12", above=0)
    s13 = unknown("s13", above=0)
    s23 = unknown("s23", above=0)
    u1 = unknown("u1", above=0)
    u2 = unknown("u2", above=0)
    u3 = unknown("u3", above=0)
    with given(
        s23 == s12 * s13,
        u1**2 == s12,
        u2**2 == s13,
        u3**2 == s23,
        example=[s12 == 1, s13 == 1, s23 == 1, u1 == 1, u2 == 1, u3 == 1],
    ):
        return show(u1 * u2 * u3 == s23)


@theorem
def inverse_product_of_three_pairs_reduces_to_the_roots():
    """For every s12, s13, s23 > 0, m_ij > 0 and r_ij = m_ij u_ij,
    (1/r12)(1/r13)(1/r23) = u12 u13 u23 / (m12 m13 m23 s12 s13 s23).

    The given relations include s23 = s12*s13, so this covers only that special merge.
    Joining it with `triple_root_product_in_rank_two` makes the inverse triple product
    rational in this case. General rank-two merges divide s12*s13 by gcd(s12,s13)^2 and
    are not covered; both the algebraic join and that limitation are read joins, not checks.
    """
    s12 = unknown("s12", above=0)
    s13 = unknown("s13", above=0)
    s23 = unknown("s23", above=0)
    m12 = unknown("m12", above=0)
    m13 = unknown("m13", above=0)
    m23 = unknown("m23", above=0)
    u1 = unknown("u1", above=0)
    u2 = unknown("u2", above=0)
    u3 = unknown("u3", above=0)
    r12 = unknown("r12", above=0)
    r13 = unknown("r13", above=0)
    r23 = unknown("r23", above=0)
    with given(
        s23 == s12 * s13,
        u1**2 == s12,
        u2**2 == s13,
        u3**2 == s23,
        r12 == m12 * u1,
        r13 == m13 * u2,
        r23 == m23 * u3,
        example=[
            s12 == 1,
            s13 == 1,
            s23 == 1,
            m12 == 1,
            m13 == 1,
            m23 == 1,
            u1 == 1,
            u2 == 1,
            u3 == 1,
            r12 == 1,
            r13 == 1,
            r23 == 1,
        ],
    ):
        return show(
            (1 / r12) * (1 / r13) * (1 / r23) == u1 * u2 * u3 / (m12 * m13 * m23 * s12 * s13 * s23)
        )
