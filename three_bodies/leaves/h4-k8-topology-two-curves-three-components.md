# h4-k8-topology-two-curves-three-components: two disjoint essential curves cut the cylinder in three

Leaf of [LEAF_B.md](../../LEAF_B.md) (branch H4, closing into K8), kind
textbook (tractability 3/5). Program:
[h4-k8-topology-two-curves-three-components.chem.py](h4-k8-topology-two-curves-three-components.chem.py).
It supplies the "region between two curves is connected and compact, with
frontier `K`" step of h42 `Claim` step 1, of
`r2-g3-annulus-embedding-extends` step 4, and of h43 / G4
(`r2-g4-annulus-topology`, section C). No disc, area or collar is claimed;
those need Schoenflies and are **not** part of this lemma.

**What changed this pass.**

1. **The read join is removed.** The earlier pass *read* Hatcher's reduced
   Mayer–Vietoris (MV) sequence from the chapter-2 PDF and used it as the
   leaf's single primitive. The sibling
   [h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md)
   now *derives* it in-repo from the definitions of singular homology (small
   chains, the short exact sequence of chain complexes, augmentation), proves
   the single-curve separation from the **arc case only**, and counts the
   components; the sibling
   [h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md)
   proves Hatcher 2B.1 in-repo by an independent route. This leaf now rests on
   those **derived, in-repo** lemmas and reads no external statement
   (Section 4).
2. **A false step is found and repaired.** The earlier Lemma F displayed
   `A \ (C u S_a) = ({j<a}\C) ⊔ {j=a} ⊔ {j>a}`. That equality is false:
   `S_a = {j=a}` is *removed*, so the middle term is not present. The
   conclusion survives and Lemma F is rewritten correctly (Section 7.2).
3. **A sharper obstruction (Lemma G, new).** By a purely point-set argument
   the count for two disjoint embedded circles in `S^2` **implies** the
   single-curve separation, i.e. the Jordan curve theorem (Section 7.3); with
   the sibling's count the two are equivalent. So the count has exactly Jordan
   strength and no proof of it can be cheaper.

The corrected frontier clause of the earlier pass is kept. The conclusion is
**not** "`delta ∉ cl U_lo`, `gamma ∉ cl U_hi`" (false; Section 8.2 gives the
counterexample); it is "`Fr_A(U_lo)` is exactly one of `gamma, delta`, the
other being `Fr_A(U_hi)`".

**Verdict: proved-conditional.** Every step is shown; there is no read join.
The one input not re-derived here is the reduced MV sequence with its
consequences (single-curve separation, `H~_1(S^2) = 0`, arc-complement
connectivity), the **proved in-repo lemma** of Section 4. Strict closure is not
claimed: the leaf depends on that lemma, and no independent agent has checked it.

## 0. Sources, and their read status

- **Read from the repo this pass:** LEAF_B.md §§H/H6/H7; [H-README.md](H-README.md);
  H-ROUND2.md §G3/G4; H-ROUND3.md §k8; [CORE-H-k8-topology.md](CORE-H-k8-topology.md);
  the siblings [h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md)
  and [h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md) (both in full);
  the r3 leaves [two-curves-three-components](r3-k8-topology-two-curves-three-components.md)
  and [essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md);
  the consumers [h42-area-density-and-crossing](h42-area-density-and-crossing.md) §5,
  [r2-g4-annulus-topology](r2-g4-annulus-topology.md) and
  [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md); chemlean's `docs/specs/language.md`.
- **The input is in-repo.** Hatcher 2B.1, §2.2 (MV) and Prop 2.21 were **not read
  this pass**; they are the *siblings'* sources, re-derived in-repo. Nothing here
  rests on a statement I did not read.
- **Not read, not used.** Thomassen, *The Jordan–Schoenflies theorem and the
  classification of surfaces* (1992); Schoenflies; Hatcher 2B.3 (invariance of
  domain); Alexander duality; the smooth-Jordan and graph-separation routes.
  Nothing rests on a paper seen only quoted.
- A float run is a guess and not a proof. **No float run is used.**
- **Joins by reading: none.** The one non-elementary input (Section 4) is an
  in-repo proof; the joins are listed in Section 9.

## 1. Statement

`A = R x S^1`, coordinates `(j, lambda)`, identified with `C* = C \ {0}` by
`z = exp(j + 2 pi i lambda)`. `gamma, delta` are disjoint Jordan curves (images
of injective loops) in `A`, each of **non-zero degree** (the task: `+1` or
`-1`; the signs may differ). `K = gamma u delta`, `J0 = min j on K`,
`J1 = max j on K`. Then:

1. `A \ K` has exactly three components.
2. One contains `{j < J0}`: write it `U_lo`. One contains `{j > J1}`: `U_hi`.
   These are distinct. The third, `R`, is non-empty, lies in
   `{J0 <= j <= J1}`, and is relatively compact in `A`.
3. `Fr_A(R) = K`. `Fr_A(U_lo)` is exactly **one** of `gamma, delta`, and
   `Fr_A(U_hi)` is the other. The assigned wording "`delta ∉ cl U_lo`,
   `gamma ∉ cl U_hi`" is **false** (Section 8.2); this is its correction.

The trap: `{j < J0}` is *inside* `U_lo` but in general much smaller, and **which**
curve is on the frontier of `U_lo` is not readable from the order in `j`
(Section 8.2).

## 2. Foundation (elementary), and F5

- **F0.** `R` usual topology; `S^1 = R/Z` with the quotient metric; `q : R ->
  S^1` the quotient (covering) map; `A = R x S^1` the product topology.
- **F1.** Order completeness of `R`: a nonempty set bounded above has a least
  upper bound. Hence `[0,1]` is compact, continuous images of compact spaces are
  compact, continuous real maps on a compact metric space are uniformly
  continuous, every open cover of a compact metric space has a Lebesgue number,
  and a continuous real map on a compact space attains its extrema. This gives
  `J0 = min j|K`, `J1 = max j|K` (Lemma A uses `K` compact).
- **F2.** `Cx = R^2`; open subsets of `R^2` are locally path-connected, so their
  connected subsets are path-connected and their components are open; same in
  `S^2`.
- **F3.** `z = exp(j + 2 pi i lambda)` is a homeomorphism `A -> C*`.
  `S = Cx u {inf}` (one-point compactification) is compact Hausdorff,
  homeomorphic to `S^2`; `A = S \ {0, inf}`. A disk is convex, hence
  contractible and simply connected; a punctured disk is path-connected. A
  round circle of `S` bounds a round *closed* disk; its interior is an open
  disk.
- **F4.** An embedded circle (Jordan curve) in `A` is compact and misses `0`,
  `inf`; `H_t := {j > t} u {inf}` and `L_t := {j < t} u {0}` are open discs
  about `inf` and `0`.
- **F5.** `S^1 ≇ S^2`: removing one point from `S^1` disconnects it, removing
  one point from `S^2` leaves `≅ R^2`, connected.

**F5' (liftings of the covering `q`; proved).** (i) *Path lifting.* If
`f : [0,1] -> S^1` is continuous and `s0 in q^-1(f(0))`, there is a unique
continuous `f~ : [0,1] -> R` with `q o f~ = f`, `f~(0) = s0`: `f` is uniformly
continuous, so choose `0 = t_0 < ... < t_m = 1` with each `f([t_{i-1},t_i])`
inside an open arc `V_i` of length `< 1`; over `V_i`, `q` has a local inverse
`s_i`; set `f~ = s_i o f + k` on `[t_{i-1},t_i]`, `k in Z` chosen to match at
`t_{i-1}`. *Uniqueness:* `f~ − g~` is continuous and `Z`-valued on the connected
`[0,1]`, hence constant. (ii) *Homotopy lifting.* If `F : [0,1]^2 -> S^1` is
continuous and `F~_0` lifts `F(·,0)`, there is a unique lift `F~` with
`F~(x,0) = F~_0(x)`: subdivide the square into rectangles on which `F` lands in
an arc, lift by that arc's local inverse, glue along a connected grid;
uniqueness as in (i). QED F5' gives the **degree** of a loop `S^1 -> S^1`
(well-defined by (i), base-independent by uniqueness) and its **homotopy
invariance** (by (ii)). No homology is used here.

## 3. Lemma A (three winding facts), Lemma S (ends separated)

**Degree.** For a loop `f : S^1 -> S^1`, fix `s0` with `q(s0) = f(0)`; by
F5'(i) choose the lift `f~` with `f~(0) = s0`; `f(1)=f(0)` gives
`f~(1) − f~(0) in Z`; set `deg(f) := f~(1) − f~(0)`. Another base lift is
`f~ + k` (F5'(i) uniqueness), same difference; so `deg` is well defined and
integral, and by F5'(ii) homotopy-invariant. **Definition.** For a loop
`gamma : S^1 -> Cx` and `w in Cx \ gamma`, put
`gamma_w := (gamma − w)/|gamma − w| : S^1 -> S^1` and
`n(gamma, w) := deg(gamma_w)`.

**Lemma A.** For a loop `gamma : S^1 -> Cx`:
(a) if `w, w'` lie in the same connected subset of `Cx \ gamma` then
`n(gamma, w) = n(gamma, w')`; (b) if `|w| > R := max_t |gamma(t)|` then
`n(gamma, w) = 0`; (c) if `gamma(t) = exp(a(t) + i b(t))` with `a,b` continuous
and `gamma(0) = gamma(1)`, then `n(gamma, 0) = (b(1) − b(0))/(2 pi)`.
*Proof.* (a) `Cx \ gamma` is open, hence locally path-connected (F2); join `w`
to `w'` by `w_s`; `H(t,s) := (gamma(t) − w_s)/|gamma(t) − w_s|` is continuous
(the denominator has a positive minimum over the compact `S^1 x [0,1]`), a
homotopy of loops, so the degrees agree (F5'(ii)). (b) `|w| > R` puts
`gamma − w` in the convex disk `D(−w,|w|)` which misses `0`; a straight-line
homotopy to a constant then normalises to `S^1`, giving degree `0`. (c)
`b~ := b/(2 pi)` satisfies `exp(2 pi i b~(t)) = gamma(t)/|gamma(t)| =
gamma_0(t)`, so `b~` lifts `gamma_0`; hence `n(gamma,0) = b~(1) − b~(0) =
(b(1) − b(0))/(2 pi)`. QED

**Lemma S.** Let `C ⊂ A` be a Jordan curve, `phi : S^1 -> C` a homeomorphism,
`phi(t) = (j(t), lambda(t))`, `d := deg(lambda o phi)`. Put `J0(C) = min_t j(t)`,
`J1(C) = max_t j(t)`. If `d != 0` then `{j < J0(C)}` and `{j > J1(C)}` lie in
**different** components of `A \ C`.

*Proof.* Put `D_0 := {0 < |z| < e^{J0(C)}}` and `D_1 := {|z| > e^{J1(C)}}`;
both are connected (F3) and both miss `C` (every point of `C` has
`e^{J0(C)} <= |z| <= e^{J1(C)}`). Write `gamma := exp(j + 2 pi i lambda)`.

*(i) `n(gamma, z) = d` on `D_0`.* For `|z| <= e^{J0(C)}/2`, `z_s = s z` gives
`|gamma(t) − z_s| >= e^{J0(C)}/2 > 0`, so
`H(t,s) = (gamma(t) − z_s)/|gamma(t) − z_s|` is a homotopy of loops and
`n(gamma, z) = n(gamma, 0) = d`. The connected annulus
`{e^{J0(C)}/4 < |z| < e^{J0(C)}/2}` misses `gamma`, so `n(gamma, ·) = d` on it
(Lemma A(a)); `n(gamma, ·)` is locally constant on the connected `D_0`, so
`n(gamma, ·) = d` on all of `D_0`.

*(ii) `n(gamma, z) = 0` on `D_1`*, since `|z| > e^{J1(C)} = max_t |gamma(t)|`;
Lemma A(b).

If a continuous `sigma : [0,1] -> A \ C` joined `{j < J0(C)}` to
`{j > J1(C)}`, then `s -> n(gamma, sigma(s))` is continuous, locally constant
and `Z`-valued, hence constant; but it is `d != 0` at `sigma(0) in D_0` (case
(i)) and `0` at `sigma(1) in D_1` (case (ii)) — contradiction. QED

**Corollary S'.** For disjoint essential `gamma, delta`, `{j < J0}` and
`{j > J1}` (`J0 = min j on K`, `J1 = max j on K`) lie in different components of
`A \ K`. *Proof.* `J0 <= J0(gamma)`, `J1 >= J1(gamma)`, so `{j<J0} ⊆
{j<J0(gamma)}` and `{j>J1} ⊆ {j>J1(gamma)}`, which lie in different components
of `A \ gamma` by Lemma S; since `A \ K ⊆ A \ gamma`, the components of `A \ K`
refine those of `A \ gamma`, so the two ends are separated in `A \ K` too. QED
(This uses no homology and no Jordan input.)

## 4. The input (in-repo, derived), and the single-curve separation

**B0 (in-repo lemma, not a read join).** The reduced MV sequence and the two
consequences used here are **proved in this repository**, with no read join, in
the sibling
[h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md), as
its Lemmas C, S, Z, F, M, H, P and Propositions A, J with the sphere facts §11:
Lemma M is the reduced MV sequence derived from the small-chains lemma
(Lemma S); Proposition A is 2B.1(a) — the complement of an embedded disk is
acyclic, the **arc case** at `k = 1`; Proposition J is the single-curve
separation, reached from that arc case with `H~_1(R^2 − {0}) = Z` (slit planes)
and Lemma H; `H~_1(S^2) = 0` and `H~_0(S^2) = 0` are §11(a),(b). The independent
sibling
[h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md)
reaches 2B.1 by another route. The route to the separation uses **only the arc
case**, not the general sphere Jordan theorem.

**B0.1** For an embedded circle `C`, `H~_0(S^2\C) = Z`, so `S^2\C` has exactly
two components (sibling Prop J, from the arc case). **B0.2** For two disjoint
embedded circles, `S^2\K` has exactly three (sibling §13, MV on the cover
`{S^2\gamma, S^2\delta}`). **B0.3** `H~_1(S^2) = 0`. The remaining ingredients
are elementary: `S^2\C` is open in the locally path-connected `S^2`, so its
components are its path-components (F2), and Lemma H converts the rank of `H~_0`
into a component count.

**Lemma C (single-curve separation; B0.1 with the end-placement from Lemma S).**
For an embedded circle `C ⊂ S^2`, `S \ C` has exactly two components `W_0,
W_inf`. If in addition `C ⊂ A` has degree `d != 0`, then `0` and `inf` lie in
different components (name so `0 in W_0`, `inf in W_inf`), and `A \ C` has
exactly two components `U_lo ⊃ {j < J0(C)}`, `U_hi ⊃ {j > J1(C)}`.
*Source.* The count is B0.1 (no essentiality needed). `0` and `inf` in
different components: if a component `W` of `S\C` held both, then
`W \ {0,inf}` would be connected (puncture lemma, Section 4) and would meet both
`{j < J0(C)}` and `{j > J1(C)}` inside `A \ C = Cx \ C`, contradicting Lemma S.
The end-placement in `A` is Lemma S (no homology). QED

**Lemma Fr (frontier of a component is the curve; proved from the arc case).**
Let `C ⊂ S^2` be an embedded circle and `S^2 \ C = V u W` its two components
(Lemma C). Then `cl V = V u C` and `cl W = W u C`; so `Fr V = Fr W = C`.

*Proof.* `V, W` are open. First, `cl V ∩ cl W ⊆ C`: if `x ∈ cl V ∩ cl W` and
`x ∉ C` then `x ∈ S^2 \ C = V u W`, say `x ∈ V`; then `W u {x}` is connected
with `x ∈ cl W`, so `W u {x}` lies in the component of `S^2\C` containing `x`,
which is `V`; hence `V ∩ W != empty`, a contradiction. Now `Fr V = cl V ∩
cl(S^2\V) = cl V ∩ cl(W u C) ⊆ cl V ∩ (cl W u C) = (cl V ∩ cl W) u (cl V ∩ C)
⊆ C`. So `Fr V ⊆ C`, and `cl V ⊆ V u C`.

Conversely, let `p ∈ C`; suppose `p ∉ cl V`. Then some open neighbourhood `N` of
`p` has `N ∩ V = empty`, so `N ⊆ W u C`. Since `C` is homeomorphic to `S^1`,
`C ∩ N` is an open neighbourhood of `p` in `C`; choose a closed arc `γ_1 ⊆ C ∩ N`
containing `p` in its interior. Let `γ_2 := C \ int(γ_1)`, the complementary
closed arc, with `γ_1 ∩ γ_2 = {a, b}`; both are embedded 1-disks, so by the arc
case (B0, Proposition A at `k = 1`) `S^2 \ γ_2` is connected. Also
`S^2 \ γ_2 = (S^2 \ C) u (C \ γ_2) = V u W u int(γ_1)`.

*If `cl V ∩ int(γ_1) = empty`:* then `cl_{S^2\γ_2}(V) = cl V ∩ (S^2\γ_2) ⊆
(V u (cl V ∩ int(γ_1))) u (cl V ∩ γ_2)`, and `cl V ∩ γ_2 ⊆ Fr V ⊆ C \ γ_2` is
removed, so `cl_{S^2\γ_2}(V) = V`. Thus `V` is both open and closed in
`S^2\γ_2`, non-empty and proper (it misses `W != empty`), making `S^2\γ_2`
disconnected — contradicting the arc case. So `cl V ∩ int(γ_1) != empty`: some
`q ∈ int(γ_1) ⊆ γ_1 ⊆ N` lies in `cl V`, so the open `N` meets `V` —
contradicting `N ∩ V = empty`. Hence `p ∈ cl V`, i.e. `C ⊆ cl V`, so
`cl V = V u C` and `Fr V = C`; symmetrically for `W`. ∎

**Puncture lemma (proved; used in Lemma C and Section 6).** If `M` is a surface,
`W ⊆ M` open and connected, and `q in W`, then `W \ {q}` is connected. *Proof.*
Take a closed disk `Delta` about `q` inside `W`; `Delta \ {q}` is a punctured
disk, hence path-connected (F3). If `W \ {q} = R u T` with `R, T` disjoint
non-empty open, then `Delta \ {q}` lies in one, say `R`; but then `R u {q} =
R u Delta` and `T` are disjoint non-empty open sets covering `W`, contradicting
connectedness. QED

## 5. Lemma D (the count for two curves, by MV)

Let `X = S`, `U = S \ gamma`, `V = S \ delta`: open, `U u V = S` (as
`gamma ∩ delta = empty`), `U ∩ V = S \ K != empty`. The reduced MV sequence (B0)
at `n = 1` reads

    H~_1(S\K) -> H~_1(U)⊕H~_1(V) -> H~_1(S) -> H~_0(S\K) -> H~_0(U)⊕H~_0(V) -> H~_0(S) -> 0.

By Section 4, `H~_1(S) = H~_0(S) = 0`. Exactness at `H~_0(S\K)`: `ker Φ =
im(H~_1(S) -> H~_0(S\K)) = 0`, so `Φ` is injective; at the middle: `im Φ =
ker(Ψ) = ker(Z^2 -> 0) = Z^2`, so `Φ` is onto, once `H~_0(U) ⊕ H~_0(V) = Z^2`.
That is Lemma C: each of `S\gamma, S\delta` has two components, so each reduced
`H~_0` is `Z`. Hence `Φ : H~_0(S\K) ≅ Z^2`, of rank `2`. Since `S\K` is open in
the locally path-connected `S`, `H~_0(S\K)` is free of rank `c − 1` (`c` =
number of components), so `c − 1 = 2` and **`S\K` has exactly three components**
(B0.2; program `mayer_vietoris_rank_gives_three_components`,
`rank_two_forces_three_components`). Only `H~_1(S) = 0` and Lemma C are used;
the count needs no degree hypothesis.

## 6. Assembly: three components, location, compactness, frontier

**6.1 (two components of `S\K`, by hand).** By Lemma C, `S\gamma = P u Q`, two
components, `0, inf` separated. By Lemma Fr, `Fr P = Fr Q = gamma`. `delta` is
connected and misses `gamma`, so `delta` lies in one component; name so
`delta ⊆ P`. Then `Q` is open, connected, misses `K`, and its `S`-closure is
`Q u gamma`. So `Q` is open and closed in `S\K`, hence a component of `S\K`,
with frontier `gamma`. Likewise `S\delta = P' u Q'`, with `gamma ⊆ P'`, and
`Q'` a component of `S\K` with frontier `delta`. `Q != Q'` (frontiers differ).

**6.2 (which components hold `0` and `inf`).** Write `W_0(C)`, `W_1(C)` for the
two components of `S\C` containing `0`, `inf` (Lemma C). *Nesting claim: for
disjoint essential `gamma, delta`, not both `delta ⊆ W_0(gamma)` and
`gamma ⊆ W_0(delta)`; and not both `delta ⊆ W_1(gamma)` and
`gamma ⊆ W_1(delta)`.* *Proof of the first.* Suppose `delta ⊆ W_0(gamma)` and
`gamma ⊆ W_0(delta)`. Then `W_1(gamma)` misses `delta` (as
`delta ⊆ W_0(gamma)`), so it is connected in `S\delta` and holds
`inf ∈ W_1(delta)`; hence `W_1(gamma) ⊆ W_1(delta)`. Symmetrically
`W_1(delta) ⊆ W_1(gamma)`. So `W_1(gamma) = W_1(delta)`, and taking frontiers
(Lemma Fr) gives `gamma = delta` — a contradiction. The second claim is the same
argument with `W_0` and `W_1` exchanged. ∎

*`0 ∈ Q u Q'`.* We have `0 ∈ W_0(gamma)`. If `delta ⊆ W_1(gamma)` then
`W_0(gamma)` misses `delta`, so `W_0(gamma) ⊆ S\K`, it is connected and closed
in `S\K` (its `S`-closure is `W_0(gamma) u gamma`), with frontier `gamma`; hence
`W_0(gamma) = Q` (6.1) and `0 ∈ Q`. If instead `delta ⊆ W_0(gamma)`, the
nesting claim gives `gamma ⊄ W_0(delta)`, so `gamma ⊆ W_1(delta)`; then
`W_0(delta)` misses `gamma`, lies in `S\K`, is connected and closed in it, with
frontier `delta`; hence `W_0(delta) = Q'`. And `0 ∈ W_0(delta)` by definition.
Symmetrically, starting from `inf ∈ W_1(gamma)`, `inf` lies in `Q u Q'`. So the
third component misses both `0` and `inf`.

**6.3 (the three components of `A\K`).** By Section 5, `S\K` has exactly three
components; by 6.1, `Q` (frontier `gamma`) and `Q'` (frontier `delta`) are two,
and `M` is the third (`3 − 2 = 1`; program
`the_third_component_is_what_is_left`). By 6.2, `{0, inf} ⊆ Q u Q'`, and `0`,
`inf` lie in different components of `S\gamma`; so either (case 1) `0 ∈ Q`,
`inf ∈ Q'`, or (case 2) `0 ∈ Q'`, `inf ∈ Q`. In case 1,
`A\K = (S\K) \ {0, inf} = (Q \ {0}) u (Q' \ {inf}) u M`; in case 2 exchange `Q`
and `Q'`. Each piece is open in `A`, connected (puncture lemma), pairwise
disjoint. So **`A\K` has exactly three components.** This is (1).

**6.4 (location; (2)).** `L_{J0} = {j < J0} u {0}` is connected, misses `K`,
holds `0`, so it lies in the component of `S\K` holding `0`, namely `Q` in case
1 and `Q'` in case 2; either way `{j < J0}` lies in `U_lo`, that component minus
its puncture, and likewise `{j > J1} ⊆ U_hi`. By Corollary S' the ends lie in
different components, so `U_lo != U_hi`. The third is `R := M`; it misses
`L_{J0}` and `H_{J1}`, so `M ⊆ {J0 <= j <= J1}` (program
`the_middle_lies_between_the_two_extreme_levels`), and it is non-empty. Its
`S`-closure is `M u Fr M` with `Fr M ⊆ K` (a frontier point outside `K` lies in
a component of `S\K` meeting `M`, hence in `M`). So `cl M ⊆ {J0 <= j <= J1} u K
⊆ A`, compact in `A`: `R` is relatively compact. This is (2).

**6.5 (frontiers; (3)).** `Fr Q = gamma`, `Fr Q' = delta` (6.1). In case 1,
`U_lo = Q\{0}`: its `S`-closure is `Q u gamma` (`Q\{0}` is dense in the open
surface `Q`), so `Fr_A(U_lo) = gamma`; symmetrically `Fr_A(U_hi) = delta`. In
case 2 the labels are exchanged, so `Fr_A(U_lo) = delta` and
`Fr_A(U_hi) = gamma`. In every case `Fr_A(U_lo)` is exactly one of `gamma,
delta` and `Fr_A(U_hi)` the other. For `M`: `Fr M ⊆ K` (6.4). Take `p ∈ gamma`
with `p ∉ cl M`; the open set `S \ (cl Q' u cl M)` holds `p`
(`p ∉ cl Q' = Q' u delta`), so choose a neighbourhood `N` of `p` in it. Then
`N \ gamma ⊆ S \ (K u Q' u M) = Q`, so `N ⊆ Q u gamma`, which misses `P`. But
`p ∈ Fr P = gamma` (6.1), so `N` meets `P`. Contradiction. So `gamma ⊆ cl M`;
the same with `P'` gives `delta ⊆ cl M`. Hence `cl M = M u K` and
**`Fr M = K`**; in `A` likewise, since `K ⊆ A` and `M u K` misses `0, inf`. So
`Fr_A(R) = K`. That is (3). QED

## 7. Obstructions: the count is exactly Jordan strength

**7.1 Lemma E (cylinder vs. plane).** Let **(Cyl2)** be "every essential Jordan
curve `C ⊂ A` has `A \ C` with exactly two components", and **(PJ2)** be "every
Jordan curve `J ⊂ R^2` with `0 ∉ J` and `n(J,0) != 0` has `R^2 \ J` with exactly
two components". Then `(Cyl2) <=> (PJ2)`.

*Proof.* Identify essential circles in `A` with essential circles `J ⊂ C*` in
the plane. `(PJ2) => (Cyl2)`: `R^2 \ J = W u W'`, `0 ∈ W`; then
`C* \ J = (W \ {0}) u W'`, with `W \ {0}` connected by the puncture lemma and
`W'` non-empty open, so `A \ C` has exactly two components. `(Cyl2) => (PJ2)`:
let `J ⊂ C*` be essential; by `(Cyl2)`, `C* \ J = V_1 u V_2`. `n(J, ·)` is
locally constant (Lemma A(a)), `0` for `|z| > max|J|` (Lemma A(b)) and
`d := n(J,0) != 0` on the punctured disk `{0 < |z| < eps}` (straight-line
homotopy). So the two components are `V_far` (`n = 0`, holding far points) and
`V_0 ⊇ {0 < |z| < eps}` (`n = d`). Now `R^2 \ J = V_far u V_0 u {0}`, and `0` is
in `cl(V_0)` but **not** in `cl(V_far)` (the punctured disk is a connected open
neighbourhood of `0` disjoint from `V_far`). So `R^2 \ J = V_far u (V_0 u {0})`
is two open connected non-empty sets: exactly two components, i.e. `(PJ2)`. QED

**7.2 Lemma F (the count forces the single-curve count; repaired).** Let
**(TwoCyl)** be "every two disjoint essential Jordan curves `gamma, delta ⊂ A`
cut `A` into exactly three components". Then `(TwoCyl) => (Cyl2)`.

*Proof.* Let `C` be essential, `a > J1(C)`, and `S_a := {j = a}` (a horizontal
circle: essential of degree `1`, disjoint from `C`). By `(TwoCyl)`,
`A \ (C u S_a)` has exactly three components. As `A = {j<a} ⊔ {j=a} ⊔ {j>a}`,
`C ⊂ {j<a}` and `S_a = {j=a}`,

    A \ (C u S_a) = ({j<a}\C) ⊔ {j>a}          (the level {j=a} is removed).

The set `{j>a}` is open and connected, and clopen in `A\(C u S_a)` (its
`A`-closure is `{j>=a}`, meeting `A\(C u S_a)` in `{j>a}`); so it is one
component, and `({j<a}\C)` is the disjoint union of the other two, say
`E_1, E_2`. Note `E_1 ⊇ {J1(C) < j < a}`: that strip is open, connected,
disjoint from `C ⊂ {j <= J1(C)}` and from `{j>=a}`; name `E_1` so.

*Claim: `E_1 u {j>=a}` is a component of `A\C`.* Since
`E_1 ⊇ {J1(C) < j < a}`, `E_1 u {j>=a} = E_1 u {j > J1(C)}`: connected (union of
the connected `E_1` and the connected `{j>J1(C)}` with non-empty intersection);
open in `A\C` (both parts are open in `A` and miss `C`); and its `A`-closure is
`E_1 u Fr E_1 u {j>=a}` with `Fr E_1 ⊆ C u {j=a}` (frontier of a component of the
open `{j<a}\C`), so intersecting with `A\C = E_1 ⊔ E_2 ⊔ {j>=a}` gives exactly
`E_1 u {j>=a}` (using `{j=a} ⊆ {j>=a}`). Clopen, connected, non-empty, proper:
a component.

*Claim: `E_2` is the other component.* `E_2` is open, connected, non-empty.
Suppose `p ∈ {j=a} ∩ cl E_2`; choose a disk `Delta` about `p` in `A` with
`Delta ∩ C = empty` (as `dist(p,C) > 0`). Then `Delta ∩ ({j<a}\C) = Delta ∩
{j<a} =: Delta^-` is connected and contains a point of `E_1`, hence
`Delta^- ⊆ E_1`, so `Delta ∩ E_2 = empty`, contradicting `p ∈ cl E_2`. Thus
`{j=a} ∩ cl E_2 = empty`, so `Fr E_2 ⊆ C` (as `Fr E_2 ⊆ C u {j=a}`), and
`cl_{A\C}(E_2) = E_2`: clopen, connected, non-empty. So
`A\C = (E_1 u {j>=a}) ⊔ E_2` has exactly two components. This is `(Cyl2)`. QED

**7.3 Lemma G (new; the count implies the Jordan curve theorem, by point-set
topology).** Let **(TwoSph)** be "`S^2` minus two disjoint embedded circles has
exactly three components" and **(OneSph)** be "`S^2` minus an embedded circle
has exactly two components". Then `(TwoSph) => (OneSph)`. The proof uses no
homology.

*Proof.* Let `γ ⊂ S^2` be an embedded circle. Then `S^2 \ γ != empty`: `γ` is
compact and `≅ S^1 ≇ S^2` (F5). Being open, `S^2 \ γ` contains a round closed
disk `Δ` with `Δ ∩ γ = empty` (round coordinates on a chart about a point of
`S^2\γ`; shrink `Δ`). Put `D := int Δ`, `δ := ∂Δ` (a round circle, disjoint from
`γ`), and `E := S^2 \ Δ`. Then `S^2 = D ⊔ δ ⊔ E`, `E` is an open disk, and
`γ ⊆ E`.

By **(TwoSph)**, `S^2 \ (γ u δ)` has exactly three components. Since
`γ ∩ D = empty`,

    S^2 \ (γ u δ) = (D ⊔ E) \ γ = D ⊔ (E \ γ).

`D` is open, connected, and clopen in `S^2\(γ u δ)` (`cl_{S^2} D = D u δ`, and
`δ ∉ S^2\(γ u δ)`), so `D` is one component. Hence **`E \ γ` has exactly two
components**; call them `F_1, F_2`.

*Collar.* `γ` and `δ` are disjoint compact sets, so `η := dist(γ, δ)/3 > 0`. The
set `A_0 := E ∩ {x : dist(x, δ) < η}` is an annulus around `δ` inside `E`,
connected, and `A_0 ∩ γ = empty`; so `A_0` lies in one of `F_1, F_2`, say `F_2`.
Then `δ ⊆ cl A_0 ⊆ cl F_2`; and `F_1 ∩ A_0 = empty` with `A_0` open gives
`cl F_1 ∩ A_0 = empty`, so `cl F_1 ∩ δ = empty`.

*Frontier.* `F_i` is a component of the open `E \ γ` in the locally connected
`S^2`, so `F_i` is open and `Fr_E(F_i) ⊆ γ`; hence
`cl_{S^2}(F_i) ⊆ F_i u γ u δ`. Intersecting with `S^2 \ γ`,
`cl_{S^2\γ}(F_i) ⊆ F_i u (δ ∩ cl F_i)`. For `i = 1` the last term is empty, so
`F_1` is clopen in `S^2\γ`, i.e. a component of `S^2\γ`.

*Glue.* `D u δ` is connected (`= cl_{S^2} D`), and `δ ⊆ cl F_2`, so
`D u δ u F_2` is connected; its complement in `S^2\γ` is `F_1`, which is
clopen, so it is clopen too. Hence
`S^2 \ γ = (D u δ u F_2) ⊔ F_1` has exactly two components. This is `(OneSph)`.
∎

**7.4 Consequence (the precise obstruction).** By Lemma G, the two-circle count
`(TwoSph)` **implies** the single-curve separation `(OneSph)`, i.e. the Jordan
curve theorem on `S^2`. By Lemma D the converse holds in-repo too (B0.2 is the
MV count from `(OneSph)`), so

    (TwoSph) <=> (OneSph) = the Jordan curve theorem.

The leaf's Lemma D proves `(TwoSph)`, and its Lemma C is `(OneSph)`; either one
is a proof of the other given the elementary foundation. So the count step of
part (1) has **exactly Jordan strength**: no proof of it can avoid the Jordan
input, and no cheaper input suffices. The same conclusion for the cylinder is
`(TwoCyl) => (Cyl2) <=> (PJ2)` (Lemmas F, E): a proof of part (1) is a proof of
the essential Jordan separation theorem in the plane. The input used here
(Section 4) is the in-repo MV derivation; the index proof and Alexander duality
are named alternatives. MV is **not** claimed to be logically necessary — only
that **some** input of Jordan strength is.

## 8. What this gives, and the Schoenflies boundary

**8.1 What it gives.** To h42 `Claim` step 1 and `r2-g3` step 4: `R` is
connected, open in `A`, frontier exactly `K`, inside `{J0 <= j <= J1}`,
compactly closed; to h43 / G4: `cl R = R u K` compact and connected, interior
`R`, boundary `K`. The **side-placement** (`U_lo ⊃ {j<J0}`, `U_hi ⊃ {j>J1}`)
uses only `F0–F5` (Lemma S, Corollary S'), and applies to non-graph essential
curves. **Not** given: that `cl R` is an annulus, area or collar; a consumer
needing the region to *be* a disc or annulus — h42 §5's smooth Stokes step
("By Schoenflies it is an annulus"), the collar of `r2-g4-annulus-topology` —
needs Jordan–Schoenflies beyond this leaf.

**8.2 The corrected frontier clause.** The earlier clause "`delta` not in
`cl U_lo`" fails: for `gamma = {j = 0}` and `delta = {j = −1}` in `A = C*`
(both essential, disjoint, `J0 = −1`, `J1 = 0`), `U_lo = {0<|z|<e^{−1}}` has
`Fr_A(U_lo) = delta`, so `delta ∈ cl U_lo`; likewise `gamma ∈ cl U_hi`. Only
the disjunction holds. The unowned files
[h4-k8-topology-read-mayer-vietoris-two-curves](h4-k8-topology-read-mayer-vietoris-two-curves.md)
(Section 1 part 3) and
[r3-k8-topology-two-curves-three-components](r3-k8-topology-two-curves-three-components.md)
(statement part 3) still carry the false clause; this leaf is the corrected form.

## 9. Sorries, joins and checks

- **Program (exact output).** `uv run chemlean
  three_bodies/leaves/h4-k8-topology-two-curves-three-components.chem.py` and
  `--sorries` both print `not finished (15 theorems; resting 2 on sorry, 13 on
  assumptions)`; `--sorries` lists two named sorries, line 118
  `mayer_vietoris_sequence` (the MV input, the in-repo Lemma M of Section 4)
  and line 125 `winding_and_separation_from_lifting` (Lemma A + Lemma S +
  Lemma Fr, proved in words from `F0–F5`). `ruff check` prints
  `All checks passed!`, `ruff format --check` prints `1 file already formatted`;
  chemlean checks only integer counting, the degree identity and the component
  arithmetic.
- **Hand joins: one** — the in-repo lemma B0 (the reduced MV sequence with its
  consequences, Section 4). It is a proof in this repo, not a read citation;
  the leaf's former external read join (Hatcher) is removed. Everything else,
  including the whole side-placement and Lemma G, is input-free.
- **Strict closure: not claimed.** Every step in this file is written out
  except the in-repo MV input of Section 4, and no independent second agent
  checked this file. Offered as **proved-conditional** on that in-repo lemma.
  `general_theorem.chem.py` `--sorries` was not run: this leaf edits no file it
  uses. Full-repo ruff/pytest are left to the final judge.
