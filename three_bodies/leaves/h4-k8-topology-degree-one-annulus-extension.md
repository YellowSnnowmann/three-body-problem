# h4: the degree-one lift and the annulus extension, from the return lift

Leaf of core k8-topology. It serves node H (LEAF_B.md sections H, H4 in
particular): the whole-cylinder extension `F~` used by
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) Z4/F3
and by [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md)
steps 1 to 7, and the barrier that
[r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md) takes as
given. Program:
[h4-k8-topology-degree-one-annulus-extension.totum.py](h4-k8-topology-degree-one-annulus-extension.totum.py).

**Verdict: proved-conditional.** The genuinely new part, the **degree-one
lift proved directly from the return lift**, is proved in full by hand below
(Part I). It replaces the refuted shear-chart degree estimate; no shear chart
is used. The second half, the radial-collar extension and its ends (Parts II
to VI), is the r2/r3 construction, and rests on four classical theorems whose
**statements** are named with sources below but whose **proofs were not read
line by line in this pass**. Those four are named `sorry` in the program. So
the degree-one lift is now closed modulo two classical inputs (Jordan +
winding, and the covering-space lifting criterion), and the extension is
`proved-conditional` on Jordan, Schoenflies, invariance of domain and the
pasting lemma. `strict_closed = false`.

## Sources, and what was read

Read in full for this leaf (files in this checkout):

- [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md)
  (statement, steps 1 to 7, joins J1 to J4).
- [r3-k8-topology-schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md)
  sections 2 to 5.
- [r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md)
  (parts (a) to (d)).
- [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
  (table, sections 3 and 4).
- [r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md),
  [r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md),
  [r3-k8-topology-two-curves-three-components](r3-k8-topology-two-curves-three-components.md),
  [r3-k8-topology-local-barrier](r3-k8-topology-local-barrier.md),
  [r3-k8-topology-smooth-jordan-mod2](r3-k8-topology-smooth-jordan-mod2.md).
- [r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md),
  [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md),
  [H-ROUND3.md](H-ROUND3.md), [LEAF_B.md](../../LEAF_B.md) sections H/H6/H7.

Classical theorems used, with read status:

- **(JW) Jordan curve theorem and the winding number of a simple closed
  curve.** An embedded circle in `R^2` (= `S^2` minus a point) has exactly two
  complementary components; the bounded one is a disc; a positively oriented
  simple closed curve has winding number `+1` about points of that disc and
  `0` about points outside its closure. Source: Thomassen, *The
  Jordan-Schoenflies theorem and the classification of surfaces*, Amer. Math.
  Monthly 99 (1992), **Theorem 2.12** (p. 122). **Statement read** (the r3
  Schoenflies leaf read it as page images; I confirmed the wording from an
  online copy of the paper). The **proof was not checked line by line**. The
  winding-number part is standard complex analysis and is **quoted, not read**.
- **(SCHO) Schoenflies / Jordan-Schoenflies.** An embedded circle in `S^2`
  bounds a closed disc, and any homeomorphism of one embedded circle onto
  another extends to a homeomorphism of the plane. Source: Thomassen,
  **Theorem 3.1** (p. 123): "if `f` is a homeomorphism of a simple closed
  curve `C` onto a simple closed curve `C'`, then `f` can be extended into a
  homeomorphism of the whole plane." **Statement read** (confirmed from an
  online copy of the paper, matching the r3 leaf). The **proof was not
  read**; it is a limit of planar graph extensions.
- **(LIFT) Covering-space lifting criterion.** `A = R x S^1` has universal
  cover `p : R^2 -> A`, `p(x,j) = (x mod 1, j)`. A continuous map `g : X -> A`
  from a path-connected, locally path-connected `X` lifts to `R^2` iff
  `g_* pi_1(X) = 0`. Source: Hatcher, *Algebraic Topology*, chapter 1
  (covering spaces). **Quoted, not read.**
- **(IOD) Invariance of domain (Brouwer), dimension 2.** `U` open in `R^2`,
  `f : U -> R^2` continuous and injective, then `f(U)` is open. Source:
  Hatcher, **Theorem 2B.3** (the numbering is the r3 invariance leaf's; that
  leaf says from memory, **not read**). I attempted to fetch Hatcher chapter 2
  (`pi.math.cornell.edu/~hatcher/AT/ATch2.pdf`) and the PDF did not extract
  to text, so **statement quoted, not read this pass**.
- **(PASTE) Pasting lemma** for finitely many closed sets, and "a continuous
  bijection from a compact space to a Hausdorff space is a homeomorphism".
  Standard point-set topology; **read has a self-contained proof** in r3's
  invariance leaf part (c), which I did read. So (PASTE) is **read** (in r3),
  not merely quoted.
- Epstein 1966, Cairns 1951, Moise: **not read, not used.** No float run is
  used. No paper is the sole support of a claim below except through (JW),
  (SCHO), (LIFT), (IOD), each of which is named where it bites.

## Statement

`A = R x S^1` with `S^1 = R/Z`, coordinates `(j, lambda)`; `pi(j,lambda) =
lambda` is the `lambda`-coordinate. `B = [a,b] x S^1`, `a < b`. `F : B -> A`
is continuous and injective. Hypothesis **(SEP)**: there is `m` in `R` with

    F({a} x S^1)  subset  {j < m},      F({b} x S^1)  subset  {j > m}.

Write `C_a = F({a} x S^1)`, `C_b = F({b} x S^1)`, and `F(j,lambda) =
(j_s(j,lambda), Lambda(j,lambda))` with `Lambda : B -> S^1` the
`lambda`-coordinate and `j_s : B -> R` the `j`-coordinate.

**Lemma h4 (degree-one lift).** Under (SEP), after composing with the
reflection `rho(j,lambda) = (j, -lambda)` of `A` if necessary, there are
continuous maps `j_s : B -> R` and `Delta : B -> R` with

    F(j, lambda) = ( j_s(j,lambda),  lambda + Delta(j,lambda) )   (mod 1),

where `Delta` is continuous and `Delta(j, lambda + 1) = Delta(j, lambda)`
(so `Delta` is a function on `B`, not on a cover). Consequently each edge loop
`lambda |-> F(a,lambda)` and `lambda |-> F(b,lambda)` has degree `+1`.

**Theorem h4-ext (annulus extension).** Under (SEP): (1) the closed discs
`bar D_a`, `bar D_b` bounded by `C_a` (side holding `0`) and by `C_b` (side
holding `inf`) are disjoint; (2) `R = S \ (bar D_a u bar D_b)` is connected
and `F(int B) = R`; (3) there are collars `H_a` on `{j <= a}`, `H_b` on
`{j >= b}` agreeing with `F` on the edges; (4) `F~ = H_a` on `{j <= a}`, `F`
on `B`, `H_b` on `{j >= b}` is a homeomorphism of `A` with `F~({j <= a}) =
U_a^- u C_a`, `F~({j >= b}) = U_b^+ u C_b`, and `F~` preserves both ends by
compactness.

Here `z = exp(j + 2 pi i lambda)` identifies `A` with `C \ {0}`, and
`S = C u {inf}` is the Riemann sphere, so `A = S \ {0, inf}`; `U_a^-` is the
component of `A \ C_a` holding `0`, `U_b^+` the component of `A \ C_b`
holding `inf`.

## Part I. The degree-one lift (new; proved by hand)

The old route to the degree-one lift was the shear chart of
[r2-g3-shear-chart-c1-small](r2-g3-shear-chart-c1-small.md), refuted as posed
for `d >= exp(-a/p^3)` (H-ROUND2 G3). It is not used here. The proof below is
the "return lift": it reads the degree off the injectivity of the band map and
the covering space, with no chart and no derivative bound.

### Step 1. The fibre degree is constant

For fixed `j` in `[a,b]`, `lambda |-> F(j,lambda)` is a loop in `A`
(injective, since `F` is). Let `d(j)` in `Z` be the degree of its
`lambda`-coordinate `Lambda(j, .) : S^1 -> S^1`, i.e. `d(j) =
winding_0(C_j)`.

The map `[a,b] x S^1 -> Z`, `(j,lambda) |-> d(j)`, is locally constant: for
`j` near `j_0`, the loops `F(j, .)` and `F(j_0, .)` are homotopic through the
continuous family `(s, lambda) |-> F((1-s) j_0 + s j, lambda)`, and the degree
is a homotopy invariant of loops in `S^1`. (`[a,b]` is connected, so `d(j)` is
constant in `j`.) Write `d` for this value. In particular the edge loops have
degrees `d(a) = d(b) = d`. (No separation is used here, only continuity and
the homotopy invariance of degree; program:
`the_degree_is_constant_along_the_band`.)

### Step 2. (SEP) forces `d != 0`

This is the step the return lift supplies and the shear chart did not; it is
elementary topology, needing only (JW), (LIFT) and the nesting of the boundary
circles of a plane annulus, which follows from (JW).

*Assume for contradiction that `d = 0`.* Then `F_* : pi_1(B) -> pi_1(A)` is
zero (`pi_1(B) = Z` is generated by the fibre circle `{a} x S^1`, whose image
is `F(a,.)` of degree `d = 0`). By (LIFT) there is a lift

    Phi : B -> R^2,     p o Phi = F,      p(x,j) = (x mod 1, j).

`Phi` is continuous, and **injective**: if `Phi(x) = Phi(y)` then
`F(x) = p Phi(x) = p Phi(y) = F(y)`, so `x = y`. So `Phi` is an embedding
`B -> R^2`; its image `Phi(B)` is homeomorphic to the closed annulus
`S^1 x [0,1]`, with boundary `Phi({a} x S^1) u Phi({b} x S^1)`. Let `y`
denote the second coordinate of `R^2` (the `j`-coordinate of `A`); by
construction the second coordinate of `Phi` equals `j_s = j o F`, so the
separation hypothesis reads

    sup_{Phi({a} x S^1)} y  <  m  <  inf_{Phi({b} x S^1)} y.        (SEP')

Let `C~_a = Phi({a} x S^1)`, `C~_b = Phi({b} x S^1)`, two embedded circles in
`R^2`. For a simple closed curve `Gamma` in `R^2` let `D(Gamma)` be the
bounded open disc it bounds (JW); then `sup_{D(Gamma)} y = sup_{Gamma} y` and
`inf_{D(Gamma)} y = inf_{Gamma} y`, because `D(Gamma) u Gamma` is compact and
a topmost (or bottommost) point cannot be interior to the open set
`D(Gamma)`. Hence, by (SEP'),

    D(C~_a)  subset  {y < m},     D(C~_b)  subset  {y > m}.          (up/down)

**Nesting.** The image `Phi(B)` is a closed annulus embedded in `R^2`; such a
set separates `R^2` into exactly two components, and its two boundary circles
are nested: one of `C~_a subset D(C~_b)` or `C~_b subset D(C~_a)` holds.
(Standard, from (JW): take a core circle of the annulus; it is a simple closed
curve, its bounded disc contains the inner boundary circle and is contained in
the disc bounded by the outer one.)

If `C~_a subset D(C~_b)`, then `C~_a subset D(C~_b) subset {y > m}` by
(up/down), contradicting (SEP'). If `C~_b subset D(C~_a)`, then `C~_b subset
D(C~_a) subset {y < m}`, contradicting (SEP'). Both cases are impossible.
Hence `d = 0` is false, i.e. `d != 0`.

### Step 3. `d = +1` after orienting

Since `d != 0`, the edge loop `C_a` is an embedded circle in `A = C \ {0}`
that is essential in the annulus: `0` lies in its bounded component. By (JW)
the winding number of a simple closed curve about a point of its bounded
component is `+1` or `-1`. So `d = winding_0(C_a) = +-1`. Compose `F` with
the reflection `rho(j,lambda) = (j,-lambda)` if `d = -1`: `rho` is a
homeomorphism of `A` preserving `{j<m}` and `{j>m}`, and `rho o F` has fibre
degree `+1`. Relabel. From now on `d = +1`. (Program:
`the_edge_loop_lambda_coordinate_rises_by_one` checks the arithmetic
`(lambda+1+Delta) - (lambda+Delta) = 1`.)

### Step 4. The lambda-form

Define `Psi : B -> S^1` by `Psi(j,lambda) = Lambda(j,lambda) - lambda` (mod
1). On each fibre `{j} x S^1`, `Psi(j, .)` has degree `deg Lambda(j,.) - 1 =
d - 1 = 0`. Hence `Psi_* pi_1(B) = 0`, and by (LIFT) applied with target
`S^1 = R/Z` (its universal cover is `R -> R/Z`) there is a continuous lift

    Delta : B -> R,     Delta(j,lambda) = Psi(j,lambda)  (mod 1).

Since `Delta` is a function on `B = [a,b] x S^1`, it is automatically
`lambda`-periodic: `Delta(j, lambda + 1) = Delta(j, lambda)` as
`(j,lambda+1) = (j,lambda)` in `B`. Unwinding, `Lambda(j,lambda) = lambda +
Delta(j,lambda)` mod 1, i.e.

    F(j, lambda) = ( j_s(j,lambda),  lambda + Delta(j,lambda) )   (mod 1),

with `Delta` continuous and periodic. This is the degree-one lift. Both edge
loops have degree `d = +1`. **Part I is proved**, resting only on (JW) and
(LIFT) (and the nesting fact, itself from (JW)) — no shear chart, no derivative
bound, no area form.

**Remark on the task's hypothesis.** (SEP) is used only in Step 2 (to force
`d != 0`). Continuity and injectivity alone do **not** force it: the map
`(j,lambda) |-> (j_s, lambda)` with `j_s` chosen so that `Phi(B)` is a small
ring in the plane (a null-homotopic annulus) is continuous and injective with
`d = 0`. Such a map cannot satisfy (SEP) — Step 2 is exactly the statement
that a null-homotopic band cannot have its two edges on opposite sides of a
level. The program records the order chain as
`separation_contradicts_a_nested_band`.

## Part II. The two edge discs are disjoint; `R` is connected

Same as [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md)
steps 1 to 4, read in full, restated with the sources. Using `z = exp(j + 2 pi
i lambda)`, `A = S \ {0, inf}`. By Step 3 each of `C_a`, `C_b` is an essential
embedded circle, and by (JW) `S \ C_a = D_a u E_a` has two components, with
`0` in `D_a`, `inf` in `E_a`; likewise `S \ C_b = D_b u E_b` with `inf` in
`D_b`, `0` in `E_b`. By (SCHO) the closures `bar D_a`, `bar D_b` are closed
discs, `0` in the interior of `bar D_a`, `inf` in the interior of `bar D_b`.

- **Step 2 of r2 (which side).** The set `{j >= m}` is a closed half-cylinder,
  connected, misses `C_a` (which lies in `{j < m}` by (SEP)), and reaches
  `inf`; so `{j >= m}` lies in one component of `S \ C_a`, namely `E_a`
  (the one holding `inf`). Hence `C_b subset {j > m} subset E_a`, so
  `C_b subset E_a`, and, dually, `C_a subset E_b`. Then `bar D_a` is
  connected, misses `C_b`, and holds `0`, so `bar D_a subset E_b`; and
  `bar D_b subset E_a`. Since `E_a`, `E_b` are the components holding `inf`
  and `0` respectively and are disjoint, `bar D_a` and `bar D_b` are
  **disjoint**. (Only (JW) for the two-component split, and connectedness, are
  used.)
- **`R` is connected.** `R = S \ (bar D_a u bar D_b)` is `S` minus two
  disjoint closed discs, i.e. the region between them; it is connected. A
  proof is r3's
  [two-curves-three-components](r3-k8-topology-two-curves-three-components.md)
  (Mayer-Vietoris on `S = (S \ C_a) u (S \ C_b)`, resting on (JW) and the
  reduced Mayer-Vietoris sequence, quoted there). This is (1), (2) of h4-ext.
  In this leaf the connectedness of `R` is used only in Part III; the program
  names the two-component split, via `jordan_curve_separation_and_winding_number`
  and `nested_boundary_circles_of_a_plane_annulus`.

## Part III. `F(int B) = R` (invariance of domain)

Same as r2 step 4 and r3's invariance leaf parts (a), (b), read in full.
`F(int B)` is connected (continuous image of the connected open annulus), and
by r2 step 3 it lies in `R`. By (IOD) (via a chart of the covering `R x R ->
R x S^1`, r3 part (a)), `F(int B)` is open in `A`, hence open in `R`. Also
`F(int B) = F(B) n R`: `subset` is clear, and a point `F(y)` in `F(B) n R`
cannot have `y` on an edge, since then `F(y)` would lie on `C_a u C_b` and so
in `bar D_a u bar D_b`, which misses `R`; so `y in int B`. As `B` is compact
and `A` Hausdorff, `F(B)` is compact, hence closed; so `F(int B) = F(B) n R`
is closed in `R`. A nonempty subset of the connected space `R` that is open
and closed is all of `R`. So `F(int B) = R`, and `F(B) = R u C_a u C_b`.
(r3 parts (b), (c3), read.) This rests on (IOD).

## Part IV. The radial collars (Schoenflies)

Same as r2 steps 5, 6, rechecked in r3 sections 3, 4. By (SCHO) there is a
homeomorphism `Psi` of `S` with `Psi(bar D_a) = bar Delta` (closed unit disc),
`Psi(D_a) = Delta`, `Psi(C_a) = T`, and `Psi(0) = 0`; the normalisation of
`Psi(0)` to `0` is by the disc automorphism `phi_q(w) = (w-q)/(1 - conj(q) w)`
(r3 3.1), which preserves `T`. Then `g = Psi o F(a, .) : {j=a} -> T` is a
homeomorphism (continuous bijection of compacta), and

    H_a(j,lambda) = Psi^{-1}( e^{j-a} g(lambda) ),   j <= a,

is a homeomorphism of `{j <= a}` onto `U_a^- u C_a`, equal to `F` on
`{j = a}` (r3 3.4; program `the_two_collars_meet_f_on_the_edges`). The high
collar `H_b` is the same under `w = 1/z`, a homeomorphism of `S` swapping `0`
and `inf` (r3 section 4). This rests on (SCHO). (Program
`schoenflies_gives_the_radial_collars`.)

## Part V. Gluing: bijectivity, inverse continuity

Same as r2 step 7 and r3 part (c). `A` is the union of the three closed sets
`{j <= a}`, `B`, `{j >= b}`, which agree on the overlap circles `{j = a}`,
`{j = b}`; by the pasting lemma `F~` is continuous. The image pieces
`U_a^- u C_a`, `F(B) = R u C_a u C_b`, `U_b^+ u C_b` cover `A` and are
pairwise disjoint except in `C_a`, `C_b`, where the three maps agree and are
injective; so `F~` is a bijection (r3 part (c3)). The image pieces are closed
in `A`, and `F~^{-1}` restricts to continuous maps on each (`H_a^{-1}`,
`H_b^{-1}`, `F^{-1}` on the compact `F(B)`); by the pasting lemma `F~^{-1}` is
continuous. So `F~` is a homeomorphism. This rests on (PASTE) (read in r3).

## Part VI. End preservation by compactness

Same as r2 step 7 and r3 part (d), read in full. Fix `J`. `bar D_a` is a
neighbourhood of `0`, so it holds `{j < J0}` for some `J0`, and it is disjoint
from `bar D_b`, so `U_b^+ u C_b subset {j >= J0}`. Then `K = (U_b^+ u C_b) n
{j <= J}` is closed in `A` and lies in the compact `[J0, J] x S^1`, hence is
compact. Its preimage `F~^{-1}(K)` is compact, and `j` is bounded above on it
by some `s`; put `J' = max(b, s)`. If `j(x) > J'` then `F~ x in U_b^+ u C_b`,
and `j(F~ x) <= J` would force `x in F~^{-1}(K)`, hence `j(x) <= J'`, a
contradiction; so `j(F~ x) > J`. The low end is the same with `-j`. This is
(4) of h4-ext, by compactness. (Program `the_two_collars_meet_f_on_the_edges`
and the margin arithmetic.)

## What is shown, and what is joined by reading

- **Shown in full (Part I):** the degree-one lift and the `lambda`-form of
  `F`, from the return lift. Inputs: (JW) and (LIFT), each named.
- **Shown from named sources:** Parts II, III, IV, V, VI reproduce the r2/r3
  construction, whose only nontrivial inputs are (JW), (SCHO), (IOD) and
  (PASTE). No shear chart, no global Lipschitz estimate, no Banach fixed
  point, no area form, no symplectic extension is used.
- **Joined by reading, not checked:** (JW) and (SCHO) proofs (statements
  read); (LIFT) and (IOD) (quoted only). None was verified line by line. The
  nesting fact of the boundary circles of a plane annulus is derived from
  (JW) in Step 2 but not re-proved.
- **Not shown:** the program's six `sorry`, which are exactly (JW), the
  nesting fact, (LIFT), (SCHO), (IOD), and (PASTE). Nothing else is missing.

## Relation to the audit route

[r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
shows that the **barrier** for h5/G3 needs none of (JW), (SCHO), (IOD): it
builds the global map `f = id + b` by Banach (its section 3), uses graph
separation (T1 to T3) and the IVT. That route is cheaper **if** the `d`-uniform
Lipschitz bound `Lip b < 1` holds on the whole extended cylinder, which is the
open item of G2/G3. This leaf is the alternative that needs **no uniform
Lipschitz bound**: it gets the global extension `F~` from the band map alone,
via (SEP) and the classical theorems. So the two routes trade the open Banach
estimate against four read-only classical joins; neither is unconditional, and
this leaf does not overrule the audit. For the barrier it supplies the object
`G~` that
[r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md) uses, with the
degree-one edge loops it needs (its hypothesis S).

## Checks

`uv run totum three_bodies/leaves/h4-k8-topology-degree-one-annulus-extension.totum.py`
runs the arithmetic theorems and ends "not finished" with six `sorry`, listed
in the program header. `--sorries` on the program lists the six named
sorries. `--sorries` on `general_theorem.totum.py` was not run; the full test
suite and ruff belong to the final judge. No other file was edited. A float
run is not used; every number above is exact arithmetic or a theorem name.
