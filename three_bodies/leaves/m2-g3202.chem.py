"""Micro-obligation g3202 for consumer A7E-04 (child a7-section-propagation).

The exact micro-implication, and nothing else:

    Phi(x0) in Sigma;  I(Phi(x0)) = I(x0);  I0 a point of R^k;
    Omega_face = { y in Sigma : I(y) = I0 }
      ==>  ( Phi(x0) in Omega_face )  if and only if  ( I(x0) = I0 ).

Single step: substitute I(Phi(x0)) = I(x0) in the defining equality I(Phi(x0)) = I0; membership
in Sigma already holds, so membership in Omega_face is exactly that defining equality.

Ledger.  The task names the ledger entry "undefined".  In this worktree the consumer's own
extraction, three_bodies/leaves/m1-extract-a7-section-propagation.md, carries row A7E-04 with
this wording (under "C2. Common margin (section 3)").  The row is read and matched; none is
invented or moved.  This file serves that row, not a made-up one.

How the claim is carried
------------------------
chemlean has no set type, no vector type and no quantifier: `given` and `show` speak only of
polynomial comparisons between real unknowns (docs/specs/language.md, prover.py).  So the file
carries the obligation in three pieces that together are the micro-implication.

  (1) Membership is carried by indicator variables, as in the accepted pure-set leaves
      m2-g0952 and m2-g3942.  A set S at a point y has indicator iS(y) in {0, 1}: 1 if y is in
      S, 0 if not.  The Boolean law iS * (1 - iS) == 0 is what it means for iS to be an
      indicator of a set; it is the encoding of "set", not a hypothesis about Sigma or
      Omega_face.  At the single point y = Phi(x0) write

          iS = [Phi(x0) in Sigma],     iF = [Phi(x0) in Omega_face],
          eP = [I(Phi(x0)) = I0],      eX = [I(x0) = I0],

      all in {0, 1}.  The definition Omega_face = {y in Sigma : I(y) = I0} at y = Phi(x0) is the
      intersection of "y in Sigma" with "I(y) = I0", so its indicator is the product
      iF = iS * eP.  This product is the definition of the intersection indicator, not an extra
      assumption (the same form m2-g3942 uses for union and intersection).

  (2) The one substantive mathematical step is equality substitution: if the two points
      I(Phi(x0)) and I(x0) are equal, then for every I0 the propositions "I(Phi(x0)) = I0" and
      "I(x0) = I0" are the same.  This is proved symbolically, as the two implications
      `aP == aX` and `aP == c` => `aX == c`, and `aP == aX` and `aX == c` => `aP == c`, over
      arbitrary reals aP, aX, c.  Equality substitution is carrier-agnostic (it uses only
      reflexivity, symmetry and transitivity of equality), so the real-valued instance is the
      same rule that acts on the points of R^k; (3) instantiates it on explicit R^2 points.

  (3) Explicit finite models with k = 2 carry points of R^2 and a non-injective integral
      I(y0, y1) = (y0, y1^2), and verify the biconditional on every model, with controls that
      drop H1 and H2 respectively and break it.  These are checks of the encoding, not the
      proof; the proof is (1) plus (2).

Joins made by reading: none beyond the indicator encoding of a set at a point (the meaning of
"membership"), the product form of the intersection indicator (the definition of Omega_face),
and the componentwise/uniform reading of equality substitution from R to R^k.  No flow, no
normal form, no cited source, no A06 integral, no A15 trigonometry, no wave-integral
composition, and no float.  No desired conclusion is hidden in a given: the forward theorem
derives `aX == c` from `aP == aX` and `aP == c` and does not assume it; the backward theorem
derives `aP == c` from `aP == aX` and `aX == c` and does not assume it.
"""

from chemlean import *

# ---------------------------------------------------------------------------------------------
# 1. Equality substitution: the substantive content of the single step.
#
# aP carries I(Phi(x0)), aX carries I(x0), c carries I0.  For k > 1 these stand for the points
# through one representative value; the componentwise form in section 2 shows the step is the
# same coordinate by coordinate.
# ---------------------------------------------------------------------------------------------

aP = unknown("aP")
aX = unknown("aX")
c = unknown("c")


@theorem
def g3202_forward_equality_substitution():
    """I(Phi(x0)) = I(x0) and I(Phi(x0)) = I0  ==>  I(x0) = I0.

    This is the forward direction of the defining equality after the substitution: the two
    values are equal, so whichever one equals I0, the other does too.  Explicit antecedents:
    aP == aX (the conservation hypothesis) and aP == c (the defining equality, which with
    membership in Sigma is exactly membership in Omega_face).  The conclusion aX == c is not
    assumed.
    """
    with given(aP == aX, aP == c):
        return show(aX == c)


@theorem
def g3202_backward_equality_substitution():
    """I(x0) = I0 and I(Phi(x0)) = I(x0)  ==>  I(Phi(x0)) = I0.

    The backward direction: if the start value is I0, the equal section-point value is I0 too,
    so the defining equality holds and (with membership in Sigma) Phi(x0) lies in Omega_face.
    Explicit antecedents: aP == aX and aX == c.  The conclusion aP == c is not assumed.
    """
    with given(aP == aX, aX == c):
        return show(aP == c)


# ---------------------------------------------------------------------------------------------
# 2. The same substitution on two components: the R^k case coordinate by coordinate.
# ---------------------------------------------------------------------------------------------

p0, p1, q0, q1, d0, d1 = (unknown(x) for x in ("p0", "p1", "q0", "q1", "d0", "d1"))


@theorem
def g3202_forward_substitution_on_two_components():
    """R^2 carrier: if both coordinates of I(Phi(x0)) equal those of I(x0), and the section
    point's coordinates equal I0 = (d0, d1), then I(x0)'s coordinates equal I0's.

    The step is the same equality substitution, applied once per coordinate; no coordinate is
    dropped.  (k > 2 is the same componentwise step, uniformly in k.)
    """
    with given(p0 == q0, p1 == q1, p0 == d0, p1 == d1):
        return show(q0 == d0) and show(q1 == d1)


@theorem
def g3202_backward_substitution_on_two_components():
    """R^2 carrier, backward: if both coordinates of I(x0) equal I0's and I(Phi(x0)) equals
    I(x0) coordinatewise, then I(Phi(x0))'s coordinates equal I0's."""
    with given(p0 == q0, p1 == q1, q0 == d0, q1 == d1):
        return show(p0 == d0) and show(p1 == d1)


# ---------------------------------------------------------------------------------------------
# 3. The set-indicator layer: Omega_face at Phi(x0) under membership in Sigma.
# ---------------------------------------------------------------------------------------------

iS = unknown("iS")


@theorem
def g3202_membership_in_sigma_is_already_true():
    """H1 restated for the indicator: Phi(x0) in Sigma is iS == 1, taken as given.

    It is an antecedent of the micro-implication, not derived here.
    """
    with given(iS == 1):
        return show(iS == 1)


@theorem
def g3202_omega_face_membership_reduces_to_the_defining_equality():
    """iS == 1 and the definition iF == iS * eP give iF == eP.

    Omega_face is the intersection of Sigma with {I = I0}; its indicator at Phi(x0) is
    iF = iS * eP.  With membership in Sigma already holding (iS == 1), membership in Omega_face
    is exactly the defining equality eP = [I(Phi(x0)) = I0].  This is the "membership in Sigma
    already holds" half of the single step, with no value assumed for eP.
    """
    iF, eP = unknown("iF"), unknown("eP")
    with given(iS == 1, iF == iS * eP):
        return show(iF == eP)


@theorem
def g3202_membership_iff_is_the_indicator_equality():
    """iS == 1, iF == iS * eP and eP == eX give iF == eX.

    eP is the indicator of the defining equality I(Phi(x0)) = I0 and eX the indicator of
    I(x0) = I0; the equality eP == eX is what the substitution of section 1 supplies.  Then
    membership in Omega_face (iF == 1) holds exactly when I(x0) = I0 (eX == 1).  This is the
    obligation as a statement about the two indicators; the numeric content of eP == eX is
    proved in section 1.
    """
    iF, eP, eX = unknown("iF"), unknown("eP"), unknown("eX")
    with given(iS == 1, iF == iS * eP, eP == eX):
        return show(iF == eX)


# ---------------------------------------------------------------------------------------------
# 4. Every case of the definitional schema, over the truth values of the three propositions.
# ---------------------------------------------------------------------------------------------

SCHEMA_ROWS = tuple(
    (s, ep, ex) for s in (True, False) for ep in (True, False) for ex in (True, False)
)


@theorem
def g3202_the_definitional_schema_holds_on_all_eight_rows():
    """For every assignment of s = [Phi in Sigma], eP = [I(Phi) = I0], eX = [I(x0) = I0]:

        if s and (eP == eX) then (s and eP) == eX.

    Omega_face membership is s and eP; the substitution says eP == eX; with s true this is eX.
    All 2^3 = 8 rows are present and distinct, so no truth case is dropped.  This is a check
    of the definitional schema, not the proof: the proof is sections 1 and 3, which range over
    every real value.
    """
    return (
        len(SCHEMA_ROWS) == 8
        and len(set(SCHEMA_ROWS)) == 8
        and all((not (s and (ep == ex))) or ((s and ep) == ex) for (s, ep, ex) in SCHEMA_ROWS)
    )


# ---------------------------------------------------------------------------------------------
# 5. Explicit models with k = 2: R^2 points, a non-injective integral, and the biconditional.
# ---------------------------------------------------------------------------------------------

SIGMA2 = (
    (exact("0"), exact("1")),
    (exact("1"), exact("1")),
    (exact("1"), exact("-1")),
    (exact("2"), exact("0")),
)


def I2(y):
    """The model integral I(y0, y1) = (y0, y1^2), from Sigma to Q^2 (k = 2).

    It is not injective: (1, 1) and (1, -1) share the integral value (1, 1).
    """
    return (y[0], y[1] * y[1])


def in_omega_face(y, i0):
    """y in Omega_face = {y in Sigma : I(y) = I0}, expanded over the finite Sigma."""
    return y in SIGMA2 and I2(y) == i0


@theorem
def g3202_model_one_both_sides_true():
    """Phi(x0) in Sigma, I(Phi(x0)) = I(x0), I0 = I(x0), and both sides of the iff true.

    x0 = (1, 1), Phi(x0) = (1, -1), so I(Phi(x0)) = I(x0) = (1, 1) = I0.  Phi(x0) is in Sigma
    and its integral is I0, so Phi(x0) is in Omega_face; I(x0) = I0 holds too.
    """
    x0 = (exact("1"), exact("1"))
    phi = (exact("1"), exact("-1"))
    i0 = I2(x0)
    return phi in SIGMA2 and I2(phi) == I2(x0) and in_omega_face(phi, i0) and (I2(x0) == i0)


@theorem
def g3202_model_two_both_sides_false():
    """The same start and section point with I0 not equal to their common value: both sides false.

    I0 = (2, 0).  Phi(x0) = (1, -1) has integral (1, 1) != I0, so it is not in Omega_face; and
    I(x0) = (1, 1) != I0.  Both sides of the iff are false.
    """
    x0 = (exact("1"), exact("1"))
    phi = (exact("1"), exact("-1"))
    i0 = I2((exact("2"), exact("0")))
    return phi in SIGMA2 and I2(phi) == I2(x0) and not in_omega_face(phi, i0) and (I2(x0) != i0)


@theorem
def g3202_the_iff_holds_on_every_model_value():
    """For every I0 in a list covering equal, unequal and repeated values, the two sides agree.

    The list is I0 = I(x0), I0 = I(2, 0) (not equal), and I0 = (1, 1) = I(x0) again; the second
    is the negative value and the third repeats the first, so both truth values of each side
    occur.  The check is exact rational arithmetic on R^2 points.
    """
    x0 = (exact("1"), exact("1"))
    phi = (exact("1"), exact("-1"))
    for i0 in (I2(x0), (exact("2"), exact("0")), (exact("1"), exact("1"))):
        if in_omega_face(phi, i0) != (I2(x0) == i0):
            return False
    return True


@theorem
def g3202_model_three_the_integral_is_not_injective():
    """The model integral really is non-injective: (1, 1) and (1, -1) are distinct points of
    R^2 with the same value (1, 1).  So the definition of Omega_face is by integral value, not
    by identity of points, and the model is non-degenerate."""
    return I2((exact("1"), exact("1"))) == I2((exact("1"), exact("-1"))) and (
        exact("1"),
        exact("1"),
    ) != (exact("1"), exact("-1"))


# ---------------------------------------------------------------------------------------------
# 6. Controls: each antecedent is load bearing, and the conclusion is not in the givens.
# ---------------------------------------------------------------------------------------------


@theorem
def g3202_dropping_sigma_membership_breaks_the_iff():
    """H1 is load bearing: without Phi(x0) in Sigma the equivalence can fail.

    Take x0 = (3, -3) and Phi = (3, 3), which is not in Sigma.  I(Phi) = (3, 9) = I0, so the
    right side I(x0) = I0 is true.  But Phi is not in Sigma, so it is not in
    Omega_face = {y in Sigma : I(y) = I0}: the left side is false.  With H1 dropped the two
    sides differ, so H1 cannot be removed.
    """
    x0 = (exact("3"), exact("-3"))
    phi = (exact("3"), exact("3"))
    i0 = I2(x0)
    return phi not in SIGMA2 and I2(phi) == i0 and not in_omega_face(phi, i0) and (I2(x0) == i0)


@theorem
def g3202_dropping_the_conservation_hypothesis_breaks_the_iff():
    """H2 is load bearing: without I(Phi(x0)) = I(x0) the equivalence can fail.

    Take x0 = (1, 1), Phi = (2, 0) and I0 = I(x0) = (1, 1).  Then I(Phi) = (2, 0) != I(x0), so
    Phi is not in Omega_face (its integral differs from I0), while I(x0) = I0 is true.  The
    substitution is the only link between the two sides; without it they differ.
    """
    x0 = (exact("1"), exact("1"))
    phi = (exact("2"), exact("0"))
    i0 = I2(x0)
    return I2(phi) != I2(x0) and not in_omega_face(phi, i0) and (I2(x0) == i0)


@theorem
def g3202_both_forward_hypotheses_are_load_bearing():
    """Neither forward hypothesis alone gives `aX == c`, so the conclusion is not hidden in a
    given.

    Drop `aP == c` (keep `aP == aX`): aP = aX = 0 and c = 1, so `aX != c`.
    Drop `aP == aX` (keep `aP == c`): aP = c = 0 and aX = 1, so `aX != c`.
    Both hypotheses are needed; with both, theorem 1 gives the conclusion.
    """
    aP_first, aX_first, c_first = exact("0"), exact("0"), exact("1")
    aP_second, aX_second, c_second = exact("0"), exact("1"), exact("0")
    return (
        aP_first == aX_first
        and aX_first != c_first
        and aP_second == c_second
        and aX_second != c_second
    )


# Prints:
#
#     g3202 checked: substitution, indicator reduction, 8 schema rows, k=2 models, controls
#
@main
def show_it():
    """Print the summary of what was checked."""
    print(
        "g3202 checked: substitution, indicator reduction, "
        f"{len(SCHEMA_ROWS)} schema rows, k=2 models, controls"
    )
