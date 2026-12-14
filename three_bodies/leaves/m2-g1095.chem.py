"""Micro-obligation g1095, consumer S2C-14 under child s2-switch-certificate-carry (parent S2).

Exact hypotheses: m1 <= m0 - c; m0 <= e - c*n.
Exact conclusion: m1 <= e - c*(n + 1).
Single step: substitute m0's bound and combine -c*n - c = -c*(n+1).

This is the additive loss arithmetic of the switch certificate: one step of the carry
chain spends `c` from the budget `e - c*n`, so after one more step the budget is
`e - c*(n + 1)`.

Joins made by reading, which no program here checks:

- None of proof.  The two antecedents are inequalities between real numbers, and the
  single step is a linear combination of them together with the distributive identity
  `c*(n + 1) = c*n + c`.  chemlean's own search checks both.
- No `sorry`, no hand join, no cited source, no A06 integral, no A15 trigonometry, no
  wave-integral composition, no float.
- The variable `n` is carried as a real number.  The obligation writes `n + 1` and the
  single step treats it as an ordinary real, so no discrete or natural-number hypothesis
  is added or needed; the claim holds for every real `n`.
"""

from chemlean import *

m0 = unknown("m0")
m1 = unknown("m1")
c = unknown("c")
n = unknown("n")
e = unknown("e")


@theorem
def the_bound_after_substituting_m0():
    """From m1 <= m0 - c and m0 <= e - c*n:  m1 <= e - c*n - c.

    The two antecedents are the two nonnegative quantities m0 - c - m1 and
    e - c*n - m0; their sum is e - c*n - c - m1, which is therefore nonnegative.
    This is the substitution of m0's bound into m1's bound.
    """
    with given(m1 <= m0 - c, m0 <= e - c * n):
        return show(m1 <= e - c * n - c)


@theorem
def the_distributive_identity():
    """For every real c and n:  c*(n + 1) == c*n + c.

    This is the second half of the single step, the combination
    -c*n - c = -c*(n + 1), read in the other direction.
    """
    return show(c * (n + 1) == c * n + c)


@theorem
def g1095():
    """Under m1 <= m0 - c and m0 <= e - c*n:  m1 <= e - c*(n + 1).

    The substituted bound gives m1 <= e - c*n - c, and c*n + c = c*(n + 1), so
    e - c*n - c = e - c*(n + 1).  This is the exact conclusion of g1095, from exactly
    the two antecedents of the micro-implication.
    """
    with given(m1 <= m0 - c, m0 <= e - c * n):
        return show(
            m1 <= e - c * (n + 1),
            using=[the_bound_after_substituting_m0(), the_distributive_identity()],
        )


@theorem
def g1095_in_the_single_step_form():
    """The same conclusion, stated with the combination written as -c*n - c.

    Under the two antecedents:  m1 <= e - c*n - c, and e - c*n - c = e - c*(n + 1).
    Showing both forms makes the single step's reading explicit.
    """
    with given(m1 <= m0 - c, m0 <= e - c * n):
        return (
            show(m1 <= e - c * n - c)
            and show(e - c * n - c == e - c * (n + 1))
            and show(m1 <= e - c * (n + 1))
        )
