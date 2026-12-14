# m1-extract-h66: mechanical micro-ledger for H66 under parent H6

This is a read-only extraction, not a proof and not a closure. It breaks the exact
remaining claim of the child **H66** ("A necessary condition on an unbounded
survivor", note 185 section 7) under parent **H6** ("Keep the barrier as its width
shrinks") into one-step elementary obligations. It keeps only self-contained
implications that current chemlean can check, and it names every excluded piece
with the reason it is ineligible. **H66 stays HAND/OPEN and parent H6 stays
HAND/OPEN.** No node or leaf is closed, no `sorry` is discharged, and no proof
program is written or edited. This file is new.

## Read basis

- [`note 185`](../notes/185-b-shrinking-band.md): read in full. Section 7 is the
  claim; sections 2 and 3 supply equations (2), (3), the rates and the drift;
  sections 5 and 6 supply the width choice and H65.
- [`r2-g6c-h66-thin-interval-sign-arguments.md`](r2-g6c-h66-thin-interval-sign-arguments.md):
  **read in full.** This is the directly linked blocker ledger for H66. Its
  inputs S1 to S4 are the four named gaps. Its scalar theorems are the
  cross-references for the rows below.
- [`r2-g6c-h66-thin-interval-sign-arguments.chem.py`](r2-g6c-h66-thin-interval-sign-arguments.chem.py):
  read in full. Twelve scalar theorems; the last holds the four `sorry` S1 to S4.
- [`r2-g6c-h65-turn-radius-diameter-bound.md`](r2-g6c-h65-turn-radius-diameter-bound.md):
  read for the corollary's conclusion `t_turn >= c1 y` and `y = 1/(p^2 M)` only.
  Nothing else in H65 is used.
- [`note 95`](../notes/95-b-forced-pair.md) lines 61 to 64: read for the
  definition of "recurrent": a future is recurrent if it has points in a bounded
  region of relative position space at arbitrarily late times.
- [`LEAF_B.md`](../../LEAF_B.md) H6 tree, [`H-README.md`](H-README.md) "nodes with
  no leaf yet", [`H-CLOSURE.md`](H-CLOSURE.md) missing-dependency list, and
  [`m1-micro-inventory.md`](m1-micro-inventory.md) H66 row: read for the parent
  and child framing. H61 to H66 are covered only by note 185.
- Format exemplars [`m1-extract-h11-diameter-from-spin.md`](m1-extract-h11-diameter-from-spin.md)
  and [`m1-extract-h13-slow-binding-rate.md`](m1-extract-h13-slow-binding-rate.md):
  read for the row conventions.

**Joined by reading, not checked here.** The note 183 `p` and mass setup; the
definition of the safe future and the floor one; the short-binary-test
convention; the note 52 chart; equation (1), (2) and (3) of note 185; the angular
rates and the drift of `t`; the note 95 definition of recurrence; and the
identification of `I`, `I_inf`, `e`, `W`, `q0` and `c` with physical quantities.
No program checks these. Notes 183, 184, 52, 89, 98 and 100 are quoted through
note 185 and were **not read here**; nothing below rests on them.

## The exact remaining claim

Notation of note 185. `h_* = exp(-a/p^3)`, `t = (I - I_inf)/p^2`,
`D(t) = t (I+I_inf)/(2 I^2 I_inf^2)`. Fix positive mass ratios with unequal
inner masses. Suppose the future is safe, recurrent in the sense of note 95 and
unbounded. Then at **every** time

    -h_* < t < 5 h_*.

Further, every physical radial maximum on such a survivor of radius `M` satisfies

    M > c p^{-2} exp(a/p^3)

for a fixed `c > 0`.

Written out, what the claim leaves implicit (from the r2 leaf, read):

1. `0 < p < p0` and `|E+1/2| <= eta p^2`; `h_* <= d0` for `p` small.
2. Every point of the segment has the short binary test in at least one time
   direction, so H64 applies. This is automatic on a safe future.
3. "Recurrent" is the note 95 sense. Both recurrent and unbounded are used.
4. `I` lies near `1`, so `t` and `D` have the same sign and are comparable.
5. Constants are ineffective. The statement restricts a hypothetical survivor;
   it does not prove one exists and does not prove safety.

The load-bearing split: the whole upper side is the H64 exclusion S1; the whole
lower side beyond the algebra is the angular-equation input S3 and the drift S4;
recurrence to infinite `chi` is a geometric argument S5. None is proved here.
What remains, once their scalar consequences are taken as hypotheses, is the
finite order algebra below.

## Conventions

"One step" is one substitution, one order comparison, one addition of
inequalities, one division or multiplication by a positive quantity, one
reciprocal of a positive, or one polynomial identity. A row may cite an earlier
row in its step. A scalar antecedent that is itself a hand join appears only as
an explicit hypothesis of a self-contained implication and is listed in the
dropped section. No row states as a hypothesis the conclusion it is meant to
prove. The chemlean route is `unknown(...)` with `with given(...): return
show(...)`. The rows use only rational and polynomial order arithmetic. `h_*`,
`p^4`, `exp` values and the constants are atoms fixed by stated bounds; no
transcendental identity is evaluated in a row.

## Coverage of every case of H66's claim

| Clause or case of the claim | Where it enters | Status |
|---|---|---|
| Safe future | the interval and the pointwise reading | definition; dropped D13 |
| Recurrent in the note 95 sense | D05, D13 | definition; the divergence of `chi` dropped D05 |
| Unbounded | U01 to U04 | arbitrarily large radius used; existence dropped D12 |
| "At every time" | every row is pointwise | quantification not proved here; D13 |
| Upper side `t < 5 h_*` | U01 to U05 | scalar rows eligible; the H64 exclusion dropped D01 |
| Lower side `t > -h_*` | S01 to S03, L01 to L12, L05 to L07 | scalar rows eligible; S3 and S4 dropped D03 and D04 |
| The reverse segment `2d -> 5d` | none | not needed for H66; part of D01 |
| No bound on revolutions | none | remark, D16 |
| `0 < p < p0`, `abs(E+1/2) <= eta p^2`, `h_* <= d0` | P05, U01, D10 | scalar use eligible; input assumed D10 |
| Short binary test in one direction | U01 to U05 | convention; dropped D13 |
| `h_* = exp(-a/p^3)`, `h_* > 0` | P01, P03, P05; every `h_*` row | `h_* > 0` is an explicit hypothesis; the exponential definition dropped D14 |
| `t` and `D` have the same sign | P01, S01 | `F > 0` eligible; the quantitative comparability dropped D06 |
| `D = t I + ...` inner-action display | S01 | the display is a definition; the physical identification dropped D06 |
| Corollary: a radial maximum exists | none | existence dropped D12 |
| Corollary: `M > c p^{-2} exp(a/p^3)` | K01 to K05 | algebraic bound eligible; the exponential display dropped D14 |
| Outer energy may change sign | L09, L12 | handled by `W > 0` at a real point; that positivity dropped D07 |
| `W = 1-e` at `psi = pi` | L09 | the evaluation is dropped D09; `W > 0` and `e >= 0` taken as hypotheses |
| Constants ineffective | none | scope remark, D16 |
| No safety proof, no general rational test | none | scope remark, D16 |
| Any route through A06, A15, wave-integral composition | none | excluded, D17 |
| Numerical or float evidence | none | excluded, D17 |

## Eligible ledger

### Group P: positivity and the named constants

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H66-P01 | `I > 0`, `I_inf > 0`, `F = (I+I_inf)/(2 I^2 I_inf^2)` | `F > 0` | positive sum divided by a positive product |
| H66-P02 | `rho > 0`, `K > 0`, `q0 > 0`, `c = rho K/(2 q0)` | `c > 0` | positive product divided by a positive |
| H66-P03 | `F > 0`, `h_* > 0`, `m2 = F h_*/2` | `m2 > 0` | positive product divided by `2` |
| H66-P04 | `c > 0`, `W > 0` | `c W/2 > 0` | positive product divided by `2` |
| H66-P05 | `c1 > 0`, `h_* > 0`, `p > 0` | `c1/(5 h_* p^2) > 0` | positive divided by a positive product |

### Group S: the sign and comparison of `t` and `D`

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H66-S01 | `D = F t`, `F > 0`, `t <= -h_*/2` | `D <= -F h_*/2` | multiply the inequality by `F > 0` |
| H66-S02 | `h_* > 0`, `t <= -h_*` | `t <= -h_*/2` | `-h_* < -h_*/2`; chain |
| H66-S03 | `m2 > 0`, `D <= -m2` | `D < 0` | `-m2 < 0`; chain |

### Group U: upper side, the scalar passage from a large radius

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H66-U01 | `R > 0`, `p > 0`, `C1 > 0`, `h_* > 0`, `R >= C1/(2 p^2 h_*)` | `1/R <= 2 p^2 h_*/C1` | reciprocal of a positive reverses the order |
| H66-U02 | `1/R <= 2 p^2 h_*/C1`, `p > 0` | `1/(p^2 R) <= 2 h_*/C1` | divide by `p^2 > 0` |
| H66-U03 | `1/(p^2 R) <= 2 h_*/C1`, `C1 > 0` | `C1/(p^2 R) <= 2 h_*` | multiply by `C1 > 0` |
| H66-U04 | `t <= C1/(p^2 R)`, `C1/(p^2 R) <= 2 h_*` | `t <= 2 h_*` | chain the two order comparisons |
| H66-U05 | `d > 0`, `t > 2d`, `t < 5d` | `t - 2d > 0` | subtract `2d` from `t > 2d` |

### Group L: lower side, drift, eccentricity and the sign contradiction

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H66-L01 | `D < 0` | `abs(D) = -D` | definition of absolute value on a negative |
| H66-L02 | `q0 >= 0`, `D` real, `rho > 0`, `K > 0` | `2 q0 abs(D)/(rho K) >= 0` | nonnegative product over a positive |
| H66-L03 | `A >= 0`, `rem <= 1/2`, `e^2 = 1 + A - rem` | `e^2 >= 1/2` | `e^2 >= 1 - rem >= 1/2` |
| H66-L04 | `e >= 0`, `e^2 >= 1/2` | `e > 1/2` | `e^2 - 1/4 = (e-1/2)(e+1/2) >= 1/4` |
| H66-L05 | `g = h r`, `h > 0`, `r > 0`, `C > 0`, `P > 0`, `drift <= C P g`, `C P r <= 1/2` | `drift <= h/2` | substitute `g = h r`; factor `h`; use `C P r <= 1/2` |
| H66-L06 | `h > 0`, `t0 <= -h`, `t - t0 <= h/2` | `t <= -h/2` | add: `t <= t0 + h/2 <= -h + h/2` |
| H66-L07 | `kappa >= 0`, `kappa <= 1/4`, `dchi >= 4 pi`, `pi > 0`, `dpsi >= (1-kappa) dchi` | `dpsi >= 2 pi` | `(1-kappa) >= 3/4`; `(3/4)(4 pi) = 3 pi >= 2 pi` |
| H66-L08 | `n > 0`, `w > 0`, `X >= n w`, `n w > 4 pi`, `pi > 0` | `X > 4 pi` | chain `X >= n w > 4 pi` |
| H66-L09 | `c > 0`, `W > 0`, `e >= 0`, `D = c W (1+e) + err`, `err >= -c W/2` | `D >= c W/2` | substitute; `c W (1+e) - c W/2 = c W (1/2 + e) >= c W/2` |
| H66-L10 | `err <= c0 p4 W^3`, `c0 >= 0`, `p4 >= 0`, `W > 0`, `c0 p4 W^2 <= c/2` | `err <= c W/2` | `err <= W (c0 p4 W^2) <= W c/2` |
| H66-L11 | `D >= c W/2`, `c > 0`, `W > 0` | `D > 0` | the lower bound is a positive |
| H66-L12 | `D > 0`, `D <= -m2`, `m2 > 0` | contradiction: no such `D` | `D <= -m2 < 0` contradicts `D > 0` |

### Group K: the corollary bound on a radial maximum

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H66-K01 | `c1 > 0`, `h_* > 0`, `y > 0`, `u > 0`, `y u = 1`, `c1 y < 5 h_*` | `c1 < 5 h_* u` | multiply by `u > 0`; substitute `y u = 1` |
| H66-K02 | `u = p^2 M`, `c1 < 5 h_* u` | `c1 < 5 h_* p^2 M` | substitute `u` |
| H66-K03 | `c1 < 5 h_* p^2 M`, `h_* > 0`, `p > 0` | `M > c1/(5 h_* p^2)` | divide by the positive `5 h_* p^2` |
| H66-K04 | `c1 > 0`, `h_* > 0`, `p > 0` | `c1/(5 h_* p^2) = (c1/5) p^{-2} h_*^{-1}` | collect the quotient and the powers |
| H66-K05 | `c1 > 0`, `h_* > 0`, `p > 0` | `(c1/5) p^{-2} h_*^{-1} > 0` | positive product of positive factors |

## Dropped pieces and why each is ineligible

- **D01. S1, the H64 crossing exclusion.** For `0 < p < p0`,
  `abs(E+1/2) <= eta p^2`, `h_* <= d <= d0`, no safe segment goes from `t = 5d`
  to `t = 2d` or the reverse. This is the whole upper side. It is a hand
  proposal resting on the invariant-circle theorem of H41 to H44 and Herman's
  theorem. **Ineligible: a cited mathematical source, an unproved read-only
  join, and external analysis.** No scalar consequence is stronger than the
  statement itself, so the upper-side contradiction is not an eligible row.
- **D02. S2, H61 (2).** `D(t) = -rho B_ph/p^2 + O(p^4 xi^3)` on a safe prefix,
  and `t <= C1 xi_ph`. **Ineligible: unproved read-only join and external
  analysis.** U01 to U04 take the scalar consequence `t <= C1 xi_ph` and the
  radius inequality as explicit hypotheses.
- **D03. S3, the H62 angular equations.** Equation (3) with remainder
  `O(p^4 W^3)`, and `dpsi/dchi = 1 + O(p^4)` while `e >= 1/2`. The identity
  `e^2 = 1 + 2 q0 abs(D)/(rho K) - rem`, the identity
  `D = c W (1+e) + err`, and the bound `err <= c0 p^4 W^3` are read from it.
  **Ineligible: unproved read-only join.** L02, L03, L09 and L10 take the exact
  scalar identities and bounds as explicit hypotheses.
- **D04. S4, the H62 drift.** Along the slow equations the drift of `t` per
  unit `chi` is `O(p^-5 exp(-b0/p^3))`, `F` the only source, with `a < b0`.
  **Ineligible: unproved read-only join.** L05 takes `drift <= C P g`,
  `g = h r` and `C P r <= 1/2` as explicit hypotheses.
- **D05. Recurrence gives infinite future `chi`.** The window argument: physical
  speed at most `C p`, disjoint windows of length `R0/(C p)`, each adding
  `w > 0` to `chi`. **Ineligible: external analysis and a read-only join
  `abs(V) = O(p)`.** L08 keeps only the final finite scalar `X >= n w > 4 pi`.
- **D06. The quantitative comparability of `t` and `D`.** That `I` lies near
  `1`, so `D/t` is bounded above and below by positive constants, and the
  identification `D = t (I+I_inf)/(2 I^2 I_inf^2)`, `I > 0`, `I_inf > 0`.
  **Ineligible: unproved read-only join from note 185 section 2.** P01 keeps
  only the algebraic positivity of the factor; S01 uses it.
- **D07. The geometric read of `e` and `W`.** `e = abs(A) >= 0`, `A != 0`,
  `W = q0 xi > 0` at a real orbit point, and `I` as the inner Kepler action.
  **Ineligible: unproved read-only geometric join and definition.** L04 and
  L09 take `e >= 0` and `W > 0` as explicit hypotheses.
- **D08. `psi` reaches `pi` modulo `2 pi`.** The intermediate value theorem for
  a continuous angle plus `cos psi = -1`. **Ineligible: external analysis and
  A15 (symbolic trigonometry).** L07 keeps only the scalar gain `dpsi >= 2 pi`.
- **D09. The evaluation `W = 1-e` at `psi = pi`, and `e < 1` from `W > 0`.**
  The concrete cosine value and the re-arrangement. **Ineligible: A15
  (symbolic trigonometry).** L09 does not need `e < 1`; it needs only
  `W > 0` and `e >= 0`.
- **D10. The small-`p` selections and the hypothesis package.** That
  `c0 p^4 W^2 <= c/2` for small `p` and `W <= 2`; that `C P r <= 1/2` because
  `b0 > a`; that `h_* <= d0`; `0 < p < p0`; `abs(E+1/2) <= eta p^2`. These are
  limit selections with ineffective constants. **Ineligible: external
  analysis.** They enter rows as explicit hypotheses (`L10`, `L05`,
  `U01`, `P05`).
- **D11. H65's radial-maximum computation.** `t_turn >= c1 y` from the radial
  equation `R'' = H^2/R^3 - K/R^2 + O(R^-4)`, `B_ph >= -K/R`, and `y = 1/(p^2 M)`.
  **Ineligible: external analysis and a read-only join (the radial equation and
  H61 (2)).** K01 takes `c1 y < 5 h_*` as an explicit hypothesis; K02 to K05
  are algebraic.
- **D12. Existence of the objects used by the two signs.** Arbitrarily large
  radii from unboundedness; the first time after `s` with `t <= 2h_*` and the
  last time before it with `t >= 5h_*` (continuity of `t`); arbitrarily large
  radial maxima on a recurrent unbounded future. **Ineligible: external
  analysis and a read-only continuity join.** U04, U05 and the corollary rows
  are conditional; they do not assert that these times or maxima exist.
- **D13. The safe-future conventions.** That the future is safe, that `t` is a
  smooth function of the state in the note 52 chart, that every point has the
  short binary test in one direction, and the floor one. **Ineligible:
  unproved read-only joins and the definition of the hypothetical survivor.**
- **D14. The exponential definition and the corollary display.** That
  `h_* = exp(-a/p^3) > 0`, `1/h_* = exp(a/p^3)`, and
  `M > c p^{-2} exp(a/p^3)`. The positivity `h_* > 0` and the algebra
  `c1/(5 h_* p^2) = (c1/5) p^{-2} h_*^{-1}` are kept (P05, K04, K05); the
  transcendental identity and the final display are **ineligible: transcendental
  definition and the real-analysis join for the positive exponential.**
- **D15. The all-time dynamical conclusion itself.** "At every time
  `-h_* < t < 5 h_*`" for a real orbit, and "every radial maximum satisfies the
  exponential bound." Taking either as a hypothesis would assume the
  conclusion. **Ineligible: the open dynamical conclusion.** Only the pointwise
  scalar implications are eligible.
- **D16. Scope remarks.** No bound on the number of revolutions; arbitrarily
  many other returns; the physical outer energy may change sign; constants are
  ineffective; the result gives no safety proof and no test of the general
  rational input; the statement restricts a hypothetical survivor. These are
  remarks, not obligations. **Ineligible: out of scope.**
- **D17. The round exclusions.** Any route through A06 (FTC2), A15 (symbolic
  trigonometry), wave-integral composition, a cited mathematical source, an
  unproved read-only join, external analysis, or numerical evidence. **No row
  above uses any of them; any such route is ineligible by rule.** No float run
  is used, and a float run would be a guess, not a proof.

## What this ledger does and does not do

- It isolates the mechanical part of H66: the positivity of the named
  constants, the sign and comparison of `t` and `D`, the upper-side radius
  passage, the lower-side drift and angle arithmetic, the eccentricity and sign
  contradiction, and the algebraic corollary bound.
- It does **not** prove H66. The missing inputs are exactly S1 to S5: the H64
  crossing exclusion, H61 (2), the H62 angular equations, the H62 drift, and the
  divergence of `chi` from recurrence. It also does not prove the existence of
  the times or radial maxima used. Those are dropped with named reasons.
- It writes no proof program and edits no existing file. Every `sorry`, open
  reduction and hand join of H66 remains open.
- **No strict closure is claimed.** Several eligible rows take dropped joins as
  explicit scalar antecedents, which is allowed, but the joins themselves are
  not claimed. Child **H66 stays OPEN** and parent **H6 stays HAND/OPEN.**
