# m1-extract-h43-herman-hypotheses-and-separation: mechanical micro-ledger

Read-only extraction for child `h43-herman-hypotheses-and-separation` under parent **H4**
(`H4 = Prevent drift across the neighborhood for unbounded time`, whose third child is `H43 =
Obtain a separating invariant circle on the surface`). This file writes no proof program and
edits no existing file. It splits the child's exact remaining claim into elementary obligations
with one proof step each, covers every case of that claim, and names every piece that is not
eligible and why. It claims no strict closure. Nothing here closes `H43`, `H4`, `H`, `M1` or `D`.

## Read basis

- [`h43-herman-hypotheses-and-separation.md`](h43-herman-hypotheses-and-separation.md), the whole
  child (status: **proved, conditional on named joins**; rests on S, N1 to N4, A, E and the
  textbook topology T).
- [`h43-herman-hypotheses-and-separation.totum.py`](h43-herman-hypotheses-and-separation.totum.py),
  the whole program. It checks scalar steps only; every CHECKED row below names its theorem.
- [`r2-g2-p0-ledger-h41-h43.md`](r2-g2-p0-ledger-h41-h43.md), the directly linked dependency
  ledger. I read the answer table (section 1: `p0(d) = c d^(1/4)`, entries i to vii, S-cart,
  CL-fixed, TWIST-ERR, K-unif, P-free) and the "what the downstream leaves should write"
  (section 7). The child's "for `p` small" is read as `p <= p0(d)` from this ledger; **no eligible
  row below uses the exponent `1/4`**, so the ledger enters only as context and as an antecedent.
- [`h43-herman-normal-form.md`](h43-herman-normal-form.md), the directly linked dependency leaf
  that supplies N1 to N4 and the golden-ratio scalar step. I read sections 1, 4, 5 and 7. Its
  borrowed estimates R1 to R3 are read joins, not rederived.
- The child's own quotations of note 184 sections 3 and 4, note 185, and h42. I did **not**
  reopen those notes or h42; the child marks what was read and what was quoted, and every such
  fact used here is in DROPPED.

No outside paper was read. Herman (Asterisque 103-104) and Lazzarini-Marco-Sauzin section 3.6 are
quoted second hand; the child marks this, and they are in DROPPED. Every program number is an
exact integer, fraction or literal constant; the numeric `0.382` is float evidence and is in
DROPPED.

## The exact remaining claim of the child

The child applies Herman's theorem on the strip `|r| <= 1` of the cylinder `T x R`, `T = R/Z`,
after casting the exact return in the form `F(theta, r) = (theta + gamma_0 + r, r + phi(theta, r))`
in the chart `(lambda, r)` with `r = lambda_+ - lambda - n - gamma_0`. Its corrected statement
(its sections 3 to 6), under N1 to N4, A, E, S and T, is this.

> **(a) Embedding and form.** The first component is exactly `theta + gamma_0 + r`, the map is an
> embedding of the strip, and the image lies in `A = T x R`; it lies in `|r| <= 2` when
> `|phi| <= 1`, and the smoothed-curve argument of (e) needs `|phi| <= 1/2` on `|r| <= 3/2`.
> **(b) Regularity.** `phi` is `C^4` and its `C^4` norm tends to 0 as `p -> 0`.
> **(c) Diophantine.** `gamma_0 = (sqrt5 - 1)/2` admits `Gamma = 1/4`, i.e.
> `1/4 <= inf_{q>=1, p in Z} q |q gamma_0 - p|`.
> **(d) Closeness.** With `delta = 1`, `Gamma = 1/4`, `c1 = 14`, `C2 = 0.097`:
> `delta/Gamma = 4 >= 0.123`, the threshold is `c1 Gamma^2 = 7/8`, and the derivatives of order
> `1 <= i+j <= 4` of `phi` are below `7/8` for `p` small.
> **(graph inside the strip).** `|psi|_{C^0} <= C2 c1 Gamma / (6 sqrt210) <= 0.0162 Gamma`, which
> is below `delta`; with `Gamma <= 1/2` the graph lies in `|r| <= 0.0081`.
> **(e) Intersection property.** For every simple essential Jordan curve `C` in `|r| <= 1`,
> `F(C)` meets `C`: (1) reduce to a smooth `C'` in `|r| <= 3/2` via a distance margin; (2) `F(C')`
> is essential and homologous to `C'`; (3) the annulus between them lies in `|r| <= 2`; (4) the
> integral of `alpha` over `F(C')` equals that over `C'` (exactness E); (5) `d(alpha)` on `M` is
> `a dlambda ^ dr` with `|a| >= m > 0`; (6) Stokes gives `0` equal to a positive-area integral, a
> contradiction.
> **(conclusion)** There is an invariant essential graph `C` inside `|r| <= 0.0081`, a
> `W^{3,2}` (hence continuous) Jordan curve, with `F(C) = C`.
> **(separation)** Let `f = f_h` be the extended base map on `Z = T x R`. (i) `f` is a
> homeomorphism moving `T` by a bounded displacement `B`, so it preserves each end; (ii) `Z \ C`
> has exactly two components `U_+`, `U_-`, with `U_+` containing `{T > T_1}` and `U_-` containing
> `{T < T_0}`; (iii) `f(U_+) = U_+` and `f(U_-) = U_-`; (iv) an orbit cannot pass from `U_-` to
> `U_+` at any `n >= 0`.

The eligible rows below are the finite algebra, order and substitution core of (a), (c), (d), the
strip bound, and the scalar margins inside (e) and the separation. Every analytic, dynamical,
sourced or numerical piece is in DROPPED.

## Eligibility rule used

A piece is eligible only if it is one self-contained implication whose antecedents are explicit
scalar or geometric hypotheses and whose single step is finite algebra, order, substitution, or
quotient/remainder. It must not need `A06` (FTC2 / any definite integral), `A15` (symbolic
trigonometry), wave-integral composition, a cited mathematical source, an unproved read-only join,
external analysis, or numerical evidence. A hypothesis is never the desired conclusion; a join's
conclusion appears only as an antecedent of a one-step implication, and the join itself is in
DROPPED. No conclusion is weakened and no bound is widened.

Conventions. `p` is small and positive, `delta = 1`, `Gamma = 1/4`, `c1 = 14`, `C2 = 0.097`,
`gamma_0 = (sqrt5 - 1)/2` with other root `gamma' = -(1 + sqrt5)/2`, `u = |gamma_0 - p/q|`,
`v = |gamma' - p/q|`. A row marked **CHECKED** has its exact statement already in the named leaf
theorem; **EXPRESSIBLE** means the same constructs (`show`, `exact`, `change`) can state it but no
program for that row was written in this pass.

## Coverage of every case of the child's claim

| case | exact case | disposition |
|---|---|---|
| A | (a) embedding, exact first component, image in `A` | homeomorphism/embedding part dropped D-07; image-in-chart arithmetic H43H-09, H43H-10 |
| B | (b) `phi` `C^4` and small | dropped D-02, D-06 (read join N1, Faa di Bruno) |
| C | (c) Diophantine `Gamma = 1/4` | H43H-01, H43H-02, H43H-03; integrality step dropped D-05 |
| D | (d) regime `4 >= 0.123`, threshold `7/8`, derivatives below `7/8` | H43H-04, H43H-05; derivatives-small read dropped D-02 |
| E | graph inside the strip, `0.0162 Gamma < delta`, `|r| <= 0.0081` | H43H-06, H43H-07, H43H-08 |
| F | (e) step 1, smooth `C'` and distance margin `D-e-e1 > 0` | margin H43H-12; smoothing dropped D-04 |
| G | (e) step 2, `F(C')` essential and homologous | dropped D-08 (topology) |
| H | (e) step 3, region between curves in `|r| <= 2` | margins H43H-10, H43H-11; topology dropped D-08 |
| I | (e) step 4, exactness `int_{F(C')} alpha = int_{C'} alpha` | dropped D-03 (join E, J3 of h42) |
| J | (e) step 5, density `a` of one sign, `|a| >= m` | dropped D-03 (join A) |
| K | (e) step 6, Stokes contradiction `I >= m A > 0` | H43H-16; Stokes/annulus dropped D-04 |
| L | conclusion, invariant essential Jordan graph `F(C) = C` | dropped D-09 (topology, theorem conclusion) |
| M | separation (i), homeomorphism and bounded `T`-displacement `B` | H43H-13, H43H-14; contraction homeomorphism dropped D-04, D-10 |
| N | separation (ii), two components `U_+`, `U_-` by ends | dropped D-10 (Jordan separation) |
| O | separation (iii), `f(U_+) = U_+`, `f(U_-) = U_-` | H43H-15; permutation of components dropped D-10 |
| P | separation (iv), no orbit passes `U_-` to `U_+` | dropped D-10 (induction on (iii)) |
| Q | section 6 fixes 1 to 4 (wording repairs) | dropped D-11 (statement repairs, not obligations) |

No case of the child is omitted: each of (a) to (e), the conclusion and the separation has an
eligible scalar part or a named DROPPED reason.

## Eligible obligations

### Group A. Diophantine constant (section 3c, `Gamma = 1/4`)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H43H-01 | `gamma,gm,p,q,u,v` real; `q>0`; `gamma+gm = -1`; `gamma*gm = -1`; `(u*q)^2 = (q*gamma - p)^2`; `(v*q)^2 = (q*gm - p)^2` | `(u*v*q^2)^2 = (p^2 + p*q - q^2)^2` | expand `(q*gamma - p)(q*gm - p) = q^2*gamma*gm - p*q*(gamma+gm) + p^2`; substitute Vieta `gamma*gm = -1`, `gamma+gm = -1` to get `-q^2 + p*q + p^2`; multiply the two squared factors and square | EXPRESSIBLE |
| H43H-02 | `q>=1`, `u>0`, `u>=1/4` | `q^2*u >= 1/4` | multiply `u >= 1/4` by `q^2 >= 1` | CHECKED `golden_constant_of_type_is_at_least_one_quarter` (case i) |
| H43H-03 | `q>=1`, `0<u<1/4`, `v>0`, `v<=u+3`, `u*v*q^2>=1` | `v<4` and `q^2*u >= 1/4` | `u<1/4<1` gives `v <= u+3 < 4`; then `q^2*u >= 1/v > 1/4` | CHECKED `golden_constant_of_type_is_at_least_one_quarter` (case ii) |

### Group B. Closeness threshold and regime (section 3d)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H43H-04 | none (exact rationals) | `14*(1/4)^2 = 7/8` | exact rational arithmetic: `(1/4)^2 = 1/16`, `14/16 = 7/8` | CHECKED `the_closeness_threshold_for_gamma_one_quarter` |
| H43H-05 | none (exact rationals) | `1/(1/4) = 4` and `4 >= 0.123` | exact rational arithmetic; `4 = 4000/1000 > 123/1000` | CHECKED `the_regime_delta_over_gamma_is_allowed` |

### Group C. The graph lies inside the strip (3.55 and 3.56)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H43H-06 | `s>0`, `s^2 >= 210` | `s > 14` | if `s <= 14` then `s^2 <= 196 < 210`, contradiction; equivalently `14^2 = 196 < 210` | CHECKED `the_graph_lies_inside_the_strip` (root) |
| H43H-07 | `s>14`, `G>0` | `(1.358*G)/(6*s) <= 0.0162*G` | `s>14` gives `1/(6s) < 1/84`; `1.358/84 < 0.0162` (as `679*5000 <= 81*42000`); multiply by `G>0` | CHECKED `the_graph_lies_inside_the_strip` (bound) |
| H43H-08 | `G>0`, `G<=1/2`, `d=1` | `0.0162*G <= 0.0081` and `0.0081 < d` | `G<=1/2` gives `0.0162*G <= 0.0081`; `0.0081 < 1 = d` | CHECKED `the_graph_lies_inside_the_strip` (inside) |

### Group D. Strip, chart and curve margins (section 3a, section 3e steps 1 and 3)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H43H-09 | `-1<=r<=1`, `-1<=f<=1` | `-2 <= r+f <= 2` | add the two two-sided bounds | CHECKED `the_image_of_the_strip_stays_in_the_chart` |
| H43H-10 | `|r|<=3/2`, `|f|<=1/2` | `|r+f| <= 2` | triangle inequality: `|r+f| <= |r|+|f| <= 3/2 + 1/2 = 2` | CHECKED `a_curve_in_three_halves_with_small_phi_has_its_image_in_the_chart` |
| H43H-11 | none (exact integers) | `2-1 = 1` and `-1-(-2) = 1` | integer arithmetic | CHECKED `the_two_curves_and_the_region_between_lie_in_the_chart` |
| H43H-12 | `D>0`, `e>0`, `e1>0`, `e+e1 < D` | `D - e - e1 > 0` | subtract `e+e1` from `D`; `D-(e+e1) > 0` | CHECKED `a_small_neighbourhood_keeps_the_curves_apart` |

### Group E. Separation displacement inequalities (section 5i and 5iii)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H43H-13 | `B>=0`, `-B<=b<=B`, `T>c` | `T+b > c-B` | `b>=-B`; add to `T>c` | CHECKED `a_bounded_displacement_does_not_move_the_ends` (up) |
| H43H-14 | `B>=0`, `-B<=b<=B`, `T<c` | `T+b < c+B` | `b<=B`; add to `T<c` | CHECKED `a_bounded_displacement_does_not_move_the_ends` (down) |
| H43H-15 | `B>=0`, `-B<=b<=B`, `T>T1+B` | `T+b > T1` | `b>=-B`; `T+b > T1+B-B = T1` | EXPRESSIBLE |

### Group F. Stokes positivity margin (section 3e step 6)

| id | exact hypotheses | exact conclusion | one proof step | route |
|---|---|---|---|---|
| H43H-16 | `m>0`, `A>0`, `I>=m*A` | `I>0` | `m*A>0` and `I >= m*A` | CHECKED `a_positive_density_gives_a_positive_area_so_stokes_gives_a_contradiction` |

## What the rows give and do not give

- They give the finite scalar skeleton of the child: the Vieta product identity and the two
  golden-ratio cases that make `Gamma = 1/4` admissible (H43H-01 to H43H-03); the exact threshold
  `7/8` and the regime `4 >= 0.123` (H43H-04, H43H-05); the `sqrt210 > 14` and `0.0162` margins
  that put the graph inside `|r| <= 0.0081` (H43H-06 to H43H-08); the strip and smoothed-curve
  margins (H43H-09 to H43H-12); the bounded-displacement inequalities behind the end preservation
  (H43H-13 to H43H-15); and the positive-density margin of the Stokes contradiction (H43H-16).
- They do **not** prove the child. Every dynamical, topological and sourced input is dropped:
  Herman's theorem (S), the normal form N1 to N4, the density sign A, exactness E, the textbook
  topology T (Jordan-Schoenflies, annulus, Stokes, smoothing, contraction), the `W^{3,2}`
  conclusion, and the integer lower bound `u*v*q^2 >= 1`. No eligible row produces the map, the
  intersection property, the invariant circle or the separation; each row is a single scalar or
  geometric implication conditional on the dropped joins and the dropped theorem.
- **No strict closure.** The child's `proved, conditional` verdict stands, resting on S, N1 to N4,
  A, E and T. `strict_closed` is not asserted. `--sorries` on `general_theorem.totum.py` is
  unchanged.

## DROPPED (ineligible, with reason)

- **D-01. Herman's theorem itself (S).** The statement of Lazzarini-Marco-Sauzin section 3.6 and
  Herman (Asterisque 103-104, VII.11.3 and VII.11.11.A.1). The proof is not read; the constants
  `c1 = 14`, `C2 = 0.097` and the hypothesis `Gamma <= inf q|q gamma - p|` are quoted. Ineligible:
  cited mathematical source. The rows H43H-04, H43H-05, H43H-07 use the numbers `14`, `0.097` as
  literal constants of arithmetic, not as a derived theorem; no row proves or uses S as an
  implication.
- **D-02. N1 to N4, the normal form (read joins).** `phi` small in `C^4` and `C^0` on `|r| <= 1`,
  the chart covering `|r| <= 2` inside the working band, `gamma_0` the golden ratio, and the
  circle's location between the end nodes. Read from note 184 sections 3 and 4 and the normal-form
  leaf; not rederived. Ineligible: unproved read-only join. Rows H43H-03 and H43H-09 to H43H-10
  take only explicit scalar antecedents; the smallness of `phi` and the derivatives-below-`7/8`
  step are dropped here.
- **D-03. A and E (read joins).** A: the two-form has one sign on the working band, so
  `d(alpha)|_M = a dlambda ^ dr` with `|a| >= m > 0`. E: exactness of the return on loops of the
  graph (h42, join J3: no winding of the re-rotation angle). Both are hand estimates no program
  checks, and J3 is the join most likely to fail. Ineligible: unproved read-only join. Only the
  post-integration margin H43H-16 is eligible.
- **D-04. Textbook topology T.** Smooth approximation of an essential Jordan curve; the annulus
  between two disjoint essential curves; Stokes on a compact surface with boundary; the
  Jordan-Schoenflies separation; and the Banach contraction that makes `id + b` a homeomorphism
  of the cylinder. These are the four named sorries of the program
  (`a_contraction_displacement_gives_an_invertible_map`,
  `a_smooth_essential_simple_curve_exists_near_a_jordan_curve`,
  `disjoint_essential_curves_bound_an_annulus_and_stokes_applies`, and the topological part of
  `the_two_curves_and_the_region_between_lie_in_the_chart`). Ineligible: cited topology and
  external analysis. Only the scalar margins H43H-11, H43H-12, H43H-16 are eligible.
- **D-05. The integrality lower bound `u*v*q^2 >= 1`.** That `a^2 + a q - q^2` is a nonzero integer
  so `u v q^2 = |p^2 + p q - q^2| >= 1`; equivalently `(2a+q)^2 = 5 q^2` has no integer solution
  (infinite descent, `5 | n^2 = 5 | n`). Ineligible: it is not one finite algebra or order step,
  and totum has no integer-divisibility or minimality machinery. The Vieta identity H43H-01 is
  eligible algebra; the lower bound itself enters only as the explicit antecedent of H43H-03.
- **D-06. Regularity, the change of variables (section 3b).** `phi` in `C^4`, `dT/dr` of order
  `p^3` and bounded above, the Faa di Bruno `C^4` bound, and the conclusion that the `C^4` norm of
  `phi` tends to 0. Ineligible: read join N1 plus external analysis (Faa di Bruno). No row states
  it.
- **D-07. The embedding and "image in A" (section 3a).** That `F` is the restriction of the
  cylinder map `f_h`, a homeomorphism, composed with diffeomorphic charts, and that the image
  `r + phi` is real so lies in `A`. Read from H41's homeomorphism and N2. Ineligible: read join and
  external analysis. Only the image-in-chart arithmetic H43H-09, H43H-10 is eligible.
- **D-08. The intersection property, steps 2 to 5, and step 3's topology.** That `F(C')` is
  essential and homologous to `C'` (winding of a loop), that the compact annulus between `C'` and
  `F(C')` lies in `|r| <= 2` (connected end sets missing both curves lie in end components), the
  exactness of step 4 (join E), and the density sign and size of step 5 (join A). Ineligible:
  cited topology and unproved read joins. Only the distance and region margins H43H-10 to H43H-12
  and the positivity H43H-16 are eligible.
- **D-09. The conclusion, an invariant essential graph (section 4).** That the `W^{3,2}` function
  `psi` is continuous, that its graph is a Jordan curve meeting every vertical line once and hence
  essential and not null-homotopic, and that `F(C) = C` exactly (not only into itself) because `f`
  maps `T` onto `T`. Ineligible: cited topology and the theorem's own conclusion. No row asserts
  it.
- **D-10. The separation, parts (i) to (iv) (section 5).** The contraction homeomorphism of the
  cylinder and its descent, the existence of the least and greatest `T` by compactness, the
  Jordan-Schoenflies two-component split of `Z \ C`, the permutation of the two components by
  `f`, and the induction `f^n(U_+) = U_+`. Ineligible: cited topology, external analysis and the
  component logic. Only the bounded-displacement inequalities H43H-13 to H43H-15 are eligible.
- **D-11. Statement repairs, not obligations (section 6).** Fix 1 and 3 (`|phi| <= 1/2` on
  `|r| <= 3/2`), Fix 2 (the intersection property for curves in `|r| <= 1`, Stokes done in
  `|r| <= 3/2`), Fix 4 ("preserves the two ends" means bounded displacement, not level
  preservation), and the added `Gamma = 1/4`, threshold `7/8`, and graph bound `0.0081`. These are
  corrections to the note's wording. No row states them; H43H-08 gives only the `0.0081`
  arithmetic.
- **D-12. `A06` (FTC2).** Any definite integral or its evaluation: the loop integral of `alpha`
  in step 4, Stokes' area integral in step 6, and the `W^{3,2}` norm bound of (3.55). Excluded by
  the round rule; no eligible row uses one. H43H-16 uses only the pointwise inequality
  `I >= m A`.
- **D-13. `A15` (symbolic trigonometry).** Any exact trigonometric identity or quadrature. The
  child uses none directly (the `sqrt5 < 3` step is algebraic: `5 < 9`). Excluded by the round
  rule; no row uses one.
- **D-14. Wave-integral composition.** The normal-form averaging and its remainder `O(p^J)` for
  every `J` from note 184 section 3, and any "same estimate at any finite order" statement. These
  sit behind N1 (D-02). Excluded by the round rule; no eligible row uses one.
- **D-15. Numerical evidence.** The quoted float `(3 - sqrt5)/2 ~ 0.382` minimum of
  `q |q gamma_0 - p|` and the paper's constants `0.123`, `0.097`, `6 sqrt210`. These are quoted
  numbers, not derived here; the eligible rows use them only as literal constants of exact
  arithmetic. A table, grid or finite run would be ineligible.
- **D-16. Unproved read-only joins generally, and any circular step.** Every join named in the
  child's top list (S, N1 to N4, A, E, T) appears only as an antecedent or not at all; the joins
  themselves are dropped. No row weakens a conclusion or widens a bound, and no row uses a desired
  conclusion as a hypothesis (for example `|psi| <= 0.0081` to conclude the graph bound, or
  `|a| >= m` to conclude H43H-16).

## Boundary

This ledger is a mechanical decomposition, not a proof of `h43-herman-hypotheses-and-separation`.
It proves no dynamical or topological fact: no normal form, no exactness, no density sign, no
intersection property, no invariant circle, no separation. It closes no node and decides no orbit.
Every eligible row is a single exact scalar or geometric implication conditional on the dropped
joins, the dropped theorem and the dropped topology. `--sorries` on `general_theorem.totum.py` is
unchanged; the sole parent `sorry` remains `what_is_left_is_open`. No strict closure is claimed.
