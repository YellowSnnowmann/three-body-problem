# Review of the K7-I07 / K7-I08 consumer wiring

Reviewed: the `use`-wiring change in
[`h4-k7-clock-lifted-hit.chem.py`](h4-k7-clock-lifted-hit.chem.py) (new imports at lines 37-38,
new theorems at 244-253) and
[`h4-k7-clock-lifted-periapsis.chem.py`](h4-k7-clock-lifted-periapsis.chem.py) (imports at 38-39,
new theorems at 222-231), against rows **K7-I07** and **K7-I08** of
[`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md) (lines 89-90) and the strict leaves
`h5-mech-k7-i07a` and `h5-mech-k7-i08a`.

Scope: this reviews only the consumer wiring. It does not re-review the leaves' internals beyond
confirming what the consumers import and what evidence they carry; their own independent reviews
are [`h5-mech-k7-i07a.strict-review.md`](h5-mech-k7-i07a.strict-review.md) and
[`h5-mech-k7-i08a.strict-review.md`](h5-mech-k7-i08a.strict-review.md). No proof, leaf, ledger or
other file was edited. Only this review file was written. Nothing was committed.

## Verdicts

| micro-obligation | discharged by | `strict_closed` |
| --- | --- | --- |
| **K7-I07** — `int_0^{2pi} (1-e cos t)^2 dt = pi(2+e^2)` | `_i07.integral_over_one_turn()` | **true** |
| **K7-I08** — `int_0^{2pi} (1-e cos t)^3 dt = pi(2+3e^2)` | `_i08.I08a_assembled()` | **true** |

These booleans are for the two micro-obligations only. They are **not** a promotion of either
parent: `h4-k7-clock-lifted-hit` and `h4-k7-clock-lifted-periapsis` both remain open (see below).

## Exact theorem reuse

Both consumers call the leaf theorem by name through `use`, which runs the leaf program once and
hands back its public namespace. A successful `chemlean` run proves the names resolve and are real
`Theorem` objects (a non-theorem would fail the call).

- Quadratic: body is exactly `return _i07.integral_over_one_turn()`. That leaf theorem shows
  `int_0^{whole_turn(1)} (1-e cos t)^2 dt = whole_turn(1)(1+e^2/2)` from an exhibited
  antiderivative by FTC2. The consumer's stated `e` is the leaf's `unknown("e")`; the interval is
  the same full turn. No hypothesis is added, dropped, or narrowed.
- Cubic: body is exactly `return _i08.I08a_assembled()`. That leaf theorem is the conjunction of
  its five parts: `F3'=(1-e cos t)^3`; `F3(0)=0`; `F3(whole_turn(k))=whole_turn(k)(1+3e^2/2)`;
  the exact endpoint algebra `2 pi_angle(1+3e^2/2)=pi_angle(2+3e^2)`; and the FTC2 full-turn
  integral. Calling it folds the evidence of all five into the consumer's claim.
- `--evidence` on both consumers reports only `integral_of_u_squared_over_a_turn: rests on the
  trig circle` and `integral_of_u_cubed_over_a_turn: rests on the trig circle`. No `given`, no
  `sorry`, and no unproved dependency is carried by either new theorem.

## The named sorries are gone, not renamed or hidden

Raw `sorry(` call counts and the `--sorries` listings agree, and both dropped by exactly two:

| file | `sorry(` calls at HEAD before | now | `--sorries` listed |
| --- | --- | --- | --- |
| `h4-k7-clock-lifted-hit.chem.py` | 11 | 9 | 9 |
| `h4-k7-clock-lifted-periapsis.chem.py` | 4 | 2 | 2 |

The two removed are exactly `sorry_integral_of_u_squared_over_a_turn` and
`sorry_integral_of_u_cubed_over_a_turn`. Neither old name survives anywhere in the tree, and the
replacement bodies contain no `sorry(...)`, no `given`, and no helper indirection. `--sorries` on
the consumers lists only the other named sorries (the linear `int u` sorry, the absolute-value
integrals, the by-parts step, the angle lift, and the change of variables), so nothing from the
leaves appears hidden in the dependency. `use` folds a used theorem's sorry evidence into the
caller, so a leaf sorry would have surfaced in these listings; none does. `--reductions` reports no
open reduction on either file.

## No whole-turn / pi read join is smuggled into a stronger claim

The original sorry text was in literal `pi` spelling. Both replacement docstrings deliberately
state only "the exact full-turn quadratic integral" and "the exact full-turn cubic integral and
endpoint algebra"; **neither asserts the literal composed `pi(2+e^2)` / `pi(2+3e^2)` equality in
the consumer**. The carried evidence is the `whole_turn`-spelled integral (quadratic), and the
assembled conjunction that includes the `pi_angle` endpoint algebra separately (cubic). The
definitional step `whole_turn(1) = 2 * pi_angle` remains a disclosed representation limit inside
the leaves, not a claim newly made or strengthened at the consumer. So the wiring neither hides nor
promotes that join: it imports the strict statements as they are and makes no larger claim.

Documentation caveat (not a soundness defect, does not affect either boolean):

- `h4-k7-clock-lifted-hit.chem.py` still says at the top that it "assumes no calculus ... because
  chemlean has no derivative and no integral" (lines 7-8), and its section header still reads
  `calculus (named sorries)` (line 235). Both are stale now that the quadratic and cubic integrals
  are machine-checked.
- `h4-k7-clock-lifted-periapsis.chem.py`'s JF outline (lines 25-26) still gives the three turn
  integrals the literal `pi` spellings and calls them "calculus, four named sorries", now two of
  them checked and only two sorries left in the file.

These should be corrected in a follow-up, but they are prose; the checked claims are unaffected.

## Checks run fresh (this worktree, chemlean `0269143d`)

| command | result |
| --- | --- |
| `uv run chemlean three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` | ok; 36 theorems, 9 on sorry, 7 on assumptions |
| `uv run chemlean three_bodies/leaves/h4-k7-clock-lifted-periapsis.chem.py` | ok; 23 theorems, 2 on sorry, 7 on assumptions |
| `uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` | 9 listed; neither quadratic nor cubic |
| `uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-lifted-periapsis.chem.py` | 2 listed; neither quadratic nor cubic |
| `uv run chemlean --proofs /tmp/k7-consumer-review/hit.proofs ...hit.chem.py` | ok; `/tmp/.../hit.proofs`: 7 universal theorems re-checked |
| `uv run chemlean --proofs /tmp/k7-consumer-review/periapsis.proofs ...periapsis.chem.py` | ok; `/tmp/.../periapsis.proofs`: 7 universal theorems re-checked |
| `uv run chemlean --reductions` on both | ok; no open reduction |
| `uv run ruff check` on both | all checks passed |
| `uv run ruff format --check` on both | 2 files already formatted |

`--proofs` rechecks the consumer's own universal claims; the imported leaf theorems are re-checked
separately by `use` on every consumer run, and their evidence is what `--sorries`/`--evidence`
report through the consumer.

## What is not claimed (parents stay open)

The two parents are not closed and nothing here promotes them or any child node:

- `h4-k7-clock-lifted-hit` still rests on 9 named sorries (the linear `int u` integral, the four
  absolute-value/window integrals, the by-parts step, the angle lift, and the change of variables)
  and 7 assumptions.
- `h4-k7-clock-lifted-periapsis` still rests on 2 named sorries (the linear `int u` integral and
  the continuous angle lift) and 7 assumptions.
- K7-I06 (the linear integral) is still a named sorry, and rows K7-I01 to K7-I06 and K7-I09 to
  K7-I13 remain blockers in the ledger. `K7-MICRO-LEDGER.md` was not edited by this change, so it
  still shows the two rows as "STRICT LEAF; parent call not yet wired"; updating it is outside
  this review.

## Bottom line

The wiring is exact: each consumer theorem calls the named strict leaf theorem, carries its full
evidence, and adds no hypothesis or claim. Both named sorries are genuinely gone (11→9 and 4→2, two
literal `sorry` calls each removed), with no rename or hidden replacement. The `whole_turn`/`pi`
representation join stays disclosed in the leaves and is not turned into a stronger consumer
claim. `strict_closed = true` for K7-I07 and `strict_closed = true` for K7-I08. Neither parent is
promoted.
