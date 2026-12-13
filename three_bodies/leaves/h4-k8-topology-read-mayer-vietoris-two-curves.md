# h4-k8-topology-read-mayer-vietoris-two-curves: the reduced Mayer-Vietoris sequence read, and the three-component region

Leaf of [LEAF_B.md](../../LEAF_B.md) (branch H4, closing into K8), kind
textbook (tractability 3/5). Program:
[h4-k8-topology-read-mayer-vietoris-two-curves.chem.py](h4-k8-topology-read-mayer-vietoris-two-curves.chem.py).

It is the source-complete version of
[r3-k8-topology-two-curves-three-components](r3-k8-topology-two-curves-three-components.md).
That leaf proved the same statement but rested on two joins *quoted from
memory*: the reduced Mayer-Vietoris (MV) sequence and the computation
`H_1(S^2) = 0` (its joins J2 and J3). **This leaf reads and verifies both in
Hatcher, chapter 2**, and so discharges J2 and J3. The only remaining input
is the single-curve frontier theorem (J1 of the r3 leaf); it is stated here
and read from its own sources.

It serves the same parents: the "region between two curves is connected and
compact" step of h42 `Claim` step 1, r2-g3-annulus-embedding-extends step 4,
and h43 / G4 (r2-g4-annulus-topology, "missing idea"). It deliberately does
**not** claim that the middle region is an annulus or has a collar; those
need smoothness or Schoenflies and are not part of this lemma.

**Verdict: proved-conditional.** The MV input is now proved (read), so the
count (1) and the short exact sequence `0 -> H~_0(S^2\K) -> Z^2 -> 0` are
shown here. Parts (2) and (3) are shown given the single-curve frontier
theorem J1. J1 is not a bare citation: it is proved in the sibling leaf
[h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md)
(winding facts from Hatcher 1.30-1.34; 2B.1 proof read), whose one join —
Hatcher 2B.1 — rests in turn on the MV sequence that this leaf writes out.
Strict closure is not reached: the chain still passes through Hatcher 2B.1,
read but not machine-checked, and no independent second agent has re-checked
this file.

## 0. Sources, and what was actually read

- **Read this pass**: Hatcher, *Algebraic Topology* (2002), the chapter 2 PDF
  from the author's page (`pi.math.cornell.edu/~hatcher/AT/ATch2.pdf`),
  fetched and its text extracted for this leaf. The passages read in full:
  - §2.1, **Proposition 2.7** and its proof: "If `X` is nonempty and
    path-connected, then `H_0(X) ≈ Z`. Hence for any space `X`, `H_0(X)` is a
    direct sum of `Z`'s, one for each path-component of `X`."
  - §2.1, the **definition of reduced homology** `H~_n(X)` as the homology of
    the augmented chain complex `... -> C_0(X) -ε-> Z -> 0`, and the
    paragraph "Since `ε∂_1 = 0` ... so `H_0(X) ≈ H~_0(X) ⊕ Z`. Obviously
    `H_n(X) ≈ H~_n(X)` for `n > 0`."
  - §2.1, **Proposition 2.21** ("small chains") and its proof (barycentric
    subdivision at four levels, the subdivision operator `S` and the chain
    homotopy `T`, giving `ι : C_n^U(X) ↪ C_n(X)` a chain homotopy
    equivalence).
  - §2.2, the **Mayer-Vietoris sequence**: the statement for `A, B ⊂ X` with
    `X = int A ∪ int B`, the derivation from `C_n(A + B) ⊆ C_n(X)`, the
    short exact sequence `0 -> C_n(A∩B) --φ--> C_n(A) ⊕ C_n(B) --ψ--> C_n(A+B) -> 0`
    with `φ(x) = (x, -x)`, `ψ(x, y) = x + y`, and the resulting long exact
    sequence. Also the sentence "There is also a formally identical
    Mayer-Vietoris sequence for reduced homology groups, obtained by
    augmenting the previous short exact sequence of chain complexes in the
    obvious way."
  - §2.2, **Example 2.46**: for `X = S^n` the hemispheres give isomorphisms
    `H~_i(S^n) ≈ H~_{i-1}(S^{n-1})`.
  - §2.B, **Proposition 2B.1(a), (b)** and their proofs: `H~_i(S^n - h(D^k)) = 0`
    for all `i`, and `H~_i(S^n - h(S^k)) = Z` for `i = n-k-1` and `0`
    otherwise; the paragraph after it ("As a special case of (b) we have the
    Jordan curve theorem: A subspace of `S^2` homeomorphic to `S^1` separates
    `S^2` into two complementary components ..."). Both proofs use the MV
    sequence.
- **The input J1 is supplied by a sibling leaf, not quoted here.** The
  single-curve frontier theorem (Section 6), including its end-separation
  (winding-number) part, is proved in
  [h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md).
  That leaf proves the three winding facts from the covering-space lifting
  theorems (Hatcher 1.30-1.34, read there) and reads the proof of Hatcher
  2B.1(a),(b); its own single join is Hatcher 2B.1 itself (proof read, not
  rederived), whose proof uses the Mayer-Vietoris sequence for singular
  homology. This leaf takes J1 as its input and does not re-prove it, but it
  **does** write out that MV machinery in Sections 2 and 3, which the
  jordan-winding leaf left as a join. So the "quoted from memory" wording of
  the r3 leaf is retired at both ends: the winding facts are proved (in the
  sibling), and the MV and `H_1(S^2)=0` are proved (here).
- **Read from the repo**: LEAF_B.md sections H/H6/H7; H-README.md; H-ROUND2.md;
  H-ROUND3.md section k8; the r3 leaves `r3-k8-topology-two-curves-three-components`,
  `r3-k8-topology-essential-jordan-separates-cylinder`,
  `r3-k8-topology-graph-separation`, `r3-k8-topology-audit-global-extension`;
  the h4 siblings `h4-k8-topology-elementary-graph-separation`,
  `h4-k8-topology-global-barrier-endpoint`,
  `h4-k8-topology-read-jordan-winding-essential-separation`,
  `h4-k8-topology-read-invariance-of-domain`,
  `h4-k8-topology-read-thomassen-schoenflies`, and chemlean's
  `docs/specs/language.md`.
- No float run is used; no number here is a float result.

## 1. Statement

`A = R x S^1`, coordinates `(j, lambda)`. `gamma, delta` are disjoint
Jordan curves (images of injective loops) in `A`, each of non-zero degree
(the task: `+1` or `-1`; the signs may differ). `K = gamma u delta`,
`J0 = min j on K`, `J1 = max j on K`. Then:

1. `A \ K` has exactly three components.
2. One contains `{j < J0}`: call it `U_lo`. One contains `{j > J1}`: `U_hi`.
   The third, `R`, is non-empty, lies in `{J0 <= j <= J1}`, and is relatively
   compact in `A`.
3. `Fr(R) = K`. The frontier of `U_lo` is just one of the two curves, the
   frontier of `U_hi` is the other; after naming, `gamma` is in the closure of
   `U_lo` and `delta` in the closure of `U_hi`, or the reverse. Moreover
   **`delta` is not in the closure of `U_lo`, and `gamma` is not in that of
   `U_hi`.**

The statement is not ill-posed. The only trap: `{j < J0}` is inside `U_lo`
but is usually smaller; and "which curve is the lower one" is not "which has
the smaller `j`", since the curves may interleave in `j`. Here "lower" means
the curve on the frontier of `U_lo`.

## 2. The reduced Mayer-Vietoris sequence (read)

**Theorem (MV, Hatcher §2.2; reduced form).** Let `X` be a space, `A, B ⊆ X`
open (or more generally with `X = int A u int B`), and `A ∩ B` non-empty.
Then there is a long exact sequence

    ... -> H~_n(A ∩ B) --Φ--> H~_n(A) ⊕ H~_n(B) --Ψ--> H~_n(X) --∂--> H~_{n-1}(A ∩ B) -> ... -> H~_0(X) -> 0.

Hatcher states the unreduced sequence with the same shape; the reduced one is
"formally identical ... obtained by augmenting the previous short exact
sequence of chain complexes" (his words, read).

**Derivation (read; Hatcher's own proof).** Let `C_n(A + B) ⊆ C_n(X)` be the
subgroup of `n`-chains that are sums of a chain in `A` and a chain in `B`.
The boundary `∂` preserves `C_n(A + B)`, so these form a subcomplex. The
inclusion `C_n(A + B) ↪ C_n(X)` induces isomorphisms on homology — this is
the content of Proposition 2.21 (small chains): for the cover `{A, B}` of
`X`, the subgroup `C_n^U(X)` of chains whose simplices lie in `A` or in `B`
is exactly `C_n(A + B)`, and `ι : C_n^U(X) ↪ C_n(X)` is a chain homotopy
equivalence, hence a homology isomorphism. (Proposition 2.21 is proved by
barycentric subdivision: a subdivision operator `S` with `∂S = S∂`, chain
homotopic to the identity by a cone construction `T`; read in full.) The
sequence

    0 -> C_n(A ∩ B) --φ--> C_n(A) ⊕ C_n(B) --ψ--> C_n(A + B) -> 0,   φ(x) = (x, -x),  ψ(x, y) = x + y

is short exact: `ker φ = 0` because a chain in `A ∩ B` that is zero in `A`
is the zero chain; `ψφ = 0`; and `x + y = 0` forces `x = -y`, so `x` lies in
both `C_n(A)` and `C_n(B)`, i.e. in `C_n(A ∩ B)`, giving `ker ψ ⊆ im φ`;
exactness at `C_n(A + B)` is the definition of `C_n(A + B)`. The long exact
homology sequence of this short exact sequence of chain complexes is the MV
sequence; replacing `C_n(X)` by `C_n(A+B)` costs nothing on homology, and
augmenting the complexes gives the reduced form. QED (read).

The connecting map `∂ : H~_n(X) -> H~_{n-1}(A ∩ B)` is represented as
follows: a class `α` is represented by a cycle `z`; by barycentric
subdivision (Proposition 2.21) `z = x + y` with `x` a chain in `A`, `y` a
chain in `B`; then `∂x = -∂y`, and `∂α = [∂x]` (read).

## 3. `H_1(S^2) = 0` (read)

**Proposition.** `H~_1(S^2) = 0`; hence `H_1(S^2) = 0` (as `S^2` is
non-empty, `H_1 = H~_1`).

**Proof 1 (punctured spheres; MV).** Let `N, P` be two distinct points,
`U_0 = S^2 \ {N}`, `U_1 = S^2 \ {P}`. Both are open and homeomorphic to `R^2`,
hence contractible, so `H~_i(U_0) = H~_i(U_1) = 0` for all `i`. `U_0 u U_1 = S^2`
and `U_0 ∩ U_1 = S^2 \ {N, P}`, which deformation retracts to `S^1` and is
connected, so `H~_0(U_0 ∩ U_1) = 0`. The reduced MV sequence at `n = 1` reads

    H~_1(U_0) ⊕ H~_1(U_1) -> H~_1(S^2) -> H~_0(U_0 ∩ U_1) -> H~_0(U_0) ⊕ H~_0(U_1),

that is `0 -> H~_1(S^2) -> 0 -> 0`. Exactness forces `H~_1(S^2) = 0`. QED

**Proof 2 (Hatcher Example 2.46; hemispheres).** Write `S^n` as the union of
its northern and southern closed hemispheres `A, B`, with `A ∩ B = S^{n-1}`.
`A` and `B` are contractible, so `H~_i(A) = H~_i(B) = 0`, and the reduced MV
sequence yields isomorphisms `H~_i(S^n) ≈ H~_{i-1}(S^{n-1})` for all `i`
(read). With `n = 2`, `i = 1`: `H~_1(S^2) ≈ H~_0(S^1) = 0`, since `S^1` is
connected. QED

## 4. The count for two curves (MV)

**Setup.** As in the single-curve leaf: `A = S \ {0, inf}` where
`S = C u {inf}` is the Riemann sphere and `z = exp(j + 2 pi i lambda)` is a
homeomorphism of `A` onto `C* = C \ {0}`, so `A = C* ⊂ S`. The sets
`H_t = {j > t} u {inf}` and `L_t = {j < t} u {0}` are open discs about `inf`
and `0`. `K` is compact, misses `0` and `inf`.

**Step A. The MV decomposition.** Put `U = S \ gamma`, `V = S \ delta`. Both
are open. Since `gamma ∩ delta = empty`, `U u V = S`; and
`U ∩ V = S \ K`, which is non-empty. So MV applies with `X = S`.

**Step B. The tail is a short exact sequence.** The reduced MV sequence of
Section 2 at `n = 1`, applied to the cover `S = U u V` (so `U ∩ V = S \ K`), is

    H~_1(S\K) -> H~_1(S\gamma) ⊕ H~_1(S\delta) -> H~_1(S) -> H~_0(S\K) -> H~_0(S\gamma) ⊕ H~_0(S\delta) -> H~_0(S) -> 0.

Substituting `H~_1(S) = 0` (Section 3) and `H~_0(S) = 0` (S is connected, so
its reduced `H~_0` vanishes), the segment

    0 -> H~_0(S\K) --Φ--> H~_0(S\gamma) ⊕ H~_0(S\delta) --Ψ--> 0

is exact. Exactness at `H~_0(S\K)` says `Φ` is injective (`ker Φ = im(0 -> ·) = 0`);
exactness at the middle says `Ψ` is onto (`im Ψ = ker(· -> 0)`); so `Φ` is an
isomorphism. This is the sequence the task names:
`0 -> H~_0(S^2\(gamma u delta)) -> Z^2 -> 0`, with `Z^2 = H~_0(S\gamma) ⊕ H~_0(S\delta)`.

**Step C. Each summand is `Z`.** By the input J1 (single-curve frontier
theorem, Section 6), `S\gamma` has exactly two components (equivalently, by
Hatcher 2B.1(b), read: `H~_0(S - h(S^1)) = Z` for `n = 2, k = 1`). `S\gamma`
is open in the locally path-connected `S`, so its components are its path
components. By Proposition 2.7 (read), `H_0(S\gamma) = Z ⊕ Z`, so
`H~_0(S\gamma) = H_0(S\gamma)/Z = Z`. The same for `delta`. Hence
`H~_0(S\gamma) ⊕ H~_0(S\delta) = Z ⊕ Z = Z^2`, of rank 2.

**Step D. Rank two gives three components.** By Proposition 2.7 and the
definition of reduced homology (both read), for any non-empty space `X`,
`H~_0(X)` is the free abelian group on the set of path components minus one:
`H_0(X) = ⊕_{path components} Z` and `H_0(X) ≈ H~_0(X) ⊕ Z`. `S\K` is open
in `S`, hence locally path connected, so its components are its path
components. `H~_0(S\K) ≈ Z^2` has rank 2, so **`S\K` has exactly
`2 + 1 = 3` components.** (Program: `mayer_vietoris_rank_gives_three_components`,
`rank_two_forces_three_components`.) This is the count the task asks for, now
from the read sequence rather than a quoted one.

## 5. Review of the r3 count, and its one weakness

The r3 leaf reached the same conclusion (`S\K` has three components) by the
identical MV argument, but it wrote (its joins J2, J3) that MV and `H_1(S^2)=0`
were "quoted from memory, not read", and that the number `H_1 = 0` was
unchecked. This leaf removes that weakness: Sections 2 and 3 give the
statement and proof of MV and of `H_1(S^2) = 0`, read in Hatcher. Nothing
else in the r3 count changes. In particular the count uses only that `gamma`
and `delta` are **embedded circles** (Jordan curves); the "essential"
hypothesis is not used in Section 4 — it enters only in Section 6, to place
the two ends.

## 6. Input J1 (the single-curve frontier theorem)

**Statement.** For a Jordan curve `C` in `A` of non-zero degree, `S \ C` has
exactly two components, each with frontier `C` in `S`, and `0` and `inf` lie
in different components. (This is J1 of the r3 two-curves leaf and the
statement of [r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md).)

**Where it is proved.** J1 is the statement of
[r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md),
and it is **proved, with sources, in the sibling leaf
[h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md)**.
There: "`S\C` has exactly two components" is Hatcher 2B.1(b) with
`n = 2, k = 1` (`H~_0 = Z`); "each has frontier `C`" is derived from 2B.1(a)
(`S^2` minus an embedded arc is connected) by the argument I reproduce in
Section 7; and "`0` and `inf` lie in different components" is proved from the
three winding facts, which that leaf proves from the covering-space lifting
theorems (Hatcher 1.30-1.34, read there) — no integration is assumed. That
leaf's own single join is Hatcher 2B.1 itself, whose proof was read but not
rederived; its proof rests on the Mayer-Vietoris sequence, which Sections 2
and 3 of this leaf write out. So the entire chain is: this leaf (Sections 2-4,
7) -> J1 (jordan-winding leaf) -> Hatcher 2B.1 (proof read) -> MV (read here).
No step is on the word of a text seen only quoted.

## 7. Assembly: three components, location, compactness, frontier

Assume J1. This reproduces the r3 leaf's proof, so the leaf is self-contained.

**Step 7.1 (two components of `S\K`, found by hand).** By J1, `S\gamma = P u Q`,
two components, `Fr P = Fr Q = gamma`, with `0` and `inf` separated. `delta`
is connected and misses `gamma`, so `delta` lies in one component; name them
so `delta ⊆ P`. Then `Q` is open, connected, misses `K` (it misses `gamma`,
and `delta ⊆ P`), and its closure in `S` is `Q u gamma`. So `Q` is open and
closed in `S\K`, hence a component of `S\K`, with frontier `gamma`. Likewise
`S\delta = P' u Q'` with `Q'` a component of `S\K` with frontier `delta`, and
`Q ≠ Q'` (their frontiers differ).

**Step 7.2 (`0, inf` separated in `S\K`).** By J1, `0` and `inf` lie in
different components of `S\gamma`. Since `S\K ⊆ S\gamma`, a path in `S\K`
from `0` to `inf` would be a path in `S\gamma` from `0` to `inf`, a
contradiction. So `0` and `inf` lie in different components of `S\K`.

**Step 7.3 (the three components of `A\K`).** By Step 4, `S\K` has exactly
three components. By Step 7.1, `Q` and `Q'` are two of them; call the third
`M` (`k = 3 - 2 = 1`; program `the_third_component_is_what_is_remains`). By
Step 7.2, `0` and `inf` lie in two different components of `S\K`, and neither
is `M` (a point of `M` lies in `S\gamma = P u Q` with `Q` one of the other
two components, so is not in `M`; likewise for `delta`). So
`A\K = (S\K) \ {0, inf}` is the disjoint union of `Q\{0}`, `Q'\{inf}` and
`M`, since neither point is in `M`. Each piece is open in `A`, and connected
by the puncture lemma (a connected open subset of a surface minus a point
stays connected; proved in the essential-jordan leaf, step 5, and reproduced
in the r3 leaf). They are pairwise disjoint. **So `A\K` has exactly three
components.** This is (1).

**Step 7.4 (location; (2)).** Say `0 ∈ Q` and `inf ∈ Q'` (the other case is
the same with names swapped). `L_{J0} = {j < J0} u {0}` is connected, misses
`K`, and holds `0`, so `L_{J0} ⊆ Q`; hence `{j < J0} ⊆ Q \ {0} =: U_lo`.
`H_{J1} = {j > J1} u {inf}` is connected, misses `K`, holds `inf`, so
`H_{J1} ⊆ Q'`; hence `{j > J1} ⊆ Q' \ {inf} =: U_hi`. The third component is
`R := M`. `M` misses `L_{J0}` (in `Q`) and `H_{J1}` (in `Q'`), so every point
of `M` has `J0 <= j <= J1`: `M ⊆ {J0 <= j <= J1}` (program
`the_middle_lies_between_the_two_extreme_levels`). In particular `M` is
non-empty (it is a component). Its closure in `S` is `M u Fr M`, and `Fr M ⊆ K`
(a frontier point outside `K` would lie in a component of `S\K` meeting `M`,
so in `M`, so not be a frontier point). So the closure of `M` lies in the
compact set `{J0 <= j <= J1} u K ⊆ A`, which is compact in `A`: `R` is
relatively compact. This is (2).

**Step 7.5 (frontiers; (3)).** `Fr Q = gamma`, `Fr Q' = delta` (Step 7.1).
The closure of `U_lo = Q\{0}` in `S` is `Q u gamma` (`Q` is open in a surface
and `Q\{0}` is dense in `Q`), so `gamma` is in the closure of `U_lo`, and
`delta` is not (it misses `Q u gamma`). Symmetrically `delta` is in the
closure of `U_hi` and `gamma` is not. For `M`: `Fr M ⊆ K` (Step 7.4). Take
`p ∈ gamma` and suppose `p` is not in the closure of `M`. The set
`S \ (cl Q' u cl M)` is open and holds `p` (as `p ∉ cl Q' = Q' u delta`,
since `p ∈ gamma` is disjoint from `delta` and from `Q'`; and `p ∉ cl M`).
Choose an open neighbourhood `N` of `p` inside it. `N` misses `delta`, `Q'`
and `M`, so `N \ gamma ⊆ S \ (K u Q' u M) = Q`. Hence `N` misses `P`. But
`p ∈ Fr P = gamma` (Step 7.1 / J1), so `N` meets `P`. Contradiction. So
`gamma` is in the closure of `M`; the same with `P'` gives `delta` in the
closure of `M`. Hence `cl M = M u K` and **`Fr M = K`**. In `A` likewise,
since `K ⊆ A` and `M u K` misses `0` and `inf`. That is (3). QED.

**The middle is not asserted to be an annulus.** Nothing above uses
smoothness or Schoenflies; `R` is shown only to be connected, open,
relatively compact, with frontier `K`. Whether `cl R` is an annulus would
need the classification or Schoenflies and is **not** claimed.

## 8. What this gives, and what it does not

- **Gives.** To h42 `Claim` step 1 and r2-g3 step 4: `R` is connected, open
  in `A`, has frontier exactly `K`, lies in `{J0 <= j <= J1}`, and has compact
  closure. To h43 / G4: `cl R = R u K` is a compact connected set with
  interior `R` and boundary `K`. The MV input is now read, so the coarse count
  no longer rests on a from-memory citation.
- **Does not give.** That `cl R` is an annulus, an area, or a collar. That
  needs Schoenflies or the classification. This leaf shows only connectedness,
  compactness and frontier, exactly as the r3 leaf did.
- **The one join.** J1 (Section 6): proved in the sibling leaf
  `h4-k8-topology-read-jordan-winding-essential-separation` (winding facts
  from Hatcher 1.30-1.34; 2B.1 proof read), whose own join is Hatcher 2B.1,
  resting on the MV sequence written out here.

## 9. Sorries, joins and checks

- `uv run chemlean three_bodies/leaves/h4-k8-topology-read-mayer-vietoris-two-curves.chem.py`
  prints exactly:
  `not finished (7 theorems; resting 1 on sorry, 6 on assumptions)`.
  `--sorries` on it lists exactly one named `sorry`, the single-curve frontier
  theorem J1 (Section 6): `single_curve_frontier_theorem`, line 76. The reduced MV
  sequence and `H_1(S^2) = 0` are **not** sorries: they are stated and proved
  in Sections 2 and 3 from Hatcher (read), and chemlean cannot express a
  group or a component, so the check in the program is only the integer count.
- Hand joins: J1 of Section 6 (the single-curve frontier theorem), proved in
  the sibling leaf `h4-k8-topology-read-jordan-winding-essential-separation`
  and not re-derived here. The program names it as its one `sorry`. Its
  winding-number part is proved there (not unread); that leaf's own input is
  Hatcher 2B.1 (proof read).
- No float run is used. No number in this file is a float result.
- `general_theorem.chem.py` was not run for `--sorries`: this leaf edits no
  file it uses.
