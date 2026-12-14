"""Micro-obligation g1337 for consumer T3-03 (child T3, coverage of every remaining rational input).

Statement. Let U be the ambient set. For sets X, K, Acc with

    (H1)  K subset X,
    (H2)  A_K = (U \\ X) union K,
    (H3)  Acc subset U,
    (H4)  Acc intersect X subset K,

prove

    Acc subset A_K.

Proof. Let x be any element. The four set hypotheses are statements about the membership bits

    u = [x in U],  xin = [x in X],  k = [x in K],  acc = [x in Acc],  a = [x in A_K].

Hypothesis H2 says a = (u and not xin) or k, by the definitions of union, difference and
intersection. So the whole claim is the pointwise implication "acc implies a", and it depends only
on the four bits u, xin, k, acc. There are exactly 2^4 = 16 membership patterns. The program
enumerates all sixteen and checks every pattern: if a pattern meets H1 to H4, then acc implies a.
Because every element of any universe has one of the sixteen patterns, this covers every x, and
therefore every case of Acc subset A_K.

The single step. If x is in Acc and not in A_K, then x is not in U \\ X and not in K, so x is in X
and not in K. With x in Acc, H4 gives x in K: a contradiction. The program checks this step as two
separate finite lemmas, one for "x in X and not in K" and one for "x in K", and then the combined
implication.

No sorry is used. There is no float. No theorem is read from an outside source, and no other leaf
is called. The only used facts are the definitions of subset, union, difference and intersection,
which are the meaning of the hypotheses and the conclusion themselves.

Joins made by reading: none beyond those definitions. The finite exhaustion over the sixteen
membership patterns is checked by the program; the passage from "every membership pattern" to
"every element" is the definition of subset (x in Acc implies x in A_K for every x), not an extra
mathematical step.

Hypothesis H1 (K subset X) is retained as an explicit antecedent of the obligation. It is not
needed for this direction; the program records that the other three hypotheses already force the
conclusion. Nothing is added and nothing is dropped.
"""

from itertools import product

from chemlean import *

ATOMS = ("u", "xin", "k", "acc")


def implies(antecedent, consequent):
    """Material implication on booleans."""
    return (not antecedent) or consequent


def point(assignment):
    """The membership bits of one element, with a = x in A_K computed from H2."""
    u, xin, k, acc = (assignment[name] for name in ATOMS)
    a = (u and not xin) or k
    return {"u": u, "xin": xin, "k": k, "acc": acc, "a": a}


def every_pattern():
    """All 2^4 membership patterns of the four free bits u, xin, k, acc."""
    return [
        point(dict(zip(ATOMS, values, strict=True)))
        for values in product([False, True], repeat=len(ATOMS))
    ]


def k_subset_x(c):
    """H1 pointwise: x in K implies x in X."""
    return implies(c["k"], c["xin"])


def a_k_definition(c):
    """H2 pointwise: x in A_K iff x in (U \\ X) union K."""
    return c["a"] == ((c["u"] and not c["xin"]) or c["k"])


def acc_subset_u(c):
    """H3 pointwise: x in Acc implies x in U."""
    return implies(c["acc"], c["u"])


def acc_cap_x_subset_k(c):
    """H4 pointwise: x in Acc and x in X implies x in K."""
    return implies(c["acc"] and c["xin"], c["k"])


HYPOTHESES = (k_subset_x, a_k_definition, acc_subset_u, acc_cap_x_subset_k)


def meets_all(c):
    """Whether the pattern meets all four hypotheses H1 to H4."""
    return all(h(c) for h in HYPOTHESES)


# --- 1. The finite field of membership patterns ------------------------------------------------


@theorem
def there_are_exactly_sixteen_membership_patterns():
    """The four free bits u, xin, k, acc give 16 distinct patterns; a is fixed by H2 in each."""
    patterns = every_pattern()
    seen = {tuple(p[name] for name in ("u", "xin", "k", "acc", "a")) for p in patterns}
    return len(patterns) == 16 and len(seen) == 16


@theorem
def the_hypotheses_have_a_model():
    """Non-vacuity: the all-true pattern meets H1 to H4 and has acc implies a."""
    c = point({"u": True, "xin": True, "k": True, "acc": True})
    return meets_all(c) and implies(c["acc"], c["a"])


# --- 2. The single contradiction step, split into its two halves -------------------------------


@theorem
def beyond_A_K_an_accepted_point_is_in_X_and_not_in_K():
    """The first half of the step: with H1, H2 and H3, if x is in Acc and not in A_K, then
    x is not in U \\ X and not in K, hence x is in X and not in K. Checked on every pattern."""
    selected = [
        c for c in every_pattern() if k_subset_x(c) and a_k_definition(c) and acc_subset_u(c)
    ]
    return bool(selected) and all(
        implies(c["acc"] and not c["a"], c["xin"] and not c["k"]) for c in selected
    )


@theorem
def an_accepted_point_in_X_is_in_K():
    """The second half of the step: with H4, if x is in Acc and in X, then x is in K.
    Checked on every pattern."""
    selected = [c for c in every_pattern() if acc_cap_x_subset_k(c)]
    return bool(selected) and all(implies(c["acc"] and c["xin"], c["k"]) for c in selected)


# --- 3. The obligation ------------------------------------------------------------------------


@theorem
def the_four_hypotheses_force_every_accepted_point_into_A_K():
    """Main claim: every pattern meeting H1 to H4 has acc implies a. Hence Acc subset A_K,
    because every element has one of the sixteen patterns."""
    selected = [c for c in every_pattern() if meets_all(c)]
    return bool(selected) and all(implies(c["acc"], c["a"]) for c in selected)


@theorem
def the_contradiction_form_holds_on_every_surviving_pattern():
    """Equivalent contradiction form: on every pattern meeting H1 to H4, it is impossible to
    have x in Acc and not in A_K (no accepted point lies outside A_K)."""
    selected = [c for c in every_pattern() if meets_all(c)]
    return bool(selected) and all(not (c["acc"] and not c["a"]) for c in selected)


# --- 4. Control: each pointwise hypothesis used by the step is load bearing --------------------


def free_point(assignment):
    """A pattern with the bit a free, so that H2 can be dropped or kept independently."""
    u, xin, k, acc, a = (assignment[name] for name in (*ATOMS, "a"))
    return {"u": u, "xin": xin, "k": k, "acc": acc, "a": a}


@theorem
def dropping_the_definition_of_A_K_breaks_the_implication():
    """Control: without H2, a pattern can meet H1, H3, H4 and have x in Acc but not in A_K
    (u = xin = k = acc = True, a = False). So H2 is needed, and it is not hidden in the others."""
    bad = free_point({"u": True, "xin": True, "k": True, "acc": True, "a": False})
    return (
        k_subset_x(bad)
        and acc_subset_u(bad)
        and acc_cap_x_subset_k(bad)
        and bad["acc"]
        and not bad["a"]
    )


@theorem
def dropping_Acc_subset_U_breaks_the_implication():
    """Control: without H3, the pattern u = xin = k = False, acc = True has a = False and
    meets H1, H2, H4 while x is in Acc and not in A_K. So H3 is needed."""
    bad = point({"u": False, "xin": False, "k": False, "acc": True})
    return (
        k_subset_x(bad)
        and a_k_definition(bad)
        and acc_cap_x_subset_k(bad)
        and bad["acc"]
        and not bad["a"]
    )


@theorem
def dropping_Acc_cap_X_subset_K_breaks_the_implication():
    """Control: without H4, the pattern u = xin = True, k = False, acc = True has a = False and
    meets H1, H2, H3 while x is in Acc and not in A_K. So H4 is needed."""
    bad = point({"u": True, "xin": True, "k": False, "acc": True})
    return (
        k_subset_x(bad)
        and a_k_definition(bad)
        and acc_subset_u(bad)
        and bad["acc"]
        and not bad["a"]
    )


@theorem
def K_subset_X_is_not_needed_for_this_direction():
    """Honest note: H1 is redundant for this implication. Every pattern meeting H2, H3 and H4
    already has acc implies a, so the conclusion holds with H1 removed. H1 stays in the
    obligation because the micro-implication lists it; it is neither used nor replaced."""
    selected = [
        c
        for c in every_pattern()
        if a_k_definition(c) and acc_subset_u(c) and acc_cap_x_subset_k(c)
    ]
    return bool(selected) and all(implies(c["acc"], c["a"]) for c in selected)


# Prints:
#
#     patterns = 16, meeting all four = 8, accepted among them = 2
#
@main
def show_patterns():
    patterns = every_pattern()
    surviving = [c for c in patterns if meets_all(c)]
    accepted = [c for c in surviving if c["acc"]]
    print(
        f"patterns = {len(patterns)}, meeting all four = {len(surviving)}, "
        f"accepted among them = {len(accepted)}"
    )
