# h4-k8-topology-displacement-side-preservation: bounded displacement fixes the side of a graph

Leaf of [LEAF_B.md](../../LEAF_B.md), branch H4 (invariant surface and
comparison) closing into K8 (topology), kind textbook. It serves
[h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md)
sections 2, 4 and 5, [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
section 3 and its table rows 1, 3 and 4, and
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) step 4
(its join Z4 and its worry F3). Program:
[h4-k8-topology-displacement-side-preservation.chem.py](h4-k8-topology-displacement-side-preservation.chem.py)
(7 theorems; 4 rest on a named `sorry`, 3 on stated assumptions).

**Verdict: proved.** The lemma is proved completely below, twice, from its
hypotheses and the elementary facts of Appendix A: route 1 (section 3) uses
IVT and BND; route 2 (section 4) uses BND and the connectedness facts. The
non-elementary inputs IVT and BND are proved there from the least-upper-bound
property of `R`. The lemma is a statement of elementary topology; nothing in it
is open.

**Strict closure: no.** Two reasons, both honest. First, the strict rule of
[H-README.md](H-README.md) needs a second agent to check the whole argument, and
this leaf has not had one in this pass; that alone withholds closure. Second,
the proof of record is the hand proof below, not the program: chemlean cannot
state a continuous function on an interval, a topological space, or a set `U+`,
so IVT and every set-theoretic step are named `sorry` in the program and can
never be discharged there (section 6 gives the exact obstruction). Every one of
those steps is proved in words below, so no step is left unshown: the
mathematics is closed, the machine check is not. If an independent reader
confirms the hand proof, and accepts the completeness of `R` as the ambient
axiom (Appendix A), then route 1 has no read-only join and no open reduction,
and the leaf is strictly closed.

**What this pass adds, beyond the earlier pass of this leaf.** The earlier pass
proved the lemma by the connectedness route (route 2 in section 4): `f(U+)` is
connected and misses `C`, so it lies in one side, and a test point selects the
side. That proof needs the sides to be connected, hence connectedness of `S^1`
and of products (the connectedness half of the graph-separation fact; it does
not need the component identification). This pass gives a **different, strictly
more elementary proof** (route 1 in section 3) that uses **only IVT** and the
boundedness of `c`: no connectedness of `S^1`, no products, no component count,
no graph-separation theorem. The two proofs are independent and agree.
Section 6 states precisely why no proof of this lemma can be carried by the
program alone.

## 0. Setting and statement

Let `S^1 = R/Z` be the circle and `Z = S^1 x R` the cylinder, with the product
topology. A point is `x = (lambda, T)`; write `T(x)` for the real coordinate.

Let `c : S^1 -> R` be **continuous**. Put

- `C = {(lambda, T) : T = c(lambda)}`, the graph of `c`,
- `U+ = {(lambda, T) : T > c(lambda)}`,
- `U- = {(lambda, T) : T < c(lambda)}`.

Let `B >= 0`. Let `f : Z -> Z` be a homeomorphism with

- `f(C) = C`, and
- `|T(f x) - T(x)| <= B` for every `x` in `Z`.

**Lemma.** `f(U+) = U+`, `f(U-) = U-`, `f^-1(U+) = U+` and `f^-1(U-) = U-`.

These are exactly the hypotheses the global base map supplies: `f` is a
homeomorphism of the whole cylinder, `C` is an `f`-invariant circle that is the
graph of a continuous function, and the lift `F = id + b` of `f` has
`|b_T| <= B` on the whole cylinder (input (B) of
[h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md)
section 0). No step bound `S` and no confinement of any orbit is used. The lemma
does not assume that `f` fixes `C` pointwise, only setwise; it does not assume
`f` is symplectic, area preserving, close to the identity, or monotone in `T`;
it does not assume that any orbit stays in a band.

**Continuity of `c` is part of the statement.** Without it `U+`, `U-` need not
be open or connected and the connectedness route fails; and the height
`h = T - c(lambda)` need not be continuous and the ray route fails. Continuity
is available in every use: Herman's circle is the graph of a `W^{3,2}` function,
hence continuous
([h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
section 4). Section 5 shows that `f(C) = C` and the displacement bound are both
needed.

## 1. The height, and the two analytic facts

Define the height

    h(lambda, T) = T - c(lambda).

By A1 of Appendix A, `h : Z -> R` is continuous (it is a difference of the
continuous coordinate `T` and the continuous `c o lambda`). It satisfies

    C = h^-1(0),   U+ = {h > 0},   U- = {h < 0}.

By trichotomy of the order on `R` applied at each `lambda`, the three sets are
pairwise disjoint and cover `Z`. Route 1 below uses only trichotomy and the
continuity of `h`; it does **not** use that `U+`, `U-` are connected (route 2
does, and also uses that they are open).

**BND.** `c` is continuous on the compact `S^1`, so `cmax = sup c` and
`cmin = inf c` are finite and `cmin <= c(lambda) <= cmax` for every `lambda`.
Only the inequalities are used, never that the bounds are attained.

**IVT.** A continuous real function `phi` on a closed interval `[A, C]` with
`phi(A) < 0 < phi(C)` has a zero in `(A, C)`.

Both are proved in Appendix A from the least-upper-bound property of `R` (and
the standard fact that a continuous image of a compact space is compact, in one
line). Route 1 uses both; route 2 uses BND, with the connectedness facts of
Appendix A in place of IVT.

## 2. The image of a side misses the circle

**Claim A.** `f(U+) cap C = empty` and `f(U-) cap C = empty`.

*Proof.* Suppose `f(x)` is in `f(U+) cap C` for some `x` in `U+`. Since
`f(C) = C`, the point `f(x)`, being in `C`, equals `f(w)` for some `w` in `C`.
Injectivity of `f` gives `x = w`, so `x` is in `C`, contradicting `x` in `U+`
(the sets `U+` and `C = h^-1(0)` are disjoint). No point of `U+` is carried onto
`C`. The same for `U-`. QED

No topology enters: this is `f(C) = C` plus injectivity. (Program sorry:
`the_image_of_the_upper_side_meets_the_circle_nowhere`.)

## 3. Route 1: the vertical rays, and IVT

This is the new proof. It uses IVT and BND only.

Every point of `U+` lies on exactly one **upper ray** `R_+ (lambda) =
{lambda} x (c(lambda), inf)`, and every point of `U-` lies on exactly one
**lower ray** `R_- (lambda) = {lambda} x (-inf, c(lambda))`. So `U+` is the
union of the upper rays and `U-` the union of the lower rays. It suffices to
show that each upper ray maps into `U+` and each lower ray into `U-`.

**Claim B (upper rays).** For every `lambda`, `f(R_+(lambda))` is contained in
`U+`.

*Proof.* Fix `lambda`. Define `phi : (c(lambda), inf) -> R` by

    phi(T) = h(f(lambda, T)) = T(f(lambda, T)) - c(lambda(f(lambda, T))).

It is continuous: `f` is continuous, `h` is continuous (section 1), and a
composite of continuous maps is continuous (A1).

*`phi` is positive for large `T`.* Let `T > cmax + B`. The displacement bound
reads `T(f(lambda, T)) >= T - B > cmax`, and `c(lambda(f(lambda,T))) <= cmax`, so

    phi(T) = T(f(lambda,T)) - c(lambda(f(lambda,T))) > cmax - cmax = 0.

(Program: `a_point_far_above_the_graph_maps_above_it`.) So there is `T_2` in
`(c(lambda), inf)` with `phi(T_2) > 0`.

*`phi` has no zero.* Suppose `phi(T*) = 0` for some `T*` in `(c(lambda), inf)`.
Then `f(lambda, T*)` has height `0`, so it lies in `C`. But `(lambda, T*)` lies
in `U+` (its height `T* - c(lambda) > 0`), so `f(lambda, T*)` lies in `f(U+)`,
which by Claim A misses `C`. Contradiction. So `phi` is never zero.

*`phi` is positive throughout.* Suppose `phi(T_1) < 0` for some `T_1` in
`(c(lambda), inf)`. Choose `T_2 > max(T_1, cmax + B)`, so `phi(T_2) > 0`, and
now `phi` is continuous on the closed interval `[T_1, T_2]` (which lies in
`(c(lambda), inf)`, since both endpoints are `> c(lambda)`), with
`phi(T_1) < 0 < phi(T_2)`. By IVT there is `T*` in `(T_1, T_2)` with
`phi(T*) = 0`, against "`phi` has no zero". Hence `phi(T) > 0` for every
`T` in `(c(lambda), inf)`, that is, `f(lambda, T)` is in `U+` for every point
`(lambda, T)` of `R_+(lambda)`. QED

(Program sorry: `every_vertical_ray_is_carried_into_its_own_side`, upper half.)

**Claim C (lower rays).** The same with the lower end: for `T < cmin - B`,

    phi(T) = T(f(lambda,T)) - c(lambda(f(lambda,T))) < cmin - c(lambda(f(lambda,T))) <= 0,

so `phi` is negative far below; if `phi(T_1) > 0` for some `T_1 < c(lambda)`,
then with `T_2 < min(T_1, cmin - B)` the IVT on `[T_2, T_1]` gives a zero, which
Claim A forbids. So `f(R_-(lambda))` is contained in `U-`.
(Program: `a_point_far_below_the_graph_maps_below_it`, and the same sorry, lower half.)

**Conclusion.** `U+` is the union of the rays `R_+(lambda)`, each of which maps
into `U+`; hence `f(U+)` is contained in `U+`, and `f(U-)` is contained in `U-`.

**Claim D (the inverse).** `f^-1` is a homeomorphism, `f^-1(C) = C` (since `f` is
a bijection with `f(C) = C`), and `f^-1` moves the height by at most `B`: for any
`y`, writing `x = f^-1(y)`, we have `|T(y) - T(x)| = |T(f x) - T(x)| <= B`
(program: `the_inverse_moves_the_height_by_at_most_B`). So Claims A, B, C apply
with `f^-1` in place of `f` and give `f^-1(U+) subset U+` and
`f^-1(U-) subset U-`.

**Claim E (equality).** `f^-1(U+) subset U+`, so applying the bijection `f`,

    U+ = f(f^-1(U+)) subset f(U+) subset U+,

using `f(U+) subset U+` from the conclusion of Claims B, C. Hence
`f(U+) = U+` and `f^-1(U+) = U+`. The identical argument gives
`f(U-) = U- = f^-1(U-)`. This proves the lemma.
(Program sorry: `both_sides_are_fixed_by_the_homeomorphism`.)

No Jordan theorem, no Schoenflies theorem, no invariance of domain, no winding
number, and no graph-separation theorem is used. The only topological content
is IVT, applied on the one-dimensional rays.

## 4. Route 2: the connectedness proof (independent)

For independence, here is the earlier proof of the same lemma. It is a
different argument: it uses no IVT, and the ray proof uses no connectedness. It
needs the sides `U+`, `U-` to be connected (a connected image is what places
`f(U+)` on a side), and route 1 avoids exactly that. Graph separation enters
only through this connectedness of the sides; the *component* identification and
the nonemptiness of (a) and (b) of the sibling leaf are not used, only that `U+`
and `U-` are open, connected, and cover `Z \ C`. So route 1 is the sharper
result: it needs no connectedness of any space.

**The graph separates the cylinder.** The shift `s(lambda,T) = (lambda, T -
c(lambda))` is a homeomorphism of `Z` (continuous with continuous inverse
`r(lambda,u) = (lambda, u + c(lambda))`, by A1). It sends `C`, `U+`, `U-` to
`S^1 x {0}`, `S^1 x (0,inf)`, `S^1 x (-inf,0)`. Hence `U+`, `U-` are open
(preimages of open sets) and `Z \ C = U+ u U-` is a disjoint union of the two
open sets. By BND the sets are nonempty. They are connected: `(0,inf)` and
`(-inf,0)` are intervals, hence connected, `S^1` is connected, a product of
connected spaces is connected, and a continuous image of a connected set is
connected (facts F1 to F3 of Appendix A, all standard). So `U+` and `U-`
are exactly the two components of `Z \ C`. (Program of the sibling leaf
[r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md).) The
component conclusion is stated for completeness; the side-selection below uses
only that `U+`, `U-` are open, connected, and cover `Z \ C`.

**Side preservation.** `f(U+)` is connected (continuous image of `U+`) and, by
Claim A, misses `C`. A connected subset of `Z \ C = U+ u U-`, a disjoint union
of two open sets, lies in one of them. The point `x = (lambda_0, T_0)` with
`T_0 > cmax + B` is in `U+` and, by the checked inequality
`a_point_far_above_the_graph_maps_above_it`, its image is in `U+`; so `f(U+)`
meets `U+` and therefore lies in `U+`. Symmetrically `f(U-) subset U-`. The
`f^-1` inclusion and the equality follow as in Claims D and E. QED

Both routes prove the same lemma, with the same conclusion, and use the same
checked scalar inequalities. They differ only in which topological fact does
the work: connectedness of the sides (route 2) or IVT on the rays (route 1).

## 5. Why the two hypotheses are needed (sharpness)

**The displacement bound is needed.** The reflection in the graph,

    g(lambda, T) = (lambda, 2 c(lambda) - T),

is continuous with continuous inverse (it is its own inverse, `g(g(x)) = x`), it
maps `C` to `C`, and it swaps `U+` and `U-`. Its displacement is

    |T(g(lambda,T)) - T| = |2 c(lambda) - 2 T| = 2 |T - c(lambda)|,

which is unbounded on `Z`. So no finite `B` exists for this `g`, it satisfies
`f(C) = C` and nothing else in the lemma, and its conclusion is false. Hence
the bounded-displacement hypothesis is not redundant: a homeomorphism that
swaps the sides must move points arbitrarily far, so a uniform bound rules it
out.

**The hypothesis `f(C) = C` is needed.** The vertical translation
`g(lambda,T) = (lambda, T+1)` displaces by `B = 1`, but `g(C) = {(lambda,
c(lambda)+1)}` is not `C`, and `g(U+) = {T > c(lambda)-1}` is not `U+`. Claims
A, B, C all use `f(C) = C`; without it the lemma is false.

Nothing here is weakened to make the lemma fit. The examples show the
hypotheses are sharp, not that the conclusion is weak.

## 6. The foundation, and the exact obstruction to a program proof

**Every step of both routes is shown**, given the elementary facts of
Appendix A: IVT and BND for route 1, and BND with the connectedness facts (the
interval, the circle, products, continuous images, and the two-open-sets cover
fact) for route 2. IVT and BND are proved in Appendix A from the completeness
of `R` (the least-upper-bound property) and, for BND, one line on compact
images; the connectedness facts are proved there from the same property and
the definitions. The definitions of `S^1 = R/Z`, of the product topology, and
of continuity, and the order of `R` are the ambient setting, not results.

**The obstruction.** chemlean's language (see `docs/specs/language.md`) is exact
real arithmetic, order, case analysis over unknowns, and a reachability
calculus for ODEs. It has no notion of a *continuous function between
topological spaces*, no sets beyond chemistry, and no connectedness. Therefore

- IVT cannot be stated: it quantifies over a continuous `phi` on an interval;
- the height `h`, the ray `R_+(lambda)`, the circle `C`, and the sides `U+`,
  `U-` cannot be written; and
- Claim A ("`f(U+)` misses `C`") and the two side inclusions cannot be written;
- route 2's step ("`f(U+)` is connected and misses `C`, so it lies in one
  side") cannot be written, since chemlean has no connectedness.

So **no proof of this lemma can be carried by the program alone**: at least the
completeness of `R` (which yields IVT for route 1 and the connectedness facts
for route 2) must be an external fact. The smallest join surface is exactly
`{definitions, completeness of R}`, and IVT, BND, and the set-theoretic steps are
named `sorry` in the program for this reason. This is why the verdict is
"proved" while strict closure (which needs a second agent and no read join) is
not claimed.

The only way to shrink the join further would be to prove the lemma in a system
that can already express continuity and connectedness; chemlean is not such a
system, and this leaf does not modify chemlean.

## 7. Corollary: every orbit keeps its side

Let `(g_l)`, `l` in `Z`, satisfy `g_{l+1} = f(g_l)` for every integer `l`.

- If `g_0` is in `U+`, then `f(U+) = U+` gives `g_l` in `U+` for all `l >= 0` by
  induction, and `f^-1(U+) = U+` gives `g_l` in `U+` for all `l < 0`. So `g_l`
  is in `U+` for every `l`.
- If `g_0` is in `U-`, the same with `U-` gives `g_l` in `U-` for every `l`.
- If `g_0` is in `C`, then `f(C) = C` and `f^-1(C) = C` give `g_l` in `C`.

Because `U+`, `C`, `U-` are pairwise disjoint and cover `Z`, the side of `g_l`
is a constant label along the whole bi-infinite orbit. This is the barrier that
h5 step 4 and h43 5(iii), 5(iv) need. Take h5's shadow, a finite orbit segment
with `g_0` in `U+` and `g_n` in `U-` (or the reverse): the corollary forces
`g_n` into `U+`, and `U+ cap U-` is empty. So no such segment exists, in either
traverse direction (the reverse is the same statement because `f^-1` satisfies
the same hypotheses). The right-hand side of the two shown equalities is what
closes the graph case of Z4 with bounded displacement in place of the
end-preservation hypothesis (E) of
[r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) (c).

## 8. What the lemma does and does not settle

**Closed inside the lemma.** Given the hypotheses and the elementary facts of
Appendix A, Claims A to E (route 1) and the side-preservation argument of
section 4 (route 2) prove `f(U±) = U±` and `f^-1(U±) = U±`, and section 7 gives
side-constancy of integer orbits and the contradiction with the shadow ends. No
case is missing: the upper and lower rays (equivalently, the connected side and
the two test points) are both handled, the high and low far ends fix the sign,
and `f^-1` covers the backward direction.

**Not supplied here** (hypotheses of other leaves):

- that `C` exists and is the graph of a continuous `c`
  ([h43](h43-herman-hypotheses-and-separation.md) section 4, Herman's theorem,
  not read here);
- that the global base map `f = id + b` exists with a `d`-uniform bound `B`
  (input (B); Banach existence is a `sorry` in
  [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md),
  and the `d`-uniform Lipschitz bound is the audit's open analytic item Q1,
  its section 6 `R1` over the whole range of `d`);
- that `f` agrees with the true return map on the working band (audit join R1).

The lemma is a statement about the hypotheses it lists and claims none of these.

**A note for the parent, not a change of this lemma.** Since route 1 uses only
IVT, the barrier step of the h5/G3 path does **not** need the graph-separation
theorem that H-ROUND3 lists as "the one genuinely completed topological
argument": for `C` a graph and `f` a homeomorphism with `f(C) = C` and bounded
displacement, IVT alone gives the side preservation. This is offered as a
simplification of the K8 obligations, not as a change to the lemma.

## 9. Sources, and what was read

No paper was read for this leaf, and nothing here rests on a paper.

| Source | Status |
|---|---|
| LEAF_B.md, sections H, H6, H7 | read in this worktree |
| H-README.md | read in this worktree |
| H-ROUND2.md, section G3 | read in this worktree |
| H-ROUND3.md, section k8 | read in this worktree |
| [h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md) and its program | read in full |
| [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md) | read in full, including section 3 |
| [r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) and its program | read in full |
| [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) | step 4 and the F3 worry (sections 3, 4, 7) read this pass; the rest only as quoted |
| [h41-graph-transform-gap](h41-graph-transform-gap.md), [h43](h43-herman-hypotheses-and-separation.md), [h44-shadow-and-crossing](h44-shadow-and-crossing.md) | read only as quoted by the two barrier leaves; not reread in full |
| [h4-k6-herman-barrier-endpoint-on-surface](h4-k6-herman-barrier-endpoint-on-surface.md), [CORE-H-k8-topology](CORE-H-k8-topology.md) (consumers) | read in part (their use of this lemma) |
| notes 183 to 187 | not reread; only as quoted by the leaves above |
| Herman, Asterisque 144, VII 11.3 | not read; not needed here |
| chemlean `docs/specs/language.md` | read before writing the program |

No float run is used. Every number in this file is exact or symbolic.

## 10. Joins

**By reading (no program checks them; these are the base of the proof).**

- **IVT** and **BND** of section 1. Both are proved in Appendix A from the
  least-upper-bound property of `R` and one line on compact images.
- **A1** (sums, differences and composites of continuous maps are continuous).
  Proved in Appendix A.
- The definitions of `S^1 = R/Z`, of the product topology on `Z`, and of
  continuity. The ambient setting, not results.
- For route 2 only: the connectedness facts F1 to F3 (a continuous image of a
  connected set is connected; intervals, the circle, and products of connected
  sets are connected; a connected set inside a disjoint union of two open sets
  lies in one). These give the connectedness of the sides; the component
  identification is not used. Proved in Appendix A and in section 4. Route 1
  does not use them.

**Not joins of this lemma.** The existence of `C`, of the global `f` with bound
`B`, and the identification `f = G` on the band are hypotheses that other leaves
must supply.

## 11. Program, sorries and exact results

`uv run chemlean three_bodies/leaves/h4-k8-topology-displacement-side-preservation.chem.py`
prints:

    side preservation: vertical rays + IVT (no graph-separation theorem needed)
    result: f(U+) = U+, f(U-) = U-, and the same for f^-1
    ...: not finished (7 theorems; resting 4 on sorry, 3 on assumptions)

`uv run chemlean --sorries ...` lists exactly four, all non-scalar:

1. `a_continuous_interval_function_that_changes_sign_has_a_zero`: IVT (section 1,
   Appendix A). The only external theorem.
2. `the_image_of_the_upper_side_meets_the_circle_nowhere`: Claim A (section 2).
3. `every_vertical_ray_is_carried_into_its_own_side`: Claims B and C (section 3),
   from IVT and the checked order steps.
4. `both_sides_are_fixed_by_the_homeomorphism`: Claims D and E (section 3).

The three theorems that rest on assumptions are the scalar ones: the two far-end
order steps and the inverse bound. chemlean checks those exactly.
`uv run ruff check` and `uv run ruff format --check` pass on the program. Nothing
else is missing from the program; the four sorries are exactly the steps
chemlean cannot state, each proved in the markdown (section 6).

## Appendix A. The facts used

**A1 (continuity algebra).** Sums, differences and composites of continuous maps
are continuous. *Proof.* For a sum, `|(g+h)(x) - (g+h)(x_0)| <= |g(x)-g(x_0)| +
|h(x)-h(x_0)|`; choose `delta` for each half of a given `epsilon`. For a
difference use the same with `h` replaced by `-h`. For a composite, given
`epsilon > 0` choose `delta'` for the outer map at the inner image and `delta`
for the inner map at `x_0`. QED

**IVT (the intermediate value theorem).** Let `phi : [A, C] -> R` be continuous
with `phi(A) < 0 < phi(C)`. Then `phi(s) = 0` for some `s` in `(A, C)`.
*Proof.* Let `S = {x in [A, C] : phi(t) < 0 for all t in [A, x]}`. `S` is
nonempty (`A` is in it) and bounded above by `C`, so `s = sup S` exists by the
least-upper-bound property and lies in `[A,C]`. If `phi(s) < 0`, continuity
gives `delta > 0` with `phi < 0` on `(s-delta, s+delta) cap [A,C]`; taking
`delta` smaller so `s + delta/2 < C` (or `s = C` is impossible since
`phi(C) > 0`), the point `s + delta/2` is in `S`, contradicting `s = sup S`.
If `phi(s) > 0`, continuity gives `delta > 0` with `phi > 0` on `(s-delta,
s+delta) cap [A,C]`; then any `t` in `S` has `t <= s - delta` (else `t` in
`(s-delta, s]` and `phi(t) > 0`, contradicting `t` in `S`), so `s - delta` is an
upper bound of `S`, contradicting `s = sup S`. Hence `phi(s) = 0`. QED

**BND (boundedness on the circle).** A continuous `c : S^1 -> R` is bounded
above and below. *Proof.* A continuous image of a compact space is compact: an
open cover of the image pulls back to an open cover of the compact domain, and a
finite subcover of the domain maps onto a finite subcover of the image. `S^1` is
the continuous image of `[0,1]`, which is closed and bounded in `R`, hence
compact by the Heine-Borel theorem. So `c(S^1)` is a compact subset of `R`. A
compact subset of `R` is bounded: the cover by `(-n, n)`, `n = 1, 2, ...`, has a
finite subcover, so the set lies in some `(-N, N)`. Hence `c(S^1)` has an upper
and a lower bound. QED

**F1 to F3 (used by route 2 only).** F1: a continuous image of a connected set
is connected (pull back a separation). F2a: an interval of `R` is connected
(sup argument from the least-upper-bound property). F2b: `S^1` is connected
(continuous image of the connected `R`). F2c: a product of connected spaces is
connected (union of the slices `X x {y}` and `{x_0} x Y` over a common connected
set). F3: a connected subset of a disjoint union of two open sets lies in one of
them (the two traces are open, disjoint, and cover it). These are the standard
proofs; route 1 does not use them.

**What the foundation rests on.** The completeness of `R` (the
least-upper-bound property), used for IVT and F2a; the Heine-Borel theorem for
`[0,1]`, used for BND; and the definitions. Nothing else. No paper is quoted.

## Appendix B. Cases checked

1. Upper ray, far end: section 3, `T > cmax + B`.
2. Upper ray, no zero: section 3, Claim A.
3. Upper ray, whole: section 3, IVT.
4. Lower ray: section 3, Claim C.
5. `f^-1` bound, `f^-1(C) = C`, backward inclusion: section 3, Claim D.
6. Equality `f(U±) = U±` and `f^-1(U±) = U±`: section 3, Claim E.
7. Both trajectory directions and negative iterates: section 7.
8. Sharpness of both hypotheses: section 5.
9. Independent connectedness route: section 4.

No case is missing. `B = 0` (the identity and maps preserving `T`) is included,
as are all values of `c` and all homeomorphisms satisfying the two hypotheses.
