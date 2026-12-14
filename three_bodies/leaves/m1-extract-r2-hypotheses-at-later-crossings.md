# m1-extract-r2-hypotheses-at-later-crossings: mechanical micro-ledger for child r2 under parent R

Date: 2026-12-14. Read-only extraction. This file writes no proof program, edits no existing
file, and closes no node. It splits the exact remaining mechanical content of child
[`r2-hypotheses-at-later-crossings`](r2-hypotheses-at-later-crossings.md) under parent **R**
("force a return or already have a global radius bound", [`LEAF_B.md`](../../LEAF_B.md) row R,
line 109) into elementary obligations with one proof step each, and it names every piece that is
not eligible and why. Nothing here is a self-declared strict closure.

## Read basis

- [`r2-hypotheses-at-later-crossings.md`](r2-hypotheses-at-later-crossings.md), the whole child.
  Read in full.
- [`b4-r-return-later-crossing-joins.md`](b4-r-return-later-crossing-joins.md), the directly
  linked dependency ledger: it settles the child's open sub-lemmas S2, S3, S4 and states its
  blocker record. Read in full.
- [`r1-parabolic-asymptotics.md`](r1-parabolic-asymptotics.md), the child's named direct
  dependency (the zero-speed departure and `e_inf`), opening sections 0 to 1. Read only to pin
  the hypotheses the child takes as given; **not** a source of any eligible row.
- `docs/specs/language.md` of the chemlean checkout: `show`, `exact`, `sqrt` (bounded) and
  `matrices.root` (exact root of a fraction), read to decide what a one-step check means.

Not read, nothing rests on them: notes 41, 132, 178, 179, 182, 125, 126, 131, 180, 181, and any
paper. Every use of those notes below is in the dropped section. No float run is used.

## The exact remaining claim

The child is `proved-conditional`. Its setting, taken from `r1` as hypotheses, is: exact start;
`E < 0`; `NOHIT`; a final outward leg with `v = R' > 0`, `R -> infinity` and `v -> 0`; limiting
inner eccentricity `e_inf > 0`. Its claim, after its two written corrections, is:

> For every integer `R >= R0` the record `X(R)` meets the hypotheses of note 178 (note 132 if
> planar), with `eta = e_inf/2` and `M = infinity`. Hence for every `H, D` there is `C > 1` such
> that `X(R)` is at distance `> R^{-C}` from every real algebraic tuple of degree `<= D` and
> height `<= R^H`, for `R >= R0`.

The corrections are: (1) `E` is not rational but algebraic (a multiquadratic value; the notes
need only algebraic); (2) `C` is not a function of `eta, H, D, masses` alone but also of the
orbit data `E, L, d` and the clock order `p`, so `C = C(H, D, E, L, d, masses, eta)`.

The mechanical content is only the bookkeeping of the scalar hypotheses: rational/radical data,
positive reduced masses, the `eta = e_inf/2` implication from a quoted norm bound, two distance
comparisons, two exponent comparisons, the projection identity, and the 1 % rescaling. Everything
dynamical, every limit, and every appeal to a note is dropped below.

## Case coverage of the child's claim

Every case is either assigned eligible rows or entered in the dropped section.

| case | exact case | disposition |
| --- | --- | --- |
| C0 | rational planar start | R2H-01 to R2H-06, R2H-08 to R2H-09; dimension-independent |
| C1 | rational spatial start (`L` a vector, `a` a radical) | R2H-06, R2H-07; R2H-16, R2H-17 on the 182 route |
| C2 | unequal inner masses, any dimension | R2H-08, R2H-09 divide by `m1+m2`, never `m1-m2`; dynamics dropped (D1, D2) |
| C3 | equal inner masses, planar | same arithmetic; the 182 route dropped (D16), the 179 route dropped (D15) |
| C4 | equal inner masses, spatial | same arithmetic; S2 dropped (D14); 179 route dropped (D15) |
| C5 | `e_inf > 0` | R2H-12, R2H-20 conditional on the quoted bound; the bound itself dropped (D2, D4) |
| C6 | `e_inf = 0` (circular limit) | no eligible row; dropped (D17) |
| C7 | all integer `R >= R0` on the one tail | R2H-10, R2H-12 give `R >= R_e`; the visit structure dropped (D3) |
| C8 | `M = infinity` on a departure | dropped (D23) |
| C9 | plane versus space (note 132 four components / note 178 six) | arithmetic dimension-independent; frame and planarity dropped (D12) |
| C10 | the note 182 route (projection / small eccentricity) | projection identity R2H-16, R2H-17; convergence and S2 dropped (D13, D14) |
| C11 | the note 179 route (equal masses, any direction) | cited hand proof; dropped (D15) |
| C12 | floor from `NOHIT` and the program `hit` answer | rescaling R2H-21; the joins dropped (D8, D20) |
| C13 | the exclusion conclusion and `r4`'s low-height source | dropped (D18) |

## Eligibility rule and status words

A row is eligible only if it is one self-contained implication whose antecedents are explicit
scalar, geometric or rational hypotheses and whose single step is finite algebra, substitution,
order, or quotient/remainder. No cited source, no read-only join, no field theory, no external
analysis, no numerical evidence enters a row. `sqrt` is used only through its defining property
"`s >= 0` and `s^2 = x`". A desired conclusion is never taken as a hypothesis.

**CHECKABLE** = one current construct (`show`, `exact`, `given`) checks the row from the stated
antecedents. **DEFINITIONAL** = the row unfolds a definition. No row below is **CHECKED** by a
program written here.

## Eligible obligations (R2H-01 to R2H-21)

### Group Q: rational start data, the field of `E`, and `L`

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R2H-01 | rational vectors `x_1,x_2,x_3 in Q^3`; `q_ij=(x_i-x_j).(x_i-x_j)` | `q_ij in Q` and `q_ij >= 0` | expand the dot product as three squared rationals; `Q` is closed under `+`,`*`; squares are `>= 0` | CHECKABLE (`show` of a rational identity) |
| R2H-02 | `x_i != x_j`; `q_ij` as R2H-01 | `q_ij > 0` | some coordinate difference is nonzero, its square is `> 0`, and the sum of squares dominates it | CHECKABLE (order `show`) |
| R2H-03 | `q_ij > 0`; `r_ij >= 0`; `r_ij^2 = q_ij` | `r_ij > 0` and `1/r_ij = sqrt(1/q_ij)` | `r_ij = 0` would force `q_ij = 0`; `(1/r_ij)^2 = 1/r_ij^2 = 1/q_ij`, and both sides are `>= 0` | CHECKABLE (`show`, square both sides) |
| R2H-04 | `T in Q`; `q_ij in Q_{>0}`; `m_i m_j in Q`; `w_ij = m_i m_j`; `E = T - sum_ij w_ij / r_ij` | `E = T - sum_ij w_ij sqrt(1/q_ij)`; so `E` is a rational plus rational multiples of `1, sqrt(1/q_12), sqrt(1/q_13), sqrt(1/q_23)` | substitute `1/r_ij = sqrt(1/q_ij)` from R2H-03 and collect the rational coefficients | CHECKABLE (`exact` substitution) |
| R2H-05 | unit masses; positions `(0,0)`, `(1,0)`, `(0,1)`; zero velocities; `G = 1` | `E = -(2 + 1/sqrt(2)) = -(2 + sqrt(2)/2)` and `E < 0` | squared distances are `1, 1, 2`; potential is `1 + 1 + 1/sqrt(2)`; `T = 0`; `E = -U`; `sqrt(2) > 0` makes the bracket positive | CHECKABLE (`exact` plus order) |
| R2H-06 | `L = (L_1,L_2,L_3)` with `L_i in Q` | `|L|^2 = L_1^2 + L_2^2 + L_3^2 in Q` and `|L|^2 >= 0` | expand the norm; `Q` closed under `+`,`*`; squares `>= 0` | CHECKABLE (`show`) |
| R2H-07 | `S = |L|^2 in Q_{>=0}`; `c in Q_{>=0}`; `X = max(0, S - c)`; `a >= 0`; `a^2 = X` | `X in Q_{>=0}`; `a^2 in Q_{>=0}`; `a = sqrt(X)` | a maximum of two nonnegative rationals is a nonnegative rational; `a` is by definition the nonnegative square root of `X` | CHECKABLE (`exact` max, definitional order) |

### Group M: positive reduced masses (mass-independent of the equal/unequal case)

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R2H-08 | `m_1, m_2, m_3 in Q_{>0}`; `K = m_1+m_2+m_3`; `m = m_1+m_2`; `P = m_1m_2+m_1m_3+m_2m_3` | `K > 0`, `m > 0`, `P > 0`, all in `Q` | sums and products of positive rationals are positive rationals; `P` is a sum of positive products | CHECKABLE (order `show`) |
| R2H-09 | `m_1, m_2, m, K > 0`; `n = m_1 m_2 / m`; `f = m m_3 / K` | `n > 0` and `f > 0` | a quotient of positive reals is positive; no factor `m_1 - m_2` occurs | CHECKABLE (order `show`) |

### Group C: condition (2) with `eta = e_inf/2`

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R2H-10 | `0 < R_e <= R`; `k >= 0` | `k R^{-3/2} <= k R_e^{-3/2}` | `R_e^{3/2} <= R^{3/2}` because `t -> t^{3/2}` is nondecreasing on positives; invert and multiply by `k >= 0` | CHECKABLE (order `show`) |
| R2H-11 | `A, A_inf` vectors of the same dimension; `\|.\|` the Euclidean norm | `\|A\| >= \|A_inf\| - \|A - A_inf\|` | write `A_inf = A + (A_inf - A)`, apply the triangle inequality, rearrange | CHECKABLE (`show` of the norm inequality) |
| R2H-12 | `m > 0`; `e_inf > 0`; `\|A_inf\| = m e_inf`; `\|A - A_inf\| <= k R^{-3/2}`; `0 < R_e <= R`; `k R_e^{-3/2} <= m e_inf/2` | `\|A\|/m >= e_inf/2` (condition (2) with `eta = e_inf/2`) | `\|A\| >= \|A_inf\| - \|A-A_inf\| >= m e_inf - kR^{-3/2} >= m e_inf - m e_inf/2 = m e_inf/2`; divide by `m > 0`; uses R2H-10 and R2H-11 | CHECKABLE (chain of `show`; the bound is a scalar hypothesis) |
| R2H-20 | `e_inf > 0`; `eta = e_inf/2` | `eta > 0` | halving a positive number is positive | CHECKABLE (order `show`) |

### Group G: non-nearest gaps exceed the near radius (conditional on `R > 2a`, `r < a`)

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R2H-13 | `c = (m_i x_i + m_j x_j)/m`; `Y = x_k - c`; `R = \|Y\|`; `w_i = x_i - c`; `d_ik = \|x_i - x_k\|`; `\|w_i\| <= r` | `d_ik >= R - r` | `x_i - x_k = w_i - Y`; reverse triangle: `\|w_i - Y\| >= \|Y\| - \|w_i\| >= R - r` | CHECKABLE (`show`) |
| R2H-14 | `R > 2a > 0`; `0 <= r < a` | `R - r > a` | `R - r > 2a - a = a`; monotonicity of subtraction in the positive regime | CHECKABLE (order `show`) |
| R2H-15 | `d_ik >= R - r`; `R - r > a` | `d_ik > a` (and, replacing `i` by `j`, `d_jk > a`) | transitivity of `>` | CHECKABLE (order `show`) |

### Group P: the projection identity used on the note 182 route

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R2H-16 | vectors `e, s` in the same dimension; `\|e\| = 1`; `s != 0`; `s_hat = s/\|s\|`; `Proj = e - (e.s_hat) s_hat` | `\|Proj\|^2 = 1 - (e.s_hat)^2` | `e = (e.s_hat)s_hat + Proj`; `s_hat.Proj = e.s_hat - (e.s_hat)\|s_hat\|^2 = 0`; Pythagoras with `\|s_hat\| = 1` | CHECKABLE (`show` of the polynomial identity) |
| R2H-17 | as R2H-16 | `\|Proj\|^2 = 0` if and only if `e = +s_hat` or `e = -s_hat` (that is, `e` is parallel to `s`) | `\|Proj\|^2 = 0` makes `Proj = 0`, so `e = (e.s_hat)s_hat`; then `1 = \|e\| = \|e.s_hat\|`, so `e.s_hat = +-1` and `e = +-s_hat`; the converse substitutes `e.s_hat = +-1` | CHECKABLE (`show` plus a two-case sign split) |

### Group X: exponent bookkeeping (conditional order on quoted scalars)

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R2H-18 | `C > p + 4` | `C > p + 3` | `p + 4 > p + 3` and transitivity | CHECKABLE (order `show`) |
| R2H-19 | `C > p + 4`; `p >= 2H + 2` | `C > 2H + 6` | `C > p + 4 >= 2H + 6`; transitivity | CHECKABLE (order `show`) |

### Group S: the 1 % floor rescaling

| id | exact hypotheses | exact conclusion | one proof step | route |
| --- | --- | --- | --- | --- |
| R2H-21 | `d > 0`; `n = (100/101) d`; `t = (101/100) n` | `t = d` | substitute `n`: `(101/100)(100/101) d = d` | CHECKABLE (`exact` rational identity) |

## Dropped pieces, with reasons

- **D1. The child's claim as a whole ("these hypotheses hold at later crossings").** It rests on
  notes 41, 132, 178, 179 and 182, which are proposed **hand** proofs that no program checks
  (the child's J4, the ledger's J5). That is a cited source plus an unproved read-only join.
  Ineligible as one obligation; only its scalar bookkeeping is kept above.
- **D2. `r1`'s conclusions taken as hypotheses: `E < 0`, the zero-speed departure, `e_inf > 0`,
  and the limits of `A, s, e, h`.** `r1` is a hand analytic estimate (parabolic asymptotics)
  with its own joins J1 to J4. External analysis. Only the exact scalar antecedent of R2H-12 is
  admitted, and only conditionally.
- **D3. Section 1: exactly one nearest pair for the whole tail, `R` strictly increasing, each
  integer radius crossed exactly once.** Uses the energy bound `r < a`, continuity, and the
  sign of `R''` from a cited estimate. Dynamics and calculus, not finite algebra. Only the
  arithmetic consequences are R2H-13 to R2H-15.
- **D4. Section 2: `M = infinity >= R^C` and the four quoted bounds
  `|A-A_inf| <= 256 a^2 V0/R^{3/2}`, `|s-s_inf| <= 128 a^2/R^{3/2}`, `|e-e_inf_vec| <= 8H/sqrt R`,
  `|h-h_inf| <= 8C/R^{3/2}`, and the existence of the limits (J1).** Cited note 41. The third
  bound is the scalar antecedent of R2H-12; the bound and the limits themselves are dropped.
- **D5. Section 2: `d(v^2)/dR = 2v' >= -4/R^2` and `v^2(R) = -2 int_R^inf v' dR <= 4/R`.**
  A derivative and an improper integral (fundamental theorem of calculus). This is the
  A06/integral class. Ineligible.
- **D6. The correction that `E` is not rational and lies in a multiquadratic field of degree
  `<= 8`.** Field theory and number theory (the square-root independence is `a1`, itself a hand
  lemma). R2H-04 keeps only the linear-span statement; R2H-05 keeps only the concrete value and
  its sign. The degree and irrationality claims are dropped.
- **D7. `e_inf := |A_inf|/m = |A_inf|/kappa` and its identification with note 132's condition
  (2).** Cited note 132 and `r1`. Only the conditional scalar form R2H-12 is kept.
- **D8. Section 4: the floor `>= d` from `NOHIT` for all future time (J3).** A property of the
  true orbit asserted by reading; `NOHIT` is not a program verdict. Read-only join. Dropped.
- **D9. Section 4: `|h| < H` when the pair is nearest.** Cited note 41 section 1. Dropped as a
  cited estimate.
- **D10. Section 4: the inner spin bounded away from zero, its smaller rational floor, and the
  spin slack (S1).** Note 132 section 1's compactness argument on a one-sided infinite leg,
  paraphrased and not re-derived. External analysis / compactness. Dropped.
- **D11. Section 4: `A` normalised to `m` from the energy relation and (3) at `M >= R^2`.**
  Cited note 132 section 1. Dropped.
- **D12. Section 5: the spatial input; a planar start stays planar; note 178's frame from the
  projection of `L`; the pole allowed and the constants uniform in the frame.** Dynamical
  invariance and a cited geometric construction. Dropped. The arithmetic of `L` is R2H-06 and
  R2H-07; the projection algebra is R2H-16 and R2H-17.
- **D13. Section 6: `|Proj e(R)|^2 -> 1 - (e_inf.s_inf/|s_inf|)^2` and "the condition holds for
  large `R` iff `e_inf` is not parallel to `s_inf`".** Uses the limits of D4 and `s_inf != 0`
  from `r1` section 6. Limits and a cited join. Dropped. Only the exact identity at one state is
  R2H-16/R2H-17.
- **D14. Section 6: S2, `|Proj e_inf| > 0` for spatial equal masses; and the note 182 spatial
  route.** S2 is not decided: the dependency ledger refutes it in general by the axial family,
  and its obstruction is the cited Chazy/McGehee existence (`H-exist`), not in the corpus. Open,
  possibly false. Dropped.
- **D15. Section 6: the note 179 route for equal masses, and S5 (its audit).** Note 179 is a
  cited hand proof whose sections 1 to 4 were not read. Cited source. Dropped.
- **D16. Section 6: equal masses planar through note 182's eccentricity `>= R^{-1/2-delta}`.**
  Cited note 182. Dropped.
- **D17. Section 6 / "what this says": the `e_inf = 0` (circular limit) case.** The child says
  nothing here applies; note 182 supplies only the weaker eccentricity and note 41 allows
  `R^{-3/2}`. Open, belongs to another leaf. No eligible obligation.
- **D18. The exclusion conclusion: `X(R)` farther than `R^{-C}` from every low-height algebraic
  tuple, and `r4`'s source of approximate low-height records `(AP)`.** Arithmetic geometry and
  an open reduction, resting on cited notes. Dropped as the open conclusion itself.
- **D19. S3: the explicit dependence of `C` and `p` on `H, D, E, L, d, eta, masses`, and their
  ineffectiveness.** Notes 125 and 131 are cited; the constants are ineffective. Dropped. Only
  the order comparisons R2H-18 and R2H-19 are kept, and they are conditional on the quoted
  scalars.
- **D20. S4: the program-to-orbit join (`settled_by`'s `hit` threshold, soundness of the interval
  walk, finite prefixes, the reported-time lag).** Program semantics and hand joins, plus its own
  `sorry`s. Dropped. Only the rescaling identity R2H-21 is kept.
- **D21. Any route requiring A06, A15, or wave-integral composition.** None of R2H-01 to R2H-21
  uses a derivative, an improper integral, a trigonometric parametrisation, or the averaged
  torque/wave integral. A route importing any of them is ineligible.
- **D22. Numerical or float evidence for any hypothesis or for the exclusion.** The `any_start`
  silence and sample runs are a guess, not a proof. Dropped.
- **D23. "`M = infinity`" as a quantity and `M >= R^C` on a departure.** An extended-symbol
  statement, not a real-number inequality; no chemlean value is `infinity`. Dropped as
  definitional/external.
- **D24. Conservation of `L` and the planar/scalar identification of `L`.** That `L` is conserved
  is dynamics; only the rational-coordinate arithmetic of a given `L` is R2H-06. Dropped as a
  dynamical join.

## What the eligible rows give, and what they do not

- They give the **scalar bookkeeping of the later-crossing hypothesis record**: the rational and
  radical data of `E` (R2H-01 to R2H-05) and `L` (R2H-06, R2H-07); positive reduced masses in
  both the equal and unequal case (R2H-08, R2H-09); condition (2) with `eta = e_inf/2` from a
  quoted norm bound (R2H-10 to R2H-12, R2H-20); the two non-nearest-gap comparisons (R2H-13 to
  R2H-15); the projection identity that note 182's extra condition is about (R2H-16, R2H-17);
  the exponent ordering (R2H-18, R2H-19); and the 1 % floor rescaling (R2H-21).
- They do **not** show that the hypotheses hold on the true tail. Every fact that the tail is a
  single visit with a fixed pair, that the limits exist, that the floor holds, that the spin
  slack is positive, that the equal-mass routes work, or that the exclusion conclusion is true
  is in the dropped section. The missing inputs are exactly D1 to D24.
- **No strict closure.** `strict_closed` is not asserted. The child stays `proved-conditional`;
  node R stays OPEN; the eligible rows are only the mechanical part, recorded so a reviewer can
  see exactly what is left.
