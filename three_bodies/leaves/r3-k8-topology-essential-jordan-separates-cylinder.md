# r3: an essential Jordan curve in the cylinder separates it into two ends

Round 3 leaf of k8-topology. Kind: textbook. It states once, with all
hypotheses, what J1 and J4 of
[r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) step 1
use, and T(ii) of h43 and T of h42. Program:
[r3-k8-topology-essential-jordan-separates-cylinder.totum.py](r3-k8-topology-essential-jordan-separates-cylinder.totum.py).

**Verdict: proved-conditional.** The statement is true as written, and a
little stronger: degree `!= 0` is enough. Every step is
shown in words. It rests on three joins by reading, all textbook. Only the
sphere Jordan curve theorem is used. No Schoenflies, no Epstein.

## Joins by reading, and sources

- **J1. Jordan curve theorem on `S^2`: two components.** Hatcher, *Algebraic
  Topology* (2002), chapter 2, section 2.B, **Proposition 2B.1(b)** with
  `n = 2`, `k = 1`: for an embedding `h : S^1 -> S^2`, `H~_0(S^2 - h(S^1)) = Z`.
  Hatcher's own words after the proposition: "A subspace of `S^2` homeomorphic
  to `S^1` separates `S^2` into two complementary components", and path
  components equal components, since open subsets of `S^n` are locally path
  connected. **Read** (the PDF of chapter 2 from the author's page,
  `pi.math.cornell.edu/~hatcher/AT/ATch2.pdf`, fetched and read for this leaf:
  the statement and the paragraph after it. The proof of 2B.1 was not read
  through). The numbering is therefore: JCT is the special case of **2B.1(b)**
  (there is no separate numbered corollary in this edition).
- **J2. Complement of an arc is connected.** Hatcher **Proposition 2B.1(a)**:
  for an embedding `h : D^k -> S^n`, `H~_i(S^n - h(D^k)) = 0` for all `i`;
  with `k = 1`, `i = 0`: `S^2` minus an embedded closed arc is connected.
  **Read** (statement). Used only to get the frontier statement. Hatcher does
  **not** state that each component has the curve as its frontier, so step 7
  derives it from 2B.1(a).
- **J3. Winding number of a loop `gamma` in `C`.** For `w` not on `gamma`,
  `n(gamma, w)` is (a) locally constant in `w`, (b) zero for `|w| > max
  |gamma|`, (c) if `gamma(t) = exp(a(t) + i b(t))` with `a, b` continuous
  then `n(gamma, 0) = (b(1) - b(0)) / 2 pi`. Standard complex analysis or
  Hatcher chapter 1. **Not read.** Only these three facts are used.
- Thomassen, *The Jordan-Schoenflies theorem and the classification of
  surfaces*, Amer. Math. Monthly 99 (1992): named in the task, **not read, not
  used**. Nothing rests on it.
- Open facts about manifolds used (an open connected set of a surface minus a
  point is connected; a component of an open set of a surface is open) are
  proved in step 5 or are the trivial local connectedness of surfaces.
- No float run is used.

If J1 to J3 are accepted as textbook, nothing else is joined by reading.

## Statement (as written, true; and a little more)

`A = R x S^1`, `S^1 = R/Z`, coordinates `(j, lambda)`. `C` is a subset of `A`
and `phi : S^1 -> C` a homeomorphism, `phi(t) = (j(t), lambda(t))`. Let
`d` be the degree of `lambda o phi : S^1 -> S^1`. Assume `d != 0` (the task
assumes `d = +-1`). Put `J0 = min j` and `J1 = max j` on `C` (they exist,
`C` is compact). Then:

1. `A \ C` has exactly two components, `U_lo` and `U_hi`.
2. `{j > J1}` lies in `U_hi` and `{j < J0}` lies in `U_lo`.
3. `C` is the frontier in `A` of each.

Remarks.

- The degree is for one parametrisation. Another one is `phi o beta` with
  `beta` a homeomorphism of `S^1`, of degree `+-1`, so `|d|` does not depend
  on it. Only `d != 0` is used, which does not depend on the choice or the
  orientation.
- "Not null-homotopic" alone would be `d != 0`, which is enough here. "Generates
  `pi_1(A) = Z`" is `|d| = 1`. The task wrote "and"; both hold in the task's
  case, and the proof uses only the weaker one.
- The converse (degree 0 means the ends are on one side) is not claimed and
  not shown here. Nothing needs it.
- It is not ill-posed. The only trap is `U_lo` versus `{j < J0}`: the set
  `{j < J0}` is in `U_lo` but is in general smaller than it.

## Proof

**Step 1. Coordinates.** `z = exp(j + 2 pi i lambda)` is a homeomorphism of
`A` onto `C* = C \ {0}` (here `C` the plane of complex numbers is written
`Cx` below to avoid a clash with the curve). So `A = Cx \ {0}`. Let
`S = Cx u {inf}` be the Riemann sphere (the one-point compactification of
`Cx`, homeomorphic to `S^2`), and `A = S \ {0, inf}`. The set
`{j > t}` is `{|z| > e^t}` and `{j < t}` is `{0 < |z| < e^t}`. So
`H_t = {j > t} u {inf}` is an open disc about `inf` in `S`, and
`L_t = {j < t} u {0}` is an open disc about `0`. Both are connected.
The curve `C` is compact, misses `0` and `inf`, and misses `H_{J1}` and
`L_{J0}` (every point of `C` has `J0 <= j <= J1`).

**Step 2. The Jordan curve theorem.** `C` is homeomorphic to `S^1`, so by J1
`S \ C` has exactly two components `W_1`, `W_2`. They are open (components of
an open subset of a locally connected space). The point `inf` is in one of
them; call it `W_inf`, and the other one `W_other`.

**Step 3. The winding number is zero near `inf`.** Let `gamma = phi` viewed
as a loop in `Cx`: `gamma(t) = exp(j(t) + 2 pi i lambda(t))`. Lift
`lambda` to `lambda~ : [0,1] -> R`; then `lambda~(1) - lambda~(0) = d`, and
`gamma = exp(j + 2 pi i lambda~)`, so by J3(c)
`n(gamma, 0) = (2 pi d) / (2 pi) = d`.
(Program: `the_degree_of_the_lambda_coordinate_is_the_winding_number_about_zero`,
which only does the division.) Since `d != 0`, `n(gamma, 0) != 0`.
By J3(b), `n(gamma, w) = 0` for `|w|` large, in particular on `{j > J1}`:
indeed, all points `w` with `|w| > e^{J1}` have `|w| > |gamma(t)|` for all
`t`, as `|gamma(t)| = e^{j(t)} <= e^{J1}`.

**Step 4. `0` and `inf` are in different components.** The set
`W_inf \ {inf}` is connected (step 5, the puncture lemma) and is open in `Cx`
and misses `gamma`. By J3(a), `n(gamma, .)` is locally constant on it, so
constant, since connected. It is zero on the nonempty open set
`{j > J1} = H_{J1} \ {inf}`. This set lies in `W_inf`: `H_{J1}` is
connected, misses `C`, and holds `inf`, so `H_{J1} subset W_inf`. Hence `n(gamma, .) = 0` on all of
`W_inf \ {inf}`. If `0` were in `W_inf` we would have `n(gamma, 0) = 0`, which
contradicts step 3. So `0 not in W_inf`; `0 not in C`; so `0 in W_other`.
Similarly `L_{J0}` is connected, misses `C`, and holds `0`, so
`L_{J0} subset W_other`.

**Step 5. The puncture lemma.** If `W` is a connected open subset of a surface
`M` and `q` is in `W`, then `W \ {q}` is connected. Proof: take a coordinate
disc `Delta` about `q` inside `W`. `Delta \ {q}` is a punctured disc, so
connected. Suppose `W \ {q} = P u Q` with `P`, `Q` disjoint nonempty open.
`Delta \ {q}` lies in one, say `P`. Then `P u {q} = P u Delta` is open, `Q` is
open, they are disjoint, nonempty, and cover `W`. This contradicts that `W` is
connected. QED.

**Step 6. The components of `A \ C`.** `A \ C = (W_inf \ {inf}) u
(W_other \ {0})`, as `0` and `inf` are in `S \ C`, `inf` in `W_inf` and `0` in
`W_other` (step 4). Both pieces are open in `A` and disjoint, and by step 5
connected. So they are the components of `A \ C`: exactly two. Put
`U_hi = W_inf \ {inf}` and `U_lo = W_other \ {0}`. This is (1).
By step 4, `{j > J1} subset U_hi` and `{j < J0} subset U_lo`. Neither set is
empty, and `U_hi n U_lo` is empty, so the claim "exactly one of them contains
`{j > J1}`" holds, and the other contains `{j < J0}`. This is (2).

**Step 7. The frontier.** Write `Fr` for the frontier in `S`. First,
`Fr W subset C` for each component `W` of `S \ C`: a point `p` of `Fr W` not
on `C` would lie in some component `W'` of `S \ C`, which is open and meets
`W` (as `p` is in the closure of `W`), so `W' = W`, and `p` would be in the
open set `W`, so not in `Fr W`. Next, `C subset Fr W` for each of the two
components. Let `p` be in `C` and suppose `p` is not in `Fr W_1`
(`W_1` one of the two). `W_1` is open, so `p` is not in `W_1` and
`p` has an open neighbourhood `N` in `S` with `N n W_1 = empty`.
`C` is a circle; choose an open arc `I` of `C` with `p` in `I` and
`I subset N`, small enough that its closure is not all of `C` and `C \ I` has
more than one point (so `C \ I` is a closed arc, not a point). Then `E = C \ I` is a closed arc, embedded in `S`.
By J2, `S \ E` is connected. Now `S \ E = W_1 u W_2 u I`, a disjoint union.
`W_1` is open in `S \ E`. It is also closed in `S \ E`: its closure in `S`
is `W_1 u Fr W_1 subset W_1 u C`, so the closure in `S \ E` is inside
`W_1 u (C \ E) = W_1 u I`, and no point of `I` is in the closure of `W_1`,
since `I subset N` and `N` is open and misses `W_1`. So `W_1` is open and
closed, nonempty, and not all of `S \ E` (it misses `W_2`, which is
nonempty). This contradicts connectedness. So `Fr W_i = C` for both.

Now pass to `A`. `C` is in `A`. `U_lo = W_other \ {0}` is open in `A`, and its
closure in `S` is `W_other u C` (step 7, with `Fr W_other = C`). Its closure
in `A` is `(W_other u C) n A = U_lo u C` (removing `0` and `inf`, neither of
which is in `C`; `inf` is not in `W_other`). So the frontier of `U_lo` in `A`
is `(U_lo u C) \ U_lo = C`. The same for `U_hi`. This is (3). QED.

## What this gives to the other leaves

- r2-g3-annulus-embedding-extends step 1: the facts J1 and J4 there are this
  lemma with `C = C_a` or `C_b`, `d = +-1` read off from the edge loop. Its
  "`D_a` holds `0`" is `W_other`, "`E_a` holds `inf`" is `W_inf`. That leaf
  also needs the closure of `W_other` to be a disc; that is Schoenflies and is
  **not** given here.
- h43 T(ii) and h42 `Claim`: for an essential Jordan curve which is not a
  graph, the sets `{j > J1}` and `{j < J0}` lie on different sides. The `h42`
  curve has to be checked to be a Jordan curve (injective loop) of nonzero
  `lambda`-degree; that is a hypothesis of this lemma, not shown here.
- G4 Stokes: the same, applied to each curve. Not read in those files again
  for this leaf; the cited roles are those the task states.
- What it does not give: a disc, an area, or a collar. Those need Schoenflies.

## Checks

`uv run totum three_bodies/leaves/r3-k8-topology-essential-jordan-separates-cylinder.totum.py`
runs two scalar theorems and ends "not finished", 3 theorems on `sorry`: the
winding-number facts (J3), the Jordan curve theorem (J1), and the connectedness
of the complement of an arc (J2). `--sorries` on this file lists those three.
`--sorries` on `general_theorem.totum.py` was not re-run; no other file was
edited.

The two scalar theorems are near-tautologies (the first is `2d / 2 = d`, the
second `d*d = 1 gives d*d > 0`). The program checks nothing of the topology.
Everything of substance is in the words above, and rests on J1 to J3.
