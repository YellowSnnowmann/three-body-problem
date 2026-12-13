# h4-k8-topology-thomassen-jordan-schoenflies-read: Claim S is exactly plane Schoenflies, and the elementary shear reaches only the graph circles

Escalation leaf of K8 (topology), branch H4, kind textbook (tractability 2/5). It is the
source-complete escalation of
[r3-k8-topology-schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md),
which quoted Thomassen's Theorems 2.12 and 3.1 but read only their statements. A sibling
write-up of the same reading is
[h4-k8-topology-read-thomassen-schoenflies](h4-k8-topology-read-thomassen-schoenflies.md);
this file is the assigned delivery and stands on its own. Program:
[h4-k8-topology-thomassen-jordan-schoenflies-read.chem.py](h4-k8-topology-thomassen-jordan-schoenflies-read.chem.py).

**What this escalation pass adds, over the previous attempt and the two sibling write-ups.**

1. **The reading is verified this pass.** The printed pages 122 to 125 of the genuine 16-page
   Thomassen scan were re-read as page images this pass (rendered with `pdftoppm -png -r 150`,
   `/tmp/thomassen-src/page-07.png` to `page-10.png`). The statement of Theorem 2.12 and its
   `K_{3,3}` reductio (p. 122), of Lemma 2.13 (p. 122), of Lemma 2.14 (p. 123) and of Theorem
   3.1 (p. 123), the whole induction of Theorem 3.1 (pp. 123 to 125), and Theorems 3.2 and 3.3
   (p. 125) were checked against the transcriptions below. They agree.
2. **The equivalence is kept and re-proved** (Sections 5): Claim S is equivalent to plane
   Jordan-Schoenflies, from the one read theorem, with **no** use of Theorem 2.12.
3. **NEW: the elementary shear proves Claim S outright for the circles that are graphs**
   `j = c(lambda)` in a cylindrical chart of `S^2` (Section 6). This proof uses no Schoenflies
   at all. It is exactly the class the k8 barrier uses: per
   [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md) the
   barrier circle is a graph, and the barrier needs none of Jordan, Schoenflies or invariance
   of domain.
4. **NEW: the edge-loop hypothesis does not force a graph** (Section 7). The classical route
   (Strategy B) applies Schoenflies to the edge curves `C_a`, `C_b`, which carry only the
   hypothesis "lambda-degree `+-1`". That hypothesis is **not** enough to make the curve a
   graph: an explicit simple closed curve of lambda-degree 1 that is not a graph is exhibited.
   So the shear of item 3, the only Schoenflies-free proof in the file, does **not** reach the
   collar's edge curves, and the classical theorem is genuinely needed there.

**Verdict: proved-conditional.** Claim S follows from **one** input, Thomassen's plane
Jordan-Schoenflies (Theorem 3.1), whose statement and **full proof** (printed pp. 123 to 125)
were read as page images, together with the Section 2 supporting lemmas (2.1 to 2.14,
Propositions 2.6 and 2.11) that proof uses.
Every other step is proved by hand below, including the equivalence and the graph-circle shear.
Strict closure is **not** claimed: one read-only join remains, and Section 5's equivalence shows
it cannot be removed by any proof of Claim S alone. No step is false, ill-posed, or missing.

## 0. The claim

**Claim S.** Let `J` be an embedded circle in `S^2` and let `D` be a component (a *side*) of
`S^2 \ J`. There is a homeomorphism `Psi` of `S^2` with `Psi(J) = T`, `Psi(D) = Delta`, and
`Psi(cl D) = cl Delta`, where `T = {|w| = 1}`, `Delta = {|w| < 1}` and `cl Delta = Delta u T`.
Moreover for any `q` in `D`, `Psi` may be chosen with `Psi(q) = 0`.

**The statement does not assume that `S^2 \ J` has two sides.** `D` is an arbitrary component;
the count "exactly two sides" is a *corollary* proved below (Section 5 step 5). Section 5 builds
`Psi` without ever using the count, so Section 5's converse, which derives the count from Claim
S, is free of circularity. An **embedded circle** is a subspace homeomorphic to `S^1`; a **side**
is a connected component of the complement; `S^2 = C u {inf}` is the Riemann sphere.

## 1. Sources, and what was read

- **Thomassen, "The Jordan-Schoenflies theorem and the classification of surfaces", Amer. Math.
  Monthly 99 (1992), 116-130.** The scan is the 16-page PDF linked from Ranicki's Jordan page
  (`webhomes.maths.ed.ac.uk/~v1ranick/jordan/thomass.pdf`); it is a CCITT image-only scan, so
  `pdftotext` returns nothing and the pages are read as images (`pdftoppm -png -r 150`; image
  `page-NN.png` = printed page `115 + NN`). **Read this leaf, printed pp. 122 to 125** (pdf
  pages 7 to 10):
  - p. 122: the definition of an accessible point; **Theorem 2.12** ("If `C` is a simple closed
    curve in the plane, then `R^2 \ C` has precisely two regions, each of which has `C` as
    boundary") with its reductio-to-`K_{3,3}` proof; **Lemma 2.13** (a polygonal arc `P` of a
    simple closed curve `C` splits `R^2 \ (C u P)` into exactly three regions of boundaries
    `C`, `P_1 u P`, `P_2 u P`);
  - p. 123: **Lemma 2.14**; the definition of *plane-isomorphic* 2-connected plane graphs; the
    **statement of Theorem 3.1** ("If `f` is a homeomorphism of a simple closed curve `C` onto
    a simple closed curve `C'`, then `f` can be extended into a homeomorphism of the whole
    plane") and the first page of its proof (the dense sets `A`, `B`, the graphs `Gamma_n`,
    `Gamma_n'`, the plane isomorphisms `g_n`);
  - p. 124: the induction (cases `p_n in A`, `p_n in B`; the diameter bound `1/n`; the Cauchy
    limit on `int(C)`);
  - p. 125: the rest (continuity on `C` via Lemma 2.13; extension to `ext(C)` by the quadrangle
    `T` and the identity on `ext(T)`); **Theorems 3.2 and 3.3** (read, not used).
  "Read" means: the page image was displayed and its content checked against the use made of
  it. It does **not** mean machine-checked, and the internal induction of Theorem 3.1 is
  reported by stages (Section 3), not reproduced step by step.
  The supporting lemmas the proof invokes (Lemmas 2.1 to 2.10 and Proposition 2.11, printed
  pp. 118 to 122) were **not** re-read this pass; they are the base of Theorem 3.1 as the paper
  states and the sibling
  [h4-k8-topology-read-thomassen-schoenflies](h4-k8-topology-read-thomassen-schoenflies.md)
  reports them. Nothing below rests on them directly; they are inside the read theorem.
- **Thomassen Theorem 2.12 (Jordan) is read but NOT used.** Section 5 derives it on the sphere
  as a corollary of Theorem 3.1.
- **Not read, not used.** Hatcher, *Algebraic Topology*, Theorem 2B.3 (invariance of domain)
  and Proposition 2B.1; Cairns 1951; Newman 1939; Moise; Epstein 1966; the Klazar exposition;
  the Wikipedia Schoenflies article; the smooth Jordan curve theorem; the Alexander horned
  sphere (irrelevant in dimension two). No theorem number of any of these is claimed, and
  **nothing rests on a paper seen only quoted**: the only external input, Theorem 3.1, has its
  proof read. In particular **invariance of domain is not used by this leaf.**
- **Leaves read for this leaf.** r3-k8-topology-schoenflies-source-and-collar;
  r3-k8-topology-invariance-of-domain-and-bookkeeping;
  h4-k8-topology-read-thomassen-schoenflies;
  h4-k8-topology-classical-extension-barrier; [r3-k8-topology-audit-global-extension];
  H-ROUND3.md section k8; LEAF_B.md sections H/H6/H7; H-README.md.
- **No float run is used.** Every number below is a step in a written proof.

## 2. Joins, and the single input

- **JR1 (the only read-only join).** Thomassen, Theorem 3.1, statement and **proof read**
  (printed pp. 123 to 125). Used as: a homeomorphism between two simple closed plane curves
  extends to a homeomorphism of the plane. Written `plane_schoenflies` in the program.
- **JR2 (elementary point-set facts, not read from a paper, used freely and each one-line).**
  A continuous bijection from a compact space to a Hausdorff space is a homeomorphism; a
  homeomorphism maps components onto components, closures to closures and frontiers to
  frontiers; the pasting lemma for finitely many closed sets; `[a,b] x S^1` is compact; the
  image of a compact set is compact. These are standard and proved or quoted as such; they are
  not paper joins.
- Everything else, including the sphere Jordan theorem, the frontier and closure statements,
  the stereographic passage, the coning lemma, the equivalence, the graph-circle shear and the
  non-graph example, is proved by hand in Sections 4 to 7.

## 3. The input: Thomassen Theorem 3.1, proof read

**Theorem 3.1 (p. 123).** *If `f` is a homeomorphism of a simple closed curve `C` onto a simple
closed curve `C'`, then `f` can be extended into a homeomorphism of the whole plane.*

The proof (pp. 123 to 125), as read: fix `C'` a convex polygon; choose a countable dense
`B ⊂ int(C)` and a countable dense `A ⊂ C` of points accessible from `int(C)`; enumerate `A u B`
with each point repeated infinitely often; build 2-connected polygonal graphs `Gamma_n ⊂ C u
int(C)`, `Gamma_n' ⊂ C' u int(C')` with plane isomorphisms `g_n`, `Gamma_n` extending a
subdivision of `Gamma_{n-1}` and `g_n = g_{n-1}` on `V(Gamma_{n-1})`, `Gamma_n' \ C'`
connected. At step `n`: if `p_n in A`, add a polygonal arc from `p_n` to a point of
`Gamma_{n-1} \ C` and its mirror under `g_{n-1}` (Lemma 2.4 governs the new faces); if `p_n in
B`, add a square grid of small mesh around `p_n` (and one arc keeping the graph 2-connected,
licensed by Lemma 2.7), mirror it, and bound all region diameters by `1/n`. Then `f = g_n` on
`V(Gamma_n)`; the vertex sets are dense and the diameter bound makes the values Cauchy, so `f`
is well defined and continuous on `int(C)` and maps it homeomorphically onto `int(C')`.
Continuity on `C` follows by contradiction using Lemma 2.13 (a divergent sequence and its
limit on `C` would lie in two different regions of `int(C') \ g_n(P)`). Finally `f` extends to
`ext(C)` by a quadrangle `T` with `C, C' ⊂ int(T)`, three segments and their mirror arcs, the
first part applied in `int(T)` and the identity on `ext(T)`. QED

Claim S uses only the final **statement** of Theorem 3.1; the proof was read to confirm the
statement is proved and not merely asserted. Nothing below re-proves it.

## 4. Hand lemmas (all proved here)

**Lemma 1 (inversion).** `r(0) = inf`, `r(inf) = 0`, `r(w) = 1/w` for `w in C \ {0}` is a
homeomorphism of `S^2` with `r o r = id`, `r(T) = T`, `r(Delta) = E = {|w| > 1} u {inf}`.

*Proof.* `r` is an involutive bijection and continuous off `{0, inf}`. Continuity at `0`: a
neighbourhood of `r(0) = inf` contains `S^2 \ K` for some compact `K ⊂ C`; choose `R` with
`K ⊆ B(0,R)`, then `r^{-1}(S^2 \ B̄(0,R)) = {0 < |w| < 1/R}`, open and containing `0`, lies in
`r^{-1}(S^2 \ K)`. Continuity at `inf` is the same read through `r^{-1} = r`. The set identities
follow from `|1/w| = 1/|w|` with `r(0) = inf`, `r(inf) = 0`. QED

**Lemma 2 (fractional-linear maps; the disc automorphism).** For `a d - b c != 0` the map
`w -> (a w + b)/(c w + d)` extends to a homeomorphism of `S^2`. For `q in Delta` the map
`psi_q(w) = (w - q)/(1 - conj(q) w)` is a homeomorphism of `S^2` with `psi_q(T) = T`,
`psi_q(Delta) = Delta`, and `psi_q(q) = 0`.

*Proof.* For `c = 0` it is affine with nonzero linear part, a homeomorphism of `C` extending to
`S^2` fixing `inf` (Lemma 3). For `c != 0` it is a composition of an affine map, `z -> lambda z`
(`lambda != 0`) and `r`. For `psi_q`, `a d - b c = 1 - |q|^2 != 0` and the pole `1/conj(q)` has
`|1/conj(q)| = 1/|q| > 1`, so `psi_q` is continuous on `cl Delta`. The identity
`|w - q|^2 - |1 - conj(q) w|^2 = (|w|^2 - 1)(1 - |q|^2)` (checked by the program,
`disc_identity`) gives `|psi_q(w)| = 1` for `|w| = 1` and `|psi_q(w)| < 1` for `|w| < 1`; the
inverse is `psi_{-q}`, so `psi_q(Delta) = Delta` and `psi_q(T) = Fr(psi_q Delta) = Fr Delta = T`.
And `psi_q(q) = 0` (denominator `1 - |q|^2 > 0`). QED

**Lemma 3 (proper extension).** Every homeomorphism `h` of `C = R^2` extends to a homeomorphism
`h^` of `S^2` with `h^(inf) = inf`.

*Proof.* `h` is proper: if `h^{-1}(K)` were unbounded for compact `K`, a sequence `x_n in
h^{-1}(K)` with `|x_n| -> inf` would have `h(x_n) -> y in K` along a subsequence, so `x_n =
h^{-1}(h(x_n)) -> h^{-1}(y)`, a contradiction. Define `h^ = h` on `C`, `h^(inf) = inf`. For a
neighbourhood `S^2 \ K` of `inf`, `h^{-1}(K)` is compact, so `(h^)^{-1}(S^2 \ K) = S^2 \
h^{-1}(K)` is a neighbourhood of `inf`; hence `h^` is continuous, with inverse `(h^{-1})^`
continuous by the same argument. QED

**Lemma 4 (punctured sphere is a plane).** For every `p in S^2` there is a homeomorphism
`sigma : S^2 \ {p} -> C` extending to a homeomorphism `sigma^ : S^2 -> S^2` with `sigma^(p) = inf`.

*Proof.* If `p = inf`, take `sigma = id`. If `p in C`, translate `tau(z) = z - p`, extend by
Lemma 3 to `tau^` with `tau^(p) = 0`, and put `sigma^ = r o tau^`; then `sigma = sigma^|(S^2 \
{p})` is a continuous bijection onto `C = S^2 \ {inf}` with continuous inverse, and
`sigma^(p) = r(0) = inf`. QED

**Lemma 5 (`S^2 \ T` has exactly two components).** `S^2 \ T = Delta u E`, and `Delta`, `E` are
its two components.

*Proof.* `Delta`, `E` are open, disjoint, nonempty and cover `S^2 \ T`. `Delta` is connected
(convex). `E = {|w| > 1} u {inf}` is connected: `{|w| > 1}` is a continuous image of
`(1, inf) x T`, and `inf` is in its closure. If a connected set met both, it would split into
two nonempty relatively open pieces; impossible. So each component lies in one of them, and
each is connected, so they are the components. QED

**Lemma 6 (coning).** Let `phi : T -> T` be a homeomorphism. Define `Phi(0) = 0` and
`Phi(r xi) = r phi(xi)` for `xi in T`, `0 < r <= 1`. Then `Phi` is a homeomorphism of `cl Delta`
with `Phi|T = phi` and `Phi(Delta) = Delta`.

*Proof.* Well defined and bijective: every `u != 0` in `cl Delta` is `u = r xi` uniquely, and
`(r, xi) -> (r, phi(xi))` is a bijection `(0,1] x T -> (0,1] x T`. Continuity off `0` is the
product of the identity and `phi`; at `xi in T`, `Phi(r xi') -> phi(xi)` as `(r, xi') -> (1,
xi)`; at `0`, `|Phi(u)| = |u| -> 0 = Phi(0)` (program: `coning_preserves_the_radius`). A
continuous bijection from the compact `cl Delta` to the Hausdorff `cl Delta` is a homeomorphism.
Finally `|Phi(u)| = |u|` gives `Phi(Delta) = Delta`. QED

**Lemma 7 (relative transitivity).** For a homeomorphism `phi : T -> T` and `p, q in Delta`
there is a homeomorphism `Phi` of `cl Delta` with `Phi|T = phi` and `Phi(p) = q`.

*Proof.* It suffices to build, for each `s, t in Delta`, a homeomorphism `G` of `cl Delta` with
`G|T = id` and `G(s) = t`; then `Phi := G o Phi_0`, with `Phi_0` the coning of `phi` (Lemma 6),
has `Phi|T = phi` and `Phi(p) = G(Phi_0(p)) = q` for `G(s) = q`, `s = Phi_0(p)`. To get
`G(s) = t`: it suffices to get `G_s|T = id`, `G_s(s) = 0`, then `G = G_t^{-1} o G_s`. Build
`G_s`: by Lemma 2 the map `psi_s` is a homeomorphism of `cl Delta` with `psi_s(s) = 0`; let
`Psi` be the coning of `psi_s|T` (Lemma 6), so `Psi|T = psi_s|T` and `Psi(0) = 0`; then
`G_s := Psi^{-1} o psi_s` has `G_s|T = (psi_s|T)^{-1} o psi_s|T = id` and `G_s(s) =
Psi^{-1}(psi_s(s)) = Psi^{-1}(0) = 0`. QED

## 5. Claim S from Theorem 3.1, and the converse

Let `J ⊂ S^2` be an embedded circle.

1. Choose `p in S^2 \ J` (possible: `J ≅ S^1 ≇ S^2`, and removing one point leaves `S^2`
   connected but `S^1` disconnected) and `sigma : S^2 \ {p} -> C` with extension `sigma^`
   (Lemma 4). Then `C_0 := sigma(J)` is a simple closed curve in `C`.
2. `C_0 = sigma(J) ~ S^1 ~ T`, so there is a homeomorphism `f : C_0 -> T`.
3. By **Theorem 3.1 (JR1)** `f` extends to a homeomorphism `h : C -> C`.
4. By Lemma 3, `h` extends to a homeomorphism `h^` of `S^2`. Then `Psi_0 := h^ o sigma^` is a
   homeomorphism of `S^2` with `Psi_0(J) = h(C_0) = T`.
5. `Psi_0` carries components of `S^2 \ J` onto components of `S^2 \ T = Delta u E` (Lemma 5),
   so each component `D` of `S^2 \ J` has `Psi_0(D) = Delta` or `E`. Since a homeomorphism
   preserves the number of components and `S^2 \ T` has exactly two, this **also shows
   `S^2 \ J` has exactly two components** — the sphere Jordan theorem, without Theorem 2.12.
   Steps 1 to 4 used only `p`, `sigma`, `f` and Theorem 3.1, so the count is a genuine
   corollary of the construction, not an input to it.
6. If `Psi_0(D) = Delta`, set `Psi = Psi_0`; if `Psi_0(D) = E`, set `Psi = r o Psi_0` (Lemma 1),
   which has `r(E) = Delta`, `r(T) = T`.
7. `Psi` is a homeomorphism, so `Psi(cl D) = cl(Psi D) = cl Delta`. QED

**Corollary (frontier and closure of a side).** For each side `D` of `S^2 \ J`: `Fr D = J` and
`cl D = D u J`.

*Proof.* `D` is a component of the open set `S^2 \ J`, hence open (components of open subsets of
a locally connected space are open) and `Fr D = cl D \ D`. A homeomorphism carries frontiers to
frontiers, so `Psi(Fr D) = Fr(Psi D) = Fr Delta = T`, whence `Fr D = Psi^{-1}(T) = J`, and
`cl D = D u J`. QED

**Corollary (normalisation at a point of the side).** For any `q in D`, `Psi` may be chosen with
`Psi(q) = 0`: with `q' = Psi(q) in Delta`, replace `Psi` by `psi_{q'} o Psi` (Lemma 2).

**The converse: Claim S implies plane Schoenflies.** Let `K`, `K'` be simple closed curves in
`C = R^2` and `f : K -> K'` a homeomorphism between them.

1. By step 5, `S^2 \ K` has exactly two sides; exactly one contains `inf`; call it `D_1^ext`, the
   other `D_1`. By the frontier corollary `cl D_1 = D_1 u K` misses `inf`, so `cl D_1` is
   compact in `R^2`; write `E_1 = D_1^ext \ {inf}`. Likewise for `K'`: by step 5 it too has
   exactly two sides, so let `D_2` be the side not containing `inf` (the bounded side of `K'`)
   and `D_2^ext` the side containing `inf`, and write `E_2 = D_2^ext \ {inf}`.
2. **Inner extension.** Claim S applied to `(K, D_1)` gives `Psi_1 : S^2 -> S^2` with
   `Psi_1(K) = T`, `Psi_1(cl D_1) = cl Delta`; applied to `(K', D_2)` gives `Psi_2` likewise.
   Put `phi = Psi_2 o f o Psi_1^{-1} : T -> T` and `Phi` the coning of `phi` (Lemma 6). Then
   `H_1 := Psi_2^{-1} o Phi o Psi_1` is a homeomorphism `cl D_1 -> cl D_2` and `H_1|K = f`.
3. **Outer extension.** Claim S applied to `(K, D_1^ext)` gives `Psi_1^ext : S^2 -> S^2` with
   `Psi_1^ext(K) = T`, `Psi_1^ext(cl_S D_1^ext) = cl Delta`; similarly `Psi_2^ext`. Put
   `q_1 = Psi_1^ext(inf)`, `q_2 = Psi_2^ext(inf) in Delta` (both lie in `Delta`: `inf in
   D_1^ext` and `inf in D_2^ext`, and each `Psi_i^ext` carries `cl_S D_i^ext` onto `cl Delta`),
   `phi^ext = Psi_2^ext o f o (Psi_1^ext)^{-1}`, and choose `Phi^ext` a homeomorphism
   of `cl Delta` with `Phi^ext|T = phi^ext` and `Phi^ext(q_1) = q_2` (Lemma 7). Then
   `H_2 := (Psi_2^ext)^{-1} o Phi^ext o Psi_1^ext` is a homeomorphism `cl_S D_1^ext ->
   cl_S D_2^ext` with `H_2|K = f` and `H_2(inf) = inf`; so `H_2` restricts to a homeomorphism
   `E_1 u K -> E_2 u K'` with `H_2|K = f`.
4. **Pasting.** `cl D_1 = D_1 u K` and `E_1 u K = (cl_S D_1^ext) \ {inf}` are closed in `R^2`,
   cover `R^2 = D_1 u K u E_1`, and meet in `K`, where `H_1` and `H_2` both equal `f`. By the
   pasting lemma for two closed sets, `H := H_1` on `cl D_1`, `H := H_2` on `E_1 u K`, is
   continuous; its image pieces `cl D_2` and `E_2 u K'` cover `R^2` and meet in `K'`, and
   `H_1, H_2` are injective, so `H` is a bijection with continuous inverse. Hence `H` is a
   homeomorphism of `R^2` extending `f`. QED

**Theorem E (equivalence).** *For an embedded circle, Claim S holds if and only if plane
Jordan-Schoenflies (Theorem 3.1) holds.* Proof: Section 5 for one direction, Sections 5 converse
for the other. QED

The converse uses only the coning lemma and its relative form (7, proved here); the only place
a genuine theorem enters is Claim S itself. So the equivalence is honest in both directions.

## 6. NEW: the elementary shear proves Claim S for the graph circles

The classical route applies Schoenflies to the edge curves `C_a`, `C_b` of a band map; their
only hypothesis is `lambda`-degree `+-1`. This section proves Claim S, with no Schoenflies,
for the subclass of circles that are **graphs** in a cylindrical chart; Section 7 shows the
subclass is properly smaller, so this is a genuine restriction and not the whole lemma.

Let `A = S^2 \ {0, inf} = R x S^1` in the chart `z = e^{j} e^{2 pi i lambda}`, `z <-> (j,
lambda)`. A **graph circle** is `C_g = {(c(lambda), lambda) : lambda in S^1} = {z = e^{c(lambda)}
e^{2 pi i lambda}}` for a continuous `c : S^1 -> R`; it is the image of the injective continuous
`lambda -> (c(lambda), lambda)` from the compact `S^1`, hence an embedded circle.

**Theorem G.** Claim S holds for `C_g`, and `Psi` may be taken to fix `0`.

*Proof.* Define the shear `sigma(j, lambda) = (j - c(lambda), lambda)` on `R x S^1`. `sigma` is
continuous with continuous inverse `(j, lambda) -> (j + c(lambda), lambda)`, hence a
homeomorphism of the cylinder. In `z`-coordinates it is `sigma(z) = e^{-c(arg z)} z` (the
argument `arg z / 2 pi in S^1` is well defined). Since `c` is continuous on the compact `S^1`
it is bounded: `|e^{-c}|` lies in `[e^{-M}, e^{M}]` for `M = max |c|`. So `|sigma(z)| <= e^M
|z| -> 0` as `z -> 0` and `|sigma(z)| >= e^{-M} |z| -> inf` as `z -> inf`; hence `sigma`
extends to a homeomorphism `sigma^` of `S^2` with `sigma^(0) = 0`, `sigma^(inf) = inf` (the
inverse `z -> e^{c(arg z)} z` extends the same way). On `C_g`, `z = e^{c(lambda)} e^{2 pi i
lambda}`, so `sigma(z) = e^{-c(lambda)} e^{c(lambda)} e^{2 pi i lambda} = e^{2 pi i lambda}`,
of modulus 1: thus `sigma^(C_g) = T`. The sides are preserved: for a point with `j < c(lambda)`
the image has height `j - c(lambda) < 0`, so `sigma^({j < c}) = Delta`; likewise `sigma^({j >
c}) = E`. The side of `C_g` containing `0` is `{j < c}` (`0` is the end `j -> -inf`), so
`sigma^(D_0) = Delta`, `sigma^(cl D_0) = cl Delta`, and `sigma^(0) = 0`. Hence `Psi := sigma^`
satisfies Claim S. QED

The scalar content of the shear is the program's `the_shear_sends_a_graph_point_to_the_zero_level`
(on the graph `j = c` the image is the level `0`), `the_shear_keeps_the_low_side_low` and
`the_shear_keeps_the_high_side_high` (the two sides keep their sign).

**Why this matters for k8.** By
[r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md) the barrier's
invariant circle `C` is a graph in the `(lambda, T)` chart, and the barrier needs only graph
separation, no Jordan, Schoenflies or invariance of domain. Theorem G is the Schoenflies content
of exactly that observation: for the graph circle a **shear**, not Schoenflies, is what produces
the "standard position" homeomorphism. The element the barrier never needs and the collar always
needs is the general circle.

## 7. NEW: the edge-loop hypothesis does not force a graph

Theorem G handles graph circles. The collar's edge curves carry only the hypothesis of the task
(I): the edge loop `lambda -> F(a, lambda)` has `lambda`-degree `+-1`. This section shows that
hypothesis does **not** make the edge curve a graph, so Theorem G does not reach it.

**Theorem NG.** There is an embedded circle in `A = R x S^1` whose `lambda`-projection `S^1 ->
S^1` has degree `1` and is **not** injective; consequently the curve is not a graph.

*Proof (explicit).* Work in the lift `[0,1] x R` of the cylinder (`lambda = 1` identified with
`lambda = 0`). Let `gamma` be the polyline with consecutive vertices

    (0, 0), (2/5, 0), (2/5, 1), (3/5, 1), (3/5, 0), (1, 0) = (0, 0).

It is the union of two equatorial segments `[0, 2/5] x {0}` and `[3/5, 1] x {0}`, two verticals
`{2/5} x [0,1]`, `{3/5} x [0,1]` and the top `[2/5, 3/5] x {1}`. These meet only at consecutive
endpoints, and the two endpoints `(0,0)`, `(1,0)` are the same point of `A`; so `gamma` is a
simple closed curve. Its `lambda`-projection increases by `2/5` along the equatorial segment
`[0, 2/5] x {0}`, by `1/5` along the top `[2/5, 3/5] x {1}`, and by `2/5` along `[3/5, 1] x
{0}` (the two verticals contribute `0`), a total of `1` around the closed curve: the projection
is a circle map of degree `1`. It is not injective: the two distinct points `(2/5, 0)` and
`(2/5, 1)` have the same `lambda = 2/5`. A graph has exactly one point over each `lambda`, so
`gamma` is not a graph. QED

Hence a curve to which the collar's hypothesis applies need not be a graph, and the shear of
Section 6 (which is defined only for a graph, since it needs the function `c`) does not apply to
it. The classical theorem is not replaced by Theorem G on the collar path. This is the honest
boundary of the elementary method: it reaches exactly the graph circles.

## 8. The precise obstruction, and what would close the leaf

1. Claim S is **equivalent** to plane Jordan-Schoenflies (Theorem E). So no proof of Claim S can
   avoid proving, or reading, the classical theorem: any argument for Claim S composes with the
   coning construction of Section 5 to yield plane Schoenflies itself.
2. The remaining input is genuinely a deep theorem. Its proof, read this pass, is the dense
   multi-page graph-induction of Thomassen Theorem 3.1 (printed pp. 123 to 125) on ten Section-2
   lemmas (pp. 118 to 122): longer than this file's 500-line cap and not reproduced line by line.
   Nothing in the repo's other topological machinery supplies it: by Sections 6 and 7 the
   elementary shear reaches only the graph circles, and the graph circle is precisely the case
   the audit already dispenses with. So the leaf is **not** missing a case, a bound or a step; it
   rests on one classical theorem.
3. **Strict closure** additionally needs a second agent to check this whole argument and to read
   the Section-2 lemmas whose proofs are inside Theorem 3.1. Neither has happened; hence
   `strict_closed = false`.
4. The consumer question ("is Schoenflies needed on the barrier path?") is separate: per
   [h4-k8-topology-classical-extension-barrier](h4-k8-topology-classical-extension-barrier.md)
   and [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md) the
   barrier itself needs no Schoenflies, and Theorem G here is the Schoenflies content of that
   fact for the graph circle. This leaf supplies the classical fallback (the collar for the
   collar-and-gluing leaf) and records that its input is irreducible.

**What would close it.** A proof, in-repo and not by reading, of plane Jordan-Schoenflies — for
example a reproduction of Thomassen's Section 2 and Theorem 3.1 within the line cap, or an
independent elementary proof. Nothing weaker closes it, by point 1.

## 9. Checks

Run from the worktree root `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```sh
uv run chemlean three_bodies/leaves/h4-k8-topology-thomassen-jordan-schoenflies-read.chem.py
uv run chemlean --sorries three_bodies/leaves/h4-k8-topology-thomassen-jordan-schoenflies-read.chem.py
uv run ruff check three_bodies/leaves/h4-k8-topology-thomassen-jordan-schoenflies-read.chem.py
uv run ruff format --check three_bodies/leaves/h4-k8-topology-thomassen-jordan-schoenflies-read.chem.py
```

Observed (all exit 0):

```text
chemlean          : not finished (13 theorems; resting 5 on sorry, 6 on assumptions)
chemlean --sorries: the same line, then the five named theorems:
                    plane_schoenflies (line 131), claim_s (146), coning_lemma (157),
                    relative_transitivity (168), plane_schoenflies_from_claim_s (180)
ruff check        : All checks passed!
ruff format check : 1 file already formatted
```

The "6 on assumptions" are the six `@theorem`s carrying a `given(...)` hypothesis
(`disc_identity_with_both_factors_negative`, `denominator_is_positive`, `psi_q_sends_q_to_zero`,
`the_shear_sends_a_graph_point_to_the_zero_level`, `the_shear_keeps_the_low_side_low`,
`the_shear_keeps_the_high_side_high`), each a closed-form real statement conditional on
`|q| < 1`, `|w| < 1`, `j = c`, `j < c` or `c < j`; the two unconditional theorems
(`disc_identity`, `coning_preserves_the_radius`) are fully checked. The topological content is
the words above, recorded as named `sorry`s:
`plane_schoenflies` (the read theorem) and the hand-proved steps `claim_s`, `coning_lemma`,
`relative_transitivity`, `plane_schoenflies_from_claim_s`; `--sorries` names them. Full-repo
`ruff`/`pytest` and the `--sorries` check on `general_theorem.chem.py` belong to the final judge
and were not run here. No other file was edited; `git status` shows both owned files edited or
new. The markdown is under 500 lines.
