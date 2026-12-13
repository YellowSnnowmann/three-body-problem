# h4-k8-topology-read-thomassen-schoenflies: Thomassen's Schoenflies proof, read

Escalation leaf of K8 (topology), branch H4, kind textbook (tractability 2/5). It is the
source-complete escalation of
[r3-k8-topology-schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md).
That r3 leaf quoted Thomassen's Theorem 3.1 and Theorem 2.12 but read only their
**statements** — its own text says the proof of Theorem 3.1 "was **not checked**". This
leaf does the reading the r3 leaf skipped: the complete proofs of Theorem 3.1
(Jordan–Schoenflies, pp. 123–125) and Theorem 2.12 (the Jordan curve theorem, pp. 122–123)
were **read as page images**, together with the whole of Section 2 the proofs use
(Lemmas 2.1–2.14, Propositions 2.6 and 2.11). Program:
[h4-k8-topology-read-thomassen-schoenflies.chem.py](h4-k8-topology-read-thomassen-schoenflies.chem.py).

It serves the same consumers as the r3 leaf: `r2-g3-annulus-embedding-extends` steps 5–7
(the collar and its gluing), the eventual global extension `F~`, and — if Schoenflies is
ever wanted on the barrier path — `h43` (i) (end preservation).

**Verdict: proved-conditional.** The needed plane specialization is Thomassen's Theorem 3.1
itself, and its proof is now read and reported here in enough detail to check that it proves
what it claims. The passage to `S^2` (Claim S), the choice of side, and the Möbius
normalisation `phi_q` are shown in full below, resting only on the read theorem and standard
point-set topology. What keeps this leaf open is exactly the repo rule: the topology is
carried by a **quoted theorem whose proof was read but not machine-checked and not
reproduced line by line**, and no independent second agent has re-checked this file.
Nothing here is false or ill-posed, and nothing rests on a paper seen only quoted. Strict
closure is **not** claimed.

## Sources, and what was read

- **Thomassen, *The Jordan–Schoenflies theorem and the classification of surfaces*,
  Amer. Math. Monthly 99 (1992), 116–130.** The scan is the 16-page PDF linked from
  Ranicki's Jordan page (`webhomes.maths.ed.ac.uk/~v1ranick/jordan/thomass.pdf`). It is a
  CCITT image-only scan: `pdftotext` yields nothing, so an automated fetch returns binary
  or garbled OCR. **The reliable path, used here, is to render the pages to PNG
  (`pdftoppm -png -r 150`) and read the images.** Printed pages vs image index: image 01 =
  p. 116 (title/abstract), 02 = 117, 03 = 118, 04 = 119, 05 = 120, 06 = 121, 07 = 122,
  08 = 123, 09 = 124, 10 = 125. **Pages 116–125 were read this leaf**; pages 119–123 were
  re-read for the exact statements and proofs transcribed below.
- **Hatcher, *Algebraic Topology*, Thm 2B.3** (invariance of domain) and **Prop 2B.1**
  (Alexander duality, giving the Jordan curve theorem as a corollary): read by
  [r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md)
  and by
  [h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md)
  respectively. Not re-read here, and **not used** — this leaf uses Thomassen's elementary
  combinatorial route instead, which is the point of reading it.
- **Not read, not used.** Cairns 1951, Newman 1939, Moise (Geometric Topology in Dimensions
  2 and 3), Epstein 1966, the Klazar arXiv exposition (weak Jordan theorem only), Wikipedia's
  Schoenflies article. No theorem number of any of these is claimed. Nothing rests on them.
- **Leaves read for this leaf.** r3-k8-topology-schoenflies-source-and-collar (in full, the
  leaf being upgraded); r3-k8-topology-invariance-of-domain-and-bookkeeping (header and
  Thm 2B.3 mention); h4-k8-topology-read-jordan-winding-essential-separation (in full);
  H-ROUND3.md section k8; LEAF_B.md sections H/H6/H7; H-README.md.
- No float run is used. Every number below is a step in a written proof or a quoted
  statement, never a numeric experiment.

### Joins by reading

- **JR1.** Thomassen's Theorem 2.12 (statement read, **proof read** pp. 122–123) and Theorem
  3.1 (statement read, **proof read** pp. 123–125). Numbers are the printed Monthly pages,
  122 and 123. This is the join that the r3 leaf left open and this leaf closes by reading.
- **JR2.** Within those proofs, Lemmas 2.1–2.14, Propositions 2.6 and 2.11 (statements and
  proofs read, pp. 118–123). Only the fact that `K_{3,3}` is nonplanar (Lemma 2.5) is used
  by them.
- **JR3.** Point-set topology, standard, not read here: a continuous bijection from a compact
  space to a Hausdorff space is a homeomorphism; a homeomorphism of `R^2` is proper, so it
  extends to the one-point compactification `S^2`; Möbius maps are homeomorphisms of the
  Riemann sphere.

## 1. Setting, and what has to be shown

`S = C u {inf}` is the Riemann sphere, `T = {|w| = 1}` the unit circle, `Delta = {|w| < 1}`
the open unit disc, `cl Delta` its closure. An **embedded circle** `J ⊂ S` is the image of
the circle under a continuous injection; equivalently (since the domain is compact Hausdorff)
`J` is homeomorphic to `S^1`. Two facts are wanted:

- **Plane specialization.** If `f : C -> C'` is a homeomorphism of one simple closed curve in
  `R^2` onto another, then `f` extends to a homeomorphism of `R^2`. This is exactly
  Thomassen Theorem 3.1.
- **Sphere version (Claim S).** For an embedded circle `J ⊂ S` there is a homeomorphism
  `Psi` of `S` with `Psi(J) = T`, and for a chosen complementary component `D` one can take
  `Psi(D) = Delta`; then `cl D` is a closed disc.

Section 2 records the proof of the plane specialization (read); Section 3 the proof of
Jordan's theorem it uses; Section 4 derives Claim S; Section 5 normalises an interior point
by the Möbius map `phi_q`.

## 2. The plane specialization: Thomassen Theorem 3.1, proof read

**Theorem 3.1 (p. 123).** *If `f` is a homeomorphism of a simple closed curve `C` onto a
simple closed curve `C'`, then `f` can be extended into a homeomorphism of the whole plane.*

This is verbatim the statement; `f` is the needed plane specialization. The proof (pp.
123–125) is the part the r3 leaf did not check. It runs as follows.

**What it rests on (Section 2, all read).** Definitions (p. 117): a *simple arc* is the image
of a continuous 1–1 map of `[0,1]`; a *simple closed curve* is the same with `f(0) = f(1)`;
a *simple polygonal arc/curve* is a finite union of straight segments. Then:

- **Lemma 2.1** (p. 118): in an open connected planar set, any two points are joined by a
  simple polygonal arc. **Lemma 2.2**: every planar graph can be drawn with polygonal arcs.
- **Lemma 2.3** (p. 119): for a simple closed polygonal curve `C`, `R^2 \ C` has exactly two
  regions, each with boundary `C`. Proof: at most two (a `K_{3,3}`-style argument), then not
  one (crossing parity with a half-line).
- **Lemma 2.4** (p. 119): adding a polygonal arc `P` inside `cl int(C)` joining two points of
  `C` splits off the two arcs, giving exactly three regions
  `R^2 \ (C u P)` with boundaries `C`, `P_1 u P`, `P_2 u P`.
- **Lemma 2.5** (pp. 119–120): `K_{3,3}` is nonplanar. Proof: draw `K_{3,3}` as a 6-cycle with
  three chords; two chords fall in the same side, contradicting the remark after Lemma 2.4.
- **Proposition 2.6** (p. 120): for any simple closed curve `C`, `R^2 \ C` is disconnected
  (build a plane `K_{3,3}` from three vertical lines, a segment, and arcs of `C`, contra
  Lemma 2.5).
- **Lemma 2.7** (p. 120): a 2-connected graph is obtained from a 2-connected subgraph by
  successively adding paths meeting the current graph in exactly their two ends.
- **Lemma 2.8** (p. 120): a plane 2-connected graph `Gamma` with polygonal edges has
  `|E| - |V| + 2` regions, each bounded by a cycle (start from a cycle, add paths, apply
  Lemma 2.4 at each step).
- **Lemma 2.9** (p. 121): the union of two such plane graphs (polygonal edges) is a graph;
  if both are 2-connected and meet in at least two points, so is the union.
- **Lemma 2.10** (p. 121): for a chain `Gamma_1, ..., Gamma_k` of 2-connected polygonal plane
  graphs with consecutive intersections of at least two points and `Gamma_1 n Gamma_k = empty`,
  any point outer to every consecutive union is outer to the whole union.
- **Proposition 2.11** (pp. 121–122): `R^2 \ P` is connected for a simple arc `P` (partition
  `P` into short segments, build square graphs, apply Lemma 2.10).
- **Lemma 2.13** (pp. 122–123): the analogue of Lemma 2.4 for an arbitrary simple closed curve
  `C` (not polygonal): `R^2 \ (C u P)` has exactly three regions with boundaries `C`, `P_1 u P`,
  `P_2 u P`. Proof uses a polygonal arc `P_3` auxiliary and Lemma 2.3.
- **Lemma 2.14** (p. 123): the analogue of Lemma 2.8 when every edge outside a cycle `C` lies
  in `cl int(C)` (uses Lemma 2.13 instead of 2.4).

**The scheme.** Fix `C'` to be a convex polygon. Choose a countable dense set `B ⊂ int(C)`
and a countable dense set `A ⊂ C` of points accessible from `int(C)` (defined p. 122: `p in C`
is accessible from a region `Omega` if for some `q in Omega` there is a simple polygonal arc
from `q` to `p` meeting `C` only in `p`; the accessible points are dense — proved just before
Theorem 2.12). Enumerate `A u B` as `p_1, p_2, ...`, each point occurring infinitely often.

First extend `f` over a finite 2-connected polygonal `Gamma_0 ⊂ C u int(C)` with a
plane-isomorphic partner `Gamma_0' ⊂ C' u int(C')` (plane-isomorphism defined p. 123: an
isomorphism of graphs sending cycles to face boundaries and the outer cycle to the outer
cycle), matching `f` on `C n V(Gamma_0)` and agreeing on vertices. Then build `Gamma_n`,
`Gamma_n'` and plane isomorphisms `g_n` inductively, where `Gamma_n` extends a subdivision
of `Gamma_{n-1}`, `g_n` agrees with `g_{n-1}` on `V(Gamma_{n-1})`, and `Gamma_n' \ C'` stays
connected:

- **Case `p_n in A`.** Draw a polygonal arc `P` from `p_n` to a point `q_n in Gamma_{n-1} \ C`,
  meeting `Gamma_{n-1}` only in `{p_n, q_n}`, inside the face bounded by a cycle `S`; add the
  corresponding arc `P'` in the face bounded by `g_{n-1}(S)` joining `f(p_n)` to
  `g_{n-1}(q_n)`. Lemma 2.4 governs the new faces.
- **Case `p_n in B`.** Around `p_n` build nested squares with vertical/horizontal sides and an
  inner grid so that every region has diameter `< 1/n` and `p_n` lies on a vertical and a
  horizontal line; set `H_n = Gamma_{n-1}` plus these segments (plus one arc if needed to keep
  `H_n` 2-connected and `H_n \ C` connected). By Lemma 2.7, `H_n` is `Gamma_{n-1}` with paths
  added in faces; add the mirror paths to `Gamma_{n-1}'` to get `H_n'` plane-isomorphic to
  `H_n`; then add lines in `int(C')` and arcs in `int(C)` to bound region diameters and obtain
  `Gamma_n`, `Gamma_n'` still plane-isomorphic. (The paragraph on p. 124 stresses that all these
  additions are again successive path-additions, so Lemma 2.7 licenses each step.)

Extend `f` so that `f = g_n` on `V(Gamma_n)` for every `n`. The union of the vertex sets is
dense in `int(C)`, and `int(C')` respectively.

**The limit (p. 124).** For `p in int(C)` not yet defined, take vertices `q_1, q_2, ... -> p`.
To see `f(q_1), f(q_2), ...` is Cauchy: let `d = dist(p, C) > 0` and pick `p_n in B` with
`dist(p, p_n) < d/3`. For `n` large, `Gamma_n` has a cycle `S` with `p in int(S)` and both `S`
and `g_n(S)` inside discs of radius `< 1/n` (this is where the diameter bound in Case `B` is
used). Since `f` maps `F n int(S)` into `int(g_n(S))`, the tail `f(q_m), f(q_{m+1}), ...` lies
in `int(g_n(S))`, of radius `< 1/n`; as `n` is arbitrary this is Cauchy. So `f(p) := lim` is
well defined. The same inclusion shows `f` maps `int(S)` into `int(g_n(S))`, giving continuity
on `int(C)`; by density of `V(Gamma_n')` in `int(C')` and the symmetric argument, `f` maps
`int(C)` **onto** `int(C')`, is 1–1, and `f^{-1}` is continuous on `int(C')`.

**Continuity on `C` (pp. 124–125).** Let `q_1, q_2, ... in int(C)` converge to `q in C`; show
`f(q_n) -> f(q)`. Suppose not. The plane is locally compact and `int(C')` is bounded, so some
subsequence has `f(q_n) -> q' != f(q)`; since `f^{-1}` is continuous on `int(C')`, `q' in C'`.
`A` dense in `C` makes `f(A)` dense in `C'`, so each of the two arcs of `C'` from `q'` to
`f(q)` contains a point `f(q_1)`, `f(q_2)` with `q_1, q_2 in A`. For some `n`, `Gamma_n` has a
path `P` from `q_1` to `q_2` meeting `C` only in `q_1, q_2`. **By Lemma 2.13**, `P` separates
`int(C)` into two regions, mapped by the homeomorphism onto the two regions of
`int(C') \ g_n(P)`. One of these contains almost all `f(q_n)`; the other has `f(q)` on its
boundary but not on the shared boundary. This contradicts `f(q_n) -> q'`. Hence `f` extends
continuously to `C` (thus to `cl int(C)`).

**Extension to `ext(C)` (p. 125).** Take coordinates so `int(C)` contains the origin and both
`C` and `C'` lie inside the quadrangle `T` with corners `(±1, ±1)`. Draw segments `L_1, L_2,
L_3` from `(1,1)`, `(-1,-1)`, `(1,-1)` to points `p_i in C`, and polygonal arcs `L_1'`, `L_2'`
from `f(p_1)`, `f(p_2)` to `(1,1)`, `(-1,-1)` disjoint and meeting `C'` and `T` only at ends;
find `L_3'` from `f(p_3)` to `(1,-1)` or `(-1,1)` disjoint from `L_1' u L_2'`, reflecting `C'`
in the line through `(1,1)` and `(-1,-1)` if necessary so that `L_3'` goes to `(1,-1)`. By the
first part, extend `f` to a homeomorphism of `int(T)` equal to the identity on `T`; then `f`
extends to a homeomorphism of the whole plane equal to the identity on `ext(T)`. `QED`

Theorem 3.2 (p. 125, at most two regions for a closed set with three curve-accessible points)
and Theorem 3.3 (p. 125, extending a plane-isomorphism of 2-connected graphs, by induction on
edges with Theorem 3.1 as base case) are also read; neither is used here.

**What this gives.** The plane specialization needs no separate proof: it *is* Theorem 3.1,
whose proof is transcribed above and was read on the printed pages. Program:
`schoenflies_on_the_plane` (a `sorry` standing for the read theorem).

## 3. The Jordan curve theorem it uses: Theorem 2.12, proof read

**Theorem 2.12 (p. 122).** *If `C` is a simple closed curve in the plane, then `R^2 \ C` has
precisely two regions, each of which has `C` as boundary.*

The proof (read, pp. 122–123) is a reductio. Suppose `q_1, q_2, q_3` lie in three distinct
regions `Omega_1, Omega_2, Omega_3` of `R^2 \ C`. Pick pairwise disjoint closed segments
`Q_1, Q_2, Q_3 ⊂ C`, and simple arcs `P_{i,j}` from `q_i` to `Q_j`. Modify each so that
`P_{i,2}` meets `P_{i,1}` only in `q_i` (and `P_{i,3}` meets neither elsewhere), using that
the arcs may be taken polygonal (Lemma 2.1) and perturbed; extend each `P_{i,j}` by a segment
inside `Q_j` to a common vertex set. The resulting plane graph has vertices `q_1, q_2, q_3` and
three segment endpoints, with all nine `q_i`–`Q_j` incidences present, and no other crossings:
it is a plane drawing of `K_{3,3}`, contradicting Lemma 2.5. Hence at most two regions; and
Proposition 2.6 shows `R^2 \ C` is disconnected, so exactly two. That each region has boundary
`C` follows because the accessible points are dense on `C` (pp. 122) and any point of `C` is a
limit of accessible points from each side. `QED`

The programme `jordan_curve_in_the_plane` is a `sorry` standing for this read theorem. It is
what gives the frontier statement `Fr D = J` used in Section 5.

## 4. The sphere version: Claim S

**Claim S.** *If `J` is an embedded circle in `S`, there is a homeomorphism `Psi` of `S` with
`Psi(J) = T`. For each component `D` of `S \ J` one can choose `Psi` with `Psi(D) = Delta`;
then `cl D = D u J` is a closed disc, `Psi` mapping it onto `cl Delta`.*

*Proof.* Pick `p in S \ J` and let `sigma : S \ {p} -> R^2` be a stereographic projection, a
homeomorphism. Then `sigma(J)` is a simple closed curve in the plane. Both `sigma(J)` and `T`
are embedded circles, so there is a homeomorphism `f : sigma(J) -> T` (transporting a
parametrisation of `S^1`). By **Theorem 3.1** (Section 2, read) `f` extends to a homeomorphism
`h` of `R^2`. A homeomorphism of `R^2` is proper: preimages of compact sets are compact, since
`h` and `h^{-1}` are continuous and a closed bounded set is compact (JR3). So `h` extends over
the one-point compactification to a homeomorphism `h^` of `S` with `h^(inf) = inf`. Put
`Psi_0 = h^ o sigma^`, where `sigma^ : S -> S` is `sigma` off `p` and `sigma^(p) = inf` (a
homeomorphism: `sigma` is a homeomorphism onto `R^2 = S \ {inf}`, and `p <-> inf`). Then
`Psi_0(J) = T`.

Now `S \ T` has two components: `Delta` and `{|w| > 1} u {inf}`. A homeomorphism of `S`
carries the components of `S \ J` onto those of `S \ T`, so `Psi_0(D)` is one of them. If it
is the exterior, compose with `w -> 1/w`: this is a homeomorphism of `S` (a Möbius map) that
fixes `T` setwise and swaps the two sides, so `(w -> 1/w) o Psi_0(D) = Delta`. Call the result
`Psi`. Closure: `Psi` is a homeomorphism, so `Psi(cl D) = cl(Psi(D)) = cl Delta`. `QED`

For the frontier used in Section 5: `Fr D = J` for each component `D`. On `S` this follows
from Theorem 2.12 (Section 3) by `sigma` and the fact that adding the single point `p` of
`S \ J` to the unbounded region of `R^2 \ sigma(J)` keeps it connected and keeps its frontier
equal to `sigma(J)`; transporting back gives `Fr D = J`. Program: `from_the_plane_to_the_sphere`
(a `sorry` for the proper-extension + inversion step, JR3). **Hand join.**

## 5. Normalising an interior point: the Möbius map `phi_q`

Let `J = C_a` be the low-end edge curve in the k8 annulus `A = R x S^1`, `D = D_a` the
component of `S \ J` holding `0`, and `Psi` from Claim S with `Psi(D) = Delta`, `Psi(J) = T`.
Then `q := Psi(0) in Delta`. The r3 leaf moved `q` to `0` by a radial rescaling; here is the
cleaner Möbius move, with the boundary identity checked.

For `|q| < 1` put

    phi_q(w) = (w - q) / (1 - conj(q) w).

**It is a homeomorphism of `S`** (JR3): a Möbius map, with inverse `phi_{-q}(w) = (w + q)/(1 +
conj(q) w)` up to the same form, and a single pole at `w = 1/conj(q)`, which lies **outside**
`cl Delta` because `|q| < 1` implies `|1/conj(q)| = 1/|q| > 1`. So `phi_q` is continuous on
`cl Delta`, and `phi_q(inf) = -1/conj(q)`. Program: `mobius_phi_q_is_a_sphere_homeomorphism`.

**It keeps `T` setwise.** For `|w| = 1`,

    |w - q|^2 - |1 - conj(q) w|^2 = (|w|^2 - 1)(1 - |q|^2) = 0,

so `|w - q| = |1 - conj(q) w|`, i.e. `|phi_q(w)| = 1`. In real coordinates `w = x + i y`,
`q = a + i b`, this is the polynomial identity

    (x - a)^2 + (y - b)^2 - ((1 - a x - b y)^2 + (a y - b x)^2) = (x^2 + y^2 - 1)(1 - a^2 - b^2),

checked by the program as `the_disc_automorphism_keeps_the_unit_circle` (exact real
arithmetic, no floats). Program `phi_q_maps_the_open_disc_into_the_open_disc` records the
same identity with both factors negative: `|w| < 1` and `|q| < 1` force `|phi_q(w)| < 1`.

**It sends `q` to `0`.** `phi_q(q) = (q - q)/(1 - |q|^2) = 0`, and the denominator is
nonzero because `q in Delta`. Program: `the_disc_automorphism_sends_q_to_zero`. Concretely,
`|q| < 1` gives `1 - |q|^2 > 0`.

**A homeomorphism of `S` preserving `T` setwise and carrying `q in Delta` to `0 in Delta`
maps `Delta` onto `Delta`**: it permutes the two components `Delta`, `S \ cl Delta` of
`S \ T`, and `0` lies in `Delta`, so the component holding `q` maps to `Delta`. Replacing
`Psi` by `phi_q o Psi` gives `Psi(0) = 0`, `Psi(D) = Delta`, `Psi(J) = T`, and
`Psi(cl D) = cl Delta`. This is the normalised chart the r3 collar `H_a = Psi^{-1} o E` needs
(`E(j, lambda) = e^{j-a} g(lambda)`), and it makes the collar's continuity at `0` immediate:
`E` has a continuous inverse `w -> (a + ln|w|, g^{-1}(w/|w|))` on `cl Delta \ {0}`, and
`Psi^{-1}` is a homeomorphism.

## 6. What is and is not obtained

Shown here, from JR1–JR3:

1. The plane Jordan–Schoenflies specialization (Thomassen Thm 3.1) — its proof read and
   reported; no gap left unexamined, though not machine-checked.
2. The Jordan curve theorem in the plane (Thm 2.12) — proof read.
3. Claim S: Schoenflies on `S^2` with a chosen side, via stereographic projection and the
   proper extension of a plane homeomorphism, plus `w -> 1/w` for the side.
4. The Möbius normalisation `phi_q`, its boundary identity, its pole location, and that it
   sends `q` to `0` while mapping `Delta` to `Delta`.

Not obtained here:

- A machine-checked proof. chemlean checks scalar real algebra only; continuity,
  connectedness, openness and homeomorphism are outside it. The whole topological content is
  a read proof and hand joins.
- The end-preservation of the collar (r2 step 7's compactness argument); that is taken from
  r2, not re-derived.
- Any use of Schoenflies on the G3 barrier path: per
  [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md) (row 7,
  section 4) Schoenflies is not needed for the barrier; this leaf supplies the global
  extension only.

## 7. Checks

`uv run chemlean three_bodies/leaves/h4-k8-topology-read-thomassen-schoenflies.chem.py` ends

    not finished (7 theorems; resting 4 on sorry, 2 on assumptions)

`--sorries` lists the four `sorry` theorems: `schoenflies_on_the_plane`,
`jordan_curve_in_the_plane`, `from_the_plane_to_the_sphere`,
`mobius_phi_q_is_a_sphere_homeomorphism`. The three fully checked theorems are exact real
arithmetic: the disc-automorphism identity `the_disc_automorphism_keeps_the_unit_circle`
(a polynomial identity in `x, y, a, b`), `the_disc_automorphism_sends_q_to_zero`, and
`phi_q_maps_the_open_disc_into_the_open_disc`. No float run is used; every numeric statement
above is either a symbolic identity checked by the program or a quoted/read proof step.

`general_theorem.chem.py` was not run: this leaf touches no file it uses. The repository
checks `ruff` and `pytest` were not run, as instructed. No other file was edited.
