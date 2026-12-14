# h23-outer-eccentricity-drift: independent feature-retry review

Date: 2026-12-14.

**candidate=false.** The leaf remains blocked and non-strict. No `sorry` was removed, no new
proof step was added, and neither `geometric_sum` nor `power_series_tail` discharges the named
J3 or J5 obligation. There is no candidate awaiting the chemlean follow-up PR.

Chemlean checkout: `/home/ubuntu/work/chemlean`, commit
`6f04e153299ade20f6e562c101820d66d7e436f7` (`6f04e153`).

## Claim and proof audit

- `git diff --exit-code HEAD -- h23-outer-eccentricity-drift.chem.py
  h23-outer-eccentricity-drift.md` exited 0. Both target files are unchanged from their committed
  versions, last touched by commit `c0d55a2a09aef698a819bf60d3019844d8e4ee13`. Thus this retry
  did not weaken the original claim, add an antecedent, or replace a universal statement by cases.
- The program still has seven theorems. Two rest on `sorry` and one on assumptions. The two open
  theorem statements are the original J3 and J5 claims, not smaller scalar or series claims.
- No newly proved step is claimed. The retry file's analysis of the missing mathematics is a
  diagnosis only; it is not counted as proof. The existing J1, J2 and J4 reading joins likewise
  remain outside the proof and keep the whole child non-strict.
- The emitted certificate contains exactly two theorem entries:
  `the_spin_torque_gives_dC_and_dlogH_with_the_stated_constants` (shows 0, 1, 2, 3) and
  `the_ring_moment_of_two_masses_is_nu_a_squared` (show 4). Its five statements all use the
  `numbers` rule. Neither entry mentions or proves either open remainder theorem.

## Fresh commands and exact outputs

All three commands ran from
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`; each exited 0.

```text
$ uv run chemlean three_bodies/leaves/h23-outer-eccentricity-drift.chem.py
three_bodies/leaves/h23-outer-eccentricity-drift.chem.py: not finished (7 theorems; resting 2 on sorry, 1 on assumptions)

$ uv run chemlean --sorries three_bodies/leaves/h23-outer-eccentricity-drift.chem.py
three_bodies/leaves/h23-outer-eccentricity-drift.chem.py: not finished (7 theorems; resting 2 on sorry, 1 on assumptions)
  three_bodies/leaves/h23-outer-eccentricity-drift.chem.py:209: theorem 'the_remainders_and_the_exhaustion_of_p4_terms'
    to show: bounds: K nu relative corrections from inner |b| = O(p^2), c = O(p), octupole (relative p^4), and the dependence on Q, H inside a circuit; hand join J3
  three_bodies/leaves/h23-outer-eccentricity-drift.chem.py:218: theorem 'the_p2_relative_corrections_to_dC_are_frozen_constants_up_to_p4_variation'
    to show: J5: each relative-p^2 factor in (3) (C/(rho H), a^2 l^2, p^2 Q) is its circuit mean plus a relative-p^4 variation (order p^7 in dC/dtheta, the order of T, kept in (3)); what remains after that must be O(p^8) in dC/dtheta

$ uv run chemlean --proofs /tmp/h23-outer-eccentricity-drift-feature-review-proofs.json three_bodies/leaves/h23-outer-eccentricity-drift.chem.py
three_bodies/leaves/h23-outer-eccentricity-drift.chem.py: not finished (7 theorems; resting 2 on sorry, 1 on assumptions)
/tmp/h23-outer-eccentricity-drift-feature-review-proofs.json: ok (2 theorems about every case, checked again)
```

The review certificate was read directly at
`/tmp/h23-outer-eccentricity-drift-feature-review-proofs.json`; the summary above describes its
actual contents.

## Exact blockers

1. **J3 / R1, line 209.** The uniform bounds on all neglected terms and exhaustion of other
   circuit `p^4` contributions are still unproved. The needed multipole estimates, harmonic
   derivative bounds, exact ellipse moments and uniform band constants are not supplied by a
   finite geometric sum. Adding the desired size bounds as givens would assume the conclusion.
2. **J5 / R2, line 218.** The frozen circuit means, retained relative-`p^4` variations and final
   `O(p^8)` remainder are still unproved. Circuit integrals, the flow ODEs and Taylor remainder
   estimates are not supplied by either series word.
3. **Feature mismatch.** The series specification says these words are `repeats`, that `show` and
   `joined` cannot consume their state claims, and that they prove no limit. Their generated state
   unknowns cannot be named. Consequently they cannot attach a numeric tail bound to the leaf's
   named error terms, even for the multipole-tail subpart of J3.

## Record correction

The retry file calls `520484e379c87b74b99959df30a0f07f70de3810` and
`9b53d64f326b5ffaf0e12cd0311525ecff014735` byte hashes. They are actually the two files' Git blob
IDs, confirmed by `git ls-files -s`. Fresh SHA-256 content hashes are respectively
`7553ab29d8ae740073a3278a75539529ca42688a609f7338bf0b10362783634d` and
`fb0cf10c8541059e8f4fd66d3ad58d265043e3a67a17e51cf31b380bdbb8796e`.
This wording error does not change the verdict: the files match `HEAD`, the outputs and open
sorries reproduce, and no strict or candidate closure is supported.
