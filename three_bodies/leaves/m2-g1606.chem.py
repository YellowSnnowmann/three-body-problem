"""Micro-obligation g1606: the integral saturation is monotone in the target set.

Consumer A7E-02, child `a7-section-propagation` of parent A.  The task text gives the exact
hypotheses and conclusion:

    Omega_1, Omega_2 subsets of R^k with Omega_1 inside Omega_2;
    Omega*_i = { c : for all y in Sigma, I(y) = c implies y in Omega_i }, for i = 1, 2.
    Conclusion: Omega*_1 is inside Omega*_2.
    Single step: y in Omega_1 implies y in Omega_2; a universal implication weakens when its
    matrix weakens.

The same row is A7E-02 in three_bodies/leaves/m1-extract-a7-section-propagation.md (line 62,
read).  The ledger named in the task is undefined, so that extraction row is the statement
used; it matches the task text word for word.

How the claim is carried.  chemlean has no set or predicate type, so the universal implication
is carried pointwise by indicators, as in the sibling leaves m2-g1207 and m2-g0138.  Fix an
arbitrary section point y in Sigma (an `unknown` is arbitrary, so the theorem is about every
point) and an arbitrary c.  Let

    mu  be the indicator of "I(y) = c"          (1 when I(y) = c, 0 otherwise),
    a1  be the indicator of "y in Omega_1",
    a2  be the indicator of "y in Omega_2".

Then, at this point,

    Omega_1 inside Omega_2   is   a1 <= a2                 (the inclusion, pointwise)
    c in Omega*_1            is   mu <= a1                 (mu = 1 forces a1 = 1, pointwise)
    c in Omega*_2            is   mu <= a2                 (the conclusion, pointwise)

The core theorem proves `mu <= a2` from exactly the two inequalities `mu <= a1` and
`a1 <= a2`.  Since y and c were arbitrary, that is the universal statement for every point of
Sigma and every c, hence Omega*_1 inside Omega*_2.  The passage from the pointwise bounds to
the universally quantified definitions is the representation choice named above, not an extra
mathematical hypothesis; it is written down here so a reviewer can see it and is not hidden in
a `given`.  The desired conclusion `mu <= a2` is not among the givens anywhere.

JOINS MADE BY READING: none beyond the indicator representation choice stated above.  No
source is used, no float, no sorry, no A06 (definite integral), no A15 (trigonometry), no
wave-integral composition, and no dependency on another leaf.  The Boolean laws
`mu * (1 - mu) = 0` and so on are what it means for a number to be an indicator of a set; they
are not extra premises about Omega_1 or Omega_2.  Every case is covered: the two core
inequalities are proved for arbitrary reals, and a finite truth-table check walks all 2^3
indicator triples and all 2^9 patterns on a three-point Sigma.
"""

from chemlean import *

mu, a1, a2 = (unknown(name) for name in ("mu", "a1", "a2"))


@theorem
def g1606_universal_implication_weakens_when_its_matrix_weakens():
    """The micro-obligation, pointwise: `mu <= a1` and `a1 <= a2` give `mu <= a2`.

    `mu` is the indicator of `I(y) = c`; `a1` is the indicator of `y in Omega_1`; `a2` is the
    indicator of `y in Omega_2`.  `a1 <= a2` is `Omega_1 inside Omega_2` at the arbitrary point
    `y`; `mu <= a1` is `c in Omega*_1` at that point; `mu <= a2` is `c in Omega*_2`.

    The two givens are exactly the antecedents of the micro-implication in their pointwise
    form.  The single step is transitivity of `<=`: `mu <= a1 <= a2`.  Because `y` and `c`
    are arbitrary, the pointwise statement is the universal one over Sigma and over c.  This
    is proved for every real `mu, a1, a2`, which contains the indicator case.
    """
    with given(mu <= a1, a1 <= a2):
        return show(mu <= a2)


@theorem
def g1606_the_indicators_satisfy_the_antecedents_and_conclusion():
    """The same claim with the indicator laws carried, so the model is self-contained.

    `mu`, `a1`, `a2` are each 0 or 1 (the Boolean law `i * (1 - i) = 0`); `a1 <= a2` is the
    inclusion and `mu <= a1` is membership in Omega*_1.  Under those the conclusion `mu <= a2`
    follows.  The Boolean laws are the encoding of "is an indicator", the same for every set,
    not additional hypotheses about Omega_1 or Omega_2.
    """
    with given(
        mu * (1 - mu) == 0,
        a1 * (1 - a1) == 0,
        a2 * (1 - a2) == 0,
        mu <= a1,
        a1 <= a2,
    ):
        return show(mu <= a2)


@theorem
def g1606_every_boolean_case_is_covered():
    """Check (not the proof): all 2^3 truth assignments of (mu, a1, a2).

    Four of the eight assignments satisfy both antecedents; the conclusion holds on every one
    of them.  The core theorem above is the proof for all reals; this walk confirms that the
    Boolean reading misses no case.  `seen == 4` counts the antecedent-satisfying triples.
    """
    seen = 0
    for m in (0, 1):
        for x in (0, 1):
            for yv in (0, 1):
                if x <= yv and m <= x:
                    seen += 1
                    if not m <= yv:
                        return False
    return seen == 4


@theorem
def g1606_every_pattern_on_a_three_point_section_is_covered():
    """Check (not the proof): the universal quantifier over Sigma on a finite section.

    A three-point Sigma has 3 * 3 = 9 indicator bits, so 2^9 = 512 patterns.  For each pattern
    require the inclusion `a1_j <= a2_j` and membership `mu_j <= a1_j` at every point j; the
    conclusion `mu_j <= a2_j` must then hold at every point.  There are 4^3 = 64
    antecedent-satisfying patterns, one factor 4 per point.  This walks every one; the proof
    for an arbitrary (including infinite) Sigma is the arbitrary-point theorem above, which
    this finite walk can only corroborate.
    """
    seen = 0
    for mask in range(1 << 9):
        inclusion = True
        membership = True
        conclusion = True
        for j in range(3):
            m = (mask >> (3 * j)) & 1
            x = (mask >> (3 * j + 1)) & 1
            yv = (mask >> (3 * j + 2)) & 1
            if not x <= yv:
                inclusion = False
            if not m <= x:
                membership = False
            if not m <= yv:
                conclusion = False
        if inclusion and membership:
            seen += 1
            if not conclusion:
                return False
    return seen == 4**3


@theorem
def g1606_the_antecedents_are_consistent():
    """Non-vacuity: an explicit indicator triple meets both antecedents and the conclusion.

    Take `mu = a1 = a2 = 1`: the point is in Omega_1 (hence Omega_2) and `I(y) = c` holds.
    The triple satisfies the Boolean laws, `mu <= a1`, `a1 <= a2` and `mu <= a2`, so the
    implication is not true only because its hypotheses are unsatisfiable.
    """
    m = exact("1")
    x = exact("1")
    yv = exact("1")
    return (
        m * (1 - m) == 0
        and x * (1 - x) == 0
        and yv * (1 - yv) == 0
        and m <= x
        and x <= yv
        and m <= yv
    )


@theorem
def g1606_the_inclusion_hypothesis_is_load_bearing():
    """Check: without `Omega_1 inside Omega_2` the conclusion can fail.

    Take `mu = 1` (so `I(y) = c`), `a1 = 1` (so `y in Omega_1`) and `a2 = 0` (so
    `y not in Omega_2`).  Then `mu <= a1` holds but `a1 <= a2` fails, and the conclusion
    `mu <= a2` fails.  So the inclusion premise is genuinely used and the conclusion is not
    already implied by the membership premise alone.
    """
    m = exact("1")
    x = exact("1")
    yv = exact("0")
    return m <= x and not x <= yv and not m <= yv
