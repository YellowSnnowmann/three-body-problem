# h4-k8-topology-sphere-jordan-read: Hatcher 2B.1 from a cone lemma and one belt lemma

Escalation leaf of K8 (topology), branch H4, kind textbook (tractability 3/5). It is the
source-complete escalation of
[r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md),
which used Hatcher **Proposition 2B.1** as a read statement, and of an earlier version of *this*
leaf. It proves 2B.1(a),(b) outright, with the Jordan curve theorem as the case `n = 2, k = 1`.
Program: [h4-k8-topology-sphere-jordan-read.chem.py](h4-k8-topology-sphere-jordan-read.chem.py).

**The lemma.** For an embedding `h : D^k -> S^n` (identified with `I^k`), `H~_i(S^n - h(D^k)) = 0`
for all `i`; and for an embedding `h : S^k -> S^n` with `k < n`, `H~_i(S^n - h(S^k))` is `Z` for
`i = n - k - 1` and `0` otherwise.

**What this escalation pass changed.** The previous version reproduced the general
homotopy-invariance theorem (Hatcher Theorem 2.10, the prism operator) and used it for *every*
acyclicity claim and for the sphere recursion. This pass changes the reduction, not the claim:

1. **A smaller engine.** The general homotopy-invariance theorem is removed. Its two roles are
   taken by **Lemma C**, a direct chain homotopy showing a star-shaped set is acyclic — so `R^m`,
   `D^k = I^k` and every convex piece are acyclic with no homotopy machinery at all — and by
   **Lemma Belt**, a single explicit contraction of `S^{m-1} x R` onto `S^{m-1}`. Every old use of
   "contractible => acyclic" becomes an instance of Lemma C. The prism computation survives only
   inside Lemma Belt, where it is a computation about one map `γ`, not a theorem about all
   homotopies. The statement and the staging — 2B.1(a) by the cube split, 2B.1(b) by the
   hemispheres — are unchanged.
2. **A precise obstruction.** The sphere homology, and 2B.1(b), cannot be reached from the cone
   lemma and Mayer-Vietoris alone: a Mayer-Vietoris cover of `S^m` by two acyclic open sets forces
   their intersection to carry `H~_{m-1} = H~_m(S^m) = Z`, so the intersection is never acyclic and
   never star-shaped, and Lemma C cannot evaluate it. The belt contraction — equivalently homotopy
   invariance — is irreducible. This is exactly the step Hatcher's own proof of 2B.1(b) leaves
   unsaid at its base case `k = 0` (Section "Obstruction"). The consumer's case `n = 2, k = 1`
   needs only low-degree facts and *is* free of the belt; the sibling
   [h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md) reaches it that way.
3. **A genuine read, and an independent re-derivation.** This pass fetched Hatcher chapter 2 and
   read 2B.1 with its proof, Theorem 2.10, Proposition 2.21 (all four levels), the Mayer-Vietoris
   derivation, and the paragraph after 2B.1. It re-derived every lemma below independently of the
   previous version.
4. **Two repairs from review, applied to the same claim.** (i) The prism cancellation inside Lemma
   Belt now writes out the mixed `i = j` faces: for `1 ≤ i ≤ n` the face `[v_0,…,v_{i-1},w_i,…,w_n]`
   occurs from prism `i` (omit `v_i`, sign `+1`) and from prism `i-1` (omit `w_{i-1}`, sign `-1`),
   so it cancels; only the two bases `[w_0,…,w_n]` (`+1`) and `[v_0,…,v_n]` (`-1`) survive. (ii) The
   fact **F0'** is added, and every base case that identifies a complement of a point or of two
   points with `R^n` or `S^{n-1} x R` cites it, because F3's homeomorphisms are stated only at
   `e_{n+1}` and `±e_{n+1}`. F0' places one puncture by a rotation; for two punctures a rotation
   alone is not enough (it preserves the distance), so F0' rotates one point away and uses a
   translation of `R^n` plus the radial map to identify the two-point complement with
   `S^{n-1} x R`. Neither change touches the statement, the bounds, or the cases.

**Joins that no program checks** (the repo rule): none. The program checks only scalar algebra;
there is no read-only join and no `sorry`, and every topological step is in the words below.

**Verdict: proved.** Every step is shown on the foundation F — the standard construction of
singular homology (F2) and elementary point-set topology — and the lemmas below. Strict closure is
**not** claimed, only because (i) the singular-homology construction is taken as the definitional
foundation F2 (a modelling choice, not a citation to a theorem) and (ii) no verifier outside this
workflow has seen it; this pass's re-check is the workflow's own, as the previous version also
recorded. No Schoenflies, Thomassen, invariance of domain, Alexander duality, or smooth route is
used. It supplies the single-curve separation `J1` for `h42` `Claim` step 1,
`r2-g3-annulus-embedding-extends` steps 1/4, `h43` T(ii), G4-Stokes, and the `SEP` row of
[h4-k6-herman-intersection-topology-complete](h4-k6-herman-intersection-topology-complete.md).

## Sources, and what was actually read

- **Hatcher, *Algebraic Topology* (2002), chapter 2 — READ this pass.** Source: the chapter-2 PDF
  `pi.math.cornell.edu/~hatcher/AT/ATch2.pdf`, fetched this pass and its text extracted with
  `pdftotext -layout`. Passages read in full:
  - **§2.B, Proposition 2B.1(a),(b)** and its complete proof — induction on `k`; the cube split and
    the cycle-not-a-boundary step for (a); the hemispheres and the base case `S^n - h(S^0) ~
    S^{n-1} x R` for (b) — and the paragraph after it (the Jordan curve theorem as `n = 2, k = 1`;
    the `k = n` case with `H~_{-1}(empty set) = Z`; non-embeddability of `S^n` in `R^n`, i.e.
    invariance of dimension, which is where the "nonempty" clause of Proposition A comes from).
    Reproduced as Propositions A and B.
  - **§2.1, Theorem 2.10** and its proof by the prism operator `P`, the relation
    `∂P + P∂ = g_# - f_#`, and **Corollary 2.11** (a homotopy equivalence induces isomorphisms;
    a contractible space is acyclic). The prism computation is reproduced inside Lemma Belt;
    nothing else uses it.
  - **§2.1, Proposition 2.21** (small chains) and its four-level proof — barycentric subdivision,
    the diameter bound `n/(n+1)`, the subdivision operator `S`, the chain homotopy `T` with
    `∂T + T∂ = 1 - S`, the iterates `D_m`, the choice of `m(σ)` as the least integer with
    `S^{m(σ)}σ` small, and the operator `ρ = 1 - ∂D - D∂`. Reproduced as Lemma S.
  - **§2.2, the Mayer-Vietoris derivation** from the short exact sequence
    `0 -> C_n(A ∩ B) -> C_n(A) ⊕ C_n(B) -> C_n(A+B) -> 0` and Proposition 2.21, and the sentence
    giving the reduced form. Reproduced as Lemma M.
- **Read from the repo:** LEAF_B.md sections H/H6/H7; H-README.md; H-ROUND2.md; H-ROUND3.md
  section k8; CORE-H-k8-topology.md; `r3-k8-topology-essential-jordan-separates-cylinder`; the h4-k8
  siblings `h4-k8-topology-mayer-vietoris-read`, `read-jordan-winding-essential-separation`,
  `essential-circle-separation-read`, `single-essential-curve-separation`,
  `two-curves-three-components`, `elementary-graph-separation`, `winding-from-lifting`; chemlean
  `docs/specs/language.md`.
- **Not read, not used.** Thomassen, *The Jordan-Schoenflies theorem and the classification of
  surfaces* (1992); Schoenflies; Hatcher 2B.3 (invariance of domain); Alexander duality; the
  smooth-Jordan mod-2 route; the graph-separation route; excision and the long exact sequence of a
  good pair. Nothing rests on a paper seen only quoted.
- A float run is a guess and not a proof; none is used.
- **Joins by reading: none.** Lemma S and Lemma Belt follow Hatcher's proofs, credited, but every
  step of each is written out, so neither is a read-only join. Everything else follows from F.

## Foundation F (used; elementary and definitional, not a read theorem)

- **F0.** `R` has its usual topology, `R^m` the product topology, subsets the subspace topology.
  `S^n = {x in R^{n+1} : |x| = 1}`, `D^k = I^k = [0,1]^k`, `∂I^k = S^{k-1}`, `e_{n+1} =
  (0,…,0,1)`. An **embedding** is a homeomorphism onto its image; a continuous injective map from a
  compact space to a Hausdorff space is an embedding. So `h(D^k)`, `h(S^k)` are compact and closed
  and their complements are open.
- **F0' (placing one or two punctures).** `O(n+1)` acts on `S^n` by homeomorphisms, transitively on
  points, and the stabiliser of `e_{n+1}` is `O(n)`, transitive on `S^{n-1}`. So a rotation carries
  any **one** point to `e_{n+1}`. A rotation cannot carry an arbitrary pair to `±e_{n+1}` (it
  preserves the distance, and only antipodal pairs are at distance `2`); instead, for `n ≥ 1` and two
  distinct points `p ≠ q`, rotate `p` to `e_{n+1}`, so `S^n - {p,q} ≅ R^n - {r}` with `r ≠ 0` (F3),
  and the translation `x ↦ x - r` followed by the radial map `x ↦ (x/|x|, log|x|)` identifies
  `R^n - {0} ≅ S^{n-1} x R`. With F3's `S^n - {±e_{n+1}} ≅ S^{n-1} x R`, this gives
  `S^n - {two distinct points} ≅ S^{n-1} x R` for **any** pair, not only `±e_{n+1}`.
- **F1.** `R` is order-complete; `I^k` is compact; a continuous image of a compact space is compact;
  a compact subset of an increasing union of open sets lies in one member; every open cover of a
  compact metric space has a **Lebesgue number** `ε > 0` (bisection).
- **F2 (singular chains).** `Δ^n ⊂ R^{n+1}` is the standard `n`-simplex, faces `Δ^n_i`. A singular
  `n`-simplex of `X` is a continuous `σ : Δ^n -> X`. `C_n(X)` is the free abelian group on them,
  `∂ : C_n -> C_{n-1}` the boundary, `∂∂ = 0`, `H_n(X)` the homology. The **augmented** complex adds
  `ε : C_0(X) -> Z`, `ε(Σ n_i σ_i) = Σ n_i`, in degree `-1`; the **reduced homology** `H~_n(X)` is
  its homology, so `H~_n = H_n` for `n ≥ 1` and `H~_{-1} = 0` for nonempty `X`. The pushforward
  `σ_#`, the boundary `∂` and the augmentation `ε` are the only ingredients. `R^n` is convex, hence
  star-shaped from each of its points.
- **F3 (explicit homeomorphisms).** With `N = e_{n+1}`: stereographic projection
  `x ↦ (x_1,…,x_n)/(1 - x_{n+1})` maps `S^n - {N}` homeomorphically onto `R^n`, inverse
  `y ↦ (2y, |y|^2 - 1)/(1 + |y|^2)`; and `x ↦ (x'/|x'|, x_{n+1}/|x'|)` (with `x' = (x_1,…,x_n) ≠ 0`)
  maps `S^n - {±e_{n+1}}` homeomorphically onto `S^{n-1} x R`, inverse `(u,t) ↦ (u,t)/sqrt(1+t^2)`.
  On `Q = S^{m-1} x R` the **slice** is `s(x) = (x,0)` and the **projection** is `π(x,t) = x`.
- **F4.** A continuous image of a connected space is connected; the image of a connected set lies in
  one component; an open subset of `S^n` is locally path-connected, so its components are its
  path-components and are open.

## Lemma C (a star-shaped set is acyclic; the cone lemma, direct)

**Statement.** If `Y ⊆ R^N` is star-shaped with respect to `p ∈ Y` (that is, `[p,y] ⊆ Y` for every
`y`, in particular if `Y` is convex), then `H~_n(Y) = 0` for all `n`.

**Proof.** For a singular simplex `σ : Δ^n -> Y` define the join `p * σ : Δ^{n+1} -> Y` by
`(p*σ)(t_0,…,t_{n+1}) = t_0 p + (t_1+…+t_{n+1}) σ(s)`, `s = (t_1,…,t_{n+1})/(t_1+…+t_{n+1})`, and
`p*σ = p` when `t_1 = … = t_{n+1} = 0`. Its image lies in `Y` because `Y` is star-shaped at `p`.
Extend linearly to `c : C_n(Y) -> C_{n+1}(Y)` and set `c([∅]) = [p]` on `C_{-1}(Y) = Z`.
**Cone formula** `∂c + c∂ = 1` on the augmented complex: it suffices to check on a generator `σ`.
The face `t_0 = 0` of `Δ^{n+1}` is `σ` (sign `+1`); the face `t_i = 0`, `i ≥ 1`, is
`p * (σ|Δ^n_{i-1})` (sign `(-1)^i`), so `∂(p*σ) = σ - p*(∂σ)`. For a `0`-simplex `∂σ = [∅]` and
`c[∅] = [p]`, the same identity holds. Thus `∂c + c∂ = 1` on the augmented complex, whose homology
is `H~_*`; on a cycle `∂c + c∂ = 1` gives `α = ∂c(α)`, a boundary, so `H~_n(Y) = 0`. ∎

## Lemma S (small chains; Hatcher Proposition 2.21; reproduced in full)

**Statement.** Let `U = {U_j}` be subspaces of `X` whose **interiors** cover `X`, and let
`C_n^U(X) ⊂ C_n(X)` be the chains each of whose simplices has image in some `U_j`. Then `C_*^U(X)`
is a subcomplex and the inclusion `ι : C_*^U(X) -> C_*(X)` is a chain homotopy equivalence, so it
induces isomorphisms on homology.

**Proof (four levels, Hatcher §2.1).**

*(1) Barycentric subdivision and the diameter bound.* For `Δ = [v_0,…,v_n]` with barycenter
`b = (1/(n+1))Σ v_i`, the subdivision is the set of simplices `[b,w_0,…,w_{n-1}]` as
`[w_0,…,w_{n-1}]` runs over the subdivision of a face (inductively; `n = 0` is `[v_0]`). Every
sub-simplex has diameter `≤ n/(n+1)·diam(Δ)`: the diameter of a simplex is its largest vertex
distance, since `|w - Σ t_j v_j| ≤ Σ t_j |w - v_j| ≤ max_j |w - v_j|`; if neither vertex is `b`,
both lie in a proper face and induction applies, otherwise one is `b` and the other may be taken to
be a vertex `v_i`, and writing `b = (1/(n+1)) v_i + (n/(n+1)) b_i` with `b_i` the barycenter of the
opposite face gives `|b - v_i| = (n/(n+1))|v_i - b_i| ≤ (n/(n+1)) diam(Δ)`. Iterating,
`diam(S^r Δ) ≤ (n/(n+1))^r diam(Δ) -> 0`.

*(2) Linear chains.* For convex `Y ⊂ R^m` the linear maps `Δ^n -> Y` span a subcomplex `LC_*(Y)`;
set `LC_{-1}(Y) = Z·[∅]`. For `b ∈ Y` the cone operator `b[w_0,…,w_n] = [b,w_0,…,w_n]` satisfies
`∂b + b∂ = 1` on `LC(Y)` (the cone formula of Lemma C, checked on a basis element). Define
`S(λ) = b_λ(S∂λ)`, `S = 1` on `LC_{-1}(Y)`; then `∂S = S∂`
(`∂Sλ = ∂b_λ(S∂λ) = S∂λ - b_λ∂(S∂λ) = S∂λ - b_λS(∂∂λ) = S∂λ`). Define `T(λ) = b_λ(λ - T∂λ)`,
`T = 0` on `LC_{-1}(Y)`; then `∂T + T∂ = 1 - S`
(`∂Tλ = λ - T∂λ - b_λ(S∂λ) = λ - T∂λ - Sλ`, by induction and `∂∂ = 0`).

*(3) General chains.* Set `Sσ = σ_# SΔ^n`, `Tσ = σ_# TΔ^n`. Since `σ_#` is a chain map and is
natural, `∂S = S∂` and `∂T + T∂ = 1 - S` hold on all of `C_*(X)`.

*(4) Iteration and `ρ`.* `D_m = Σ_{0 ≤ i < m} T S^i` satisfies `∂D_m + D_m∂ = 1 - S^m`. For a
simplex `σ`, the sets `σ^{-1}(int U_j)` cover the compact metric `Δ^n`; take a Lebesgue number `ε`
and let `m(σ)` be the **least** integer with `S^{m(σ)}σ ∈ C_n^U(X)` (the diameter bound plus a
finer subdivision give existence; raising `m` keeps membership, since a simplex of `S^mσ` maps into
some `U_j` and so do its subdivisions). By definition `S^{m(σ)}σ ∈ C^U`; and since `C_*^U` is a
subcomplex, `∂(S^{m(σ)}σ) = Σ_j ±S^{m(σ)}σ_j` lies in `C^U`, so `m(σ_j) ≤ m(σ)` for every face.
Set `Dσ = D_{m(σ)}σ` and `ρ := 1 - ∂D - D∂`. Then `ρ` is a chain map
(`∂ρ = ∂ - ∂D∂ = ρ∂`, using `∂∂ = 0`); it lands in `C_*^U(X)`, because
`ρ(σ) = S^{m(σ)}σ + Σ_j ±(D_{m(σ)}σ_j - D_{m(σ_j)}σ_j) = S^{m(σ)}σ + Σ_j ±Σ_{m(σ_j) ≤ i < m(σ)}
T S^i σ_j`, the first term is in `C^U`, and each `T S^i σ_j` is too (`S^i σ_j ∈ C^U` for
`i ≥ m(σ_j)`, and `T` carries `C^U` into `C^U`); and `∂D + D∂ = 1 - ιρ` with `ρι = 1`, because
`σ ∈ C^U` forces `m(σ) = 0`, so `Dσ = D_0σ = 0` and `ρσ = σ` there. Hence `ρ` is a chain homotopy
inverse of `ι`. ∎

## Lemma Z (long exact sequence of a short exact sequence of chain complexes; proved)

Let `0 -> A_* --f--> B_* --g--> C_* -> 0` be degreewise short exact and commute with `∂`. Then there
is a long exact sequence `… -> H_n(A) --f_*--> H_n(B) --g_*--> H_n(C) --δ--> H_{n-1}(A) -> …`.
*Proof.* For a cycle `c ∈ C_n` pick `b` with `g(b) = c`; `g(∂b) = 0`, so `∂b = f(a)` for a unique
`a`, and `f(∂a) = ∂∂b = 0` with `f` injective makes `a` a cycle; set `δ[c] = [a]`, well defined
since another lift gives `a + ∂a''`. Exactness: `g_*f_* = 0`; if `g(b) = ∂c'`, lift `c'` to `b'`,
then `b - ∂b' ∈ ker g = im f`, say `f(a)`, and `[b] = f_*[a]`; `δg_* = 0`; if `δ[c] = 0` then
`a = ∂a''`, so `b - f(a'')` is a cycle mapping to `c`; if `f(a) = ∂b` then `c := g(b)` is a cycle
with `δ[c] = [a]`. ∎

## Lemma F (functoriality and homeomorphism-invariance of reduced homology; proved)

A continuous `f : X -> Y` induces `f_# : C_n(X) -> C_n(Y)`, `σ ↦ f∘σ`, with `f_#∂ = ∂f_#` and
`ε f_# = ε` in degree `0`, hence `f_* : H~_n(X) -> H~_n(Y)` with `(g∘f)_* = g_* f_*`,
`(id)_* = id`. If `f` is a homeomorphism then `(f^{-1})_#` is inverse to `f_#`, so `f_*` is an
isomorphism on `H~_*`. In particular the maps in Lemma M are defined, a chain that is a boundary in
a subspace is a boundary in the ambient space, and the homeomorphisms of F3 induce isomorphisms of
reduced homology. ∎

## Lemma M (reduced Mayer-Vietoris sequence; derived from Lemma S)

**Statement.** If `A, B ⊆ X` are open with `X = A ∪ B` and `A ∩ B ≠ ∅`, there is a long exact
sequence `… -> H~_n(A∩B) --Φ--> H~_n(A) ⊕ H~_n(B) --Ψ--> H~_n(X) --δ--> H~_{n-1}(A∩B) -> …`, ending
`… -> H~_0(X) -> 0`, with `Φ = (i_*, -j_*)`, `Ψ = (k_*, l_*)` induced by the inclusions.
*Derivation.* Let `C_n(A+B) ⊂ C_n(X)` be the chains that are a sum of a chain in `A` and a chain in
`B`; `∂` preserves it. With `φ(x) = (x,-x)`, `ψ(x,y) = x+y`,
`0 -> C_n(A∩B) --φ--> C_n(A) ⊕ C_n(B) --ψ--> C_n(A+B) -> 0` is exact for each `n`: `ker φ = 0`
(a chain in `A∩B` that is zero in `A` is zero); `ψφ = 0`; if `x+y = 0` then `x = -y` lies in `A∩B`,
so `ker ψ ⊆ im φ`; `ψ` is onto by definition of `C_n(A+B)`. By Lemma Z this is a long exact
sequence with middle group `H_n(C(A+B))`. The cover `{A,B}` has interiors covering `X` and
`C_n(A+B) = C_n^{U}(X)`, so by Lemma S the inclusion `C_*(A+B) -> C_*(X)` is a homology
isomorphism; this gives the unreduced sequence. Augmenting every complex by `ε` adds the exact row
`0 -> Z --φ--> Z ⊕ Z --ψ--> Z -> 0` in degree `-1`, so Lemma Z gives the **reduced** sequence,
ending `… -> H~_0(X) -> 0` (the augmented complexes have `H_{-1} = 0`, as `A, B, A∩B, X ≠ ∅`). ∎

## Lemma H (`H_0` counts path components; proved)

For nonempty `X`, `H_0(X) = ⊕_{path components} Z`, so `H~_0(X) = Z^{c-1}` with `c` the number of
path-components. *Proof.* `C_0(X) = ⊕_{x∈X} Z·[x]` and `im ∂_1` is generated by `[σ(e_1)] -
[σ(e_0)]` over `1`-simplices; a path from `x` to `y` is a `1`-simplex with boundary `[y] - [x]`, so
`[y] - [x] ∈ im ∂_1` within one path-component, and conversely each generator joins two points of
one path-component. Hence `H_0(X) = ⊕_{components} Z`; the augmentation `ε_*` is summation, so
`H~_0(X) = ker ε_* = Z^{c-1}`. ∎

## Lemma P (compactness step; proved)

If `K` is compact, `U_1 ⊆ U_2 ⊆ …` open, and `K ⊆ ∪_m U_m`, then `K ⊆ U_M` for some `M`.
*Proof.* A finite subcover plus nestedness. ∎

## Lemma Belt (the contraction of `S^{m-1} x R` onto `S^{m-1}`; the one homotopy input)

**Statement.** Let `m ≥ 1`, `Q = S^{m-1} x R`, `π : Q -> S^{m-1}` the projection, `s` the slice
`s(x) = (x,0)`. Then `π_* : H~_i(Q) -> H~_i(S^{m-1})` is an isomorphism for every `i`, with
inverse `s_*`.

**Proof.** Put `ρ = s π : Q -> Q`, `ρ(x,t) = (x,0)`, and `γ : Q x I -> Q`,
`γ((x,t),u) = (x,(1-u)t)`. Then `γ(-,0) = id_Q` and `γ(-,1) = ρ`. In `Δ^n x I` put
`Δ^n x {0} = [v_0,…,v_n]`, `Δ^n x {1} = [w_0,…,w_n]`, `v_i` and `w_i` projecting to the same point
of `Δ^n`; moving a vertex from `v_i` to `w_i`, starting at `v_n`, covers `Δ^n x I` by the `n+1`
simplices `[v_0,…,v_i,w_i,…,w_n]`, consecutive ones meeting in an `n`-simplex face. For a singular
simplex `σ : Δ^n -> Q` put `P(σ) = Σ_{i=0}^n (-1)^i γ∘(σ x id_I)|[v_0,…,v_i,w_i,…,w_n]`, the
bracket being the affine `(n+1)`-simplex of `Δ^n x I` composed with `γ∘(σ x id_I)`; extend linearly
to `P : C_n(Q) -> C_{n+1}(Q)`.

*Relation* `∂P + P∂ = ρ_# - id_#` (Hatcher's prism computation, for this `γ`). Omitting one vertex
of `[v_0,…,v_i,w_i,…,w_n]`,
`∂[v_0,…,v_i,w_i,…,w_n] = Σ_{j≤i} (-1)^j [v_0,…,v̂_j,…,v_i,w_i,…,w_n] + Σ_{j≥i} (-1)^{j+1}
[v_0,…,v_i,w_i,…,ŵ_j,…,w_n]`. Multiplying by `(-1)^i` and summing over `i`: the terms with `i = j`
cancel in pairs except `i = j = 0` (`= γ∘(σ x id)|[v̂_0,w_0,…,w_n] = ρ∘σ`, sign `+1`) and
`i = j = n` (`= -γ∘(σ x id)|[v_0,…,v_n] = -σ`, sign `-1`); each remaining `i = j` mixed face occurs
once with sign `+1` and once with `-1`, so it cancels. The terms with `i ≠ j` are exactly `-P(∂σ)`,
matching term by term with the opposite sign, since `(σ|face) x id = (σ x id)|(face x I)`. Hence
`∂P(σ) = ρ_#(σ) - σ - P∂(σ)`, and by linearity `∂P + P∂ = ρ_# - id_#`.

*Conclusion.* For a cycle `α`, `ρ_#(α) - α = ∂P(α) + P∂(α) = ∂P(α)` is a boundary, so `ρ_* = id`
on `H~_*`. With `ρ = s π` that is `s_* π_* = id`, while `π_* s_* = (π s)_* = id` since `π s = id`.
So `π_*` is an isomorphism with inverse `s_*`. (The reduced statement is identical: `ε f_# = ε` on
degree `0`.) ∎

## Lemma SP (reduced homology of spheres; from Lemmas C, Belt, M)

**Statement.** `H~_i(S^m) = Z` for `i = m` and `0` for `i ≠ m`.

**Proof (induction on `m`).** *m = 0.* `S^0 = {±1}` has two path-components, so `H_0(S^0) = Z^2` and
`H~_0(S^0) = Z` (Lemma H). For `i ≥ 1`, `S^0` is discrete, so every singular `i`-simplex is constant,
determined by its value in `{±1}`: `C_i(S^0) = Z⟨+1⟩ ⊕ Z⟨-1⟩`, and the boundary of a constant
`i`-simplex at `x` is `(Σ_{j=0}^{i}(-1)^j)` times the constant `(i-1)`-simplex at `x`, so `∂_i` is
multiplication by `Σ_{j=0}^{i}(-1)^j` — equal to `1` for `i` even and `0` for `i` odd. Hence for
`i ≥ 1`: if `i` is odd then `ker ∂_i = C_i` while `∂_{i+1} = id` gives `im ∂_{i+1} = C_i`, so
`H_i = 0`; if `i ≥ 2` is even then `∂_i = id` gives `ker ∂_i = 0`, so again `H_i = 0`. Thus
`H~_i(S^0) = Z` iff `i = 0`. *Step, m ≥ 1.* Choose
`N ≠ P` in `S^m`, `U = S^m - {N}`, `V = S^m - {P}`. Both are open, `U ∪ V = S^m`,
`U ∩ V = S^m - {N,P} ≠ ∅`. Each of `U, V` is homeomorphic to `R^m` (F3 after F0' places the
puncture at `e_{m+1}`); `R^m` is convex, hence acyclic (Lemma C), so by Lemma F `H~_*(U) =
H~_*(V) = 0`. And `U ∩ V ≅ S^{m-1} x R`
(F0': a complement of two distinct points is `S^{m-1} x R`), so by Lemma F and Lemma Belt `H~_*(U ∩ V) ≅
H~_*(S^{m-1})`. Lemma M for the cover `{U,V}` gives the exact segment
`0 = H~_i(U) ⊕ H~_i(V) -> H~_i(S^m) -> H~_{i-1}(U ∩ V) -> H~_{i-1}(U) ⊕ H~_{i-1}(V) = 0`, i.e.
`0 -> H~_i(S^m) -> H~_{i-1}(S^{m-1}) -> 0`, so `H~_i(S^m) ≅ H~_{i-1}(S^{m-1})`. By induction the
right side is `Z` exactly when `i-1 = m-1`, i.e. `i = m`, and `0` otherwise. ∎

## Proposition A (Hatcher 2B.1(a))

For an embedding `h : D^k -> S^n`, `H~_i(S^n - h(D^k)) = 0` for all `i`.

**Proof (induction on `k`).** `k = 0`. `D^0` is a point, so `S^n - h(D^0) ≅ S^n - {pt} ≅ R^n`
(F0' places `pt` at `e_{n+1}`, then F3); `R^n` is convex, hence acyclic (Lemma C), so by Lemma F
`H~_i(S^n - h(D^0)) = 0`. Step. Assume the claim for
`k-1`, replace `D^k` by the cube, and put
`A = S^n - h(I^{k-1} x [0,1/2])`, `B = S^n - h(I^{k-1} x [1/2,1])`. Since `h` is injective,
`A ∪ B = S^n - h(I^{k-1} x {1/2})` and `A ∩ B = S^n - h(I^k)`; both are open (F0). `A ∩ B ≠ ∅`:
if `h(I^k) = S^n` then `h` is a homeomorphism, so `H~_n(I^k) ≅ H~_n(S^n)`; but `I^k` is convex, so
`H~_n(I^k) = 0` (Lemma C) while `H~_n(S^n) = Z` (Lemma SP). The set `h(I^{k-1} x {1/2})` is an
embedded `(k-1)`-disk, so by induction `H~_i(A ∪ B) = 0` for all `i`. Lemma M then gives the exact
sequence; with `H~_*(A ∪ B) = 0` the maps `Ψ` (into `0`) and `δ` (out of `0`) vanish, and exactness
forces
`Φ : H~_i(S^n - h(I^k)) -> H~_i(A) ⊕ H~_i(B)` to be an isomorphism for all `i`.

> **Key step.** If an `i`-cycle `α` in `S^n - h(I^k)` is not a boundary there, then it is not a
> boundary in `A` or not in `B`. Indeed `[α] ≠ 0`, so `Φ[α] ≠ 0` by the isomorphism, and by Lemma F
> the components of `Φ[α]` are `i_*[α]` and `-j_*[α]`; a nonzero pair has a nonzero component.

**Nested-interval contradiction.** Suppose a cycle `α` in `S^n - h(I^k)` is not a boundary. Apply the
key step to `I_1 = [0,1]`: `α` is not a boundary in `S^n - h(I^{k-1} x J)` for one half `J`; call it
`I_2`. Bisect `I_2` and repeat (the midpoint set `I^{k-1} x {midpoint}` is again an embedded
`(k-1)`-disk, so the key step applies): this produces closed intervals `I_1 ⊇ I_2 ⊇ …` with
`length(I_m) = 2^{-(m-1)} -> 0` and `α` not a boundary in `S^n - h(I^{k-1} x I_m)` for any `m`. Their
intersection is a single point `p` (finite intersection property plus shrinking diameters, F1). Now
`α` is a cycle in `S^n - h(I^{k-1} x {p})`, and `h(I^{k-1} x {p})` is an embedded `(k-1)`-disk, so
by induction `α = ∂β` for a chain `β` in `S^n - h(I^{k-1} x {p})`. The finitely many simplices of
`β` have compact images with union a compact `K`, and the sets `U_m = S^n - h(I^{k-1} x I_m)` are
open, increasing, and cover `S^n - h(I^{k-1} x {p})` (their union is `S^n` minus `∩_m h(I^{k-1} x
I_m) = h(I^{k-1} x {p})`, using that `h` is injective). By Lemma P, `K ⊆ U_m` for some `m`. Then
`β` is a chain in `U_m` and `α = ∂β` is a boundary there, contradicting the choice of `I_m`.

Hence no cycle is a non-boundary: `H~_i(S^n - h(I^k)) = 0` for all `i` (for `i = 0`, "cycle" is read
in the augmented complex). ∎

## Proposition B (Hatcher 2B.1(b))

For an embedding `h : S^k -> S^n` with `k < n`, `H~_i(S^n - h(S^k))` is `Z` for `i = n-k-1` and `0`
otherwise. (The hypothesis `k < n` is the well-posed one: for `k = n` the set `S^n - h(S^n)` is
empty, and for `k > n` no embedding exists. This is not a weakening; it is what the statement means.)

**Proof (induction on `k`).** `k = 0`. `S^0` is two points, so `S^n - h(S^0) ≅ S^n - {two points} ≅
S^{n-1} x R` (F0': a complement of two distinct points is `S^{n-1} x R`), whose reduced homology is
that of `S^{n-1}` (Lemma Belt, Lemma F), namely `Z` in
degree `n-1 = n-0-1` and `0` otherwise (Lemma SP). Step. Write `S^k = D^k_+ ∪ D^k_-`, the two closed
hemispheres, with `D^k_+ ∩ D^k_- = S^{k-1}`. Put `A = S^n - h(D^k_+)`, `B = S^n - h(D^k_-)`. Both are
open, and each is the complement of an embedded `k`-disk, so by Proposition A `H~_i(A) = H~_i(B) = 0`
for all `i`. Also `A ∪ B = S^n - h(S^{k-1})` and `A ∩ B = S^n - h(S^k)`, the latter nonempty since
`k < n`: if `h(S^k) = S^n` then `H~_k(S^k) = Z ≅ H~_k(S^n) = 0` (Lemma SP, using `k < n`), absurd.
Lemma M with `H~_*(A) = H~_*(B) = 0` gives, at each `i`, the exact segment
`0 -> H~_i(A ∪ B) -> H~_{i-1}(A ∩ B) -> 0`, so `H~_i(S^n - h(S^{k-1})) ≅ H~_{i-1}(S^n - h(S^k))`;
equivalently `H~_j(S^n - h(S^k)) ≅ H~_{j+1}(S^n - h(S^{k-1}))`. By induction the right side is `Z`
exactly when `j+1 = n-(k-1)-1 = n-k`, i.e. `j = n-k-1`, and `0` otherwise. ∎

## The Jordan curve theorem (specialization `n = 2, k = 1`)

Proposition B at `n = 2, k = 1` gives `H~_i(S^2 - h(S^1)) = Z` for `i = 2-1-1 = 0` and `0`
otherwise. The complement is open in `S^2`, hence locally path-connected (F4), so its components are
its path-components; by Lemma H, `H~_0 = Z^{c-1}` with `c` the number of components, and
`Z^{c-1} = Z` forces `c-1 = 1`, i.e. `c = 2`. So **an embedded circle in `S^2` separates it into
exactly two components.** (It is nonempty: the compact curve `h(S^1) ≅ S^1` is not all of `S^2`.)
Each component has the reduced homology of a point, but no component is asserted to be a disc; that
is Schoenflies and is not used. This is precisely the single-curve separation `J1` that the sibling
[h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md)
and the r3 leaf used as a citation.

## Obstruction: the belt input is irreducible, and Hatcher leaves it unsaid

Lemma C computes `H~_*` only of star-shaped sets, and gives `0`; Mayer-Vietoris combines vanishing
pieces. **Claim (within the reduction `{Lemma C, Lemma Z, Lemma M}`, the belt is irreducible).** No
Mayer-Vietoris cover of `S^m` (`m ≥ 1`) by two open sets `U, V` with `H~_*(U) = H~_*(V) = 0` has
`H~_*(U ∩ V) = 0`. Its exact segment reads `0 -> H~_i(S^m) -> H~_{i-1}(U ∩ V) -> 0`, so
`H~_{i-1}(U ∩ V) ≅ H~_i(S^m)`, which is `Z` at `i = m`. So `U ∩ V` is not acyclic, hence not
star-shaped, and Lemma C — which returns `0` for every star-shaped set — cannot produce the needed
`Z`. The intersection is a neighbourhood of an equator, and `S^{m-1}` is closed in `S^m` and not
open, so it is never itself the intersection of two open sets whose union is `S^m`; for the standard
cover `{S^m - {N}, S^m - {P}}` the intersection is exactly the collar `S^{m-1} x R` (F3). The belt
contraction (Lemma Belt) is therefore not a convenience but a necessary input in this reduction, and
it is the only place a genuine homotopy — a contraction — is used. This is exactly the step
Hatcher's proof of 2B.1(b) does not spell out: its base case `S^n - h(S^0) ≅ S^{n-1} x R` is called
trivial, and the identification of its reduced homology with that of `S^{n-1}` is Theorem 2.10
applied silently.

**The consumer's case is cheaper.** For `n = 2, k = 1`, the facts consumed by `h42`, G4 and the
`SEP` row are `H~_1(S^2) = 0`, `H~_0(S^2) = 0`, and `H~_1(S^2 - {two points}) = Z`. All three lie in
degree `≤ 1` and follow from Lemma C and Mayer-Vietoris using only `H~_0 = (path components) - 1`
(Lemma H) as input — provably no belt, no homotopy. That is the sibling
[h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md), whose Proposition J is
the single-curve separation on `S^2` (the "two-arc" route). The present leaf proves the *general*
2B.1(b), which is what costs the one belt input; a reader who needs only `J1` may take the sibling.
Neither the disc, the area, a collar for a component, nor a Schoenflies homeomorphism is claimed
here.

## Sorries, joins and checks

- **No `sorry`** in the program and none in the proof. chemlean cannot state a group, a component, a
  functor, compactness or continuity, so the topology is in the words above and not in the program;
  the program checks only the scalar and real arithmetic the proof uses — the index `n-k-1`, the
  induction shift `n-(k-1)-1 = n-k`, the base cases `n-0-1 = n-1` and `i = m`, the specialization
  `n = 2, k = 1 ⇒ i = 0`, the counts `c-1 = 1 ⇒ c = 2` and `c = 2 ⇒ c-1 = 1`, the alternating
  boundary sum of a constant simplex, the subdivision ratio `d/(d+1) < 1` (and its square), the
  cone-formula cancellation, the prism-face sign pattern, and the halving lengths.
- **Joins by reading: none.** Lemma S and Lemma Belt are reproduced in full; their sources (Hatcher
  Proposition 2.21 and Theorem 2.10) are credited, but no step rests on them.
- **Strict closure: not claimed.** Every step is shown, with no read-only join, no `sorry`, no open
  reduction and no missing case; but (i) the standard singular-homology construction is the
  definitional foundation F2 (a modelling choice, not a citation), and (ii) this pass's re-check is
  the workflow's own, not a verifier outside it. Offered as **proved**, pending an outside check.
- **Checks (exact output).** `uv run chemlean
  three_bodies/leaves/h4-k8-topology-sphere-jordan-read.chem.py` prints exactly
  `three_bodies/leaves/h4-k8-topology-sphere-jordan-read.chem.py: ok (12 theorems; resting 6 on
  assumptions)`; `uv run chemlean --sorries` on the same file prints the same line and lists no
  `sorry` (0 sorries); `uv run ruff check` prints `All checks passed!` and `uv run ruff format
  --check` prints `1 file already formatted`. `general_theorem.chem.py` was not run: this leaf
  touches no file it uses (full-repo checks belong to the final judge).
