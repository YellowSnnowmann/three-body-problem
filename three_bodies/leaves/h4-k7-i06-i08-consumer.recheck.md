# Recheck: K7-I06 / I07 / I08 consumer wiring

Reviewed the current
[`h4-k7-clock-lifted-hit.chem.py`](h4-k7-clock-lifted-hit.chem.py) (imports lines 38-40; imported
integrals 240-255; doc note 7-9; section header 237) and
[`h4-k7-clock-lifted-periapsis.chem.py`](h4-k7-clock-lifted-periapsis.chem.py) (imports 38-40;
imported integrals 216-231; doc note 8-9; JF outline 25-26), at repository HEAD `2308fc3`
("Wire strict K7 integrals into consumers"). Micro-obligations: **K7-I06**, **K7-I07**,
**K7-I08** in [`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md) lines 88-90. Dependency:
[`h5-mech-k7-i06a.chem.py`](h5-mech-k7-i06a.chem.py), independently reviewed in
[`h5-mech-k7-i06a.strict-review.md`](h5-mech-k7-i06a.strict-review.md).

Scope: consumer wiring only. No proof, leaf, ledger or other file was edited. Only this review
file was written. Nothing was committed by me.

## Verdicts (micro-obligations only)

| micro-obligation | discharged by | `strict_closed` |
| --- | --- | --- |
| **K7-I06** — `int_0^{2pi} (1-e cos t) dt = 2pi` | `_i06.one_turn_integral_is_two_pi()` | **true** |
| **K7-I07** — `int_0^{2pi} (1-e cos t)^2 dt = pi(2+e^2)` | `_i07.integral_over_one_turn()` | **true** |
| **K7-I08** — `int_0^{2pi} (1-e cos t)^3 dt = pi(2+3e^2)` | `_i08.I08a_assembled()` | **true** |

None of these booleans promotes a parent. Both parents remain open (counts below).

## I06 wiring and exact reuse

Both consumers now call `_i06.one_turn_integral_is_two_pi()`. That theorem exists in the leaf's
public namespace (source line 180) and is exactly "the parent claim at k = 1":
`integral(t - e sin t, [(t,1)], by=t, start=0, end=whole_turn(1)) == whole_turn(1)`, with
`e = unknown("e")` and no hypothesis. The leaf also carries the k-general form
`integral_of_u_over_a_turn` (`area == whole_turn(k)`), so the imported result is at least as
strong as the parent.

- The leaf's four `given`-bearing lemmas are a separate elementary route and are **not** called
  by the integral theorems. `--evidence` on both consumers shows the imported linear theorem
  rests only on "the trig circle", not on those givens.
- `--sorries` on the leaf lists nothing (`ok, 10 theorems; resting 4 on assumptions`); the four
  assumptions are confined to the unused conditional lemmas. `use` folds a used theorem's sorry
  evidence into the caller, so a leaf sorry would have appeared in the consumer listings; none
  does.
- The disclosed whole-turn/pi spelling limit applies: the leaf states the value as
  `whole_turn(1)`, and `whole_turn(1) = 2 pi` is definitional. The leaf review records this as a
  representation limit, not a hidden join, and it is not a blocker. The consumer docstring says
  "the exact full-turn linear integral", not the literal `2*pi_angle` claim, so nothing is
  strengthened at the consumer.

## I07 and I08 are unchanged

The two existing imported theorems have the same bodies and names as in the previous review:

- `integral_of_u_squared_over_a_turn` → `_i07.integral_over_one_turn()` (hit 246-249,
  periapsis 222-225).
- `integral_of_u_cubed_over_a_turn` → `_i08.I08a_assembled()` (hit 252-255, periapsis 228-231).

The only additions are the `_i06` import and the new linear theorem; the quadratic and cubic
bodies, docstrings, and carried evidence are untouched. `--evidence` again reports both resting
only on "the trig circle", with no `given` or `sorry`.

## Documentation fixes are accurate

- Hit top note (lines 7-9) now reads: analytic steps J1-J9 by hand in the .md; the linear,
  quadratic and cubic turn integrals imported from independently strict K7-I06a/I07a/I08a; the
  other calculus sorries remain explicit below. True for the file.
- Hit section header (line 237) now reads `calculus (three strict imports; remaining sorries)`.
  True: three imports, and the remaining named sorries follow below.
- Periapsis top note (lines 8-9) now says the three turn integrals are imported from the three
  strict leaves. True.
- Periapsis JF outline (lines 25-26) now ends `(three strict K7 imports)`. True.

Residual stale text **outside the two reviewed `.chem.py` files** (minor, not a soundness issue,
worth a follow-up):

- [`h4-k7-clock-lifted-periapsis.md`](h4-k7-clock-lifted-periapsis.md) lines 12 and 236 still say
  "four named sorries" and list `sorry_integral_of_u_over_a_turn` and siblings.
- [`h4-k7-clock-lifted-hit.md`](h4-k7-clock-lifted-hit.md) line 382 still lists the three old
  `sorry_integral_of_u_...` names as current.
- `K7-MICRO-LEDGER.md` row K7-I06 (line 88) still reads "parent call not yet wired" and still
  names `sorry_integral_of_u_over_a_turn` as the member, unlike the I07/I08 rows (lines 89-90),
  which now correctly say "STRICT, WIRED ... parents open". The ledger row is stale, not wrong
  about the proof.

None of these changes any checked claim.

## Sorry accounting (fresh)

| file | `sorry(` calls at old HEAD | now | `--sorries` listed |
| --- | --- | --- | --- |
| `h4-k7-clock-lifted-hit.chem.py` | 11 | 8 | 8 |
| `h4-k7-clock-lifted-periapsis.chem.py` | 4 | 1 | 1 |

Exactly the linear, quadratic and cubic turn-integral sorries are gone; no rename or hidden
replacement. The removed names occur nowhere in the two files, and neither file contains a
`sorry(...)` inside the three imported theorems. Raw counts equal the `--sorries` listings.

Remaining parent sorry counts (parents still open, no promotion):

- `h4-k7-clock-lifted-hit`: **8** named sorries — `sorry_integral_of_abs_sin_over_a_period`,
  `sorry_integral_of_abs_cos_over_a_period`, `sorry_integral_of_cos_times_abs_sin`,
  `sorry_integral_of_cos_squared_times_abs_sin`, `sorry_integral_of_cos_squared_over_a_period`,
  `sorry_integration_by_parts_for_M1`, `sorry_lifted_angle_is_globally_defined`,
  `sorry_change_of_variables_angle_time`; plus 7 assumptions.
- `h4-k7-clock-lifted-periapsis`: **1** named sorry —
  `sorry_lifted_angle_is_globally_defined`; plus 7 assumptions.

K7-I01 to K7-I05 and K7-I09 to K7-I13 remain blockers in the ledger.

## Checks run fresh (this worktree, chemlean `0269143d`)

| command | result |
| --- | --- |
| `uv run chemlean ...h4-k7-clock-lifted-hit.chem.py` | ok; 36 theorems, 8 on sorry, 7 on assumptions |
| `uv run chemlean ...h4-k7-clock-lifted-periapsis.chem.py` | ok; 23 theorems, 1 on sorry, 7 on assumptions |
| `uv run chemlean --sorries ...hit.chem.py` | 8 listed; no linear/quadratic/cubic integral sorry |
| `uv run chemlean --sorries ...periapsis.chem.py` | 1 listed (angle lift); no integral sorry |
| `uv run chemlean --proofs /tmp/k7-consumer-recheck/hit.proofs ...hit.chem.py` | ok; proofs file: 7 universal theorems rechecked |
| `uv run chemlean --proofs /tmp/k7-consumer-recheck/periapsis.proofs ...periapsis.chem.py` | ok; proofs file: 7 universal theorems rechecked |
| `uv run chemlean --reductions` on both | ok; no open reduction |
| `uv run chemlean --evidence` on both | all three imported theorems rest on "the trig circle" only |
| `uv run chemlean --sorries ...h5-mech-k7-i06a.chem.py` | ok; 10 theorems, no sorry listed |
| `uv run ruff check` on both consumers | all checks passed |
| `uv run ruff format --check` on both consumers | 2 files already formatted |

## Bottom line

The K7-I06a wiring is exact: both consumers call the leaf's `one_turn_integral_is_two_pi`, carry
only its trig-circle evidence, and add no hypothesis. The quadratic and cubic wiring is unchanged
and still exact. All three named turn-integral sorries are genuinely gone (hit 11→8, periapsis
4→1), with no hidden replacement. The documentation fixes in the two `.chem.py` files are
accurate; only sibling `.md` files and the K7-I06 ledger row remain stale, which affects no
proof.

`strict_closed = true` for K7-I06, `true` for K7-I07, `true` for K7-I08 — micro-obligations only.
Neither parent is promoted: `h4-k7-clock-lifted-hit` rests on 8 sorries, and
`h4-k7-clock-lifted-periapsis` on 1.
