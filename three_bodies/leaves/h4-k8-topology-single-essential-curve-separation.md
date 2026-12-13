# h4-k8-topology-single-essential-curve-separation: an essential circle separates the cylinder, its sides are pinned by the ends, and the count is the Jordan theorem

*Leaf of K8 (topology), branch H4, kind textbook (tractability 3/5).* It states and proves the
lemma `h4-k8-topology-single-essential-curve-separation`: an **essential** embedded circle `C` in
the cylinder `A = R x S^1` (nonzero `lambda`-degree) has `A \ C` with exactly two components, the
two ends `{j > J1}`, `{j < J0}` on opposite sides, `C` the frontier of each, and the two sides
pinned by the ends under any homeomorphism of `A` fixing `C`. It supplies `h43` T(ii)-(iv), `h42`
T and G4-Stokes for an invariant circle **not known to be a graph**. Program:
[h4-k8-topology-single-essential-curve-separation.chem.py](h4-k8-topology-single-essential-curve-separation.chem.py).

**What this pass changes.** `B0` (the reduced Mayer-Vietoris sequence) is now **derived in-file** from
Lemma Z (zig-zag), the short exact sequence `0 -> C_*(A n B) -> C_*(A)(+)C_*(B) -> C_*(A+B) -> 0`, and
the small-chains lemma, so the primitives drop below `B0` to three **elementary** in-repo-proved facts:
small chains (Hatcher 2.21), homotopy invariance (Hatcher 2.10), and `H_0` counts path-components
(Hatcher 2.7). The chapter-2 PDF was fetched and read this pass (reduced homology; Props 2.7, 2.8,
Thm 2.10, Prop 2.21; the §2.2 MV derivation pp. 149-150; the full proof of 2B.1 with the Jordan
specialisation pp. 169-170). Hatcher 2B.1 at `n = 2` is derived (Props J1, J2), its dependencies named
(Lemma SP), and the obstruction proved as an equivalence; the **separation and pinning** (Theorem A,
Lemma 2, Corollary 3 — what `h42` and `h43` consume) are unconditional.

**Joins that no program checks** (repo rule, at the top). Below the point-set foundation F and the
covering-space lifting (Lemma L), the leaf rests on exactly **three** named inputs, each elementary
and each proved in-repo: the **small-chains lemma** (Hatcher 2.21), **homotopy invariance** (Hatcher
2.10), and **`H_0` counts path-components** (Hatcher 2.7, giving `H~_0 = Z^{c-1}`) — reproduced in
[h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md) (Lemmas S, HV, H) and
[h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md). Everything else —
Lemma Z, the reduced MV sequence (Prop B0), the sphere facts (Lemma SP), Hatcher 2B.1(a),(b) at
`n = 2` (Props J2, J1), Theorem B and the equivalence — is proved or derived below; **no step rests
on a paper seen only as a statement** (the three inputs are proved in-repo, and their Hatcher proofs
were read this pass). Lemma W, Theorem A, Lemma 2 and Corollary 3 use **none** of the three inputs.

**Verdict: proved-conditional**, on the three elementary in-repo-proved inputs above. The separation
and the pinning (Theorem A, Lemma 2, Corollary 3) are **unconditional**; the count and the frontier
(Theorem B) follow from the three inputs through the derived `B0` and Propositions J1, J2. Strict
closure is **not** claimed (the three inputs are cited, not re-proved here, and no independent second
agent has re-checked this file); the composite — this file plus the in-repo proofs of the three
inputs — is a complete proof from F with no `sorry`, no read-only join and no open reduction.

## Sources, and what was actually read

- **Hatcher, *Algebraic Topology* (2002), chapter 2 — READ this pass.** From the author's page
  (`pi.math.cornell.edu/~hatcher/AT/ATch2.pdf`), fetched and text-extracted (`pdftotext -layout`).
  Passages read: §2.1 the reduced-homology definition (p. 110), Props 2.7, 2.8 with proofs, Thm 2.10
  and Cor 2.11 (homotopy invariance), Prop 2.21 (small chains); §2.2 the Mayer-Vietoris derivation
  from Prop 2.21 with the short exact sequence, the boundary map and the reduced form by augmentation
  (pp. 149-150), and Example 2.46; §2.B Prop 2B.1(a),(b) with its **complete proof** (induction on
  `k`; the cube split; the nested-interval compactness contradiction; the hemispheres) and the Jordan
  paragraph (pp. 169-170).
- **Read from the repo:**
  [h4-k8-topology-sphere-jordan-read](h4-k8-topology-sphere-jordan-read.md) (Lemmas S, Z, F, HV, M, P,
  H, SP, Props A, B); [h4-k8-topology-mayer-vietoris-read](h4-k8-topology-mayer-vietoris-read.md);
  [h4-k8-topology-essential-circle-separation-read](h4-k8-topology-essential-circle-separation-read.md)
  (Lemmas L, A, S, C, E); r3-k8-topology-essential-jordan-separates-cylinder; CORE-H-k8-topology;
  LEAF_B.md §H/H6/H7; H-README.md; H-ROUND2.md; chemlean `docs/specs/language.md`.
- **Not read, not used.** Thomassen (1992), Schoenflies, invariance of domain (Hatcher 2B.3), the
  smooth-Jordan mod-2 route, Alexander duality, the `C^1` collar: named, **none read, none used**; no
  disc, area or collar is produced. A float run is a guess, not a proof; none is used.

## Foundation (F), used and elementary

- **F0.** `R` has its usual topology; `X x Y` the product topology; `S^1 = R/Z` with quotient metric
  `d(x+Z, y+Z) = min_{n in Z}|x-y-n| in [0,1/2]`, and `q : R -> S^1`, `q(s) = s + Z`, onto and
  1-Lipschitz. Write `e^{2 pi i s}` for `s + Z` when complex arithmetic is wanted.
- **F1.** Order completeness of `R`; a continuous image of a compact space is compact; a continuous
  real map on a compact metric space is uniformly continuous and attains its extrema; every open
  cover of a compact metric space has a Lebesgue number; a compact subset of an increasing union of
  open sets lies in one member.
- **F2.** `Cx = R^2`; open subsets of `R^2` (and of `S^2`) are locally path-connected, so their
  connected subsets are their path-components and their components are open; a continuous image of a
  connected set is connected; a connected subset of `R` is an interval.
- **F3.** `z = exp(j + 2 pi i lambda)` is a homeomorphism `A = R x S^1 -> C* = Cx \ {0}`; and
  `S := Cx u {inf}` (one-point compactification) is compact Hausdorff `≅ S^2`, with `A = S \ {0, inf}`.
  `{j > t} = {|z| > e^t}`, `{j < t} = {0 < |z| < e^t}`; `S^2 - {pt} ≅ R^2` (stereographic) and
  `S^2 - {two points} ≅ S^1 x R`. An open disk is convex, hence contractible and simply connected; a
  punctured disk is path-connected.
- **F4.** A homeomorphism is proper: `K` compact gives `F^{-1}(K)` compact. A compact subset of `R`
  is bounded.

## Lemma L (covering-space lifting; point-set, proved in-repo)

For the covering `q : R -> S^1`: (1) **path lifting** — for continuous `gamma : [0,1] -> S^1` and
`u_0 in R` with `q(u_0) = gamma(0)` there is a continuous lift `gamma~` with `q o gamma~ = gamma`,
`gamma~(0) = u_0`; (2) **uniqueness** — two lifts differ by a constant integer; (3) **homotopy
lifting** — a continuous `H : [0,1]^2 -> S^1` lifts, matching a prescribed value at `(0,0)`. This
is Hatcher Props 1.30, 1.34 for the standard covering. It is **proved in full** (uniform continuity
on the compact square, local sections over evenly covered arcs, the pasting lemma) in
[h4-k8-topology-essential-circle-separation-read](h4-k8-topology-essential-circle-separation-read.md)
Lemma L, which I read. It uses only F0-F2. (chemlean cannot state a lift, a loop or a homotopy, so
it is a program `sorry` while the proof of record is the words.)

## Lemma W (the three winding facts; proved from Lemma L)

**Degree.** For a loop `f : S^1 -> S^1`, fix `u_0` with `q(u_0) = f(0)`. By Lemma L(1) there is a
unique lift `f~ : [0,1] -> R` with `f~(0) = u_0`; since `f(1) = f(0)`, `f~(1) in u_0 + Z`. Put
`deg(f) := f~(1) - f~(0) in Z`. Another base lift is `f~ + k` (Lemma L(2)), giving the same
difference.

**Free-homotopy invariance.** Let `H : S^1 x [0,1] -> S^1` be a homotopy of loops (no basepoint
condition). `Q : R x [0,1] -> S^1 x [0,1]`, `Q(x,s) = (q(x), s)`, is a covering and `R x [0,1]` is
contractible, so by the lifting criterion `H o Q` lifts to `H~ : R x [0,1] -> R` (Lemma L(3), whose
statement applies to any simply connected domain). For fixed `s`, `x -> H~(x,s)` lifts the loop
`x -> H(q(x),s)`, and `x -> H~(x+1,s) - H~(x,s)` is continuous in `(x,s)` and `Z`-valued, hence
locally constant and (on the connected `R x [0,1]`) constant; so `deg(H(.,s)) = H~(1,s) - H~(0,s)`
is independent of `s`.

**Winding number.** For a loop `gamma : S^1 -> Cx` and `w in Cx \ gamma`, put
`gamma_w := (gamma - w)/|gamma - w| : S^1 -> S^1` and `n(gamma, w) := deg(gamma_w) in Z`.

**Lemma W.** For a loop `gamma : S^1 -> Cx`:

(a) if `w, w'` lie in the same connected subset of `Cx \ gamma`, then `n(gamma, w) = n(gamma, w')`;
(b) if `|w| > R := max_t |gamma(t)|` then `n(gamma, w) = 0`;
(c) if `gamma(t) = exp(a(t) + i b(t))`, `a, b : [0,1] -> R` continuous with `gamma(0) = gamma(1)`,
    then `n(gamma, 0) = (b(1) - b(0)) / (2 pi)`.

*Proof.* (a) `Cx \ gamma` is open, hence locally path-connected (F2); a connected subset is
path-connected. Join `w` to `w'` by a path `w_s` in `Cx \ gamma`. Then
`H(t,s) := (gamma(t) - w_s)/|gamma(t) - w_s|` is continuous on `S^1 x [0,1]` (the denominator is at
least `mu := min_{(t,s)}|gamma(t) - w_s| > 0`, a positive minimum over a compact set), a free
homotopy of loops, so `deg(gamma_w) = deg(gamma_{w'})` by free-homotopy invariance.
(b) `gamma(t) ∈ D(0,R) ⊂ D(0,|w|)`, so `gamma(t) - w ∈ D(-w,R) ⊂ D(-w,|w|)`. The open disk
`D(-w,|w|)` is convex and does not contain `0` (its boundary passes through `0`); the straight-line
homotopy to a constant stays in it and avoids `0`, so after normalising `gamma_w` is freely
homotopic to a constant, of degree `0`.
(c) Put `b~ := b/(2 pi)`. Since `|gamma(t)| = e^{a(t)}`, `gamma(t)/|gamma(t)| = e^{i b(t)} =
q(b~(t))`, so `b~` lifts the loop `gamma_0 = gamma/|gamma|` and `n(gamma,0) = b~(1) - b~(0) =
(b(1) - b(0))/(2 pi)`. QED.

All three go through the lifting definition of degree; no integration and no homology are used.

## Theorem A (unconditional): the ends are separated

`A = R x S^1`, coordinates `(j, lambda)`, `S^1 = R/Z`. Let `C ⊂ A` and let `phi : S^1 -> C` be a
homeomorphism with `phi(t) = (j(t), lambda(t))`. Let `d` be the degree of `lambda o phi`. Assume
`d != 0` (the task assumes `d = ±1`, which implies this). Put `J0 = min_t j(t)`, `J1 = max_t j(t)`
(F1).

**Theorem A.** The sets `{j > J1}` and `{j < J0}` lie in **different** components of `A \ C`;
equivalently, no path in `A \ C` joins the two ends of the cylinder.

*Proof.* View `phi` as a loop `gamma : S^1 -> Cx`, `gamma(t) = exp(j(t) + 2 pi i lambda(t))`. Lift
`lambda` to `lambda~ : [0,1] -> R` with `lambda~(1) - lambda~(0) = d`; then
`gamma(t) = exp(j(t) + 2 pi i lambda~(t))` (exponents agree mod `2 pi i Z`) and `gamma(0) = gamma(1)`
(as `phi(0) = phi(1)`). By Lemma W(c) with `a = j`, `b = 2 pi lambda~`:

    n(gamma, 0) = (2 pi lambda~(1) - 2 pi lambda~(0)) / (2 pi) = lambda~(1) - lambda~(0) = d != 0.

By Lemma W(a), `n(gamma, .)` is constant on every connected subset of `Cx \ gamma`. Now
`L := {j < J0} u {0} = {|z| < e^{J0}}` is an open disk, connected, and `L ∩ gamma = empty` because
every point of `gamma` has `j >= J0` (as `J0 = min j` on `C = gamma`); so `L ⊆ Cx \ gamma` and
`n(gamma, .) = n(gamma, 0) = d != 0` on `L`, in particular on `{j < J0}`. Also for `x ∈ Cx` with
`j(x) > J1` we have `|x| = e^{j(x)} > e^{J1} = max_t |gamma(t)|`, so Lemma W(b) gives
`n(gamma, x) = 0`; thus `n(gamma, .) = 0` on the connected set `{j > J1}`.

Now `A \ C ⊆ Cx \ gamma` (indeed `A \ C = Cx \ ({0} u gamma)`), and `n(gamma, .)` is locally constant
on `Cx \ gamma`, hence continuous on `A \ C`. Suppose a path `p : [0,1] -> A \ C` joined
`p(0) ∈ {j > J1}` to `p(1) ∈ {j < J0}`. Then `n(gamma, p(.)) : [0,1] -> Z` is continuous and `[0,1]`
connected, so constant; but `n(gamma, p(0)) = 0 != d = n(gamma, p(1))`. Contradiction. So no path in
`A \ C` joins the two ends; and `A \ C` is open in the surface `A`, hence locally path-connected
(F2), so its components are its path-components. Hence `{j > J1}` and `{j < J0}` lie in different
components. QED.

Theorem A uses **no Jordan theorem, no Mayer-Vietoris, no Schoenflies** — only Lemma L, Lemma W and
F0-F4. This is the part of the lemma that `h42` and `h43` actually use.

## Lemma 2 (the two ends of `A`: dichotomy and permutation; proved)

Let `F : A -> A` be a homeomorphism. Write

    (P)   for every c there is c'  with  F({j > c'}) ⊆ {j > c}     (F preserves the + end),
    (E)   for every c there is c'  with  F({j > c'}) ⊆ {j < c}     (F sends the + end to the - end),
    (P')  for every c there is c'  with  F({j < c'}) ⊆ {j < c}     (F preserves the - end),
    (E')  for every c there is c'  with  F({j < c'}) ⊆ {j > c}     (F sends the - end to the + end).

**Lemma 2.** (i) Exactly one of `(P)`, `(E)` holds, and exactly one of `(P')`, `(E')` holds.
(ii) `(P) <=> (P')` and `(E) <=> (E')`. Hence `F` either preserves both ends or exchanges both.

*Proof.* **(i), at most one of `(P)`,`(E)`.** If both, take `c = 0`: `(P)` gives `c'_0` and `(E)`
gives `c''_0`; with `c' := max(c'_0, c''_0)`, `F({j > c'}) ⊆ {j > 0} ∩ {j < 0} = empty`, but
`{j > c'}` is nonempty and `F` is injective — contradiction.

**(i), at least one of `(P)`,`(E)`.** Suppose `not (P)` and `not (E)`. Then there are `M_2` (from
`not (P)`) and `M_1` (from `not (E)`) such that, for **every** `c'`, the connected set
`W_{c'} := F({j > c'})` meets `{j <= M_2}` and meets `{j >= M_1}`. Put `a := min(M_1, M_2)`,
`b := max(M_1, M_2)`. `W_{c'}` is the continuous image of the connected `{j > c'}` (F2), so
`j(W_{c'})` is an interval; it contains a value `v <= b` and a value `w >= a`, hence a point of `[a,b]`
(if `v >= a` then `v in [a,b]`; if `v < a` then either `w <= b` and `w in [a,b]`, or `w > b` and the
interval contains `[a,b]`). So `W_{c'}` meets the compact strip
`K_0 := {a <= j <= b}`. Then `{j > c'}` meets `F^{-1}(K_0)`, a **compact** set (F4). Take
`c'_m -> +inf` and `x_m ∈ {j > c'_m} ∩ F^{-1}(K_0)`; by compactness a subsequence `x_{m_k} -> x* ∈
F^{-1}(K_0)`, and continuity of `j` gives `j(x_{m_k}) -> j(x*)`, a real number — but
`j(x_{m_k}) > c'_{m_k} -> +inf`. Contradiction. So `(P)` or `(E)` holds.

**(i) for the `-` end.** The same two arguments with `{j < c'}` in place of `{j > c'}` give exactly
one of `(P')`, `(E')`.

**(ii), `(P) => (P')`.** Suppose `(P)` holds and `(P')` fails; by (i) at the `-` end, `(E')` holds.
Apply `(P)` and `(E')` both at `c = 0`: there are `C_P` with `F({j > C_P}) ⊆ {j > 0}` and `C_E`
with `F({j < C_E}) ⊆ {j > 0}`. Take `y_m = (-m, 0)`, so `j(y_m) -> -inf`; put `x_m := F^{-1}(y_m)`.
For large `m`, `j(y_m) < 0`: if `j(x_m) > C_P` then `(P)` gives `j(y_m) > 0`, so `j(x_m) <= C_P`;
if `j(x_m) < C_E` then `(E')` gives `j(y_m) > 0`, so `j(x_m) >= C_E`. Thus `x_m` lies in the compact
strip `{C_E <= j <= C_P}`; a subsequence `x_{m_k} -> x*`, and continuity gives `y_{m_k} = F(x_{m_k})
-> F(x*) in A`, contradicting `j(y_{m_k}) -> -inf`. Hence `(P')` cannot fail. Flipping `j -> -j`
(which swaps `(P) ~ (P')` and `(E) ~ (E')`) gives `(E) => (E')` by the same argument. With (i),
`(P) <=> (P')` and `(E) <=> (E')`. QED.

Lemma 2 uses no Jordan theorem and no Mayer-Vietoris — only continuity, connectedness, compactness
and properness (F0-F4).

## Corollary 3 (unconditional): the ends pin the two sides

Let `F : A -> A` be a homeomorphism with `F(C) = C`. Write `U_hi` for the component of `A \ C`
containing `{j > J1}` and `U_lo` for the component containing `{j < J0}` (they are distinct by
Theorem A). Then:

(a) if `F` is upper-end preserving `(P)`, then `F(U_hi) = U_hi` and `F(U_lo) = U_lo`;
(b) if `F` is end-exchanging `(E)`, then `F(U_hi) = U_lo` and `F(U_lo) = U_hi`;
(c) by Lemma 2(ii) exactly one of `(P)`, `(E)` holds, so `F` either fixes both sides or exchanges
    them.

A sufficient condition for `(P)` is the one-sided displacement bound `j(F(x)) >= j(x) - B` for all
`x` (some `B >= 0`); a two-sided bound `|j(F(x)) - j(x)| <= B` gives `(P)` and `(P')`, hence (a).

*Proof.* `F` is a homeomorphism with `F(C) = C`, so it maps `A \ C` onto `A \ C` and sends
components to components. **(a)** `(P)` at `c = J1` gives `c'` with `F({j > c'}) ⊆ {j > J1}`. Pick
`x` with `j(x) > max(c', J1)`. Then `x ∈ {j > J1} ⊆ U_hi`, so `F(x) ∈ F(U_hi)`; and `x ∈ {j > c'}`,
so `F(x) ∈ {j > J1} ⊆ U_hi`. Hence `F(U_hi) ∩ U_hi != empty`; `F(U_hi)` and `U_hi` are components,
so `F(U_hi) = U_hi`. By Lemma 2(ii), `(P')` holds; `(P')` at `c = J0` gives `c''` with
`F({j < c''}) ⊆ {j < J0}`. Pick `x` with `j(x) < min(c'', J0)`. Then `x ∈ {j < J0} ⊆ U_lo`, so
`F(x) ∈ F(U_lo)`, and `F(x) ∈ {j < J0} ⊆ U_lo`; so `F(U_lo) = U_lo`. **(b)** `(E)` at `c = J0` gives
`c'` with `F({j > c'}) ⊆ {j < J0}`; pick `x` with `j(x) > max(c', J1)`: then `x ∈ U_hi`, so
`F(x) ∈ F(U_hi)`, and `F(x) ∈ {j < J0} ⊆ U_lo`; so `F(U_hi) = U_lo`. By Lemma 2(ii) `(E')` holds;
`(E')` at `c = J1` gives `c''` with `F({j < c''}) ⊆ {j > J1}`; pick `x` with `j(x) < min(c'', J0)`:
then `x ∈ U_lo`, so `F(x) ∈ F(U_lo)`, and `F(x) ∈ {j > J1} ⊆ U_hi`; so `F(U_lo) = U_hi`. **(c)** is
Lemma 2(ii). The displacement bounds: `j(x) > c + B` gives `j(F(x)) >= j(x) - B > c`, which is `(P)`
with `c' = c + B`; the two-sided bound gives `(P')` the same way. QED.

Corollary 3 needs **no** count of the components of `A \ C` (Theorem B is not used): `(P')`, which
Lemma 2(ii) supplies from `(P)`, pins `U_lo` directly. This is the form `h43` Section 5 (iii)-(iv)
consumes, with the bounded displacement `B` of its Fix 4.

## The engine: the reduced Mayer-Vietoris sequence, derived

The three inputs of this section are the small-chains lemma (Hatcher Prop 2.21), homotopy invariance
(Hatcher Thm 2.10) and the `H_0` computation (Hatcher Prop 2.7). All three are elementary and all
three are proved in-repo (see "Joins" above); the Hatcher proofs were read this pass.

**Lemma P (compactness).** If `K` is compact, `U_1 ⊆ U_2 ⊆ ...` are open and `K ⊆ ∪_m U_m`, then
`K ⊆ U_m` for some `m`. (Finite subcover plus nestedness; F1.)

**Lemma Z (the zig-zag lemma; PROVED here).** Let `0 -> A_* --f--> B_* --g--> C_* -> 0` be a
degreewise short exact sequence of chain complexes commuting with `∂`. Then there is a long exact
sequence `... -> H_n(A) --f_*--> H_n(B) --g_*--> H_n(C) --δ--> H_{n-1}(A) -> ...`.

*Proof.* For a cycle `c ∈ C_n` pick `b` with `g(b) = c` (surjectivity of `g`); then `g(∂b) = ∂c = 0`,
so `∂b = f(a)` for a unique `a` (injectivity of `f`), and `a` is a cycle since
`f(∂a) = ∂f(a) = ∂∂b = 0` and `f` is injective. Put `δ[c] = [a]`; another lift is `b + f(a'')`,
giving `a + ∂a''`, the same class, so `δ` is well defined. Exactness: `g_* f_* = 0` (as `gf = 0`);
if `g(b) = ∂c'`, lift `c'` to `b'`, and `b - ∂b' ∈ ker g = im f`, say `f(a)`; then `[b] = f_*[a]`, so
`ker g_* ⊆ im f_*`; `δ g_* = 0` (a lift of a class in `im g_*` gives `a = 0`); if `δ[c] = 0` then
`a = ∂a''`, so `b - f(a'')` is a cycle mapping to `c`, so `[c] ∈ im g_*`; finally if `f(a) = ∂b` then
`c := g(b)` is a cycle with `δ[c] = [a]`, so `im δ ⊇ ker f_*`. QED.

**Proposition B0 (the reduced Mayer-Vietoris sequence; DERIVED).** Let `A, B ⊆ X` be open with
`X = A u B` and `A ∩ B != empty`. Then there is a long exact sequence of reduced singular homology

    ... -> H~_n(A∩B) --Φ--> H~_n(A) (+) H~_n(B) --Ψ--> H~_n(X) --δ--> H~_{n-1}(A∩B) -> ... -> H~_0(X) -> 0,

`Φ = (i_*, -j_*)` and `Ψ = (k_*, l_*)` the inclusion-induced maps.

*Derivation.* Let `C_n(A+B) ⊂ C_n(X)` be the chains that are the sum of a chain in `A` and a chain
in `B`. Set `φ(x) = (x, -x)`, `ψ(x,y) = x + y`. Then
`0 -> C_n(A ∩ B) --φ--> C_n(A)(+)C_n(B) --ψ--> C_n(A+B) -> 0` is exact for every `n`: `ker φ = 0`
(a chain in `A ∩ B` that is zero in `A` is zero); `ψφ = 0`; if `x + y = 0` then `x = -y` is a chain
in both `A` and `B`, hence in `A ∩ B`, so `ker ψ ⊆ im φ`; and `ψ` is onto by the definition of
`C_n(A+B)`. The boundary preserves `C_*(A+B)`, so this is a short exact sequence of chain complexes.
By Lemma Z it gives a long exact sequence with middle group `H_n(C_*(A+B))`. The cover `{A,B}` has
interiors `A, B` covering `X`, and `C_n(A+B) = C_n^U(X)` (a chain is a sum of one in `A` and one in
`B` iff each simplex lies in `A` or in `B`); by the small-chains lemma (Prop 2.21) the inclusion
`C_*(A+B) -> C_*(X)` is a homology isomorphism, so `H_n(C(A+B)) ≅ H_n(X)`. Augmenting every complex
by `ε` gives the same short exact sequence in degree `-1` (`0 -> Z --φ--> Z(+)Z --ψ--> Z -> 0`:
injective; `ψ(1,0) = 1` onto; `ker ψ = im φ`), so Lemma Z gives the **reduced** sequence, which ends
`... -> H~_0(X) -> 0` because the augmented complexes have `H_{-1} = 0` (here `X != ∅` and
`A ∩ B != ∅`). QED.

**Input 2.7 (`H_0` counts components; Hatcher Prop 2.7, in-repo).** For nonempty `X`,
`H_0(X) = (+) Z` over the path-components, so `H~_0(X) = Z^{c-1}` with `c` the number of
path-components. (For a locally path-connected `X`, `c` is also the number of components.)

**Input 2.10 (homotopy invariance; Hatcher Thm 2.10, in-repo).** Homotopic maps induce the same map
on `H_n`; a homotopy equivalence induces isomorphisms; a contractible space has `H~_n = 0` for all
`n`.

**Lemma SP (the reduced homology of `S^0` and `S^1`; derived from Prop B0, Inputs 2.7, 2.10).**
`H~_0(S^0) = Z` and `H~_i(S^0) = 0` for `i >= 1`; `H~_1(S^1) = Z` and `H~_i(S^1) = 0` for
`i != 1`.

*Proof.* `S^0` has two path-components, so Input 2.7 gives `H~_0(S^0) = Z^{2-1} = Z`. For `i >= 1`:
`S^0` is discrete, so every singular `i`-simplex is constant and `C_i(S^0) = Z<+1>(+)Z<-1>`; the
boundary of the constant `i`-simplex at `x` is `(Σ_{j=0}^{i}(-1)^j)` times the constant
`(i-1)`-simplex, which is `1` for `i` even, `0` for `i` odd, so `∂_i` is `0` for `i` odd and `id` for
`i >= 2` even; hence `H_i(S^0) = 0` for `i >= 1`. For `S^1`: fix distinct `p, q in S^1` and take the
**open** sets `A = S^1 \ {p}`, `B = S^1 \ {q}`; each is an open arc, homeomorphic to `R`, hence
contractible, so `H~_*(A) = H~_*(B) = 0` (Input 2.10), `A u B = S^1` and `A ∩ B = S^1 \ {p,q} != empty`.
(The closed-arc cover `D^1_+ u D^1_-` fails Prop B0's open hypothesis: its interiors miss the two
endpoints.) `A ∩ B` is two open arcs, each contractible, and it deformation-retracts onto a two-point
set, so `H~_*(A ∩ B) ≅ H~_*(S^0)` by Input 2.10 (the values just computed). Prop B0 with
`H~_*(A) = H~_*(B) = 0` gives, at each `i`, the exact segment `0 -> H~_i(S^1) -> H~_{i-1}(A ∩ B) -> 0`,
i.e. `H~_i(S^1) ≅ H~_{i-1}(A ∩ B)`; hence `H~_0(S^1) ≅ H~_{-1}(A ∩ B) = 0`, `H~_1(S^1) ≅
H~_0(A ∩ B) = Z`, and `H~_i(S^1) = 0` for `i >= 2`. QED.

**Proposition J2 (Hatcher 2B.1(a) at `k = 1`: an arc does not separate).** For an embedding
`h : D^1 -> S^2`, `H~_i(S^2 - h(D^1)) = 0` for all `i`; equivalently `S^2 - h(D^1)` is connected.

*Proof (the specialisation `k = 1` of Hatcher's induction, read).* `h(D^1)` is compact, so
`h(D^1) != S^2` (`S^2` minus a point is connected, while `D^1` minus an interior point is not), and
the complements below are nonempty. **Base.** `k = 0`: `h(D^0)` is a point, `S^2 - {pt} ≅ R^2` (F3),
contractible, so `H~_i(S^2 - h(D^0)) = 0` (Input 2.10). **Step.** Write `D^1 ≅ I^1 = [0,1]` and set
`A = S^2 - h([0,1/2])`, `B = S^2 - h([1/2,1])`; both are open, and
`A u B = S^2 - h({1/2}) = S^2 - {pt}` (acyclic by the base case), `A ∩ B = S^2 - h(I^1)`. Prop B0
with `H~_*(A u B) = 0` gives the exact segment
`0 -> H~_i(S^2 - h(I^1)) --Φ--> H~_i(A)(+)H~_i(B) -> 0`, so `Φ` is an isomorphism in every degree.
Suppose `α` is an `i`-cycle that is **not** a boundary in `S^2 - h(I^1)`. Then `Φ[α] != 0`, so a
component of it is nonzero, i.e. `α` is not a boundary in `A` or not in `B`. Bisect the noted half
and repeat (the two halves have union the current interval and intersection a midpoint; the midpoint
set `h({midpoint})` is an embedded `D^0`, so the same isomorphism applies): this produces closed
intervals `I_1 ⊇ I_2 ⊇ ...` with `length(I_m) = 2^{-(m-1)} -> 0` and `α` **not** a boundary in
`S^2 - h(I_m)` for any `m`. Their intersection is a single point `p` (nested compact sets, F1). Now
`α` is a cycle in `S^2 - h({p})`, an embedded `D^0`-complement, which is acyclic by the base case, so
`α = ∂β` for a chain `β` in `S^2 - h({p})`. The finitely many simplices of `β` have compact images
whose union `K` is compact, and the sets `U_m = S^2 - h(I_m)` are open, increasing, and cover
`S^2 - h({p})` (their union is `S^2` minus `∩_m h(I_m) = h({p})`, using injectivity of `h`); by Lemma
P, `K ⊆ U_m` for some `m`. Then `β` is a chain in `U_m` and `α = ∂β` is a boundary there,
contradicting the choice of `I_m`. Hence no cycle is a non-boundary: `H~_i(S^2 - h(D^1)) = 0`. QED.

**Proposition J1 (Hatcher 2B.1(b) at `n = 2, k = 1`: the Jordan curve theorem).** For an embedding
`h : S^1 -> S^2`, `H~_i(S^2 - h(S^1))` is `Z` for `i = 0` and `0` otherwise; equivalently
`S^2 - h(S^1)` has exactly two components.

*Proof.* `h(S^1)` is compact, so `h(S^1) != S^2` and `S^2 - h(S^1) != ∅`. Write
`S^1 = D^1_+ u D^1_-`, two closed arcs meeting in `S^0 = {±1}`. Set `A = S^2 - h(D^1_+)`,
`B = S^2 - h(D^1_-)`; each is the complement of an embedded arc, so `H~_*(A) = H~_*(B) = 0` by J2.
Also `A u B = S^2 - h(S^0) = S^2 - {two points}` and `A ∩ B = S^2 - h(S^1)`. Prop B0 with
`H~_*(A) = H~_*(B) = 0` gives, at each `i`, the exact segment
`0 -> H~_{i+1}(A u B) --δ--> H~_i(A ∩ B) -> 0`, so `H~_i(S^2 - h(S^1)) ≅ H~_{i+1}(S^2 - {2 pts})`.
Now `S^2 - {2 pts} ≅ S^1 x R` (F3), which is homotopy equivalent to `S^1` (the projection
`(x,t) -> (x,0)` is a deformation retraction), so by Input 2.10 `H~_{i+1}(S^2 - {2 pts}) ≅
H~_{i+1}(S^1)`. By Lemma SP this is `Z` for `i + 1 = 1`, i.e. `i = 0`, and `0` otherwise. So
`H~_i(S^2 - h(S^1)) = Z` for `i = 0`, `0` otherwise. Since `S^2 - h(S^1)` is open in the locally
path-connected `S^2`, its components are its path-components (F2); by Input 2.7,
`H~_0(S^2 - h(S^1)) = Z^{c-1}` with `c` the number of components; `Z^{c-1} = Z` gives `c - 1 = 1`,
i.e. `c = 2`. QED.

**The two consequences used (`n = 2`).**
- **C1.** `H~_0(S^2 - h(S^1)) = Z` and `H~_1(S^2 - h(S^1)) = 0`; hence `S^2 - h(S^1)` has exactly
  two components (Prop J1). This is the Jordan curve theorem on `S^2`.
- **C2.** `H~_0(S^2 - h(D^1)) = 0`, so `S^2` minus an embedded closed arc is connected (Prop J2).
- (Read: `H~_1(S^2) = 0` from the hemisphere cover; not load-bearing here.)

## Theorem B (count and frontier; from C1, C2)

**Theorem B.** With the hypotheses of Theorem A: (1) `A \ C` has exactly two components `U_lo`,
`U_hi`; (2) `{j > J1} ⊆ U_hi`, `{j < J0} ⊆ U_lo`; (3) `C` is the frontier in `A` of each of `U_lo`,
`U_hi`.

*Proof.* **Step 1.** `H_t := {j > t} u {inf}` is an open disc about `inf` (F3); `L_t := {j < t} u {0}`
is an open disc about `0`; both connected. `C` misses `0`, `inf`, `H_{J1}`, `L_{J0}`.

**Step 2.** `C ≅ S^1`, so by C1 `S \ C` has exactly two components `W_1, W_2`, open and nonempty.
`inf` lies in exactly one; call it `W_inf`, the other `W_other`.

**Step 3.** View `phi` as `gamma : S^1 -> Cx`. As in Theorem A, `n(gamma, 0) = d != 0`, and
`n(gamma, w) = 0` for `|w| > e^{J1}`, in particular on `{j > J1}`.

**Step 4 (`0`, `inf` in different components).** `W_inf \ {inf}` is open in `Cx`, lies in `Cx \ gamma`,
and is connected (puncture lemma, Step 5). By Lemma W(a), `n(gamma, .)` is constant on it. Now
`H_{J1}` is connected, misses `C` and contains `inf`, so `H_{J1} ⊆ W_inf`; hence
`{j > J1} = H_{J1} \ {inf}` is a nonempty subset of `W_inf \ {inf}` on which `n(gamma, .) = 0`, so
`n(gamma, .) = 0` on all of `W_inf \ {inf}`. Were `0 ∈ W_inf`, then `n(gamma, 0) = 0`, contradicting
Step 3; so `0 ∉ W_inf`, and (as `0 ∉ C`) `0 ∈ W_other`. The same argument shows `L_{J0}` is
connected, misses `C`, contains `0`, so `L_{J0} ⊆ W_other`.

**Step 5 (puncture lemma).** If `W` is open and connected in a surface and `q ∈ W`, then `W \ {q}` is
connected: take a coordinate disc `Delta` about `q` inside `W`; `Delta \ {q}` is a punctured disc,
connected; if `W \ {q} = P u Q` with `P, Q` disjoint nonempty open, then `Delta \ {q}` lies in one,
say `P`, and `P u {q} = P u Delta` is open, `Q` open, disjoint, nonempty, covering `W` —
contradicting connectedness.

**Step 6 ((1),(2)).** `A \ C = (S \ {0,inf}) \ C = (W_inf \ {inf}) u (W_other \ {0})` (as
`inf ∈ W_inf`, `0 ∈ W_other`). Both pieces are open in `A` and connected (Step 5), disjoint and
nonempty; so they are exactly the components: `U_hi := W_inf \ {inf}`, `U_lo := W_other \ {0}`. This
is (1). By Step 4, `{j > J1} ⊆ U_hi` and `{j < J0} ⊆ U_lo`; this is (2), and it agrees with Theorem A.

**Step 7 ((3); frontier).** Write `Fr` for the frontier in `S`. *7a. `Fr W ⊆ C` for each component
`W` of `S \ C`:* a frontier point `p ∉ C` lies in the open `S \ C`, hence in a component `W'` meeting
`W`, so `W' = W` and `p ∈ W`, not a frontier point. *7b. `C ⊆ Fr W_1` (and `W_2`):* let `p ∈ C` and
suppose `p ∉ cl(W_1)`. As `W_1` is open and `p ∉ W_1`, there is an open neighbourhood `N` of `p`
with `N ∩ W_1 = empty`. Choose an open arc `I ⊂ C` with `p ∈ I ⊆ N` and `I` small enough that `C \ I`
contains a nondegenerate closed arc. Then `E := C \ I` is an embedded closed arc, and by **C2**
`S \ E` is connected. But `S \ E = W_1 u W_2 u I`, a disjoint union; `W_1` is open in `S \ E`, and
also closed in `S \ E` since `cl_S(W_1) = W_1 u Fr W_1 ⊆ W_1 u C` (7a), so
`cl_S(W_1) ∩ (S \ E) ⊆ W_1 u I`, while `I ∩ cl_S(W_1) = empty` (as `I ⊆ N`, `N` open, `N ∩ W_1 =
empty`). So `W_1` is a nonempty proper open-and-closed subset of the connected `S \ E` —
contradiction. Hence `C ⊆ Fr W_1`, and with 7a `Fr W_1 = C`; identically `Fr W_2 = C`. *7c. Pass to
`A`:* `cl_S(U_lo) = cl_S(W_other) = W_other u C` (removing the interior point `0` of `W_other` does
not change the closure); for any subspace `A ⊆ S` and `X ⊆ A` one has `cl_A(X) = cl_S(X) ∩ A`, so
`cl_A(U_lo) = cl_S(U_lo) ∩ A = U_lo u C`, and the frontier of `U_lo` in `A` is `C`. The same holds
for `U_hi`. This is (3). QED.

## Obstruction: the count step is the essential Jordan theorem

Corollary 3 gives the separation and the pinning from Lemma L, Lemma W and F0-F4 alone. The residual
of Theorem B is (1) and (3), and these are not weaker than the Jordan curve theorem for `C`.

Let **(Cyl2)** be: *for every embedded circle `C ⊂ A` with `deg(lambda o phi) != 0`, `A \ C` has
exactly two components.* Let **(PJ2)** be: *for every embedded circle `J ⊂ R^2` about `0` (`0 ∉ J`,
nonzero `lambda`-degree), `R^2 \ J` has exactly two components* — the essential case of the Jordan
separation theorem in the plane.

**Lemma E.** `(Cyl2) <=> (PJ2)`.

*Proof.* Via `A ≅ C*` (F3), essential circles in `A` correspond to essential circles in `C*`.

`(=>)`. Let `J ⊂ R^2` be essential about `0`. By (Cyl2), `C* \ J = V_i u V_j`, exactly two components.
By Lemma W, `n(J, .)` is locally constant on `C* \ J`, is `0` for `|z| > max|J|`, and equals
`deg(J) != 0` for `|z|` small (the straight-line homotopy `z_s = s z` gives `n(J, z) = n(J, 0) =
deg(J)` on a punctured disk `{0 < |z| < eps}`, `eps < min|J|`). So `V_i` (containing far points) has
`n ≡ 0`, and `V_j` (containing that punctured disk) has `n ≡ deg(J) != 0`. In particular
`0 ∈ cl(V_j)`, and `0 ∉ cl(V_i)`: if `0 ∈ cl(V_i)`, a path in the connected `V_i` from a point with
`|z| < eps/2` to a point with `|z| > max|J|` crosses the circle `|z| = eps/2` at a point `w ∈ V_i`
(IVT), but `n(J, w) = 0` on `V_i` while `n(J, w) = deg(J) != 0` on `{|z| = eps/2} ⊂ {0 < |z| < eps}` —
contradiction. Hence `V_i` and `V_j u {0}` (connected, as `0 ∈ cl(V_j)`, and open, as near `0` it is
the full disk `{|z| < eps}`) are nonempty disjoint open sets covering `R^2 \ J`: two components. This
is (PJ2).

`(<=)`. Let `C ⊂ A` be essential; identify it with `J = C ⊂ C*`. By (PJ2), `R^2 \ J` has exactly two
components; let `W` contain `0`, `W'` the other. Then `C* \ J = (R^2 \ J) \ {0} = (W \ {0}) u W'`.
`W` is open in `R^2`, hence a connected surface, so `W \ {0}` is connected (Step 5) and nonempty;
`W'` is nonempty and open; the two are disjoint open sets covering `C* \ J`. So `A \ C` has exactly
two components. This is (Cyl2). QED.

**Consequence.** Theorem B(1), for the essential circle `C`, is **logically equivalent to (PJ2)**:
any proof of (1) for this `C` *is* a proof of the essential plane Jordan separation theorem, and
conversely (the equivalence locates its strength; it does not assert unprovability from F). A sibling's
form of the equivalence (essential-circle-separation-read Lemma E) concluded `n` constant on a set
containing `0`, where `n` is undefined; the IVT crossing argument above is the correct form. What is
load-bearing and **unconditional** is Theorem A and Corollary 3; (1) and the `C ⊆ Fr` half of (3)
need the engine through C1, C2. The graph tool reaches only curves that are graphs over the base, and
the winding number assigns each component a single integer; neither detects the *count*.

## What this gives to the other leaves

- **`h42` T and `h43` T(ii),(iii),(iv).** For an essential circle `C` not known to be a graph,
  Corollary 3 puts `{j > J1}` and `{j < J0}` on different sides and pins the sides by the end map (a
  bounded `j`-displacement gives the preserving case). These need **only** Lemma L, Lemma W and
  Lemma 2 — no Jordan theorem. Theorem B supplies the exact count "two" and the frontier.
- **G4-Stokes.** Theorem B applied to each curve of a pair; the region between two disjoint curves
  is the sibling [h4-k8-topology-two-curves-three-components](h4-k8-topology-two-curves-three-components.md).
- **Not a graph.** The graph case is the complementary route of
  [h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md).
- **What it does not give.** No disc, area, collar or Schoenflies homeomorphism; separation only, and
  no proof that the `h42`/`h43` circle is an embedded circle of nonzero degree (that is a dynamical
  hypothesis).

## Corrigenda to the cited leaves

1. **What uses the degree.** "Exactly two components" (Theorem B(1)) holds for **any** embedded
   circle, degree `0` included (C1 alone); only (2), the pinning, and the end separation use `d != 0`.
2. **Silent dependencies named.** The previous pass derived 2B.1 from `B0` using homotopy invariance
   and the reduced homology of `S^0`, `S^1` without naming them (Input 2.10, Lemma SP here); and the
   sibling [h4-k8-topology-essential-circle-separation-read](h4-k8-topology-essential-circle-separation-read.md)
   Lemma E concluded `n` constant on `V_i u {0} u V_j`, where `n` is undefined at `0` — the IVT
   crossing argument in Lemma E above is the correct form.
3. **Free vs based homotopy.** Lemma W proves degree-invariance for **free** homotopies directly (via
   the cover `R x [0,1]`); the sibling
   [h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md)
   proved only the based case. `H_1(S^2) = 0` is read and true but not load-bearing (the `k = 1` case
   of 2B.1 runs through `H~_1(S^1)`).

## Sorries, joins and checks

- **Program sorries: two**, both inputs chemlean cannot express. (1) `winding_number_facts` (Lemma W
  and its consequences Theorem A / Lemma 2 / Corollary 3) — proved in the .md from the covering-space
  lifting (Lemma L); chemlean cannot state a lift, a loop, degree, connectedness or properness.
  (2) `small_chains_homotopy_and_h0_count` (Hatcher 2.21, 2.10, 2.7) — the leaf's three primitives,
  proved in-repo, read in Hatcher this pass. The reduced MV sequence (Prop B0), the zig-zag lemma
  (Lemma Z), the sphere facts (Lemma SP) and Hatcher 2B.1(a),(b) at `n = 2` (Props J1, J2) are
  **derived in the .md**, so they are no longer `sorry`.
- **Joins:** three, all elementary, all proved in-repo and read in Hatcher this pass (small chains /
  2.21; homotopy invariance / 2.10; `H_0` counts components / 2.7). Everything else is proved or
  derived in the words above. No step rests on a paper seen only as a statement.
- **Proof of record:** this file. The program checks only scalar arithmetic (the degree `(2d)/2 = d`,
  that `d != 0` separates the ends, the two end halflines disjoint, the pinning step, the rank-to-count
  `c - 1 = 1 => c = 2`); it proves nothing of the topology.
- **Checks run.** `uv run chemlean <file>` and `--sorries` on the same file: exact output and exit
  status recorded in the accompanying run. `ruff check` and `ruff format --check` on the file.
  `general_theorem.chem.py` is not run: this leaf edits no file it uses.
- **Strict closure: not claimed.** The three inputs are cited (proved in-repo) rather than re-proved
  here, and no independent second agent has re-checked this file; offered as **proved-conditional** on
  the three elementary inputs, with Theorem A, Lemma 2, Corollary 3 conditional only on Lemma L and F.
