# m1-extract-o2: mechanical micro-ledger for child O2 under parent O

Date: 2026-12-14. Read-only extraction. No proof program is written and no existing file is
edited. This file adds one new ledger and closes nothing.

## Scope and sources

Child **O2** of parent **O** in [LEAF_B.md](../../LEAF_B.md): "The returns of O1: for every bound
prove some return peak exceeds it." Read for this extraction: `LEAF_B.md`; the child leaf
`b4-o-oscillatory-a5-peak-divergence.md` and its program
`b4-o-oscillatory-a5-peak-divergence.chem.py`; and the one directly linked dependency ledger
`o6-peaks-diverge-along-cycle.md`, which consumes the child's J1 and J2. [o6's program](o6-peaks-diverge-along-cycle.chem.py) was not re-read line by line; only the md's statement of what it
delegates to this child. `K3-K4-MICRO-LEDGER.md` and `m1-extract-t.md` were read for form only.
Notes 41, 37, 38, 39, 143, 142 and the other leaves named in the child are **not opened here**;
nothing eligible rests on them. No float run and no numerical evidence is used.

## The exact remaining claim

The child's status is **reduced**, not closed. `strict_closed = false`. Its three named `sorry`
steps are the whole remaining gap:

- **(R18 core)** `the_cycle_contracts_the_binding`: a rational `mu > 4/3` and an `F`-invariant set
  `N` with `beta(F y) <= beta(y)/mu` for every `y in N`, equivalently a uniform tidal-work bound
  `W(y) >= (1 - 1/mu) beta(y)`.
- **(START)** `the_actual_rational_start_is_admitted`: the prescribed rational `x0` lies in `N`.
- **(J-n143)** `the_note_143_hypotheses_hold`: the note 143 read join.

**O2's claim, split.** For every rational bound `B > 0` there is a return whose peak radius
exceeds `B`. The child's route is:

1. at a peak `beta = 1/M - h^2/(2M^2)` (r16);
2. on a visit `3/4 <= beta M <= 1` and `1 - H^2/(2M) <= beta M` (r17);
3. a contraction `beta(F y) <= beta(y)/mu`, `mu > 4/3`, plus (2) gives `M(F y) >= (3mu/4) M(y)`,
   and iterating gives `M_j >= (3/(4 beta_0)) mu^j` (r18-arithmetic);
4. the drop of the binding across one return is the tidal work, so (GR) is equivalent to a uniform
   positive work bound (tidal-work algebra);
5. return times grow without finite accumulation (r22 skeleton, non-Zeno).

A row is **ELIGIBLE** only if it is a self-contained finite implication of substitution, linear or
polynomial algebra, order, division by a positive quantity, or a finite induction, that current
chemlean can check (the existing `@theorem` blocks named in the route column check the same finite
claims, or the identical step through `repeats`). A row is **DROPPED** if it needs A06
(definite integral / FTC2), A15 (symbolic trigonometry), the wave-integral composition, a cited
mathematical source, an unproved read-only join, external analysis, or numerical evidence.

**Hypothesis audit.** No desired conclusion is placed among the hypotheses. The hypotheses used
are (i) the algebraic identities defining `beta`, `h^2`, `E_out` and the contraction (each an
exact antecedent of one implication); (ii) the scalar visit inequalities `j <= H2`, `M >= S`,
`S > 2 H2`, which are the mechanical *shadow* of J-visit — the dynamical fact that every visit
satisfies them is dropped (O2-D04); (iii) the finite-induction premises; and (iv) in the single
assembly row the two named open premises R18 core and START, taken explicitly as antecedents.
The existence of an index `j` past an arbitrary bound is **not** assumed and is dropped (O2-D12).

## Coverage of the claim's cases

| Case of O2 | Eligible rows | Dropped pieces (ids below) |
| --- | --- | --- |
| r16, binding at the peak | O2-M01 to O2-M04 | O2-D07 |
| r17, visit sandwich | O2-M05 to O2-M08 | O2-D04, O2-D05 |
| r18-arithmetic, contraction to growth | O2-M09 to O2-M14 | O2-D01 |
| tidal-work algebra | O2-M15 to O2-M19 | O2-D06, O2-D14, O2-D16 |
| r22, non-Zeno and computable peaks | O2-M20 to O2-M22 | O2-D08, O2-D09, O2-D10, O2-D11, O2-D12 |
| assembly of O2 | O2-M23 | O2-D01, O2-D02, O2-D03, O2-D20 |
| cross-cutting exclusions | none | O2-D13, O2-D15, O2-D17, O2-D18, O2-D19, O2-D21 |

## Eligible obligations (dependency order)

All symbols are exact rationals or exact reals with `M>0`, `M1,M2>0`, `mu>0`, `S>0`, `H2>0`.
No new program is written; the route column names the existing theorem that checks the step.

### Case r16: the binding at the peak

| id | exact hypotheses | exact conclusion | one proof step | chemlean route | role |
|---|---|---|---|---|---|
| O2-M01 | `h2 = M*M*K`, `K = V*V`, `M > 0`. | `h2/(M*M) = K`. | Substitute `K` for `V*V` into `h2`, then divide the identity by `M*M > 0`. | `the_turn_speed_is_all_tangential`. | outer speed is all tangential. |
| O2-M02 | `beta = 1/M - K/2`, `h2/(M*M) = K`. | `beta = 1/M - h2/(2*M*M)`. | Replace `K` by `h2/(M*M)` and combine `(1/2)*(h2/(M*M))` into `h2/(2*M*M)`. | `the_binding_is_the_flipped_energy`. | the binding formula (1). |
| O2-M03 | `M > 0`, `b = 1/M - j/(2*M*M)`. | `2*b*M*M = 2*M - j`. | Multiply the defining identity by `2*M*M > 0` and cancel `M`. | `the_binding_rearrangement`. | the rearrangement used by r17. |
| O2-M04 | `S > 0`, `beta_s = S*beta`, `M_s = M/S`. | `beta_s * M_s = beta * M`. | `(S*beta)*(M/S) = beta*M` by commutativity and `S/S = 1`, `S != 0`. | `show` (one product identity). | the product bound is unit-invariant. |

### Case r17: the visit sandwich

| id | exact hypotheses | exact conclusion | one proof step | chemlean route | role |
|---|---|---|---|---|---|
| O2-M05 | `2*b*M*M = 2*M - j`, `j >= 0`, `M > 0`. | `b*M <= 1`. | `j >= 0` gives `2*b*M*M <= 2*M`; divide by `2*M > 0` to get `b*M <= 1`. | `the_binding_is_at_most_one_over_the_peak`. | upper sandwich. |
| O2-M06 | `2*b*M*M = 2*M - j`, `j <= H2`, `M >= S`, `S > 2*H2`. | `b*M >= 3/4`. | `S > 2 H2` and `M >= S` give `2*j <= M`; so `2*b*M*M >= 2*M - M/2 = 3*M/2`; divide by `2*M`. | `the_binding_is_at_least_three_quarters_over_the_peak`. | lower sandwich, constant `3/4`. |
| O2-M07 | `2*b*M*M = 2*M - j`, `j <= H2`, `M > 0`. | `b*M >= 1 - H2/(2*M)`. | `b*M = 1 - j/(2*M) >= 1 - H2/(2*M)`, using `j <= H2` and `M > 0`. | `the_sharper_peak_lower_bound`. | sharper form `beta M -> 1`. |
| O2-M08 | `4*b*M >= 3`, `b > 0`. | `M >= 3/(4*b)`. | Divide `4*b*M >= 3` by `4*b > 0`. | `a_small_binding_bound_forces_a_high_peak`. | small binding forces a high peak (Corollary 2). |

### Case r18-arithmetic: contraction to growth

| id | exact hypotheses | exact conclusion | one proof step | chemlean route | role |
|---|---|---|---|---|---|
| O2-M09 | `lam = 3*mu/4`, `mu > 4/3`. | `lam > 1`. | Multiply `mu > 4/3` by `3/4 > 0`. | `mu_above_four_thirds_gives_lambda_above_one`. | threshold. |
| O2-M10 | `lam = 3*mu/4`, `lam > 1`. | `mu > 4/3`. | Multiply `lam > 1` by `4/3 > 0` and substitute. | `lambda_above_one_gives_mu_above_four_thirds`. | converse threshold. |
| O2-M11 | `b1*M1 <= 1`, `4*b2*M2 >= 3`, `mu*b2 <= b1`. | `(3*mu/4)*M1 <= M2`. | `4*b2*M2 >= 3` gives `b2 > 0` and `M2 >= 3/(4*b2)`; `mu*b2 <= b1 <= 1/M1` gives `b2 <= 1/(mu*M1)`; hence `M2 >= 3*mu*M1/4`. | `binding_contraction_gives_peak_growth`. | contraction plus sandwich gives peak growth. |
| O2-M12 | `Mk >= m0*lamk`, `lam*Mk <= M2`, `lam > 1`, `lamk > 0`, `m0 > 0`. | `m0*(lamk*lam) <= M2`. | Chain `m0*lamk*lam <= Mk*lam <= M2` and reassociate. | `one_step_of_the_geometric_peak_bound`. | induction step of the geometric peak bound. |
| O2-M13 | `4*betaj*Mj >= 3`, `betaj*muj <= beta0`, `muj > 0`, `beta0 > 0`. | `4*beta0*Mj >= 3*muj`, i.e. `Mj >= 3*muj/(4*beta0)`. | `betaj <= beta0/muj` and `Mj >= 3/(4*betaj)`; substitute and multiply by `4*beta0 > 0`. | `a_contracted_binding_gives_an_explicit_rational_peak_bound`. | exact rational j-th peak bound. |
| O2-M14 | `beta' <= beta/mu`, `beta*muj <= beta0`, `mu > 0`, `muj > 0`. | `beta'*(muj*mu) <= beta0`. | Multiply `beta' <= beta/mu` by `muj*mu > 0` to get `beta'*muj*mu <= beta*muj <= beta0`. | `repeats` invariant step (the multiplicative invariant). | iterates `beta_j <= beta_0/mu^j`. |

### Case tidal-work algebra

| id | exact hypotheses | exact conclusion | one proof step | chemlean route | role |
|---|---|---|---|---|---|
| O2-M15 | `b1 = -E1`, `b2 = -E2`, `E2 = E1 + W`. | `b1 - b2 = W`. | `b1 - b2 = -E1 + E2 = E2 - E1 = W`. | `the_binding_drop_is_the_tidal_work`. | algebraic skeleton of the identity (3), conditional on `E2 = E1 + W`. |
| O2-M16 | `b1 - b2 = W`, `b2 <= b1/mu`, `b1 > 0`, `mu > 0`. | `b1*(1 - 1/mu) <= W`. | `W = b1 - b2 >= b1 - b1/mu = b1*(1 - 1/mu)`. | `a_binding_contraction_is_a_positive_work_bound`. | (GR) implies the positive work bound. |
| O2-M17 | `b1 - b2 = W`, `b1*(1 - 1/mu) <= W`, `b1 > 0`, `mu > 0`. | `b2 <= b1/mu`. | `b2 = b1 - W <= b1 - b1*(1 - 1/mu) = b1/mu`. | `a_positive_work_bound_is_a_binding_contraction`. | converse: the work bound implies (GR). |
| O2-M18 | `b1 - b2 = W`, `b2 <= b1/mu`, `mu > 1`, `b1 > 0`. | `W > 0`. | `b2 < b1` since `mu > 1` and `b1 > 0`; so `W = b1 - b2 > 0`. | `a_strict_contraction_needs_strictly_positive_work`. | strict contraction needs strict positive work. |
| O2-M19 | `b1 = b2`, `b1 > 0`, `b2 <= b1/mu`, `mu > 0`. | `mu <= 1`. | `b1 <= b1/mu` and `b1 > 0` give `1 <= 1/mu`, so `mu <= 1`. | `a_binding_tangency_defeats_every_contraction`. | a binding-preserving return kills every `mu > 1`. |

### Case r22: non-Zeno and computable peaks

| id | exact hypotheses | exact conclusion | one proof step | chemlean route | role |
|---|---|---|---|---|---|
| O2-M20 | `n >= 0`, `t' = t + tau`, `t >= (s/2)*(n*n - n) - c*n`, `tau >= s*n - c`. | `t' >= (s/2)*((n+1)*(n+1) - (n+1)) - c*(n+1)`. | Add the two inequalities; the polynomial identity `(s/2)(n^2-n) + s n - c n - c = (s/2)(n^2+n) - c(n+1)` holds. | `repeats` invariant step (`the_return_times_reach_any_bound`). | the quadratic lower bound on return times is preserved one trip at a time. |
| O2-M21 | `t >= (s/2)*(n*n - n) - c*n`, `s*(n-1) >= 2*(c+1)`, `n >= 1`, `s > 0`. | `t >= n`. | `(s/2)*n*(n-1) >= n*(c+1)`; so `t >= n*(c+1) - c*n = n`. | `the_time_exceeds_any_bound`. | return times pass any bound, given the index `n`. |
| O2-M22 | `Mj >= L`, `L >= B`. | `Mj >= B`. | Order transitivity. | `show` (one inequality chain). | the explicit bound meets a prescribed `B`. |

### Case assembly

| id | exact hypotheses | exact conclusion | one proof step | chemlean route | role |
|---|---|---|---|---|---|
| O2-M23 | (R18) `beta(F y) <= beta(y)/mu` with `mu > 4/3` for every `y in N`; (SAND) `4*beta*M >= 3` with `beta*M <= 1` at every peak on `N`; (START) `y in N` rational, `beta(y) = beta0 > 0`. | For every integer `j >= 0`, `M(F^j y) >= (3/(4*beta0))*mu^j`. | Iterate O2-M14 to `beta(F^j y) <= beta0/mu^j`, apply O2-M13 with `muj = mu^j`. | composition of O2-M11, O2-M13, O2-M14. | conditional assembly only; its two substantive premises are O2-D01 and O2-D02. |

## Dropped pieces and why each is ineligible

Each entry names the excluding criteria: **A06** (definite integral / FTC2), **A15** (symbolic
trigonometry), **W** (wave-integral composition), **S** (cited mathematical source), **J**
(unproved read-only join), **E** (external analysis), **N** (numerical evidence).

| id | dropped piece | why ineligible |
|---|---|---|
| O2-D01 | R18 core `the_cycle_contracts_the_binding`: a uniform strict contraction `beta(F y) <= beta(y)/mu`, `mu > 4/3`, on an `F`-invariant semi-algebraic set, equivalently a uniform positive tidal-work bound. | Open real-orbit statement. Needs the tidal-work integral and its estimate along real orbits: A06 (FTC), E (external analysis), and the J-work join. Proving it is the whole open problem; it is not a finite implication. The algebra it feeds is eligible (O2-M11 to O2-M19); the contraction itself is not. |
| O2-D02 | `the_actual_rational_start_is_admitted`: the prescribed rational `x0` lies in `N`. | The rational admission of o7 / `b4-a-admission-oscillatory-rational-certificate`; entry is a countable-quantifier condition, not a finite test. S and E. |
| O2-D03 | `the_note_143_hypotheses_hold`: infinite edge sequence, per-leg strict clearance, finite passage, section-7 sign test. | A named read-only join (J-n143). J. |
| O2-D04 | J-visit: on every visit `M >= S`, `h^2 < H^2`, `H^2/S + C/S^2 < 1/2` (note 41 section 1). | Read join from a cited source. J and S. Only its scalar shadow `j <= H2`, `M >= S`, `S > 2 H2` is used, as explicit antecedents of O2-M06 and O2-M07; the dynamical fact that visits satisfy them is not assumed here. |
| O2-D05 | J-force: the window `-2/R^2 <= R'' <= -1/(2 R^2)` from `|W| <= C/R^4` (note 37 section 2). | Read join plus an analytic bound. J, S, E. |
| O2-D06 | J-work and Proposition 5 as an identity of real orbits: `dE_out/dt = V.W`, hence `beta(y) - beta(F y) = integral of V.W dt` between the two peaks. | The integral term former and FTC are A06; the orbit identity is J-work and S; the work estimate is E. Only the algebraic skeleton `b1 - b2 = W` is eligible (O2-M15), with `E2 = E1 + W` taken as an explicit antecedent, not derived. |
| O2-D07 | The physical identification: `beta` at a visit's peak *is* `-E_out` of the outer Kepler motion, in note 39's `(E, beta, Z, alpha)` coordinates, including the `S` scaling. | Coordinate and scaling identification read from note 39 / note 41. J and S. The formula's algebra is eligible (O2-M02, O2-M04). |
| O2-D08 | Route A of r22: the note 143 single orbit with prescribed `b_i`, the diagonal limit, `M_i > T_i` with `T_i -> infinity`; a6-binding-realization Theorem C. | Existence constructed in a cited source; uses the note 143 hypotheses (J-n143) and external analysis. S, J, E. |
| O2-D09 | Route B of r22 as a divergence statement: the computable peak sequence `L_j = (3/(4 beta_0)) mu^j -> infinity` and `t_j -> infinity` on a real orbit. | Divergence needs O2-D01 and O2-D02 and the analytic growth of the orbit; the finite arithmetic is eligible (O2-M13, O2-M20, O2-M21) but the orbit-level conclusion is E. |
| O2-D10 | The duration bound `D_i >= (pi/2) M_i^(3/2) - 2 C0` (o2; cycle-calculus equation (8)). | Analytic time estimate on a visit, from a cited leaf, with `pi` and the `3/2` power: A15, S, E, J. |
| O2-D11 | Derivation of the per-trip linear bound `tau_k >= s k - c` from geometric peak growth (a geometric sum over trips). | Analytic conversion of peak growth into a time bound; E. O2-M20 takes the per-trip bound as an explicit hypothesis. |
| O2-D12 | For every `B > 0` there is an integer `j` with `(3/(4 beta_0)) mu^j >= B` (and the analogous choice of `n` in O2-M21). | Existence of the index uses the Archimedean property / growth of `mu^j`, which is not a finite polynomial identity; E. Both the geometric and quadratic divergences depend on this step. |
| O2-D13 | The separation remark: a uniform ratio on a whole set is strictly stronger than note 143's per-index prescribed ratio, and is not implied by it. | Rests on note 143 sections 3, 5, 7 and a comparison of constructions: S plus a non-elementary meta-argument. |
| O2-D14 | The tangency geometric remark: `{beta o F = beta}` is generically codimension one, so a valid `N` must avoid that hypersurface entirely. | Genericity and smoothness of `beta o F - beta`: E. The algebraic core (a binding-preserving return forces `mu <= 1`) is eligible (O2-M19). |
| O2-D15 | Cycle-invariance Theorem A: `inf_N beta = 0`, no `N` compact, every admissible `N` accumulates on the parabolic boundary. | Cited source. S. |
| O2-D16 | The parity/Melnikov derivative `d_psi M = -2 Omega(a+, a-)/c` at the parabolic slice, and the withdrawal of the first-order obstruction. | Cited source (r2-g8-o-transversality-m3pos Theorem B) and already withdrawn in the child; not a step toward (GR). S, E. |
| O2-D17 | Any positive statement about the sign of the first-order data varying with phase, or its bearing on `beta(F y)/beta(y)` at `beta > 0`. | Not established in the cited sources; the child explicitly withdraws the connection. S, E. |
| O2-D18 | The refutation that `mu > 4/3` is "the sole mechanism for divergence" (Route A also diverges). | Rests on note 143 Route A (O2-D08) and a comparison of frameworks. S, E. |
| O2-D19 | Any numerical or float verification of a peak, binding, ratio or return time. | A float run is a guess, not a proof. N. |
| O2-D20 | O2 as an unconditional claim: for every rational bound `B` some return peak exceeds `B`. | Depends on O2-D01 (contraction or Route A), O2-D02 (rational start), O2-D12 (index past the bound). The eligible rows are its finite skeleton only. No strict closure. |
| O2-D21 | Any row requiring wave-integral composition. | No O2 piece imports the K7 wave-integral table. A phrasing that used it would need W and A06. Excluded by rule; nothing eligible depends on it. |

## Joins made by reading

No program checks these, so nothing eligible rests on them.

- **J-visit / J-force / J-work.** Read from notes 41 and 37; O2-D04, O2-D05, O2-D06. The eligible
  rows use only their scalar shadows as explicit antecedents.
- **J-n143.** Read from note 143; O2-D03, O2-D08.
- **J-coords.** The binding is note 39's peak coordinate and the units are note 41's
  (`G` times total mass one, outer term `1/R`); O2-D07.
- **J-GR.** The contraction is used in O2-M23 only as the named open premise O2-D01, never assumed
  proved.

## What this ledger does not do

It does not write or run a proof program. It does not edit any existing file. It does not declare
any node strict or closed, and it does not weaken r16, r17, r18 or r22. It records the exact
finite algebra, order and induction content of O2 that current chemlean can check, and names every
remaining piece with the reason it is outside the mechanical round. The child remains **reduced**;
R18 core, START and J-n143 are open, and O2 is not closed.
