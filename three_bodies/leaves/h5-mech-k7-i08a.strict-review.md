# h5-mech-k7-i08a.strict-review: independent strict review of K7-I08a

Date: 2026-12-14. Independent adversarial review of
[`h5-mech-k7-i08a.md`](h5-mech-k7-i08a.md) and
[`h5-mech-k7-i08a.chem.py`](h5-mech-k7-i08a.chem.py) in the `h-polar-leaves` worktree, against
merged chemlean `0269143d` (the editable checkout that `pyproject.toml` names resolves to
`/home/ubuntu/work/chemlean`, also at `0269143d`). I read the obligation in
[`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md) row K7-I08, the parent sorry at
`h4-k7-clock-lifted-hit.chem.py` line 248, the leaf source and doc, the chemlean integral and
wave rules, and [`CHEMLEAN-WAVE-INTEGRAL-DESIGN.md`](CHEMLEAN-WAVE-INTEGRAL-DESIGN.md). I re-ran
every check fresh and ran seven negative probes on scratch copies in `/tmp/i08a-probes/`. No proof,
program, ledger or report was edited; only this review file was written. Nothing was committed.

**Verdict: `strict_closed = true`, classification `closed-exactly`.** No hypothesis is narrowed, no
integral or wave atom is mismatched, endpoints are rebuilt semantically and cannot be forged, every
turn (including `0` and negative `k`) is covered, and no `sorry`, read join, or open reduction
remains. The one soft spot is a disclosed representation limit: the integral value is stated in the
exact `whole_turn(k)` spelling, and `whole_turn(1) = 2 * pi_angle` is definitional rather than
machine-derived. The repo's design note classifies that as a representation limit, not a hidden
proof join. It does not weaken the claim and it is recorded in both the source docstring and the
doc. It is not a blocker.

## 1. The exact obligation

K7-I08 (ledger, line 90):

```text
int_0^{2pi} (1 - e cos t)^3 dt = pi (2 + 3 e^2)
```

The parent is the named sorry `sorry_integral_of_u_cubed_over_a_turn` at
`h4-k7-clock-lifted-hit.chem.py` line 248, read this session. The leaf proves the cubic
antiderivative route and, as a by-product, the stronger `k`-turn integral. Nothing in the parent's
words is dropped.

## 2. Checks, re-run fresh this session

All reproduce the author's claims exactly.

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-i08a.chem.py
  -> ok (6 theorems)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i08a.chem.py
  -> ok (6 theorems)   # no sorry, no assumption
uv run chemlean --no-sorry three_bodies/leaves/h5-mech-k7-i08a.chem.py
  -> ok (6 theorems)
uv run chemlean --reductions three_bodies/leaves/h5-mech-k7-i08a.chem.py
  -> ok (6 theorems)   # no open reduction
uv run chemlean --proofs /tmp/i08a-strict-proofs.txt three_bodies/leaves/h5-mech-k7-i08a.chem.py
  -> three_bodies/leaves/h5-mech-k7-i08a.chem.py: ok (6 theorems)
     /tmp/i08a-strict-proofs.txt: ok (5 theorems about every case, checked again)
uv run chemlean --evidence three_bodies/leaves/h5-mech-k7-i08a.chem.py
  -> each wave theorem "rests on the trig circle"; I08a-2 and I08a-4 "rest on nothing but
     its own numbers"
uv run ruff check three_bodies/leaves/h5-mech-k7-i08a.chem.py  -> All checks passed!
uv run ruff format --check three_bodies/leaves/h5-mech-k7-i08a.chem.py -> 1 file already formatted
```

The proof file rechecks 5 base theorems; the 6th, `I08a_assembled`, is their conjunction. The doc is
150 lines (`<= 500`). The source contains no `sorry`, `given`, `assume`, float, or approximation;
grep only finds those words in prose that says they are absent.

## 3. What is actually proved

- **I08a-1.** `change(_f3(t,e), [(t,1)]) == (1 - e cos t)^3`, with `t = angle("t")` and
  `e = unknown("e")`. No `given`. The gap left by the product rule is
  `(3/2) e^2 (1 - sin^2 t - cos^2 t)`; the wave rule removes it. I verified that this circle
  reduction is in the library (`certificates.py` `_settle_waves` / `_take_down_sines` /
  `_vanishes`), not supplied by the file.
- **I08a-2.** `_f3(0,e) == 0`.
- **I08a-3.** `_f3(whole_turn(integer("k")),e) == whole_turn(k) * (1 + 3 e^2/2)`: at a whole
  turn the exact waves are `sin = 0, cos = 1`, leaving only `t` and `3 e^2 t/2`.
- **I08a-4.** `2 * pi_angle * (1 + 3 e^2/2) == pi_angle * (2 + 3 e^2)`, an exact scalar identity.
- **I08a-5.** `integral(_f3(t,e), [(t,1)], by=t, start=0, end=whole_turn(k)) ==
  whole_turn(k) * (1 + 3 e^2/2)`, i.e. FTC2 applied to the exhibited `F3`.

The mathematics checks out independently: `F3` is the standard cubic antiderivative, and at `k=1`
the value `2 pi (1 + 3 e^2/2) = 2 pi + 3 pi e^2 = pi (2 + 3 e^2)` is the parent. The `k`-general
statement is stronger than the parent, never weaker.

## 4. No hypothesis narrowed

- `e = unknown("e")`, with no positivity, no `0 <= e < 1`, no bound. The proof holds for every real
  `e`, which is stronger than "every eccentricity". No case is dropped.
- `t = angle("t")` is the exact ordinary angle; `k = integer("k")` is any whole number.
- There is no `given`, no `assume`, and no side condition anywhere in the file.
- The bounds are `start=0`, `end=whole_turn(k)`, i.e. `[0, 2 pi k]`. At `k=1` this is exactly
  `[0, 2 pi]`, the parent interval.

## 5. Integral and wave atom soundness (the place a forgery would hide)

I read `certificates.py::_read_integral`, `_change`, `_vanishes`, `_settle_waves`,
`_put_wave_end`, and `prover.py::integral`.

- The **integrand is not a user-supplied formula.** `integral(antiderivative, rates, by, start,
  end)` derives `of` internally as `change(antiderivative, rates)`. `_read_integral` then asks
  `_vanishes(change(antiderivative, rates) - of)`. So the file physically cannot declare a
  mismatched integrand; it can only pass the antiderivative. This rules out an integral/integrand
  atom mismatch.
- The wave path forces `set(rates) == {by}` and `rates[by] == 1`. No hidden independent wave rate.
- The wave integrand and antiderivative may use only `t`, `sin(t)`, `cos(t)`, and fixed unknowns.
- **Endpoints cannot be forged.** `_is_wave_integral_end` accepts only `0`, one fixed ordinary
  angle atom, or a direct `whole_turn(k)` with a whole count. `_put_wave_end` rebuilds every wave at
  the end angle from `_exact_angle_wave` or from an existing genuine wave atom; no endpoint value
  is read from the certificate. `at_to` carries only the parameter's value.

## 6. Negative probes (scratch copies only; canonical files untouched)

I built each variant from the canonical source in `/tmp/i08a-probes/` and ran `uv run chemlean`.
Every tamper is refused:

| Probe | Change | Result |
| --- | --- | --- |
| A | derivative RHS `+ cos(t)` | `'- cos(t) == 0'` fails for `t = -1000` |
| J | derivative RHS `+ e^2 cos(t)` | `'- e^2 cos(t) == 0'` fails for `e = -1000, t = -1` |
| B | I08a-5 value drops the `3 e^2/2` term | fails for `e = -1000, k = -3` |
| E | I08a-3 endpoint value uses `1 + 3 e^2` | `'- 3/2 e^2 2 pi * k == 0'` fails for `e=-1000,k=-3` |
| F | I08a-4 right side uses `2 + e^2` | `'2 pi e^2 == 0'` fails for `e = -1000` |
| G | `F3` uses `t/3` instead of `t/2` | `'- 1/2 e^2 == 0'` fails for `e = -1000` |
| D | I08a-5 `end = 2 * pi_angle` | refused: "the end of a wave integral has to be 0, ... or whole_turn(k)" |

These reproduce the author's stated negative controls (A, B, G, D match the doc line for line; J, E,
F extend the set). The statements are not vacuous and the exact shapes are load-bearing.

## 7. The one disclosed representation limit

I probed the bridge directly rather than taking the doc's word for it.

- H: stating the integral value in literal `pi` spelling over general `k` is refused.
- I: even at `k = 1`, `area == pi_angle * (2 + 3 e^2)` is refused ("may still be true ... split it
  into smaller steps").

So `whole_turn(1) == 2 * pi_angle` genuinely is **not** derivable from the wave rules, exactly as
the doc says. The chain to the parent is:

`int_0^{whole_turn(1)} F3' = whole_turn(1)(1+3e^2/2)` (I08a-5)
`= 2 pi (1+3e^2/2)` (definition: `whole_turn(k)` is the angle `2 pi k`)
`= pi (2+3e^2)` (I08a-4).

The middle step is the *definition* of the `whole_turn` atom (`prover.py`: "For the angle
`2 * pi * k`"), and `CHEMLEAN-WAVE-INTEGRAL-DESIGN.md` line 105 says "Whole-turn versus literal-pi
spelling remains a representation limit, not a hidden proof join." The leaf records this in both
the docstring and the doc. It is a spelling bridge over two library atoms that denote the same real
angle, not a narrowed hypothesis, an added assumption, or a mismatch of integrand and antiderivative.
Per the repo's own design note it does not block closure. A stricter future normalization rule
equating `whole_turn(1)` with `2 * pi_angle` would remove even this caveat.

## 8. Coverage of cases and turns

`k` ranges over every whole number: `0` gives `0 = 0`; negative `k` is reached (the prover's
counterexample search even probes `k = -3`); the parent is the `k = 1` slice. The `k`-general
result, if anything, exceeds the obligation. No turn is special-cased and no case is assumed.

## 9. Other observations

- The doc's reported outputs (`ok (6 theorems)`, the `--proofs` recheck of 5 theorems, the negative
  controls) all match fresh runs.
- The working tree also shows modifications to sibling leaves `i01a`, `i06a`, `i07a`, `i11a` in
  this shared worktree. They are unrelated: this leaf imports only `chemlean`, not sibling leaves.
  They were not edited by this review.
- The ledger row K7-I08 still reads BLOCKER, but that row describes the parent-file sorry, which is
  exactly what this leaf discharges; updating the ledger is outside this review.

## 10. Verdict

- `strict_closed`: **true**.
- `classification`: `closed-exactly`.
- `blockers`: none. The only caveat is the recorded whole-turn-versus-literal-pi representation
  limit, which the design note classifies as not a hidden join.
