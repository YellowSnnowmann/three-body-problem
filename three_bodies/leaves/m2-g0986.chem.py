"""Leaf m2-g0986: a positive cube root of a number at least one is at least one.

Micro-obligation g0986 for consumer MS-03 (child `m1o-no-summable-shortcut`, parent `M1` in
LEAF_B.md). Ledger row MS-03, Group Q, in
three_bodies/leaves/m1-extract-m1o-no-summable-shortcut.md, line 73 (read).

Exact hypotheses, exactly those of the micro-implication:
    x >= 1;
    R > 0;
    R^3 = x.
Exact conclusion: R >= 1.
Single step: if 0 < R < 1 then R^3 < 1 <= x, contradicting R^3 = x.

The claim is scalar order arithmetic. The hypothesis R > 0 is one of the antecedents and is kept:
it turns the alternative to the conclusion into the strict `0 < R < 1` of the single step, since
the negation of `R >= 1` is `R < 1`. The prover's own order rule for a positive cube does the rest:
on `0 < R < 1`, cubing is strictly increasing, so `R^3 < 1`; with `R^3 = x` that is `x < 1`,
which contradicts the given `x >= 1`. There is no other case: for every real `R`, either `R >= 1`
or `R < 1`.

What the program checks:
  * `a_number_between_zero_and_one_has_cube_below_one`: under `R > 0` and `R < 1`, `R^3 < 1`.
    This is the monotonicity half of the single step.
  * `the_negated_case_puts_x_below_one`: under `R > 0`, `R < 1` and `R^3 = x`, both `R^3 < 1`
    and `x < 1`. This is the whole chain `R^3 < 1 <= x` read without the `x >= 1` hypothesis;
    its hypotheses are consistent, so it is an ordinary implication and not a vacuous one.
  * `g0986`: the micro-implication with the exact antecedents. It takes the case `R < 1`; on that
    path it shows `R^3 < 1` and `x < 1`, which with the given `x >= 1` is the contradiction, and
    it closes `R >= 1`. On the other path `R >= 1` is given. Both paths return `R >= 1`.
  * `g0986_direct`: an independent check of the same conclusion from the same antecedents
    without the case split, by `R^3 = x >= 1` and `R > 0`.
  * `the_antecedents_have_a_model`: the exact numbers `R = 2`, `x = 8` satisfy all three
    antecedents and the conclusion. This exhibits that the antecedents are consistent, so no
    step of the proof is vacuous on the whole hypothesis set.

There is no `sorry`, no hand join inside a step, no cited source, no float, no A06 (FTC2), no A15
(symbolic trigonometry), no wave-integral composition, and no dependency on another leaf. The
desired conclusion `R >= 1` is not among the givens. No case is dropped and no bound is weakened.
Only the cube is used; the exponent is the whole number 3, which chemlean forms exactly.
"""

from chemlean import *

# --- The monotonicity half of the single step -----------------------------------------------


@theorem
def a_number_between_zero_and_one_has_cube_below_one():
    """Under 0 < R < 1, R^3 < 1.

    This is the order rule for a positive cube that the single step uses: on the positive
    reals, cubing is strictly increasing, so a number strictly below one has its cube strictly
    below one. The hypotheses are consistent (R = 1/2 gives R^3 = 1/8), so this is an ordinary
    implication, not a vacuous one.
    """
    R = unknown("R")
    with given(R > 0, R < 1):
        return show(R**3 < 1)


@theorem
def the_negated_case_puts_x_below_one():
    """Under 0 < R < 1 and R^3 = x, both R^3 < 1 and x < 1.

    This is the chain of the single step without the `x >= 1` hypothesis. From R^3 < 1 and
    R^3 = x, substituting gives x < 1. The hypotheses are consistent (R = 1/2, x = 1/8), so
    the implication is not vacuous; the contradiction appears only when `x >= 1` is added,
    which is the next theorem.
    """
    R, x = unknown("R"), unknown("x")
    with given(R > 0, R < 1, x == R**3):
        return show(R**3 < 1) and show(x < 1) and show(x == R**3)


# --- The micro-implication by the contradiction of the single step --------------------------


@theorem
def g0986():
    """The micro-implication g0986 exactly as the ledger states it.

    Antecedents: `x >= 1`, `R > 0`, `R^3 = x`. Conclusion: `R >= 1`. The proof takes the two
    cases of `R < 1`. On the `R < 1` path, with `R > 0` given, the single step shows `R^3 < 1`
    and then `x < 1`; the given `x >= 1` makes the path contradictory, and `R >= 1` follows.
    On the other path `R >= 1` is already given. The two paths are every case, and both return
    the same claim `R >= 1`.
    """
    R, x = unknown("R"), unknown("x")
    with given(x >= 1, R > 0, x == R**3):
        if R < 1:
            show(R**3 < 1)
            show(x < 1)
            return show(R >= 1)
        return show(R >= 1)


@theorem
def g0986_direct():
    """The same conclusion from the same antecedents, without the case split.

    This is an independent check: `R^3 = x >= 1` and `R > 0` give `R >= 1` directly. It does
    not replace the single step; it records that the conclusion also follows in one algebraic
    step, so the case split and the direct route agree.
    """
    R, x = unknown("R"), unknown("x")
    with given(x >= 1, R > 0, x == R**3):
        return show(R >= 1)


@theorem
def the_antecedents_have_a_model():
    """R = 2, x = 8 satisfies x >= 1, R > 0, R^3 = x and R >= 1.

    A witness that the antecedents are consistent, so the implication is not vacuous on the
    whole hypothesis set. The numbers are exact, and this is a check of one instance, not the
    proof; the general statements above are the proof.
    """
    R = exact("2")
    x = exact("8")
    return show(x >= 1) and show(R > 0) and show(x == R**3) and show(R >= 1)
