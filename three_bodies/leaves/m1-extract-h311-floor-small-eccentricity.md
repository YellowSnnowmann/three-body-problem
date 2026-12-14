# m1-extract-h311-floor-small-eccentricity: mechanical micro-ledger

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`h311-floor-small-eccentricity` under parent `H1` in [`LEAF_B.md`](../LEAF_B.md)
(`H1` at line 139, `H31` at line 146). It is read-only: this file is new, no existing leaf,
program or ledger is edited, and no proof program is written. It extracts only elementary
obligations that current chemlean can check as exact scalar algebra, order, substitution or
quotient/remainder. Nothing here closes `h311`, `H31`, `H3`, `H1`, `H` or `B`, and no row is a
self-declared strict closure. The child's own status, **proved conditional on J1-J4**, is not
changed.

## Sources, and read status

- Read in full: [`h311-floor-small-eccentricity.md`](h311-floor-small-eccentricity.md) (228
  lines) and [`h311-floor-small-eccentricity.chem.py`](h311-floor-small-eccentricity.chem.py)
  (109 lines, ten theorems, four named sorries J1-J4).
- Read for vocabulary and the parent statement: `LEAF_B.md` H tree (lines 128-170) and the head
  of the parent extraction [`m1-extract-h.md`](m1-extract-h.md) (the H claim and its notation).
- Named, not read, and resting on nothing below: note 89 (the source of J1, quoted by the child),
  note 95 (the energy identity `E = eps + rho B - Psi`), note 183 and note 184 section 1 (the
  source of J4). These are the child's read joins; they appear in DROPPED, never as proved facts.
- No paper, float run, grid, CSV or decimal is used. Every number below is an exact rational.

## The exact remaining claim of `h311`

Fix masses, `G = 1`, inner parameter and floor both one. Constants `p1 > 0`, `C` depend only on
the masses, not on `d`. Let `d in (0,1]`, `0 < p < p1`, `p^4 <= d/C`, and take a safe prefix (pair
12 closest, all pair distances `>= 1`). At a point of the prefix suppose

    abs(E + 1/2) <= d p^2,      d p^2 <= -rho B <= 6 d p^2,

and that the window of 7 inner units holds (J3). Then

    a = 1 + O(d p^2),     a(1-e) >= 1 - C p^6,     e = abs(b) <= 50 d p^2.

The eligible content is the scalar arithmetic that turns the two inner-energy bounds and the
periapsis inequality `a(1-e) >= 1 - theta` into `e <= 50 d p^2`, plus the exact identity behind
`e = abs(b)` and the exact radius constants. The named joins J1-J4, the Taylor tide, the window
and the closure quantifiers are excluded in DROPPED. The 60-variant of the constants, which the
chem file proves, is kept as an alternative path (E04-E05).

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder, checkable by current chemlean (`given`, `show`, `exact`, integer powers). It
must not need `A06`, `A15`, wave-integral composition, a cited mathematical source, an unproved
read-only join, external analysis, or numerical evidence. A desired conclusion is never assumed
as a hypothesis: a join's scalar conclusion may appear only as an explicit antecedent of a
one-step implication, and the join itself is listed in DROPPED. No conclusion is weakened and no
bound is widened.

Notation. `r = abs(q) > 0`; `eps = dot(u,u)/2 - 1/r`; `s = cross(q,u)`; `b = cross(u,s) - q/r`;
`e = abs(b)`; `a > 0` with `a(1-2x) = 1`; `x = eps + 1/2`; `P = p^2`; `y = 8 d P`;
`C > 0`, `gamma > 0`, `K > 0`, `H >= 0`, `R > 0`, `V2 = V^2`, `rho > 0`. The scalars
`normu2 = dot(u,u)`, `norms2 = dot(s,s)`, `normb2 = dot(b,b)` stand for the squared norms.

## Coverage of the child's claim

| Claim part | Rows | Status |
| --- | --- | --- |
| `e = abs(b)` and `e < 1` (section 1a) | V01, V02 | exact; vector derivation dropped (DR-06) |
| `x` window from `E + 1/2`, `-rho B`, `Psi` | X01-X06 | from the two bounds, `Psi` bound as antecedent (DR-02) |
| `a = 1 + O(d p^2)`: upper and lower | A01-A10 | exact |
| `a(1-e) >= 1 - C p^6` | E01, E06, E08 | arithmetic; J1 itself dropped (DR-01) |
| `e = abs(b) <= 50 d p^2` (and 60-variant) | E02-E05, E07 | exact |
| `r <= a(1+e) <= 2a <= 4` (section 1b) | P01, P02 | order; ellipse fact dropped (DR-07) |
| `R` from binding | R01-R05 | exact chain; asymptotics dropped (DR-08) |
| constants `157`, `2512`, `theta = O(p^6)` | K01-K07, G01 | exact arithmetic |
| window, tide, slow binding, a priori bounds, closure | none | all DROPPED |

## Eligible ledger

Every row is one step: `given(...)` the hypotheses, `show(...)` the conclusion.

| ID | Exact hypotheses | Exact conclusion | The one step |
| --- | --- | --- | --- |
| V01 | `normb2 = normuxs2 - 2 dotuxsq/r + normq2/r^2`, `normq2 = r^2`, `r > 0`, `dotuxsq = norms2`, `normuxs2 = normu2 norms2`, `eps = normu2/2 - 1/r` | `normb2 = 1 + 2 eps norms2` | substitute the four scalar identities, use `r^2/r^2 = 1`, and collect in `eps` |
| V02 | `e >= 0`, `e^2 < 1` | `e < 1` | square is increasing on `[0, inf)`: `e^2 < 1^2` with `e, 1 >= 0` |
| X01 | `E = eps + rho B - Psi`, `x = eps + 1/2` | `x = (E + 1/2) - rho B + Psi` | substitute `eps = E - rho B + Psi`, add `1/2`, rearrange |
| X02 | `abs(E + 1/2) <= d P`, `-rho B <= 6 d P`, `Psi <= C p^6`, `C p^6 <= d P`, `x = (E+1/2) - rho B + Psi` | `x <= 8 d P` | add the three upper bounds: `dP + 6dP + Cp^6 <= 8 dP` |
| X03 | `E + 1/2 >= -d P`, `-rho B >= d P`, `Psi >= -C p^6`, `x = (E+1/2) - rho B + Psi` | `x >= -C p^6` | add the three lower bounds: `-dP + dP - Cp^6` |
| X04 | `x >= -C p^6`, `C p^6 <= 1/4` | `x >= -1/4` | order: `-Cp^6 >= -1/4` |
| X05 | `y = 8 d P`, `8 d P <= 1/4` | `y <= 1/4` | substitute `y` |
| X06 | `d > 0`, `P > 0`, `y = 8 d P` | `y > 0` | product of positives |
| A01 | `a(1 - 2x) = 1` | `a = 1/(1 - 2x)` | solve the linear equation for `a` (nonzero right side) |
| A02 | `a = 1/(1 - 2x)` | `a - 1 = 2x/(1 - 2x)` | substitute and combine over the common denominator |
| A03 | `x <= 1/4` | `1 - 2x >= 1/2` | multiply by `-2` and add `1` |
| A04 | `a = 1/(1 - 2x)`, `1 - 2x >= 1/2` | `a <= 2` | reciprocal of a positive denominator: `1/(1-2x) <= 1/(1/2)` |
| A05 | `x >= -1/4` | `1 - 2x <= 3/2` | multiply by `-2` and add `1` |
| A06 | `a = 1/(1 - 2x)`, `1 - 2x >= 1/2`, `1 - 2x <= 3/2` | `a >= 2/3` | reciprocal is decreasing on positives: `1/(1-2x) >= 1/(3/2)` |
| A07 | `x <= 0`, `a - 1 = 2x/(1 - 2x)`, `1 - 2x > 0`, `y >= 0` | `a - 1 <= 4 y` | numerator `2x <= 0`, so `a - 1 <= 0 <= 4y` (case `x <= 0`) |
| A08 | `0 <= x`, `x <= y`, `a - 1 = 2x/(1 - 2x)`, `1 - 2x >= 1/2` | `a - 1 <= 4 y` | `2x/(1-2x) <= 2x/(1/2) = 4x <= 4y` (case `x >= 0`) |
| A09 | `a - 1 <= 4 y`, `y = 8 d P` | `a - 1 <= 32 d P` | substitute `y` and multiply `4 * 8` |
| A10 | `x >= -C p^6`, `C p^6 <= d P`, `a = 1/(1 - 2x)`, `x <= 1/4` | `a - 1 >= -2 d P` | `1/(1+t) >= 1 - t` for `t = 2Cp^6 >= 0`, then `-2Cp^6 >= -2dP` |
| E01 | `a > 0`, `e >= 0`, `th >= 0`, `a(1 - e) >= 1 - th` | `a e <= a - 1 + th` | expand `a - ae >= 1 - th` and rearrange |
| E02 | `a e <= a - 1 + th`, `a >= 2/3`, `a - 1 <= 32 d P`, `th <= d P` | `a e <= 33 d P` | replace: `a-1+th <= 32dP + dP` |
| E03 | `a e <= 33 d P`, `a >= 2/3` | `e <= 50 d P` | divide by `a`: `e <= 33dP/(2/3) = 49.5 dP <= 50 dP` |
| E04 | `a e <= a - 1 + th`, `a - 1 <= 28 d P`, `th <= 2 d P` | `a e <= 30 d P` | replace: `28dP + 2dP` (60-variant path) |
| E05 | `a e <= 30 d P`, `a >= 2/3` | `e <= 60 d P` | `e <= 30dP/(2/3) = 45 dP <= 60 dP` (60-variant) |
| E06 | `th = 2512 gamma a^4/R^3`, `gamma > 0`, `a > 0`, `R > 0` | `th >= 0` | product and quotient of positives |
| E07 | `e = abs(b)`, `e <= 50 d P` | `abs(b) <= 50 d P` | substitute `e = abs(b)` |
| E08 | `a(1 - e) >= 1 - th`, `th <= C p^6` | `a(1 - e) >= 1 - C p^6` | substitute the upper bound on `th` |
| R01 | `L = s + rho h`, `H = abs(h)`, `rho > 0`, `abs(L) <= abs(s) + rho H` | `H >= (abs(L) - abs(s))/rho` | rearrange and divide by `rho > 0` |
| R02 | `abs(L) = rho sqrt(K)/p`, `H >= (abs(L) - abs(s))/rho`, `p > 0`, `rho > 0` | `H >= sqrt(K)/p - abs(s)/rho` | substitute and cancel `rho` |
| R03 | `B <= 0`, `V2/2 <= K/R`, `R > 0` | `V2 R <= 2 K` | multiply `V2/2 <= K/R` by `2R > 0` |
| R04 | `V2 R^2 >= H^2`, `V2 R <= 2 K`, `R > 0` | `H^2 <= 2 K R` | chain `H^2 <= V2 R^2 = R (V2 R) <= R (2K)` |
| R05 | `H^2 <= 2 K R`, `K > 0`, `R > 0` | `R >= H^2/(2 K)` | divide by `2K > 0` |
| K01 | `c = 51/25` | `15 c + c^3 < 157/4` | exact rational arithmetic in `c = 2.04` |
| K02 | (none) | `16 * 157 = 2512` | integer arithmetic |
| K03 | `0 < a <= 2` | `a^4 <= 16` | power is monotone: `a^4 <= 2^4` |
| K04 | `R >= 1/(3 p^2)`, `p > 0`, `R > 0` | `1/R^3 <= 27 p^6` | reciprocal `1/R <= 3p^2`, then cube |
| K05 | `th = 2512 gamma a^4/R^3`, `a^4 <= 16`, `1/R^3 <= 27 p^6`, `gamma > 0` | `th <= 1085184 gamma p^6` | multiply the bounds; `2512*16*27 = 1085184` |
| K06 | `Cg = 1085184 gamma`, `Cg p^4 <= d`, `P = p^2`, `p > 0` | `Cg p^6 <= d P` | multiply by `p^2 = P` |
| K07 | `th <= Cg p^6`, `Cg p^6 <= d P` | `th <= d P` | transitivity of order |
| G01 | `D = Rp/2`, `0 <= CD2 <= D/2`, `v >= 0`, `Rp/4 > 2.04 + 7v` | `Rp - 2.04 - 7v > D + CD2` | `Rp - 2.04 - 7v > 3Rp/4 = 3D/2 >= D + CD2` |
| P01 | `r <= a(1 + e)`, `e <= 1`, `a > 0` | `r <= 2 a` | `1 + e <= 2`, so `a(1+e) <= 2a` |
| P02 | `r <= 2 a`, `a <= 2` | `r <= 4` | `2a <= 4`, then chain |

## DROPPED

Each piece below is ineligible under the rule. The reason is stated; none is used as a proved
fact, and where its scalar conclusion appears above it does so only as an explicit antecedent.

- **DR-01 (J1).** Note 89 (3): `a(1-e) >= 1 - 2512 gamma a^4/R^3` on a 7-unit window. An
  unproved read-only join from a cited note, not re-derived. Only its scalar consequence enters
  E08 as an antecedent.
- **DR-02 (J2).** `abs(Psi) <= C r^2/R^3`, `abs(grad Psi) <= C r^2/R^4`, from a second-order
  Taylor remainder with cancelling dipole terms. Cited/external analysis, not elementary algebra.
  Only the numeric bound `Psi <= C p^6` enters X02-X03 as an antecedent.
- **DR-03 (J2').** `abs(B') = O(p^9)`, the rate of change of the binding. A derivative estimate,
  same Taylor input as J2. Excluded.
- **DR-04 (J3).** The window of 7 inner units on one side of the point. A read join built from
  J2' and the traverse dynamics of note 184. Excluded.
- **DR-05 (J4).** A priori `r <= C0` and `abs(s) <= C0` on the safe prefix, from note 184 section
  1 (read, not re-derived). An unproved read-only join. Excluded; it is what makes the `R` bound
  and `a <= 2` non-circular, and that non-circularity is not reproved here.
- **DR-06 (vector identities).** `s = cross(q,u)` gives `u . s = 0`; `(cross(u,s)) . q =
  abs(s)^2`; Lagrange `abs(cross(u,s))^2 = abs(u)^2 abs(s)^2 - (u.s)^2`; the expansion of
  `abs(b)^2`. These need 3-vector cross/dot algebra, which current chemlean does not provide as
  scalar arithmetic. Admitted only as the explicit scalar antecedents of V01.
- **DR-07 (ellipse geometry).** `r = a(1 - e cos E)` lies in `[a(1-e), a(1+e)]`. A textbook
  geometric fact, not scalar algebra. Admitted only as the antecedent `r <= a(1+e)` of P01.
- **DR-08 (`R >= 1/(2p^2)(1+O(p))`).** The asymptotic radius bound needs `abs(s)` bounded (J4)
  and a `p`-expansion of `sqrt(K)/p - abs(s)/rho`. Only the exact chain R01-R05 (`H^2 <= 2KR`)
  is kept; the asymptotic is excluded.
- **DR-09 (`B <= 0 => V2/2 <= K/R`).** A dynamical energy/binding fact. Its derivation is
  excluded; only the scalar implication R03, which takes `V2/2 <= K/R` as an explicit antecedent,
  is kept.
- **DR-10 (`theta = O(p^6)`, `lambda <= .001`, `R` of order `p^-2`).** Asymptotic statements
  resting on the note 89 constants and the dropped `R` bound. Only the exact arithmetic K03-K07
  is kept; the asymptotics are excluded.
- **DR-11 (window placement).** The side choice (`[t, t+7]` or `[t-7, t]`), time reversal, and
  "the window lies in the safe prefix". Dynamical argument from J3. Excluded.
- **DR-12 (traverse duration).** `c d p^-7 > 14`, from `abs(B') = O(p^9)`. A dynamical estimate
  from J2'. Excluded.
- **DR-13 (actual vs osculating distance).** `r(t)` equals the Kepler solution up to `157
  lambda` over a turn (note 89 section 4). A cited read join. Excluded.
- **DR-14 (note 89 condition (1), dynamical form).** The full condition with its constants and
  the true dynamics. Cited source. Only its scalar form G01 is kept.
- **DR-15 (closure and assembly).** The existence of `p1, C` independent of `d`, the `O()`
  bookkeeping, the quantifier order, and "the constant does not depend on d". These are the
  parent closure, not an elementary step. No strict closure is declared.
- **DR-16 (numerical evidence).** The child's section 7 float check was not run; no float,
  decimal or sampled value is used. Excluded by rule.
- **DR-17 (A06, A15, wave-integral composition).** No eligible row uses FTC2, symbolic
  trigonometry or a composed wave integral; any route that would import them is excluded.

## What this ledger does and does not show

The 40 eligible rows give the exact scalar core: the `x` window, the upper and lower bounds on
`a - 1`, the periapsis-to-eccentricity arithmetic, the exact radius constants, and the exact
`H^2 <= 2KR`. They do not discharge any of J1-J4, the Taylor tide, the window or the closure, and
they do not prove the child. `h311` stays proved-conditional on J1-J4; nothing here changes that.
