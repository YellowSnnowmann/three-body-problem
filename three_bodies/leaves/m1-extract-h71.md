# m1-extract-h71: mechanical micro-ledger for child H71 under parent H7

Read-only extraction. This file writes no proof program and edits no existing file.
It splits the exact remaining claim of child **H71** ("Reach any fixed power of the
launch radius in one circuit") under parent **H7** into elementary obligations with
one proof step each, and it names every ineligible piece and why. It claims no
strict closure.

## Sources read

- [`notes/186-b-rational-returns.md`](../notes/186-b-rational-returns.md) in full:
  H7's hypotheses in section 1 and H71 in section 2. Sections 3 to 8 were read only
  to know what H71 feeds; they are not obligations of this child.
- The directly linked dependency: [`notes/185-b-shrinking-band.md`](../notes/185-b-shrinking-band.md)
  section 1 (units, `t`, `D(t)`), section 2 (the `R >= const p^-2`, `|V|`,
  `|b| = O(p^2)` bounds), section 3 (the angular drift and `h_*`), section 6
  (physical maximum and `h_*`), and section 7 (the angular argument). These are
  the joins H71 consumes.
- Status only: [`LEAF_B.md`](../../LEAF_B.md) H7 subtree,
  [`H-README.md`](H-README.md) (H71 has no leaf; H7 not closed),
  [`H-CLOSURE.md`](H-CLOSURE.md) line 146, [`m1-micro-inventory.md`](m1-micro-inventory.md)
  (H71, note 186 only, non-strict).
- Format only: `m1-extract-h16-action-coordinate-identity.md`.
- Not opened here: notes 74, 95, 100, 122, 125, 126, 129, 130, 181, 183, 184. They
  are quoted through note 186 or note 185 and are dropped as sources below.
- Chemlean's `docs/specs/every-case.md` and `docs/specs/cases.md` were inspected only
  to decide which steps the current prover can show (`abs`, order, powers, cases).
  `exp` of an unknown is not in the language.

## The exact remaining claim

Write `x = S^(-1/2)`, `h_* = exp(-a/p^3)`, and `t` for the corrected coordinate of
note 185 section 1. H7's data are: `G = 1`, floor one, fixed positive rational
masses, the first two unequal with sum one, pair 12 closest, the constant
`p = rho sqrt(K)/|L|`, and `N = Y/S`, `z = sqrt(S) V`, `w = N.z`, `T = |N x z|^2`.
Fix `B > 0` and `mu > 0`. The input is exact rational of height at most `S^B`, with

    E <= -1/4,   all starting distances >= 1,
    mu <= T,   mu <= |w|,   |z| <= 1/mu,   |E+1/2| <= eta p^2.        (1)

Under NOHIT, with `eta` bounded (sufficiently small) and `S` large, and under

    1 - (k.N)^2 >= mu,   1 - (k.m)^2 >= mu                          (2)

for the initial unit spins `k, m`, H71's exact claim is the following.

1. **(A) Exclude** `-h_* <= t_launch <= 5 h_*` (inequality (3) of note 186).
   The text says: "We first exclude (3) under (2). For this exclusion one only
   needs bounded `eta`." So (2) is carried but not consumed here.
2. **(B) Reach** `S^n`, for **each fixed** `n > 1`, before accumulating `4 pi` of
   `chi`. Two branches: (i) if the angle never gets that far the radius is
   unbounded, since otherwise its rate is bounded below; (ii) if the angle is
   reached, a point with `psi = pi` has `W` at most a constant times `h_*`, and the
   coordinate comparison gives the required radius. The angle may be measured
   from `A` away from (2).
3. **(C) Stop** at the first such radius using physical `R`; `R` need not be
   increasing before the stop.
4. **(D) Orbit bounds** on this part of the orbit:
   `R >= const S`, `R |V|^2 = O(1)`, `int R^-2 dtime = O(x)`.
5. **(E) Compactness:** all inner elements stay in a compact nonradial elliptic
   domain.
6. **(F) Provenance:** the first-leg theorems of notes 129 and 181 (`T <= 3K/32`,
   positive radial velocity) are not invoked; only their formal coefficient
   calculations are needed.

The intermediate assertions in section 2 are: the drift gives `|t| <= 6 h_*` up to
`chi` length `4 pi`, including incomplete arcs; `B_physical = O(p^6)` on the same
interval; `|A|` tends to one; `|b| = O(x^2)` by the floor.

## 1. Case coverage of H71's claim

Every case is assigned an eligible row or a D entry. No case is unaccounted for.

| case | exact case | disposition |
|---|---|---|
| C01 | the four inequalities of (1) | E14, E15 for `T, w`; `|z| <= 1/mu`, `|E+1/2| <= eta p^2` enter only dropped estimates (D-H71-13, D-H71-20) |
| C02 | the two spin inequalities of (2) | carried but not consumed by H71; D-H71-15 |
| C03 | `E <= -1/4`, floor, masses, pair 12 closest, height `<= S^B` | hypotheses, not obligations; D-H71-20 |
| C04 | `x = S^(-1/2)` | E01, E13 |
| C05 | `h_* = exp(-a/p^3) > 0` | E02; the exponential identity itself D-H71-01/D-H71-13 |
| C06 | interval (3), both endpoints | E02, E03 |
| C07 | drift over `chi` length `4 pi`, complete and incomplete arcs | E04 for the arithmetic (arc-length independent); the rate D-H71-01 |
| C08 | `B_physical = O(p^6)`, `|A| -> 1`, `|b| = O(x^2)` | scalar face E10, E11; sizes D-H71-02, D-H71-03 |
| C09 | reach `S^n`, angle-reached branch (`psi = pi`, `W`, coordinate comparison) | E08, E09, E12, E13; point and comparison D-H71-06, D-H71-07 |
| C10 | reach `S^n`, angle-never-reached branch (radius unbounded) | D-H71-05 |
| C11 | "for each fixed `n > 1`", "`S` large", "`eta` small" | E12, E13 at concrete `n`; general thresholds D-H71-13 |
| C12 | first-crossing stop; no monotonicity | D-H71-08 |
| C13 | `R >= const S` | E05; the note 185 input D-H71-09 |
| C14 | `R |V|^2 = O(1)` | E06, E07; the `B_physical` rate D-H71-10 |
| C15 | `int R^-2 dtime = O(x)` | D-H71-11 |
| C16 | compact nonradial elliptic domain | E14 gives only `T > 0`; the domain D-H71-12 |
| C17 | physical vs corrected coordinates; angle from `A` away from (2) | D-H71-07, D-H71-16 |
| C18 | notes 129/181 not invoked | D-H71-17 |
| C19 | any route through A06, A15, wave-integral composition | D-H71-18 |
| C20 | numerical or float evidence | none is used; D-H71-19 |

## 2. Eligible obligations

Every row is a self-contained implication over the reals. Hypotheses are exact
scalar antecedents; no row assumes (A) to (F), a note 185 estimate, or its own
conclusion. `h` abbreviates `h_*`; `V2` abbreviates `|V|^2`. In the route column,
`rule` means the row composes order, division, substitution, power or absolute-value
rules that existing chemlean theorems already use; no new program was written for
this extraction.

| id | exact hypotheses | exact conclusion | one proof step | supplies | route |
|---|---|---|---|---|---|
| H71-E01 | `S > 0`, `x > 0`, `x^2 = 1/S` | `x^2 * S = 1` and `S = x^(-2)` | multiply `x^2 = 1/S` by `S > 0`; then `x^(-2) = 1/x^2 = S` | (B), the `x`/`S` scale; feeds E13 | rule · positive substitution and quotient |
| H71-E02 | `h > 0` | `-5*h < -h < 0 < 5*h < 6*h` | multiply `h > 0` by `5` and `6`; add signs; order transitivity | (A), ordered endpoints of (3); feeds E03, E04 | rule · order multiplication |
| H71-E03 | `h > 0`, `-h <= t_launch`, `t_launch <= 5*h` | `-5*h <= t_launch <= 5*h` | `t_launch >= -h > -5*h` from E02, and the upper bound is given; combine | (A), the launch-side size in (3) | rule · order transitivity |
| H71-E04 | `-5*h <= t_launch <= 5*h`, `-h <= t - t_launch <= h` | `-6*h <= t <= 6*h` (equivalently `abs(t) <= 6*h`) | add the two inclusions componentwise: `-5h + (-h) = -6h`, `5h + h = 6h`; the real interval is the absolute-value bound | (A), `abs(t) <= 6h` on `chi` length `4 pi`; independent of arc length, so complete and incomplete arcs | rule · order addition |
| H71-E05 | `R >= c/p^2`, `c > 0`, `p > 0`, `p^2 * S <= K`, `K > 0`, `S > 0` | `R >= (c/K) * S` | `p^2 S <= K` gives `1/p^2 >= S/K`; multiply by `c > 0` and chain with `R >= c/p^2` | (D), `R >= const S` | rule · positive division and order |
| H71-E06 | `R > 0`, `V2 = abs(V)^2`, `B = V2/2 - K/R` | `R*V2 - 2*K = 2*R*B` | multiply `B = V2/2 - K/R` by `2R`: `2RB = R*V2 - 2K` | (D), `R|V|^2` from the outer energy | rule · ring and substitution |
| H71-E07 | `R > 0`, `R*V2 - 2*K = 2*R*B`, `abs(B) <= beta`, `R <= rho`, `beta >= 0`, `rho >= 0`, `K >= 0` | `abs(R*V2 - 2*K) <= 2*rho*beta` | substitute E06: `abs(R*V2 - 2K) = 2R*abs(B)`; `R <= rho` and `abs(B) <= beta` give at most `2 rho beta` | (D), `R|V|^2` bounded once `|B|` and `R` are | rule · order and product of bounds |
| H71-E08 | `W = 1 + e*c`, `c = -1` | `W = 1 - e` | substitute `c = -1`; `e*(-1) = -e` | (B), `W` at `psi = pi` | rule · substitution (the value `cos pi = -1` is A15 and is D-H71-06) |
| H71-E09 | `W = 1 - e`, `0 <= W`, `W <= C*h`, `C > 0`, `h >= 0`, `e >= 0` | `1 - C*h <= e <= 1` | `e = 1 - W`; `W >= 0` gives `e <= 1`; `W <= C h` gives `e >= 1 - C h` | (B), `W` small at `psi = pi` gives `e` near one | rule · substitution and order |
| H71-E10 | `0 < p <= 1` | `p^6 <= p^2` | `p^6 = p^2 * p^4` and `0 < p^4 <= 1` | (C08), scalar form of `B_physical = O(p^6)` against the `p^2` scale | rule · power and order |
| H71-E11 | `0 < p`, `p <= c*x`, `x > 0`, `c > 0` | `p^6 <= c^6 * x^6` | raise the positive inequality `p <= c x` to the sixth power | (C08), `p^6` measured in `x` units with `x = S^(-1/2)` | rule · power monotonicity |
| H71-E12 | `S > 1`, `n = 3` (and the trivial `n = 2`) | `S^2 <= S^n` | `S^n = S^2 * S^(n-2)` and `S^(n-2) >= 1` | (B), the target `S^n` dominates `S` for fixed `n > 1` (concrete `n` only) | rule · fixed power and order |
| H71-E13 | `x > 0`, `S > 0`, `x^2 = 1/S`, `n = 2` | `x^(-4) = S^2` | `x^(-4) = (x^2)^(-2) = (1/S)^(-2) = S^2` | (B), the `S^n` threshold in `x` units (concrete `n` only) | rule · quotient and power |
| H71-E14 | `mu > 0`, `mu <= T` | `T > 0` | order chain `0 < mu <= T` | (1)/(E), nonvanishing transverse scaled speed | rule · order |
| H71-E15 | `mu > 0`, `mu <= abs(w)` | `abs(w) > 0` and `w != 0` | `0 < mu <= abs(w)`; a positive absolute value is a nonzero number | (1)/(E), nonvanishing scaled radial speed | rule · order and absolute value |

## 3. Coverage of the claim by the rows

- **(A).** E02 orders the endpoints, E03 turns (3) into `|t_launch| <= 5h_*`, and
  E04 turns the drift plus that bound into `|t| <= 6h_*` over `chi` length `4 pi`.
  The step is independent of `chi` and of whether the arc is complete, so both
  arc cases are covered. The exclusion of (3) itself is D-H71-04.
- **(B).** E12 and E13 check the target scale for fixed `n > 1`: `S^n` dominates
  `S`, and `S^n = x^(-2n)` in the `x` coordinate. E08 and E09 check the algebraic
  face of the reached branch: at `psi = pi`, `W = 1 - e` and `W <= C h_*` give
  `e >= 1 - C h_*`. The point at `psi = pi`, the size `W <= C h_*`, the coordinate
  comparison and the unbounded branch are D-H71-06, D-H71-07 and D-H71-05.
  The general "for each fixed `n > 1`" statement is D-H71-13.
- **(C).** D-H71-08. There is no scalar content in "stop at the first"; the remark
  that `R` need not increase is not an obligation.
- **(D).** E05 gives `R >= const S` from `R >= c/p^2` and `p^2 S <= K`. E06 gives
  the exact identity `R|V|^2 = 2RB + 2K`, and E07 bounds it once `|B| <= beta` and
  `R <= rho`. The `B_physical` rate and the exponential-beats-polynomial argument
  are D-H71-10. The integral is D-H71-11.
- **(E).** E14 gives `T > 0`, and E15 gives `w != 0`: this is all of the
  "nonradial" hypothesis that is scalar. The compact confining domain is D-H71-12.
- **(F).** D-H71-17. Non-invocation of a cited theorem is a provenance remark, not
  a proof step.

Nothing in H71's claim is left both uncovered and unrecorded: each clause is either
one of E01 to E15 or a named D entry.

## 4. DROPPED (ineligible, with the exact reason)

- **D-H71-01. The angular drift over `chi` length `4 pi`, hence `|t| <= 6h_*`.**
  Note 185 section 3's rate `O(p^-5 exp(-b0/p^3))` per circuit and its uniformity
  over a finite angular window are a read-only join with external rate and
  exponential comparison. E04 keeps only the arithmetic once the drift `|t -
  t_launch| <= h_*` is granted. Ineligible: unproved read-only join and external
  analysis.
- **D-H71-02. `B_physical = O(p^6)` and the uniform bound on `xi_ph` on the
  interval; `|A| -> 1`.** Read from note 185 sections 2 and 3. The `O(p^6)` size is
  a read join and the limit is external analysis. E10 and E11 keep only scalar
  power comparisons. Ineligible: read-only join and external analysis.
- **D-H71-03. `|b| = O(x^2)` by the floor.** A read join from note 185 section 2
  (binary floor test). E01 supplies only `x^2 = 1/S`. Ineligible: unproved
  read-only join.
- **D-H71-04. The exclusion of (3) itself.** The contradiction uses note 185
  section 3 (drift), section 7 (the point at `psi = pi`, the `D(t)` equation, the
  coordinate comparison) and, in the assembled H7 route, the height descent of
  H73. None is proved here. No row states the exclusion. Ineligible: cited source,
  unproved read-only joins, external analysis.
- **D-H71-05. "If the angle never gets that far the radius is unbounded, since
  otherwise its rate is bounded below."** An ODE/continuity comparison and a rate
  bound, not a finite implication. Ineligible: external analysis.
- **D-H71-06. The point at `psi = pi`, `W <= const * h_*` from the `D(t)` equation,
  and `cos pi = -1`.** Read from note 185 section 7; the last is symbolic
  trigonometry. E08 takes `c = -1` as an explicit scalar antecedent and derives
  only `W = 1 - e`; nothing derives `c = -1`. Ineligible: A15, read-only join.
- **D-H71-07. "This gives the required radius by the coordinate comparison."**
  The physical-to-corrected radius comparison of note 185 section 2, a read join.
  Ineligible: unproved read-only join.
- **D-H71-08. The first-crossing stop, and the absence of an increase
  requirement.** Selection of a first time needs continuity and a well-order on a
  real interval; it is a definitional/dynamical remark, not a scalar step.
  Ineligible: external analysis.
- **D-H71-09. `R >= const p^-2` from note 185, and `p` with `S`.** Note 185
  section 2 gives `R >= const p^-2`; `p = rho sqrt(K)/|L|` with `H^2 = S T` gives
  `p` comparable to `S^(-1/2)`. Both are read joins. E05 takes `R >= c/p^2` and
  `p^2 S <= K` as scalar antecedents. Ineligible: unproved read-only joins.
- **D-H71-10. `R |V|^2 = O(1)` from `B_physical = O(p^2 h_* + R^-3)` and
  `R <= S^n`.** Uses a read rate bound and the fact that `exp(-a/p^3)` beats every
  fixed power of `S`, with `S` large and `n` fixed. That is an ineffective
  asymptotic argument. E06 and E07 keep the identity and a conditional bound.
  Ineligible: external analysis and ineffective constants.
- **D-H71-11. `int R^-2 dtime = O(x)`.** Uses the `chi` budget, `H` comparable to
  `1/p`, and a bounded ratio of angle rates. The integral and the change of
  variables are A06 (FTC2) and wave-integral composition. Ineligible: A06,
  wave-integral composition, read joins.
- **D-H71-12. The compact nonradial elliptic domain for all inner elements.**
  Compactness of the confined set and dynamical confinement are external
  analysis. E14 and E15 give only the scalar nonvanishing of `T` and `w`.
  Ineligible: external analysis.
- **D-H71-13. The ineffective thresholds `eta` sufficiently small, `S` large
  enough, and "for each fixed `n > 1`" uniformly.** Asymptotic and ineffective
  constants; no numerical evidence is admissible. E12 and E13 give only concrete
  fixed `n`. Ineligible: external analysis, and the general symbolic-`n` schema is
  outside chemlean's fragment.
- **D-H71-14. The scale identity `H^2 = S T`, hence `p` comparable to
  `S^(-1/2)`.** A cited algebraic join of note 185 section 1. Its two scalar
  halves, `p^2 S <= K` and `p <= c x`, are taken as hypotheses in E05 and E11.
  Ineligible: unproved read-only join.
- **D-H71-15. The use of (2), the two spin inequalities.** Section 2 states that
  the exclusion of (3) needs only bounded `eta`; the tilt and projection bounds
  from (2) are consumed by H73, not H71. Any scalar consequence is trivial order
  and feeds nothing here. Ineligible: unproved read-only join (H73's route).
- **D-H71-16. "The angle here can be measured from `A` even away from (2)."**
  A geometric/dynamical definition of the outer-plane angle. Ineligible: external
  analysis.
- **D-H71-17. "We do not invoke the first-leg theorems of notes 129 and 181."**
  A provenance remark about cited sources, not a proof step. The formal
  coefficient calculations it points to are themselves cited. Ineligible: cited
  mathematical sources.
- **D-H71-18. Any route through A06, A15 or wave-integral composition.** No
  eligible row uses a definite integral, a symbolic angle, a trigonometric
  evaluation, or a phase average. Such a route is excluded by the round rule.
  Ineligible by rule.
- **D-H71-19. Numerical or float evidence.** Note 186 states no run, and no row
  rests on one. A float run is a guess, not a proof. Ineligible: numerical
  evidence.
- **D-H71-20. The polynomial height bound of the input and `E <= -1/4`.**
  Hypotheses of H7, not derived here. Their use is height descent in H73 and the
  high-angular-momentum regime of note 185, both dropped. No H71 scalar row
  consumes them. Ineligible as obligations: they are hypotheses, and their
  consumers are external analysis or cited sources.

## 5. What this does and does not do

- It isolates 15 eligible elementary obligations: two interval/order steps for
  (3) (E02, E03), the drift arithmetic (E04), the `R >= const S` scaling (E05),
  the outer-energy identity and bound (E06, E07), the `W`/`e` algebra at
  `psi = pi` (E08, E09), power and scale comparisons (E10 to E13), and the
  nonvanishing scalar consequences of (1) (E14, E15).
- It does **not** prove H71. The exclusion of (3), the reach of `S^n`, the
  first-crossing stop, the two orbit bounds `R|V|^2 = O(1)` and `int R^-2 = O(x)`,
  and the compact domain are exactly the dropped D entries. The child remains a
  hand proposal resting on note 185 and note 186.
- No existing file was edited and no chemlean program was written. This is not a
  strict closure; `strict_closed` is not asserted, and H71/H7 stay open.
