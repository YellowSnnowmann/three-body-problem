# m1-extract-s2: mechanical micro-ledger for child S2 under parent S

Scope: child **S2** ("Compact encounters and transfers") of parent **S** in
[LEAF_B.md](../../LEAF_B.md), row at line 108 and subtree at lines 36-38. This file is an
extraction, not a proof and not a closure claim. It splits S2 into elementary obligations,
one proof step each, covers every case of S2's claim, and lists every excluded piece with
the trigger that makes it ineligible. No proof program was written. No existing file was
edited. No chemlean rule was added, weakened, or proposed. No self-declared strict closure.

Sources read for this extraction: `LEAF_B.md` (whole); `b4-x-integration-s2-tail.md` (the
directly linked S2 dependency ledger, including its named sorries and the residual map
r35/r36/r37/r39/r41); `CORE-c5-s2tail.md` (the core statement S2 receives, sections 1 and
4); and `m1-extract-s.md` (the parent S extraction, whose S2 rows S-30 to S-40 are the
coarse version of rows below). No other leaf was opened; subtree H was not read and is not
used. Sources quoted inside those files (GMPS, Zhao, Fejoz, Herman, Moeckel, Pila-Wilkie,
Meyer, Chazy, McGehee, notes 107/183/184) were not read here and nothing below rests on
them.

Legend. **Eligible** = one self-contained implication whose proof step is a finite Boolean
case split, a substitution/expansion identity, an order/division step with explicit sign
antecedents, an induction/count, or exact integer quotient-remainder arithmetic. **Dropped**
= excluded from the eligible list; the reason is one of the task triggers (A06/FTC, A15,
wave-integral composition, cited source, unproved read-only join, external analysis,
numerical evidence) or an open question.

## 1. The exact remaining claim of S2

Under the S2 row of `LEAF_B.md` and section 1 of `CORE-c5-s2tail.md`:

> **S2.** Let `y` be either *(i)* the initial compact state at `t0 = 0`, or *(ii)* an inward
> crossing of the section at some `t0 > 0` that is admitted by the preceding S1 piece. Let
> `d > 0`. S2 must return a finite certificate of exactly one of:
> **(a)** there is a next launch time `t_L > t0`, every gap is `>= d` on `[t0, t_L]`, and the
> launch state is admitted (a valid certificate for the next launch); or
> **(b)** there is no launch time `> t0`, and `NB(d,S1)` holds: every gap is `>= d` and the
> far distance `R` is `<= S1` for all `t >= t0`.
> If the nearest pair at the next launch differs from the kept pair at `t0` (a transfer),
> the certificate for (a) is expressed in the Jacobi variables of the new pair.

Here `gmin` is the least of the three gaps, `R` is the far distance of the kept pair, and a
launch is an outward crossing of the section (`R > S1`). The admission of an inward
crossing is an **input hypothesis** (node A / S1 handover), not a conclusion of S2; its
content is dropped (D1). The all-time part (b) is `NB(d,S1)`, whose only known sufficient
route is a spin floor (D4).

### Case coverage of S2

| Case of S2 | How covered | Eligible rows |
| --- | --- | --- |
| Input (i): initial compact state | definitional base, no admission assumed | S2-01, S2-02 |
| Input (ii): admitted inward crossing | admission is an explicit input hypothesis | S2-01 (admission content dropped, D1) |
| Output (a): finite piece to a launch | existence split, interval cover, segment floor | S2-03, S2-04, S2-05, S2-06, S2-07, S2-08, S2-09, S2-26 |
| Output (a): gaps stay `> 0` (no collision) | order transitivity | S2-10 |
| Output (a): certificate validity | finite check list | S2-25 |
| Output (b): no launch, infinite tail | existence split, `R <= S1` from no launch, pointwise cover, conjunction | S2-03, S2-04, S2-20, S2-21, S2-22 |
| Sufficient route for (b): spin floor | Lagrange identity, energy bound, division, uniform mass bound | S2-11, S2-12, S2-13, S2-14 |
| Transfer: new pair, new Jacobi variables | definitions, determinant, metric, gap formula, bijection | S2-15, S2-16, S2-17, S2-18, S2-19 |
| Switch/tie bookkeeping on the tail | counting, definitional tie label | S2-23, S2-24 |
| Arithmetic fragment of the `P` route | integer quotient-remainder, finite evaluation | S2-27, S2-28, S2-29 |

The rows cover every time and every phase kind of S2 and both output branches. They do
**not** prove S2: the segment floors, the input admission, the all-time spin floor, the
transfer pair identity and the `P` linkage are dropped in section 5.

## 2. Eligible obligations

Each row is one self-contained elementary implication. Hypotheses are the exact
antecedents of that row; no row assumes its own conclusion. `deps` names rows used in the
step; `source` names where the statement comes from (checked by a program only where a
program is named).

### 2.1 Input and output bookkeeping

| id | exact hypotheses | exact conclusion | one proof step | deps | source |
| --- | --- | --- | --- | --- | --- |
| S2-01 | Every S2 input considered is (i) the initial compact state at `t0=0` or (ii) an inward crossing of the section at some `t0>0`; no third input kind is supplied. | The labels (i) and (ii) are exhaustive and mutually exclusive. | Exhaustive two-case split on the input kind. | none | `LEAF_B.md` row S2; `CORE-c5-s2tail` §1 |
| S2-02 | `t0=0` and `y` is the initial compact state; an S2 input is admitted if it is the initial compact state or a crossing admitted by the preceding piece. | The initial compact state carries admission bit `1`; no crossing admission is assumed. | Unfold the definition of admitted input (base clause). | none | `CORE-c5-s2tail` §1; `m1-extract-s` §1 |
| S2-03 | A launch time after `t0` is a time `t>t0` with `R(t)>S1`. | Exactly one of (L) there exists a launch time `t_L>t0`, (I) no launch time `>t0` exists. | Excluded middle on the existential statement `exists t>t0, R(t)>S1`. | none | `CORE-c5-s2tail` §1 |
| S2-04 | Case L: a launch time `t_L>t0` exists, and for the chosen `t_L` every gap is `>=d` on `[t0,t_L]` and the state at `t_L` is admitted. Case I: no launch time `>t0` exists, and `NB(d,S1)` holds on `[t0,inf)`. | S2's conclusion: case L returns a floor-to-next-launch certificate with an admitted launch state; case I returns the infinite-tail certificate. | Case split (S2-03); apply the matching hypothesis in each case. | S2-03 | `LEAF_B.md` row S2; `CORE-c5-s2tail` §1 |

### 2.2 Finite piece: interval cover, segment floor, no collision

The segment enclosures that supply the hypotheses of S2-06 and S2-09 are dropped (D2).
Only their exact algebra residue is kept.

| id | exact hypotheses | exact conclusion | one proof step | deps | source |
| --- | --- | --- | --- | --- | --- |
| S2-05 | `I_k=[a_k,b_k]` for `k=1..N`, `N>=1`; `a_1=t0`; `b_k=a_{k+1}` for `k=1..N-1`; `b_N=t_L`. | `t0=a_1<=b_1=a_2<=...<=b_N=t_L` and `union_k I_k = [t0,t_L]`. | Induction on `N`, telescoping the endpoint equalities. | none | interval chaining; parent S-02 pattern |
| S2-06 | `union_{k=1..N} I_k = [t0,t_L]`; for every `k` and every `t` in `I_k`, `gmin(t)>=d`. | For every `t` in `[t0,t_L]`, `gmin(t)>=d`. | For arbitrary `t` in `[t0,t_L]`, choose `k` with `t` in `I_k`; apply the piece hypothesis. | S2-05 | pointwise assembly; parent S-02 |
| S2-07 | `n` in `{2,3}`; `e` in `R^n`; `|e_i|<=wD` for `i=1..n`; `wD>=0`. | `|e|^2 = sum_i e_i^2 <= 4 wD^2`, hence `|e|<=2 wD`. | Each `e_i^2<=wD^2` and `n<=3<4`; sum and compare squares (`2wD>=0`). | none | `s2-validated-segment-floor` box residue; parent S-40 |
| S2-08 | `u=x_i-x_j`; `e=e_i-e_j`; `gap_x=|u|`; `gap_y=|u+e|`; `|e_i|<=2wD`; `|e_j|<=2wD`. | `|gap_y-gap_x| <= |e| <= |e_i|+|e_j| <= 4wD`. | Reverse triangle `||u+w|-|u||<=|w|`; then triangle `|e_i-e_j|<=|e_i|+|e_j|`. | S2-07 | box residue; parent S-40 |
| S2-09 | `gap_x>=d+eta`; `eta>0`; `wD<=eta/4`; `|gap_y-gap_x|<=4wD`. | `gap_y>=d`. | `gap_y >= gap_x-|gap_y-gap_x| >= d+eta-4wD >= d+eta-eta = d`. | S2-08 | box residue; parent S-40 |
| S2-10 | `d>0`; `g>=d`. | `g>0`. | Transitivity `g>=d>0`. | none | `LEAF_B.md` `NOHIT`; parent S-03 |

### 2.3 Sufficient route for the infinite tail: spin floor to gap floor

The scalar energy bound in S2-12 is an explicit antecedent; its derivation from the
physical energy split is dropped (D5). The all-time spin floor itself is dropped (D4).

| id | exact hypotheses | exact conclusion | one proof step | deps | source |
| --- | --- | --- | --- | --- | --- |
| S2-11 | `q`, `v` in `R^2` or `R^3`, componentwise real. | `|q|^2|v|^2-(q.v)^2 = |q x v|^2` (in `R^2`, `(q_1v_2-q_2v_1)^2`; in `R^3`, the sum of the squared minors). | Expand both sides as polynomials in the components and compare coefficients. | none | parent S-11; `s2-compact-tail-omega-limit` |
| S2-12 | `mu>0`; `r=|q|>0`; `K>0`; `(1/2)mu|v|^2<=K/r`; `ell=mu(q x v)`; `|q x v|^2<=r^2|v|^2`. | `ell^2<=2 mu K r`. | `ell^2=mu^2|q x v|^2 <= mu^2 r^2|v|^2 = mu r^2(mu|v|^2) <= mu r^2(2K/r) = 2 mu K r`. | S2-11 | `b4-x-integration-s2-tail` Lemma 1 |
| S2-13 | `mu>0`; `K>0`; `r>=0`; `sigma0>=0`; `ell^2>=sigma0^2`; `ell^2<=2 mu K r`; `d=sigma0^2/(2 mu K)`. | `r>=d`; if `sigma0>0` then `r>0`. | `sigma0^2<=ell^2<=2 mu K r`; divide by `2 mu K>0`. | S2-12 | `b4-x-integration-s2-tail` Lemma 1; parent S-31 |
| S2-14 | `0<mu<=mu_max`; `K>0`; `r>=0`; `d>0`; `ell^2>=2 mu_max K d`; `ell^2<=2 mu K r`. | `r>=d`. | `2 mu_max K d <= 2 mu K r <= 2 mu_max K r`; divide by `2 mu_max K>0`. | none | uniform floor across pair changes |

### 2.4 Transfer: the new Jacobi variables

These are exact polynomial identities and a linear bijection. The claim that the pair
actually changes, and which pair is nearest at the next launch, is the open pair-identity
input (D10); it is not assumed here.

| id | exact hypotheses | exact conclusion | one proof step | deps | source |
| --- | --- | --- | --- | --- | --- |
| S2-15 | `mi,mj,mk>0`; `kappa=mi+mj`; `kappa'=mi+mk`; `M=mi+mj+mk`; `q=xj-xi`; `Y=xk-(mi xi+mj xj)/kappa`; `q'=xk-xi`; `Y'=xj-(mi xi+mk xk)/kappa'`. | `q'=Y+(mj/kappa)q` and `kappa kappa' Y'=mi M q-mk kappa Y`. | Substitute the definitions, clear denominators `kappa` and `kappa kappa'`, expand and collect. | none | `s2-jacobi-change-map`; parent S-32 |
| S2-16 | As S2-15; `a=mj/kappa`; `b=mi M/(kappa kappa')`; `c=mk/kappa'`; `A=[[a,1],[b,-c]]`. | `a c+b=1`, `det A=-1`, and `A` is invertible over `Q`. | `a c+b=(mj mk+mi M)/(kappa kappa')=(kappa kappa')/(kappa kappa')=1`; `det A=-(a c+b)`. | S2-15 | parent S-33; `s2-jacobi-change-map` |
| S2-17 | As S2-15; `n=mi mj/kappa`; `f=kappa mk/M`; `n'=mi mk/kappa'`; `f'=kappa' mj/M`; `q,Y` arbitrary componentwise real vectors. | `n|q|^2+f|Y|^2 = n'|q'|^2+f'|Y'|^2`. | Substitute `q',Y'` (S2-15), expand; the cross term vanishes because `n'a-f'bc=0`, and the two diagonal coefficients are `n` and `f`. | S2-15, S2-16 | parent S-34; `s2-jacobi-change-map` |
| S2-18 | As S2-15. | `kappa(xk-xj)=kappa Y-mi q`, hence `r_jk=|xk-xj|=|Y-(mi/kappa)q|`. | Substitute `kappa Y=kappa xk-mi xi-mj xj` and `q=xj-xi`; collect. | none | parent S-35; `s2-jacobi-change-map` |
| S2-19 | `A` as S2-16 with `det A=-1`; `(q',Y')` any prescribed pair. | There is a unique `(q,Y)` with `q'=a q+Y` and `Y'=b q-c Y`; the transfer map is a bijection `R^2 x R^2 -> R^2 x R^2`. | Solve the `2 x 2` linear system with determinant `-1` (elimination). | S2-16 | `s2-jacobi-change-map` invertibility core |

### 2.5 Infinite compact tail: pointwise cover and switch arithmetic

The analytic switch-isolation lemma and the dwell transit length are dropped (D3, D6).
Only pointwise assembly, the definitional tie label and the counting arithmetic are kept.

| id | exact hypotheses | exact conclusion | one proof step | deps | source |
| --- | --- | --- | --- | --- | --- |
| S2-20 | `[t0,inf) subset union_n I_n`; for every `n` and every `t` in `I_n`, `gmin(t)>=d` and `R(t)<=S1`. | For every `t>=t0`, `gmin(t)>=d` and `R(t)<=S1` (`NB(d,S1)` on the tail). | For arbitrary `t>=t0`, choose `n` with `t` in `I_n`; apply both piece hypotheses. | none | pointwise cover; parent S-02 |
| S2-21 | A launch is a time `t>t0` with `R(t)>S1`; no launch time `>t0` exists. | `R(t)<=S1` for every `t>=t0`. | Contrapositive: `R(t)>S1` at some `t>=t0` would make `t` a launch, contradicting the hypothesis. | none | `CORE-c5-s2tail` §1 (`NB`) |
| S2-22 | For all `t>=t0`, `gmin(t)>=d`; for all `t>=t0`, `R(t)<=S1`. | `NB(d,S1)` holds on `[t0,inf)`, i.e. the conjunction `gmin>=d` and `R<=S1` at every `t`. | Conjunction introduction under a universal quantifier. | none | `b4-x-integration-s2-tail` §1 |
| S2-23 | `t0<=z_1<z_2<...<z_N<=T`; `z_{j+1}-z_j>=c>0` for `j=1..N-1`. | `z_N>=z_1+(N-1)c` and `N<=1+(T-t0)/c`. | Induction on `N` (telescoping the `N-1` separation bounds); divide by `c>0`. | none | parent S-37; `m2-infinite-switches-time` (count only) |
| S2-24 | `f=r_ab-r_ac`; label `A` if `f<0`, `B` if `f>0`, `T` if `f=0`; `f(t)=0` for every `t` in an interval `I`. | The label is `T` at every `t` in `I`; no isolated `A`-to-`B` switch occurs at a time interior to `I`. | Evaluate the defining three-way sign split at each `t` in `I`. | none | `b4-x-integration-s2-tail` §5 (tie case, definitional part) |

### 2.6 Certificate bookkeeping

| id | exact hypotheses | exact conclusion | one proof step | deps | source |
| --- | --- | --- | --- | --- | --- |
| S2-25 | A certificate `C` is a finite list of `m` atomic exact checks `c_1,...,c_m`, `m` in `N`. | `C` is accepted iff every `c_k` holds; validating `C` takes `m` exact operations, hence finitely many. | Induction on the list length `m`. | none | `LEAF_B.md` row S2 ("finite certificate") |
| S2-26 | The last interval of S2-05 is `I_N=[a_N,t_L]`; the certificate records the state at `t_L` and its admission bit. | The returned certificate names the state at the launch time `t_L`. | Substitute `b_N=t_L` in the last interval and read off the recorded endpoint state. | S2-05 | `LEAF_B.md` row S2 ("for the next launch") |

### 2.7 Finite arithmetic fragment of the `P` route

These rows are exact integer arithmetic. They do **not** reach S2(b) without the cited
homographic equivalence and `C3*`, both dropped (D8, D9); they are returned as eligible
arithmetic, not as a proof of any S2 case.

| id | exact hypotheses | exact conclusion | one proof step | deps | source |
| --- | --- | --- | --- | --- | --- |
| S2-27 | `p(x)=a_n x^n+...+a_0` with `a_n!=0` and all `a_i` integers; `r,s` coprime integers, `s>0`; `p(r/s)=0`. | `s` divides `a_n` and `r` divides `a_0`. | Multiply by `s^n`: `a_n r^n+...+a_0 s^n=0`; reduce mod `s` (coprimality gives `s|a_n`) and mod `r` (gives `r|a_0`). | none | `b4-x-integration-s2-tail` §7; rational-root theorem |
| S2-28 | `p` as S2-27; `C={r/s : s|a_n, r|a_0, gcd(r,s)=1, s>0}` finite; `p(c)!=0` for every `c` in `C`. | `p` has no rational root. | Every rational root lies in `C` (S2-27); the finite set `C` contains none. | S2-27 | `b4-x-integration-s2-tail` §7 |
| S2-29 | `p_1=3x^5+8x^4+7x^3-10x^2-11x-4`, `p_2=3x^5+7x^4+5x^3-11x^2-13x-5`, `p_3=4x^5+9x^4+6x^3-9x^2-12x-5`. | None of `p_1,p_2,p_3` has a rational root. | Exact rational evaluation on the candidate sets `C_1` (12 values), `C_2` (8), `C_3` (12); every value is nonzero (for example `p_1(1)=-7`, `p_2(1)=-14`, `p_3(1)=-7`). | S2-28 | `b4-x-integration-s2-tail` §7; masses `(1,2,3)` |

## 3. Why these are eligible

Every eligible row is one of:

* a finite Boolean/set case split or pointwise assembly (S2-01, S2-03, S2-04, S2-06,
  S2-20, S2-22, S2-24);
* an interval chain or induction/count (S2-05, S2-23, S2-25);
* a polynomial identity in finitely many scalar unknowns (S2-11, S2-15, S2-17, S2-18)
  or a determinant/linear-system fact (S2-16, S2-19);
* a scalar order, division or squaring step with explicit sign antecedents (S2-07,
  S2-08, S2-09, S2-10, S2-12, S2-13, S2-14, S2-21, S2-26);
* exact integer quotient-remainder arithmetic and finite evaluation (S2-27, S2-28,
  S2-29).

No row needs A06 (definite integral/FTC), A15 (symbolic trigonometry), a wave-integral
composition, a cited mathematical source, an unproved join made by reading, external
analysis, or numerical evidence. Physical content appears only as an explicit scalar
antecedent of a self-contained implication: the energy bound `(1/2)mu|v|^2<=K/r` (S2-12),
the box width `wD` and reference floor `d+eta` (S2-07 to S2-09), the separation `c` and
switch times (S2-23), and the spin floor data `sigma0`, `mu_max` (S2-13, S2-14). Supplying
those antecedents is exactly what the dropped pieces would do; none is asserted as proved
here. No row assumes its own conclusion: S2-06 and S2-20 take **segment** floors as
hypotheses only to assemble them, and the segment floors themselves are dropped (D2).

## 4. Dropped pieces and why they are ineligible

### 4.1 Input, dynamics and the tail

* **D1. Admission of an inward crossing** (node A / S1 handover). Ineligible: open
  admission predicate; the crossing's admission is an input hypothesis, not a conclusion.
  S2-01/S2-02 keep only the input dichotomy and the definitional base case.
* **D2. Validated finite-flow enclosure** (Picard-Lindelof, Taylor remainder, interval
  Newton, Gronwall, real analyticity, KS regularisation) that would supply the per-segment
  gap floors `gap_x>=d+eta`. Ineligible: ODE existence/uniqueness and validated analysis
  (external analysis, A20-class). Only the box residue S2-07 to S2-09 is kept.
* **D3. Analytic switch isolation** (J-AN: a nonzero real-analytic `f=r_ab-r_ac` has
  finitely many zeros on a compact window; corrected Lemma 3). Ineligible: external
  analysis and an unproved read-only join. Only the definitional tie row S2-24 is kept.
* **D4. The all-time spin floor** `|ell_P(t)|>=sigma0>0` for every compact tail, equivalently
  `NB(d,S1)` (sorry `the_spin_floor_for_all_time_is_open`). Ineligible: open dynamical
  statement; this is the hard core of S2(b). S2-12 to S2-14 show only that a floor would
  suffice.
* **D5. Energy split** `E=E_pair+K_out+U_int`, `K_out>=0`, hence
  `(1/2)mu|v|^2<=K/r`. Ineligible: physical decomposition and unproved read join; S2-12
  takes the scalar bound as an explicit hypothesis only.
* **D6. Hysteresis dwell transit length** `c=(h-1)d/V` and the Lipschitz/mean-value
  increment bounds. Ineligible: read from `m2-infinite-switches-time` plus the mean-value
  theorem (external analysis). Only the counting arithmetic S2-23 is kept.
* **D7. Converse reduction `(CC)`** (a zero-spin nearest pair at gap `>=d` forces a
  collision) and the claimed equivalence "spin floor iff `NB`". Ineligible: open, named
  sorry `the_converse_reduction_needs_the_collision_argument`; also the equivalence is
  false at the inequality level. Not needed for the sufficient route kept above.
* **D8. `Q_II`, kind-O emptiness in Case II.** Ineligible: open; cited GMPS, Zhao, Fejoz,
  Herman (quoted only, not read).
* **D9. Statement `P`, `C3*`, the class-K pivot, CK-fat/CK-thin.** Ineligible: open; cited
  homographic classification and Moeckel's conjecture. Only the arithmetic fragment
  S2-27 to S2-29 is kept; it reaches S2(b) only through these dropped links.
* **D10. Pair identity at the next launch (ID, B5 L4) and the `S1` margin feed (J-B45).**
  Ineligible: open/unchecked read joins. S2-19 shows only that the Jacobi transfer is an
  invertible linear map, not that a particular pair is nearest.
* **D11. Exit-section H-jump, transversality bound D3, largest-gap continuity, the corner
  at a gap tie (J-TOL).** Ineligible: limits/continuity/derivative analysis and a
  read-only join.

### 4.2 Certificate machinery, refutations and sources

* **D12. Exit-margin Lipschitz constants** `L_E^2=2`, `L_f=60`, and the box lemma
  `mu_low>Lip_j w => mu>0`. Ineligible: the constants rest on a calculus `sorry`; the lemma
  needs derivative/mean-value analysis.
* **D13. Switch gate table (183 ungated levels) and note-107 mechanics, including the
  `(Sw)` retirement proviso.** Ineligible: cited note-107 and an unchecked read join.
* **D14. Infimum/compactness/Liouville package** (pointwise floor implies `inf>=d`; orbit
  closure avoids the collision set; Theorem R; Sard). Ineligible: external analysis and
  read joins.
* **D15. Jacobi-change extras** (scalar-to-vector polarisation, `L'=L`, singular-value
  formula, monotonicity of `sigma_1`, the `sigma_1<=phi` mass-free bound, `phi` sharpness
  from a float scan). Ineligible: read joins, spectral analysis and numerical evidence.
  Only the algebraic identities S2-15 to S2-19 are kept.
* **D16. Zero-spin counterexamples** (`q=(1,0)`, `v=(2,0)`; the exact zero-nearest-spin
  state in the region). Exact arithmetic, but they are obstruction states, not proof steps
  of S2; out of scope.
* **D17. Universality of the certificate over every rational `y` of the fate (T2/T3).**
  Ineligible: a `Pi_1`/`Pi_2` quantification over all rational starts, ineffective and
  open; belongs to parent T.
* **D18. Whole-leaf theorems** (`s2_supplies_the_floor_on_every_compact_piece`,
  `the_spin_floor_for_all_time_is_open`, `statement_P_is_open`, the S2 assembly). They rest
  on D1 to D17 and are not closed by this extraction.
* **D19. A06/FTC.** Any derivation of the energy drift, spin variation, or averaged
  remainder by a definite integral. Not used by any eligible row; no integral appears in
  S2's claim.
* **D20. A15/symbolic trigonometry.** Any angle parametrisation, spin orientation, or
  polar-band computation. Not used by any eligible row.
* **D21. Wave-integral composition.** The averaged torque/corollary C of the H subtree.
  Not used here; subtree H is not read.
* **D22. Cited sources.** GMPS (arXiv 2207.14351), Zhao, Fejoz, Herman, Moeckel,
  Pila-Wilkie, Meyer, Chazy, McGehee; notes 107, 183, 184. Quoted only, not read; nothing
  eligible rests on them.
* **D23. Numerical or float evidence.** The float run of `x0` to `t=10^5`, the 12/195
  table, the grid checks of the spin-to-gap and separated-times statements, and the float
  mass scan for `sigma_1`. Evidence only; no float enters this ledger. The exact integer
  evaluations of S2-29 are arithmetic, not numerical evidence.
* **D24. Parent assembly `S1 & S2 => S`, `DR` on the launch, and the S1 drift feed.**
  Ineligible here: parent S obligations, out of scope for the S2 extraction.

## 5. What the extraction establishes, and what it does not

The eligible rows are the complete mechanical skeleton available to current chemlean: the
input/output case cover (S2-01 to S2-04), interval chaining and box-perturbation floor
algebra (S2-05 to S2-10), the spin-to-gap division and its uniform-mass version (S2-11 to
S2-14), the Jacobi transfer identities and invertibility (S2-15 to S2-19), the pointwise
infinite cover, the definitional `R<=S1` step, the switch count and the tie label (S2-20 to
S2-24), finite certificate bookkeeping (S2-25, S2-26), and the rational-root arithmetic
fragment (S2-27 to S2-29).

They do **not** prove S2. Every row that would turn an algebra antecedent into a floor is
dropped: the input admission (D1), the segment enclosures (D2), the all-time spin floor
(D4), the energy split (D5), the analytic switch isolation (D3), the pair identity at the
next launch (D10), and the `P`/`C3*` linkage (D9). S2 remains open, so S and D remain open.
This extraction makes no strict-closure claim, adds no `sorry`, writes no proof program,
and edits no existing file.
