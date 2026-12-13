# b4-s1-excursions-analytic-equality-manifolds: the equality strata, exactly

Node **S1** of [`LEAF_B.md`](../../../LEAF_B.md), group `s1-excursions`, residuals
**`s1-excursions-r10`** (the P2/P3 interface at `J_infinity = 0`) and **`s1-excursions-r14`**
(exact `J = 0` equality). Kind: new-math (exact strata and equality manifolds).

Program: `b4-s1-excursions-analytic-equality-manifolds.chem.py`.

**Status: reduced.** The **excursion-tangency** half is *proved*, in exact arithmetic, for all
data: the tangency set is a codimension-one **affine rational stratum** in the pair-invariant
plane, with an exact **computable separation** off it, and an explicit **rational equality point
with an exact manifold certificate** (two of them, in fact: one at the pair-invariant level and
one a genuine rational `T_d` three-body start of the isosceles family). The
**parabolic-stable-set** half is *reduced*: its manifold is exhibited exactly at the limit
(`J_infinity = 0` is the affine relation `eps_inf d^2 + m d - S_inf/2 = 0`), membership is the
closed condition `J = 0`, and the computable separation off it is exactly the open core of
[`CORE-c3-p2`](CORE-c3-p2.md). No rational point of the parabolic stable set is exhibited, and
none is excluded; that is the open residual.

`uv run chemlean` reports **12 theorems, resting 5 on assumptions** (the `given` hypotheses);
`--sorries` lists **none**. Strict closure is not claimed.

## 0. Joins made by reading, and sources

| Source | Read status |
| --- | --- |
| [`LEAF_B.md`](../../../LEAF_B.md), rows S1, P2, P3 | read |
| [`CORE-c3-p2.md`](CORE-c3-p2.md), sections 1, 2, 4 | read. The P2 equality problem, `Sigma = {Delta = 0}`, the decidable-iff-computable-separation theorem and the no-robust-verifier result |
| [`p3-limit-periapse-equality.md`](p3-limit-periapse-equality.md), sections 1–5, 8 | read. The turning equation (4.2), periapse = smaller root, and the non-certifiability of `rho_inf = d` |
| [`b4-s1-excursions-final-tail-p-interface.md`](b4-s1-excursions-final-tail-p-interface.md), sections 3, 5 | read. The `J` factorisation and `J_infinity = 0` iff `p_infinity = d` |
| [`b4-s1-excursions-isosceles-flow.md`](b4-s1-excursions-isosceles-flow.md), section 6 | read. The Hill quadratic, its smaller root, the two-sign test |
| [`c1-a4-tangency-class-has-no-open-certificate.md`](c1-a4-tangency-class-has-no-open-certificate.md), sections 3, 5, 6 | read. The tangency class `T_d`, its scaling structure, and the open rational-point question |
| [`s1-far-gaps-and-pair-identity.md`](s1-far-gaps-and-pair-identity.md), part (b) | read. The `J` factorisation `J a = kappa (p - d)(P - d)` |
| McGehee (regularisation of infinity); BFM; Pila–Wilkie; GMPS | **not read**. Named in section 6 only for orientation. **Nothing here rests on them.** |
| Newton's law; Levi-Civita / Kustaanheimo–Stiefel regularisation; the two-body Kepler problem | textbook, used by name (joins J1–J4 below). No source opened in this repo. |

Joins that no program checks (the honest residue; each is used at exactly one place):

* **J1.** The turning quadratic `Q(rho) = eps rho^2 + m rho - S/2` is the radial energy balance
  `|u|^2/2 - m/r = eps` with `|u|^2 = |u_perp|^2 = S/r^2` at `r' = 0`. Read: `p3` section 2,
  eq. (4.1). The algebra of sections 1–2 below is checked; the reading is this join.
* **J2.** "Periapse" is the **smaller** of the two turning radii, i.e. the smaller root of `Q`;
  this uses `e > 0`. Read: `p3` sections 1, 4.
* **J3.** The identification of my `J = S - 2 m d - 2 eps d^2` with the `J = |s|^2 - kappa d(2-d/a)`
  of `s1-far-gaps` / `final-tail` (with `a = m/(2|eps|)`). Restated as scalar algebra below.
* **J4.** The isosceles Hill quadratic `q(rho) = E rho^2 + A rho - B` and its smaller root
  `r_- = 2B/(A + D)`, `D = sqrt(A^2 + 4EB)`, with `A = G m (m/2 + 2 m3)`, `B = m ell^2`. Read:
  `b4-s1-excursions-isosceles-flow` section 6. The tangency reading `r_- = g` is mine.
* **J5.** The positive-square-root resolution `x^2 = y^2` and `x + y > 0` imply `x = y`. Proved in
  the program (`the_stratum_function_R_vanishes_forces_the_positive_branch`) by `show`, so it is
  checkable, but it is the one sign-aware step, and I name it.

A float run is a guess and not a proof. There is no float in this leaf: every number is an exact
`Fraction`, every symbolic identity is `show`n over unknowns, and the two equality points are
checked by exact rational arithmetic.

## 1. The two equality objects, and the one function that decides them

Fix rational masses `m_1, m_2, m_3 > 0`, `G > 0`, a hit distance `d > 0`. For the inner pair let
`m = m_1 + m_2`, `q = x_2 - x_1`, `u = dot q`, `r = |q|`, spin `s = q x u`, `S = |s|^2`, and pair
energy `eps = |u|^2/2 - m/r`. On the far-body excursion let `Y = x_3 - (pair centre)`,
`R = |Y|`, `N = Y/R`.

Define the **tangency function**

    J := S - 2 m d - 2 eps d^2.                                            (1.1)

The two objects of the lemma are both the zero set of a function of this shape.

* **Excursion-tangency set `T`.** The set of pair invariant pairs `(eps, S)` for which the osculating
  pair periapse equals the floor `d`; equivalently the pair grazes the floor. This is the `T_d` of
  `c1-a4`, and it feeds the **grazing triage**.
* **Parabolic stable set `W`.** The set of starts of kind P (`R -> infinity`, `R' -> 0`, pair bound),
  the global stable set of parabolic infinity. At a section `R = S_sec` it is `Sigma = {Delta = 0}`,
  and `J_infinity = 0` on it. This feeds **P2** (critical departure) and **P3** (limiting-periapse
  floor).

## 2. The excursion-tangency set is an exact affine stratum (proved)

Write `Q(rho) := eps rho^2 + m rho - S/2` for the turning quadratic. A radius `rho` is a radial
turning point of the osculating Kepler orbit iff `Q(rho) = 0` (J1).

**Proposition 2.1 (`J` is `-2` times the turning quadratic at `d`).**

    J = S - 2 m d - 2 eps d^2 = -2 Q(d).

*Proof.* Expand: `-2 Q(d) = -2 (eps d^2 + m d - S/2) = S - 2 m d - 2 eps d^2 = J`. Checked in
symbols (`the_tangency_function_is_minus_twice_the_turning_quadratic_at_d`). QED.

**Corollary 2.2.** `J = 0` iff `d` is a turning radius of the osculating pair orbit. Off the set
`{J = 0}` the sign of `J` is `-2 sign Q(d)`. Checked (`J_zero_iff_d_is_a_turning_radius`).

**Proposition 2.3 (factorisation, and the separation).** With `r_- <= r_+` the two turning radii,
`Q(rho) = eps (rho - r_-)(rho - r_+)`, so `eps(r_- + r_+) = -m` and `eps r_- r_+ = -S/2`; hence

    Q(d) = eps (d - r_-)(d - r_+)  and  (d - r_-) = -J / (2 eps (d - r_+)).        (2.1)

*Proof.* Coefficient matching and the identity of 2.1. Checked
(`the_turning_quadratic_factors_over_its_two_roots`, `the_separation_identity_off_the_tangency_set`).
QED.

**The manifold, with exact arithmetic data.** By Corollary 2.2, `T = {J = 0}` is the set

    S = 2 m d + 2 eps d^2 ,                                                (2.2)

an **affine line in the plane `(eps, S)`** with rational coefficients when `m, d` are rational. It
is codimension one and has empty interior in `(eps, S)`; it is the exact closed condition the
lemma asks for. Restricted to `eps < 0` and `S = |s|^2 >= 0`, the stratum is non-empty iff
`2 m d + 2 eps d^2 >= 0`, i.e. `eps >= -m/d`.

**Computable separation off `T`.** For rational data `(m, d, eps, S)`, `J` is a rational number. Off
`T`, `J != 0` and (2.1) give the exact bound

    |d - r_-| = |J| / (2 |eps| |d - r_+|).                                 (2.3)

On a box with `|eps| <= E_max` and `|d - r_+| <= D_max`, `|d - r_-| >= |J| / (2 E_max D_max)`, a
positive rational. So the tangency set is **decidable from the pair invariants**: membership is the
single rational sign `sign J`, and off it the separation is explicit (2.3). This is exactly the
"closed analytic condition **plus** a computable separation off it" branch of the lemma.
(Checked: `the_separation_identity_off_the_tangency_set`.)

## 3. Rational equality points with exact manifold certificates (proved)

### 3.1 At the pair-invariant level

Take pair mass `m = 1`, hit distance `d = 1/10`, and the planar relative state
`q = (1/10, 0)`, `u = (0, 4)`. Then, exactly:

    r = 1/10,  eps = |u|^2/2 - m/r = 8 - 10 = -2,  s = (1/10)(4) = 2/5,  S = s^2 = 4/25.

The turning equation `S = 2 m d + 2 eps d^2` reads `4/25 = 1/5 - 4/100 = 1/5 - 1/25 = 4/25`,
exactly; so `J = 0` and the periapse equals `d` (eq. (2.2)). The osculating elements are
`a = m/(2|eps|) = 1/4`, `e^2 = 1 + 2 eps S/m^2 = 9/25`, so `e = 3/5 > 0` (non-degenerate), and

    periapse = a(1 - e) = (1/4)(2/5) = 1/10 = d,   apoapse = a(1 + e) = (1/4)(8/5) = 2/5 > d.

Every number is rational, and the certificate is the single exact identity `J = 0`
(checked: `the_grazing_point_has_periapse_exactly_d`, `the_grazing_point_solves_the_turning_equation_and_vanishes_J`,
`the_grazing_point_has_eccentricity_e_and_semimajor_a`). A rational grid of further exact points
(`a_rational_grid_of_tangency_points`) confirms the pattern `d = a(1-e)` at four rational `d`.

### 3.2 A genuine rational `T_d` start of the isosceles family

The pair-invariant point of 3.1 certifies the *stratum value*, not a full three-body orbit. A full
three-body equality point is available in the **collinear isosceles** sub-family:

> `G = 1`, `m_1 = m_2 = 1`, `m_3 = 2`,
> `x_1 = (1/10, 0, 0)`, `x_2 = (-1/10, 0, 0)`, `x_3 = (0, 0, 0)`,
> `v_1 = (0, 5, 0)`, `v_2 = (0, -5, 0)`, `v_3 = 0`.

Exact checks (`an_exact_rational_tangency_point_in_the_isosceles_family`):

* centre of mass `= 0` and its velocity `= 0`;
* accelerations `a_1 = (-225, 0, 0)`, `a_2 = (225, 0, 0)`, `a_3 = 0` (so `x_3` stays at rest);
* gaps `d_{12} = 1/5`, `d_{13} = d_{23} = 1/10`;
* the pair is at periapse: `rho = 1/10`, `rho' = 0`, `ell = rho^2 thetadot = 1/2`, total energy
  `E = -20`; the Hill quadratic `-20 rho^2 + (9/2) rho - 1/4` has roots `1/10` (periapse) and
  `1/8`, so `rho` oscillates in `[1/10, 1/8]` and `inf` gap `= 1/10` exactly.

With `d = 1/10` this start is in `T_d`: the orbit is bounded, global, collision-free, and its
infimum gap equals `d` and is attained. **This settles the open rational-point question of
`c1-a4` section 5** ("whether `T_d` has a point with exact rational masses, positions, velocities,
gravity and `d` is not decided here") in the affirmative, on a collinear isosceles family, with
fully rational data and no square root.

**Caveat (kept explicit).** This start has the third body at the centre, so the third body is **not
far**: it is a `T_d` point but **not an excursion tangency**. The excursion version (third body far,
`R >= S_1`) is the `T` of sections 2 and 3.1 read on a far section; whether a fully rational
*excursion* graze exists is not settled here.

### 3.3 The isosceles Hill form of the same stratum

In the isosceles reduction (`isosceles-flow` section 6, J4) the tangency is the same condition in
different variables: with `r_- = 2B/(A + D)`, `D^2 = A^2 + 4 E B`, one has the polynomial identity

    (2B - g A)^2 - g^2 D^2 = 4 B (B - g A - g^2 E),                        (3.1)

so `r_- = g` iff the **stratum function** `R := 4 B (B - g A - g^2 E) = 0` (given the positive
branch `2B - g A > 0`, resolved by J5). The stratum is again affine: `E = (B - g A)/g^2`, a line in
the plane `(B, E) = (m ell^2, E)`. Checked
(`the_isosceles_tangency_stratum_is_affine_in_E_and_B`, `the_stratum_function_R_vanishes_forces_the_positive_branch`,
`r_minus_equals_g_when_the_stratum_function_R_vanishes`).

## 4. Regularising coordinates: where the manifold is smooth

The two objects live in two different charts, and in each the equality is a smooth transverse
crossing once the singularities are regularised.

* **Pair / tangency.** In the eccentric-anomaly chart `r = a(1 - e cos E)` the tangency `r = d` is
  `cos E = (1 - d/a)/e`, and the periapse is `E = 0`. The Levi-Civita (planar) or KS (spatial) map
  `(q, u) -> (Q, U)` with `q = Q^2` (complex) removes the collision singularity; the floor `d > 0`
  is away from it, so the tangency set is a smooth codimension-one graph there, and the pair
  invariants `(eps, S)` — constant along the two-body flow — parametrise it affinely, as in (2.2).
  This is why the separation (2.3) is computable: `J` is polynomial in the (regularised) invariants,
  and it vanishes exactly on the graze.
* **Parabolic infinity.** In the Jacobi/Chazy variables `Y = x_3 - (pair centre)`, `R = |Y|`, the
  parabolic final motion is `R R'^2 -> 2 M_out` with `R' -> 0` (`b4-s1-excursions-final-tail-p-interface`
  section 2, read). A McGehee-type blow-up of `R = infinity` turns parabolic infinity into a
  boundary manifold, and the parabolic stable set is the stable manifold of that boundary. **This
  description is orientation only: I have not read McGehee or BFM, so nothing below rests on a
  regularisation theorem.** What is used is only the exact invariant `J_infinity` of section 5.

## 5. The parabolic stable set: exact data at the limit, and the open residual (reduced)

On the final leg the pair elements converge (`p3` section 4: `eps -> eps_inf`, `S -> S_inf`,
`a -> a_inf`, `e -> e_inf > 0`), and by `s1-far-gaps` part (b) / `final-tail` section 5,

    J(t) a(t) = kappa (p(t) - d)(P(t) - d),   so   J_infinity = 0  iff  p_infinity = d.   (5.1)

Substituting `a_inf = m/(2|eps_inf|)` into `J` (J3) and using the turning equation at the limit
gives the **exact arithmetic data of the parabolic manifold at the limit**: `J_infinity = 0` iff

    eps_inf d^2 + m d - S_inf/2 = 0   and   d < a_inf = m/(2|eps_inf|).   (5.2)

This is `p3` eq. (4.2) (read). It is the **same affine relation (2.2)** on the limit invariants: the
parabolic stable set meets the space of limit binaries in the affine stratum `S_inf = 2 m d + 2 eps_inf d^2`.
So the manifold, at the limit, has exact arithmetic data: `(m, d)` rational, the stratum affine.

**What is proved and what is open.**

* Proved (this file, as algebra): the identity (5.1) `J_infinity = 0` iff `p_infinity = d`, and that
  the limit relation (5.2) is the affine stratum (2.2).
* **Reduced / open: membership of a rational *start*.** `eps_inf` and `S_inf` are limits of the true
  flow and are not given by a formula in the initial rational data (`p3` section 8). The condition
  (5.2) is one real equation on the limit, as (2.2) is on the pair invariants. Deciding whether a
  rational start on `Sigma` lands on (5.2) is exactly the open core of `CORE-c3-p2`: by
  `c3-p2-s2-l1` it is decidable iff a **computable separation** `phi > 0` with `Delta != 0 =>
  |Delta| >= phi` exists, and by `c3-p2-s2-l6` Theorem R no robust (interval) verifier can accept a
  P start. The generic case is a transcendence question, and the algebraic certificate route is
  refuted on the GMPS channel region (`c3-p2-s2-l5`). I found **no** rational point of `W` and
  **no** proof that `W ∩ Q^n` is empty. That is the residual.

**Do I use a finite ladder truncation, an interval equality, or claim no algebraic certificate
exists everywhere?** No. The condition (5.2) is closed and exact; the separation is asked for in
(section 2, eq. (2.3)) and is *proved* for the excursion-tangency set, and *reduced to the open
question* for the parabolic set — because for the parabolic set the invariants are limits, not
polynomials in the start.

## 6. Interfaces fed (P2/P3 and the grazing triage)

* **Grazing triage.** Section 2 gives the exact grazing condition `J = 0`, the exact separation
  (2.3), and the rational points of section 3. This is the certified excursion tangency the triage
  needs: the pair invariants `(eps, S)` are exact, and the sign of `J` decides graze vs clear vs
  hit, with the boundary at a rational point.
* **P2 (critical departure).** P2 certifies the outward crossing with `Delta = S_sec F(0) = 0`,
  equivalently `J_infinity = 0`. This file supplies the exact form of that equality at the limit,
  (5.2), and identifies it with the affine stratum (2.2). It does **not** prove P2 (no rational
  start is decided); it states the interface.
* **P3 (limiting-periapse floor).** P3 certifies `r(t) >= d` for all `t` in the tail with equality
  at the limit periapse `rho_inf = d`. This file gives (5.2) as the exact equation of that equality
  and its affine structure; it consumes P3's floor as an input, not a result.

## 7. What is shown, and what is not

**Shown in symbols for all data (no sorry):**

1. `J = -2 Q(d)`; `J = 0` iff `d` is a turning radius (Proposition 2.1, Corollary 2.2).
2. `Q(d) = eps (d - r_-)(d - r_+)` and the exact separation `|d - r_-| = |J|/(2|eps||d - r_+|)`
   (Proposition 2.3, eq. (2.3)).
3. The isosceles stratum identity (3.1) and the affine form `E = (B - g A)/g^2`, with the
   positive-branch resolution J5.
4. Two exact rational equality points: the pair-invariant graze `(eps, S) = (-2, 4/25)`, `d = 1/10`;
   and the rational `T_d` isosceles start of section 3.2.

**Reduced / open:**

* Membership of a rational start in the parabolic stable set `W`: decidable iff a computable
  separation exists (`CORE-c3-p2`, read). No rational point exhibited; none excluded.
* A rational **excursion** graze (third body far, `R >= S_1`) — the collinear `T_d` point of 3.2 is
  not an excursion.
* The regularising-chart proof that `W` is a genuine stable manifold (needs McGehee/BFM, not read).

**Named `sorry`s:** none. **Float runs:** none.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-analytic-equality-manifolds.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-analytic-equality-manifolds.chem.py
```

Results (this machine, 2026-12-13): the first prints `ok (12 theorems; resting 5 on assumptions)`;
the second prints the same with **no `sorry`**. `ruff check` and `ruff format --check` both pass.
`general_theorem.chem.py` was not touched, so its `--sorries` list is unchanged.
