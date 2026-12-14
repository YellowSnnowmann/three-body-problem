"""Micro-obligation g2930 for consumer H72-15 of `H72` under parent H7.

Canonical micro-obligation g2930, consumer H72-15 (child H72, row H72-15 of
m1-extract-h72.md).  Ledger entry: undefined.

Exact hypotheses:  A >= 0, B >= 0, 0 < x <= 1,  |T_stop| <= A*x^(2n),
|Delta| <= B*x^(l-2),  2n >= l - 2,  T_launch = T_stop - Delta.
Exact conclusion:  |T_launch| <= (A+B) * x^(l-2).
Single step: triangle inequality and x^(2n) <= x^(l-2).

Status: CANDIDATE EVIDENCE, NOT A STRICT CLOSURE OF THE LITERAL CLAIM.

The literal general statement cannot be written in chemlean.  Its exponents are
symbolic: `x ** (2 * n)` and `x ** (l - 2)` with `n` and `l` unknowns.  The
power of an unknown needs a whole-number exponent that is a Python int
(`Unknown.__pow__` in chemlean's prover), and there is no whole-number-typed
unknown in the language, so both powers raise

    ChemError: the power of an unknown has to be a whole number.

m1-extract-h72.md records the same limit as D-EXP-SCHEMA: "chemlean has no
symbolic integer exponent variables in this form; only the concrete instances
H72-02 to H72-14 are expressible.  The schema is outside the prover's fragment,
not a mathematical gap."  So the exact conclusion, which mentions x^(l-2), never
reaches the checker.

What this program DOES check, exactly:
  * `the_triangle_inequality`: |T_stop - Delta| <= |T_stop| + |Delta| for all
    reals, the first half of the single step, with no hypotheses.
  * `the_launch_bound_from_a_power_comparison`: the assembly.  If A >= 0,
    B >= 0, |T_stop| <= A*P, |Delta| <= B*Q and P <= Q, then
    |T_stop - Delta| <= (A+B)*Q.  P and Q are the two power values; the premise
    P <= Q is exactly x^(2n) <= x^(l-2).  This is an auxiliary lemma, NOT the
    micro-obligation: it takes the power comparison as a premise because the
    fragment cannot derive it.  The premise is not the desired conclusion, but
    supplying it is the join that stops a strict closure.
  * `concrete_instances_of_the_power_comparison`: on 0 < x <= 1, x^(2n) <=
    x^(l-2) checked literally for every pair (n, l) in a bounded grid with
    2n >= l - 2.  A finite check of the mechanism, not a proof for every n, l.
  * `the_antecedents_have_a_model`: non-vacuity of the power comparison at exact
    rational data (x = 1/2).

What this program does NOT claim:
  * It does not prove the literal g2930 for arbitrary n and l; chemlean cannot
    state it with the existing rules.
  * It uses no `sorry`, no cited source, no A06 integral, no A15 trigonometry,
    no wave-integral composition, no float, and no composition dependency on
    another leaf.  The desired conclusion is not among the givens.

Joins made by reading (no program checks them): the single identification that
the two power values of the general claim are the atoms P <= Q of the assembly
lemma.  That bridge from x^(2n), x^(l-2) to P, Q is a definitional reading of the
exponent notation, which no program can check in this fragment.  Under the rule
"no hand join" it is what keeps this file from strict closure.
"""

from chemlean import *


@theorem
def the_triangle_inequality():
    """For all reals ts and d: |ts - d| <= |ts| + |d|.

    No hypotheses.  This is the first half of the single step, with T_stop and
    Delta read as plain reals.
    """
    ts = unknown("ts")
    d = unknown("d")
    return show(abs(ts - d) <= abs(ts) + abs(d))


@theorem
def the_launch_bound_from_a_power_comparison():
    """The assembly, with the power comparison P <= Q as a premise.

    For all reals ts, d, A, B, P, Q: A >= 0, B >= 0, |ts| <= A*P, |d| <= B*Q and
    P <= Q imply |ts - d| <= (A+B)*Q.

    This is an auxiliary lemma and not the micro-obligation.  ts = T_stop,
    d = Delta, P = x^(2n), Q = x^(l-2).  The premise P <= Q is the single step
    x^(2n) <= x^(l-2); here it is assumed, because the fragment cannot state or
    derive symbolic powers.  The desired conclusion is not assumed.
    """
    ts = unknown("ts")
    d = unknown("d")
    A = unknown("A")
    B = unknown("B")
    P = unknown("P")
    Q = unknown("Q")
    with given(A >= 0, B >= 0, abs(ts) <= A * P, abs(d) <= B * Q, P <= Q):
        return show(
            abs(ts - d) <= (A + B) * Q,
            using=[
                abs(ts - d) <= abs(ts) + abs(d),
                abs(ts) <= A * Q,
                abs(d) <= B * Q,
            ],
        )


@theorem
def concrete_instances_of_the_power_comparison():
    """On 0 < x <= 1: x^(2n) <= x^(l-2) for each concrete pair with 2n >= l - 2.

    The pair (n, l) ranges over a bounded grid, kept to whole numbers so the
    exponent notation is literal.  This checks the mechanism the general step
    needs; a finite grid is not the obligation's "every n, l with 2n >= l - 2".
    """
    x = unknown("x")
    with given(x > 0, x <= 1):
        ok = True
        for order in range(2, 13):
            for n in range(0, 8):
                if 2 * n >= order - 2:
                    ok = ok and show(x ** (2 * n) <= x ** (order - 2))
        return ok


@theorem
def the_two_instances_h72_uses():
    """The two concrete pairs H72 uses: (n, l) = (6, 5) and (8, 7).

    On 0 < x <= 1 these give x^12 <= x^3 and x^16 <= x^5, the concrete power
    comparisons H72-13 and H72-14.  Recorded here to tie the mechanism to the
    pairs the parent actually consumes.
    """
    x = unknown("x")
    with given(x > 0, x <= 1):
        return show(x ** (2 * 6) <= x ** (5 - 2)) and show(x ** (2 * 8) <= x ** (7 - 2))


@theorem
def the_antecedents_have_a_model():
    """Non-vacuity of the power comparison at exact rational data.

    At x = 1/2, which meets 0 < x <= 1, the program checks x^12 > 0 and
    x^12 <= x^3, so the power comparison the general step would need is not
    empty on the two values H72 uses.
    """
    x = unknown("x")
    with given(x == 1 / 2, x > 0, x <= 1):
        return show(x ** (2 * 6) > 0) and show(x ** (2 * 6) <= x ** (5 - 2))
