# r2: an embedded annulus of degree 1 extends to the whole cylinder

Round 2 leaf. It serves Z4 of
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md)
(the extension `G~`; h5 F3) and supplies the hypothesis that
[r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md) takes as
given. Kind: textbook. Program:
[r2-g3-annulus-embedding-extends.totum.py](r2-g3-annulus-embedding-extends.totum.py).

**Verdict: proved-conditional.** The statement is true as written, and it
is simpler than the outline. Every step is shown in words from four classical
theorems. Those theorems are quoted and not read here (see below), and in the
program they are three named `sorry`. Epstein 1966 is not needed. Nor is the
Alexander trick or the annulus theorem: an explicit radial collar does the
extension. Nor is condition (i) beyond the degree of the two edge loops.

## Joins by reading, and sources

- **J1. Jordan curve theorem** (an embedded circle in `S^2` has exactly two
  complementary components, each with that circle as its boundary). Quoted
  from memory, **not read**.
- **J2. Schoenflies theorem** (the closure of each component is a closed disc,
  and there is a homeomorphism of `S^2` taking it to the unit disc). Quoted,
  **not read**.
- **J3. Invariance of domain** (Brouwer): a continuous injective map from an
  open set of `R^2` (or a surface) into a surface is open. Quoted, **not read**.
- **J4. Winding number** of a loop in `C \ {0}`: homotopy invariant, constant
  on components of the complement of the loop, zero on the unbounded one.
  Standard, **not read**.
- Epstein, *Curves on 2-manifolds and isotopies*, Acta Math 115 (1966): named
  in the outline, **not read, not used**.
- Notes 184 s4 and h5 F3 for the claim: read as quoted in the h5 leaf, nothing
  rests on them. No float run is used.

If J1 to J4 are accepted as textbook, nothing else is joined by reading.

## Statement (as written, true)

`A = R x S^1`, `a < b`, `B = [a,b] x S^1`, `F : B -> A` continuous and
injective, `F(j, lambda) = (j', lambda + Delta mod 1)` with `Delta`
continuous, `F({a} x S^1) in {j < m}`, `F({b} x S^1) in {j > m}`.
Then: (1) `F(B)` is the closure of the region between `C_a = F({a} x S^1)`
and `C_b = F({b} x S^1)`; (2) `F` extends to a homeomorphism `F~` of `A`
with `F~({j <= a})` the closure of the component of `A \ F(B)` that holds the
low end, `F~({j >= b})` likewise for the high end; (3) `F~` preserves the
ends: for every `J` there is `J'` with `F~({j > J'}) in {j > J}`, and
`F~({j < -J'}) in {j < -J}` after replacing `J` suitably (step 7).

Remarks. Only the degree of the two edge loops is used from (i): the loop
`lambda -> F(a, lambda)` has `lambda`-coordinate rising by exactly
`1 + (Delta(a,1) - Delta(a,0)) = 1`, since `Delta` is a function on the circle.
Injectivity on the interior and continuity of `Delta` inside `B` are not
used beyond that. Orientation of `lambda` is not an issue: degree `-1` would
do as well.

## Proof

Coordinates: `z = exp(j + 2 pi i lambda)` identifies `A` with `C \ {0}`;
`S = C u {inf}`. The low end is `0`, the high end is `inf`. So
`A = S \ {0, inf}`, and `{j < t}` is the punctured disc `0 < |z| < e^t`.

**Step 1. The edge curves are Jordan curves that separate the ends.**
`F` is injective, so `C_a`, `C_b` are embedded circles. The loop `F(a, .)`
has winding number `1` about `0` (J4; the argument of `z` rises by `2 pi`).
By J1 `S \ C_a` has two components. The winding number is constant on a
component and is `0` on the one holding `inf`. So `0` and `inf` lie in
different components. Call `D_a` the one holding `0`, `E_a` the one holding
`inf`, and `U_a^- = D_a \ {0}`, `U_a^+ = E_a \ {inf}`. These are the two
components of `A \ C_a`. The same gives `D_b` (holding `inf`), `E_b`
(holding `0`), `U_b^+ = D_b \ {inf}`, `U_b^- = E_b \ {0}`.
By J2 the closures `\bar D_a`, `\bar D_b` are closed discs, with `0` (resp.
`inf`) in the interior.
(Program: the winding step is `the_lambda_coordinate_of_an_edge_loop_winds_once`.)

**Step 2. Which side (this is where (ii) enters).** The set `{j >= m}` is
connected (a closed half cylinder), misses `C_a` (which is in `{j < m}`),
and has points near `inf`. So it lies in `U_a^+`. Hence
`C_b in {j > m} in U_a^+`. Symmetrically `{j <= m}` is connected, misses
`C_b`, and has points near `0`, so it lies in `U_b^-`, and `C_a in U_b^-`.
Next, `\bar D_a` is connected and misses `C_b`, so it lies in a single
component of `S \ C_b`; it holds `0`, so it lies in `E_b`. Likewise
`\bar D_b in E_a`. So `\bar D_a` and `\bar D_b` are disjoint closed discs,
`0` is in the interior of `\bar D_a`, and `inf` in the interior of `\bar D_b`.
Put `R = S \ (\bar D_a u \bar D_b)`. Then
`A = U_a^- u C_a u R u C_b u U_b^+`, a disjoint union with `U_a^-`, `R`,
`U_b^+` open.

**Step 3. The interior lands in `R`.** `F(int B)` is connected, and it misses
`C_a` and `C_b` by injectivity. So it lies in one component of `A \ C_a`.
Suppose it lay in `U_a^-`. Then `F(B) = F(closure of int B)` lies in the
closure of `F(int B)`, so `C_b` lies in `U_a^- u C_a`, and misses `C_a`,
so it lies in `U_a^-`. This contradicts `C_b in U_a^+` of step 2. So
`F(int B) in U_a^+`. In the same way `F(int B) in U_b^-`. And
`U_a^+ n U_b^- = R` (by step 2).

**Step 4. `F(int B) = R`.** `int B = (a,b) x S^1` is a surface, so by J3
`F(int B)` is open. Also `F(int B) = F(B) n R` (as `F(C-edges)` is
`C_a u C_b`, which misses `R`), so it is closed in `R`, since `F(B)` is
compact. Now `R` is connected: put `V = S \ \bar D_a`. By J2 `V` is an
open disc, so `V` is homeomorphic to the plane. In `V`, `C_b` is a Jordan
curve, and `V \ C_b` has exactly two components by J1 in the plane. One of
them is `D_b` (open, connected, in `V`, with boundary in `C_b`). The other is
therefore `V \ \bar D_b = R`, so `R` is connected. A nonempty subset of
a connected space that is open and closed is everything. So
`F(int B) = R`, and `F(B) = R u C_a u C_b`, which is the closure of `R`.
This is (1). Also `A \ F(B) = U_a^- u U_b^+`, and the component with large
`j` is `U_b^+`, whose closure in `A` is `U_b^+ u C_b`; the other is `U_a^-`.

**Step 5. The collar at the low end.** By J2 there is a homeomorphism
`Psi` of `S` with `Psi(\bar D_a) =` the closed unit disc `\bar Delta`.
The interior point `Psi(0)` can be moved to `0` by a homeomorphism of
`\bar Delta` fixed on the boundary circle (join each point to the boundary by
the straight segment from `Psi(0)` and rescale; standard). So take
`Psi(0) = 0`. Then `Psi` maps `\bar D_a \ {0} = U_a^- u C_a` onto
`\bar Delta \ {0}`, and `g = Psi o F(a, .)` is a homeomorphism from the
circle `{j = a}` onto the unit circle (continuous bijection between compact
Hausdorff spaces: `F(a,.)` is a bijection onto `C_a` and `Psi(C_a)` is the
unit circle). Define
`H_a(j, lambda) = Psi^{-1}( e^{j-a} g(lambda) )` for `j <= a`.
For `j <= a` the radius `e^{j-a}` is in `(0, 1]` (program:
`the_collar_radius_is_at_most_one_exactly_below_the_edge`). The map
`(j, lambda) -> e^{j-a} g(lambda)` is a homeomorphism of `(-inf, a] x S^1`
onto `\bar Delta \ {0}`: its inverse is `w -> (a + ln|w|, g^{-1}(w/|w|))`.
So `H_a` is a homeomorphism of `{j <= a}` onto `U_a^- u C_a`, and
`H_a = F` on `{j = a}`.

**Step 6. The collar at the high end.** The same with `0` and `inf`
exchanged: use the homeomorphism `w = 1/z` of `S`, in which the high end is
`0` (program: `the_inversion_swaps_the_collar_sides`). This gives `H_b`, a
homeomorphism of `{j >= b}` onto `U_b^+ u C_b`, equal to `F` on `{j = b}`.

**Step 7. Gluing, and the ends.** Define `F~ = H_a` on `{j <= a}`, `F` on `B`,
`H_b` on `{j >= b}`. The three domains are closed and cover `A`, they
agree on the overlaps, so `F~` is continuous (pasting lemma). Its image
pieces are `U_a^- u C_a`, `F(B)`, `U_b^+ u C_b`; they cover `A` (step 2) and
meet only in `C_a` and `C_b`, where the three maps agree and are injective.
So `F~` is a bijection. The three image pieces are closed in `A`, and
`F~^{-1}` is continuous on each (`H_a^{-1}`, `H_b^{-1}`, and `F^{-1}` on `F(B)`
since `B` is compact and `A` Hausdorff). By the pasting lemma `F~^{-1}` is
continuous. So `F~` is a homeomorphism, with `F~({j <= a}) = U_a^- u C_a`
and `F~({j >= b}) = U_b^+ u C_b`. This is (2).
Ends: fix `J`. `\bar D_a` is a neighbourhood of `0` in `S`, so it holds
`{j < J0}` for some `J0`; and it is disjoint from `\bar D_b`, so
`U_b^+ u C_b in {j >= J0}`. Then `K = (U_b^+ u C_b) n {j <= J}` is closed in
`A` and sits in `[J0, J] x S^1`, so it is compact. Its preimage under the
homeomorphism `F~` is compact, so it lies in `{j <= J'}` for some `J' >= b`.
If `x` has `j(x) > J'` then `x` is in `{j >= b}`, so `F~ x` is in
`U_b^+ u C_b`; if `j(F~ x) <= J` we would have `F~ x in K` and so
`j(x) <= J'`. So `j(F~ x) > J`. This is the high end. The low end is the same
with `\bar D_b` and `{j >= -J}`. This is (3). QED.

## What this does and does not give for h5

- It gives Z4's extension as a pure topology fact: `G` on `B = [2,5] x S^1`
  (edge circles in `{j < m}` and `{j > m}` for `m` between them, which the
  step bound S of the r2-g3-barrier leaf places) has an end-preserving
  homeomorphic extension to the whole cylinder. Hypotheses to check in h5:
  `G` injective on `B` (r2-g4-embedding-injective, a separate leaf, not read
  here), and the `lambda`-form (i). The form (i) holds for `G` when the
  `lambda`-component is the circuit shift plus a periodic function.
- It does **not** give that `F~` is symplectic, area preserving, or twist;
  none is claimed. The barrier argument needs none.
- It gives no invariant circle for `F~`. Whether the circle `C` of Z4 is
  invariant under this `F~` (not just under `G` on its own domain) is a
  separate point: `C` lies in `B` only if `G(C) = C` with `C` in `B`; here
  `3.3 < c < 3.7` is inside `[2,5]`, so `F~ = G` there. That is a
  hypothesis on `G`, not shown here.
- The extension is not unique and not canonical. Only existence is shown.

## Checks

`uv run totum three_bodies/leaves/r2-g3-annulus-embedding-extends.totum.py`
runs the three scalar theorems and ends "not finished" with three `sorry`:
Jordan and Schoenflies, invariance of domain, connectivity of `R`. Each is
quoted from J1 to J3 above. `--sorries` on `general_theorem.totum.py` was not
re-run; no other file was edited.

Round 2 adversarial check: the three scalar theorems are near-tautologies. The
collar-radius one does not prove that exp is increasing or that r <= 1 for
j <= a; that is hand-read calculus, as is the lift of the argument in step 1.
Nothing in the proof rests on the program beyond that arithmetic. The
topology rests on J1 to J4 alone.
