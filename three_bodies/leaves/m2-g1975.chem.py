"""Leaf m2-g1975: two accepting pairs of different kinds break soundness.

Micro-obligation g1975, consumer T2-M14 under child T2 of LEAF_B.md.
Exact hypotheses: labels 1 -> B and 2 -> P; both pairs accept x at t = 1;
x has the unique kind k(x) in {B, P, O}.  Exact conclusion: no single kind is
sound for both accepting pairs; H_S(x) fails; at most one of B, P equals k(x).
Single step: B != P cannot both equal k(x).

Joins made by reading (no program checks them): none.  The kind labels are
written as the three distinct exact integers 0, 1, 2, and the program evaluates
the definition of soundness on the two accepting pairs.  H_S is not assumed
anywhere: `is_sound` is its definition, and the program shows that no kind
satisfies it for the two pairs the hypotheses put at t = 1.

No float, no source, no sorry, no other leaf is used.
"""

from chemlean import *

# The three branch kinds, as distinct exact integers.  B bounded, P parting,
# O swinging.  Their pairwise distinctness is exact integer evaluation.
KIND_B = 0
KIND_P = 1
KIND_O = 2
KINDS = (KIND_B, KIND_P, KIND_O)

assert KIND_B != KIND_P
assert KIND_P != KIND_O
assert KIND_B != KIND_O

# H1: label of pair 1 is B, label of pair 2 is P.
LABELS = {1: KIND_B, 2: KIND_P}

# H2: both pairs accept x at t = 1.  Only the fact that they are accepting
# enters the step; the stage number 1 is the index at which both accept.
ACCEPTING_AT_1 = (1, 2)


def is_sound(labels, accepting, kind):
    """H_S at a start: every accepting pair carries the one kind.

    This is the definition of soundness used by T2-M13 and T2-M14: a kind is
    sound for a set of accepting pairs exactly when every one of them carries
    that kind.
    """
    return all(labels[pair] == kind for pair in accepting)


@theorem
def no_single_kind_is_sound_for_both():
    """C1: no kind in {B, P, O} is carried by both accepting pairs.

    The pair labelled B carries 0 and the pair labelled P carries 1.  A kind
    carried by both would have to be both 0 and 1, which no integer is.
    """
    return not any(is_sound(LABELS, ACCEPTING_AT_1, candidate) for candidate in KINDS)


@theorem
def the_soundness_hypothesis_fails():
    """C2: H_S(x) fails for every possible unique kind k(x).

    H3 lets k(x) be any of the three kinds; all three are tried.  If H_S(x)
    held, every accepting pair, in particular both pairs at t = 1, would carry
    k(x); the program finds that no k(x) does.
    """
    return not any(is_sound(LABELS, ACCEPTING_AT_1, kind_of_x) for kind_of_x in KINDS)


@theorem
def at_most_one_of_the_two_labels_is_the_kind_of_x():
    """C3: at most one of B, P equals k(x), for every possible k(x)."""
    return all(
        sum(1 for pair in ACCEPTING_AT_1 if LABELS[pair] == kind_of_x) <= 1 for kind_of_x in KINDS
    )


# The same three facts as arithmetic, for every real k rather than only the
# three kinds.  `label1`, `label2` are the labels of the two accepting pairs,
# `k` is the unique kind of x.  A sum of two squares is zero exactly when both
# squares are zero, so (label1 - k)^2 + (label2 - k)^2 > 0 says at most one
# label equals k, and `!= 0` says not both do.
label1 = unknown("label1")
label2 = unknown("label2")
k = unknown("k")
accepts1 = unknown("accepts1")
accepts2 = unknown("accepts2")


@theorem
def distinct_labels_cannot_both_be_one_kind():
    """C1 for every real candidate kind c: c is not both labels.

    Given label1 = B, label2 = P and both pairs accepting, no real c equals
    both labels.  Proved for every real c, so every kind is covered.
    """
    c = unknown("c")
    with given(
        label1 == KIND_B,
        label2 == KIND_P,
        accepts1 == 1,
        accepts2 == 1,
    ):
        return show((label1 - c) ** 2 + (label2 - c) ** 2 > 0)


@theorem
def soundness_would_force_the_two_labels_to_agree():
    """C2: H_S(x) cannot hold, so it fails.

    If every accepting pair carried k(x), both pairs accepting at t = 1 would
    give label1 = k and label2 = k, making the sum below zero.  The program
    shows the sum is not zero.
    """
    with given(
        label1 == KIND_B,
        label2 == KIND_P,
        accepts1 == 1,
        accepts2 == 1,
    ):
        return show((label1 - k) ** 2 + (label2 - k) ** 2 != 0)


@theorem
def at_most_one_of_the_two_labels_is_one_kind():
    """C3 for every real kind k(x): at most one of B, P equals k(x)."""
    with given(
        label1 == KIND_B,
        label2 == KIND_P,
        accepts1 == 1,
        accepts2 == 1,
    ):
        return show((label1 - k) ** 2 + (label2 - k) ** 2 > 0)
