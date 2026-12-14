"""Micro-obligation g2927 for consumer H43NF-17 (`h43-herman-normal-form`).

Canonical micro-obligation g2927, as extracted by
m1-extract-h43-herman-normal-form.md (row H43NF-17).  Exact hypotheses: p > 0, N >= 3 and
J >= 3 integers.  Exact conclusion: p^N / p^3 = p^(N-3) and p^J / p^3 = p^(J-3).  Single
step: quotient of integer powers.

Status of this program: CANDIDATE EVIDENCE, NOT A STRICT PROOF OF THE LITERAL CLAIM.

The literal conclusion cannot be written in chemlean.  Exponentiation of an unknown needs a
whole-number exponent that is a Python int:

    >>> p ** N   with N = unknown("N")
    ChemError: the power of an unknown has to be a whole number

There is no whole-number-typed unknown in the language; `unknown` names a real number (see
docs/specs/language.md and docs/specs/each-n.md, which says a count `n` need not be a whole
number and that `for_each_n` carries no integer parameter).  So `p**N` and `p**(N - 3)` cannot
be formed, and the exact conclusion cannot be stated, let alone checked.

What this program DOES check, exactly, under p > 0:
  * `the_N_quotient_law_by_induction`: the induction form of the N-instance.  The state
    variables pN and pNm3 start at 1 = p^0 and 1/p^3 = p^-3, and each step multiplies both
    by p.  By `repeats` (proof by induction on the number of steps), after every number of
    steps n >= 0 one has pN / p^3 == pNm3; read through pN = p^n and pNm3 = p^(n-3), that is
    p^n / p^3 = p^(n-3).  The J-instance is the same induction, run separately so that N
    and J range over step counts independently.
  * `literal_exponent_spot_checks`: for each n in 3..20, the literal chemlean statement
    p**n / p**3 == p**(n - 3) is checked directly.  This is a finite check of the notation,
    not a proof for every N.

The identification pN = p^n and pNm3 = p^(n-3) is the definition of the integer power as
repeated multiplication.  No chemlean program makes that identification, because the
language cannot write p^n with n a variable.  Under the task's rule "no hand join", that
by-reading identification is what stops strict closure: the induction proves a recurrence,
the obligation asks for the exponent notation, and the bridge between them is not machine
checked.  The finite spot checks show the two agree on every n in 3..20, but a finite range
is not the obligation's "every integer N >= 3".

What this program does NOT claim:
  * It does not prove the literal symbolic statement p^N/p^3 = p^(N-3) for arbitrary integer
    N; chemlean cannot express it with the existing rules.
  * It does not use a `sorry`, a cited source, an A06 integral, A15 trigonometry, a
    wave-integral composition, a float, or a hidden desired conclusion in the givens.
  * The induction hypotheses are only p > 0; N and J are step counts, not givens.  It proves
    the identity for every step count n >= 0, which includes N, J >= 3.  The lower bound 3
    is not used, and no case of the micro-implication is dropped.

Joins by reading: the single one described above, pN = p^n and pNm3 = p^(n-3) at step n.
That is a definitional identification, not a mathematical lemma, but no program checks it,
so this file is candidate evidence for g2927 and not its strict closure.
"""

from chemlean import *


@theorem
def the_N_quotient_law_by_induction():
    """Under p > 0: the induction form of p^N / p^3 = p^(N-3).

    Let pN start at 1 and pNm3 start at 1/p^3, and let one step multiply both by p.  The
    kept equality pN / p^3 == pNm3 holds at the start (1/p^3 == 1/p^3) and is kept by each
    step (multiply both sides by p).  So it holds after any number of steps.  At step n the
    pair (pN, pNm3) is (p^n, p^(n-3)); this is the N-instance for n = N.
    """
    p = unknown("p")
    pN = unknown("pN")
    pNm3 = unknown("pNm3")
    with given(p > 0):
        return repeats(
            [(pN, pN * p), (pNm3, pNm3 * p)],
            start=[(pN, 1), (pNm3, 1 / p**3)],
            keeps=[pN / p**3 == pNm3],
        )


@theorem
def the_J_quotient_law_by_induction():
    """Under p > 0: the induction form of p^J / p^3 = p^(J-3).

    The same induction as the N-instance, with its own state variables and its own step
    count, so J ranges independently of N.  At step j the pair (pJ, pJm3) is
    (p^j, p^(j-3)); this is the J-instance for j = J.
    """
    p = unknown("p")
    pJ = unknown("pJ")
    pJm3 = unknown("pJm3")
    with given(p > 0):
        return repeats(
            [(pJ, pJ * p), (pJm3, pJm3 * p)],
            start=[(pJ, 1), (pJm3, 1 / p**3)],
            keeps=[pJ / p**3 == pJm3],
        )


@theorem
def literal_exponent_spot_checks():
    """Under p > 0: p^n / p^3 == p^(n-3) for each n in 3..20, written literally.

    A finite check that the exponent notation agrees with the recurrence of the two
    inductions on the range 3..20.  It is evidence for the reading, not a proof for every
    integer N or J.
    """
    p = unknown("p")
    with given(p > 0):
        ok = True
        for n in range(3, 21):
            ok = ok and show(p**n / p**3 == p ** (n - 3))
        return ok
