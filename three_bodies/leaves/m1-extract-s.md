# M1-EXTRACT-S: mechanical micro-ledger for node S (child of B)

Scope: node **S** of [LEAF_B.md](../../LEAF_B.md), "Keep the distance floor at every time"
(lines 36-38 and the S1/S2 rows of the table at 104-112), read under parent **B**.
This file is an extraction, not a proof and not a closure claim. It splits S into
elementary obligations, one proof step each, and lists every excluded piece with the
reason it is ineligible. No proof program was written. No existing file was edited. No
chemlean rule was added, weakened, or proposed. No self-declared strict closure.

Sources read for this extraction: `LEAF_B.md` (whole); `b4-x-integration-assemble-s.md`
(the directly linked assembly ledger for S, including its named sorries and J1-J6);
`b4-x-integration-s1-drift.md` and `b4-x-integration-s2-tail.md` (the two child outputs);
`s1-far-gaps-and-pair-identity.md`; `s2-jacobi-change-map.md`;
`s2-hysteresis-dwell-time.md`; `s2-validated-segment-floor.md`; the S rows of
`t1-hypothesis-ledger.md`; and the `STAY` / `NOHIT` definitions in
`the_end_state.chem.py`. Subtree H was not read and is not used. Sources quoted inside
those files (GMPS, Herman, notes 87/89/107/183/184, Chazy, McGehee, Fejoz, Pila-Wilkie)
were not read here and nothing below rests on them.

## 1. The exact remaining claim of S

`NOHIT(x, d)` is defined as: for all `t >= 0`, `r12(t), r13(t), r23(t) >= d`. Node S is
this predicate, with one `d` (`the_end_state.chem.py` lines 10-13;
`negative_energy_tree.chem.py` lines 10-14). Under the official total reading of
`what_is_left_is_open` the floor is a **conclusion**, not a hypothesis
(`b4-x-integration-assemble-s.md` sections 1 and 3).

Working claim extracted here:

> **S.** Let `x` be an exact start (rational masses, positions, velocities, centre of mass
> at rest), `d > 0`, `E < 0`, no positive-speed escape. Suppose every phase piece of the
> itinerary is admitted: the first piece is admitted by node A or is the initial compact
> state; every later boundary inherits admission from the preceding piece; and every
> infinite terminal piece is admitted. Then `r12, r13, r23 >= d` at every `t >= 0`.

This is the honest strip **A & S1 & S2 => S** of
`b4-x-integration-assemble-s.md` section 2, not the weaker `S1 & S2 => S`. The
admission hypotheses (node A, handover) are separate open pieces and are **dropped**
below; they are not assumed as a conclusion.

### Case coverage of S

| Case of S | How it is covered | Eligible rows |
| --- | --- | --- |
| Phase cover: every time is an excursion or a compact piece | definitional two-label split | S-01, S-05 |
| Pointwise assembly across the cover | case split at each t | S-02, S-03 |
| Admission cover: first piece, later boundaries | base = node A (dropped), step arithmetic | S-04 (arithmetic only) |
| Phase cover alone cannot replace the admission cover | finite count | S-06 |
| Excursion (S1): far gaps | conditional triangle/order algebra | S-10 to S-15 |
| Excursion (S1): inner gap through the launch margin | algebraic factorisation and order | S-16 to S-18 |
| Excursion (S1): loss, threshold, re-entry margin | scalar order | S-19 to S-21 |
| Compact/transfer (S2): spin-to-gap, Jacobi transfer | finite algebra | S-30 to S-35 |
| Compact (S2): transfer finiteness | mean-value arithmetic (MVT dropped) and counting | S-36, S-37 |
| Compact (S2): validated segment residue | polynomial identities and box order | S-38 to S-40 |
| Terminal piece: final leg or infinite tail | two-case split (content = S1/S2, dropped) | S-05 |

The cases together cover every time and every phase kind of S. They do **not** prove S:
the analytic/dynamical content that supplies the hypotheses of S-14 to S-21, S-31, S-36,
S-38 to S-40 is dropped in section 4.

## 2. Eligible obligations

Each row is one self-contained elementary implication. "Route" names the construct or the
existing checked theorem; a route is a way to check the obligation, not a claim that the
surrounding leaf is proved. Every hypothesis is an explicit antecedent of that row; no row
assumes its own conclusion.

### 2.1 Assembly logic and counting

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S-01 | At every `t >= 0` the itinerary has exactly one phase label: excursion `X` (a body is the far body beyond the section) or compact `C` (otherwise). | The phase sets satisfy `X union C = [0, inf)` and `X intersect C = empty`. | Case split on the defining predicate of the label. | finite model / `if` |
| S-02 | `I1 union I2 = [0, inf)`; for every `t` in `I1` all three gaps are `>= d`; for every `t` in `I2` all three gaps are `>= d`. | For every `t >= 0` all three gaps are `>= d`. | For arbitrary `t`, either `t` in `I1` or `t` in `I2`; apply the matching hypothesis. | `if` / case split |
| S-03 | `d > 0` and a gap `g >= d`. | `g > 0`. | Transitivity: `g >= d > 0`. | `show` (Lemma U) |
| S-04 | `a_1 = 1`; for every `n >= 1`, `a_n = 1` implies `a_{n+1} = 1`. | `a_n = 1` for every `n >= 1`. | Induction on `n` with base `a_1 = 1`. | `repeats` |
| S-05 | The last phase piece is infinite and its label is `X` or `C`. | It is covered by the S1 final-leg clause if `X`, or by the S2 infinite-tail clause if `C`; no third terminal kind exists. | Exhaustive two-case split on the label. | `if` / finite model |
| S-06 | `n >= 1`; `n` phase pieces each have a label in `{X,C}` and an admission bit in `{0,1}`; a floor is supplied at a time only if every admission bit up to that time is `1`. | Exactly `2^n (2^n - 1)` of the `2^n * 2^n` (phase, admission) words have a valid phase word but supply no floor; this count is positive. | Total words `4^n`; floor words `2^n` (one all-ones admission word per phase word); subtract. | `exact` / `show` (`2^n >= 2` for `n >= 1`) |

### 2.2 S1 excursion: far gaps (conditional on the radius data, which is dropped)

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S-10 | `m1 > 0`, `m2 > 0`, `M = m1+m2`, `q = x2-x1`, `Y = x3-(m1 x1+m2 x2)/M`, all componentwise. | `x3-x1 = Y+(m2/M)q`, `x3-x2 = Y-(m1/M)q`, and `0 < m1/M < 1`, `0 < m2/M < 1`. | Substitute `Y`, clear `M`, collect terms; divide the coefficient bounds by `M > 0`. | `show` (`jacobi_gap_to_body_one`, `jacobi_gap_to_body_two`, `coefficients_below_one`) |
| S-11 | `Y`, `q` in `R^2` or `R^3`, componentwise real. | `|Y|^2 |q|^2 - (Y.q)^2 = |Y x q|^2`. | Expand both sides as polynomials in the components and compare coefficients. | `show` (`lagrange_identity`, one component) |
| S-12 | `R = |Y|`, `r = |q|`, so `R^2=|Y|^2`, `r^2=|q|^2`, `R >= 0`, `r >= 0`; `|Y x q|^2 >= 0`; `|rY+Rq|^2 >= 0`; `|rY+Rq|^2 = 2Rr(Rr+Y.q)`. | `Y.q >= -Rr`. | If `Rr > 0`, divide the second nonnegative square by `2Rr` and combine with the first; if `Rr = 0` then `R = 0` or `r = 0`, hence `Y.q = 0 >= 0`. | `show` with `if R*r > 0` (`cauchy_schwarz_lower`) |
| S-13 | `R=|Y|`, `r=|q|`, `R >= 0`, `r >= 0`, `c >= 0`, `g=|Y+cq|` so `g >= 0`, `Y.q >= -Rr`, `g^2 = R^2+2c(Y.q)+c^2 r^2`. | `g >= R-cr`. | `g^2-(R-cr)^2 = 2c(Y.q+Rr) >= 0`; if `R-cr >= 0` compare squares, and if `R-cr < 0` the claim is immediate from `g >= 0`. | `show` with `if` (`reverse_triangle`) |
| S-14 | `0 <= r <= rmax`, `0 <= c <= 1`, `R >= rmax+d`; two far gaps `g+`, `g-` with `g+ >= R-cr` and `g- >= R-cr`. | Both far gaps are `>= d`. | `c r <= r <= rmax`, so `R-cr >= R-rmax >= d`. | `show` (`far_gap_bound`) |
| S-15 | `0 <= r <= rmax`, `c >= 0`, `R >= c rmax+d`; two far gaps `>= R-cr`. | Both far gaps are `>= d`. | `c r <= c rmax`, so `R-cr >= R-c rmax >= d`. | `show` (`far_gap_bound_sharp`) |

### 2.3 S1 excursion: inner gap through the launch margin

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S-16 | `kappa>0`, `a>0`, `p=a(1-e)`, `P=a(1+e)`, `J=|s|^2-2 kappa d+kappa d^2/a`, `|s|^2=kappa a(1-e^2)`. | `J=(kappa/a)(p-d)(P-d)`. | `(p-d)(P-d)=a^2(1-e^2)-2ad+d^2`; multiply by `kappa/a` and use `|s|^2`. | `show` (`J_factorisation`) |
| S-17 | `kappa>0`, `a>0`, `0 <= e < 1`, `d <= a`, `p=a(1-e)`, `P=a(1+e)`, `J=(kappa/a)(p-d)(P-d)`. | `0 <= P-d <= 2a`; `J >= 0` iff `p >= d`; and `J >= 0` implies `p-d >= J/(2 kappa)`. | `P-d = a(1+e)-d >= a-d >= 0` and `P-d <= 2a`; with `kappa/a > 0` the sign of `J` is the sign of `p-d`; then `J=(kappa/a)(p-d)(P-d) <= 2 kappa (p-d)` when `p-d >= 0`. | `show` (`J_sign_rule_and_J_peri`) |
| S-18 | `kappa>0`, `a>0`, `a0>0`, `2a eps=-kappa`, `2a0 eps0=-kappa`. | `kappa(a-a0)=2aa0(eps-eps0)`; if `a,a0 <= a_hi` and `|eps-eps0| <= deps` then `|a-a0| <= 2 a_hi^2 deps/kappa`. | Subtract the two identities and clear `a a0`; bound `a a0 <= a_hi^2` and divide by `kappa>0`. | `show` (`energy_to_axis`) |

Note: S-17 concludes a margin on the **osculating pericentre** `p`, not on the actual
gap `r`. The step `r >= p` is the dropped read join J-kepler (section 4, D6); S-17 alone
does not give `r >= d`.

### 2.4 S1 excursion: loss, threshold, re-entry margin

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S-19 | `Cs>=0`, `Ca>=0`, `smax>=0`, `kappa>0`, `0<d<=alo`, `0<y<=1`, `ds<=Cs y^3`, `da<=Ca y^3`, `Loss=2 smax ds+kappa d^2 da/alo^2`. | `Loss <= C_L y^3` with `C_L=2 smax Cs+kappa Ca`. | `2 smax ds <= 2 smax Cs y^3`; `d^2/alo^2 <= 1` gives `kappa d^2 da/alo^2 <= kappa da <= kappa Ca y^3`; add. | `show` (`loss_composition`) |
| S-20 | `CL>=0`, `j>0`, `S>0`, `y^3=1/S`, `Loss<=CL y^3`, `j S>=4 CL`, `j<=J0`, `J0-Loss<=J2`. | `Loss <= j/4` and `J2 >= 3j/4`. | `Loss <= CL/S <= (jS/4)/S = j/4`; then `J2 >= J0-Loss >= j-j/4 = 3j/4`. | `show` (`threshold_gives_the_quarter_margin`) |
| S-21 | `0 < y <= 1`. | `y^6 <= y^3`, `y^3 >= y^4`, `y^4 >= y^5`. | `y^3(1-y^3)>=0`, `y^3(1-y)>=0`, `y^4(1-y)>=0`. | `show` (`fractional_power_orders`) |

### 2.5 S2 compact/transfer: spin, Jacobi transfer, finiteness

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S-30 | `q`, `v` in `R^2` or `R^3`, `r=|q| > 0`, `|q x v|^2 <= r^2 |v|^2` (S-11 with `Y=q`). | `|q x v| <= r|v|`. | Both sides nonnegative; compare squares. | `show` (no square-root rule) |
| S-31 | `mu>0`, `K>0`, `r>=0`, `ell` real, `ell^2 <= 2 mu K r`, `|ell| >= sigma0 >= 0`. | `r >= sigma0^2/(2 mu K)`; if `sigma0>0` then `r>0`. | `sigma0^2 <= ell^2 <= 2 mu K r`; divide by `2 mu K > 0`. | `show` (division; the existing program's grid check is evidence only, not used) |
| S-32 | `mi,mj,mk>0`, `kappa=mi+mj`, `kappa'=mi+mk`, `M=mi+mj+mk`, `q=xj-xi`, `Y=xk-(mi xi+mj xj)/kappa`, `q'=xk-xi`, `Y'=xj-(mi xi+mk xk)/kappa'`. | `q'=Y+(mj/kappa)q` and `kappa kappa' Y'=mi M q-mk kappa Y`. | Substitute the definitions, clear `kappa` and `kappa kappa'`, expand and collect. | `show` (`q_prime_is_Y_plus_q_part`, `Y_prime_is_the_stated_combination`) |
| S-33 | `mi,mj,mk>0`, `a=mj/kappa`, `b=mi M/(kappa kappa')`, `c=mk/kappa'`, `A=[[a,1],[b,-c]]`. | `det A = -1`; `A` is invertible with rational entries. | `det A=-(ac+b)`; `ac+b=(mj mk+mi M)/(kappa kappa')=(kappa kappa')/(kappa kappa')=1`. | `show` (`the_determinant_is_minus_one`, `the_two_products_agree`) |
| S-34 | As S-32; `n=mi mj/kappa`, `f=kappa mk/M`, `n'=mi mk/kappa'`, `f'=kappa' mj/M`. | `n q^2+f Y^2 = n' q'^2+f' Y'^2`, equivalently `A^T W' A=W` entrywise with `W=diag(n,f)`, `W'=diag(n',f')`. | Substitute `q',Y'`, clear `kappa kappa'`, expand as a polynomial identity. | `show` (`the_metric_is_carried`, `the_weights_satisfy_the_matrix_identity`) |
| S-35 | As S-32, with `kappa=mi+mj`. | `kappa(xk-xj)=kappa Y-mi q`, so `r_jk=|Y-(mi/kappa)q|`. | Substitute `kappa Y=kappa xk-mi xi-mj xj` and `q=xj-xi`; collect. | `show` (`the_third_gap_formula`) |
| S-36 | `h>1`, `d>0`, `V>0`, `t1<t2`, `f(t1)<=0`, `f(t2)>=(h-1)d`, `f(t2)-f(t1)<=2V(t2-t1)`. | `t2-t1 >= (h-1)d/(2V)`. | `(h-1)d <= f(t2)-f(t1) <= 2V(t2-t1)`; divide by `2V>0`. | `show` + order |
| S-37 | `0<=z_1<z_2<...<z_N`, `z_{j+1}-z_j>=c>0`, `z_N<=T`. | `z_N>=z_1+(N-1)c` and `N<=1+T/c`. | Induction on `N` for the first; divide the second by `c>0`. | `repeats` + `show` (`separated_times_in_a_window_are_at_most_linear`; the existing grid check is evidence only) |

The mean-value step `f(t2)-f(t1) <= 2V(t2-t1)` from `|f'| <= 2V` is dropped (D9); S-36
takes that increment bound as an explicit hypothesis and proves only the arithmetic.

### 2.6 S2 compact: mechanical residue of the validated segment

These rows are exact algebra inside an otherwise-dropped analytic certificate. Proving
them does not supply the enclosure; the enclosure conclusions are dropped (D14).

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S-38 | `rho>0`, `N=|xi-xj|^2`, `c=rho^2 N-1`; declared rates `xi'=vi`, `xj'=vj`, `rho'=-rho^3 (xi-xj).(vi-vj)`. | `c'=-2 rho^2 ((xi-xj).(vi-vj)) c`. | Exact chain rule on `c=rho^2 N-1` with the declared rates; expand `N'=2(xi-xj).(vi-vj)`. | `show(change(c, rates) == displayed)` |
| S-39 | `c0=ep|w|^2-2|omega|^2+kappa`; declared rates `w'=omega`, `omega'=(ep/2)w+(1/2)w|w|^2 P`, `ep'=2 Re(conj(w omega) P)`. | `c0'=0` as a polynomial identity in `w`, `omega`, `ep`, `P`. | Exact chain rule with the declared rates; expand and cancel the `ep` and `|omega|^2` terms. | `show(change(c0, rates) == 0)` |
| S-40 | `n` in `{2,3}`; every coordinate of `y-x(t)` has absolute value `<= wD`; `|x_i(t)-x_j(t)| >= m=d+eta` with `eta>0`; `wD <= eta/4`. | `|y_i-y_j| >= d`. | `|(y-x)_i|^2 <= n wD^2 <= 4 wD^2`, so `|(y-x)_i| <= 2wD`; then `|gap(y)-gap(x)| <= 4wD <= eta`, hence `gap(y) >= m-eta = d`. | `show` (`3<4` gives `sqrt(n)<=2`) |

## 3. Why these are eligible

Every eligible row is one of: a finite Boolean/set case split (S-01 to S-06); a
polynomial identity in finitely many scalar unknowns (S-10 to S-18, S-30, S-32 to S-35,
S-38, S-39); or a scalar order/division/counting step with explicit rational or real
antecedents (S-03, S-19 to S-21, S-31, S-36, S-37, S-40). Each uses only:

* exact substitution and expansion (`show`),
* order on `R` with explicit sign hypotheses (`show`, `if`),
* induction or repeated counting (`repeats`),
* the exact chain rule `change` on declared rates (S-38, S-39), which
  `MECHANICAL-PROGRESS.md` records as an exact rational identity checker,
* a finite model over Boolean/phase words (S-01, S-02, S-05, S-06).

No eligible row needs A06 (definite integral / FTC2), A15 (symbolic trigonometry), a
wave-integral composition, a cited mathematical source, an unproved join made by reading,
external analysis, or numerical evidence. A physical ingredient appears only as an
explicit scalar antecedent of a self-contained implication: the spin/gap bound
`ell^2 <= 2 mu K r` (S-31), the drift bounds `ds`, `da` (S-19), the increment bound
`f(t2)-f(t1) <= 2V(t2-t1)` (S-36), the radius data `r <= rmax`, `R >= ...` (S-14, S-15).
Supplying those antecedents is exactly what the dropped pieces would do; none is asserted
as proved here.

## 4. Dropped pieces and why they are ineligible

### 4.1 S1 excursion: analytic core

* **D1. Tidal force/potential Taylor bounds** (`|T|<=C1 r/R^3`, `|T-T0|<=C2 r^2/R^4`,
  the second/third derivative bounds, the `int_0^1 (1-t) D^2F` remainder). Ineligible:
  Taylor's theorem with integral remainder needs a definite-integral certificate (A06),
  and the vector Taylor step is the read join J-taylor.
* **D2. Outer clock** (`Lambda>=1/2`, `|Lambda-1|<=26/S`, `v v' = Lambda d(1/R)/dt`,
  `I_2`, `I_3`, `I_4` bounds). Ineligible: requires FTC/integration (A06) and the read
  joins J-vec, J-ode.
* **D3. Energy drift** `eps(t)-eps(t0) = Psi*(t)-Psi*(t0) - int grad_Y Psi*.V dt` and
  `|a-a0| <= C_a S^-3`. Ineligible: definite integral/FTC (A06). Only the algebraic
  identity it feeds is kept as S-18.
* **D4. Spin upper bound** `ds <= C_s y^3` by integrating `|s'| <= C1 r^2/R^3`.
  Ineligible: FTC (A06) plus the norm reverse-triangle join. S-19 takes `ds <= Cs y^3`
  as an explicit hypothesis only.
* **D5. Averaging remainder H3 and Corollary C** (the `5/2` residual, zero-mean Kepler
  primitive `W`, mean tensor `Mbar`, `G(t)`). Ineligible: wave-integral composition and
  definite integrals (A06); it is also used only for the sharpness redirect, not for the
  floor.
* **D6. Kepler/osculating-ellipse facts** `r >= p = a(1-e)` and
  `|s|^2 = kappa a(1-e^2)`. Ineligible: textbook read join J-kepler, cited not proved.
  This is the missing link from S-17's pericentre margin to an actual-gap floor.
* **D7. Inner-separation bound** `r <= rmax` over the excursion. Ineligible: an unproved
  read-only input (energy / note 89). It appears only as the explicit hypothesis of
  S-14/S-15, never as a proved fact.
* **D8. Outer-distance bound** `R >= rmax+d` (or `R >= c rmax+d`) over the excursion.
  Ineligible: same read-only input; explicit hypothesis of S-14/S-15 only.
* **D9. Mean-value step** `f(t2)-f(t1) <= 2V(t2-t1)` from `|f'|<=2V`, and the Lipschitz
  bounds on the gaps. Ineligible: mean-value theorem (A13), an unproved analytic rule.
  S-36 keeps only the arithmetic that uses its output.
* **D10. Grazing band** `min_t J = 0`, the three-valued launch test, and the convergence
  J-conv of the band expansion. Ineligible: exact-equality certification (node P2/P3,
  open), series convergence, external analysis.
* **D11. Compact launch admission tests** T1/T2/T3 and the interval validation. Ineligible:
  validated-enclosure analysis; admission belongs to node A (D21).

### 4.2 S2 compact: open dynamical core

* **D12. All-time spin floor / `NB(d,S1)`** for the compact tail. Ineligible: open
  dynamical statement; the converse needs the unproved collision argument (CC); GMPS and
  the compactness/analyticity facts are cited. S2's floor on the infinite tail is not
  supplied by S-31 (which is only a sufficient one-step implication).
* **D13. `Q_II`, Statement P, the class-K barrier C3\*.** Ineligible: open statements;
  GMPS, Herman, Pila-Wilkie and the homographic/Euler classification are cited.
* **D14. Validated-segment enclosure** (Picard-Lindelof, Taylor remainder, mean-value
  form, interval Newton, Gronwall, real analyticity, KS regularisation). Ineligible:
  external analysis and ODE existence/uniqueness (A20-class), plus read joins J-AN,
  J-LIO. Its exact algebra residue S-38 to S-40 is kept, but no enclosure conclusion is.
* **D15. Exit section H-jump, transversality, D3, largest-gap continuity, the corner at
  a gap tie, the smooth sum-of-squares section.** Ineligible: limits/continuity and
  derivative analysis; H-jump for the labelled section is also a cited note-107 fact.
* **D16. Exit-margin Lipschitz constants** `L_E^2=2`, `L_f=60` and the box lemma
  `mu_low > Lip_j w => mu > 0`. Ineligible: the constants rest on a calculus `sorry`;
  the lemma needs derivative/mean-value analysis.
* **D17. Switch gate table** (12 of 195 gated levels) and note 107 mechanics.
  Ineligible: cited source and read-only join; the table is a finite sample, not a proof
  of the mechanism.
* **D18. Hysteresis band statement (iii)** at changes. Ineligible: read from note 107
  section 1 (join J2). Only the dwell arithmetic S-36 is kept.
* **D19. Jacobi-change extras** (scalar-to-vector polarisation, `L'=L`, singular-value
  formula, monotonicity of `sigma_1`, the `sigma_1 <= phi` mass-free bound). Ineligible:
  read joins and spectral/square-root analysis; the `phi` sharpness is from a float scan
  (evidence only). Only the polynomial identities S-32 to S-35 are kept.

### 4.3 Assembly and semantic pieces

* **D20. Base case = node A** (first far launch admission). Ineligible: node A is open
  (invariant-set membership, GMPS/Tarski/admission predicate, external). The compact
  start's automatic admission is definitional and already inside S-01.
* **D21. Handover / no-Zeno forward invariance** at every later boundary. Ineligible:
  a hand dynamical join (no accumulation of switch times), unproved. S-04 keeps only the
  Boolean induction; it does not supply the handover predicate.
* **D22. Terminal infinite-leg / infinite-tail content.** Ineligible: it reduces to D1-D8
  (S1 final leg) and D12 (S2 tail). Only the exhaustive case split is kept as S-05.
* **D23. Infimum step** (pointwise floor implies `inf >= d`). Ineligible: needs an
  infimum/completeness argument (hand join J4), not finite algebra.
* **D24. Official total reading / promise reading / `V_BAD` / t1 Lemma 4.** Ineligible:
  a semantic reading plus external analysis (the exact Euler hitting start). No floor
  arithmetic depends on it.
* **D25. H interface, turn margin `u*`, the 183 ungated levels, the S1-feed.** Ineligible:
  subtree-H dependencies and cited note-107 mechanics; H is not used here.
* **D26. Structural reduction** `NB` iff the orbit closure avoids the collision set
  (`r2-g3-s2-tail-floor-invariant` Prop 1). Ineligible: relies on compactness,
  analyticity, Sard and Liouville (external analysis/read joins).
* **D27. Obstruction audit states** (zero-spin nearest-pair state in the S2 region; the
  radial pair `q=(1,0)`, `v=(2,0)`). Exact arithmetic, but they are counterexamples to a
  certificate route, not proof steps of S. Dropped as out of scope.
* **D28. Numerical/sample evidence** (the grid checks of the spin-to-gap and separated-
  times statements, the 12/195 table, the float mass scan for `sigma_1`). Ineligible as
  proof: samples are evidence only; the eligible rows are the general implications.
* **D29. The whole-leaf theorems** `s1_gap_floor_theorem` and `s2_supplies_the_floor_on_
  every_compact_piece`. Ineligible as single obligations: they rest on D1-D19. They are
  decomposed above; they are not closed by this extraction.

## 5. What the extraction establishes, and what it does not

The eligible rows are the complete mechanical skeleton that current chemlean can check:
the phase/pointwise assembly (S-01 to S-06), the far-gap triangle algebra (S-10 to S-15),
the launch-margin/pericentre algebra (S-16 to S-21), the spin-to-gap and Jacobi transfer
algebra (S-30 to S-35), the dwell/count arithmetic (S-36, S-37), and the polynomial
constraint identities and box order inside the segment certificate (S-38 to S-40).

They do **not** prove S. Every row that would turn an algebra antecedent into the distance
floor is dropped: the radius data (D7, D8), the actual-gap link `r>=p` (D6), the drift
bounds (D3-D5), the all-time compact tail (D12), the base admission (D20) and the
handover (D21). D remains open. This extraction makes no strict-closure claim and adds no
`sorry`.
