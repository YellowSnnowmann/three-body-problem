"""Micro-obligation g2351 for consumer H43NF-09 (child h43-herman-normal-form).

Exact hypotheses: s, g, n are real, n is an integer, and

    n <= s - g < n + 1,    r0 = s - g - n.

Exact conclusion: 0 <= r0 < 1.

Single step: subtract n from both halves of the two-sided bound.  From n <= s - g,
subtracting the same real n from both sides gives 0 <= (s - g) - n = r0.  From
s - g < n + 1, subtracting n from both sides gives r0 < 1.  These are exactly the
two clauses of the conclusion, and neither needs the integrality of n.

Joins made by reading (no program checks them): none.  The claim is a linear
implication over the reals, shown directly by chemlean's prover.  There is no flow,
no normal form, no cited source, no integral (A06), no trigonometry (A15) and no
wave composition.  No float run is used.  The conclusion is not placed among the
givens: the only antecedents are the two inequalities and the defining equality
above, exactly as the micro-implication states them.

The hypothesis "n is an integer" has no separate encoding here, because chemlean's
arithmetic is over the rationals and reals and has no integer sort or integrality
predicate.  The lemma is therefore stated for every real n meeting the two
inequalities, which is strictly more general: it covers every integer n as well.
The proof never uses integrality, so no case and no antecedent is dropped -- the
integer case is included.  This is recorded again in the companion `.md`.
"""

from chemlean import *

_s = unknown("s")
_g = unknown("g")
_n = unknown("n")


@theorem
def g2351_subtracting_n_puts_r0_in_the_unit_interval():
    """n <= s - g < n + 1 and r0 = s - g - n imply 0 <= r0 < 1.

    Lower clause: n <= s - g gives 0 <= (s - g) - n = r0.
    Upper clause: s - g < n + 1 gives r0 = (s - g) - n < 1.
    """
    with given(_n <= _s - _g, _s - _g < _n + 1):
        _r0 = _s - _g - _n
        return show(0 <= _r0) and show(_r0 < 1)  # noqa: SIM300


@theorem
def g2351_subtracting_n_puts_r0_in_the_unit_interval_with_the_equality_named():
    """The same implication with r0 supplied by its defining equality.

    Identical conclusion, but `r0` is a plain unknown tied to `s - g - n` by
    `r0 == s - g - n`, so the encoding of the definition is checked, not assumed.
    """
    _r0 = unknown("r0")
    with given(_n <= _s - _g, _s - _g < _n + 1, _r0 == _s - _g - _n):
        return show(0 <= _r0) and show(_r0 < 1)  # noqa: SIM300


@theorem
def g2351_lower_clause_alone():
    """The lower clause on its own: n <= s - g and r0 = s - g - n give 0 <= r0."""
    _r0 = unknown("r0")
    with given(_n <= _s - _g, _r0 == _s - _g - _n):
        return show(0 <= _r0)  # noqa: SIM300


@theorem
def g2351_upper_clause_alone():
    """The upper clause on its own: s - g < n + 1 and r0 = s - g - n give r0 < 1."""
    _r0 = unknown("r0")
    with given(_s - _g < _n + 1, _r0 == _s - _g - _n):
        return show(_r0 < 1)


@theorem
def g2351_the_hypotheses_have_a_model():
    """Non-vacuity: s = 9/2, g = 2, n = 2 meet n <= s - g < n + 1 (here s - g = 5/2)."""
    s = unknown("s")
    g = unknown("g")
    n = unknown("n")
    with given(s == exact("9/2"), g == 2, n == 2):
        r0 = s - g - n
        return (
            show(n <= s - g)
            and show(s - g < n + 1)
            and show(r0 == exact("1/2"))
            and show(0 <= r0)  # noqa: SIM300
            and show(r0 < 1)
        )


@main
def show_it():
    print("g2351 checked")
