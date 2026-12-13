# h4-k8-topology-collar-barrier: the barrier is elementary; the collar is the one classical input, and the collar is Schoenflies

Escalation leaf of K8 (topology), round 4 (H4 closing into K8). Kind: reduction / repair.
Program: [h4-k8-topology-collar-barrier.chem.py](h4-k8-topology-collar-barrier.chem.py)
(22 theorems; no `sorry`).

It supplies the barrier that [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md)
step 4 (its join Z4 and worry F3), [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
section 5 (ii) to (iv), and [h44-shadow-and-crossing](h44-shadow-and-crossing.md) section 5 need.

**Verdict: proved-conditional.** Exactly one part is conditional, and it is named: the classical
collar (Strategy B), section 5, rests on the Jordan and Schoenflies theorems, whose **proofs are
read** (Jordan) or read as a statement (Schoenflies), section 1. Everything else is proved from
the definitions, with no `sorry`, no join by reading and no classical theorem:

- **(A.1) the barrier, graph case** (sections 2 to 3): from the lemma's own hypotheses
  (an end-preserving homeomorphism `F~` of the cylinder with `F~(C) = C`, `C` a graph), **proved**
  from connectedness alone. This is the lemma as asked, and it uses no classical theorem.
- **(A.2) the barrier, general essential-circle case** (section 4): the same conclusion for a
  curve `C` that is an essential Jordan curve but **not** a graph, **proved** modulo the Jordan
  curve theorem and the winding number (both proofs read; section 1). This removes the hypothesis
  "`C` is a graph" used by the previous pass, and covers h43's non-graph curves.
- **(B) `S` implies the edge condition** and so the barrier on h5's band (section 3.5): proved, and
  it removes the collar from the barrier's path entirely.
- **(C) the collar `F~`** (Strategy B, section 5): built from the radial-collar construction, resting
  on the read Jordan and Schoenflies theorems. It is a **separate** input: it supplies the hypothesis
  `F~` of (A.1) and (A.2), but its construction is not part of their proofs, and (B) and
  [h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md) avoid it.
- **(D) the `(T')` variant** (section 6): conditional on Herman and note 185 (5).

**What is sharp here, and new.**

1. The barrier conclusion is **elementary**: it needs only connectedness plus the graph form of `C`.
   Neither the whole-cylinder extension nor Jordan nor Schoenflies enters (A.1).
2. The graph hypothesis is **exactly** the elementarity hypothesis: for a general essential curve the
   same barrier needs the Jordan separation theorem, and the elementary proof's normalisation
   `Psi(j, lambda) = (j - c(lambda), lambda)` exists only for a graph (section 4.4).
3. **Invariance of domain is not an independent classical input**: in the form the collar uses it is a
   corollary of the Jordan curve theorem (Hatcher Thm 2B.3, proof read, uses Prop 2B.1; section 1).
   So the collar's classical inputs are Jordan + Schoenflies, not three theorems.
4. **A precise obstruction** (section 7): the collar *implies* a Schoenflies statement — for the edge
   curve `C_a` it produces a homeomorphism of the closed disc `{j <= a}` onto the closure of the
   complementary region, i.e. it proves the region bounded by a simple closed curve is a disc. So the
   collar is not weaker than Schoenflies and cannot be made elementary; the barrier avoids it.
5. The hypotheses are **necessary**: end preservation (whose band-map form is the edge condition
   `(E')`) — the end-swapping reversed band map has `F_0(C) = C`, degree `+1` edges and a
   homeomorphism extension that is **not** end-preserving, and still fails the barrier (section 3.3)
   — and `F(C) = C`, broken by a translation (section 3.4). Degree `+1` edges and a homeomorphism
   extension are together not enough.

## 1. Sources, and what was actually read

Read in this worktree for this leaf: [h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md)
(Lemmas 0, 1, 3 — the elementary toolkit, proved there from the definitions),
[r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md),
[r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md),
[r3-k8-topology-local-barrier](r3-k8-topology-local-barrier.md),
[r3-k8-topology-schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md),
[h4-k8-topology-classical-extension-barrier](h4-k8-topology-classical-extension-barrier.md),
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md),
and notes [184](../notes/184-b-polar-band.md) section 4, [185](../notes/185-b-shrinking-band.md)
sections 3 to 5.

The classical facts, with what was read **this pass** (the proof text was extracted from the source
PDF and read line by line; a page-image-only scan is marked so):

| Fact | Source | What was read |
|---|---|---|
| Jordan curve theorem on `S^2`: an embedded `S^1` separates `S^2` into exactly two components, each with the curve as frontier | Hatcher, *Algebraic Topology*, Prop. **2B.1(b)** with `k = 1, n = 2` (and 2B.1(a) for arcs) | **proof read in full** this pass (Mayer-Vietoris induction on `k`; the reduced-homology computation `H~_i(S^n - h(S^k)) = Z` for `i = n-k-1`). The long exact Mayer-Vietoris sequence itself is quoted, not reproved |
| Invariance of domain, `R^2` | Hatcher, Thm **2B.3** | **proof read in full** this pass. It is proved **from 2B.1(b)** (that `S^n - h(∂D^n)` has two path-components): so in dimension 2 it is a corollary of Jordan, not an independent input |
| Winding number / degree of a loop, `pi_1(S^1) = Z`, degree `= (lift(1) - lift(0))` | Hatcher, Thm **1.7** with the path and homotopy lifting properties | **proof read in full** this pass (existence and uniqueness of lifts; `[omega]^n` and the endpoint `n`) |
| Jordan-Schoenflies: a homeomorphism of two simple closed curves extends to the plane; the closure of each complementary region is a disc | Thomassen, *The Jordan-Schoenflies theorem and the classification of surfaces*, Amer. Math. Monthly 99 (1992), Thm **3.1** (p. 123); Wikipedia "Schoenflies problem" and "Jordan-Schoenflies theorem" | **statement read** (Thomassen 3.1 and 2.12 as recorded by the sibling leaf; the printed paper is available here only as a **page-image scan with no text layer**, so its proof was **not** read line by line). The **polygonal-case proof outline** was read (Wikipedia: split the polygon into small triangles, delete a boundary triangle, combine piecewise-linear homeomorphisms; the continuous case by polygon approximation or Caratheodory). Cairns (1951), Newman (1939), Moise (1977), Caratheodory (1913): **named, not read** |
| the degree of an edge loop equals the winding of its image about `0` | r3-k8-essential-jordan, from Hatcher 1.7 | **read** (proof of 1.7 read here; the leaf's step 3 re-derives it) |

**Joins by reading, this leaf.** The five rows above. Jordan, invariance of domain and the winding
number are read as proofs; Schoenflies is read as a statement with a proof outline. The barrier of
sections 2 to 4 uses **none** of them except in section 4, which uses Jordan and the winding number.
The `(T')` variant of section 6 adds five note joins, named there and in section 8: **J1** (note 185
(5)), **J2** (its `O(p^4)` relative error differentiated in `lambda`), **J3** (the degree-one lift of
`lambda_+`, note 184 section 4), **J4** (`C^1` regularity of `r`, note 185) and **J5** (Herman's
invariant-curve theorem, note 184 section 4), each read as a statement or in part; none is used by
the barrier of sections 3 to 4. No float run is used; no number here is a float result.

**Why (A.1) is unaffected.** The barrier of sections 2 and 3 uses only E1 to E3, the elementary facts
of [h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md)
(Lemmas 0, 1, 3: continuity of sums, differences, composites and projections; a continuous image of a
connected set is connected; a connected set inside a disjoint union of two open sets lies in one of
them; a product of connected spaces is connected). It touches none of the five rows.

## 2. Setting

`A = R x S^1`, coordinates `(lambda, j)`, `S^1 = R/Z`, `B = [a, b] x S^1`, `a < b`. A **graph** is
`C = {(lambda, c(lambda))}` for a continuous `c : S^1 -> (a, b)`; put `U+ = {j > c(lambda)}`,
`U- = {j < c(lambda)}`, `B+ = B n U+`, `B- = B n U-`. A **band map** is a continuous injective
`F : B -> A` with `F(C) = C` as a set.

- **(E') the edge condition.** `F({b} x S^1)` lies in `U+` and `F({a} x S^1)` lies in `U-`.
- **(E) the end condition** (for a homeomorphism of `A`). For every `J` there is `J'` with
  `F~({j > J'})` contained in `{j > J}` and `F~({j < -J'})` contained in `{j < -J}`.
- **(S) the h5 step bound.** `|j(F x) - j(x)| <= s` for every `x` in `B`.

## 3. Part A.1: the barrier for a graph is elementary (proved, no joins)

### 3.1 The shift is a homeomorphism, and the sides are the two components

`Psi(j, lambda) = (j - c(lambda), lambda)` is continuous (E1: `j` and `c(lambda)` are continuous,
their difference is), and `Phi0(j, lambda) = (j + c(lambda), lambda)` is its inverse (program:
`the_shift_by_c_is_inverted_by_the_shift_back`). So `Psi` is a homeomorphism of `A`. Since `j = c`
iff `j - c = 0`, `j > c` iff `j - c > 0`, `j < c` iff `j - c < 0` (program:
`the_side_test_is_the_sign_of_the_shift`), the shift sends

    C -> {0} x S^1,    U+ -> (0, inf) x S^1,    U- -> (-inf, 0) x S^1.

`(0, inf) x S^1` and `(-inf, 0) x S^1` are connected (E3, product of an interval and the circle), so
`U+`, `U-` are connected (continuous images, E1) and open (preimages of open sets); they are disjoint
and nonempty and `A \ C = U+ u U-`. By the component lemma (E2) `U+`, `U-` are exactly the two
components of `A \ C`.

### 3.2 Lemma B. `B+`, `B-` are connected and `B = B- u C u B+`

`B+` is the image of `Phi+(lambda, t) = (lambda, c(lambda) + t (b - c(lambda)))` on `S^1 x (0, 1]`,
a continuous bijection (`b - c(lambda) > 0`) with continuous inverse `t = (j - c)/(b - c)`; so `B+`
is a continuous image of the connected `S^1 x (0, 1]`, hence connected (E1, E3). Likewise `B-` with
`c(lambda) - t (c(lambda) - a)`. Disjointness and cover are the trichotomy of the order at each
`lambda`. QED.

### 3.3 Theorem 1 (the criterion; sharp). `F(B+)` is in `U+` and `F(B-)` in `U-` **iff** (E') holds

(=>) `{b} x S^1` lies in `B+` (as `c(lambda) < b`), so `F({b} x S^1)` lies in `F(B+)` which is in
`U+`; and `{a} x S^1` lies in `B-`, giving `F({a} x S^1)` in `U-`. This is (E').

(<=) `F(B+)` is connected (E1). It misses `C`: if `F(x)` is in `C` with `x` in `B+`, then since
`F(C) = C` there is `z` in `C` with `F(z) = F(x)`, and injectivity gives `x = z` in `C`, contradicting
`x` in `B+`. So `F(B+)` lies in `A \ C = U+ u U-`, a disjoint union of open sets, hence in `U+` or in
`U-` (E2). By (E') `F({b} x S^1)` is in `U+`, so `F(B+)` meets `U+`; hence `F(B+)` is in `U+`. The
same with `B-`, `{a} x S^1` gives `F(B-)` in `U-`. QED.

**Necessity of end preservation (the band form is (E')).** `F_0(j, lambda) = (12 - 2j, lambda)` on
`B = [2, 5] x S^1`, with `C = {j = 4}` (the constant graph `c = 4`), is a band map (continuous,
injective) with `F_0(C) = C` (program: `the_reversed_band_map_fails_the_edge_condition`) and edge loops
of `lambda`-degree `+1`; it extends to the homeomorphism `T(j) = 12 - 2j` of `A`, which is strictly
decreasing (program: `the_reversed_band_map_is_decreasing`) and so **swaps** the two ends. The
extension is therefore **end-swapping, not end-preserving**: `F_0` does **not** satisfy the lemma's
hypothesis of end preservation. (E') fails as well:
`F_0({b} x S^1) = {2} x S^1` lies in `U-`, not `U+`; and `F_0({a} x S^1) = {8} x S^1` lies in `U+`, not
`U-`. Correspondingly `F_0(B+) = {2 <= j < 4}` is not in `U+`. So degree `+1` edges, an invariant
graph, and a homeomorphism extension are **not** enough. What the extension lacks is exactly the
lemma's hypothesis — end preservation — which fails here and whose band-level form is (E'); Theorem 1
shows (E') is precisely the criterion for a band map, and Corollary 4 that end preservation is
sufficient for the homeomorphism. QED.

### 3.4 The lemma, for `F~` (proved; the lemma's own statement)

**Corollary 4.** Let `F~` be a homeomorphism of `A` satisfying (E) with `F~(C) = C`, `C` a graph.
Then `F~(U+) = U+`, `F~(U-) = U-`, `F~^{-1}(U+) = U+`, `F~^{-1}(U-) = U-`.

*Proof.* `U+` is connected (3.1) and `F~` is continuous, so `F~(U+)` is connected (E1); it misses `C`
(the argument of 3.3, with `F~` for `F`). So `F~(U+)` lies in `U+` or `U-`. End preservation plays the
role of (E'): let `c_max = max c` (exists, `c` continuous on the compact `S^1`); for `J > c_max` the
set `{j > J}` lies in `U+` and is nonempty, and (E) gives `J'` with `F~({j > J'})` in `{j > J}`. Put
`J'' = max(J', c_max)`; then `{j > J''}` lies in `{j > J'}` **and** in `U+`, and is nonempty (program:
`one_threshold_serves_the_end_and_the_graph`). So `F~({j > J''})` is a nonempty subset of
`F~(U+) n {j > J}` in `F~(U+) n U+`. Hence `F~(U+)` meets `U+`, so `F~(U+) = U+`. Since `F~` is a
bijection with `F~(C) = C`, `F~(A \ C) = A \ C`, giving `F~(U-) = U-`. Finally
`F~^{-1}(U+) = F~^{-1}(F~(U+)) = U+` and `F~^{-1}(U-) = U-` by bijectivity. QED.

**Theorem 2 (orbits).** With `F~` as in Corollary 4, a bi-infinite orbit `g_{l+1} = F~(g_l)`, `l` in
`Z`, keeps its side: `g_0` in `U+` forces `g_l` in `U+` for every `l`; likewise `U-`, and `C`.
*Proof.* For `l >= 0` an induction using `F~(U+) = U+`; for `l < 0` the induction runs backwards from
`F~^{-1}(U+) = U+`. In particular `x_0` in `B+` and `x_n` in `B-` is impossible. QED.

**Necessity of `F(C) = C`.** The translation `F_1(j, lambda) = (j + 1, lambda)` is an end-preserving
homeomorphism of `A` with step `1`. With `C = {j = 4}`, `F_1(C) = {j = 5} != C`, and
`F_1(U-) = {j + 1 < 4} = {j < 3}` is a proper subset of `U- = {j < 4}` (program:
`the_translation_shows_f_of_c_equal_c_is_needed`). So `F_1(U-) != U-`: an end-preserving
homeomorphism that does not fix `C` breaks the barrier. Hence `F~(C) = C` is a needed hypothesis.
QED.

### 3.5 `S` implies (E') (proved)

**Theorem 5.** On `B = [2, 5] x S^1`, if (S) holds with `s <= 13/10` and `33/10 < c(lambda) < 37/10`,
then (E') holds.
*Proof.* For `x = (5, lambda)`, (S) gives `j(F x) >= 5 - s >= 5 - 13/10 = 37/10 > c(lambda)`, so
`F x` is in `U+`. For `x = (2, lambda)`, `j(F x) <= 2 + s <= 33/10 < c(lambda)`, so `F x` is in `U-`.
QED. (Program: `the_edge_condition_survives_to_thirteen_tenths`,
`the_edge_condition_holds_exactly_below_thirteen_tenths` shows sharpness at `s = 13/10`; with h5's
`s <= 1/8`, `the_edge_images_land_on_the_two_sides_at_the_h5_step`.)

**Consequence for h5.** h5 has `S` with `s <= 1/8`. By Theorem 5, (E') holds with room to spare, so by
Theorem 1 the barrier holds for the band map, and by Theorem 2 a finite orbit through the band cannot
run from `B+` to `B-` — **without** the collar `G~` and without any classical theorem. The shadow's two
ends are placed by the elementary margins `j(g_0) >= 4 - delta > 37/10` and
`j(g_n) <= 3 + delta < 33/10` with `delta < 1/10` (program:
`the_shadow_endpoints_are_on_opposite_sides`, `the_shadow_error_is_below_the_side_margin`), so the graph
orbit would have one end in `U+` and the other in `U-`, contradicting Theorem 2 (its nodes lie in `B`,
[r3-k8-topology-local-barrier](r3-k8-topology-local-barrier.md)). This removes h5's least-supported join
(its Z4/F3, the extension). h5 still needs *some* global map to define the comparison orbit `g_l`; that
existence is supplied either by the collar of section 5 or, with no classical theorem, by the Banach
base map of [h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md), whose
only open input is the `d`-uniform `Lip b < 1` bound (r3-k2 E1 to E3).

## 4. Part A.2: the barrier for a general essential curve (proved modulo read Jordan)

The previous pass needed `C` a graph. Here is the same conclusion for an essential Jordan curve that
is not a graph, which is what h42 (B) and h43 section 5 also use. It rests on the Jordan curve theorem
(proof read, section 1) and the winding number (proof read).

**Theorem G.** Let `F~` be a homeomorphism of `A = R x S^1` satisfying (E). Let `C` in `A` be an
embedded circle whose `lambda`-coordinate has degree `d != 0` (essential), with `F~(C) = C` as a set.
Then `F~(U_hi) = U_hi`, `F~(U_lo) = U_lo`, `F~^{-1}(U_hi) = U_hi`, `F~^{-1}(U_lo) = U_lo`, and every
bi-infinite orbit of `F~` keeps its side, where `U_hi`, `U_lo` are the two components of `A \ C`.

*Proof.* (i) **Separation.** `z = exp(j + 2 pi i lambda)` identifies `A` with `C \ \{0\}`, `S = C u
{inf}` the sphere. `C` is homeomorphic to `S^1` (an injective continuous image of the circle), so by
the Jordan curve theorem (Hatcher 2B.1(b), read) `S \ C` has exactly two components. The winding number
of the loop `lambda -> exp(j(lambda) + 2 pi i lambda(lambda))` about `0` is `d != 0` (Hatcher 1.7,
read: the lifted `lambda`-coordinate has length `d`, so the degree is `d`), and it is `0` on the
unbounded component and locally constant, so `0` and `inf` lie in **different** components (this is
[r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md),
step 3 and step 4). (ii) **Deleting the two punctures.** Each component of `S \ C` minus the one point
`0` or `inf` it holds is still connected (puncture lemma, elementary), open and nonempty; so `A \ C`
has exactly the two components `U_hi` (holding `{j > J}` for `J >= max j` on `C`) and `U_lo`. Both are
open (components of an open set in the locally connected surface `A`). The ends are placed:
`{j > J}`, `{j < -J}` are connected and miss `C`, so they lie in `U_hi`, `U_lo` (E2).
(iii) **Which side, by end preservation.** `F~(U_hi)` is connected (E1) and misses `C` (injectivity,
`F~(C) = C`), so it lies in `U_hi` or `U_lo` (E2). By (E) with `J` above the top of `C`, and
`J'' = max(J', J)`, the set `{j > J''}` lies in `U_hi` and `F~({j > J''})` in `{j > J}` in `U_hi`, so
`F~(U_hi)` meets `U_hi` (program: `the_end_test_places_a_high_point_on_the_high_side`). Hence
`F~(U_hi) = U_hi`; then `F~(U_lo) = U_lo` by bijectivity, and the inverse by the symmetric argument.
(iv) Orbits: as Theorem 2. QED.

**4.4 The graph hypothesis is the elementarity hypothesis.** The proof of (A.1) separates the sides by
the explicit homeomorphism `Psi(j, lambda) = (j - c(lambda), lambda)`. That map is a homeomorphism of
`A` **iff** `c` is defined everywhere on `S^1`, i.e. iff `C` is a graph. For an essential Jordan curve
that is not a graph there is no such normalisation, and step (i) of Theorem G — the statement that
`A \ C` has exactly two components — is exactly the Jordan separation theorem. So the barrier is
elementary for a graph and is conditional on Jordan for a general essential curve: the general case
has no elementary proof that does not contain the Jordan separation theorem, since that theorem *is*
the missing step (i), and step (i) is unavoidable for a non-graph curve. This is the sense in which
"`C` is a graph" is the elementarity hypothesis.

## 5. Part C: the radial-collar extension `F~` (Strategy B, conditional on read theorems)

This is lemma 5: a band map whose two edge loops are essential of degree `+1` and lie below and above
a level `m` (condition (E), which (E') supplies) has an end-preserving homeomorphic extension `F~` of
`A`. It is [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) steps 1 to 7, checked
against [r3-k8-topology-schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md)
and [r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md).
`z = exp(j + 2 pi i lambda)` identifies `A` with `C \ {0}`, `S = C u {inf}` the sphere, the low end
`0`, the high end `inf`.

1. **The edge curves separate the ends.** `F` injective makes `C_a = F({a} x S^1)`, `C_b = F({b} x S^1)`
   embedded circles (compact to Hausdorff). The loop `F(a, .)` has winding number `1` about `0` (read:
   Hatcher 1.7 with lifting). By **Jordan** `S \ C_a` has two components, and the winding number is
   constant on a component and `0` on the unbounded one, so `0` and `inf` lie in different components.
   Let `D_a` hold `0`, `E_a` hold `inf`; the same at the high edge gives `D_b` (holds `inf`), `E_b`
   (holds `0`). By **Schoenflies** the closures `cl D_a`, `cl D_b` are closed discs.
2. **Which side.** `{j >= m}` is connected, misses `C_a` and has points near `inf`, so it lies in `E_a`;
   hence `C_b` lies in `E_a`. Symmetrically `C_a` lies in `U_b^-`. Since `cl D_a` is connected and
   misses `C_b`, it lies in `E_b`; likewise `cl D_b` in `E_a`. So the two closed discs are disjoint,
   `0` is interior to `cl D_a` and `inf` to `cl D_b`. With `R = S \ (cl D_a u cl D_b)`,
   `A = U_a^- u C_a u R u C_b u U_b^+`, disjoint.
3. **The interior lands in `R`.** `F(int B)` is connected and misses both edge curves, so it lies in
   one component of `A \ C_a`; the alternative `U_a^-` would put `C_b` in `U_a^-` (closure argument),
   contradicting step 2. So `F(int B)` is in `U_a^+`; symmetrically in `U_b^-`; and
   `U_a^+ n U_b^- = R`.
4. **`F(int B) = R`.** `int B` is an open surface, so by **invariance of domain** `F(int B)` is open;
   it is closed in `R` (it is `F(B) n R`, and `F(B)` is compact); and `R` is connected (in the disc
   `S \ cl D_a` given by Schoenflies, `C_b` is a Jordan curve, so Jordan splits it into `D_b` and `R`).
   Open, closed, nonempty in a connected space: `F(int B) = R`, `F(B) = R u C_a u C_b`.
5. **The low collar.** Schoenflies gives a homeomorphism `Psi` of `S` taking `cl D_a` to the closed unit
   disc, and the disc automorphism `phi_q` moves `Psi(0)` to `0` while preserving the unit circle
   (program: `the_disc_automorphism_keeps_the_unit_circle`,
   `the_disc_automorphism_sends_q_to_zero`; [r3-k8-topology-schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md)
   section 3.1). Then `g = Psi o F(a, .)` is a homeomorphism of `{j = a}` onto the unit circle, and
   `H_a(j, lambda) = Psi^{-1}(e^{j-a} g(lambda))` for `j <= a` is a homeomorphism of `{j <= a}` onto
   `U_a^- u C_a`, equal to `F` on `{j = a}`.
6. **The high collar.** The same with `w = 1/z` (which swaps `0` and `inf`, program:
   `inversion_swaps_the_two_ends`), giving `H_b` on `{j >= b}`, equal to `F` on `{j = b}`.
7. **Gluing and ends.** `F~ = H_a` on `{j <= a}`, `F` on `B`, `H_b` on `{j >= b}`: the three closed
   pieces cover `A` and agree on the overlaps, so `F~` is a homeomorphism of `A` (pasting lemma;
   injectivity and the inverse's continuity are checked piecewise, `F` being a homeomorphism onto its
   compact image). Its end preservation (E) is the compactness argument: `cl D_a` holds `{j < J0}`, so
   `U_b^+ u C_b` lies in `{j >= J0}`; `(U_b^+ u C_b) n {j <= J}` is compact, its `F~`-preimage is
   compact hence lies in `{j <= J'}`, and `j(x) > J'` forces `j(F~ x) > J`.

**What is joined.** Steps 1, 2, 4, 5, 6 use the classical facts of section 1 (the Jordan and
invariance-of-domain proofs read there; Schoenflies read as a statement, not reproduced). Steps 3 and 7
are hand-proved. This is the only conditional part of the leaf; the barrier conclusion itself
(sections 3 and 4) does not use it.

**Invariance of domain is not a separate input.** Hatcher's proof of Thm 2B.3 (read) deduces it from
Prop 2B.1(b) in a few lines: for `x` in the open `U`, `S^n - h(∂D^n)` has two path-components, namely
`h(D^n - ∂D^n)` and `S^n - h(D^n)`, so `h(D^n - ∂D^n)` is open. So step 4 needs only Jordan, already
read for step 1. The collar's independent classical inputs are therefore **Jordan** and **Schoenflies**,
not three theorems.

## 6. Part D: the `(T')` variant (conditional)

On `B = [2, 5] x S^1` let `r(j, lambda) = lambda_+(j, lambda) - lambda - n - gamma_0`, the lifted
first coordinate of `F` minus an integer and the golden ratio modulo one. Assume

> **(T')** `|r_j| >= m >= 10` and `|r_lambda| <= kappa m` with `kappa <= 1/200` on `B`.

This is scale-free in the band width `d`: by note 185 (5) the ratio is `|r_lambda| / |r_j| <= 44 q`
with `q = C p^4`, independent of `d` (program: `the_lambda_to_j_ratio_is_scale_free_and_small`).
**J1 (note 185 (5)) read; not re-derived.** The ratio bound is a join, not a program fact: note 185
(5) states the `O(p^4)` relative error only through derivatives in `j` and `z`, so differentiating it
in `lambda` is **J2**, read, not shown (r2-g3 lists J1 and J2 separately and flags J2 as an open join).
`lambda_+` is **J3**, the degree-one lift of note 184 section 4, read in part; H-ROUND2/ROUND3 flag the
`d`-uniform lift as resting on the refuted-as-posed shear chart for small `d`, so the circle-location
step inherits that conditionality and no more. The `C^1` regularity of `r` in `j` is **J4**, read
(note 185).

Choosing `n` so that `|r(7/2, lambda)| <= s` and
`m |c - 7/2| <= |rho| + s <= 1 + s` gives `3.3 < c < 3.7` (program:
`the_graph_location_constants_are_inside_the_strip`, `the_fixed_offset_location_is_still_inside_the_strip`,
`the_scale_free_location_bound`, `the_fixed_offset_location_bound`), `C` inside `B` (program:
`the_invariant_circle_lies_in_the_band`), and the ends outside the band on opposite sides (program:
`the_scale_free_ends_are_outside_the_band`, which now covers **both** signs of the twist). Since
`|r_j| >= m > 0` on the connected `B`, `r_j` keeps one sign on `B`.
**If `r_j >= m` (increasing `r`)**: `r(5) >= r(7/2) + 3m/2 >= 3m/2 - s > 1` and
`r(2) <= r(7/2) - 3m/2 <= s - 3m/2 < -1`, so `{j : r(j, lambda) < 0} = [2, c(lambda))` and
`c = sup {j : r(j, lambda) < 0}`. **If `r_j <= -m` (decreasing `r`)** — the case the earlier pass left
unstated — the same estimates hold with the labels swapped, `r(5) < -1 < 1 < r(2)`, so
`{j : r(j, lambda) > 0} = [2, c(lambda))` and `c = sup {j : r(j, lambda) > 0}`. In both cases
continuity gives `r(c, lambda) = 0`, and strict monotonicity (`|r_j| >= m`) makes the zero unique. So
the invariant circle of Herman is the graph of a continuous `c` with `3.3 < c < 3.7`, and `F(C) = C`.
**J5 (Herman, note 184 section 4) read as a statement; its proof not read.** With `F(C) = C`, (E') from
`S` (Theorem 5) and Theorem 1 give the barrier: the `(T')` variant reduces to Herman + note 185 (5) +
IVT + `S`, with no extension and no classical theorem. (Herman is the one place where `F(C) = C` is
produced; the barrier itself is what sections 3 and 4 prove.)

## 7. A precise obstruction: the collar is Schoenflies

The collar of section 5 is not a technical convenience that could be replaced by elementary arguments.
Its output contains a Schoenflies statement.

**Proposition O.** Let `F` be a band map whose low edge is `C_a = F({a} x S^1)`, and suppose `F` has an
end-preserving homeomorphic extension `F~` of `A`. Then `F~({j <= a})` is a closed disc with boundary
`C_a`, i.e. the closure of the low complementary region of `C_a` in `A` is homeomorphic to the closed
disc `{j <= a}`, by a homeomorphism carrying `{j = a}` onto `C_a`.

*Proof.* `{j <= a}` is a closed disc with boundary the circle `{j = a}` (programs of the sibling
leaves), and `F~` is a homeomorphism of `A` carrying it onto `F~({j <= a})`, whose boundary is
`F~({j = a}) = C_a`. QED.

**Why this obstructs.** "The closure of a complementary region of a simple closed curve in the plane
is a disc, by a homeomorphism fixing the curve" **is** the Jordan-Schoenflies theorem. So a proof of
the collar must contain a proof of Schoenflies; the collar is not weaker than Schoenflies. Schoenflies
is a genuine topological theorem and not a tautology: its analogue in one dimension up is false (the
Alexander horned sphere is an embedded `S^2` in `S^3` whose complementary regions are not discs;
this is named, read as a statement, and not used). Its proofs are long (Thomassen, Moise, Newman,
Cairns, Caratheodory); none is elementary. Consequently the collar cannot be moved out of the
"proved-conditional" column by any amount of the elementary toolkit, and the choice the task names is
real: **Strategy B pays Schoenflies; the band-level barrier of sections 3 to 4 pays nothing.**

## 8. Sorries, joins, strict closure, checks

- **Proved, no joins, no `sorry`.** Section 3 (the graph barrier: Lemma B, Theorem 1, Corollary 4,
  Theorem 2, Theorem 5) and both counterexamples (3.3, 3.4). These use E1 to E3 alone, which are
  Lemmas 0, 1, 3 of [h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md),
  proved from the definitions of continuity and connectedness. **This is the lemma as asked**, and it
  is closed modulo an independent second-agent check.
- **Proved modulo the read Jordan theorem + winding.** Section 4 (the general essential-curve barrier).
- **Conditional.** Section 5 (the collar) rests on the read Jordan and Schoenflies facts and the
  boundary-matching glue; section 6 (`(T')`) rests on Herman (J5), note 185 (5) (J1), its
  `lambda`-derivative (J2), the degree-one lift (J3) and the `C^1` regularity (J4), read as statements
  or in part.
- **Inherited from the parent h5.** `Z1` to `Z6` and `P1` to `P5` (h5's junctions and parameters) are
  not re-checked here; the leaf uses only the `Z2` reading (retained nodes lie in `B`) and the step
  bound `S`.
- **No `sorry` in the program.** chemlean cannot state continuity, connectedness or homeomorphism, so
  the topology is the words above; the program checks the real-number algebra and the two counterexample
  inequalities. `uv run chemlean` on it prints `ok (22 theorems; resting 16 on assumptions)`, and
  `--sorries` prints the same line and lists **no `sorry`**.
- **Joins by reading.** Section 1's table: Jordan (Hatcher 2B.1, proof read), invariance of domain
  (Hatcher 2B.3, proof read, a corollary of 2B.1), winding/degree (Hatcher 1.7, proof read), the
  degree-winding identification (r3-k8-essential-jordan), and Schoenflies (Thomassen 3.1 / Wikipedia,
  statement read, polygonal-case outline read, proof not read). The `(T')` variant adds J1 (note 185
  (5)), J2 (its `O(p^4)` relative error differentiated in `lambda`, needed by the ratio bound), J3 (the
  degree-one lift of `lambda_+`, read in part; the `d`-uniform lift is H-ROUND2/ROUND3's
  shear-chart conditionality), J4 (`C^1` regularity of `r`) and J5 (Herman), all read as statements or
  in part.
- **Strict closure: no.** Section 3 is closed; but section 4 carries the read Jordan/winding, section 5
  carries the read Schoenflies (and by Proposition O any collar proof must), section 6 carries Herman,
  and no independent second agent has checked the whole argument. Under the repo's rule this leaf is
  **proved-conditional**.
- **What would close the rest.** Reproduce Schoenflies (or read a proof end to end) for section 5;
  read Herman for section 6. The barrier of section 3 needs neither.
- `general_theorem.chem.py` was not run for `--sorries`: this leaf touches no file it uses. No float run
  is used. No file other than this leaf and its program was edited.
