# h5-mech-k7-i02a: the checkable halves of the |sin| turn integral, and its open certificate

Serves K7-I02 of [K7-MICRO-LEDGER.md](K7-MICRO-LEDGER.md), the |sin| turn integral behind the
lifted-hit correlation bound and the `sorry_integral_of_abs_sin_over_a_period` gap at
[h4-k7-clock-lifted-hit.chem.py](h4-k7-clock-lifted-hit.chem.py) line 254.

Status: **stuck, and the whole obligation stays open.** The derivative and arithmetic halves are
machine-checked exactly, for every case, with no float. The claim itself — `int_0^{2 pi} |sin t| dt = 4`
and `int_0^tau |sin u| du <= 4` on `0 <= tau <= 2 pi` — cannot be written in chemlean at all: the
language has no term former for a definite integral. The program therefore carries the ledger's exact
statement as one named `sorry`, and this leaf names the missing certificate. It does not reduce the
claim to something weaker and does not add an assumption.

## The obligation

From the ledger and the source proof:

* K7-I02 (a) `int_0^{2 pi} |sin t| dt = 4`.
* K7-I02 (b) `int_0^tau |sin u| du <= 4` for `0 <= tau <= 2 pi`.

The route in the task is the standard one. On `[0, pi]`, `sin t >= 0`, so `|sin t| = sin t =
d/dt(-cos t)`. On `[pi, 2 pi]`, `sin t <= 0`, so `|sin t| = -sin t = d/dt(cos t)`. FTC2 on each
piece and additivity at `pi` give
`(-cos pi + cos 0) + (cos 2 pi - cos pi) = 2 + 2 = 4`. Nonnegativity of `|sin|` and monotonicity of
the integral give (b).

## What the program checks

[h5-mech-k7-i02a.chem.py](h5-mech-k7-i02a.chem.py) reports
`not finished (7 theorems; resting 1 on sorry, 4 on assumptions)`. The seven theorems:

| theorem | what it shows | how |
|---|---|---|
| `derivative_of_minus_cos_is_abs_sin_where_sin_is_nonnegative` | `st >= 0` gives `d/dt(-ct) = st = abs(st)` | `change` + `show`, exact |
| `derivative_of_cos_is_abs_sin_where_sin_is_nonpositive` | `st <= 0` gives `d/dt(ct) = -st = abs(st)` | `change` + `show`, exact |
| `abs_sign_cases_agree_at_zero` | `abs(st) = st` where `st >= 0`, `abs(st) = -st` where `st <= 0` | cases |
| `cos_zero_is_one` | `cos 0 = 1` | exact |
| `the_two_sign_pieces_give_the_endpoint_difference` | with `c0 = 1, cp = -1, c2 = 1`: `(c0 - cp) + (c2 - cp) = 4` | exact arithmetic |
| `a_nonnegative_accumulator_is_bounded_by_its_full_period_value` | `J(tau) <= J(2 pi)`, `J(2 pi) = 4`, `0 <= tau <= 2 pi` give `J(tau) <= 4` | exact order step |
| `sorry_integral_of_abs_sin_over_a_period` | the whole of K7-I02 | named `sorry` |

The two derivative theorems are the proposed route's sign pieces and they pass. `change` is
chemlean's exact chain rule along declared rates, so each is a rational identity, not an analytic
one. `abs` is native to the language (see `docs/specs/cases.md`), so `|st|` needs no encoding. The
two `with given(...)` theorems rest only on their own assumptions.

## The missing certificate, precisely

Nothing in the program is a proof of K7-I02. Five separate pieces are absent: four constructs of
the language, and one analytic fact that the route uses but neither machine-checks nor counts among
them.

1. **No definite-integral term former.** An atom is `{"name": ...}`, `{"root": P}` or
   `{"inverse": P}` (chemlean `certificates.py`, `_read_atoms`); a formula is a polynomial in those.
   No atom, formula, claim, step or rule introduces `int_a^b f`. So the comparison
   `int_0^{2 pi} |sin t| dt = 4` is not a formula of the language and cannot be the conclusion of
   any theorem. This is measured in [h4-k7-clock-no-integral-rule](h4-k7-clock-no-integral-rule.md)
   (boundary B-I) and is why the ledger marks K7-I02 `BLOCKER`.
2. **No FTC2 rule.** The step that would turn `d/dt(cos t) = -sin t` into
   `int_pi^{2 pi} (-sin t) dt = cos 2 pi - cos pi` is `change` run backwards over an interval:
   `int_a^b F' = F(b) - F(a)`. `change` maps a formula to its rate along declared rates; it never
   recovers an interval total. This is K7-A06, also a `BLOCKER`.
3. **No additive-interval or monotonicity rule.** Part (b) needs
   `int_0^{2 pi} = int_0^tau + int_tau^{2 pi}`, then `int_tau^{2 pi} |sin| >= 0`. No step forms an
   integral over a subinterval, so neither additivity nor the order step K7-I05 can be stated.
4. **No exact `cos(pi)`.** `cos(0) = 1` is provable exactly (`cos_zero_is_one` passes). `cos(pi)` is
   an inexact error ball: the comparison `cos(pi) == -1` is refused with "their bounds overlap; use
   `agrees(a, b)`", and `agrees` is not a proof for every case. So `cos pi = -1` (and `sin pi = 0`)
   enters only as a given, which makes the endpoint theorem conditional on K7-A15. K7-A15 is open
   for the same reason: `sin`, `cos`, `pi` at a symbolic angle are inexact (boundary B-T).
5. **The sign of `sin` on the half-periods.** The route uses `s(t) >= 0` on `[0, pi]` and
   `s(t) <= 0` on `[pi, 2 pi]` to decide which derivative piece applies on each half. This is a
   reading fact, not a machine-checked one: `sin` of a symbolic variable is not a formula of
   chemlean (boundary B-T). The two derivative theorems take `st >= 0` and `st <= 0` as givens, so
   the program does not overclaim it, but the sign fact is a fifth missing piece alongside the four
   constructs. It is blocked by the same B-T as item 4.

The smallest missing rule is therefore: an integral atom `int_a^b f` with an FTC2 certificate step
`int_a^b F' = F(b) - F(a)`, an additive-interval step, and exact circular endpoint values at
rational multiples of `pi`. Adding it is a change to chemlean, with its part in `certificates.py`,
its tests and an ADR, as a pull request; it is not something this leaf may assume. Until then K7-I02
is a named `sorry`, the same statement the ledger records. The half-period sign of `sin` (item 5)
is a further join that this pull request would not by itself supply: it rests on the analytic
behaviour of `sin` across the interval, which chemlean cannot express at all (boundary B-T).

## The derivation by reading, and what it rests on

Written out so a reader can see which pieces the program checks and which are missing: five are
missing, the four constructs above and the half-period sign of `sin`, and the program checks the
rest.

Let `c(t) = cos t`, `s(t) = sin t`, with `c' = -s` and `s' = c` (K7-A15, declared rates), and
`c(0) = c(2 pi) = 1`, `c(pi) = -1` (K7-A15; `c(0) = 1` is machine-checked, the other two are given).

* On `[0, pi]`, `s(t) >= 0`, so `|s(t)| = s(t) = -c'(t)`. FTC2: `int_0^pi |s| = -c(pi) + c(0) = 2`.
* On `[pi, 2 pi]`, `s(t) <= 0`, so `|s(t)| = -s(t) = c'(t)`. FTC2:
  `int_pi^{2 pi} |s| = c(2 pi) - c(pi) = 2`.
* Additivity at `pi`: `int_0^{2 pi} |s| = 2 + 2 = 4`.
* `|s| >= 0` on `[0, 2 pi]`, so for `0 <= tau <= 2 pi`, `int_0^tau |s| <= int_0^{2 pi} |s| = 4`.

The two derivative identities are the program's first two theorems; the arithmetic of the sums is
`the_two_sign_pieces_give_the_endpoint_difference`; the order step is
`a_nonnegative_accumulator_is_bounded_by_its_full_period_value`. The words "FTC2", "additivity at
`pi`" and "monotonicity" are K7-A06 and K7-I05, which are not proved here and are not expressible.

## Joins by reading (no program checks these)

* The rates `c' = -s`, `s' = c` are the trig derivative K7-A15, assumed as the motion's rates, not
  derived from a definition. K7-A15 is open.
* `c(pi) = -1` and `c(2 pi) = 1` are givens in
  `the_two_sign_pieces_give_the_endpoint_difference`, not proved: `cos(pi)` is inexact in chemlean.
* The sign of `sin` on each half-period (`s(t) >= 0` on `[0, pi]`, `s(t) <= 0` on `[pi, 2 pi]`) is
  used in the derivation by reading but is neither machine-checked nor expressible; it is boundary
  B-T, and the derivative theorems take it as a given rather than proving it.
* FTC2 (K7-A06), additivity at `pi`, and integral monotonicity (K7-I05) are the named missing
  certificate; the ledger records all three as `BLOCKER`.
* The comparison claim `int_0^{2 pi} |sin t| dt = 4` is not a chemlean formula, so no machine output
  in this leaf can confirm or refute it.

## Sources

Read: `three_bodies/leaves/h4-k7-clock-lifted-hit.chem.py` (the `sorry_integral_of_abs_sin_over_a_period`
gap and the surrounding constants), `K7-MICRO-LEDGER.md` (rows K7-I02, K7-I05, K7-A06, K7-A15),
`h4-k7-clock-no-integral-rule.md` (boundaries B-I and B-T), and chemlean
`docs/specs/language.md`, `every-case.md`, `cases.md`, `certificates.md`, `sorry.md`. The source
paper is not read here and nothing rests on it.

## What would close it

A chemlean pull request adding the integral term former and the FTC2 certificate (plus the additive
interval step and exact circular endpoint values), then a program that states K7-I02 as a formula and
proves it with the two derivative theorems above as its input. This leaf is not that program and does
not claim to be.
