"""Micro-obligation g2132, serving consumer S2X-01 (child s2-transversal-exit-section, parent S2).

Exact hypotheses: reals `R`, `R'`, `f'` with `R > 0` and `f' = 2 R R'`.
Exact conclusion: `f' = 0` iff `R' = 0`; `sign(f') = sign(R')`.
Single step: `2R > 0`; a positive factor preserves the sign and the zero set of `R'`.

This is row S2X-01 of m1-extract-s2-transversal-exit-section.md.  The whole content is
the scalar fact that multiplying `R'` by the positive number `2R` does not change its sign
or its zero set.

`R > 0` is carried in the domain of `R` (`unknown("r", above=0)`); `f' = 2 R R'` is the
`given`.  Those are exactly the two antecedents of the micro-implication.  Nothing else is
assumed, and neither `f' = 0 iff R' = 0` nor `sign(f') = sign(R')` sits in a `given`.

Joins made by reading (no program checks them): none.  Every line below is exact algebra
on the three real unknowns.  No source is used, no float is used, no `sorry`, and there is
no A06 integral, no A15 trigonometry and no wave-integral composition.  Sign agreement is
stated without a `sign` function: it is the three branches `f' > 0`, `f' = 0`, `f' < 0`,
and those three branches are taken on `R'` in the assembly theorem `g2132`.
"""

from chemlean import *

# The three reals of the obligation.  `r > 0` is in the domain of r.
r = unknown("r", above=0)
rp = unknown("r'")
fp = unknown("f'")

# The one hypothesis, f' = 2 r r', is a `given` in each theorem below.


@theorem
def two_R_is_positive():
    """r > 0, so 2 r > 0: the factor that multiplies r' is positive."""
    return show(2 * r > 0)


@theorem
def R_squared_is_positive():
    """r > 0, so r**2 > 0."""
    return show(r**2 > 0)


@theorem
def F_is_zero_when_Rp_is_zero():
    """f' = 2 r r' and r' = 0 give f' = 0: zero maps to zero."""
    with given(fp == 2 * r * rp, rp == 0):
        return show(fp == 0)


@theorem
def F_is_positive_when_Rp_is_positive():
    """f' = 2 r r', r > 0 and r' > 0 give f' > 0: a positive factor keeps a sign."""
    with given(fp == 2 * r * rp, rp > 0):
        return show(fp > 0)


@theorem
def F_is_negative_when_Rp_is_negative():
    """f' = 2 r r', r > 0 and r' < 0 give f' < 0: a positive factor keeps a sign."""
    with given(fp == 2 * r * rp, rp < 0):
        return show(fp < 0)


@theorem
def Rp_is_zero_when_F_is_zero():
    """f' = 2 r r', r > 0 and f' = 0 give r' = 0: only zero maps to zero."""
    with given(fp == 2 * r * rp, fp == 0):
        if rp > 0:
            return show(rp == 0, using=[F_is_positive_when_Rp_is_positive])
        if rp < 0:
            return show(rp == 0, using=[F_is_negative_when_Rp_is_negative])
        return show(rp == 0)


@theorem
def Rp_is_positive_when_F_is_positive():
    """f' = 2 r r', r > 0 and f' > 0 give r' > 0: only a positive maps to positive."""
    with given(fp == 2 * r * rp, fp > 0):
        if rp > 0:
            return show(rp > 0)
        if rp == 0:
            return show(rp > 0, using=[F_is_zero_when_Rp_is_zero])
        return show(rp > 0)


@theorem
def Rp_is_negative_when_F_is_negative():
    """f' = 2 r r', r > 0 and f' < 0 give r' < 0: only a negative maps to negative."""
    with given(fp == 2 * r * rp, fp < 0):
        if rp > 0:
            return show(rp < 0, using=[F_is_positive_when_Rp_is_positive])
        if rp == 0:
            return show(rp < 0, using=[F_is_zero_when_Rp_is_zero])
        return show(rp < 0)


@theorem
def g2132():
    """f' = 2 r r' with r > 0: f' = 0 iff r' = 0, and f' and r' have the same sign.

    Take the three cases of the sign of r'.  Where r' > 0, f' > 0, so f' is nonzero and
    positive.  Where r' = 0, f' = 0.  Where r' < 0, f' < 0, so f' is nonzero and negative.
    The three cases are exhaustive for the real r', so f' vanishes exactly where r' does,
    and the signs agree.
    """
    with given(fp == 2 * r * rp):
        if rp > 0:
            return show(fp > 0, using=[F_is_positive_when_Rp_is_positive]) and show(fp != 0)
        if rp == 0:
            return show(fp == 0, using=[F_is_zero_when_Rp_is_zero]) and show(rp == 0)
        return show(fp < 0, using=[F_is_negative_when_Rp_is_negative]) and show(fp != 0)


# Prints:
#
#     g2132: R > 0 and f' = 2 R R' gives f' = 0 iff R' = 0, and sign(f') = sign(R').
#
@main
def show_the_obligation():
    """Print the exact claim that the theorems above check."""
    print("g2132: R > 0 and f' = 2 R R' gives f' = 0 iff R' = 0, and sign(f') = sign(R').")
