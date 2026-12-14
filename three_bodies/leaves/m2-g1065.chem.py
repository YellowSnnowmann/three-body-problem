"""Leaf m2-g1065: two accepting pairs of different labels break soundness.

Micro-obligation g1065, consumer T-M12 under child T of LEAF_B.md.
Exact hypotheses: two accepting pairs on x carry labels a != a'; x has the
unique kind k(x).
Exact conclusion: H_S(x) fails; at most one of a, a' equals k(x).
Single step: a and a' cannot both equal k(x).

Joins made by reading (no program checks them): one definitional instance and
nothing else.  H_S(x) says every accepting pair on x carries the one label
k(x).  The hypotheses put two accepting pairs on x, labelled a and a'.  So
H_S(x) would force label a = k(x) and label a' = k(x) on those two pairs.  That
instantiation of the stated definition is written out in the theorem
`soundness_would_force_the_labels_to_agree`; the rest is exact algebra on the
three unknowns.

No float, no source, no sorry, no other leaf, no A06 or A15 step is used.
"""

from itertools import product

from chemlean import *

# The three branch kinds as distinct exact integers: B bounded, P parting,
# O swinging.  Their pairwise distinctness is exact integer evaluation.
KIND_B, KIND_P, KIND_O = 0, 1, 2
KINDS = (KIND_B, KIND_P, KIND_O)
assert KIND_B != KIND_P
assert KIND_P != KIND_O
assert KIND_B != KIND_O

# Finite model of the logical step.  A label is written as an exact integer and
# need not be one of the three kinds; the model uses five label values so that
# "a != a'" is not silently the same as "a and a' are two different kinds".
LABEL_VALUES = (0, 1, 2, 3, 4)
PAIRS = (1, 2, 3)
TWO_ACCEPTING = (1, 2)
# Pair 3 is a possible extra accepting pair, so the model covers H_S as a
# universal over more than the two pairs the hypotheses name.
ACCEPTING_SETS = ((1, 2), (1, 2, 3))


def is_sound(labels, accepting, kind):
    """H_S at x: every accepting pair carries the one kind.

    This is the definition of soundness used by the consumer T-M12: a kind is
    sound for a set of accepting pairs exactly when every one of them carries
    that kind.
    """
    return all(labels[pair] == kind for pair in accepting)


def labelings_with_two_distinct():
    """Every labelling of the three pairs whose first two labels differ."""
    for values in product(LABEL_VALUES, repeat=len(PAIRS)):
        labels = dict(zip(PAIRS, values, strict=True))
        if labels[1] != labels[2]:
            yield labels


@theorem
def h_s_fails_in_the_finite_model():
    """H_S(x) fails, over every finite model of the hypotheses.

    The two accepting pairs have different labels, and any number of extra
    pairs may accept; for every possible kind k(x) in {B, P, O}, is_sound is
    false.  A kind sound for the two pairs would have to equal both labels.
    """
    for labels in labelings_with_two_distinct():
        for accepting in ACCEPTING_SETS:
            for kind in KINDS:
                if is_sound(labels, accepting, kind):
                    return False
    return True


@theorem
def at_most_one_label_is_the_kind_in_the_finite_model():
    """At most one of a, a' equals k(x), for every kind and every labelling."""
    for labels in labelings_with_two_distinct():
        for kind in KINDS:
            if sum(1 for pair in TWO_ACCEPTING if labels[pair] == kind) > 1:
                return False
    return True


# The general arithmetic form.  `a` and `a_prime` are the arbitrary labels of
# the two accepting pairs (`a'` in the obligation), `k` is the unique kind
# k(x).  A sum of two squares of reals is zero exactly when both squares are
# zero, so `> 0` says "not both labels equal k" and `!= 0` says H_S cannot
# hold.
a = unknown("a")
a_prime = unknown("a_prime")
k = unknown("k")


@theorem
def two_distinct_labels_cannot_both_be_the_one_kind():
    """The single step, for every real a, a' and k with a != a'. Nothing is added."""
    with given(a != a_prime):
        return show((a - k) ** 2 + (a_prime - k) ** 2 > 0)


@theorem
def soundness_would_force_the_labels_to_agree():
    """The definitional instance: H_S makes both labels equal k(x).

    If every accepting pair carried k(x), the two named accepting pairs would
    give a = k(x) and a' = k(x); substituting puts the sum of squares at zero.
    This theorem states that instance and nothing about H_S beyond it.
    """
    with given(a == k, a_prime == k):
        return show((a - k) ** 2 + (a_prime - k) ** 2 == 0)


@theorem
def the_soundness_hypothesis_fails():
    """H_S(x) fails: its two-label consequence is false.

    The instance above is the only reading H_S permits at the two named pairs.
    Its sum of squares is not zero when the labels differ, so H_S cannot hold.
    """
    with given(a != a_prime):
        return show((a - k) ** 2 + (a_prime - k) ** 2 != 0)


@theorem
def g1065():
    """The micro-obligation as stated, self-contained.

    Hypotheses: two accepting pairs carry labels a != a'; x has the unique kind
    k(x).  Conclusion: H_S(x) fails and at most one of a, a' equals k(x).
    The two conclusions are the two shows below, each resting on exactly the
    one given `a != a'`.
    """
    with given(a != a_prime):
        return show((a - k) ** 2 + (a_prime - k) ** 2 != 0) and show(
            (a - k) ** 2 + (a_prime - k) ** 2 > 0
        )


# Prints:
#
#     g1065: 5 labels, 3 pairs, 2 sets, 100 labelings; H_S fails, at most one label is k(x)
#
@main
def report():
    labelings = sum(1 for _ in labelings_with_two_distinct())
    print(
        "g1065:",
        len(LABEL_VALUES),
        "labels,",
        len(PAIRS),
        "pairs,",
        len(ACCEPTING_SETS),
        "sets,",
        labelings,
        "labelings; H_S fails, at most one label is k(x)",
    )
