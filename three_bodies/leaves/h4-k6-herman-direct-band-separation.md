# h4-k6-herman-direct-band-separation: the transported circle is a barrier on M

Leaf of **k6-herman** of subtree H of [LEAF_B.md](../../LEAF_B.md)
(H4, and the barrier endpoint that H44 and H5 consume). Kind: textbook.
Program:
[h4-k6-herman-direct-band-separation.chem.py](h4-k6-herman-direct-band-separation.chem.py)
(the topology is `sorry` there and proved in words below; the arithmetic of the
shear, the band and the side test is checked).

**Verdict: proved-conditional.** The separation and the barrier are shown in
full on the invariant surface `M` in its own `(lambda, t)` coordinates, by the
shear homeomorphism `Psi(lambda, t) = (lambda, t - t(lambda))`. Nothing on the
`(lambda, t)` cylinder is a gap: steps 1 to 4 below are complete. Four inputs
are joins made by reading, each named at the point of use: the transported
circle is such a graph (J1), the exact return map restricts to a homeomorphism
of `M` fixing it (J2, J3), and it moves `t` by a bounded amount (J4). No global
normal-form chart (N2), no separation in the six-dimensional section, and no
Jordan or Schoenflies theorem are used. Strict closure is **not** met, because
J1 to J4 are joins only read, and no second agent has checked this leaf.

## Sources, with read / quoted status

**Read in this worktree.**

- [r3-k8-topology-graph-separation.md](r3-k8-topology-graph-separation.md), in
  full. Its (a) to (d) are the same topology in the abstract cylinder
  `R x S^1`; this leaf is that argument run in the concrete `(lambda, t)` chart
  of `M`, where the graph is given and no chart `N2` is needed.
- [r3-k6-herman-conclusion-transport.md](r3-k6-herman-conclusion-transport.md),
  section 7 in full and sections 1 to 5 for the statement. Claims 2 and 3 there
  give the object used here: a `C^2` embedded circle on `M`, projecting one to
  one onto `lambda`, with `t` in `(3d, 4d)`.
- [three_bodies/notes/184-b-polar-band.md](../notes/184-b-polar-band.md),
  section 4 in full (the circle on the graph) and section 3 (the invariant
  surface and its base map). Sections 1, 2, 5 read in part.
- [h43-herman-hypotheses-and-separation.md](h43-herman-hypotheses-and-separation.md),
  sections 5 and 6. Its (i) to (iv) are the barrier via a global end-preserving
  homeomorphism; that is what this leaf replaces.
- [h5-graph-crossing-contradiction.md](h5-graph-crossing-contradiction.md),
  sections 3 and 7 (Z4, F3).
- [r3-k8-topology-local-barrier.md](r3-k8-topology-local-barrier.md), in full.
  Its "no extension" statement is the model for step 4 here.
- [h4-k6-herman-output-graph-invariance.md](h4-k6-herman-output-graph-invariance.md)
  and [h4-k6-herman-uniform-exact-transport.md](h4-k6-herman-uniform-exact-transport.md),
  in full. These supply the circle and its invariance: **EXIST**, **EXACT**,
  **DENSITY** (first) and parts (C), (D) (second).
- [H-ROUND2.md](H-ROUND2.md), the G3/G4 summary; [H-ROUND3.md](H-ROUND3.md),
  the k6, k8 sections and the summary table.

**Quoted, nothing here rests on them.**

- Herman, *Asterisque* 144, VII 11.3 / 11.11 and Lazzarini-Marco-Sauzin
  arXiv:1507.02050 section 3.6: the statement of the circle theorem, quoted
  only, through the leaves above. The proof is not read (the sibling leaf
  `h4-k6-herman-output-graph-invariance` records this as join **EXIST**).

**Textbook, used from memory, not looked up.** T1: sums, differences and
composites of continuous maps are continuous; a continuous image of a connected
set is connected. T2: a product of connected spaces, and an interval and `S^1`,
are connected. T3: a connected set inside a disjoint union of open sets lies in
one of them; a partition of a space into two disjoint open connected nonempty
sets is its component decomposition. No float run is used as proof.

**Constants.** This leaf uses **no numerical Herman constant**. It needs only
that a circle with the stated properties exists, not the pair `(5, 0.154)` or
`(5.8, 0.081)` nor the threshold `5/16` or `29/80`. Those numbers, and the
dispute between them recorded in H-ROUND3 (the requested `(5.8, 0.081)` /
`29/80` is *not* licensed), are the business of the sibling leaves and do not
reach this one. This is the point of the "qualitative suffices" reading: a
threshold of any positive size gives the same barrier.

## 1. Setting, and the four joins

`T = R/Z`. Let `M` be the invariant surface of note 184 section 3, the graph
`z = z_*(t) + (graph error)` over the `(lambda, t)` cylinder, and let
`P` be the exact Poincare return map of the section. By note 184 section 3 and
[h4-k6-herman-uniform-exact-transport](h4-k6-herman-uniform-exact-transport.md)
(C):

- **(J3) `M` is a cylinder, and `pi : M -> T x R`, `pi(x) = (lambda(x), t(x))`,
  is a homeomorphism onto its image.** Write `(lambda, t)` for `pi(x)`. The
  image contains the band `{2d < t < 5d}` (and a margin around it).
- **(J2) `P(M) = M`, and `G := P|_M` is a homeomorphism of `M`.** In the
  `(lambda, t)` coordinates `G(lambda, t) = (lambda + omega~(lambda, t),
  t + tau(lambda, t))`. This is the base map `f_h` of note 184 section 3.
- **(J4) `G` moves `t` by a bounded amount:** `|tau| = |t(G x) - t(x)| <= B`
  for some `B > 0`. Note 184 section 3: the dropped-remainder base map fixes
  `t` exactly, and "only the exact error changes `t`"; the exact error is
  `O(p^N)`, and the cut-off extension freezes `tau` outside the wider band.
  So `tau` is bounded. (In fact `B -> 0` as `p -> 0`, but only boundedness is
  used.)
- **(J1) The transported circle `Gamma` is the graph `t = t(lambda)` of a
  continuous function `t : T -> R`, with `3d < t(lambda) < 4d` for every
  `lambda`.** `Gamma ⊂ M`. This is
  [r3-k6-herman-conclusion-transport](r3-k6-herman-conclusion-transport.md)
  Claims 2 and 3, or
  [h4-k6-herman-uniform-exact-transport](h4-k6-herman-uniform-exact-transport.md)
  (C) and (D), read.
- **(J2b) `G(Gamma) = Gamma` as sets.** This is exact-return invariance:
  [h4-k6-herman-output-graph-invariance](h4-k6-herman-output-graph-invariance.md)
  (the flux of the one loop `C_psi` vanishes, so the vertical translation `mu`
  is zero and the output graph is invariant). It is stated with J2 because both
  are properties of the same map on the same surface.

Two remarks on what is *not* assumed. First, no normal-form chart `N2`
([r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) H-N2,
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
section 2 N2) is used: `Gamma` is written in the section's own `(lambda, t)`
coordinates, not in the papers' `(theta, r)` chart. Second, no statement that
`Gamma` separates the six-dimensional section is made or used; only the
two-dimensional surface `M` and its complement of `Gamma` enter.

The claim of the lemma is two statements about `Gamma` on `M`:

- **(A)** `M cap {2d < t < 5d}` minus `Gamma` has exactly two components, one
  accumulating on the end `t = 5d` and one on the end `t = 2d`.
- **(B)** No return orbit on `M` crosses from one side of `Gamma` to the other:
  if `x_0, x_1, ...` in `M` have `x_{k+1} = G(x_k)` and `x_0` is above
  `Gamma`, then every `x_k` is above `Gamma` (and likewise below).

## 2. Step 1. The shear homeomorphism

Define
```
Psi : T x R -> T x R,      Psi(lambda, t) = (lambda, s),   s = t - t(lambda).
```
Its inverse is `Psi^{-1}(lambda, s) = (lambda, s + t(lambda))`, by the two
identities `(t - t(lambda)) + t(lambda) = t` and `(s + t(lambda)) - t(lambda) = s`
(program `the_shear_map_and_its_inverse_cancel`). Both `Psi` and `Psi^{-1}` are
continuous (T1), since `t(lambda)` is continuous and the `lambda` coordinate is
untouched. So `Psi` is a homeomorphism of the cylinder `T x R` onto itself
(program `the_shear_is_a_homeomorphism`, `sorry` = T1).

It sends the three level sets of `s` to the three sign sets
(program `the_shear_sends_the_sides_to_the_sign_of_s`):
```
Psi(Gamma) = {s = 0},   Psi(U+) = {s > 0},   Psi(U-) = {s < 0},
```
where `U+ = {t > t(lambda)}` and `U- = {t < t(lambda)}`. This is r3-k8 (a),
written in the concrete chart: no chart diffeomorphism is chosen, the map
`Psi` is explicitly the shear.

## 3. Step 2. Exactly two components in the band

Let `W = M cap {2d < t < 5d}`, an open annulus (J3). `Psi` carries `W` onto
```
Psi(W) = {(lambda, s) : 2d - t(lambda) < s < 5d - t(lambda)}.
```
By `3d < t(lambda) < 4d` (J1):

- the lower boundary is `2d - t(lambda)`, and `-2d < 2d - t(lambda) < -d`
  (program `the_lower_edge_lies_between_minus_two_d_and_minus_d`);
- the upper boundary is `5d - t(lambda)`, and `d < 5d - t(lambda) < 2d`
  (program `the_upper_edge_lies_between_d_and_two_d`).

In particular the lower boundary is `< 0` and the upper boundary is `> 0` for
every `lambda` (program `the_band_edges_straddle_the_axis`), so for each
`lambda` the vertical slice `(2d - t(lambda), 5d - t(lambda))` contains `0` in
its interior. Removing the axis `{s = 0}` splits each slice into the upper
piece `(0, 5d - t(lambda))` and the lower piece `(2d - t(lambda), 0)`.

Let
```
R+ = Psi^{-1}({(lambda, s) : 0 < s < 5d - t(lambda)}),
R- = Psi^{-1}({(lambda, s) : 2d - t(lambda) < s < 0}).
```
Each is open (preimage of an open set under a homeomorphism), nonempty (the
slice is nondegenerate since `5d - t(lambda) > d > 0` and `2d - t(lambda) < -d
< 0`), and connected. For the last, the map
`(lambda, u) -> (lambda, u (5d - t(lambda)))` is a homeomorphism of `(0,1) x T`
onto the upper piece (its inverse is `u = s / (5d - t(lambda))`, in `(0,1)` by
program `the_upper_slice_rescales_to_the_unit_interval`), and `(0,1) x T` is
connected (T2). The same with `u (2d - t(lambda))`, `u` in `(0,1)`, gives
connectedness of the lower piece (program
`the_lower_slice_rescales_to_the_unit_interval`).

The two pieces are disjoint and their union is `Psi(W) minus {s = 0}`. Under the
homeomorphism `Psi` this says `W minus Gamma = R+ u R-`, a disjoint union of two
open connected nonempty sets. By T3 these are exactly the components of
`W minus Gamma` (program
`the_band_minus_the_circle_has_exactly_two_components`, `sorry` = T1, T2, T3).
This proves (A).

`R+` accumulates on `t = 5d` (the upper end, where `s = 5d - t(lambda)`) and
`R-` on `t = 2d` (the lower end). The two ends lie on different sides of
`Gamma`, because `Gamma` is at `t(lambda) < 4d < 5d` and `t(lambda) > 3d > 2d`.
No Jordan theorem is used: the components are exhibited as explicit connected
open sets.

## 4. Step 3. The return map keeps each side

`G` is a bijection of `M` (J2). Since `G(Gamma) = Gamma` (J2b),
```
G(M minus Gamma) = G(M) minus G(Gamma) = M minus Gamma = U+ u U-,
```
so `G` permutes the two components `U+`, `U-` of `M minus Gamma` (program
`the_return_map_permutes_the_two_sides`, `sorry` = definitions). It remains to
decide whether it fixes them or swaps them. The bounded displacement J4 decides
it.

Take the point `x` of `M` with `pi(x) = (lambda_0, 9d/2)` for any `lambda_0`;
it exists because `M` is a graph over the cylinder (J3), and it lies in `U+`,
since `9d/2 > 4d > t(lambda_0)`. Its image `G(x)` lies in `M`, with
`t(G x) = 9d/2 + tau >= 9d/2 - B`. If `B < d/2` then
`t(G x) > 4d > t(lambda(G x))`, so `G(x)` is in `U+` (program
`a_mid_band_point_maps_above_the_circle`; the bound `B < d/2` holds for `p`
small, since `B = O(p^N)`). Hence `G(U+)` meets `U+`.

Because `G` is continuous, `G(U+)` is connected (T1), and it lies in
`M minus Gamma = U+ u U-`; by T3 it lies in `U+` or in `U-`. It meets `U+`, so
`G(U+) subset U+`, and since `G` is a bijection and permutes the two
components, `G(U+) = U+`. Then `G(U-) = U-` as well (program
`the_return_map_keeps_each_side`, `sorry` = T1, T2, T3 with J2, J4).

This is the only place the map is used, and it is used in two ways: `G(Gamma) =
Gamma` (exact-return invariance) to place the image off `Gamma`, and `G`
bijective to make the inclusion an equality. No surjectivity onto a larger
cylinder, no end preservation *of an extension*, and no continuity of `G^{-1}`
are needed beyond J2.

## 5. Step 4. The barrier

Let `x_0, x_1, ...` be a return orbit on `M`, `x_{k+1} = G(x_k)`, with `x_0` in
`U+`. By induction, `G(U+) = U+` gives `x_k` in `U+` for every `k` (program
`no_return_orbit_on_M_crosses_the_circle`, `sorry` = induction). Since every
point of `U+` has `t > t(lambda) > 3d`, the orbit never has `t <= 2d`, so it
never reaches the lower end; in particular it never lies on `Gamma`. The same
with the sides exchanged if `x_0` is in `U-`. This proves (B).

Stated contrapositively for the H44 use: an orbit on `M` that is above `Gamma`
at one node is above `Gamma` at every node, so it cannot be below `Gamma` at
another. In the `s` coordinate of step 2 the sign of `s` is constant along the
orbit. That is the barrier.

## 6. What is proved, what is joined, and the boundary with H44

**Proved here, completely.** Steps 1 to 4, from J1 to J4. The topology is
r3-k8 (a) to (d) rewritten in the concrete chart `(lambda, t)` of `M`, with the
shear `Psi` in place of the abstract statement, and with the side decided by the
bounded displacement J4 in place of a global extension. The one difference from
r3-k8 (c) and h43 (i) is deliberate and is the reason this leaf exists: those
leaves decide the side through an **end-preserving homeomorphism of the whole
cylinder** (h43 (i), h5 Z4, r3-k8 H-N2). Here the side is decided by a single
interior point `x` with `t(x) = 9d/2`, which lies in the band and needs no
extension. See r3-k8-local-barrier for the same idea on the closed annulus.

**Joined, by reading.** J1 (the circle is such a graph; transport). J2, J3 (the
surface and its homeomorphism; note 184 section 3). J2b (invariance; the
output-graph leaf). J4 (bounded `t`-displacement; note 184 section 3). Each is
proved-conditional in its own file and is not closed.

**What this leaf does not do, keeping the H44 boundary clean.** H44 must compare
an *arbitrary safe orbit* with an orbit *on* `M`, and it does so with the shadow
bound (note 184 section 5; h5 Z1 to Z3). That comparison is **not** made here
and is not smuggled in: this leaf gives the barrier for orbits that lie on `M`
(equivalently, for orbits of the base map `G`). The comparison of a general safe
orbit to a `G`-orbit remains H44's separate obligation, exactly as the task
requires.

**No six-dimensional separation.** A single circle does not separate the
six-dimensional Poincare section, and this leaf never claims it does. What
separates is `M` itself together with `Gamma ⊂ M`: `M cap {2d < t < 5d}` is a
surface, and `Gamma` cuts it in two by step 2. A general orbit that only stays
*near* `M` is H44's problem, not a topological fact about a curve in six
dimensions.

## 7. Corrections to the task text

1. **"exact-return invariance prevents a return orbit from crossing" needs
   the side test.** Invariance alone (`G(Gamma) = Gamma`) shows only that `G`
   *permutes* the two sides; a map that swapped them would satisfy invariance
   and would let the orbit alternate sides. What forbids crossing is invariance
   together with the bounded displacement J4, which places `G(U+)` back in `U+`
   by the interior point of step 3. I state it in that form. This is the same
   correction h43 section 5 makes (its (iii) uses end preservation), and
   r3-k8-local-barrier makes it too (its step 4 uses the step bound S).
2. **"its complement in M intersected with `2d < t < 5d`" reads as
   `(M minus Gamma) cap {2d < t < 5d}`.** Since `Gamma ⊂ {3d < t < 4d}`, this
   is the same as `(M cap {2d < t < 5d}) minus Gamma`, which is the set handled
   in step 2. No change to the meaning.
3. **`3d < t(lambda) < 4d` is used only through `2d < t(lambda) < 5d` and a
   margin.** The precise window matters only so that `Gamma` misses both ends
   of the band `(2d, 5d)`. Any window `(2d + delta, 5d - delta)` inside the band
   with a fixed `delta > 0` works; the transport leaf's `O(p^3)` window is more
   than enough.
4. **The numerical constants of k6 are not used.** The pair `(c, C2)` and the
   threshold, disputed in H-ROUND3, never enter: only existence of the circle
   and its invariance. The task's "corrected constants 5.8/0.081 and threshold
   29/80" is not what this leaf rests on, and H-ROUND3 records that `29/80` is
   not licensed anyway.

## 8. Unshown steps, named

`uv run chemlean --sorries` on the program lists exactly the topology steps,
each proved in words above from T1 to T3:

1. `the_shear_is_a_homeomorphism` — continuity of `Psi` and `Psi^{-1}` (T1).
2. `the_transported_circle_is_the_axis_in_the_shear_chart` — `Psi` is a
   bijection and sends the level sets to the sign sets (T1).
3. `the_band_minus_the_circle_has_exactly_two_components` — the two pieces are
   open, connected, nonempty, disjoint and cover (T1, T2, T3).
4. `the_return_map_permutes_the_two_sides` — a bijection fixing a set permutes
   the components of its complement (definitions).
5. `the_return_map_keeps_each_side` — connected image lies in one component
   (T1, T2, T3).
6. `no_return_orbit_on_M_crosses_the_circle` — induction (T1).

Hand joins: J1, J2, J2b, J3, J4, each read in the files named in section 1. No
step is a float. No case of a general statement is substituted for it.

## 9. Checks run

```
uv run chemlean three_bodies/leaves/h4-k6-herman-direct-band-separation.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-direct-band-separation.chem.py
```

The first reports no false claim. The second lists the six topology sorries
above. Not run: the full test suite, `ruff`, and `--sorries` on
`general_theorem.chem.py` (this leaf is not linked from it; those belong to the
final judge).

**Status.** Proved-conditional on J1 to J4. Not closed: the four joins are read,
not derived, and no second agent has checked this leaf.
