# h4-k7-clock-lifted-hit: scoped calculus discharges at chemlean e7eb8693

Target: `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py`, against the installed
editable chemlean at commit `e7eb8693` (merge of the by-parts, wave-integral, and
angle-lift features, ADRs 46, 47 and 49).

This note records only what changed in that one program. No other proof program, chemlean
source, tree file, or shared ledger was edited. No parent theorem is claimed closed. Four
named `sorry`s remain, listed below; none was weakened, and every original theorem name and
claim is preserved.

## What now proves, and at what scope

Five original integral `sorry` theorems now prove at their supported scope. The original A17
existence theorem remains a `sorry`; a separate theorem records the supplied-lift result. Where a
rule covers only part of an original claim, the exact remaining part is a named `sorry` (added,
not substituted for the claim).

| Lemma | Theorem (def line) | Rule used | Statement proved |
|---|---|---|---|
| I02 | `sorry_integral_of_abs_sin_over_a_period` | `abs_wave_integral` | `int_0^{2 pi} |sin t| dt = 4` (the exact period value) |
| I02 remainder | `sorry_abs_sin_over_any_interval_of_length_at_most_two_pi` | none | the arbitrary-interval clause is the named sorry below |
| I03 | `sorry_integral_of_abs_cos_over_a_period` | `abs_wave_integral` + `integral` | `int_0^{2 pi} |cos t| dt = 4`, `int_0^{2 pi} cos t dt = 0` |
| I09 | `sorry_integral_of_cos_times_abs_sin` | `abs_wave_integral` closed form | `int_W cos t |sin t| dt = -(1/2) sin(theta0) |sin(theta0)|` |
| I10 | `sorry_integral_of_cos_squared_times_abs_sin` | `abs_wave_integral` | `int_0^{2 pi} cos^2 t |sin t| dt = 4/3` |
| I14 strict | `sorry_integration_by_parts_for_M1` | `by_parts` | the by-parts identity for `theta0 < 2 pi k` |
| I14 remainder | `sorry_integration_by_parts_for_M1_at_zero_width` | none | the zero-width case is the named sorry below |
| A17 scoped | `a_matching_supplied_angle_stays_a_lift` | `lift_angle` | a supplied differentiable matching angle stays a lift |
| A17 full | `sorry_lifted_angle_is_globally_defined` | none | the general existence/path obligation is the named sorry below |

Added helpers, all with the hypotheses their rule requires:

- `abs_sin_over_a_subinterval_is_at_most_four`: for `0 <= a <= b <= 2 pi`,
  `int_a^b |sin t| dt <= 4`, by the window rule.
- `cos_squared_abs_sin_over_a_subinterval_is_at_most_four_thirds`: the same for
  `cos^2 t |sin t|` and `4/3`. The factor `cos^2 t` is a nonnegative even power, so the
  window rule applies.
- `a_matching_supplied_angle_stays_a_lift`: the scoped `lift_angle` theorem.
- `lifted_angle_matches_at_the_start`: a `joined` that consumes the scoped theorem and ties
  its kept claims to the exact start match `x = e cos theta`, `z = e sin theta` and `e > 0`,
  given `x^2 + z^2 > 0`.

## Exact remaining sorries (4)

Actual `--sorries` listing:

```
three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py: not finished
  (42 theorems; resting 13 on the trig circle, 4 on sorry, 13 on assumptions)
  ...:307: theorem 'sorry_abs_sin_over_any_interval_of_length_at_most_two_pi'
    to show: for any real a and length L with 0 <= L <= 2 pi, int_a^{a+L} |sin t| dt <= 4
             (periodicity and a whole-turn change of variable are missing)
  ...:436: theorem 'sorry_integration_by_parts_for_M1_at_zero_width'
    to show: int_W (e-e0) cos t dt = -int_W (de/dt) sin t dt for the zero-width window
             W = [2 pi k, 2 pi k] (by_parts needs distinct ends)
  ...:502: theorem 'sorry_lifted_angle_is_globally_defined'
    to show: continuous lift of the angle of a continuous nonvanishing vector: existence of
             the extended angle motion for a general continuous path (K7-A16/A17)
  ...:513: theorem 'sorry_change_of_variables_angle_time'
    to show: substitution t <-> theta, and periodicity of the majorant
```

- I13, `sorry_change_of_variables_angle_time`, is unchanged and still named.
- I02 remainder: the exact period equality and the subinterval bound are proved; the
  arbitrary interval of length `<= 2 pi` is not, because it needs periodicity and a
  whole-turn change of variable, which the window rule does not give.
- I14 remainder: the strict-orientation case `theta0 < 2 pi k` checked by `by_parts`; the
  degenerate `theta0 = 2 pi k` case is not formable without distinct ends.
- A17 full: the original obligation stays open. `lift_angle` only keeps a supplied
  differentiable angle that already matches at the start; it does not show that a general
  continuous path has such an angle, or extend an angle motion through turns. A17 is not
  described as discharged.

## Commands and actual output

```
$ uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
h4-k7-clock-lifted-hit: t_m <= 6.528 < 6.53 (non-circular dichotomy), r_m <= 1-e0+44 lam
three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py: not finished (42 theorems; resting 13 on the trig circle, 4 on sorry, 13 on assumptions)
  ...:307: theorem 'sorry_abs_sin_over_any_interval_of_length_at_most_two_pi'
    to show: for any real a and length L with 0 <= L <= 2 pi, int_a^{a+L} |sin t| dt <= 4 (periodicity and a whole-turn change of variable are missing)
  ...:436: theorem 'sorry_integration_by_parts_for_M1_at_zero_width'
    to show: int_W (e-e0) cos t dt = -int_W (de/dt) sin t dt for the zero-width window W = [2 pi k, 2 pi k] (by_parts needs distinct ends)
  ...:502: theorem 'sorry_lifted_angle_is_globally_defined'
    to show: continuous lift of the angle of a continuous nonvanishing vector: existence of the extended angle motion for a general continuous path (K7-A16/A17)
  ...:513: theorem 'sorry_change_of_variables_angle_time'
    to show: substitution t <-> theta, and periodicity of the majorant
exit 0
```

```
$ uv run chemlean --proofs /tmp/h4-k7-e7eb8693-proofs.json three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
h4-k7-clock-lifted-hit: t_m <= 6.528 < 6.53 (non-circular dichotomy), r_m <= 1-e0+44 lam
three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py: not finished (42 theorems; resting 13 on the trig circle, 4 on sorry, 13 on assumptions)
/tmp/h4-k7-e7eb8693-proofs.json: ok (16 theorems about every case, checked again)
exit 0
```

```
$ uv run ruff check three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
All checks passed!            exit 0
$ uv run ruff format --check three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
1 file already formatted      exit 0
```

## What the proofs rest on

- All wave steps rest on the trig circle: the rules declare `sin' = cos` and `cos' = -sin`
  and read exact wave values at multiples of a quarter turn. This is the standing the
  already-imported I06a/I07a/I08a/I11a theorems have.
- I02, I03, I09, I10 equalities are unconditional. The I02 and I10 subinterval bounds are
  conditional on the three order facts, as the window rule requires; this is the rule's
  hypothesis, not a weaker claim.
- I14 strict keeps its stated hypotheses: `e(theta0) = e0` (lower boundary vanishes) and
  `theta0 < 2 pi k` (positive width). The upper boundary vanishes exactly because
  `sin(2 pi k) = 0`. The open integral `M1` stays a free number with no value.
- A17 scoped rests on `x^2 + z^2 > 0` throughout and on a supplied angle that already
  matches at the start. Neither is shown here.

## Consumers

- `a_matching_supplied_angle_stays_a_lift` is called by `lifted_angle_matches_at_the_start`
  (the `joined`).
- The other proved theorems in this change (`sorry_integral_of_abs_sin_over_a_period`,
  `abs_sin_over_a_subinterval_is_at_most_four`,
  `sorry_integral_of_abs_cos_over_a_period`, `sorry_integral_of_cos_times_abs_sin`,
  `sorry_integral_of_cos_squared_times_abs_sin`,
  `cos_squared_abs_sin_over_a_subinterval_is_at_most_four_thirds`,
  `sorry_integration_by_parts_for_M1`) have no prover consumer in this file.
- The sharp bounds in `sharp_integral_bounds`, `M1_is_19_22_lam` and `turn_time_below_6_53`
  use the same numbers (`4`, `1/2`, `4/3`, `pi + 1/4`, `2 pi`, `3 pi`, `5 pi`) by reading,
  as the markdown beside the program states. No parent closure is claimed.

## API notes

- **Signed integral end.** The `integral` wave path accepts zero, a fixed ordinary angle, or
  a direct `whole_turn` end, not a half number of pi. So `int_0^{2 pi} cos t dt = 0` uses
  `whole_turn(1)`; `abs_wave_integral` also accepts `2 * pi_angle`. This is the documented
  distinct-atom behaviour, not a missing rule, and no statement was changed to fit it.
- **I09 antiderivative.** The API takes the polynomial `sin^2 t / 2`, not
  `(1/2) sin t |sin t|`; the value is the same closed form and the checker recomputes it.
- **Window scope.** The window rule compares windows of one integrand inside a chosen period
  and needs `c <= a <= b <= d` as given facts. It cannot shift the parameter by a whole
  turn, which is why the I02 arbitrary-interval clause stays a named sorry.
- **by_parts scope.** It needs the ends of a changing unknown to differ, which is why the
  I14 zero-width case stays a named sorry.

## Sources

Read this session: chemlean `docs/specs/language.md`, `docs/specs/integrals.md`,
`docs/specs/angle-lift.md`, ADRs 46, 47, 49, the prover functions `abs_wave_integral`,
`by_parts`, `lift_angle` and the window checker, and the tests
`tests/test_abs_wave_integrals.py`, `tests/test_integration_by_parts.py`,
`tests/test_angle_lift.py`. No outside paper was read and no float was used.
