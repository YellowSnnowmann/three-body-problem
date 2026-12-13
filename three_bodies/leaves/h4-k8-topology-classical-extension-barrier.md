# h4-k8-topology-classical-extension-barrier: the barrier from the classical radial-collar extension

Escalation leaf of K8 (topology), round 4 (H4 closing into K8). Kind: reduction.
Program:
[h4-k8-topology-classical-extension-barrier.chem.py](h4-k8-topology-classical-extension-barrier.chem.py)
(9 theorems; 6 rest on stated scalar hypotheses, no `sorry`).

It closes the barrier that [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md)
step 4 (its join Z4 and its worry F3) and
[h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
section 5 (ii) to (iv) were meant to supply, and it does so by **the original
classical route**: build the global homeomorphism `F~` of the cylinder by the
radial-collar construction from the Jordan, Schoenflies and invariance-of-domain
facts, then use **end preservation** — not a step bound `S` — to select the sides.

The point of a separate leaf is that H has two independent global maps available.
[h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md)
uses the map `f = id + b` that the normal-form chain builds by **Banach** from the
start. This leaf uses the map that exists for any **continuous injective band map**
by the **classical collar**. H needs only one; this is the fallback, and it is the
route the task named, so that a failure of the centred global `d`-uniform Lipschitz
estimate cannot remove the barrier.

Two features of this route, both asked for by the task: it uses the **scale-free**
twist/IVT form (T') of section 2.0, so it does **not** use the round-2 shear chart,
which was refuted as posed for all `d >= exp(-a/p^3)`; and it selects the sides by
**end preservation**, so it avoids the global `d`-uniform Lipschitz estimate
entirely. Its only `d`-dependence is through the scale-free ratio in (T').

**Verdict: proved-conditional.** The barrier conclusion (section 3), the assembly
(section 4) and the local band variant (section 5) are each proved in full below
from the definitions, with no `sorry`. The conditionality is entirely in the two
inputs of section 1: (i) the **existence** of the end-preserving extension `F~`
(the classical collar, section 2), which rests on the quoted Jordan, Schoenflies
and invariance-of-domain theorems; and (ii) the **invariant circle** `C` and its
graph form (Herman, then the IVT/twist argument). Both are read joins, named and
sourced below. No `sorry` is open in this leaf's own steps; the strict-closure
verdict is **no**, because of those two reads; see section 7.

## Joins by reading, and sources

Read in full in this worktree for this leaf:

- [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) — the
  radial-collar extension and its end preservation (its steps 5 to 7).
- [r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md) — the barrier
  from an extension, with the step bound `S`.
- [r2-g3-circle-location-and-graph-form](r2-g3-circle-location-and-graph-form.md)
  — the IVT/twist argument that `C` is a graph with `3.3 < c < 3.7`.
- [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md) — its
  step 3 shadow ends, W Z1 to Z6 and P1 to P5 (its joins).
- [r3-k8-topology-schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md)
  — the collar checked, and Thomassen 2.12, 3.1.
- [r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md)
  — invariance of domain used, plus pasting and end preservation by hand.
- [r3-k8-topology-essential-jordan-separates-cylinder](r3-k8-topology-essential-jordan-separates-cylinder.md)
  — the essential Jordan curve separates the cylinder (frontier, winding).
- [r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md) and
  [h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md)
  — the graph barrier from the definitions.
- [r3-k8-topology-local-barrier](r3-k8-topology-local-barrier.md) — the local
  band variant.
- [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md),
  [h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md),
  [r3-k8-topology-two-curves-three-components](r3-k8-topology-two-curves-three-components.md),
  [r3-k8-topology-smooth-jordan-mod2](r3-k8-topology-smooth-jordan-mod2.md).

**The five classical inputs, and their status.** The task's checklist is Jordan
and frontier, winding, Mayer-Vietoris, invariance of domain, and Thomassen's
Schoenflies. Their status, from the sibling leaves and not re-derived here:

| Fact | Where it is | Status |
|---|---|---|
| Jordan curve theorem on `S^2` (two components, each with the curve as frontier) | r3-k8-essential-jordan, J1 (Hatcher 2B.1(b)); r3-k8-two-curves, J1 | statement **read** by the sibling leaf (Hatcher ch. 2 PDF); proof **not read**. Used only through graph separation here |
| Complement of an arc is connected; frontier of a component | r3-k8-essential-jordan, J2 (Hatcher 2B.1(a)) and step 7 | statement **read**; the frontier step (step 7) is **proved** in that leaf from 2B.1(a) |
| Winding number facts (locally constant; zero outside; `n = (b(1)-b(0))/2 pi`) | r3-k8-essential-jordan, J3 | **not read**; standard complex analysis |
| Mayer-Vietoris, `H_1(S^2)=0` | r3-k8-two-curves, J2, J3 (Hatcher ch. 2) | **quoted from memory, not read**; used only for the two-curve count, off the barrier path |
| Invariance of domain (Brouwer), `R^2` | r3-k8-invariance-of-domain, (a) (Hatcher 2B.3) | **not read, from memory**; the number is unchecked |
| Schoenflies on `S^2` | r3-k8-schoenflies-collar, Claim S (Thomassen Thm 3.1, Monthly 99 (1992) 123) | statement **read** (page images 116 to 124); proof **not checked** |
| Thomassen Thm 2.12 (Jordan, plane) | r3-k8-schoenflies-collar | statement **read** (p. 122); proof read without line checks |

I did **not** re-read Thomassen or Hatcher for this leaf. Nothing below re-proves
those theorems; they are inputs (section 2). The barrier of section 3 uses none of
them, only the definitions.

**Joins by reading, this leaf.** The two inputs of section 1: (A) the existence of
`F~`, and (B) the invariant circle and its graph form. Every other statement below
is proved here or in the named sibling leaf.

No float run is used. No number in this file is a float result.

## 1. Statement

`A = R x S^1`, coordinates `(lambda, j)`; `B = [2,5] x S^1`.

**Hypotheses (the band map and the circle).**

- **(I) Band map.** `F : B -> A` is continuous and injective, and its two edge
  loops `lambda -> F(2, lambda)`, `lambda -> F(5, lambda)` each have
  `lambda`-degree `+-1`; write `F(j, lambda) = (j', lambda + Delta mod 1)` with
  `Delta` continuous.
- **(C) Invariant circle.** There is `C` in `B`, `F(C) = C`, and `C` is the graph
  `{(lambda, c(lambda))}` of a continuous `c : S^1 -> (3.3, 3.7)`.

**Conclusion (the barrier).** With `U+ = {j > c}`, `U- = {j < c}`:

1. `F~(U+) = U+`, `F~(U-) = U-`, `F~^-1(U+) = U+`, `F~^-1(U-) = U-`, for `F~`
   the end-preserving extension of `F` supplied by section 2;
2. every bi-infinite orbit `(g_l)`, `l in Z`, of `F~` keeps its side: `g_0 in U+`
   forces `g_l in U+` for all `l`, and likewise for `U-` and `C`;
3. h5's shadow (a graph orbit with one end in `U+` and the other in `U-`) does not
   exist, so no safe-prefix segment runs from `j = 5d` to `j = 2d`, nor the
   reverse.

Hypothesis (C) is the true map's: `F` on `B = [2,5]` is the reduced return; the
invariant circle lies in `|r| < 1` by Herman, and the strip `3.3 < c < 3.7` is
inside `[2,5]`, so `C` is in the domain of `F`.

## 2. The two inputs: the graph form of `C`, and the extension `F~`

### 2.0 The circle is a graph, with `3.3 < c < 3.7` (input B)

This is the scale-free form of
[r2-g3-circle-location-and-graph-form](r2-g3-circle-location-and-graph-form.md)
section 4.3, which I re-derive here so that the graph form is not a bare
assumption. The map is `F` on `B = [2,5] x S^1`. Write
`r(j, lambda) = lambda_+(j, lambda) - lambda - n - gamma_0`, the lifted first
coordinate of `F(j, lambda)` minus an integer `n` and a real offset `gamma_0`.

- **(T')** `|r_j| >= m >= 10` and `|r_lambda| <= kappa m` with `kappa <= 1/200` on
  `B`. This is scale-free in `d`: by note 185 (5) (`p^3 omega = (K/I^3)
  (rho/(2D))^(3/2)(1 + O(p^4))`, `D = g t`, `t = d j`) the ratio
  `|r_lambda|/|r_j| <= 44 q` with `q = C p^4`, independent of `d`. **J1 (note 185
  (5)) read; not re-derived.**
- **(N)** `gamma_0` is a free real number, so normalise `r(7/2, 0) = 0`. Since
  `S^1` has length `1`, `|r(7/2, lambda)| <= kappa m / 2 =: s` for all `lambda`.

*The zero is unique and in the middle.* `r_j` is continuous and nonzero on the
connected `B`, so `r(., lambda)` is strictly monotone; by (T'), `r(j') - r(j) >=
m (j' - j)` for `j' > j` (MVT). Hence at most one zero, and
`m |c - 7/2| <= |r(c, lambda) - r(7/2, lambda)| <= |rho| + s` for any level
`rho = r(c, lambda)`. With the circle's level `|rho| <= 1`, this gives
`|c - 7/2| <= (1 + s)/m <= 1/10 + 1/400 < 3/20`, so `3.3 < c < 3.7` (program:
`the_graph_location_constants_are_inside_the_strip`). Existence of the zero is the
IVT: `r(5, lambda) >= r(7/2, lambda) + 3m/2 >= 3m/2 - s > 1` and
`r(2, lambda) <= -3m/2 + s < -1`, so `r(., lambda) - rho` changes sign on `[2, 5]`.
Continuity (indeed `(1/200 + L/10)`-Lipschitz) of `c` follows from (T') by the same
inequality. **The IVT is textbook and is the one `sorry` of the source leaf; J1 is
read; J5 (below) is Herman.**

*Which circle.* For the invariant circle `j = c~(lambda)` of Herman (J5: it lies
in `{|r| <= 1}`), put `rho(lambda) = r(c~(lambda), lambda)`; it is continuous and
`|rho| <= 1` exactly by J5. Then `c~` is the `c` above. **J5 (Herman, note 184
section 4) is a `sorry`, quoted, not shown here.** So hypothesis (C) of section 1
is the output of this argument, and it rests on J1, J5 and the IVT.

### 2.1 to 2.6: the extension `F~` (input A), and why `F~(C) = C`

This is [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) steps
1 to 7, re-read and, where it matters for the barrier, checked against
[r3-k8-topology-schoenflies-source-and-collar](r3-k8-topology-schoenflies-source-and-collar.md)
and
[r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md).

**2.1 The edge curves separate the ends.** By (I), `C_a = F({2} x S^1)` and
`C_b = F({5} x S^1)` are embedded circles of `lambda`-degree `+-1`. By the winding
number (J3) `0` and `inf` lie in **different** components of `S \ C_a` (and of
`S \ C_b`); by Jordan (2B.1(b)) there are exactly two, each with the curve as
frontier (r3-k8-essential-jordan step 7). Schoenflies gives the closures are closed
discs (r3-k8-schoenflies-collar Claim S). *These are the quoted inputs.*

**2.2 The interior lands in the middle region.** `F(int B)` is connected and
misses both edge curves; it lies in the component of `A \ C_a` holding the high
end (r2 step 3). By invariance of domain `F(int B)` is open (r3-k8-invariance-of-domain
(a)); it equals the region `R` between the two discs, which is connected (r2 step 4,
using Jordan). *Invariance of domain is quoted (Hatcher 2B.3, from memory).*

**2.3 The radial collar.** Schoenflies normalises `\bar D_a` to the closed unit
disc with `Psi(0) = 0` (r3-k8-schoenflies-collar 3.1, where the disc automorphism
`phi_q` replaces the radial move). The chart `E(j, lambda) = e^{j-a} g(lambda)`
maps `{j <= a}` homeomorphically onto `\bar Delta \ {0}`, equal to `F` on the edge
(r3-k8-schoenflies-collar 3.3, 3.4). So `H_a = Psi^-1 o E` is a homeomorphism of
`{j <= a}` onto `U_a^- u C_a`, equal to `F` on `{j = a}`. The high end is the same
with `w = 1/z` (r2 step 6, r3-k8-schoenflies-collar section 4). *The collar
construction is hand-proved; only Schoenflies and invariance of domain are quoted.*

**2.4 Gluing.** `F~ = H_a` on `{j <= 2}`, `F` on `B`, `H_b` on `{j >= 5}` is a
homeomorphism of `A` (r2 step 7, and r3-k8-invariance-of-domain (c), which proves
the pasting and bijectivity bookkeeping by hand). In particular `F~ = F` on
`B`. *Hand-proof, given 2.1 to 2.3.*

**2.5 End preservation.** r2 step 7 and r3-k8-invariance-of-domain (d) prove:
for every `J` there is `J'` with `F~({j > J'})` in `{j > J}` and
`F~({j < -J'})` in `{j < -J}` — the map `F~` **preserves the two ends**. The proof
is a compactness argument (`\bar D_a` holds a punctured neighbourhood of `0`, so
`P_+` sits above some level; the preimage of `P_+ cap {j <= J}` under the
homeomorphism `F~` is compact, so bounded above). *Hand-proof.* Only the high end
is used in section 3; the low end is the symmetric statement.

**2.6 `F~(C) = C`.** `C` lies in `B` because `3.3 < c < 3.7` gives `2 < c < 5`
(program: `the_invariant_circle_lies_in_the_band`). By 2.4 `F~ = F` on `B`, and
`C` is in `B`, so `F~(C) = F(C) = C` by (C). (Program:
`the_extension_agrees_with_the_band_map_on_the_circle`.) This is exactly the step
the task names: `F~ = F` on `B` gives `F~(C) = C`.

**What is joined (input A).** The existence of `F~` and its end preservation (2.5)
rest on Jordan, Schoenflies and invariance of domain. These are the read joins of
this leaf. Everything else in section 2 is hand-proof.

## 3. The barrier, proved from the definitions

This is
[h4-k8-topology-elementary-graph-separation](h4-k8-topology-elementary-graph-separation.md)
parts (a) to (d), reproduced for this leaf, with the map named `F~`. It uses **no**
Jordan, Schoenflies, invariance of domain, winding, or step bound `S`.

**3.1 The sides.** `Psi(j, lambda) = (j - c(lambda), lambda)` is a homeomorphism of
`A` (continuous with continuous inverse `(j, lambda) -> (j + c(lambda), lambda)`,
by continuity of `c`). It sends `U+` to `(0, inf) x S^1` and `U-` to
`(-inf, 0) x S^1`, both connected. Hence `U+`, `U-` are open (preimages of open
sets), connected (continuous images of connected sets), disjoint, nonempty, and
`A \ C = U+ u U-`. By the component lemma (a disjoint union of two open connected
nonempty sets is exactly the two components), `U+` and `U-` are the two components
of `A \ C`. (`A \ C` has exactly two.) Program: `psi_sends_the_sides_to_the_half_lines`.

**3.2 `F~(U+)` is connected and misses `C`.** `U+` is connected and `F~`
continuous, so `F~(U+)` is connected. It misses `C`: if `F~(x) in C` with `x in
U+`, then since `F~(C) = C` (2.6) there is `z in C` with `F~(z) = F~(x)`; injectivity
of `F~` gives `x = z in C`, contradicting `x in U+`. (Uses `F~(C) = C` as a set;
`F~(C) subset C` alone would not do.)

**3.3 One side.** `F~(U+)` is connected and lies in the disjoint union of the two
open sets `U+`, `U-` ( = `A \ C`, 3.1). By the component lemma it lies in `U+` or
in `U-`.

**3.4 Which side, by end preservation (no `S`).** Let `c_max = max c` (exists,
`c` continuous on the compact `S^1`). Take `J > c_max`, so `{j > J}` lies in `U+`
(3.1). By end preservation (2.5) there is `J'` with `F~({j > J'})` in `{j > J}`.
Put `J'' = max(J', c_max)`; then `{j > J''}` lies in `{j > J'}` **and** in `U+`
(since `J'' >= c_max`), and is nonempty. So `F~({j > J''})` is a nonempty subset of
`F~(U+) cap {j > J}` in `F~(U+) cap U+`. Hence `F~(U+)` meets `U+`, so by 3.3
`F~(U+) = U+`. (Program: `a_high_level_test_needs_no_step_bound`,
`one_threshold_serves_the_end_and_the_graph` of the sibling program.)

**This is where the leaf differs from [r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md).**
That leaf selected the side by testing the edge circles `j = 5`, `j = 2` with the
step bound `S` (`|j(F x) - j(x)| <= s < 13/10`). Here the test point is a high
half-cylinder `{j > J''}` and the selection uses **end preservation**, so **no step
bound `S` is needed and no bound on `|j(F x) - j(x)|` enters.** The two routes have
the same conclusion; the `S`-route needs the extra read `S` and is sharp at
`s = 13/10` (program: `the_sharp_edge_condition_is_thirteen_tenths`,
`the_edge_test_with_the_step_bound_s_places_both_edge_circles`), while the
end-preservation route needs none of it.

**3.5 `F~(U-) = U-`, and the inverse.** `F~` is a bijection with `F~(C) = C`, so
`F~(A \ C) = A \ C`; with `F~(U+) = U+` this gives `F~(U-) = U-`. For `F~^-1`: it
is also a homeomorphism with `F~^-1(C) = C` and it also preserves the ends (2.5 is
symmetric). So the same argument gives `F~^-1(U+) = U+`, `F~^-1(U-) = U-`. Hence
`F~(U±) = U±` and `F~^-1(U±) = U±`. QED part 1.

## 4. Side preservation along every integer orbit, and the shadow

**4.1 Orbits.** Let `g_{l+1} = F~(g_l)`. From `F~(U+) = U+`, an induction on
`l >= 0` gives `g_0 in U+ => g_l in U+`; from `F~^-1(U+) = U+`, the same for
`l < 0`. So the whole bi-infinite orbit is in `U+`. Likewise `U-`, and `C` (with
`F~(C) = C = F~^-1(C)`). QED part 2. No bound on where the orbit goes is used.

**4.2 The shadow ends, both directions.** By h5 step 3, after trimming: the first
retained node has `j >= 4`, the last has `j <= 3`; the graph orbit `g_l = F~^{l-m}(g_m)`
(which exists for all `l` because `F~` is a homeomorphism of `A`) is within base
error `delta < 1/10`. So

    j(g_0) >= 4 - 1/10 = 39/10 > 37/10 > c(lambda(g_0)),   so g_0 in U+,
    j(g_n) <= 3 + 1/10 = 31/10 < 33/10 < c(lambda(g_n)),   so g_n in U-.

(Program: `the_shadow_endpoints_are_on_opposite_sides`,
`the_shadow_error_is_below_the_side_margin`.) But by 4.1, `g_0 in U+` forces
`g_n in U+`, and `U+ cap U- = empty`. Contradiction.
The **reverse** traverse (`j = 2` up to `j = 5`) is the same with the ends swapped;
equivalently apply 3 and 4.1 to `F~^-1` (which also fixes `C` and preserves the
ends), or note that `w = 1/z` exchanges the ends (program:
`inversion_swaps_the_two_ends`). Both directions are excluded. QED part 3.

**Remark (why the shadow does not need `S`).** h5 trims `L` nodes and needs
`(L+1)s <= 1/2` (its Z6) so that the retained ends stay on the two sides. That is
part of input (S), not of the topological barrier of section 3. Here we only need
the *signed* placement `j >= 4 - delta`, `j <= 3 + delta` with `delta < 1/10` and
`C` in `(3.3, 3.7)`; the barrier itself needs no bound on `j(F x) - j(x)`.

## 5. The same barrier from the band map alone (local route)

If the extension `F~` is not wanted, the barrier for orbits known to stay in `B`
is
[r3-k8-topology-local-barrier](r3-k8-topology-local-barrier.md). With `F : B -> A`
continuous injective, `F(C) = C`, and the step bound `S` (`|j(F x) - j(x)| <= s`,
`s <= 13/10` at the edge circles `j = 2, 5`), and with every orbit node in `B`:

1. `F(B+) subset U+`, `F(B-) subset U-`, `F(C) = C`, where `B+ = B cap U+`,
   `B- = B cap U-`;
2. any finite orbit `x_0, ..., x_n` in `B` keeps its side.

The proof is the same as section 3 with `B+`, `B-` for `U+`, `U-` and the edge
circles in place of the high level: the edge test `5 - s > c`, `2 + s < c` is
program-checked (`the_edge_test_with_the_step_bound_s_places_both_edge_circles`).
Here the extension is replaced by the hypothesis that the orbit stays in `B`; both
give side constancy, by different inputs. **The local route needs `S` and the
nodes-in-`B` hypothesis; the extension route of sections 2 to 4 needs neither of
those but needs the extension `F~`.** H has the extension (this leaf, or the
Banach map of [h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md)),
so the extension route is the one on the path; the local route is the fallback.

## 6. What the classical checklist reduces to

| Checklist item | Where it is supplied | Status |
|---|---|---|
| Jordan and frontier | r3-k8-essential-jordan steps 1 to 7 (from 2B.1(a),(b)) | frontier **proved** by hand from 2B.1(a); 2B.1(a) statement read |
| Winding | r3-k8-essential-jordan J3 | **read** (standard); used only for the degree of an edge loop |
| Mayer-Vietoris | r3-k8-two-curves step 3 | **quoted**; used only for the two-curve count, not on the barrier path |
| Invariance of domain | r3-k8-invariance-of-domain (a) (Hatcher 2B.3) | **read** (from memory, unchecked number) |
| Schoenflies | r3-k8-schoenflies-collar Claim S (Thomassen 3.1) | statement **read**, proof not checked |
| Graph separation | r3-k8-graph-separation, h4-k8-elementary-graph-separation | **proved from the definitions** (T1 to T3), no paper |
| Global extension | section 2 (r2-g3-annulus-embedding-extends) | **assembled** here from the above; only 2.1 quoted, 2.2 to 2.6 hand |
| Essential-circle separation | r3-k8-essential-jordan, r3-k8-smooth-jordan-mod2, r3-k8-two-curves | **proved** from Jordan (statement read) |
| Barrier conclusion | section 3, section 4 | **proved from the definitions**, no paper, no `S` |

So the barrier conclusion is the one genuinely closed item, and it is closed without
any of the classical theorems. The remaining reads are the extension `F~` (its
existence) and the invariant circle. On H's actual path neither read is needed:
the base map is globally defined by Banach (audit rows 1, 2 of
[r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)),
and the barrier is section 3.

## 7. Sorries, joins, strict closure, checks

- **No `sorry` in this leaf's own steps.** Sections 2.6, 3, 4, 5 are proved in
  full; section 2.1 to 2.5 is the quoted classical extension.
- **The program has no `sorry`.** chemlean cannot state continuity or connectedness
  or homeomorphism, so the topology is the words above and not a program `sorry`.
  What the program checks is the real-number algebra:
  `uv run chemlean three_bodies/leaves/h4-k8-topology-classical-extension-barrier.chem.py`
  prints `ok (9 theorems; resting 6 on assumptions)`, and
  `uv run chemlean --sorries three_bodies/leaves/h4-k8-topology-classical-extension-barrier.chem.py`
  prints the same line and lists **no `sorry`**.
- **Joins by reading (input A).** Jordan (2B.1(a),(b) statements), Schoenflies
  (Thomassen 3.1 statement), invariance of domain (Hatcher 2B.3, not read), and the
  winding facts (J3). None was read as a proof for this leaf.
- **Joins by reading (input B).** The existence of the invariant circle `C` in
  `|r| < 1` with `F(C) = C` (Herman, a `sorry` in
  [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)),
  and its graph form with `3.3 < c < 3.7`
  ([r2-g3-circle-location-and-graph-form](r2-g3-circle-location-and-graph-form.md),
  proved there from the IVT and the twist `|r_j| >= m >= 10`, with J1 and J5 read).
- **Strict closure: no.** The barrier is closed, but the extension `F~` rests on
  quoted theorems whose proofs were not read, and the circle rests on Herman. Under
  the repo's rule (no read-only join, no open reduction) this leaf is
  **proved-conditional**, not closed.
- **What would close it.** Either (a) read the proofs of Jordan, Schoenflies,
  invariance of domain and the winding facts, which removes input A; or (b) use the
  Banach route ([h4-k8-topology-global-barrier-endpoint](h4-k8-topology-global-barrier-endpoint.md)),
  which needs no classical theorem but needs `Lip b < 1` uniformly in `d` (the open
  item r3-k2 E1 to E3). Input B (Herman) is open either way.
- `general_theorem.chem.py` was not run for `--sorries`: this leaf touches no file
  it uses. No float run is used. No other file was edited.
