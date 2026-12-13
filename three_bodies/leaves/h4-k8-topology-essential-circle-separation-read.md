# h4-k8-topology-essential-circle-separation-read: the winding-number core, the Jordan input supplied in-repo, and the obstruction

Escalation leaf of K8 (topology), branch H4, kind textbook (tractability 3/5). It is the
source-complete escalation of
[r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md)
and a companion of
[h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md).
Program:
[h4-k8-topology-essential-circle-separation-read.chem.py](h4-k8-topology-essential-circle-separation-read.chem.py).

**What this pass changes (the escalation).**

- The previous pass ended `proved-conditional` on **one read-only join**: it *read the proof* of the
  Jordan curve theorem (Hatcher, *Algebraic Topology* (2002), Prop 2B.1(a),(b)) and used it as a black
  box. **This pass removes that read join.** The two Jordan facts the lemma uses — an embedded circle
  in `S^2` separates it into two components; the complement of an embedded closed arc is connected —
  are supplied by an **in-repo, verified proof**:
  [h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md) **Proposition J** and
  **Proposition A at `k = 1`**. That leaf *derives* them from the reduced Mayer–Vietoris sequence,
  which it derives from the small-chains lemma (Hatcher Prop 2.21), which it reproduces in full from
  the singular-homology definitions. I read its Sections 3-12 this pass and ran its program
  (`ok (12 theorems; resting 9 on assumptions)`); the derivation is as quoted and has **no read join**.
  (The sibling [h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md) reaches the
  same facts by a second in-repo route; [h4-k8-topology-single-essential-curve-separation](h4-k8-topology-single-essential-curve-separation.md)
  reaches them as its **C1**, **C2** from the same engine.)
- The leaf's **single imported primitive** is now the **reduced Mayer–Vietoris sequence** for singular
  homology (`B0` below). It is strictly *weaker* than the conclusion 2B.1(b) the previous pass read (it
  is the engine, not the Jordan theorem), and it is reproduced in-repo. It is the same primitive the
  sibling [h4-k8-topology-single-essential-curve-separation](h4-k8-topology-single-essential-curve-separation.md)
  imports. **The leaf no longer rests on any external source.**
- Everything else is unchanged and self-contained: Lemma L proves the covering-space lifting from
  `F0`-`F5` (the previous *read* of Hatcher 1.30/1.34 remains removed); Lemma A the three winding
  facts; Lemma S the end-separation with **no** Jordan input; Lemma C the puncture lemma; Lemma E the
  obstruction (the count step is the essential Jordan theorem).

**Joins that no program checks** (repo rule, stated at the top): **none is a join by reading.** The
Jordan input is an in-repo proved dependency (Lemma J); the one imported primitive `B0` is reproduced
in-repo and verified here; the covering lifting and the winding facts are proved here. Of the four
classical theorems the task names: **Jordan** is derived in-repo; **Schoenflies**, **invariance of
domain** and **Thomassen** are **not needed and not used** — this lemma produces no disc, collar or
Schoenflies homeomorphism.

**Verdict: proved-conditional, conditional on `B0` alone**, and `B0` is an in-repo reproduced
primitive, not a read source. Parts (2) and the "`Fr ⊆ C`" half of (3) are **proved from `F` with no
import**; parts (1) and the "`C ⊆ Fr`" half of (3) follow from `B0` through the in-repo Jordan facts
(Lemma J). Strict closure is **not** claimed: this file imports `B0` rather than reproducing it inside
its own lines, and no independent second agent has re-checked this file. The composite — this file
together with the in-repo reproduction of `B0` — is a complete proof of the lemma from the foundation
`F` (the standard singular-homology construction plus elementary point-set topology), with no `sorry`,
no read-only join and no open reduction.

## Sources, read status, joins

- **Hatcher, *Algebraic Topology* (2002), §2.1-2.2 and §2.B — NOT re-fetched this pass; no step below
  rests on it.** The previous pass read Prop 2B.1(a),(b) and its proof verbatim; this pass instead uses
  the **in-repo reproduction** of the passages the lemma needs (the small-chains lemma, the reduced
  Mayer–Vietoris sequence, and the two Jordan facts derived from them), so nothing here rests on a
  source read only as a statement.
- **Read this pass, in the repo (in full):**
  [h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md) (Sections 0-16: the
  small-chains lemma, the derived reduced MV sequence, Proposition A, the two-arc Proposition J, the
  count), [h4-k8-topology-single-essential-curve-separation](h4-k8-topology-single-essential-curve-separation.md)
  (its Theorem A, Lemma 2, Corollary 3, `B0`, Lemma 4, Theorem B, the obstruction section and the
  corrigenda), [h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md) (its Lemmas S,
  HV, M, H, SP and Propositions A, B), and the r3 leaf
  [r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md).
  At the head only:
  [h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md). Also read:
  [LEAF_B.md](../../LEAF_B.md) §§H/H6/H7, [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md)
  §G3-cylinder, [H-ROUND3.md](H-ROUND3.md) §k8, and chemlean `docs/specs/language.md`.
- **Not read, not used.** Thomassen, *The Jordan-Schoenflies theorem and the classification of
  surfaces*, Amer. Math. Monthly 99 (1992): named in the task, **not read and not used**. Schoenflies
  (that each component is a disc), invariance of domain (Hatcher 2B.3), the smooth-Jordan route,
  Alexander duality, the `C^1` collar, graph separation: none is needed and none is used. Nothing here
  rests on a paper seen only quoted.
- **Joins by reading: none.** The Jordan input is a proved in-repo dependency (Lemma J); the covering
  lifting (Lemma L) and the winding facts (Lemma A) are proved here from `F`; the foundation `F` is a
  definition/axiom choice, not a citation. A float run is a guess, not a proof; none is used.

## Foundation (F) — used, elementary, not a "read theorem"

- **F0.** `R` has its usual topology; `X x Y` the product topology; `S^1 = R/Z`, with the quotient
  metric `d(x+Z, y+Z) = min_{n in Z} |x - y - n| in [0, 1/2]`, and `q : R -> S^1`, `q(s) = s + Z`,
  which is onto and 1-Lipschitz. Write `e^{2 pi i s}` for `s + Z` when real and complex arithmetic
  is wanted; the two descriptions of `S^1` are homeomorphic through this identification.
- **F1 (compactness, order completeness).** Order completeness of `R`: every nonempty subset
  bounded above has a least upper bound. Hence `[0,1]` and `[0,1]^2` are **compact** (bisection),
  a continuous image of a compact space is compact, and a continuous real map on a compact metric
  space is **uniformly continuous**. Every open cover of a compact metric space has a **Lebesgue
  number** `eps > 0` such that every subset of diameter `< eps` lies in a member (bisection). A
  compact subset of an **increasing** union of open sets lies in one member (finite subcover plus
  nestedness). A continuous map on a compact space attains its extrema.
- **F2 (the plane).** `Cx = R^2`; open subsets of `R^2` are locally path-connected (open balls
  are path-connected), so their connected subsets are their path-components and their components
  are open.
- **F3 (the cylinder and the sphere).** `z = exp(j + 2 pi i lambda)` is a homeomorphism
  `R x S^1 -> C* := Cx \ {0}`; so `A := R x S^1 ≅ C*`. `S := Cx u {inf}` is the one-point
  compactification, compact Hausdorff, homeomorphic to `S^2`; and `A = S \ {0, inf}`.
- **F4 (disks).** An open disk is convex, hence contractible, hence simply connected; a disk minus
  a point is path-connected (homeomorphic to an open annulus).
- **F5 (`q : R -> S^1` is a covering).** For `u in R`, `q` maps the open interval
  `(u - 1/2, u + 1/2)` homeomorphically onto the open arc `S^1 \ {q(u + 1/2)}`, and the preimage
  of that arc is the disjoint union of the open intervals `(u - 1/2 + n, u + 1/2 + n)`, `n in Z`,
  each mapped homeomorphically onto it.

## Lemma L (path lifting, uniqueness, homotopy lifting for `q : R -> S^1`; proved)

This is Hatcher Propositions 1.30 and 1.34 for the standard covering `q`. It is **proved here**;
neither is read.

1. **Path lifting.** For a continuous `gamma : [0,1] -> S^1` and `u_0 in R` with `q(u_0) =
   gamma(0)`, there is a continuous `gamma~ : [0,1] -> R` with `q o gamma~ = gamma` and
   `gamma~(0) = u_0`.
2. **Uniqueness of lifts; lifts differ by integers.** If `gamma~, eta~ : [0,1] -> R` both lift
   `gamma`, then `gamma~ - eta~` is a continuous map into `Z`, hence constant. In particular two
   lifts equal at one point are equal, and any two lifts of `gamma` differ by a constant integer.
3. **Homotopy lifting.** For a continuous `H : [0,1]^2 -> S^1` and `u_0 in R` with `q(u_0) =
   H(0,0)`, there is a continuous `H~ : [0,1]^2 -> R` with `q o H~ = H` and `H~(0,0) = u_0`.

*Proof.*

**(2)** `gamma~ - eta~` is continuous and, because `q(a) = q(b)` iff `a - b in Z`, takes values in
the discrete set `Z`; a continuous map from the connected space `[0,1]` into a discrete set is
constant. The last sentence is the case `gamma~ - eta~ in Z` constant. ∎

**(1)** `gamma` is uniformly continuous on the compact `[0,1]` (F1): fix `delta > 0` with
`d(gamma(s), gamma(s')) < 1/4` whenever `|s - s'| < delta`. Choose `N` with `1/N < delta` and put
`s_i = i/N`, `i = 0, ..., N`. Each image `gamma([s_i, s_{i+1}])` has diameter `< 1/4 < 1/2` in the
metric `d` (any two points are within `delta`, F1). A subset of `S^1` of diameter `< 1/4` is not
all of `S^1` (whose diameter is `1/2`), so it misses a point `a_i`; then it lies in the open arc
`S^1 \ {a_i}`, on which `q` has a continuous **section** `sect_i : S^1 \ {a_i} -> R` with
`q o sect_i = id` (F5: pick `u_i` with `q(u_i + 1/2) = a_i` and take
`sect_i = (q|_{(u_i - 1/2, u_i + 1/2)})^-1`). Set `g_i := sect_i o gamma` on `[s_i, s_{i+1}]`.
Now define `gamma~` on the successive subintervals by induction: on
`[s_0, s_1]` put `gamma~ := g_0 + k_0` with `k_0 in Z` chosen so that `gamma~(0) = u_0`; having
`gamma~` on `[s_0, s_i]`, put `gamma~ := g_i + k_i` on `[s_i, s_{i+1}]` with `k_i in Z` chosen so
that `gamma~(s_i) = g_i(s_i) + k_i` (possible: `q(g_i(s_i)) = gamma(s_i) = q(gamma~(s_i_-))`, so
`gamma~(s_i_-) - g_i(s_i) in Z`; take `k_i` equal to it). Each `gamma~|_{[s_i, s_{i+1}]}` is
continuous, consecutive pieces agree at the shared nodes, and `q o gamma~ = gamma` on each piece,
so by the pasting lemma `gamma~` is continuous on `[0,1]`, `q o gamma~ = gamma`, `gamma~(0) =
u_0`. ∎

**(3)** `H` is uniformly continuous on the compact `[0,1]^2` (F1): fix `delta > 0` with
`d(H(p), H(p')) < 1/4` whenever `|p - p'| < delta` (Euclidean). Choose a grid
`0 = t_0 < t_1 < ... < t_M = 1` with mesh `< delta/sqrt 2`, so each closed cell
`Q_{ij} = [t_i, t_{i+1}] x [t_j, t_{j+1}]` has Euclidean diameter `< delta`, hence `H(Q_{ij})` has
diameter `< 1/4` and lies in an open arc carrying a section `sect_{ij}` of `q` as in (1). For each
cell there is a continuous lift `h_{ij} := sect_{ij} o H` of `H` on `Q_{ij}`. Build `H~` cell by
cell along the grid graph (cells adjacent when they share an edge; this graph is connected). Start
with `Q_{00}`, shifted by an integer so that `H~(t_0, t_0) = u_0`. When a cell is reached from an
already-lifted neighbour sharing an edge, shift its `h_{ij}` by the integer that matches the known
values on one point of the shared edge; by (2) the two lifts of `H` restricted to that edge, which
agree at that one point, agree on the whole edge, so the assignment is consistent on overlaps.
Finitely many cells cover `[0,1]^2`, the pieces are continuous and agree on every shared edge, so
by the pasting lemma `H~` is continuous with `q o H~ = H` and `H~(0,0) = u_0`. Written out cell by
cell, in the row-major order of the `Q_{ij}` (`j = 0, ..., M-1` outer, `i = 0, ..., M-1` inner):
put `H~ := h_{00} + k` on `Q_{00}`, with `k in Z` chosen so `H~(0,0) = u_0` (possible since
`h_{00}(0,0)` and `u_0` both lift `H(0,0)`). At the step for `Q_{ij}`, its earlier edge-neighbours
are at most the left `Q_{i-1,j}` (if `i > 0`) and the bottom `Q_{i,j-1}` (if `j > 0`), and when
both are present they share the bottom-left corner. Across an earlier shared edge `e`, both
`h_{ij}|_e` and `H~|_e` are continuous lifts of `H|_e`, so `H~|_e - h_{ij}|_e : e -> Z` is
continuous, hence a constant integer `m` (the interval argument of (2)), and `h_{ij} + m` agrees
with `H~` on `e`. Choose `m` from the left edge (or from the bottom edge when `i = 0`); the other
edge, when present, is then matched automatically: on it the difference `H~ - (h_{ij} + m)` is
again a constant integer, and at the common bottom-left corner it is `0`, because the new piece
already equals `H~` there through the chosen edge and the earlier pieces agree there by induction.
So each new cell glues consistently to the lifted region. After the finitely many `M^2` cells,
`H~` is a single-valued continuous lift on `[0,1]^2` with `q o H~ = H` and `H~(0,0) = u_0`. ∎

## Lemma A (the three winding facts; proved from Lemma L)

**Degree.** For a loop `f : S^1 -> S^1`, view `S^1 = [0,1]/(0 ~ 1)` and fix `u_0` with
`q(u_0) = f(0)`. By Lemma L(1) there is a lift `f~ : [0,1] -> R` with `f~(0) = u_0`, and
`f~(1) in q^-1(f(1)) = u_0 + Z`. Put `deg(f) := f~(1) - f~(0) in Z`. It does not depend on the
choice of lift or starting point: any other lift is `f~ + k`, `k in Z` (Lemma L(2)), and the shift
cancels in the difference; changing the lift's start changes `f~(1) - f~(0)` by an integer that is
fixed, so the difference is unchanged.

**Homotopy invariance, free homotopies included.** Let `H : [0,1] x [0,1] -> S^1` be continuous
with `H(0, s) = H(1, s)` for every `s` (a homotopy of loops; no basepoint condition). Lift `H` to
`H~ : [0,1]^2 -> R` by Lemma L(3). Then `delta(s) := H~(1, s) - H~(0, s)` lies in `Z` for every
`s` (both `H~(1, s)` and `H~(0, s)` lift the common value `H(0, s) = H(1, s)`), and `delta` is
continuous and `Z`-valued, hence constant (Lemma L(2)'s discreteness argument). So
`deg(H(., s)) = delta(s)` is independent of `s`. No basedness and no abelian `pi_1` is used.

**Definition.** For a loop `gamma : S^1 -> Cx` and `w in Cx \ gamma`, put
`gamma_w := (gamma - w)/|gamma - w| : S^1 -> S^1` (continuous, as `gamma(t) != w` for all `t`).
Define the **winding number** `n(gamma, w) := deg(gamma_w) in Z`.

**Lemma A.** Let `gamma : S^1 -> Cx` be a loop.

  (a) If `w, w'` lie in the same connected subset of `Cx \ gamma`, then `n(gamma, w) =
      n(gamma, w')`. In particular `n(gamma, .)` is locally constant on `Cx \ gamma`.
  (b) If `|w| > R := max_t |gamma(t)|`, then `n(gamma, w) = 0`.
  (c) If `gamma(t) = exp(a(t) + i b(t))` with `a, b : [0,1] -> R` continuous and
      `gamma(0) = gamma(1)`, then `n(gamma, 0) = (b(1) - b(0))/(2 pi)`.

*Proof.* (a) `Cx \ gamma` is open in `R^2`, hence locally path-connected (F2); a connected subset
of it is path-connected (F2). Join `w` to `w'` by a path `w_s`, `s in [0,1]`, in `Cx \ gamma`.
Then `H(t, s) := (gamma(t) - w_s)/|gamma(t) - w_s|` is continuous on `[0,1]^2`: the denominator is
at least `mu := min_{(t,s)} |gamma(t) - w_s| > 0` (a minimum over a compact set, positive because
`gamma(t) != w_s` everywhere). Each `H(., s)` is a loop, so `H` is a free homotopy of loops and
`deg(gamma_w) = deg(gamma_{w'})` by homotopy invariance.

(b) `|w| > R` gives, for every `t`, `gamma(t) - w in D(-w, R) ⊂ D(-w, |w|)`. The open disk
`D(-w, |w|)` is convex and does not contain `0` (its boundary passes through `0`:
`|0 - (-w)| = |w|`). So `gamma - w` is null-homotopic **inside** `D(-w, |w|) ⊂ Cx \ {0}` by the
straight-line homotopy to the constant `gamma(0) - w`. Normalising (`z -> z/|z|`, continuous on
`Cx \ {0}`) turns this into a homotopy in `S^1` from `gamma_w` to a constant loop. A constant loop
has degree `0`, and degree is homotopy-invariant, so `n(gamma, w) = 0`.

(c) Put `b~ := b/(2 pi)`. Since `|gamma(t)| = e^{a(t)}`, one has `gamma_0(t) = gamma(t)/|gamma(t)|
= e^{i b(t)} = q(b~(t))`, so `b~` is a lift of the loop `gamma_0`. By the definition of degree,
`n(gamma, 0) = deg(gamma_0) = b~(1) - b~(0) = (b(1) - b(0))/(2 pi)`. QED.

All three uses of "degree" go through the lifting definition, so Lemma A rests only on F0-F5 and
Lemma L. No integration, no winding-number formula, no homology is assumed.

## Lemma S (the two ends are separated by `C`; proved, with no Jordan input)

**Setting.** `A = R x S^1`, coordinates `(j, lambda)`. Let `C ⊂ A` and let `phi : S^1 -> C` be a
**homeomorphism**, `phi(t) = (j(t), lambda(t))`. View `C` as the loop `gamma : S^1 -> Cx`,
`gamma(t) = exp(j(t) + 2 pi i lambda(t))`. Let `d := deg(lambda o phi) in Z`. Put `J0 = min_t j(t)`
and `J1 = max_t j(t)` (they exist by F1, `C` compact). Under the homeomorphism `A ≅ Cx` (F3),
`{j > t} = {|z| > e^t}` and `{j < t} = {0 < |z| < e^t}`.

**Lemma S.** Assume `d != 0`. Then there is **no** continuous `sigma : [0,1] -> Cx` with
`sigma([0,1]) ∩ C = empty`, `|sigma(0)| < e^{J0}`, and `|sigma(1)| > e^{J1}`. Equivalently,
`{j < J0}` and `{j > J1}` lie in **different components** of `A \ C`.

*Proof.* Let `P := {0 < |z| < e^{J0}}` and `Q := {|z| > e^{J1}}`. Both avoid `C` (every point of
`C` has `J0 <= j <= J1`, i.e. `e^{J0} <= |z| <= e^{J1}`), and `P` is a punctured disk, hence
connected (F4).

*(i) `n(gamma, z) = d` for every `z in P`.* For `z in P` with `|z| <= e^{J0}/2`, put
`z_s := s z`, `s in [0,1]`, and `H(t, s) := (gamma(t) - z_s)/|gamma(t) - z_s|`. The denominator is
at least `|gamma(t)| - |z| >= e^{J0} - e^{J0}/2 = e^{J0}/2 > 0`, so `H` is continuous and each
`H(., s)` is a loop. By homotopy invariance `n(gamma, z) = n(gamma, 0) = deg(gamma/|gamma|) = d`
(Lemma A(c) applied with `a = j`, `b = 2 pi lambda~`, where `lambda~` lifts `lambda` with
`lambda~(1) - lambda~(0) = d`; then `n(gamma, 0) = lambda~(1) - lambda~(0) = d`). So `n(gamma, .) =
d` on the annulus `{e^{J0}/4 < |z| < e^{J0}/2} ⊂ P`; that annulus is connected (a product of an
interval in `j` with `S^1`), and `n(gamma, .)` is locally constant on `Cx \ gamma ⊇ P` (Lemma
A(a)), so `n(gamma, .) = d` on all of `P`.

*(ii) `n(gamma, z) = 0` for every `z in Q`.* Here `|z| > e^{J1} = max_t |gamma(t)|` (since
`|gamma(t)| = e^{j(t)} <= e^{J1}`), so Lemma A(b) gives `n(gamma, z) = 0`.

Now suppose `sigma` were such a path. The map `s -> n(gamma, sigma(s))` is defined (as
`sigma(s) ∉ C = gamma`, `C` compact) and is continuous, because `n(gamma, .)` is locally constant
(Lemma A(a)), and it is `Z`-valued; so it is constant. But `sigma(0) in P u {0}` gives the value `d`
(`P` by (i), and `0` by Lemma A(c)) and `sigma(1) in Q` gives `0`, and `d != 0`. Contradiction.
Hence no such path exists, and `P`, `Q` lie in different components of `Cx \ C = A \ C`. QED

## Lemma C (puncture lemma; proved)

Let `M` be a surface, `W ⊂ M` open and connected, and `q in W`. Then `W \ {q}` is connected.

*Proof.* Pick a coordinate chart about `q` and shrink it to a closed disk whose open interior
`Delta` lies in `W`; so `Delta ≅ D^2` (open unit disk), `q in Delta ⊂ W`. `Delta \ {q}` is a
punctured disk, hence path-connected (F4). Suppose `W \ {q} = P u Q` with `P, Q` disjoint,
nonempty, open in `W \ {q}`. `Delta \ {q}` is connected, so it lies in one of them, say `P`. Then
`P u {q} = P u Delta` is open in `M` (union of two open sets; note `Delta \ {q} ⊂ P`), while `Q`
is open in `M` (an open subset of the open `W \ {q} ⊂ W`). They are disjoint, nonempty, and cover
`W`, contradicting the connectedness of `W`. QED

## B0 (the single imported primitive, and its in-repo reproduction)

**B0 (reduced Mayer–Vietoris, with the `H~_0` count).** (a) For open `A, B ⊆ X` with `X = A u B`
and `A ∩ B != empty` there is a long exact sequence of reduced singular homology
`... -> H~_n(A∩B) -> H~_n(A) (+) H~_n(B) -> H~_n(X) -> H~_{n-1}(A∩B) -> ... -> H~_0(X) -> 0`.
(b) For nonempty `X`, `H_0(X) = (+) Z` over the path-components, so `H~_0(X) = Z^{c-1}` with `c`
the number of path-components.

**Read status: not read from any source this pass; reproduced in-repo.** (a) is derived in
[h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md) from the short exact
sequence `0 -> C_n(A∩B) -> C_n(A)(+)C_n(B) -> C_n(A+B) -> 0` and the **small-chains lemma** (Hatcher
Prop 2.21), which that leaf reproduces in full from the singular-homology definitions; (b) is its
Lemma H. I read that reproduction this pass and ran the program. `B0` presupposes the standard
singular-homology construction (the foundation `F2` above), a definition/axiom choice.

## Lemma J (the Jordan facts; supplied in-repo, no read join)

**(i)** For an embedded circle `h : S^1 -> S^2`, `S^2 \ h(S^1)` has exactly two components.
**(ii)** For an embedded closed arc `h : D^1 -> S^2`, `S^2 \ h(D^1)` is connected.

*Proof of record (in-repo).* In
[h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md): **Proposition A** at
`k = 1` gives `H~_0(S^2 \ h(D^1)) = 0`, hence, by `B0`(b), `c - 1 = 0`, i.e. (ii); **Proposition J**
gives `H~_0(S^2 \ h(S^1)) = Z`, hence `c - 1 = 1`, i.e. (i). Proposition A is Hatcher 2B.1(a)
(induction on `k`; the base case `S^n - {pt} ≅ R^n` convex and acyclic; the step the MV isomorphism
plus the nested-interval compactness argument). Proposition J is the two-arc MV argument: split
`h(S^1)` at two points into closed arcs `A_1, A_2`; then `S^2 - A_1`, `S^2 - A_2` are acyclic
(Proposition A at `k = 1`), their union is `S^2 - {two points}`, and MV gives
`H~_0(S^2 \ h(S^1)) ≅ H~_1(S^2 - {two points}) = Z`. Both rest only on `B0`. **No read join.** The
sibling [h4-k8-topology-single-essential-curve-separation](h4-k8-topology-single-essential-curve-separation.md)
obtains the same two facts as its **C1**, **C2** from the same `B0` (its Lemma 4); this pass verified
both.

## Statement

`A = R x S^1`, `S^1 = R/Z`, coordinates `(j, lambda)`. Let `C ⊂ A` and let `phi : S^1 -> C` be a
homeomorphism, with `phi(t) = (j(t), lambda(t))`. Let `d` be the degree of `lambda o phi`. Assume
`d != 0` (the task assumes `d = ±1`, which implies this; for an embedded circle the two hypotheses
in fact coincide, but the proof uses only `d != 0`). Put `J0 = min_t j(t)`, `J1 = max_t j(t)`. Then:

1. `A \ C` has exactly two components, `U_lo` and `U_hi`.
2. `{j > J1} ⊂ U_hi` and `{j < J0} ⊂ U_lo`.
3. `C` is the frontier in `A` of each of `U_lo`, `U_hi`.

Remarks. The degree is for one parametrisation; another is `phi o beta`, `beta` a homeomorphism of
`S^1` of degree `±1`, so `|d|` is independent of `phi` and only `d != 0` is used. "`d != 0`" is
"not null-homotopic"; "`|d| = 1`" is "generates `pi_1(A) = Z`". The converse (degree `0` puts the
ends on one side) is not claimed. `{j < J0}` lies in `U_lo` but is in general smaller than it.

## Proof

**Part (2), from Lemma S — no Jordan input.** By Lemma S the sets `{j < J0}` and `{j > J1}` lie in
different components of `A \ C`, both nonempty. So `A \ C` has at least two components and the two
ends are separated. This is proved; it does not use Lemma J. Write `U_hi` for the component that
contains `{j > J1}` and `U_lo` for the (distinct) component containing `{j < J0}`; these names are
justified once part (1) is known (there are exactly two components).

**Part (1), from Lemma J.** `C ≅ S^1` is an embedded circle in `S ⊇ A`, so by Lemma J(i),
`S \ C` has exactly two components `W_1, W_2`, both open and nonempty. The point `inf` lies in
exactly one; call it `W_inf`, the other `W_other`. We show `0 in W_other` (so `0` and `inf` are in
different components). `H_{J1} := {j > J1} u {inf}` is a connected open disk in `S` (F3), misses
`C` (its points have `j > J1 >= j|C`), and contains `inf`; being connected and missing `C` it lies
in a single component of `S \ C`, namely `W_inf`. Its part `{j > J1} = H_{J1} \ {inf}` is then a
nonempty subset of `W_inf \ {inf}` on which `n(gamma, .) = 0` (Lemma A(b)). Now `W_inf \ {inf}` is
connected (Lemma C, as `W_inf` is an open connected subset of the surface `S`) and open in `Cx`,
and misses `gamma = C`; so `n(gamma, .)` is constant on it (Lemma A(a)), equal to `0`. If
`0 in W_inf`, then `0 in W_inf \ {inf}` (as `0 != inf`) and `n(gamma, 0) = d != 0` (Lemma A(c)),
a contradiction. Hence `0 notin W_inf`; and `0 notin C` (as `C ⊂ A = S \ {0, inf}`); so `0 in
W_other`. Therefore
`A \ C = (W_1 u W_2) \ {0, inf} = (W_inf \ {inf}) u (W_other \ {0})`, the two pieces disjoint,
open in `A`, and connected (Lemma C) and nonempty. So they are exactly the components of `A \ C`:
`A \ C` has exactly two components, `U_hi := W_inf \ {inf}` and `U_lo := W_other \ {0}`. This is
(1).

**Part (2) completed (assignment of the ends).** By the previous paragraph `{j > J1} ⊂ U_hi`
(shown above) and symmetrically `{j < J0} ⊂ U_lo`: `L_{J0} := {j < J0} u {0}` is a connected open
disk missing `C` and containing `0`, so `L_{J0} ⊂ W_other`, whence `{j < J0} = L_{J0} \ {0} ⊂
W_other \ {0} = U_lo`. This is (2).

**Part (3).** Write `Fr_A` and `Fr_S` for the frontier in `A` and in `S`.

*3a. `Fr_S(W) ⊆ C` for each component `W` of `S \ C` (elementary; no Jordan input).* Let
`p in Fr_S(W)` and suppose `p notin C`. Then `p in S \ C`, which is open and locally
path-connected (F2 for the open subset of the surface `S`), so `p` has a path-connected open
neighbourhood `V ⊂ S \ C`; `V` lies in a single component `W'` of `S \ C`. But `p in cl_S(W)` and
`V` is an open neighbourhood of `p`, so `V ∩ W != empty`; then `W' = W` and `p in W`; `W` is open,
so `p notin Fr_S(W)`. Contradiction. Hence `Fr_S(W) ⊆ C`.

*3b. `C ⊆ Fr_S(W)` for each component `W` of `S \ C` (uses the arc form, Lemma J(ii)).* Fix a
component `W` and let `p in C`. Suppose `p notin Fr_S(W)`. Since `W` is open and `p notin W`
(`C ∩ W = empty`), there is an open neighbourhood `N` of `p` in `S` with `N ∩ W = empty`. `C ≅
S^1` is locally an arc; choose an open arc `I ⊂ C` with `p in I`, `I ⊂ N`, small enough that
`C \ I` contains a nondegenerate closed arc. Then `E := C \ I` is an embedded closed arc `D^1` in
`S`. By Lemma J(ii), `S \ E` is connected. But `S \ E = W u (S \ C \ W) u I` is a disjoint
union of nonempty pieces, `W` is open in `S \ E`, and `W` is also closed in `S \ E`: its closure in
`S` is `W u Fr_S(W) ⊆ W u C` (3a), so its closure in `S \ E` lies in `W u (C \ E) = W u I`, and no
point of `I` is in `cl_S(W)` because `I ⊂ N` and `N` is open with `N ∩ W = empty`. Hence `W` is
open and closed in the connected `S \ E`, nonempty, and not all of `S \ E` (the other component
`W' != W` is nonempty and misses `W`). Contradiction. So `p in Fr_S(W)`, i.e. `C ⊆ Fr_S(W)`, and
with 3a, `Fr_S(W) = C`.

*3c. Pass to `A`.* For any subspace `A` of `S` and any `X ⊂ A`, `cl_A(X) = cl_S(X) ∩ A` (closure
in a subspace; this holds for every `A`). Now `U_lo = W_other \ {0}`, and
`cl_S(W_other) = W_other u Fr_S(W_other) = W_other u C` (3b). Hence
`cl_A(U_lo) = (W_other u C) ∩ A = U_lo u C` (as `W_other ∩ A = W_other \ {0} = U_lo`,
`C ⊂ A`, and neither `0` nor `inf` lies in `C`). So `Fr_A(U_lo) = cl_A(U_lo) \ U_lo = C`. The same
computation with `U_hi = W_inf \ {inf}` gives `Fr_A(U_hi) = C`. This is (3). QED

## Lemma E (the obstruction: the count step is the essential Jordan theorem)

Let **(Cyl2)** be: *for every embedded circle `C ⊂ A` with `deg(lambda o phi) != 0`, `A \ C` has
exactly two components* (part (1) of the lemma, for an essential circle). Let **(PJ2)** be: *for
every embedded circle `J ⊂ R^2` that is essential about `0` (that is, `0 notin J` and the degree of
`lambda o phi_J` is nonzero), `R^2 \ J` has exactly two components.* This is the **essential case
of the Jordan separation theorem in the plane**.

**Lemma E.** `(Cyl2) <=> (PJ2)`.

*Proof.* Write `A ≅ C*` (F3), so essential circles in `A` correspond to essential circles `J ⊂ C*`
in the plane.

`(=>)  (Cyl2) => (PJ2).` Let `J ⊂ R^2` be essential about `0`; then `J ⊂ C*` and `deg(J) != 0`. By
(Cyl2) (with `C = J`), `C* \ J = V_1 u V_2`, exactly two components. The winding number `n(J, .)`
is locally constant on `C* \ J` (Lemma A(a)), is `0` for `|z| > max|J|` (Lemma A(b)), and equals
`deg(J) != 0` for `z` near `0` (the argument of Lemma S(i): the straight-line homotopy `z_s = s z`
gives `n(J, z) = n(J, 0) = deg(J)` for `|z|` small). Hence the component `V_i` containing far points
has `n = 0`, and the component `V_j` containing a punctured disk `{0 < |z| < eps}` (`eps < min|J|`)
has `n = deg(J) != 0`; so `V_i != V_j` and `{V_1, V_2} = {V_i, V_j}`. Now `R^2 \ J = (C* \ J) u
{0} = V_i u V_j u {0}`. The point `0` lies in `cl(V_j)` (a limit of points of `V_j`). It does
**not** lie in `cl(V_i)`: if it did, `V_i u {0} u V_j` would be connected (`0` in the closure of
each), and `n(J, .)` would be a continuous `Z`-valued function on it taking the value `0` on `V_i`
and `deg(J) != 0` on `V_j`, hence constant — a contradiction. So `R^2 \ J = V_i u (V_j u {0})`:
two open connected nonempty sets, hence exactly two components. This is (PJ2).

`(<=)  (PJ2) => (Cyl2).` Let `C ⊂ A` be essential; identify it with an essential `J = C ⊂ C*`. By
(PJ2), `R^2 \ J` has exactly two components; let `W` be the one containing `0`. Then
`C* \ J = (R^2 \ J) \ {0} = (W \ {0}) u W'`, where `W'` is the other component of `R^2 \ J`. `W` is
open in `R^2`, hence a surface, and connected; so `W \ {0}` is connected (Lemma C) and nonempty,
`W'` is nonempty and open, and the two are disjoint and open in `C* \ J`. Hence `C* \ J = A \ C`
has exactly two components. This is (Cyl2). QED

**Consequence (the precise obstruction).** The "exactly two components" step of the lemma — part
(1), for the essential circle `C` — is **logically equivalent to (PJ2)**, the essential case of the
Jordan separation theorem in the plane (via `A ≅ C*`). It therefore cannot be obtained from the
elementary foundation F and the winding theory alone without proving that separation theorem: any
proof of part (1) *is* a proof of (PJ2). The graph-separation tool of
[h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md) reaches
only curves that are graphs over the base, and the winding number is a degree invariant of loops
that assigns each component of the complement a single integer; neither detects the *count* of
those components. This leaf therefore supplies part (1) from its one imported primitive, `B0`, via
Lemma J — not from `F`. (Whether (PJ2) itself is derivable at an elementary level is a
meta-mathematical question; this leaf does not formalise it. It records the exact equivalence and
supplies part (1) from `B0`, the reduced Mayer–Vietoris sequence, which the in-repo siblings
reproduce from the singular-homology definitions.)

## Corrigenda and cross-checks (this pass)

1. **The count is independent of the degree.** Part (1) holds for **any** embedded circle `C ⊂ A`,
   `d = 0` included: the count `H~_0(S^2 \ C) = Z` uses only that `C` is an embedded circle. Only
   part (2) (the end placement) and the pinning of the two sides use `d != 0`. This matches the
   corrigendum of [h4-k8-topology-single-essential-curve-separation](h4-k8-topology-single-essential-curve-separation.md).
   Lemma E frames `(Cyl2)`/`(PJ2)` for *essential* circles because that is the case the consumers
   need; the count itself does not use `d != 0`.
2. **The end-separation needs no Jordan input.** Part (2) is Lemma S, from the winding number alone.
   Both [r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md)
   and the previous pass of this leaf had left the *side-placement* resting on the Jordan theorem,
   which is unnecessary. (The sibling's Theorem A is the same statement, proved there from lifting.)
3. **The pinning of the sides by a cylinder homeomorphism** — used on the barrier path through
   `h42`/`h43` — is **not** part of this lemma. It is
   [h4-k8-topology-single-essential-curve-separation](h4-k8-topology-single-essential-curve-separation.md)
   Lemma 2 and Corollary 3, unconditional (no Jordan, no `B0`). This lemma supplies only the
   separation, the count and the frontier.
4. **Free vs based homotopy.** Lemma A proves homotopy invariance for **free** homotopies of loops
   directly (Lemma L(3)); the earlier sibling
   [h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md)
   proved only the based case. No basedness is used here.

## What this gives to the other leaves

- `r2-g3-annulus-embedding-extends` step 1: its J1 (two ends on different sides) and J4 (frontier)
  are this lemma with `C = C_a` or `C_b`, `d = ±1`. Its "`D_a` holds `0`" is `W_other`, "`E_a`
  holds `inf`" is `W_inf`. **Now (part (2)) the side-placement needs no Jordan theorem at all**:
  it is Lemma S. Part (1) (the *count*) follows from `B0` through Lemma J, as Lemma E shows it must.
- `h43` T(ii) and `h42` `Claim`: for an essential Jordan curve that is not a graph, `{j > J1}` and
  `{j < J0}` lie on different sides. The side-placement is Lemma S; the `h42` curve must still be
  checked to be an injective loop of nonzero `lambda`-degree, a hypothesis of this lemma.
- G4-Stokes: the same, applied to each curve.
- The region count of
  [h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md) uses part (1) (its
  input J1) for each of its two curves.
- **What it does not give:** a disc, an area, a collar, or a Schoenflies homeomorphism. Those need
  Schoenflies, which is not used. It does not need the graph-separation route, which handles the
  graph subcase by a different, elementary argument.

## Sorries, joins and checks

- **Sorries in the program:** five named steps, all topological facts chemlean cannot express, none a
  hidden gap in the argument above:
  1. **the lifting lemmas (Lemma L)** — path lifting, uniqueness of lifts, homotopy lifting for
     `q : R -> S^1`; proved above from F0-F5 (uniform continuity on the compact `[0,1]`, local
     sections over evenly covered arcs, the pasting lemma), with path lifting, uniqueness and
     homotopy lifting all written out (the homotopy lifting cell by cell at L(3));
  2. **the winding facts (Lemma A)** — proved in full above from Lemma L;
  3. **the reduced Mayer–Vietoris primitive (`B0`)** — the leaf's single imported input, reproduced
     in-repo (no read join) in
     [h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md) and verified here;
  4. **the Jordan facts (Lemma J)** — supplied in-repo from `B0` by the same sibling (Proposition J
     and Proposition A at `k = 1`); not expressible in chemlean;
  5. **the count and frontier consequences (parts (1) and (3))** — from Lemma J and the puncture
     lemma; not expressible in chemlean.
- **Proof of record:** this file together with the in-repo reproduction of `B0`. The program checks
  only the scalar arithmetic of the degree, the end inequalities and the count; it proves nothing of
  the topology.
- **Joins by reading: none.** The Jordan facts are the in-repo Lemma J; the covering lifting and
  winding facts are proved here; `B0` is an in-repo reproduced primitive. The previous pass's
  read-only join (Hatcher 2B.1) is gone; the read of Hatcher 1.30/1.34 remains removed by Lemma L.
- **Checks (this pass).** `uv run chemlean
  three_bodies/leaves/h4-k8-topology-essential-circle-separation-read.chem.py` prints exactly
  `three_bodies/leaves/h4-k8-topology-essential-circle-separation-read.chem.py: not finished (10
  theorems; resting 5 on sorry, 4 on assumptions)`. `uv run chemlean --sorries` on the same file
  lists the five `sorry` steps: `the_covering_space_lifting_theorems`, `winding_number_facts`,
  `reduced_mayer_vietoris_sequence`, `jordan_facts_supplied_in_repo`, and
  `the_count_and_the_frontier_consequences`. The four theorems "resting on assumptions" are the two
  degree statements, `the_two_end_halflines_are_disjoint`, and the count
  `rank_one_gives_two_components` (`c - 1 = 1 ⇒ c = 2`); the tenth,
  `the_winding_number_about_zero_is_the_degree`, is proved outright. `uv run ruff check` prints
  `All checks passed!` and `uv run ruff format --check` prints `1 file already formatted`.
  `general_theorem.chem.py` was not run: this leaf touches no file it uses.
- **Strict closure: not claimed.** Parts (1) and the `C ⊆ Fr` half of (3) rest on the imported
  primitive `B0`, which is reproduced in-repo and verified here but not re-derived inside this file;
  and no independent second agent has re-checked this file. It is offered honestly as
  **proved-conditional**, conditional on `B0` alone.
