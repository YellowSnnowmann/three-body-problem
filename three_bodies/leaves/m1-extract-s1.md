# M1-EXTRACT-S1: mechanical micro-ledger for node S1 (child of S)

Scope: node **S1** of [LEAF_B.md](../../LEAF_B.md), "Inner passages during an excursion",
read under parent **S** (S row at line 107: "An admitted exterior launch | Keep all gaps
>= d up to re-entry, or for the entire final leg. A spin value at one endpoint does not
suffice"). The direct dependency ledger is
[`b4-s1-excursions-parent-assembly.md`](b4-s1-excursions-parent-assembly.md), whose §2 is
the one-excursion parent theorem and whose §10 lists the joins no program checks. This
file is an extraction, not a proof and not a closure claim. It splits S1 into elementary
obligations, one proof step each, covers the case split of S1, and lists every excluded
piece with the reason it is ineligible. No proof program was written. No existing file was
edited. No chemlean rule was added, weakened, or proposed. No self-declared strict closure.

## Joins by reading, and sources

Sources read here: `LEAF_B.md` (whole); `m1-extract-s.md` (the parent-S extraction, for the
S1 rows S-10 to S-21); `b4-s1-excursions-parent-assembly.md` and its `.chem.py` (the direct
assembly ledger and the 18 theorems it checks); the seven S1 children
`s1-far-gaps-and-pair-identity.md`, `s1-escape-and-return-endpoint-hypotheses.md`,
`s1-spin-and-energy-drift-whole-excursion.md`,
`s1-tidal-force-and-potential-bounds-general.md`,
`s1-compact-launch-set-interval-validation.md`,
`s1-degenerate-torque-and-high-eccentricity.md`,
`s1-averaging-remainder-many-revolutions.md`, and the `S1` rows of
`m1-micro-inventory.md`. The notes and papers quoted inside those files (`notes/87`, `89`,
`16`, `41`, `108`, `18`, GMPS, Herman, Arnold-Kozlov-Neishtadt, Murray-Dermott) were **not
read here**; nothing below rests on them. Subtree H was not read and is not used.

Joins that no program checks, and that are therefore **dropped** rather than assumed below:
**J-set** (Newton in Jacobi variables `q'' = -kappa q/r^3 + T`, `Y'' + m_tot N/R^2 = U`);
**J-kepler** (the osculating ellipse gives `r >= p = a(1-e)`, `r <= Q = a(1+e)`,
`s^2 = kappa a(1-e^2)`); **J-vec** (the vector identities read as gaps
`x3-x1 = Y + l1 q`, `x3-x2 = Y - l2 q`); **J-ode** (the first-failure continuation);
**J-int** (any time integral); **instantiation** (chemlean does not link the unknowns of
different theorems, so calling a row with `s = abs(s)(t)`, `a = a(t)`, `R = abs(Y(t))` is
by reading). Each eligible row below is a conditional implication; composing the rows is
not mechanised.

## 1. The exact remaining claim of S1

Fix `d > 0`, exact masses `m1,m2,m3 > 0` (any body may be the far body), and the osculating
pair quantities `kappa = G(m1+m2)`, `q = x2-x1`, `r = abs(q)`, `Y`, `R = abs(Y)`,
`p = a(1-e)`, `Q = a(1+e)`, `s = q x u`, and the launch margin

```
J = s^2 - 2 kappa d + kappa d^2 / a = (kappa/a)(p-d)(Q-d).
```

**An admitted outbound launch at `t0`** (assembly §2, hypotheses A0-A3 and DR): the pair
`(1,2)` is nearest, `R(t0) = S`, `R'(t0) >= 0`, `R >= S` on `[t0,t1]` where `t1` is the
first return of `R` to `S` or `t1 = infinity`; `a(t0)` lies in a shrunk interval
`[a_lo+da, a_hi-da]` with `d <= a_lo < a_hi`; `e(t0) <= 1-eta`; `J(t0) >= j_l > 0`;
`S >= S_0`; and DR supplies `da, ds >= 0` with `abs(a(t)-a(t0)) <= da` and
`abs(abs(s)(t)-abs(s)(t0)) <= ds` on `[t0,t1]`, independent of the apogee.

Working claim extracted here, as the honest strip:

> **S1.** For every admitted outbound launch and every `t in [t0,t1]`, all three gaps are
> `>= d` and the pair `(1,2)` stays nearest; at a finite return, `J(t1) >= 3 j_l/4`
> (fresh admission); on a final leg (`t1 = infinity`), the same bounds hold for every
> `t >= t0` with strictly positive clearance, given the tail hypothesis TAIL.

S1 supplies **strictly positive** clearance only. The equality case `J_inf = 0` is node
P2/P3 (§7 of the assembly) and is outside S1. The grazing launch band is outside the
one-excursion method and is handed to node M. Under the strict closure rule S1 stays
**not closed**.

### Case coverage of S1

| Case of S1 | How it is covered | Eligible rows |
| --- | --- | --- |
| Inner gap `r >= d` on `[t0,t1]` | margin `p-d >= J/(2 kappa)` then `r >= p` | S1-01 to S1-10 (the `r >= p` link is dropped D3) |
| Far gaps `r13,r23 >= d` | Jacobi gaps, reverse triangle, section radius | S1-11 to S1-19 (vector/gap reading dropped D4-D5) |
| Pair `(1,2)` stays nearest | `r <= R/2` and the far gaps | S1-20 with S1-18, S1-19 (instantiation dropped D13) |
| Returning leg, `t1 < infinity` | `J(t1) >= 3 j_l/4`, fresh margin | S1-07 to S1-09 (closed endpoint = D12) |
| Final leg, `t1 = infinity` | tail loss and strict clearance | S1-23 with `j_l > Loss(t0)` (TAIL dropped D2) |
| CLEAR `j_l > Loss` | items 1-5 / item 6 apply | S1-21 plus the rows above |
| BAND `j_l <= Loss` | only `J(t1) <= 0`; no floor | S1-22; the case itself is dropped D10 |
| Equality `J_inf = 0` | zero margin, never strict | S1-24; the case is dropped D15 |
| Threshold branch `d <= a` | picks the pericentre factor | S1-02, S1-03, S1-26 |
| Threshold branch `d < a(1+e)` | `Q-d > 0` picks `p-d` | S1-25, S1-26 |
| Any of the three far-body choices | the row algebra is labelled and symmetric | S1-11 to S1-13 (relabelling = D13) |
| Element persistence `a, e, abs(h)` | only the scalar caps are mechanical | S1-05, S1-06 (full persistence dropped D6) |

The inner-phase phase of the pair enters only through its osculating `(a,e)`; the parallel
"outer" motion enters only through `R` and the drift losses. A spin bound at one endpoint is
not used: every inner-gap row is pointwise in `t`, and S1-07 propagates the endpoint margin
to all `t` using the explicit DR bounds. The cases together cover every time of the
excursion and both terminal kinds, but they do **not** prove S1: the links from the
mechanical conclusions to the actual gaps are dropped (D3, D4, D5).

## 2. Eligible obligations

Each row is one self-contained elementary implication. "Route" names the existing checked
theorem or the construct that checks it; a route is a way to check the obligation, not a
claim that the surrounding leaf is proved. Every hypothesis is an explicit antecedent of
that row; no row assumes its own conclusion. All inequalities are over the reals, and
`abs(.)` denotes absolute value or Euclidean norm.

### 2.1 Launch margin and the corrected threshold

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S1-01 | `kappa>0`, `a>0`; `J = s^2 - 2 kappa d + kappa d^2/a`; `s^2 = kappa a(1-e^2)`; `p=a(1-e)`, `Q=a(1+e)`. | `J = (kappa/a)(p-d)(Q-d)`. | Expand `(p-d)(Q-d) = a^2(1-e^2) - 2 a d + d^2`, then multiply by `kappa/a`. | `show` (`J_factorisation`) |
| S1-02 | `a>0`, `d>=0`, `d<=a`, `e>=0`; `Q=a(1+e)`. | `Q-d >= 0`. | `Q-d = (a-d) + a e >= 0`. | `show` (`apo_factor_nonneg_when_d_le_a`) |
| S1-03 | `kappa>0`, `a>0`, `0<=e<1`, `d<=a`; `J=(kappa/a)(p-d)(Q-d) >= 0`. | `p = a(1-e) >= d`. | `Q-d >= 0` by S1-02; if `Q-d>0` the sign of `J` is the sign of `p-d`; if `Q-d=0` then `e=0` and `d=a`, so `p=a=d`. | `show` with case split (`pericentre_floor_from_J`) |
| S1-04 | `kappa>0`, `a>0`, `d>=0`, `0<=e<1`, `p-d>=0`; `J=(kappa/a)(p-d)(Q-d)`. | `J <= 2 kappa (p-d)`. | `Q-d <= Q <= 2a`, so `J <= (kappa/a)(p-d)(2a) = 2 kappa (p-d)`. | `show` (`pericentre_margin_from_J`) |
| S1-05 | `kappa>0`, `a>0`, `0<d<=a`; `J = s^2 - 2 kappa d + kappa d^2/a >= 0`. | `s^2 >= kappa d`. | `s^2 >= 2 kappa d - kappa d^2/a = kappa d (2 - d/a) >= kappa d`, since `d/a <= 1`. | `show` (`spin_floor_from_J`) |
| S1-06 | `kappa>0`, `a>0`, `a_hi>0`, `0<d<=a<=a_hi`; `s^2 = kappa a(1-e^2)`, `s^2 >= kappa d`. | `1-e^2 >= d/a >= d/a_hi`. | Divide `kappa a(1-e^2) >= kappa d` by `kappa a>0`; then `a <= a_hi` with `d>=0`. | `show` (`eccentricity_cap_from_spin`) |

### 2.2 Drift degradation, given DR as an explicit antecedent

The hypotheses of S1-07 are exactly the scalar outputs of DR. DR itself is dropped (D1);
it enters only as the explicit antecedent of this self-contained implication. No desired
gap conclusion is assumed: S1-07 concludes only the degraded launch margin `J(t)`.

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S1-07 | `kappa>0`, `d>0`, `a_lo>0`, `ds>=0`, `s_max>=0`, `da>=0`, `s0>=0`, `s_t>=0`, `s0<=s_max`, `s_t<=s_max`, `s_t>=s0-ds`, `a0>=a_lo`, `a_t>=a_lo`, `a_t<=a0+da`. | `J(t) >= J(0) - Loss`, with `J(x)=s_x^2-2 kappa d + kappa d^2/a_x` and `Loss = 2 s_max ds + kappa d^2 da/a_lo^2`. | `s_t^2 >= (s0-ds)^2 >= s0^2 - 2 s_max ds`; `1/a_t >= 1/(a0+da) >= 1/a0 - da/a_lo^2`; add. | `show` (`margin_degrade_under_drift`) |
| S1-08 | `C_L>=0`, `j_l>0`, `T>0`, `Loss*T <= C_L`, `T*j_l >= 4 C_L`. | `Loss <= j_l/4`. | `Loss <= C_L/T <= (T j_l/4)/T = j_l/4`. | `show` (`loss_below_quarter_margin`) |
| S1-09 | `j_l>0`, `J0>=j_l`, `J_t>=J0-Loss`, `Loss<=j_l/4`. | `J_t >= 3 j_l/4`. | `J_t >= J0 - j_l/4 >= 3 j_l/4`. | `show` (`reentry_margin`) |
| S1-10 | `kappa>0`, `j_l>0`, `J_t>=3 j_l/4`, `2 kappa p_md >= J_t`. | `p_md >= 3 j_l/(8 kappa)`. | Divide by `2 kappa > 0`. | `show` (`inner_gap_floor_from_margin`) |

### 2.3 Far gaps and nearest pair

The rows are componentwise scalar algebra. The reading of the scalar components as the
physical vectors, and of the identities as gaps, is dropped (D4, D5).

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S1-11 | `M=m1+m2>0`; componentwise `Y_k = x_{3,k} - (m1 x_{1,k}+m2 x_{2,k})/M`, `q_k=x_{2,k}-x_{1,k}`. | `x_{3,k}-x_{1,k} = Y_k + (m2/M) q_k`. | Substitute `Y_k`, clear `M`, collect `x` terms. | `show` (`jacobi_gap_to_body_one`) |
| S1-12 | As S1-11. | `x_{3,k}-x_{2,k} = Y_k - (m1/M) q_k`. | Substitute `Y_k`, clear `M`, collect. | `show` (`jacobi_gap_to_body_two`) |
| S1-13 | `m1>0`, `m2>0`, `M=m1+m2`. | `0 < m1/M < 1` and `0 < m2/M < 1`. | Divide positive quantities; `M = m1+m2 > m1` and `> m2`. | `show` (`coefficients_below_one`) |
| S1-14 | `Y,q` have real components; `R^2 = Y.Y`, `r^2 = q.q`. | `R^2 r^2 - (Y.q)^2 >= 0`. | Expand as the sum of squares of the `2x2` minors `Y_i q_j - Y_j q_i`; every term is `>= 0`. | `show` (`lagrange_identity`) |
| S1-15 | `R=abs(Y)`, `r=abs(q)`; `abs(rY+Rq)^2 = 2 R r (R r + Y.q)`. | `2 R r (R r + Y.q) >= 0`. | The left side is a squared norm; expand `abs(rY+Rq)^2 = r^2 R^2 + 2 R r (Y.q) + R^2 r^2`. | `show` (`scaled_sum_square`) |
| S1-16 | `R>=0`, `r>=0`; `R^2 r^2 - (Y.q)^2 >= 0`; `2 R r (R r + Y.q) >= 0`. | `Y.q >= -R r`. | If `R r>0`, divide by `2Rr>0`; if `Rr=0`, then `R=0` or `r=0` and `(Y.q)^2 <= 0` forces `Y.q=0 = -Rr`. | `show` with case split (`cauchy_schwarz_lower`) |
| S1-17 | `R>=0`, `r>=0`, `c>=0`, `Y.q>=-R r`; `g^2 = R^2 + 2 c (Y.q) + c^2 r^2`. | `g^2 >= (R-cr)^2`. | `g^2-(R-cr)^2 = 2c(Y.q+Rr) >= 0`. | `show` (`reverse_triangle_from_cauchy_schwarz`) |
| S1-18 | `0<=c<1`, `0<=r<=r_max`, `c r_max + d <= R`, `d>0`. | `R-cr >= d`. | `c r <= c r_max`, so `R-cr >= R-c r_max >= d`. | `show` (`far_gap_bound`) |
| S1-19 | `2 a_hi + d <= S`, `R>=S`, `r<=2 a_hi`, `d>0`. | `R-r >= d`. | `R-r >= S - 2 a_hi >= d`. | `show` (`far_gaps_from_section`) |
| S1-20 | `2 r_max <= R`, `r<=r_max`, `r_max>=0`. | `r <= R/2`. | Divide `2 r_max <= R` by 2 and combine with `r<=r_max`. | `show` (`nearest_pair_from_section`) |

### 2.4 The case split, final leg, and equality interface

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S1-21 | `j_l>=0`, `Loss>=0`. | `j_l > Loss` or `j_l <= Loss`. | Total order on the reals. | `show` (`grazing_trichotomy`) |
| S1-22 | `j_l>=0`, `Loss>=0`, `j_l<=Loss`. | `j_l - Loss <= 0`. | Subtract `Loss`. | `show` (`band_has_no_strict_margin`) |
| S1-23 | `kappa>0`, `j_l>0`, `Loss>=0`, `J_t >= j_l - Loss`, `j_l > Loss`. | `J_t/(2 kappa) > 0`. | `J_t >= j_l - Loss > 0`; divide by `2 kappa > 0`. | `show` (`final_leg_positive_clearance`) |
| S1-24 | `kappa>0`. | `0/(2 kappa) = 0` and not `0/(2 kappa) > 0`. | Exact rational arithmetic; `2 kappa > 0`. | `show` (`equality_case_has_no_strict_margin`) |

### 2.5 Corrected-threshold refinements

| id | hypotheses | conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| S1-25 | `kappa>0`, `a>0`, `0<=e<1`, `d>0`, `p>=d`; `J=(kappa/a)(p-d)(Q-d)`. | `J >= 0`. | `Q >= p >= d`, so both factors are `>= 0` and `kappa/a>0`. | `show` (`pericentre_branch_converse`) |
| S1-26 | `kappa>0`, `a>0`, `0<=e<1`, `d>0`, `Q-d>0`; `J=(kappa/a)(p-d)(Q-d) >= 0`. | `p >= d`. | `kappa/a>0` and `Q-d>0`, so a nonnegative product forces `p-d>=0`. | `show` (`pericentre_branch_below_apocentre`) |

## 3. Why these are eligible

Every eligible row is one of: a polynomial identity in finitely many scalar unknowns
(S1-01, S1-11, S1-12, S1-14, S1-15, S1-17, S1-25, S1-26); a scalar order, division or
sign-case step with explicit rational or real antecedents (S1-02 to S1-10, S1-13, S1-16,
S1-18 to S1-24). Each uses only exact substitution and expansion (`show`), order on the
reals with explicit sign hypotheses, one finite case split, or exact rational arithmetic.
The parent assembly program checks exactly these rows: `uv run chemlean` reports
`ok (19 theorems; resting 19 on assumptions)` with no `sorry`. The far-gap rows are the
same checks in `s1-far-gaps-and-pair-identity.chem.py` (`ok, 19 theorems`, no `sorry`).

No eligible row needs A06 (definite integral / FTC2), A15 (symbolic trigonometry), a
wave-integral composition, a cited mathematical source, an unproved read-only join,
external analysis, or numerical evidence. A physical ingredient enters only as an explicit
scalar antecedent of a self-contained implication: the DR bounds `da, ds` (S1-07), the
section condition `2 a_hi + d <= S` (S1-19), the coefficient bound `c r_max + d <= R`
(S1-18), the threshold branch `d<=a` (S1-02 to S1-05), and the final-leg loss hypothesis
(S1-23). Supplying those antecedents is exactly what the dropped pieces would do; none is
asserted as proved here.

## 4. Dropped pieces and why they are ineligible

### 4.1 One-excursion analytic core

* **D1. DR, the one-excursion drift** (`abs(a-a0)<=da`, `abs(abs(s)-abs(s0))<=ds`,
  uniform in the apogee, with an exponent). Named `sorry` `drift_over_excursion`. Needs
  FTC/integration of `eps' = u.T` and `s' = q x T` against the tidal bounds (A06), the
  tidal theorem, and the first-failure continuation (J-ode). Ineligible: A06 plus external
  analysis. Only its scalar output is kept, as the explicit antecedent of S1-07.
* **D2. TAIL, the final-leg integrability** (`T_a(t)`, `T_s(t)` finite and `-> 0`, giving
  `Loss(t) -> 0`). Needs improper integrals/FTC (A06) and the escape-speed growth of P1.
  Ineligible: A06, external analysis, and node P. S1-23 takes `j_l > Loss(t0)` explicitly.
* **D3. J-kepler, the osculating-ellipse facts** `r >= p = a(1-e)`, `r <= Q = a(1+e)`,
  `s^2 = kappa a(1-e^2)`. Cited textbook read join, not proved. This is the missing link
  from S1-03/S1-04/S1-10 (a pericentre margin) to an actual gap `r >= d`, and from
  S1-18/S1-19 to `r <= 2 a_hi`. It is the central blocker of S1.
* **D4. J-set, Newton in Jacobi variables and the Jacobi gap vector formula.** Read join;
  only the componentwise algebra (S1-11 to S1-13) is eligible.
* **D5. J-vec, the vector reading.** That `abs(Y x q)^2` and `abs(rY+Rq)^2` are the named
  nonnegative unknowns, that `abs(Y+cq)` is the physical far gap, and that `Y, q` are the
  physical vectors. Read join and instantiation; only the scalar identities S1-14 to S1-17
  are eligible.
* **D6. J-ode and element persistence** (`a in [a_lo,a_hi]`, `e <= 1-eta/2`,
  `abs(h) <= 2 h_max` over the excursion). Needs a continuation/first-failure argument and
  time integrals of `abs(b')`, `abs(h')` (A06 and external analysis). Ineligible; only the
  scalar caps S1-05, S1-06 are kept.
* **D7. The tidal force and potential theorem** (Taylor with integral remainder,
  `D^2F`, `D^3F` norm bounds, Gegenbauer coefficients, the sympy series, 200000 float
  draws). Needs A06 (integral remainder), A15 (symbolic trigonometry), and external
  analysis. Ineligible. No eligible row uses its constants.
* **D8. Energy and spin drift over the whole excursion** (Theorems A and B, Lemma I with
  `I2`-`I5`, the escape/return speed drops, the square-root bound, Corollary C). Needs
  FTC/integrals (A06), Taylor steps, and hand read joins. Ineligible.
* **D9. The averaging remainder over many revolutions** (`Mbar`, the bounded primitive
  `W`, integration by parts, compactness of `K`, Arnold-Kozlov-Neishtadt). Needs a
  wave-integral composition, A06, A15 (trigonometric primitive), and external analysis
  (compactness/smoothness). Explicitly excluded. Ineligible.
* **D10. The grazing band and its next order** (no finite order closes the band; octupole
  order; exact equality `min J = 0`). Needs the cited note 87 expansion, continuity of
  `min B_k` in `d` (external analysis), and an exact-equality decision not shown. The band
  is not a case to drop: it remains open, with no floor supplied, and is handed to node M.
* **D11. The S1-margin route analytic core** (`s1-compact-launch-set-interval-validation`:
  the `fact_what_is_left` read-only facts on `R''`, the nearest gap `<= rho0`, `abs(u)<=vm`;
  the mean-value tidal bound J2; the integral bound `int dt/R^3 <= 4 v*/(K S)`; the drifts
  `Delta_s`, `Delta_eps`; the first-failure `t_f`/continuity argument). Ineligible:
  unproved read-only joins, A06, external analysis. It is an alternative sufficient route,
  not a case of S1; its scalar residue is subsumed by S1-19/S1-20.
* **D12. Closed-endpoint by continuity.** "Items 1-4 hold at `t1` by continuity" and "`t_f`
  is the end by continuity" need a continuity/limit argument. Ineligible: external
  analysis. The eligible rows give the open-interval statements; the closed endpoint at a
  finite return is dropped.

### 4.2 Interface, semantic, and out-of-scope pieces

* **D13. Theorem-to-quantity instantiation** (assembly §10 J6). chemlean does not link
  unknowns across theorems; identifying `s = abs(s)(t)`, `a = a(t)`, `R = abs(Y(t))`, the
  chosen far body, and the labelled pair is by reading. Dropped as an unproved read-only
  join. This is why the eligible rows form a conditional skeleton, not an assembled proof.
* **D14. Numerical and sample evidence** (the exact example of `s1-compact` §4, the DOP853
  float runs of `s1-averaging` §8, the 12/195 grid table, the 200000 random draws). A
  float run is a guess and not a proof; an exact sample shows a test is non-empty but is
  not a general implication. Ineligible as proof.
* **D15. The P2/P3 equality case** `J_inf = 0` (limiting periapse exactly `d`, radial speed
  at the critical value of note 16, future clearance of the binary). Outside S1; needs an
  equality certification and an exact source. Dropped. S1-24 only records that `J = 0`
  gives zero margin, never a strict one.
* **D16. S2's uniform launch margin** `j_*`, `a_lo`, `a_hi` at every re-entry. Outside S1;
  S1 produces at most `3 j_l/4`, strictly below `j_l`, so the encounter must restore it.
  Dropped as a node-S2/M obligation.
* **D17. The false `d <= 2a` variant and its counterexamples** (`a=1`, `e=1/2`,
  `d=3/2`; `a=1`, `e=1/2`, `d=7/4`). Exact rational refutations of a variant, not proof
  steps of S1. The claim is restricted to `d <= a`; recorded so the correction is not
  mistaken for a case of S1.
* **D18. Whole-leaf theorems** (`s1_gap_floor_theorem`, `admitted_launch_assembly`, the
  parent theorem §2 as one statement). Ineligible as single obligations: they rest on D1
  to D16. They are decomposed above and are not closed by this extraction.
* **D19. Hit, positive-speed escape, and zero-energy branches.** Not cases of S1 (S1 is an
  admitted exterior launch under the bounded/negative-energy branch B); they belong to
  nodes F, Q, P, O. Dropped as out of scope.

## 5. What the extraction establishes, and what it does not

The eligible rows are the complete mechanical skeleton of S1 that current chemlean can
check: the launch-margin factorisation and pericentre algebra (S1-01 to S1-06, S1-25,
S1-26), the drift degradation and re-entry margin arithmetic (S1-07 to S1-10), the
Jacobi/far-gap/reverse-triangle algebra (S1-11 to S1-19), the nearest-pair and section
bound (S1-20), and the CLEAR/BAND/final-leg/equality case split (S1-21 to S1-24).

They do **not** prove S1. Every row that would turn a mechanical antecedent into the
distance floor is dropped: the osculating-gap link `r >= p` and `r <= Q` (D3), the vector
reading of the gap identities (D4, D5), DR (D1), TAIL (D2), the closed endpoint (D12), the
instantiation (D13), the grazing band (D10), and the equality case (D15). S1 remains open
under the strict closure rule. This extraction makes no strict-closure claim, adds no
`sorry`, and does not edit any existing file.
