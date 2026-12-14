# h5-mech-k7-i01a.strict-review: independent strict review of K7-I01a

Date: 2026-12-14. Independent adversarial review of
[`h5-mech-k7-i01a.md`](h5-mech-k7-i01a.md) and
[`h5-mech-k7-i01a.chem.py`](h5-mech-k7-i01a.chem.py) in the `h-polar-leaves` worktree, against
merged chemlean `0269143d` (the editable checkout `pyproject.toml` names is
`/home/ubuntu/work/chemlean`, also at `0269143d`, clean apart from an untracked `.claude/`). I
read row K7-I01 of [`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md) (line 83), the parent's turn (i) in
`h4-k7-clock-direct-sundman-oscillator.md` section 8 (line 264) and its conditional theorem
`turn_integral_of_the_linear_combination` in the `.chem.py` (line 220), the leaf source and doc,
and the chemlean integral and wave rules (`prover.py::integral`, `whole_turn`, `integer`;
`certificates.py::_read_integral`, `_change`, `_vanishes`, `_put_wave_end`,
`_exact_angle_wave`, and ADRs 33, 34, 35). Every check was re-run fresh; negative probes were
scratch copies in `/tmp/k7rev/`. No canonical proof, program, ledger or report was edited; only
this review file was written. Nothing was committed.

**Verdict: `strict_closed = true`, classification `closed-exactly`.** No hypothesis is narrowed,
the integrand is derived from the exhibited antiderivative and cannot be mismatched, endpoints
are rebuilt semantically and cannot be forged, every whole `k` (in particular `k = 1`, the
obligation) is covered, and there is no `sorry`, no assumption, no read join, and no open
reduction. The literal inexact `2 * pi` is replaced by the exact `whole_turn(k)` spelling, with
`k = 1` an instance of the proved general statement; this is the disclosed representation limit,
not a hidden join.

## 1. The exact obligation

K7-I01 (ledger line 83), verbatim:

```text
int_0^{2pi} (1+a cos u+b sin u) du = 2pi  (antiderivative u+a sin u-b cos u).
```

The parent's turn (i) (`h4-k7-clock-direct-sundman-oscillator.md` line 266) states the same for
real `a, b`: `F(u) = u + a sin u - b cos u`, `F' = 1 + a cos + b sin`,
`F(2 pi) - F(0) = 2 pi`. The parent program's theorem of that name (line 220) checks only the
endpoint arithmetic from `given` endpoint values; it neither differentiates `F` nor forms the
integral. The leaf must supply both, and does.

## 2. Hand check of the mathematics (independent of the prover)

With `F0(u) = u + a sin u - b cos u`, `(sin u)' = cos u`, `(cos u)' = -sin u`, and `a, b`
constant in `u`:

```text
F0'(u) = 1 + a cos u - b(-sin u) = 1 + a cos u + b sin u.
```

At a whole turn `u = 2 pi k`: `sin(2 pi k) = 0`, `cos(2 pi k) = 1`; at `u = 0`: `sin 0 = 0`,
`cos 0 = 1`. Hence

```text
F0(2 pi k) - F0(0)
  = (2 pi k + a*0 - b*1) - (0 + a*0 - b*1) = 2 pi k.
```

FTC part 2 gives `int_0^{2 pi k} (1 + a cos u + b sin u) du = 2 pi k`. At `k = 1` this is
`2 pi`, the parent. The `a` and `b` terms cancel at both endpoints, so the value is independent
of both and no sign, bound or eccentricity condition is needed.

## 3. Checks, re-run fresh this session

All reproduce the author's claims.

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-i01a.chem.py
  -> ok (4 theorems; resting 2 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i01a.chem.py
  -> ok (4 theorems); --sorries prints no missing step
uv run chemlean --no-sorry three_bodies/leaves/h5-mech-k7-i01a.chem.py
  -> ok (4 theorems)
uv run chemlean --reductions three_bodies/leaves/h5-mech-k7-i01a.chem.py
  -> ok (4 theorems); no reduction reported
uv run chemlean --proofs /tmp/k7-i01a-review-proofs.json three_bodies/leaves/h5-mech-k7-i01a.chem.py
  -> ok (4 theorems)
     /tmp/k7-i01a-review-proofs.json: ok (4 theorems about every case, checked again)
uv run chemlean --evidence three_bodies/leaves/h5-mech-k7-i01a.chem.py
  -> derivative_of_F0_is_the_integrand: rests on nothing but its own numbers
     derivative_of_F0_is_the_integrand_under_pythagoras: rests on its stated given
     F0_at_two_pi_minus_F0_at_zero_is_two_pi: rests on its four stated given endpoint values
     turn_integral_of_the_linear_combination: rests on the trig circle
uv run ruff check three_bodies/leaves/h5-mech-k7-i01a.chem.py     -> All checks passed!
uv run ruff format --check three_bodies/leaves/h5-mech-k7-i01a.chem.py -> 1 file already formatted
```

The strict theorem's certificate has `given: []` and `start: []`; the only atoms are the
parameter `u`, the fixed unknowns `a`, `b`, `sin(u)`, `cos(u)`, the whole `k`, the whole turn,
and the integral atom. Its goal is `integral == whole_turn(k)`. So the strict result carries no
assumption. The doc is 189 lines (`<= 500`). The source has no `sorry`, `given` in the strict
theorem, float, or approximation. Repo-wide `ruff check .` fails only in unrelated scratch and
generated trees; the per-file lint and format checks above pass.

## 4. What is proved

- `derivative_of_F0_is_the_integrand` (unconditional): `change(F0, [(u,1),(a,0),(b,0),(st,ct),
  (ct,-st)]) == 1 + a ct + b st`, an exact identity in `u, a, b, st, ct` with no Pythagoras.
- `derivative_of_F0_is_the_integrand_under_pythagoras` (conditional on `st^2+ct^2=1`, redundant):
  retained only to record the ledger route.
- `F0_at_two_pi_minus_F0_at_zero_is_two_pi` (conditional on four stated endpoint values and a
  symbolic angle): the hand endpoint arithmetic retained for the parent's route.
- `turn_integral_of_the_linear_combination` (strict, no assumption):
  `integral(u + a sin u - b cos u, [(u,1)], by=u, start=0, end=whole_turn(k)) == whole_turn(k)`,
  with `a, b` arbitrary ordinary unknowns and `k = integer("k")`.

The strict theorem does not call the three retained lemmas; the certificate rechecks the
derivative and the endpoint value itself. Hence no narrowed hypothesis and no dependence on a
conditional sibling.

## 5. Integral and wave soundness (the place a forgery would hide)

I read `certificates.py::_read_integral`, `_change`, `_vanishes`, `_put_wave_end`,
`_exact_angle_wave`, and `prover.py::integral`.

- **No integrand mismatch is possible.** `integral(antiderivative, rates, by, start, end)` takes
  no integrand; the prover derives `of = change(antiderivative, rates)`. `_read_integral` then
  demands `_vanishes(change(antiderivative, rates) - of)`. The certificate's `of` is
  `1 + a cos(u) + b sin(u)` and its `antiderivative` is `u + a sin(u) - b cos(u)`; the checker
  recomputes the change. A file cannot assert a different integrand.
- **Rates are forced.** The wave path requires `set(rates) == {by}` and `rates[by] == 1`; the
  certificate carries exactly `[(u, 1)]`, and no other name changes.
- **Endpoints cannot be forged.** `at_from`/`at_to` carry only the parameter's value. The only
  admissible wave ends are `0`, one fixed ordinary angle, or a direct `whole_turn(k)` with whole
  count. `_put_wave_end` rebuilds every `sin`/`cos` at the end angle from the exact-wave
  semantics (`_exact_angle_wave`: sine of a whole turn is 0, cosine is 1); no endpoint value is
  read from the certificate. The value is then recomputed as `F(end) - F(start)`.
- **The trig-circle evidence is a language rule, not a read join.** `--evidence` reports `trig`
  because a wave of a symbolic angle was used; that is the checked exact-wave/FTC rule of ADRs
  33/34/35, with its own certificate checks and tests, not an unproved leaf dependency, and there
  is no `sorry` or `assumed` entry.

## 6. Negative probes (scratch copies only; canonical files untouched)

| Probe | Tamper | Result |
| --- | --- | --- |
| wrong value | RHS `whole_turn(k) + 1` | refused: "does not hold in every case: it fails for k = 3" |
| arbitrary end | `end = pi_angle` | refused: "the end of a wave integral has to be 0, one fixed ordinary angle, or whole_turn(k)" |
| forged end kind | certificate `at_to` set to `whole(k)` | rejected by checker: "an end is at no such atom" |
| scaled end | certificate `at_to` set to `2 * whole_turn(k)` | rejected: "an end is at no such atom" |
| wrong antiderivative | certificate `F = u + a sin u + b cos u` (sign flipped) | rejected: "the antiderivative does not change at the integrand" |
| wrong integrand | certificate `of = 1 + a cos(u)` only | rejected: "the antiderivative does not change at the integrand" |
| wrong integrand | certificate `of = 1 + b sin(u)` only | rejected: "the antiderivative does not change at the integrand" |
| wrong rate | certificate `rates = [(u, 2)]` | rejected: "an integral is over a parameter that changes at the rate 1" |
| forged start | certificate `at_from` set to `u` | rejected: "an end is at no such atom" |
| forged goal | certificate goal `integral == whole_turn(k) + 1` | rejected: "a proof shows something else" |
| positive control | untouched certificate | accepted |
| positive control | `F0 = u + a sin u + b cos u` (a valid antiderivative of the same integrand's integral value) | accepted, as it should be: the value is `whole_turn(k)` either way |

The last positive control matters: the checker is not keyed on one fixed antiderivative string; it
recomputes the change and the endpoint value, and it accepts exactly when the mathematics holds.
The canonical certificate itself passes the independent checker unchanged.

## 7. Coverage of cases and turns

`a` and `b` are ordinary unknowns with no `given`, so every real pair is covered. `k` is
`integer("k")`, whose semantics is a whole number in every case and example (ADR 34); the
statement ranges over all whole `k`, positive, zero and negative. No turn is special-cased.

The obligation is the `k = 1` slice. I checked it directly as a scratch positive control: with
`turn = whole_turn(1)` bound once and used as both the integral's end and the claimed value,
`integral(u + a sin u - b cos u, [(u,1)], by=u, start=0, end=turn) == turn` passes as a
one-theorem program. So `k = 1` is a directly reachable instance, not merely an abstract
universal. (Calling `whole_turn(1)` twice makes two distinct atoms, so a literal statement that
does not bind the turn once fails to match atoms; that is a spelling matter, not a missing case.)

## 8. The disclosed representation limit

chemlean's `pi` is an inexact error ball and `show` refuses equality between error balls, so the
literal `2 * pi` cannot be written. The exact end is `whole_turn(1)`, which is the exact angle
`2 pi` by the definition in `prover.py::whole_turn` (and ADR 34). The strict theorem proves the
statement for every whole `k` with the same symbolic whole-turn atom on both sides, and `k = 1`
is an instance; the scratch control in section 7 shows that instance passes directly. This is a
difference of spelling, not a widened bound, a narrowed hypothesis, or a dropped case. The leaf
records the limit in both the top docstring and doc section 5.

## 9. Other observations

- The doc's reported counts (`4 theorems; resting 2 on assumptions`, `--sorries` empty, the
  `--proofs` recheck, the `--evidence` trig-circle note, per-file `ruff` pass) all match the fresh
  runs.
- Ledger row K7-I01 still reads `BLOCKER`/`NONE: no integral construct`. That row predates the
  merged chemlean rule and is outside this leaf; updating the ledger is not part of this review.
  The leaf's scope statement ("closes K7-I01 only") matches the obligation above.
- Only the leaf's two files were part of the change; chemlean source was not modified by this
  work tree (its only untracked entry is `.claude/`).
- `uv run chemlean --sorries three_bodies/general_theorem.chem.py` also completed: it reports the
  general theorem "not finished", resting on one sorry, `what_is_left_is_open` at line 328. That
  is the pre-existing open global obligation, unrelated to this leaf and not a missing step of
  K7-I01a.

## 10. Verdict

- `strict_closed`: **true**.
- `classification`: `closed-exactly`.
- `blockers`: none. The literal-`2 * pi` versus `whole_turn(1)` spelling is the disclosed
  representation limit; it is not a hidden join, and the `k = 1` instance is covered.
