"""Leaf m2-g1985: the no-Zeno index floor for child O1, consumer O1-08.

Canonical micro-obligation g1985, consumer O1-08 of the O1 extraction
(`m1-extract-o1.md`, row O1-08). Ledger entry: undefined in this worktree; the
claim is transcribed from the task exactly.

Exact hypotheses (and nothing else):

    s > 0;
    c >= 0;
    k >= 1;
    s * (k - 1) >= 2 * (c + 1);
    t_k == t* + (s / 2) * (k^2 - k) - c * k;
    t* >= 0.

Exact conclusion:

    t_k >= k.

Single step, as in row O1-08: row O1-07 bounds the subtracted expression
E = (s/2)*(k^2 - k) - c*k below by k; add t* >= 0 and substitute the
definition of t_k.

WHAT THIS FILE PROVES
  * `the_indexed_expression_is_at_least_k`: under s > 0, c >= 0, k >= 1 and
    s*(k - 1) >= 2*(c + 1), the expression E is at least k. This is exactly row
    O1-07's conclusion, re-proved here from its own four antecedents so that no
    theorem of another file is called.
  * `g1985`: the exact obligation. Under the six antecedents above and nothing
    else, t_k >= k.
  * `the_single_chain_links_hold`: each link of the single step shown separately
    from the exact antecedents: E >= k, t* >= 0, t_k = t* + E.
  * `an_exact_instance_satisfies_the_conclusion`: one exact rational instance,
    so the hypotheses are satisfiable together and the claim is non-vacuous.

Joins made by reading (no program checks them): none.  Every step is exact
order arithmetic over symbolic reals.  The definitional equality for t_k is an
explicit antecedent that the prover checks, not a reading of the statement.
No `sorry`, no hand join, no cited source, no A06, no A15, no composition with
another leaf or theorem, no float, and no desired conclusion hidden in the
givens.  The antecedents are exactly those of the micro-implication.
"""

from chemlean import *

# The five real scalars of the micro-obligation.  All antecedents, including
# s > 0 and c >= 0, are stated in each `given` rather than baked into the
# unknowns, so the antecedents are exactly the six listed ones.
s = unknown("s")
c = unknown("c")
k = unknown("k")
t_star = unknown("t times")
t_k = unknown("t_k")


@theorem
def the_indexed_expression_is_at_least_k():
    """s > 0, c >= 0, k >= 1, s(k-1) >= 2(c+1)  ==>  (s/2)(k^2-k) - c*k >= k.

    This is row O1-07.  Factor the left side as k * [(s/2)(k-1) - c]; the side
    condition divided by 2 gives (s/2)(k-1) >= c + 1, so the bracket is >= 1, and
    k >= 1 with k*1 >= k makes the product >= k.  Re-proved here from the four
    antecedents directly; no other theorem is called.
    """
    with given(
        s > 0,
        c >= 0,
        k >= 1,
        s * (k - 1) >= 2 * (c + 1),
        example=[s == 4, c == 1, k == 3],
    ):
        return show((s / 2) * (k**2 - k) - c * k >= k)


@theorem
def g1985():
    """The six exact antecedents  ==>  t_k >= k.

    Write E = (s/2)(k^2 - k) - c*k.  O1-07 gives E >= k, and t* >= 0.  Adding,
    t* + E >= 0 + k = k.  The definitional antecedent t_k = t* + E substitutes
    t_k for the left side, giving t_k >= k.  All six antecedents are used in the
    form stated; nothing else is assumed.
    """
    with given(
        s > 0,
        c >= 0,
        k >= 1,
        s * (k - 1) >= 2 * (c + 1),
        t_k == t_star + (s / 2) * (k**2 - k) - c * k,
        t_star >= 0,
        example=[s == 4, c == 1, k == 3, t_star == 0, t_k == 9],
    ):
        return show(t_k >= k)


@theorem
def the_single_chain_links_hold():
    """Under the six antecedents, each link of the single step holds separately.

    With E = (s/2)(k^2 - k) - c*k and the definition t_k = t* + E:

        E >= k                         (O1-07)
        t* >= 0                        (given)
        t* + E >= 0 + k = k            (add the two)
        t_k = t* + E                   (definition)
        t_k >= k                       (substitute)

    This theorem spells out the single step; it calls no other theorem, so there
    is no composition dependency.
    """
    with given(
        s > 0,
        c >= 0,
        k >= 1,
        s * (k - 1) >= 2 * (c + 1),
        t_k == t_star + (s / 2) * (k**2 - k) - c * k,
        t_star >= 0,
        example=[s == 4, c == 1, k == 3, t_star == 0, t_k == 9],
    ):
        e = (s / 2) * (k**2 - k) - c * k
        return (
            show(e >= k)
            and show(t_star >= 0)
            and show(t_star + e >= k)
            and show(t_k == t_star + e)
            and show(t_k >= k)
        )


@theorem
def an_exact_instance_satisfies_the_conclusion():
    """s = 2, c = 1, k = 3, t* = 0: all antecedents hold and t_k = 3 >= 3.

    The side condition is 2*(3-1) = 4 = 2*(1+1).  Then
    E = (2/2)(9-3) - 1*3 = 1*6 - 3 = 3, so with t* = 0, t_k = 3 >= 3.  This is
    the boundary case t_k = k, so the conclusion is attained and not strict.
    One exact rational instance meeting every antecedent and the conclusion.
    """
    return (
        show(2 * (3 - 1) == 2 * (1 + 1))
        and show((2 / 2) * (3**2 - 3) - 1 * 3 == 3)
        and show(0 + (2 / 2) * (3**2 - 3) - 1 * 3 == 3)
        and show(3 >= 3)
    )


@main
def show_it():
    print("g1985 checked")
