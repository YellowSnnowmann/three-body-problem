# m1-extract-m1o-trip-map-normal-form: mechanical micro-ledger for child m1o-trip-map-normal-form under parent M1

Date: 2026-12-14. Extract step of the mechanical micro-ledger round. Read-only: this file is new;
no existing leaf, program or ledger is edited, and no proof program is written. It extracts only
elementary obligations that current chemlean can check as exact algebra, order, substitution or
quotient/remainder steps. Nothing here closes `m1o-trip-map-normal-form`, `M1`, `M`, `B` or `H`,
and no row is a self-declared strict closure.

## Read basis

- Read in full: [`m1o-trip-map-normal-form.md`](m1o-trip-map-normal-form.md) and its
  [`m1o-trip-map-normal-form.chem.py`](m1o-trip-map-normal-form.chem.py) (162 lines, 9 theorems,
  3 named `sorry`s).
- Read in full, as the one directly linked dependency needed for the blockers:
  [`m1o-reentry-same-pair-gap-floor.md`](m1o-reentry-same-pair-gap-floor.md) (Lemma L, Theorem A,
  Theorem B, Lemma AV, Lemma PC).
- Confirmed by running the carrying program: `uv run chemlean --sorries
  three_bodies/leaves/m1o-trip-map-normal-form.chem.py` prints
  `not finished (9 theorems; resting 3 on sorry)`, naming exactly
  `far_leg_normal_form_to_every_order`, `compact_phase_is_not_removable_by_averaging`,
  `next_launch_map_regularity`. The other six theorems are scalar/rational arithmetic and pass.
- Not opened: `LEAF_B.md`, `README.md`, notes 105 and 108, and the neighbouring `m1o-*` leaves
  (`m1o-equal-mass-octupole-vanishing`, `m1o-no-summable-shortcut`, `m1o-equal-mass-circular-launch`).
  Cited sources (Neishtadt; Arnold-Kozlov-Neishtadt ch. 5; Fejoz; Kozai-Lidov) are marked
  "recalled, not read" in the child and are not used here.
- No float, `Decimal`, grid or CSV is used. The only numbers below are exact rationals.

## The exact remaining claim of the child

The child states the original normal-form claim and then replaces it. Both must be covered.

**Original claim (stated, and false in its exponent).** For each `k` there are an analytic
near-identity `Psi_k` and a phase-free `T0_k` (Kepler-averaged inner motion, tide to order
`R^-k`) with `|Psi_k T Psi_k^{-1} - T0_k| <= C_k (a/S)^(k+1)`.

**Corrected claim (open).** Section 6:

> **`N_k` (far-leg normal form).** Fix level, `J`, masses, `d`. Let `K_ret` be the launches of
> Theorem A with bounded trip time and peak and transversal return. `F`: launch -> inbound
> crossing. For each `k >= 2` there are analytic `Psi_k` with `Psi_k - id = O(S^-3)` and `F0_k`,
> the time map of the averaged multipole tides `j <= k`, such that
> `|Psi_k F Psi_k^{-1} - F0_k| <= C_k S^-(k+1/2)` uniformly on `K_ret`, with the inner phase
> absent from `F0_k`. The exponent is sharp for each `k` at which multipole `k+1` has a nonzero
> secular part.
>
> **`N_k^C` (compact phase).** If the outer pericentre `p_o >= lambda a`, the same for `C` with
> remainder `(a/p_o)^(k+1)`, up to exponentially small terms; without `p_o >> a`, `C` does not
> factor through a phase-free map.
>
> **Domain.** `T` is defined only on an open subset of `K`.

The child's own status line is **reduced, ill-posed as stated, exponent wrong**. What it
actually establishes is the refutation of `(a/S)^(k+1)` on the far legs (sections 4-5), for
`j = 2, 3`. Everything else is an argument with a named `sorry` (sublemmas 1-3) or open
(sublemmas 1 and 4). The mechanical part of the remaining claim is the exponent/order arithmetic
of section 4, the finite rational moment algebra of the `.chem.py`, the equal-mass parameter
vanishing, and the pointwise order bounds. Every analytic, topological, cited or open piece is in
DROPPED.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder, with no `A06` (FTC/integration), no `A15` (symbolic trigonometry), no
wave-integral composition, no cited source, no unproved read-only join, no external analysis, and
no numerical evidence. A desired conclusion is never assumed as a hypothesis. A moment value or a
leg-length bound enters only as an explicit antecedent; its own derivation is dropped.

Legend. `CHECKED` = the carrying program proves the row in exactly this form (theorem named).
`CHECKABLE` = follows by the single named step from the stated antecedents using a current
chemlean construct (`show`, `exact`, `given`, rational arithmetic, order). `S` is a positive real.
An exponent `S^e` means `exp(e log S)`; every row with exponents is pure rational arithmetic on
the exponents, not a limit.

## Coverage of every case of the child's claim

| Case of the child | Eligible rows | Dropped pieces |
| --- | --- | --- |
| Original statement, multipole reading: keep `j <= k`, claimed `S^-(k+1)` | TMNF-01, 02, 03, 04, 05, 06, 07, 16 | TMNF-D01, D03, D04, D05 |
| Original statement, potential reading: keep potential `R^-k` | TMNF-08, 09, 10, 11 | TMNF-D05 |
| `k = 2` spin normal form (section 5) | TMNF-12, 15, 19, 20, 21 | TMNF-D02, D11, D12, D15 |
| Near-identity size vs oscillatory boundary (sections 1, 4) | TMNF-12, 13, 14, 15 | TMNF-D02, D11, D16 |
| Multipole `j = 2` (quadrupole) secular nonzero, order `S^-3/2` | TMNF-02, 19, 22 | TMNF-D09, D10, D05 |
| Multipole `j = 3` (octupole) secular nonzero, order `S^-5/2` | TMNF-03, 20, 21, 26 | TMNF-D09, D10 |
| Octupole not a rescaling of the quadrupole | TMNF-23 | TMNF-D09, D10 |
| Leg integral order `S^(3/2-m)` (section 4) | TMNF-17, 18 | TMNF-D12, D13 |
| Equal masses `lam = 0`, next term `j = 4`, order `S^-7/2` | TMNF-24, 25, 27 | TMNF-D05, D24 |
| `N_k`: existence, analyticity, uniformity, `C^1` in `K` | none | TMNF-D01, D02, D03, D04 |
| `N_k`: sharpness for every `k` (`j >= 4` secular nonzero) | TMNF-27 only, conditionally | TMNF-D05 |
| `N_k^C`: compact phase, `(a/p_o)^(k+1)` | TMNF-31 (form only) | TMNF-D06, D07, D18 |
| Domain and regularity of `T` | none | TMNF-D08, D17 |
| Energy `I` and `A` drift (`O(S^-3)`, `O(S^-3/2)`) | TMNF-28 (pointwise order only) | TMNF-D14, D15 |
| Outer elements vs `R_max` only | none | TMNF-D19 |

No case of the child is omitted: each has either eligible rows or a named dropped entry.

## Eligible micro-obligations

### (A) Multipole and truncation exponent arithmetic (section 4)

Every row is a finite rational equality or order on exponents. The contextual meaning — that the
multipole `j` torque weight is `R^-(j+1)` and a leg lasts of order `S^(3/2)` — is stated as an
antecedent only where used, and its derivation is D12/D13.

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| TMNF-01 | none | integer `j >= 2` | `3/2 - (j + 1) = -(j - 1/2) = -(2j - 1)/2` | collect the integer: `3/2 - j - 1 = 1/2 - j` | CHECKED `order_of_the_far_leg_effect_of_multipole_j` |
| TMNF-02 | TMNF-01 | `j = 2` | `3/2 - 3 = -3/2` | substitute `j = 2` in TMNF-01 | CHECKED `order_of_the_far_leg_effect_of_multipole_j` |
| TMNF-03 | TMNF-01 | `j = 3` | `3/2 - 4 = -5/2` | substitute `j = 3` | CHECKED `order_of_the_far_leg_effect_of_multipole_j` |
| TMNF-04 | TMNF-01 | `j = 4` | `3/2 - 5 = -7/2` | substitute `j = 4` | CHECKABLE (`show`) |
| TMNF-05 | none | integer `k >= 2` | `-(k + 1/2) = -(2k + 1)/2` | put `k + 1/2 = (2k+1)/2` over the common denominator | CHECKED `truncation_after_multipole_k_leaves_order_k_plus_half` |
| TMNF-06 | TMNF-05 | integer `k >= 2`, `S > 1` | `S^-(k+1/2) > S^-(k+1)` | `-(k+1/2) > -(k+1)`; `S^e` is strictly decreasing in `e` for `S > 1` | CHECKED `truncation_after_multipole_k_leaves_order_k_plus_half` |
| TMNF-07 | TMNF-05 | integer `k >= 2` | `(-(k+1/2)) - (-(k+1)) = 1/2` | subtraction of rationals | CHECKED `truncation_after_multipole_k_leaves_order_k_plus_half` |
| TMNF-08 | none | integer `k >= 2` | `-(k - 1/2) = -(2k - 1)/2` | put `k - 1/2 = (2k-1)/2` over the common denominator | CHECKABLE (`show`) |
| TMNF-09 | TMNF-08 | integer `k >= 2` | `(-(k-1/2)) - (-(k+1)) = 3/2` | `-(2k-1)/2 + (k+1) = (-2k+1+2k+2)/2` | CHECKABLE (`show`) |
| TMNF-10 | TMNF-01 | `k = 2` (potential reading: keep `R^-2`, no tide) | true exponent `3/2 - 3 = -3/2`, claimed `-(2+1) = -3`, and `-3/2 > -3` | substitute `k = 2`; compare rationals | CHECKABLE (`show`) |
| TMNF-11 | TMNF-01 | `k = 3` (potential reading: quadrupole kept) | true exponent `3/2 - 4 = -5/2`, claimed `-(3+1) = -4`, and `-5/2 > -4` | substitute `k = 3`; compare rationals | CHECKABLE (`show`) |
| TMNF-16 | TMNF-01 | `k = 2` (multipole reading: keep `j <= 2`, first omitted `j = 3`) | true exponent `3/2 - 4 = -5/2`, claimed `-(2+1) = -3`, and `(-5/2) - (-3) = 1/2 > 0` | substitute; compare rationals | CHECKABLE (`show`) |

### (B) Near-identity size against the retained drifts (sections 1, 4)

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| TMNF-12 | none | `S > 1` | `S^-3/2 > S^-3`, i.e. a drift of order `S^-3/2` cannot be hidden in `Psi - id = O(S^-3)` | `-3/2 > -3`; `S^e` decreases in `e` | CHECKABLE (`show`) |
| TMNF-13 | none | `S > 1` | `S^-5/2 > S^-3`, so an `S^-5/2` drift cannot be hidden in `O(S^-3)` | `-5/2 > -3` | CHECKABLE (`show`) |
| TMNF-14 | none | `S > 1` | `S^-3 < S^-5/2`, so the oscillatory boundary term is smaller than the octupole drift | `-3 < -5/2` | CHECKED `oscillatory_boundary_term_is_of_order_s_minus_3` |
| TMNF-15 | TMNF-14 | none | `(-5/2) - (-3) = 1/2 > 0` | subtraction of rationals | CHECKED `oscillatory_boundary_term_is_of_order_s_minus_3` |

### (C) Leg-integral order (section 4)

The lower bound `L_m >= (2S)^-m * (time in [S,2S])` and `time in [S,2S] >= S^(3/2)/sqrt(2 Gamma)`
are the hand joins of the dependency (D12); they enter only as antecedents of TMNF-17.

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| TMNF-17 | none | integer `m >= 3`, `S > 0`, `Gamma > 0` | `(2S)^-m * S^(3/2) / sqrt(2 Gamma) = 2^-m S^(3/2-m) / sqrt(2 Gamma)` | `(2S)^-m = 2^-m S^-m`; multiply the powers of `S` | CHECKABLE (`show`) |
| TMNF-18 | none | integer `m >= 3` | `3/2 - m <= -3/2 < 0` | `m >= 3` gives `3/2 - m <= -3/2`; compare to `0` | CHECKABLE (`show`) |

### (D) Exact rational moment algebra (section 4; the two spin means)

Rows speak only about the stated trigonometric polynomials and stated rational means. The moment
formula `<cos^a E sin^b E>` and the identification of the polynomials with the physical torque
are D10/D09.

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| TMNF-19 | none | `e = 3/5`; time weight `1 - e cos E`; the weighted `T2` coefficients are `108/625` on `1`, `-192/625` on `sin^2 E`, `516/625` on `cos^2 E`, and `0` on every odd monomial; `<1> = 1`, `<sin^2 E> = 1/2`, `<cos^2 E> = 1/2` | mean of `T2` is `108/625 - 96/625 + 258/625 = 54/125` | substitute the three nonzero means and add the rationals | CHECKED `quadrupole_mean_matches_the_secular_spin_rate` |
| TMNF-20 | none | `e = 3/5`; weighted `T3` coefficients `-432/3125` on `1`, `1344/3125` on `sin^2 E`, `-4896/3125` on `cos^2 E`, `1344/3125` on `cos^2 E sin^2 E`, `-48/125` on `cos^4 E`, `0` on odd monomials; means `1, 1/2, 1/2, 1/8, 3/8` respectively | mean of `T3` is `-432/3125 + 672/3125 - 2448/3125 + 168/3125 - 450/3125 = -498/625` | substitute the five means and add the rationals | CHECKED `octupole_secular_torque_does_not_vanish` |
| TMNF-21 | TMNF-20 | `mean(T3) = -498/625` | `mean(T3) != 0` | a nonzero rational is not zero | CHECKED `octupole_secular_torque_does_not_vanish` |
| TMNF-22 | none | `e = 3/5`, `N = (3/5, 4/5)` | `(5/2) e^2 N_x N_y = 54/125` | substitute and multiply rationals: `(5/2)(9/25)(12/25)` | CHECKED `quadrupole_mean_matches_the_secular_spin_rate` |
| TMNF-23 | TMNF-19, 20 | means at `N0 = (3/5,4/5)` are `(a2,a3) = (54/125, -498/625)`; at `N1 = (5/13,12/13)` they are `(b2,b3) = (54/169, 306/54925)` | `a2 b3 - a3 b2 = 1764504/6865625 != 0` | cross-multiply and add rationals | CHECKED `octupole_mean_is_not_a_multiple_of_the_quadrupole_mean` |

### (E) Equal-mass parameter and the octupole term (section 4)

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| TMNF-24 | none | inner mass shares `alpha, beta`, `lam = alpha - beta`, `alpha = beta` | `lam = 0` | substitute `alpha = beta` | CHECKABLE (`show`) |
| TMNF-25 | TMNF-24 | `lam = 0`, `T3` real | `lam * T3 / 2 = 0` | multiply by zero | CHECKABLE (`show`) |
| TMNF-26 | TMNF-21 | `lam != 0`, `mean(T3) = -498/625 != 0` | `lam * mean(T3) / 2 != 0` | a product of two nonzero rationals is nonzero | CHECKABLE (`show`) |
| TMNF-27 | TMNF-04 | multipole `j = 3` secular part vanishes; multipole `j = 4` has nonzero secular coefficient | the first nonzero far-leg correction is of order `S^(3/2-5) = S^-7/2` | substitute `j = 4` in TMNF-04 | CHECKABLE (`show`) |

### (F) Pointwise order bounds (drift orders)

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| TMNF-28 | none | `r >= 0`, `r <= r+`, `R >= S > 0` | `r^2 / R^3 <= r+^2 S^-3` | `r^2 <= r+^2` and `R^-3 <= S^-3`; multiply the two nonnegative inequalities | CHECKABLE (`show`) |

### (G) Form of the `(a/S)` and `(a/p_o)` remainders

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
| --- | --- | --- | --- | --- | --- |
| TMNF-29 | none | `0 < a < S`, integer `k >= 2` | `(a/S)^(k+1) = a^(k+1) S^-(k+1)` | distribute the power over the quotient | CHECKABLE (`show`) |
| TMNF-30 | none | `0 < a < p_o`, integer `k >= 2` | `(a/p_o)^(k+1) = a^(k+1) p_o^-(k+1)` | distribute the power over the quotient | CHECKABLE (`show`) |
| TMNF-31 | TMNF-30 | `0 < a < p_o`, `C_k > 0` | the `N_k^C` remainder is `C_k (a/p_o)^(k+1) = C_k a^(k+1) p_o^-(k+1)` | substitute TMNF-30 and collect | CHECKABLE (`show`) |

## What the rows cover, and what they do not

- **No row proves `N_k`, `N_k^C`, or the domain statement.** The existence of the analytic
  near-identity `Psi_k` and the phase-free `F0_k`, the `O(S^-3)` size of `Psi_k - id`, the uniform
  remainder `C_k S^-(k+1/2)`, the `C^1` dependence on `K`, the compact-phase factorisation and the
  open transversal domain are all dropped (TMNF-D01 to D08).
- **The rows are the finite arithmetic inside the refutation and its structure.** TMNF-01 to
  TMNF-11 are the exponent bookkeeping that shows `(a/S)^(k+1)` is too strong by `1/2` (multipole
  reading) or `3/2` (potential reading). TMNF-12 to TMNF-16 show the retained drifts exceed the
  allowed near-identity size and the oscillatory boundary. TMNF-17 and TMNF-18 are the leg-order
  substitution. TMNF-19 to TMNF-26 are the exact rational spin means and the equal-mass vanishing.
  TMNF-27 is the hexadecapole order, conditional on `j = 4` nonzero. TMNF-28 is a pointwise order.
  TMNF-29 to TMNF-31 are the shape of the two remainders.
- **No row decides whether a secular coefficient is nonzero for `j >= 4`.** Only `j = 2, 3` are
  checked, at one orbit each. Sharpness for all `k` is open (TMNF-D05).
- **No row is a closure.** The child, `M1` and `M` remain open; no strict closure is claimed.

## Dropped (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| TMNF-D01 | `N_k`: existence of analytic `Psi_k` and `F0_k`, `|Psi_k F Psi_k^{-1} - F0_k| <= C_k S^-(k+1/2)` (sublemma 1, `far_leg_normal_form_to_every_order`) | Neishtadt-type averaging over a leg of length `S^(3/2)`; external analysis (smoothness, compactness, change of variables, uniformity). Named `sorry`. |
| TMNF-D02 | `Psi_k - id = O(S^-3)`; the constants `C_Z` of Lemma AV | Lemma AV and its compactness constants are a hand join in the dependency (HAND JOIN 2); not computed, not proved by any program. |
| TMNF-D03 | `F0_k` is the time map of the averaged multipole tides and the inner phase is absent | structural/analytic identification of the reduced map; no finite algebraic step; part of TMNF-D01. |
| TMNF-D04 | `C^1` (indeed `C^k`) dependence of the normal form on `K_ret` | Gronwall, variational equations and the implicit-function theorem; external analysis (dependency hand join 4, named `c_k_bounds_...`). |
| TMNF-D05 | Sharpness of the exponent `S^-(k+1/2)` for every `k`; `nonzero secular coefficient of every multipole j >= 4` (sublemma 4) | open and unproved; requires a computation for each `j`, and the general nonvanishing is analysis. Only `j = 2, 3` are checked at one orbit (TMNF-19 to TMNF-23, 26). |
| TMNF-D06 | `compact_phase_is_not_removable_by_averaging`: the parabolic scattering map of the pair depends on the inner phase at order one | external analysis and an open statement; the child itself marks it an argument, not a refutation. Named `sorry`. |
| TMNF-D07 | `N_k^C`: hypothesis `p_o >= lambda a`, remainder `(a/p_o)^(k+1)`, exponentially small terms in `(p_o/a)^(3/2)` | exponential averaging over the compact phase; external analysis. Only the algebraic shape of the remainder survives (TMNF-31). |
| TMNF-D08 | `next_launch_map_regularity`: open domain of transversal next crossings with a stable label, `T` analytic there | topology/regularity of the return map; tangency and label-switch discontinuities; external analysis and a read join (`s2-transversal-exit-section`). Named `sorry`. |
| TMNF-D09 | The torque formula `s'/(3c) = T2/R^3 + lam T3/(2 R^4)` and the polynomials `T2, T3` as physical tides | read from note 105 section 1; a cited source and a read-only join. Only the rational mean of the stated polynomials survives (TMNF-19 to TMNF-23). |
| TMNF-D10 | The Kepler-period moment formula `<cos^a E sin^b E> = (a-1)!!(b-1)!!/(a+b)!!` for even `a,b`, zero otherwise | a definite-integral identity over `[0,2 pi)`; external analysis (integration of trigonometric polynomials). Taken only as explicit antecedent values in TMNF-19, 20. |
| TMNF-D11 | Lemma AV (averaging along the Kepler flow), the primitive `G`, `X_K G = f - f_bar`, the boundary term `[w G]` of order `S^-3` | hand join 3 of the dependency; existence of `G` and `C_Z` by compactness; external analysis. Enters only as the antecedent `S^-3 < S^-5/2` (TMNF-14). |
| TMNF-D12 | Theorem A and Lemma L of `m1o-reentry-same-pair-gap-floor` (the `|R'|` bound, `L_T <= C S^-3/2`, peak `M_T`, time in `[S,2S] >= S^(3/2)/sqrt(2 Gamma)`) | hand joins 1 of the dependency; external analysis (bootstrap, radial energy). Only the exponent substitution TMNF-17 survives. |
| TMNF-D13 | The orbit statement `L_m = integral R^-m dt` is of exact order `S^(3/2-m)` on the radial family | rests on TMNF-D12 (both bounds) and on the radial family of Theorem B; external analysis. |
| TMNF-D14 | The exact identities `I(t) - I(0) = W2(t) - W2(0) - integral grad_Y W2 . Y'` and `A' = (F x s + u x (q x F))/kappa` | fundamental theorem of calculus (A06) plus integration; external analysis. |
| TMNF-D15 | The orbit-level drifts `|I - I0| = O(S^-3)` and `|A - A0| = O(S^-3/2)` | obtained by integrating the rate identities (TMNF-D14); external analysis. Only the pointwise order TMNF-28 survives. |
| TMNF-D16 | Section 1 size argument: the inner phase advances by `(S/a)^(3/2)` per trip and a drift `eps` can be hidden in `Psi` if `|g| ~ eps` | structural/analytic reasoning about the phase; no finite algebraic step. |
| TMNF-D17 | Section 2: `T` is not continuous on all of `K`; `R' = 0` tangency; label switch | topology and the read join `s2-transversal-exit-section`; external analysis. |
| TMNF-D18 | Section 3: the compact phase reaches `R` of order `p_o`, independent of `S`; `C_inf` is the parabolic scattering map | external analysis and the open scattering picture; part of TMNF-D06. |
| TMNF-D19 | `T0_k` depends on the outer Kepler elements, not on `R_max` alone; two legs with equal `R_max` and different spin have different weights | structural/geometric claim with no given algebraic invariant; not a finite implication. |
| TMNF-D20 | Any route through `A06` (FTC/integration), `A15` (symbolic trigonometry), or wave-integral composition | explicitly ineligible by the round rule; the child's integration and trig moments cannot be replaced by them. |
| TMNF-D21 | Cited sources: Neishtadt normal forms, Arnold-Kozlov-Neishtadt ch. 5, Fejoz, Kozai-Lidov averaging | recalled, not read (the child marks them so); nothing here rests on them. |
| TMNF-D22 | Read-only joins: note 105, note 108, `s2-transversal-exit-section`, the `m1o-reentry-same-pair-gap-floor` hand joins 1-4 | unproved read-only joins and cited notes; ineligible by the rule. |
| TMNF-D23 | `m1o-equal-mass-octupole-vanishing`'s hexadecapole result and `m1o-no-summable-shortcut`'s divergence | not reopened; read joins/open results. The hexadecapole order is only conditional (TMNF-27). |
| TMNF-D24 | Any float, `Decimal`, grid or CSV run | numerical evidence only. The child states no float is used; no row uses one. |

## Boundary

This ledger is a mechanical decomposition of `m1o-trip-map-normal-form`, not a proof of it. It
does not construct `Psi_k` or `F0_k`, does not prove any averaging, regularity or compact-phase
statement, does not decide `j >= 4` secular nonvanishing, and does not close the child, `M1` or
`M`. Every eligible row is one exact implication over rationals or a scalar/geometric antecedent;
every piece that needs averaging, `C^1`/`C^k` estimates, topology, a cited source, a read join,
`A06`/`A15`/wave-integral composition, or numerical evidence is named in DROPPED. `--sorries` on
`m1o-trip-map-normal-form.chem.py` is unchanged by this ledger: the three named `sorry`s remain
`far_leg_normal_form_to_every_order`, `compact_phase_is_not_removable_by_averaging` and
`next_launch_map_regularity`. No strict closure is claimed.
