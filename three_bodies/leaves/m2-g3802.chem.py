"""Micro-obligation g3802, serving consumer T2-M11 (child T2) under parent T.

Exact hypotheses: a finite code alphabet of size A >= 1; W_s = {w : |w| <= s}.
Exact conclusion: |W_s| = sum_{l=0}^{s} A^l, finite, and |W_s| <= |W_{s+1}|.
Single step: count strings by exact length; add the nonnegative length-(s+1) term A^{s+1}.

This is row T2-M11 of m1-extract-t2.md, the auxiliary finite bookkeeping row ("Stage
finiteness"). We do NOT model strings, sets or cardinalities as objects: chemlean's language
has numbers and exact arithmetic, not finite sets of words. What is modelled here, exactly, is
the counting recurrence that the row's single step describes. Write

    term_l = the number of words of exact length l          (start term_0 = A)
    total_s = the number of words of length at most s        (start total_0 = 1)

Counting by exact length gives the one-step recurrences

    term_{l+1} = A * term_l,      total_{s+1} = total_s + term_{s+1}.

`total` after s steps is 1 + A + ... + A^s, the arithmetic content of the claim. Three things
are checked, all exact, with A >= 1 as the only hypothesis:

  1. For every number of steps, the counts are positive and `total` never decreases
     (monotone), so |W_s| <= |W_{s+1}| holds along the recurrence. This is `repeats`, a proof
     by induction for every s, not a finite sample.
  2. For every number of steps the geometric closed form holds: with A > 1,
     (A - 1) * total = term - 1, i.e. total = (A^{s+1} - 1) / (A - 1) = sum_{l=0}^{s} A^l;
     with A = 1, total = s + 1 = sum_{l=0}^{s} 1. This is the literal sum, for every s.
  3. The literal polynomial identity total_{n+1} = total_n + A^{n+1} and A^{n+1} >= 1 are also
     checked for each fixed length n = 0..6 with symbolic A >= 1, and the true cardinalities
     are enumerated exactly for alphabet sizes 1..4 and s = 0..6 and matched against both the
     recurrence and the closed form.

The residual step, which no line of chemlean checks, is the identification of `total` with the
cardinality |W_s| of the actual set of words: that the exact-length classes partition W_s and
that the number of words of exact length l over an alphabet of size A is A^l (the product rule
and finite additivity of cardinality). chemlean has no word set and no cardinality, so the
literal set statement of the micro-obligation is not expressible here. That identification is
a join made by reading; it is named in the .md and keeps this leaf from being strict. See
"Joins made by reading" below.

Joins made by reading: ONE.  J-card: |W_s| equals the recurrence total, i.e. the exact-length
word classes partition W_s and the length-l class has A^l words. No program checks this. It is
the finite-enumeration shadow of the source join J2 of m1-extract-t2.md. Everything below the
join is exact: no sorry, no cited source, no A06 integral, no A15 trigonometry, no
wave-integral composition, no float.
"""

from chemlean import *

# The alphabet size A, with no bound of its own; the antecedent A >= 1 is supplied by `given`
# inside each theorem, so the explicit hypothesis is exactly the micro-obligation's.
A = unknown("A")

# The counting unknowns.  `total` is the count of words of length at most the current step,
# `term` the count of words of the exact length of the current step, `clock` the step number,
# and `prev` the previous value of `total` (used only to carry monotonicity across steps).
total, term, clock, prev = (unknown(x) for x in ("total", "term", "clock", "prev"))


@theorem
def the_counted_words_are_positive_and_never_decrease():
    """For A >= 1 and every number of steps, total >= 1, term >= 1 and prev <= total.

    The recurrence is total -> total + term and term -> A * term, starting from total = 1 and
    term = A.  So total is the partial sum of the exact-length counts, it is at least 1, and
    because every exact-length count is at least 1 the partial sum never decreases.  prev is
    carried one step behind total, so prev <= total after s steps is total_{s-1} <= total_s:
    the monotonicity |W_{s-1}| <= |W_s| of the claim.  This is `repeats`, a proof for every
    number of steps, under exactly A >= 1.
    """
    with given(A >= 1, example=[A == 2]):
        return repeats(
            [(total, total + term), (term, A * term), (clock, clock + 1), (prev, total)],
            start=[(total, 1), (term, A), (clock, 0), (prev, 1)],
            keeps=[total >= 1, term >= 1, prev <= total],
        )


@theorem
def the_geometric_closed_form_holds_for_every_length():
    """For A >= 1 and every number of steps, total equals sum_{l=0}^{s} A^l.

    Two cases, both by `repeats` for an arbitrary number of steps, and together covering
    exactly A >= 1.

    * A > 1.  The geometric identity (A - 1) * total = term - 1 is kept by the step: at the
      start (A - 1) * 1 = A - 1 = term - 1; after a step it becomes
      (A - 1)(total + term) = (term - 1) + (A - 1) term = A * term - 1, which is the new
      right side.  Since term starts at A and is multiplied by A every step, term = A^{s+1}
      after s steps, so total = (A^{s+1} - 1)/(A - 1) = 1 + A + ... + A^s.
    * A = 1.  The step keeps term = 1 and total = clock + 1: total starts at 1 = clock + 1 and
      grows by term = 1 each step, so after s steps total = s + 1 = 1 + 1 + ... + 1.

    The one-step increment is the row's "add the nonnegative term A^{s+1}" step; that the
    increment is positive (so the count is finite and monotone) is the previous theorem.
    """
    with given(A >= 1, example=[A == 2]):
        if A > 1:
            return repeats(
                [(total, total + term), (term, A * term)],
                start=[(total, 1), (term, A)],
                keeps=[(A - 1) * total == term - 1],
            )
        # Not (A > 1) with A >= 1 in scope forces A = 1.
        return repeats(
            [(total, total + term), (term, A * term), (clock, clock + 1)],
            start=[(total, 1), (term, A), (clock, 0)],
            keeps=[term == 1, total == clock + 1],
        )


# ---------------------------------------------------------------------------------------------
# The literal closed form at each fixed length, with symbolic A >= 1.
# ---------------------------------------------------------------------------------------------


def partial_sum(n, a):
    """sum_{l=0}^{n} a^l, as the exact polynomial in a (n is a Python integer)."""
    total_sum = 0
    power = 1
    for _ in range(n + 1):
        total_sum = total_sum + power
        power = power * a
    return total_sum


@theorem
def the_literal_sum_grows_by_one_nonnegative_term():
    """For A >= 1 and n = 0..6: S_{n+1} = S_n + A^{n+1}, and A^{n+1} >= 1 > 0.

    Here S_n = sum_{l=0}^{n} A^l is written out as a literal polynomial, not through the
    recurrence.  The difference of consecutive sums is exactly the length-(n+1) term A^{n+1},
    which is at least 1 because A >= 1.  Hence S_n < S_{n+1} for these lengths.
    """
    with given(A >= 1, example=[A == 2]):
        return all(
            show(partial_sum(n + 1, A) == partial_sum(n, A) + A ** (n + 1))
            and show(A ** (n + 1) >= 1)
            and show(partial_sum(n, A) < partial_sum(n + 1, A))
            for n in range(7)
        )


# ---------------------------------------------------------------------------------------------
# The true cardinalities, enumerated exactly for concrete alphabets and short lengths.
# ---------------------------------------------------------------------------------------------


def words(size, s):
    """All strings of length at most s over an alphabet of `size` letters, explicitly.

    This is the literal finite set W_s for a concrete alphabet size; every element is built,
    so len(words(size, s)) is the true cardinality |W_s|.  Used only for concrete sizes.
    """
    letters = [chr(ord("a") + i) for i in range(size)]
    out = [""]
    layer = [""]
    for _ in range(s):
        layer = [w + c for w in layer for c in letters]
        out = out + layer
    return out


def recurrence_total(size, s):
    """The count produced by the modelled recurrence after s steps, for a concrete size."""
    count = 1
    step_term = size
    for _ in range(s):
        count = count + step_term
        step_term = step_term * size
    return count


@theorem
def the_finite_shadow_matches_the_closed_form():
    """For alphabet sizes 1..4 and s = 0..6: |W_s| = sum_{l=0}^{s} A^l, exactly.

    Every cardinality is obtained by listing the words, and is compared with the literal sum.
    This is a finite shadow: it checks the identification J-card on a grid, not for all A, s.
    """
    return all(
        len(words(size, s)) == sum(size**ell for ell in range(s + 1))
        for size in range(1, 5)
        for s in range(7)
    )


@theorem
def the_finite_shadow_is_monotone():
    """For alphabet sizes 1..4 and s = 0..6: |W_s| <= |W_{s+1}|, exactly, by listing."""
    return all(
        len(words(size, s)) <= len(words(size, s + 1)) for size in range(1, 5) for s in range(7)
    )


@theorem
def every_length_class_has_the_stated_size():
    """For alphabet sizes 1..4 and every length l <= 6: exactly A^l words of length l."""
    return all(
        len([w for w in words(size, 6) if len(w) == ell]) == size**ell
        for size in range(1, 5)
        for ell in range(7)
    )


@theorem
def the_recurrence_reproduces_the_true_cardinality_on_the_grid():
    """For alphabet sizes 1..4 and s = 0..6: recurrence_total = |W_s| = sum_{l<=s} A^l.

    This ties the modelled recurrence of the two general theorems to the enumerated true
    cardinality on the finite grid, in one exact computation.
    """
    return all(
        recurrence_total(size, s) == len(words(size, s)) == sum(size**ell for ell in range(s + 1))
        for size in range(1, 5)
        for s in range(7)
    )


# Prints:
#
#     finite shadow: sizes 1..4, s = 0..6; |W_s| = sum A^l, monotone, each class A^l
#
@main
def show_the_finite_shadow():
    """Print the grid just checked for the finite enumeration shadow."""
    ok_sum = all(
        len(words(size, s)) == sum(size**ell for ell in range(s + 1))
        for size in range(1, 5)
        for s in range(7)
    )
    ok_mono = all(
        len(words(size, s)) <= len(words(size, s + 1)) for size in range(1, 5) for s in range(7)
    )
    ok_class = all(
        len([w for w in words(size, 6) if len(w) == ell]) == size**ell
        for size in range(1, 5)
        for ell in range(7)
    )
    print(
        "finite shadow: sizes 1..4, s = 0..6; "
        f"|W_s| = sum A^l: {ok_sum}, monotone: {ok_mono}, each class A^l: {ok_class}"
    )
