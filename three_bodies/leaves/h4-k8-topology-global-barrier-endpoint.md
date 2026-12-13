# h4-k8-topology-global-barrier-endpoint: the barrier conclusion for the global map

Leaf of [LEAF_B.md](../../LEAF_B.md), branch H4 (the invariant surface and
comparison) closing into K8 (topology), kind reduction. It serves
[note 184](../notes/184-b-polar-band.md) sections 4 and 5,
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) step 4
(its join Z4 and its worry F3),
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
section 5(ii) to (iv), and [h44-shadow-and-crossing](h44-shadow-and-crossing.md)
section 5. Program:
[h4-k8-topology-global-barrier-endpoint.chem.py](h4-k8-topology-global-barrier-endpoint.chem.py)
(6 theorems; 2 rest on a named `sorry`, 4 on stated assumptions).

**Verdict: proved-conditional.** The barrier lemma of section 1 is proved
completely below: `f(U+) = U+`, `f(U-) = U-`, `f^-1(U±) = U±`, every integer
orbit keeps its side, and h5's shadow ends contradict this. Nothing is left
open inside the lemma. Every step is shown; the two program `sorry` are the
elementary topology of sections 3 and 5, which is proved in words here. The
conditionality is entirely in the four inputs of section 0, which are statements
of other leaves, read there and not derived here. In particular the lemma uses
**no step bound S** (contrast [r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md),
whose step S this replaces) and **no assumption that the comparison orbit stays
in the working band**. No Jordan theorem, no Schoenflies theorem, no invariance
of domain and no winding number is used; the only topology is graph separation,
and the intermediate value theorem is not needed on this path.

## 0. The four inputs (joins by reading)

- **(B) the global map.** `f = id + b` on the lift `R^2`, `b` continuous,
  `b(lambda + 1, T) = b(lambda, T)`, `Lip b <= k < 1`, and its `T` part obeys
  `|b_T| <= B`. By Banach, `f` is a homeomorphism of `Z = R x S^1` with
  displacement at most `B` in `T`. From [h41-graph-transform-gap](h41-graph-transform-gap.md)
  Lemma B and [h43](h43-herman-hypotheses-and-separation.md) 5(i); the existence
  half is the `sorry` `the_extended_base_map_is_a_bijection_of_the_lift` of
  [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md).
  I read its statement, not a proof of Banach.
- **(G) graph separation.** `C = graph(c)` for a continuous `c : S^1 -> R`, and
  `U+ = {T > c}`, `U- = {T < c}` are open, connected, disjoint and cover
  `Z \ C`. Read in [r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md)
  (a), (b), proved by hand there from three textbook facts T1 to T3. Reproduced
  in section 3 below.
- **(R1) the identification `f = G` on the band.** The base map of the
  normal-form argument of h41, h43 and h44 is this same `f`. From
  [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
  join R1. Read, not derived here.
- **(S) the shadow.** h5 supplies one orbit of `f` whose two ends lie on the two
  sides of `C`. In h5's split: after trimming, the first retained node has
  `j >= 4`, the last has `j <= 3`, the graph orbit is within base error
  `delta < 1/10` of them, and the circle `C` lies in the strip `3.3 < c < 3.7`
  with `f(C) = C`. So `g_0 in U+` and `g_n in U-` (or the reverse). From
  [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) Z1, Z4
  and section 3, and [h5-two-sided-zero-threshold-decay](h5-two-sided-zero-threshold-decay.md);
  the invariant circle is [h43](h43-herman-hypotheses-and-separation.md) section 4.
  Read, not derived here.

**Textbook facts used and not proved in the program** (they are proved in two
lines from the definitions, and nothing here rests on anything else):

- **T1.** Sums, differences and composites of continuous maps are continuous; a
  continuous image of a connected set is connected.
- **T2.** A product of connected spaces is connected; an interval of `R` and the
  circle `S^1` are connected. So `(0, inf) x S^1` and `(-inf, 0) x S^1` are
  connected.
- **T3.** If a connected set `X` lies in a space `Y` that is the disjoint union
  of open sets `V` and `W`, then `X` lies in `V` or in `W`. Consequently, if
  `Y` is the disjoint union of two open connected nonempty sets, those two sets
  are exactly the connected components of `Y`.

The intermediate value theorem is **not** used: h5 used it only for its Claim T
(locating the traverse), which is part of input (S), not of this lemma.

## 1. Statement

**Lemma.** Let `Z = R x S^1` with coordinates `(lambda, T)`. Let `f : Z -> Z`
be a homeomorphism whose lift is `F(x) = x + b(x)`, with `b` continuous,
`b(lambda + 1, T) = b(lambda, T)`, `|b_T| <= B`. Let `c : S^1 -> R` be
continuous, `C = {(lambda, T) : T = c(lambda)}`, and suppose `f(C) = C`. Put
`U+ = {T > c(lambda)}`, `U- = {T < c(lambda)}`. Then

1. `f(U+) = U+`, `f(U-) = U-`, and `f^-1(U+) = U+`, `f^-1(U-) = U-`.
2. For every bi-infinite orbit `(g_l)`, `l in Z`, of `f` (that is,
   `g_{l+1} = f(g_l)` for every `l`), the side of `g_l` is constant: if
   `g_0 in U+` then `g_l in U+` for every `l`; if `g_0 in U-` then `g_l in U-`;
   if `g_0 in C` then `g_l in C`.
3. (Assembly.) There is no orbit of `f` with one point in `U+` and another in
   `U-`. Equivalently, h5's shadow cannot exist: no segment of a safe prefix
   runs from `j = 5d` to `j = 2d`, nor the reverse.

The step the lemma supplies to its parent: it is the barrier conclusion that
h5's step 4 (join Z4) and h43 5(iii), 5(iv) were meant to supply, now with the
least checked join of h5 (its F3, the extension of a band map to a homeomorphism
of the whole cylinder) replaced by the global map (B), and with no step bound S.

## 2. The two test points

Let `c_max = max c` and `c_min = min c`; both exist because `c` is continuous
on the compact `S^1`.

**Upper test point.** Take `x in Z` with `T(x) > c_max + B`; such points exist
because `T` ranges over all of `R`. Since `T(x) > c_max + B > c_max >= c(lambda)`
for every `lambda`, the point `x` lies in `U+`. Write `y = f(x)`. The
displacement bound in (B) reads `|T(y) - T(x)| <= B`, so

    T(y) >= T(x) - B > c_max + B - B = c_max >= c(lambda(y)).

Hence `y = f(x)` lies in `U+`. So `f(U+)` contains a point of `U+`. (Program:
`a_high_point_is_mapped_above_the_circle`.)

**Lower test point.** Take `x in Z` with `T(x) < c_min - B`. Then
`T(x) < c_min - B < c_min <= c(lambda)` for every `lambda`, so `x in U-`. For
`y = f(x)`, `T(y) <= T(x) + B < c_min - B + B = c_min <= c(lambda(y))`, so
`y in U-`. Hence `f(U-)` contains a point of `U-`. (Program:
`a_low_point_is_mapped_below_the_circle`.)

**The same bound for `f^-1`.** For any `y in Z`, write `x = f^-1(y)`. The
displacement bound is symmetric in the two points: `|T(y) - T(x)| <= B` holds
with `x = f^-1(y)` because it holds for every `x` and `y = f(x)`. So
`f^-1` also moves `T` by at most `B`, and the two test points applied to `f^-1`
give: `f^-1(U+)` contains a point of `U+` (take `y` with `T(y) > c_max + B`),
and `f^-1(U-)` contains a point of `U-` (take `y` with `T(y) < c_min - B`).
(Program: `the_displacement_bound_is_the_same_for_f_inverse`.) Note no separate
bound `B'` is needed for the inverse: the same `B` works.

## 3. The graph separates the cylinder (input G, reproduced)

This is (a) and (b) of
[r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md); I
reproduce it because section 4 uses it.

Define `Psi(j, lambda) = (j - c(lambda), lambda)`. By T1, `Psi` is continuous,
and so is `Phi(j, lambda) = (j + c(lambda), lambda)`; they are inverse, so
`Psi` is a homeomorphism of `Z` onto itself (program of the sibling leaf:
`the_shift_by_c_is_inverted_by_the_shift_back`). Since `j = c(lambda)` iff
`j - c(lambda) = 0`, and `j > c` iff `j - c > 0`, and `j < c` iff `j - c < 0`,
we get `Psi(C) = {0} x S^1`, `Psi(U+) = (0, inf) x S^1` and
`Psi(U-) = (-inf, 0) x S^1`. So `Z = U+ u C u U-` is a disjoint union and
`Z \ C = U+ u U-`.

- **Open.** `(0, inf) x S^1` is open in `Z`, and `U+` is its preimage under the
  continuous `Psi`; likewise `U-`.
- **Connected.** `(0, inf) x S^1` is connected by T2, and `U+ = Phi((0, inf) x S^1)`
  is its image under the continuous `Phi`, hence connected by T1; likewise `U-`.
- **Exactly two components.** `Z \ C` is the disjoint union of the open,
  connected, nonempty sets `U+` and `U-`. By T3 these are exactly the connected
  components of `Z \ C`. QED.

**The ends.** `S^1` is compact, so `T_1 = c_max` and `T_0 = c_min` exist. If
`j > c_max` then `j > c_max >= c(lambda)` for every `lambda`, so `{j > c_max}`
lies in `U+` and misses `C`; likewise `{j < c_min}` lies in `U-`. Both are
products of connected sets, hence connected (T2). This is what lets section 4
place a connected image on one side without knowing where it goes.

## 4. `f(U+) = U+` and `f(U-) = U-`

**`f(U+)` is connected.** `U+` is connected by section 3, and `f` is
continuous, so `f(U+)` is connected by T1.

**`f(U+)` misses `C`.** Suppose `f(x) in C` with `x in U+`. Since `f(C) = C`,
there is `z in C` with `f(z) = f(x)`. Injectivity of `f` gives `x = z in C`,
contradicting `x in U+`. So `f(U+) cap C = empty`, i.e. `f(U+)` lies in
`Z \ C = U+ u U-`.

**`f(U+)` lies in one side.** `U+` and `U-` are open in `Z`, disjoint, and
their union is `Z \ C` (section 3). A connected set in a disjoint union of two
open sets lies in one of them (T3). So `f(U+)` lies in `U+` or in `U-`.

**`f(U+) subset U+`.** By section 2, `f(U+)` contains the point `f(x)` of `U+`
for the upper test point `x`. Since it lies in one side and meets `U+`, it lies
in `U+`. So `f(U+) subset U+`.

**`f(U-) subset U-`.** The same four paragraphs with the lower test point in
place of the upper: `f(U-)` is connected, misses `C` (the same injectivity
argument), lies in one side, and meets `U-`, so it lies in `U-`.

**Equality.** `f^-1(U+)` is connected and misses `C` (`f^-1(C) = C` and
injectivity of `f^-1`), so it lies in one side; by section 2 it meets `U+`;
hence `f^-1(U+) subset U+`. Apply `f` (a bijection): `U+ = f(f^-1(U+)) subset f(U+) subset U+`,
so `f(U+) = U+`. The identical argument for `U-` gives `f^-1(U-) subset U-`,
hence `f(U-) = U-`. QED part 1.

Finally, `f^-1(U+) = f^-1(f(U+)) = U+` and `f^-1(U-) = f^-1(f(U-)) = U-`,
using `f(U±) = U±` and bijectivity.

This is the program `sorry` `an_orbit_stays_on_the_side_of_its_first_point`
(first half).

## 5. Every integer orbit keeps its side

Let `g_{l+1} = f(g_l)`. By part 1, `f(U+) = U+`, so an induction on `l >= 0`
gives: `g_0 in U+` implies `g_l in U+` for every `l >= 0`. For `l < 0`, use
`f^-1(U+) = U+` and the same induction, or equivalently write `g_l = f^-1(g_{l+1})`
and step forward. So `g_l in U+` for every integer `l`. The same with `U-`
gives: `g_0 in U-` implies `g_l in U-` for every `l`. And `g_0 in C` implies
`g_l in C` for every `l`, because `f(C) = C` and `f^-1(C) = C`. Since the three
sets are pairwise disjoint and cover `Z`, the side is a constant label along the
whole orbit. QED part 2.

(Program: `an_orbit_stays_on_the_side_of_its_first_point`, second half. No
bound on where the orbit goes is used: the side is constant whether or not the
orbit leaves the working band.)

## 6. Assembly with h5's shadow ends

Take the shadow of input (S). It is a finite list `g_0, ..., g_n` (the graph
orbit of `f` that follows the real traverse) with

- `g_0 in U+` and `g_n in U-`, or the reverse (`g_0 in U-`, `g_n in U+`).

The two placements are exactly h5 step 3: after trimming, the first retained
node has `j >= 4` and the last has `j <= 3`; the graph orbit is within base
error `delta < 1/10`; the circle `C` is the graph `j = c(lambda)` with
`3.3 < c < 3.7`. Hence `j(g_0) >= 4 - delta > 3.7 > c(lambda(g_0))`, so
`g_0 in U+`; and `j(g_n) <= 3 + delta < 3.3 < c(lambda(g_n))`, so `g_n in U-`.
(Program: `the_shadow_ends_lie_on_the_two_sides_of_the_circle`.)

Now `g_0, ..., g_n` is a segment of the bi-infinite orbit of `f` through `g_0`
(namely `g_l = f^l(g_0)` for `l = 0, ..., n`; such an orbit exists for all
`l in Z` because `f` is a homeomorphism of `Z`, so every iterate, forward and
backward, is defined). By part 2, `g_0 in U+` forces `g_n in U+`. But
`g_n in U-`, and `U+ cap U- = empty`. Contradiction. So no shadow segment
exists.

By h5 section 2 (its Claim T), a shadow segment exists as soon as the safe
prefix has `t(s_0) >= 5d` at one time and `t(s_1) <= 2d` at another; so no such
pair of times occurs on the prefix. This is part 1 of h5's lemma (exclusion),
now for every admissible `d`, with no hypothesis S and no band confinement of
the comparison orbit. QED part 3.

## 7. The reverse traverse

If the traverse runs from `j = 2` up to `j = 5`, then the shadow ends are
`g_0 in U-` and `g_n in U+` (the roles are swapped), and part 2 with `U-` gives
`g_n in U-`, a contradiction. Equivalently, apply the whole of sections 4 to 6
to `f^-1`: it is also a homeomorphism of `Z` with `T`-displacement at most `B`,
with `f^-1(C) = C`, and the reversed traverse is a forward traverse for `f^-1`.
Nothing changes: sections 4 to 6 never used an orientation of `t`, only that
`f` and `f^-1` each keep `T` within `B`. So both traverse directions are
excluded.

## 8. What this does and does not settle

- **Closed inside the lemma.** Given (B), (G), (R1), (S) and T1 to T3, parts 1
  to 3 are proved: the barrier `f(U±) = U±`, the side-constancy of integer
  orbits, and the contradiction with the shadow ends. No case is missing: the
  two test points cover the high and low ends, the connectedness argument covers
  `f(U+)` and `f(U-)`, the `f^-1` inclusions cover the reverse direction, and
  the two traverse directions are section 7.
- **What is not closed here.** The four inputs of section 0. In particular:
  Banach existence (B) is a `sorry` elsewhere; the identification `f = G` on the
  band (R1) is a read join whose d-uniformity down to `d = exp(-a/p^3)` is the
  open item of the normal-form chain (r3-k2 E1 to E3, r3-k8 obligation 2); and
  the shadow (S) rests on h5's Z1 and Z4, which are conditional.
- **What it replaces.** h5's Z4 stated a homeomorphism `G~` of the cylinder
  "extended" from the band map, and its F3 worried that "a symplectic extension
  of a twist map from a strip is standard but not trivial". This leaf does not
  extend anything: it uses the map (B), which is global by construction, and its
  only topology is graph separation. The step bound S of
  [r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md) is not used:
  bounded displacement `B` is enough at the two test points, however large `B`
  is.
- **`H-N2` and `H-graph`.** The join `H-graph` of the graph-separation leaf
  (that the curve is the graph of a *continuous* function over the whole circle)
  is input (G): `c` is given continuous, so `U+`, `U-` are open. The join
  `H-N2` (that the chart diffeomorphism `N2` of h43 extends to an end preserving
  homeomorphism of the whole cylinder) is **not needed**: by (R1) the circle is
  a graph in the `(lambda, T)` chart in which the global `f` itself acts, so no
  chart transfer enters. This is the "no read-only join of h43" that the audit
  of [r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md)
  asked for.
- **A check on the size of `B`.** The argument is insensitive to `B`: the upper
  test point is at height `c_max + B + 1` and the lower at `c_min - B - 1`, both
  in `Z` since `T` is unbounded. This is why no `d`-dependence and no smallness
  of the displacement enter the topological step.

## 9. Sorries, joins and checks

- `uv run chemlean three_bodies/leaves/h4-k8-topology-global-barrier-endpoint.chem.py`
  prints the two summary lines and reports "not finished (6 theorems; resting 2
  on sorry, 4 on assumptions)". `--sorries` lists exactly two:

  1. `the_graph_of_a_continuous_function_cuts_the_cylinder_in_two`: input (G),
     reproduced in section 3 from T1 to T3.
  2. `an_orbit_stays_on_the_side_of_its_first_point`: sections 4 and 5, proved
     in words from T1 to T3.

- Hand joins: (B), (G), (R1), (S) and T1 to T3 of section 0. The notes 184 and
  185 and the leaves h41, h43, h5, h44 and r3-k8 are the place to settle them.
- Nothing rests on a paper: no external source is quoted. I read, in this
  worktree, LEAF_B.md section H, H-README.md, H-ROUND2.md, H-ROUND3.md,
  h5-graph-crossing-contradiction.md (sections 3 and 4 in full),
  r3-k8-topology-audit-global-extension.md (section 3 in full),
  r3-k8-topology-graph-separation.md (in full),
  r3-k8-topology-local-barrier.md, h44-shadow-and-crossing.md, h41 and h43 by
  their statements as quoted in those leaves, and chemlean's
  `docs/specs/language.md`. I did not read Herman's paper or any textbook, and
  nothing here needs them.
- No float run is used. No number in this file is a float result.
- `general_theorem.chem.py` was not run for `--sorries`: this leaf touches no
  file it uses.
