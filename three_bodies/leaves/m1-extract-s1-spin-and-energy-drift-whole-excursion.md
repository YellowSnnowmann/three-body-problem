# m1-extract-s1-spin-and-energy-drift-whole-excursion: mechanical micro-ledger

Date: 2026-12-14. This is the Extract step of the mechanical micro-ledger round for child
`s1-spin-and-energy-drift-whole-excursion` under parent **S1** in [`LEAF_B.md`](../../LEAF_B.md).
It is read-only: no existing leaf, program or ledger is edited, and no proof program is written.

Sources read for this extraction: `s1-spin-and-energy-drift-whole-excursion.md` (whole) and
`s1-spin-and-energy-drift-whole-excursion.chem.py` (whole); the directly linked parent ledger
[`m1-extract-s.md`](m1-extract-s.md); the child's verdict line in
[`b4-s1-excursions-parent-assembly.md`](b4-s1-excursions-parent-assembly.md); and the header of
[`b4-s1-excursions-repair-h3-remainder.md`](b4-s1-excursions-repair-h3-remainder.md), which
records the status of the child's H3 `sorry`. Notes 87, 18 and 41 are **quoted through** the
child and were not read here; nothing below rests on them. No A06, A15, wave-integral
composition, cited source, read-only join, external analysis or numerical evidence is used by
any eligible row. No self-declared strict closure.

## 1. The exact remaining claim of the child

The child leaf states, for the range `kappa >= 1/4`, `1/10 <= e0 <= 9/10`, `a0 = 1`,
`|h0| <= 4`, `S = R0 >= 10^12`, **no hypothesis on `v0 >= 0` and none on the outer energy**,
with `mu = 1 - kappa`, `A(t) = 15 mu |s0| e0^2 G(t)`:

* **Theorem A:** `|eps(t) - eps(0)| <= 270 S^{-3}` for all `t` on the excursion.
* **Theorem B:** `| |s(t)|^2 - |s0|^2 - A(t) | <= 10^5 S^{-5/2}` and
  `|s(t)| >= |s0| + (15/2) mu e0^2 G(t) - 3*10^5 S^{-5/2}`, two-sided, with
  `|G(t)| <= (33/20) S^{-3/2}`.
* **Corollary C:** the quartic `int P(z)(F + z F1) dz` differs from `A(t)` by `C S^{-5/2}`
  for every `v0` (hand, constant not tracked).

These rest on H1-H3 of note 87 and on Lemma I (outer integrals). The extraction treats every
analytic, integral or cited input as a dropped piece and keeps only the scalar algebra, order
and finite-case residues that current chemlean can check.

### Case coverage

| Case of the child's claim | How covered | Eligible rows |
| --- | --- | --- |
| `S >= 10^12`, `y = S^{-1/2}`, power conversions | substitution | S1D-01, S1D-02 |
| Outer motion, **no turn** | square identity, order, speed drop | S1D-06, S1D-07, S1D-08 |
| Outer motion, **turn and full return to S** | launch speed, return speed, `W` | S1D-09 to S1D-11 |
| Outer motion, **turn read before return** | order | S1D-12 |
| Outer integrals into the drift (I2) | division and order | S1D-13 |
| Variation of `R^{-3}` (I4) | monotone bound arithmetic | S1D-14 |
| Bootstrap keeps the element bounds | interval arithmetic | S1D-15 to S1D-19 |
| Theorem A constant `270 S^{-3}` | product and sum arithmetic | S1D-20, S1D-21 |
| Theorem B `|s|^2` remainder and `A` | products, squares, moments, coefficients | S1D-22 to S1D-28 |
| Theorem B `|s|^2` to `|s|`, two-sided | square-root identity and error arithmetic | S1D-29 to S1D-35 |
| Hit-decision algebra (`J`, `1/a`) | polynomial identities | S1D-36 to S1D-38 |
| Corollary C scalar cost residue | product and order arithmetic | S1D-39 to S1D-42 |
| Every `v0 >= 0`, every outer energy | rows are universally quantified in `unknown`s; the three outer cases cover the dynamics | all rows |

The three outer-motion cases cover every excursion: a strictly decreasing `v` from
`v0 >= 0` either never reaches zero, reaches zero once and returns to `S`, or is read at a time
before that return. The analytic justification of this trichotomy is dropped (D1, D4); the
eligible rows are the scalar arithmetic on each branch.

## 2. Eligible obligations

Legend: `y = S^{-1/2}` with `0 < y <= 10^{-6}` (so `1/S = y^2`, `S^{-3} = y^6`,
`S^{-5/2} = y^5`, `S^{-7/2} = y^7`). Every row is one self-contained implication; no row
assumes its own conclusion. "Step" names the single operation.

### 2.1 Notation, powers, smallness

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| S1D-01 | `y > 0`, `y^2 = 1/S`, `S > 0` | `S^{-1} = y^2`, `S^{-2} = y^4`, `S^{-3} = y^6`, `S^{-5/2} = y^5`, `S^{-7/2} = y^7` | substitute `1/S = y^2` and collect integer powers |
| S1D-02 | `0 < y <= 10^{-6}` | `52 y^4 <= (1/10) y^2`, `11 y^2 <= (1/50) y`, `26 y^2 <= 1/10` | factor the positive `y^2` or `y`, then use `y^2 <= 10^{-12}` and `y <= 10^{-6}` |

### 2.2 Lemma I: outer-motion scalar arithmetic

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| S1D-03 | `|Lambda - 1| <= 26/S`, `S >= 10^12` | `Lambda > 0` | from `Lambda >= 1 - 26/S` and `26/S <= 26*10^{-12} < 1` |
| S1D-04 | `|Lambda - 1| <= 26/S`, `Lambda >= 1 - 26/S`, `S >= 10^12` | `|1/Lambda - 1| <= 27/S` | `1/Lambda - 1 = (1-Lambda)/Lambda`, so the absolute value is at most `(26/S)/(1-26/S) <= 27/S` |
| S1D-05 | `leg_out <= 1/(3 S^3)`, `leg_in <= 1/(3 S^3)` | `leg_out + leg_in <= 2/(3 S^3)` | add the two order bounds |
| S1D-06 | `v_inf^2 >= v0^2 - 2 y^2 - 52 y^4` | `v0^2 - v_inf^2 <= 2 y^2 + 52 y^4` | subtract from both sides |
| S1D-07 | `W = v0 - v_inf`, `W >= 0`, `v0 >= 0`, `v_inf >= 0`, `W (v0 + v_inf) = v0^2 - v_inf^2`, `v0^2 - v_inf^2 <= 2 y^2 + 52 y^4` | `W v0 <= 2 y^2 + 52 y^4` | `W v0 <= W (v0 + v_inf)` because `W >= 0`, `v_inf >= 0`; then substitute |
| S1D-08 | `W >= 0`, `W <= v0`, `W v0 <= 2 y^2 + 52 y^4`, `0 < y <= 10^{-6}` | `W^2 <= (3y/2)^2` | `W^2 <= W v0`; `52 y^4 <= (1/10) y^2`; hence `W^2 <= 2.1 y^2 <= 2.25 y^2` |
| S1D-09 | `v0 >= 0`, `v0^2 <= 2 y^2 + 52 y^4`, `0 < y <= 10^{-6}` | `v0 <= (3/2) y` | `v0^2 <= 2.1 y^2 <= (3y/2)^2`; both sides nonnegative, compare squares |
| S1D-10 | `v0 >= 0`, `v_r >= 0`, `v_r^2 <= v0^2 + 104 y^4` | `v_r <= v0 + 11 y^2` | `(v0+11y^2)^2 - (v0^2+104y^4) = 22 v0 y^2 + 17 y^4 >= 0`; compare nonnegative squares |
| S1D-11 | `v0 <= (3/2) y`, `v_r <= v0 + 11 y^2`, `0 < y <= 10^{-6}` | `v0 + v_r <= (16/5) y` | `2 v0 + 11 y^2 <= 3 y + 11 y^2 <= 3.05 y <= 3.2 y` |
| S1D-12 | `W = v0 - v`, `v >= -v_r`, `v0 + v_r <= (16/5) y` | `W <= (16/5) y` | substitute `W` and add `v_r` to both sides |
| S1D-13 | `I2 (1 - 26 y^2) <= W`, `W <= (16/5) y`, `0 < y <= 10^{-6}` | `I2 <= (33/10) y` | `1 - 26 y^2 >= 99/100`, so `I2 <= (100/99)(16/5) y <= 3.3 y` |
| S1D-14 | `Rmax >= S > 0`, `TV = 2 (S^{-3} - Rmax^{-3})` | `TV <= 2 S^{-3}` | `Rmax^{-3} <= S^{-3}`, so the bracket is at most `S^{-3}` |

### 2.3 Bootstrap interval arithmetic

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| S1D-15 | `-4 <= h0 <= 4`, `-200 y^3 <= h - h0 <= 200 y^3`, `0 < y <= 10^{-6}` | `-4.001 <= h <= 4.001` | add the two intervals; `200 y^3 <= 0.001` |
| S1D-16 | `I3 <= (33/10) y^3`, `0 < y` | `7680 I3 <= 2.6*10^4 y^3` | `7680 * 33/10 = 25344 <= 26000`, multiply the bound by `7680` |
| S1D-17 | `|b - b0| <= 3*10^{-14}`, `1/10 <= |b0| <= 9/10`, `e = |b|`, `e0 = |b0|`, `e0 in [1/10, 9/10]` | `e in [0.0999, 0.9001]` | `|e - e0| <= |b - b0| <= 3*10^{-14} < 0.0001`; widen the interval by `0.0001` |
| S1D-18 | `I3 <= (33/10) y^3` | `240 I3 <= 800 y^3` | `240 * 33/10 = 792 <= 800` |
| S1D-19 | `2 a eps = -kappa`, `2 a0 eps0 = -kappa`, `a0 = 1`, `kappa >= 1/4`, `|eps - eps0| <= 800 y^3`, `0 < y <= 10^{-6}` | `|a - 1| <= 0.01` | `a = eps0/eps`, `eps0 <= -1/8`, `|eps| >= 1/8 - 800*10^{-18}`; so `|a-1| = |eps-eps0|/|eps| <= 6.5*10^{-15} < 0.01` |

### 2.4 Theorem A constant

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| S1D-20 | `|h| <= 5`, `I2 <= (33/10) y`, `S > 0`, `y^2 = 1/S` | `5 S^{-3} I2 <= (33/2) S^{-7/2}` | multiply the two bounds: `5 * 33/10 = 33/2`, and `S^{-3} y = S^{-7/2}` |
| S1D-21 | `I2 <= (33/10) y`, `0 < y <= 10^{-6}`, `y^2 = 1/S` | `64 S^{-3} + 300 (2/3 S^{-3}) + 1500 S^{-3} I2 <= 270 S^{-3}` | substitute `S^{-3} = y^6`; `1500 * 3.3 y^7 <= 0.005 y^6`; total `<= 264.005 y^6` |

### 2.5 Theorem B, the `|s|^2` estimate

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| S1D-22 | `Rf <= 2 |s0| * 19200 S^{-5/2}`, `|s0| <= 1` | `Rf <= 38400 S^{-5/2}` | `2 * 1 * 19200 = 38400`, multiply order |
| S1D-23 | `|s - s0| <= 160 S^{-3/2}` | `|s - s0|^2 <= 25600 S^{-3}` | square both sides; `160^2 = 25600` |
| S1D-24 | `0 <= mu <= 1`, `S >= 10^12`, `B1 <= 38400 S^{-5/2}`, `B2 <= 25600 S^{-3}`, `B3 <= 6*10^6 S^{-3}` | `B1 + B2 + B3 <= 10^5 S^{-5/2}` | `S^{-3} = y S^{-5/2}`, `y <= 10^{-6}`; `38400 + 0.0256 + 6.03 <= 10^5` |
| S1D-25 | `e0` real | `(1/2 + 2 e0^2) - (1 - e0^2)/2 = (5/2) e0^2` | expand and collect like terms |
| S1D-26 | `mu`, `s0`, `e0`, `G` real | `6 mu |s0| ((5/2) e0^2) G = 15 mu |s0| e0^2 G` | `6 * 5/2 = 15`, collect factors |
| S1D-27 | `|G| <= (1/2) I3`, `I3 <= (33/10) S^{-3/2}` | `|G| <= (33/20) S^{-3/2}` | `(1/2)(33/10) = 33/20`, multiply order |
| S1D-28 | `|A| <= 15 |s0| e0^2 |G|`, `|s0| <= 1`, `0 < e0 <= 9/10`, `|G| <= (33/20) S^{-3/2}` | `|A| <= 21 S^{-3/2}` | `15 * 1 * (81/100) * (33/20) = 20.0475 <= 21` |

### 2.6 Theorem B, from `|s|^2` to `|s|`

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| S1D-29 | `|x| <= |A| + |rho|`, `|A| <= 21 S^{-3/2}`, `|rho| <= 10^5 S^{-5/2}`, `S >= 10^12` | `|x| <= 22 S^{-3/2}` | `10^5 S^{-5/2} = 10^5 y^2 S^{-3/2} <= 10^{-7} S^{-3/2}`; `21 + 10^{-7} <= 22` |
| S1D-30 | `|s0| >= 0`, `|s0|^2 >= 19/400` | `|s0| >= 1/5` | `(1/5)^2 = 16/400 <= 19/400 <= |s0|^2`; both nonnegative, compare squares |
| S1D-31 | `|s0| >= 1/5`, `|x| <= 22 S^{-3/2}`, `S >= 10^12` | `|x| <= |s0|^2/2` | `|s0|^2/2 >= 1/50`; `22*10^{-18} <= 1/50` |
| S1D-32 | `s >= 0`, `s0 > 0`, `s^2 = s0^2 + x`, `|x| <= s0^2/2` | `s >= s0 + x/(2 s0) - x^2/(2 s0^3)` | let `c` be the right side and `t = x/s0^2`; `s^2 - c^2 = s0^2 t^2 (3/4 + t/2 - t^2/4) >= 0` for `|t| <= 1/2`. If `c <= 0` then `s >= 0 >= c`; otherwise compare nonnegative squares |
| S1D-33 | `A = 15 mu |s0| e0^2 G`, `s0 != 0` | `A/(2 |s0|) = (15/2) mu e0^2 G` | divide by `2|s0|` and substitute `15/2` |
| S1D-34 | `|rho| <= 10^5 S^{-5/2}`, `|s0| >= 1/5`, `|x| <= 22 S^{-3/2}`, `S >= 10^12` | `|rho|/(2|s0|) + x^2/(2|s0|^3) <= 3*10^5 S^{-5/2}` | `|rho|/(2|s0|) <= 2.5*10^5 y^5`; `x^2/(2|s0|^3) <= 30250 y^6 <= 0.031 y^5`; sum `<= 2.5004*10^5 y^5` |
| S1D-35 | `s >= s0 + x/(2 s0) - x^2/(2 s0^3)`, `x/(2 s0) = (15/2) mu e0^2 G + rho/(2 s0)`, `rho/(2 s0) - x^2/(2 s0^3) >= -3*10^5 S^{-5/2}` | `s >= s0 + (15/2) mu e0^2 G - 3*10^5 S^{-5/2}` | substitute the split of `x/(2s0)` and add the error bound |

### 2.7 Hit-decision algebra

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| S1D-36 | `kappa > 0`, `a > 0`, `0 <= e < 1`, `p = a(1-e)`, `P = a(1+e)`, `J = |s|^2 - 2 kappa d + kappa d^2/a`, `|s|^2 = kappa a (1-e^2)` | `J = (kappa/a)(p-d)(P-d)` | `(p-d)(P-d) = a^2(1-e^2) - 2 a d + d^2`; multiply by `kappa/a` and substitute `|s|^2` |
| S1D-37 | `a > 0`, `a0 = 1`, `J = |s|^2 - 2 kappa d + kappa d^2/a`, `J0 = |s0|^2 - 2 kappa d + kappa d^2/a0` | `J - J0 = (|s|^2 - |s0|^2) + kappa d^2 (1/a - 1)` | subtract and cancel the two `2 kappa d` terms |
| S1D-38 | `2 a eps = -kappa`, `2 a0 eps0 = -kappa`, `a0 = 1`, `|eps - eps0| <= 270 S^{-3}`, `kappa > 0` | `|1/a - 1/a0| <= 2*270 S^{-3}/kappa` | `1/a = -2 eps/kappa`, so `1/a - 1/a0 = -2(eps - eps0)/kappa`; take absolute values |

### 2.8 Corollary C: scalar cost residue only

These rows are the arithmetic that the hand Corollary C uses. The analytic comparison that
supplies their antecedents is dropped (D12-D13); no row below claims the quartic estimate.

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| S1D-39 | `|1/Lambda - 1| <= 27/S`, `|(N.i)(N.j)| <= 1/2`, `I3 <= (33/10) S^{-3/2}` | `|1/Lambda - 1| |(N.i)(N.j)| I3 <= 50 S^{-5/2}` | `27 * (1/2) * (33/10) = 44.55 <= 50` |
| S1D-40 | `v0 >= 0`, `W >= 0`, `0 <= w <= W`, `v0 W <= 5/S`, `W^2 <= 10.3/S` | `v0 w + w^2/2 <= 11/S` | `v0 w <= v0 W <= 5/S`; `w^2/2 <= W^2/2 <= 5.15/S`; add |
| S1D-41 | `v0 w + w^2/2 <= 11/S` | `(27/S)(v0 w + w^2/2) <= 300/S^2` | `27 * 11 = 297 <= 300` |
| S1D-42 | `W <= (16/5) S^{-1/2}` | `(1/2)(300 S^{-2}) W <= 500 S^{-5/2}` | `150 * 16/5 = 480 <= 500` |

## 3. Why these are eligible

Every row is one of: an exact polynomial or rational identity (S1D-01, S1D-06, S1D-10,
S1D-25, S1D-26, S1D-32, S1D-36, S1D-37, S1D-38); a scalar order or division step with
explicit real or rational antecedents (S1D-03 to S1D-05, S1D-07 to S1D-09, S1D-11 to S1D-24,
S1D-27 to S1D-31, S1D-33 to S1D-35, S1D-39 to S1D-42); or a finite case split supplied by
the three outer-motion branches. Each uses only `show`/`if` on `unknown`s, exact substitution
and expansion, order on `R` with explicit signs, and comparison of nonnegative squares. No
row needs `sqrt` of an unresolved quantity, a new proof rule, a definite integral (A06), a
trigonometric identity (A15), a wave-integral composition, a cited source, an unproved join,
external analysis or numerical evidence.

Physical facts appear only as **explicit scalar antecedents** of self-contained implications:
the `Lambda` bound, the branch square identities, the element ranges, the integral bounds
`I2`, `I3`, the remainder bounds `Rf`, `B1`-`B3`, and the error bound `|rho|`. Supplying those
antecedents is exactly what the dropped analytic pieces would do. None is asserted as proved.

## 4. Dropped pieces and why they are ineligible

* **D1. Outer equation and monotonicity.** `R'' = -Lambda/R^2`, `v' < 0`, `v` strictly
  decreasing, at most one turn. Ineligible: the Newtonian equations in Jacobi variables are a
  hand read join (J-ODE), and derivative-sign monotonicity is calculus, not finite algebra.
  Only the scalar `Lambda > 0` consequence is kept (S1D-03).
* **D2. Integral evaluation for I1.** `|v| dt = |dR|` and `int |v| dt/R^4 = int dR/R^4`
  with the leg value `1/(3S^3)`. Ineligible: change of variables plus FTC/definite integral
  (A06). Only the two-leg addition is kept (S1D-05).
* **D3. The energy identity and J2.** `d(v^2/2) = Lambda d(1/R)` and
  `|v^2 - v0^2 - 2(1/R - 1/S)| <= 104 S^{-2}`. Ineligible: read join J2 plus integration of
  `lambda d(1/R)` (A06). Only the rearranged consequences are kept (S1D-06, S1D-07).
* **D4. The dynamical trichotomy.** No turn / turn-and-return / turn-before-return as a
  consequence of `v' < 0` and the excursion definition. Ineligible: depends on D1 (ODE and
  monotonicity). The arithmetic of each branch is kept; the branch labels are not supplied.
* **D5. I3 and the `S^{-(k-2)} I2` bounds.** `I3, I4, I5 <= S^{-(k-2)} I2`. Ineligible:
  monotonicity of the integral over a time interval (A06). The scalar use of `I3` is kept as
  an explicit antecedent.
* **D6. I4 identification.** Total variation of `R^{-3}` equals `2(S^{-3} - Rmax^{-3})` from
  monotonicity on each leg. Ineligible: monotonicity/calculus. Only the final comparison is
  kept (S1D-14).
* **D7. Bootstrap first-failure argument.** The existence of `t*`, the edge contradiction and
  `t* = infinity`. Ineligible: continuity and intermediate value, plus the hand "first
  failure" join named in the leaf. Only the arithmetic that keeps the element bounds is kept
  (S1D-15 to S1D-19).
* **D8. Variational identities for energy.** `eps' = u.T` and
  `d/dt Psi* = u.T + grad_Y Psi* . V`. Ineligible: Newtonian equations and the vector chain
  rule, both hand read joins.
* **D9. The energy drift integral.** `eps(t) - eps(0) = Psi*(t) - Psi*(0) -
  int grad_Y Psi* . V dt` and `|eps - eps0| <= 64 S^{-3} + 300 int |V| dt/R^4`. Ineligible:
  definite integral/FTC (A06). Only the constant arithmetic is kept (S1D-20, S1D-21).
* **D10. The velocity decomposition.** `|V| <= |v| + |h|/R` from `V = vN + (h x N)/R`.
  Ineligible: unproved geometric read join; not finite scalar algebra.
* **D11. H1 and H2.** The force, potential and derivative bounds of note 87 section 2
  (`|U| <= 60/R^4`, `|Lambda-1| <= 26/S`, `|h'|, |s'|, |b'|, |eps'|`, `|Psi*| <= 32/R^3`,
  `|grad_Y Psi*| <= 300/R^4`). Ineligible: cited source (note 87), not re-derived here. They
  enter only as explicit antecedents.
* **D12. H3 averaging.** Replacing `q q^T` by its mean and by `M0`, replacing `W1` by parts,
  the `6 mu * 10^6 S^{-3}` remainder, the mean tensor `M0`, and `M' <= 10^4/R^3`. Ineligible:
  wave-integral composition and cited note 87 section 3 / note 18 sections 2-3 (not read).
  This is the child's named `sorry` `averaging_remainder_note_87_section_3`.
* **D13. `G(t)` as a wave integral and the coefficient identification.** The identity
  "what stays is `6 mu int s0 . ((M0 N) x N) dt/R^3 = A(t)`" and the `G` integral itself.
  Ineligible: wave-integral composition and the note 18 mean tensor. Only the scalar moment
  difference `(5/2)e0^2` and the coefficient `6*(5/2)=15` are kept (S1D-25, S1D-26).
* **D14. Corollary C.** The quartic `int P(z)(F + z F1) dz`, the comparison `1/R` against
  `P(w)`, `N - N0 - wD = O(1/S)`, the note 87 section 4 Taylor chain, and the endpoint
  matching. Ineligible: cited note 87 section 4 with constants not recomputed, hand Taylor
  steps, and wave-integral composition. This is the named `sorry`
  `quartic_equals_true_integral`. Only the isolated scalar cost arithmetic is kept
  (S1D-39 to S1D-42).
* **D15. Sign of `A` and the hit-follows argument.** Note 87 sections 7-8, including the
  claim that a negative `A` leads to a hit. Ineligible: cited source and external analysis;
  the leaf lists it as not claimed.
* **D16. Whole-excursion hit assembly.** `J(t) = J0 + A(t) + O(S^{-5/2})` and the
  positive-lower-bound/gap conclusion. Ineligible: it depends on the dropped drift cores
  (D9, D12, D14) and on an unproved bound relating `d`, `kappa` and `S`. Only the algebraic
  factorisation and the `1/a` difference are kept (S1D-36 to S1D-38).
* **D17. Kepler/osculating relation.** `|s|^2 = kappa a (1-e^2)` and the derived
  `|s0|^2 >= 19/400`. Ineligible: textbook read join (the parent ledger's D6). It appears
  only as an explicit antecedent in S1D-30 and S1D-36, never as a proved step.
* **D18. Outside the normalised range.** General masses, `e0` near the ends, `|h0|` large,
  and the `1/sqrt(1-e0^2)` degradation near `e0 = 1`. Ineligible: the leaf marks these as
  modified constants and a limit of the method; they need new analysis and are outside the
  stated range.
* **D19. Open sub-statements of section 7.** H3-audit (re-derive note 87 section 3),
  Corollary C constant recomputation, and the range extension. Ineligible: cited sources and
  new mathematical work; they are the child's open obligations, not mechanical steps.
* **D20. Whole-theorem statements.** Theorem A, Theorem B and Corollary C as single
  obligations. Ineligible as atomic rows: they rest on D1-D14. They are decomposed above and
  are not closed by this extraction.
* **D21. Numerical or evidence claims.** The float-free assertion, the specific constants
  `270`, `10^5`, `3*10^5` viewed as empirical numbers, and any grid or scan. Ineligible as
  proof: the eligible rows prove the constants as arithmetic given their scalar antecedents;
  no numerical evidence is used.

## 5. What the extraction establishes, and what it does not

The eligible rows are the complete mechanical skeleton current chemlean can check: the
power/smallness arithmetic (S1D-01, S1D-02), the outer-motion scalar residues (S1D-03 to
S1D-14), the bootstrap interval arithmetic (S1D-15 to S1D-19), the Theorem A constant
(S1D-20, S1D-21), the `|s|^2` remainder and moment arithmetic (S1D-22 to S1D-28), the
`|s|^2`-to-`|s|` square-root and error arithmetic (S1D-29 to S1D-35), the hit-decision
polynomial algebra (S1D-36 to S1D-38), and the Corollary C cost residue (S1D-39 to S1D-42).

They do **not** prove the child. Every row that would supply an analytic antecedent is
dropped: the outer ODE and integrals (D1-D6), the bootstrap continuity (D7), the energy
variational identities and integral (D8-D10), H1-H3 and the averaging remainder (D11-D13),
Corollary C (D14), the hit assembly (D15, D16) and the Kepler relation (D17). The child's two
named `sorry`s remain open, its Theorems A/B are not closed, and no strict-closure claim is
made. This extraction adds no `sorry` and edits no existing file.
