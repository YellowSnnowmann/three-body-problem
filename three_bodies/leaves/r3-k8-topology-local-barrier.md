# r3: the circle is a barrier for orbits that stay in B (no extension)

Round 3 leaf, serves `k8-topology`. Kind: new-math. Program:
[r3-k8-topology-local-barrier.totum.py](r3-k8-topology-local-barrier.totum.py).
It replaces step 4 of [h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md)
(Z4) and [r2-g3-barrier-from-extension](r2-g3-barrier-from-extension.md)
whenever every node of the orbit is known to lie in `B`.

**Verdict: proved-conditional.** The statement is true as posed. Every step is
shown in words. In the program the three topology steps are `sorry`, each
shown below from textbook facts T1 to T3. The conditions are the hand joins
listed next, not gaps in the proof.

## Joins by reading, and sources

- **J1. `F = G` on `B`.** `F` is the circuit map of h5 on the band. Read in h5,
  not checked here.
- **J2. `G(C) = C` as sets** (not only `G(C) subset C`). Needed in step 2
  (injectivity) and in step 5. Read in h5 Z4, not checked here.
- **J3. S.** `|j(F x) - j(x)| <= s` for `j(x)` in `{2, 5}`, with `s < 13/10`
  (the proof only uses `s <= 13/10`). Read in h5 Z5, Z6, not checked here.
- **J4. The nodes of the traverse lie in `B`.** This is the "Z2 reading" of h5
  section 3 (retained nodes lie in `2 < j < 5`). Read, not checked here. It is
  the one hypothesis that takes the place of the extension. Without it the
  orbit can leave `B` (step 5 shows why it is needed).
- **J5. The shape of `C`.** `c : S^1 -> (3.3, 3.7)` continuous and `C` its
  graph, as in the graph-separation leaf. That leaf has only its program in
  this tree (`r3-k8-topology-graph-separation.totum.py`; no `.md`). I read the
  program. I do not rely on it: the three facts used here are proved below from
  T1 to T3.
- **Sources.** Own derivation, the shape of steps 2 and 3 of
  r2-g3-barrier-from-extension (read) with `B+`, `B-` in place of `U+`, `U-`.
  Read: h5 step 4, the Z2 reading paragraph, r2-g3-barrier-from-extension.
  Nothing is quoted. No float run is used.
- **Textbook facts used (T1 to T3), stated and not proved here:**
  T1 a continuous image of a connected set is connected;
  T2 a product of connected spaces is connected, and a continuous image of one
  is connected;
  T3 a connected subset of `X u Y`, with `X`, `Y` disjoint and open in the
  ambient space, lies in `X` or in `Y`.

## Statement

Let `A = R x S^1` with coordinates `(lambda, j)`, `B = [2,5] x S^1`. Let
`c : S^1 -> (3.3, 3.7)` be continuous, `C = {j = c(lambda)}`,
`U+ = {j > c}`, `U- = {j < c}`. Then `C` lies in `B`, and
`B = B- u C u B+` with `B+ = B n U+ = {c < j <= 5}`,
`B- = B n U- = {2 <= j < c}`.

Let `F : B -> A` be continuous and injective with `F(C) = C`, and let S hold
with `s <= 13/10`. Then:

1. `F(B+) subset U+`, `F(B-) subset U-`, `F(C) = C`.
2. If `x_0, ..., x_n` are points of `B` with `x_{k+1} = F(x_k)` and `x_0` is in
   `U+` (resp. `U-`, resp. `C`), then every `x_k` is in `U+` (resp. `U-`,
   resp. `C`).
3. In particular `x_0` in `B+` and `x_n` in `B-` is impossible, and so is
   `x_0` in `B-` and `x_n` in `B+`. The reverse direction needs no `F^-1`: see
   step 5.

No extension of `F` beyond `B`, no end preservation, no surjectivity, no
continuity of `F^-1`, and no Jordan or Schoenflies theorem is used.

## Proof

**Step 1. The pieces are connected.** The map
`P+(t, lambda) = (lambda, c(lambda) + t (5 - c(lambda)))` from `(0,1] x S^1`
is continuous. Its image is exactly `B+`: for a point `(lambda, j)` with
`c < j <= 5`, take `t = (j - c)/(5 - c)`, which is in `(0,1]` (the program
checks that the image has `c < j <= 5`, using `c < 37/10`). By T2, `B+` is
connected. In the same way `P-(t, lambda) = (lambda, c(lambda) - t (c(lambda) - 2))`
from `(0,1] x S^1` has image exactly `B-`, with `2 <= j < c` (program, using
`c > 33/10`). So `B-` is connected. Also `B+`, `B-`, `C` are pairwise disjoint
and cover `B`, because for each `lambda` the value `j` is above, below or equal
to `c(lambda)`.

**Step 2. The image of `B+` misses `C`.** Suppose `y = F(x)` lies in `C` with
`x` in `B+`. Since `F(C) = C`, there is `x'` in `C` with `F(x') = y`. By
injectivity `x = x'`, so `x` is in `C`. But `x` in `B+` has `j > c`, so it is
not in `C`. Contradiction. So `F(B+) subset A \ C = U+ u U-`. The same for
`B-`. (Here `C subset F(C)` is used. If only `F(C) subset C` were known, a point
of `C` outside `F(C)` could be the image of a point of `B+`.)

**Step 3. One side.** `F(B+)` is connected (T1 and step 1). `U+` and `U-` are
open in `A`, disjoint, and their union is `A \ C`. By T3 (and step 2), `F(B+)`
lies in `U+` or in `U-`. The same holds for `F(B-)`. (`U+` and `U-` are open
because `c` is continuous, so `j - c(lambda)` is continuous and they are its
open half-lines.)

**Step 4. Which side.** The circle `{j = 5}` lies in `B+` since `5 > 3.7 > c`.
Take a point `x` of it. By S, `j(F x) >= 5 - s >= 5 - 13/10 = 3.7 > c`
(program: the top circle theorem). So `F x` is in `U+`. Hence `F(B+)` meets
`U+`, and so `F(B+) subset U+` by step 3.

The circle `{j = 2}` lies in `B-` since `2 < 3.3 < c`. Take a point `y` of it.
By S, `j(F y) <= 2 + s <= 3.3 < c` (program: the bottom circle theorem). So
`F y` is in `U-`, hence `F(B-) subset U-`.

`F(C) = C` is given. This proves part 1.

**Step 5. Orbits.** Let `x_0, ..., x_n` be in `B` with `x_{k+1} = F(x_k)`.
Each `x_k` is in exactly one of `B+`, `C`, `B-` (step 1). Their images lie in
`U+`, `C`, `U-` respectively (part 1). These three sets are pairwise disjoint.
So the side of `x_{k+1}` is the side of `x_k`, where "side" is the label
`+`, `C`, `-`. Here `x_k` in `B` and `x_k` in `U+` mean `x_k` in `B+`. (The
program says this as an induction.) Induction on `k` gives the forward claim.

Backward: if `x_n` is in `U-`, and `x_k` were in `B+` or in `C`, then `x_n`
would be in `U+` or in `C` by the forward claim, but it is in `U-`. So `x_k` is
in `B-`, which is in `U-`. The same for `U+` and `C`. So the label is constant
along the whole orbit, in both directions. The "in particular" follows,
since `U+` and `U-` are disjoint. QED.

## Where each hypothesis bites

- **J4 (nodes in `B`).** `F(B+) subset U+` does not say `F(B+) subset B`. A point
  of `B+` near `j = 5` can be sent to `j > 5`, outside `B`. Then `F` is not
  defined there on `B` and the next node is not an `F`-image of anything the
  theorem controls. The claim in step 5 is conditional on each `x_k` lying in
  `B`. So J4 replaces the extension: the extension handled it by making the
  orbit continue in `A`. Now the nodes are required to stay in the domain.
  What h5 asserts as its "Z2 reading" is exactly this.
- **J2 (`F(C) = C`).** Used in step 2 and in the case `x_0` in `C`. `F(C) subset
  C` alone does not give step 2.
- **Injectivity.** Used in step 2 only.
- **S.** Used in step 4 only, on the two edge circles. The test needs
  `5 - s > c` and `2 + s < c` for every `c` in `(3.3, 3.7)`. The condition
  `s <= 13/10` is enough, since `c < 3.7` and `c > 3.3` are strict. If S fails,
  the image of an edge point can land on or across `C`, and the argument gives
  nothing. No claim of sharpness is made beyond that.
- **`c` continuous.** Used for `U+`, `U-` open and for `P+`, `P-` continuous.
  Without continuity `C` need not separate.
- **`B` closed.** `F` is only asked to be continuous on `B`, a closed
  annulus: connectedness of `B+` and `B-` is all that is used, not openness in
  `A`. Note `B+` is not open in `A`, because of its top edge. That does not
  matter: `U+`, `U-` (open) are what the connected image must be placed in.

## What this does to the contradiction in h5

Step 4 of h5 (Z4) asked for `G~`, a homeomorphism of the cylinder with
`G~ = G` on `B`, preserving ends. This leaf shows that the barrier property
needs only J1 to J4. The hand joins that remain are: `F = G` on `B`;
`G(C) = C` as a set; S; and that the traverse lies in `B`. The least-checked
join of h5 (F3, existence of `G~`) is no longer in the contradiction. The
statement of Z4 should now say: "the circle `C` is an invariant graph of the
return map on `B`, with `G(C) = C`, and injective `G` on `B`".

What is not done here: that `G` is injective on `B` (which h5 gets from
sibling leaves, read there, not rechecked); that `G(C) = C` as a set and not
only `G(C) subset C`; and that S holds. For a map with `G(C) subset C` only,
the corrected statement is: add the hypothesis `C subset G(C)`, or prove
`F(B+) cap C = empty` another way.

## Check (a program)

`uv run totum three_bodies/leaves/r3-k8-topology-local-barrier.totum.py`:
9 theorems, 6 rest on assumptions (the inequalities, as given hypotheses),
3 rest on `sorry`: the two topology facts of steps 2 to 3 and the induction of
step 5. Each is proved in words above from T1 to T3. `--sorries` lists these
three.
