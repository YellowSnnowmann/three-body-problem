# m1-extract-h11-diameter-from-spin: mechanical micro-ledger for h11 under H1

This is a read-only extraction, not a proof and not a closure. It breaks the exact
remaining claim of the child **h11-diameter-from-spin** under parent **H1** into
one-step elementary obligations. It keeps only self-contained implications that
current chemlean can check, and it names every excluded piece with the reason it is
ineligible. **h11 stays OPEN and parent H1 stays OPEN.** No node or leaf is closed,
no `sorry` is discharged, and no proof program is written or edited. This file is new.

## Read basis

- [`h11-diameter-from-spin.md`](h11-diameter-from-spin.md): the statement, the four
  items, the three hand joins J1 to J3, and the constants. Read in full.
- [`h11-diameter-from-spin.chem.py`](h11-diameter-from-spin.chem.py): read in full. It
  has five scalar theorems and one `sorry` function holding J1, J2 and J3 by name.
- [`note 184`](../notes/184-b-polar-band.md) section 1 and
  [`note 95`](../notes/95-b-forced-pair.md) section 1: read for the claim and for the
  definitions of alpha, beta, nu, gamma, K, lambda, rho, W. The notes are sources of
  definitions and of the joins; nothing below rests on a result from them.
- [`LEAF_B.md`](../../LEAF_B.md) H tree, [`H-README.md`](H-README.md) H1 row,
  [`H-CLOSURE.md`](H-CLOSURE.md) H1 verdict, and [`m1-micro-inventory.md`](m1-micro-inventory.md)
  line 213: read for the parent and child framing. h11 is a non-strict H1 leaf whose
  only remaining gap is the hand joins J1 to J3.
- Format exemplars [`m1-extract-b.md`](m1-extract-b.md) and
  [`m1-extract-a2-radical-sign-sound.md`](m1-extract-a2-radical-sign-sound.md): read
  for the row conventions.

**Joined by reading, not checked here.** The note 95 definitions of the mass ratios
and of L, E, s and h. The physical identifications J1, J2 and J3. That `p` is the
note 183 `p`. That `|L| > 0` on the safe prefix. No program checks these.

## The exact remaining claim

Let `m1, m2, m3 > 0`. Put

    alpha = m1/(m1+m2),  beta = 1-alpha,  nu = alpha beta,
    gamma = m3/(m1+m2),  K = 1+gamma,  lambda = gamma/nu,
    rho = lambda/K,  W = 1+lambda.

Take a solution on a time interval, the safe prefix, with every gap at least 1,
pair 12 closest at t = 0, and

    |E+1/2| <= 1/6,    p = rho sqrt(K)/|L|.

Put `C1 = sqrt(2W)`, `c = rho sqrt(K)/sqrt(2W(1+rho))`, `C = 3W`. If `p < p0`
with `p0 = min(sqrt(1/(6 eta)), c/(2C))`, then at every point of the prefix:

1. `T = |u|^2/2 + rho |V|^2/2 <= W`, so `|u| <= C1` and `|V| <= C1/sqrt(rho)`.
2. the least gap `m` satisfies `1 <= m <= 3W`.
3. the largest gap `D` satisfies `D >= c/p`.
4. pair 12 is the unique nearest pair for the whole prefix, so `r = |q| <= 3W`
   and `|s| <= 3W C1`.

Write `a = |u|`, `b = |V|`, `Lc = |L|`, `r = r12 = |q|`, `R = |Y|`,
`D = max(r12,r13,r23)`, `m = min(r12,r13,r23)`, `x_i = 1/r_i`, `xm = 1/m`.
All rows are pointwise in t. The universal statement "at every point of the
prefix" is the same implication applied at an arbitrary t; it is not a separate
scalar obligation.

The load-bearing split is this: J1 supplies the energy, spin and kinetic
identities; J2 supplies the cross-product and centre bounds; J3 supplies the
triangle inequality and continuity. None of the three is proved here. What remains,
once their scalar consequences are taken as hypotheses, is the finite order
algebra below.

## Conventions

"One step" is one substitution, one order comparison, one addition of inequalities,
one division by a positive quantity, one product of nonnegative factors, or one
expansion. A row may cite an earlier row in its step. A geometric or scalar
antecedent that is itself a hand join appears only as an explicit hypothesis of a
self-contained implication and is listed in the dropped section. No row states as a
hypothesis the conclusion it is meant to prove. The chemlean route is
`unknown(..., above=0)` with `with given(...): return show(...)`. The rows use only
polynomial and rational order arithmetic; no square root appears in a row. The
positive constants `C1`, `B`, `c` and `k` are fixed by their squares, and the
displayed root equalities are the dropped identification D-05.

## Eligible ledger

### Group P: positivity and the named constants

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H11-P01 | `m1, m2 > 0`, `alpha = m1/(m1+m2)` | `alpha > 0` | positive divided by a positive sum |
| H11-P02 | `m1, m2 > 0`, `alpha = m1/(m1+m2)`, `beta = 1-alpha` | `beta = m2/(m1+m2) > 0` | substitute alpha; the numerator is `m1+m2-m1 = m2` |
| H11-P03 | `alpha > 0`, `beta > 0`, `nu = alpha beta` | `nu > 0` | product of two positives |
| H11-P04 | `m1, m2, m3 > 0`, `gamma = m3/(m1+m2)`, `K = 1+gamma` | `gamma > 0`, `K > 0` | positive quotient; add 1 |
| H11-P05 | `gamma > 0`, `nu > 0`, `lambda = gamma/nu`, `W = 1+lambda` | `lambda > 0`, `W > 1`, `W > 0` | positive quotient; add 1 |
| H11-P06 | `lambda > 0`, `K > 0`, `rho = lambda/K` | `rho > 0` | positive quotient |
| H11-P07 | `W > 1`, `rho > 0` | `2W > 0`, `1+rho > 0`, `2W(1+rho) > 0` | multiply positives |
| H11-P08 | `W > 0`, `C = 3W` | `C > 0`, `C = 3W` | positive times 3 |
| H11-P09 | `Lc > 0`, `rho > 0`, `k > 0`, `p = rho k/Lc` | `p > 0`, `Lc p = rho k` | positive quotient; multiply by `Lc` |
| H11-P10 | `alpha+beta = 1`, `w12 = 1`, `w13 = lambda alpha`, `w23 = lambda beta`, `W = 1+lambda` | `w12+w13+w23 = W` | substitute: `lambda alpha + lambda beta = lambda(alpha+beta) = lambda` |

### Group E: item 1, the speed bounds

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H11-E01 | `abs(E+1/2) <= 1/6` | `E <= -1/3` and `E <= 0` | from `E+1/2 <= 1/6`, and `-1/3 < 0` |
| H11-E02 | `r > 0`, `r >= 1`, `x = 1/r` | `0 < x <= 1` | reciprocal of a positive is positive and reverses the order |
| H11-E03 | `w >= 0`, `0 <= x <= 1` | `w x <= w` | multiply `x <= 1` by `w >= 0` |
| H11-E04 | `w_i >= 0`, `x_i <= 1` for `i = 1,2,3`; `S = w1 x1+w2 x2+w3 x3`; `W = w1+w2+w3` | `S <= W` | E03 termwise, then add the three inequalities |
| H11-E05 | `T = E+S`, `E <= 0`, `S <= W` | `T <= W` | add `E <= 0` to `S <= W` |
| H11-E06 | `a, b >= 0`, `T = a^2/2 + rho b^2/2`, `rho > 0`, `T <= W` | `a^2 + rho b^2 <= 2W` | multiply by 2 and substitute T |
| H11-E07 | `a >= 0`, `a^2 <= 2W`, `C1 > 0`, `C1^2 = 2W` | `a <= C1` | `C1^2-a^2 = (C1-a)(C1+a) >= 0` and `C1+a > 0` |
| H11-E08 | `b >= 0`, `rho > 0`, `rho b^2 <= 2W` | `b^2 <= 2W/rho` | divide by `rho > 0` |
| H11-E09 | `b >= 0`, `b^2 <= 2W/rho`, `B > 0`, `rho B^2 = 2W` | `b <= B` | `B^2-b^2 = (B-b)(B+b) >= 0` and `B+b > 0` |

### Group N: item 2, the nearest gap

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H11-N01 | every gap `r_i >= 1`, `m = min_i r_i` | `m >= 1` | a minimum of numbers each at least 1 |
| H11-N02 | `m > 0`, `r_i >= m`, `x_i = 1/r_i`, `xm = 1/m` | `0 < x_i <= xm` | reciprocal reverses the positive order |
| H11-N03 | `T = E+S`, `T >= 0`, `E <= -1/3` | `S >= 1/3` | `S = T-E >= -E >= 1/3` |
| H11-N04 | `w_i >= 0`, `x_i <= xm`, `S = sum_i w_i x_i`, `W = sum_i w_i` | `S <= W xm` | E03 termwise with `xm`, add, and factor `xm` |
| H11-N05 | `S >= 1/3`, `S <= W xm` | `W xm >= 1/3` | chain the two inequalities |
| H11-N06 | `W xm >= 1/3` | `3W xm >= 1` | multiply by 3 |
| H11-N07 | `m > 0`, `xm = 1/m`, `3W xm >= 1` | `m <= 3W` | multiply by `m > 0` and substitute `xm` |

### Group D: item 3, the diameter lower bound

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H11-D00 | `D = max(r12,r13,r23)` | `D >= 0` and `r_ij <= D` for each pair | a maximum bounds each entry and is at least each |
| H11-D01 | `a >= 0`, `abs(s) <= r a`, `r <= D` | `abs(s) <= D a` | chain `r a <= D a` |
| H11-D02 | `b >= 0`, `abs(h) <= R b`, `R <= D` | `abs(h) <= D b` | chain `R b <= D b` |
| H11-D03 | `rho > 0`, `D >= 0`, `Lc <= abs(s)+rho abs(h)`, `abs(s) <= D a`, `abs(h) <= D b` | `Lc <= D(a+rho b)` | add the two bounds, substitute, factor `D` |
| H11-D04 | `a, b` real, `rho > 0` | `(1+rho)(a^2+rho b^2)-(a+rho b)^2 = rho(a-b)^2 >= 0` | expand and collect |
| H11-D05 | `a, b` real, `rho > 0`, `a^2+rho b^2 <= 2W` | `(a+rho b)^2 <= 2W(1+rho)` | D04 gives `(a+rho b)^2 <= (1+rho)(a^2+rho b^2)`; multiply the bound |
| H11-D06 | `Lc >= 0`, `D >= 0`, `a+rho b >= 0`, `Lc <= D(a+rho b)` | `Lc^2 <= D^2(a+rho b)^2` | square a nonnegative inequality |
| H11-D07 | `Lc^2 <= D^2(a+rho b)^2`, `(a+rho b)^2 <= 2W(1+rho)` | `Lc^2 <= 2W(1+rho)D^2` | chain |
| H11-D08 | `Lc p = rho k`, `k^2 = K` | `Lc^2 p^2 = rho^2 K` | square the equality and substitute `k^2` |
| H11-D09 | `Lc^2 p^2 <= 2W(1+rho)D^2 p^2`, `Lc^2 p^2 = rho^2 K` | `2W(1+rho)D^2 p^2 >= rho^2 K` | substitute and reverse the comparison |
| H11-D10 | `c > 0`, `c^2 = rho^2 K/(2W(1+rho))`, `2W(1+rho) > 0`, `2W(1+rho)D^2 p^2 >= rho^2 K` | `D^2 p^2 >= c^2` | divide by `2W(1+rho) > 0` |
| H11-D11 | `D >= 0`, `p > 0`, `c > 0`, `D^2 p^2 >= c^2` | `D p >= c` | `(Dp-c)(Dp+c) = D^2p^2-c^2 >= 0` and `Dp+c > 0` |
| H11-D12 | `D p >= c`, `p > 0` | `D >= c/p` | divide by `p > 0` |

### Group U: item 4, no tie and the r, s bounds

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H11-U01 | `g1 = g2 = m`, `g3 <= g1+g2`, `D = g3` | `D <= 2m` | substitute `g1 = g2 = m` |
| H11-U02 | `D <= 2m`, `m <= 3W` | `D <= 6W` | multiply the second by 2 and chain |
| H11-U03 | `p < c/(6W)`, `c > 0`, `W > 0` | `c/p > 6W` | invert the positive `p` and multiply by `c` |
| H11-U04 | `D >= c/p`, `c/p > 6W` | `D > 6W` | chain |
| H11-U05 | `D <= 6W`, `D > 6W` | no tie of two least gaps (contradiction) | two opposite order comparisons |
| H11-U06 | `0 < p < p0`, `p0 = min(A, c/(2C))`, `C = 3W` | `p < c/(6W)` | `min <= c/(2C)`, substitute `2C = 6W`, chain |
| H11-U07 | pair 12 is nearest, so `r = m`; `m <= 3W` | `r <= 3W` | substitute `m` |
| H11-U08 | `abs(s) <= r a`, `r <= 3W`, `a <= C1`, `r, a >= 0` | `abs(s) <= 3W C1` | chain `r a <= 3W a <= 3W C1` |

### Group C: the eta and p0 remark

These rows are not needed for items 1 to 4. They cover the parenthetical remark in
the statement.

| ID | Exact hypotheses | Exact conclusion | The one step |
|---|---|---|---|
| H11-C01 | `0 < p < p0`, `p0 = min(A, B)` | `p < B` | the minimum is at most `B`; chain |
| H11-C02 | `eta >= 0`, `0 < p < p0`, `eta p0^2 <= 1/6` | `eta p^2 <= 1/6` | `p^2 < p0^2`; multiply by `eta >= 0` |
| H11-C03 | `abs(E+1/2) <= eta p^2`, `eta p^2 <= 1/6` | `abs(E+1/2) <= 1/6` | chain |

## Coverage of every case of h11's claim

| Clause or case of the claim | Where it enters | Status |
|---|---|---|
| Positive masses and the named constants | H11-P01 to H11-P10 | eligible |
| Safe prefix, every gap at least 1 | H11-E02, H11-N01, the interval itself | floor and reciprocal rows eligible; existence and conservation dropped, D-06 |
| Pair 12 closest at t = 0 | H11-U05 applied at t = 0 | pointwise uniqueness eligible; identity over time dropped, D-04 |
| `abs(E+1/2) <= 1/6` | H11-E01 | eligible |
| Lower half `E >= -2/3` of the same bound | none | unused by the leaf; no obligation |
| `p = rho sqrt(K)/abs(L)`, `abs(L) > 0` | H11-P09, H11-D08 | algebra eligible; the root and physical identifications dropped, D-05 and D-10 |
| `p < p0` with the given `p0` | H11-U06, H11-C01 | eligible |
| `eta p0^2 <= 1/6` gives `abs(E+1/2) <= 1/6` | H11-C02, H11-C03 | eligible; deriving the `eta p0^2` bound from the root form dropped, D-07 |
| Item 1: `T <= W` | H11-E03 to H11-E05 | eligible given the J1 energy identity (D-01) |
| Item 1: `a <= C1` | H11-E06, H11-E07 | eligible in squared constant form; root display D-05 |
| Item 1: `b <= C1/sqrt(rho)` | H11-E08, H11-E09 | eligible as `b <= B` with `rho B^2 = 2W`; root display D-05 |
| Item 2: `m >= 1` | H11-N01 | eligible |
| Item 2: `m <= 3W` | H11-N03 to H11-N07 | eligible |
| Item 3: `D >= c/p` | H11-D00 to H11-D12 | eligible in the squared constant form; root display D-05; J2 convexity D-02; J1 spin identity D-01 |
| Item 4: no two gaps tie, at any time | H11-U01 to H11-U05, H11-U06 for the threshold | eligible; triangle inequality and the tie bound are split D-02 and D-03 |
| Item 4: pair 12 is the unique nearest pair for the whole prefix | H11-U05 gives only the pointwise no-tie fact | **dropped**, D-04 (continuity and connectedness) |
| Item 4: `r <= 3W` | H11-U07 | eligible conditional on pair 12 being the nearest pair at that time; persistence dropped, D-04 |
| Item 4: `abs(s) <= 3W C1` | H11-U08 | eligible conditional as above; J2 cross-product bound D-02 |
| Equal inner masses not excluded, unequal not used | none | no obligation; scope remark D-09 |
| Constants depend only on the masses | H11-P01 to H11-P08 | positivity eligible; the dependency claim itself dropped, D-08 |
| Not claimed: after-prefix closest pair, `R p^2` large, dynamics | none | out of scope, D-11 |
| Float run or numerical evidence | none | the leaf uses none; D-12 |
| A06, A15, wave-integral composition, H1/H2 averaging | none | not used by the scalar chain; D-13 |

## Dropped pieces and why each is ineligible

- **D-01. J1, the energy and spin in the reduced-mass variables.** The identities
  `T = |u|^2/2 + rho|V|^2/2`, `E = T - w12/r12 - w13/r13 - w23/r23` with
  `w12 = 1`, `w13 = m3/m2`, `w23 = m3/m1`, and `L = s + rho h`. They are read from
  notes 95 and 183 and checked only by hand algebra in h11 section 1. **Ineligible:
  unproved read-only join from cited notes.** Rows H11-E05, H11-E06, H11-D03 and
  H11-D08 take their scalar consequences as explicit hypotheses. The pure weight-sum
  identity is kept as H11-P10; the physical identification of `lambda alpha` with
  `m3/m2` is not used and stays dropped.
- **D-02. J2, the cross-product bounds and the pair-centre convexity.**
  `abs(s) <= r a`, `abs(h) <= R b`, and, by convexity of distance, `R <= D`; also
  `r <= D` from the definition of D. The convexity step is geometry. **Ineligible:
  unproved read-only geometric join.** Rows H11-D01, H11-D02, H11-D03 and H11-U08
  take the scalar consequences as explicit hypotheses.
- **D-03. J3a, the triangle inequality for the three gaps.** `g3 <= g1+g2` when the
  other two gaps are `g1` and `g2`. **Ineligible: unproved read-only geometric
  join.** H11-U01 takes it as an explicit hypothesis.
- **D-04. J3b, continuity and the nearest-pair identity argument.** The gaps are
  continuous in time. The set of times where pair 12 is the unique nearest pair is
  open, and so is the set where another pair is. These sets partition the connected
  safe prefix, and pair 12 is in the first at t = 0, so pair 12 stays the unique
  nearest pair. **Ineligible: unproved read-only join (continuity and connectedness).**
  The eligible rows give only the pointwise fact that no two gaps can tie. The
  unconditional item 4 statement, `r <= 3W` and `abs(s) <= 3W C1` for the whole
  prefix, stays open with this join.
- **D-05. The real square roots and the displayed root forms.** `C1 = sqrt(2W)`,
  `k = sqrt(K)`, `c = rho sqrt(K)/sqrt(2W(1+rho))`, `p = rho sqrt(K)/abs(L)`, and
  the displays `abs(u) <= C1`, `abs(V) <= C1/sqrt(rho)`, `D >= c/p`. The existence
  and identification of the positive roots is real analysis. **Ineligible: unproved
  read-only join.** The rows use positive `C1`, `B`, `c`, `k` fixed by their squares.
  The squared, ordered forms are eligible; the root displays are recovered only after
  this dropped identification.
- **D-06. Dynamics, the safe prefix and conservation.** That there is a solution on
  an interval with every gap at least 1, that `E` and `L` are conserved, that the
  stated `E` and `L` are the physical ones, and that the hypotheses hold at every
  point. **Ineligible: external analysis and read joins from notes 95 and 184.**
  Every row is a pointwise implication; its quantification over the prefix is not
  proved here.
- **D-07. The `sqrt` half of p0.** `p0 = min(sqrt(1/(6 eta)), c/(2C))`; deriving
  `eta p0^2 <= 1/6` from the square-root expression is the real-analysis join D-05.
  The conversion that uses `eta p0^2 <= 1/6` is eligible as H11-C02 and H11-C03.
  **Ineligible as a row: unproved read-only join.** The bound `eta p0^2 <= 1/6` is
  taken as an explicit hypothesis when used.
- **D-08. "The constants depend only on the masses."** This is a dependency and
  structural claim about the definitions, not a scalar implication. The positivity
  of the named constants is H11-P01 to H11-P08. **Ineligible as a proof step:
  structural/definitional, not a mathematical obligation.**
- **D-09. Scope remarks on the masses.** Unequal inner masses are not used, and equal
  inner masses are not excluded. **Ineligible: out of scope, not a claim of this
  leaf.**
- **D-10. The setup identifications.** `p` is note 183's `p`; `abs(L) > 0` on the
  prefix; pair 12 is the closest pair at t = 0; `p < p0`. These are read from the
  notes or assumed. **Ineligible: unproved read-only joins and assumed input.**
  Their algebraic consequences are H11-P09 and H11-U05 at t = 0.
- **D-11. What h11 does not claim.** That pair 12 stays closest after the prefix
  leaves the floor, that `R p^2` is large, that `H = sqrt(K)/p + O(1)`, and any
  dynamics. **Ineligible: not part of h11's conclusion; these belong to later H1 and
  H3 leaves.**
- **D-12. Numerical or float evidence.** The leaf uses no float run. A float run
  would be a guess, not a proof. **Ineligible: numerical evidence.**
- **D-13. The H1/H2 machinery.** Note 183 and 184 averaging, wave-integral
  composition, invariant-circle theory, A06 (definite integral/FTC2), A15 (symbolic
  trigonometry), and the other H leaves. None is used by h11's scalar chain.
  **Ineligible: A06, A15, wave-integral composition, cited sources and external
  analysis.** No row above uses any of them.
- **D-14. The meta-commentary in the statement.** "The statement as given in the
  task is right", the correction that `abs(s)` bounded is item 4, and the note that
  `p0` depends on `eta`. These are remarks about the proof, not obligations. Their
  content is covered by H11-U05, H11-U07 and H11-U08, and D-04 for the missing
  persistence step. **Ineligible: out of scope.**

## What this ledger does and does not do

- It isolates the mechanical part of h11: the positivity of the named constants,
  the speed chain, the nearest-gap chain, the squared diameter chain, and the tie
  contradiction. These are one-step implications that current chemlean can check
  once their scalar antecedents are given.
- It does **not** prove J1, J2 or J3. It does not prove the persistence of the
  nearest-pair identity, the energy and spin identities, the cross-product bounds,
  the convexity of the pair centre, continuity, or the safe-prefix dynamics. Those
  are dropped with named reasons.
- It writes no proof program and edits no existing file. Every `sorry`, open
  reduction and hand join of h11 remains open.
- **No strict closure is claimed.** Several eligible rows take dropped joins as
  explicit scalar antecedents, which is allowed, but the joins themselves are not
  claimed. Child **h11 stays OPEN** and parent **H1 stays OPEN**.
