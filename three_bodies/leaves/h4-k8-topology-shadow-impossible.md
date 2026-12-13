# h4-k8-topology-shadow-impossible: the barrier is exactly "the map does not swap the ends"

Leaf of core **k8-topology** (round 4, from H4 into K8), kind reduction
(tractability 5/5). Program:
[h4-k8-topology-shadow-impossible.chem.py](h4-k8-topology-shadow-impossible.chem.py)
(scalar arithmetic and order only; no `sorry`).

It serves [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md)
step 4 (its join Z4 and its worry F3), [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
section 5 (iii), (iv), [h44-shadow-and-crossing](h44-shadow-and-crossing.md)
section 5, and the parent
[h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md).

**Verdict: proved-conditional, and sharper than the earlier passes.** The barrier
that an orbit keeps the side of its circle is proved here for the graph case, and
**characterised**: for a homeomorphism `f` of the cylinder that preserves a
graph `C`, the barrier holds if and only if `f` does not swap the two ends of the
cylinder. So the barrier is *exactly* end preservation; bounded `T`-displacement
is one sufficient certificate for it, and the contraction form `f = id + b` of
the route supplies it a second way (through an isotopy to the identity). The
topological input is therefore neither Jordan, Schoenflies, invariance of domain
nor a winding number, and it **cannot be any of them**: the barrier is false for
topological homeomorphisms that swap the ends, and a new counterexample that is
orientation preserving and area preserving shows no symmetry of `f` rescues it.
Conditionality is entirely in supplying the circle (Herman, a `sorry` in h43) and
the contraction (the `d`-uniform bound of the normal form); neither is topology.

**Strict closure: no.** The barrier itself is complete (no `sorry`, no missing
case, every counterexample exact); the two reasons it is not closed are the read
joins of section 2 and the absence of a second-agent check, in section 11.

## 0. What the earlier passes did, and what this pass adds

**First pass.** `C = graph(c)`, `c` continuous, `f(C) = C`, `f` a homeomorphism
with `|T(f x) - T(x)| <= B`; then `f(U±) = U±` and every orbit keeps its side.
Correct, and the proof used `c` at every step.

**Second pass (kept as the theorem of section 8).** The graph hypothesis was
dropped from the barrier: any closed `C` whose complement is two components with
the two ends in different ones, `C` invariant, `f` a homeomorphism with bounded
`T`-displacement. It showed bounded displacement, invariance and the ends
condition are each necessary, by three counterexamples, and named the analytic
`d`-uniform bound as the only open input.

**This pass.** Three changes, all new.

1. **A characterisation, not a sufficient condition.** For the graph case the
   barrier is proved **equivalent** to one qualitative fact, end preservation
   (EP, section 2): the two ends of the cylinder are not swapped. Lemma A
   is `f(U+) = U+` from EP; Lemma B is the converse, EP from the barrier,
   by a compactness argument. The earlier passes only had the implication that
   bounded displacement gives the barrier.
2. **The route's contraction gives EP without any displacement hypothesis.** If
   `f = id + b` with `b` periodic and `Lip b <= k < 1` (the route's `(B)`), the
   linear homotopy `f_s = id + s b` is an isotopy to the identity through
   homeomorphisms of `Z` (Lemma C), and an isotopy to the identity preserves the
   ends. So `(DISP)` is not an extra input: it is implied. The only use of `b` is
   the existence of the homeomorphism and its isotopy class, not a size bound.
3. **The obstruction is pinned as an end swap, and no symmetry hides it.** A new
   counterexample, `f(lambda, T) = (-lambda, -T)`, fixes the graph `{T = 0}`,
   swaps the sides, and is **orientation preserving and area preserving**; unlike
   the earlier reflection `(lambda, T) -> (lambda, -T)` it cannot be excluded by
   any area, symplectic or orientation argument. Every side swap fails EP, and EP
   is all the graph case needs, so the obstruction is exactly the swap and
   nothing topological removes it.

The gain is a decoupling and a sharper negative result: the barrier is not a
theorem of topology about the circle; it is a theorem about how the specific map
`f` acts on the ends, and the route supplies that only through `(B)`.

## 1. Sources, and whether they were read

"Read" means opened and followed in this worktree. No external paper was opened
for this leaf. A float run is a guess, not a proof; none is used.

| Source | Status | What it supplies |
|---|---|---|
| [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7 | **read** | the place of H4/H5/k8 |
| [H-README.md](H-README.md) | **read** | status words and the strict-closure rule |
| [H-ROUND3.md](H-ROUND3.md) section k8 | **read** | the round-3 audit verdicts and obligations |
| [r3-k8-topology-audit-global-extension.md](r3-k8-topology-audit-global-extension.md) | **read in full** | the preferred global route; Jordan, Schoenflies, invariance of domain and winding off path |
| [h4-k8-topology-elementary-graph-separation.md](h4-k8-topology-elementary-graph-separation.md) | **read in full** | T1 to T3 (Lemmas 0, 1, 3) from the definitions; the shear `Psi`; `U±` open, connected, two components; the extrema; its part (c), the barrier from end preservation |
| [h4-k8-topology-global-barrier-endpoint.md](h4-k8-topology-global-barrier-endpoint.md) | **read in full** | the parent lemma and its four inputs (B), (G), (R1), (S) |
| [h4-k8-topology-banach-cylinder-homeomorphism.md](h4-k8-topology-banach-cylinder-homeomorphism.md) | **read**, statement and joins | `f = id + b` periodic with `Lip b <= k < 1` is a homeomorphism of `Z`; `|b_T| <= B` |
| [h4-k8-topology-centred-global-lipschitz.md](h4-k8-topology-centred-global-lipschitz.md) | **read**, sections 0 to 8 | the `d`-uniform `Lip b <= 1/100`; its inputs H1 to H5 and its one program `sorry` |
| [h5-graph-crossing-contradiction.md](h5-graph-crossing-contradiction.md) | **read in full** | the trimming, the shadow ends, the strip `3.3 < c < 3.7`, Z4's end preservation |
| [h44-shadow-and-crossing.md](h44-shadow-and-crossing.md) | **read**, header, S1 to S5, R, C1, sections 4, 5 | S4 (`f` a homeomorphism moving `T` by at most 1, keeping both ends); C1 (an essential invariant circle) |
| [h43-herman-hypotheses-and-separation.md](h43-herman-hypotheses-and-separation.md) | **read**, sections 3 to 5 | C1 is a graph over `T` (section 4); Herman's theorem a `sorry` (S); end preservation used in section 5 |
| note 184 | **read** sections 1, 4, 5; 2, 3 only through the leaves above | the invariant circle, the strip, the shadow and crossing |
| notes 185 to 187, Hatcher, Herman, Thomassen, Lazzarini | **quoted only, not read** | nothing here rests on them |

The textbook facts used are T1 to T3 below, each proved in
[h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md)
from the definitions of continuity and connectedness, and not read from a paper.
Lemma 4 (extreme values) and the foundations F0 to F2 (the order of `R`, the
quotient `S^1 = R/Z`) are as in that leaf.

## 2. The object and the hypotheses

`Z = S^1 x R` with coordinates `(lambda, T)`.

- **(F) the map.** `f : Z -> Z` is a homeomorphism.
- **(C) the circle.** `C = graph(c) = {(lambda, T) : T = c(lambda)}` for a
  continuous `c : S^1 -> R`, and `f(C) = C`. Put `U+ = {T > c(lambda)}`,
  `U- = {T < c(lambda)}`, and `M = max c`, `m = min c` (Lemma 4).
- **(SEP) separation.** `Z \ C = U+ ⊔ U-`, with `U+`, `U-` open, connected and
  nonempty, and `{T > M} ⊆ U+`, `{T < m} ⊆ U-`. For a graph this is part (a) and
  (b) of the graph-separation leaf (section 3 here).
- **(EP) end preservation.** For every `J` there is `J'` with
  `f({T > J'}) ⊆ {T > J}`. (EP is stated for the upper end; the lower end is the
  same statement after `T -> -T`, and is used for `U-`.)
- **(B) the contraction form.** `f = id + b` on the lift `R^2`, `b` continuous,
  `b(lambda + 1, T) = b(lambda, T)`, `|b_T| <= B`, `Lip b <= k < 1`. This is the
  route's input: h44 S4, h41 A1/A2, h43 5(i). It supplies **(F)** by Banach and
  is the sole external analytic input.

**Joins made by reading** (statements of other leaves, not derived here):

- **(B).** The normal-form statement that the base map is `id + b` with `b`
  continuous, periodic, bounded and `Lip b <= k < 1`. Read from h44 S4 / h41 /
  h43; its `d`-uniform content is the open item of section 10.
- **(C).** The invariant circle, a graph of a continuous `c`. Herman's theorem
  is a `sorry` in h43; h43 section 4 records that the curve is a graph over `T`.
- **(S) the shadow.** h5 gives one orbit `g_0, ..., g_n` of this `f`
  (`g_{j+1} = f(g_j)`) with `g_0 in U+` and `g_n in U-`, or the reverse. From h5
  Z1, Z4, step 3 and h44 sections 4 and 5; h44 section 4 defines `g_j =
  f^(j-m0)(g_m0)`, an exact orbit. Read, not derived here.

## 3. The elementary toolkit and the graph separation

T1, T2, T3 are Lemmas 0, 1, 3 of the graph-separation leaf, proved there from the
definitions; they are cited, not reproved.

- **T1 (image).** The continuous image of a connected set is connected.
- **T2 (products and intervals).** `S^1`, the intervals of `R`, and a product of
  connected spaces are connected. So `S^1 x (0, inf)` and `S^1 x (-inf, 0)` are.
- **T3 (disjoint open).** A connected subset of a disjoint union of two open sets
  lies in one of them. Consequently a disjoint union of two open connected
  nonempty sets has exactly those two components.

For completeness, the graph separation, reproduced from that leaf. The map
`Psi(lambda, T) = (lambda, T - c(lambda))` is a homeomorphism of `Z` with inverse
`(lambda, T) -> (lambda, T + c(lambda))` (T1); it sends `C` to `S^1 x {0}`,
`U+` to `S^1 x (0, inf)`, `U-` to `S^1 x (-inf, 0)`. So `U+`, `U-` are open
(preimages of open sets), connected (images of connected sets under the inverse),
nonempty, disjoint, and `Z \ C = U+ ⊔ U-`; by T3 they are the two components.
By Lemma 4, `M = max c`, `m = min c` exist; if `T > M` then `T > M >= c(lambda)`
for every `lambda` (program: `a_level_above_the_maximum_of_c_misses_the_graph`),
so `{T > M} ⊆ U+` and `{T < m} ⊆ U-`. Both are connected by T2.

## 4. The barrier from end preservation

**Lemma A.** Assume (F), (C), (EP). Then `f(U+) ⊆ U+` and `f(U-) ⊆ U-`.

*Proof.* `U+` is connected (section 3). `f(U+)` is connected by T1. It misses
`C`: if `f(x) in C` with `x in U+`, then `f(x) in C = f(C)`, so `f(x) = f(z)`
with `z in C`, and injectivity gives `x = z in C`, contradicting `x in U+`. So
`f(U+) ⊆ Z \ C = U+ ⊔ U-`, and by T3 `f(U+) ⊆ U+` or `f(U+) ⊆ U-`.

Apply (EP) with `J = M`: there is `J'` with `f({T > J'}) ⊆ {T > M}`. Pick
`x in Z` with `T(x) > max(J', M)` (exists, `T` ranges over `R`). Then `x in U+`
(since `T(x) > M >= c(lambda(x))`) and `x in {T > J'}`, so
`f(x) in {T > M} ⊆ U+`. Hence `f(U+)` meets `U+`, so `f(U+) ⊆ U+` (the two sides
are disjoint). The same argument with the lower ray and `m` in place of the upper
ray and `M` gives `f(U-) ⊆ U-`. (Programs:
`a_high_point_beyond_the_upper_threshold_is_carried_above_it`,
`one_threshold_serves_the_end_and_the_graph`.) QED

Two remarks. First, only *one* ray in `U+` is used, not the whole end: EP places
that ray in `U+`. Second, the minimal map hypotheses are weaker than a
homeomorphism: continuous and injective suffice for the two inclusions; openness
of `f`, surjectivity and `f^-1` are not used here. They are used in section 7 for
the equality and the backward direction.

## 5. The barrier is exactly end preservation

**Lemma B.** Assume (F), (C) and the **conclusion** `f(U+) = U+`. Then (EP)
holds: for every `J` there is `J'` with `f({T > J'}) ⊆ {T > J}`.

*Proof.* Let `J` be given. Suppose the conclusion is false: for every `n` there
is `x_n` with `T(x_n) > n` and `f(x_n) not in {T > J}`, i.e. `T(f(x_n)) <= J`.
For all large `n` (namely `n > M >= c(lambda(x_n))`) we have `x_n in U+`, so
`f(x_n) in f(U+) = U+`, i.e. `T(f(x_n)) > c(lambda(f(x_n))) >= m`. Hence
`T(f(x_n)) in (m, J]` for all large `n`, and the points `f(x_n)` lie in the
**compact** set `S^1 x [m, J]`. Pass to a subsequence with `f(x_n) -> q in
S^1 x [m, J] ⊆ Z`. Since `f^-1` is continuous on `Z` (F), `x_n = f^-1(f(x_n)) ->
f^-1(q)`, so `T(x_n)` is bounded, contradicting `T(x_n) > n -> inf`. Hence
`f^-1({T > J})` contains `{T > J'}` for some `J'`, which is (EP). QED

Combining Lemmas A and B: **for a homeomorphism `f` of `Z` that preserves
a graph `C` of a continuous `c`, the barrier `f(U+) = U+` holds if and only if
`f` preserves the upper end of `Z`.** Equivalently, the barrier fails if and only
if `f` swaps the two ends. No circle-theoretic hypothesis (Jordan, Schoenflies,
invariance of domain, winding) can decide it, because it is a statement about the
ends, and section 9 exhibits homeomorphisms that swap them while preserving a
graph.

## 6. The route's contraction supplies the ends

**Lemma C (isotopy).** Assume (B). Then `f` is isotopic to the identity through
homeomorphisms of `Z`.

*Proof.* For `s in [0, 1]` put `f_s = id + s b` on the lift. Its `T`-part and
`lambda`-part are continuous; `s b` is periodic in `lambda`, so `f_s` descends to
`Z`. Its Lipschitz constant is `s k <= k < 1`, so by Banach (`x -> y - s b(x)` is
a contraction of `R^2`, the same argument as (B) used for `s = 1`) each `f_s` is
a bijection of the lift, hence of `Z`, with continuous inverse. The map
`(s, x) -> f_s(x)` is continuous, so `s -> f_s` is a path in the homeomorphism
group from `id` to `f`. QED

**Corollary D.** (B) implies (EP). Two proofs.

(a) Directly, from the displacement bound: `|b_T| <= B` gives
`f({T > J + B}) ⊆ {T > J}`, which is (EP) with `J' = J + B`.

(b) From the isotopy alone, without `|b_T| <= B`: the homotopy `s -> f_s` is a
path in the homeomorphism group from `id` to `f`, so
`s -> (the permutation of the two ends of `Z` that `f_s` induces)` is a map from
the connected set `[0, 1]` to the two-element set, hence constant; at `s = 0` it
is the identity, so `f` fixes each end. Fixing the upper end is exactly (EP): the
sets `{T > J}` are a neighbourhood basis of that end, so for every `J` the open
set `f^-1({T > J})` contains a ray `{T > J'}` for some `J'`. QED

Thus the barrier of the route needs from `(B)` only: the map is a homeomorphism
(F, from `Lip b < 1`), and it is isotopic to the identity (Lemma C, same
hypothesis). The displacement bound `|b_T| <= B` of the earlier passes is neither
extra nor stronger: it is one route to (EP), and Lemma C is another. The
contraction hypothesis is what actually does the work, and it is the analytic
input of section 10.

## 7. The full barrier, side constancy, and the shadow

Assume (B), hence (F) and, by Corollary D, (EP). By Lemma A,
`f(U+) ⊆ U+` and `f(U-) ⊆ U-`. Since `f` is a bijection and `Z = U+ ⊔ U- ⊔ C`
with `f(C) = C`:

    U+ = f(Z) n U+ = f(U+) ⊔ (f(U-) n U+) ⊔ (f(C) n U+) = f(U+),

the second and third terms empty by `f(U-) ⊆ U-` and `f(C) = C`. So
`f(U+) = U+`; similarly `f(U-) = U-`; and applying `f^-1`, `f^-1(U±) = U±`.

**Side constancy.** Let `g_{l+1} = f(g_l)` for every integer `l`. If `g_0 in U+`
then `g_l in U+` for all `l >= 0` (induction, `f(U+) = U+`) and all `l <= 0`
(the induction with `f^-1(U+) = U+`). The same with `U-`, and `g_0 in C` gives
`g_l in C` for all `l`. Since the three sets are disjoint and cover `Z`, the side
of `g_l` is constant in `l`. In particular **no orbit meets both `U+` and `U-`**.

**Assembly with h5's shadow.** Take the exact orbit `g_0, ..., g_n` of (S). By
section 4 (its arithmetic reproduced in the program), the first retained node has
`j >= 4` and the last has `j <= 3`, the orbit is within `delta < 1/10` of them,
and `C` lies in `3.3 < c < 3.7`: so `g_0 in U+` and `g_n in U-` (or the reverse,
section 3 and h5 step 3; programs
`the_upper_shadow_end_lies_above_the_circle`,
`the_lower_shadow_end_lies_below_the_circle`). But the side of `g_0` is constant
along the orbit, so `g_n in U+`, contradicting `g_n in U-`. Hence no such segment
exists: no safe prefix has `t = 5d` at one time and `t = 2d` at another, nor the
reverse (h5 Claim T locates the traverse; that is part of (S), not of this
lemma). This is the barrier conclusion the parent asks for, now with the least
join (its F3 replaced by Lemma C and no step bound `S`).

## 8. The theorem in the earlier form, kept as a corollary

For reference, the barrier also holds under bounded `T`-displacement for **any**
closed separating `C`, not only a graph. Assume (F), (C) `f(C) = C` for a closed
`C`, (SEP) `Z \ C = U+ ⊔ U-` with `U±` open connected nonempty, (ENDS)
`{T > J+} ⊆ U+`, `{T < J-} ⊆ U-`, and (DISP) `|T(f x) - T(x)| <= B`. Then
`f(U±) = U±`. The proof is Lemma A with the ray `{T > J+}` in place of
`{T > M}`: the image of a point above `J+ + B` lies above `J+`, hence in `U+`;
connectedness and T3 place `f(U+)`; symmetry and bijectivity give the equality.
A graph supplies (SEP) and (ENDS) with `J+ = M`, `J- = m`, so this contains
section 7. It uses no graph, no derivative and no intermediate value theorem. The
earlier passes proved exactly this; this pass adds sections 5, 6 and 9.

## 9. Sharpness: four counterexamples, and why topology cannot help

All four are exact, on `Z = S^1 x R`. Each shows one hypothesis of the graph-case
barrier cannot be dropped.

1. **(EP)/(DISP) is needed, and no symmetry replaces it.** `c = 0`, so
   `C = {T = 0}`, and `f(lambda, T) = (-lambda, -T)`. Then `f` is a
   homeomorphism (its own inverse), `f(C) = C`, and it swaps the sides: `T > 0`
   gives `-T < 0` (program: `a_reflection_of_both_coordinates_swaps_the_sides`),
   so `f(U+) = U- != U+`. Its Jacobian has determinant `(-1)(-1) = +1`
   (program: `the_reflection_of_both_coordinates_is_orientation_preserving`), so
   it is **orientation preserving**, hence **area preserving**; and its
   `T`-displacement `|(-T) - T| = 2|T|` is unbounded, so (EP) and (DISP) both
   fail. This is the sharpening over the earlier reflection
   `(lambda, T) -> (lambda, -T)` (program:
   `an_unbounded_T_displacement_is_needed_for_a_side_swap`), which is
   orientation reversing: a swap of a graph by an area-preserving,
   orientation-preserving map exists, so no conservation law forbids it. The only
   thing that forbids it is (EP).
2. **(C) is needed.** `C = {T = 0}`, `f(lambda, T) = (lambda, T + eps)`. Bounded
   displacement `eps`, (SEP) and (ENDS) hold, but `f(C) = {T = eps} != C`; the
   orbit of `(lambda, 0)` runs `U-`, `C`, `U+` (program:
   `forgetting_c_at_one_node_moves_a_point_off_the_circle`).
3. **A graph (or (ENDS)) is needed, not just (DISP).** The half-turn
   `f(lambda, T) = (lambda + 1/2, T)` preserves the two-seam set
   `C = ({0} u {1/2}) x R`, which is **not** a graph, and swaps the two strips
   `U+ = (0, 1/2) x R`, `U- = (1/2, 1) x R`, with `T`-displacement `0`. So
   (F), (C), (SEP), (DISP) hold and the barrier is false; (ENDS) fails because
   `{T > J}` always meets the seam `{lambda = 0}` (program:
   `the_half_turn_swaps_the_two_arcs`).
4. **(F)'s injectivity is needed.** `C = {T = 0}`, and `f(lambda, T) =
   (lambda, 0)`, the projection onto the circle. It is continuous with
   `f(C) = C`, but not injective: `f(U+) = C`, so the step "`f(U+)` misses `C`"
   of Lemma A fails and the barrier conclusion `f(U+) = U+` is false. Injectivity
   is used in Lemma A exactly to make `f(U+)` miss `C`.

**Why no topological theorem helps.** Lemmas A and B show the barrier is
equivalent to (EP), a statement about the ends. Counterexample 1 is a
homeomorphism, so the barrier is **false as a statement of topology**: no theorem
provable from (F), (C) and (SEP) alone can give it. The audit's replacement of
Jordan, Schoenflies, invariance of domain and winding by graph separation is
therefore not merely a simplification; those theorems are on the wrong kind of
statement, and the barrier needs the analytic input `(B)` that fixes the ends.

## 10. The residual: the precise obstruction

Everything unproved is in supplying the hypotheses, and none of it is topology.

- **(B), the analytic input (the only open one).** `f = id + b`, `b` continuous,
  periodic, `|b_T| <= B`, and `Lip b <= k < 1` on the whole cylinder. Its `d`
  dependence is the obstruction: in the chart `T = t/p^12` the order-`k` twist
  derivative has `d`-exponent `-(3/2 + k) < 0`, which grows like a power of
  `1/d`; in the centred chart `T = t/(c p^12 d^(5/2))` it has `d`-exponent
  `3(k-1)/2 >= 0`, `d`-free (programs
  `the_naive_chart_d_exponent_is_negative`,
  `the_centred_chart_d_exponent_is_nonnegative`). So the centred chart is the
  minimal one (note 185's `T' = j eps^-12` is `d`-free too but over-rescaled).
  With the centred chart, `Lip b < 1` follows from H1 to H5 of the centred-
  Lipschitz leaf: H2 (centred twist) is conditional on note-185 readings and its
  possible `1/W` pole; H1 (CH-lambda), H3 (`d`-free remainder) and H4 (drift rate
  `c0 > (q+3/2)a`) are open obligations of the k2/k3 audits. This is the same
  obstruction the audit records (its section 6, obligations 1 and 2), restated:
  the barrier adds nothing to it and cannot substitute for it.
- **(C).** `C` is an `f`-invariant graph of a continuous `c`. Herman's theorem is
  a `sorry` in h43; h43 section 4 gives the graph form. Without (C) the barrier
  says nothing.
- **(G).** Graph separation (T1 to T3) is proved in the graph-separation leaf;
  no join remains there.

**What closed.** The topological content of the barrier is complete and sharp:
graph separation, the two inclusions, the equality, side constancy, the assembly
with the shadow, the characterisation by (EP), and the necessity of each
hypothesis. The k8 obligation "prove the barrier conclusion and put Jordan,
Schoenflies, invariance of domain and winding off the path" is settled here for
the graph case, with the four topology theorems shown to be unusable rather than
merely unnecessary.

## 11. Sorries, joins and checks

- **Named `sorry` in this leaf: none.** Every step of sections 3 to 7 is shown,
  from T1 to T3 and the definitions. The topology cannot be stated in chemlean,
  so the proof of record is this file; the program has no `sorry` either.
- **Hand joins (read, not derived here).** (B): the contraction form of the base
  map, h44 S4 / h41 A1-A2 / h43 5(i), with its `d`-uniform bound open in the
  centred-Lipschitz leaf and its Banach existence a `sorry` in the r3 audit (the
  present leaf proves the isotopy of Lemma C from (B), but not (B) itself).
  (C): the invariant graph, Herman a `sorry` in h43. (S): the shadow, h5 Z1, Z4
  and h44 sections 4 and 5, conditional per H-ROUND3. The statuses of h5, h43,
  h44 are conditional (H-ROUND3 section k8).
- **Program, exact results.** `uv run chemlean
  three_bodies/leaves/h4-k8-topology-shadow-impossible.chem.py` prints the three
  summary lines and reports `ok (15 theorems; resting 14 on assumptions)`,
  exit 0. `uv run chemlean --sorries` on the same file reports the same line and
  **lists no `sorry`**, exit 0. `uv run ruff check` on the program: `All checks
  passed!`; `uv run ruff format --check`: `1 file already formatted`, exit 0. The
  program checks the scalar and order steps only: the two threshold test points,
  the one-threshold inequality, the graph-extrema step, the shear and side
  identities, the symmetry of the displacement bound, the four counterexample
  scalars (the side swap, the translation, the half-turn arc swap, and the sign
  swap and unit determinant of the orientation-preserving example), and the three
  chart `d`-exponents. It cannot check connectedness, compactness, the collar or
  the isotopy.
- **General theorem.** `general_theorem.chem.py` was not run for `--sorries`:
  this leaf touches no file it uses. No float run is used.

## 12. Strict closure

**Not claimed.** The barrier is complete, with no `sorry`, no missing case, and
sharp hypotheses (section 9). But (i) the joins of sections 2 and 11 are read
from other leaves, some themselves conditional, and (ii) no independent second
agent has checked this file. Under the repo's rule the verdict is
**proved-conditional**, not closure. The one genuinely open mathematical input of
the route is the analytic `d`-uniform contraction bound in `(B)` of section 10;
it is not topology, and this leaf shows that the barrier itself adds nothing to
it, while proving that no topological substitute exists.
