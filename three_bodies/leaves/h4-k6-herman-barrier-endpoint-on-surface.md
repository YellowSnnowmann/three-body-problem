# h4-k6-herman-barrier-endpoint-on-surface: the Herman circle is a barrier on the invariant surface

Leaf of the core **k6-herman** in [LEAF_B.md](../../LEAF_B.md), branch H4 (H41 to
H44, the invariant surface and the comparison), kind reduction. It serves [note
184](../notes/184-b-polar-band.md) sections 4 and 5,
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
section 5, [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md)
step 4 (join Z4 and the open worry F3), and
[h44-shadow-and-crossing](h44-shadow-and-crossing.md) section 5. Program:
[h4-k6-herman-barrier-endpoint-on-surface.chem.py](h4-k6-herman-barrier-endpoint-on-surface.chem.py)
(25 theorems; exact rational exponent and inequality arithmetic, the topology,
the chart facts and the `lambda`-freeness / scaled-chart joins named `sorry`,
each proved by hand below).

**Verdict: proved-conditional, with a partial correction and an open residual.**
The task names two read joins, H-N2 and H-graph, and asks for both so that
`Gamma` separates the two ends of the band and `f_h` preserves each side.

- **H-graph is proved** conditional on J-HERMAN and J-NF. Use the **band
  coordinate** `j = t/d`. `Gamma` is the graph `j = c(lambda)` of a *continuous*
  `c` with `3.3 < c < 3.7`; equivalently, in the **acting chart** `T = t/p^12`
  of `(B)`, it is the graph `T = ctilde(lambda) = (d/p^12) c(lambda)`, a
  continuous positive function. It is essential and `f_h(Gamma) = Gamma`.
  Continuity is the continuity of the *inverse chart* composed with the
  continuous graph of `psi`; it is not an implicit-function estimate.
- **H-N2 is unnecessary, and its natural chart extension degenerates.** The
  barrier never evaluates the chart outside the band, so no whole-cylinder
  extension is an input of it. The one extension of the *chart* that note 184
  supplies (freeze `t` outside a wider band) makes `r` `T`-independent
  (`r_T = 0`) and the chart non-injective. This leaf does **not** claim that
  constant-freezing is the *only* natural reading of H-N2; it claims only that
  **this** natural chart extension is non-injective, so it cannot serve as the
  extension H-N2 asks for, and that the barrier needs none.
- **The barrier is proved** from H-graph and the map-side input **(B)**
  (`f_h = id + b` in the acting chart, `b` periodic, `Lip b < 1`, `|b_T| <= B`),
  by two independent elementary routes (vertical rays + IVT, and connectedness).
- **Partial correction, and an honest residual.** The previous pass claimed
  **(B) is not `d`-uniform because of a `lambda` row**
  `d_lambda b_lambda = d_z omega * d_lambda h = O(p d^(-3/2))`, carried to the
  parent as obligation **H6**. This pass proves (a) the `z` of the centred twist
  formula (note 185 (5)) is the **slow vector** `z = (u_1,u_2,phi,v)` of note 184
  section 3, not `lambda`, and (b) the **reduced** return is `lambda`-free, so the
  **reduced** `lambda`-row (of the increment `F_red - id`) is exactly `0`. But
  the `lambda`-row of the **exact** map `f_h = F(., h(.))` is the graph-corrected `d_z omega * d_lambda h`, and
  `d_lambda h = 0` is **not** established for the exact map (only the exact error
  changes `t`, note 184 section 3). So the previous pass's `O(p d^(-3/2))` is
  **neither reproduced nor refuted**: the count gives `p^13 d^(-3/2)` (note-184
  chart) or `p^13 d^(21/2)` (note-185 scaled chart), and the first would diverge
  at the floor and **refute** `(B)`. **H6 is open**, not discharged. The `d`-free
  input of `(B)` is the scaled-chart bound of note 185 section 5 (detail in
  section 5; h41's `(A2)` chart is not `d`-free, transfer `d^13`).

  **Source inconsistency, flagged.** J-SCALE comes from h4-k8, whose J-CENTRED
  reads `z = lambda` (deriving `(S2)` from `d_lambda omega`); this leaf reads `z`
  as the slow vector (`(S2)` then trivial). The H-graph location uses only
  `|r_lambda| <= m/200`, true under either reading; the conflict is flagged for
  note 184 section 3.

Strict closure is **not** met: the joins are read, not derived here, `(B)`'s
existence is a Banach sorry in the audit leaf, the exact `lambda`-row (H6) is
open, and no second agent has checked this file. No claim is weakened and no
case is dropped: the barrier conclusion is exactly the one asked for.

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
  `|r_lambda| <= m/200` (S2) on the band, read from
  h4-k8-topology-herman-circle-is-a-graph section 2. **Caution:** that derivation
  reads the `z` of J-CENTRED as `lambda` and obtains (S2) from `d_lambda omega`
  nonzero. Under this leaf's reading (`z` the slow vector, `omega` `lambda`-free)
  `r_lambda = 0` and (S2) holds trivially. The two readings are incompatible
  (section 5.5); this leaf uses only the inequality `|r_lambda| <= m/200`, true
  under both.
- **J-SCALED-CHART (new).** Note 185 section 5: in the chart `T = j/eps^12`
  with the normal displacement scaled by `eps^-12`, `eps = p d`, the base
  derivative minus the identity through order seven is `O(eps^9)`, dominated by
  the gap `kappa p^5`. Read, not rederived.
- **J-LAMBDA-FREE (new).** The **reduced** `lambda` equation is independent of
  `lambda`, so `omega = omega(t, z)` is `lambda`-free and the reduced
  `lambda`-row is exactly `0`. It does **not** by itself give a vanishing row
  for the **exact** map, whose graph `h` may depend on `lambda` (only the exact
  error changes `t`; section 5.3). Read (note 184 section 3, note 185 section 4),
  not rederived.
- **(B).** `f_h = id + b` in the acting chart, `b` continuous, periodic in
  `lambda`, `Lip b < 1`, `|b_T| <= B`, on the whole cylinder. `d`-uniformly this
  is J-SCALED-CHART through h41's Lemma B, subject to the open exact
  `lambda`-row of section 5.3. The existence of the global map is the Banach
  `sorry` of the audit leaf (Q2 there).
- **TEXT.** An `L`-Lipschitz function is continuous; mean value theorem; IVT; a
  continuous strictly monotone function has a continuous inverse; `H_1` of the
  cylinder is `Z`; composites of continuous maps are continuous.

## 1. Setting and statement

Let `M` be the invariant surface of H41, a cylinder. Two coordinates are used on
it. The **band coordinate** is `j = t/d`; in it the band is a subset of
`[2,5] x S^1` and the invariant circle lies near `j = 7/2` (note 185 section 5).
The **acting chart** of the map-side input (B) is `T = t/p^12 = (d/p^12) j`
(h41 section 1; note 184 section 3). The change of normal coordinate is
multiplication by the positive constant `d/p^12`, a homeomorphism of `S^1 x R`
that preserves "above/below" and the generator of `H_1`. The location bound
`3.3 < c < 3.7` is a statement about the **band** coordinate `j`; the graph in
the **acting** chart is `ctilde = (d/p^12) c`.

Let `Gamma` be the invariant circle of H43: Herman's graph `C_psi`, transported
to `M`.

**Lemma (on-surface barrier).** Assume J-HERMAN, J-NF, J-CENTRED, J-SCALE and
(B). Then:

1. **(H-graph.)** There is a continuous `c : S^1 -> (3.3, 3.7)` in the band
   coordinate with `Gamma = {(lambda, j) : j = c(lambda)}`; equivalently in the
   acting chart `Gamma = {(lambda, T) : T = ctilde(lambda)}` with
   `ctilde = (d/p^12) c` continuous and positive. `Gamma` is essential and
   `f_h(Gamma) = Gamma`.
2. **(Separation.)** In the acting chart, `M \ Gamma` has exactly two
   components `U+ = {T > ctilde}` and `U- = {T < ctilde}`, both open and
   connected.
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
lambda)` lies in `Phi(B) subset V`. Define `c_j(lambda)` as the `j`-coordinate
of `Phi^-1(lambda, psi(lambda))`. It is well defined and continuous: it is the
composite of `lambda -> (lambda, psi(lambda))` (`psi` continuous by J-HERMAN)
with the continuous `Phi^-1` (TEXT). Applying `Phi` gives
`r(c_j(lambda), lambda) = psi(lambda)`, so by uniqueness `c_j = c`. Hence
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

**Reading 2 (the natural chart extension): degenerate.** The only extension of
the *chart itself* that note 184 supplies freezes `t` outside a wider band
([note 184](../notes/184-b-polar-band.md) section 3, read). With `t` constant,
`omega(t, z)` is constant in `T`, so `r = omega - n - gamma_0` is `T`-independent
there (`r_T = 0`), and the chart `(lambda, T) -> (lambda, r)` collapses the whole
`T`-line at fixed `lambda` to one point: it is not injective, not a homeomorphism.
This is the freezing h44's join R records. This leaf does **not** claim that
constant-freezing is the only natural reading of H-N2; only that **this** natural
chart extension is non-injective, so it cannot serve as the extension H-N2 asks
for. (Program `sorry` `the_natural_chart_extension_degenerates_outside_the_band`.)

**Why it is not needed.** The barrier needs the circle as a graph in the acting
chart `(lambda, T)`, which section 1 supplies by `c_T = (d/p^12) c`; graph
separation (section 4) then applies directly and never evaluates `Phi` outside
the band. H-N2 is removed from the join list and does not block the parent.

## 4. The barrier on the surface `M`

The topology is fully proved in
[h4-k8-topology-displacement-side-preservation](h4-k8-topology-displacement-side-preservation.md);
reproduced here so this file is self-contained.

**Hypotheses.** Work in the acting chart `Z = S^1 x R`, coordinates
`(lambda, T)`. Write `c_T = ctilde : S^1 -> R` for the continuous graph of
`Gamma` in this chart (section 1: `c_T = (d/p^12) c`, continuous and positive);
the band graph `c` of section 2 is `c = (p^12/d) c_T`, so `3.3 < c < 3.7` is
equivalent to `3.3 d/p^12 < c_T < 3.7 d/p^12`. Set
`C = {(lambda, T) : T = c_T(lambda)}`; `U+ = {T > c_T}`, `U- = {T < c_T}`;
`f : Z -> Z` a homeomorphism with `f(C) = C` and `|T(f x) - T(x)| <= B` for every
`x`. These are exactly what H-graph and (B) supply.

### 4.1 Route 1: vertical rays and IVT

Let `h(lambda, T) = T - c_T(lambda)`, continuous (TEXT); `C = h^-1(0)`,
`U+ = {h > 0}`, `U- = {h < 0}`.

**Claim A.** `f(U+) cap C = empty`: if `f(x) in f(U+) cap C`, then `f(C) = C`
gives `f(x) = f(w)` for `w in C`, and injectivity gives `x = w in C`, against
`x in U+`. Same for `U-`.

**Claim B.** For every `lambda`, `f(R_+(lambda))` lies in `U+`, where
`R_+(lambda) = {lambda} x (c_T(lambda), inf)`. Let
`phi(T) = h(f(lambda, T))`. For `T > cmax + B` (`cmax = sup c_T` finite by TEXT)
the displacement bound gives `T(f(lambda,T)) >= T - B > cmax >= c_T(...)`, so
`phi(T) > 0` (program `a_point_far_above_the_graph_maps_above_it`). And `phi` has
no zero: `phi(T*) = 0` would put `f(lambda, T*)` in `C` with `(lambda, T*) in
U+`, against Claim A. A continuous function on an interval that is positive
somewhere and never zero is positive throughout (IVT: a negative value would
force a zero). So `f(U+) subset U+`; the lower rays are the same with
`cmin = inf c_T` (program `a_point_far_below_the_graph_maps_below_it`).

**Claim C.** `f^-1` satisfies the same hypotheses (displacement bound symmetric,
program `the_displacement_bound_is_the_same_for_f_inverse`), so
`f^-1(U+) subset U+`. Applying the bijection `f`: `U+ = f(f^-1(U+)) subset
f(U+) subset U+`, so `f(U+) = U+`; likewise the other three. This proves parts 2
and 3. (Program `sorry` `the_graph_separates_the_cylinder_and_fixes_the_sides`.)

### 4.2 Route 2: connectedness (independent)

The shift `s(lambda, T) = (lambda, T - c_T(lambda))` is a homeomorphism of `Z`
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

## 5. The `d`-uniformity of (B): partial correction and open residual

### 5.1 What the previous pass claimed

The previous pass said: "(B)'s `d`-uniformity is not a chart artefact; it needs
the `lambda` row `d_lambda b_lambda = d_z omega * d_lambda h = O(p d^(-3/2))`,
not `O(p^9)` at the floor". This section separates what is proved from what is
not.

### 5.2 What is established

**(a) `z` is not `lambda`.** In note 184 section 3 (read) the section
coordinates are `(lambda, t, z)` with `z = (u_1, u_2, phi, v)`, the slow vector;
`lambda` is the inner mean longitude, a separate variable. The centred twist
formula J-CENTRED is stated with norm `||r_0||_{C^8(j, z)}`, i.e. in `(j, z)`,
not in `lambda`.

**(b) The reduced `lambda`-row is zero.** The reduced (remainder-dropped) return
is `(lambda, t, z) -> (lambda + omega(t, z), t, Z(t, z))` (note 184 section 3),
and both it and note 185 section 4 say "the `lambda` equation ... is independent
of `lambda`". So `omega = omega(t, z)` has no `lambda` in it (J-LAMBDA-FREE;
program `sorry` `the_reduced_lambda_equation_is_independent_of_lambda`). The
**reduced** base map has `lambda`-component `lambda + omega(t, z)`, with
`t = p^12 T` and `z = z_*(t) + (normal displacement)` free of `lambda` along the
reduced return. Hence **`d_lambda omega(t, z) = 0`**, i.e. the `lambda`-row of
the reduced increment `F_red - id` is exactly `0`.

### 5.3 What is NOT established: the exact `lambda`-row (H6)

The map-side input (B) concerns the **exact** map `f_h = F(., h(.))`, not the
reduced return. Its `lambda`-component is `lambda + omega(t, z(x, h(x)))`. Since
the exact map changes `t` (note 184 section 3: "Only the exact error changes
`t`"), the invariant graph `h` may depend on `lambda`, and the `lambda`-row of
`f_h` is the graph-corrected `d_z omega * d_lambda h`. Its vanishing needs
`d_lambda h = 0`; that holds for the reduced, `lambda`-equivariant map, but is
**not** established for the exact map. This leaf therefore does **not** refute
the previous pass's claim, and does **not** confirm it.

**(c) The exponent count.** Even granting a nonzero graph-corrected row, the
previous pass's numbers are not this leaf's. With
`d_z omega = O(p d^(-3/2))` (program
`the_z_row_of_the_lambda_component_is_p_times_d_to_the_minus_three_halves`) and
`||h||_{C^5}` bounded by the graph norm, the product is `p^13 d^(-3/2)` in
note 184 section 3's chart (program
`the_note184_z_defect_reads_p_thirteen_d_to_the_minus_three_halves`) or
`p^13 d^(21/2)` in note 185 section 5's scaled chart (program
`the_note185_scaled_chart_reads_p_thirteen_d_to_the_twenty_one_halves`), never
`p^1 d^(-3/2)`.

**(d) If the product were real, the first reading would refute (B).** The
first reading is `p^13 d^(-3/2)`: at the floor `d = exp(-a/p^3)` this is
`p^13 exp(3a/(2 p^3)) -> infinity`, which would **refute** the `d`-uniformity of
(B). The second reading `p^13 d^(21/2)` has positive `d`-exponent and is below
`eps^9 = p^9 d^9` exactly when `p^4 d^(3/2) <= 1` (programs
`the_note185_scaled_row_is_below_eps_nine`,
`a_positive_lambda_row_of_the_z_type_would_not_be_d_free`). Either way the exact
`lambda`-row is **not established to vanish**, so H6 is **open**: a live
obligation whose truth would decide (B), not a discharged one.

### 5.4 What (B) rests on

`f_h = F(., h(.))`; the `lambda`-row of `F - id` is bounded by the graph norm.
Subject to 5.3, the `d`-uniformity of (B) is the **scaled-chart** bound of note
185 section 5 (J-SCALED-CHART): in `T = j/eps^12`, normal displacement scaled by
`eps^-12`, `eps = p d`, the base derivative minus the identity through order
seven is `O(eps^9)`, and the normal gaps `kappa p^5` dominate it because
`eps^9/(kappa p^5) = p^4 d^9/kappa -> 0` (programs
`the_note185_gap_dominates_the_perturbation`,
`the_note185_base_derivative_through_order_seven_is_eps_nine`); `eps^9 <= p^9`
for `d <= 1`.

**The chart matters.** h41 states `(A2)` in `T = t/p^12` and labels `C` free of
`d`. Note 185 section 5 rescales to `T_185 = j/eps^12 = T_184/d^13`, so
`dT_184/dT_185 = d^13` and a bound `O(eps^9)` in the note-185 chart is
`O(eps^9 d^-13) = O(p^9 d^-4)` in h41's, `d`-exponent `-4 < 0` (program
`the_chart_transfer_factor_is_d_to_the_thirteen`). So h41's `(A2)` is **not**
`d`-free; the `d`-free bound lives in note 185's scaled chart, where the graph
transform is redone. Hence (B) is `d`-uniform in that chart, a read join,
provided the exact `lambda`-row of 5.3 is controlled.

### 5.5 Source inconsistency flagged

J-SCALE is read from h4-k8, whose J-CENTRED states `z = lambda` and derives
`(S2)` `|r_lambda| <= m/200` from `d_lambda omega`. This leaf's J-CENTRED reads
`z` as the slow vector, under which `omega` is `lambda`-free and `r_lambda = 0`,
so `(S2)` holds trivially. The readings are incompatible; section 2.2 uses only
`|r_lambda| <= m/200`, true under both, and the conflict is left for note 184
section 3.

### 5.6 The twist is not the obstruction

By J-CENTRED the centred twist error is `O(p^4)` with `d`-free constants (no
`1/W` pole; [h4-k6-herman-i2-twist-error-decision](h4-k6-herman-i2-twist-error-decision.md)).
In the centred chart `ell = c p^12 d^(5/2)` the `T`-row is `d`-free, exactly
`c p^9` (program `a_centred_chart_first_T_derivative_is_exactly_p_nine`,
`a_centred_chart_higher_T_derivatives_are_d_free`); the physical chart
`T = t/p^12` has `d`-exponent `-(3/2) - k < 0`, but note 185 section 3 centres
(program `the_centred_twist_error_has_a_positive_d_exponent_after_rescaling`). So
the "obstruction route" (centred twist error `O(p^4/d)` below `d ~ p^4`) is
**not** taken: the centred error is `O(p^4)`, so the twist survives the floor.

## 6. What reaches the parent, and what stays open

- **Reaches the parent.** H-graph (part 1) and the barrier (parts 2 to 4),
  conditional on J-HERMAN, J-NF, J-CENTRED, J-SCALE and (B): the conclusion h5
  step 4 and h43 5(iii)-(iv) need. The barrier does not need H-N2, whose natural
  chart extension degenerates (section 3).
- **Partial correction carried to the parent.** The k6 blocker is the
  `lambda`-row `d_lambda h` small, `H6` (CORE-H-k6-herman blocker 5). This pass
  proves `z` of J-CENTRED is the slow vector, not `lambda`, and the **reduced**
  `lambda`-row is exactly `0`; it does **not** show the **exact** `lambda`-row
  vanishes (`d_lambda h = 0` fails for the exact map; only the exact error
  changes `t`). So the previous pass's `O(p d^(-3/2))` is **neither reproduced nor
  refuted**, and **H6 remains open**. Its true size is the graph-corrected
  `d_z omega * d_lambda h`, counted here at `p^13 d^(-3/2)` (note-184 chart) or
  `p^13 d^(21/2)` (note-185 scaled chart); the first would refute (B) at the
  floor, so the question is live.
- **Source inconsistency to reconcile.** J-SCALE is read from h4-k8, whose
  J-CENTRED reads `z = lambda`; this leaf reads `z` as the slow vector. The
  H-graph location uses only `|r_lambda| <= m/200`, true under both.
- **Not closed here.** J-HERMAN's proof is unread; J-NF, J-CENTRED, J-SCALE,
  J-LAMBDA-FREE and J-SCALED-CHART are read; `(B)`'s existence (Banach) is the
  audit leaf's `sorry`; the exact `lambda`-row (H6) is open. Strict closure is
  not met and no second agent has checked this file.
- **No weakening, nothing claimed beyond it.** The barrier conclusion is exactly
  the one asked for, `Gamma` lies in `(3.3, 3.7)`, and nothing is dropped.
  Nothing is said of how the actual orbit compares with `f_h` (H44's job), of
  the `d`-uniformity of the transport, or that the exact `lambda`-row vanishes.

## 7. Joins, sorries, checks

- **Joins by reading:** J-HERMAN, J-NF, J-CENTRED, J-SCALE, J-SCALED-CHART,
  J-LAMBDA-FREE, (B), TEXT. H-N2 is **not** a join (section 3).
- **Program `sorry`** (proved in words above): the barrier and side preservation
  (4.1); the continuity of `c` (2.3); the degeneration of the natural chart
  extension (3); the essentiality (2.4); the `lambda`-freeness of the **reduced**
  `lambda` equation, hence a zero reduced `lambda`-row (5.2); the scaled-chart
  bound of note 185 section 5 (5.4). All other theorems are exact rational
  arithmetic on exponents and inequalities. The **exact** `lambda`-row (H6) is
  **not** a `sorry`: it is an open obligation not claimed here (5.3).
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
