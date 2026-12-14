# h5-mech-k7-i06a.strict-review: independent strict review of K7-I06a

Date: 2026-12-14. Independent adversarial review of
[`h5-mech-k7-i06a.md`](h5-mech-k7-i06a.md) and
[`h5-mech-k7-i06a.chem.py`](h5-mech-k7-i06a.chem.py) in the `h-polar-leaves`
worktree, against merged chemlean `0269143d` (the editable checkout that
`pyproject.toml` names resolves to `/home/ubuntu/work/chemlean`, also at
`0269143d`: `Merge pull request #122 from tinyhumansai/a15-follow-ups`). I read
the obligation in [`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md) row K7-I06, the
parent sorry at `h4-k7-clock-lifted-hit.chem.py` line 236, the leaf source and
doc, and the chemlean integral and wave rules (`certificates.py::_read_integral`,
`_change`, `_vanish`, `_put_wave_end`, `_exact_angle_wave`,
`prover.py::integral`, `whole_turn`). I re-ran every check fresh and ran
negative probes on scratch copies under
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves/.review-scratch/i06a-review-unique/`.
No proof, program, ledger or report was edited; only this review file was
written. Nothing was committed.

**Verdict: `strict_closed = true`.** No hypothesis is narrowed, the integrand
cannot be mismatched to the antiderivative, endpoints are rebuilt semantically
and cannot be forged, every whole turn including `0` and negative `k` is
covered, the parent `k = 1` case is proved separately, and there is no `sorry`,
no read join, no open reduction, and no float. The one soft spot is the
disclosed whole-turn-versus-literal-pi spelling: the value is stated as
`whole_turn(k)`, and `whole_turn(1)` is the exact angle `2 pi` by definition, so
the parent is proved; the checker refuses the literal `2 * pi_angle` spelling.
The repo's own design note calls that a representation limit, not a hidden proof
join. It is not a blocker.

## 1. The exact obligation

K7-I06 (ledger line 88):

```text
int_0^{2pi} (1-e cos t) dt = 2pi.
```

The parent is the named sorry `sorry_integral_of_u_over_a_turn` at
`h4-k7-clock-lifted-hit.chem.py` line 236, read this session. The leaf proves the elementary antiderivative route and, as a
by-product, the stronger `k`-turn integral. Nothing in the parent's words is
dropped: `e` is any real, the interval is the full turn, and the value is `2 pi`.

## 2. Hand check of the mathematics (independent of the prover)

With

```text
F(t) = t - e sin t,
F'(t) = 1 - e cos t,
```

because `(t)' = 1`, `(sin t)' = cos t`, and `e` is fixed along `t`. FTC part 2
gives

```text
int_0^{2 pi k} (1 - e cos t) dt = F(2 pi k) - F(0)
                                = (2 pi k - e sin 2 pi k) - (0 - e sin 0)
                                = 2 pi k.
```

At `k = 1`: `int_0^{2 pi} (1 - e cos t) dt = 2 pi`. The algebra is correct for
every real `e`, with no sign or bound. At `k = 0` both sides are `0`; negative
`k` is allowed.

## 3. Checks, re-run fresh this session

All reproduce the author's claims exactly, except the integral-atom count noted
in section 10.

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-i06a.chem.py
  -> ok (10 theorems; resting 4 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i06a.chem.py
  -> ok (10 theorems; resting 4 on assumptions)   # lists nothing
uv run chemlean --no-sorry three_bodies/leaves/h5-mech-k7-i06a.chem.py
  -> ok (10 theorems; resting 4 on assumptions)
uv run chemlean --reductions three_bodies/leaves/h5-mech-k7-i06a.chem.py
  -> ok (10 theorems; resting 4 on assumptions)   # no reduction listed
uv run chemlean --proofs /tmp/i06a-review-proofs.json ...
  -> ok (10 theorems; resting 4 on assumptions)
     /tmp/i06a-review-proofs.json: ok (10 theorems about every case, checked again)
uv run chemlean --evidence ...
  -> 1,3,6,7 rest on their stated givens; 2,4,5 on nothing;
     8,9,10 rest on the trig circle
uv run ruff check ...        -> All checks passed!
uv run ruff format --check ... -> 1 file already formatted
```

The proof JSON scans clean: `sorry`, `reduction`, `unproved`, `assume`, and
`axiom` all appear `0` times. The doc is 130 lines (`<= 500`). The source
contains the words `sorry`, `join`, and `float` only in prose that says they are
absent, plus the named-sorry citation in the header. The working-tree file
matches `HEAD` (`sha1 810fdae...)`; the auto-commit hook has already landed it.

## 4. What is actually proved, statement by statement

From the proof file's `shows` map:

- `d_dt_t_minus_e_sin_is_one_minus_e_cos` (`[0]`) and
  `d_dt_t_minus_e_sin_without_circle_identity` (`[1]`): `change(t - e st) == 1 - e ct`
  under the declared rates; the second carries no `given`.
- `unit_tangent_speed_is_one` (`[2]`): `ct^2 + st^2 == 1` from the given circle.
- `circle_radius_is_constant_along_rates` (`[3]`), `boundary_difference_decomposes`
  (`[4]`): unconditional rational identities.
- `antiderivative_boundary_terms_vanish` (`[5]`), `antiderivative_at_zero_is_zero`
  (`[6]`): boundary arithmetic under `sta == 0`/`stb == 0`.
- `endpoint_sine_is_zero_at_whole_turns` (`[7,8]`): `sin(whole_turn(k)) == 0` and
  `cos(whole_turn(k)) == 1` for `k = integer("k")`, checked exactly.
- `integral_of_u_over_a_turn` (`[9]`): the FTC2 integral over `whole_turn(k)`
  equals `whole_turn(k)`.
- `one_turn_integral_is_two_pi` (`[10]`): the same at `k = 1`, the parent.

The `k`-general statement is stronger than the single-turn parent, never weaker.

## 5. No hypothesis narrowed

- `e = unknown("e")`, no positivity, no `0 <= e < 1`, no bound. The proof holds
  for every real `e`, stronger than "every eccentricity". No case is dropped.
- `t = angle("t")` is the exact ordinary angle; `k = integer("k")` is any whole
  number (`integer` sets only the `whole` flag; it does not force positivity).
- The integral theorems 9 and 10 carry no `given`; the four conditional lemmas
  rest only on their stated hypotheses and are not used by the integral proof
  (`--evidence` shows 9 and 10 rest on the trig circle alone, not on those
  lemmas).
- The integration bounds are `start=0`, `end=whole_turn(k)`, i.e. `[0, 2 pi k]`.
  At `k = 1` this is exactly `[0, 2 pi]`, the parent interval.
- The old surface-absence theorem (`the_surface_has_no_integral_term_former`)
  was removed. It was a witness of the pre-merge tool boundary and is false once
  `integral` exists; the design note records that it "was only a witness of the
  old tool boundary and is false under the new rule, not a mathematical
  obligation." Removing it does not weaken the parent, which was never proved in
  that file before.

## 6. Integral and wave atom soundness (the place a forgery would hide)

I read `certificates.py::_read_integral`, `_change`, `_put_wave_end`,
`_exact_angle_wave`, and `prover.py::integral`.

- The **integrand is not a free certificate field from the file.** `integral(antiderivative,
  rates, by, start, end)` derives `of` internally as `change(antiderivative,
  rates)`; `_read_integral` re-derives `change` from the certificate's
  antiderivative and asks it equals `of`. The file physically cannot pair the
  correct antiderivative `t - e sin t` with a foreign integrand.
- The wave path forces `rates[by] == 1` and `set(rates) == {by}`, so no hidden
  independent rate rides along.
- The wave integrand and antiderivative may use only `t`, `sin(t)`, `cos(t)`, and
  fixed unknowns. `e` is an `unknown` coefficient fixed along `t`.
- **Endpoints cannot be forged.** `_is_wave_integral_end` accepts only `0`, one
  fixed ordinary angle atom, or a direct `whole_turn(k)` with an integer/whole
  count. `_put_wave_end` rebuilds every wave at the end angle from exact wave
  semantics (`_exact_angle_wave` returns `sin = 0`, `cos = 1` for
  `whole_turn(k)`), and refuses to invent a wave atom at a symbolic angle it
  cannot name. No endpoint value is read from the certificate.
- `--evidence` "rests on the trig circle" is the merged exact symbolic-wave rule
  (ADR 34), not an unproved leaf: `proofs`/`--no-sorry` discharge it and the
  chemlean tests `tests/test_waves.py` and `tests/test_wave_integrals.py`
  (106 passed fresh) cover it. It is a checked rule, not a read join.

## 7. Negative probes (scratch copies only; canonical files untouched)

Every tamper is refused.

| Probe | Change | Result |
| --- | --- | --- |
| antiderivative mismatch | `F = t` (plain), integrand left as `1 - e cos t` | refused: "an integral is only of polynomials in unknowns" |
| integrand forgery | `of = 1` while `F = t - e sin t` | refused: "the antiderivative does not change at the integrand" |
| wave sign mismatch | `F = t + e sin t`, `of = 1 - e cos t` | refused: "the antiderivative does not change at the integrand" |
| endpoint swap | different atom as `at_to` | refused: "a wave integral end is only 0, ... or whole_turn(k)" |
| rate not one | `t' = 2` | refused: "an integral is over a parameter that changes at the rate 1" |
| end equals start | `at_to = 0` | refused: "the parts do not add up to the goal" |
| false goal | claim `area == turn + 1` | refused: "a proof shows something else" |
| wrong value (DSL) | `area == whole_turn(1) + 1` | refused: fails for some case |
| arbitrary endpoint (DSL) | `end = angle("a")`, claim whole-turn value | refused: fails for `e = -1000, a = -1` |

A true variant with a different antiderivative (`F = t - sin(t)`, value still
`whole_turn`) passes, which shows the checker evaluates the integral honestly
rather than pattern-matching the leaf's exact formula.

## 8. Coverage of cases and turns

`k` ranges over every whole number: `0` gives `0 = 0`; negative `k` is reached
(the prover's search even probes `k = -3`); the parent is the `k = 1` slice,
proved by its own theorem. `whole_turn(k)` is the exact angle `2 pi k`
(`prover.py`), and the k-general theorem ranges over all integer `k`. No turn is
special-cased and no case is assumed. The `k = 1` theorem is separate, so the
parent is not only the `k`-slice of a general claim.

## 9. The disclosed representation limit

I probed the bridge directly.

- `area == 2 * pi_angle` at `k = 1` is refused: "cannot show ... may still be
  true: split it into smaller steps."
- `area == 2 * pi_angle * k` over general `k` is likewise refused.

So `whole_turn(1)` is not machine-equal to a literal `2 * pi_angle` atom; the
value is stated in the `whole_turn` spelling. This is the same representation
limit as the sibling I07a/I08a leaves. `CHEMLEAN-WAVE-INTEGRAL-DESIGN.md` says,
of exactly this: "Whole-turn versus literal-pi spelling remains a representation
limit, not a hidden proof join" and "I06a's removed surface-absence theorem was
only a witness of the old tool boundary and is false under the new rule, not a
mathematical obligation." The leaf records it: the doc calls `whole_turn(1)`
chemlean's exact `2 pi`, and the source trusts the atom's definition. The chain
to the parent is

```text
int_0^{whole_turn(1)} F' = whole_turn(1)     (one_turn_integral_is_two_pi)
                          = 2 pi             (definition: whole_turn(k) is 2 pi k)
```

The middle step is the definition of the `whole_turn` atom, not an extra
hypothesis, a weakened claim, or a mismatch of integrand and antiderivative. Per
the repo's own design note it is not a blocker; a future normalization rule
equating `whole_turn(1)` with `2 * pi_angle` would remove even this caveat.

## 10. Other observations

- The author's check description says the proof file contains "4 integral
  atoms"; in fact it contains **2** integral atoms, one in statement 9 and one in
  statement 10. The substantive claims (10 theorems, rechecked about every case,
  no sorry, no reduction) are correct; only this count is off.
- The author's note that sibling files `i01a`, `i08a`, `i11a` were touched by
  other sessions is correct and irrelevant here: this leaf imports only
  `chemlean`, not sibling leaves. This review edited none of them.
- Minor doc nit: [`h5-mech-k7-i06a.md`](h5-mech-k7-i06a.md) line 33 says "each
  such `given` is load-bearing", but theorem 1's circle given is provably
  redundant (theorem 2 proves the same identity without it), and the source
  docstring honestly says it is "carried for the stated setup, not to make the
  algebra go through." Cosmetic.
- Minor source nit: the source says "ADRs 0033--0035: **read**", while the doc
  says ADR 34 is "referenced, not separately read here." The files exist and
  ADR 34's content (`sin(2 pi k)=0`, `cos(2 pi k)=1`, `whole_turn(k)=2 pi k`)
  matches the claims, so nothing rests on an unread source. Cosmetic.
- The ledger row K7-I06 still reads BLOCKER; that row describes the parent-file
  sorry this leaf discharges. Updating the ledger is outside this review.

## 11. Verdict

- `strict_closed`: **true**.
- `classification`: `closed-exactly`, with the recorded whole-turn/pi spelling
  representation limit.
- `blockers`: none. No hypothesis is narrowed, no integral or wave atom is
  mismatched, endpoints cannot be forged, every turn is covered, and no `sorry`,
  read join, open reduction, or float remains.
