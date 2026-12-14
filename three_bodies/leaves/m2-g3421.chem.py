"""Micro-obligation g3421, ledger row H72-20 for consumer child "H72 under H7"
(id H72-20). See m2-g3421.md.

The exact claim, from row H72-20 of m1-extract-h72.md and from shard-2.json at gid g3421:

    H: E <= -1/4;  lambda = -2*E.
    C: lambda >= 1/2 > 0, that is lambda >= 1/2 and lambda > 0.
    Step: multiply the inequality E <= -1/4 by -2 < 0, reversing it.

The antecedents are stated exactly as above, and nothing else is assumed. `lambda` is not a
free variable independent of `E`: the given `lambda = -2*E` names it. The single step is exact
order arithmetic on the two reals `E`, `lambda`:

    E <= -1/4, and -2 < 0, so -2*E >= -2*(-1/4) = 1/2, that is lambda >= 1/2;

then 1/2 > 0, so lambda > 0 as well. The conclusion is read as the chain `lambda >= 1/2 > 0`,
which is the conjunction of `lambda >= 1/2` and `lambda > 0`.

JOINS MADE BY READING: none. The single step is exact order arithmetic, carried out by the
existing chemlean proof search (`show`) with no new rule. There is no `sorry`, no hand join,
no cited source, no integral (A06), no trigonometry (A15), no wave-integral composition, and no
float run. The desired conclusion is not hidden among the givens: neither `lambda >= 1/2` nor
`lambda > 0` is given, and `lambda = -2*E` together with `E <= -1/4` is not the conclusion
itself but the pair of assumptions from which it is derived.
"""

from chemlean import *

E = unknown("E")
lam = unknown("lambda")

# A case that meets every hypothesis: E = -1 meets E <= -1/4, and lambda = -2*E = 2. It
# witnesses that the `given` block is satisfiable; it is not an assumption and supplies no
# step of the proof.
A_CASE_MEETING_THE_HYPOTHESES = [
    E == -1,
    lam == 2,
]


@theorem
def the_energy_floor_reverses_to_a_half():
    """H72-20, first half: under E <= -1/4 and lambda = -2*E, lambda >= 1/2.

    Multiply E <= -1/4 by -2, which is below zero, so the order reverses:
    -2*E >= -2*(-1/4) = 1/2. With lambda = -2*E this is lambda >= 1/2. The proof search
    covers every real pair meeting the two hypotheses; no sign of E past the floor, and no
    case, is taken by hand.
    """
    with given(
        E <= -1 / 4,
        lam == -2 * E,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show(lam >= 1 / 2)


@theorem
def the_energy_floor_reverses_to_positivity():
    """H72-20, second half: under E <= -1/4 and lambda = -2*E, lambda > 0.

    From lambda >= 1/2 and 1/2 > 0, lambda > 0. The bound is strict because the floor
    -1/4 is mapped to the strict-positive 1/2 by the negative multiplier.
    """
    with given(
        E <= -1 / 4,
        lam == -2 * E,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show(lam > 0)


@theorem
def g3421():
    """Under exactly E <= -1/4 and lambda = -2*E: lambda >= 1/2 > 0.

    The chain is shown as both of its parts: lambda >= 1/2 and lambda > 0.
    """
    with given(
        E <= -1 / 4,
        lam == -2 * E,
        example=A_CASE_MEETING_THE_HYPOTHESES,
    ):
        return show(lam >= 1 / 2) and show(lam > 0)


@theorem
def an_exact_instance_satisfies_the_hypotheses_and_conclusion():
    """E = -1, lambda = 2: both antecedents hold (2 = -2*(-1)), and 2 >= 1/2 > 0."""
    e, ell = -1, 2
    return e <= -1 / 4 and ell == -2 * e and ell >= 1 / 2 and ell > 0


@main
def show_it():
    print("g3421 checked")
