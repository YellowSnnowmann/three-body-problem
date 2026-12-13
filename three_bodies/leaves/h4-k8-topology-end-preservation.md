# h4-k8-topology-end-preservation: the end-preservation barrier, conditional on Schoenflies alone

Escalation leaf of K8 (topology), branch `h-polar-leaves`. Kind: textbook
(tractability 4/5). Program:
[h4-k8-topology-end-preservation.chem.py](h4-k8-topology-end-preservation.chem.py)
(12 theorems, no `sorry`).

It supplies the end-preservation property that the round-3 audit of K8 lists as
row 4 (its h43 (i)): a homeomorphism `F~` of the cylinder `A = R x S^1` that
carries the high half-cylinder into a closed set bounded below keeps a far-high
point far-high, and dually at the low end. This selects the side in the barrier
of
[h4-k8-topology-classical-extension-barrier](h4-k8-topology-classical-extension-barrier.md)
3.4 and
[h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md)
(c), with **no step bound `S`** and no normal-form or twist estimate.

**Verdict: proved-conditional, and the condition is now exact and strictly
smaller than the previous pass's.** The implication the task poses — hypotheses
(E1)-(E3) on a homeomorphism `F~` imply end preservation — is **Lemma A**,
proved in full below with no sorry and no missing case, in fact under strictly
weaker hypotheses (Lemma A uses only: `F~` a homeomorphism, the two
half-cylinder images closed in `A` and bounded away from the ends; the exact
image identities are not needed). The one condition is **Schoenflies for the two
edge curves** (`C_a`, `C_b`), and this leaf **proves the condition is exact**
(Lemmas B, C, Theorem D): such an `F~` exists iff both closures are closed
discs. **Invariance of domain is not needed by the lemma proper** — it enters
only if a consumer wants `F~ = F` on the whole band (the sibling lemma 4); the
previous pass's condition "Schoenflies + invariance of domain" was that
consumer's, not this lemma's. `strict_closed = false`: Schoenflies (Thomassen
3.1) is a join read from a source, and no independent second agent has checked
this file. Nothing is false, weakened, or dropped.

## What this pass adds over the previous attempt

1. **Lemma A is weakened.** The previous pass proved the implication from (E1)
   (the exact image identity `F~({j >= b}) = P_+`). Lemma A below uses only that
   `F~({j >= b})`, `F~({j <= a})` are closed in `A` and bounded away from the
   two ends. (E1) implies this, so Lemma A is strictly stronger; the proof is
   the same compactness, no new step.
2. **The condition is cut to Schoenflies alone.** The previous pass conditioned
   on "Schoenflies **and** invariance of domain" (its Lemma B, = the sibling
   collar-and-gluing with `F~ = F` on `B`). Theorem D shows the end-preservation
   lemma needs only **Schoenflies**: the glue in the middle may be *any*
   homeomorphism of the band onto the annulus between the discs agreeing with
   `F` on the two edge circles (an elementary annulus-extension, no invariance
   of domain). Invariance of domain is needed only to pin `F~ = F` on the whole
   band, which this lemma does **not** require.
3. **The obstruction is made intrinsic and exact.** The previous pass's
   necessity assumed (E1). Lemma C proves that the *bare existence* of such a
   homeomorphism, with its high image merely closed and bounded below, already
   forces `cl D_b` to be a closed disc — so Schoenflies is not an artefact of the
   chosen collar, and no proof of the lemma can avoid it.
4. **The classical proofs are read in this leaf** (Hatcher 2B.1, 2B.3; Thomassen
   2.12, 3.1), not only cited; see below.

## Joins by reading (this leaf), and sources

- **JR1 (Jordan).** Hatcher, *Algebraic Topology* §2.B, **Proposition 2B.1(a),
  (b)**: proof **read this pass** (chapter-2 PDF `pi.math.cornell.edu/~hatcher/AT/ATch2.pdf`,
  text extracted; 2B.1 is on pp. 169-170 of the book). Used in Part 0.
- **JR2 (Schoenflies).** Thomassen, *The Jordan-Schoenflies theorem and the
  classification of surfaces*, Amer. Math. Monthly 99 (1992) 116-130.
  **Theorem 3.1** (p. 123), statement **and proof read this pass** as page
  images (pp. 123-125): the plane extension by a limit of plane isomorphisms
  `g_n` of polygonal graphs, the Cauchy/continuity estimates on p. 124, and the
  extension over `ext(C)` on p. 125. Used in Lemma B.
- **JR3 (Jordan, plane form).** Thomassen **Theorem 2.12** (p. 122),
  statement and proof **read this pass** (the `K_{3,3}` reductio). Corroborates
  JR1; not separately needed.
- **JR4 (winding).** The three winding facts are **proved** (from covering-space
  lifting, Hatcher 1.30-1.34) in
  [h4-k8-topology-read-jordan-winding-essential-separation](h4-k8-topology-read-jordan-winding-essential-separation.md);
  quoted here. Used in Part 0.
- **Read but NOT used by this leaf: invariance of domain.** Hatcher **Theorem
  2B.3** (p. 172), statement and proof **read this pass** (the two path-
  components of `S^n \ h(∂D^n)`). It is the condition of the sibling
  [h4-k8-topology-collar-and-gluing](h4-k8-topology-collar-and-gluing.md) (a
  consumer's extra need), and Theorem D shows the **end-preservation** lemma is
  free of it.
- **Sibling leaves read for this leaf:** the two "read" leaves above;
  [h4-k8-topology-collar-and-gluing](h4-k8-topology-collar-and-gluing.md) (its
  Theorem 6);
  [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) steps
  1-7; [r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md)
  (c),(d); [h4-k8-topology-classical-extension-barrier](h4-k8-topology-classical-extension-barrier.md)
  §2-§3; [H-ROUND3.md](H-ROUND3.md) k8; [LEAF_B.md](../../LEAF_B.md) H/H6/H7;
  [H-README.md](H-README.md); chemlean's `docs/specs/language.md`.
- Nothing below rests on a paper seen only quoted. No float run is used.

## Setting

`S = C u {inf}` is the Riemann sphere; `A = S \ {0, inf} = C \ {0}` is the
open cylinder, identified with `R x S^1` by `z = exp(j + 2 pi i lambda)`, so
`j(z) = ln|z|` is the height, `{j = t}` is the circle `|z| = e^t`, `{j < t}` is
the punctured disc `0 < |z| < e^t`, and the two ends are `0` (`j -> -inf`) and
`inf` (`j -> +inf`).

`B = [a,b] x S^1`, `a < b`, and `F : B -> A` is a **continuous injection** whose
two edge loops `lambda -> F(a,lambda)`, `F(b,lambda)` each have `lambda`-degree
`+-1`; there is a real `m` with `F({a} x S^1) in {j < m}`, `F({b} x S^1) in
{j > m}`. Write `C_a`, `C_b` for the edge circles; `D_a` for the component of
`S \ C_a` holding `0`, `D_b` for that of `S \ C_b` holding `inf`. Put

    P_- = D_a u C_a = cl D_a \ {0}   (the low piece),
    P_+ = D_b u C_b = cl D_b \ {inf} (the high piece),

where `cl` is the closure in `S`. No normal-form, twist chart, Banach estimate
or step bound enters anywhere.

## Part 0: the separation data are Jordan-only

The lemma's hypotheses include that `cl D_a`, `cl D_b` are disjoint and hold `0`,
`inf` in their interiors. For the band map this is a theorem, from JR1 and JR4,
**without Schoenflies**. This is the previous pass's Sub-lemma 0; its steps are
kept, compressed.

**Sub-lemma 0.** (0a) `Fr D_a = C_a`, `Fr D_b = C_b`; `D_a`, `D_b` open
connected, `0 in D_a`, `inf in D_b`. (0b) `0 in int cl D_a`, `inf in int cl D_b`.
(0c) `cl D_a n cl D_b = empty`.

*Proof.* `C_a` is a continuous injection of the compact `S^1`, hence an embedded
circle, and `F(a,.) : S^1 -> C_a` is a homeomorphism; its `lambda`-degree is
`+-1 != 0`, so a lift `gamma` has `n(gamma,0) != 0` (JR4(c)) while `n(gamma,w) =
0` for `|w|` large (JR4(b)); by constancy on components (JR4(a)) the points `0`
and `inf` lie in different components of `S \ C_a`, and by JR1 there are exactly
two, both open. So `D_a` (holding `0`) and the other component (holding `inf`)
are the two components; the frontier step of JR1 (proof read: Hatcher 2B.1(a),
the suspension/induction remark) gives `Fr D_a = C_a`, hence `cl D_a = D_a u C_a`
and `0 in D_a = int cl D_a` (0b low). Symmetrically for `C_b`: `D_b` holds `inf`,
`Fr D_b = C_b`, `inf in int cl D_b` (0b high). For (0c): `max j|C_a =: J1_a < m`
attained on the compact `C_a`; `{j > J1_a}` is a connected subset of
`S \ C_a` meeting `{j > m}`, hence lies in the component holding `inf`, so
`C_b in {j > m} in S \ cl D_a`. Then `cl D_a` is connected (closure of connected),
misses `C_b`, so lies in one component of `S \ C_b`; it contains `0 in D_b`'s
complement component, so `cl D_a n cl D_b = (cl D_a) n (D_b u C_b) = empty`. QED.

Every ingredient is JR1, JR4, or elementary point-set topology. **Schoenflies is
not used**, and `cl D_a`, `cl D_b` are not yet known to be discs. So the lemma's
separation hypotheses are a theorem about the band map; this is the sharpening
the previous pass recorded, kept.

## Lemma A (end preservation; the lemma proper)

**Lemma A.** Let `F~ : A -> A` be a homeomorphism and suppose:

- (A2) there are reals `J0`, `J1` with `F~({j >= b}) in {j >= J0}` and
  `F~({j <= a}) in {j <= J1}`;
- (A3) `F~({j >= b})` and `F~({j <= a})` are closed in `A`.

Then for every real `J` there is a real `J'` such that, for all `x in A`,

    j(x) > J'  =>  j(F~ x) > J,     and     j(x) < -J'  =>  j(F~ x) < -J.

**Why this is the lemma the task poses.** The task states the lemma with (E1)
`F~({j >= b}) = P_+`, `F~({j <= a}) = P_-`, (E2) `P_{\pm}` closed in `A`, and
(E3) `cl D_a`, `cl D_b` disjoint with `0 in int cl D_a`, `inf in int cl D_b`.
By Part 0, `P_+ = cl D_b \ {inf} in {j >= J0}` and `P_- = cl D_a \ {0} in
{j <= J1}` for suitable `J0`, `J1` (from (0b) and (0c): `0 in int cl D_a` makes
`{0 < |z| < eps} in cl D_a`, so `P_+ n {j < ln eps} in cl D_a n cl D_b = empty`,
and symmetrically at the high end), and (E2) gives (A3). So (E1)-(E3)
imply (A2)+(A3); Lemma A is the task's implication under strictly weaker
hypotheses. (E2) is in fact automatic for any homeomorphism meeting (E1), since
`{j >= b}` is closed in `A`.

## Proof of Lemma A

Fix `J in R`. Throughout `x` ranges over `A`.

**F1. The height.** `j(z) = ln|z|` is continuous on `A` and `exp : R -> (0,inf)`
is an increasing homeomorphism, so `{j < t} = {0 < |z| < e^t}` (elementary real
analysis). **F2. Compactness.** `[J0,J] x S^1` and `[-J,J1] x S^1` are compact;
a closed subset of a compact space is compact, and a continuous image of a
compact space is compact. **F3. Bounded `j` on compact sets.** A continuous real
function on a nonempty compact set attains a maximum and a minimum. No paper is
used here.

### Part 1: the high end

Put `S_+ = F~({j >= b})`. By (A3) `S_+` is closed in `A`, and by (A2)
`S_+ in {j >= J0}`.

**1.1 The slab `K` is compact.** Put `K = S_+ n {j <= J}`. It is closed in `A`
(intersection of the closed sets `S_+` and `{j <= J}`) and, by `S_+ in {j >= J0}`,
lies in `Q = {J0 <= j <= J} = [J0,J] x S^1`. If `J < J0` then `Q` is empty, so
`K = empty` is compact. If `J >= J0` then `Q` is compact by F2 and
`K = K n Q` is closed in `Q`, hence compact by F2. So

    K is compact.                                                    (1.1)

**1.2 The preimage is bounded above.** `F~^{-1}` is continuous, so `F~^{-1}(K)`
is compact by (1.1) and F2, so by F3 `j` is bounded above on it: choose `s in R`
with

    j(x) <= s   for every x in F~^{-1}(K)                            (1.2)

(take `s = b` if the set is empty). Put `J'_+ = max(b, s)`.

**1.3 The high implication.** Let `x in A` with `j(x) > J'_+`. As `J'_+ >= b`,
`j(x) > b`, so `x in {j >= b}`, and `F~ x in F~({j >= b}) = S_+`. Suppose
`j(F~ x) <= J`. Then `F~ x in S_+ n {j <= J} = K`, so `x in F~^{-1}(K)` and
(1.2) gives `j(x) <= s <= J'_+`, contradicting `j(x) > J'_+`. Hence
`j(F~ x) > J`:

    j(x) > J'_+  =>  j(F~ x) > J.                                   (1.3)

### Part 2: the low end

Put `S_- = F~({j <= a})`. By (A3) `S_-` is closed in `A`, and by (A2)
`S_- in {j <= J1}`.

**2.1 The slab `K'` is compact.** Put `K' = S_- n {j >= -J}`. It is closed in
`A` and lies in `Q' = {-J <= j <= J1} = [-J,J1] x S^1`. If `-J > J1` then `Q'`
is empty and `K' = empty`; if `-J <= J1` then `Q'` is compact by F2 and
`K' = K' n Q'` is closed in `Q'`, hence compact. So

    K' is compact.                                                   (2.1)

**2.2 The preimage is bounded below.** `F~^{-1}(K')` is compact by (2.1) and F2,
so by F3 `j` is bounded below on it: choose `s' in R` with

    j(x) >= -s'   for every x in F~^{-1}(K')                         (2.2)

(take `s' = -a` if empty). Put `J'_- = max(-a, s')`.

**2.3 The low implication.** Let `x in A` with `j(x) < -J'_-`. As `J'_- >= -a`,
`j(x) < a`, so `x in {j <= a}`, and `F~ x in S_-`. Suppose `j(F~ x) >= -J`. Then
`F~ x in S_- n {j >= -J} = K'`, so `x in F~^{-1}(K')` and (2.2) gives
`j(x) >= -s' >= -J'_-` (as `s' <= J'_-`), contradicting `j(x) < -J'_-`. Hence

    j(x) < -J'_-  =>  j(F~ x) < -J.                                 (2.4)

### Part 3: one threshold

Put `J' = max(J'_+, J'_-)`, so `J' >= J'_+` and `J' >= J'_-`. If `j(x) > J'`
then `j(x) > J'_+` and (1.3) gives `j(F~ x) > J`. If `j(x) < -J'` then
`-J' <= -J'_-` gives `j(x) < -J'_-` and (2.4) gives `j(F~ x) < -J`. Hence the
single `J'` serves both ends. **QED.**

Every step is shown; the only inputs F1 to F3 are elementary analysis. The
program checks the order steps: `a_point_past_the_high_bound_is_past_b`,
`a_point_past_the_high_bound_is_past_the_compact_bound`,
`a_point_of_the_compact_preimage_is_not_past_the_high_bound`,
`an_empty_high_slab_forces_the_levels_in_order`, the three low-end mirrors
(including `a_point_of_the_compact_preimage_is_not_below_the_low_bound`), the
two one-threshold reductions, `a_high_side_test_needs_no_step_bound`, and
`a_low_slab_point_keeps_the_low_levels_in_order`.

**Remark (the exact hypothesis used).** Nothing in the proof used the image
*identity*; only that the two images are closed in `A` and avoid the two ends.
So end preservation holds for **any** homeomorphism `h : A -> A` with
`h({j >= b})` closed in `A` and bounded below, and `h({j <= a})` closed in `A`
and bounded above. This is the weakening of item 1.

## Lemma B (sufficiency: Schoenflies gives the extension; no invariance of domain)

**Lemma B.** Assume `cl D_a` and `cl D_b` are closed discs, with `Fr D_a = C_a`,
`Fr D_b = C_b` (so `cl D_a = D_a u C_a`, `cl D_b = D_b u C_b`). Then there is a
homeomorphism `F~ : A -> A` with

    F~({j <= a}) = P_-,   F~({j >= b}) = P_+,   F~({j = a}) = C_a,   F~({j = b}) = C_b.

In particular `F~` satisfies (A2) and (A3), so Lemma A applies to it.

*Proof.* Write `Delta = {|w| < 1}`, `T = {|w| = 1}`, `cl Delta = {|w| <= 1}`.

**(i) The low collar.** By hypothesis there is a homeomorphism `Psi` of `S` with
`Psi(cl D_a, D_a, C_a) = (cl Delta, Delta, T)` and `Psi(0) = 0`. (Schoenflies
gives `cl D_a` a disc; the interior point `Psi(0)` is moved to `0` by a Möbius
map `phi_q` of `S` fixing `T` setwise, `q = Psi(0)`, since
`|w - q|^2 - |1 - conj(q) w|^2 = (|w|^2 - 1)(1 - |q|^2)`.) Put
`g = Psi o F(a,.) : {j = a} -> T`, a homeomorphism of circles (continuous
bijection of compact Hausdorff spaces). Define

    H_a(j, lambda) = Psi^{-1}( e^{j-a} g(lambda) ),   j <= a.

`(j,lambda) -> e^{j-a} g(lambda)` is a homeomorphism of `{j <= a}` onto
`cl Delta \ {0}` (inverse `w -> (a + ln|w|, g^{-1}(w/|w|))`, using `0 < e^{j-a}
<= 1` for `j <= a`), so `H_a` is a homeomorphism of `{j <= a}` onto
`cl D_a \ {0} = P_-`, equal to `F` on `{j = a}`.

**(ii) The high collar.** Inversion `iota(z) = 1/z` conjugates `A` to itself by
`(j,lambda) -> (-j,-lambda)` and swaps `0`, `inf`, and turns `C_b` into an
embedded circle whose `0`-side closure is the disc `iota(cl D_b)`. The same
construction (i) gives a homeomorphism `H_b` of `{j >= b}` onto
`cl D_b \ {inf} = P_+`, equal to `F` on `{j = b}`.

**(iii) The middle.** Both `cl D_a`, `cl D_b` are discs, so
`cl R = S \ (D_a u D_b) = R u C_a u C_b` (where `R = S \ (cl D_a u cl D_b)`) is
a closed annulus, and so is `B`. The boundary map
`phi : {a,b} x S^1 -> C_a u C_b`, `phi(a,lambda) = F(a,lambda)`,
`phi(b,lambda) = F(b,lambda)`, is a homeomorphism of the two boundary circles.

*Annulus extension (elementary).* Fix homeomorphisms of the two annuli onto
`S^1 x [0,1]` carrying the two boundary circles to the two ends; a boundary
homeomorphism then becomes a pair `(alpha_0, alpha_1)` of homeomorphisms
`S^1 -> S^1` (one per end). Such a pair extends to a homeomorphism `S^1 x
[0,1] -> S^1 x [0,1]` **iff `deg alpha_0 = deg alpha_1`**: lift `alpha_i` to
increasing maps `at_i : R -> R` with `at_i(x+1) = at_i(x) + d_i`, so
`d_i = deg alpha_i`; then `at_t = (1-t) at_0 + t at_1` is increasing and
commutes with `+d` exactly when `d_0 = d_1`, and descends to a homeomorphism
`Theta_t` of `S^1`, continuous in `t`; `Psi_m(s, t) = (Theta_t(s), t)` is the
extension. (If `d_0 != d_1`, no path of circle homeomorphisms joins `alpha_0`,
`alpha_1`, so no extension exists.)

*The degree condition holds for `phi`.* Orient the two boundary circles of each
annulus **consistently as longitudes** (both homologous to the core with the
same sign — possible since both boundary circles of an annulus are homologous
to the core). With these orientations: (a) `deg(F(a,.)) = deg(F(b,.)) =: d`,
because `F(a,.)` and `F(b,.)` are homotopic in `A` along `F(s,.)`, `s in [a,b]`,
so they have the same `lambda`-degree, `d = +-1` (the band's degree); (b)
`deg(alpha_0) = deg(alpha_1)`, because the two degree integers differ only by the
signs of the chosen identifications on the two ends, and those signs are equal
when both ends are oriented as longitudes (formally, `iota_* : H_1(cl R) -> Z`
sends `[C_a]` and `[C_b]` to the same generator). Hence `d_0 = d_1` and the
extension exists. Applying it to `phi` gives a homeomorphism `M : B -> cl R`
with `M = F` on `{a,b} x S^1`. **No invariance of domain is used**: `M` is built
from `phi` alone and need not equal `F` in the interior.

**(iv) Gluing.** Put `F~ = H_a` on `{j <= a}`, `M` on `B`, `H_b` on `{j >= b}`.
The three closed pieces cover `A` and meet in `{j = a}`, `{j = b}`, `empty`, and
the three maps agree there (`H_a = F = M` and `M = F = H_b` on the edges), so by
the finite pasting lemma `F~` is continuous. Its images `P_-`, `cl R`, `P_+`
cover `A` (`A = P_- u cl R u P_+`, since `cl R = R u C_a u C_b = A \ (P_- u P_+)`
after removing `0`, `inf`), and meet in `C_a`, `C_b`, `empty`; each piece map is
injective and the overlaps are the images of the domain overlaps, so the
bijectivity bookkeeping gives that `F~` is a bijection. Each image piece is closed
in `A` (`P_{\pm}` are closed discs of `S` minus a point, met the open `A`; `cl R`
is compact) and each restricted map is a homeomorphism onto it, so the finite
pasting lemma applied to `F~^{-1}` shows `F~` is a homeomorphism. The image
identities and `F~({j = a}) = C_a`, `F~({j = b}) = C_b` follow from (i)-(iv).
Finally `P_+ = cl D_b \ {inf} in {j >= J0}` for `J0 = ln eps` where
`{0 < |z| < eps} in cl D_a` (F3 and (0b); `P_+ n {j < J0} in cl D_a n cl D_b =
empty`), and `P_- in {j <= J1}` symmetrically; both are closed in `A`. So (A2),
(A3) hold. QED.

Only Schoenflies (JR2) and Jordan (JR1, via (0a),(0b)) are used. Invariance of
domain is **not** used.

## Lemma C (necessity: the extension forces Schoenflies)

The previous pass argued that the image *identity* (E1) forces Schoenflies. Here
the weaker hypotheses of Lemma A already do; the obstruction is intrinsic.

**Lemma C.** Let `F~ : A -> A` be a homeomorphism such that `F~({j >= b})` is
closed in `A` and bounded below (i.e. `in {j >= J0}` for some `J0`). Put
`Gamma = F~({j = b} x S^1)`, a simple closed curve. Then `cl_S(F~({j >= b}))` is
a closed disc with boundary `Gamma`. In particular, if `F~({j >= b}) = P_+ =
cl D_b \ {inf}` (the task's (E1)), then `cl_S(F~({j >= b})) = cl D_b` (both are
closed, and `cl D_b \ {inf}` is dense in `cl D_b` because `inf in int cl D_b`),
so `cl D_b` is a closed disc with frontier `Fr D_b = C_b` — Schoenflies for
`C_b`. The mirror gives `cl D_a` a disc with frontier `C_a`.

*Proof.* Write `U = F~({j >= b})`. As `F~` is a homeomorphism, `U = F~({j >= b})`
is homeomorphic to `{j >= b} = [b, inf) x S^1 ≅ S^1 x [0, inf)`; it is closed in
`A` and, by hypothesis, bounded below, so it is **not** bounded above (a subset
of `A` closed and bounded in `j` on both sides would be compact, but
`S^1 x [0, inf)` is not compact). Hence the only point of `S \ A = {0, inf}` in
`cl_S(U)` is `inf` (the set is bounded below, so `0` is not a limit point; it is
unbounded above, so `inf` is). Thus `cl_S(U) = U u {inf}`. This is a
compactification of `U` by one point, so it is **the** one-point compactification
of `U ≅ S^1 x [0, inf)`, which is `D^2` (via `(s, t) -> (1/(1+t)) e^{2 pi i s}`,
the added point `inf -> 0`). Here `t = j - b`, so `t = 0` is `Gamma`, sent to the
unit circle, and `t -> inf` (the added point) is sent to `0`; the radius
`1/(1+t)` runs over `(0, 1]`, so `U` maps onto `D^2 \ {0}` and its closure is the
whole disc. Therefore `cl_S(U) ≅ D^2`; under this homeomorphism
`Gamma = F~({j = b} x S^1)` is the boundary circle (image of `S^1 x {0}`) and
`U` is the punctured disc `D^2 \ {0}`. Since `cl_S(U)` is a disc with boundary
`Gamma`, and `inf in cl_S(U) \ Gamma = int(cl_S(U))` (an interior point), the
component of `S \ Gamma` containing `inf` is `int(cl_S(U))`, whose closure is the
disc `cl_S(U)`. That is: `cl_S(U)` is the closure of the `inf`-component of
`S \ Gamma`, a closed disc with boundary `Gamma`.

With `Gamma = C_b`: the `inf`-component of `S \ C_b` is `D_b`, so `cl D_b =
cl_S(U) ≅ D^2`, a closed disc with boundary `C_b`. QED.

**Lemma C for (E1).** If `F~` is a homeomorphism with `F~({j >= b}) = P_+ =
cl D_b \ {inf}` (the task's (E1)), then a fortiori `F~({j >= b})` is closed in
`A` and bounded below, so Lemma C applies: `cl D_b` is a disc. Likewise
`F~({j <= a}) = P_-` gives `cl D_a` a disc. So (E1) alone already forces
Schoenflies, matching the previous pass's obstruction — now with the hypothesis
weakened from the exact image to closed-and-bounded-below.

## Theorem D: the condition is exactly Schoenflies

**Theorem D.** For the band map `F`, the following are equivalent:

  (i) there is a homeomorphism `F~ : A -> A` with `F~({j <= a}) = P_-` and
      `F~({j >= b}) = P_+` (the task's (E1));
  (ii) `cl D_a` and `cl D_b` are closed discs, with `Fr D_a = C_a`,
       `Fr D_b = C_b`.

*Proof.* (ii) ⇒ (i) is Lemma B. (i) ⇒ (ii): `F~({j >= b}) = P_+` is closed in
`A` and bounded below (Part 0), so Lemma C gives `cl D_b` a disc with frontier
`C_b`; symmetrically `F~({j <= a}) = P_-` gives `cl D_a` a disc with frontier
`C_a`. QED.

**Consequences.**

1. **The lemma's condition is Schoenflies.** The task's Lemma A hypotheses carry
   (E1); by Theorem D they hold for the band map iff Schoenflies holds for the
   two edge curves. So the end-preservation lemma, applied to the band map, is
   conditional on **Schoenflies (Thomassen 3.1) and Jordan (Hatcher 2B.1)** for
   `C_a`, `C_b` — **not** on invariance of domain.
2. **Invariance of domain is a consumer's need, not the lemma's.** The barrier
   of [h4-k8-topology-classical-extension-barrier](h4-k8-topology-classical-extension-barrier.md)
   §4 additionally wants `F~ = F` on the whole band `B`, to get `F~(C) = C` for
   the graph orbit `C subset B`. That stronger requirement is the sibling
   [h4-k8-topology-collar-and-gluing](h4-k8-topology-collar-and-gluing.md)'s
   lemma (its Theorem 6), whose sufficiency uses invariance of domain
   (Hatcher 2B.3) to force `F(int B) = R`. End preservation itself never needs
   `F~ = F` in the interior, so the previous pass's "Schoenflies **and**
   invariance of domain" was the condition for that consumer. The **conditional
   that makes Lemma C sharp and exact** is: Schoenflies for `C_a`, `C_b`.
3. **No Schoenflies-free proof exists.** Lemma C shows any homeomorphism to
   which Lemma A applies with the image identity `F~({j >= b}) = P_+` already
   forces `cl D_b` to be a disc. So the condition cannot be removed by choosing a
   different extension, and the obstruction is not an artefact of the radial
   collar.

## How the lemma is used, and why it suffices

The barrier of
[h4-k8-topology-classical-extension-barrier](h4-k8-topology-classical-extension-barrier.md)
3.4 needs: for every `J` there is `J'` with `F~({j > J'})` contained in
`{j > J}`. That is (1.3), with matching quantifiers (`x in {j > J'}` means
`j(x) > J'`). The selection takes a level `J` above the maximum height of the
graph `C` and a test point with `j > max(J', max c)`; the lemma places its image
above `J`, hence in `U+`. The low half is the mirror. No bound on
`|j(F~ x) - j(x)|` and no step bound `S` enters. The program theorem
`a_high_side_test_needs_no_step_bound` checks the final order step.

## Sorries, joins, strict closure, checks

- **Lemma A: no `sorry`.** Every step is shown in words. The refutation-free
  case split (each slab empty or nonempty) and the single-`J'` reduction are
  covered; nothing is dropped.
- **No `sorry` in the program.**
  `uv run chemlean three_bodies/leaves/h4-k8-topology-end-preservation.chem.py`
  prints `ok (12 theorems; resting 12 on assumptions)` and
  `--sorries` prints the same line and lists **no sorry**.
- **Joins by reading (the conditions):** JR1 (Hatcher 2B.1, proof read) and
  JR2 (Thomassen 3.1, proof read) supply Part 0 and Lemma B. JR3 corroborates
  JR1. JR4 (winding) is proved in a sibling. Hatcher 2B.3 is read and used by no
  step of this leaf.
- **Hand joins no program checks:** the topology (continuity, compactness,
  closedness, homeomorphism, the compactification of Lemma C, the annulus
  extension) is proved in words, not in chemlean, which cannot state it.
- **Strict closure: no.** Schoenflies is a theorem read from a source, not
  machine-checked and not re-derived; and no second agent has re-checked this
  file. So `status = proved-conditional`, `strict_closed = false`. Nothing below
  is false or weakened.
- **What strict closure would need.** A sorry-free, fully reproduced,
  second-agent-checked proof of Thomassen 3.1 (and of the Jordan facts of Part 0)
  inside the tree; chemlean cannot carry it.
- `general_theorem.chem.py` was not run for `--sorries`: this leaf touches no
  file it uses. No float run is used; every program number is exact rational.
  Only the two files named at the top were written.
