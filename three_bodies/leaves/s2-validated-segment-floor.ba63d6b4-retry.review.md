# Independent review: s2-validated-segment-floor ba63d6b4 retry

Date: 2026-12-14. Reviewer: independent of the retry author.

**candidate=false.** This is not a strict proof and is not promoted. The useful next step is a
chemlean follow-up PR for the missing validated-numerics rules, followed by a new proof attempt.
No such follow-up can make the present file strict retroactively.

The editable chemlean checkout was freshly confirmed at
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`, "Merge pull request #129 from
tinyhumansai/gap-vectors").

## Fresh checks

Run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
$ uv run chemlean three_bodies/leaves/s2-validated-segment-floor.chem.py
three_bodies/leaves/s2-validated-segment-floor.chem.py: not finished (10 theorems; resting 3 on sorry, 1 on assumptions)
exit=0

$ uv run chemlean --sorries three_bodies/leaves/s2-validated-segment-floor.chem.py
three_bodies/leaves/s2-validated-segment-floor.chem.py: not finished (10 theorems; resting 3 on sorry, 1 on assumptions)
  three_bodies/leaves/s2-validated-segment-floor.chem.py:122: theorem 'validated_enclosure_width_tends_to_zero'
    to show: validated_enclosure_width_tends_to_zero
  three_bodies/leaves/s2-validated-segment-floor.chem.py:128: theorem 'exit_time_enclosure_by_interval_newton'
    to show: exit_time_enclosure_by_interval_newton
  three_bodies/leaves/s2-validated-segment-floor.chem.py:134: theorem 'spatial_ks_equations_with_third_body'
    to show: spatial_ks_equations_with_third_body
exit=0

$ uv run chemlean --proofs /tmp/s2-validated-segment-floor-ba63-review-proofs.json three_bodies/leaves/s2-validated-segment-floor.chem.py
three_bodies/leaves/s2-validated-segment-floor.chem.py: not finished (10 theorems; resting 3 on sorry, 1 on assumptions)
/tmp/s2-validated-segment-floor-ba63-review-proofs.json: ok (7 theorems about every case, checked again)
exit=0
```

Exit status 0 does not make the file finished or strict.

## Actual certificate

The fresh JSON certificate has `format: 1`, seven theorem entries, and nine statements. Every
statement has rule `numbers`. There is no `encloses`, `hits`, `taylor_bound`, `gronwall`, series,
or other validated-numerics statement. The seven entries are exactly:

- `pair_acceleration_has_the_third_body_tide`;
- `far_body_acceleration_in_jacobi_form`;
- `the_two_arm_coefficients_are_the_reduced_mass`;
- `the_energy_constraint_is_conserved`;
- `regularised_equation_gives_the_original_second_derivative` (two statements);
- `q_second_derivative_with_the_perturbation` (two statements);
- `the_inverse_distance_constraint_is_invariant`.

The only nonempty `given` in the certificate is the expected `m1 > 0, m2 > 0` for the reduced-mass
identity. The certificate therefore re-checks pre-existing exact algebra. It certifies none of the
three open theorems and supplies no new strict obligation.

## Scope and claim audit

`git diff -- three_bodies/leaves/s2-validated-segment-floor.chem.py
three_bodies/leaves/s2-validated-segment-floor.md` is empty. Before this review file, status for
the target pair and retry showed only the untracked retry markdown. Thus the retry did not alter a
statement, replace a general claim by a numeric example, drop a spatial case, or change counts.
All unknown declarations use plain identifiers: `m1`, `m2`, `m3`, `x1`, `x2`, `x3`, `s12`, `s13`,
`s23`, `w1`, `w2`, `o1`, `o2`, `ep`, `P1`, `P2`, `k`, `sg`, `d1`, `d2`, `e1`, and `e2`.

The retry correctly keeps the full original scope: the arbitrary-`eps` validated enclosure and
width limit, interval-Newton isolation and shrinking exit box, and the explicit spatial KS system.
It also keeps the whole-box gap floor visible rather than treating the seven algebraic identities
as that claim. Numeric `encloses`, first-hit existence with a deadline, and a fixed-motion
Gronwall bound would each cover only a proper part of an open claim. The retry does not substitute
any of them for the original theorem.

No hand or source-reading join is placed inside a newly claimed strict obligation, because no new
strict obligation is claimed. The existing hand joins remain explicit in the target file and
markdown: analytic flow and dependence, Picard-Lindelof, Taylor/Lagrange remainder, mean-value
interval extension, Gronwall, Levi-Civita/KS regularisation, and the inherited transversal-exit
hypotheses. The retry identifies these as unproved joins rather than checker results. No paper or
float computation is presented as a proof.

The scoped-only status is accurate: the leaf stays **proved-conditional and non-strict**. The
retry's feature probes are examples and diagnostics, not certificates for this target; the fresh
target certificate confirms that distinction.

## Remaining blockers at ba63d6b4

1. **DV-08, width and certificate existence.** `gronwall` gives a fixed-motion bound, and the
   series words give finite-stage bounds without a limit. `encloses` handles a supplied exact
   numeric start and time. None proves that for every `eps > 0` a finite rational certificate
   exists with exit width below `eps`; the discrete step recursion and limit remain open.
2. **DV-09, exit isolation and width.** `hits` can provide first-hit existence and a deadline under
   its positive-rate hypotheses. It does not provide two-sided interval-Newton isolation, a
   rational interval around `T*`, a shrinking exit box, or post-hit behaviour. Replacing the sorry
   by `hits` would drop required conclusions.
3. **DV-21, spatial KS system.** `vectors` reduces finite vector algebra to scalar formulas. It
   does not derive or certify the KS map, time rescaling, third-body tide, polynomial field,
   no-fixed-point property, or monotone time. Form 1 still covers the spatial Cartesian claim;
   the optional regularised spatial system remains explicitly unwritten.
4. **DV-05 and supporting validated numerics.** A whole-box minimum, a box of starts, higher-order
   Taylor models, and the required root/inverse bounds are not established by the emitted target
   certificate. These remain supporting gaps, not silently proved side effects of the probes.

## Disposition

The author result is confirmed. There is no proof diff to approve and no basis for `candidate=true`.
Keep all three sorries and the existing assumptions accounting unchanged. Any future strict
candidate must land the necessary chemlean proof rules and certificates through the required
follow-up PR process, then prove the unweakened target claims and pass independent review again.
