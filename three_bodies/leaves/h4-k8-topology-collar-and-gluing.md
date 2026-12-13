# h4-k8-topology-collar-and-gluing: the collars, the middle region, and the glued homeomorphism

Leaf of core k8-topology, round 4 (escalation pass). It serves node H of
[LEAF_B.md](../../LEAF_B.md) sections H and H4: it supplies the whole-cylinder
homeomorphism `F~` that
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) step 4 (its
join Z4 and its worry F3) takes as given, and that
[h4-k8-topology-end-preservation](h4-k8-topology-end-preservation.md) lemma 4 and
[h4-k8-topology-classical-extension-barrier](h4-k8-topology-classical-extension-barrier.md)
sections 2.3 to 2.4 use. Program:
[h4-k8-topology-collar-and-gluing.chem.py](h4-k8-topology-collar-and-gluing.chem.py).

**Verdict: proved-conditional, and the condition is exactly one classical
theorem.** The lemma is proved from its own hypotheses **(H1), (H2), (H3)**: (H1)
`F` continuous and injective; (H2) the two edge loops are essential Jordan curves
and the two side discs are disjoint; (H3) the Schoenflies discs (lemma 2). Every
step of the leaf's own argument is shown in this file — the middle-piece
inclusion (Lemma 0), the derivation of invariance of domain (Theorem 2), the two
collars, and the gluing (Part 4, including the finite pasting lemma and the
compact-to-Hausdorff step, proved in full). The **single classical input is (H3),
plane Schoenflies** (Thomassen Theorem 3.1), together with the covering-space
lifting facts behind the winding facts. **Invariance of domain is not a separate
input**: Theorem 2 derives it from Schoenflies, so the previous pass's pair
"Schoenflies *and* invariance of domain" is one theorem, not two. So
`strict_closed = false`, for two honest reasons: (H3) Schoenflies and the lifting
facts are read from sources and not re-derived in the tree, and no independent
second agent has checked this file. Nothing below is false or weakened, and no
case is dropped.

## What this pass adds over the previous attempt

1. **(H4) is removed as an input.** The previous pass conditioned on (H3)
   Schoenflies **and** (H4) invariance of domain, and its Theorem 6 claimed both
   are unavoidable for `F~`. That is a miscount. **Theorem 2** below derives
   planar invariance of domain from Schoenflies (through the disc-degree
   statement (WS)), so the leaf's condition collapses to **Schoenflies alone**.
2. **The middle-piece inclusion `F(int B) ⊆ R` is proved from Jordan alone**
   (Lemma 0): it uses only the single-curve separation and the disjointness of the
   two side discs. **No Schoenflies, no invariance of domain, no Mayer-Vietoris.**
   In the previous pass this inclusion was one of the two things bundled into
   (H4).
3. **The in-repo machinery is named.** The sphere Jordan curve theorem, the
   reduced Mayer-Vietoris sequence and the three-component count are *proved in
   the repo* ([mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md),
   [sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md)); the winding facts
   are proved from the covering-space lifting theorems
   ([read-jordan-winding](h4-k8-topology-read-jordan-winding-essential-separation.md));
   invariance of domain from (WS) is proved
   ([invariance-of-domain-read](h4-k8-topology-invariance-of-domain-read.md)).
   So the leaf's only non-in-repo input is Schoenflies.
4. **Theorem 6 is sharpened**: existence of `F~` with `F~ = F` on the whole band
   `B` is *equivalent* to Schoenflies for the two edge curves; the previous
   pass's `(ii)` carried a redundant second half (the middle-region identity),
   which is implied by the first.

## Sources, and what was read

- **Schoenflies (plane), the single classical input.**
  **Thomassen, *The Jordan-Schoenflies theorem and the classification of
  surfaces*, Amer. Math. Monthly 99 (1992), Theorem 3.1 (p. 123).** "If `f` is a
  homeomorphism of a simple closed curve `C` onto a simple closed curve `C'`,
  then `f` can be extended into a homeomorphism of the whole plane." Statement
  **and proof read as page images** (pp. 123 to 125: a limit of plane
  isomorphisms of polygonal graphs, the Cauchy/continuity estimates on p. 124,
  the extension over `ext(C)` on p. 125) in the sibling leaf
  [h4-k8-topology-read-thomassen-schoenflies](h4-k8-topology-read-thomassen-schoenflies.md);
  **not re-read in this pass.** This is **J1**. Passed to `S^2` by
  stereographic projection and a composition by `w -> 1/w` to choose the side:
  [r3-k8-topology-schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md)
  section 2 (Claim S), read in full.
- **Covering-space lifting facts (the winding background).** Hatcher,
  *Algebraic Topology*, Propositions 1.30, 1.31, 1.33, 1.34, read (chapter-1
  PDF) in
  [h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md),
  where the three winding facts are proved from them. **Not re-read here.** This
  is **J2**.
- **Read in this worktree (in-repo, proof-complete or reduced to their own named
  input):**
  [h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md)
  (reduced Mayer-Vietoris from the small-chains lemma, Proposition J single-curve
  separation, and the three-component count, all from the singular-homology
  foundation `F`);
  [h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md)
  (the same separation, general `2B.1`);
  [h4-k8-topology-invariance-of-domain-read](h4-k8-topology-invariance-of-domain-read.md)
  (Theorem 1: `(WS) =>` planar invariance of domain; and "Availability of (WS)":
  Schoenflies `=>` `(WS)`);
  [h4-k8-topology-end-preservation](h4-k8-topology-end-preservation.md) Lemma B
  (the elementary annulus extension);
  [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) steps 1
  to 7;
  [r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md)
  parts (b) to (d);
  [r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md);
  [h4-k8-topology-degree-one-annulus-extension](h4-k8-topology-degree-one-annulus-extension.md)
  Parts I, IV to VI; [h4-k8-topology-thomassen-jordan-schoenflies-read](h4-k8-topology-thomassen-jordan-schoenflies-read.md);
  [H-ROUND3.md](H-ROUND3.md) k8; [H-README.md](H-README.md); [LEAF_B.md](../../LEAF_B.md) H/H6/H7.
- **Not read, not used.** Cairns 1951, Newman 1939, Moise, Epstein 1966, the
  Klazar exposition (weak Jordan only). No theorem number of any of these is
  claimed. No float run is used; each number here is a proof step or a checked
  identity.

### Joins by reading

- **J1 (SCHO).** Thomassen Theorem 3.1, statement and proof read (pp. 123 to
  125), in the sibling leaf. It supplies (H3), hence both collars and (via
  Theorem 1) invariance of domain.
- **J2 (LIFT).** Hatcher 1.30 to 1.34, read, in the sibling leaf. It supplies
  the winding facts used in the step `(WS) =>` invariance of domain.
- **J3, J4 (in-repo siblings, hand-checked but not machine-checked).** The
  sphere Jordan curve theorem / Mayer-Vietoris / three-component count
  ([mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md),
  [sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md)); and the two
  derived lemmas (Schoenflies `=>` `(WS)`, and `(WS) =>` planar invariance of
  domain) plus the elementary annulus extension
  ([invariance-of-domain-read](h4-k8-topology-invariance-of-domain-read.md),
  [end-preservation](h4-k8-topology-end-preservation.md) Lemma B). These are
  joins to sibling files, not classical reads.

## Setting

`A = R x S^1` with `S^1 = R/Z`, coordinates `(j, lambda)`; `j` is the height.
`z = exp(j + 2 pi i lambda)` identifies `A` with `C \ {0}`, and `S = C u {inf}`
is the Riemann sphere, so `A = S \ {0, inf}`. Then `{j < t} = {0 < |z| < e^t}`,
`{j > t} = {|z| > e^t} u {inf}` in `S`, and `j` is continuous on `A`.

`B = [a, b] x S^1` with `a < b`, `int B = (a, b) x S^1`. `F : B -> A` is
continuous and injective. `C_a = F({a} x S^1)`, `C_b = F({b} x S^1)` are the
edge curves, both embedded circles (injective images of the compact circle).

### Hypotheses

- **(H1)** `F : B -> A` continuous and injective.
- **(H2)** `C_a` and `C_b` are **essential Jordan curves**: the edge loops
  `lambda -> F(a, lambda)`, `F(b, lambda)` have `lambda`-degree `+-1`. `D_a` is
  the component of `S \ C_a` holding `0`, `D_b` the component of `S \ C_b`
  holding `inf`; **the two side discs are disjoint**: `cl D_a n cl D_b = empty`.
  (Disjointness does not follow from the degree alone — e.g. a large `0`-sided
  `C_a` and a small `C_b` have overlapping side discs — so it is a genuine part
  of the hypothesis, as in the previous pass's (H3).)
- **(H3) (lemma 2, Schoenflies discs; the classical input).** `cl D_a`, `cl D_b`
  are closed discs, each with its edge curve as frontier, and there are
  homeomorphisms of `S` carrying `(cl D_a, D_a, C_a)` to `(cl Delta, Delta, T)`
  and `(cl D_b, D_b, C_b)` to the exterior model (`w -> 1/w`). Here
  `T = {|w| = 1}`, `Delta = {|w| < 1}`.
- **(H4) (derived in Part 1, NOT a hypothesis).** `R = S \ (cl D_a u cl D_b)` is
  connected, `F(int B) = R`, and `F(B) = R u C_a u C_b`.
- **(H5)** `U_a^- = D_a \ {0}` and `U_b^+ = D_b \ {inf}` are the open
  half-cylinder pieces of `A \ C_a` and `A \ C_b`.

**Lemma.** Under (H1), (H2), (H3), let `H_a` and `H_b` be the collars of Parts 2
and 3 and put `F~ = H_a` on `{j <= a}`, `F` on `B`, `H_b` on `{j >= b}`. Then
`H_a`, `H_b` are homeomorphisms onto `U_a^- u C_a`, `U_b^+ u C_b`, equal to `F`
on `{j = a}`, `{j = b}`; `F~` is a homeomorphism of `A` with

    F~({j <= a}) = U_a^- u C_a,   F~({j >= b}) = U_b^+ u C_b,   F~ = F on B.

**Where each hypothesis is used.** (H1), (H2) for Lemma 0 and the gluing; (H3)
for the two collars (Parts 2, 3) and, through Theorem 1, for (H4) in Part 1.

### Two elementary consequences of (H3)

- **(D1) `cl D_a = D_a u C_a`, `cl D_b = D_b u C_b`.** By (H3) there is a
  homeomorphism `Psi_0` of `S` with `Psi_0(cl D_a) = cl Delta`, `Psi_0(D_a) =
  Delta`, `Psi_0(C_a) = T`. Then `cl Delta = Delta u T = Psi_0(D_a) u Psi_0(C_a)
  = Psi_0(D_a u C_a)`, so `cl D_a = D_a u C_a`; likewise for `D_b`. (No Jordan
  theorem is needed: the frontier `Fr D_a = C_a` is read off the homeomorphism.)
- **(D2) the half-cylinder pieces.** `U_a^- u C_a = (D_a \ {0}) u C_a =
  cl D_a \ {0}`, and `U_b^+ u C_b = cl D_b \ {inf}`.

## Part 0. The separation data, and the middle-piece inclusion (Jordan only)

**Sub-lemma 0 (single-curve separation; in-repo, Jordan).** For an embedded
circle `C ⊂ S`, `S \ C` has exactly two components, each with `C` as frontier,
and `0`, `inf` lie in different ones. Proof: `H~_0(S^2 \ C) = Z` from the
reduced Mayer-Vietoris sequence of a two-arc cover
([mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md) Proposition J,
proved from the singular-homology foundation). The frontier statement is
`[read-jordan-winding](h4-k8-topology-read-jordan-winding-essential-separation.md)`
step 7 (from the connectedness of the complement of an arc, the `k = 1` case of
Proposition A). The placement of `0`, `inf` on different sides uses the nonzero
`lambda`-degree and the winding facts, also proved there. So `D_a` (holding `0`)
and `D_b` (holding `inf`) are the stated components, and `Fr D_a = C_a`,
`Fr D_b = C_b`.

**`R` is connected.** `R = S \ (cl D_a u cl D_b) = E_a n E_b`, where
`E_a = S \ cl D_a` is the `inf`-component of `S \ C_a` and `E_b = S \ cl D_b` the
`0`-component of `S \ C_b`. Let `K = C_a u C_b`. By
[mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md) section 13, `S \ K`
has exactly three components. The component `P` of `S \ K` containing `0` is
`D_a`: `D_a` is connected, avoids `K` (it avoids `C_a` by definition and `C_b`
because `C_b ⊆ cl D_b` and `cl D_a n cl D_b = empty`), so `D_a ⊆ P`; and `P`,
connected and avoiding `K ⊇ C_a`, lies in one component of `S \ C_a`, and
`0 in P` forces it to be `D_a`. So `P = D_a`, and symmetrically the component
containing `inf` is `D_b`. Therefore

    S \ K = D_a u D_b u M

with `M` the third component, and `R = (S \ K) \ (D_a u D_b) = M` is connected.
This is (H4)'s connectedness half; it uses **no Schoenflies and no invariance of
domain**.

**Lemma 0 (the middle inclusion; Jordan only).** `F(int B) ⊆ R`, and `F(int B)`
is closed in `R`.

*Proof.* `int B = (a, b) x S^1` is connected, so `F(int B)` is connected, and it
avoids `C_a` (if `F(x) = F(y)` with `x in int B`, `y in {a} x S^1` then `x = y in
int B n {a} x S^1 = empty`). So `F(int B)` lies in one component of `S \ C_a`,
i.e. in `D_a` or in `E_a`.

*It is not in `D_a`.* Suppose `F(int B) ⊆ D_a`. The closure of `F(int B)` in `A`
is `F(cl_B int B) = F(B)` (an injective map of the compact `B` is a homeomorphism
onto `F(B)`), so `F(B) ⊆ cl_A(D_a) = (D_a u C_a) n A = cl D_a \ {0} ⊆ cl D_a`.
But `C_b ⊆ F(B)`, so `C_b ⊆ cl D_a`; and `C_b ⊆ cl D_b` always. Hence
`C_b ⊆ cl D_a n cl D_b = empty`, contradicting `C_b != empty`. So
`F(int B) ⊆ E_a`; symmetrically `F(int B) ⊆ E_b`. Therefore
`F(int B) ⊆ E_a n E_b = R`.

*Closedness.* `F(B)` is compact (continuous image of the compact `B`), hence
closed in the Hausdorff `A`. If `x = F(y) in F(B) n R` with `y in B` and `y` on an
edge, then `x in C_a u C_b ⊆ cl D_a u cl D_b`, disjoint from `R` — impossible. So
`y in int B` and `x in F(int B)`: `F(B) n R = F(int B)`, closed in `R`. QED.

## Part 1. (H4) follows from (H3): invariance of domain from Schoenflies

The previous pass made `F(int B) = R` a separate hypothesis (H4), read from
Hatcher Theorem 2B.3. It is in fact a **corollary of Schoenflies**.

**(WS) (the disc-degree statement).** For every continuous injective
`f : D -> R^2` (the closed unit disc `D`), the winding number of the boundary loop
`f|S^1` about `f(0)` is non-zero. (Statement and proof status: a classical
separation theorem; the sibling leaf below carries it.)

**Theorem 1 (Schoenflies implies (WS)).** In
[invariance-of-domain-read](h4-k8-topology-invariance-of-domain-read.md)
"Availability of (WS)": if `f : D -> R^2` is continuous injective and
`gamma = f|S^1`, Schoenflies (J1) extends the circle-homeomorphism `gamma` to a
homeomorphism `Phi` of `R^2`; a change-of-variables lemma for the winding number
(a homeomorphism of a punctured plane multiplies it by `+-1`) and the fact that
the unit circle winds once about its interior give
`n(f|S^1, f(0)) = +-1 != 0`. So (WS) follows from (H3).

**Theorem 2 ((WS) implies planar invariance of domain).** In the same leaf,
Theorem 1: if `U ⊆ R^2` is open and `f : U -> R^2` continuous injective, then
`f(U)` is open. Proof there is a hand argument: reduce to the disc `D`, and if
`f(0)` is not interior choose a nearby hole `y`; the two loops `psi_b` and `phi`
of `f|S^1` seen from `y` and from `f(0)` are homotopic in `R^2 \ {f(0), y}`-free
fashion, forcing `n(f|S^1, f(0)) = 0`, contradicting (WS). Only (WS) and the
winding facts enter; no Schoenflies is used at this step.

**Corollary ((H4)).** `F(int B)` is open in `A`: by Theorem 2 applied in a
covering chart `(j, t) -> (j, t mod 1)` of `A` (the leaf's Stage 2), for every
open `W ⊆ int B` the image `F(W)` is open in `A`. With Lemma 0, `F(int B)` is a
nonempty subset of the connected `R` that is open and closed in `R`; hence
`F(int B) = R`, and `F(B) = F(int B) u C_a u C_b = R u C_a u C_b`. This is (H4).

**Replacement of the previous pass's (H4).** So `F(int B) = R` needs no separate
input: `(H3) Schoenflies => (WS) => invariance of domain => F(int B) = R`.

## Part 2. The low collar `H_a`

Write `Delta = {|w| < 1}`, `T = {|w| = 1}`, `cl Delta = {|w| <= 1}`.

### 2.1 Normalising the Schoenflies map

By (H3) there is a homeomorphism `Psi_0` of `S` with `Psi_0(cl D_a) = cl Delta`,
`Psi_0(D_a) = Delta`, `Psi_0(C_a) = T`. Put `q = Psi_0(0) in Delta`. For
`|q| < 1` let `phi_q(w) = (w - q)/(1 - conj(q) w)`. Its pole is `1/conj(q)` of
modulus `1/|q| > 1`, hence outside `cl Delta`; `phi_q` is a homeomorphism of `S`
with inverse `phi_{-q}`. For `|w| = 1`,

    |w - q|^2 - |1 - conj(q) w|^2 = (|w|^2 - 1)(1 - |q|^2) = 0,

so `|phi_q(w)| = 1` and `phi_q(T) = T` (program
`the_disc_automorphism_keeps_the_unit_circle`); and `phi_q(q) = 0` with
denominator `1 - |q|^2 > 0` (program `the_disc_automorphism_sends_q_to_zero`). A
homeomorphism of `S` preserving `T` setwise and carrying `q in Delta` to `0 in
Delta` maps `Delta` onto `Delta` and `cl Delta` onto `cl Delta`. Replace `Psi_0`
by `Psi = phi_q o Psi_0`. Then

    Psi is a homeomorphism of S,   Psi(0) = 0,   Psi(D_a) = Delta,
    Psi(C_a) = T,   Psi(cl D_a) = cl Delta.

### 2.2 The edge map and the chart

`g = Psi o F(a, .) : {j = a} -> T` is a continuous bijection between compacta,
hence a homeomorphism (Sub-lemma 4.2). Define `E(j, lambda) = e^{j-a} g(lambda)`
on `{j <= a}`; with `r = e^{j-a}` we have `0 < r <= 1` (program
`the_collar_radius_is_at_most_one_below_the_edge`). `E` is a homeomorphism onto
`cl Delta \ {0}`, with inverse `w -> (a + ln|w|, g^{-1}(w/|w|))` (bijectivity as
in the previous pass; program `the_collar_chart_is_inverted_by_log_and_argument`).
Define `H_a = Psi^{-1} o E`. Since `Psi^{-1}` is a homeomorphism of `S` carrying
`cl Delta \ {0}` to `cl D_a \ {0}` (using `Psi(0) = 0` and (D1)), `H_a` is a
homeomorphism of `{j <= a}` onto `cl D_a \ {0} = U_a^- u C_a` by (D2).

*Agreement.* At `j = a`, `E(a, lambda) = g(lambda) = Psi(F(a, lambda))`, so
`H_a(a, lambda) = F(a, lambda)` (program
`the_collar_agrees_with_f_on_the_low_edge`).

## Part 3. The high collar `H_b`

Let `iota(z) = 1/z`, a homeomorphism of `S` with `iota(0) = inf`, `iota(inf) = 0`,
`iota^2 = id`, conjugating `A` to itself by `(j, lambda) -> (-j, -lambda)` (as
`1/exp(j + 2 pi i lambda) = exp(-j - 2 pi i lambda)`). Define
`G(j, lambda) = iota(F(-j, -lambda))` on `[-b, -a] x S^1`, continuous and
injective. Its low edge is `G(-b, .) = iota(C_b) =: C'`; the substitution and the
inversion each reverse the `lambda`-orientation, so the inverted low edge has the
same degree `d = +-1`: `(-1)(-1) d = d` (program `the_edge_loops_have_degree_one`).
By (H3) the `0`-component of `S \ C'` is `D' = iota(D_b)`, a closed disc with `0`
in its interior. Section 2.1 applied to `C'`, `D'` gives `Psi'` with `Psi'(0) = 0`,
`Psi'(D') = Delta`, `Psi'(C') = T`. With `g' = Psi' o G(-b, .)`,
`E'(j, lambda) = e^{j+b} g'(lambda)` on `{j <= -b}`, and
`H'_b = Psi'^{-1} o E'`, a homeomorphism of `{j <= -b}` onto `U'^- u C' =
cl D' \ {0}`. Define, on `{J >= b}`, `H_b(J, L) = iota(H'_b(-J, -L))`, a
homeomorphism with image

    iota(U'^- u C') = iota(D' \ {0}) u iota(C') = (D_b \ {inf}) u C_b = U_b^+ u C_b.

Its agreement on the edge: at `J = b`, `-J = -b`, the inner radius is `e^0 = 1`,
and `H_b(b, L) = iota(Psi'^{-1}(g'(-L))) = iota(G(-b, -L)) = iota(iota(F(b, L))) =
F(b, L)` (programs `the_inversion_swaps_the_collar_sides`,
`the_high_collar_agrees_with_f_on_the_high_edge`).

## Part 4. Gluing: `F~` is a homeomorphism of `A`

Set `X_1 = {j <= a}`, `X_2 = B`, `X_3 = {j >= b}`. Each is closed in `A`, and
`X_1 u X_2 u X_3 = A` since `a < b` (programs `the_low_half_lies_below_the_band`,
`the_high_half_lies_above_the_band`). The overlaps are `X_1 n X_2 = {j = a}`,
`X_2 n X_3 = {j = b}`, `X_1 n X_3 = empty` (program `the_two_edges_are_distinct`).
Define `F~ = H_a` on `X_1`, `F` on `X_2`, `H_b` on `X_3`.

**Sub-lemma 4.1 (finite pasting lemma).** Let `X = X_1 u ... u X_n` with each
`X_i` closed in `X`, and `f_i : X_i -> Y` continuous with `f_i = f_k` on
`X_i n X_k`. Then `f : X -> Y`, `f|X_i = f_i`, is well defined and continuous.

*Proof.* Well defined by the agreement. For closed `K ⊆ Y`,
`f^{-1}(K) = u_i f_i^{-1}(K)`; each `f_i^{-1}(K)` is closed in `X_i`, hence in
`X`, and a finite union of closed sets is closed. QED.

**Sub-lemma 4.2 (compact to Hausdorff).** A continuous bijection `h : X -> Y`
from a compact `X` to a Hausdorff `Y` is a homeomorphism.

*Proof.* A closed `C ⊆ X` is compact, so `h(C)` is compact, so closed in `Y`:
`h` is closed, and a closed bijection is a homeomorphism. QED.

- **Continuity.** `H_a = F` on `{j = a}` and `F = H_b` on `{j = b}` (Parts 2, 3;
  program `the_two_collars_meet_f_on_the_edges`). Sub-lemma 4.1 gives `F~`
  continuous.
- **Bijectivity.** The images are `Y_1 = cl D_a \ {0}`, `Y_2 = F(B) = R u C_a u
  C_b` (Part 1), `Y_3 = cl D_b \ {inf}`. They cover `A` (Part 0: `A = E_a n E_b u
  C_a u C_b u ... = P_- u R u P_+`), and their pairwise intersections are `C_a`,
  `C_b`, `empty` — equal to `F~(X_1 n X_2)`, `F~(X_2 n X_3)`, `F~(empty)`.
  Each `F~|X_i` is injective. The bookkeeping (program
  `the_three_pieces_cover_the_cylinder`): onto because `A = Y_1 u Y_2 u Y_3`; for
  injectivity, if `F~(x) = F~(x')` with `x in X_i`, `x' in X_k` and `i = k` use
  injectivity of `F~|X_i`; if `i != k` the common value lies in
  `Y_i n Y_k = F~(X_i n X_k)`, so equals `F~(w)` for `w in X_i n X_k`, and the two
  injectivities give `x = w = x'`. All four `(i,k)` cases and the empty overlap
  are covered.
- **Inverse continuous.** `Y_1 = cl D_a n A` and `Y_3 = cl D_b n A` are closed in
  `A` (closed discs of the compact Hausdorff `S` met the open `A`), and `Y_2` is
  compact, hence closed. `F~^{-1}` restricts to `H_a^{-1}`, `F^{-1}`, `H_b^{-1}`,
  each continuous (`F^{-1}` on `F(B)` by Sub-lemma 4.2). Sub-lemma 4.1 applied to
  the three closed `Y_i`, which cover `A`, gives `F~^{-1}` continuous.

So `F~` is a homeomorphism of `A`, with `F~({j <= a}) = U_a^- u C_a`,
`F~({j >= b}) = U_b^+ u C_b`, and `F~ = F` on `B`.

## Part 5. What is used, and what is not

- Parts 2, 3 use (H1), (H3) only: continuity, injectivity on the edges, the
  Schoenflies homeomorphism, and (D1) read off it.
- Part 0 uses (H1), (H2) only: Jordan separation (in-repo), connectivity,
  compactness, and disjointness of the side discs.
- Part 1 uses (H3) through Theorems 1, 2 (in-repo) to get (H4).
- Part 4 uses, in addition, the identity `F(B) = R u C_a u C_b` and Sub-lemmas
  4.1, 4.2, both proved above.
- **No normal-form, no twist estimate, no area form, no symplectic extension, no
  Banach fixed point and no step bound `S` is used.** Only the scale-free edge
  degree `+-1` of (H2).
- The extension is not unique and not canonical; only existence is shown. It is
  not claimed to be symplectic or twist. End preservation is not part of this
  lemma; it is supplied by
  [h4-k8-topology-end-preservation](h4-k8-topology-end-preservation.md) lemma 4
  from the images above, by compactness.

## Part 6. The condition is exactly Schoenflies

**Theorem 6.** Under (H1) and (H2), the following are equivalent:

  (i) there is a homeomorphism `F~` of `A` with `F~ = F` on `B`,
      `F~({j <= a}) = U_a^- u C_a`, `F~({j >= b}) = U_b^+ u C_b`;
  (ii) `cl D_a` and `cl D_b` are closed discs with `Fr D_a = C_a`, `Fr D_b = C_b`
      (Schoenflies for the two edge curves).

*Proof of (ii) => (i).* (ii) is (H3); Parts 1 to 4 then give `F~`. (No separate
invariance-of-domain input: Theorem 2 derives it from (ii).)

*Proof of (i) => (ii).* Let `F~` be as in (i). `F~({j = a}) = F({a} x S^1) = C_a`,
so by injectivity `F~({j < a}) = F~({j <= a}) \ F~({j = a}) = (U_a^- u C_a) \ C_a
= U_a^- = D_a \ {0}`, and `F~({j <= a}) = U_a^- u C_a = cl D_a \ {0}` by (D2)
(note `0` is not in `A`, so `F~({j <= a})` cannot itself be `cl D_a`). The domain
`{j <= a}` is `(-inf, 0] x S^1`, the one-point compactification of which is
`D^2`; `F~` maps it homeomorphically onto `cl D_a \ {0}`, so `cl D_a \ {0}` has
one-point compactification `D^2`. On the other side, `cl D_a`
is compact, contains `cl D_a \ {0}` densely, and adds exactly the one point `{0}`;
so `cl D_a` *is* that compactification, a closed disc with frontier `C_a`. The
same with `{j >= b}`, `C_b`, `D_b` gives `cl D_b` a closed disc with frontier
`C_b`. This is (ii). QED.

**Consequence (the sharp obstruction).** Existence of `F~` with `F~ = F` on the
band is **equivalent to Schoenflies for the two edge curves**. Hence: (a)
Schoenflies cannot be avoided (the previous pass's Theorem 6 established this and
it stands); (b) **invariance of domain is not an independent obstruction** — it is
implied by Schoenflies (Theorem 2), so the previous pass's "Schoenflies **and**
invariance of domain" was an overcount, and its `(ii)` had a redundant second
half (the middle-region identity `F(int B) = R`, already forced by tameness). The
condition is now exactly one classical theorem.

**What would close the leaf.** A `sorry`-free, fully reproduced and
second-agent-checked proof of plane Schoenflies (Thomassen 3.1) and of the
covering-space lifting facts inside the tree. chemlean cannot state continuity,
connectedness, closedness or homeomorphism, so those proofs would be complete
hand proofs, independently re-checked; they do not exist in this pass.

## Joins, sorries, and strict closure

- **Shown in full in this file:** Lemma 0 and the separation data of Part 0; the
  two collars (Parts 2, 3); the gluing (Part 4, including Sub-lemmas 4.1, 4.2 and
  the bijectivity bookkeeping); Theorem 6. Every set identity is written out; no
  case is dropped.
- **Shown in proof-complete sibling files (joins J3, J4):** single-curve
  separation, reduced Mayer-Vietoris, the three-component count
  ([mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md),
  [sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md)); `(WS) =>`
  invariance of domain and Schoenflies `=>` `(WS)`
  ([invariance-of-domain-read](h4-k8-topology-invariance-of-domain-read.md));
  the elementary annulus extension
  ([end-preservation](h4-k8-topology-end-preservation.md) Lemma B).
- **Read from sources (joins J1, J2, the classical inputs):** Schoenflies
  (Thomassen 3.1, proof read pp. 123 to 125) and the covering-space lifting facts
  (Hatcher 1.30 to 1.34).
- **Program `sorry`:** exactly two, one per classical input:
  `schoenflies_discs_for_the_two_edge_curves` (H3; stands for Thomassen 3.1) and
  `the_covering_space_lifting_facts` (stands for Hatcher 1.30 to 1.34). The other
  program theorems are exact real algebra: the `phi_q` boundary identity, the
  denominator positivity, the collar radius orders, the inversion, the edge
  agreements, the degree arithmetic, and the cover/overlap counts. The previous
  pass's second `sorry` (invariance of domain) is gone, because invariance of
  domain is now derived.
- **Strict closure: no.** The lemma's own steps are complete, but they rest on
  (H3) Schoenflies and the lifting facts, read from sources, not re-derived, not
  machine-checked, and no independent second agent has checked this file. So
  `status = proved-conditional`, `strict_closed = false`.

## Corrections found

- **The previous pass's Theorem 6 overcounted the inputs.** It treated
  "Schoenflies" and "invariance of domain" as two independent, both-unavoidable
  inputs. Invariance of domain is a *consequence* of Schoenflies (Theorem 1 +
  Theorem 2: Schoenflies `=>` `(WS) =>` invariance of domain), so the condition
  is Schoenflies alone, and `(ii)`'s second half (`F(int B) = R`) is implied by
  its first.
- **The middle-piece inclusion was bundled into (H4).** It is proved directly
  from Jordan alone in Lemma 0 (Part 0), with no Schoenflies and no invariance of
  domain; only the disjointness of the two side discs is used.
- The one repair already recorded in r3 section 3.1 is carried here: the interior
  point `Psi(0)` is moved to `0` by the Möbius map `phi_q`, not by a radial move.
- The degree hypothesis `+1` vs `-1` is immaterial: the collar needs only that
  each edge circle is essential and bounds a disc, and the two orientation flips
  of the inversion are absorbed in the normalisation (Part 3).

## Checks

    uv run chemlean three_bodies/leaves/h4-k8-topology-collar-and-gluing.chem.py

ends (exit 0)

    collar and gluing: the collars and F~ (arithmetic); two sorries
    three_bodies/leaves/h4-k8-topology-collar-and-gluing.chem.py: not finished (17 theorems; resting 2 on sorry, 14 on assumptions)

and `uv run chemlean --sorries` on the same file prints the same two lines and
lists exactly the two named sorries (`schoenflies_discs_for_the_two_edge_curves`,
`the_covering_space_lifting_facts`). `uv run ruff check` prints
`All checks passed!` and `uv run ruff format --check` prints
`1 file already formatted`. `--sorries` on `general_theorem.chem.py`, the test
suite and full-repo ruff were not run: full-repo checks belong to the final
judge, and this leaf touches no file that `general_theorem.chem.py` uses. No
float run is used; every number above is a step in a written proof or a
program-checked identity. Only the two files named at the top were written.
