# m1-extract-h41-graph-transform-gap: mechanical micro-ledger for child h41 under H4

This is the Extract step of the mechanical micro-ledger round for child
**h41-graph-transform-gap** under parent **H4** of [`LEAF_B.md`](../../LEAF_B.md). It is
read-only with respect to the repository: this file is new, no existing leaf, program or ledger
is edited, and **no proof program is written**. It extracts only elementary obligations that
current chemlean can check as exact algebra, order, substitution or quotient/remainder steps.
Nothing here closes `h41`, `H41`, `H4` or `M1`, discharges a `sorry`, or proves a dynamical
fact. No row is a self-declared strict closure.

## Read basis

- [`h41-graph-transform-gap.md`](h41-graph-transform-gap.md): read in full. It states the
  corrected graph-transform theorem, the hand proofs of Lemma A and Lemma B, the iteration and
  the limit, the joins J1 to J7, and the constants.
- [`h41-graph-transform-gap.chem.py`](h41-graph-transform-gap.chem.py): read in full. It has six
  scalar theorems and one `sorry` function holding J1 to J7 by name. It proves no dynamical
  claim.
- [`r2-g2-graph-transform-d-dependent-constants.md`](r2-g2-graph-transform-d-dependent-constants.md),
  section 6 only: the directly linked dependency ledger for the corrections. **Read.** It
  records that h41's fixed-point constant `2C/kappa` reads `4C/kappa` once the `(1+300e)` factor
  is applied to the additive term, and that h41 section 6 has a `p^12` inconsistency.
- No note and no outside paper was read. Sources not read are marked in DROPPED.

**Joined by reading, not checked here.** The hypotheses A1 to A6, the whole-cylinder extension,
the Faa di Bruno formula, the Bell-number count, Arzela-Ascoli, the invariance equivalence, and
the change of basis. No program checks them; they are DROPPED below. A row may use the
conclusion of such a join only as an explicit antecedent of a one-step implication, never as a
hidden premise.

## The exact remaining claim of h41

From h41 section 1 (read). Coordinates `x = (lambda, T)` on the cylinder with `T = t/p^12`, and
`y in R^4`, `|y| <= 1`, `y = (y_s, y_u)`. The map is `x+ = F(x,y)`, `y+ = D(T) y + r(x,y)`.
The constants `C, kappa` do not depend on `d` or `p`. For `p <= p0` the simultaneous iteration
`h -> n(h)` started at `h = 0` stays in the `C^6` ball of radius `p^M`, converges uniformly and
geometrically to a `C^5` graph `h_inf` that solves the invariance equation, and

    ||h_inf||_{C^5} <= (2C/kappa) p^(N-5)      (corrected constant: 4C/kappa),

with `M >= 1`, `N >= M+6` fixed integers. In original coordinates the surface is within
`C p^(N-65)` of `z_*(t)` in `C^5`, so `J = N-65`, and `N >= max(M+7, J+65)`.

The load-bearing content is the composition factor (Lemma A), the inverse (Lemma B), the
one-step margins, the two invariant balls, the `C^0` contraction, and the exponent bookkeeping.
Every analytic, topological, sourced or numerical piece is named in DROPPED.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2 / any definite integral), `A15` (symbolic
trigonometry), wave-integral composition, a cited mathematical source, an unproved read-only
join, external analysis, or numerical evidence. An explicit hypothesis is never the desired
conclusion. No conclusion is weakened and no bound is widened.

Conventions. `p` is small and positive, `kappa, k > 0`, `C > 0`, `e >= 0`, and `q = p^M`,
`w = p^N`, `u = p^(N-5)`. chemlean has literal integer powers (`p**12`, `p**-60`) but no
symbolic exponent, so a symbolic exponent `p^N` is carried as a positive symbol with its
defining relation supplied as an antecedent. `CHECKED` means the exact statement is already a
theorem of the named program; `EXPRESSIBLE` means the same constructs can state it and the step
is finite, but no program for that row was written in this pass.

## Group A. Lemma A composition factor: scalar coefficients (h41 section 3)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H41-01 | `0 <= e`, `e <= 1/100` | `(1+e)^6 <= 1 + 7 e` | expand; `e^k <= e` for `2<=k<=6`, so the tail is `<= e(15/100+...)<e` | CHECKED `leading_factor_of_a_sixth_derivative` |
| H41-02 | `0 <= e`, `e <= 1/100` | `(1+e)^5 <= 107/100` | expand; substitute `e <= 1/100` in each power: `1.0510100501 <= 1.07` | EXPRESSIBLE (polynomial inequality with a linear bound) |
| H41-03 | none (exact rationals) | `7 + 203*(107/100) <= 300` | `203*107/100 = 21721/100 = 217.21`; add `7` | EXPRESSIBLE (exact rational arithmetic) |

H41-01 is the `j = k` term (`(1+e)^k`); H41-02 bounds the `j-1` unit factors; H41-03 is the
coefficient sum. The count `203` enters H41-03 only as a supplied integer constant; its Bell
number derivation is DROPPED (D-H41-02).

## Group B. Lemma B inverse: scalar bounds (h41 section 4)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H41-04 | `0 <= e`, `e <= 1/2` | `e/(1-e) <= 2e` | `e <= 1/2` gives `1-e >= 1/2`, so `1/(1-e) <= 2`; multiply by `e >= 0` | EXPRESSIBLE, Neumann-series step |
| H41-05 | `e >= 0`, `d >= 0`, `x >= 0`, `e < 1`, `x <= e*x + d` | `x <= d/(1-e)` | subtract `e*x`; divide by `1-e > 0` | EXPRESSIBLE, the difference step |

## Group C. The one-step factors and margins (h41 sections 4 to 5.2)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H41-06 | `0 < x`, `x < 1`, `D >= 1/(1-x)` | `1/D <= 1-x` | invert the positive inequality `D >= 1/(1-x)` | EXPRESSIBLE, `D_u^{-1}` entries |
| H41-07 | `0<p<=1`, `C>0`, `k>0`, `a<=1-k*p^5`, `b<=C*p^12` | `a+b <= 1 - k*p^5 + C*p^12` | add the two inequalities | EXPRESSIBLE, Leibniz margin |
| H41-08 | `0<p<=1`, `C>0`, `k>0`, `C*p^4 <= k/2` | `C*p^12 <= k*p^5/2` | `C p^12 = (C p^4) p^8 <= (k/2) p^8 <= (k/2) p^5` since `p<=1` | EXPRESSIBLE, absorb the `p^12` derivative terms |
| H41-09 | `0<p`, `C>0`, `k>0`, `C*p^4 <= k/2` | `C*p^9 <= k*p^5/2` | multiply `C p^4 <= k/2` by `p^5 > 0` | CHECKED `shear_term_is_half_the_contraction_margin` |
| H41-10 | `0<p<=1`, `C>0`, `k>0`, `C*p^4<=k/2`, `a<=1-k*p^5`, `b<=C*p^9` | `a+b <= 1 - k*p^5/2` | `b <= C p^9 <= k p^5/2` (H41-09); `a+b <= 1-kp^5+kp^5/2` | EXPRESSIBLE, the `(5.2)` factor |
| H41-11 | `p>0`, `q>0`, `k>0`, `C>0`, `C*p<=k/2`, `a<=1-k*p^5/2`, `w<=C*q*p^6` | `a*q + w <= q` | `w <= (k/2) q p^5`; `a q <= q - (k/2) q p^5` | CHECKED `ball_maps_into_itself` |
| H41-12 | `p>0`, `k>0`, `x>=0`, `a<=1-k*p^5/2`, `x<=a*x+e` | `(k*p^5/2)*x <= e` | subtract `a x`; `1-a >= k p^5/2` | CHECKED `fixed_point_is_small` |
| H41-13 | `p>0`, `k>0`, `e>=0`, `x>=0`, `(k*p^5/2)*x <= e` | `x <= 2*e/(k*p^5)` | multiply by `2/(k p^5) > 0` | EXPRESSIBLE, division |
| H41-14 | `p>0`, `k>0`, `K>0`, `u>0`, `x>=0`, `(k*p^5/2)*x <= K*p^5*u` | `x <= (2*K/k)*u` | multiply by `2/(k p^5)`; cancel `p^5` | EXPRESSIBLE, the `rho_*` size |
| H41-15 | `0<p<=1`, `K>0`, `k>0`, `N-5 >= M+1`, `(2*K/k)*p <= 1` | `(2*K/k)*p^(N-5) <= p^M` | `p^(N-5) <= p^(M+1)`; multiply; `((2K/k)p) p^M <= p^M` | EXPRESSIBLE, `rho_* <= p^M` threshold |
| H41-16 | `p>0`, `C>0`, `k>0`, `u>0`, `rho = (2*C/k)*u` | `(1 - k*p^5/2)*rho + C*p^5*u = rho` | substitute `(k p^5/2) rho = C p^5 u`; the two `p^5` terms cancel | EXPRESSIBLE, small-ball fixed point |

## Group D. The `C^0` contraction (h41 section 5.3)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H41-17 | `p>0`, `p<1`, `k>0`, `C>0`, `d>=0`, `a0<=1-k*p^5`, `b<=3*C*p^9`, `3*C*p^4<=k/2`, `dn<=(a0+b)*d` | `dn <= (1 - k*p^5/2)*d` | `a0+b <= 1-kp^5+3Cp^9 <= 1-kp^5/2` | CHECKED `one_step_difference_contracts` |
| H41-18 | `0<=q`, `q<=1`, `0<=p<=1`, `C>0`, `d>=0`, `A<=2*q`, `B<=2*C*p^9*d` | `A*B <= 4*C*p^9*d` | multiply; `q<=1` and `2*2=4` | EXPRESSIBLE, the cross term `\|Dg2\|\|phi1-phi2\|` |

## Group E. Exponent reading, limit bound and corrections (h41 sections 1 and 6)

| ID | Exact hypotheses | Exact conclusion | The one step | Route |
|---|---|---|---|---|
| H41-19 | `p>0`, `u>0` | `p^5 * (u * p^-60) = u * p^-55` | exponent addition; with `u = p^(N-10)` this is the `p^(N-5)` to `p^(N-65)` shift | CHECKED `distance_exponent_after_rescaling` |
| H41-20 | `N, J` integers, `N >= J+65` | `J <= N-65` | subtract `65` from both sides | EXPRESSIBLE, the `J = N-65` reading |
| H41-21 | `N, M` integers, `N >= M+6` | `N-5 >= M+1` | subtract `5`; `M+6-5 = M+1` | EXPRESSIBLE, `N-5 > M` |
| H41-22 | none (exact integers) | `65 = 5 + 60` | integer arithmetic | EXPRESSIBLE |
| H41-23 | `0 <= e`, `e <= 1/100` | `1 + 300*e <= 4` | `300 e <= 3` | EXPRESSIBLE, the additive factor |
| H41-24 | `C>0`, `k>0`, `u>0` | `(2*(2*C)/k)*u = (4*C/k)*u` | substitute `K = 2C` in H41-14; `2*2 = 4` | EXPRESSIBLE, the `2C/kappa -> 4C/kappa` correction |
| H41-25 | `0<=A`, `0<=B`, `A<=C1*p^N`, `B<=C2*p^12*rho` | `A+B <= C1*p^N + C2*p^12*rho` | add the two inequalities | EXPRESSIBLE, the `(5.1)` assembly |

## Coverage of every case of the child claim

| Case of the h41 claim | Eligible rows | Status of the case |
|---|---|---|
| Lemma A: the `1+300e` composition factor | H41-01, H41-02, H41-03 | coefficients eligible; the Faa di Bruno proof and the Bell count DROPPED (D-H41-01, D-H41-02, D-H41-03) |
| Lemma B: inverse derivative bounds and the difference estimate | H41-04, H41-05 | scalar cores eligible; existence, IFT and the derivative induction DROPPED (D-H41-04, D-H41-05) |
| Graph map `f_h = id + G_h`: bounds `(4.1)`, `(4.2)` | none | DROPPED in full, Faa di Bruno and mean value (D-H41-06) |
| "D times h" and `D_u^{-1}` margins | H41-06, H41-07, H41-08, H41-09 | scalar margins eligible; the Leibniz/Neumann derivative estimates DROPPED (D-H41-07) |
| `r` along the graph, `(5.1)` | H41-25 | final addition eligible; the integral representation DROPPED, `A06` (D-H41-08) |
| One-step factor `a <= 1 - k p^5/2` | H41-09, H41-10 | eligible |
| Big ball `B_{p^M}` invariant | H41-11 | eligible conditional on the symbolic exponent, DROPPED as J7 (D-H41-19) |
| Small ball `B_{rho_*}` invariant and `rho_* <= p^M` | H41-12, H41-13, H41-14, H41-15, H41-16, H41-24 | eligible |
| `C^0` contraction and cross term | H41-17, H41-18 | eligible |
| Uniform convergence and the `C^5` limit | none | DROPPED, Banach and Arzela-Ascoli (D-H41-09, D-H41-10) |
| Invariance equation and the graph | none | DROPPED, join J5 (D-H41-17) |
| Original coordinates and `J = N-65` | H41-19, H41-20, H41-21, H41-22 | exponent rows eligible; change of basis and `p^12` reading DROPPED (D-H41-11) |
| Constant correction `2C/kappa -> 4C/kappa` and `(1+300e)` | H41-23, H41-24 | eligible |
| Hypotheses A1 to A6 and joins J1 to J7 | none | DROPPED in full (D-H41-12 to D-H41-19) |

No case of the child claim is omitted: each scalar part has an eligible row and each analytic,
topological, sourced or read part is DROPPED.

## DROPPED (ineligible), with the exact reason

- **D-H41-01. Faa di Bruno's formula.** The derivative-of-composition expansion in Lemma A. Cited
  as a standard fact and used as a join (J1). Ineligible: cited mathematical source and unproved
  read-only join.
- **D-H41-02. The Bell-number count 203.** The count of splittings for each `k <= 6` is the Bell
  number, at most 203. A finite combinatorial enumeration read off the Faa di Bruno partition
  formula, not one algebraic step. Ineligible: cited source. Only its use as an integer constant
  in H41-03 survives.
- **D-H41-03. Lemma A's conclusion `||g o phi|| <= (1+300e)||g||`.** The composition-factor
  theorem itself. Ineligible: external analysis and join J1. Only the scalar coefficients
  H41-01 to H41-03 are eligible.
- **D-H41-04. Lemma B existence.** `psi = id + G` is a `C^6` diffeomorphism of `R^2` onto `R^2`,
  by a contraction (Banach) and the inverse function theorem; the higher-derivative induction.
  Ineligible: external analysis and join J2.
- **D-H41-05. Lemma B as a map theorem.** The estimate `|phi_1 - phi_2| <= (1/(1-e))|G_1-G_2|`
  and the `B_m` constants. Ineligible: external analysis. Only the scalar cores H41-04, H41-05
  are eligible.
- **D-H41-06. The graph-map bounds `(4.1)` and `(4.2)`.** `||D^m G_h|| <= C' p^9` by Faa di
  Bruno, and the Lipschitz bound `|G_h - G_{h'}| <= C p^9 |h-h'|` by the mean value theorem.
  Ineligible: external analysis, cited mean value theorem, and Faa di Bruno.
- **D-H41-07. Leibniz and derivative estimates.** The `D_s h_s` and `D_u^{-1}` derivative
  estimates (product rule on `C^6` norms, `D(D_u^{-1}) = -D_u^{-1}(D D_u)D_u^{-1}` and its
  higher orders). Ineligible: external analysis. Only the scalar margins H41-06 to H41-09 are
  eligible.
- **D-H41-08. The integral representation of `r` along the graph.**
  `r(x,h(x)) = r(x,0) + R(x)h(x)` with `R(x) = integral_0^1 d_y r(x,s h(x)) ds`, and
  `||R|| <= C'' p^12`. Ineligible: `A06` (a definite integral, FTC2).
- **D-H41-09. Convergence of the iterates.** The Banach fixed point, `h_{j+1} = n(h_j)`,
  `|h_{j+1}-h_j| <= lambda^j |h_1|`, uniform convergence to `h_inf`. Ineligible: external
  analysis (completeness and uniform convergence). The one-step contraction H41-17 is eligible;
  the passage to the limit is not.
- **D-H41-10. The `C^5` limit and invariance.** Arzela-Ascoli, the same-bound `C^5` limit, and
  `n(h_inf) = h_inf`. Ineligible: join J3 and cited topology.
- **D-H41-11. Original coordinates.** The matrix `P(t)` of the weighted eigenbasis, its bounded
  inverse and bounded `t`-derivatives (J4), the `p^-12` cost of each `t`-derivative, and the
  correction of h41 section 6 (the displayed `p^12` factor that the distance computation omits).
  Ineligible: join J4 and cited source; the reading is unresolved in the linked ledger. Only the
  exponent arithmetic H41-19 to H41-22 is eligible.
- **D-H41-12. Hypotheses A1 to A6.** The whole-cylinder extension, the `C p^9` bounds on `F`,
  the entries and `C p^12` derivatives of `D`, the `C^7` bound on `r`, the `p^N` size of `r(x,0)`,
  and `p <= p0`. Read from note 184 and taken as inputs (J2). Ineligible: cited source and
  unproved read-only join.
- **D-H41-13. Join J1.** The Faa di Bruno count bounding each composition. Ineligible: unproved
  read-only join.
- **D-H41-14. Join J2.** The hypotheses A1 to A6 as the content of notes 183 and 184. Ineligible:
  unproved read-only join and cited source.
- **D-H41-15. Join J3.** A `C^6`-bounded `C^0`-convergent sequence has a `C^5` limit with the
  same bound, and a solution of the fixed-point equations is an invariant graph. Ineligible:
  unproved read-only join and cited topology.
- **D-H41-16. Join J4.** The change from the weighted eigenbasis to original coordinates costs
  bounded factors uniformly in `d`. Ineligible: unproved read-only join.
- **D-H41-17. Join J5.** The invariant-graph equations are equivalent to invariance of the graph
  under the map. Ineligible: unproved read-only join.
- **D-H41-18. Join J6.** The `C^5` cost of the basis change is bounded uniformly in `d`.
  Ineligible: unproved read-only join.
- **D-H41-19. Join J7.** `p^N <= p^M p^6` for `p < 1` and integers `N >= M+6`. Named as a
  `sorry` in the program ("monotone powers, elementary, not run"). Ineligible as stated: an
  unproved read-only join. Only concrete literal-power instances (monotone powers with numeric
  exponents) are eligible; the symbolic implication is not extracted here.
- **D-H41-20. The "for any fixed J, M and N" reading.** The claim that a fixed `N` fixes the
  best `J`, that `N` is free in the note, and the choice `N >= max(M+7, J+65)`. This is a
  statement about the task and the note, not a scalar implication. Ineligible: external reading.
  The arithmetic part `N >= J+65 => J <= N-65` is eligible as H41-20.
- **D-H41-21. The remarks of h41 section 8.** No uniqueness, no normal hyperbolicity, no `C^6`
  regularity, no persistence beyond existence. These are not claimed and rest on external
  analysis; no row states them.
- **D-H41-22. Numerical evidence.** The figures `300` and `203`, and any table, grid or float
  run. No row uses numerical evidence; H41-03 is exact rational arithmetic on the supplied
  integer `203`, not a run.
- **D-H41-23. The prohibited round inputs.** `A06` (FTC2) is excluded and appears only in
  D-H41-08; `A15` (symbolic trigonometry) is not used by this leaf at all; no wave-integral
  composition and no external analysis appears in any eligible row.

## Boundary

This ledger is a mechanical decomposition, not a proof of `h41`. It proves no dynamical fact:
no invariant surface, no contraction in a function space, no regularity of a limit, and no
change of coordinates. It closes no node and decides no orbit. Every eligible row is one exact
implication, conditional on the dropped joins and hypotheses named above. `--sorries` on
`general_theorem.chem.py` is unchanged, and no strict closure is claimed.
