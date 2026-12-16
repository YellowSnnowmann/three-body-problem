# b6-focus-f-f1-a3: F1 proved on the narrow tower-sign route

Child **F1** of parent **F** of [LEAF_B.md](../../LEAF_B.md): *decide the exact energy sign
and perform certified finite tracking for each exact start*. Independent attempt 3/3.

**Status: proved on the stated narrow scope; `strict_closed = true` for the proof as
written.** There is no `sorry`, no gap left unproved, and no open reduction. The
analytic lemmas are proved by hand below; the algebra is machine-checked in
[b6-focus-f-f1-a3.totum.py](b6-focus-f-f1-a3.totum.py) (17 theorems, no `sorry`, exact
arithmetic only).

The task excludes four things, and none is used: general quantifier elimination (a6); the
tower induction beyond depth 4; transcendental boundary images (a7 H-bd); and (not part of
F1, as [b4-f-foundations-sign-versus-critical-speed](b4-f-foundations-sign-versus-critical-speed.md)
shows) the P2 critical-speed equality `Rdot = v*`. The repository's own closure rule also
asks for an independent second-agent sound check of a new leaf; that check is not this file.
The proof here has no gap; the closure of the node still owes that separate check.

## Sources read, and sources not read

Read for this leaf: the four files named by the attempt —
[b4-x-integration-effective-f1](b4-x-integration-effective-f1.md),
[b4-x-integration-f3-node](b4-x-integration-f3-node.md),
[b4-f-foundations-three-kinds-and-search-joins](b4-f-foundations-three-kinds-and-search-joins.md),
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md);
the F1 siblings
[b4-f-foundations-validated-tracking](b4-f-foundations-validated-tracking.md) and its
program, [b4-x-integration-validated-flow](b4-x-integration-validated-flow.md),
[b4-f-foundations-kepler-table-complete](b4-f-foundations-kepler-table-complete.md),
[b4-f-foundations-sign-versus-critical-speed](b4-f-foundations-sign-versus-critical-speed.md);
[a4-sign-tower](a4-sign-tower.md) and its program; `LEAF_B.md`, `CONTINUE.md`,
`general_theorem.totum.py`, `fact_a_motion_exists.totum.py` (head), the library example
`every_case.totum.py`, and the totum language and every-case specs.

**Not read:** no textbook or paper was read. Every classical analysis fact used below
(Banach fixed point, Picard-Lindelöf, Taylor with integral remainder, the geometric sum — the
discrete Grönwall inequality) is stated and proved here. No float or `Decimal` run is used as
proof; all program numbers are `Fraction` or `int`.

## 0. The exact child

An **exact start** is rational masses `m_i > 0`, rational `G > 0`, rational places
`x_i in Q^3` pairwise distinct, and rational velocities `v_i in Q^3`. Write
`q_ij = |x_i - x_j|^2 in Q_{>0}`, `r_ij = sqrt(q_ij)`, `M = sum m_i`,
`V = (sum m_i v_i)/M`, and

    T = 1/2 sum_i m_i |v_i|^2 - 1/2 M |V|^2,   U = G sum_{i<j} m_i m_j / r_ij,
    E = T - U.

F1 has two halves.

* **(S) Exact sign.** Return `sign E`, and the sign and zero of every scalar the F1/A
  certificate reads, by a finite exact procedure.
* **(T) Certified finite tracking.** For each exact start and each finite horizon `T` on
  which the motion is collision-free, produce a finite exact enclosure of the flow whose
  width tends to 0 with the precision.

The narrow route proves (S) by the a1-free tower sign rule (depth at most 4) and (T) by
exact Euler iterates plus an a priori error bound. The two meet in section 4: `E` is an
exact integral, so the start sign is the sign at every time.

## 1. (S): the energy is a radical sum

**Lemma 1 (Jacobi split).** `T = (1/(2M)) sum_{i<j} m_i m_j |v_i-v_j|^2`.

*Proof.* The Lagrange identity in one direction is
`sum_i m_i (v_i-V)^2 = (1/M) sum_{i<j} m_i m_j (v_i-v_j)^2`; sum it over the three
directions. The identity is machine-checked (`the_frame_kinetic_energy_is_the_pair_sum`),
with no hypothesis beyond the positive masses. QED

**Lemma 2 (radical form).** `E = T + sum_{i<j} c_ij sqrt(q_ij)` with `T in Q` and
`c_ij = -G m_i m_j / q_ij in Q`.

*Proof.* `1/r_ij = sqrt(q_ij)/q_ij` for `q_ij > 0`; multiply by `-G m_i m_j`. The identity
is machine-checked (`one_over_a_distance_is_a_rational_times_its_square_root`). QED

So `E` lies in `Q(sqrt q_12, sqrt q_13, sqrt q_23)`, a multiquadratic field of degree at
most 8. The three square roots need not be independent: dependent radicands are allowed and
are handled below.

## 2. (S): the tower sign rule, and why it needs no a1

A **tower** is a chain `K_0 = Q < K_1 < ... < K_n`; each `K_i` adjoins `s_i = sqrt(z_i)` with
`z_i` an element of `K_{i-1}` of real value `> 0`. An element of `K_i` is a pair `(x, y)` of
elements of `K_{i-1}` with value `x + y s_i`. The pair is a representation of its **value**;
it need not be unique when `z_i` is a square in `K_{i-1}`, and nothing below needs uniqueness.

**Lemma T (tower sign).** For every tower, every element, and every `z_i > 0`, the procedure
below terminates and returns the true sign of the real value, including `0`.

    sg x | sg y | sg(x + y s_i)
    any  |   0  | sg x
      0  |  any | sg y
      +  |   +  | +
      -  |   -  | -
      +  |   -  | sg(x^2 - y^2 z_i)
      -  |   +  | -sg(x^2 - y^2 z_i)

*Proof (induction on the level).* Level 0 is rational; its sign is read exactly. At level
`i`, put `u = x + y s_i` with `s_i > 0`. The first four rows are immediate: `y s_i` has the
sign of `y`; two terms of one sign, or one zero term, give that sign. Row `(+,-)`:
`x > 0 > y`, so `u > 0` iff `x > |y| s_i` iff `x^2 > y^2 z_i` (both sides positive), i.e.
`x^2 - y^2 z_i > 0`; the same equivalence gives `u = 0` and `u < 0`. So `sg u` is the sign
of `x^2 - y^2 z_i`, computed one level down. Row `(-,+)` is the mirror. The recursive call
drops the level by one, so the procedure terminates. QED

**This proof uses no independence theorem.** The pair is a valid value representation
whether or not `s_i` lies in the lower field; the rule only tests real signs. The machine
checks the two polynomial identities behind the value rules (the product rule and the
conjugate/norm identity, in a4's program) and runs the rule on dependent radicands.

**Corollary 3 (exact energy sign).** At every exact start, `sign E` is computed in finitely
many exact rational operations by the depth-3 tower with radicands `1/q_12, 1/q_13, 1/q_23`.
No square-root independence, no quantifier elimination, and no induction beyond depth 3 is
used.

*Proof.* Build `s_ij = sqrt(1/q_ij) = 1/r_ij` in the tower and form
`E = T - G(m_1 m_2 s_12 + m_1 m_3 s_13 + m_2 m_3 s_23)`. Lemma T signs it. QED

The program checks this route against an independent rational-bracket oracle on 400 random
starts and on an exhaustive finite grid; it checks order independence under all six
radicand orders; it checks the dependent-radical exact zero `sqrt 2 + sqrt 8 - 3 sqrt 2 = 0`;
and it checks a rational three-body start with `E = 0` exactly (masses `2,1,2` at `-3,0,3`,
speeds `-1,0,1`, where `T = U = 2`). The oracle is a check, not the proof.

## 3. (S): the certificate scalars and the Kepler joins

Fix the inner pair `{1,2}`. Put `mu = m_1 m_2/(m_1+m_2)`, `k = G m_1 m_2`,
`uu = |v_1-v_2|^2`, `h^2 = |(x_1-x_2) times (v_1-v_2)|^2` (rational), and

    E_in = mu uu/2 - k/r_12,   u_margin = E_in - E,   L_in^2 = mu^2 h^2.

`E_in` is at level 1, `u_margin` at level at most 3, and `L_in^2` is rational. If
`E_in < 0`, put `eps = E_in/mu`, `K = G(m_1+m_2)` (so `K = k/mu`), and

    e^2 = 1 + 2 eps h^2/K^2,   a = -K/(2 eps),   e = sqrt(e^2),
    periapsis = a(1-e),   apoapsis = a(1+e).

**Lemma 5 (the certificate is one tower of depth at most 4).** All the displayed numbers are
elements of one tower of depth at most 4. Every comparison of two of them, or of one with a
rational threshold, is one tower sign, so its sign and its exact zero are decided. The
identities `periapsis + apoapsis = 2a` and `periapsis * apoapsis = a^2(1-e^2)` hold.

*Proof.* `+ - * /` and `sqrt` of nonnegative elements stay in the tower (a4 section 2). In
one tower that adjoins the three start roots first (level 3), `E`, `u_margin`, `eps`, `e^2`
and `a` are all at level at most 3; `e = sqrt(e^2)` adds one level, and `periapsis`,
`apoapsis` are then at level at most 4. So the depth is at most 4. The two identities are
algebra after expanding `e^2 = 1 + 2 eps h^2/K^2`; the
machine checks them as `sign 0` tests on more than 100 bound starts, together with the depth
bound and the thresholds. `e^2 >= 0` is Lemma 6. QED

**Lemma 6 (the Kepler joins, derived).** Let an isolated pair have relative place `r`,
relative velocity `w`, `K = G(m_1+m_2) > 0`, `eps = |w|^2/2 - K/|r|`, and angular momentum
`h = |r times w|`. Then (the standard two-body comparison motion):

1. `r'' = -K r/|r|^3`;
2. `eps` and `h` are constant, and `h^2 = |r|^2|w|^2 - (r dot w)^2`;
3. with `r = |r|`, `(dr/dt)^2 = 2 eps + 2K/r - h^2/r^2`;
4. at an apsis `dr/dt = 0`, so `2 eps r^2 + 2K r - h^2 = 0`; for `eps < 0` the roots are the
   periapsis and apoapsis, with sum `-K/eps = 2a`, `a = -K/(2 eps)`, product
   `-h^2/(2 eps) = a^2(1-e^2)`, and `e^2 = 1 + 2 eps h^2/K^2`;
5. `e^2 >= 0` for real data.

*Proof.* (1) is Newton's law for the pair's relative coordinate. (2) Differentiate
`eps = w dot w/2 - K/|r|` and use (1): the derivative is
`w dot (w' + K r/|r|^3) = 0`; `h = r times w` has derivative `w times w + r times w' = 0`.
The Lagrange identity gives the formula for `h^2`. (3) Decompose `|w|^2 = (dr/dt)^2 + h^2/r^2`
(the across speed is `h/r`). (4) Put `dr/dt = 0` in (3) and multiply by `r^2 > 0`; Vieta and
the definitions give the sum and product. (5) For `eps >= 0`, `e^2 = 1 + 2 eps h^2/K^2 >= 1`.
For `eps < 0`, the quadratic in (4) equals `r^2 (dr/dt)^2 >= 0` at the actual `r`, so its
maximum is at least zero. It is concave, so the maximum is at `r_* = -K/(2 eps)`, with value
`-K^2/(2 eps) - h^2`; hence `K^2 + 2 eps h^2 >= 0`, i.e. `e^2 >= 0`. QED

The program checks the quadratic, the sum/product, and `e^2 >= 0` symbolically for all reals
under the stated hypotheses (`the_apsides_solve_the_radial_quadratic`,
`the_apside_sum_and_product_...`, `the_eccentricity_square_is_nonnegative_...`). Lemma 6 is
about the **osculating** pair: the certificate applies the formulas instantaneously, and no
claim is made that the actual three-body inner pair follows that Kepler motion. That would be
false with the third body present.

Together, Corollary 3 and Lemma 5 decide the exact sign half (S) of F1.

## 4. (T): certified finite tracking

### 4.1 The lifted polynomial field

Adjoin `rho_ij = 1/r_ij`. The lifted state is `Y = (x_i, v_i, rho_ij)`. It obeys

    x_i' = v_i,
    v_i' = - sum_{j != i} G m_j rho_ij^3 (x_i - x_j),
    rho_ij' = - rho_ij^3 (x_i - x_j) dot (v_i - v_j).

*Derivation of the third line.* With `q = x_i - x_j`, `u = v_i - v_j`, `r = |q|`,
`r' = (q dot u)/r`, so `rho' = -rho^2 r' = -rho^3 (q dot u)`, using `rho r = 1`. The algebra
is machine-checked (`the_inverse_radius_obeys_the_polynomial_rate`). The first two lines are
Newton's law with `1/r^3 = rho^3`. So `F` is a polynomial in `Y` with rational coefficients.
The projection of a solution with `rho = 1/r > 0` solves the three-body equations, and the
lift of a collision-free motion solves the polynomial system.

### 4.2 An explicit box, and the constants

Suppose the motion exists on `[0,T]` with all gaps at least `d > 0`, rational. Let
`A = G sum_{i<j} m_i m_j / d^2`. For each `i`, `m_i(M-m_i) = sum_{j != i} m_i m_j` is at
most `sum_{i<j} m_i m_j`, so `A` bounds the acceleration of every body. On `[0,T]`

    |v_i(t)| <= |v_i(0)| + A T,
    |x_i(t) - x_i(0)| <= |v_i(0)| T + A T^2/2.

Hence every `r_ij(t)` lies between `d` and a rational `R` (the largest possible distance from
the triangle inequality), so `rho_ij(t)` lies in `[1/R, 1/d]`. Enlarge these rational
intervals by a rational margin to a box `K` containing a `delta`-neighbourhood of the true
lifted orbit, with `delta > 0`. On the compact `K`, the polynomial `F` and its derivative are
bounded by explicit rationals `Fmax` and `L` (coefficient bounds times the interval
endpoints). The true lifted orbit is `C^2`: `Y' = F(Y)` with `F` a polynomial, so
`Y'' = DF(Y) F(Y)` is continuous, and `|Y''| <= Fmax L` on `K`.

### 4.3 Existence

**Lemma 7 (Picard-Lindelöf for a Lipschitz field).** Let `F` be Lipschitz on an open set
containing a closed ball `B(y_0, r)`, with constants `Fmax` and `L`. Then there is `h_0 > 0`
and a unique solution `Y: [0,h_0] -> B(y_0,r)` of `Y' = F(Y)`, `Y(0)=y_0`.

*Proof.* Let `0 < h <= min(r/(2Fmax), 1/(2L))` (if `L=0`, any small `h`). On
`X = C([0,h], B(y_0,r))` with the sup norm, define
`(Phi Y)(t) = y_0 + integral_0^t F(Y(s)) ds`. `X` is complete: a uniform limit of continuous
functions is continuous, and the closed ball is closed. `Phi` maps `X` into `X`, since
`|Phi Y - y_0| <= Fmax h <= r/2`. It is a contraction, since
`|Phi Y - Phi Z| <= L h |Y-Z| <= |Y-Z|/2`. The Banach fixed point theorem (the geometric
series `sum ||Phi^{n+1}Y_0 - Phi^n Y_0||` converges; its limit is fixed; two fixed points are
at distance at most half their distance, hence equal) gives a unique fixed point, which is
`C^1` and solves the equation. QED

Lemma 7 is local. The child (T) is stated for a horizon `[0,T]` on which the motion is
defined and collision-free, as section 0 fixes. That the motion reaches such a `T` is prior
to this leaf: short-time existence is `fact_a_motion_exists`, and the passage to the maximal
interval is not re-proved here, and no certificate below depends on it. Given such a `T`,
the floor `d` of Theorem 9 is automatic: the gap function is continuous and positive on the
compact `[0,T]`, so it has a positive minimum `d_T`; take any rational `d < d_T`.

### 4.4 Euler iterates and the error bound

Take `M` steps of size `h = T/M`. Put `Y_0 = Y(0)` (an exact tower point: the places and
velocities are rational and `rho_ij(0) = sqrt(1/q_ij)` is in the depth-3 tower) and
`Y_{k+1} = Y_k + h F(Y_k)`. Because `F` is polynomial with rational coefficients, every
`Y_k` is again in the same tower: no new square root is taken after the start.

**Lemma 8 (Euler error).** While `Y_k` and `Y(t_k)` lie in `K`,
`e_k = |Y_k - Y(t_k)|` obeys `e_0 = 0` and
`e_{k+1} <= (1+hL) e_k + (L Fmax/2) h^2`. Hence

    e_M <= B(h) := (Fmax/2) h ((1+hL)^M - 1),

and `B(h) -> 0` as `h -> 0`.

*Proof.* Taylor's theorem with integral remainder for the `C^2` curve `Y` — the fundamental
theorem of calculus and one integration by parts — gives
`Y(t_{k+1}) = Y(t_k) + h F(Y(t_k)) + R_k`, `|R_k| <= (h^2/2) sup |Y''| <= (L Fmax/2) h^2`.
Subtract the Euler line and take norms:
`e_{k+1} <= |Y(t_k)-Y_k| + h |F(Y(t_k))-F(Y_k)| + |R_k| <= (1+hL)e_k + (L Fmax/2)h^2`.
Unroll with `e_0=0`: `e_M <= c h^2 sum_{j<M}(1+hL)^j = c h^2 ((1+hL)^M-1)/(hL)`, with
`c = L Fmax/2`, which is the displayed `B(h)`. Since `(1+hL)^M <= exp(LT)` and `h -> 0`,
`B(h) <= (Fmax/2) h (exp(LT)-1) -> 0`. QED

The geometric closed form is machine-checked (`the_euler_error_recursion_has_the_geometric_bound`),
and the bound is checked exactly on a real polynomial flow (`the_euler_enclosure_is_exact_and_shrinks_on_a_linear_flow`:
`y'=y`, the rational Taylor bracket of `e^{1/2}`, and `B` below `1/10` at `M=64`).

### 4.5 The bootstrap, and the certificate

Choose `h` so small that `B(h) < delta`. Let `k*` be the first index with `Y_{k*} not in K`.
For `k <= k*` the estimate of Lemma 8 holds, so `e_k <= B(h) < delta`. But `Y(t_k)` is at
distance at least `delta` from the complement of `K`, so `Y_k` is in `K`; this contradicts the
definition of `k*`. Hence no exit, and the estimate holds to `M`.

**Theorem 9 (certified finite tracking).** Let `x` be an exact start, `T > 0`, and suppose
the motion on `[0,T]` has all gaps at least `d > 0`. For every rational `epsilon > 0` there is
a finite exact certificate: tower points `Y_0, ..., Y_M` and a rational radius
`rho = B(h) < epsilon` with `|y(t_k) - Y_k| <= rho` at every grid time `t_k = k T/M` (in
particular at `t_M = T`), and the same certificate proves all gaps at least `d/2` on `[0,T]`.
The certificate is effective from `(m_i, G, x_i, v_i, T, d, epsilon)`.

*Proof.* Take `h` with `B(h) < min(epsilon, d/4)`. Lemma 8 and the bootstrap give
`|y(t_k)-Y_k| <= rho < epsilon` for every `k`, in particular `|y(T)-Y_M| <= rho`. At each `k`, `|Y_k - Y(t_k)| <= rho`; the true gap is at
least `d`, so the gap at `Y_k` is at least `d - 2 rho > d/2`. The verifier recomputes `Y_M`
exactly in the tower, evaluates the rational number `rho` from `h, L, Fmax`, and checks the
rational inequalities `rho < epsilon` and the tower signs `|x_i(Y_k)-x_j(Y_k)|^2 > (d/2)^2`.
All are finite exact checks. QED

The constants `A, R, L, Fmax, delta` are rational functions of the data, `T` and `d`; the
only algebraic input is the start value `rho_ij(0) = sqrt(1/q_ij)`, which the tower holds
exactly. This is the narrow finite-tracking route: it does not use the preconditioned Lohner
recursion or the wrapping-effect analysis of
[b4-x-integration-validated-flow](b4-x-integration-validated-flow.md). Those are one way to
control a propagated interval box at fixed step; the Euler point-plus-error enclosure here
converges by taking the step to zero with exact arithmetic. The earlier leaf's claim that a
plain interval box never converges is about its fixed-step interval recursion, not about this
route.

**Relation to the earlier kernel.** K1 and K2 (a verified step and chain are sound) are
replaced here by the explicit Euler estimate of Lemma 8, which is proved rather than
assumed. K3 and K4 (the preconditioned width recursion and finite-horizon existence) are not
needed on this route. K5 (cost) is the elementary count `M` evaluations of a polynomial. The
analytic inputs J1-J5 listed by
[b4-f-foundations-validated-tracking](b4-f-foundations-validated-tracking.md) are replaced by
proofs here: Picard-Lindelöf is Lemma 7, the `C^2` bound is 4.2, and Taylor with integral
remainder is quoted from the fundamental theorem of calculus and one integration by parts in
Lemma 8.

**Scope of the horizon.** F1's finite tracking is the statement `(E)`: for each exact start
and each finite horizon on which the motion is collision-free. The literal "every start,
every horizon" is false past a collision: at the collapsing homothetic start of
[b4-f-foundations-f3-clearance-of-parabolic-orbits](b4-f-foundations-f3-clearance-of-parabolic-orbits.md)
section 4 the motion hits at `t = 40/3`, and the correct output there is a hit witness, which
is F2's job. Deciding, from the exact data, whether a requested horizon is collision-free (the
first-hit question) is T2/T3, not F1. Theorem 9 is exactly the `(E)` statement, and it is
proved for every collision-free horizon.

## 5. The enclosure interface

**Theorem 10 (interface).** (i) `E` is an exact integral of the lifted flow:
`dE/dt = 0`. (ii) Let `B_T = {Y : |Y-p| <= rho}` be the tracking box at time `T`. For a
scalar `phi` with Lipschitz constant `Lambda` on `B_T`, `|phi(y(T)) - phi(p)| <= Lambda rho`.
If `|phi(p)| > Lambda rho`, then `sign phi(y(T)) = sign phi(p)` is a finite exact decision. If
`phi(y(T)) = 0`, no positive-width box decides it; that is exactly the excluded transcendental
boundary image. (iii) For F1's child, `phi` is `E` or a start scalar, so the boundary case
does not arise: `E` is decided exactly at the start and conserved, and the certificate scalars
are decided exactly at the start by the tower.

*Proof.* (i) `E = T - U` with `T = 1/2 sum m_i |v_i - V|^2`. Momentum is conserved, so
`V` is constant and `sum m_i a_i = 0`; hence `dT/dt = sum m_i v_i dot a_i`. Then
`dT/dt = -G sum_{i<j} m_i m_j (v_i-v_j) dot (x_i-x_j)/r_ij^3`,
and `dU/dt = -G sum_{i<j} m_i m_j (x_i-x_j) dot (v_i-v_j)/r_ij^3`, so `dE/dt = 0`. The same
identity is machine-checked with the library gravity (`the_energy_of_the_three_bodies_is_kept`).
(ii) is the mean value inequality for the Lipschitz `phi` on the box. (iii) is the
definition of the F1 read set: the energy and the certificate scalars of sections 1-3. QED

The program checks the scalar form of (ii): `a_strict_margin_beats_the_enclosure_width` and
`an_enclosure_around_an_exact_zero_straddles_it`. So the exact-sign route and the finite
tracking meet without a boundary decision.

## 6. What is proved, and what is not

**Proved.** (S) The exact sign and exact zero of `E` (Corollary 3) and of the certificate
scalars (Lemma 5), a1-free, at depth at most 4, with the Kepler joins derived (Lemma 6).
(T) Certified finite tracking for every exact start and every collision-free finite horizon
(Theorem 9), with an explicit rational enclosure and error bound. (Interface) Conservation of
`E` and the strict-sign enclosure rule (Theorem 10).

**Hand joins (each proved above; none machine-checked).** Lemma T's induction (section 2);
the derivation of the radial equation and Vieta in Lemma 6 (the identities themselves are
machine-checked); Picard-Lindelöf (Lemma 7); the `C^2` bound and the Euler estimate
(Lemma 8); the bootstrap (section 4.5); the conservation derivative and the Lipschitz step of
Theorem 10 (the scalar facts are machine-checked). The only quoted standard facts are the
fundamental theorem of calculus and one integration by parts, both used in a single line in
Lemma 8; every other analytic step is derived. These are proofs, not joins made by reading.

**Not used, and not needed for F1.** General quantifier elimination (a6); the tower
induction beyond depth 4; transcendental boundary images (a7 H-bd); the P2 equality
`Rdot = v*`; the preconditioned Lohner recursion. None is weakened or dropped from the parent;
each is outside the child's stated scope.

**Not claimed.** That this leaf has had its independent second-agent sound check. That the
full parent F or the general theorem is closed. That a rational start is decided for P2 or
for any clearance verdict (those are F2, F3 and P2).

## 7. Checks run

```sh
uv run totum three_bodies/leaves/b6-focus-f-f1-a3.totum.py
uv run totum --sorries three_bodies/leaves/b6-focus-f-f1-a3.totum.py
uv run ruff check three_bodies/leaves/b6-focus-f-f1-a3.totum.py
uv run ruff format --check three_bodies/leaves/b6-focus-f-f1-a3.totum.py
```

Results:

```
energy tower vs oracle: -1 -1
three_bodies/leaves/b6-focus-f-f1-a3.totum.py: ok (17 theorems; resting 9 on assumptions)
```

`--sorries` lists **no** `to show:` entry; the program has no `sorry`. The 9 "resting on
assumptions" are the `given` hypotheses of the conditional theorems (the energy conservation
theorem's three gap strictness hypotheses, and the symbolic `given` relations of the tower,
Kepler and enclosure theorems); `--evidence` names them. `ruff check` (All checks passed) and
`ruff format --check` (already formatted) pass. No float or `Decimal` is used.
