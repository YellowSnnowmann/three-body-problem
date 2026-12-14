"""Leaf m2-g3320: stage s performs at most K*s*min(n,s)*|W_s| steps, and ends.

Micro-obligation g3320, consumer T2-M02 under child T2 of LEAF_B.md.  The row is the
"stage finiteness" case: stage s scans P = min(n,s)*|W_s| pairs, each run is cut off at s
steps, and each step has the fixed overhead K.  So each run costs at most K*s steps, and the
total over the P runs is at most K*s*P.

The single step is the finite sum: a finite number P of runs, each of at most K*s steps, adds
up to at most K*s*P, and the sum of that many bounded naturals is finite.  The proof is an
induction over the number of completed runs (`repeats`), carrying the running count `done` and
the running total `total`.  The induction keeps

    total <= K*s*done,   done <= P,   total <= K*s*min(n,s)*|W_s|,

and each step takes one run of cost at most K*s with `done + 1 <= P`.  It holds after any
number of runs, so in particular after the stage's P runs, where `total <= K*s*P`.  The kept
claim `done <= P`, together with the per-step requirement `done + 1 <= P`, says no run after
the P-th is possible: the stage ends.

Joins made by reading (no program checks them): none.  The bound on the number of pairs is the
antecedent `P = min(n, s)*|W_s|` of the micro-implication, not a proved fact.  Every arithmetic
step is exact and checked by chemlean's prover for every real value of the unknowns.

Sources: none used.  No paper is quoted or read.
Floats: none.  Every number is an exact rational or a symbolic unknown.

The theorem carries one assumption class: the per-step facts of `repeats` (`cost >= 0`,
`cost <= K*s`, `done + 1 <= P`).  These are exactly the micro-implication's antecedents: a run
costs a nonnegative number of steps, a run cut off at s steps with per-step overhead K costs at
most K*s, and the stage scans exactly P pairs.  No case is dropped and no bound is widened.
"""

from chemlean import *

# The fixed data of the stage.  n is the number of verifiers, s the stage index, W = |W_s| the
# number of witnesses of length at most s, K the fixed per-step overhead, and P the number of
# scanned pairs.  The micro-obligation's own antecedent is P = min(n, s) * W.
K = unknown("K")
s = unknown("s")
n = unknown("n")
W = unknown("W")
P = unknown("P")

# The running state of the stage: the steps performed so far, the runs completed so far, and
# the cost of the next run.  All three change with the induction.
total = unknown("total")
done = unknown("done")
cost = unknown("cost")


@theorem
def stage_s_performs_at_most_the_bounded_number_of_steps():
    """Stage s performs at most K * s * min(n, s) * |W_s| steps, and no more than P runs.

    Hypotheses, exactly those of micro-obligation g3320:
    - `n >= 0` verifiers and `|W_s| >= 0` witnesses of length at most `s`;
    - the stage index is `s >= 1`, so a run cut off at `s` steps is cut off at at least one;
    - the fixed per-step overhead is `K >= 0`;
    - the stage scans `P = min(n, s) * |W_s|` pairs.

    Each run costs at least 0 steps and, being cut off at `s` steps with overhead at most `K`
    per step, at most `K * s`.  That is the `each` clause.  The induction keeps the running
    bound `total <= K*s*done`, the run cap `done <= P`, and the final bound
    `total <= K*s*min(n,s)*|W_s|`; a step takes one run while `done + 1 <= P`.  Every step of
    the induction is linear arithmetic over the reals, checked for every value of the unknowns.
    """
    with given(n >= 0, s >= 1, W >= 0, K >= 0, P == min(n, s) * W):  # noqa: SIM300
        if n <= s:
            # Here min(n, s) = n.  The bound is K*s*n*W = K*s*P.
            return repeats(
                [(total, total + cost), (done, done + 1)],
                start=[(total, 0), (done, 0)],
                keeps=[
                    total <= K * s * done,
                    done <= P,
                    total <= K * s * min(n, s) * W,
                ],
                new=[cost],
                each=[cost >= 0, cost <= K * s, done + 1 <= P],
                example=[
                    n == 1,
                    s == 2,
                    W == 1,
                    P == 1,
                    K == 0,
                    total == 0,
                    done == 0,
                    cost == 0,
                ],
            )
        # Here s < n, so min(n, s) = s.  The bound is K*s*s*W = K*s*P.
        return repeats(
            [(total, total + cost), (done, done + 1)],
            start=[(total, 0), (done, 0)],
            keeps=[
                total <= K * s * done,
                done <= P,
                total <= K * s * min(n, s) * W,
            ],
            new=[cost],
            each=[cost >= 0, cost <= K * s, done + 1 <= P],
            example=[
                n == 2,
                s == 1,
                W == 1,
                P == 1,
                K == 0,
                total == 0,
                done == 0,
                cost == 0,
            ],
        )
