"""Leaf m2-g2249: a complete decidable presentation restricts to every subset L of X.

This is the canonical micro-obligation g2249 for consumer T3-10 (child T3, coverage of
every remaining rational input) in the mechanical shard queue
`three_bodies/leaves/m2-queue-ranking.md`. It is the only obligation this file proves.

Setting. `X` is the domain, `L` a subset of `X` (the lifted subset), `W` a set of
witnesses, and `V` a decidable relation on `X x W`. Write `Acc_V = {x in X : some
w in W has (x,w) in V}`. `V` is complete on `X` for `K` exactly when `K` is a subset of
`Acc_V` (equivalently, `K` is a subset of `X` and every `x` in `K` has a `V`-witness).

Hypotheses (exactly the micro-implication antecedents):
    L is a subset of X
    V is decidable on X x W
    K is a subset of Acc_V            (V is complete on X for K)

Conclusion:
    the same V, restricted to L x W, is decidable on L x W, and V is complete on L for
    K n L; that is, K n L is a subset of Acc_{V restricted to L x W}.

Single step supplied: universal instantiation. For every accepted element x of K n L,
x lies in K, hence in Acc_V, so some witness w of W has (x,w) in V; since x lies in L,
the pair (x,w) lies in (L x W) and so in the restricted relation. Restricting a
decidable relation to a subset of its first coordinates keeps it decidable.

The program checks that step in three ways.
  1. `universal_instantiation_carries_completeness_from_X_to_L`: for every number 0..4
     of witnesses and every assignment of the membership facts at one element (in L, in
     K, and the V-status of each witness), if K is inside Acc_V then K n L is inside the
     acceptance set of the restricted relation, and on L the witness rows of V and of the
     restriction are identical. This is the universal-instantiation schema itself.
  2. `restriction_of_a_decider_to_L_by_W_is_a_decider_that_agrees_on_L`: if `dec` is a
     total Boolean decider for V and L is inside X, then `dec_L(x,w) = (x in L) and
     dec(x,w)` is a total Boolean decider that agrees with `dec` wherever x is in L.
  3. `a_decidable_complete_presentation_restricts_to_every_subset_L`: an exhaustive set
     model over the 4-element universe, every X inside it, every L inside X, every K
     inside X, and every decider on X x W: whenever K is inside Acc_V, the restricted
     relation equals V intersected with (L x W), is decidable, and covers K n L.

Joins made by reading: none. Decidability is taken in its defining sense, a total
Boolean decider: that is the meaning of the word, not an extra premise. The exhaustive
models are finite, and the schema theorem quantifies over all Boolean assignments, so no
numeric fact, no external theorem, and no quoted source is used.
No float is used; every value here is a whole number, a Boolean, or a set of them.
"""

from itertools import product

from chemlean import *

# ---------------------------------------------------------------------------
# 1. The universal-instantiation schema at one element.
# ---------------------------------------------------------------------------


@theorem
def universal_instantiation_carries_completeness_from_X_to_L():
    """For every count of witnesses 0..4 and every assignment of the facts at one element:

        in_K -> in_Acc_V        (the hypothesis K is a subset of Acc_V)
        where in_Acc_V = any of the witness acceptances;

    whenever the element is in both K and L, it is accepted by the restricted relation
    `(x,w) in V and x in L`, and for an element of L the restricted witness row equals
    the original one. So the same V is complete on L for K n L, with the same witnesses.
    """
    for count in range(5):
        for in_L, in_K in product((False, True), repeat=2):
            for accepted in product((False, True), repeat=count):
                in_acc = any(accepted)
                if in_K and not in_acc:
                    continue  # This assignment breaks K subset Acc_V; not a case of it.
                restricted = tuple(in_L and one for one in accepted)
                if in_K and in_L and not any(restricted):
                    return False  # K n L must be covered by the restriction.
                if in_L and restricted != accepted:
                    return False  # On L the same V serves the same witnesses.
    return True


# ---------------------------------------------------------------------------
# 2. Restriction of a decider keeps it a decider and keeps its answers on L.
# ---------------------------------------------------------------------------


@theorem
def restriction_of_a_decider_to_L_by_W_is_a_decider_that_agrees_on_L():
    """For every Boolean pair `dec` and every element with markers in_L, in_X:

        in_L -> in_X            (the hypothesis L is a subset of X)

    the value `dec_L = in_L and dec` is again a Boolean, is total on X x W, agrees with
    `dec` when the first coordinate is in L, and rejects when it is not in L.
    """
    for in_L, in_X, decided in product((False, True), repeat=3):
        if in_L and not in_X:
            continue  # This marker pair breaks L subset X; not a case of it.
        restricted = in_L and decided
        if not isinstance(restricted, bool):
            return False  # dec_L is a total Boolean decider.
        if in_L and restricted != decided:
            return False  # On L it must decide V as V does.
        if not in_L and restricted:
            return False  # Off L it rejects.
    return True


# ---------------------------------------------------------------------------
# 3. Exhaustive set model: X inside a 4-element universe, every L and K, every decider.
# ---------------------------------------------------------------------------

UNIVERSE = (0, 1, 2, 3)
WITNESSES = ("w0", "w1")


def all_subsets(items):
    """Every subset of a finite tuple, as a tuple of frozensets."""
    items = tuple(items)
    return tuple(
        frozenset(items[i] for i in range(len(items)) if (mask >> i) & 1)
        for mask in range(1 << len(items))
    )


def all_deciders(domain, witnesses):
    """Every total Boolean decider on `domain x witnesses`, as a tuple of dictionaries."""
    pairs = tuple((x, w) for x in sorted(domain) for w in witnesses)
    return tuple(
        dict(zip(pairs, bits, strict=True)) for bits in product((False, True), repeat=len(pairs))
    )


@theorem
def a_decidable_complete_presentation_restricts_to_every_subset_L():
    """For every X subset of the universe, every L subset X, every K subset X, and every
    decider on X x WITNESSES:

        if K is a subset of Acc_V, where V = {(x,w) : decider(x,w) is True},

    then the restriction V n (L x W) is the set of pairs of V whose first coordinate lies
    in L, its decider `(x in L) and decider(x,w)` is total and Boolean, it decides V
    identically on L x W, and K n L is a subset of its acceptance set. This covers every
    element of X, every element off X, and both the lifted and the un-lifted part.
    """
    for X in all_subsets(UNIVERSE):
        for L in all_subsets(X):
            for K in all_subsets(X):
                for decide in all_deciders(X, WITNESSES):
                    # The decider is total on X x WITNESSES and its graph is V.
                    presentation = frozenset(pair for pair, yes in decide.items() if yes)
                    acc = frozenset(x for x in sorted(X) if any(decide[(x, w)] for w in WITNESSES))
                    # Hypothesis K subset Acc_V.
                    if not acc >= K:
                        continue
                    # The restriction, and its decider, defined from V and L.
                    restricted = frozenset(
                        (x, w) for (x, w), yes in decide.items() if x in L and yes
                    )
                    restricted_acc = frozenset(
                        x for x in sorted(L) if any(decide[(x, w)] for w in WITNESSES)
                    )
                    # V n (L x W) is exactly the part of V over L.
                    if restricted != frozenset(pair for pair in presentation if pair[0] in L):
                        return False
                    # The restricted decider is total and Boolean on X x WITNESSES.
                    for x in sorted(X):
                        for w in WITNESSES:
                            decided = (x in L) and decide[(x, w)]
                            if not isinstance(decided, bool):
                                return False
                            # It decides the restricted relation.
                            if decided != ((x, w) in restricted):
                                return False
                            # On L it decides V exactly as V does.
                            if x in L and decided != ((x, w) in presentation):
                                return False
                    # K n L is covered by the restricted presentation.
                    if not restricted_acc >= (K & L):
                        return False
                    # On L the acceptance sets of V and of the restriction coincide.
                    if restricted_acc != acc & L:
                        return False
    return True
