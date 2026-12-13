"""Lemma h5-mech-k4-lc-03: uniqueness of the zero-mean primitive along the inner Kepler flow.

The obligation (h4-k4-cnew-covariance-and-sign.md section 2, Lemma U; and
h4-k4-cnew-map-covariance-sign.md section 2, the cohomological equation of the circle action):

    Let the inner Kepler flow act on the fast angle M in S^1 = R/Z, and write D_M = d/dM.
    If F has zero mean over M, <F> = 0, and chi_1, chi_2 both have zero mean,
    <chi_1> = <chi_2> = 0, and both solve D_M chi_j = -F, then chi_1 = chi_2.

    Equivalently: two solutions differ by K = chi_1 - chi_2 with D_M K = 0, so K is independent
    of M; a function independent of M whose mean over the circle is zero is the zero function.

What this program checks, exactly, no float and no new rule:

  * the difference of two solutions of D_M chi = -F has zero rate, D_M K = 0;
  * by chemlean's motion rule `lasts` (the no-first-exit form of "zero derivative gives a
    constant", as in h5-mech-k7-d08u), a zero rate along the declared flow keeps K fixed on any
    arc of the angle: K is independent of M;
  * the purely algebraic last step, once the two mean facts are granted: a constant c with
    <c> = c and <K> = 0 gives K = 0.

What this program CANNOT check, and names as the whole open obligation:

  * the circle-mean functional <rho> = int_{S^1} rho dM itself, with linearity
    <chi_1 - chi_2> = <chi_1> - <chi_2> and normalisation <c> = c on constants.  chemlean has
    no integral, no mean and no function of a circle.  That single missing rule is the `sorry`
    `the_circle_mean_is_the_open_obligation`; the rest of the proof is conditional on it.

That the language has no integral, no mean and no function of a circle is a reading of its spec
(docs/specs/language.md).  The name check below is only a bounded witness to that reading: it
tests every name in `chemlean.__all__` against a fixed list of candidate spellings, and it is not
a semantic proof that the language cannot express a mean.

The one model that no program checks: a function of the fast angle on the connected circle is a
function of M on the universal cover, and an arc [0, L] for arbitrary L joins any two of its
points.  This is how the connectivity that the source uses enters the motion.

Sources, and what was read.  h4-k4-cnew-covariance-and-sign.md section 2 (Lemma U). Read.
h4-k4-cnew-map-covariance-sign.md section 2 (the operator on C^k_0(S^1), the solvability and
uniqueness lemma).  Read.  chemlean docs/specs/language.md and docs/specs/sorry.md.  Read.
No outside paper.  No float run.
"""

import chemlean
from chemlean import *

# Candidate spellings for the mean functional, checked against the surface.  The check is
# name-level only: absent names are evidence, not a semantic proof of inexpressibility.
MEAN_NAMES = ("mean", "average", "integral", "integrate", "circle_mean", "S1", "circle")


# ------------------------------------------------- the difference has zero rate


@theorem
def difference_of_two_primitives_has_zero_rate():
    """If D_M chi_1 = -F and D_M chi_2 = -F, then D_M (chi_1 - chi_2) = 0.

    The two rates are the equations themselves, declared along the inner Kepler flow; the
    difference cancels -F exactly, with no integration and no cancellation of error.
    """
    chi_1, chi_2, F = unknown("chi_1"), unknown("chi_2"), unknown("F")
    rates = [(chi_1, -F), (chi_2, -F)]
    return show(change(chi_1 - chi_2, rates) == 0)


@theorem
def the_difference_is_independent_of_the_angle():
    """A12 in motion form: a zero rate along M' = 1 keeps K = chi_1 - chi_2 fixed on any arc.

    On [0, L], with L >= 0 arbitrary, `lasts` carries K - c >= 0 and c - K >= 0 from the starting
    equality K = c, so K = c on [0, L].  Since any two points of the connected circle are joined
    by such an arc, K is independent of M.  This is the zero-derivative-implies-constant step on
    the declared flow, not a general function statement (the model is stated in the markdown).
    """
    chi_1, chi_2, F = unknown("chi_1"), unknown("chi_2"), unknown("F")
    M, L, c = unknown("M"), unknown("L"), unknown("c")
    rates = [(chi_1, -F), (chi_2, -F), (M, 1)]
    with given(chi_1 - chi_2 == c, L >= 0):
        starts = show(chi_1 - chi_2 - c >= 0) and show(c - (chi_1 - chi_2) >= 0)
        return starts and lasts(
            rates,
            always=[],
            never_falls=[chi_1 - chi_2 - c >= 0, c - (chi_1 - chi_2) >= 0],
            throughout=[M >= 0, M <= L],
            so=[chi_1 - chi_2 == c],
        )


# --------------------------------------- the mean step, conditional on the certificate


@theorem
def a_constant_with_zero_circle_mean_is_zero():
    """If K is the constant c and its circle mean <K> is 0, then K = 0.

    The certificate is exactly the pair of mean facts `<c> = c` for a constant c and the value
    `<K> = 0` from the zero-mean hypothesis.  They are the `given` lines here; the mean
    functional itself is the missing rule named in the markdown, not a term of the language.
    """
    K, c, mean_K = unknown("K"), unknown("c"), unknown("mean_K")
    with given(c == K, mean_K == c, mean_K == 0):
        return show(K == 0)


@theorem
def the_two_zero_mean_primitives_agree_given_the_certificate():
    """The last step of Lemma U: K = chi_1 - chi_2 is the constant c, and <K> = 0, so K = 0.

    Conditional on the circle-mean certificate (<c> = c and linearity, so <K> = 0 because both
    means are 0).  The constancy of K is `the_difference_is_independent_of_the_angle`.
    """
    chi_1, chi_2, c, mean_K = (
        unknown("chi_1"),
        unknown("chi_2"),
        unknown("c"),
        unknown("mean_K"),
    )
    with given(chi_1 - chi_2 == c, mean_K == c, mean_K == 0):
        return show(chi_1 - chi_2 == 0)


# ------------------------------------------------------- the open obligation, named


@theorem
def the_circle_mean_is_the_open_obligation():
    """The whole obligation, as chemlean's single missing rule: a circle-mean functional.

    The statement needs `<rho> = int_{S^1} rho dM` as a term, with `<chi_1 - chi_2> =
    <chi_1> - <chi_2>` and `<c> = c` on constants.  chemlean's universe is exact numbers and
    formulas in unknowns; it has no integral, no mean and no function of a circle, so this cannot
    be written, let alone proved.  This is the whole gap, not a reduction and not a case.
    """
    return sorry(
        "the circle-mean functional <rho> = int_{S^1} rho dM on functions of the fast angle, "
        "with linearity <chi_1 - chi_2> = <chi_1> - <chi_2> and normalisation <c> = c on "
        "constants.  chemlean has no integral, no mean and no function of a circle, so the "
        "zero-mean hypothesis of Lemma U cannot be stated; this is the missing certificate"
    )


@theorem
def no_candidate_mean_name_is_in_the_surface():
    """No name in `chemlean.__all__` is one of the seven candidate mean spellings.

    A bounded name-level witness, not a semantic theorem: it checks every name of the running
    surface against the fixed list MEAN_NAMES.  A mean could in principle be spelled in a way the
    list does not contain, so this does not prove that the language cannot express one.  That the
    mean functional is the smallest missing rule is the reading J-min in the markdown, not this
    check.  The surface is required to be non-empty so the test cannot pass vacuously.
    """
    surface = set(chemlean.__all__)
    return bool(surface) and all(name not in surface for name in MEAN_NAMES)


@theorem
def change_echoes_a_declared_rate_and_never_integrates():
    """`change(F, [(F, r)]) == r`: `change` is the chain rule on formulas, not an integral.

    Declaring the rate of F is the equation D_M chi = -F; `change` reads it but cannot go the
    other way and produce a primitive from a function, which is what a mean/integral rule would
    have to do.
    """
    F, r = unknown("F"), unknown("r")
    return show(change(F, [(F, r)]) == r)
