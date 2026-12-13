# h4-k8-topology-mayer-vietoris-read: the reduced Mayer-Vietoris sequence and the three-component region

Leaf of [LEAF_B.md](../../LEAF_B.md) (branch H4, closing into K8), kind textbook
(tractability 3/5). Program:
[h4-k8-topology-mayer-vietoris-read.chem.py](h4-k8-topology-mayer-vietoris-read.chem.py).

It supplies the "region between two curves" / component-count step of h42
`Claim` step 1, r2-g3-annulus-embedding-extends step 4, and h43 / G4.

**How the two reads were removed.** An earlier attempt ended *proved-conditional*. It
derived the reduced Mayer-Vietoris (MV) sequence from the short exact sequence
of chain complexes, but rested on two **read** inputs: Hatcher Proposition 2.21
(small chains, the engine of the derivation) and Hatcher Proposition 2B.1(a),(b)
(the single-curve separation, i.e. the Jordan curve theorem). This pass
**removes both reads**. It reproduces the small-chains lemma in full from the
definitions of singular homology, derives the MV sequence from it, and proves
the single-curve separation `H~_0(S^2 \ gamma) = Z` by a two-arc MV argument —
an independent route that needs neither the general 2B.1(b) nor any
homotopy-invariance input. The count of three components is then MV applied to
the open cover `{S^2 \ gamma, S^2 \ delta}`.

**Verdict: proved; strict closure not claimed.** Every step is shown, on the
foundation F (the standard construction of singular homology and elementary
point-set topology). There is no `sorry`, no join made only by reading, and no
open reduction. This pass re-fetched Hatcher chapter 2, confirmed the credited
statements verbatim (Section 0), re-derived every lemma of Sections 3-12, and
found no error; the two loose spots it found (the Mayer-Vietoris isomorphism in
Proposition A, and the convention `m(σ) = 0` on small chains) are corrected in
Sections 4 and 10. Strict closure is **not** claimed, for the same two reasons
the sibling `h4-k8-topology-sphere-jordan-read` gives: (i) the foundation F is
a modelling choice taken as given — the singular-homology construction (F2) is
definitional, and the elementary point-set facts F0, F1, F4 are standard; the
homeomorphism facts F3 are now given by explicit formulas with continuous
inverses and verified in Section 2, so they are no longer an unproved input;
and (ii) this re-check is the workflow's own, not a fully independent
verification (Section 2, Section 14).

The count does not use the word "essential": it holds for any two **disjoint
embedded circles** (Jordan curves). The non-zero-degree hypothesis enters only
in the sibling leaves that place the two ends. This is stated, not a weakening:
the lemma's conclusion — three components, rank `2` — is proved.

## 0. Sources, and their read status

- **Hatcher, *Algebraic Topology* (2002), chapter 2 — READ.** Source:
  the chapter-2 PDF `pi.math.cornell.edu/~hatcher/AT/ATch2.pdf`, fetched and its
  text extracted with `pdftotext -layout`. Passages read in full:
  - §2.1, **Proposition 2.7** and its proof (`H_0(X) = ⊕ Z` over path
    components); the **definition of reduced homology** (augmented complex,
    `H_0 ≅ H~_0 ⊕ Z`, `H_n = H~_n` for `n > 0`); **Proposition 2.21** (small
    chains) and its four-level proof, pp. 119-124.
  - §2.2, the **Mayer-Vietoris sequence** and its derivation from
    `0 → C_n(A∩B) → C_n(A)⊕C_n(B) → C_n(A+B) → 0` and Prop 2.21, pp. 149-150;
    the sentence "There is also a formally identical Mayer-Vietoris sequence
    for reduced homology groups, obtained by augmenting the previous short
    exact sequence of chain complexes in the obvious way"; **Example 2.46**.
  - §2.B, **Proposition 2B.1(a),(b)** and its proof, and the paragraph after it
    giving the Jordan curve theorem as the case `n = 2, k = 1`, pp. 169-170.
- **Verified verbatim against the source.** The chapter-2 PDF was re-fetched
  from `pi.math.cornell.edu/~hatcher/AT/ATch2.pdf` and its text extracted with
  `pdftotext -layout`; the credits above are read, not remembered:
  - Prop 2.7: "If `X` is nonempty and path-connected, then `H_0(X) ≈ Z`. Hence
    for any space `X`, `H_0(X)` is a direct sum of `Z`'s, one for each
    path-component of `X`."
  - Reduced homology (§2.1): "the reduced homology groups `H~_n(X)` ... are the
    homology groups of the augmented chain complex `⋯ → C_0(X) --ε--> Z → 0` ...
    `H_0(X) ≈ H~_0(X) ⊕ Z`. Obviously `H_n(X) ≈ H~_n(X)` for `n > 0`."
  - Prop 2.21: "The inclusion `ι : C_n^U(X) ↪ C_n(X)` is a chain homotopy
    equivalence, that is, there is a chain map `ρ : C_n(X) → C_n^U(X)` such that
    `ιρ` and `ρι` are chain homotopic to the identity."
  - Mayer-Vietoris (§2.2): "`··· → H_n(A ∩ B) --Φ--> H_n(A) ⊕ H_n(B) --Ψ-->
    H_n(X) --∂--> H_{n−1}(A ∩ B) → ···`, `··· → H_0(X) → 0`", derived from
    `0 → C_n(A∩B) --ϕ--> C_n(A) ⊕ C_n(B) --ψ--> C_n(A+B) → 0`, `ϕ(x) = (x, −x)`,
    `ψ(x, y) = x + y`, and "There is also a formally identical Mayer–Vietoris
    sequence for reduced homology groups, obtained by augmenting the previous
    short exact sequence of chain complexes in the obvious way". Example 2.46:
    "`H~_i(S^n) ≈ H~_{i−1}(S^{n−1})`".
  - Prop 2B.1: "(a) For an embedding `h : D^k → S^n`, `H~_i(S^n − h(D^k)) = 0`
    for all `i`. (b) For an embedding `h : S^k → S^n` with `k < n`, `H~_i(S^n −
    h(S^k))` is `Z` for `i = n − k − 1` and `0` otherwise." and "As a special
    case of (b) we have the Jordan curve theorem: A subspace of `S^2`
    homeomorphic to `S^1` separates `S^2` into two complementary components".
    Its proof of (a) reads "By induction `H~_i(A u B) = 0` for all `i`, so the
    Mayer–Vietoris sequence gives isomorphisms `Φ : H~_i(S^n − h(I^k)) →
    H~_i(A) ⊕ H~_i(B)` for all `i`." — exactly Section 10's isomorphism, and the
    source of the two vanishing terms there.
- **Read from the repo:** LEAF_B.md §§H/H6/H7; H-README.md; H-ROUND2.md;
  H-ROUND3.md §k8; `r3-k8-topology-two-curves-three-components`; the h4-k8
  siblings `h4-k8-topology-read-mayer-vietoris-two-curves`,
  `h4-k8-topology-two-curves-three-components`,
  `h4-k8-topology-sphere-jordan-read`,
  `h4-k8-topology-read-jordan-winding-essential-separation`; chemlean
  `docs/specs/language.md`.
- **Not read, not used.** Schoenflies, Thomassen, Hatcher 2B.3 (invariance of
  domain), Alexander duality, the smooth-Jordan route, the graph-separation
  route. Nothing rests on a paper seen only quoted.
- **Joins by reading: none.** Lemma S follows Hatcher's proof, which is
  credited; every step is written out below, so it is not a join. Everything
  else is proved from the foundation F. A float run is a guess, not a proof;
  none is used.

## 1. Statement

`X = S^2`. `gamma, delta ⊂ S^2` are disjoint embedded circles (Jordan curves;
images of injective maps `S^1 → S^2` — equivalently topological embeddings, by
F0). Put `U = S^2 \ gamma`, `V = S^2 \ delta`, `K = gamma u delta`, so
`U ∩ V = S^2 \ K`. Then:

1. The reduced MV sequence of the open cover `X = U u V` is exact:
   `... → H~_1(S^2) → H~_0(S^2\K) --Φ--> H~_0(S^2\gamma) ⊕ H~_0(S^2\delta) → H~_0(S^2) → 0`.
2. `H~_1(S^2) = 0` and `H~_0(S^2) = 0`.
3. `H~_0(S^2\gamma) = Z` and `H~_0(S^2\delta) = Z`, so the middle group is `Z ⊕ Z`.
4. `H~_0(S^2\K) ≅ Z ⊕ Z`, of rank 2; hence `S^2 \ K` has exactly **3**
   components (it is open in `S^2`, hence locally path-connected, so its
   components are its path-components).

**Well-posedness of the cover.** `gamma` is compact (continuous image of the
compact `S^1`) and `S^2` is Hausdorff, so `gamma` is closed and `U` is open;
`int U = U`. Likewise `V`. `gamma ∩ delta = ∅` gives `U u V = S^2 = int U u int V`
and `U ∩ V = S^2\K ≠ ∅`, so MV applies.

## 2. Foundation F (used; the standard construction, not a read theorem)

- **F0.** `R` usual topology, `R^m` product topology, subsets the subspace
  topology. `S^n = {x ∈ R^{n+1} : |x| = 1}`, `D^k = I^k = [0,1]^k`,
  `∂I^k = S^{k-1}`. An **embedding** is a homeomorphism onto its image; a
  continuous injective map from a compact space to a Hausdorff space is an
  embedding. Hence `gamma`, `delta` are closed and their complements open.
- **F1.** Order completeness of `R`; `I^k` compact; a continuous image of a
  compact space is compact; a compact subset of an increasing union of open sets
  lies in one member (finite subcover + nestedness); every open cover of a
  compact metric space has a **Lebesgue number** `eps > 0` such that every subset
  of diameter `< eps` lies in a member. (Proof of the Lebesgue number: suppose
  not; then for every `m ≥ 1` some `S_m` with `diam S_m < 1/m` lies in no `U_j`.
  Pick `x_m ∈ S_m` and a convergent subsequence `x_m → x ∈ U_J`; since `U_J` is
  open, `B(x, 2δ) ⊆ U_J` for some `δ > 0`. For large `m`, `x_m ∈ B(x, δ)` and
  `diam S_m < δ`, so `S_m ⊆ B(x, 2δ) ⊆ U_J` — a contradiction. ∎)
- **F2 (singular chains).** `Δ^n ⊂ R^{n+1}` is the standard `n`-simplex with
  faces `Δ^n_i`. A singular `n`-simplex of `X` is a continuous `σ : Δ^n → X`.
  `C_n(X)` is the free abelian group on singular `n`-simplices, `∂ : C_n → C_{n-1}`
  the boundary with `∂∂ = 0`, `H_n(X)` the homology. The **augmented** complex
  adds `ε : C_0(X) → Z`, `ε(Σ n_i σ_i) = Σ n_i`, in degree `−1`; **reduced
  homology** `H~_n(X)` is the homology of the augmented complex, so `H~_n = H_n`
  for `n ≥ 1` and `H~_{−1} = 0` for `X ≠ ∅`.
- **F3 (explicit homeomorphisms, verified).** Write `x = (x', x_{n+1})` with
  `x' ∈ R^n`, and `N = e_{n+1}`. **Stereographic projection**
  `φ(x) = x'/(1 − x_{n+1})` maps `S^n − {N}` continuously onto `R^n` (the
  denominator is nonzero there), with continuous inverse
  `ψ(y) = (2y, |y|² − 1)/(1 + |y|²)`; indeed `φ(ψ(y)) = y` (the factor
  `2/(1+|y|²)` cancels) and `ψ(φ(x)) = x` (from `|x'|² = 1 − x_{n+1}²` one gets
  `|y|² = (1+x_{n+1})/(1−x_{n+1})`, whence `2y/(1+|y|²) = x'` and
  `(|y|²−1)/(1+|y|²) = x_{n+1}`). So `S^n − {pt} ≅ R^n`, and `R^n` is convex.
  **Poles removed.** `ρ(x) = (x'/|x'|, artanh x_{n+1})` maps
  `S^n − {±e_{n+1}}` continuously onto `S^{n-1} × R`, where
  `|x'| = sqrt(1 − x_{n+1}²) > 0` and
  `artanh x_{n+1} = ½ ln((1+x_{n+1})/(1−x_{n+1}))`; its continuous inverse is
  `σ(u,t) = (sech(t) u, tanh(t))`, and `ρ(σ(u,t)) = (u,t)`,
  `σ(ρ(x)) = x` (using `sech(artanh s) = sqrt(1−s²)`,
  `tanh(artanh s) = s`). Hence `S^n − {two points} ≅ S^{n-1} × R`. For
  `n = 2`, `(θ,t) ↦ e^{t} e^{2πiθ}` maps `S^1 × R` homeomorphically onto
  `R^2 − {0}`, with inverse `z ↦ (arg z, ln|z|)`; composing the last two gives
  `S^2 − {two points} ≅ R^2 − {0}`.
- **F4.** A continuous image of a connected space is connected; the image of a
  connected set lies in one component. An open subset of `S^n` is locally
  path-connected, so its components are its path-components and are open.

## 3. Lemma C (a convex set is acyclic; the cone, proved)

If `Y ⊆ R^m` is star-shaped with respect to a point `p ∈ Y` (for every `y ∈ Y`
the segment `[p,y] ⊆ Y`) — in particular if `Y` is convex and `p ∈ Y` — then
`H~_n(Y) = 0` for all `n`.

*Proof.* For a singular simplex `σ : Δ^n → Y` define the join `p ∗ σ : Δ^{n+1} → Y`
by `(p∗σ)(t_0, …, t_{n+1}) = t_0 p + (t_1+…+t_{n+1}) σ(s)`, where
`s = (t_1, …, t_{n+1})/(t_1+…+t_{n+1})` (and `p∗σ = p` on `t_1 = … = t_{n+1} = 0`).
Its image lies in `Y` because `Y` is star-shaped at `p`. Extend linearly to
`c : C_n(Y) → C_{n+1}(Y)`, and set `c(1) = [p]` on `C_{−1}(Y) = Z`. **Cone
formula** `∂c + c∂ = 1` on the augmented complex: it suffices to check on a
generator `σ`. The face `t_0 = 0` of `Δ^{n+1}` is `σ` (sign `+1`); for `i ≥ 1`
the face `t_i = 0` is `p ∗ (σ|Δ^n_{i-1})` (sign `(−1)^i`), so
`∂(p∗σ) = σ − p∗(∂σ)`. For a `0`-simplex, `∂σ = [∅]` in the augmented complex
and `c[∅] = [p]`, so the same identity holds. Thus `1` is chain-homotopic to
`0` on the augmented complex, whose homology is `H~_*`; hence `H~_n(Y) = 0`. ∎

(In particular `S^n − {pt}` is acyclic, and so is a slit plane, Section 11.)

## 4. Lemma S (small chains; Hatcher Proposition 2.21, reproduced in full)

**Statement.** Let `U = {U_j}` be subspaces of `X` whose **interiors** cover `X`,
and let `C_n^U(X) ⊂ C_n(X)` be the chains each of whose simplices has image in
some `U_j`. Then `C_*^U(X)` is a subcomplex and the inclusion
`ι : C_*^U(X) → C_*(X)` is a chain homotopy equivalence, so induces isomorphisms
on homology.

*Proof (four levels, Hatcher §2.1).*

**(1) Barycentric subdivision.** For `Δ = [v_0,…,v_n]` with barycenter
`b = (1/(n+1))Σ v_i`, its subdivision is the set of simplices `[b, w_0,…,w_{n−1}]`
as `[w_0,…,w_{n−1}]` runs over the subdivision of a face `[v_0,…,v̂_i,…,v_n]`
(inductively; `n = 0` is `[v_0]`). **Diameter bound:** every sub-simplex has
diameter `≤ n/(n+1)·diam(Δ)`. Since the diameter of a simplex is the largest
vertex distance (`|w − Σ t_j v_j| ≤ max_j |w − v_j|`), it suffices to bound
vertex distances. If neither vertex is `b`, both lie in a proper face and
induction applies. Otherwise one vertex is `b` and the other may be taken to be
a vertex `v_i`; writing `b = (1/(n+1)) v_i + (n/(n+1)) b_i` with `b_i` the
barycenter of the opposite face, `|b − v_i| = (n/(n+1))|v_i − b_i| ≤
(n/(n+1)) diam(Δ)`. Iterating, `diam(S^r Δ) ≤ (n/(n+1))^r diam(Δ) → 0`.

**(2) Linear chains.** For convex `Y ⊂ R^m`, the linear maps `Δ^n → Y` span a
subcomplex `LC_*(Y)`; set `LC_{−1}(Y) = Z·[∅]`. For `b ∈ Y` the cone operator
`b[w_0,…,w_n] = [b, w_0,…,w_n]` satisfies `∂b + b∂ = 1` on `LC(Y)` (the cone
formula of Lemma C, checked on a basis element). Define `S(λ) = b_λ(S∂λ)` with
`S = 1` on `LC_{−1}`; then `∂S = S∂`
(`∂Sλ = ∂b_λ(S∂λ) = S∂λ − b_λ∂(S∂λ) = S∂λ − b_λ S(∂∂λ) = S∂λ`). Define
`T(λ) = b_λ(λ − T∂λ)`, `T = 0` on `LC_{−1}`; then `∂T + T∂ = 1 − S`
(`∂Tλ = λ − T∂λ − b_λ∂(λ − T∂λ) = λ − T∂λ − b_λ(S∂λ) = λ − T∂λ − Sλ`).

**(3) General chains.** Set `Sσ = σ_# SΔ^n`, `Tσ = σ_# TΔ^n`. Since `σ_#` is a
chain map and is natural, `∂S = S∂` and `∂T + T∂ = 1 − S` hold on all of
`C_*(X)`.

**(4) Iteration and `ρ`.** `D_m = Σ_{0 ≤ i < m} T S^i` satisfies
`∂D_m + D_m∂ = 1 − S^m`. For a simplex `σ`, the sets `σ^{-1}(int U_j)` cover the
compact metric `Δ^n`; take a Lebesgue number `eps` and choose `m(σ)` with
`(n/(n+1))^{m(σ)} diam(Δ^n) < eps` and also `m(σ) ≥ m(σ_j)` for every face
`σ_j` of `σ`. Both demands can be met together: define `m` by recursion on the
dimension of `σ`, and raise the value until it dominates `m` on the faces —
raising `m(σ)` keeps `S^{m(σ)}σ ∈ C_n^U(X)`, since a finer subdivision still
has each simplex in some `U_j`, so `S^{m(σ)}σ ∈ C_n^U(X)`. Take the convention
`m(σ) = 0` whenever `σ` already lies in some `U_j`: this is admissible, since
then `S^0σ = σ ∈ C^U` and the Lebesgue condition is met by the trivial cover
`{Δ^n}`; and a face of a small simplex is small, so `m(σ_j) = 0` on the faces
too. Set
`Dσ = D_{m(σ)}σ` and `ρ := 1 − ∂D − D∂`. Then `ρ` is a chain map
(`∂ρ = ∂ − ∂D∂ = ρ∂` using `∂∂ = 0`); it lands in `C_*^U(X)` (write
`ρ(σ) = S^{m(σ)}σ + Σ_j ± (D_{m(σ)}σ_j − D_{m(σ_j)}σ_j)` for the faces `σ_j` of
`σ`; the first term is in `C^U` by construction, and each difference is a sum of
`T S^i σ_j` with `i ≥ m(σ_j)`, which lies in `C^U` because `T` takes `C^U` to
`C^U`); and `∂D + D∂ = 1 − ιρ` with `ρι = 1`
(`D = 0` on `C_*^U`, the sum being empty there). So `ρ` is a chain homotopy
inverse for `ι`. ∎

## 5. Lemma Z (long exact sequence of a short exact sequence of chain complexes, proved)

Let `0 → A_* --f--> B_* --g--> C_* → 0` be degreewise short exact and commute
with `∂`. Then there is a long exact sequence
`… → H_n(A) --f_*--> H_n(B) --g_*--> H_n(C) --δ--> H_{n−1}(A) → …`.

*Proof.* For a cycle `c ∈ C_n` pick `b` with `g(b) = c`; then `g(∂b) = ∂c = 0`,
so `∂b = f(a)` for a unique `a`, and `a` is a cycle since `f(∂a) = ∂f(a) = ∂∂b = 0`
and `f` is injective. Put `δ[c] = [a]`; another lift `b + f(a'')` gives
`a + ∂a''`, the same class: well defined. Exactness: `g_*f_* = 0`; if `g(b) = ∂c'`
lift `c'` to `b'`, then `b − ∂b' ∈ ker g = im f`, say `f(a)` with `∂a = 0`, so
`[b] = f_*[a]`; `δg_* = 0`; if `δ[c] = 0` then `a = ∂a''`, so `b − f(a'')` is a
cycle mapping to `c`; and if `f(a) = ∂b` then `c := g(b)` is a cycle with
`δ[c] = [a]`. Hence exact. ∎

## 6. Lemma F (functoriality and homeomorphism-invariance of reduced homology, proved)

A continuous `f : X → Y` gives `f_# : C_n(X) → C_n(Y)`, `σ ↦ f∘σ`, with
`f_#∂ = ∂f_#` and `ε f_# = ε` in degree `0`, hence `f_* : H~_n(X) → H~_n(Y)`
with `(g∘f)_* = g_* f_*`, `(id)_* = id`. If `f` is a homeomorphism then `f_#` is
an isomorphism of chain complexes (`(f^{-1})_#` is inverse), so `f_*` is an
isomorphism on `H~_*`. In particular the inclusion-induced maps in Lemma M are
defined, and a chain that is a boundary in a subspace is a boundary in the
ambient space. ∎

## 7. Lemma M (reduced Mayer-Vietoris sequence; derived from Lemma S)

**Statement.** If `A, B ⊆ X` are open with `X = A u B` and `A ∩ B ≠ ∅`, there is
a long exact sequence
`… → H~_n(A∩B) --Φ--> H~_n(A) ⊕ H~_n(B) --Ψ--> H~_n(X) --δ--> H~_{n−1}(A∩B) → …`,
ending `… → H~_0(X) → 0`, with `Φ = (i_*, −j_*)` and `Ψ = (k_*, l_*)` induced by
the inclusions.

*Derivation.* Let `C_n(A+B) ⊂ C_n(X)` be the chains that are a sum of a chain in
`A` and a chain in `B`; `∂` preserves it. With `φ(x) = (x,−x)`, `ψ(x,y) = x+y`,
`0 → C_n(A∩B) --φ--> C_n(A) ⊕ C_n(B) --ψ--> C_n(A+B) → 0` is exact for each `n`:
`ker φ = 0` (a chain in `A∩B` that is zero in `A` is zero); `ψφ = 0`; if `x+y=0`
then `x = −y` lies in `A∩B`, so `ker ψ ⊆ im φ`; and `ψ` is onto by definition.
By Lemma Z this is a long exact sequence with middle group `H_n(C(A+B))`. The
cover `{A,B}` has interiors covering `X` and `C_n(A+B) = C_n^{U}(X)`, so by
Lemma S the inclusion `C_*(A+B) → C_*(X)` is a homology isomorphism; replacing
`H_n(C(A+B))` by `H_n(X)` gives the unreduced sequence. Augmenting every complex
by `ε` preserves the short exact sequence and adds the exact row
`0 → Z --φ--> Z ⊕ Z --ψ--> Z → 0` in degree `−1`, so Lemma Z gives the **reduced**
sequence, ending `… → H~_0(X) → 0` (the augmented complexes have `H_{−1} = 0`,
as `A, B, A∩B, X ≠ ∅`). ∎

## 8. Lemma H (`H_0` counts path components, proved)

For nonempty `X`, `H_0(X) = ⊕_{path components} Z`, so `H~_0(X) = Z^{c−1}` with
`c` the number of path-components.

*Proof.* `C_0(X) = ⊕_{x∈X} Z·[x]` and `im ∂_1` is generated by `[σ(e_1)] − [σ(e_0)]`
over `1`-simplices. A path from `x` to `y` is a `1`-simplex with boundary
`[y] − [x]`, so `[y] − [x] ∈ im ∂_1` within one path-component; conversely each
generator joins two points of one path-component. Hence
`H_0(X) = C_0/im ∂_1 = ⊕_{components} Z`. The augmentation `ε_*` is summation, so
`H~_0(X) = ker ε_* = Z^{c−1}`. ∎

## 9. Lemma P (compactness step, proved)

If `K ⊆ X` is compact, `U_1 ⊆ U_2 ⊆ …` are open, and `K ⊆ ∪_m U_m`, then
`K ⊆ U_M` for some `M`. *Proof.* A finite subcover plus nestedness. ∎

## 10. Proposition A (Hatcher 2B.1(a), proved)

For an embedding `h : D^k → S^n`, `H~_i(S^n − h(D^k)) = 0` for all `i`.

*Proof (induction on `k`).* `k = 0`: `D^0` is a point, `S^n − {pt} ≅ R^n` is
convex, so acyclic by Lemma C. Step: replace `D^k` by the cube `I^k` and set
`A = S^n − h(I^{k−1}×[0,½])`, `B = S^n − h(I^{k−1}×[½,1])`. Both are open, and
`A ∩ B = S^n − h(I^k)`, `A u B = S^n − h(I^{k−1}×{½})`. The latter is the
complement of an embedded `(k−1)`-disk, so `H~_*(A u B) = 0` by induction. In
the MV sequence of the cover `{A,B}` of
`A u B` the two terms `H~_{i+1}(A u B)` and `H~_i(A u B)` vanish; exactness at
`H~_i(A∩B)` and at `H~_i(A) ⊕ H~_i(B)` then makes `Φ` injective and surjective —
Hatcher's own step — so `Φ` is an **isomorphism**
`Φ : H~_i(S^n − h(I^k)) → H~_i(A) ⊕ H~_i(B)` for all `i`.
**Key step.** If a cycle `α` in `S^n − h(I^k)` is nonzero, then `Φ[α] = (i_*[α],
−j_*[α]) ≠ 0`, so `i_*[α] ≠ 0` or `j_*[α] ≠ 0`: `α` is a nonzero class in `A` or
in `B`. Applying this to `A = S^n − h(I^{k−1}×[0,½])` (again the complement of an
embedded `k`-cube, so the isomorphism applies) and bisecting, we produce nested
closed intervals `I_1 ⊇ I_2 ⊇ …`, lengths `→ 0`, with point `p = ∩_m I_m`, such
that `[α] ≠ 0` in `H~_i(S^n − h(I^{k−1}×I_m))` for every `m`. But by induction
`H~_i(S^n − h(I^{k−1}×{p})) = 0`, so `α = ∂β` for a chain `β` in
`S^n − h(I^{k−1}×{p})`. The finitely many images of the simplices of `β` form a
compact set contained in the increasing union `∪_m (S^n − h(I^{k−1}×I_m))` (equal
to the complement of `∩_m h(I^{k−1}×I_m) = h(I^{k−1}×{p})`); by Lemma P it lies
in one `S^n − h(I^{k−1}×I_m)`, making `α` a boundary there — contradiction. Hence
no nonzero cycle: `H~_i(S^n − h(I^k)) = 0`. ∎

## 11. Sphere facts (proved)

**(a) `H~_1(S^2) = 0`.** Let `N ≠ P` in `S^2`, `U_0 = S^2\{N}`, `U_1 = S^2\{P}`.
Both are open and homeomorphic to `R^2`, hence acyclic (Lemma C). `U_0 u U_1 = S^2`,
and `U_0 ∩ U_1 = S^2\{N,P}` is connected, so `H~_0(U_0∩U_1) = 0` (Lemma H). MV at
`n = 1` reads `0 → H~_1(S^2) → H~_0(U_0 ∩ U_1) = 0`, so `H~_1(S^2) = 0`.

**(b) `H~_0(S^2) = 0`.** `S^2` is connected, so `H_0(S^2) = Z` (Lemma H) and
`H~_0(S^2) = 0`.

**(c) `H~_1(S^2 − {two points}) = Z`.** By F3 this group is
`H~_1(R^2 − {0})`. Let `P⁺ = {(x,0) : x ≥ 0}`, `P⁻ = {(x,0) : x ≤ 0}`; put
`W⁺ = R^2 − P⁺`, `W⁻ = R^2 − P⁻`. Both are open; `W⁺` is star-shaped from
`(−1,0)` and `W⁻` from `(1,0)`, so both are acyclic (Lemma C). `W⁺ u W⁻ = R^2 − {0}`
and `W⁺ ∩ W⁻ = R^2 − (x-axis)`, which has two components (the half-planes), so
`H~_0(W⁺∩W⁻) = Z` (Lemma H). MV at `n = 1`: `0 → H~_1(R^2−{0}) → H~_0(W⁺∩W⁻) = Z → 0`
(the outer `H~_1(W^±)` vanish), so `H~_1(R^2−{0}) = Z`.

## 12. Proposition J (single-curve separation; `H~_0(S^2 \ gamma) = Z`, proved)

For an embedded circle `gamma = h(S^1) ⊂ S^2`, `H~_0(S^2 \ gamma) = Z`; hence
`S^2 \ gamma` has exactly two components.

*Proof.* Write `gamma` as the union of two closed arcs `A_1, A_2` (embedded
`D^1`) meeting in exactly two points, `A_1 ∩ A_2 = {x_0, x_1}` (split `S^1` at two
points and take the two halves). Then `S^2 − A_1`, `S^2 − A_2` are open,
`(S^2−A_1) u (S^2−A_2) = S^2 − {x_0,x_1} =: Y`, and
`(S^2−A_1) ∩ (S^2−A_2) = S^2 − gamma`. Each `A_i` is an embedded arc, so by
Proposition A (k=1) `H~_*(S^2 − A_i) = 0`; `Y` is connected, so
`H~_0(Y) = 0` (Lemma H). MV for the cover `{S^2−A_1, S^2−A_2}` of `Y` at `n = 1`
reads

    H~_1(S^2−A_1) ⊕ H~_1(S^2−A_2) = 0 → H~_1(Y) → H~_0(S^2−gamma) → H~_0(S^2−A_1) ⊕ H~_0(S^2−A_2) = 0,

so the displayed exact sequence collapses to `0 → H~_1(Y) → H~_0(S^2−gamma) → 0`
(the outer groups are `0`), and the middle map is an isomorphism: its kernel is
`im(0) = 0` and its image is `ker(→ 0) = all`. Hence `H~_0(S^2−gamma) ≅ H~_1(Y) = Z`
(Section 11(c)). `S^2−gamma` is open in `S^2`, hence locally path-connected, so
its components are its path-components; by Lemma H, `Z = H~_0 = Z^{c−1}` gives
`c − 1 = 1`, i.e. `c = 2`. ∎

This is the Jordan curve theorem on the sphere, i.e. Hatcher 2B.1(b) with
`n = 2, k = 1`, reached by a route that uses only the arc case (Proposition A).

## 13. The count: three components

Apply MV (Lemma M) to the open cover `S^2 = U u V`, `U = S^2\gamma`,
`V = S^2\delta`, so `U ∩ V = S^2\K`. The reduced sequence at `n = 1` reads

    H~_1(U) ⊕ H~_1(V) → H~_1(S^2) → H~_0(S^2\K) --Φ--> H~_0(U) ⊕ H~_0(V) → H~_0(S^2) → 0.

By Section 11, `H~_1(S^2) = 0` and `H~_0(S^2) = 0`. Substituting, exactness at
`H~_0(S^2\K)` gives `ker Φ = im(H~_1(S^2) → H~_0(S^2\K)) = 0`, so `Φ` is
injective; exactness at `H~_0(U) ⊕ H~_0(V)` gives
`im Φ = ker(H~_0(U) ⊕ H~_0(V) → H~_0(S^2) = 0) = everything`, so `Φ` is
surjective. Hence

    0 → H~_0(S^2\K) --Φ--> H~_0(S^2\gamma) ⊕ H~_0(S^2\delta) → 0

is short exact and `Φ` is an isomorphism. By Proposition J, each summand is `Z`,
so `H~_0(S^2\K) ≅ Z ⊕ Z`, of rank `1 + 1 = 2`. Finally `S^2\K` is open in `S^2`,
hence locally path-connected, so its components are its path-components; by
Lemma H, `rank H~_0 = 2` means `c − 1 = 2`, i.e. **`c = 3`**. So `S^2 \ K` has
exactly three components. (Program: `vanishing_sphere_terms_make_the_map_an_isomorphism`,
`each_single_curve_complement_has_rank_one`, `the_two_summands_add_to_rank_two`,
`rank_two_forces_three_components`.)

This uses only that `gamma, delta` are disjoint embedded circles; the
non-zero-degree hypothesis is not needed for the count.

## 14. What this gives, and what it does not

- **Gives.** To h42 `Claim` step 1, r2-g3-annulus-embedding-extends step 4, and
  h43 / G4: the exact sequence `0 → H~_0(S^2\K) → Z ⊕ Z → 0` and the count
  `S^2\K` has exactly three components. This is the "region between two curves
  is separated" fact, from derived homology. It handles **non-graph** essential
  curves, which graph separation cannot.
- **Does not give.** That the middle region is an annulus, a disc, an area, or
  has a collar; that needs Schoenflies or the classification and is not claimed.
  Nor the naming of the components or the location/relative-compactness/frontier
  facts — the r3 leaf's steps 2-7 and the sibling leaves. The count is all.
- **Strict closure: not claimed.** Every step is shown; there is no read-only
  join, no open reduction and no missing case, and the credited Hatcher
  statements were confirmed verbatim from the source PDF (Section 0). Two
  reasons keep strict closure open, the same two the sibling
  `h4-k8-topology-sphere-jordan-read` records: (i) the singular-homology
  construction F2 is the definitional modelling foundation, and the elementary
  facts F0, F1, F4 are taken as standard; the homeomorphism facts F3 are now
  explicit formulas with continuous inverses, verified in Section 2, so they
  are not an unproved input; and (ii) this re-check is the workflow's own, not
  a fully independent one. Offered as **proved** relative to F, pending an
  outside check (Section 2).

## 15. Alternatives, and why a homology input is needed (obstruction)

The two toolkits this repo has proved from the definitions are (i) **elementary
graph separation** (a circle that is a graph over the base is straightened by a
homeomorphism) and (ii) the **winding number of a loop `S^1 → S^1`** by path
lifting. Neither reaches a **non-graph** Jordan curve: (i)'s straightening exists
only for a graph, and (ii) computes a degree and says nothing about the ambient
components. So the separation of a general curve needs a tool strictly beyond
both, and the homology input above is such a tool. The alternative homology
tools are Alexander duality (`H~_0(S^2\K) ≅ H^1(K) = Z ⊕ Z`) or Schoenflies;
both are deeper and not used. Within the homology route the smallest engine is
the small-chains lemma (Lemma S), elementary combinatorics plus compactness,
which is reproduced here rather than cited.

## 16. Sorries, joins and checks

- **No `sorry`** in the program and none in the words above. chemlean cannot
  state a group, a component, a functor, continuity or compactness, so the
  topology is not in the program; the program checks only the scalar/real
  arithmetic the proof uses (indices, the count `c − 1 = 2 ⇒ c = 3`, the
  subdivision ratio, the cone cancellation, the halving lengths).
- **Checks (exact output).**
  - `uv run chemlean three_bodies/leaves/h4-k8-topology-mayer-vietoris-read.chem.py`
    -> `ok (12 theorems; resting 9 on assumptions)`, exit 0 (re-run this pass).
  - `uv run chemlean --sorries three_bodies/leaves/h4-k8-topology-mayer-vietoris-read.chem.py`
    -> the same line, and no `sorry` listed (0 sorries).
  - `uv run ruff check three_bodies/leaves/h4-k8-topology-mayer-vietoris-read.chem.py`
    -> `All checks passed!`; `uv run ruff format --check ...` -> `1 file already formatted`.
  - The credited Hatcher statements were re-fetched and matched against the
    source text this pass; the exact lines are quoted in Section 0.
  - `general_theorem.chem.py` was not run: this leaf edits no file it uses.
- **No float run.** No number here is a float result.
