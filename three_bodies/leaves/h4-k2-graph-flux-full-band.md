# h4-k2-graph-flux-full-band: zero flux on the full `|r| <= 2` band

Leaf of **k2-graph** in [LEAF_B.md](../../LEAF_B.md), section H. Kind:
new-math (a second, sharper route to an existing reduction). It supplies the
`J-flux` input of
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md),
available there only on `|r| <= 3/2`. Program:
[h4-k2-graph-flux-full-band.chem.py](h4-k2-graph-flux-full-band.chem.py).

**Verdict: proved-conditional; strict closure: no.** The signed `rho`-flux is
zero through every circle of the working band, in particular every circle
meeting `Psi^-1(|r| <= 2)`.

This leaf replaces the previous pass's mechanism. The old pass proved the
exact reduced return on the **enlarged** band `|r| <= 2 + 1/240`, i.e. it
extended the *exactness domain* `U` of
[h42-exact-reduced-return](h42-exact-reduced-return.md) beyond the strip
`|r| <= 3/2` where that leaf places it. That extension was the one unsettled
join of the flux route (the task names it: "an error of `N/2 >= 1/240` moves a
circle out of the `3/2` strip").

**The new point: no extension of `U` is needed.** The flux through a circle is
the period of the one-form `theta - G^* theta`. That one-form is **closed** as
soon as `G` preserves the area form `omega|_M`, which the Hamiltonian return map
does on the whole band. A closed one-form on an annulus has the same period on
every circle. So one circle of zero flux suffices, and the strip circle
`j = 7/2` (where `|r| <= 51/100 < 3/2`, inside `U`) is one. The zero then
propagates to `|r| <= 2 + 1/240` and to the whole band. The exactness theorem is
used **only on the strip `|r| <= 3/2`**, which is the read the round-2 leaf
already made. The `3/2` bound was an artifact of the *area* leaf's image-side
condition, exactly as the previous pass said; here it is removed without
reaching for the enlarged domain.

Nothing is weakened. The `|r| <= 3/2` statement is not substituted for
`|r| <= 2`; the larger range is reached. No polynomial floor `d >= p^s` is used;
the full range `exp(-a/p^3) <= d <= d0` is retained. The honest residue is the
`d`-uniform existence of the invariant graph (`GRAPH`/S4(EXCL)) and the h42
reads, listed below. This is **not** strict closure.

## What is new here, and what is not

- **New (section 4).** The flux is the period of a **closed** one-form
  `theta - G^* theta`, hence circle-independent. This is a one-line consequence
  of area preservation and is the reason no domain extension is needed. The
  previous pass's `sorry stokes_on_the_signed_region...` (Stokes on an abstract
  signed region between a circle and its image) is replaced by (i) change of
  variables `int_{G(C)} theta = int_C G^* theta` and (ii) Stokes on the
  *explicit* region between the circle and the graph of its image (section 3).
  The propagation to the other circles then needs no Stokes at all: it is
  closedness. One Stokes-type step remains, but it is now elementary and on an
  explicit region.
- **New (section 5).** The exactness input drops from "`Phi^* theta - theta =
  dF` on the band `|r| <= 2 + 1/240`" (not established) to "`... = dF` on the
  strip `|r| <= 3/2`" ([r2-g3-exact-return-on-graph-loops](r2-g3-exact-return-on-graph-loops.md),
  read).
- **Not new.** The band-inclusion and circle-spread arithmetic (`431/1884`,
  `1/840`), the observation that the loop form of exactness needs only the loop,
  and the `d`-uniform graph input are the same as the sibling
  [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md) and the
  previous pass. They are kept because the record needs them; they are not the
  contribution.

## Sources, and what was read

**read** means opened and followed in this worktree. **quoted** means repeated
from another file without checking its derivation.

| Source | Status |
|---|---|
| [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7 | read |
| [H-README.md](H-README.md), [H-ROUND2.md](H-ROUND2.md) (G3 row), [H-ROUND3.md](H-ROUND3.md) (k2 section) | read |
| [r2-g3-exact-return-on-graph-loops](r2-g3-exact-return-on-graph-loops.md) and its program | read in full |
| [h42-exact-reduced-return](h42-exact-reduced-return.md) sections 1 to 5 and 7 | read |
| [h42-area-density-and-crossing](h42-area-density-and-crossing.md) joins J1 to J7 and sections 1, 4 | read |
| [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md) sections 1 to 9 | read |
| [r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md) | read in full |
| [h4-k2-graph-absolute-assembly](h4-k2-graph-absolute-assembly.md) sections 1 to 7 | read |
| [h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md), joins and sections 1, 5, 8 | read |
| Note [184](../notes/184-b-polar-band.md) sections 1 to 5 | read |
| Note [185](../notes/185-b-shrinking-band.md) sections 1 to 5 | read |
| Note 183 (torque), note 95 (units), note 52 (averaging) | **quoted** through the leaves above; not opened here |
| [r2-g3-slice-not-parallel-to-L-along-segments](r2-g3-slice-not-parallel-to-L-along-segments.md), [r2-g4-density-one-sign](r2-g4-density-one-sign.md) | **quoted** through the assembly and h42 leaves; not reopened |
| Herman's theorem, Lazzarini-Marsco-Sauzin arXiv:1507.02050 | quoted; not read; not used |
| `GRAPH`/S4(EXCL) in [h4-k2-graph-graph-transform](h4-k2-graph-graph-transform.md) | quoted via the assembly leaf section 2; not re-derived |

Textbook facts used from memory, not re-read: `d(G^* omega) = G^*(d omega)`,
that a closed one-form on an annulus has equal periods on homologous circles,
change of variables for a 1-form, Stokes on a surface with piecewise `C^1`
boundary, the mean-value theorem, the mean-distance bound
`int_0^1 dist(x,y) dy = 1/4`. No paper is used. No float run is used as proof.

## Joins by reading (no program checks these)

- **J-graph (open).** On the band `d <= t <= 6d`, i.e. `1 <= j = t/d <= 6`, the
  exact section return has a `C^5` invariant graph `M`, given in note 184 section
  3 as `z = z_*(t) + h(lambda, t)` with `sup|h| <= rho/4`; the chart
  `(lambda, j)` with `r = omega0(j) + e1 - n - gamma0` is a chart on `M`, and the
  return on `M` is `G(lambda,j) = (lambda + omega0(j) + e1, j + e2)`. Read from
  note 184 section 3 and note 185 sections 3 to 5. Its **`d`-uniform** supply is
  the open input `GRAPH` / S4(EXCL).
- **J-area (area preservation).** `omega|_M = rho dlambda ^ dj` with `rho`
  continuous, `rho > 0`, and `G^*(omega|_M) = omega|_M`. The density leaf
  [h4-k2-graph-invariant-density](h4-k2-graph-invariant-density.md) is **quoted**
  here through the assembly's `(DEN0)`; h42's Theorem, which is **read**,
  already proves `Phi^* theta - theta = dF`, hence closedness, on `U`. It is also
  automatic on the band: the return map of a Hamiltonian flow preserves
  `omega = d alpha`, the rotation `R_s` preserves `alpha`, and `M` is invariant.
  Only `rho > 0` and `G^* omega|_M = omega|_M` are used; near-constancy of `rho`
  is not.
- **J-exact-strip.** [h42-exact-reduced-return](h42-exact-reduced-return.md):
  on an open `U`, `Phi^* theta - theta = dF`, `F = W - |l| psi^`, with joins `J1`
  (units, note 95), `J2` (averaging is canonical and rotation equivariant, note
  183 s1), `J4` (`L = l` fixed, nonzero), `J5` (return smooth and transverse),
  `J6` (slice stays defined, `|c| < 1`), `J7` (segments stay in the averaging
  domain), plus Cartan, path-lift and homotopy-period. Read, not re-derived. Its
  strip placement `U ⊃ M ∩ {|r| <= 3/2}` is join `(B)` of
  [r2-g3-exact-return-on-graph-loops](r2-g3-exact-return-on-graph-loops.md),
  read.
- **J-slice.** `|c| <= 1/2` along segments (slice leaf, quoted through h42 `J6`);
  `|c| < 1` is all that is used.
- **J-flow.** One-circuit segments stay in the slice and averaging domains on
  the band (note 185 s3-5, read); this is what makes `(B)` extendable in the
  previous pass, and is **not needed by this pass** beyond the strip.
- **J-textbook.** A closed one-form has the same period on homologous circles;
  change of variables `int_{G(C)} theta = int_C G^* theta`; Stokes; naturality
  of `d`.

## 1. Setting and the two statements

Write `S^1 = R/Z`, `I0 = {|j - 7/2| <= 2/5}`, `U_chart = S^1 x I0`, and on the
graph

    G(lambda, j) = (lambda + omega0(j) + e1, j + e2),
    r(lambda, j) = omega0(j) + e1(lambda, j) - n - gamma0,   Psi = (lambda, r).

The chart data are the shear leaves' own data:

    m = min|omega0'| >= 11,   N = ||e1||_C1 + ||e2||_C1 <= 1/420,
    |r(lambda, 7/2)| <= 51/100,   B0 = 2 + 1/240 = 481/240.                   (1)

`m >= 11` is (H1) of [r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md)
(a hypothesis there, the twist ratio `TW`); `N <= 1/420` is Lemma D at
`kappa <= 6` of [r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md),
whose absolute-smallness input is the open real-map estimate `ERR`; the offset
uses `n` nearest to `omega0(7/2) - gamma0`, giving `|r(lambda,7/2)| <= 1/2 + |e1| < 51/100`.
So (1) is an **input**, not something shown here: `m >= 11` and the offset rest on
`TW`/`ERR`, both conditional or open for the real map (section 7).

The target has two equivalent forms.

> **(I) Loops.** Every piecewise `C^1` closed loop `gamma` of the working band
> with `|r| <= B0` has `int_{Phi gamma} theta = int_gamma theta`: the return is
> exact (`zero flux`).
>
> **(II) Circles.** Every chart circle `C0 = {j = j0}` meeting
> `Psi^-1(|r| <= 2)` has zero signed `rho`-flux: the signed `rho`-area between
> `C0` and `G(C0)` is zero.

`(II)` is what the decision leaf consumes as `J-flux`. `(I)` on circles and
`(II)` are the same statement, because the circles generate `H_1` of the
annulus (section 3). Section 2 recalls why the loop form needs only the loop.

## 2. The loop form needs only the loop, so `3/2` is an artifact

The exact-return Theorem gives, for every piecewise `C^1` loop `gamma` in its
domain `U`, `int_{Phi gamma} theta - int_gamma theta = int_gamma dF = 0`. Only
`gamma` must lie in `U`; the image `Phi(gamma)` need not, because `F` is a
function of the point.

The `|r| <= 3/2` bound in the round-2 leaf is **not** a bound that h42 proves on
`U`. h42's Theorem gives exactness on its own chart `U`. What is read, and not
shown, is join `(B)` of the round-2 leaf: the strip of `M` with `|r| <= 3/2` lies
in `U`. That leaf states `(B)` as a join and records that it is "not stated in
either leaf" (r2 section 1). The number `3/2` itself comes from the *area* leaf,
which needs both a loop and its image inside `|r| < 2` so that the annulus
between them is in the chart (r2 section 1, correction 3). That is an
**image-side** condition and is irrelevant to the period identity.

So the only question for `(I)` is whether the loop lies in `U`. For the circles
`{j = j0}` it is the band-inclusion question of section 5. In the previous pass
this was answered by extending `U` to `|r| <= 2 + 1/240`. Section 4 shows the
extension is unnecessary.

## 3. The flux is the period of `theta - G^* theta`

For a circle `C0 = {j = j0}` of the chart, the image `G(C0)` is again a graph
over the circle: with `H(lambda) = lambda + omega0(j0) + e1(lambda, j0)` (so
`H' = 1 + e1_lambda > 0` and `H(lambda + 1) = H(lambda) + 1`), the image is

    G(C0) = {(H(lambda), j0 + e2(lambda, j0))} = {(lambda', g(lambda'))},
    g(H(lambda)) = j0 + e2(lambda, j0).                                        (2a)

Let `R` be the signed region of `M` between `C0` and `G(C0)`; in the chart

    R = {(lambda', j) : j lies between j0 and g(lambda')}.                      (2b)

Its boundary is `C0 - G(C0)`: the bottom edge is `C0`, the top edge is the graph
of `g`, which is `G(C0)`, and the vertical sides over `lambda' = 0` and
`lambda' = 1` cancel on the circle. The region is signed (j between the two
heights), so it is well defined even when `g - j0` changes sign. Note the sweep
must use the shifted coordinate `lambda' = H(lambda)`; a vertical sweep over
`lambda` ends on `(lambda, j0 + e2(lambda, j0))`, which is a different circle,
not `G(C0)`. By Stokes, with `d(theta|_M) = omega|_M`,

    Flux(C0) := int_R omega|_M = int_{C0} theta - int_{G(C0)} theta
              = int_{C0} (theta - G^* theta).                                  (2)

The last equality is change of variables: `int_{G(C0)} theta = int_{C0}
G^* theta`, with `G(C0)` parametrised as `G o c`, `c(lambda) = (lambda, j0)`.
This is the definition of the flux used by the decision leaf's
Lemma F (`Fl = int_0^1 f`, `f(lambda') = int_{j0}^{g(lambda')} rho dj`),
rewritten so that no parametrisation of `R` is needed. The sign of `Flux`
relative to the decision leaf's `Fl` is a fixed orientation sign and does not
matter: both are to be shown zero.

Equation (2) is the only place the geometry enters, and it is elementary. The
previous pass named Stokes on the signed region a `sorry`; here it is (2)
together with the explicit region `R` of (2b).

## 4. Area preservation makes the flux circle-independent

> **Lemma (flux invariance).** Let `G` be a `C^1` embedding of the band annulus
> `M` (identified with `S^1 x [1,6]` by the chart `(lambda, j)`) into itself with
> `G^*(omega|_M) = omega|_M`, and let `theta|_M` be a
> `C^1` primitive with `d(theta|_M) = omega|_M`. Then `theta - G^* theta` is
> **closed** on `M`, and its period `int_{C0}(theta - G^* theta)` is the
> **same for every circle** `C0 = {j = j0}`.

*Proof.* By naturality of `d`, `d(G^* theta) = G^*(d theta) = G^*(omega|_M) =
omega|_M = d theta` on `M`. Hence `d(theta - G^* theta) = 0`: the form is
closed. The band `M` is an annulus, `H_1(M) = Z` generated by a
circle `{j = j0}`; any two circles `{j = j0}`, `{j = j1}` are homologous (their
difference bounds the strip between them). A closed one-form has equal periods
on homologous cycles, by Stokes on that strip. So the period, equal to the flux
by (2), is independent of the circle. QED

The hypothesis `G^*(omega|_M) = omega|_M` is `J-area`. For the real return map
it is **free**: `Phi` is the time-`tau` map of a Hamiltonian flow composed with
a rotation `R_s`, both of which preserve `omega = d alpha` (h42 Claim B), and
`M` is invariant, so `G^* omega|_M = omega|_M`. The decision leaf's `(DEN0)`
records the same fact. Nothing here uses the near-constancy of `rho`.

Consequence: the flux through `{j = j0}` is a single number `c` for the whole
band. Equivalently, `theta - G^* theta` is exact on the band iff `c = 0`.

`G` is the return map on the invariant graph `M`: it is defined on all of `M`
and maps `M` into `M`. Hence `theta - G^* theta` is defined and closed on all of
`M`, and no image-side condition is needed. (The area leaf needed its image in
the chart for the *signed-area* statement; the period identity above does not.)
So the period is one number for every circle `{j = j0}` with `j0` in the band
`[1, 6]`, in particular for every `j0` in `I0`; every circle we use has `j0`
well inside `I0` by section 6.

## 5. One circle of zero flux suffices

By `J-exact-strip` (h42) placed on the strip by `(B)` of the round-2 leaf,

    Phi^* theta - theta = dF  on  M ∩ {|r| <= 3/2}.                            (3)

Take `C_* = {j = 7/2}`. By (1), `|r(lambda, 7/2)| <= 51/100 < 3/2` for every
`lambda`, so `C_* ⊂ M ∩ {|r| <= 3/2} ⊂ U`. (3) gives `theta - G^* theta = -dF`
pointwise on `C_*` (there `G = Phi`), so its period on `C_*` is zero:

    Flux(C_*) = int_{C_*} (theta - G^* theta) = int_{C_*} (-dF) = 0.          (4)

The program checks `51/100 < 3/2` and that the central circle lies in the strip.

> **Theorem (zero flux on the full band).** `Flux(C0) = 0` for **every** circle
> `C0` of the working band, in particular every circle meeting
> `Psi^-1(|r| <= 2)`.

*Proof.* By section 4, `Flux(C0) = c` for all circles `C0`, a single number `c`.
By (4), `c = 0`. QED

This is statement `(II)` on the **full** band, hence `(I)` on all loops (the
circles generate `H_1`). The exactness input (3) is used only on the strip
`|r| <= 3/2`. **No property of `U` outside that strip is used.**

## 6. Which circles; the arithmetic

The circles the decision leaf needs are those meeting `Psi^-1(|r| <= 2)`. Two
pieces of arithmetic, both checked exactly in the program, place them in the
chart and in the band (so that the flux of section 3 is defined on them).

**Band inclusion of the enlarged strip.** On `M_B0 = M ∩ {|r| <= B0}`, with
`h = |j - 7/2|` and `r_j = omega0' + e1_j`, `|r_j| >= 11 - N >= 1099/100`, while
`|r(lambda,7/2)| <= 51/100`. At a point of `M_B0`,

    (1099/100) h <= |r(lambda,j) - r(lambda,7/2)| <= B0 + 51/100 = 3017/1200,

so `h <= 431/1884`, and `431/1884 = (481/240 + 51/100)/(1099/100) < 2/5`. The
image stays in the chart as well: `|j + e2 - 7/2| <= 431/1884 + 1/420 < 2/5`.
The margin `2/5 - 431/1884 = 1613/9420 > 1/6`. So `M_B0` and `G(M_B0)` lie in
`U_chart`, and `M_B0` in `U_chart` sits inside the band `1 <= j <= 6` (in `j`,
`431/1884 < 2/5 < 7/2 - 1`). All in the program.

**Circle spread.** For a `1`-periodic `C^1` `f`,
`|f(x) - mean f| <= (sup|f'|) int_0^1 dist(x,y) dy = (1/4) sup|f'|`, so
`osc f <= (1/2) sup|f'|`. Applying this to `f = e1(.,j0)`, whose only
`lambda`-dependence enters `r`:

    osc r = osc e1 <= (1/2) sup|e1_lambda| <= N/2 <= 1/840 < 1/240.           (5)

**Claim.** If some point of `C0 = {j = j0}` has `|r| <= 2`, then every point
does, with `|r| <= 2 + 1/840 < B0`. *Proof.* For every `lambda`,
`|r(lambda,j0)| <= |r(lambda_0,j0)| + osc r <= 2 + 1/840 < 481/240`. QED

So every circle meeting `Psi^-1(|r| <= 2)` lies in `M_B0` and hence in `U_chart`
and in the band. The theorem of section 5 applies to it: its flux is zero. The
task's buffer `2 + 1/240` is the `N/2 >= 1/240` case; with `N <= 1/420` the
sharper `1/840` here gives it a fortiori.

## 7. What is shown, read, and open

**Shown** by hand from the named joins:

1. the flux equals the period of `theta - G^* theta` (section 3);
2. `theta - G^* theta` is closed under area preservation, so the flux is
   circle-independent (section 4);
3. the strip circle `C_* = {j = 7/2}` lies in `U` and has zero flux, by the
   exactness Theorem on `|r| <= 3/2` (section 5);
4. hence every circle of the band, in particular every circle meeting
   `Psi^-1(|r| <= 2)`, has zero flux (sections 4, 5);
5. the enlarged strip and its image lie in the chart, the preimage in
   `|j - 7/2| <= 431/1884 < 2/5`, and every such circle lies in `|r| <= 2 +
   1/840 < B0` (section 6).

**Read, not shown here:** `J-graph`; `J-area`; `J-exact-strip` with its joins
`J1, J2, J4, J5, J6, J7` and the three textbook `sorry` of h42; the strip
placement `(B)`; the chart data (1) from the shear leaves.

**Open, and not hidden in the arithmetic:**

- **The chart data `(1)`: `TW` and `ERR`.** `m >= 11` is the twist ratio `TW`
  (exact-twist-ratio, reduced to ND and ROWS); `N <= 1/420` and the offset
  `|r(.,7/2)| <= 51/100` rest on the real-map smallness `ERR` (the absolute bound
  `N <= 1/(60 kappa + 60)`, the decision leaf's open
  `the_real_error_is_small_in_c1_on_the_whole_range`). The shear leaf proves the
  chart *from* these hypotheses, it does not prove them of the real map. So the
  zero-flux statement is conditional on `(1)`, not only on `GRAPH`.
- **`GRAPH` / S4(EXCL).** The `d`-uniform existence of the invariant graph on
  `exp(-a/p^3) <= d <= d0` (assembly leaf sections 2 and 7.1). At fixed `d`,
  note 184 section 3 constructs the graph (read); uniformity in `d` is open.
  Because the core target is `d`-uniform, the `d`-uniform form of this lemma is
  **reduced** to `GRAPH`; the fixed-band identity is `proved-conditional` on the
  reads.
- The h42 textbook `sorry` (Cartan, path lift, homotopy periods).

**What this pass changes in the open list:** the previous pass's need to extend
the exactness domain `U` to `|r| <= 2 + 1/240` (its
`the_exact_reduced_return_is_exact_on_the_enlarged_band`) is **removed**; it is
replaced by area preservation, free for a Hamiltonian return map, so no property
of `U` outside the strip `|r| <= 3/2` is used. The previous pass's `sorry`
`stokes_on_the_signed_region_between_circle_and_image` is **replaced** by
`the_flux_is_the_period_of_the_closed_form` (change of variables plus Stokes on
the explicit region `R` between `C0` and the graph of `G(C0)`), and the
propagation step is Stokes-free closedness. One Stokes-type step remains; it is
not an open mathematical statement, only a calculus fact chemlean cannot state.

## 8. Relation to the sibling and the previous pass

[h4-k2-graph-full-band-exactness](h4-k2-graph-full-band-exactness.md) reaches
the same conclusion by the **old** mechanism: it extends the exactness domain to
`|r| <= 2 + 1/240` by hand, and its verdict is likewise `proved-conditional`.
The two are independent derivations. This leaf's route is shorter and its one
distinctive input (`J-area`) is already item `(DEN0)` of the assembly, so the
flux lemma now rides on inputs the assembly needs anyway; the extension it never
had is gone. There is no disagreement about the mathematics and no refutation of
zero flux. The assembly's phrase "`(FLUX)` is reduced by full-band-exactness to
the graph, one-circuit containment and exactness joins" remains true for the
sibling; for this leaf the honest reduction is "to the graph, the strip
exactness, and free area preservation", with the one-circuit containment no
longer needed beyond the strip.

## 9. Checks run

    uv run chemlean three_bodies/leaves/h4-k2-graph-flux-full-band.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-flux-full-band.chem.py
    uv run ruff check three_bodies/leaves/h4-k2-graph-flux-full-band.chem.py
    uv run ruff format --check three_bodies/leaves/h4-k2-graph-flux-full-band.chem.py

chemlean reports `not finished (20 theorems; resting 6 on sorry, 12 on
assumptions)`; `--sorries` lists the five named gaps, each waiting for the
aggregate `zero_flux_on_the_full_band` (the sixth sorry). ruff check passes and
the file is already formatted. `uv run chemlean --sorries
three_bodies/general_theorem.chem.py` (read-only, run for the record) reports
`not finished (10 theorems; resting 1 on sorry, 9 on assumptions)`, the one sorry
being `what_is_left_is_open`; this leaf is not linked from it. The full test
suite was not run here; the task reserves it for the final judge. No float is
used as proof.
