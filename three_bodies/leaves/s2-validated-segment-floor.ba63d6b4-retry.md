# s2-validated-segment-floor: ba63d6b4 feature retry

Date: 2026-12-14. Target: `three_bodies/leaves/s2-validated-segment-floor.chem.py` and
`s2-validated-segment-floor.md`. Editable chemlean checkout: `../chemlean` at
`ba63d6b472512d7cc275e7849c7aa8d76eb9db83` (`ba63d6b4`, "Merge pull request #129 from
tinyhumansai/gap-vectors"). Features under test: `vectors`, `encloses`, `hits`,
`taylor_bound`/`mean_value`/`increases` (taylor-mvt), and the series words
(`geometric_sum`, `power_series_tail`). The existing `gronwall` rule was also read and
tried, because the leaf's width estimate is a Gronwall statement. Scope: the full original
validated-segment enclosure, first-exit and gap-floor claim. Run inside
`worktrees/h-polar-leaves`.

## Result

**Blocked. No sorry was removed. No CANDIDATE STRICT result.** None of the three named
sorries can be stated and proved at `ba63d6b4` without weakening or substituting. The
`.chem.py` is unchanged: 10 theorems, the same 3 resting on `sorry`, the same 1 resting on
assumptions. The `.md` is unchanged. Only this retry file was written. The child stays
proved-conditional and non-strict.

The features each do something real, and each is shown below with a probe and its exact hard
limit. None reaches the original claim:

| Sorry (ledger id) | What it needs | Nearest feature | Why the feature cannot remove it |
|---|---|---|---|
| `validated_enclosure_width_tends_to_zero` (DV-08) | a width recursion unrolled over `N` steps plus an `eps`-limit: for every `eps > 0` there exist `h`, `delta` and a finite box list with width `< eps` | `gronwall`, `series`, `encloses`, `exp` | `gronwall`/`series` give a *bound for a fixed motion*, not an existential certificate for every `eps`; `series` has no limit; `encloses` certifies one numeric start and time, not a symbolic family of certificates |
| `exit_time_enclosure_by_interval_newton` (DV-09) | interval Newton isolates a two-sided rational interval around `T*`, and the exit box width tends to 0 | `hits` | `hits` proves a first zero *exists* and gives a deadline, but no two-sided isolation, no `< eps` width, no interval Newton, and it cannot state what happens after the hit |
| `spatial_ks_equations_with_third_body` (DV-21) | the explicit KS regularised spatial system, polynomial, with the third-body tide | `vectors` | `vectors` is scalar-formula sugar for finite algebraic identities; it supplies no KS map, no time rescaling, no polynomiality or no-fixed-point rule, and writing the system is a hand derivation, not a checked claim |

## Chemlean commit and exact outputs

Editable checkout `../chemlean` (the dependency in `pyproject.toml`):

```
$ git -C /home/ubuntu/work/chemlean rev-parse HEAD
ba63d6b472512d7cc275e7849c7aa8d76eb9db83
$ git -C /home/ubuntu/work/chemlean log --oneline -1
ba63d6b4 Merge pull request #129 from tinyhumansai/gap-vectors
```

Commands run from `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, exact
output:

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

$ uv run chemlean --proofs /tmp/s2-validated-segment-floor-ba63-proofs.json three_bodies/leaves/s2-validated-segment-floor.chem.py
three_bodies/leaves/s2-validated-segment-floor.chem.py: not finished (10 theorems; resting 3 on sorry, 1 on assumptions)
/tmp/s2-validated-segment-floor-ba63-proofs.json: ok (7 theorems about every case, checked again)
exit=0
```

Exit 0 does not mean finished: the checker still says `not finished`. The fresh certificate
has format 1, 9 statements, and all 9 have rule `numbers`. It contains no `encloses`, `hits`,
`taylor_bound`, `gronwall`, or series step. So the certificate re-validates only the
pre-existing exact polynomial identities; it supplies no new validated-numerics step.

The 7 checked theorems are the pre-existing: `pair_acceleration_has_the_third_body_tide`,
`far_body_acceleration_in_jacobi_form`,
`the_two_arm_coefficients_are_the_reduced_mass`,
`the_energy_constraint_is_conserved`,
`regularised_equation_gives_the_original_second_derivative`,
`q_second_derivative_with_the_perturbation`, and
`the_inverse_distance_constraint_is_invariant`.

## What each feature can do, and its exact limit

Read at `ba63d6b4`: `docs/specs/vectors.md`, `docs/specs/flows.md`,
`docs/specs/first-hits.md`, `docs/specs/intervals.md`, `docs/specs/series.md`,
`docs/specs/growth.md`, `docs/specs/exp-log.md`, `docs/specs/language.md`, ADRs 36, 38, 41,
42, 43, 44, `src/chemlean/flows.py` (`encloses`), `src/chemlean/intervals.py`
(`taylor_bound`), and `src/chemlean/prover.py` (`hits`, `gronwall`).

### `vectors` (ADR 42, `vectors.md`)

Vectors and matrices are fixed lists; every operation is worked out entry by entry as scalar
formulas, and a vector claim is checked as a scalar claim. Probe (all names plain identifiers):

```
$ uv run chemlean /tmp/s2probe/p_vectors_lagrange.chem.py
/tmp/s2probe/p_vectors_lagrange.chem.py: ok (1 theorems)
```

`lagrange_identity_for_three_entries` passes. So the plane/space component algebra can be
written compactly. It does not become a box claim: there is no interval type, no supremum, no
universal over a box, and no way to attach a vector as an ODE rate. A direct reverse-triangle
floor probe was refused by the prover, `cannot show '... >= 0' for every case`, so even the
scalar-reduction floor is not automatic:

```
$ uv run chemlean /tmp/s2probe/p_vectors_floor.chem.py
/tmp/s2probe/p_vectors_floor.chem.py:18: error: cannot show 'sqrt(...) - sqrt(...) + sqrt(...) >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
```

### `encloses` (ADR 43, `flows.md`)

`encloses(rates, start, time, ...)` proves, for **one exact numeric start** and one exact
numeric time, that a unique motion exists, stays in checked Picard boxes, and meets `goal`
at the end and `always` at every moment. Probe: a numeric spring works, a symbolic start does
not.

```
$ uv run chemlean /tmp/s2probe/p_encloses_num.chem.py
/tmp/s2probe/p_encloses_num.chem.py: ok (1 theorems; resting 1 on assumptions)

$ uv run chemlean /tmp/s2probe/p_encloses_symbolic.chem.py
/tmp/s2probe/p_encloses_symbolic.chem.py:8: error: `start` says where each unknown begins, as in x == 1, not 'x - v == 0'
```

`flows.md` and ADR 43 state the limits that matter here: one start and one stretch of time;
`joined` does not take it; the boxes are not Taylor models and lose accuracy (second order in
`h`); a box of starts, time as an unknown, a return map, and a derivative of the flow are all
explicitly future work. So `encloses` can certify a *concrete* validated segment — the
numeric instance of Parts A and C and a floor claim for that one orbit — but it cannot state
the original theorem, which quantifies over every `eps` and every certificate and is about a
symbolic polynomial field, not one rational start.

### `hits` (ADR 41, `first-hits.md`)

`hits(level, rates, rising_by=c, clock=t, deadline=T, ...)` proves that a level which starts
below zero and rises at a fixed positive rate hits exactly zero by the deadline. Probe:

```
$ uv run chemlean /tmp/s2probe/p_hits.chem.py
/tmp/s2probe/p_hits.chem.py: ok (1 theorems; resting 1 on assumptions)
```

`a_rising_level_hits_zero_by_the_deadline` passes. This is a genuine part of the first-exit
idea: if the crossing level `f - S^2` starts below zero and its rate is bounded below by a
positive constant (which is transversality, an inherited hypothesis), then the first hit
exists and happens by a deadline. But the sorry asks for interval Newton and a shrinking exit
box. `first-hits.md` says `hits` "says nothing about what happens after the hit", "does not
find the hit", shows one hit, and does not cover a tangent rise. It gives a deadline, not a
two-sided rational interval around `T*`, and no width that tends to zero. So it proves at most
the existence skeleton, not the sorry.

### taylor-mvt: `increases` / `mean_value` / `taylor_bound` (ADR 38, `intervals.md`)

These are for a polynomial in one runner. Probe: a quartic Taylor remainder passes; a
root-valued bound is refused.

```
$ uv run chemlean /tmp/s2probe/p_taylor_pass.chem.py
/tmp/s2probe/p_taylor_pass.chem.py: ok (1 theorems; resting 1 on assumptions)

$ uv run chemlean /tmp/s2probe/p_taylor_sqrt_bound.chem.py
/tmp/s2probe/p_taylor_sqrt_bound.chem.py:9: error: the bound has to be a polynomial in unknowns
```

The hard limits (from the spec and `_is_plain`/`_bound`): polynomials only, one runner at a
time, the bound constant must itself be a plain polynomial, no vectors, no rational or root
function, and no strict form. Part C's (C2) remainder is a Lagrange remainder of an ODE
*flow* on a Picard box, and (C3) is a mean-value form with a Jacobian interval; neither is a
single polynomial in one runner with a polynomial constant. Part E's constants `M`, `L`, `C`
are suprema over a compact tube and are not plain polynomials. So taylor-mvt does not reach
DV-03 or DV-04.

### series (`geometric_sum`, `power_series_tail`) (ADR 44, `series.md`)

The series words are `repeats` sugar: they give a bound for *each* number of terms. Probe:

```
$ uv run chemlean /tmp/s2probe/p_series.chem.py
/tmp/s2probe/p_series.chem.py: ok (1 theorems; resting 1 on assumptions)
```

The spec is explicit: "There is no limit. The tail is bounded for each number of terms. That
`D` has a limit, that the series converges, and that the remainder goes to 0 with `n` are not
shown." The result is a claim about steps and cannot be used by `show`/`joined`. So series
cannot supply the `-> 0` in the width sorry, and cannot build on itself to unroll `N` steps
into a theorem.

### `gronwall` (ADR 30, `growth.md`) — read and tried

The width estimate is a Gronwall statement, so this rule was tried even though it predates
`ba63d6b4`. It proves: if `g' <= K g + c` with `K`, `c` fixed, then `g < a E + W`. Probe:

```
$ uv run chemlean /tmp/s2probe/p_gronwall.chem.py
/tmp/s2probe/p_gronwall.chem.py: ok (1 theorems; resting 1 on assumptions)
```

It proves the bound *shape*, but `growth.md` says it does not show that `E` is `e^(K t)` (that
is `joined`'s start), it is a `lasts` claim about a fixed motion, and it has no `eps` and no
limit. The sorry needs exactly the missing parts: the discrete per-step remainder `C h^p`
unrolled over `N = T0/h` steps and the choice of `h`, `delta` for every `eps`. A theorem
`width < a E + W` would be a strictly weaker conclusion than "width tends to zero", so it
would weaken the claim, which the rules forbid.

### `exp` / `log` (ADR 36, `exp-log.md`)

`exp` and `log` of an unknown can be bounded and combined (`e_to_a_sum_is_a_product` passes,
probe `/tmp/s2probe/p_explog.chem.py`: ok). They do not give a limit, an existential over
`eps`, or a bound on the error of a numeric quantity. They cannot construct a certificate.

## Why the full claim is not expressible at `ba63d6b4`

The closing statement (Part E) is:

> For every `eps > 0` there is a rational `h`, order `p`, rational start box, and a finite
> list of rational boxes `B_0,...,B_{N-1}` with a priori boxes `D_j`, and exit box `B_exit`
> of width `< eps`, such that all the interval checks in (C1)-(C5) and (D) pass in exact
> rational arithmetic, each `lowgap_ij(D_j) > d`, and the true orbit lies in these boxes.

Two things in that sentence have no rule:

1. **The existential over certificates.** `encloses` asserts existence and uniqueness of a
   motion for a certificate you hand it, at a fixed numeric start and time. It has no way to
   quantify "for every `eps` there is a certificate", and no way to make `h` or the box list
   depend on `eps` inside a theorem. The language has `given` (universally quantified
   hypotheses) but no existential quantifier over a certificate.
2. **The width limit.** Neither `gronwall` (a fixed-motion bound), the series words (per-n,
   no limit), nor `exp` supplies `-> 0`. `series.md` states the limit is not shown; ADR 43
   leaves higher order and a box of starts as future work.

The floor sub-claim (C4) is not a separate sorry but ledger DV-05: `lowgap_ij = min over
y in D of |y_i - y_j|` over an uncountable box. `encloses`'s `always` claims bound a formula
over its boxes for one numeric motion; there is no term for a minimum over a box, and DV-05
is dropped in the extraction ledger for exactly this reason. The scalar pieces VS-07/VS-08/
VS-09 in the ledger are already checked or are elementary; they are not the whole-box floor.

The spatial Part G (DV-21) is not "write a formula and `show` it". The KS map, the bilinear
sign convention, the time rescaling, `|q| = |u|^2`, and the polynomiality/no-fixed-point
claims are a multi-step hand derivation. `vectors` can hold the components, but there is no
rule that says a written vector system is the KS regularisation of the three-body field. As
the `.md` already says, Form 1 covers 3D without it, so this is optional.

## Attempts made, and why they do not count

- **Numeric `encloses` instance of the planar polynomial field.** `encloses` would accept a
  Part-A-style polynomial field at one rational start and could show `always=[gap > d]` for
  that one trajectory. This is a *concrete instance*, not the original claim, and adding it
  would change the theorem count (forbidden) and would substitute an example (also
  forbidden). It proves the feature works, not the leaf.
- **`hits` for the first exit.** The probe proves first-hit existence and a deadline for a
  level with a certified positive rate. The sorry also asks for interval Newton isolation and
  an exit box of width `< eps`; `hits` gives neither. Replacing the sorry by this would drop
  the width and isolation cases, i.e. narrow the claim.
- **`gronwall` for the width.** The probe proves a bound `g < a E + W`. Dropping the limit
  and the `eps`-existence would weaken "tends to zero".
- **Splitting a sorry.** Splitting `validated_enclosure_width_tends_to_zero` into a proved
  Gronwall bound plus a remaining `sorry` for the limit would change the theorem count and
  would look like narrowing; the original statement stays one sorry.
- **Porting the extraction ledger's elementary rows.** VS-01..VS-23 are already the
  pre-existing checked identities or single algebra/order steps; the checked ones are in the
  file, and the rest do not touch DV-08, DV-09, DV-21. No row supplies the missing rules.

## The genuinely missing validated-numerics step

Kept explicit, as the task asks. The missing rules are, in the order they block the parent:

1. **A certificate-existence and width-limit rule.** Something that says: from a Picard/Taylor
   step with a per-step remainder `C h^p` and a start width `delta`, for every `eps > 0`
   there is a finite box list whose width at the exit is `< eps` — i.e. a discrete Gronwall
   unrolled over `N` steps plus the `eps` choice, with an existential over the certificate.
   `gronwall` gives only the continuous fixed-motion bound, and the series words give no
   limit. This is DV-08.
2. **Interval Newton / root isolation with a width.** A rule that from `f' >= c > 0` on an
   interval produces a two-sided rational interval around the unique root and a box of width
   `< eps`. `hits` gives only existence and a deadline. This is DV-09 and DV-11.
3. **A vector/ODE rule for the KS spatial system.** A rule that relates a written polynomial
   vector field to the KS regularisation, or at least one that certifies polynomiality, no
   fixed points, and monotone time for a written system. `vectors` alone is only scalar
   algebra. This is DV-21.
4. **A whole-box minimum over an uncountable box** for the intrinsic gap floor (DV-05), and
   higher-order Taylor models / a box of starts / time as an unknown for `encloses` (ADR 43).

## Remaining source joins and non-polynomial analytic blockers

Recorded explicitly, unweakened:

- **Source joins (textbook, not read here):** real analyticity of the three-body flow off
  collisions and analytic dependence on initial data; Picard-Lindelof; Lagrange remainder;
  mean value form of an interval extension; Gronwall; Levi-Civita and KS regularisation. The
  child says nothing rests on a paper that was not read. These are DV-01..DV-04 and DV-13..
  DV-19.
- **Non-polynomial analytic blockers:** the gap `1/r_ij` and the root `|x_i - x_j|` (a
  `square` atom and an `inverse` atom) are refused by `_is_plain`, so `taylor_bound`,
  `mean_value`, and `increases` cannot take the physical potential or a root-valued Lipschitz
  constant; the Part E constants `M`, `L`, `C` are suprema over a tube, not plain
  polynomials; interval Newton and the width limit are numerical analysis, not polynomial
  identities.
- **Inherited non-strict sibling:** `s2-transversal-exit-section.md` supplies the crossing
  function `f`, `f'(T*) > 0`, and hypotheses H-lab, H-simple. It is itself a gap and has no
  program. `hits` cannot repair that; it would assume the positive rate as a hypothesis.

## Status

**Blocked for all five features and for `gronwall`.** No sorry was removed, so nothing is
promoted and nothing is CANDIDATE STRICT, even pending a chemlean follow-up PR. The target
`.chem.py` and `.md` are unchanged; theorem counts, sorries, assumptions, parents, other
leaves, chemlean and config are unchanged. Only this retry file was written. The child remains
proved-conditional and non-strict.

Sources read: chemlean ADRs 36, 38, 41, 42, 43, 44; `docs/specs/vectors.md`, `flows.md`,
`first-hits.md`, `intervals.md`, `series.md`, `growth.md`, `exp-log.md`, `language.md`;
`src/chemlean/flows.py`, `src/chemlean/intervals.py`, and the `hits`/`gronwall` functions in
`src/chemlean/prover.py`; this leaf's `.chem.py` and `.md`; and
`m1-extract-s2-validated-segment-floor.md` for the DV-xx ledger ids. No paper was read. No
float run was made; nothing here is a float result.
