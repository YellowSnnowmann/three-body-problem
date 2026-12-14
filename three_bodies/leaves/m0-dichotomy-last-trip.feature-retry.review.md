# Independent feature-retry review: m0-dichotomy-last-trip

Date: 2026-12-14. Reviewer target: `m0-dichotomy-last-trip.chem.py` and
`m0-dichotomy-last-trip.feature-retry.md`. Editable chemlean checkout: `/home/ubuntu/work/chemlean`,
main at `6f04e153` (`6f04e153299ade20f6e562c101820d66d7e436f7`). Review run from
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`.

**candidate: false.** The child remains non-strict and `proved-conditional`. There is no pending
strict result to promote. The target program is unchanged from git, and the original markdown is
unchanged. The retry adds only its record and this review.

## Claim preservation

The original obligation is still `the_trip_facts` at
`three_bodies/leaves/m0-dichotomy-last-trip.chem.py:47`. Its `sorry` still names Rolle, strict
concavity from `R'' < 0`, and continuity of `R` across `R = S1`, including nearest-pair uniqueness
for `R >= S1 / 2`. `the_last_trip_dichotomy` still depends on that theorem and on the scalar margin.
No hypothesis, conclusion, case split, bound, or `sorry` was changed or removed. In particular, the
existence-only `hits` prototype described in the retry record is not inserted into the leaf and does
not replace the original hypotheses with `R'(a) > 0` and `R'' <= -c`.

The markdown still separates the hand facts F1 to F4 and their reading joins. No hand proof or
reading join is counted as a chemlean proof here.

## Fresh checks and actual outputs

```text
$ uv run chemlean three_bodies/leaves/m0-dichotomy-last-trip.chem.py
three_bodies/leaves/m0-dichotomy-last-trip.chem.py: not finished (3 theorems; resting 2 on sorry, 2 on assumptions)
EXIT=0

$ uv run chemlean --sorries three_bodies/leaves/m0-dichotomy-last-trip.chem.py
three_bodies/leaves/m0-dichotomy-last-trip.chem.py: not finished (3 theorems; resting 2 on sorry, 2 on assumptions)
  three_bodies/leaves/m0-dichotomy-last-trip.chem.py:47: theorem 'the_trip_facts'
    to show: Rolle, strict concavity from R'' < 0, and that R is continuous across R = S1 (the nearest pair is unique for R >= S1 / 2): hand joins, not checked by a program here
    waiting for it: theorem 'the_last_trip_dichotomy'
EXIT=0

$ uv run chemlean --proofs /tmp/m0-dichotomy-last-trip-feature-review-proofs.json three_bodies/leaves/m0-dichotomy-last-trip.chem.py
three_bodies/leaves/m0-dichotomy-last-trip.chem.py: not finished (3 theorems; resting 2 on sorry, 2 on assumptions)
/tmp/m0-dichotomy-last-trip-feature-review-proofs.json: ok (1 theorems about every case, checked again)
EXIT=0
```

The certificate was inspected, not just the replay summary. It contains one theorem entry,
`finitely_many_turns_give_a_margin`, with `shows: [0, 1]`. Both statements use the `numbers` rule:
one checks the inequality from `R_n <= S`, and the other checks positivity of `B / (4 S)`. Its atoms
are the scalar energy/radius unknowns and their inverses. There is no certificate entry for
`the_trip_facts` or `the_last_trip_dichotomy`, and no `hits`, `mean_value`, `increases`, or
`taylor_bound` certificate. Thus the successful replay verifies only the existing scalar arithmetic;
it does not verify any trip fact or the dichotomy. Exit status 0 on the plain and `--sorries` runs
does not mean finished, as their explicit `not finished` lines show.

## Exact blockers

1. **The original `sorry` remains open at line 47.** The child needs the universal trip facts, not a
   special sufficient condition for one hit.
2. **Rolle and strict concavity for the implicit physical `R(t)` are not chemlean-checked.** The
   polynomial/free-runner interval rules do not supply these statements or an intermediate point.
3. **At-most-one-turn and post-hit behaviour remain open.** `hits` supplies existence of a first zero
   for its own rising-level hypotheses; it does not count all zeros or prove what follows the hit.
4. **Continuity across `R = S1` remains a geometric reading join.** Nearest-pair uniqueness for
   `R >= S1 / 2` is not established by any new certificate.

The retry record's `/tmp` probes are exploratory evidence about feature limits, not new proof steps
in this child. Accordingly, no newly claimed step is promoted on their basis. The author's blocked
status and lack of a candidate strict result are confirmed.
