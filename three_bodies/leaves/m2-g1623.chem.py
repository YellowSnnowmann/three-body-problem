"""Micro-obligation g1623, consumer S2CT-04 under child s2-compact-tail-omega-limit (parent S2).
See m2-g1623.md.

The exact claim, from shard-1.json at gid g1623 (the ledger text is marked OMITTED-LEDGER in the
worktree, and the same row is in m1-extract-s2-compact-tail-omega-limit.md, line 100):

    H: I > 0, w > 0, 4*w*I <= L2, I*Ipp >= L2 + p^2/4 - 2*w*I.
    C: I*Ipp >= L2/2 + p^2/4.
    Step: 4*w*I <= L2 gives -2*w*I >= -L2/2; add to the lower bound.

The antecedents are exactly the four above. The single step is: halve the fourth-multiple bound
and negate it, `4*w*I <= L2  =>  -2*w*I >= -L2/2`, then add that order to the stated lower bound
`I*Ipp >= L2 + p^2/4 - 2*w*I`. The two copies of `-2*w*I` cancel and `L2 - L2/2 = L2/2`, leaving
`I*Ipp >= L2/2 + p^2/4`. The program proves it directly with the existing chemlean proof search
(`show`); no new or laxer rule is proposed.

`I > 0` and `w > 0` are the exact antecedents carried from the ledger. The order step
`4*w*I <= L2 => -2*w*I >= -L2/2` and the addition both hold for every real `I, w, L2, p, Ipp`; the
two positivity hypotheses are kept as given, not used to weaken the claim and not dropped from
the hypothesis list. The conclusion is proved for all points meeting all four hypotheses.

JOINS MADE BY READING: none. The single step is halving/negating an order and adding two orders,
both carried out by the existing proof search. There is no `sorry`, no hand join, no cited
source, no integral (A06), no trigonometry (A15), no wave-integral composition, and no float run.
The desired conclusion `I*Ipp >= L2/2 + p^2/4` does not appear among the givens.

The Python variable is `big_i` only so ruff does not read `I` as an ambiguous name (E741); its
displayed name is `"I"`, the ledger's symbol.
"""

from chemlean import *

big_i = unknown("I")
w = unknown("w")
L2 = unknown("L2")
p = unknown("p")
Ipp = unknown("Ipp")


@theorem
def the_negated_half_bound():
    """From 4*w*I <= L2: -2*w*I >= -L2/2, for every real I, w, L2.

    Halving the order `4*w*I <= L2` gives `2*w*I <= L2/2`; negating reverses it to
    `-2*w*I >= -L2/2`. The product `w*I` is one monomial, so the order is linear in it.
    """
    with given(big_i > 0, w > 0, 4 * w * big_i <= L2):
        return show(-2 * w * big_i >= -L2 / 2)


@theorem
def a_small_i_gives_half_the_spin_term():
    """If 4*w*I <= L2 (w = -E > 0) and I*Ipp >= L2 + p^2/4 - 2*w*I, then
    I*Ipp >= L2/2 + p^2/4.

    This is the exact micro-obligation g1623. The negated half bound `-2*w*I >= -L2/2` is added
    to the lower bound `I*Ipp >= L2 + p^2/4 - 2*w*I`; the `-2*w*I` terms cancel and
    `L2 - L2/2 = L2/2`, leaving `I*Ipp >= L2/2 + p^2/4`.
    """
    with given(
        big_i > 0,
        w > 0,
        4 * w * big_i <= L2,
        big_i * Ipp >= L2 + p**2 / 4 - 2 * w * big_i,
    ):
        return show(big_i * Ipp >= L2 / 2 + p**2 / 4)


@theorem
def the_antecedents_are_consistent():
    """Non-vacuity: I = 1, w = 1, L2 = 4, p = 0, Ipp = 4 meet every antecedent.

    With these values `4*w*I = 4 <= 4 = L2`, and `I*Ipp = 4 >= 4 + 0 - 2 = 2 = L2 + p^2/4 - 2*w*I`,
    so both order antecedents hold, and `I*Ipp = 4 >= 2 = L2/2 + p^2/4` is the conclusion.
    The hypotheses are therefore satisfiable and the implication is not vacuously true.
    """
    i0, w0, l20, p0, ipp0 = 1, 1, 4, 0, 4
    return (
        i0 > 0
        and w0 > 0
        and 4 * w0 * i0 <= l20
        and i0 * ipp0 >= l20 + p0**2 / 4 - 2 * w0 * i0
        and i0 * ipp0 >= l20 / 2 + p0**2 / 4
    )
