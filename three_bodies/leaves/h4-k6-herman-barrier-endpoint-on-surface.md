# h4-k6-herman-barrier-endpoint-on-surface: the Herman circle is a barrier on the invariant surface

Leaf of the core **k6-herman** in [LEAF_B.md](../../LEAF_B.md), branch H4 (H41 to
H44, the invariant surface and the comparison), kind reduction. It serves [note
184](../notes/184-b-polar-band.md) sections 4 and 5,
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
section 5, [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md)
step 4 (join Z4 and the open worry F3), and
[h44-shadow-and-crossing](h44-shadow-and-crossing.md) section 5. Program:
[h4-k6-herman-barrier-endpoint-on-surface.chem.py](h4-k6-herman-barrier-endpoint-on-surface.chem.py)
(25 theorems; exact rational exponent and inequality arithmetic, the topology and
two chart facts named `sorry`, each proved by hand below).

**Verdict: proved-conditional, with a correction to the previous pass.** The task
names two read joins, H-N2 and H-graph, and asks for both so that `Gamma`
separates the two ends of the band and `f_h` preserves each side.

- **H-graph is proved** conditional on J-HERMAN and J-NF. `Gamma` is the graph
  `T = c(lambda)` of a *continuous* `c` in the chart in which `f_h` acts, with
  `3.3 < c < 3.7`, essential, and `f_h(Gamma) = Gamma`. Continuity is the
  continuity of the *inverse chart* composed with the continuous graph of `psi`;
  it is not an implicit-function estimate.
- **H-N2 is unnecessary, and false in its only natural reading.** The barrier
  never evaluates the chart outside the band, so the whole-cylinder extension is
  not an input of it.
- **The barrier is proved** from H-graph and the map-side input **(B)**
  (`f_h = id + b`, `b` periodic, `Lip b < 1`, `|b_T| <= B`), by two independent
  elementary routes (vertical rays + IVT, and connectedness).
- **Correction.** The previous pass claimed **(B) is not `d`-uniform because of
  a `lambda` row** `d_lambda b_lambda = d_z omega * d_lambda h = O(p d^(-3/2))`,
  carried to the parent as the open k2 obligation **H6**. That computation is
  **not sound**, and this pass refutes it:
  1. It reads the `z` of the centred twist formula `p^3 omega = P(D(t))(1+r_0)`
     (note 185 (5), join J-CENTRED) as the angle `lambda`. In note 184 section 3
     (read) the section coordinates are `(lambda, t, z)` with
     `z = (u_1, u_2, phi, v)` the **slow vector**; `lambda` is separate.
  2. The reduced `lambda` equation is **independent of `lambda`** (note 184
     section 3, twice; note 185 section 4). So `omega = omega(t, z)` is
     `lambda`-free and the `lambda` row of the extended base map `F` is **exactly
     `0`**. The `lambda`-dependence of `f_h = F(., h(.))` enters only through the
     invariant graph `h`; its size is bounded by the graph norm, and in the
     scaled chart it is part of the `O(eps^9)` bound of note 185 section 5.
  3. The genuine `d`-uniformity of `(B)` is the **scaled-chart** statement of
     note 185 section 5 (read): in the chart `T = j/eps^12`, normal displacement
     scaled by `eps^-12`, `eps = p d`, the base derivative minus the identity
     through order seven is `O(eps^9)`, dominated by the normal gap `kappa p^5`.
     h41's `(A2)` as literally stated in the chart `T = t/p^12` is **not
     `d`-free** (the chart transfer is `d^13`, giving `O(p^9 d^-4)`); the
     `d`-free bound lives in note 185's chart.

  So the residual is **not** a derived `lambda`-row obstruction. It is the
  **read** input note 184 section 3 / note 185 (5) / note 185 section 5. This
  correction is carried to the parent in section 6.

Strict closure is **not** met: the joins of section 2 are read, not derived here,
and no second agent has checked this file. No claim is weakened and no case is
dropped.

## Sources, and what was read

"Read" means a file in this checkout was opened and its argument followed.

- [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7; [H-README.md](H-README.md);
  [H-ROUND2.md](H-ROUND2.md); [H-ROUND3.md](H-ROUND3.md) sections k6 and k8.
- [note 184](../notes/184-b-polar-band.md) sections 3, 4, 5, **read**. Section 3
  gives the section coordinates `(lambda, t, z)`, `z = (u_1,u_2,phi,v)`, the
  return `(lambda,t,z) -> (lambda + omega(t,z), t, Z(t,z))`, the statement "the
  slow equations are independent of lambda", "the lambda equation ... is
  independent of lambda", and the extension of `t` (constant outside a wider
  band). Section 4 gives the invariant circle; section 5 the comparison.
- [note 185](../notes/185-b-shrinking-band.md) sections 3, 4, 5, **read**.
  Section 4 gives `p^3 omega = (K/I^3)(rho/(2D(t)))^(3/2)(1+O(p^4))` through eight
  `j,z` derivatives and "the lambda equation is independent of lambda". Section 5
  gives the scaled chart (`j` and the normal displacement by `eps^-12`,
  `eps = p d`), "the base derivative minus the identity and higher derivatives
  through order seven are `O(eps^9)`", "the two normal gaps are at least
  `kappa p^5`, which dominates `eps^9`", and the choice `a(B+J+10) < b_0`.
- [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
  sections 1 to 7 (Herman 11.3 as stated; N1 to N4; the separation statement; the
  status that Herman's proof is not read).
- [h4-k8-topology-herman-circle-is-a-graph](h4-k8-topology-herman-circle-is-a-graph.md)
  in full (H-graph; the scale-free bounds (S1), (S2)).
- [r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) in full
  (T1 to T3, and the origin of H-N2).
- [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
  sections 0 to 4 (the global map `f = id + b` by Banach; `f = G` on the band;
  the open `d`-uniform Lipschitz item).
- [h41-graph-transform-gap](h41-graph-transform-gap.md) sections 1 to 5 and 7
  (A1 to A6, Lemma A, Lemma B, the bound `||D^m G_h|| <= C p^9`).
- [r3-k3-twist-chart-split](r3-k3-twist-chart-split.md) theorem (a) (the centred
  twist `p^3 omega = P(D(t))(1 + r_0)`, error `O(p^4)`, free of `d`).
- [h44-shadow-and-crossing](h44-shadow-and-crossing.md) joins S1 to S5, R, C1,
  sections 3 to 5.
- [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) Z1, Z4,
  F3, section 3.
- Round-4 k8 siblings:
  [h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md),
  [h4-k8-topology-displacement-side-preservation](h4-k8-topology-displacement-side-preservation.md),
  [h4-k8-topology-centred-uniform-lipschitz](h4-k8-topology-centred-uniform-lipschitz.md).
- chemlean's `docs/specs/language.md`, before writing the program.

Quoted, and nothing rests on it here without a named join:

- Herman, *Asterisque* 144 (1986), VII.11.3, its proof, and Publ. IHES 49 (1979)
  [H,IX], [H,II-III]. **Not read by me.** The statement and constants are read
  through [r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md);
  no leaf reads the proof. Join **J-HERMAN**.

## Joins made by reading (no program checks them)

- **J-HERMAN.** Herman 11.3 in the lambda-free form: for
  `F(theta, r) = (theta + gamma_0 + r, r + phi(theta, r))` on `|r| <= 1` with
  `||phi||_{C^4} <= c Gamma^2` there is `psi` in `W^{3,2}(S^1)` with
  `F({r = psi}) = {r = psi}` and `sup|psi| < 1/400`. The licensed constants are
  `(c, C2) = (5, 0.154)` with threshold `5 Gamma^2 = 5/16`; `(5.8, 0.081)` and
  `29/80` are **not licensed** (`29/80` needs statement L, false off an invariant
  graph). Read from h43 section 4,

  h4-k8-topology-herman-circle-is-a-graph J-HERMAN, and
  r3-k6-herman-constants-rewrite; the proof is not read.
- **J-NF.** The normal-form chart on the band:
  `Phi(lambda, j) = (lambda, r(lambda, j))` is a `C^1` diffeomorphism of a
  neighbourhood of the band onto its image, conjugating `f_h` to `F`, with
  `r_j > 0`. Read, not rederived (h43 N1/N2).
- **J-CENTRED.** The centred twist formula `p^3 omega = P(D(t))(1 + r_0)`,
  `||r_0||_{C^8(j,z)} <= C p^4`, `C` free of `p` and `d`, where `t = d j`,
  `z` the slow vector. Note 185 (5) and r3-k3 theorem (a); read, not rederived.
- **J-SCALE.** The scale-free bounds `|r_j| >= m >= 10` (S1) and
  `|r_lambda| <= m/200` (S2) on the band, derived from J-CENTRED by the ratio
  comparison in h4-k8-topology-herman-circle-is-a-graph section 2 (the ratio is
  free of `d` and of `omega`). Read, not rederived.
- **J-SCALED-CHART (new).** Note 185 section 5: in the chart `T = j/eps^12`
  with the normal displacement scaled by `eps^-12`, `eps = p d`, the base
  derivative minus the identity through order seven is `O(eps^9)`, dominated by
  the gap `kappa p^5`. Read, not rederived.
- **J-LAMBDA-FREE (new).** The reduced `lambda` equation is independent of
  `lambda`, so `omega = omega(t, z)` is `lambda`-free. Read (note 184 section 3,
  note 185 section 4), not rederived.
- **(B).** `f_h = id + b` on the lift, `b` continuous, periodic in `lambda`,
  `Lip b < 1`, `|b_T| <= B`, on the whole cylinder. `d`-uniformly this is
  J-SCALED-CHART through h41's Lemma B. The existence of the global map is the
  Banach `sorry` of the audit leaf (Q2 there).
- **TEXT.** An `L`-Lipschitz function is continuous; mean value theorem; IVT; a
  continuous strictly monotone function has a continuous inverse; `H_1` of the
  cylinder is `Z`; composites of continuous maps are continuous.

## 1. Setting and statement

Let `M` be the invariant surface of H41, a cylinder with the coordinates
`x = (lambda, T)` of note 184 section 3, and let `f_h` be its base map, the
return map restricted to `M`. Let `Gamma` be the invariant circle of H43:
Herman's graph `C_psi`, transported to `M`.

**Lemma (on-surface barrier).** Assume J-HERMAN, J-NF, J-CENTRED, J-SCALE and
(B). Then:

1. **(H-graph.)** There is a continuous `c : S^1 -> (3.3, 3.7)` with
   `Gamma = {(lambda, T) : T = c(lambda)}`; `Gamma` is essential and
   `f_h(Gamma) = Gamma`.
2. **(Separation.)** `M \ Gamma` has exactly two components `U+ = {T > c}` and
   `U- = {T < c}`, both open and connected.
3. **(Side preservation.)** `f_h(U+) = U+`, `f_h(U-) = U-`, likewise for
   `f_h^-1`.
4. **(Consequence.)** Every bi-infinite `f_h`-orbit keeps its side.

What the lemma supplies to its parent: it is the barrier conclusion h5 step 4
(join Z4) and h43 5(iii)-(iv) need, with **H-N2 removed** and with no step bound
`S`. `Gamma` lies in the band, so it separates the band into the part toward
`t = 2d` and the part toward `t = 5d`; part 4 forbids a traverse.

## 2. H-graph: `C_psi` is a continuous graph over the whole circle

### 2.1 In the `(theta, r)` chart (from Herman)

By J-HERMAN, `psi` is in `W^{3,2}(S^1)`. In one variable `W^{3,2}(S^1)`
embeds in `C^0(S^1)` (TEXT: Sobolev embedding in one dimension). So `psi` is
continuous and `C_psi = {(theta, psi(theta))}` is the graph of a continuous
function over the whole circle. By J-HERMAN `F(C_psi) = C_psi` and
`sup|psi| < 1/400 < 1`, so `C_psi` lies strictly inside the strip `|r| <= 1`.

### 2.2 Existence and location of the band graph `c`

Write `j = t/d` for the band coordinate and `B = [2,5] x S^1`. By J-NF,
`r(lambda, j)` is `C^1` on `B`. By J-SCALE the scale-free bounds hold on `B`:
`|r_j| >= m >= 10` (S1) and `|r_lambda| <= m/200` (S2). `r_j` is continuous and
never zero on the connected `B`, so it has one sign; take `r_j >= m > 0`. Fix
`lambda`. For `j < j'` the mean value theorem on `[j, j']` gives

    r(j', lambda) - r(j, lambda) >= m (j' - j) > 0.        (M)

So `r(., lambda)` is strictly increasing and `Phi` is injective on `B`. Choose
`n` in `Z` so that `|r(7/2, 0)| <= 1/2`. Integrating `r_lambda` from `0` along
the shorter arc and using (S2),

    |r(7/2, lambda)| <= 1/2 + m/400.                        (O)

By (M) and (O), `r(2, lambda) <= -1` and `r(5, lambda) >= 1` for `m >= 10`
(program `the_box_edges_are_below_minus_one_and_above_one`). With
`|psi(lambda)| < 1/400`, `r(2, lambda) < psi(lambda) < r(5, lambda)` (program
`a_circle_value_inside_one_four_hundredth_lies_between_the_two_ends`). The map
`j -> r(j, lambda) - psi(lambda)` is continuous, so IVT (TEXT) gives a zero
`c(lambda)` in `(2, 5)`, unique by (M).

**Location.** At `j = c(lambda)`, by (M) and (O),
`m |c(lambda) - 7/2| <= 1/400 + 1/2 + m/400`; with `m >= 10` this is
`<= 211/4000 < 11/200`, so `3.3 < c(lambda) < 3.7` (program
`the_location_bound_211_over_4000_comes_from_m_at_least_ten`,
`the_location_bound_puts_the_circle_between_33_and_37`).

### 2.3 Continuity of `c` (no implicit-function estimate)

By J-NF, `Phi` is a `C^1` diffeomorphism of a neighbourhood `U` of `B` onto an
open set `V`, so `Phi^-1 : V -> U` is continuous. By section 2.2,
`(c(lambda), lambda)` lies in `B`, so `(lambda, psi(lambda)) = Phi(c(lambda),
lambda)` lies in `Phi(B) subset V`. Define `ctilde(lambda)` as the `j`-coordinate
of `Phi^-1(lambda, psi(lambda))`. It is well defined and continuous: it is the
composite of `lambda -> (lambda, psi(lambda))` (`psi` continuous by J-HERMAN)
with the continuous `Phi^-1` (TEXT). Applying `Phi` gives
`r(ctilde(lambda), lambda) = psi(lambda)`, so by uniqueness `ctilde = c`. Hence
`c` is continuous. No implicit-function estimate enters. (Program `sorry`
`the_graph_function_is_continuous`.)

### 2.4 Essentiality and invariance

`c` is continuous with values in `(3.3, 3.7)`, so `Gamma` is a compact embedded
circle in the open sub-annulus `(3.3, 3.7) x S^1` of the band. The map
`lambda -> (lambda, c(lambda))` has first coordinate the identity on `S^1`, so
its class in `H_1(M) = Z` is the generator: `Gamma` is essential (TEXT;
program `sorry` `the_essential_graph_class_is_the_generator`). By J-HERMAN
`F(C_psi) = C_psi`, and `Phi` conjugates `f_h` to `F` (J-NF), so
`f_h(Gamma) = Gamma`. This proves part 1.

## 3. H-N2: the two readings, and why it is not needed

**What H-N2 says.** In r3-k8-topology-graph-separation, H-N2 is the join that
"the chart diffeomorphism N2, as a map of the whole cylinder over `(theta, r)`
onto the whole extended cylinder, is a homeomorphism that is end preserving".

**Reading 1 (a bare existence claim).** "Some end-preserving homeomorphism of
`Z` extending `Phi` on the band" is the classical collar route
([h4-k8-topology-classical-extension-barrier](h4-k8-topology-classical-extension-barrier.md));
it rests on quoted Jordan, Schoenflies and invariance-of-domain facts and this
leaf does not build it.

**Reading 2 (the natural chart extension): false.** The only extension of the
*chart itself* that note 184 supplies is the map extension by "replacing `t` in
the coefficients and increments with a smooth function equal to `t` on the
working band and constant at either end inside the wider band" (note 184 section
3, read). With `t` constant, `omega(t, z)` is constant in `T`, so
`r = omega - n - gamma_0` is `T`-independent there: `r_T = 0` outside the wider
band. The chart map `(lambda, T) -> (lambda, r)` then collapses the whole
`T`-line at fixed `lambda` to a single point `r`, so it is not injective and not
a homeomorphism. This is the same freezing that h44's join R records. So H-N2,
read as "the natural chart extends", is **false**. (Program `sorry`
`the_natural_chart_extension_degenerates_outside_the_band`.)

**Why it is not needed.** The barrier needs the circle as a graph in the chart in
which `f_h` acts, `(lambda, T)`, and nothing more. Section 2 supplies exactly
that, with no chart transfer. Graph separation (section 4) then applies to `c`
directly, so the barrier never evaluates `Phi` outside the band. This is the
point of the r3-k8 audit.

**Carried to the parent.** H-N2 is removed from the join list. The parent H4/H5
is not blocked by it.

## 4. The barrier on the surface `M`

The topology is fully proved in
[h4-k8-topology-displacement-side-preservation](h4-k8-topology-displacement-side-preservation.md);
reproduced here so this file is self-contained.

**Hypotheses.** `Z = S^1 x R`, coordinates `(lambda, T)`; `c : S^1 -> R`
continuous; `C = {(lambda, T) : T = c(lambda)}`; `U+ = {T > c}`, `U- = {T < c}`;
`f : Z -> Z` a homeomorphism with `f(C) = C` and `|T(f x) - T(x)| <= B` for every
`x`. These are exactly what H-graph and (B) supply.

### 4.1 Route 1: vertical rays and IVT

Let `h(lambda, T) = T - c(lambda)`, continuous (TEXT); `C = h^-1(0)`,
`U+ = {h > 0}`, `U- = {h < 0}`.

**Claim A.** `f(U+) cap C = empty`: if `f(x) in f(U+) cap C`, then `f(C) = C`
gives `f(x) = f(w)` for `w in C`, and injectivity gives `x = w in C`, against
`x in U+`. Same for `U-`.

**Claim B.** For every `lambda`, `f(R_+(lambda))` lies in `U+`, where
`R_+(lambda) = {lambda} x (c(lambda), inf)`. Let
`phi(T) = h(f(lambda, T))`. For `T > cmax + B` (`cmax = sup c` finite by TEXT)
the displacement bound gives `T(f(lambda,T)) >= T - B > cmax >= c(...)`, so
`phi(T) > 0` (program `a_point_far_above_the_graph_maps_above_it`). And `phi` has
no zero: `phi(T*) = 0` would put `f(lambda, T*)` in `C` with `(lambda, T*) in
U+`, against Claim A. A continuous function on an interval that is positive
somewhere and never zero is positive throughout (IVT: a negative value would
force a zero). So `f(U+) subset U+`; the lower rays are the same with
`cmin = inf c` (program `a_point_far_below_the_graph_maps_below_it`).

**Claim C.** `f^-1` satisfies the same hypotheses (displacement bound symmetric,
program `the_displacement_bound_is_the_same_for_f_inverse`), so
`f^-1(U+) subset U+`. Applying the bijection `f`: `U+ = f(f^-1(U+)) subset
f(U+) subset U+`, so `f(U+) = U+`; likewise the other three. This proves parts 2
and 3. (Program `sorry` `the_graph_separates_the_cylinder_and_fixes_the_sides`.)

### 4.2 Route 2: connectedness (independent)

The shift `s(lambda, T) = (lambda, T - c(lambda))` is a homeomorphism of `Z`
sending `C, U+, U-` to `S^1 x {0}`, `S^1 x (0, inf)`, `S^1 x (-inf, 0)`. Hence
`U+, U-` are open, `Z \ C = U+ u U-` is a disjoint union of two open connected
nonempty sets, exactly the two components (T1 to T3). Then `f(U+)` is connected
(continuous image) and misses `C` (Claim A), so it lies in one side; the high test
point shows it meets `U+`; hence `f(U+) subset U+`, and symmetrically.

### 4.3 Every orbit keeps its side; assembly with the shadow

By part 3, induction on `l >= 0` gives `g_0 in U+ => g_l in U+`, and `l < 0` uses
`f^-1(U+) = U+`. So the side is a constant label along the whole bi-infinite
orbit. h5 supplies one orbit whose ends lie on the two sides of `Gamma` (its Z1,
Z4 and section 3; program
`the_shadow_ends_lie_on_the_two_sides_of_the_circle`). Part 4 forbids this, so no
traverse exists: this closes h5's Z4 in graph form and answers h5's F3 (no
extension of a band map is needed, because `f_h` is already global by (B)).

## 5. The `d`-uniformity of (B), corrected

### 5.1 What the previous pass claimed, and why it is not sound

The previous pass's residual said: "(B)'s `d`-uniformity is not a chart artefact;
it needs the `lambda` row `d_lambda b_lambda = d_z omega * d_lambda h =
O(p d^(-3/2))`, not `O(p^9)` at the floor". Its three ingredients are wrong.

**(i) `z` is not `lambda`.** In note 184 section 3 (read) the section coordinates
are `(lambda, t, z)` with `z = (u_1, u_2, phi, v)`, the slow vector; `lambda` is
the inner mean longitude, a separate variable. The centred twist formula J-CENTRED
is stated with norm `||r_0||_{C^8(j, z)}`, i.e. in `(j, z)`, not in `lambda`.

**(ii) `omega` is `lambda`-free.** The reduced return is
`(lambda, t, z) -> (lambda + omega(t, z), t, Z(t,z))` (note 184 section 3). The
same section says "the slow equations are independent of `lambda`" and "the
`lambda` equation ... is independent of `lambda`"; note 185 section 4 repeats
"The `lambda` equation is independent of `lambda`". So `omega = omega(t, z)` has
no `lambda` in it (J-LAMBDA-FREE; program `sorry`
`the_reduced_lambda_equation_is_independent_of_lambda`). The extended base map is
`F(x, y)` with `x = (lambda, T)` and `y` the normal displacement; its
`lambda`-component is `lambda + omega(t, z(x,y))`, and `t = p^12 T`,
`z(x,y) = z_*(t) + (normal displacement)`, both free of `lambda`. Hence
**`d_lambda` of the `lambda`-component of `F` is exactly `0`.** There is no
`d_lambda omega`.

**(iii) The previous pass's product.** Its `d_lambda b_lambda = d_z omega *
d_lambda h` is the chain rule for the `lambda`-dependence entering through the
graph `h`. Even taken that way, its numbers do not give `O(p d^(-3/2))`: with
`||h||_{C^5}` bounded by the graph norm, `d_z omega = O(p d^(-3/2))` (program
`the_z_row_of_the_lambda_component_is_p_times_d_to_the_minus_three_halves`), and
the product is
`p^13 d^(-3/2)` in note 184 section 3's chart (program
`the_note184_z_defect_reads_p_thirteen_d_to_the_minus_three_halves`) or
`p^13 d^(21/2)` in note 185 section 5's scaled chart (program
`the_note185_scaled_chart_reads_p_thirteen_d_to_the_twenty_one_halves`), never
`p^1 d^(-3/2)`. Both readings multiply the `z`-derivative of a row that is zero.
So the previous pass's `lambda`-row obstruction is **not established**.

### 5.2 What `(B)` really rests on

`f_h = F(., h(.))` and `F - id` has zero `lambda`-row; the `lambda`-row of `f_h`
is only the graph-corrected one, bounded by the graph norm. The
`d`-uniformity of `(B)` is therefore decided by the **scaled-chart** bound of note
185 section 5 (J-SCALED-CHART): in the chart `T = j/eps^12`, normal displacement
scaled by `eps^-12`, `eps = p d`, the base derivative minus the identity through
order seven is `O(eps^9)`, and the normal gaps `kappa p^5` dominate `eps^9`
because `eps^9 / (kappa p^5) = p^4 d^9 / kappa -> 0` (program
`the_note185_gap_dominates_the_perturbation`). Since `eps^9 = p^9 d^9 <= p^9` for
`d <= 1`, this is `O(p^9)` with a constant free of `d`
(program `the_note185_base_derivative_through_order_seven_is_eps_nine`).

**The chart matters.** h41 states `(A2)` ("F minus the identity in x has
derivatives of orders 1 to 6 of norm at most `C p^9`") in the chart
`T = t/p^12` and labels `C` free of `d`. Note 185 section 5 rescales further:
`T_185 = j/eps^12 = t/(p^12 d^13) = T_184 / d^13`. The transfer is
`dT_184/dT_185 = d^13`, so a bound `O(eps^9)` in the note-185 chart is
`O(eps^9 d^-13) = O(p^9 d^-4)` in the h41 chart, `d`-exponent `-4 < 0` (program
`the_chart_transfer_factor_is_d_to_the_thirteen`). So h41's `(A2)` in its own
chart is **not** `d`-free; the `d`-free bound of note 185 section 5 lives in the
scaled chart, and that is where the graph transform is redone. Hence `(B)` is
`d`-uniform **in the scaled chart given note 185 section 5**, which is a read
join.

### 5.3 The twist is not the obstruction

By J-CENTRED the centred twist error is `O(p^4)` with `d`-free constants (no
`1/W` pole; [h4-k6-herman-i2-twist-error-decision](h4-k6-herman-i2-twist-error-decision.md)).
In the centred chart `ell = c p^12 d^(5/2)` the `T`-row is `d`-free, exactly
`c p^9` (program `a_centred_chart_first_T_derivative_is_exactly_p_nine`,
`a_centred_chart_higher_T_derivatives_are_d_free`); the physical chart
`T = t/p^12` has `d`-exponent `-(3/2) - k < 0`, but note 185 section 3 centres
(program `the_centred_twist_error_has_a_positive_d_exponent_after_rescaling`). So
the strategy's "obstruction route" (centred twist error `O(p^4/d)` below
`d ~ p^4`, which would fail H6) is **not** taken: the centred error is `O(p^4)`,
so the twist survives to the floor, exactly as the k6 judge records.

## 6. What reaches the parent, and what stays open

- **Reaches the parent.** H-graph (part 1) and the barrier (parts 2 to 4) are
  proved conditional on J-HERMAN, J-NF, J-CENTRED, J-SCALE and (B). This is the
  conclusion h5 step 4 and h43 5(iii)-(iv) need. H-N2 is removed.
- **Correction carried to the parent.** The k6 blocker stated as "the `lambda`
  row `d_lambda h` small, `H6`" (CORE-H-k6-herman blocker 5) is **not the right
  formulation**. The reduced `lambda` equation is `lambda`-free, the `lambda` row
  of the base map is `0`, and the previous pass's `O(p d^(-3/2))` is not
  established. The real input is the **scaled-chart** bound of note 185 section 5
  (and note 184 section 3 / J-CENTRED), a read join.
- **Not closed here.** J-HERMAN rests on Herman's proof, which no leaf read;
  J-NF, J-CENTRED, J-SCALE, J-LAMBDA-FREE and J-SCALED-CHART are read.
  `(B)`'s existence (Banach) is the audit leaf's `sorry`. Strict closure is not
  met and no second agent has checked this file.
- **No weakening.** The barrier conclusion is exactly the one asked for, `Gamma`
  lies in `(3.3, 3.7)`, and nothing is dropped.
- **Not claimed.** Nothing about how the actual orbit compares with `f_h`
  (H44's job), and nothing about the `d`-uniformity of the transport.

## 7. Joins, sorries, checks

- **Joins by reading:** J-HERMAN, J-NF, J-CENTRED, J-SCALE, J-SCALED-CHART,
  J-LAMBDA-FREE, (B), TEXT. H-N2 is **not** a join (section 3).
- **Program `sorry`** (proved in words above): the barrier and side preservation
  (4.1); the continuity of `c` (2.3); the degeneration of the natural chart
  extension (3); the essentiality (2.4); the `lambda`-freeness of the reduced
  `lambda` equation (5.1); the scaled-chart bound of note 185 section 5 (5.2).
  All other theorems are exact rational arithmetic on exponents and inequalities.
- **Checks run** in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

      uv run chemlean three_bodies/leaves/h4-k6-herman-barrier-endpoint-on-surface.chem.py
      uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-barrier-endpoint-on-surface.chem.py

  Both print the four summary lines and report
  `not finished (25 theorems; resting 6 on sorry, 7 on assumptions)`. `--sorries`
  lists exactly the six `sorry` above; each is proved in words in the section
  named. The seven `assumptions` are the `given` hypotheses of the scalar
  theorems, each proved in the sections above. `ruff check` and
  `ruff format --check` pass on the program.
- No float run is used; no number here is a float result.
  `general_theorem.chem.py` was not run for `--sorries` (this leaf touches no
  file it uses). Only the two files named at the top were written; no
  round-1/2/3 leaf, main checkout, other worktree, or chemlean was touched; no
  commit was made.
