# h5-mech-k7-i07a.strict-review: independent strict review of K7-I07a

Date: 2026-12-14. Independent adversarial review of
[`h5-mech-k7-i07a.md`](h5-mech-k7-i07a.md) and
[`h5-mech-k7-i07a.chem.py`](h5-mech-k7-i07a.chem.py) in the `h-polar-leaves` worktree, against
merged chemlean `0269143d` (the editable checkout that `pyproject.toml` names resolves to
`/home/ubuntu/work/chemlean`, also at `0269143d`). I read the obligation in
[`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md) row K7-I07, the parent sorry at
`h4-k7-clock-lifted-hit.chem.py` line 242 (second copy at
`h4-k7-clock-lifted-periapsis.chem.py` line 220), the leaf source and doc, and the chemlean
integral and wave rules (`certificates.py::_read_integral`, `_change`, `_put_wave_end`,
`prover.py::integral`, `whole_turn`). I re-ran every check fresh and ran nine negative probes on
scratch copies in `/tmp/i07a-strict/probes/`. No proof, program, ledger or report was edited; only
this review file was written. Nothing was committed.

**Verdict: `strict_closed = true`, classification `closed-exactly`.** No hypothesis is narrowed, no
integral or wave atom is mismatched, endpoints are rebuilt semantically and cannot be forged, every
whole turn (including `0` and negative `k`) is covered, and there is no `sorry`, no assumption, no
open reduction, and no float. The one soft spot is a disclosed representation limit: the integral
value is stated in the exact `whole_turn(k)` spelling, and `whole_turn(1) = 2 * pi_angle` is
definitional rather than machine-derived. The repo's design note classifies that as a representation
limit, not a hidden proof join. It is recorded in both the source docstring and the doc. It is not a
blocker.

## 1. The exact obligation

K7-I07 (ledger line 89):

```text
int_0^{2pi} (1 - e cos t)^2 dt = pi (2 + e^2).
```

The parent is the named sorry `sorry_integral_of_u_squared_over_a_turn` at
`h4-k7-clock-lifted-hit.chem.py` line 242, read this session. The leaf proves the elementary
antiderivative route and, as a by-product, the stronger `k`-turn integral. Nothing in the parent's
words is dropped: `e` is any real, the interval is the full turn, and the value is `pi (2 + e^2)`.

## 2. Hand check of the mathematics (independent of the prover)

With

```text
F2(t) = t - 2 e sin t + e^2 (t/2 + sin t cos t / 2),
```

differentiate term by term, using `(sin t)' = cos t`, `(cos t)' = -sin t`, and the product rule
`(sin t cos t)' = cos^2 t - sin^2 t`:

```text
F2'(t) = 1 - 2 e cos t + e^2 ( 1/2 + (cos^2 t - sin^2 t)/2 )
       = 1 - 2 e cos t + e^2 ( (1 + cos^2 t - sin^2 t)/2 )
       = 1 - 2 e cos t + e^2 ( (2 cos^2 t)/2 )        since sin^2 + cos^2 = 1
       = 1 - 2 e cos t + e^2 cos^2 t
       = (1 - e cos t)^2.
```

At a whole turn `t = 2 pi k`, `sin = 0` and `cos = 1`, so `F2 = 2 pi k (1 + e^2/2)`; at `t = 0`,
`F2 = 0`. FTC part 2 gives

```text
int_0^{2 pi k} (1 - e cos t)^2 dt = 2 pi k (1 + e^2/2).
```

At `k = 1`: `2 pi (1 + e^2/2) = 2 pi + pi e^2 = pi (2 + e^2)`. This is the parent. The algebra is
correct for every real `e`, with no sign or bound.

## 3. Checks, re-run fresh this session

All reproduce the author's claims exactly.

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-i07a.chem.py
  -> ok (4 theorems)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i07a.chem.py
  -> ok (4 theorems)   # --sorries lists nothing
uv run chemlean --no-sorry three_bodies/leaves/h5-mech-k7-i07a.chem.py
  -> ok (4 theorems)
uv run chemlean --reductions three_bodies/leaves/h5-mech-k7-i07a.chem.py
  -> ok (4 theorems)   # no open reduction
uv run chemlean --proofs /tmp/i07a-strict/proofs.json three_bodies/leaves/h5-mech-k7-i07a.chem.py
  -> ok (4 theorems)
     /tmp/i07a-strict/proofs.json: ok (4 theorems about every case, checked again)
uv run chemlean --evidence three_bodies/leaves/h5-mech-k7-i07a.chem.py
  -> all four theorems "rest on the trig circle"
uv run ruff check three_bodies/leaves/h5-mech-k7-i07a.chem.py  -> All checks passed!
uv run ruff format --check three_bodies/leaves/h5-mech-k7-i07a.chem.py -> 1 file already formatted
```

The proof JSON has 7 statements with `given: []` in every one, so `--proofs` rechecks all four
theorems with no assumption carried. The doc is 140 lines (`<= 500`). The source contains no
`sorry`, `given`, `assume`, float, or approximation; `grep` finds those words only in prose that
says they are absent, plus the named-sorry citation in the header.

## 4. What is actually proved

- `antiderivative_rate_is_u_squared` (`shows [0]`): `change(F2, [(t,1)]) == (1 - e cos t)^2`,
  with `t = angle("t")` and `e = unknown("e")`. No `given`. The circle reduction is supplied by the
  library's exact wave rule, not by the file.
- `antiderivative_at_a_whole_turn` (`shows [1,2,3,4]`): `sin(whole_turn(k)) == 0`,
  `cos(whole_turn(k)) == 1`, `F2(whole_turn(k)) == whole_turn(k)(1 + e^2/2)`, and `F2(0) == 0`,
  for `k = integer("k")`.
- `integral_of_u_squared_over_a_turn` (`shows [5]`): the FTC2 integral over `whole_turn(k)` equals
  `whole_turn(k)(1 + e^2/2)`.
- `integral_over_one_turn` (`shows [6]`): the same at `k = 1`.

The `k`-general statement is stronger than the single-turn parent, never weaker.

## 5. No hypothesis narrowed

- `e = unknown("e")`, no positivity, no `0 <= e < 1`, no bound. The proof holds for every real `e`,
  stronger than "every eccentricity". No case is dropped.
- `t = angle("t")` is the exact ordinary angle; `k = integer("k")` is any whole number (`integer`
  sets only the `whole` flag; it does not force positivity).
- There is no `given`, no `assume`, and no side condition anywhere in the file.
- The integration bounds are `start=0`, `end=whole_turn(k)`, i.e. `[0, 2 pi k]`. At `k = 1` this is
  exactly `[0, 2 pi]`, the parent interval.

## 6. Integral and wave atom soundness (the place a forgery would hide)

I read `certificates.py::_read_integral`, `_change`, `_vanishes`, `_put_wave_end`, and
`prover.py::integral`.

- The **integrand is not a user-supplied formula.** `integral(antiderivative, rates, by, start,
  end)` derives `of` internally as `change(antiderivative, rates)`. `_read_integral` then asks
  `_vanishes(change(antiderivative, rates) - of)`. The file physically cannot declare a mismatched
  integrand; it can only pass the antiderivative. This rules out an integral/integrand atom
  mismatch. The displayed integrand in the refusal messages is, correctly,
  `1 - 2 e cos(t) + e^2 cos(t)^2`, which is `(1 - e cos t)^2`.
- The wave path forces `set(rates) == {by}` and `rates[by] == 1`. No hidden independent wave rate.
- The wave integrand and antiderivative may use only `t`, `sin(t)`, `cos(t)`, and fixed unknowns.
- **Endpoints cannot be forged.** `_is_wave_integral_end` accepts only `0`, one fixed ordinary
  angle atom, or a direct `whole_turn(k)` with a whole count. `_put_wave_end` rebuilds every wave at
  the end angle from the exact wave semantics; no endpoint value is read from the certificate.
  `at_to`/`at_from` carry only the parameter's value.
- The library's `--evidence` ("rests on the trig circle") is the exact symbolic-wave rule, not an
  unproved leaf dependency: `evidence.py` records `trig` for a wave of a symbolic angle, with no
  `sorry` or `assumed` entries.

## 7. Negative probes (scratch copies only; canonical files untouched)

Each probe was built in `/tmp/i07a-strict/probes/` and run with `uv run chemlean`. Every tamper is
refused:

| Probe | Change | Result |
| --- | --- | --- |
| wrong derivative | `F2` last term sign flipped to `- sin t cos t / 2` | fails for `e = -1000, t = -1` |
| wrong endpoint | claims `sin(whole_turn(k)) == 1` | `'- 1 == 0'` fails |
| wrong value | integral value `turn (1 - e^2/2)` | fails for `e = -1000, k = -3` |
| arbitrary endpoint | `end = angle("a")`, claims whole-turn value | fails for `e = -1000, a = -1` |
| wrong antiderivative | `F = t` (plain), same value claim | refused: wave-integral end/antiderivative mismatch |
| wrong wave antiderivative | `F = t + sin(t)`, same value claim | fails; displays `integral of 1 + cos(t)` |
| pi endpoint | `end = 2 * pi_angle` | refused: "the end of a wave integral has to be 0, ... or whole_turn(k)" |
| pi spelling, `k=1` | `whole_turn(1)(1+e^2/2) == pi_angle(2+e^2)` | refused ("may still be true ... split it") |
| pi spelling, general `k` | `whole_turn(k)(1+e^2/2) == pi_angle k (2+e^2)` | refused |

The statements are not vacuous and the exact shapes are load-bearing.

## 8. Coverage of cases and turns

`k` ranges over every whole number: `0` gives `0 = 0`; negative `k` is reached (the prover's
counterexample search even probes `k = -3`); the parent is the `k = 1` slice. `whole_turn(k)` is
the exact angle `2 pi k` (`prover.py`), and the theorem ranges over all integer `k`. No turn is
special-cased and no case is assumed.

## 9. The one disclosed representation limit

I probed the bridge directly rather than taking the doc's word for it.

- At `k = 1`, `area == pi_angle * (2 + e^2)` is refused ("may still be true ... split it into
  smaller steps").
- Over general `k`, the literal-pi form is also refused.
- `end = 2 * pi_angle` is refused, so a whole turn can only be entered as `whole_turn(k)`.

So `whole_turn(1) == 2 * pi_angle` genuinely is not derivable from the wave rules, exactly as the
doc says. The chain to the parent is:

```text
int_0^{whole_turn(1)} F2' = whole_turn(1)(1 + e^2/2)      (integral_over_one_turn)
                          = 2 pi (1 + e^2/2)             (definition: whole_turn(k) is 2 pi k)
                          = pi (2 + e^2)                 (exact scalar arithmetic)
```

The middle step is the definition of the `whole_turn` atom (`prover.py`: "For the angle
`2 * pi * k`"). Unlike the sibling I08a, this leaf has no separate `pi_angle` scalar theorem, so the
last step `2(1+e^2/2) = 2+e^2` is done by hand; it is trivial exact arithmetic on coefficients.
`CHEMLEAN-WAVE-INTEGRAL-DESIGN.md` line 105 says "Whole-turn versus literal-pi spelling remains a
representation limit, not a hidden proof join." The leaf records this in both its top docstring
("Nothing rests on naming a symbol pi") and its doc ("Joins by reading", item 2). It is a spelling
bridge over two library atoms that denote the same real angle, not a narrowed hypothesis, an added
assumption, or a mismatch of integrand and antiderivative. Per the repo's own design note it does
not block closure. A future normalization rule equating `whole_turn(1)` with `2 * pi_angle` would
remove even this caveat.

## 10. Other observations

- The doc's reported outputs (`ok (4 theorems)`, `--sorries` lists nothing, the `--proofs` recheck,
  the `--evidence` trig-circle note, per-file `ruff` pass) all match fresh runs.
- The author's structured summary says "the only reliance recorded is chemlean's exact trig-circle
  wave rule"; the whole-turn-versus-pi representation limit is a second, declared join recorded in
  the doc. It is a definitional spelling, not a hidden gap, but a reader of the summary alone should
  not be surprised by it.
- The working tree also shows modifications to sibling leaves `i01a`, `i06a`, `i08a`, `i11a` in
  this shared worktree. They are unrelated: this leaf imports only `chemlean`, not sibling leaves.
  They were not edited by this review.
- The ledger row K7-I07 still reads BLOCKER, but that row describes the parent-file sorry, which is
  exactly what this leaf discharges; updating the ledger is outside this review.
- Whole-tree `ruff` noise reported by the author is pre-existing scratch/generated content; the
  per-file `ruff check` and `ruff format --check` on the canonical leaf both pass.

## 11. Verdict

- `strict_closed`: **true**.
- `classification`: `closed-exactly`.
- `blockers`: none. The only caveat is the recorded whole-turn-versus-literal-pi representation
  limit, which the design note classifies as not a hidden join.
