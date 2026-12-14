# Independent review: h11 retry at chemlean ba63d6b4

Date: 2026-12-14. **candidate=true**. The partial target is accepted only for
the five new standalone vector theorems. The leaf is not strict.

The review used a temporary source archive of exactly
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (merge of PR #129). The editable
checkout had since advanced to `50ac9f027c666b5514ba87e1a7adbeb086b1dd38`;
an isolated ba63d6b4 package was therefore used for the final fresh checks.
The same checker results also reproduced on the later editable checkout.

## Scope and proof review

* The diff preserves every pre-existing scalar theorem verbatim. It replaces
  the combined sorry-bearing `vector_and_dynamical_joins` with separate proof
  obligations and named sorries, and updates `h11_chain` to call them. No old
  hypothesis or conclusion is weakened, widened, dropped, or replaced by an
  example.
* The candidate-strict scope is exactly
  `inner_spin_is_bounded_by_the_norms`,
  `outer_spin_is_bounded_by_the_norms`,
  `pair_centre_lies_inside_the_diameter`,
  `a_bounded_square_gives_a_bounded_length`, and
  `gaps_obey_the_triangle_inequality`.
  These prove, respectively, the two cross-product norm bounds, convexity of
  the squared pair-centre distance, the nonnegative square-to-length step, and
  the vector triangle inequality.
* Every scalar variable in these five theorems is introduced by plain
  `unknown(...)`; the vectors are built only from those unknowns. There are no
  example-only witnesses, hidden assumptions, new `sorry` steps, or hand/read
  joins inside the stated theorem obligations. The later identification of
  these generic vector facts with the physical Jacobi variables is not promoted
  to a strict proof of the whole leaf.
* J2's former algebraic sorry is covered by the four stated vector lemmas.
  J3's triangle-inequality part is covered by the fifth. The source join J1 and
  the continuity/interval-crossing part of J3 remain explicit sorries; neither
  is silently discharged by the new certificates.
* The retry file's status is correctly scoped: the five new theorems remain
  **CANDIDATE STRICT**, pending the chemlean follow-up PR, not strict now. The
  h11 leaf remains partial/not strict, and no count or parent promotion is
  supported by this review.

## Fresh checks at ba63d6b4

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, with
`chemlean` supplied from the isolated temporary ba63d6b4 source archive.

```
$ uv run --isolated --no-project --with /tmp/chemlean-ba63-review chemlean three_bodies/leaves/h11-diameter-from-spin.chem.py
three_bodies/leaves/h11-diameter-from-spin.chem.py: not finished (13 theorems; resting 3 on sorry, 8 on assumptions)
```

Exit status 0.

```
$ uv run --isolated --no-project --with /tmp/chemlean-ba63-review chemlean --sorries three_bodies/leaves/h11-diameter-from-spin.chem.py
three_bodies/leaves/h11-diameter-from-spin.chem.py: not finished (13 theorems; resting 3 on sorry, 8 on assumptions)
  three_bodies/leaves/h11-diameter-from-spin.chem.py:142: theorem 'jacobi_energy_and_spin_are_the_notes'
    to show: J1: E and L of notes 95/183 are total energy and spin over mu12, weights 1, m3/m2, m3/m1; the mass ratios are positive proper fractions that no whole-number `given` case can witness, and the velocity and spin transformation is a source join
    waiting for it: theorem 'h11_chain'
  three_bodies/leaves/h11-diameter-from-spin.chem.py:154: theorem 'nearest_pair_tie_is_an_interval_crossing'
    to show: J3: gaps are continuous in time and the sets with a unique nearest pair are open, so a tie of nearest gaps is an interval-crossing; `hits` only shows a first zero of a level rising at a fixed positive rate and cannot show that a continuous gap difference that is nonzero at one time stays nonzero on the connected prefix
    waiting for it: theorem 'h11_chain'
```

Exit status 0. Exactly two sorry steps remain; the summary's third sorry-
resting theorem is `h11_chain`, which calls both.

```
$ uv run --isolated --no-project --with /tmp/chemlean-ba63-review chemlean --proofs /tmp/h11-diameter-from-spin-ba63-review-proofs.json three_bodies/leaves/h11-diameter-from-spin.chem.py
three_bodies/leaves/h11-diameter-from-spin.chem.py: not finished (13 theorems; resting 3 on sorry, 8 on assumptions)
/tmp/h11-diameter-from-spin-ba63-review-proofs.json: ok (10 theorems about every case, checked again)
```

Exit status 0. The certificate is 32157 bytes, with SHA-256
`c363e107df09d0f1d3e7273a57660dcac0b1f414b33b9aaef591ee217987a6c5`.

## Actual certificate inspection

The JSON has `format: 1`, 10 theorem entries and 20 statement entries. It
certifies the five pre-existing proved scalar theorems plus exactly the five
new candidate theorems named above. All 20 statements use the `numbers` rule;
`start`, `throughout`, and `goal` are empty throughout. The new cross-product
and triangle certificates include their explicit root/nonnegativity steps, and
the pair-centre and square-to-length certificates include their declared
`given` hypotheses. There is no certificate entry for either sorry-bearing
theorem or for `h11_chain`.

A fresh ruff comparison also agrees with the retry note: 11 findings remain on
the current file versus 13 at HEAD, all on unchanged pre-existing theorem
lines; the five new theorem bodies add none.

## Remaining blockers

1. **J1:** the reduced-mass energy/spin identification, positive proper-fraction
   mass-ratio definitions, and velocity/spin coordinate transformation remain
   a named source join.
2. **J3:** continuity, openness of the unique-nearest-pair sets, and the
   connected-prefix interval-crossing argument remain a named analytic join.
   The proved vector triangle inequality does not remove this blocker.
3. **Promotion:** the chemlean follow-up PR is still required before any of the
   five candidate theorems can be called strict. The partial target does not
   make h11 strict.
