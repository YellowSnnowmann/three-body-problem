# h4-k7-i11-consumer.review: independent review of the K7-I11 consumer micro-wiring

Date: 2026-12-14. Independent review of the K7-I11 micro-wiring only, in
[`h4-k7-clock-lifted-hit.chem.py`](h4-k7-clock-lifted-hit.chem.py) (working-tree change
`f12dd7b` -> `4c3b1b1`, not yet committed), against the independently strict leaf
[`h5-mech-k7-i11a.chem.py`](h5-mech-k7-i11a.chem.py) (clean at HEAD) and its
[strict review](h5-mech-k7-i11a.strict-review.md). Worktree `h-polar-leaves`; merged chemlean
`0269143d`. No proof was edited and nothing was committed by this review.

**Verdict for K7-I11 only: `strict_closed = true`.** The former named sorry
`sorry_integral_of_cos_squared_over_a_period` is replaced by a re-export of the strict
`window_integral_at_most_pi_plus_quarter`. The consumer exposes both of the imported theorem's
antecedents in `--evidence`; there is no hidden assumption and no read join. The parent is
**not** promoted: seven calculus `sorry`s remain.

## 1. What changed

Before the wiring, the consumer had (HEAD line 280):

```python
@theorem
def sorry_integral_of_cos_squared_over_a_period():
    """int_W cos^2 t dt = L/2 - sin(2 theta0)/4 <= pi + 1/4 for a window of length L < 2 pi.
    Named sorry."""
    return sorry("int cos^2 over the window <= pi + 1/4 (FTC, L < 2 pi)")
```

It is deleted. The wired file adds `_i11 = use("h5-mech-k7-i11a")` (line 42) and has (lines
286-289):

```python
@theorem
def integral_of_cos_squared_over_a_period():
    """The exact cos^2 window bound, imported from strict K7-I11a."""
    return _i11.window_integral_at_most_pi_plus_quarter()
```

The old name no longer appears anywhere in the consumer `.chem.py` or `.md`. The section header
now says four strict imports, and the top docstring lists K7-I11a. `--sorries` lists exactly the
seven remaining named calculus steps, with the cos^2-window sorry absent.

## 2. The exact statement

K7-I11 in [`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md) line 93 is

```text
int_W cos^2 t dt <= pi + 1/4 for a window of length L < 2 pi.
```

The strict sibling proves exactly that, with no float and no `sorry` (source lines 180-201):

```python
with given(turn == theta0 + length, length < 2 * pi_angle):
    return show(area <= pi_angle + QUARTER, using=[(sin(theta0) + cos(theta0)) ** 2])
```

where `area = integral(t/2 + sin(t) cos(t)/2, [(t, 1)], by=t, start=theta0, end=whole_turn(k))`.
The consumer re-export carries that checked statement. Fresh `--evidence` on the consumer:

```text
theorem 'integral_of_cos_squared_over_a_period': rests on the trig circle and assumptions
  given: '- theta0 + 2 pi * k - length == 0'
  given: '2 pi - length > 0'
```

These are exactly the sibling's two antecedents: the window length is defined by
`whole_turn(k) = theta0 + length`, and the parent's `L < 2 pi`. The consumer `.md` now states
this: the "assumptions" include the I11a window theorem's own hypotheses, and they are
discharged in prose, not dropped. The downstream scalar bounds use `PI_UP + QUARTER`, and
`PI_UP = 3.1416 > pi`, so they only need the bound and are conservative with it. No statement is
narrowed or widened; the theorem covers every real `theta0` and every whole `k`, including
`k = 0` and negative `k`, with no positivity of `length`.

## 3. Endpoint and double-angle representation boundary

**Endpoints.** The fresh certificate for `window_integral_at_most_pi_plus_quarter` (written to
`/tmp/k7-i11-consumer-review/h5-mech-k7-i11a.proofs.json`) has:

- `given`: `-theta0 + whole_turn(k) - length == 0` and `2*pi - length > 0`;
- goal: `-integral(cos(t)^2) + pi + 1/4 >= 0`;
- integral: `of = cos(t)^2`, antiderivative `t/2 + sin(t) cos(t)/2`, `rates = {t: 1}`,
  `at_from = theta0` (a fixed angle), `at_to = whole_turn(k)` (a whole count);
- `pi` is the exact `pi_angle` atom, not the inexact error ball.

The checker rebuilds the endpoint waves semantically; no endpoint value is read from the
certificate. A forged end is refused (probe P3 below). A scratch `show(area <= pi + 1/4)` with
the inexact `pi` is refused: `6.283185307 ± 1.8e-10 is not exact`. So the bound is over the real
`pi`.

**Double angle.** The sibling's exact integral theorem states the product form
`integral == length/2 - sin(theta0) cos(theta0)/2`; its certificate goal is
`1/2 sin(theta0) cos(theta0) + integral - length/2 == 0`. It does not state the parent's old
spelling `L/2 - sin(2 theta0)/4`. A scratch `show(sin(2*x) == 2*sin(x)*cos(x))` is refused
("cannot show ... for every case"), confirming chemlean keeps `sin(2*u)` opaque. That bridge is
a representation-level identity for the trusted sine/cosine readings, not needed for the
obligation: the ledger obligation and the consumer's downstream use are the inequality
`<= pi + 1/4`, which the sibling proves directly. The consumer's new docstring therefore no
longer repeats the `sin(2 theta0)` spelling, and the `.md` uses only `int cos^2 <= pi + 1/4`.
This is the same disclosed limit the strict sibling review recorded; it is not a hidden step in
the consumer wiring.

## 4. No hidden assumption and no read join

- `use("h5-mech-k7-i11a")` is a machine check, not a read join: `library.py::use` checks the
  sibling from source in the same run and refuses the import if it has any problem.
- The imported theorem's antecedents are not hidden: `--evidence` prints both `given` lines,
  and the `.md` says the imported theorem retains them.
- No other sibling import was added; the only read join in the parent remains the quoted
  `pi < 3.1416`, as the `.md` says.
- Caveat on the wiring form: `Theorem.__call__` copies evidence and, as its docstring says,
  does not compare that the two theorems speak of the same statement. Probe C below shows a
  same-name, different true statement would pass the consumer. The identity of the statements is
  therefore established by the sibling's own certificate and its independent strict review, not
  by the call. Here the sibling certificate is exactly K7-I11, so this caveat does not introduce
  an assumption; it is the usual name-based dependency of a chemlean re-export.

## 5. Negative probes (scratch copies only; canonical files untouched)

**Consumer wiring** (`/tmp/k7-i11-consumer-review/probes/`, all four sibling files copied in):

| Probe | Change in the copied sibling | Result |
| --- | --- | --- |
| A | drop `+1/4`, claim `area <= pi_angle` | consumer refuses: `'h5-mech-k7-i11a' has problems ... cannot show 'pi - integral of cos(t)^2 by t >= 0'` |
| B | add `theta0 > 0` to the sibling's `given` | consumer `--evidence` shows the extra `given: 'theta0 > 0'`; nothing hidden |
| C | same name, weaker true bound `area <= pi_angle + 1/2` | consumer passes; the re-export does not compare statements (see the caveat above) |
| D | delete the imported theorem | consumer errors: `'SimpleNamespace' object has no attribute 'window_integral_at_most_pi_plus_quarter'` |

**Independent certificate checker** (`python -m chemlean.certificates` on tampered copies of the
sibling's written proofs file):

| Probe | Tamper | Result |
| --- | --- | --- |
| P1 | integrand `cos(t)` instead of `cos(t)^2` | refused: "the antiderivative does not change at the integrand" |
| P2 | goal `integral <= pi` (drop `+1/4`) | refused: "a proof shows something else" |
| P3 | `at_to` set to `theta0` instead of `whole_turn(k)` | refused: "the parts do not add up to the goal" |
| P4 | antiderivative product-term sign flipped | refused: "the antiderivative does not change at the integrand" |
| control | untouched certificate | accepted, prints the correct `given` and goal |

## 6. Fresh checks run

```text
uv run chemlean three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
  -> not finished (36 theorems; resting 7 on sorry, 8 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
  -> lists exactly seven: int|sin|, int|cos|, int cos|sin|, int cos^2|sin|,
     M1 by-parts, continuous lift, substitution/periodicity
uv run chemlean --no-sorry three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
  -> exit 1, naming the same seven unfinished steps (expected)
uv run chemlean --proofs /tmp/k7-i11-consumer-review/h4-k7-clock-lifted-hit.proofs.json \
    three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
  -> /tmp/k7-i11-consumer-review/h4-k7-clock-lifted-hit.proofs.json:
     ok (7 theorems about every case, checked again)
uv run chemlean --reductions three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
  -> not finished (36 theorems; resting 7 on sorry, 8 on assumptions); no reduction reported
uv run chemlean --evidence three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py
  -> I11 theorem: rests on the trig circle and assumptions; two given lines (section 2)
uv run chemlean --proofs /tmp/k7-i11-consumer-review/h5-mech-k7-i11a.proofs.json \
    three_bodies/leaves/h5-mech-k7-i11a.chem.py
  -> ok (6 theorems; resting 6 on assumptions); proofs file: ok (6 theorems about every case, checked again)
uv run ruff check h4-k7-clock-lifted-hit.chem.py and h5-mech-k7-i11a.chem.py
  -> All checks passed! (both)
uv run ruff format --check h4-k7-clock-lifted-hit.chem.py and h5-mech-k7-i11a.chem.py
  -> 1 file already formatted (both)
```

The consumer's own `--proofs` book holds its seven `show`-based theorems. The imported re-exports
and the direct Boolean theorems have no `Shown` entry, so they are not certificate-bearing rows
there; the I11 statement is rechecked in the sibling's own 6-theorem proof book, quoted above.
That is a bookkeeping consequence of how `Book.add` treats `show`, not a missing proof.

## 7. Observations, none blocking I11

- The ledger row K7-I11 now reads `STRICT, WIRED into hit; parent open`, and the consumer `.md`
  now reports seven sorries and names the I11a antecedents. The earlier stale-record problems
  from the I01 wiring are fixed here.
- The `.md` is 417 lines, under the 500-line limit. The sibling files are unchanged and clean.
- The double-angle spelling bridge is disclosed in the sibling source and its strict review, but
  the sibling `.md` still should name it under its joins; that is a sibling documentation
  follow-up, outside this consumer wiring, and the bound does not depend on it.

## 8. Verdict

- `strict_closed`: **true** for K7-I11 consumer micro-wiring only.
- `classification`: `closed-exactly` (strict bound imported; former sorry removed; both
  antecedents exposed).
- `blockers`: none for I11. Parent remains open: seven calculus `sorry`s, plus the foundational
  analysis and the quoted `pi < 3.1416` read join.
