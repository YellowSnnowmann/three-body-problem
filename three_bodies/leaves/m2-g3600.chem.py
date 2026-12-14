"""Micro-obligation g3600 for child r7-soft-exclusion-impossible (consumer R7-E09).

Canonical micro-obligation g3600, serving the child r7-soft-exclusion-impossible
(child of parent R).  Exact hypotheses: m_i, m_j, G in Q; x_i, x_j in Q^2;
q_ij = |x_i - x_j|^2 in Q, q_ij > 0; r_ij > 0, r_ij^2 = q_ij;
c_ij = G m_i m_j / q_ij.  Exact conclusion: G m_i m_j / r_ij = c_ij r_ij, with
c_ij in Q.  Single step: substitute R7-E08 (1/r_ij = r_ij/q_ij); collect the
rational scalar; Q is closed under multiplication and division by q_ij != 0.

Read the conclusion as the row it serves.  Row R7-E09 rewrites the pairwise
potential coefficient G m_i m_j / r_ij as the rational scalar c_ij times the
separation r_ij, where c_ij = G m_i m_j / q_ij.  This file checks the reciprocal
substitution and the collected product.  It does not prove the potential bound,
the soft exclusion, or any dynamical fact of the child; those are the hand
analysis of R7.

What this program checks, exactly, under the stated assumptions:

  * `the_reciprocal_is_the_square_over_q` (R7-E08): under q > 0, r > 0,
    r^2 = q,  1/r = r/q.  The square relation, divided by r q, gives the
    reciprocal the micro-obligation substitutes.
  * `the_reciprocal_substitution_gives_the_product`: the same, multiplied by the
    scalar G m_i m_j, so that G m_i m_j (1/r) = G m_i m_j (r/q).
  * `the_collected_scalar_relates_to_its_factors`: with c = G m_i m_j / q,
    c q = G m_i m_j.  This is the field relation that makes c the quotient of
    the rational product by q; with q != 0 and G, m_i, m_j, q in Q it places c
    in Q.  The program proves the equality; that Q is closed under these
    operations is the arithmetic of the field Q, recorded in the .md.
  * `g3600`: under q > 0, r > 0, r^2 = q, and c = G m_i m_j / q,
    G m_i m_j / r = c r.  This is the exact conclusion of the micro-obligation.
  * `a_rational_instance_collects_exactly`: a single exact-rational instance,
    labelled a check, where every quantity is an exact fraction and the
    conclusion is evaluated exactly.  It is evidence for the rational reading,
    not a substitute for the symbolic theorem.

Every equality is chemlean's exact symbolic arithmetic, not a float.  Every
quantity is a real unknown; Q-membership of the scalar is the field closure
carried in the .md, since the language has no rational-membership predicate.

Joins by reading: none beyond the statement.  The positional antecedents
x_i, x_j in Q^2 only produce q_ij in Q, which is already a stated hypothesis at
the scalar level; they do not otherwise enter this algebra.  The only
antecedents used are q > 0, r > 0, r^2 = q, and the definition c = G m_i m_j / q.
No `sorry`, no cited source, no A06/A15/composition dependency, no float.
"""

from chemlean import *


@theorem
def the_reciprocal_is_the_square_over_q():
    """Under q > 0, r > 0, r^2 = q:  1/r = r/q  (R7-E08).

    The square relation r*r = q, divided by r q (nonzero because r > 0 and
    q > 0), gives 1/r = r/q.  This is the substitution the micro-obligation
    names; it uses only the antecedents r > 0 and r^2 = q, plus q > 0 for the
    division.
    """
    q, r = (unknown(name) for name in ("q", "r"))
    with given(q > 0, r > 0, r * r == q):
        return show(1 / r == r / q)


@theorem
def the_reciprocal_substitution_gives_the_product():
    """Under q > 0, r > 0, r^2 = q:  G m_i m_j (1/r) = G m_i m_j (r/q).

    Multiply the reciprocal substitution 1/r = r/q by the scalar G m_i m_j.
    This is the step before the scalar is collected with r; it records the
    substitution alone, with the product G m_i m_j still separate.
    """
    G, mi, mj, q, r = (unknown(name) for name in ("G", "mi", "mj", "q", "r"))
    with given(q > 0, r > 0, r * r == q):
        return show(G * mi * mj * (1 / r) == G * mi * mj * (r / q))


@theorem
def the_collected_scalar_relates_to_its_factors():
    """With c = G m_i m_j / q and q > 0:  c q = G m_i m_j.

    This is the field relation that makes c the quotient of the rational
    product G m_i m_j by q.  Since G, m_i, m_j and q are in Q and q != 0, the
    product and quotient stay in Q; the equality is what the program checks,
    and Q-closure is the arithmetic of the field recorded in the .md.
    """
    G, mi, mj, q = (unknown(name) for name in ("G", "mi", "mj", "q"))
    with given(q > 0):
        c = G * mi * mj / q
        return show(c * q == G * mi * mj)


@theorem
def g3600():
    """Under q > 0, r > 0, r^2 = q, c = G m_i m_j / q:  G m_i m_j / r = c r.

    Substitute 1/r = r/q, then collect the scalar: G m_i m_j / r =
    (G m_i m_j) (1/r) = (G m_i m_j) (r/q) = (G m_i m_j / q) r = c r.  This is
    the exact conclusion of g3600 (ledger row R7-E09).
    """
    G, mi, mj, q, r = (unknown(name) for name in ("G", "mi", "mj", "q", "r"))
    with given(q > 0, r > 0, r * r == q):
        c = G * mi * mj / q
        return show(G * mi * mj / r == c * r)


@theorem
def a_rational_instance_collects_exactly():
    """A check, not the proof: exact rationals G = 3, m_i = 2/5, m_j = 7/3,
    q = 49/25, r = 7/5 give c = 10/7 and G m_i m_j / r = c r = 2.

    Every number is exact rational, so this evaluates exactly: q = (7/5)^2 and
    r = 7/5 satisfy r^2 = q, and c = G m_i m_j / q is the exact rational 10/7.
    It confirms the collection on one rational tuple; the symbolic theorem
    `g3600` is what covers every case.
    """
    G = exact("3")
    mi = exact("2/5")
    mj = exact("7/3")
    q = exact("49/25")
    r = exact("7/5")
    c = G * mi * mj / q
    return (
        q > 0
        and r > 0
        and r * r == q
        and c == exact("10/7")
        and G * mi * mj / r == c * r
        and c * r == exact("2")
    )
