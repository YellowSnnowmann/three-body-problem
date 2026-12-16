# m1-extract-m2-turn-margin-formula: mechanical micro-ledger for child m2-turn-margin-formula

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`m2-turn-margin-formula` under parent `M2` in [`LEAF_B.md`](../LEAF_B.md). It is read-only: this
file is new, no existing leaf, program or ledger is edited, and no proof program is written. It
extracts only elementary obligations that current totum could check as exact algebra, order,
substitution or quotient/remainder steps. Nothing here closes the child, `M2`, `M`, `B` or `D`,
and no row is a self-declared strict closure.

## The exact remaining claim of the child

[`m2-turn-margin-formula.md`](m2-turn-margin-formula.md), read in full, serves node `M2`
("a change of the nearest binary"). Its own statement of what remains is section 7: two named
`sorry`s (`jacobi_split`, `tide_is_small`) and join 3. The program
[`m2-turn-margin-formula.totum.py`](m2-turn-margin-formula.totum.py) confirms this: 6 theorems, 2 on
sorry (`jacobi_split`, `tide_is_small`), 4 on assumptions. The claim the file actually reduces to is:

> Let `G` be kept. Masses `m_i, m_j, m_k > 0`, `M = m_i+m_j+m_k`, `M_p = m_i+m_j`,
> `n = m_i m_j/M_p`, `f = m_k M_p/M`, `alpha = m_j/M_p`, `beta = m_i/M_p`, `B_k = G m_k M_p`.
> For a far body `k` and nearest pair `{i,j}` let `r` be the pair gap, `R = |Y|` the distance to
> the pair centre, `h = |Y x Y'|`, `w = B_k/R`, and at a turn (`R' = 0`) let
> `u_k = E_pair - E`. **Claim:** (i) the exact formula
> `u_k = w - f h^2/(2 R^2) + tau` with `tau` the tide remainder; (ii) `|tau| <= B_k r^2/(4(R-r)^3)`
> (T2) under `R >= 8r`; (iii) under `R >= 8r` and `R >= 2h^2/(G M)` the sandwich
> `37 w/50 <= u_k <= 101 w/100` (S); (iv) the margin/size conversions of section 4, with constants
> `37/50` (size to margin), `101/100` (margin to size), `B = min_k B_k` and `Bmax = max_k B_k`;
> (v) the diameter conversions `R <= 8D/7`, `D <= 9R/8`, `D <= 1.14 Bmax/e`, `e = 0.64 B/D0`.

The eligible rows are exactly the finite scalar algebra of (i)–(v), each conditional on the joins
named in DROPPED. The child's corrections (section 5) are covered in the coverage table.

## Read basis

- [`m2-turn-margin-formula.md`](m2-turn-margin-formula.md) and its program `m2-turn-margin-formula.totum.py`:
  read in full.
- [`m1-extract-m2.md`](m1-extract-m2.md): the direct parent extraction; reused for notation and to
  confirm what the parent already counts as eligible (`M2-10` to `M2-15`) and dropped (`D-M2-03`
  lists this whole child). No row below contradicts it.
- [`r2-g4-ledger-K3-margin-from-diameter-bound.md`](r2-g4-ledger-K3-margin-from-diameter-bound.md):
  the directly linked dependency ledger for the diameter/margin arithmetic; read in full. Its
  (F2), (F4) and Claim-B algebra are the same objects as MT-26 to MT-32; its joins 3 and 4 are the
  same read joints as DMT-05 and DMT-08.
- [`LEAF_B.md`](../LEAF_B.md) row `M2` (read): "A change of the nearest binary. Carry the same
  margin across every change, or rule the changes out. Note 107 constrains some transfers but
  allows further ones."
- Note 41 section 1 and note 37: **not read here**; note 37 is stated in the child as not read, and
  nothing below rests on either.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral
composition, a cited mathematical source, an unproved read-only join, external analysis or
numerical evidence. An explicit hypothesis is never the desired conclusion: a join's *conclusion*
may appear only as an antecedent of a one-step implication, and the join itself is listed in
DROPPED. No bound is widened and no case is dropped.

Conventions. `u` is the turn margin; `w = B_k/R`; `motion = f h^2/(2R^2)`; `tide = tau`;
`B_min`, `B_max` are the min and max of `B_k` over the far-body choices; `B` in MT-24/MT-31/MT-32
is `B_min`. Every row is one step; `show` means `unknown(...)` with `given(...): return show(...)`.

## Eligible ledger

### Group P: definitions and positivity

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MT-01 | `m_i,m_j,m_k > 0`, `M = m_i+m_j+m_k`, `M_p = m_i+m_j`, `n = m_i m_j/M_p`, `f = m_k M_p/M`, `G > 0`, `B_k = G m_k M_p` | `M_p > 0`, `n > 0`, `f > 0`, `B_k > 0` | sums, products and quotients of positives |
| MT-02 | `B_1,B_2,B_3 > 0`, `B_min = min_k B_k`, `B_max = max_k B_k` | `0 < B_min <= B_max` | min and max of three positives |
| MT-03 | `alpha = m_j/M_p`, `beta = m_i/M_p`, `M_p = m_i+m_j` | `alpha + beta = 1` | substitute the definitions; the numerators sum to `M_p` |
| MT-04 | `m_i,m_j > 0`, `M_p = m_i+m_j`, `alpha = m_j/M_p`, `beta = m_i/M_p` | `0 < alpha < 1`, `0 < beta < 1` | each positive numerator is smaller than the positive denominator |
| MT-05 | `B_k = G m_k M_p`, `alpha = m_j/M_p`, `beta = m_i/M_p` | `B_k beta = G m_k m_i`, `B_k alpha = G m_k m_j` | substitute and cancel `M_p` |
| MT-06 | `alpha,beta` as above, `B_k = G m_k M_p`, `n = m_i m_j/M_p` | `B_k alpha beta = G m_k n` | `alpha beta = m_i m_j/M_p^2`; multiply by `G m_k M_p` |
| MT-07 | `f = m_k M_p/M`, `B_k = G m_k M_p` | `f G M = B_k` | substitute `f` and cancel `M` |

### Group F: the algebra of the exact formula (F)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MT-08 | `u = G m_k m_i/d_i + G m_k m_j/d_j - K`, `K = f h^2/(2R^2)`, `tau = B_k[beta(1/d_i - 1/R) + alpha(1/d_j - 1/R)]`, `w = B_k/R`, `B_k beta = G m_k m_i`, `B_k alpha = G m_k m_j`, `alpha+beta = 1`, `R,d_i,d_j > 0` | `u = w - f h^2/(2R^2) + tau` | expand `tau`; substitute MT-05; collect `B_k(beta+alpha)/R = B_k/R = w`; replace `K` |

The two antecedents `u = G m_k m_i/d_i + G m_k m_j/d_j - K` (Jacobi split) and
`K = f h^2/(2R^2)` (turn speed) are DMT-01 and DMT-02. MT-08 is the algebra only.

### Group T: the tide bound, its normalization and the section-3 numbers

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MT-09 | `alpha > 0`, `beta > 0`, `alpha + beta = 1` | `alpha beta <= 1/4` | `(alpha-beta)^2 >= 0` gives `4 alpha beta <= (alpha+beta)^2 = 1` |
| MT-10 | `0 < alpha < 1`, `0 < beta < 1`, `rho = max(alpha,beta)` | `rho <= 1` | a maximum of two numbers each `< 1` is `<= 1` |
| MT-11 | `abs(tau) <= B_k alpha beta r^2/(R - rho r)^3`, `alpha beta <= 1/4`, `0 <= rho <= 1`, `r >= 0`, `R >= 8r`, `B_k >= 0` | `abs(tau) <= B_k r^2/(4(R-r)^3)` | `R - rho r >= R - r > 0`, so `1/(R-rho r)^3 <= 1/(R-r)^3`; multiply by `B_k alpha beta <= B_k/4` |
| MT-12 | `R >= 8r`, `r >= 0`, `R > 0` | `R - r >= 7R/8` | `r <= R/8`; subtract from `R` |
| MT-13 | `R >= 8r`, `r >= 0`, `R > 0` | `r^2 <= R^2/64` | `r <= R/8`; square both positive sides |
| MT-14 | `R - r >= 7R/8`, `R > 0` | `(R-r)^3 >= 343 R^3/512` | cube the positive lower bound |
| MT-15 | `abs(tau) <= B_k r^2/(4(R-r)^3)`, `r^2 <= R^2/64`, `(R-r)^3 >= 343 R^3/512`, `B_k >= 0`, `R > 0` | `abs(tau) <= 2 B_k/(343 R)` | substitute the two bounds: `(B_k/4)(R^2/64)(512/(343R^3)) = 2B_k/(343R)` |
| MT-16 | `abs(tau) <= 2 B_k/(343 R)`, `2/343 <= 1/100`, `B_k >= 0`, `R > 0` | `abs(tau) <= B_k/(100 R)` | multiply the bound by `B_k/R >= 0` |

The antecedent `abs(tau) <= B_k alpha beta r^2/(R - rho r)^3` (T1) is the Taylor conclusion DMT-03.

### Group M: the motion term

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MT-17 | `motion = f h^2/(2R^2)`, `R >= 2h^2/(G M)`, `f G M = B_k`, `w = B_k/R`, `R,G,M,f > 0` | `motion <= w/4` | multiply `R >= 2h^2/(GM)` by `f G M/(2R^2) > 0`; the left side is `fGM/(2R) = B_k/(2R)`, so `f h^2/R^2 <= B_k/(2R)` and `motion <= B_k/(4R) = w/4` |
| MT-18 | `motion = f h^2/(2R^2)`, `f > 0`, `h^2 >= 0`, `R > 0` | `motion >= 0` | a nonnegative product divided by a positive number |

The antecedent `R >= 2h^2/(G M)` is join 3 (DMT-04).

### Group S: the sandwich (S)

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MT-19 | `u = w - motion + tide`, `motion <= w/4`, `tide >= -w/100` | `u >= 37 w/50` | `u >= w - w/4 - w/100 = 74w/100 = 37w/50` |
| MT-20 | `u = w - motion + tide`, `motion >= 0`, `tide <= w/100` | `u <= 101 w/100` | `u <= w + w/100 = 101w/100` |

The antecedents `motion <= w/4`, `motion >= 0`, `tide >= -w/100`, `tide <= w/100` are MT-17,
MT-18, MT-16; `u = w - motion + tide` is MT-08. The hypothesis `R >= 8r` behind MT-16 is DMT-04.

### Group C: margin, size and diameter conversions

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MT-21 | `u >= 37w/50`, `w = B_k/R`, `R > 0`, `e > 0`, `R <= 37 B_k/(50 e)` | `u >= e` | multiply `R <= 37B_k/(50e)` by `e/R > 0`: `e <= 37B_k/(50R) = 37w/50` |
| MT-22 | `u >= e`, `u <= 101w/100`, `w = B_k/R`, `R,e > 0` | `R <= 101 B_k/(100 e)` | `e <= 101B_k/(100R)`; multiply by `R/e > 0` |
| MT-23 | `u >= 37B_k/(50R)`, `B_k >= B_min`, `0 < R <= S`, `B_min > 0`, `S > 0` | `u >= 37 B_min/(50 S)` | `B_k/R >= B_min/S`; multiply by `37/50 > 0` |
| MT-24 | `u >= 37B_k/(50S)`, `B_k >= B`, `S > 0`, `B > 0`, `e = B/(4S)` | `u >= e` | `37/50 >= 1/4`, so `37B/(50S) >= B/(4S) = e` |
| MT-25 | `u >= e`, `u <= 101B_k/(100R)`, `B_k <= B_max`, `R,e > 0` | `R <= 101 B_max/(100 e)` | `e <= 101B_k/(100R) <= 101B_max/(100R)`; multiply by `R/e` |
| MT-26 | `D >= R - r`, `r <= R/8`, `R >= 0` | `R <= 8D/7` | `R - R/8 = 7R/8 <= D` |
| MT-27 | `D <= R + r`, `r <= R/8` | `D <= 9R/8` | substitute `r <= R/8` into `D <= R + r` |
| MT-28 | `D <= 9R/8`, `R <= 101B_max/(100e)`, `B_max >= 0`, `e > 0` | `D <= 909 B_max/(800 e)` | multiply the two bounds; `9*101/(8*100) = 909/800` |
| MT-29 | `D <= 909B_max/(800e)`, `909/800 <= 57/50`, `B_max >= 0`, `e > 0` | `D <= 57 B_max/(50 e)` | replace the coefficient by the larger `57/50` |
| MT-30 | `R <= 8D/7`, `D <= D0`, `D0 >= 0` | `R <= 8D0/7` | multiply `D <= D0` by `8/7 > 0`; transitivity |
| MT-31 | `u >= 37B_k/(50R)`, `R <= 8D0/7`, `B_k >= B`, `B,D0 > 0`, `e = 16B/(25D0)` | `u >= e` | `37B_k/(50R) >= 259B_k/(400D0) >= 259B/(400D0) >= 16B/(25D0)` |
| MT-32 | `S1 >= 8D0/7`, `e = B/(4S1)`, `B,D0 > 0` | `e <= 16 B/(25 D0)` | `1/(4S1) <= 7/(32D0) <= 16/(25D0)`; multiply by `B` |
| MT-33 | `u >= e`, `u <= 101B_k/(100R)`, `R,e > 0`, `r <= R/8`, `m = min(d_i,d_j) <= R + r` | `m <= 57 B_k/(50 e)` | `R <= 101B_k/(100e)`; `m <= 9R/8 <= 909B_k/(800e) <= 57B_k/(50e)` |
| MT-34 | `B_min < B_max`, `S > 0` | `37B_min/(50S) < 37B_max/(50S)` | multiply the strict inequality by `37/(50S) > 0` |

The antecedents `R - r <= D <= R + r` and `m <= R + r` are geometry (DMT-05); `R >= 8r` (behind
`r <= R/8`) is DMT-04; `u >= e` in MT-33 is the child's hypothesis, not a derived fact.

### Group X: exact rational bookkeeping

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| MT-35 | none (exact rationals) | `1 - 1/4 - 1/100 = 37/50`; `1 + 1/100 = 101/100`; `2/343 <= 59/10000`; `2/343 < 1/100`; `909/800 <= 57/50`; `259/400 >= 16/25`; `7/32 <= 16/25`; `136/100 <= 101/74 <= 137/100`; `37/50 >= 1/4` | exact rational arithmetic (`exact`) |

## Coverage of every case of the child's claim

| Part of the child's claim | Eligible rows | Status of the part |
|---|---|---|
| Exact formula (F) at a turn: `u = w - motion + tau` | MT-01 to MT-08 | algebra eligible; the Jacobi split and the turn speed are DROPPED (DMT-01, DMT-02) |
| First-order cancellation `beta alpha - alpha beta = 0` | none | DROPPED inside the Taylor argument (DMT-03): a zero identity without the surrounding expansion proves nothing |
| Sharp tide bound T1 (`B_k alpha beta r^2/(R-rho r)^3`) | MT-05, MT-06, MT-09, MT-10 (algebra); MT-11 | T1 itself DROPPED (DMT-03); only its algebraic normalization is eligible |
| T2 and the section-3 tide numbers | MT-11 to MT-16, MT-35 | eligible conditional on T1 and `R >= 8r` (DMT-03, DMT-04) |
| Motion term `<= w/4` and `>= 0` | MT-17, MT-18, MT-07 | eligible conditional on `R >= 2h^2/(GM)` (DMT-04) |
| Sandwich (S) `37w/50 <= u <= 101w/100` | MT-19, MT-20 | eligible conditional on (F), T2 and the motion bound |
| Size gives margin at a turn | MT-21 | eligible conditional on (S) |
| Margin gives size at a turn | MT-22 | eligible conditional on (S) |
| One `e` for all far bodies (`e = B/(4S)`) | MT-23, MT-24 | eligible conditional on (S) |
| Margin gives a diameter bound | MT-25, MT-27, MT-28, MT-29 | eligible conditional on (S) and the geometry DMT-05 |
| Diameter gives margin (`e = 0.64 B/D0`) | MT-26, MT-30, MT-31, MT-35 | eligible conditional on the geometry DMT-05 |
| `e = B/(4S1)` with `S1 >= 8D0/7` works | MT-32 | eligible arithmetic |
| Section 6 comparison with `a_pair_that_keeps_back_holds_the_third` | MT-33 | eligible arithmetic (constant `1.14`); the existing theorem is DMT-08 |
| Correction 1: no "iff" at a fixed turn | none | DROPPED (DMT-06): needs the `h`/`tau` dependence and an explicit state |
| Correction 2: the two constants differ (`min_k` vs `max_k`) | MT-34 | eligible |
| Correction 3: T1 is the sharp tide bound, `rho r < R` | MT-09, MT-11 | T1 DROPPED (DMT-03); the normalization is eligible |
| The 200000-draw float check | none | DROPPED (DMT-07): numerical evidence |
| Join 3: `R >= 8r`, `R >= 2h^2/(GM)` at every turn beyond S1 | none | DROPPED (DMT-04): unproved read-only join |
| `M2` proper: carrying `D` across changes of nearest pair | none | DROPPED (DMT-09): outside this child, open |

No part of the child's claim is omitted: each part has either an eligible mechanical row or a
DROPPED entry, and the boundary cases (fixed turn versus all turns, one turn versus every far
body) are named where they occur.

## DROPPED (ineligible), with the exact reason

- **DMT-01. The Jacobi energy split `u = G m_k m_i/d_i + G m_k m_j/d_j - K` in the centre frame.**
  A coordinate identity read from the leaf and note 41 section 1, not derived; the chem theorem
  `jacobi_split` is a `sorry`. Ineligible: unproved read-only join. Its conclusion is the explicit
  antecedent of MT-08 only.
- **DMT-02. The turn speed `R' = 0` gives `|Y'| = h/R`, hence `K = f h^2/(2R^2)`.** A geometric
  join on the turn convention, bundled into the same `sorry`. Ineligible: unproved read-only join.
  Antecedent of MT-08 only.
- **DMT-03. The Taylor/Hessian proof of T1**, `abs(tau) <= B_k alpha beta r^2/(R-rho r)^3`,
  including `1/d_i = g(alpha)`, `1/d_j = g(-beta)`, the first-order cancellation, the integral
  remainder, the Hessian eigenvalues `2/|x|^3` and `-1/|x|^3`, and the segment distance
  `R - |t| r`. Uses `A06`/Taylor's theorem and a hand operator-norm bound; `tide_is_small` is a
  `sorry`. Ineligible: `A06`, external analysis and an unproved join. Only the T1 *conclusion* is
  an explicit antecedent of MT-11.
- **DMT-04. Join 3: `R >= 8r` and `R >= 2h^2/(G M)` hold at every turn beyond S1.** Quoted from
  `fact_what_is_left` through the docstrings of `at_a_turn_the_pair_keeps_back` and
  `a_far_body_has_little_motion_at_a_turn`; the child states it was not re-read there. Ineligible:
  unproved read-only join (and a cited leaf result). Antecedent of MT-11 to MT-15, MT-17 and the
  `r <= R/8` rows.
- **DMT-05. The distance and diameter geometry** `R - r <= d_i, d_j <= R + r` and
  `R - r <= D <= R + r`, with `D` the diameter. Read joins; the K3 ledger derives (F2)/(F4) by
  hand, not in a program. Ineligible as facts: unproved read-only joins. Their scalar
  consequences are explicit antecedents of MT-26, MT-27 and MT-33 only.
- **DMT-06. Correction 1: "`u_k >= e` is not equivalent to `R <= C_k(e)` at a single state".**
  Needs the full dependence of `u_k` on `h` and `tau` (DMT-01, DMT-02) and an explicit state
  exhibiting both signs; the "factor 1.37" part is arithmetic (MT-35) but the non-equivalence is
  not a scalar implication. Ineligible: unproved join and an external/numerical witness. Only the
  one-way implications MT-21 and MT-22 are eligible.
- **DMT-07. The 200000-draw float check** that `|tau|` is at most `0.992` of the T1 bound.
  Numerical evidence; it decides nothing and is not used. Ineligible: numerical evidence.
- **DMT-08. The section-6 comparisons** with `at_a_turn_the_pair_keeps_back`,
  `a_pair_that_keeps_back_holds_the_third`, `staying_is_the_margin_at_every_turn` and
  `a_far_body_has_little_motion_at_a_turn`, and the claimed consistency of the constants. These
  are quoted theorem statements read from other leaves; matching their `B` to `G m_k M_p` and
  their constants requires their proofs. Ineligible: unproved read-only joins and cited leaf
  results. Only the scalar comparison MT-33 is eligible.
- **DMT-09. `M2` proper: carrying the same diameter or margin across a change of the nearest
  pair.** The child ends by saying this is not addressed; it is the open carry of the parent. Also
  the "one `e` over all turns" existence statement, as opposed to the per-state arithmetic MT-24,
  is the parent's assembly. Ineligible: open external analysis.
- **DMT-10. The universal reading of section 4** ("at every turn", "across all far bodies",
  "the diameter at the turns") as an all-time statement. The rows are per-state; upgrading them
  needs the turn convention and a maximum/turn argument. Ineligible: unproved read-only joins and
  external analysis. MT-24/MT-25 are the per-state pieces.
- **DMT-11. `A06` (FTC2), `A15` (symbolic trigonometry), wave-integral composition, and any
  integral or trigonometric atom.** Explicitly excluded by the round rule. No eligible row uses
  one; DMT-03 is the only nearby user and it is dropped.
- **DMT-12. Every float, `Decimal`, seeded-random, grid, CSV or finite-integration computation**
  (the 200000 draws, any numerical constant check). Numerical evidence only; it decides nothing.
- **DMT-13. Cited sources:** note 41 sections 1 (read, used only for notation), note 37 (not
  read; nothing rests on it), the textbook Jacobi variables, the textbook Hessian of `1/|x|`, and
  any other paper. Cited mathematical sources; not derived here.
- **DMT-14. The exactness claim "tau is not an estimate" / (F) is an identity at every turn.**
  This is a statement about the derivation (DMT-01/02); only its algebraic shadow MT-08 is
  eligible.

## Boundary

This ledger is a mechanical decomposition, not a proof of the child or of `M2`. It proves no
dynamical fact: no turn existence, no `R >= 8r` or `R >= 2h^2/(GM)` at turns, no Jacobi split, no
tide estimate, no orbit-level carry of the margin across a pair change. It decides no rational
start and closes no node. Every eligible row is a single exact implication, conditional on the
dropped joins named above. `--sorries` on `m2-turn-margin-formula.totum.py` lists exactly
`jacobi_split` and `tide_is_small`, both DMT-01/DMT-02 and DMT-03 here; `--sorries` on
`general_theorem.totum.py` is unchanged. No strict closure is claimed.
