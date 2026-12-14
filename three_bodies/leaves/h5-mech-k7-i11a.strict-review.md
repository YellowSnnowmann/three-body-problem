# h5-mech-k7-i11a.strict-review: independent strict review of K7-I11a

Date: 2026-12-14. Independent adversarial review of
[`h5-mech-k7-i11a.md`](h5-mech-k7-i11a.md) and
[`h5-mech-k7-i11a.chem.py`](h5-mech-k7-i11a.chem.py) in the `h-polar-leaves` worktree,
against merged chemlean `0269143d` (the editable checkout that `pyproject.toml` names resolves
to `/home/ubuntu/work/chemlean`, also at `0269143d`, `Merge pull request #122`; `#119` A06,
`#120` A15, and `#121` wave composition are in its history). I read the obligation in
[`K7-MICRO-LEDGER.md`](K7-MICRO-LEDGER.md) row K7-I11, the parent sorry at
`h4-k7-clock-lifted-hit.chem.py` line 280, the leaf source and doc, the design note
[`CHEMLEAN-WAVE-INTEGRAL-DESIGN.md`](CHEMLEAN-WAVE-INTEGRAL-DESIGN.md), and the chemlean
integral and wave rules (`certificates.py::_read_integral`, `_change`, `_vanishes`,
`_put_wave_end`, `_exact_angle_wave`, `prover.py::integral`, `integer`, `whole_turn`,
`pi_angle`; ADRs 0033--0035). I re-ran every check fresh and ran negative probes on scratch
copies in `/tmp/i11a-probes/`. No proof, program, ledger or report was edited; only this review
file was written. Nothing was committed by me.

**Verdict: `strict_closed = true`, classification `closed-exactly`.** No hypothesis is narrowed,
no integrand or wave atom is mismatched, endpoints are rebuilt semantically and cannot be
forged, every whole turn is covered (including `k = 0` and negative `k`), and there is no
`sorry`, no open reduction, and no float. The one soft spot is a disclosed representation
limit: the parent's literal `sin(2 theta0)/4` is stated and proved in the equivalent product
form `sin(theta0) cos(theta0)/2`, because chemlean keeps `sin(2*u)` an opaque atom (ADR 0034,
"What is not here"). The ledger obligation is the bound `<= pi + 1/4`, which does not need that
identity; the identity is the standard double-angle theorem for the trusted sine/cosine
readings. It is disclosed in the source docstring and in the doc's "The claim", but not listed
under "Joins by reading" or called a representation limit; the doc should name it. It is not a
blocker.

## 1. The exact obligation

K7-I11 (ledger line 93):

```text
int_W cos^2 t dt <= pi + 1/4 for a window of length L < 2 pi.
```

The parent is the named sorry `sorry_integral_of_cos_squared_over_a_period` at
`h4-k7-clock-lifted-hit.chem.py` line 280, read this session:

```text
int_W cos^2 t = L/2 - sin(2 theta0)/4 <= pi + 1/4 for a window of length L < 2 pi,
W = [theta0, 2 pi k].
```

The ledger names A05, A06 and A15. The leaf uses A06 (FTC part 2) and A15 (exact symbolic
waves and whole turns), both now rules of chemlean. It does not use A05: the checked object is a
definite integral of an exhibited antiderivative, so no integral-as-a-function construction is
needed. That is a sound choice of how to discharge A06, not a narrowed claim.

## 2. Hand check of the mathematics, independent of the prover

With `F11(t) = t/2 + sin(t) cos(t)/2`, using `(sin t)' = cos t`, `(cos t)' = -sin t`, and the
product rule,

```text
F11'(t) = 1/2 + (cos^2 t - sin^2 t)/2 = (1 + cos^2 t - sin^2 t)/2 = cos^2 t,
```

the last step by `sin^2 t + cos^2 t = 1`. At a whole turn `b = 2 pi k`, `sin b = 0` and
`cos b = 1`, so `F11(b) = b/2`; at `a = theta0`, `F11(a) = theta0/2 + s0 c0/2`. FTC part 2 gives

```text
int_W cos^2 t dt = F11(b) - F11(a) = (b - a)/2 - s0 c0/2 = L/2 - s0 c0/2.
```

The bound: `L < 2 pi` gives `L/2 < pi`; `(s0 + c0)^2 = 1 + 2 s0 c0 >= 0` gives
`-s0 c0/2 <= 1/4`; adding gives `L/2 - s0 c0/2 <= pi + 1/4`. This is correct for every real
`theta0` and every whole `k`; it needs no positivity of `L` and no case split. The parent's
`-sin(2 theta0)/4` equals `-s0 c0/2` by the double-angle identity.

## 3. Checks, re-run fresh this session

```text
uv run chemlean three_bodies/leaves/h5-mech-k7-i11a.chem.py
  -> ok (6 theorems; resting 6 on assumptions)
uv run chemlean --sorries three_bodies/leaves/h5-mech-k7-i11a.chem.py
  -> ok (6 theorems; resting 6 on assumptions)   # no sorry listed
uv run chemlean --no-sorry three_bodies/leaves/h5-mech-k7-i11a.chem.py
  -> ok (6 theorems; resting 6 on assumptions)
uv run chemlean --proofs /tmp/i11a-final-check-proofs.txt three_bodies/leaves/h5-mech-k7-i11a.chem.py
  -> ok (6 theorems); the proofs file re-checks: ok (6 theorems about every case, checked again)
uv run chemlean --evidence three_bodies/leaves/h5-mech-k7-i11a.chem.py
  -> both integral theorems rest on the trig circle plus their explicit givens
uv run chemlean --reductions three_bodies/leaves/h5-mech-k7-i11a.chem.py
  -> ok, no reduction drawn
uv run ruff check three_bodies/leaves/h5-mech-k7-i11a.chem.py      -> All checks passed!
uv run ruff format --check three_bodies/leaves/h5-mech-k7-i11a.chem.py -> 1 file already formatted
```

The written proofs file contains two `integral` steps and zero `sorry` steps; its only
occurrences of the word `sorry` are in the leaf's prose citation of the old gap. The doc is 139
lines, under the 500-line limit. Repo-wide `ruff` noise is pre-existing in unrelated leaves; the
edited file is clean.

## 4. What is actually proved

Six `numbers` theorems:

- `f11_derivative_is_cos_squared`: the conditional rational identity
  `change(F11, [(t,1),(st,ct),(ct,-st)]) == ct^2` under `st^2 + ct^2 = 1`. Conditional on the
  declared rates, as its docstring says; not used by the integral theorems.
- `endpoint_product_le_quarter`: `-s0 c0/2 <= 1/4` from `s0^2 + c0^2 = 1`.
- `endpoint_evaluation`: the generic placeholder value `F11(b) - F11(a) = L/2 - s0 c0/2`
  under `sin(b) = 0` and `b - a = L`.
- `endpoint_increment_at_most_pi_plus_quarter`: the generic-real `p` inequality
  `F11(b) - F11(a) <= p + 1/4` under `L < 2 p`. It makes no claim that `p` is pi; it is
  retained algebra, not the obligation.
- `integral_of_cos_squared_over_the_window`: the FTC2 integral over
  `W = [theta0, whole_turn(k)]` equals `length/2 - sin(theta0) cos(theta0)/2`, under
  `whole_turn(k) == theta0 + length`.
- `window_integral_at_most_pi_plus_quarter`: the same integral is `<= pi_angle + 1/4` under
  `whole_turn(k) == theta0 + length` and `length < 2 pi_angle`.

The two integral theorems are the obligation. The proofs file's integral atom has
`of = cos(t)^2`, `antiderivative = t/2 + sin(t) cos(t)/2`, `rates = {t: 1}`,
`at_from = {t: theta0}`, `at_to = {t: whole_turn(k)}`, exactly the claimed integral.

## 5. No hypothesis narrowed

- `theta0 = angle("theta0")`: any real angle. No sign, range, or interval hypothesis.
- `k = integer("k")`: any whole number; `integer` sets only the whole flag and does not force
  positivity. `whole_turn(k)` is the exact angle `2 pi k`, so `k = 0` and negative `k` are
  included.
- `length` is a plain unknown introduced only by `whole_turn(k) == theta0 + length`; there is
  no `length > 0` and no upper or lower bound beyond the parent's strict `length < 2 pi_angle`.
  Nonpositive windows are therefore covered too (the design note records that an earlier
  scratch `length > 0` was removed, and I confirmed the canonical file has no such `given`).
- The parent's `L < 2 pi` is the leaf's `length < 2*pi_angle`, with `pi_angle` the exact pi.
- `k = 1` is not special-cased; the universal theorem contains it.

## 6. Integral and wave atom soundness (where a forgery would hide)

I read `prover.py::integral` and `certificates.py::_read_integral`, `_change`, `_vanishes`,
`_put_wave_end`, `_exact_angle_wave`, `_is_wave_integral_end`, `_read_atoms`.

- **The integrand cannot be supplied separately.** `integral(antiderivative, rates, ...)`
  computes `integrand = formula.change(changing)`; `_read_integral` recomputes
  `_change(antiderivative)` and asks that it vanish against `of`. A program can only pass the
  antiderivative, so an integrand/antiderivative mismatch is structurally impossible. Here the
  computed `of` is exactly `cos(t)^2`.
- **The wave path is rigid.** It forces the complete rate map to be exactly `{t: 1}`, restricts
  the integrand and antiderivative to polynomials in `t`, `sin(t)`, `cos(t)` and fixed unknowns,
  and refuses a scaled, shifted, nested, or independent wave angle (`sin(2t)`, `sin(t+a)` are
  not accepted in place of `sin(t)`).
- **Endpoints cannot be forged.** `_is_wave_integral_end` accepts only `0`, one fixed ordinary
  angle atom, or a direct `whole_turn(k)` whose count is a whole atom. `_put_wave_end` rebuilds
  every endpoint wave semantically with `_exact_angle_wave`; no endpoint value is read from the
  certificate. At a symbolic end the genuine `sin(end)`/`cos(end)` atom must already exist. A
  shifted end such as `whole_turn(k) + theta0` is refused (probe D).
- **Whole turns are genuine.** `whole_turn(k)` accepts only an `integer`/whole unknown;
  `_read_atoms` requires every atom in the count to be of kind `whole` and every coefficient
  whole. The exact values `sin = 0`, `cos = 1` are therefore applied to a real whole number of
  turns, not to an unconstrained real.
- **`pi_angle` is the exact pi.** `_exact_angle_wave` gives the usual values at whole and half
  multiples of the `pi` atom, and comparing with the inexact `pi` is refused (probe H). The
  bound's `pi_angle` is therefore the real pi, not a placeholder that could be read as anything.
- The integral's value is `F(end) - F(start)` recomputed by the checker from the semantic
  endpoint waves; there is no serialized value or auxiliary endpoint entry to trust.

## 7. Negative probes (scratch copies only; canonical files untouched)

Each was built in `/tmp/i11a-probes/` from the canonical source and run with `uv run chemlean`.
Every tamper is refused:

| Probe | Change | Result |
| --- | --- | --- |
| A | wrong antiderivative `F11 = t/2` (no extra wave atoms) | refused: wave/non-wave integral end mismatch |
| B | sign flipped value `length/2 + sin(theta0)cos(theta0)/2` | fails for `length = -1, theta0 = 1, k = 0` |
| C | drop the `+1/4`: claim `area <= pi_angle` | cannot show; fails (the true supremum is `pi + 1/4`) |
| D | shifted end `whole_turn(k) + theta0` | refused: end must be `0`, one fixed angle, or `whole_turn(k)` |
| E | `k = unknown("k")` instead of `integer("k")` | refused: a whole turn needs a whole number |
| F | claim with `sin(whole_turn(k))`/`cos(whole_turn(k))` replacing the `theta0` product | fails for `length = -1, theta0 = 1, k = 0` |
| G | wrong antiderivative `F11 = t/2 + sin(t)cos(t)/4` | computed integrand `1/4 + cos(t)^2/2`; claimed value fails |
| H | bound with the inexact `pi` instead of `pi_angle` | refused: `3.39159...` is not exact |

The statements are not vacuous: the prover's counterexample search reaches `k = 0` and negative
`k`, and the check `--proofs` re-verifies every case.

## 8. Coverage of cases and turns

`theta0` is an arbitrary angle and `k` an arbitrary whole number, so the theorem covers every
turn, including `k = 0` and negative `k`, and every real starting angle. The parent's window
`W = [theta0, 2 pi k]` with `L = 2 pi k - theta0` is the instance `length = whole_turn(k) -
theta0`. No turn is singled out and no case is dropped; the theorem covers a superset of the
parent's windows.

## 9. The one disclosed representation limit

The parent writes the value as `L/2 - sin(2 theta0)/4`. Chemlean keeps `sin(2*u)` an opaque
atom (ADR 0034, "A double angle or a multiple": it is not expanded to `2 sin u cos u`), so the
leaf states and proves the product form `L/2 - sin(theta0) cos(theta0)/2`. I confirmed the
double-angle identity itself is not provable in chemlean (a scratch `show(sin(2*x) ==
2*sin(x)*cos(x))` is refused), and that `sin(x + x)` is normalized to the same opaque atom.

This means the bridge from the leaf's product form to the parent's literal `sin(2 theta0)`
spelling is a step no program checks. It is a true standard identity for the trusted readings
of the sine and cosine atoms, and the ledger obligation (the inequality) does not depend on it:
the bound is proved directly as `area <= pi_angle + 1/4`. So it is a representation limit, not
a weakened claim or a hidden gap. The docstring states the identity, and the doc's "The claim"
states it, but the doc's "Joins by reading: **None**" and the source's "No step below is a join
by reading" do not list it; the doc should name it explicitly as the one representation-level
spelling bridge, so a reader of "None" is not surprised. I do not treat this as a blocker.

## 10. Other observations

- The sibling representation limit (whole turn versus a separate literal-pi atom) is avoided
  here: the bound uses the exact `pi_angle` throughout, and the integral over the whole turn is
  entered as `whole_turn(k)`; no rule equates `whole_turn` with an unrelated pi atom.
- A05 is named by the ledger but not used, and the leaf says so. A06 is implemented as a
  checked FTC2 certificate, so the leaf's dependency is on an implemented chemlean rule, not an
  assumption.
- The ledger row K7-I11 still reads BLOCKER, describing the parent-file sorry this leaf
  discharges; updating the ledger is outside this review.
- This shared worktree also shows edits and commits to unrelated sibling leaves (`i01a`,
  `i06a`, `i07a`, `i08a`, the parent files) from parallel work. They are unrelated: the leaf
  imports only `chemlean`, not sibling leaves, and its file hash is unchanged across my run
  (`b60ed1fa...`).
- The author's reported outputs match fresh runs. The structured summary's statement that no
  read join remains should be read together with paragraph 9: no machine step is a join, and
  the double-angle spelling bridge is disclosed prose, not needed for the bound.

## 11. Verdict

- `strict_closed`: **true**.
- `classification`: `closed-exactly`.
- `blockers`: none. The only caveat is the recorded double-angle spelling bridge from the
  product form to the parent's literal `sin(2 theta0)/4`; it is a representation limit, not a
  narrowed hypothesis, an atom mismatch, an endpoint forgery, or a gap in the bound. The doc
  should name it under its joins rather than say "None".
