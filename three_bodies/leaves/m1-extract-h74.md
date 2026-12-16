# m1-extract-h74: mechanical micro-ledger for H74 under parent H7

This is a read-only extraction, not a proof and not a closure. It breaks the exact
remaining claim of the child **H74** ("Deduce the all-time alternatives under
NOHIT", [note 186](../notes/186-b-rational-returns.md) section 5) under parent
**H7** ("Exclude that interval on a family of rational inputs") into one-step
elementary obligations. It keeps only self-contained implications that current
totum can check, and it names every excluded piece with the reason it is
ineligible. **H74 stays HAND/OPEN and parent H7 stays HAND/OPEN.** No node or
leaf is closed, no `sorry` is discharged, no strict closure is claimed, and no
proof program is written or edited. This file is new.

## Read basis

- [`186-b-rational-returns.md`](../notes/186-b-rational-returns.md): read in
  full. Section 1 fixes the notation and the two claims; section 5 is H74's
  exact claim; sections 2 to 4 are the H71 to H73 exclusion of (3), used here
  only as an input, not re-derived.
- [`185-b-shrinking-band.md`](../notes/185-b-shrinking-band.md): read in full.
  This is the directly linked dependency ledger for H74's blockers. Sections 2
  and 3 supply (2) of note 185, the drift and the geometric quantities; section
  5 supplies the no-traverse statement; section 6 supplies `t <= C_1 xi_ph` and
  the radial bound; section 7 supplies the finite-angle sign argument.
- [`../b_shrinking_band.totum.py`](../b_shrinking_band.totum.py): read in full.
  It checks the centred-action identity and the launch-projection polynomial
  core. No new program is written.
- [`LEAF_B.md`](../../LEAF_B.md) H7 tree and the H71 to H75 bullet, and
  [`m1-micro-inventory.md`](m1-micro-inventory.md) line 287: read for the parent
  and child framing. H74 has no dedicated original leaf; note 186 is its only
  source.
- Format exemplars [`m1-extract-h65.md`](m1-extract-h65.md) and
  [`m1-extract-h66.md`](m1-extract-h66.md): read for the row conventions and the
  dropped-piece style.

**Joined by reading, not checked here.** The mass setup, `p`, the distance
floor one, the safe-prefix convention, the note 52 chart, equations (1) and (2)
of note 185, the display `D(t) = t (I+I_inf)/(2 I^2 I_inf^2)`, the bound
`t <= C_1 xi_ph`, the drift estimate of section 3, the H64 no-traverse
statement, the H66 finite-angle argument, the note 100 alignment limits, and
every limit, uniformity and quantifier "for sufficiently small/large". No
program checks these. They are dropped below with names, and the rows that need
their scalar consequences take those consequences as explicit hypotheses.

## The exact remaining claim

Notation of note 186 sections 1 and 5. `G = 1`, floor one, fixed positive
rational masses with the first two unequal and summing to one. `S` is the
launch radius of the third body from the pair centre; `N = Y/S`, `z = sqrt(S) V`,
`w = N.z`, `T = |N x z|^2`, and `p` is the constant of note 185 with
`p ~ S^(-1/2)` and `H^2 = S T`. `h_* = exp(-a/p^3)` with `a, p > 0`. `t` is the
corrected action coordinate of note 185 section 2, `xi_ph = 1/(p^2 R)` with `R`
the physical radius, and `B_physical` is the physical outer binding. Fix
`B > 0` and `mu > 0`; assume exact rational input of height at most `S^B`, `E <=
-1/4`, all starting distances at least one, and (1) of note 186:

    mu <= T,   mu <= |w|,   |z| <= 1/mu,   |E+1/2| <= eta p^2.

Assume NOHIT, and the conclusion of H71 to H73 excluding (3):

    not ( -h_* <= t_launch <= 5 h_* ).                                   (H74-in)

The child claims, with `eta` sufficiently small and `S` sufficiently large:

1. **Positive sign.** If `t_launch > 5 h_*`, then `t > 2 h_*` at every future
   time under NOHIT, and `R` is bounded by `C_1/(2 p^2 h_*)`.
2. **Negative sign.** If `t_launch < -h_*`, then `R` tends to infinity; on the
   finite future window of angle length `4 pi` the coordinate has limiting
   value `t <= -h_*/2`; `B_physical` has a strictly positive limit; the third
   body has a positive limiting outward speed; and the physical angle integral
   is less than `16`.
3. **Second claim under (2).** If also
   `1-(k.N)^2 >= mu` and `1-(k.m)^2 >= mu`, the alternatives are bounded motion
   and permanent departure with positive speed and physical angle below `16`.
4. **First claim.** If a sequence with `eta -> 0`, `S -> infinity` is unbounded
   and reaches physical angle `p^(-4)`, the same argument reconstructs (3), and
   H71 to H73 give a contradiction; hence no such unbounded recurrent input.

The load-bearing split: part 1 is the H64 no-traverse statement plus the
pointwise bound `t <= C_1 xi_ph`; part 2 is the H66 finite-angle sign argument,
the drift and the limits; part 3 is the H71 to H73 exclusion plus the dropped
dynamics; part 4 is the complement of (3) plus the same dropped dynamics and
H71 to H73. None of those is proved here. Once their scalar consequences are
taken as explicit hypotheses, the finite order algebra below is what remains.

## Conventions

"One step" is one substitution, one order comparison, one addition of
inequalities, one division or multiplication by a positive quantity, one
reciprocal of a positive, or one polynomial identity. A row may cite an earlier
row in its step. A scalar or geometric antecedent that is itself a hand join
appears only as an explicit hypothesis of a self-contained implication and is
listed in the dropped section. No row states as a hypothesis the conclusion it
is meant to prove. `h_*` is carried as a positive symbol; the rows never expand
the exponential, never evaluate a trigonometric function, and never integrate.
The rows use only polynomial and rational order arithmetic; no square root,
float or `o(1)` appears in a row.

## Coverage of every case of H74's claim

| Case or clause | Where it enters | Status |
| --- | --- | --- |
| `t_launch > 5 h_*` (positive sign) | A01 to A04 | scalar rows eligible; the no-traverse dynamics dropped D01 |
| `t_launch < -h_*` (negative sign) | B01 to B04, E02 | scalar rows eligible; the sign, drift and limits dropped D02 to D06 |
| `-h_* <= t_launch <= 5 h_*` | none | excluded input (H74-in) from H71 to H73; not an H74 obligation, D14 |
| Boundary `t_launch = -h_*` or `= 5 h_*` | none | lies in (3), so excluded; D14 |
| `t_launch = 0` | none | lies in (3), so excluded; D14 |
| NOHIT | all rows are under it | hypothesis; a hit is out of scope, D16 |
| `t > 2 h_*` forever | A01, A02 | the pointwise scalar form eligible; the all-time quantifier dropped D01 |
| `R` bounded by a power of `S` | A03 | scalar radius inequality eligible; the `t <= C_1 xi_ph` input dropped D01 |
| Bounded motion / bounded diameter | A04 | scalar assembly eligible; the inner bound `r = O(1)` dropped D03 |
| `R` tends to infinity | none | divergence and recurrence dropped D04, D05 |
| `t <= -h_*/2` on the finite angle | B02, B01 | scalar transfer eligible; the drift dropped D06 |
| `B_physical` strictly positive limit | B03, B04 | pointwise sign eligible; the limit and uniformity dropped D07 |
| Positive limiting outward speed | none | dynamics dropped D08 |
| Physical angle integral below `16` | none | definite integral and uniform limit dropped D09 |
| (2), both spin inequalities | antecedent of part 3 | no algebra needed; it is a hypothesis |
| Second claim assembly | A04, B04 plus dropped parts | the arithmetic is split across rows; the disjunction itself is D13 |
| First-claim fail sequence `eta -> 0`, `S -> infinity` | E01 | complement of (3) eligible; the rest dropped D10, D11, D12 |
| `A.N = T/K-1`, `|z|^2 = 2K` | E03 | the exact polynomial consequence eligible; the derivation and `o(1)` dropped D11 |
| `1-(k.N)^2` bounded below, `1-(k.m)^2 -> 1` | E04 | the finite lower bound eligible; the limits dropped D12 |
| Recurrent orbit, infinite angle | none | dynamics and definition dropped D10, D14 |
| Dovetail decision on the promise | none | algorithm and finite integrations dropped D15 |
| Apsidal launch `w = 0` | none | noted as uncovered; D16 |
| Bounded outer spin with `T -> 0` | none | noted as uncovered; D16 |
| Equal masses or outside the band | none | belongs to H/M1, not H7; D16 |
| Ineffective `eta`, `S_0`, `C_1`, `delta` | rows carry them as fixed symbols | the numeric thresholds dropped D17 |
| Any route through A06 or A15, wave-integral composition | none | excluded by rule; D18 |
| Any cited source or numerical evidence | none | excluded by rule; D18 |

## Eligible ledger

Group E: the sign split and the negative-sign coordinate.

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| H74-E01 | `t` real, `h_* > 0` | `-h_* <= t <= 5 h_*` or `t < -h_*` or `t > 5 h_*`; equivalently `not(-h_* <= t <= 5 h_*)` iff `t < -h_*` or `t > 5 h_*` | split on `t >= -h_*`; if so the negation of the upper bound forces `t > 5 h_*`, else `t < -h_*`; the reverse direction is the order tautology |
| H74-E02 | `t_0 < -h_*`, `|t - t_0| <= h_*/2`, `h_* > 0` | `t <= -h_*/2` | `t <= t_0 + h_*/2 < -h_* + h_*/2 = -h_*/2` |

Group A: the positive sign.

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| H74-A01 | `t > 2 h_*`, `h_* > 0` | `t > 0` | `2 h_* > 0`, so `t > 2 h_* > 0` |
| H74-A02 | `d = h_*`, `t > 2 d` | `t > 2 h_*` | substitute `d = h_*` |
| H74-A03 | `t > 2 h_*`, `t <= C_1 xi`, `xi = 1/(p^2 R)`, `p > 0`, `R > 0`, `C_1 > 0`, `h_* > 0` | `R < C_1/(2 p^2 h_*)` | `2 h_* < C_1 xi = C_1/(p^2 R)`; multiply by `p^2 R/(2 h_*) > 0` |
| H74-A04 | `D <= R + 2 r`, `R <= R_1`, `r <= r_1`, `R_1 >= 0`, `r_1 >= 0` | `D <= R_1 + 2 r_1` | `R + 2 r <= R_1 + 2 r_1`; chain |

Group B: the negative sign.

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| H74-B01 | `t <= -h_*/2`, `h_* > 0` | `t < 0` | `-h_*/2 < 0`, so `t <= -h_*/2 < 0` |
| H74-B02 | `D = t (I + I_inf)/(2 I^2 I_inf^2)`, `I > 0`, `I_inf > 0`, `t < 0` | `D < 0` | the factor `(I + I_inf)/(2 I^2 I_inf^2)` is a quotient of positives, hence positive; a negative times a positive is negative |
| H74-B03 | `D <= -delta`, `D = -rho B/p^2 + E`, `|E| <= delta/2`, `rho > 0`, `p > 0`, `delta > 0` | `-rho B/p^2 <= -delta/2 < 0`, hence `B > 0` | `-rho B/p^2 = D - E <= -delta + delta/2 = -delta/2`; divide by `-rho/p^2 < 0` |

Group J: the projection algebra of the first-claim reduction.

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| H74-J01 | `|N| = 1`, `T = |N x z|^2`, `w = N.z`, `|z|^2 = 2 K`, `A.N = T/K - 1`, `K != 0` | `1 - (A.N)^2 = T w^2/K^2` | `T = |z|^2 - w^2 = 2K - w^2`, so `A.N = 1 - w^2/K`; then `1 - (1 - w^2/K)^2 = (w^2/K)(2 - w^2/K) = w^2 T/K^2` |
| H74-J02 | `T >= mu`, `|w| >= mu`, `mu > 0`, `K > 0` | `T w^2 >= mu^3 > 0` and `T w^2/K^2 >= mu^3/K^2 > 0` | `w^2 >= mu^2`; multiply `T >= mu` by `w^2 >= mu^2`; divide by `K^2 > 0` |

## Already machine-checked, not open obligations

These are existing checks; the rows above cite them, and they are not
re-listed as open obligations.

- `b_shrinking_band.totum.py::the_launch_projection_keeps_the_exact_energy_error`
  checks `K^2 - (T - K)^2 = T w^2 - T (T + w^2 - 2 K)`. With the exact
  antecedent `T + w^2 - 2 K = 0` this is the polynomial core of H74-J01.
- `b_shrinking_band.totum.py::centering_the_inner_action_retains_the_factor_of_binding`
  checks the centred-action display used for `D(t)` in H74-B02. The identity is
  closed; its physical reading is dropped D07.
- Note 185 says no program establishes its barrier, its drift or its finite-angle
  sign argument. Those are not checked anywhere and are dropped below.

## Dropped pieces, with reasons

- **D01. The H64 no-traverse statement and `t > 2 h_*` forever.** For
  `exp(-a/p^3) <= d <= d_0` no safe segment goes from `t = 5d` to `t = 2d` or
  the reverse, and with `d = h_*` this gives `t > 2 h_*` at every future time.
  **Ineligible: a hand proposal resting on the invariant-circle theorem (a cited
  mathematical source), wave-integral composition, and external analysis.** Only
  the pointwise scalar forms A01 to A04 are eligible.
- **D02. `R` bounded "by note 185 section 6".** The input `t <= C_1 xi_ph` is
  read from a differentiated radial and angular estimate; the implication to a
  diameter bound also needs `r = O(1)` on the whole safe future. **Ineligible:
  unproved read-only join and external analysis.** A03 and A04 take `t <= C_1
  xi_ph`, `D <= R + 2r`, `r <= r_1` as explicit hypotheses.
- **D03. The bounded-motion identification.** That bounded `R` together with the
  inner bound is the second claim's "bounded motion", and that the inner radius
  stays bounded for all future. **Ineligible: a read-only join to note 185
  section 2.** Only the finite arithmetic A04 is eligible.
- **D04. "`chi` cannot advance `4 pi`" (note 185 section 7).** The H66 sign
  argument: the drift keeps `t <= -h_*/2` for the next `4 pi` of `chi`, then
  `e >= 1/2`, `psi` reaches `pi`, and `D(t) > 0`. **Ineligible: wave-integral
  composition, external analysis and the cited invariant-circle machinery.**
  B02 keeps only the scalar drift transfer.
- **D05. "`R` tends to infinity by the bounded velocities".** Infinitely many
  visits to a bounded region giving infinite `chi`, and the compactness and
  monotonicity arguments behind it. **Ineligible: external analysis and a
  read-only geometric join.**
- **D06. The drift estimate on the finite angle.** The bound `|t - t_0| <=
  h_*/2` over the window is read from the differentiated perturbative estimates
  of note 185 section 3. **Ineligible: unproved read-only join and external
  analysis.** E02 takes the absolute-value bound as an explicit hypothesis.
- **D07. "`B_physical` tends to a strictly positive value".** Equation (2) of
  note 185 with its `O(p^4 xi^3)` error, the limit and the uniformity of the
  error. **Ineligible: external analysis and a read-only join.** B02 and B03
  keep only the pointwise sign chain under explicit `D <= -delta` and
  `|E| <= delta/2` hypotheses.
- **D08. Positive limiting outward speed.** The bounded outer spin, the outward
  radial velocity and the limiting speed argument. **Ineligible: external
  analysis and a dynamical read-only join.**
- **D09. The physical angle integral below `16`.** That the ratio of the
  physical-angle rate to the `chi` rate tends uniformly to one, and the
  integration of the rate comparison over the whole future. **Ineligible: A06
  (FTC2), a definite integral, and a uniform limit (external analysis).**
- **D10. The first-claim fail sequence and its contradiction.** That
  unboundedness excludes `t_launch > 5 h_*`, that the angle excludes `t_launch
  < -h_*`, that "sections 2 to 4 give the contradiction", and that every
  recurrent orbit has infinite angle. **Ineligible: it depends on the unproved
  H71 to H73 exclusion, on limits, and on the open dynamical conclusion.** Only
  E01 reconstructs (3) from the two exclusions taken as hypotheses.
- **D11. `A.N = T/K - 1` and `1-(A.N)^2 = T w^2/K^2 + o(1)`.** The first
  identity follows "by expanding `V x h`" and needs the physical definitions of
  `A` and `h` from note 95 (not read); the second uses `|z|^2 -> 2K`. **Ineligible:
  unproved read-only joins and external limits.** J01 takes `A.N = T/K - 1` and
  the exact `|z|^2 = 2K` as explicit antecedents of a polynomial implication.
- **D12. The passage to `1-(k.N)^2` and `1-(k.m)^2`.** That `k x A -> 0` from
  the note 100 alignment argument, that `1-(k.N)^2` is bounded below by a
  positive constant, that `1-(k.m)^2` tends to one, and that this supplies (2)
  with a smaller fixed `mu`. **Ineligible: a cited internal source, limits and
  external analysis.** J02 keeps only the finite bound on `T w^2/K^2` from the
  exact hypotheses `T >= mu`, `|w| >= mu`.
- **D13. The assembly of the second claim.** That the two signs exhaust the
  complement and yield "bounded motion or positive-speed departure". The
  arithmetic pieces are A04 and B04, but the disjunction inherits the dropped
  dynamical conclusions and the dropped `<16` angle. **Ineligible as a whole:
  it is the open conclusion, not a finite step.** The case split itself is E01.
- **D14. The excluded interval (3).** `-h_* <= t_launch <= 5 h_*` is an input
  from H71 to H73, not an H74 obligation, and the boundary and zero cases lie in
  it. **Ineligible here: it belongs to the sibling children and is not
  re-derived.** H74 takes its negation (H74-in) as a hypothesis.
- **D15. The dovetail decision on the promise.** Dovetailing the positive-speed
  search from the general theorem with rigorous finite integrations seeking a
  lower bound above `16`. **Ineligible: numerical evidence, external analysis
  and an algorithm, not a one-step implication.**
- **D16. The uncovered restrictions and out-of-scope cases.** An apsidal launch
  with `w = 0`, a family with bounded outer spin and `T -> 0`, equal inner
  masses, the region outside the band, a hit, a positive-speed escape and the
  zero-energy branch. **Ineligible: out of H74's case set (they belong to F2,
  F3, H or M1) or noted by note 186 section 5 as not covered.**
- **D17. The ineffective constants and quantifiers.** `eta`, `S_0`, `C_1`,
  `delta`, `M`, `d_0`, "sufficiently small" and "sufficiently large". **Ineligible:
  ineffective analytic constants and quantifier choices, with no computational
  content.** The rows carry them as fixed positive symbols.
- **D18. The round exclusions.** Any route through A06 (FTC2), A15 (symbolic
  trigonometry), wave-integral composition, a cited mathematical source, an
  unproved read-only join, external analysis, or numerical evidence. **No row
  above uses any of them; any such route is ineligible by rule.** No float run
  is used, and a float run would be a guess, not a proof.

## What this ledger does and does not do

- It isolates the mechanical part of H74: the complement of (3) (E01), the
  positive-sign substitution and radius inequality with its diameter assembly
  (A01 to A04), the negative-sign drift transfer and the pointwise sign chain
  for `t`, `D(t)` and `B_physical` (E02, B01 to B03), and the projection algebra
  of the first-claim reduction (J01, J02).
- It does **not** prove H74. The missing inputs are exactly the H64 no-traverse
  statement, the `t <= C_1 xi_ph` and drift estimates, the H66 finite-angle
  argument, the divergence and the limits, the positive limiting speed, the
  `<16` angle, the dovetail algorithm, and the H71 to H73 exclusion itself.
  Those are dropped with named reasons.
- Every eligible row that uses a dropped join takes its scalar consequence as
  an explicit hypothesis; the join itself is not claimed. The rows that use
  `A.N = T/K - 1` and `D = -rho B/p^2 + E` do the same.
- It writes no proof program and edits no existing file. Every `sorry`, open
  reduction and hand join of H74 and H7 remains open. **No strict closure is
  claimed.** Child **H74 stays OPEN** and parent **H7 stays HAND/OPEN.**
