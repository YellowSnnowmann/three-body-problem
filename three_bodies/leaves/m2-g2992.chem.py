"""Micro-obligation g2992 for the consumer R7-E10 of child r7-soft-exclusion-impossible.

Canonical micro-obligation g2992, serving R7-E10 (a child row of the child
r7-soft-exclusion-impossible under parent R in LEAF_B.md).  The row is read in full from
m1-extract-r7-soft-exclusion-impossible.md (ledger row R7-E10).  Exact antecedents:

    m_i, G in Q; rational positions x_i and velocities v_i, pairwise distinct (q_ij > 0);
    T = (1/2) sum_i m_i |v_i|^2;
    E = T - sum_{i<j} G m_i m_j / r_ij;
    c_ij = G m_i m_j / q_ij.

Exact conclusion, as the ledger words it:

    T in Q and  E = E_rat + c_12 r_12 + c_13 r_13 + c_23 r_23
    with E_rat = T in Q and c_ij in Q  (so E in Q + Q r_12 + Q r_13 + Q r_23).

SINGLE STEP: each |v_i|^2 is a finite sum of rational squares, so T in Q; substitute
R7-E09 for each of the three potential terms and collect rational coefficients.

======================================================================================
A SIGN IN THE LEDGER WORDING IS WRONG, AND THIS FILE DOES NOT PRETEND OTHERWISE.
======================================================================================
R7-E09 is  G m_i m_j / r_ij = c_ij r_ij  with c_ij = +G m_i m_j / q_ij  (q_ij = r_ij^2).
Substituting it into E = T - sum_{i<j} G m_i m_j / r_ij gives

    E = T - c_12 r_12 - c_13 r_13 - c_23 r_23,

with a MINUS before each term.  The ledger row's literal "E = E_rat + c_12 r_12 + ..."
with the same positive c_ij is therefore false; the correct collected coefficients are the
signed ones d_ij = -G m_i m_j / q_ij = -c_ij.  The false literal is refuted by exact
arithmetic in `the_unsigned_c_coefficient_form_fails_at_a_rational_instance` (rational
collinear positions x_1=(0,0), x_2=(1,0), x_3=(3,0), so q_12=1, q_13=9, q_23=4; all masses 1,
G = 1, T = 0: then E = -11/6 while T + c_12 r_12 + c_13 r_13 + c_23 r_23 = +11/6).
The intended content of R7-E10 -- that E lies in the rational span Q + Q r_12 + Q r_13 +
Q r_23 -- is still true, and is what `g2992` below proves, with the signed rational
coefficients d_ij in place of the ledger's unsigned c_ij.  The sign is not weakened away:
both the corrected minus form and the counterexample to the unsigned form are stated.

======================================================================================
WHAT IS AND IS NOT MACHINE-CHECKED
======================================================================================
All arithmetic here is exact; no float and no decimal is used.  The algebraic content is
checked by chemlean's prover over real unknowns:

  * `the_gaps_are_finite_sums_of_rational_squares`: q_ij = |x_i - x_j|^2 is a finite sum
    of two squares of the (rational) coordinate differences.
  * `the_squared_speeds_are_finite_sums_of_rational_squares`: |v_i|^2 is a finite sum of
    two squares of the (rational) velocity components.
  * `the_kinetic_energy_is_a_finite_sum_of_rational_squares`: T = (1/2) sum_i m_i |v_i|^2
    collects those squares with the rational masses m_i.
  * `the_potential_terms_substitute_with_a_minus_sign`: substituting R7-E09 (which uses
    r_ij^2 = q_ij) into E = T - sum G m_i m_j / r_ij gives E = T - c_12 r_12 - c_13 r_13
    - c_23 r_23, the collected MINUS form with the antecedent c_ij = +G m_i m_j / q_ij.
  * `g2992`: with the signed collected coefficients d_ij = -G m_i m_j / q_ij, the literal
    "+" shape E = T + d_12 r_12 + d_13 r_13 + d_23 r_23 holds, so E is T plus rational
    multiples of r_12, r_13, r_23.
  * `the_unsigned_c_coefficient_form_fails_at_a_rational_instance`: the exact
    rational-realizable counterexample above, which refutes the ledger's unsigned "+ c_ij"
    wording.

One step is NOT decided by any chemlean rule, and is the file's single reading join:
chemlean has no predicate "x is in Q", so the membership statements "T in Q", "q_ij in Q",
"c_ij in Q", "d_ij in Q" are not expressible as claims.  They are supplied by the
antecedents themselves (the masses, G, the positions and velocities are given to be
rational) together with the closure of Q under the finitely many sums, products and
divisions by the nonzero q_ij that the displayed expressions use.  That closure is the
standard field axiom; it is not a `sorry`, it is not cited, and it is not a composition
with another leaf, but it is a reading, not a chemlean proof.  This leaf therefore does
not self-declare strict closure.  See the companion m2-g2992.md, "Joins made by reading".

No `sorry`, no cited source, no A06 definite integral, no A15 trigonometry, no
wave-integral composition, and no float is used.  No hypothesis is the desired conclusion.
"""

from chemlean import *

# The rational data, symbolic.  They represent arbitrary rational inputs; chemlean has no
# rational domain, so the "in Q" typing is carried by the antecedents and the closure
# reading described above, while the algebra below is checked for all real values.
G, m1, m2, m3 = (unknown(n) for n in ("G", "m1", "m2", "m3"))
x1x, x1y, x2x, x2y, x3x, x3y = (unknown(n) for n in ("x1x", "x1y", "x2x", "x2y", "x3x", "x3y"))
v1x, v1y, v2x, v2y, v3x, v3y = (unknown(n) for n in ("v1x", "v1y", "v2x", "v2y", "v3x", "v3y"))

# q_ij = |x_i - x_j|^2 > 0 (pairwise distinct) and r_ij > 0 with r_ij^2 = q_ij are the
# squared and plain pair distances of the r7 setting; both are positive, so every division
# below is defined.
q12, q13, q23 = (unknown(n, above=0) for n in ("q12", "q13", "q23"))
r12, r13, r23 = (unknown(n, above=0) for n in ("r12", "r13", "r23"))

# The squared speeds s_i = |v_i|^2, the kinetic energy T, the potential sum, the energy E.
s1, s2, s3 = (unknown(n) for n in ("s1", "s2", "s3"))
T, E = unknown("T"), unknown("E")

# c_ij is the antecedent coefficient +G m_i m_j / q_ij; d_ij is the collected, signed one.
c12, c13, c23 = (unknown(n) for n in ("c12", "c13", "c23"))
d12, d13, d23 = (unknown(n) for n in ("d12", "d13", "d23"))

# The expressions of the micro-obligation, written once so every theorem uses the same ones.
GAP12 = (x1x - x2x) ** 2 + (x1y - x2y) ** 2
GAP13 = (x1x - x3x) ** 2 + (x1y - x3y) ** 2
GAP23 = (x2x - x3x) ** 2 + (x2y - x3y) ** 2
SPEED1 = v1x**2 + v1y**2
SPEED2 = v2x**2 + v2y**2
SPEED3 = v3x**2 + v3y**2
KINETIC = (1 / 2) * (m1 * SPEED1 + m2 * SPEED2 + m3 * SPEED3)
POTENTIAL = G * m1 * m2 / r12 + G * m1 * m3 / r13 + G * m2 * m3 / r23


@theorem
def the_gaps_are_finite_sums_of_rational_squares():
    """q_ij = |x_i - x_j|^2 is a finite sum of rational squares of coordinate gaps.

    q_12, q_13, q_23 are the squared pair distances, so each is the sum of the squares of
    the two coordinate differences.  With rational positions x_i, this exhibits q_ij as a
    finite sum of rational squares, hence rational; it is the first antecedent fact behind
    "c_ij in Q".  It assumes only the defining equalities of the q_ij.
    """
    with given(q12 == GAP12, q13 == GAP13, q23 == GAP23):
        return show(q12 == GAP12) and show(q13 == GAP13) and show(q23 == GAP23)


@theorem
def the_squared_speeds_are_finite_sums_of_rational_squares():
    """|v_i|^2 is a finite sum of rational squares of the velocity components.

    Each s_i = |v_i|^2 is v_ix^2 + v_iy^2.  With rational velocities this is a finite sum
    of rational squares, which is the phrase the single step uses for the kinetic energy.
    """
    with given(s1 == SPEED1, s2 == SPEED2, s3 == SPEED3):
        return show(s1 == SPEED1) and show(s2 == SPEED2) and show(s3 == SPEED3)


@theorem
def the_kinetic_energy_is_a_finite_sum_of_rational_squares():
    """T = (1/2) sum_i m_i |v_i|^2 is a finite sum of rational squares weighted by m_i.

    Substituting the squared speeds into T collects them with the masses m_i:
    T = (1/2)(m_1 (v_1x^2 + v_1y^2) + m_2 (v_2x^2 + v_2y^2) + m_3 (v_3x^2 + v_3y^2)).
    With rational masses and velocities, every coefficient and every square is rational, so
    T is rational.  This is the "so T in Q" half of the single step, carried structurally.
    """
    with given(
        s1 == SPEED1,
        s2 == SPEED2,
        s3 == SPEED3,
        (1 / 2) * (m1 * s1 + m2 * s2 + m3 * s3) == T,
    ):
        return show(T == KINETIC)


@theorem
def the_potential_terms_substitute_with_a_minus_sign():
    """R7-E09 into E = T - sum_{i<j} G m_i m_j / r_ij gives the collected MINUS form.

    R7-E09 is G m_i m_j / r_ij = c_ij r_ij with c_ij = +G m_i m_j / q_ij and r_ij^2 = q_ij.
    Substituting the three terms and collecting the antecedent rational coefficients gives

        E = T - c_12 r_12 - c_13 r_13 - c_23 r_23.

    This records the sign of the collected coefficients correctly: each one is -c_ij, not
    +c_ij.  The row's literal unsigned "+c_ij" form is false and is refuted below.
    """
    with given(
        r12**2 == q12,
        r13**2 == q13,
        r23**2 == q23,
        c12 == G * m1 * m2 / q12,
        c13 == G * m1 * m3 / q13,
        c23 == G * m2 * m3 / q23,
        E == T - POTENTIAL,
    ):
        return show(T - c12 * r12 - c13 * r13 - c23 * r23 == E)


@theorem
def g2992():
    """The energy as the rational part T plus rational multiples of the three distances.

    With the collected SIGNED coefficients d_ij = -G m_i m_j / q_ij (which are rational
    when G, m_i, m_j, q_ij are, and q_ij is nonzero), substituting R7-E09 into
    E = T - sum_{i<j} G m_i m_j / r_ij gives

        E = T + d_12 r_12 + d_13 r_13 + d_23 r_23.

    This is the exact "+"-shaped conclusion of R7-E10 with the correctly signed rational
    coefficients in place of the row's unsigned c_ij.  Since E_rat = T is rational and each
    d_ij is rational, E lies in Q + Q r_12 + Q r_13 + Q r_23, which is the row's intended
    conclusion.  The rationality of T, the d_ij and the r_ij^2 = q_ij is the antecedent
    typing plus the field closure described in the module docstring; it is not a chemlean
    predicate, so no strict closure is claimed.
    """
    with given(
        r12**2 == q12,
        r13**2 == q13,
        r23**2 == q23,
        d12 == -G * m1 * m2 / q12,
        d13 == -G * m1 * m3 / q13,
        d23 == -G * m2 * m3 / q23,
        E == T - POTENTIAL,
    ):
        return show(T + d12 * r12 + d13 * r13 + d23 * r23 == E)


@theorem
def the_unsigned_c_coefficient_form_fails_at_a_rational_instance():
    """The row's literal unsigned "+ c_ij r_ij" form is false, refuted by a valid instance.

    The instance is rational-realizable, so it meets the row's antecedents: take rational
    planar positions x_1 = (0, 0), x_2 = (1, 0), x_3 = (3, 0), which are pairwise distinct;
    velocities all zero, so T = 0; masses 1 and G = 1 (all rational).  Then

        q_12 = |x_1 - x_2|^2 = 1,  q_13 = |x_1 - x_3|^2 = 9,  q_23 = |x_2 - x_3|^2 = 4,
        r_12 = 1,  r_13 = 3,  r_23 = 2,       (positive rational roots of the q_ij)
        c_12 = 1,  c_13 = 1/9,  c_23 = 1/4.

    Hence E = T - (1/r_12 + 1/r_13 + 1/r_23) = -(1 + 1/3 + 1/2) = -11/6, while the row's
    literal right side T + c_12 r_12 + c_13 r_13 + c_23 r_23 = 1 + 1/3 + 1/2 = +11/6.
    These differ, so the unsigned form is false on an honest rational instance.  Every
    number is exact; the theorem rests on nothing but its own exact constants.

    The earlier unit-distance version (q_ij = 1) was not rational-realizable: an
    equilateral triangle has irrational area and so cannot have rational planar vertices.
    Collinear rational positions avoid that and supply the same sign refutation.
    """
    zero, one, three = exact("0"), exact("1"), exact("3")
    # Rational planar positions, collinear: x_1 = (0,0), x_2 = (1,0), x_3 = (3,0).
    x1x, x1y = zero, zero
    x2x, x2y = one, zero
    x3x, x3y = three, zero
    gap12 = (x1x - x2x) ** 2 + (x1y - x2y) ** 2
    gap13 = (x1x - x3x) ** 2 + (x1y - x3y) ** 2
    gap23 = (x2x - x3x) ** 2 + (x2y - x3y) ** 2
    # Positive rational roots of the gaps: r_12 = 1, r_13 = 3, r_23 = 2.
    r12, r13, r23 = one, three, exact("2")
    # Masses and G all 1, so c_ij = G m_i m_j / q_ij = 1 / q_ij.
    c12, c13, c23 = one / gap12, one / gap13, one / gap23
    energy = zero - (one / r12 + one / r13 + one / r23)
    plus_form = zero + c12 * r12 + c13 * r13 + c23 * r23
    return (
        show(gap12 == one)
        and show(gap13 == exact("9"))
        and show(gap23 == exact("4"))
        and show(gap12 > zero and gap13 > zero and gap23 > zero)
        and show(r12**2 == gap12)
        and show(r13**2 == gap13)
        and show(r23**2 == gap23)
        and show(energy == exact("-11/6"))
        and show(plus_form == exact("11/6"))
        and show(plus_form > energy)
    )
