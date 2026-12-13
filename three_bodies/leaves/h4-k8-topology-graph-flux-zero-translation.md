# h4-k8-topology-graph-flux-zero-translation: the graph flux, and mu = 0 on a graph

Leaf of H4/K8 in [LEAF_B.md](../../LEAF_B.md), kind new-math. It completes
**Lemma G** of [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
section 4 and closes the flux step that removes the arbitrary Jordan curve, the
smoothing, the region between two curves and Stokes from the preferred G4 route.
Program: [h4-k8-topology-graph-flux-zero-translation.chem.py](h4-k8-topology-graph-flux-zero-translation.chem.py).

**Verdict: proved-conditional.** The graph-flux package is a complete hand proof
from calculus alone: differentiation under the integral sign, the fundamental
theorem of calculus, and the substitution rule. It gives, for a one-signed density
`d alpha = a d theta ^ dr` with `|a| >= m > 0`, that the integral `I(s)` of `alpha`
over the translated graph `graph(psi + s)` changes strictly with `s`, so
`I(mu) = I(0)` forces `mu = 0`. The conclusion for Herman's translation is then
conditional on three named joins: **E** (exactness of the return map on the graph
loop), **D** (the one-signed density) and **H** (Herman 11.3, translated-graph
form). Every step between the joins is shown. No use is made of the range
`|r| <= 3/2` of [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md)
section 3(e): the whole computation stays in `|r| < 1`.

## Sources, and what was read

**read** means opened and followed in this worktree; **quoted** means repeated
from another file, with nothing here checking it.

| Source | Status |
|---|---|
| [r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md) sections 4 and 8 (Lemma G, its corollary, the five sorries) | read |
| [h43-herman-hypotheses-and-separation](h43-herman-hypotheses-and-separation.md) sections 1 to 5 (statement of 11.3, the C^0 bound (3.56), the margins) | read |
| [h42-exact-reduced-return](h42-exact-reduced-return.md) sections 2 to 4 and 7 (the theorem `Phi*theta - theta = dF`) | read |
| [h42-area-density-and-crossing](h42-area-density-and-crossing.md) section 1, part (A), and joins J1, J6 | read |
| [r3-k6-herman-flux-zero-slice](r3-k6-herman-flux-zero-slice.md) sections 1 to 4 (the Stokes/quantisation route, used only for comparison) | read |
| [note 184](../notes/184-b-polar-band.md) sections 3 and 4 (the chart, the shear form, the density) | read |
| Herman, Asterisque 144, VII.11.3, and Lazzarini-Marco-Sauzin arXiv:1507.02050 section 3.6 | **not read by me.** The statement, the constants (3.55) and the C^0 bound (3.56) are read through h43 and r2-g4-herman-second-source |
| r2-g4-herman-second-source (the pair `c1 = 5`, `C2 = 0.154`) | quoted (join R of the audit) |
| Notes 183, 185 to 187 | **not read here.** Not used |

## Joins by reading (no program checks these)

- **E (exactness on the graph loop).** The return map `Phi` of the section
  satisfies `Phi*theta - theta = dF` on the working band `U`, so
  `int over Phi(gamma) of theta = int over gamma of theta` for every closed loop
  `gamma` in `U`. Read: [h42-exact-reduced-return](h42-exact-reduced-return.md),
  whose joins J1, J4, J5, J6 and three textbook facts (Cartan, path lifting,
  homotopy invariance of periods) are in turn read. The graph loop `gamma` of
  section 2 below lies in `|r| < 1/400`, inside `U`.
- **D (the one-signed density).** On the working band, `omega|_M = 2 pi p^2
  (1 + o(1)) dt ^ d lambda`, nowhere zero with one fixed sign; pulled back to the
  chart `(lambda, r)` of note 184 section 4 this is `a d lambda ^ dr`, with `a`
  continuous, of one sign, `|a| >= m > 0` on `|r| < 1`. Read: note 184 section 4
  and [h42-area-density-and-crossing](h42-area-density-and-crossing.md) part (A);
  not re-derived. Which sign is not used.
- **H (Herman 11.3, translated-graph form).** For the C^4-small `phi` of the
  chart, there are `psi` in `W^{3,2}(T)` and a real `mu` with
  `F(theta, psi(theta)) = (f(theta), psi(f(theta)) + mu)` and
  `|mu| <= |phi|_{C^0}`. No intersection property and no area form are assumed.
  Read as a statement in h43 sections 1 and 3; proof not read (its join P). Pair
  `c1 = 5`, `C2 = 0.154`.
- **I (the identification).** On the working band the graph map `F` of the chart
  and the return map `Phi` of E are the same map; the chart `(lambda, r)` is a
  diffeomorphism onto the band, so E transfers to `F` verbatim. Read:
  h41-graph-transform-gap A1 and the audit's R1.
- **R (the C^0 bound (3.56)).** `|psi|_{C^0} <= C2 c1 Gamma / (6 sqrt 210)`. Read:
  h43 section 3, "The graph is inside the strip"; restated in the audit.

Textbook facts used and not read: differentiation under the integral sign
(Leibniz), the fundamental theorem of calculus in one variable, the chain rule,
Fubini for a continuous integrand on a compact rectangle, the substitution rule
`int_0^1 h(f(theta)) f'(theta) dtheta = H(f(0)+1) - H(f(0))` for `H' = h` and `f`
a C^1 lift with `f(theta+1) = f(theta)+1`, and `W^{3,2}(T) subset C^1(T)` in one
dimension. The program carries the two calculus facts as the `sorry` steps
`the_graph_flux_formula` and
`the_image_loop_has_the_same_integral_as_the_shifted_graph`; the joins E, D and H
are its three further `sorry` steps.

## 1. Statement

Let `Z = T x (-1, 1)` with `T = R/Z`, coordinates `(theta, r)`, and let
`alpha = P d theta + Q dr` be a C^1 one-form on `Z`. Write `d alpha = a d theta ^ dr`
with `a` continuous, **of one sign**, and `|a| >= m > 0` on `Z`.

Let `psi : T -> R` be C^1 and 1-periodic (Herman's `psi` is `W^{3,2}`, more than
enough). For real `s` with `psi(theta) + s` in `(-1, 1)` for every `theta`, put

    I(s) = int_0^1 [ P(theta, psi(theta) + s) + Q(theta, psi(theta) + s) psi'(theta) ] d theta,

the integral of `alpha` over the graph `gamma_s(theta) = (theta, psi(theta) + s)`.

> **Lemma G.** For every real `mu` with `psi(theta) + s` in `(-1, 1)` for every
> `theta` and every `s` between `0` and `mu`,
>
>     I(mu) - I(0) = - int_0^mu int_0^1 a(theta, psi(theta) + s) d theta ds.
>
> Consequently `I(mu) != I(0)` whenever `mu != 0`.

The one-form `alpha` here is the section one-form of the chart (`theta = alpha`
restricted to the working band, so `d theta = omega|_M`), and `a` is its density
of part D. Lemma G is a statement about `alpha` alone, so it does not depend on
the dynamics.

## 2. Proof of Lemma G

Fix a closed interval `J` between `0` and `mu` (so `J = [0, mu]` or `[mu, 0]`).
The map

    g(theta, s) = P(theta, psi(theta) + s) + Q(theta, psi(theta) + s) psi'(theta)

is defined and continuous on the compact rectangle `[0, 1] x J`, because
`psi(theta) + s` lies in `(-1, 1)`, where `P` and `Q` are continuous. Its
`s`-derivative

    d_s g(theta, s) = P_r(theta, psi(theta) + s) + Q_r(theta, psi(theta) + s) psi'(theta)

is also continuous on `[0, 1] x J`: `P_r`, `Q_r` are continuous and `psi'` is
continuous. By differentiation under the integral sign (Leibniz), `I` is C^1 on a
neighbourhood of `J` and

    I'(s) = int_0^1 [ P_r(theta, psi(theta) + s) + Q_r(theta, psi(theta) + s) psi'(theta) ] d theta.   (2.1)

**Pointwise split.** At each `(theta, s)`, add and subtract `Q_theta`:

    P_r + Q_r psi' = (P_r - Q_theta) + (Q_theta + Q_r psi').   (2.2)

(The program checks (2.2) as `the_pointwise_identity_behind_the_graph_flux_formula`.)
By the chain rule the second bracket is a total `theta`-derivative:

    Q_theta(theta, psi(theta) + s) + Q_r(theta, psi(theta) + s) psi'(theta)
       = d/d theta [ Q(theta, psi(theta) + s) ].   (2.3)

For fixed `s` the function `theta -> Q(theta, psi(theta) + s)` is C^1 and
1-periodic, so its derivative integrates to zero over a period (fundamental
theorem of calculus):

    int_0^1 (Q_theta + Q_r psi') d theta = 0.   (2.4)

For the first bracket: `alpha = P d theta + Q dr` gives
`d alpha = dP ^ d theta + dQ ^ dr`. With `dP = P_theta d theta + P_r dr` and
`dQ = Q_theta d theta + Q_r dr` this is
`d alpha = (Q_theta - P_r) d theta ^ dr`. Hence `a = Q_theta - P_r`, that is

    P_r - Q_theta = -a.   (2.5)

(The program checks (2.5) as `the_density_coefficient_is_minus_the_radial_derivative`.)

Putting (2.2), (2.3), (2.4), (2.5) into (2.1):

    I'(s) = int_0^1 (P_r - Q_theta) d theta + int_0^1 (Q_theta + Q_r psi') d theta
          = int_0^1 (-a(theta, psi(theta) + s)) d theta = - A(s),

where `A(s) = int_0^1 a(theta, psi(theta) + s) d theta`. Finally the fundamental
theorem of calculus in `s` gives

    I(mu) - I(0) = int_0^mu I'(s) ds = - int_0^mu A(s) ds = - int_0^mu int_0^1 a(theta, psi(theta)+s) d theta ds,

which is the display of Lemma G (Fubini on the compact rectangle, the integrand
continuous). This is the program's sorry `the_graph_flux_formula`.

**The sign.** `a` is continuous of one sign, and `|a| >= m > 0` pointwise. Suppose
`a >= m` (the case `a <= -m` is the same with signs swapped). Then the mean is at
least `m` everywhere:

    A(s) = int_0^1 a(theta, psi(theta) + s) d theta >= m > 0 for every s.   (2.6)

For `mu > 0`, (2.6) gives `I(mu) - I(0) = - int_0^mu A <= -m mu < 0`. For `mu < 0`,
`I(mu) - I(0) = int_mu^0 A ds >= m (0 - mu) = m |mu| > 0`. Either way
`I(mu) != I(0)`. QED

The program checks (2.6) as `a_one_signed_density_gives_a_one_signed_mean`, the
two signs as `a_positive_shift_gives_a_negative_flux_difference` and
`a_negative_shift_gives_a_positive_flux_difference`, the swapped sign as
`a_negative_density_gives_a_positive_flux_difference`, and the "nonzero apart
from zero" form `|I(mu) - I(0)| >= m |mu|` as
`a_zero_flux_difference_forces_a_zero_shift`.

## 3. The substitution identity for `F o gamma`, and exactness

Let `F` be the map of part H on the chart: `F(theta, r) = (theta + gamma_0 + r,
r + phi(theta, r))`, of class C^1, an embedding of the strip, and by H
`F(theta, psi(theta)) = (f(theta), psi(f(theta)) + mu)`, where `f(theta) =
theta + gamma_0 + psi(theta)` is a lift of a circle diffeomorphism, so `f` is C^1
and `f(theta + 1) = f(theta) + 1`. Let `gamma = gamma_0 = graph(psi)`, so
`gamma(theta) = (theta, psi(theta))`, and `gamma` is C^1 and 1-periodic. Then

    (F o gamma)(theta) = (f(theta), psi(f(theta)) + mu).   (3.1)

**Substitution identity.**

    int over F o gamma of alpha = I(mu).   (3.2)

*Proof.* Parametrize the loop `F o gamma` by `theta in [0, 1]`. Its derivative is
`(f'(theta), psi'(f(theta)) f'(theta))`, so the pullback is

    (F o gamma)* alpha
      = P(f(theta), psi(f(theta)) + mu) f'(theta)
        + Q(f(theta), psi(f(theta)) + mu) psi'(f(theta)) f'(theta)
      = [ P(f(theta), psi(f(theta)) + mu) + Q(f(theta), psi(f(theta)) + mu) psi'(f(theta)) ] f'(theta).

Integrating over `[0, 1]` and substituting `t = f(theta)`, `dt = f'(theta) d theta`
(with `f(0)` and `f(1) = f(0) + 1` the limits),

    int_0^1 [ P(f, psi(f) + mu) + Q(f, psi(f) + mu) psi'(f) ] f'(theta) d theta
      = int_{f(0)}^{f(0)+1} [ P(t, psi(t) + mu) + Q(t, psi(t) + mu) psi'(t) ] dt
      = I(mu),

the last step by 1-periodicity of the integrand. No monotonicity of `f` is used:
the substitution rule `int_0^1 h(f(theta)) f'(theta) d theta = [H(f(theta))]_0^1`
holds for any C^1 `f`, with `H' = h`. QED

This is the program's sorry
`the_image_loop_has_the_same_integral_as_the_shifted_graph`. Likewise

    int over gamma of alpha = I(0).   (3.3)

**Exactness (join E).** The loop `gamma` lies in the working band `U`, so by E

    int over F o gamma of alpha = int over gamma of alpha.   (3.4)

Combining (3.2), (3.3), (3.4):

    I(mu) = I(0).   (3.5)

Only the **single** loop `gamma = graph(psi)` is used, and only its image under
`F`. No arbitrary Jordan curve, no smoothing of a rough curve, no region between
two curves and no Stokes argument enters.

## 4. The one-signed density, and the margins

Hypothesis D supplies `d alpha = a d theta ^ dr` with `a` of one sign and
`|a| >= m > 0` on `|r| < 1`. For Lemma G it must hold on a range containing every
translated graph `psi + s`, for `s` between `0` and `mu`. Two bounds do this.

**(i) The graph is far inside the strip.** By H the pair `(mu, psi)` obeys
`|mu| <= |phi|_{C^0}`, and by R (the C^0 bound (3.56))

    |psi|_{C^0} <= C2 c1 Gamma / (6 sqrt 210).

With the pair `c1 = 5`, `C2 = 0.154` and `Gamma = 1/4`: `C2 c1 Gamma = 0.154 * 5 / 4
= 0.1925 < 0.21 = 84/400`, and `sqrt 210 > 14` (since `196 < 210`), so
`6 sqrt 210 > 84` and

    |psi|_{C^0} < 0.21 / 84 = 0.0025 = 1/400.

(The program: `the_translated_graph_is_far_inside_the_strip`.)

**(ii) The translation is at most one half.** By H, `|mu| <= |phi|_{C^0}`, and the
C^0 smallness `|phi| <= 1/2` on the chart (h43 "Fix 1") gives `|mu| <= 1/2`.

Combining: for every `theta` and every `s` between `0` and `mu`,

    |psi(theta) + s| <= |psi|_{C^0} + |mu| < 1/400 + 1/2 < 1.   (4.1)

(The program: `the_shifted_graphs_stay_in_the_chart`; the sharper statement that
both `gamma` and `F o gamma` lie in `|r| < 3/4 < 1` is
`the_graph_loop_and_its_image_lie_in_the_same_strip`.) So every `psi + s`,
`0 <= s <= mu`, and every `psi(f(theta)) + mu`, lies strictly inside `|r| < 1`,
where D and E are stated. The margins are the audit's `|psi| < 1/400` and
`|mu| <= 1/2`.

**What is not used.** The strips `|r| <= 3/2` and `|r| <= 2` of h43 section 3(e)
were introduced only so that a *smooth approximation of an arbitrary Jordan curve*
could stay in a chart. No curve is approximated here: the only curves are the two
graphs `gamma` and `F o gamma`, and (4.1) keeps both in `|r| < 1`. So `|r| <= 3/2`
is not a hypothesis of this leaf and not an implicit join.

## 5. Conclusion: `mu = 0`, and the Herman graph is invariant

By (3.5), `I(mu) = I(0)`. By Lemma G, `I(mu) != I(0)` whenever `mu != 0`. Hence

    mu = 0.   (5.1)

With `mu = 0`, (3.1) reads `F(theta, psi(theta)) = (f(theta), psi(f(theta)))`.
Since `f` is a homeomorphism of `T` onto itself (both `f` and `f^{-1}` are lifts
of circle maps, and `f(theta+1) = f(theta)+1`), the image of the graph
`C = {(theta, psi(theta))}` is

    F(C) = {(f(theta), psi(f(theta))) : theta in T} = {(t, psi(t)) : t in T} = C.

So `C` is **invariant** under `F`, `F(C) = C` exactly, and not merely translated
by `mu`. This is the conclusion of the audit's corollary `mu = 0` and of h43
section 4, now reached without the intersection property: it uses only H, E, D and
the calculus of sections 2 and 3. The circle `C` is the graph of the continuous
`psi`, essential, and (join R) inside `|r| < 1/400`, so it separates the two ends
of the cylinder `Z` and blocks a traverse as in the global barrier of the audit
section 3.

The program's aggregate `the_translated_herman_graph_is_invariant` collects E, D,
H, Lemma G, the substitution identity and the margins; it rests on the five named
sorries below.

## 6. What this leaf changes, and what it does not

- **Removes** (from the preferred G4 route) the arbitrary Jordan curve, the
  smoothing of a rough curve (`h43` (e) items 1, 2), the region between two
  curves (`h43` (e) item 3, `h42 B` steps 1 to 3), Stokes on that region and the
  intersection property. None of these is used.
- **Keeps** as the only topological-or-calculus inputs: the elementary graph
  separation of [r3-k8-topology-graph-separation](r3-k8-topology-graph-separation.md)
  (not used in this leaf), the intermediate value theorem inside the
  identification I, and the calculus of sections 2 and 3.
- **Does not** re-derive E (h42's theorem, conditional on its own joins), D
  (note 184 section 4), H (Herman 11.3, proof not read) or the pair `(5, 0.154)`
  (r2-g4-herman-second-source). Those remain the conditional part.
- **Cost.** The pair `(5, 0.154)` gives the threshold `5/16` in place of `29/80`
  for the intersection-property route; h43 needs only some absolute threshold,
  and the C^4 norm of `phi` tends to zero (N1), so this only shrinks `p0`.
  The conclusion (an invariant essential graph in `|r| < 1/400`) is the same; no
  claim is weakened.
- **Comparison with** [r3-k6-herman-flux-zero-slice](r3-k6-herman-flux-zero-slice.md).
  That leaf proves the flux zero by a Stokes/quantisation argument (a Jordan
  theorem on the annulus and Stokes for two regions), and also by a homotopy
  argument under its hypothesis (C). This leaf proves the same flux zero directly
  on graphs, with neither Stokes nor Jordan, and without (C). The two agree where
  both apply.

## 7. Sorries, joins and checks

Run:

    uv run chemlean three_bodies/leaves/h4-k8-topology-graph-flux-zero-translation.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k8-topology-graph-flux-zero-translation.chem.py

The first prints the two summary lines and reports "not finished (16 theorems;
resting 6 on sorry, 10 on assumptions)"; the 6 are the five named below plus the
aggregate that depends on them. `--sorries` lists:

1. `the_graph_flux_formula`: the calculus of section 2 (Leibniz, (2.2) to (2.5),
   FTC, Fubini). Proved by hand here; chemlean cannot state integrals.
2. `the_image_loop_has_the_same_integral_as_the_shifted_graph`: the substitution
   rule of section 3. Proved by hand here.
3. `exactness_of_the_return_on_graph_loops` (join E): h42-exact-reduced-return,
   with its joins J1, J4, J5, J6 and three textbook facts. Read.
4. `the_one_signed_density_on_the_strip` (join D): note 184 section 4 and
   h42-area-density (A). Read.
5. `herman_translated_graph_theorem` (join H): Herman 11.3, proof not read.

What the program **checks** with no sorry: the pointwise identity (2.2), the
coefficient identity (2.5), the mean sign (2.6), the four sign cases of the flux
difference, the "nonzero apart from zero" form, the threshold arithmetic
`C2 c1 Gamma < 84/400` with `sqrt 210 > 14`, and the margins (4.1). No float run
is used. ruff, the full test suite, and `--sorries` on `general_theorem.chem.py`
were not run in this pass; this leaf is not linked from it and no file it uses was
touched.
