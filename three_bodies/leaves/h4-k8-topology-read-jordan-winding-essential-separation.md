# h4-k8-topology-read-jordan-winding-essential-separation: an essential circle in the cylinder separates it, from read proofs

Escalation leaf of K8 (topology), branch H4, kind textbook (tractability 3/5). It is
the source-complete escalation of
[r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md):
the three facts that leaf left as "read for the statement" — the Jordan curve
theorem (Hatcher **2B.1(b)**), the connectedness of the complement of an arc
(Hatcher **2B.1(a)**), and the three winding-number facts — are now handled as
follows. The three **winding facts are proved here** from the covering-space lifting
theorems (Hatcher 1.30–1.34), with no topology assumed. The two **2B.1 facts are
read as a proof**, not only a statement: the proof of 2B.1(a) and 2B.1(b) (induction
on `k`, Mayer–Vietoris, compactness) is read in full for this leaf. Program:
[h4-k8-topology-read-jordan-winding-essential-separation.chem.py](h4-k8-topology-read-jordan-winding-essential-separation.chem.py).

It serves the same consumers as the r3 leaf: `r2-g3-annulus-embedding-extends`
step 1 (its J1 and J4), `h43` T(ii) and `h42` T, and G4-Stokes.

**Verdict: proved-conditional.** The statement is true as written, and a little
stronger: `d != 0` is enough. Every step is shown in words. The condition is exactly
**Hatcher Proposition 2B.1**, whose proof was read (it rests on the Mayer–Vietoris
sequence for singular homology and reduced-homology functoriality, which were read
inside that proof but are **not reproduced here** — that is the one join by reading).
Everything else, in particular all three winding facts and the frontier argument, is
proved below. No Schoenflies, no Thomassen, no invariance of domain, and no
smooth-Jordan route is used or needed. Strict closure is not claimed (see the last
section: no independent second-agent check was run, and 2B.1 is cited and not
rederived).

## Sources, read status, joins

- **Hatcher, *Algebraic Topology*, Section 2.B, Proposition 2B.1(a),(b) — proof
  READ in full for this leaf.** The source is the chapter-2 PDF
  (`pi.math.cornell.edu/~hatcher/AT/ATch2.pdf`), fetched, its text extracted with
  `pdftotext`, and read: the proposition statement, the paragraph after it that
  gives the Jordan curve theorem as the special case, and the complete proof. The
  proof is by induction on `k`: part (a) replaces `D^k` by the cube `I^k`, splits
  `I^k = I^{k-1}x[0,1/2] u I^{k-1}x[1/2,1]`, and uses the Mayer–Vietoris sequence
  plus a nested-intervals compactness argument; part (b) writes `S^k = D^k_+ u
  D^k_-` with `D^k_+ n D^k_- = S^{k-1}` and gets
  `H~_i(S^n - h(S^k)) = H~_{i+1}(S^n - h(S^{k-1}))` from part (a) and
  Mayer–Vietoris. Its raw inputs (the Mayer–Vietoris long exact sequence for
  singular homology, and functoriality of reduced homology) are read as part of the
  proof but are **not reproduced here**: this is the one **join by reading**.
- **Hatcher, Section 1.3 — READ.** Proposition 1.30 (covering homotopy property,
  and the path-lifting property as the case `Y` a point), 1.31 (injectivity of
  `p_*`), 1.33 (lifting criterion), 1.34 (unique lifting). Source: the chapter-1
  PDF (`ATch1.pdf`), fetched, extracted, read. Used only for the winding facts.
- **Not read, not used.** Thomassen, *The Jordan–Schoenflies theorem and the
  classification of surfaces* (Amer. Math. Monthly 99 (1992)) is named in the task;
  **not read and not used**. Invariance of domain (Hatcher 2B.3), Schoenflies
  (2B.1's remark that all `S^1 ⊂ S^2` are equivalent), the smooth-Jordan route, and
  the `C^1` collar are **not needed** and not used.
- **Leaves read for this leaf.** r3-k8-topology-essential-jordan-separates-cylinder
  (in full, the leaf being upgraded); r3-k8-topology-graph-separation (in full);
  h4-k8-topology-elementary-graph-separation (in full); H-ROUND3.md section k8;
  LEAF_B.md sections H/H6/H7; the headers of the other r3-k8 and h4-k8 siblings.
- A float run is a guess and not a proof; none is used.
- **Joins by reading:** (i) Hatcher 2B.1(a),(b), proof read, machine not reproduced;
  (ii) within it, the Mayer–Vietoris sequence and reduced-homology functoriality,
  read; (iii) the covering-space lifting theorems 1.30–1.34, read (proofs are short
  and were read). No other step is on the word of a text.

## Foundation (F) — used, elementary, not a "read theorem"

- **F0.** `R` has its usual topology; `X x Y` the product topology; `S^1 = R/Z`
  with the quotient metric `d(x+Z, y+Z) = min_{n in Z} |x - y - n|`, and
  `pi : R -> S^1` continuous (Lipschitz, factor 1).
- **F1.** Order completeness of `R`: a nonempty subset that is bounded above has a
  least upper bound. Gives the extreme-value theorem on `[a,b]` by bisection, hence
  `J0 = min j|C`, `J1 = max j|C` below.
- **F2.** The plane `Cx = R^2` as a topological space; open subsets of `R^2` are
  locally path-connected, so their connected subsets are path-connected and
  components are open.
- **F3.** `q : R -> S^1`, `q(s) = e^{2 pi i s}`, is a covering map (the standard
  one). Its lifting theory (F3 = the object of Hatcher 1.30) is used in Lemma A.
- **F4.** The one-point compactification: `S := Cx u {inf}` is a compact Hausdorff
  space homeomorphic to `S^2`; `Cx = S \ {inf}` and `A := Cx \ {0} = S \ {0, inf}`.
  This is the standard homeomorphism `S ≅ S^2`; only its connectivity/compactness
  consequences are used.
- Elementary local facts: a disk minus a point is path-connected; an open disk is
  convex, hence contractible, hence simply connected.

## Lemma A (the three winding facts; proved here from lifting)

**Degree.** For a loop `f : S^1 -> S^1` (continuous), fix `s0` with `q(s0) = f(0)`.
By the path-lifting property (Hatcher 1.30, `Y` a point) there is a unique lift
`f~ : [0,1] -> R` with `q o f~ = f`, `f~(0) = s0`. Since `f(1) = f(0)`, `f~(1)` lies
in `q^-1(f(1)) = s0 + Z`. Define `deg(f) := f~(1) - f~(0) in Z`. It is independent
of `s0`: another lift is `f~ + k`, `k in Z` (unique lifting, Hatcher 1.34), giving
the same difference.

**Homotopy invariance.** If `f_t`, `t in [0,1]`, is a homotopy of loops (through
maps `S^1 -> S^1`), lift it by the covering homotopy property (Hatcher 1.30) to
`f~_t : [0,1] -> R` with `f~_t(0) = s0`. Then `t -> f~_t(1)` is a continuous path in
`q^-1(f_0(1)) = s0 + Z`, a discrete set, hence constant; so `deg(f_t)` is constant.
(For a free homotopy, `f_0(1)` and `f_1(1)` may differ, but conjugate loops have
one degree, since `pi_1(S^1) ≅ Z` is abelian; we only use based homotopies below.)

**Definition.** For a loop `gamma : S^1 -> Cx` and `w in Cx \ gamma`, put
`gamma_w := (gamma - w)/|gamma - w| : S^1 -> S^1` (continuous, since
`gamma(t) != w` for all `t`). Define the **winding number** `n(gamma, w) :=
deg(gamma_w) in Z`.

**Lemma A.** Let `gamma : S^1 -> Cx` be a loop.

  (a) If `w, w'` lie in the same connected subset of `Cx \ gamma`, then
      `n(gamma, w) = n(gamma, w')`. In particular `n(gamma, .)` is locally constant
      on `Cx \ gamma`.
  (b) If `|w| > R := max_t |gamma(t)|`, then `n(gamma, w) = 0`.
  (c) If `gamma(t) = exp(a(t) + i b(t))` with `a, b : [0,1] -> R` continuous and
      `gamma(0) = gamma(1)`, then `n(gamma, 0) = (b(1) - b(0)) / (2 pi)`.

*Proof.*

(a) `Cx \ gamma` is open in `R^2`, hence locally path-connected (F2); a connected
subset of it is path-connected (F2). So it suffices to join `w` to `w'` by a path
`w_s`, `s in [0,1]`, in `Cx \ gamma`. Then `H(t,s) := (gamma(t) - w_s)/|gamma(t) -
w_s|` is continuous on `S^1 x [0,1]`: the denominator is bounded below by
`mu := min_{(t,s)} |gamma(t) - w_s| > 0` (the min exists, over a compact set, and is
positive because `gamma(t) != w_s` for every `(t,s)`). `H` is a homotopy of loops,
so `deg(gamma_w) = deg(gamma_{w'})` by homotopy invariance.

(b) `|w| > R` gives, for every `t`, `gamma(t) in D(0,R) ⊂ D(0,|w|)`, so
`gamma(t) - w in D(-w, R) ⊂ D(-w, |w|)`. The open disk `D(-w, |w|)` is convex and
does not contain `0` (its boundary passes through `0`: `|0 - (-w)| = |w|`). Hence
the loop `gamma - w` is null-homotopic **inside** `D(-w,|w|) ⊂ Cx \ {0}`: any
straight-line homotopy to the constant `gamma(0) - w` stays in the convex set and
avoids `0`. Normalizing (`z -> z/|z|`, continuous on `Cx \ {0}`) turns this into a
homotopy in `S^1` from `gamma_w` to a constant loop. A constant loop has degree `0`,
and degree is homotopy-invariant, so `n(gamma, w) = 0`.

(c) Put `b~ := b / (2 pi)`. Then `q(b~(t)) = e^{2 pi i b~(t)} = e^{i b(t)}`, and
`gamma(t)/|gamma(t)| = e^{i b(t)}` because `|gamma(t)| = e^{a(t)}`. So
`gamma_0(t) = (gamma(t))/|gamma(t)| = q(b~(t))`, i.e. `b~` is a lift of the loop
`gamma_0`. By the definition of degree, `n(gamma, 0) = deg(gamma_0) =
b~(1) - b~(0) = (b(1) - b(0))/(2 pi)`. QED.

(All three uses of "degree" go through the lifting definition above, so Lemma A
rests only on the covering-space lifting facts F3 (Hatcher 1.30, 1.34) — no
integration, no winding-number formula is assumed.)

## Lemma B (Hatcher 2B.1; statement, proof read)

**Hatcher 2B.1.** (a) For an embedding `h : D^k -> S^n`, `H~_i(S^n - h(D^k)) = 0`
for all `i`. (b) For an embedding `h : S^k -> S^n` with `k < n`, `H~_i(S^n - h(S^k))`
is `Z` for `i = n - k - 1` and `0` otherwise.

Hatcher's own remark after it: *as a special case of (b) we have the Jordan curve
theorem: a subspace of `S^2` homeomorphic to `S^1` separates `S^2` into two
complementary components — equivalently path-components, since open subsets of `S^n`
are locally path-connected.*

**Consequences used** (with `n = 2`).

- **C1 (Jordan separation, `k = 1`).** For an embedded circle `h : S^1 -> S^2`,
  `H~_0(S^2 - h(S^1)) = Z`. For a nonempty space `X`, `H~_0(X) = Z^{c-1}` with `c`
  the number of path-components, so `c = 2`: `S^2 - h(S^1)` has exactly two
  path-components, hence exactly two components (F2: it is open in `S^2`, hence
  locally path-connected, so path-components = components). Both components are
  nonempty and open.
- **C2 (arc complement, `k = 1`, `i = 0`).** `D^1 ≅ [0,1]`; for an embedded arc
  `h : D^1 -> S^2`, `H~_0(S^2 - h(D^1)) = 0`, so `S^2 - h(D^1)` has exactly **one**
  path-component, i.e. is connected.
- **C3 (both).** The two components of C1 each have the reduced homology of a point
  (`H~_* = 0`), but they are **not** asserted to be homeomorphic to disks. Nothing
  here uses Schoenflies.

*Proof status.* The proof of 2B.1 was read in full (see Sources). It is **not
reproduced** here; the Mayer–Vietoris sequence for singular homology and
reduced-homology functoriality are its inputs. This is the leaf's one join by
reading.

## Lemma C (puncture lemma; proved here)

Let `M` be a surface (a space locally homeomorphic to `R^2`), `W ⊂ M` open and
connected, and `q in W`. Then `W \ {q}` is connected.

*Proof.* Pick a coordinate chart about `q` and shrink it to a closed disk whose open
interior `Delta` lies in `W`; so `Delta ≅ D^2` (open unit disk), `q in Delta ⊂ W`.
`Delta \ {q}` is a punctured disk, which is path-connected (elementary: it is
homeomorphic to an open annulus, and any two of its points are joined by a path that
avoids `q`). Suppose `W \ {q} = P u Q` with `P, Q` disjoint, nonempty, open in
`W \ {q}`. `Delta \ {q}` is connected, so it lies in one of them, say `P`. Then
`P u {q} = P u Delta` is open in `M` (union of two open sets; note
`Delta \ {q} ⊂ P`), while `Q` is open in `M` (as an open subset of the open
`W \ {q} ⊂ W`). They are disjoint, nonempty, and cover `W`, contradicting the
connectedness of `W`. QED.

## Statement

`A = R x S^1`, `S^1 = R/Z`, coordinates `(j, lambda)`. Let `C ⊂ A` be a subset and
`phi : S^1 -> C` a homeomorphism, `phi(t) = (j(t), lambda(t))`. Let `d` be the
degree of `lambda o phi : S^1 -> S^1`. Assume `d != 0` (the task assumes `d = ±1`,
which implies this). Put `J0 = min_t j(t)`, `J1 = max_t j(t)` (they exist: `C` is
compact, `j` is continuous). Then:

1. `A \ C` has exactly two components, `U_lo` and `U_hi`.
2. `{j > J1} ⊂ U_hi` and `{j < J0} ⊂ U_lo`.
3. `C` is the frontier in `A` of each of `U_lo`, `U_hi`.

Remarks. The degree is for one parametrisation; another is `phi o beta`, `beta` a
homeomorphism of `S^1`, of degree `±1`, so `|d|` is independent of `phi` — and only
`d != 0` is used, which does not depend on the choice or orientation. "Not
null-homotopic" is `d != 0`, which suffices; "generates `pi_1(A) = Z`" is `|d| = 1`.
The converse (degree 0 ⟹ the two ends on one side) is not claimed. The set
`{j < J0}` lies in `U_lo` but is in general smaller than it.

## Proof

**Step 1. Coordinates; the two end discs.** `z = exp(j + 2 pi i lambda)` is a
homeomorphism `A -> Cx \ {0}`; write `Cx` for the plane of complex numbers. So
`A = Cx \ {0}` and `A = S \ {0, inf}` (F4). For a real `t`, `{j > t} = {|z| >
e^t}` and `{j < t} = {0 < |z| < e^t}`. Hence `H_t := {j > t} u {inf}` is an open
disc about `inf` (its image under `z -> 1/z` is an open disk about `0`) and
`L_t := {j < t} u {0}` is an open disk about `0`. Both are connected (convex/open
disks). The curve `C` is compact (continuous image of the compact `S^1`), misses `0`
and `inf` (it lies in `A`), and misses `H_{J1}` and `L_{J0}`, since every point of
`C` has `J0 <= j(t) <= J1`.

**Step 2. Two components of `S \ C`.** `C ≅ S^1`, so by C1, `S \ C` has exactly two
components `W_1`, `W_2`, both open and nonempty. The point `inf` is in exactly one;
call it `W_inf` and the other `W_other`.

**Step 3. The winding number at `0` and near `inf`.** View `phi` as a loop
`gamma : S^1 -> Cx`, `gamma(t) = exp(j(t) + 2 pi i lambda(t))`. Lift `lambda` to
`lambda~ : [0,1] -> R`; then `lambda~(1) - lambda~(0) = d`, and
`gamma(t) = exp(j(t) + 2 pi i lambda~(t))` (the real parts agree and the exponents
agree mod `2 pi i Z`). Apply Lemma A(c) with `a = j`, `b = 2 pi lambda~`:
`n(gamma, 0) = (2 pi lambda~(1) - 2 pi lambda~(0))/(2 pi)
= lambda~(1) - lambda~(0) = d`. Since `d != 0`, `n(gamma, 0) != 0`. By Lemma A(b),
`n(gamma, w) = 0` for every `w` with `|w| > e^{J1}`; in particular on `{j > J1}`
(where `|w| = e^{j} > e^{J1} = max_t |gamma(t)|`, since `|gamma(t)| = e^{j(t)} <=
e^{J1}`).

**Step 4. `0` and `inf` lie in different components.** `W_inf` is an open connected
subset of the surface `S`; by Lemma C, `W_inf \ {inf}` is connected. It is open in
`Cx` (`W_inf` open in `S`, removed a point `!=`) and lies in `Cx \ gamma` (it misses
`C`, and `inf` is gone). By Lemma A(a), `n(gamma, .)` is constant on the connected
set `W_inf \ {inf}`. Now `H_{J1}` is connected, misses `C`, and contains `inf`, so
`H_{J1} ⊂ W_inf`; hence `{j > J1} = H_{J1} \ {inf}` is a **nonempty** subset of
`W_inf \ {inf}` on which `n(gamma, .) = 0` (Step 3). Therefore `n(gamma, .) = 0` on
all of `W_inf \ {inf}`. If `0 in W_inf`, then `0 in W_inf \ {inf}` (as `0 != inf`),
so `n(gamma, 0) = 0`, contradicting Step 3. Hence `0 not in W_inf`; and `0 not in C`
(Step 1); so `0 in W_other`. Symmetrically, `L_{J0}` is connected, misses `C`, and
contains `0`, so `L_{J0} ⊂ W_other`, and `{j < J0} = L_{J0} \ {0} ⊂
W_other \ {0}`.

**Step 5.** (= Lemma C, proved above; recorded as the "puncture lemma" the r3 leaf
used.)

**Step 6. The two components of `A \ C`.** `A \ C = (S \ {0, inf}) \ C =
(W_inf u W_other) \ {0, inf} = (W_inf \ {inf}) u (W_other \ {0})`, since `inf in
W_inf` and `0 in W_other` (Step 4). Both pieces are open in `A` (they are
`W_i`-minus-a-point, open in `S \ {that point} = A`) and are connected (Lemma C),
and they are disjoint and nonempty. So they are exactly the components of `A \ C`,
which has exactly two: `U_hi := W_inf \ {inf}` and `U_lo := W_other \ {0}`. This is
(1). By Step 4, `{j > J1} ⊂ U_hi` and `{j < J0} ⊂ U_lo`. Both sets are nonempty
(they are half-cylinders), and `U_hi n U_lo = empty`, so exactly one of the two
components contains `{j > J1}` and the other contains `{j < J0}`. This is (2).

**Step 7. The frontier.** Write `Fr` for the frontier in `S`.

*7a. `Fr W ⊂ C` for each component `W` of `S \ C`.* Let `p in Fr W` and suppose
`p not in C`. Then `p in S \ C`, which is open (Step 2), so `p` has an open
neighbourhood `V ⊂ S \ C`; `V` lies in a single component `W'`. But `p in cl(W)`
and `V` is an open neighbourhood of `p`, so `V n W != empty`, giving `W' = W` and
`p in W`; `W` is open, so `p not in Fr W`. Contradiction. Hence `Fr W ⊂ C`.

*7b. `C ⊂ Fr W_1` (and `W_2`).* Let `p in C`. Suppose `p not in Fr W_1`. Since
`W_1` is open and `p not in W_1` (`C n W_1 = empty`), `p not in Fr W_1` means
`p not in cl(W_1)`; so there is an open neighbourhood `N` of `p` in `S` with
`N n W_1 = empty`. `C ≅ S^1` is locally an arc; choose an open arc `I ⊂ C` with
`p in I`, `I ⊂ N`, and `I` small enough that its closure is not all of `C` (so
`C \ I` contains a nondegenerate closed arc). Then `E := C \ I` is a closed arc
(embedded `D^1`) in `S`. By C2, `S \ E` is connected. But
`S \ E = W_1 u W_2 u I` is a disjoint union. `W_1` is open in `S \ E` (as `W_1`
open in `S`). It is also closed in `S \ E`: `cl_S(W_1) = W_1 u Fr W_1 ⊂ W_1 u C`
(7a), so `cl_S(W_1) n (S \ E) ⊂ (W_1 u C) n (S \ E) = W_1 u (C \ E) = W_1 u I`;
and `I n cl_S(W_1) = empty` because `I ⊂ N` and `N` is open with `N n W_1 = empty`.
Hence `cl_{S\E}(W_1) = W_1`. So `W_1` is open and closed in the connected `S \ E`,
nonempty, and not all of `S \ E` (it misses the nonempty `W_2`). Contradiction.
Hence `p in Fr W_1`. Therefore `C ⊂ Fr W_1`, and with 7a, `Fr W_1 = C`;
identically `Fr W_2 = C`.

*7c. Pass to `A`.* `U_lo = W_other \ {0}`; its closure in `S` is
`cl_S(W_other) = W_other u Fr W_other = W_other u C` (7b). Since `A` is closed in
`S`, `cl_A(U_lo) = cl_S(U_lo) n A = (W_other u C) n A = U_lo u C` (as `W_other n A =
W_other \ {0} = U_lo`, `C ⊂ A`, and neither `0` nor `inf` lies in `C`). Hence the
frontier of `U_lo` in `A` is `cl_A(U_lo) \ U_lo = C`. The same computation with
`U_hi = W_inf \ {inf}` gives `Fr_A(U_hi) = C`. This is (3). QED.

## What this gives to the other leaves

- `r2-g3-annulus-embedding-extends` step 1: its facts J1 (two ends on different
  sides) and J4 (frontier) are this lemma with `C = C_a` or `C_b`, `d = ±1` read off
  from the edge loop. Its "`D_a` holds `0`" is `W_other`, "`E_a` holds `inf`" is
  `W_inf`. That leaf also wants the closure of `W_other` to be a **disc**; that is
  Schoenflies and is **not** given here.
- `h43` T(ii) and `h42` `Claim`: for an essential Jordan curve that is not a graph,
  `{j > J1}` and `{j < J0}` lie on different sides. The `h42` curve must be checked
  to be an injective loop of nonzero `lambda`-degree; that is a hypothesis of this
  lemma, not shown here.
- G4-Stokes: the same, applied to each curve.
- **What it does not give:** a disc, an area, a collar, or a Schoenflies
  homeomorphism. Those need Schoenflies (not used). It also does not need — and
  does not use — the graph-separation route of
  [h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md),
  which is the complementary case (`C` a graph over the circle).

## Sorries, joins and checks

- **Sorries in the program:** three, all cited classical facts, none a hidden gap in
  the argument above:
  1. the three winding facts (Lemma A) — proved in full above from Hatcher 1.30/1.34,
     which chemlean cannot express;
  2. Hatcher 2B.1(b) (Jordan separation, Lemma B/C1) — proof read, not reproduced;
  3. Hatcher 2B.1(a) (arc complement, Lemma B/C2) — proof read, not reproduced.
- **Proof of record:** this file. The program checks only the scalar arithmetic of
  the degree and the end inequalities; it proves nothing of the topology.
- **Checks.** `uv run chemlean three_bodies/leaves/h4-k8-topology-read-jordan-winding-essential-separation.chem.py`
  and `--sorries` on it are reported in the handoff with their exact output.
  `general_theorem.chem.py` was not run: this leaf touches no file it uses.
- **Strict closure: not claimed.** Every step above is shown, and the winding facts
  are proved (not merely read). But (i) the cited theorem 2B.1 is used, not
  rederived, and owes to the Mayer–Vietoris machine that is read and not reproduced;
  and (ii) no independent second-agent check of this file was run in this pass.
  Under the repo's rule both keep this node open. It is offered honestly as
  **proved-conditional**, conditional on Hatcher 2B.1 (proof read).
