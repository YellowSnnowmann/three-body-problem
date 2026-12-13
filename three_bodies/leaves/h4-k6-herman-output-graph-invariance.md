# h4-k6-herman-output-graph-invariance: the translated Herman graph is invariant, by exactness on that one loop

Leaf of **k6-herman** in [LEAF_B.md](../../LEAF_B.md) (the H4 invariant-surface
node, feeding H44/H43). Kind: new-math. Program:
[h4-k6-herman-output-graph-invariance.chem.py](h4-k6-herman-output-graph-invariance.chem.py).

**Verdict: proved-conditional.** The flux argument is shown by hand, in full:
exactness on the single loop `C_psi` forces the vertical translation `mu` to
be zero, so the output graph of the lambda-free Herman existence theorem is
invariant. Two inputs are joins made by reading, and nothing is hidden:
**EXIST**, the lambda-free Herman existence theorem of the sibling leaf
`h4-k6-herman-lambda-free-existence` (not yet written; cited by name), and
**EXACT**, the exactness of the
reduced return of
[h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md)
(equivalently the Theorem of
[h42-exact-reduced-return](h42-exact-reduced-return.md)). Both are cited, not
re-derived. The program has no `sorry` and no open reduction. Strict closure
is **not** met, because EXIST and EXACT are joins made only by reading, and no
second agent has checked this leaf.

## 1. Statement, with every quantifier

`T = R/Z`. Work in the chart `(lambda, r)` of the reduced dynamics on the
invariant graph `M` (note 184 section 4, h43, h42 section 2). Let
`omega = a dlambda ^ dr` be the reduced area form on `M`, with `a` continuous
on the band `T x [-R, R]` and `a > 0` there (**DENSITY**). Let

    f(lambda, r) = (lambda + gamma0 + r, r + phi(lambda, r))

be the reduced return map in this chart, `phi` of class `C^4`, of the exact
Herman 11.3 form: the twist is exactly 1 (the first component is
`lambda + gamma0 + r`). This is the form of `f` in the scaled chart.

Let `psi` in `W^{3,2}(T)` and `mu` in `R` be the output of the **lambda-free
Herman existence theorem** applied to `f` on the scaled chart (**EXIST**):
`C_psi = {(lambda, psi(lambda)) : lambda in T}` is a `C^2` graph with

    ||D^3 psi||_{L2} <= 0.1925,     sup|psi| < 0.0023,

and the translation relation

    f(C_psi) = C_psi - (0, mu),      i.e.  f(C_psi) is the graph of lambda -> psi(lambda) - mu.

Put `A(lambda, r) = integral_0^r a(lambda, s) ds` and `alpha0 = -A dlambda`, a
`C^1` primitive of `omega` on the chart (`d alpha0 = a dlambda ^ dr`).

**Claim.** Under **EXIST**, **EXACT** and **DENSITY**:

1. `0 = int_{f(C_psi)} alpha0 - int_{C_psi} alpha0 = mu * integral_0^1 integral_0^1 a(lambda, psi(lambda) - sigma mu) dsigma dlambda`.
2. `mu = 0`, and therefore `f(C_psi) = C_psi`.
3. `C_psi` is essential in the annulus and lies strictly inside the chart.

The coefficient of `mu` in (1) is exactly 1, and the double integral is
strictly positive, so (2) follows. The sign convention for `mu` is
immaterial: if `f(C_psi) = C_psi + (0, mu)` then the same computation gives
`-mu` times the same positive integral, and `mu = 0` either way.

## 2. Sources, and what was read

**Read in this worktree.**

- [LEAF_B.md](../../LEAF_B.md) sections H and H6/H7, and
  [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md), [H-ROUND3.md](H-ROUND3.md)
  (the k4, k6 and k8 sections in full).
- [r3-k6-herman-theorem-hypothesis-lambda-mu.md](r3-k6-herman-theorem-hypothesis-lambda-mu.md)
  in full. It is the source of the reading of Herman 11.3: the map has the
  form above, `mu` is the vertical translation of the solution graph, and
  `mu = 0` is equivalent to invariance. It also states the object `K_x` and
  the `lambda = 1` question, which this leaf does **not** use.
- [r3-k6-herman-intersection-property-on-band.md](r3-k6-herman-intersection-property-on-band.md)
  in full. It defines the flux `c(F;C) = int_{F(C)} alpha0 - int_C alpha0`,
  proves it is the same for every primitive and every loop of winding 1, and
  shows the intersection property needs the open join **WIND**. This leaf
  replaces that route by exactness on one loop and does not use WIND.
- [h42-area-density-and-crossing.md](h42-area-density-and-crossing.md) in
  full, and [h4-k2-graph-full-band-exactness.md](h4-k2-graph-full-band-exactness.md)
  in full. The second is the exactness and zero-flux source (**EXACT**,
  **DENSITY**).
- [r3-k6-herman-constants-rewrite.md](r3-k6-herman-constants-rewrite.md)
  sections 1 to 4, and [r2-g4-herman-second-source.md](r2-g4-herman-second-source.md)
  sections 1 to 4. These fix the constants `(c, C2) = (5, 0.154)`, the
  threshold `5/16`, and the norm bounds `0.1925` and `0.0023`.
- [r3-k6-herman-c4-estimates-explicit.md](r3-k6-herman-c4-estimates-explicit.md)
  sections 0 to 4, for the `C^4` smallness of `phi` that EXIST consumes.

**Quoted, nothing rests on them here without a named join.**

- Herman, *Asterisque* 144 (1986), VII 11.3, 11.8 to 11.11 (rows A.3/A.4,
  formula (14)). Not read by me. Read as page images in
  [r2-g4-herman-second-source](r2-g4-herman-second-source.md), which computed
  the pair `(5, 0.154)` from the printed formulas and read the proof of 11.3.
  Its joins **P** (Herman's proof that 11.8/11.9 bound `C2`) and **R** (the
  formula pages) are inherited through EXIST and remain open there.
- Textbook, from memory, not looked up: the fundamental theorem of calculus,
  linearity of the integral, the line integral is unchanged under a change of
  primitive for loops of the same winding, and "a graph over the circle winds
  once". Named join **TEXT**. No float run is used as proof.

## 3. Joins made by reading (no program checks these)

- **EXIST.** The lambda-free Herman existence theorem. Herman 11.3 in the
  form `||psi||_W <= (C2/gamma) M` and `sup|psi| <= ||psi||_W/(6 sqrt 210)`,
  with `M <= c gamma^2`, `(c, C2) = (5, 0.154)`, `gamma = Gamma = 1/4`. It
  returns the translated graph `f(C_psi) = C_psi - (0, mu)`. Supplied by the
  sibling leaf **h4-k6-herman-lambda-free-existence**; its content is Herman's
  printed proof, join P of r2-g4. This leaf does not re-derive it.
- **EXACT.** The reduced return `Phi` is exact on loops of the working band:
  for the section primitive `theta`, `int_{Phi(c)} theta = int_c theta` for
  every loop `c` meeting `|r| <= 2`. Supplied by
  [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md)
  (Theorem, section 8), which inherits the exactness Theorem of
  [h42-exact-reduced-return](h42-exact-reduced-return.md).
- **DENSITY.** On `M` the reduced form is `omega = a dlambda ^ dr` with `a`
  continuous and `a > 0` on the band (J-area of the exactness leaf; h42
  section 2). The exact value of `a` is not used, only its sign.
- **TEXT.** The calculus facts in the source list above.

Only **EXACT** and **DENSITY** enter the flux argument. **EXIST** enters the
statement of `C_psi`, its norm bounds, and the translation relation. No
`lambda`-on-`K_x` fact, no area form on `M` beyond positivity, no intersection
property, and no uniqueness statement are used.

## 4. Proof

### 4.1 The primitive and the flux

`alpha0 = -A dlambda` satisfies `d alpha0 = a dlambda ^ dr = omega` on the
chart, because `A_r = a` and `dlambda ^ dlambda = 0`. So `alpha0` is a `C^1`
primitive of `omega` (exactness leaf section 2, item 4).

For a loop `gamma` of winding 1 in the chart, the flux is

    c(F; gamma) = int_{F(gamma)} alpha0 - int_gamma alpha0.

It depends on neither the loop nor the primitive: another primitive is
`alpha0 + kappa` with `kappa` closed on the annulus, and the change is the
period of `kappa` over `F(gamma)` minus its period over `gamma`, both
`(winding 1) * (period of kappa)`, hence 0 (intersection-property leaf
section 3). This is join **TEXT**.

### 4.2 Exactness kills the flux on the loop `C_psi` (EXACT)

The graph `C_psi` is a loop in the chart. Since `sup|psi| < 0.0023`, it lies
in `|r| <= 0.0023 < 2`, so `C_psi` meets `|r| <= 2` and is a loop of the
working band. By **EXACT**, `int_{Phi(C_psi)} theta = int_{C_psi} theta` for
the section primitive `theta`. Both `theta` and `alpha0` restrict to
primitives of `omega|_M`, their difference is closed, and its period is the
same over the two loops (both have winding 1), so the constants cancel:

    int_{Phi(C_psi)} alpha0 = int_{C_psi} alpha0.

Hence the flux is zero: `0 = int_{f(C_psi)} alpha0 - int_{C_psi} alpha0`,
using `f = Phi|_M` in the chart. This is the whole content of the leaf in one
line, and it is where the loop `C_psi` itself is used, not its image.

### 4.3 The line integral along the two graphs

Parameterize `C_psi` by `lambda` in `T`, `r = psi(lambda)`. Since
`alpha0(d/dlambda) = -A(lambda, psi(lambda))`,

    int_{C_psi} alpha0 = -integral_0^1 A(lambda, psi(lambda)) dlambda.

By the translation relation, `f(C_psi)` is the graph of `lambda -> psi(lambda) - mu`,
so

    int_{f(C_psi)} alpha0 = -integral_0^1 A(lambda, psi(lambda) - mu) dlambda.

Subtracting,

    c(F; C_psi) = integral_0^1 [ A(lambda, psi(lambda)) - A(lambda, psi(lambda) - mu) ] dlambda.

For each fixed `lambda`, the fundamental theorem of calculus on the vertical
segment from `psi(lambda) - mu` to `psi(lambda)` gives

    A(lambda, psi) - A(lambda, psi - mu) = integral_{psi - mu}^{psi} a(lambda, s) ds
        = mu * integral_0^1 a(lambda, psi(lambda) - sigma mu) dsigma,

by the substitution `s = psi(lambda) - sigma mu`. The program checks this
identity exactly for a cubic density (`flux_integrand_identity_is_the_fundamental_theorem`),
which is the general polynomial case, and the telescoping behind it
(`the_telescoping_of_a_primitive_is_exact`). Linearity of the `lambda`-integral
gives

    c(F; C_psi) = mu * I,    I := integral_0^1 integral_0^1 a(lambda, psi(lambda) - sigma mu) dsigma dlambda.

This is claim (1). The coefficient of `mu` is exactly 1: the program checks
the constant-density case (`a_constant_density_makes_the_flux_exactly_mu_times_the_area`),
where the flux is `c0 mu` and the density integral is `c0`.

### 4.4 The vertical integral is positive (DENSITY)

The segment `sigma -> (lambda, psi(lambda) - sigma mu)`, `sigma` in `[0,1]`,
joins the point `(lambda, psi(lambda))` of `C_psi` to the point
`(lambda, psi(lambda) - mu)` of `f(C_psi)`. Both endpoints lie in the band:
`|psi(lambda)| < 0.0023`, and `f(C_psi) = Phi(C_psi)` is the image of the band
under the return map, so it lies in `|r| < 2` (exactness leaf section 2: the
graph map sends `|r| <= 3/2` into `|r| < 7/4`). The band `T x [-R, R]` is
convex in `r`, so the whole vertical segment lies in the band.

The union of these segments over `lambda` in `T` and `sigma` in `[0,1]` is
compact, and their `r`-extent is bounded by `max(3/2, 0.0023) <= 3/2 < R`.
Since `a` is continuous and positive there, `a >= a0 > 0` for some `a0`
(**DENSITY**). Hence the inner integral is at least `a0 > 0` for every
`lambda`, and

    I >= a0 > 0.

The program checks `I >= a0 > 0` implies `I > 0`
(`a_density_bounded_below_gives_a_positive_vertical_integral`).

### 4.5 `mu = 0` (claim 2)

From sections 4.2 to 4.4, `0 = c(F; C_psi) = mu * I` with `I > 0`. A product
of reals is zero only if a factor is zero, so `mu = 0`
(`a_positive_vertical_integral_forces_mu_zero`). Then the translation
relation gives `f(C_psi) = C_psi - (0, 0) = C_psi`. The graph is invariant.

Note what is not needed: no Stokes step, no region between two curves, no
intersection property for arbitrary curves, no `WIND`, no `lambda = 1` on
`K_x`, and no uniqueness of `(mu, psi)`. The argument is a difference of two
explicit line integrals and one sign.

### 4.6 Norm bounds and essentiality (claim 3)

The existence theorem **EXIST** gives `||D^3 psi||_{L2} <= (C2/gamma) M` with
`M <= c gamma^2`, so `||D^3 psi||_{L2} <= C2 c gamma`. With `c = 5`,
`C2 = 0.154` and `gamma = Gamma = 1/4` this is `0.154 * 5 / 4 = 0.1925`,
checked exactly (`pooled_existence_bound_is_0_1925`). The sup bound is the
Sobolev step of the constants leaf: `sup|psi| <= ||D^3 psi||_{L2}/(6 sqrt 210)`.
Since `6 sqrt 210 > 84` (as `36 * 210 = 7560 > 7056 = 84^2`),

    sup|psi| <= 0.1925 / (6 sqrt 210) < 0.1925 / 84 < 0.0023,

checked as `the_w_norm_bound_feeds_the_sup_bound_below_0_0023`. So
`||psi||_W <= 0.1925` and `sup|psi| < 0.0023`.

`C_psi` is the graph of a continuous function over the circle `lambda in T`,
so its first coordinate `lambda -> lambda` runs once around the annulus: its
class in `H_1` of the annulus is the generator, so `C_psi` is essential
(join **TEXT**). And `|psi| < 0.0023 < R`, so `C_psi` lies in the open
interior `T x (-R, R)` of the chart, strictly inside it.

## 5. Why this is a different route from round 3

Round 3 reached invariance through the intersection property of
`r3-k6-herman-intersection-property-on-band`: `F(C)` meets `C` for every
essential curve (down to **AP**, **PER**, **ANN**, **J-reg**, and the open
**WIND**), then `mu = 0` because a translated graph misses its original. That
route needs the intersection property for arbitrary curves, the WIND quantum,
and Stokes on a region. Round 3 also sought `lambda = 1` on the whole Schauder
set `K_x` for the threshold `29/80`, which
[r3-k6-herman-theorem-hypothesis-lambda-mu](r3-k6-herman-theorem-hypothesis-lambda-mu.md)
showed fails off an invariant graph.

This leaf keeps the genuinely lambda-free Herman existence theorem (pair
`(5, 0.154)`, threshold `5/16`) and removes the whole all-circles
intersection/flux-quantum machinery. It does not prove an intersection
property for arbitrary curves. It compares periods (line integrals) on the
one output graph against the positive density, families **WIND**, **AP**,
**PER**, **ANN** and the `lambda = 1` on `K_x` question are never touched, and
no uniqueness of `(mu, psi)` is used. The requested constants `5.8 / 0.081`
with threshold `29/80` are not needed and are not claimed.

## 6. Corrections and caveats

1. **The flux is primitive-independent only on loops of equal winding.** Both
   `C_psi` and its image wind once, so the constant relating `theta` and
   `alpha0` cancels. Had a loop been contractible, the two integrals would
   differ by a constant and the argument would need care. It is not.
2. **`a > 0` on the whole vertical strip is used, not only on `C_psi`.** The
   segment leaves the graph by up to `|mu|`. The band is convex in `r`, and
   the image loop is in the band, so the segment stays where `a > 0`. No
   smallness of `mu` is needed: only that both endpoints are in the band,
   which the return map guarantees.
3. **The sign of `mu` is a convention.** Herman's 11.3 fixes it once; this
   leaf only needs `c(F;C_psi) = (nonzero) * mu`. Either convention gives a
   constant `+-1`.
4. **The norm bounds are inherited, not sharpened.** `0.1925` and `0.0023`
   are the bounds of the constants leaf at the pair `(5, 0.154)` and
   `gamma = Gamma = 1/4`; the a posteriori improvement to about `0.0835` is
   not used. Only `sup|psi| < R` matters for essentiality and containment.

## 7. What stays open

- **EXIST** (join) and **EXACT** (join) are proved-conditional elsewhere and
  are not closed. EXIST rests on Herman's printed proof (join P of r2-g4);
  EXACT rests on the exactness Theorem of h42 and its three textbook
  `sorry`, plus the `d`-uniform graph and drift joins of
  h4-k2-graph-full-band-exactness. Neither is proved from scratch in the
  tree.
- **Strict closure.** Under the repo rule this leaf is **not** closed: two
  joins are made only by reading, and no second agent has checked the
  argument. The scalar content is complete and machine-checked; the two
  analytic inputs are the whole remainder.
- **Downstream.** This lemma supplies the invariance step to the k6 route
  (H43/H44). It does not by itself give the H4 barrier (the whole-cylinder
  extension, k8), the `d`-uniformity of the transport, or the H5 conversion
  to a radius bound. Those remain open.

## 8. Checks run

    uv run chemlean three_bodies/leaves/h4-k6-herman-output-graph-invariance.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-output-graph-invariance.chem.py

Both report the same: `ok (7 theorems; resting 2 on assumptions)`. The two
assumptions are the `given` hypotheses of
`a_density_bounded_below_gives_a_positive_vertical_integral` and
`a_positive_vertical_integral_forces_mu_zero`. There is **no `sorry`**. Every
other theorem is exact rational arithmetic. Not run: the full test suite,
`ruff`, and `--sorries` on `general_theorem.chem.py` (this leaf is not linked
from it; those belong to the final judge).
