# r2: the graph map embeds the band [2,5] x S^1

Round 2 leaf. It serves Z4 (the G3 cylinder) of
[h5-graph-crossing-contradiction](h5-graph-crossing-contradiction.md), as
the input of [r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md).
Kind: reduction. Program:
[r2-g3-graph-map-embeds-band.totum.py](r2-g3-graph-map-embeds-band.totum.py).

**Verdict: proved-conditional.** The claim is true, with one correction. The
statement says "Delta continuous real valued" as if it came with the map. It
does not: it needs the loop `lambda -> lambda'` to have degree 1. That degree
is not free. It is shown here from the shear form of note 184 s4 (join S).
Every other step is shown, given the joins below. The program checks the
order arithmetic and the degree count. Three steps are named `sorry`: two
textbook topology facts, and the first return lemma (quoted).

## Joins by reading, and sources

- **Z5/Z6 (step).** One circuit changes `t` by at most `Bs = C p^-5 exp(-b0/p^3)`,
  and `Bs <= exp(-a/p^3)/8` (this is `s <= 1/8` for `d >= exp(-a/p^3)`).
  Note 185 s3 ("a circuit ... changes t by O(p^-5 exp(-b0/p^3)) from the sole
  term F"): **read**, one paragraph. Z6 is from h5: **read as stated there**.
  Taken as given, not re-derived.
- **T (same `t`).** The `t` of Z5 is the `t` of the section chart `(lambda, t, z)`
  of note 184 s3, so that the J5 base coordinate is the same function. **Read
  by inference, not checked.** This matters: if the two `t` differed by a
  near-identity change of size `p^N`, the step in `j = t/d` would be `p^N/d`,
  which is not small when `d` is `exp(-a/p^3)`. So T is a real join, and it is
  the weakest one here.
- **J5 (h42).** `M = {z = h(t, lambda)}` is a graph over a band of `t` that
  holds `[d, 6d]` in its interior, `h` continuous (C^5 is not needed; the
  smallness of `h` is not used), and the true `Phi` maps `M` into `M` where `t`
  is in the band. h42 J5 / note 184 s3: **read in the h42 leaf, not rechecked**.
- **R (first return).** For the open set `U` in `S+` that holds `M` over the
  band, the hypotheses (a'), (b'), (c) of
  [r2-g3-first-return-smooth-injective](r2-g3-first-return-smooth-injective.md)
  hold. That leaf gives `Phi` continuous (smooth) and injective on `U`.
  **Quoted from that leaf, which is itself proved-conditional.** Checking
  (a'), (b'), (c) at every point of `M` over `[d,6d]` is not done anywhere
  that I read. It is a join, and I do not claim it.
- **S (shear strip).** In note 184 s4, `r = lambda_+ - lambda - n - gamma0` with a
  chosen real lift, and on `|r| <= 2` the map is `(lambda + gamma0 + r mod 1, ...)`.
  The strip is a full annulus `S^1 x [-2,2]` in the `(lambda, r)` chart, inside
  the band. Note 184 s4: **read**. That the strip is inside `[d,6d]` and an
  essential annulus there is read from the note, **not checked**.
- Topology used: homotopy invariance of the degree of a circle map, the
  lifting criterion for the covering `R -> R/Z`. Textbook, **quoted, not read**.

No float run is used. Nothing here rests on a paper that was only quoted,
other than the two textbook facts.

## Statement

`A = R x S^1` with coordinates `(j, lambda)`, `j = t/d`. `M` is the graph of
J5. `pi : M -> (t, lambda)` is the base projection. Put
`G = pi o Phi o (pi|M)^-1`, on the set where `Phi` is defined with image in `M`.
Let `B = [2,5] x S^1`. **Claim.** `G` is defined, continuous and injective on
`B`, and `G(j, lambda) = (j + e, lambda + Delta mod 1)`, where `|e| <= s <= 1/8`
and `Delta : B -> R` is continuous. Then `G` meets (i) and (ii) of the extension
leaf with `m = 7/2`, `a = 2`, `b = 5`.

## Proof

**Step 1. Defined, and the image stays in the band.** Take `(j, lambda)` in `B`.
Then `t = j d` is in `[2d, 5d]`, which is inside the band of J5 (it holds
`[d, 6d]`). So the point `x = (pi|M)^-1(t, lambda)` exists, and `x` is in `U`
(join R). So `Phi(x)` is defined (R). That it lies in `M` needs its `t'` in the band of J5,
which is step 2 below (so read step 2 first: it uses only Z5, not `M`'s image).
Then `Phi(x)` is in `M` (J5). Write its base
coordinates `(j', lambda')` with `j' = t'/d`. Put `e = j' - j`.

**Step 2. The bound on `e` (the C^0 form; this is derived here).** By Z5, one
circuit changes `t` by at most `Bs`, in either sign (join T gives the same
`t`). So `|t' - t| <= Bs <= Y/8` (this needs `x` in the domain of Z5, i.e. `h` small
over the band; that is a hidden use of J5's smallness of `h`, a join) with `Y = exp(-a/p^3) <= d` (Z6 and
`d >= exp(-a/p^3)`). Hence `|e| = |t' - t|/d <= Y/(8d) <= 1/8`. Set `s = 1/8`
(or the smaller number Z5 gives). Program: the two theorems on the step.
Since `j` is in `[2,5]`, `j + e` is in `[15/8, 41/8]`, which is inside
`[1, 6]`, so the image is again over the graph band. This is why
`M`'s band does not need a margin beyond `[d, 6d]`.

**Step 3. Continuous.** `(pi|M)^-1(t, lambda) = (t, lambda, h(t, lambda))` is
continuous, since `h` is. `Phi` is continuous on `U` (join R). `pi` is
continuous. So `G` is continuous as a composite on `B`, as a map into `A`.

**Step 4. Injective.** `(pi|M)^-1` is injective (a graph). `Phi` is injective
on `U` (join R). `pi` is injective on `M` (again a graph), and `Phi(x)` is in
`M`. So the composite is injective.

**Step 5. The lift `Delta`. This is the step the statement hides.** Write
`mu(j, lambda) = lambda' in R/Z`, continuous on `B` by step 3. The question is
whether `mu(j, lambda) - lambda`, a map `B -> R/Z`, lifts to a continuous real
`Delta`. The lifting criterion: it lifts if and only if its restriction to the
generating loop of `pi_1(B) = Z`, the loop `lambda -> (j0, lambda)`, has degree 0.
That degree is `deg mu(j0, .) - 1`. So we need `deg mu(j0, .) = 1`. Two facts:

1. `deg mu(j, .)` does not depend on `j`: the maps `mu(j, .)` for `j` in `[2,5]`
   are homotopic through `j`. Homotopy invariance of the degree.
2. `deg mu(j1, .) = 1` for one `j1` in `[2,5]`. In the chart of note 184 s4,
   on the strip `|r| <= 2`, `lambda' = lambda + gamma0 + r`, with `r` real valued
   and continuous (join S). Over one turn of `lambda` along the essential loop
   `r = 0`, `lambda'` rises by `1 + 0` (program: `the_shear_strip_has_degree_one`).
   So the loop `r = 0` has `deg lambda' = 1`. **Caution (round 2 check).**
   The program theorem is bookkeeping only: it assumes `r` is periodic, which
   is the same as the lift existing, so it does not prove degree 1. The real
   reason is note 184 s4: the exact map is C^0-close to the shear
   `lambda -> lambda + omega(t)`, whose angular increment is single valued, so
   `r` has a periodic real lift on the strip. That closeness is read from the
   note for fixed `d`; for `d` down to `exp(-a/p^3)` it rests on
   r2-g3-shear-chart-c1-small and is not checked here. The loop `r = 0` must
   also be a graph `j = c(lambda)` inside `B` (r2-g3-circle-location-and-graph-form),
   so it has the same orientation as the loops `j = const`. A loop `j = j1` that lies in the
   strip's band is homotopic to it inside the band (the band is `[d,6d] x S^1` and
   both loops generate it), so `mu` has the same degree on it. In
   particular this holds for `j1` in `[2,5]` that meets the strip. The strip lies
   near `j = 7/2` by Z4's location `3.3 < c < 3.7`, so `j1` exists.

Combining 1 and 2, `deg mu(j, .) = 1` for every `j` in `[2,5]`. So the lift
exists, and is continuous. Fix the integer ambiguity by one value. Then
`G(j, lambda) = (j + e(j, lambda), lambda + Delta(j, lambda) mod 1)` with `e`
continuous (as `j' - j`) and `|e| <= s`. Note that `Delta` is periodic in
`lambda`, because it is a function on `B`. Program: the degree count
`a_loop_of_degree_one_in_the_angle_has_a_periodic_displacement`.

**Step 6. Hypotheses (i) and (ii) of the extension leaf.** (i) is steps 3 to 5.
For (ii) take `m = 7/2`. On `j = 2`: `j' = 2 + e <= 2 + 1/8 = 17/8 < 7/2`. On
`j = 5`: `j' = 5 + e >= 39/8 > 7/2`. Program: the two edge theorems. QED.

## What is true and what is not

- True, given the joins: the claim, with `s = 1/8`, `m = 7/2`.
- Needs the correction: `Delta` is not part of the data. The degree one of
  `lambda -> lambda'` is derived in step 5 from the shear strip, not from
  the lift.
- The C^0 form of `G` (the `j` displacement bound) is not stated in note 184.
  It is derived in step 2 from Z5 and Z6, with join T.
- Smallness of `h` in C^5 and the twist `>= 10` are not used. The twist is
  what puts the strip `|r| <= 2` at width about 0.4 in `j`, which is why the
  band `[2,5]` needs step 5 and cannot use the strip's `lambda' = lambda + gamma0 + r`
  form on all of `B`. In `B` there is no formula, only the degree.

## Open smaller statements

1. **T.** The `t` in which Z5 is proved is the section chart `t` of J5, with
   no `p^N` change of coordinate. If false, step 2 fails for `d` near
   `exp(-a/p^3)` and `s <= 1/8` needs a new proof.
2. **R.** Hypotheses (a'), (b'), (c) of the first return lemma at every point of
   `M` over `[d, 6d]`, uniformly enough that `Phi` is defined there. Not done.
3. **S.** The strip `|r| <= 2` is inside the graph band and its core loop is
   essential there. Read from note 184 s4, not checked.
4. **Z5 itself** for `d` as small as `exp(-a/p^3)`: note 184 s3 says the
   remainders are `O_d(p^N)`, with the constant depending on `d`. Whether
   Z5's exponential bound is uniform in `d` down to `exp(-a/p^3)` is the
   claim of Z5, taken as given here.
