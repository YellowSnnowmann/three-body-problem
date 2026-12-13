# r2: the circle is a barrier, from the extension

Round 2 leaf. It serves Z4 of
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md)
(section 3, step 4). Kind: reduction. Program:
[r2-g3-barrier-from-extension.chem.py](r2-g3-barrier-from-extension.chem.py).

**Verdict: proved-conditional (adversarially re-read in round 2: sound; one muddled paragraph fixed).** The statement is true, and the proof is
shorter than the outline. It needs one hypothesis (S) that the outline
did not name. Every step is shown in words. Two topology steps are `sorry` in
the program, as in the h5 leaf.

## Joins by reading, and sources

- **S (step bound on the two edge circles).** For every `x` with `j(x) = 5`
  or `j(x) = 2`, `|j(G x) - j(x)| <= s`, with `s < 13/10`. The outline asks
  for `s < 1/8`, which is more than enough. S comes from Z5 and Z6 of the h5
  leaf (read there, not checked). It is not a consequence of "G(B) is
  separated", because that phrase has no definition here.
- **Sibling leaf.** `r2-g3-annulus-embedding-extends` is not in
  `three_bodies/leaves/`. I could not read it. Nothing here uses it except
  through S, and through the existence of `G~`, which is the hypothesis.
- **Source.** h5 section 3 step 4 and Z4: read, proved in words there.
  Notes 184 s4 and 185 s5 are not re-read here, and nothing rests on them.
- No float run is used.

## Statement (corrected)

Let `A = R x S^1`, `B = [2,5] x S^1`. Let `G~ : A -> A` be a continuous
bijection (a homeomorphism in the intended use) with `G~ = G` on `B`.
Assume S. Let `c : S^1 -> (3.3, 3.7)` be continuous, `C = {j = c(lambda)}`,
`G~(C) = C`, `U+ = {j > c}`, `U- = {j < c}`. Then:

1. `G~(U+) = U+` and `G~(U-) = U-`.
2. If `x` lies in `U+` (or `U-`, or `C`), then every `G~^n x`, `n` in `Z`,
   lies in the same set.

The wording "G~ lies above G(j=5 circle)" and the end preservation of h5
step 4 are not used. Only `G~ = G` on the two edge circles, S, and
bijectivity are used. So this is a stronger result than the outline.

## Proof

**Step 1. The pieces.** The map `(lambda, j) -> (lambda, j - c(lambda))` is a
homeomorphism of `A`. It takes `U+` to `(0, inf) x S^1` and `U-` to
`(-inf, 0) x S^1`, both connected, and `C` to `{0} x S^1`. So `U+`, `U-` are
open, connected, disjoint, and `A = U+ u C u U-`. (`sorry` in the program:
connectedness of the two sides.)

**Step 2. One side each.** `G~` is a bijection with `G~(C) = C`, so
`G~(A \ C) = A \ C = U+ u U-`. The set `G~(U+)` is connected, being a
continuous image of a connected set, and lies in `U+ u U-`, a union of two
disjoint open sets. So it lies in `U+` or in `U-`. The same holds for
`G~(U-)`. (`sorry`: connectedness of a continuous image.)

**Step 3. Which side.** Take `x` with `j(x) = 5`. Since `c < 3.7 < 5`, `x`
is in `U+`. Also `x` is in `B`, so `G~ x = G x`, and by S
`j(G~ x) >= 5 - s > 3.7 > c` (the program proves it for `s < 1/8`, and for
`s <= 6/5`). So `G~ x` is in `U+`. Hence `G~(U+)` meets `U+`, so
`G~(U+) subset U+`.

Take `y` with `j(y) = 2`. Since `c > 3.3 > 2`, `y` is in `U-`. By S,
`j(G~ y) <= 2 + s < 3.3 < c`, so `G~ y` is in `U-`. Hence
`G~(U-) subset U-`.

**Step 4. Equalities.** Let `z` be in `U+`. By surjectivity `z = G~ w`.
If `w` were in `C`, then `z` is in `C`; if `w` were in `U-`, then `z` is in
`U-` by step 3. Both are false, so `w` is in `U+`. So `G~(U+) = U+`.
The same for `U-`. (`sorry`: set bookkeeping, shown here.)

**Step 5. Orbits.** Forward: `x` in `U+` gives `G~ x` in `U+`. Backward:
`G~^-1` is defined by bijectivity. If `x_n` is in `U+` and `x_{n-1}` were
in `U-` or in `C`, then `x_n = G~ x_{n-1}` would be in `U-` or in `C`. So
`x_{n-1}` is in `U+`. By induction the whole orbit is on one side. The case
of `U-` and of `C` is the same. QED.

## Exact hypotheses and where they bite

- **Why 3.7 and 3.3.** The test needs `5 - s > c` and `2 + s < c`. On the
  strip `3.3 < c < 3.7` the sharp condition is `s < 13/10`
  (`5 - s > 3.7` and `2 + s < 3.3`). The `1/8` of Z6 gives room: `5 - 1/8 =
  4.875 > 3.7` and `2 + 1/8 = 2.125 < 3.3`.
- **What S is.** S is a bound on one circuit of `G` on the two edge
  circles only. It does not need `G(B)` to lie in `B`. It does need `G` to
  be the actual circuit map there, not just any extension, so the
  extension must agree with `G` on both edge circles (and `G~ = G` on `B`
  is the stated agreement).
- **What is not needed.** End preservation of `G~`; continuity of `G~^-1`;
  that `G~` is an embedding beyond injectivity and surjectivity. Continuity
  of `G~` alone is used (step 2). In the intended use `G~` is a homeomorphism.
- **What would break it.** If `C` were not invariant, or if S failed on
  either edge circle (a step of size at least `13/10` in `j`), the test
  point could cross `C` and nothing follows. If only `G~(C) subset C`
  were known, a point of `C` not in `G~(C)` could be the image of a point of
  `U+` or `U-`, so step 2 (`G~(A \ C)` misses `C`) would fail. So
  `G~(C) = C` is needed already in step 2, and again in step 4.

## Effect on h5

Z4 can be weakened from "G~ preserves each end" to "G~ is a continuous
bijection of `A` extending `G` on `B`", plus S (which h5 already has as Z5
and Z6). The step-4 text of h5 should then read as steps 2 to 5 above. The
open item that remains for Z4 is the existence of `G~` and of the invariant
circle `C`, which this leaf does not touch.

## Check (a program)

`uv run chemlean` on the program: 5 theorems, 3 rest on assumptions
(the three inequalities), 2 on `sorry` (connectedness; bookkeeping).
These two `sorry` are the topology of steps 1, 2 and 4, proved above in
words.
