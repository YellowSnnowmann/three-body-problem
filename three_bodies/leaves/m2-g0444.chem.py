"""Micro-obligation g0444, ledger row H42R-02 for consumer child h42-exact-reduced-return.

The exact claim (m1-extract-h42-exact-reduced-return.md, obligation H42R-02):

    H: L in R^3;  l = abs(L) > 0;  n = L / l;  J = n.L.
    C: J = l  and  J >= 0.
    Step: substitute n;  n.L = (L.L) / l = l^2 / l = l, with l > 0.

How the claim is carried.  chemlean has no vector type, so a vector L in R^3 is carried by
its three components L1, L2, L3 in the standard basis, and the dot product is the sum of
componentwise products.  The length l = abs(L) is a positive number with

    l * l = L1 * L1 + L2 * L2 + L3 * L3.

For l > 0 this is exactly what l = abs(L) means: abs(L) is the non-negative square root of
L.L, so the positive l with l^2 = L.L is that root.  The square relation is the encoding of
the definition of abs, not an extra hypothesis and not a weakening; it is the only way a
length can be stated here without a square root or a float.  With it, n = L / l is the vector
with components Li / l, and J = n.L is n1 L1 + n2 L2 + n3 L3.

JOINS MADE BY READING: none.  The single proof step is the substitution named in the ledger,
and it is carried out exactly by the program.  No A06, no A15, no wave-integral or other
composition, no cited source, no float, and no `sorry`.  All arithmetic is exact rational
arithmetic on the unknowns below.  The Python name of the length is `ell` only because a bare
`l` is ambiguous to the linter; `unknown("l", ...)` keeps the displayed name `l`.
"""

from chemlean import *

# The three components of L in R^3.  "L in R^3" puts no sign or size condition on them.
L1 = unknown("L1")
L2 = unknown("L2")
L3 = unknown("L3")

# l = abs(L) > 0.  The positivity is the domain; the square relation is stated as a given
# below, because it is the definition of the length and not a free-standing extra condition.
ell = unknown("l", above=0)


@theorem
def the_unit_direction_dots_to_its_own_length():
    """L in R^3, l=abs(L)>0, n=L/l, J=n.L imply J = l and J >= 0.

    The three components are arbitrary reals, l is above zero, and l^2 = L.L is the
    definition of l = abs(L).  Substituting n_i = L_i / l gives

        J = (L1^2 + L2^2 + L3^2) / l = (l^2) / l = l,

    and l > 0 gives J = l > 0, so J >= 0.  Every choice of components and every positive
    length is covered; no case is split off and none is dropped.
    """
    with given(ell * ell == L1 * L1 + L2 * L2 + L3 * L3):
        n1 = L1 / ell
        n2 = L2 / ell
        n3 = L3 / ell
        J = n1 * L1 + n2 * L2 + n3 * L3
        return show(ell == J) and show(J >= 0)


# The same claim as the literal implication, with the antecedents gathered as givens instead
# of as a domain on the length.  This is a cross-check on the encoding, not a different claim.
L1_ = unknown("L1_")
L2_ = unknown("L2_")
L3_ = unknown("L3_")
ell_ = unknown("l_")


@theorem
def the_unit_direction_dots_to_its_own_length_under_the_stated_hypotheses():
    """The same implication with l > 0 and l^2 = L.L written in a `given`."""
    with given(
        ell_ > 0,
        ell_ * ell_ == L1_ * L1_ + L2_ * L2_ + L3_ * L3_,
    ):
        n1_ = L1_ / ell_
        n2_ = L2_ / ell_
        n3_ = L3_ / ell_
        J_ = n1_ * L1_ + n2_ * L2_ + n3_ * L3_
        return show(ell_ == J_) and show(J_ >= 0)
