# b4-r-return-omega-limit-tail: H_I proved, and the (c') dichotomy

Serves nodes R and M0 of `LEAF_B.md`. Covers residual **r-return-r19** ("omega-limit
H_I"), which is all of section 6 of
[s2-compact-tail-omega-limit](s2-compact-tail-omega-limit.md). Kind: new math.
Program: [b4-r-return-omega-limit-tail.chem.py](b4-r-return-omega-limit-tail.chem.py).

**Status: reduced.** Two of the residual's four pieces are settled:

1. **H_I is proved** (Theorem 2) by a route that uses **no** Sundman strong theorem and **no**
   regularisation: the box bound `R <= S1` bounds `I_max`, and Lemma 2 of
   [m0-tail-spin-floor](m0-tail-spin-floor.md) then gives a uniform floor `inf I >= iota_* > 0`.
   This closes the `sorry` `inertia_stays_away_from_zero` of the s2 leaf and the
   `total_collision_needs_zero_angular_momentum` of the sibling
   [b4-r-return-regularized-omega-limit](b4-r-return-regularized-omega-limit.md).
2. **A new exact identity — the pair/outer energy anti-correlation — and the `(c')` dichotomy
   it forces** (Lemma 4.3, Theorem 4.4): under `(c')` the nearest pair's collapse is exactly
   compensated by the third body's outer energy, so `(c')` either is an **eccentric pair**
   (`e_n -> 1`, bounded pair energy) or drives the third body's **outer speed to infinity**.

What stays open is the same single object the whole repo knows: `(c')` = the all-time spin
floor on the tail = hard core **c5**. The regularised-space facts and the regularised measure
stay quoted; section 6 shows they are needed in the narrowest possible way. `strict_closed` is
**false**.

## 0. Sources, and what is joined by reading

Read in this pass: `s2-compact-tail-omega-limit.md` (all), `m0-tail-spin-floor.md` (all,
especially Lemma S and its proof), `CORE-c5-s2tail.md` (all), `m0-pair-floor-from-spin.md`
(all), `b4-r-return-pair-energy-sign-and-analyticity.md` (all: the Jacobi split J1), `LEAF_B.md`,
`CONTINUE.md`, `b4-r-return-regularized-omega-limit.md` (all, the direct sibling),
`b4-r-return-spin-floor-nb.md` (all).

Quoted, **not read**: Sundman 1912 (total collision needs `L = 0`, and its strong form);
Levi-Civita and KS regularisation of binary collision and the manifold structure of the
regularised space; McGehee compactification; Painleve; Liouville's theorem; Poincare recurrence;
the standard omega-limit facts. Nothing rests on these beyond the two named `sorry`s.

Joins made by reading (no program checks them):

- **J1.** Sections 1-6 are hand proof. The program checks the scalar algebra of Theorem 2
  (Lemmas 1 and 2), the descent identity, the closing inequality, the cap arithmetic, the
  boundedness inequality, the Jacobi anti-correlation, the speed-divergence inequality, the
  angular-momentum split and the stability counterexample.
- **J2.** In Lemma 2 the vector step is `|L|^2 + (I'/2)^2 <= 2 I T`: the vectors
  `(x_i x v_i, x_i . v_i)` in `R^4` have norm `|x_i||v_i|` (Lagrange identity
  `|x x v|^2 + (x.v)^2 = |x|^2|v|^2`), Minkowski bounds the norm of the sum by the sum of norms,
  and weighted Cauchy-Schwarz bounds `sum m_i |x_i||v_i|` by `sqrt(I * 2T)`. The program checks
  the planar scalar identity; the 3D form is standard.
- **J3.** The integral of the descent estimate in Lemma 2 step 3: `d(sqrt I) = I'/(2 sqrt I) dt`,
  so the integral of `|I'|/sqrt I` over a descent is `2(sqrt I(sigma) - sqrt I(t))`. Checked at
  the differential edge.
- **J4.** The case split of Lemma 2 step 4, and the fact `sigma` is a critical point of `I`
  (`I'(sigma) = 0`): a hand join; the two closing inequalities are checked at exact samples.
- **J5 (Jacobi split).** `E = mu eps + (1/2) mu3 |V|^2 - m_k(m_i/r_ik + m_j/r_jk)`, with `mu =
  m_i m_j/(m_i+m_j)`, `mu3 = (m_i+m_j) m_k / M`, `V = rho'`, `rho = x_k - X` the
  third body relative to the pair centre `X`. Standard; derived in
  [b4-r-return-pair-energy-sign-and-analyticity](b4-r-return-pair-energy-sign-and-analyticity.md)
  J1 (read); the program checks the rearrangement `eps_out = E - mu eps`.
- **J6 (angular-momentum split).** `L = mu3 (rho x rho') + mu (q x u)`. Hand, from the Jacobi
  coordinates; the program checks the reverse triangle inequality on samples.
- **J7.** The compactness of `K = {I >= iota_*, R <= S1, E = E0}` inside the regularised space
  `X` is a hand join (section 3); it uses the `sorry` of section 6.
- **J8.** The Kepler bridge of Theorem 4.4 case (II) (an outer body with positive outer energy
  escapes; used only in the remark, not in the theorem).

No float run is used. No number in this leaf is a guess.

## 1. Setting and the two questions

`G = 1`, masses `m_i > 0`, `M = m1 + m2 + m3`, centre of mass at rest. `T` kinetic energy,
`U = sum_{i<j} m_i m_j / r_ij`, `E = T - U < 0`, `W = -E > 0`; `L` the angular momentum,
`ell = |L| > 0`; `I = sum m_i |x_i|^2`; `R = max_{i<j} r_ij`, `g = min_{i<j} r_ij`.

**Standing hypotheses (S).** Exact rational start; `E < 0`; `L != 0`; bounded, `R(t) <= S1` for
all `t >= 0` (no exit); collision-free, `g(t) > 0` for all `t >= 0` (no hit).

> **H_I.** `inf_{t>=0} I(t) > 0` under (S).
>
> **(c').** There is an orbit satisfying (S) with `liminf_t g(t) = 0`, or there is none.

Section 2 proves H_I, unconditionally within (S). Section 3 turns it into compactness of the
omega-limit set `Omega`. Section 4 shows `(c')` is the failure of the all-time spin floor (hard
core c5) and states the new dichotomy. Section 5 resolves the "stability of `Omega`"
sub-question. Section 6 isolates the regularised inputs.

## 2. H_I is proved: a uniform inertia floor

### Lemma 1 (bounded radius bounds I)

Under (S), `I(t) <= C := M S1^2` for every `t`.

Proof. Centre of mass at the origin, so `x_i = (1/M) sum_j m_j (x_i - x_j)`, hence `|x_i| <=
(1/M) sum_j m_j |x_i - x_j| <= R <= S1`. Then `I = sum_i m_i |x_i|^2 <= sum_i m_i S1^2 = M S1^2`.
QED (program: `bounded_radius_bounds_the_inertia`, the weighted-sum inequality; `|x_i| <= R` is
a hand join from the centre-of-mass formula).

### Lemma 2 (uniform inertia floor; `m0` Lemma S with a uniform cap)

Let the flow be collision-free on `[0, t1]`, `W > 0`, `ell > 0`. Put `I_max = max_{[0,t1]} I` and

    iota_0 = ( 4 ell^2 / ( (I'(0)^2 + 4 ell^2)/sqrt(I(0)) + 8 W sqrt(I(0)) ) )^2   if I'(0) <= 0,
    iota_0 = +infinity                                                             otherwise,
    iota(I_max) = min{ I(0), ell^2/(4W), ell^4/(4 W^2 I_max), iota_0 }.

Then `I(t) >= iota(I_max)` for every `t` in `[0, t1]`.

Proof. `I'' = 4T - 2U = 2T - 2W` (Lagrange-Jacobi, program
`inertia_second_derivative_is_two_T_minus_two_W`), so `I I'' = I(2T - 2W)`.

*1 (Sundman slack).* `ell^2 + I'^2/4 <= 2 I T` (J2). Hence

    I I'' >= ell^2 + I'^2/4 - 2 W I.                                            (2.1)

*2 (uniform convexity below the threshold).* If `I < ell^2/(4W)` then dividing (2.1) by `I > 0`
and dropping `I'^2/(4I) >= 0` gives `I'' >= ell^2/I - 2W > ell^2/I - ell^2/(2I) = ell^2/(2I) > 0`.
So on `{I <= ell^2/(4W)}` the function `I` is uniformly strictly convex (program
`convex_I_below_the_spin_threshold`).

*3 (a monotone quantity on a descent).* On an interval where `I' < 0`, put
`G = (I'^2 + 4 ell^2) I^{-1/2}`. From (2.1) at its edge, the `ell^2` and `I'^2` terms cancel:
`G' <= 4 W |I'| I^{-1/2}` (program `the_descent_identity_holds_at_exact_samples`). Integrating
over `[sigma, t]` with `I' < 0` there (J3),

    G(t) <= G(sigma) + 8 W ( sqrt(I(sigma)) - sqrt(I(t)) ).                     (2.2)

Also `G >= 4 ell^2 / sqrt(I)` always, since `I'^2 >= 0`.

*4 (the running minimum).* Fix `t in [0, t1]`. Let `t_m` be the **least** time in `[0,t]` at
which `I` is smallest (it exists, `I` continuous), so `I(t) >= I(t_m)` and `I(s) > I(t_m)` for
`s < t_m` close enough (first minimum).

- If `t_m = 0` or `I(t_m) >= ell^2/(4W)`: `I(t) >= min{I(0), ell^2/(4W)}`.
- Else `I(t_m) < ell^2/(4W)` and `t_m > 0`. By step 2, `I'' >= ell^2/(2I) > 0` in a neighbourhood
  of `t_m`, so `I'` is strictly increasing there; `t_m` being the first minimum gives `I'(t_m) <= 0`,
  and `I'` cannot vanish on an interval (`I'' > 0`), so `I' < 0` just before `t_m`. Let
  `sigma = sup{ s < t_m : I'(s) >= 0 }` (`sigma = 0` if this set is empty). Then `I' < 0` on
  `(sigma, t_m)` and `I(sigma) > I(t_m)`. If `sigma > 0` then `I'(sigma) = 0` (J4), so
  `G(sigma) = 4 ell^2 / a` with `a = sqrt(I(sigma))`; and `G >= 4 ell^2 / b` with
  `b = sqrt(I(t_m)) < a`. Applying (2.2) on `[sigma, t_m]` and letting `t -> t_m`:

      4 ell^2 / b <= G(t_m) <= 4 ell^2 / a + 8 W (a - b),

  so `4 ell^2 (a-b)/(ab) <= 8 W (a-b)`, hence `ell^2 <= 2 W a b`, hence
  `I(t_m) = b^2 >= ell^4/(4 W^2 I(sigma)) >= ell^4/(4 W^2 I_max)` (program
  `the_closing_inequality_gives_the_floor_term`). If `sigma = 0` then `I'(0) <= 0` and (2.2) on
  `[0, t_m]` gives `4 ell^2 / b <= G(0) + 8 W sqrt(I(0))`, hence `I(t_m) = b^2 >= iota_0`.

  In both sub-cases `I(t_m) >= min{ell^4/(4 W^2 I_max), iota_0}`, so with the first case
  `I(t) >= iota(I_max)`. QED

(Section 2 of the s2 leaf used the same Lemma S but left `I_max` uncontrolled; here Lemma 1
controls it. Two wording lapses of the earlier draft are fixed: `G(t_m) = 4 ell^2/b` is the
inequality `G(t_m) >= 4 ell^2/b` used between the upper bound (2.2) and this lower bound; and the
`sigma = 0` sub-case needs `I'(0) <= 0`, which the formula's `I'(0)^2` already handles.)

### Theorem 2 (H_I)

Under (S), `inf_{t>=0} I(t) >= iota_* > 0`, where `C = M S1^2` and

    iota_* = min{ I(0), ell^2/(4W), ell^4/(4 W^2 C), iota_0 } > 0.

Proof. Fix `t >= 0` and apply Lemma 2 with `t1 = t`. By Lemma 1, `I_max <= C`, so
`ell^4/(4 W^2 I_max) >= ell^4/(4 W^2 C)`; replacing one argument of the min by a larger value
can only increase the min, so `iota(I_max) >= iota_*` (program
`a_larger_inertia_cap_gives_a_smaller_floor`, `a_uniform_cap_keeps_a_uniform_floor_at_samples`).
Thus `I(t) >= iota(I_max) >= iota_*`. `iota_*` is a min of four positive numbers (`I(0) > 0`,
`ell > 0`, `W > 0`, `C > 0`, `iota_0 > 0`; program `the_four_term_minimum_is_positive_at_samples`),
hence positive. As `t` was arbitrary, `inf I >= iota_*`. QED

This uses only Newtonian mechanics, energy and angular-momentum conservation, and the box bound
`R <= S1`. It needs no Sundman strong theorem and no regularisation. It **supersedes** the s2
leaf's section 3 ("H_I is not proved") and the sibling
[b4-r-return-regularized-omega-limit](b4-r-return-regularized-omega-limit.md)'s quoted
`total_collision_needs_zero_angular_momentum`: the entry-speed route those leaves tried fails
because `|I'|` at entry is unbounded, but Lemma 2 never uses the entry speed — its floor is
controlled by `I_max`, and `I_max` is bounded by the box.

## 3. The omega-limit set is compact and invariant (given H_I)

Let `X` be the phase space regularised at each binary collision, `Z` the binary-collision
submanifold, `phi_s` the regularised flow (section 6, `sorry`). Let `Omega` be the omega-limit set
of the orbit in `X`, and `K = { I >= iota_*, R <= S1, E = E0 }`.

**Theorem 3.** Under (S), the orbit lies in `K` for all `s`, and `K` is compact in `X`.
Consequently `Omega` is nonempty, compact, invariant under `phi_s`, and `dist(x(t), Omega) -> 0`.

Proof. Lemma 1 gives `R <= S1` and Theorem 2 gives `I >= iota_*`, and `E = E0` is conserved, so
the orbit lies in `K`. Positions are bounded; `I >= iota_*` excludes triple collision (all
`r_ij -> 0` forces `I -> 0`); on the closure the regularised velocities are bounded (the content
of the regularisation) — the hand join J7. So `K` is closed and bounded, hence compact in `X`.
The omega-limit facts for a flow in a compact metric space give the rest (J1, textbook):
`Omega = inter_{t} cls{ x(s) : s >= t }` is nonempty, compact, invariant, and
`dist(x(t), Omega) -> 0`. QED

This discharges Propositions 1 and 2 of the s2 leaf **given Theorem 2** (now proved): H_I makes
`Omega` compact and invariant and excludes asymptotic triple collision. Without H_I one would
need the McGehee regularisation at triple collision; with H_I it is not needed.

## 4. `(c')` is the spin floor, and a new dichotomy

### Theorem 4 (the leaf's (c))

`Omega` meets `Z` iff `liminf_t g(t) = 0`.

Proof. (`<=`) If `g(t_n) -> 0`, compactness of `K` (Theorem 3) gives a subsequence
`x(t_{n_k}) -> p in Omega`, and `g` continuous with `g(t_{n_k}) -> 0` gives `g(p) = 0`, so
`p in Z`. (`=>`) If `p in Omega cap Z`, then `p = lim x(t_n)` and `g` continuous gives
`g(t_n) -> 0`. QED

So `(c')` is exactly: *does some orbit under (S) have an omega-limit set meeting `Z`?*

### Corollary 4.2 (the nearest pair's spin vanishes)

Under (S) and H_I, if `g(t_n) -> 0` along `t_n -> infinity`, then for the nearest pair `{i,j}` the
specific spin `s_ij = q x u` satisfies `|s_ij(t_n)| -> 0` along a subsequence.

Proof. Fix the pair to be `{1,2}` along a subsequence. From the Lagrange identity
`I = (1/M)(m1 m2 r^2 + m1 m3 r_13^2 + m2 m3 r_23^2)` and H_I (`I >= iota_*`) we get
`m1 m3 r_13^2 + m2 m3 r_23^2 >= M iota_* - m1 m2 r^2`, so
`max(r_13, r_23) >= sqrt(M iota_*/(2(m1 m3 + m2 m3))) =: rho > 0` once `r = r_12` is small, and
`|r_13 - r_23| <= r -> 0` gives both `>= rho/2`. Then `U = m1m2/r + O(1)` and `T = E + U`, so
`|u|^2 <= 2kappa/r + O(1)` with `kappa = m1+m2`; by the Lagrange identity `|s|^2 <= r^2|u|^2 <=
2kappa r + O(r^2) -> 0`. QED

So the *all-time spin floor* `|s(t)| >= sigma_0 > 0` on the tail rules `(c')` out, and conversely
`(c')` is the failure of that floor: exactly hard core **c5** (`CONTINUE.md`), the sorry
`spin_floor_for_all_time` of `CORE-c5-s2tail.md`, `the_open_core` of `m0-tail-spin-floor`. That
much is the reduction the earlier draft already reached; it is not the new content of this leaf.

### Lemma 4.3 (pair/outer energy anti-correlation — new)

For a pair `{i,j}` with third body `k`, with `mu = m_i m_j/kappa`, `kappa = m_i+m_j`,
`mu3 = kappa m_k/M`, `rho = x_k - X` (`X` the pair centre), `V = rho'`, and the pair's specific
energy `eps = |u|^2/2 - kappa/r`, the Jacobi split (J5) is exact:

    E = mu eps + eps_out,   eps_out := (1/2) mu3 |V|^2 - m_k (m_i/r_ik + m_j/r_jk).

Hence `eps_out = E - mu eps` **exactly**: the pair's energy and the third body's outer energy are
perfectly anti-correlated along the whole orbit (program `the_pair_and_outer_energies_sum_to_E`).
Because `(1/2) mu3 |V|^2 = eps_out + m_k(m_i/r_ik + m_j/r_jk)` and the added potential term is
strictly positive, a deep pair (`mu eps` very negative, so `eps_out` very positive) forces
`(1/2) mu3 |V|^2 >= eps_out` large.

### Theorem 4.4 (the (c') dichotomy — new)

Under (S) and (c'), let `t_n -> infinity` be encounter times with `r_n = g(t_n) -> 0` for the
nearest pair `{i,j}` (fixed along a subsequence; finitely many pairs), third body `k`, and
`eps_n = eps(t_n)` the pair's specific energy there. Then exactly one branch is taken:

- **(I) bounded pair energy.** If `liminf_n eps_n > -infinity`, then `eps_n` stays bounded below,
  so `eps_n >= -K` for some `K < infinity`. If in addition the pair is **bound** at the encounters
  (`eps_n < 0`, the case for a pair that recurs as a binary), its osculating semi-major axis is
  `a_n = -kappa/(2 eps_n) >= kappa/(2K) > 0`; the periapsis `a_n(1 - e_n)` is at most the current
  gap `r_n -> 0`, so the eccentricity `e_n -> 1`. (A single unbound flyby, `eps_n >= 0`, is a one-off
  and is not part of a recurring encounter family.)
- **(II) contracting pair.** If `liminf_n eps_n = -infinity`, then on a subsequence
  `(1/2) mu3 |V(t_n)|^2 -> +infinity`, i.e. the third body's **outer speed `|V(t_n)| -> +infinity`**;
  at the same time `|L_out| -> ell`, so the outer **transverse** speed has
  `limsup_n |V_perp(t_n)| <= ell/(mu3 rho_min)` (not a finite-`n` bound, since `|L_out|` may exceed
  `ell` by `mu|s|` at finite `n`).

Proof. (I) is as stated above (bounded `eps < 0` gives `a >= kappa/(2K)`). (II) By Lemma 4.3
`E = mu eps + eps_out`, so `eps -> -infinity` gives `eps_out -> +infinity`; then
`(1/2) mu3 |V|^2 = eps_out + m_k(m_i/r_ik + m_j/r_jk) >= eps_out -> +infinity` (the added term is
positive), so `|V(t_n)| -> +infinity` (program `a_deep_pair_energy_forces_a_fast_outer_body`,
`a_smaller_pair_gap_makes_the_outer_body_faster`). Let `rho_min > 0` be a common lower bound for
the pair-to-third-body distance `rho = |x_k - X|` at the encounters: from `I = mu r^2 + mu3 rho^2
>= iota_*` and `r = r_n -> 0` we get `rho >= sqrt(iota_*/mu3) (1 + o(1))`. The angular-momentum
split `L = mu3 (rho x V) + mu (q x u)` (J6) with
`|mu (q x u)| = mu|s| -> 0`
(Corollary 4.2) gives `|L_out| = mu3|rho x V| -> ell` (program `the_pair_share_of_angular_momentum`);
and `|L_out| = mu3 rho |V_perp| -> ell` with `rho >= rho_min` gives `limsup |V_perp| <= ell/(mu3 rho_min)` (program
`bounded_outer_angular_momentum_bounds_the_transverse_speed`). QED

**What the dichotomy says and does not say.** It is an exact, exhaustive split of `(c')` into an
"eccentric-pair" branch (bounded pair energy) and a "contracting-pair" branch (pair energy
diverging, compensated exactly by the third body's outer kinetic energy). It corrects the
tempting slogan "`(c')` is only the spin floor": the two branches are dynamically different, and
the contracting branch is **not** a bounded hierarchical state — the outer body is instantaneously
unbound there. It does **not** decide `(c')`: in branch (II) the outer energy `eps_out` is
unbounded above, so no outer-Kepler bound applies; whether the outer body then really escapes
(which would contradict `R <= S1` and rule branch (II) out) is the **Kepler bridge** J8, not
proved here (the outer problem is perturbed, and `eps_out` is not conserved). In branch (I) the
question is exactly whether `e_n -> 1` can recur, i.e. the spin floor again. So the dichotomy
sharpens the obstruction but is not a closure.

> **`(c')` is a named `sorry`** (`existence_for_c_prime`). It is an open existence question
> equivalent to hard core c5, not a step of a proof. It is **not** needed for the compactness
> part of M0 (Theorem 3); it is needed only for the all-time *gap* floor `g >= d`.

## 5. "Stability of Omega" is the wrong object

The residual lists "stability of `Omega` (a forward-invariant set around `Omega`)". The naive
reading of Theorem 3 — "`Omega` compact and invariant and `dist(x(t), Omega) -> 0`, so the orbit is
eventually trapped near a safe `Omega`" — is **false**, and no stability of `Omega` is needed or
available.

**Counterexample 5.1 (exact).** On the line take `x' = x^2`. The point `0` is a compact invariant
fixed set and the orbit `x(t) = x0/(1 - x0 t)` with `x0 < 0` has `Omega = {0}` and `x(t) -> 0`,
yet `0` is not stable: for every `eps > 0` the start `x0 = eps/2 > 0` leaves every bounded set at
the finite time `2/eps` (program `the_squared_flow_zero_is_not_stable_when_x0_is_positive`,
`the_squared_flow_zero_is_reached_from_below`). So convergence to a compact invariant set does not
give confinement near it.

**Replacement.** The finite data that can carry the all-time floor is a closed forward-invariant
set `N` with `phi_t(N) subset N` for `t >= 0` and `N subset {g >= d}`, containing the state at
some `t0` (Theorem B of `s2-compact-tail-omega-limit`, restated; `m0-tail-spin-floor` Theorems A,
B). A robust (open-box) certificate forces `N` to be the closure of an open set, invariant in
both time directions, hence to have a safe past (Corollary R1 of the s2 leaf); and no strictly
decreasing Lyapunov function exists on positive measure (Corollary B' of `m0-tail-spin-floor`).
This is proved and structural; it does not supply the spin floor.

## 6. The regularised inputs, used in the narrowest way

Theorem 3's compactness uses the regularised flow and its time change: the regularised space `X`
is a smooth manifold, `phi_s` is smooth and complete, `t -> infinity` iff `s -> infinity`,
`{g = 0} = Z` is the binary-collision submanifold. These are the `sorry`
`regularised_space_and_time_change`; they are textbook (Levi-Civita/KS, McGehee) and **not read**.

Two narrowings, which matter:

- **H_I uses no regularisation.** Theorem 2 is stated and proved in the ordinary (collision-free)
  phase space. So the regularisation `sorry` is needed only for the compactness half (Theorem 3),
  not for the inertia floor.
- **The measure is needed only for a set that touches `Z`.** The invariant-set statements of
  section 5 hold for a region-type `N` with `N subset {g >= d}`; on such a set the flow never
  meets `Z`, so the **ordinary** (microcanonical) Liouville measure applies and the regularised
  measure `regularised_measure_is_invariant` is not needed. It is needed only for a certificate
  whose set touches `Z` (a floor `d` so small that `N` meets the collision end). So the measure
  `sorry` is isolated to that single use.

## 7. What is proved, what remains, what is closed

- **Proved (new):** H_I, Theorem 2, with the explicit floor `iota_*`, using only mechanics,
  conservation and the box bound (no Sundman strong form, no regularisation); the (c') dichotomy,
  Theorem 4.4 with Lemma 4.3 (the exact pair/outer energy anti-correlation), which splits (c')
  into an eccentric-pair branch and a contracting branch that drives the outer speed to infinity.
- **Proved (given H_I and the regularisation facts):** Theorem 3 (compactness and invariance of
  `Omega`); Theorem 4 and Corollary 4.2 (the `(c')` equivalence to the spin floor); the structural
  statement of section 5.
- **Open:** `(c')` = the all-time spin floor on the tail = hard core c5. Equivalent statements:
  `Omega` meets `Z`; the nearest pair's spin tends to `0`; the orbit closure avoids the radial set
  `{s = 0}` (sibling `b4-r-return-spin-floor-nb`). The Kepler bridge J8 (branch (II) would force
  an outer escape, contradicting `R <= S1`) is open.
- **Quoted:** the regularised-space facts and the regularised measure (two `sorry`s), each used
  narrowly (section 6).
- **Closed:** the H_I `sorry` of the s2 and `b4-r-return-regularized-omega-limit` leaves, by
  supersession (those leaves are not edited; this file supersedes their H_I claims).

**What this does for R/M0.** M0 needs the `Pi_1` statement `NB(d, S1)`. H_I gives the compactness
half (compact invariant `Omega`, no asymptotic triple collision). The remaining half is the
all-time *gap* floor, which is the spin floor (Corollary 4.2) and is not supplied. So M0 is not
closed; the residual shrinks from "H_I, (c'), stability, measure" to "(c') / spin floor, plus the
narrowly-used regularisation facts".

**Interface with subtree H.** H is a different route to the gap floor (the polar band, via M1).
This leaf's `(c')` is a pairwise statement on the compact tail and is independent of the band;
nothing here depends on H, and nothing here supplies the H margin. Where a route through M1/H
supplies M0's gap floor, it must supply the same all-time margin on the tail; that interface (the
pair nearest at the last launch) is owned by the H fleet and the `b4-s2-tail-*` leaves, not here.

## 8. Check commands

```sh
uv run chemlean three_bodies/leaves/b4-r-return-omega-limit-tail.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-omega-limit-tail.chem.py
```

The first prints the program header (`H_I proved in the .md; (c') open; the (c') dichotomy proved;
regularised facts/measure quoted`) and `not finished (19 theorems; resting 3 on sorry, 9 on
assumptions)`. The second lists exactly the three `sorry`s:
`regularised_space_and_time_change`, `regularised_measure_is_invariant`, `existence_for_c_prime`.
The 9 on assumptions are the `given(...)` hypotheses of the scalar hand lemmas (positivity of
masses, `I`, `W`, `C`, and the stated inequalities). `ruff check` and `ruff format --check` pass
on the program. No theorem is false; no float is used.
