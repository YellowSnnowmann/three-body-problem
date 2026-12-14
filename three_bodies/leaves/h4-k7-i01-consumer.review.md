# h4-k7-i01-consumer.review: independent review of the K7-I01 consumer wiring

Date: 2026-12-14. Independent adversarial review of the new K7-I01 wiring only, in
[`h4-k7-clock-direct-sundman-oscillator.chem.py`](h4-k7-clock-direct-sundman-oscillator.chem.py)
(blob `159db47`, committed in `2308fc3` "Wire strict K7 integrals into consumers"), against the
independently strict leaf [`h5-mech-k7-i01a.chem.py`](h5-mech-k7-i01a.chem.py) and its
[strict review](h5-mech-k7-i01a.strict-review.md). Worktree `h-polar-leaves`; merged chemlean
`0269143d` (the editable checkout named by `pyproject.toml`). Nothing else in the leaf was
reviewed, no proof was edited, and nothing was committed by this review.

**Verdict for K7-I01 only: `strict_closed = true`.** The former conditional endpoint-arithmetic
theorem is gone. The consumer theorem now re-exports the strict whole-turn integral of
`h5-mech-k7-i01a`; it carries no `given`, no `sorry`, and no read join. The parent is **not**
promoted: the absolute-sine integral, the `(1-cos)` subturn bound, the substitution, and the
foundational analysis remain hand steps, as the consumer docstring and its markdown still say.

## 1. What changed

The pre-wiring file (commit `41e569d`, `.chem.py` line 221) proved only endpoint arithmetic:

```python
with given(s2 == 0, s0 == 0, c2 == 1, c0 == 1, ...):
    return show((piv + k_a * s2 - k_b * c2) - (k_a * s0 - k_b * c0) == piv)
```

It neither differentiated `F0` nor formed an integral, and it rested on four `given` endpoint
values plus the symbolic angle `piv`. That theorem is deleted.

The wired file:

- line 17: `_i01 = use("h5-mech-k7-i01a")`;
- lines 219-222:

```python
@theorem
def turn_integral_of_the_linear_combination():
    """The exact full-turn linear-combination integral, imported from strict K7-I01a."""
    return _i01.turn_integral_of_the_linear_combination()
```

There is no `given`, no `show`, no float, no `sorry`, and no other sibling import in the file.
The section comment (lines 214-216) correctly limits the import to the linear-combination turn
integral and leaves the absolute-sine and `(1-cos)` bounds as hand proofs. The top docstring
(lines 6-7, 9-10) says the same.

## 2. The strict theorem it wires

`h5-mech-k7-i01a.chem.py` lines 129-151 states, with no `given`:

```python
u = angle("u")
a, b = unknown("a"), unknown("b")
turn = whole_turn(integer("k"))
F0 = u + a * sin(u) - b * cos(u)
area = integral(F0, [(u, 1)], by=u, start=0, end=turn)
return show(area == turn)
```

Its fresh `--proofs` certificate (section 4 below) has `given: []`, `start: []`, antiderivative
`u + a sin(u) - b cos(u)`, integrand `1 + a cos(u) + b sin(u)`, rate `[(u, 1)]`, `at_from = 0`,
`at_to = whole_turn(k)`, and goal `integral == whole_turn(k)`. That is exactly K7-I01 with the
literal `2 pi` carried as `whole_turn(k)` and `k = 1` as the obligation. The strict review of the
leaf records the same certificate and the disclosed representation limit for the inexact literal
`2 * pi`. Nothing in the sibling is conditional for this theorem.

## 3. No hidden assumption and no read join

`use("h5-mech-k7-i01a")` is not a read join: `chemlean/library.py::use` calls `check_once`, which
checks the sibling program from source in the same run and raises if it has any problem. The
sibling theorem is therefore machine-checked, not quoted from prose. Fresh `--evidence` on the
consumer reports:

```text
theorem 'turn_integral_of_the_linear_combination': rests on the trig circle
```

with no `given` line. That is the same evidence the strict sibling reports, and it is the
checked exact-wave/FTC rule (ADRs 33/34/35), not an unproved premise. `--sorries` lists no step.

Two scratch probes in `/tmp/k7-i01-consumer-review/` on copies (canonical files untouched)
confirm the wiring is load-bearing and cannot hide an assumption:

| Probe | Change to a copied sibling | Result |
| --- | --- | --- |
| broken value | `show(area == turn + 1)` | consumer refuses: `'h5-mech-k7-i01a' has problems ... does not hold in every case: it fails for k = 3` |
| conditional sibling | wrap the strict theorem in `with given(a > 0):` | consumer `--evidence` becomes `rests on the trig circle and assumptions` with `given: 'a > 0'` |

So a false sibling is refused, and any `given` added to the sibling would surface in the
consumer's evidence rather than stay hidden. The canonical sibling adds none.

One precise caveat about the wiring form: `Theorem.__call__` copies the sibling's evidence into
the caller and, as its docstring says, does not itself compare that the two theorems "speak of
the same things". Here the consumer theorem has no separate proposition of its own; its only
content is the call, under the same name and the same stated obligation. The checked statement
lives in the sibling, whose certificate is the one quoted above. So the identity of the
statements is established by reading the sibling and its strict review, not by the call. This is
a named machine-checked dependency, not a prose premise and not a read join; it does not add a
mathematical assumption.

## 4. No stronger whole-turn or pi claim

The consumer theorem does not restate a claim, widen a bound, or add a `2 pi` or whole-turn
statement of its own. It re-exports the sibling's `integral == whole_turn(k)` for every whole
`k`. At `k = 1`, `whole_turn(1)` is the exact `2 pi`, so the parent's obligation is an instance
of the proved general statement. Nothing stronger is claimed: `a`, `b` are arbitrary ordinary
unknowns, `k` is any whole number, and no case, sign, or endpoint is special-cased. The literal
inexact `2 * pi` is still not written, which is the same disclosed representation limit the
strict review accepted, not a hidden join.

## 5. Fresh checks run

All from the worktree, this session:

```text
uv run chemlean three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py
  -> ok (5 assertions, 14 theorems; resting 12 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py
  -> ok (5 assertions, 14 theorems; resting 12 on assumptions); no missing step listed
uv run chemlean --no-sorry three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py
  -> ok (5 assertions, 14 theorems; resting 12 on assumptions)
uv run chemlean --reductions three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py
  -> ok (5 assertions, 14 theorems; resting 12 on assumptions); no reduction reported
uv run chemlean --proofs /tmp/k7-i01-consumer-review/h4-k7-clock-direct-sundman-oscillator.proofs.json \
    three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py
  -> /tmp/k7-i01-consumer-review/h4-k7-clock-direct-sundman-oscillator.proofs.json:
     ok (13 theorems about every case, checked again)
uv run chemlean --proofs /tmp/k7-i01-consumer-review/h5-mech-k7-i01a.proofs.json \
    three_bodies/leaves/h5-mech-k7-i01a.chem.py
  -> /tmp/k7-i01-consumer-review/h5-mech-k7-i01a.proofs.json:
     ok (4 theorems about every case, checked again)
uv run ruff check three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py
  -> All checks passed!
uv run ruff format --check three_bodies/leaves/h4-k7-clock-direct-sundman-oscillator.chem.py
  -> 1 file already formatted
```

Before the wiring, the same consumer reported `resting 13 on assumptions`; the deleted
conditional endpoint theorem accounts for the one fewer. Repo-wide `uv run ruff check .` and
`uv run ruff format --check .` fail only in unrelated scratch and generated trees (for example
`tmp-verify-hj/`), as the sibling review already recorded; the reviewed file passes both.

## 6. Observations, none blocking I01

- The re-export carries no `Shown`, so it is absent from the consumer's own `--proofs` book
  (13 entries for 14 theorems; the missing name is `turn_integral_of_the_linear_combination`).
  This is `witness.py::Book.add` keeping only theorems that showed something. The strict
  statement is not lost: it is rechecked in the sibling's own `--proofs` book, quoted above, and
  `use()` rechecks the sibling from source on every run. It is a bookkeeping consequence of
  wiring by re-export, not an unproved step.
- The companion markdown `h4-k7-clock-direct-sundman-oscillator.md` was not updated by the
  wiring commit and is now stale against the program: lines 11-16 still say the proof uses "no
  ... sibling leaf as a premise", section 8 turn (i) (lines 264-267) still presents the
  linear-combination integral as a hand proof, and section 14 still reports `resting 13 on
  assumptions`. Its "joins made by reading: none" remains true at the prose level, but the
  program-level import is now a declared, machine-checked dependency.
- The K7-MICRO-LEDGER row K7-I01 (line 83) still ends `STRICT LEAF; parent call not yet wired`,
  although this commit wires that call. The ledger row needs a follow-up update.
- These record inconsistencies are outside the `.chem.py` wiring that this review covers. They
  do not change the I01 verdict and should be fixed before the parent leaf is promoted.

## 7. Verdict

- `strict_closed`: **true** for K7-I01 consumer wiring only.
- `classification`: `closed-exactly` (strict integral imported and rechecked; former conditional
  endpoint theorem removed).
- `blockers`: none for I01. The parent remains open: the absolute-sine integral, the `(1-cos)`
  subturn bound, the substitution, and the foundational analysis are still hand steps, and the
  leaf markdown and ledger need the record updates noted above.
