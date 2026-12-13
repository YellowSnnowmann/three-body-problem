# b4-o-oscillatory-a5-peak-divergence: the binding at a peak, the tidal-work identity for its contraction, and the computable divergent peak sequence

Lemma **b4-o-oscillatory-a5-peak-divergence**. Group **o-oscillatory** (node O2 of
[LEAF_B.md](../../../LEAF_B.md)). Inventory residuals **o-oscillatory-r16** (J1, the binding at
the peak), **r17** (J2, the visit hypotheses), **r18** (the cycle contraction `mu > 4/3`) and
**r22** (the computable peak sequence). Program:
[b4-o-oscillatory-a5-peak-divergence.chem.py](b4-o-oscillatory-a5-peak-divergence.chem.py)
(`ok`, 23 theorems; `--sorries` lists exactly 3 named steps).

Status: **reduced**. The r18 core is **open**, not obstructed: the leaf proves the arithmetic and
the exact tidal-work identity around it, and records three separate remarks, only two of which are
established (the third, about first-order data, is withdrawn — see section 4(c)). What is proved here:

* **r16** is proved (the turn algebra, no `sorry`): the binding is `beta = 1/M - h^2/(2 M^2)`.
* **r17** is proved *conditional on the read join J-visit* (note 41 section 1): `3/4 <= beta M <= 1`
  and the sharper `1 - H^2/(2M) <= beta M <= 1`.
* **r18-arithmetic** is proved: `mu > 4/3 <=> lambda = 3 mu/4 > 1`; contraction + sandwich give
  `M(F y) >= lambda M(y)`; iteration gives the exact rational peak bound `M_j >= (3/(4 beta_0)) mu^j`.
* **NEW (the tidal-work identity).** The binding drop across one return is exactly the tidal work on
  the outer body between the two peaks: `beta(y) - beta(F y) = W(y) := integral of V.W dt`. Hence
  **(GR)** `beta(F y) <= beta(y)/mu` is *equivalent* to the uniform work bound
  `W(y) >= (1 - 1/mu) beta(y)` (and with `mu > 1` to `W(y) > 0` strictly). Two algebra lemmas give the
  equivalence in both directions.
* **NEW (two established remarks on the r18 core).** (i) (GR) is **not** a consequence of the
  note 143 hypotheses, which prescribe a *non-uniform* ratio `beta_{i+1} <= eps_i beta_i` and allow
  tangent passages (note 143 sections 3, 7). (ii) A binding-preserving return
  `beta(F y) = beta(y) > 0` contradicts every `mu > 1`; a valid `N` must avoid the codimension-one set
  `{beta o F = beta}` entirely. **Withdrawn:** the earlier claim that (GR) "cannot be certified by
  the first-order parity/Melnikov data" is not established. The parity identity
  `d_psi M = -2 Omega(a+, a-)/c` is the phase derivative of the **outgoing binding** `M = beta_out o P`
  at the **parabolic** slice `Z_in = {beta_in = 0}`; the contraction (GR) is a ratio
  `beta(F y)/beta(y)` at peaks with `beta > 0`, away from that slice. The two are different objects,
  and no step here connects them (section 4(c)).
* **r18-core** itself (the uniform strict contraction) is **OPEN**, named. It is the sole open
  reduction. This file gives it context (the identity, the tangency remark, and its non-implication
  by note 143) but neither proves nor refutes it.
* **r22** is reduced: an exact-rational divergent peak sequence with exact rational lower bounds and
  non-Zeno return times exists on **two** routes, one of which needs no contraction at all
  (section 5); the only missing input on both is the rational start.

`strict_closed = false`: the contraction (r18 core) and the rational admission of the start are open.
**No rational start is decided. No node is closed.**

### What this file adds over the first pass

The first pass also ended at "reduced" and named the contraction open. This file does not repeat that
remark. It supplies (a) the exact identity `beta(y) - beta(F y) = W(y)` and the two-directional
equivalence of (GR) with a uniform positive-work bound (checked in chemlean); and (b) a *proved
separation*: (GR) is not implied by note 143's non-uniform construction, which prescribes a
different ratio at each indexed passage. It adds no obstruction beyond that separation. A first-order
(parity/Melnikov) argument was attempted and is **withdrawn** as unsupported: that data is the phase
derivative of the outgoing binding at the parabolic slice, while (GR) is a ratio at peaks with
`beta > 0`, and the leaf does not connect the two (section 4(c)). The r18 core therefore remains an
ordinary open problem, not a located obstruction.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [Note 41](../notes/41-b-matched-limits.md) section 1 | **read.** The Jacobi data, `H^2/S + C/S^2 < 1/2`, `\|h\| < H` with the pair nearest, the visit and its one maximum, `\|W\| <= C/R^4`. Proofs read, not rechecked (join J-visit). |
| [Note 37](../notes/37-b-transit.md) section 2 | **read.** `Y'' = -Y/R^3 + W`, `\|W\| <= C/R^4` (the outer energy rate `dE_out/dt = V.W` follows). Read, not re-derived (join J-force, J-work). |
| [Note 39](../notes/39-b-reentry.md) section 1 | **read.** The binding "at the maximum", `beta = 1/M - h^2/(2 M^2)`, and the `(E, beta, Z, alpha)` coordinates. |
| [Note 38](../notes/38-b-critical-time.md) section 1 | **read.** `beta = -F` and `beta M -> 1`; replaced here by the explicit two-sided form (r17). |
| [Note 143](../notes/143-b-infinite-matches.md) sections 1, 3, 4, 5, 7 | **read in full.** Used: the hypotheses and conclusion (section 1); "each `b_i` is restricted by just two adjacent passages and its own edge", "no uniformity in `i` is needed" (section 3); the closed intervals `I_i` inside `(0, b_i)` and the diagonal limit (section 4); the grazing variant's ratio rule `beta_{i+1} + \|z_{i+1} - z^0_{i+1}\| <= eps_i beta_i` and "even a tangency" (section 5); the one-sided sign test and "no lower bound on the ratio of successive small binding scales" (section 7). Proofs read, not rechecked (join J-n143). |
| [o6-peaks-diverge-along-cycle](o6-peaks-diverge-along-cycle.md), [o1](o1-rational-peak-obstruction.md), [o2](o2-visit-peak-time-lower-bound.md) | **read.** o6 Prop 1 (the sandwich); o1 (the trichotomy, `Ret(S1)`); o2 (the visit duration). Proofs read, not rechecked. |
| [cycle-calculus](b4-o-oscillatory-cycle-calculus.md), [cycle-invariance](b4-o-oscillatory-cycle-invariance.md), [a6-binding-realization](b4-o-oscillatory-a6-binding-realization.md) | **read.** The calculus (J-force, Prop 1); cycle-invariance Theorem A (`inf_N beta = 0`, no compact `N`); a6 (the single-orbit diagonal and its divergence, Theorem C). |
| [r2-g8-o-finite-cycle-rule](r2-g8-o-finite-cycle-rule.md) | **read.** The rule `(N1)`-`(N5)`, Theorem 1, section 6 (`lambda = 3 mu/4`). |
| [r2-g8-o-transversality-m3pos](r2-g8-o-transversality-m3pos.md) | **read.** Theorem A, Theorem B (the parity identity `d_psi M = -2 Omega(a+, a-)/c`, `K` anti-symplectic involution, Lagrangian eigenplanes), section 4(e) (nothing forces nondegeneracy). |
| [b4-o-oscillatory-cycle-symmetric-edge](b4-o-oscillatory-cycle-symmetric-edge.md) | **read.** Section 4 (symmetry forces `M = 0` but not the sign; regular zero and tangency from the same `K`), section 5 (the phase-zero classification; a tangent minimum passes the section-7 test). |
| [b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md), [o7](o7-rational-start-on-the-infinite-orbit.md) | **read.** The rule set `(EX)`,`(CL)`,`(GR)`; the rational-start remainder `W1`-`W3`, `Omega(P)`, `Pi-2` membership. |
| Notes 142, 140, 92; [r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) | **read for context** (the saturation `(HN2)`, the finite certificate). Used only in section 4, and named as such. |
| Note 182, GMPS, Chazy, Alekseev, Sitnikov | **quoted, not opened.** Context only. Nothing rests on them. |

Joins made by reading, checked by no program (each a named `sorry` or a named join in the program):

* **J-visit.** On every visit `M >= S`, `|h| < H`, `H^2/S + C/S^2 < 1/2` (note 41 section 1). The input
  to the sandwich. Read, not rechecked.
* **J-force.** The window `-2/R^2 <= R'' <= -1/(2 R^2)` from `|W| <= C/R^4` (note 37 section 2). Read.
* **J-work.** `d E_out/dt = V.W` along the outer motion (from `Y'' = -Y/R^3 + W`, note 37 section 2,
  and `V . Y = R R'`, which cancels the central term), so the drop of the binding across one return
  equals the tidal work between the two peaks. Standard; the program only rearranges the *algebra*
  `b1 - b2 = W`, not the integral.
* **J-n143.** The note 143 hypotheses (infinite edge sequence, per-leg strict clearance, the finite
  passage, the nonzero-derivative or section-7 sign test). Read, not rechecked.

No float run is used. Every number is exact or an explicit rational bound.

## Setting

Units with `G` times total mass one, so the outer Kepler term is `1/R` (note 41). Jacobi variables:
`q, u` the pair displacement and velocity; `Y, V` the third body at the pair centre; `r = |q|`,
`R = |Y|`, `e = Y/R`, `v = R'`, `h = Y x V`. Fix `E < 0`, `a > P/(-E)`, and a section radius `S` so
large that `H^2/S + C/S^2 < 1/2`. A **visit** is a connected time interval with a fixed strictly
nearest pair and `R > S`; on it there is exactly one maximum at radius `M >= S`, the **peak**. `F` is
the first-return map on the outward section `Sigma = {R = S1, R' > 0}` (cycle-invariance section 1).
The outer specific Kepler energy is `E_out = |V|^2/2 - 1/R`; the binding is `beta = -E_out` taken
**at the peak**.

## 1. r16: the binding at the peak (J1) — proved

**Proposition 1.** At the peak `R' = 0`, the outer speed is tangential, `|V|^2 = h^2/M^2`, and

    beta = 1 / M - h^2 / (2 M^2),        equivalently     2 beta M^2 = 2 M - h^2.       (1)

*Proof.* At a turn `R' = e.V = 0`, so `V` is perpendicular to `Y`, hence `|h| = M|V|` and
`|V|^2 = h^2/M^2`. Substitute into `E_out = |V|^2/2 - 1/M` and change sign. Multiply (1) by `2 M^2`.
QED

Program: `the_turn_speed_is_all_tangential`, `the_binding_is_the_flipped_energy`,
`the_binding_rearrangement`. This discharges J1 of o6 (a `sorry` there). The only content beyond the
turn algebra is the normalisation "outer term `1/R`", the unit choice of note 41.

**Units.** With `beta_scaled = S beta` and `M_scaled = M/S` the product `beta M` is unchanged, and
(1) holds in either system. This file states the unscaled identity; the scaled form is a hand join.

## 2. r17: the visit hypotheses give the sandwich (J2) — proved conditional

**Proposition 2 (o6 Proposition 1).** On every visit,

    3/4 <= beta M <= 1,     and sharper     1 - H^2/(2M) <= beta M <= 1.                 (2)

*Proof.* From (1): `h^2 >= 0` gives `beta M^2 <= M`, so `beta M <= 1`. By J-visit
`h^2 < H^2 < S/2 <= M/2`, so `2 beta M^2 >= 2M - M/2 = 3M/2`, giving `beta M >= 3/4`. The sharper
form is `beta M = 1 - h^2/(2M) >= 1 - H^2/(2M)`. QED

Program: `the_binding_is_at_most_one_over_the_peak`,
`the_binding_is_at_least_three_quarters_over_the_peak`, `the_sharper_peak_lower_bound`.

**Corollary 2.** Fix `T > 0`, `b0 = 3/(4 T)`. Every visit with `0 < beta < b0` has `M > T`
(program `a_small_binding_bound_forces_a_high_peak`). This is the one-step mechanism and gives the
exact-rational peak lower bound `L = 3/(4 u)` for a realized binding `u` (section 5).

## 3. r18-arithmetic and the tidal-work identity

### 3a. Contraction implies geometric growth

**Proposition 3 (the equivalence).** With `lambda := 3 mu / 4`, `lambda > 1 <=> mu > 4/3`.
Program: `mu_above_four_thirds_gives_lambda_above_one`, `lambda_above_one_gives_mu_above_four_thirds`.

**Proposition 4 (contraction to growth).** If on a set `N` the binding contracts,
`beta(F y) <= beta(y)/mu` for a rational `mu > 4/3`, and the sandwich (2) holds at `y` and `F y`,
then `M(F y) >= lambda M(y)`, `lambda = 3 mu/4 > 1`. (Program `binding_contraction_gives_peak_growth`,
exactly o6 / r2-g8-o section 6.) Iterating, `beta(F^k y) <= beta_0/mu^k` and
`M(F^k y) >= (3/(4 beta_0)) mu^k` — the exact rational peak sequence of r22
(`one_step_of_the_geometric_peak_bound`, `a_contracted_binding_gives_an_explicit_rational_peak_bound`).

### 3b. The exact tidal-work identity (new)

**Proposition 5 (identity).** Let `y` be a state whose visit returns, let `t_1` be the peak time of
the trip from `y` and `t_2` the peak time of the trip from `F y`. Then

    beta(y) - beta(F y) = W(y) := integral from t_1 to t_2 of  V . W  dt,                  (3)

the tidal work the pair does on the outer body between the two peaks.

*Proof.* Along the outer motion `Y'' = -Y/R^3 + W`, so
`d E_out/dt = V . Y'' + R'/R^2 = -V.Y/R^3 + V.W + R'/R^2 = V.W`, since `V.Y = R R'` cancels the
central term (join J-work, note 37 section 2). At a peak `E_out = -beta` (Proposition 1). Integrating
from `t_1` to `t_2`: `E_out(t_2) - E_out(t_1) = -beta(F y) + beta(y) = W(y)`. QED

The program checks the algebra of (3) (`the_binding_drop_is_the_tidal_work`: from `b1 = -E1`,
`b2 = -E2`, `E2 = E1 + W`, it shows `b1 - b2 = W`); the integral is join J-work.

**Proposition 6 ((GR) is a uniform positive work bound).** For `beta_1 = beta(y) > 0`,
`beta_2 = beta(F y)`, `W = beta_1 - beta_2` and `mu > 0`:

    beta_2 <= beta_1 / mu     <=>     W >= (1 - 1/mu) beta_1.                              (4)

*Proof.* Both directions are exact linear algebra. `beta_2 <= beta_1/mu` rearranges to
`beta_1 - beta_2 >= beta_1(1 - 1/mu)` because `beta_1 > 0` and `mu > 0`. Program:
`a_binding_contraction_is_a_positive_work_bound` and its converse
`a_positive_work_bound_is_a_binding_contraction`. QED

So the contraction (GR) **is** — not merely implies — the statement that the tidal work between
every pair of consecutive peaks is at least a fixed fraction `1 - 1/mu` of the binding. With
`mu > 1` the work is strictly positive at every point of `N`
(`a_strict_contraction_needs_strictly_positive_work`).

## 4. r18-core: the contraction (OPEN; two remarks and one withdrawal)

**Claim (r18 core).** There is a rational `mu > 4/3` and an `F`-invariant set `N` (a semialgebraic
first-return rule set, cycle-invariance section 1) on which `beta(F y) <= beta(y)/mu` for every
`y in N`, equivalently (Proposition 6) a uniform positive work bound `W(y) >= (1 - 1/mu) beta(y)`.

This is **not proved and not refuted**. Three observations follow; the first two are established,
the third (on first-order data) is withdrawn.

**(a) It requires strictly positive work at every point; a tangency kills it.** By Proposition 6 with
`mu > 1`, (GR) forces `beta(F y) < beta(y)` at every `y in N`. So if `N` contains any
**binding-preserving** return, `beta(F y) = beta(y) > 0`, then `N` fails (GR): the program
`a_binding_tangency_defeats_every_contraction` shows `beta_2 = beta_1 > 0` together with
`beta_2 <= beta_1/mu`, `mu > 0`, force `mu <= 1`. The level set `{beta o F = beta}` is the zero set
of the smooth function `beta o F - beta`; it is generically codimension one. So a valid `N` must be
confined to the open set `{beta(F y) < beta(y)/mu}`, avoiding that hypersurface entirely.

**(b) It is not a consequence of the note 143 hypotheses; it is strictly stronger.** Note 143 builds
**one** orbit by prescribing the bindings `beta_i in I_i` with `I_i` a closed interval inside
`(0, b_i)`, `b_i -> 0` (sections 3-4). The construction *chooses* the ratio: each `b_i` is
"restricted by just two adjacent passages and its own edge", "no uniformity in `i` is needed"
(section 3); the grazing variant imposes `beta_{i+1} + |z_{i+1} - z^0_{i+1}| <= eps_i beta_i` with
`eps_i` freely chosen (section 5); and section 7 states there is "no lower bound on the ratio of
successive small binding scales", and allows "even a tangency". A uniform ratio `mu` on a whole real
set, holding for **every** `y in N`, is a different and stronger object than a single orbit where the
ratio is prescribed per index. This is not a restatement of the note.

**(c) First-order (parity / Melnikov) data does not reach it — withdrawn as an obstruction.**
At the symmetric self-return passage the binding-match function `M = beta_out o P` on the
zero-incoming-binding slice `Z_in = {beta_in = 0}` has `M(x) = 0` and first phase-variation

    d_psi M = -2 Omega(a+, a-) / c,

with `a+ = (a + K a)/2`, `a- = (a - K a)/2`, `K` the anti-symplectic involution of the passage
([r2-g8-o-transversality-m3pos](r2-g8-o-transversality-m3pos.md) Theorem B; reproduced in
[cycle-symmetric-edge](b4-o-oscillatory-cycle-symmetric-edge.md) section 4). The cited sources show
that the *value* of this derivative is not fixed by the symmetry: it is zero at a "weak" phase vector
(`Omega(a+, a-) = 0`, a tangency) and nonzero for a generic one, and neither its vanishing nor a
definite sign is forced (cycle-symmetric-edge section 4; whether the *sign* is definite as the phase
varies is not established there and is not claimed here).

But this derivative is a different object from (GR). It is the phase derivative of the **outgoing
binding at the parabolic slice** `beta_in = 0`; the contraction (GR) compares `beta` at **peaks with
`beta > 0`**, i.e. at states on `N` away from that slice. Nothing in this leaf or in the cited
sources connects a derivative at `beta = 0` to the ratio `beta(F y)/beta(y)` at `beta > 0`. So the
earlier assertion that (GR) "cannot be certified by first-order data" is **not established and is
withdrawn**: the first-order data is simply not about the same quantity. No obstruction to (GR) is
proved here. (The determinant of a second-order response, and the wrong-side tangency r36 of
cycle-symmetric-edge section 5, concern the passage's nondegeneracy `N`, not (GR); this file neither
proves nor refutes them.)

**(d) What would prove it.** A genuine uniform tidal-energy decrement: a rational `delta > 0` with
`W(y) >= delta beta(y)` for all `y in N`, i.e. a **binding Lyapunov function** with log-decrement
`log(1 + delta) > 0` per trip. This is a statement about the work `W` along real orbits at peaks
with `beta > 0`; the Melnikov-type derivative above is evaluated at `beta = 0` and, as (c) says, is
not known to control it. A certificate would most naturally come from a direct estimate of `W` on
`N`, or from the phase-saturated covering `(HN2)+(HN3)` of
[r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md), whose saturation half
requires a full inner-phase circle and is argued there to fail for any box that contains a colliding
orbit. A non-open semialgebraic `N` might still admit (GR); this file neither proves nor refutes it.
[cycle-invariance](b4-o-oscillatory-cycle-invariance.md) Theorem A does show that every such `N`
must accumulate on the parabolic boundary, so `inf_N beta = 0` and no `N` is compact: consistent
with (GR), since `beta -> 0` along every orbit.

**Named `sorry`.** `the_cycle_contracts_the_binding` (program). This is the r18 core and the sole
open reduction of the lemma.

## 5. The rigorous alternative: divergence without contraction (Route A)

The task states that `mu > 4/3` "is the sole mechanism for divergence". That is false outside the
rule-set framework, and the second mechanism is the one already available.

**Route A (single orbit, note 143; no contraction).** Note 143 section 3 requires each `b_i` so that
"all positive bindings below `b_i` give maxima above the target"; section 4 takes the bindings in
closed intervals `I_i` inside `(0, b_i)` with `b_i -> 0`. Along the diagonal limit each realized
binding satisfies `beta_i <= u_i < b_i -> 0`, so by Corollary 2

    M_i > T_i = 3 / (4 b_i)  ->  infinity,        and  M_i >= 3 / (4 u_i) =: L_i  exactly.  (5)

The peaks diverge on the **single** note 143 orbit with **no** invariant set and **no** contraction
`mu > 4/3`; the divergence is a property of the prescribed decreasing bounds `b_i`
([a6-binding-realization](b4-o-oscillatory-a6-binding-realization.md) Theorem C). So "sole
mechanism" is false: Route A also gives `M_i -> infinity`, on a computable exact-rational sequence
`L_i = 3/(4 u_i)`.

**What Route A does not give.** It does not place the orbit at a **rational** start (note 143
section 1: "no claim here of ... rationality of the constructed orbit"; section 7: the finite-prefix
approximants "do not place a fraction on the infinite orbit"), and it does not by itself produce a
**finite certificate**. Route B (the rule set with (GR)) is what converts the divergence into a
finite certificate on a prescribed rational `x0`. The two routes are not rivals: Route A is the
existence, Route B is the certification, and **only Route B needs `mu > 4/3`**.

**Non-Zeno.** On a visit the duration obeys
`D_i >= (pi/2) M_i^(3/2) - 2 C0` (o2; cycle-calculus equation (8)), so `D_i -> infinity` and the
return times have no finite accumulation point. This holds on both routes.

## 6. r22: the computable rational peak sequence — reduced

Both routes give a computable sequence of return times `t_j` with exact rational lower bounds on the
peaks.

**Route A (conditional on J-n143).** On trip `i`, `beta_i in I_i = [l_i, u_i]` with `u_i < b_i`
rational, so `L_i = 3/(4 u_i)` (equation (5)) is an exact rational and `L_i -> infinity`. The trip
times grow at least like the sum of `(pi/2) L_i^(3/2)`, so `t_j -> infinity`. **No contraction is
used.**

**Route B (conditional on the r18 core).** By Proposition 4, `L_j = (3/(4 beta_0)) mu^j` is an exact
rational lower bound on the `j`-th peak, `L_j -> infinity`; the trip times satisfy
`tau_k >= s k - c`, so `t_j >= (s/2)(j^2 - j) - c j -> infinity` (program
`the_return_times_reach_any_bound`, `the_time_exceeds_any_bound`).

**The honest remainder.** Route A's `L_i` is an exact rational once the rationals `u_i` are given
(they are, in note 143's construction), but Route A gives no rational start. Route B gives a rational
start only through the rational admission (o7, b4-a-admission), which is open. So r22 is **reduced**:
the peak lower bounds and their divergence are explicit and exact on both routes; the missing input
on both is the **rational start** — the single named step `the_actual_rational_start_is_admitted`.

## 7. What is shown, and what is open

**Shown (exact, no `sorry`; program names in brackets).**

* r16: `beta = 1/M - h^2/(2M^2)` [`the_turn_speed_is_all_tangential`,
  `the_binding_is_the_flipped_energy`, `the_binding_rearrangement`].
* r17: `3/4 <= beta M <= 1` and `1 - H^2/(2M) <= beta M` [`the_binding_is_at_most_one_over_the_peak`,
  `the_binding_is_at_least_three_quarters_over_the_peak`, `the_sharper_peak_lower_bound`,
  `a_small_binding_bound_forces_a_high_peak`].
* r18 arithmetic: `mu > 4/3 <=> lambda > 1`; contraction + sandwich `=> M(Fy) >= lambda M(y)`;
  `M_j >= (3/(4 beta_0)) mu^j` [`mu_above_four_thirds_gives_lambda_above_one`,
  `lambda_above_one_gives_mu_above_four_thirds`, `binding_contraction_gives_peak_growth`,
  `one_step_of_the_geometric_peak_bound`, `a_contracted_binding_gives_an_explicit_rational_peak_bound`].
* **tidal-work identity** and the equivalence of (GR) with a uniform positive work bound
  [`the_binding_drop_is_the_tidal_work`, `a_binding_contraction_is_a_positive_work_bound`,
  `a_positive_work_bound_is_a_binding_contraction`, `a_strict_contraction_needs_strictly_positive_work`,
  `a_binding_tangency_defeats_every_contraction`].
* r22 skeleton: non-Zeno return times [`the_return_times_reach_any_bound`, `the_time_exceeds_any_bound`].
* The two-route separation (section 5); the correction that `mu > 4/3` is not the sole mechanism.

**Open (named `sorry`, the honest remainder).**

1. `the_cycle_contracts_the_binding` — the r18 core: a uniform strict contraction
   `beta(F y) <= beta(y)/mu`, `mu > 4/3`, on an invariant set, equivalently a uniform positive
   tidal-work bound (section 4). Not implied by note 143; not proved or refuted.
2. `the_actual_rational_start_is_admitted` — a rational `x0` on the orbit (Route A or B). Open;
   entry is a countable-quantifier condition (o7 section 4).
3. `the_note_143_hypotheses_hold` — the read join J-n143.

**Read joins (no program checks them).** J-visit (note 41 section 1), J-force and J-work (note 37
section 2), J-n143 (note 143).

## 8. Interface to H, and to the admission fleet

The O group is **outside** the polar-band subtree H. The only shared object is the binding `beta` and
the peak conversion `3/4 <= beta M <= 1` (section 2), which is H-independent. No lemma here uses
H1-H7 or `CORE-H-*`. The rational admission of item 2 is the interface to the admission fleet (o7,
b4-a-admission-*); the contraction of item 1 is the interface to the M1 side (the same inner pair on
consecutive trips, the saturation `(HN2)` of r2-g8-o-close-encounter-transitions).

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-a5-peak-divergence.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-a5-peak-divergence.chem.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-a5-peak-divergence.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-a5-peak-divergence.chem.py
```

Results. `chemlean`: prints the four `@main` lines, then
`not finished (23 theorems; resting 3 on sorry, 20 on assumptions)`. `--sorries` lists exactly the
three named steps `the_cycle_contracts_the_binding`, `the_actual_rational_start_is_admitted`,
`the_note_143_hypotheses_hold`. `ruff check`: `All checks passed!`. `ruff format --check`: already
formatted. `general_theorem.chem.py` was not touched, so its `--sorries` is unchanged and was not run
here (full checks belong to the final judge). No float run is used; every number is exact.

**Status: reduced.** r16 proved; r17 proved conditional on J-visit; r18-arithmetic and the
tidal-work identity proved; r18-core is open (not implied by note 143; the attempted first-order
obstruction is withdrawn); r22 reduced to the rational admission. No node closed.
`strict_closed = false`.
