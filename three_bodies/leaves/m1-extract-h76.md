# m1-extract-h76: mechanical micro-ledger for H76 under H7

Read-only extraction. This file writes no proof program and edits no existing file. It splits
the exact remaining claim of child **H76** (note 186 section 8, "A polynomial bound on the whole
motion") under parent **H7** (note 186 section 1) into elementary obligations with one proof
step each, and it names every excluded piece with the reason it is ineligible. It claims no
strict closure. H76 stays OPEN and H7 stays OPEN.

## Sources read

- [`notes/186-b-rational-returns.md`](../notes/186-b-rational-returns.md), whole file, for the
  H7 statement and restrictions (section 1) and the H76 statement and proof (section 8). The
  sections 2 to 5 arguments it cites are read as the source of the dropped blockers.
- [`notes/185-b-shrinking-band.md`](../notes/185-b-shrinking-band.md), whole file, the directly
  linked dependency ledger for H76's blockers: section 3 (angular drift), section 5 (the width
  and the crossing exclusion), section 6 (H65, `t <= C_1 xi_ph` and the diameter conclusion),
  and section 7 (H66, the sign arguments).
- [`r2-g6c-h65-turn-radius-diameter-bound.md`](r2-g6c-h65-turn-radius-diameter-bound.md) and
  [`r2-g6c-h65-turn-radius-diameter-bound.chem.py`](r2-g6c-h65-turn-radius-diameter-bound.chem.py):
  the sibling leaf that isolates the same `t <= C_1 xi_ph` and radius algebra; read for its
  joins J1 to J6 and its scalar rows.
- [`r2-g6c-h66-thin-interval-sign-arguments.md`](r2-g6c-h66-thin-interval-sign-arguments.md),
  header and section 1: read for the sign lemma H76's positivity step consumes.
- [`m1-micro-inventory.md`](m1-micro-inventory.md), the H7 table line for H76: no dedicated
  leaf; note 186 only. [`H-README.md`](H-README.md) H7 table and "Nodes with no leaf yet".
- Format exemplars [`m1-extract-h65.md`](m1-extract-h65.md) and
  [`m1-extract-h16-action-coordinate-identity.md`](m1-extract-h16-action-coordinate-identity.md):
  read for the row conventions and the dropped-piece style.

**Joined by reading, not checked here.** Every dynamical and physical identification: `S` as
the launch radius, `T = |N x z|^2`, `H^2 = S T`, `p = rho sqrt(K)/H`, the safe future and the
physical angle `int H/R^2 dt`, `t` as the centered action coordinate, the H64 crossing
exclusion, the continuity of `t`, the H61/H65 bound `t <= C_1 xi_ph`, the H66 sign lemma, the
bounded binary diameter, and every asymptotic threshold and limit in section 8. No program
checks these. The eligible rows use only their scalar consequences as explicit antecedents.

## The exact remaining claim of H76

Units and restrictions of note 186 section 1: `G = 1`, floor one, fixed positive rational
masses, first two unequal with sum one, pair 12 closest, the constant `p`, launch radius `S` of
the third body, fixed `B, mu > 0`, exact rational input of height at most `S^B`, `E <= -1/4`,
all starting distances at least one, and

    mu <= T,     mu <= |w|,     |z| <= 1/mu,     |E+1/2| <= eta p^2.             (1)

Under **NOHIT**, on a safe future whose physical angle integral reaches `p^-4`, the claim is:

> there is a fixed exponent `N`, depending only on the fixed constants, such that the
> configuration diameter satisfies `diameter <= S^N` at every time of the future.

There is no extra condition (2). The exponent and the thresholds are ineffective.

Section 8 proves this by first assuming (2), obtaining an integer `m > 0` with
`|t_launch| >= S^-m`; then removing (2) by a limiting argument; then excluding the negative
sign; then taking `d = min(d_0, t_launch/5)` and using the H64 barrier and the H65 bound. Every
one of those inputs is dropped below. The eligible rows are the finite algebra that turns their
scalar consequences into `diameter <= S^N`.

## Conventions

"One step" is one substitution, one order comparison, one addition of inequalities, one
division by a positive quantity, one product of nonnegative factors, or one expansion. `Q` is
the positive symbol standing for `S^m`; the rows never expand the exponential and never use a
symbolic integer exponent. `P` is `p^2`, `x` is `xi_ph = 1/(P R)`, `h_*` is the positive cutoff
symbol, `C_1, c_low, c_high, C_2, b, d_0` are fixed positive constants. All variables are real;
every denominator is positive where divided by. A row may cite an earlier row. This extraction
writes no program, so no row was run; each row is a composition of the same order, division and
substitution rules the cited sibling programs use. No row states as a hypothesis the conclusion
it is meant to show.

## Eligible obligations

### Group P: the size relation `p^2 ~ S^-1` from (1)

| id | exact hypotheses | exact conclusion | one proof step |
|---|---|---|---|
| H76-P01 | `S > 0`, `T > 0`, `rho > 0`, `K > 0`, `H2 = S*T`, `P*H2 = rho^2*K` | `P*S*T = rho^2*K` | substitute `H2 = S*T` in `P*H2 = rho^2*K` |
| H76-P02 | `P*S*T = rho^2*K`, `T > 0`, `mu > 0`, `T*mu^2 <= 1` | `P*S >= rho^2*K*mu^2` | `T*mu^2 <= 1` gives `mu^2 <= 1/T`; and `P*S = rho^2*K/T` |
| H76-P03 | `P*S*T = rho^2*K`, `T > 0`, `mu > 0`, `T >= mu` | `P*S*mu <= rho^2*K` | `T >= mu > 0` gives `1/T <= 1/mu`; and `P*S = rho^2*K/T` |
| H76-P04 | `rho > 0`, `K > 0`, `mu > 0`, `c_low = rho^2*K*mu^2` | `c_low > 0` | product of positives; substitute the name `c_low` |
| H76-P05 | `P*S >= rho^2*K*mu^2`, `c_low = rho^2*K*mu^2` | `P*S >= c_low` | substitute the name `c_low` |
| H76-P06 | `P*S*mu <= rho^2*K`, `mu > 0`, `c_high = rho^2*K/mu` | `P*S <= c_high` | divide the inequality by `mu > 0`, substitute `c_high` |

### Group M: the launch margin and the choice of `d`

`t_launch*Q >= 1` is the scalar form of `t_launch >= S^-m` with `Q = S^m` (dropped source
D-01). The two cases `d = d_0` and `d = t_launch/5` are the two arguments of the minimum.

| id | exact hypotheses | exact conclusion | one proof step |
|---|---|---|---|
| H76-M01 | `t_launch*Q >= 1`, `Q > 0` | `(t_launch/5)*Q >= 1/5` | divide the inequality by 5 |
| H76-M02 | `d = min(d_0, t_launch/5)` | `d <= d_0` and `d <= t_launch/5` | the minimum is at most each argument |
| H76-M03 | `d = d_0`, `d_0*Q >= 1/5` | `d*Q >= 1/5` | substitute `d = d_0` |
| H76-M04 | `d = t_launch/5`, `(t_launch/5)*Q >= 1/5` | `d*Q >= 1/5` | substitute `d = t_launch/5` |
| H76-M05 | `d*Q >= 1/5`, `Q > 0`, `5*h_* * Q <= 1` | `d >= h_*` | `d >= 1/(5Q)` and `h_* <= 1/(5Q)` |
| H76-M06 | `d*Q >= 1/5`, `Q > 0` | `d > 0` | positive quotient `1/(5Q)` |

### Group R: the radius bound

`t > 2d` is the scalar consequence of the dropped H64 exclusion and continuity (D-05, D-06);
`t <= C_1*x` with `x*P*R = 1` is the scalar consequence of the dropped H61/H65 bound (D-07).

| id | exact hypotheses | exact conclusion | one proof step |
|---|---|---|---|
| H76-R01 | `t > 2*d`, `t <= C_1*x` | `C_1*x > 2*d` | chain the two comparisons |
| H76-R02 | `C_1*x > 2*d`, `d*Q >= 1/5`, `Q > 0`, `C_1 > 0` | `5*Q*C_1*x > 2` | `C_1*x > 2d >= 2/(5Q)`; multiply by `5Q > 0` |
| H76-R03 | `x*P*R = 1`, `P > 0`, `R > 0`, `5*Q*C_1*x > 2` | `2*P*R < 5*Q*C_1` | multiply by `P*R > 0` and use `x*P*R = 1` |
| H76-R04 | `P*S >= c_low`, `c_low > 0`, `2*P*R < 5*Q*C_1`, `S > 0`, `R > 0` | `2*c_low*R < 5*Q*C_1*S` | `P >= c_low/S`; multiply by `2R > 0`; chain and multiply by `S` |
| H76-R05 | `2*c_low*R < 5*Q*C_1*S`, `c_low > 0`, `C_2 = 5*C_1/(2*c_low)`, `S > 0` | `R < C_2*Q*S` | divide by `2*c_low > 0` and substitute `C_2` |

### Group DI: the diameter and the exponent

`b` is the fixed nonnegative bound on the binary diameter; `diameter <= R + b` is the dropped
geometric comparison (D-10).

| id | exact hypotheses | exact conclusion | one proof step |
|---|---|---|---|
| H76-DI01 | `diameter <= R + b`, `R < C_2*Q*S`, `b <= Q*S`, `Q > 0`, `S > 0` | `diameter < (C_2 + 1)*Q*S` | add `R + b < C_2*Q*S + Q*S` and factor |
| H76-DI02 | `diameter < (C_2 + 1)*Q*S`, `C_2 + 1 <= S`, `S > 0` | `diameter < Q*S^2` | replace `C_2 + 1` by the larger `S`, then `S*Q*S = Q*S^2` |
| H76-DI03 | `diameter < Q*S^2`, `Q = S^3`, `S > 0` | `diameter < S^5` | concrete exponent instance: `S^3*S^2 = S^5` |
| H76-DI04 | `diameter < S^N` | `diameter <= S^N` | strict order implies weak order |

H76-M03 and H76-M04 are the two cases of `d = min(d_0, t_launch/5)`; together with H76-M02 they
cover both arguments. H76-DI03 is the one concrete instance of `Q = S^m` the prover fragment
supports; the general identity is D-12.

## Coverage of every case of H76's claim

| clause or case of the claim | where it enters | status |
|---|---|---|
| `rho, K, C_1, c_low, c_high, C_2, d_0, b, h_* > 0` | P, R and DI rows as named constants | positivity eligible; their physical origin dropped, D-07, D-10, D-11 |
| (1), `mu <= T`, `|z| <= 1/mu` | H76-P02, H76-P03 as `T*mu^2 <= 1`, `T >= mu` | the scalar consequences are eligible; the vector facts are dropped, D-09 |
| `H^2 = S*T`, `p = rho sqrt(K)/H` | H76-P01 as `H2 = S*T`, `P*H2 = rho^2*K` | algebra eligible; the physical identification is dropped, D-09 |
| `p^2 ~ S^-1` | H76-P01 to H76-P06 | eligible: `c_low <= P*S <= c_high` |
| under (2), `|t_launch| >= S^-m` for some integer `m > 0` | H76-M01 uses `t_launch*Q >= 1` | **dropped**, D-01 (the sections 2 to 4 contradiction) |
| removal of (2), same bound with a smaller `mu` | no row | **dropped**, D-02 (the `eta -> 0` limiting argument) |
| `t_launch > 0` (negative sign excluded by angle `p^-4`) | H76-M01 uses `t_launch*Q >= 1 > 0` | **dropped**, D-03 (H66 sign lemma) |
| `d = min(d_0, t_launch/5)`, case `d = d_0` | H76-M02, H76-M03 | eligible |
| `d = min(d_0, t_launch/5)`, case `d = t_launch/5` | H76-M02, H76-M04 | eligible |
| `d >= k*S^-m` | H76-M03, H76-M04, H76-M05 with `k = 1/5` | eligible once `d_0*Q >= 1/5` is granted, D-11 |
| `h_* <= d <= d_0` (the H64 band) | H76-M02, H76-M05 | eligible from the scalar bounds; the band's role is dropped, D-05 |
| `d` exceeds the exponential cutoff | H76-M05 uses `5*h_* * Q <= 1` | **dropped**, D-08 (polynomial beats exponential) |
| `t > 2d` for the whole future | H76-R01 uses it as a hypothesis | **dropped**, D-05 (H64 exclusion) and D-06 (continuity/IVT) |
| `t <= C_1*x`, `x = 1/(P*R)` | H76-R01, H76-R03 use them as hypotheses | **dropped**, D-07 (H61/H65 global bound) |
| `R < C_2*Q*S` | H76-R01 to H76-R05 | eligible; the rewrite to `C_2*S^(m+1)` is the dropped naming `Q = S^m`, D-12 |
| `diameter <= R + b` | H76-DI01 uses it as a hypothesis | **dropped**, D-10 (geometric comparison, bounded binary) |
| `diameter < Q*S^2` | H76-DI01, H76-DI02 | eligible |
| fixed exponent `N`, `S^N = S^m*S^2` | H76-DI03 (concrete `m = 3`) | one concrete instance eligible; general schema **dropped**, D-12 |
| `diameter <= S^N` at every time | pointwise rows H76-R01 to H76-DI04 | eligible at each time; the quantifier over times is structural, D-12 |
| the future is safe and reaches angle `p^-4` | no row | **dropped**, D-04 (assumed dynamical input and angle integral) |
| NOHIT, exact input of height `S^B`, `E <= -1/4`, distances at least one | no row | **dropped**, D-13 (assumed input) |
| "covers every excursion, height bound used once" | no row | **dropped**, D-12 (structural uniformity remark) |
| "no condition (2)", "thresholds ineffective", "inward or outward launch" | no row | scope remarks, not obligations, D-16 |

Every clause of the claim is either an eligible row or a named dropped piece. The rows do not
prove the claim: they prove the conditional scalar implication "power margin plus band plus the
two pointwise `t` bounds give `diameter <= S^N`". The unconditional statement needs D-01 to
D-13.

## DROPPED (ineligible, with reason)

- **D-01. The power margin under (2).** There is an integer `m > 0` with `|t_launch| >= S^-m`
  for all sufficiently large launches in the family; otherwise repeat sections 2 to 4, where
  the two series of note 74 and note 122 are compared, the truncation estimate (4) is used,
  and the H72/H73 contradiction is reached. Reason: it consumes the unproved read-only joins
  of sections 2 to 4 (the series comparison, the drift of note 185 section 3, the alignment of
  note 100) and the cited notes 74, 122, 125, 126, 129, 130 and 181. **Ineligible: unproved
  read-only joins, cited mathematical sources, external asymptotic analysis.** H76-M01 takes
  `t_launch*Q >= 1` as an explicit hypothesis.
- **D-02. Removing (2).** If no positive `eta` and `m` suffice, take `eta -> 0` on the
  constructed sequence; the angular drift keeps `|t|` below every fixed inverse power, and the
  section 5 alignment supplies (2) with a smaller fixed constant, contradicting D-01. Reason:
  a limiting argument plus the note 100 alignment and note 185 section 3 drift. **Ineligible:
  external analysis and unproved read-only joins.** It is the only route from the conditional
  statement to the unconditional one; no row takes it.
- **D-03. Positivity of `t_launch`.** The negative sign with the power margin precludes angle
  `p^-4` by section 5, so the positive sign remains. Reason: it is the H66 sign lemma
  (note 185 section 7) built on the H62 angular equations, recurrence and the physical angle
  integral. **Ineligible: unproved read-only joins and external analysis.** H76-M01 uses
  `t_launch*Q >= 1`, which already carries the positive sign.
- **D-04. The safe future and the angle `p^-4`.** The existence of a safe future, the physical
  angle integral `int H/R^2 dt` and the condition that it reaches `p^-4`. Reason: assumed
  dynamical input, and the angle integral is a definite integral with a rate comparison.
  **Ineligible: assumed input, A06 (definite integral and FTC2), wave-integral composition.**
- **D-05. The H64 crossing exclusion.** For `p < p_0`, `|E+1/2| <= eta p^2` and
  `h_* <= d <= d_0`, no safe segment goes from `t = 5d` to `t = 2d`, or the reverse. Reason:
  read from note 185 sections 1 and 5 as a hand proposal resting on H41 to H44 and Herman's
  theorem. **Ineligible: unproved read-only join and external analysis.** H76-R01 takes
  `t > 2d` as an explicit hypothesis.
- **D-06. Continuity of `t` and the intermediate value step.** Starting from
  `t_launch >= 5d`, a later point with `t <= 2d` would give a safe segment from `5d` to `2d`,
  contradicting D-05; hence `t > 2d` throughout. Reason: continuity of a smooth function in
  the chart and the intermediate value theorem are external one-variable analysis. **Ineligible:
  external analysis and unproved read-only join.** No row derives `t > 2d` or splits a sign
  case.
- **D-07. The global `t` bound and its coordinate form.** H61 (2), the consequence
  `t <= C_1 xi_ph` at every point of a safe prefix, and `xi_ph = 1/(p^2 R_physical)`, together
  with the H65 diameter conclusion `diameter <= C M` at a radial maximum. Reason: read from
  note 185 sections 2 and 6 as hand proposals; H65's own joins J1 to J6 are conditional.
  **Ineligible: unproved read-only joins.** H76-R01 uses `t <= C_1*x` and H76-R03 uses
  `x*P*R = 1` as hypotheses.
- **D-08. The exponential cutoff comparison.** A fixed positive multiple of `S^-m` exceeds
  `h_* = exp(-a/p^3)` for large `S`, using `p ~ S^-1/2`; and `d_0 >= h_*`. Reason: polynomial
  beats exponential is exponential and limit analysis, and the constants are ineffective by
  the note's own remark. **Ineligible: exponential analysis, external limits, ineffective
  constants.** H76-M05 uses `5*h_* * Q <= 1` as an explicit hypothesis.
- **D-09. The physical and vector identifications.** `H^2 = S T`, `p = rho sqrt(K)/H`,
  `|N| = 1`, `T = |N x z|^2`, `T <= |z|^2`, hence `T*mu^2 <= 1` from `|z| <= 1/mu`, and
  `T >= mu` from (1). Reason: the cross-product norm bound and the physical definitions are
  joins read from notes 95 and 185, not vector algebra in the prover. **Ineligible: unproved
  read-only joins.** H76-P01 takes `H2 = S*T` and `P*H2 = rho^2*K`; H76-P02 and H76-P03 take
  the two scalar bounds on `T` as explicit hypotheses.
- **D-10. The geometrical diameter comparison.** `diameter <= R + b`, where `R` is the third
  body's distance from the pair centre and `b` is the bounded binary diameter of note 185
  section 2. Reason: a geometric identification plus the read join that the binary diameter is
  bounded. **Ineligible: geometric identification and unproved read-only join.** H76-DI01 takes
  `diameter <= R + b` and `b <= Q*S` as explicit hypotheses.
- **D-11. The asymptotic thresholds and the constants.** `d_0*Q >= 1/5`, `b <= Q*S`,
  `C_2 + 1 <= S`, `S >= 1`, the choice of `m` and of the sequence of large `S`, and the
  ineffectiveness of all thresholds. Reason: existence for large `S` is a limit statement
  about fixed constants. **Ineligible: external asymptotic analysis and ineffective
  constants.** Each threshold appears only as an explicit hypothesis of a row.
- **D-12. The exponent schema and uniformity.** `Q = S^m`, `N = m + 2`,
  `S^m*S^2 = S^(m+2)` for symbolic integer `m`, `N` fixed independently of the orbit, the
  quantifier over all times, and "the estimate covers every excursion using the height bound
  only once". Reason: chemlean has no symbolic integer exponent variables; only the concrete
  instance H76-DI03 is expressible. The rest is structural uniformity, not a scalar step.
  **Ineligible: outside the prover's fragment and structural.** The pointwise rows hold at each
  time; they are not summed over times or excursions.
- **D-13. The input assumptions of section 1.** NOHIT, the exact rational input of height at
  most `S^B`, `E <= -1/4`, all starting distances at least one, the floor, the closest-pair
  choice, and the "safe" prefix convention. Reason: assumed input and setup. **Ineligible:
  assumed input and external analysis.** No row uses them.
- **D-14. A06, A15, wave-integral composition and the cited machinery.** A06 (definite
  integrals and FTC2), A15 (symbolic trigonometry), wave-integral composition, the averaging
  and invariant-circle arguments, the note 100 alignment, the series of notes 74 and 122, and
  the descent arguments of notes 125, 126, 129, 130 and 181. **Ineligible: A06, A15,
  wave-integral composition, cited mathematical sources, external analysis.** They enter only
  through D-01 to D-08.
- **D-15. Numerical or float evidence.** Neither note 186 nor this ledger uses a float run.
  Reason: a float run is a guess, not a proof. **Ineligible: numerical evidence.** Nothing here
  rests on one.
- **D-16. Scope remarks.** "There is no extra condition (2)", "the exponent and the thresholds
  are ineffective", "the launch can be inward or outward", "this statement uses the shrinking
  barrier", and the closing remark that the estimate is not a recognition test. Reason: they
  describe the scope, not a proof obligation. **Ineligible: not obligations of H76.**

## What this does and does not do

This file isolates 21 eligible elementary obligations. They are polynomial and rational order
arithmetic: the two-sided `p^2 ~ S^-1` relation from (1), the minimum and the band, the chain
from the pointwise `t` bounds to the radius, and the final diameter and exponent instance. They
do not prove H76. The power margin, the removal of (2), the positivity of `t_launch`, the
existence of the safe future and the angle `p^-4`, the H64 exclusion, continuity, the H61/H65
bound, the exponential cutoff, the physical identifications, the bounded binary diameter, the
asymptotic thresholds and the general exponent schema remain in DROPPED, unweakened and
unproved. No existing file was edited and no chemlean program was written for this extraction.
This is not a strict closure.
