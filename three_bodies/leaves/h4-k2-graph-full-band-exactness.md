# h4: exactness and zero flux on the full `|r| <= 2` band

Leaf of **k2-graph** in [LEAF_B.md](../../LEAF_B.md). Kind: new-math.
It supplies the zero-flux input `J-flux` of
[r3-k2-graph-decision-relative-hypothesis](r3-k2-graph-decision-relative-hypothesis.md).
Program: [h4-k2-graph-full-band-exactness.chem.py](h4-k2-graph-full-band-exactness.chem.py).

**Verdict: proved-conditional. Strict closure: no.** The exact reduced
return has a single-valued exact primitive difference on a neighbourhood
of the enlarged strip `|r| <= 2+1/240`, and every chart circle meeting
`|r| <= 2` has zero signed flux. This is conditional on the named graph,
band, slice and averaging joins. The full exponential range is retained.

This pass closes the old program `sorry`: section 5 gives an explicit
exponential threshold, checked exactly by chemlean. It also corrects two
points in the preceding hand account.

1. **Normal-tube containment needs the sup graph error, not just graph
   existence.** The argument is valid because `z_*(t)` is independent of
   `lambda` and the graph is sup-close to it. Section 6 states those
   hypotheses and the resulting inclusion explicitly. Mere invariance of
   a graph under the return map would not suffice.
2. **The averaged symplectic form is not asserted to be the derivative
   of the physical primitive.** Section 8 uses h42's first way: the exact
   Hamiltonian flow and its canonical primitive are transferred together
   to the averaged chart. The closed-cocycle homotopy is an alternative,
   not an unstated assertion that the two primitives coincide.

No `|r| <= 3/2` restriction or polynomial lower cutoff on `d` is used.

## Joins and sources

**Read** means opened and followed in this worktree. **Quoted** means
repeated without checking the original derivation.

- **J1 (units).** Physical flow of `H = eps + rho B - Psi` for
  `alpha = d(u.dq + rho V.dY)`. Note 95 sections 1 and 2 **read**.
- **J2 (averaging).** The change of variables is canonical and rotation
  equivariant; inner entries move by `O(p^6)`. Note 183 section 1
  **read**. These properties are quoted there, not re-derived.
- **J4 (reduction).** `L = l` is fixed and nonzero and its rotation acts
  freely on `{L = l}`. Quoted from h42 J4; h42 sections 1 to 5 **read**.
- **J5-rate and J5-band.** `dtheta/dchi = 1-Omega`,
  `Omega = O(p^4)`, `dchi/dt = H/R^2`; on the band
  `H = sqrt(K)/p+O(1)` and `c/p^2 <= R <= C/p^2`. Notes 183 section 2
  and 185 sections 2 and 3 **read**. Their `O(.)` constants are not
  extracted here.
- **J6-slice.** The slice leaf gives `|c| <= 1/2` along each segment from
  every point of its chart, subject to G1 to G5 and J-chart.
  [r2-g3-slice-not-parallel-to-L-along-segments](r2-g3-slice-not-parallel-to-L-along-segments.md)
  **read in full**. Those input joins are inherited. It never uses
  `|r| <= 3/2`.
- **J7-graph (open S4(EXCL)).** On the exponential band there is a
  `d`-uniform `C^5` invariant graph. In the fixed normal coordinates of
  note 184 section 3 it is `z = z_*(t)+H(lambda,t)`, with
  `sup|H| <= rho/4`, where `rho` is the fixed normal-tube radius. Note
  184 section 3 and note 185 sections 3 to 5 **read**. The graph and
  this uniform smallness are not re-derived.
- **J7-base-flow.** The lambda-independent base field and its allowed
  perturbations keep every one-circuit segment from the `rho/4` base
  tube inside the `rho/2` tube; the full segment also stays in the
  averaged chart and slice domains. This is the continuous-flow content
  of note 185 sections 3 to 5, **read**, with constants not extracted.
- **J7-tube.** The saturated inner tube has fixed width independent of
  `p,d` and lies in the chart domain. Quoted from
  [r3-k1-data-saturated-tube](r3-k1-data-saturated-tube.md), previously
  read; not re-opened in this pass.
- **J7-drift.** Per circuit `j=t/d` moves by at most
  `s <= C p^-5 exp(-(b0-a)/p^3)`. Note 185 section 3 and (6) **read**.
  The estimate is not re-derived.
- **J-area.** `omega_avg|M = rho dlambda ^ dj` with continuous `rho > 0`.
  [r2-g4-density-one-sign](r2-g4-density-one-sign.md) and
  [h4-k2-graph-invariant-density](h4-k2-graph-invariant-density.md)
  **read**. Near-constancy of `rho` is not needed for zero flux.
- **The exactness theorem.** h42 sections 1 to 5 **read in full**. Its
  Cartan, path-lift and homotopy-period `sorry` steps are inherited and
  not re-proved. No outside paper is used. Stokes, the inverse function
  theorem and `exp(y) >= y^4/24` are elementary facts, written from
  memory.

No float run is used.

## 1. Setting and chart data

On `U_chart = S^1 x I0`, `I0 = {|j-7/2| <= 2/5}`, write

    G(l,j) = (l + omega0(j) + e1(l,j), j + e2(l,j)),
    r = omega0(j) + e1(l,j) - n - gamma0,    Psi(l,j) = (l,r).

The shear chart is read in
[r3-k2-graph-shear-chart-relative-c1](r3-k2-graph-shear-chart-relative-c1.md).
Assume its real-map data: `min|omega0'| >= 11`,

    N = ||e1||_C1 + ||e2||_C1 <= 1/420,
    |r(l,7/2)| <= 51/100,    B0 = 2+1/240 = 481/240.

The offset follows if `n` is nearest `omega0(7/2)-gamma0`, since
`1/2+N < 51/100`. Let `M_B0` be the part of the invariant graph with
`|r| <= B0`. The domain `U` below is an open neighbourhood of `M_B0` in
the reduced section.

## 2. What the target requires

Exactness on `U` gives, for a loop `gamma` in `U`,

    int_{Phi gamma} theta - int_gamma theta = int_gamma dF = 0.

Only `gamma`, not `Phi(gamma)`, has to lie in the domain of `F`. For
Stokes, however, the signed region between `gamma` and `Phi(gamma)` must
lie in the graph chart. The old `3/2` restriction came from an area-leaf
disc-image requirement, not from this loop identity. It is not imposed
here.

## 3. Band inclusion and circle spread

**Claim (B').** `M_B0` lies in `U_chart`, with preimage
`|j-7/2| <= 431/1884`, and `G(M_B0)` lies in the chart.

*Proof.* Since `|r_j| >= 11-N >= 1099/100`, at a point with
`h = |j-7/2|` and `|r| <= B0`,

    (1099/100) h <= B0 + 51/100,
    h <= 431/1884 < 2/5.

Also `431/1884+1/100 < 2/5`, so the image stays in the chart. The margin
is

    2/5 - 431/1884 = 1613/9420 > 1/6.

The program checks these exact fractions. QED.

**Claim (circle spread).** Every chart circle meeting `|r| <= 2` lies
inside `M_B0`.

*Proof.* On a fixed-`j` circle only `e1` changes `r`. For a periodic
`C^1` function, the mean distance from a point to a uniform point of the
circle is `1/4`, so

    osc e1 <= (1/2) sup|e1_l| <= N/2 <= 1/840 < 1/240.

A point with `|r| <= 2` therefore forces the whole circle to have
`|r| <= 2+1/840 < B0`. QED.

## 4. Slice and return on the enlarged domain

The slice leaf's theorem is stated for every point of the chart and is
not limited by `|r|`. Once J7-base-flow supplies the segment domain, it
gives `|c| <= 1/2`, `|s| > 0` and `|h| > 0`. This is enough for h42 J6.

For the return rate, notes 183 and 185 give

    dtheta/dt = (1-Omega) H/R^2 >= (1-O(p^4)) c p^3
              >= (1/2) c p^3 > 0

for small `p`. The implicit function theorem makes the transverse root
smooth. Existence on the full enlarged neighbourhood follows by the
one-circuit continuation in J7-base-flow. The rate bound does not use
`|r|`.

## 5. Explicit drift threshold

Put `q = 1/p` and `beta = b0-a > 0`. The cutoff
`a(B+J+10) < b0` of note 185 section 5 implies `beta > 0`. If
`0 <= s <= C q^5 exp(-beta q^3)`, the fourth positive term of the
exponential series gives

    exp(beta q^3) >= beta^4 q^12/24,
    q^6 s <= 24 C/(beta^4 q).

When `q >= 1` and `beta^4 q >= 144 C`, this becomes

    exp(beta q^3) >= 6 C q^11,
    s <= 1/(6 q^6) <= 1/6.

Hence `q >= max(1,144 C/beta^4)` suffices. The program's
`the_explicit_p_drift_threshold_absorbs_the_polynomial_loss` and
`the_per_circuit_drift_is_below_one_sixth` prove the remaining algebra.
This replaces the old program `sorry` with a proof.

## 6. The one-circuit inclusion on the whole enlarged graph

The important distinction is between the base section `z_*(t)`, the
invariant graph and their continuous orbit segments.

1. **Base tube.** By J7-base-flow, every one-circuit segment starting in
   the `rho/4` tube about the lambda-independent `z_*(t)` stays in its
   `rho/2` tube. The averaged slow equations have no lambda-dependent
   leading term, so this statement is uniform in the angular start.
2. **Whole graph.** J7-graph gives `sup|H| <= rho/4`. Every point of
   `M_B0`, not just a point on `z_*`, starts in that same base tube. The
   base and perturbed error budgets in J7-base-flow then keep its whole
   segment inside the radius-`rho` domain. Return-map invariance alone
   is not being used as a substitute for this estimate.
3. **Action window.** On `M_B0`, `|j-7/2| <= 431/1884`. Section 5 makes
   the per-circuit displacement at most `1/6`, so throughout the segment

       |j-7/2| <= 431/1884+1/6 < 2/5.

4. **Inner and regular rows.** J7-tube controls the inner coordinates by
   a fixed margin. The `b,C,A` and regularised `z` displacements are the
   polynomial rates of note 185 sections 3 and 4, already included in
   J7-base-flow. The angle `lambda` needs no bound.

Take `p1` to be the minimum of the drift, tube, base-flow, slice and
return thresholds. Then the segment from every point of `M_B0` stays in
the common chart and slice domain. By compactness of `M_B0` and
openness of that domain, the same holds on a sufficiently small open
neighbourhood `U`. This is the required full-band J7, with no `3/2`
restriction.

The open content is precisely J7-graph and J7-base-flow on the
exponential `d`-band. It is not hidden in the chart arithmetic.

## 7. J1, J2 and J4

These are properties of the physical flow, the averaging map and the
conserved `L`. They have no `|r|` restriction. They hold wherever the
respective charts are defined and are inherited from h42.

## 8. Exactness with a single-valued function

For the physical primitive, h42 proves

    Phi^*alpha - alpha = d(W-|l|psi^),

with single-valued action `W` and lifted slice-turning angle `psi^`.
Cartan's formula and the path lift are the inherited textbook sorries.

**Averaged chart, first way.** By J2 the averaging transformation is
canonical and rotation equivariant. Transport the Hamiltonian, the
rotation action and the slice together. In the averaged canonical chart
the symplectic form is `d alpha_avg`, and h42 sections 1 to 4 apply
verbatim to the transformed exact Hamiltonian. There is no need to
assert `alpha_avg = alpha` after pullback, nor to write the averaged
form as the derivative of the *physical* primitive. Thus on `U`

    Phi^*alpha_avg - alpha_avg = dF_avg,
    F_avg = W_avg-|l|psi_avg^,

with `F_avg` smooth and single valued.

**Alternative, second way.** If `c = alpha_avg-alpha` is pulled back to
the physical domain, canonicity gives `dc=0`. The orbit-and-re-rotation
homotopy supplied by section 6 gives equal periods of `c` on a loop and
its return. This independently transfers the period identity. It is not
needed for the first-way conclusion.

The primitive used in the flux below is `alpha_avg` restricted to the
averaged reduced section. This distinction removes the notation gap in
the old section 9, where `theta` was simultaneously treated as the
physical and averaged primitive.

## 9. Zero signed flux on the full band

Let `C0 = {j=j0}` meet `|r| <= 2`. By circle spread,
`C0 subset M_B0 subset U`, so its `alpha_avg`-period equals that of
`G(C0)`.

The image is a graph after the reparametrisation
`lambda' = lambda+omega0(j0)+e1`, since `1+e1_l > 0`. Let `R` be the
signed region between the two graphs. Its intermediate `j` values are
bounded by `431/1884+1/100 < 2/5`, so `R` lies in the graph chart.
Split at crossings if necessary; internal boundaries cancel. With the
boundary orientation `C0-G(C0)`, Stokes gives

    int_R omega_avg|M = int_{C0} alpha_avg-int_{G(C0)} alpha_avg = 0.

The density and its sign are not needed for the zero itself; they are
needed by the downstream positive-area contradiction. The period
identity rules out the constant-drift area-preserving counterexample.

This is exactly the full-band `J-flux` implication needed by the
decision leaf. The old `1/240` shrinking of its domain is unnecessary.

## 10. What is shown and what blocks the parent

Shown here from the named joins:

1. the enlarged strip and its image lie in the chart, with margin
   `>1/6`;
2. every circle meeting `|r| <= 2` lies in that strip;
3. the return rate and slice bounds extend to the enlarged domain;
4. the drift is below `1/6` at an explicit threshold, proved exactly;
5. sup-smallness of the graph plus base-flow control gives the segment
   inclusion for every graph point, not just the base equilibrium;
6. the averaged exactness statement follows without identifying the
   physical and averaged primitives;
7. Stokes gives zero signed flux on the full band.

Open for the parent: J7-graph (S4(EXCL)); J7-base-flow and its uniform
constants; the quoted band, slice and averaging joins; the h42 textbook
sorries; and the separate graph-error and density obligations of k2.
There is no second-agent check. No refutation of zero flux is claimed.
Conditional progress is not strict closure.

## 11. Checks run

    uv run chemlean three_bodies/leaves/h4-k2-graph-full-band-exactness.chem.py
    uv run chemlean --sorries three_bodies/leaves/h4-k2-graph-full-band-exactness.chem.py

Both report `ok (18 theorems; resting 14 on assumptions)`. The
`--sorries` output lists no theorem. The assumptions are the explicit
scalar hypotheses, including the exponential-series lower bound. No
float is used. Full-repo tests and `general_theorem.chem.py --sorries`
were not run; they belong to the final judge.
