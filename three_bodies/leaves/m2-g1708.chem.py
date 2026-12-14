"""Micro-obligation g1708 (H43NF-05): the size of the radial rate is at least (m/2) p^-3.

Consumer: H43NF-05 under child `h43-herman-normal-form`.  Supplies C01, C04, C25.
Route: new (quotient form).

Exact hypotheses: p > 0, m > 0, |Wt| >= m/2, drdt = Wt/p^3.
Exact conclusion: |drdt| >= (m/2) p^-3.
Single step: |Wt/p^3| = |Wt|/p^3 >= (m/2)/p^3.

Joins made by reading, which no program here checks:

- None.  Every step is exact real algebra on the unknowns below: the absolute
  value of a quotient with a positive denominator, and multiplication of an
  inequality by the positive number 1/p^3.  There is no hand join, no cited
  source used as a step, no `sorry`, no float, and no use of A06, A15 or any
  wave-integral composition.
"""

from chemlean import *

# Cross-check encoding: p > 0 and m > 0 carried in the domains, exactly the
# two strict positivity antecedents.  Wt is an unrestricted real.
p = unknown("p", above=0)
m = unknown("m", above=0)
Wt = unknown("Wt")


@theorem
def the_size_of_the_quotient_is_the_size_over_p_cubed():
    """|Wt / p^3| = |Wt| / p^3, for every p > 0 and every real Wt.

    This is the first half of the single step: taking the absolute value of a
    quotient whose denominator p^3 is positive.
    """
    return show(abs(Wt / p**3) == abs(Wt) / p**3)


@theorem
def the_inequality_survives_dividing_by_p_cubed():
    """|Wt| >= m/2 implies |Wt|/p^3 >= (m/2)/p^3 for p > 0, and (m/2)/p^3 = (m/2) p^-3.

    This is the second half of the single step: dividing the given bound by the
    positive number p^3, and writing the result with a negative power.
    """
    with given(abs(Wt) >= m / 2):
        return show(abs(Wt) / p**3 >= (m / 2) / p**3) and show((m / 2) / p**3 == (m / 2) * p**-3)


@theorem
def the_bound_in_domain_form():
    """p > 0, m > 0, |Wt| >= m/2 and drdt = Wt/p^3 give |drdt| >= (m/2) p^-3.

    The definition drdt = Wt/p^3 is applied by substitution — the single step
    named in the obligation — so this theorem is quantified over every p, m > 0
    and every real Wt with |Wt| >= m/2.
    """
    with given(abs(Wt) >= m / 2):
        drdt = Wt / p**3
        return show(abs(drdt) >= (m / 2) * p**-3)


# The same claim as the literal implication.  All four antecedents are explicit
# unknowns in a `given`: the two strict positivity hypotheses, the size bound,
# and the defining equality for drdt.  This is a cross-check on the encoding,
# not a different or weaker claim.
p_ = unknown("p_")
m_ = unknown("m_")
Wt_ = unknown("Wt_")
drdt_ = unknown("drdt_")


@theorem
def the_bound_as_the_stated_implication():
    """p > 0, m > 0, |Wt| >= m/2, drdt = Wt/p^3  ==>  |drdt| >= (m/2) p^-3.

    The `example` names one point of the antecedent set, as chemlean asks for a
    nonlinear system of givens; it is a consistency witness, not a case and not
    an assumption of the conclusion.  The implication is proved for every point
    that satisfies the four givens.
    """
    with (
        given(p_ > 0, m_ > 0),
        given(
            abs(Wt_) >= m_ / 2,
            drdt_ == Wt_ / p_**3,
            example=[p_ == 1, m_ == 2, Wt_ == 1, drdt_ == 1],
        ),
    ):
        return show(abs(drdt_) >= (m_ / 2) * p_**-3)
