# h323-diagonal-neighborhood: taylor-mvt feature retry

Date: 2026-12-14. Feature: **taylor-mvt** (`increases`, `mean_value`, `taylor_bound`, ADR 38).
Target: `three_bodies/leaves/h323-diagonal-neighborhood.chem.py` and its `.md`.
Scope: only the original sine-chord and diagonal-neighborhood obligations, unchanged. No claim is
weakened, no antecedent is added, and no universal statement is replaced by sample angles.
Worktree: `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`, branch `h-polar-leaves`,
head `03a4f4f35f07d81e6885abdfe2b7008b543e1565`.

## Result

**Blocked.** The feature cannot remove the leaf's one sorry, the sine chord. The `.chem.py` and
`.md` are unchanged: same 12 theorems, same 1 sorry, same assumptions. Nothing is promoted, not
even as a candidate strict result. The 11 theorems that chemlean already checks are unchanged and
still pass; they are scalar arithmetic and do not need the new rules.

## Chemlean version and exact outputs

The task names editable chemlean `6f04e153`. That is the checkout used:

```
$ git -C /home/ubuntu/work/chemlean rev-parse HEAD
6f04e153299ade20f6e562c101820d66d7e436f7
```

Commands run from the worktree, exact output:

```
$ uv run chemlean three_bodies/leaves/h323-diagonal-neighborhood.chem.py
three_bodies/leaves/h323-diagonal-neighborhood.chem.py: not finished (12 theorems; resting 1 on sorry, 11 on assumptions)
EXIT:0

$ uv run chemlean --sorries three_bodies/leaves/h323-diagonal-neighborhood.chem.py
three_bodies/leaves/h323-diagonal-neighborhood.chem.py: not finished (12 theorems; resting 1 on sorry, 11 on assumptions)
  three_bodies/leaves/h323-diagonal-neighborhood.chem.py:124: theorem 'the_sine_inequality_is_by_hand'
    to show: sin concave on [0, pi/2] with equal values at 0 and pi/2 chord: elementary, not run here
EXIT:0

$ uv run chemlean --proofs /tmp/h323-diagonal-neighborhood-feature-proofs.json three_bodies/leaves/h323-diagonal-neighborhood.chem.py
three_bodies/leaves/h323-diagonal-neighborhood.chem.py: not finished (12 theorems; resting 1 on sorry, 11 on assumptions)
/tmp/h323-diagonal-neighborhood-feature-proofs.json: ok (11 theorems about every case, checked again)
EXIT:0
```

The proofs file re-checks the 11 theorems that carry a `shows` list. The sorry has none. This is
the same state as before the retry.

## The exact sorry

`three_bodies/leaves/h323-diagonal-neighborhood.chem.py:124`:

```python
return sorry("sin concave on [0, pi/2] with equal values at 0 and pi/2 chord: elementary, not run here")
```

It stands for Jordan's inequality `sin(e) >= (2/pi) e` on `0 <= e <= pi/2`, which the markdown
(section 6) proves by hand from the concavity of `sin`. The leaf uses it only to turn
`|sin(phi)| <= r/2` into `dist(phi, pi Z) < r`.

## What was read

Read in the chemlean checkout at `6f04e153`:

- `docs/specs/intervals.md`, `docs/specs/language.md` (rules table and the limits list),
  `docs/specs/certificates.md` (the `increases` step), and `docs/adr/0038-intervals-and-taylor-bounds.md`.
- `docs/adr/0034-exact-waves-at-a-symbolic-angle.md`, for what the exact `sin`/`cos` atoms give.
- `src/chemlean/intervals.py` (`increases`, `mean_value`, `taylor_bound`) and
  `src/chemlean/prover.py` (`_is_plain`, `_is_wave_polynomial`, `_runner`).

Read here: the target `.chem.py` and `.md` in full. The three-body sources behind the joins J1 to
J9 were not re-read for this retry.

## Why the feature cannot reach the sorry

All three words require their function and their interval ends to be a **polynomial in unknowns**.
`intervals.py` calls `_is_plain`, and `_is_plain` refuses a formula with any atom of kind `trig`,
`pi_symbol`, `whole`, or `whole_turn`. ADR 38 says the same: "It is for polynomials." The chord
has both a `trig` atom (`sin(e)`) and a `pi_symbol` atom (`pi_angle`), so it is refused before a
proof is attempted.

The chord is statable with the exact symbolic wave from ADR 34, but not provable:

```
$ uv run chemlean /tmp/h323scratch/p5.chem.py
/tmp/h323scratch/p5.chem.py:8: error: cannot show '(pi sin(e) - 2 e) / (pi) >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
EXIT:1
```

That probe is

```python
e = unknown("e")
with given(pi_angle > 0, e >= 0, e <= pi_angle / 2):
    return show(sin(e) >= 2 * e / pi_angle)
```

The exact wave reaches the two ends of the chord but no point in between:

```
$ uv run chemlean /tmp/h323scratch/p4.chem.py
/tmp/h323scratch/p4.chem.py: ok (1 theorems)
EXIT:0
```

which is `show(sin(pi_angle / 2) == 1)`. That is one exact point, not the chord, and it is not
offered as the obligation.

The three new words each refuse a wave directly:

```
$ uv run chemlean /tmp/h323scratch/t4.chem.py
/tmp/h323scratch/t4.chem.py:8: error: the function has to be a polynomial in unknowns
EXIT:1        # taylor_bound(sin(u), by=u, at=0, end=1, order=3, bound=2)

$ uv run chemlean /tmp/h323scratch/p3.chem.py
/tmp/h323scratch/p3.chem.py:8: error: the function has to be a polynomial in unknowns
EXIT:1        # mean_value(sin(e), by=e, start=0, end=1, lower=0)

$ uv run chemlean /tmp/h323scratch/p2.chem.py
/tmp/h323scratch/p2.chem.py:8: error: the antiderivative has to be a polynomial in unknowns
EXIT:1        # increases(sin(e) + e, by=e, start=0, end=1)
```

Even with a polynomial in place of `sin`, the `pi` atom would still be refused: `_is_plain`
refuses `pi_symbol`, and the chord's line `2e/pi` contains it. The `pi` in the language is also
inexact, so it cannot appear in a theorem at all:

```
$ uv run chemlean /tmp/h323scratch/p6.chem.py
/tmp/h323scratch/p6.chem.py:7: error: 1.570796327 ± 2.1e-10 is not exact, so nothing can be proved for every case with it
EXIT:1
```

## What the exact-wave fragment does and does not give

ADR 34 gives the circle `s^2 + c^2 = 1`, the addition law, values at whole and half turns, and
the rates `s -> c` and `c -> -s` by the chain rule. It gives no order between an angle and its
wave. Two probes:

```
$ uv run chemlean /tmp/h323scratch/p7.chem.py
/tmp/h323scratch/p7.chem.py: ok (1 theorems)
EXIT:0        # show(sin(e)**2 <= 1)

$ uv run chemlean /tmp/h323scratch/p1.chem.py
/tmp/h323scratch/p1.chem.py:8: error: cannot show 'sin(e) >= 0' for every case. It may still be true: split it into smaller steps, or name what helps with show(claim, using=[...])
EXIT:1        # with given(e >= 0, e <= pi_angle / 2): show(sin(e) >= 0)
```

So even the sign of `sin` on `[0, pi/2]` is outside the prover. The chord needs more than the
sign: it needs the concave shape.

## Why no other route in this checkout works

- **`lasts`.** The chord difference `F(e) = sin(e) - 2e/pi` is not monotone: its rate
  `cos(e) - 2/pi` is positive near `0` and negative near `pi/2`. A rule that shows a quantity
  never falls cannot show `F >= 0` across both ends. This is exactly concavity, which `lasts`
  does not express.
- **A Taylor reduction.** Replacing `sin` by a polynomial lower bound would need `sin` to be an
  admissible function of `taylor_bound` in the first place. Beyond that, the present rule gives a
  two-sided bound `|sin - T| <= err`, and a two-sided error cannot meet the chord at both ends
  where it touches: at `e = 0` and `e = pi/2` the chord equals `sin`, so a lower bound `T - err`
  that is strictly below `sin` there is also strictly below the chord. A signed (Leibniz) remainder
  would be needed, and that is a different rule.
- **One angle at a time.** `sin(pi_angle/2) == 1` is checked, and a finite list of rational angles
  could be checked the same way. That is a few sample angles, not the chord, and is not offered.

## The diagonal-neighborhood obligations

The other 11 theorems are already proved and unchanged. They are scalar algebra: the buffer count,
the step count, the angle comparison, the gap between neighborhoods, the size of `u`, the size of
`v`, the order of the choices. None is a Taylor or mean-value claim, so taylor-mvt neither helps
nor is needed for them. They keep their stated hypotheses and conclusions; nothing was weakened or
dropped. `--proofs` re-checks all 11 as theorems about every case.

## Missing feature or mathematics for the exact step

- **An interval rule for the exact waves.** A rule that gives an order fact over an interval for
  `sin`/`cos`, such as Jordan's inequality or concavity, with `pi` and `trig` atoms allowed.
  Today `increases`, `mean_value`, and `taylor_bound` refuse every `trig` and `pi_symbol` atom.
- **Or a smooth-function Taylor/MVT rule.** Extending the interval rules to a named function with a
  certified derivative bound would need: differentiability of `sin`/`cos` on an interval, a rule
  for a **signed** Taylor remainder (the present `|remainder|` is not enough for a chord that
  touches at both ends), and `pi`/`trig` atoms admitted in the statement.
- Until one of those lands in chemlean with its own checker step, tests, and ADR, the chord stays
  a hand proof, and the sorry at line 124 is the honest state.

## Status

- `the_sine_inequality_is_by_hand` at `three_bodies/leaves/h323-diagonal-neighborhood.chem.py:124`:
  open, still `sorry`.
- Classification: not strict, not candidate strict, even pending a chemlean follow-up PR.
- Files changed: only this retry file. The `.chem.py` and `.md` are unchanged.
