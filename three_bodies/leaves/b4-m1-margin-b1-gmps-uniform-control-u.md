# b4-m1-margin-b1: the uniform control (U) for M1 outside H — corrected

Node M1 outside H (the margin for every trip; the same inner pair on consecutive trips). This leaf
covers the residual id `m1-margin-r10` and the named `sorry` `gmps_uniform_control` / `U` / `J-G`
that a2, a3, a4, c3, c4, `c5-s2tail-A1`, c1-c1, c1-c5 and b5 (T4) all rest on. Program:
[b4-m1-margin-b1-gmps-uniform-control-u.chem.py](b4-m1-margin-b1-gmps-uniform-control-u.chem.py)
(18 theorems; 6 resting on `sorry`, 14 on assumptions; `--sorries` lists the three gaps, section 4).

The task of this leaf: read GMPS (Guardia, Martin, Paradela, Seara, arXiv:2207.14351) sections 5, 7
and 9 to 12 and either prove (U) with every constant named, or name the first step where a constant
is not uniform in time.

## Status

**proved-conditional, and corrected. `strict_closed = false`.** U is true and follows from GMPS's
published statements PLUS one named open estimate at the far body's closest approach. The one open
estimate is **(J-CA)** of section 2.2; it is the same estimate that
[b4-s2-tail-b4-algebraic-gmps-complete-source](b4-s2-tail-b4-algebraic-gmps-complete-source.md)
found independently and named **J-PAR**.

**The correction.** The earlier revision of this leaf claimed all three of its steps were "read from
GMPS", including the far-body floor `r~ >= Theta^2/16` (its step `J-pericentre`, attributed to
"GMPS Lemma 4.1, eq (20), Thm 4.3"). That is an **over-claim**. GMPS's only quantitative tool for
the far body away from infinity is the invariant-manifold graph parameterisation of Theorem 4.3;
by the theorem's own hypothesis it holds only for `u in (u1,u2)`, `u1 > u2 > 0`, and, by the
paper's own remark, it **fails at `u = 0`** — which is exactly the far body's closest approach
(Lemma 4.1: `r~ = G0^2 r_hat_h(u)`, `r_hat_h` minimal at `u = 0`). So the far-body floor is a
genuine open estimate, not a reading of a published theorem. This leaf keeps the claim (U) exactly
as stated — nothing is weakened — and replaces the over-claimed step by the honest residual.

The answer to the task's fallback ("name the first step where a constant is not uniform in time")
is: **no constant of (U) fails to be uniform in time.** The one thing missing is quantitative
control at the closest approach: GMPS bound the far-body distance only while it is near infinity,
and their thresholds are existential. This is a gap in *effectiveness and at `u = 0`*, not in time.

## 1. The lemma (U), exactly

Let `m0, m1, m2 > 0`, `G = 1`, and fix the energy level `E = -nu/(2 L0^2) < 0` with `L0` in
`[1/2, 2]`, as in GMPS (16). Let `X` be the invariant hyperbolic set of Theorem 1.4 (the horseshoe
of the return map `Psi` of (66)). Write

* `q = q1 - q0` for the inner pair, `rho = |q|`;
* `Q = q2 - (m0 q0 + m1 q1)/(m0 + m1)` for the far body from the pair centre, `R = |Q|`;
* `rho~ = mu1 m0 m1 rho` and `r~ = kappa R`, with `mu1 = m0 m1/(m0+m1)` and
  `kappa = mu2 m2 (m0+m1) = mu2^2 M` (GMPS (8); checked in a2).

**(U).** There are `0 < c1 <= c2` and `Theta_U`, depending only on the masses and `L0`, such that
for every orbit of `X` and all real `t`:

    c1 L0^2 <= rho~(t) <= c2 L0^2        and        r~(t) >= 2 kappa rho~(t) / (mu1 m0 m1).

In physical units, since `rho~ = mu1 m0 m1 |q0 - q1|` and `r~ = kappa |Q|`:

    c1 L0^2 <= |q0(t) - q1(t)| <= c2 L0^2        and        |Q(t)| >= 2 |q0(t) - q1(t)|,

with `c1 = (27/64)/(mu1 m0 m1)` and `c2 = (125/64)/(mu1 m0 m1)`. The second inequality says the far
body is at least twice the pair size from the pair centre; the triangle inequality then makes
`{0,1}` the nearest pair (a2's `the_pair_is_nearest_when_the_far_body_is_twice_the_pair_size_away`).

## 2. What GMPS give, and the one thing they do not

### 2.1 The two published steps (READ)

**(A) The pair variables stay in the scattering domain.** GMPS Theorem 4.5 defines the scattering
maps on the punctured disc `D~ = D_{rho Theta^{-3/2}}(0,0) \ D_{rho Theta^{-2}}(eta_bad, eta_bad)`
(44), `rho << rho_*` a fixed constant. Theorem 4.7 gives a change of coordinates
`Upsilon : (-kappa~_0, kappa~_0)^2 -> D~` and, in (51), the isolating block
`R = {(phi, J) : 0 <= phi <= 2 nu^{-1} kappa~, 0 <= J <= kappa~}`, `kappa~ << kappa~_0`. The
return-map coordinates of (65) are `(p, tau, phi, J)` with `(phi, J) in R`, and `X` lies in
`Q_delta^2` (Theorem 6.1 with Theorem 6.3). On the local passage the pair variables move by
`O(a^{N(1-Ca)} q^{N(1-Ca)})`, tiny (Theorem 5.4(1)); on the global leg they move by the scattering
map, a rotation about `z0j` of angle `O(Theta^{-3})` (Prop 4.6 (49)), which fixes the ball
`|z - z0j| <= rho Theta^{-3/2}`. So for every orbit of `X` and all real `t`,

    |eta(t)|, |xi(t)| <= (1 + o(1)) rho Theta^{-3/2}.                                  (2.1)

With `N = |eta|^2` and the eccentricity identity `e^2 = N(2L - N)/L^2` (GMPS (10), (15)),
(2.1) gives `e <= 1/4` for `Theta >= Theta_e`. Program: `eccentricity_squared_identity`.

**(B) The pair action is reset at every return.** GMPS section 5.1 gives, on the energy level,
exactly `L = L0 + (x^2 - y^2)/(2 nu) + O2(x^2, y^2)`, with `(x, y)` the McGehee variables. By
Theorem 5.2, `x = q + p + O2(q, p)`; at the return section `Sigma_2 = {q = a}` one has
`p in (0, delta)`, so `x, y = O(a + delta)` and

    L = L0 + O((a + delta)^2)      at every return.                                    (2.2)

Between returns, `L` changes by the tidal coupling. On the near-infinity (local) leg
`dL/dlambda = O(x^6)` (section 5.1), and on the close-approach (global) leg the tidal coupling
`W~ = O(rho~^2/r~^3)` gives, integrated over one leg (duration `O(Theta^3)` at a near-parabolic
pericentre), a work `O(rho~^2/(c^3 Theta^3))` **provided the far body stays at
`r~ >= c Theta^2`** (the open step (J-CA) below). A return is a fixed number of legs `2(M+1)`
(eqs (66)-(67)), with `M` fixed by `kappa~`. Choosing the free section parameter `a` and `delta`
small and `Theta` large therefore gives `3/4 L0 <= L <= 5/4 L0` on `X` for all `t`. The finite sum "a bounded number of
bounded legs cannot accumulate" is machine-checked (`drift_over_the_returns_does_not_accumulate`,
`L_deviation_is_the_block_size`).

### 2.2 The one open step: the close-approach floor (J-CA)

**(J-CA).** There is a constant `c > 0`, depending only on the masses and `L0`, such that for every
orbit of `X` and every real `t`, the far body's scaled distance obeys `r~(t) >= c Theta^2`.
Equivalently, the far body's monopole energy satisfies `|h_o(t)| <= C/Theta^2`. Through the conserved
total energy (the inner action `L` enters it as `-nu/(2 L^2)`, the far body's energy as `h_o`, with
the small coupling `W~`), that bound keeps the pair action of (2.2) within `L0/4` of `L0` for all
`t`; this is the same estimate seen from the pair-action side, and only this forward implication is
used.

**Why GMPS do not give (J-CA).** The far body's closest approach is the minimum of `r~` on its
orbit. In GMPS's own coordinates (Lemma 4.1) `r~ = G0^2 r_hat_h(u)` with
`r_hat_h(u) = r0(tau(u))`, `r0(tau) = (1/2)(tau^2 + 1)`, so the minimum `r_hat_h = 1/2` sits at
`tau = 0`, i.e. `u = 0`. Now:

* Theorem 4.3 (the graph parameterisation `(Y^*, Lambda^*, alpha^*, beta^*)` of the invariant
  manifolds, from which `|Lambda^*| <= C Theta^{-6}` is read) is stated **only** for
  `u in (u1, u2)`, `u1 > u2 > 0` (its first line).
* The paper says the graph parameterisations "are not defined in a neighborhood of `u = 0` since
  the symplectic transformation (71) is not well defined at `u = 0`" (section 7.5, and the remark
  after (30): "They fail to exist at `u = 0`").
* Lemma 4.1 and eq (20) give the **unperturbed** (`W~ = 0`) pericentre `G0^2/2` exactly; they say
  nothing about the perturbation shift at `u = 0`.

So the published estimates stop exactly at the one place where a pericentre bound must be read.
The far-body floor is therefore a genuine open estimate. This is the same finding as
`b4-s2-tail-b4-algebraic-gmps-complete-source` section 3 (its `J-PAR`), reached here from the
pair-size side. The earlier revision of this leaf quoted Lemma 4.1 / eq (20) / Theorem 4.3 for the
floor and so over-claimed; that is corrected here.

## 3. The proof, given (A), (B) and (J-CA)

**(1) `e <= 1/4`.** (2.1) with the eccentricity identity. (Checked:
`eccentricity_squared_identity`; the bound is the read step (A).)

**(2) The pair-size sandwich.** GMPS (11): `rho~ = L^2 (1 - e cos E)`, so
`L^2(1-e) <= rho~ <= L^2(1+e)`. With `3/4 L0 <= L <= 5/4 L0` (step (B)) and `e <= 1/4`:

    27/64 L0^2 <= rho~ <= 125/64 L0^2.                                                  (3.1)

Checked for every case (`kepler_radius_interval`, `pair_size_sandwich`), with the exact constants
`(1-1/4)^2(1-1/4) = 27/64`, `(1+1/4)^2(1+1/4) = 125/64` (`explicit_constants`). In physical units
this is `c1 L0^2 <= |q0-q1| <= c2 L0^2` with the `c1, c2` of section 1.

**(3) The far-body pericentre.** At the pericentre the far body's radial speed is zero, so its
radial energy is `h_o = G^2/(2 r_p^2) - 1/r_p` (GMPS (20), (28)). Eliminating `r_p` gives
`(G^2/r_p - 1)^2 = 1 + 2 h_o G^2`, and with the outer eccentricity `e_o := G^2/r_p - 1`,

    r_p (1 + e_o) = G^2,      e_o^2 = 1 + 2 h_o G^2.                                    (3.2)

Checked (`far_body_pericentre_relation`, `far_body_pericentre_is_G_squared_over_one_plus_e`).
This is the standard Kepler relation `r_p = G^2/(1+e_o)`; it is *not* the near-parabolic value
`G^2/2` unless `h_o = 0`.

**(4) The chain from bounded energy to the floor.** From (3.2), if `|2 h_o G^2| <= 8` then
`e_o <= 3`, and then `r_p = G^2/(1+e_o) >= G^2/4`. With `G >= Theta/2` and `Theta >= 4`,
`r_p >= Theta^2/16`. Checked (`bounded_far_energy_bounds_the_outer_eccentricity`,
`far_body_floor_from_bounded_eccentricity`). So the far-body floor (J-CA) is exactly the statement
that the far body's energy `h_o` is `O(Theta^{-2})` (equivalently `|2 h_o G^2| = O(1)`), and the
chain turns it into `r~ >= Theta^2/16`. The bound is generous: it holds for every `e_o <= 3`, not
only for a near-parabolic `e_o = O(1)`.

**(5) The threshold and the nearest pair.** The floor `Theta^2/16` dominates
`2 kappa (125/64) L0^2 / (mu1 m0 m1)` as soon as

    Theta >= Theta_U := sqrt( 125 kappa L0^2 / (2 mu1 m0 m1) ).                         (3.3)

Checked (`threshold_is_explicit`). With `r~ >= s >= Theta^2/16` and `rho~ <= (125/64) L0^2`, and
`R = r~/kappa`, this gives `R >= 2 rho~/(mu1 m0 m1) = 2 |q0 - q1|` (`pericentre_gives_the_nearest_pair`,
`far_distance_is_U`). Hence `|Q| >= 2 |q0 - q1|`, and `{0,1}` is the nearest pair.

**(6) The constants.**

    Theta_U = max( Theta*, Theta_A, Theta_B, Theta_p, sqrt(125 kappa L0^2/(2 mu1 m0 m1)) ),
    c1 = (27/64)/(mu1 m0 m1),      c2 = (125/64)/(mu1 m0 m1).

`Theta*` is the largest existential threshold of the GMPS construction; `Theta_A` (step (A)),
`Theta_B` (step (B)) and `Theta_p` (step 4) are the explicit ones; the last is (3.3). All depend
only on the masses and `L0`.

## 4. Joins and sorries

| Step | Content | Status | Sorry |
| --- | --- | --- | --- |
| (A) | `|eta|, |xi| <= (1+o(1)) rho Theta^{-3/2}` on `X`, all `t`; hence `e <= 1/4` | **READ** (GMPS Thm 4.5 (44), Thm 4.7 (51), Thm 5.4(1), Prop 4.6 (49)) | `the_pair_variables_stay_in_the_scattering_domain` |
| (B) | `L = L0 + O((a+delta)^2)` at returns; `|Delta L| = O(Theta^{-3})` per leg; `3/4 L0 <= L <= 5/4 L0` on `X`, all `t` | **READ** (GMPS sec 5.1, Thm 5.2) + the finite leg sum; uses (J-CA) for the drift | `the_pair_action_is_reset_at_every_return` |
| (J-CA) | `r~(t) >= c Theta^2` on `X`, all `t` (far-body closest approach) | **OPEN** (not in GMPS: the `u = 0` gap) | `the_far_body_stays_beyond_theta_squared_over_sixteen` |
| (1)-(5) | eccentricity identity; Kepler interval; sandwich `27/64, 125/64`; pericentre formula; `e_o <= 3 => r_p >= Theta^2/16`; threshold; nearest pair | **CHECKED** (exact, every case) | none |
| (6) | no accumulation of the per-leg drift | **CHECKED** (`repeats` induction) | none |

The `--sorries` output lists the three gaps of the first three rows and, for each, the theorems
waiting on it (`pair_size_is_U`, `far_distance_is_U`, `U_uniform_control`).

## 5. Sources, and whether they were read

The GMPS text used here is the local `pdftotext` copy `/home/ubuntu/gmps-src/gmps.txt` (7597 lines).

| Source | Status |
| --- | --- |
| GMPS arXiv:2207.14351v1: section 1 (Thms 1.1, 1.3, 1.4) | **read** |
| GMPS section 3 (Jacobi, Delaunay, Poincare; eqs (5)-(20), Remark 3.1) | **read** |
| GMPS section 4.1 (Lemma 4.1 and its proof; the homoclinic `r~ = G0^2 r_hat_h(u)`, min at `u = 0`) | **read, all** |
| GMPS section 4.2 (Prop 4.2, Thm 4.3 (36)-(41), Remark 4.4) | **read, all** |
| GMPS section 4.3 (Thm 4.5 (44)-(48), Prop 4.6 (49)-(50), Thm 4.7 (51)) | **read, all** |
| GMPS section 5.1 (McGehee, the `L = L0 + (x^2-y^2)/(2 nu)` line, `dL/dlambda = O(x^6)`), 5.2 (Thm 5.2, Thm 5.4) | **read, all** |
| GMPS section 6.1 (return map (59)-(67)), 6.2 (Prop 6.4, Prop 6.5, Thm 6.1, Thm 6.3) | **read, all** |
| GMPS section 7.5 and the remark after (30): the graph parameterisation fails at `u = 0` | **read** (the passage that decides section 2.2) |
| GMPS sections 7-12, Appendices A-C (internal proofs) | **not read**; only the stated estimates are used |
| Repo: `c2-m1-a2-gmps-dictionary`, `b4-m1-margin-local-08-gmps-control`, `b4-s2-tail-b4-algebraic-gmps-complete-source`, `b4-o-oscillatory-real-gmps-control`, `CORE-c2-m1` | **read** |
| Wig90 Theorems 2.3.3, 2.3.5 (inside GMPS Thm 6.1) | **quoted**, not read; nothing here rests on them beyond GMPS resting on them |

No float run decides any claim. The estimates used are the published statements of GMPS Theorems
4.3, 4.5, 4.7, 5.2, 5.4 and Propositions 6.4, 6.5; their internal proofs (sections 7-12) were not
read, and nothing here rests on an unread proof.

## 6. Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-b1-gmps-uniform-control-u.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-b1-gmps-uniform-control-u.chem.py
```

The first prints:

```
U: 27/64 L0^2 <= rho~ <= 125/64 L0^2,  R >= 2 rho~ / mu,  for Theta >= Theta_U
[conditional on the open close-approach floor; see the three named gaps]
...: not finished (18 theorems; resting 6 on sorry, 14 on assumptions)
```

`--sorries` lists the three gaps of section 4 and the theorems waiting on each. `uv run ruff check`
and `uv run ruff format --check` pass on the program. No theorem is false; no float is used in a
claim. The program proves outright, by exact arithmetic for every case:
`eccentricity_squared_identity`, `kepler_radius_interval`, `pair_size_sandwich`,
`explicit_constants`, `far_body_pericentre_relation`,
`far_body_pericentre_is_G_squared_over_one_plus_e`,
`bounded_far_energy_bounds_the_outer_eccentricity`, `far_body_floor_from_bounded_eccentricity`,
`threshold_is_explicit`, `pericentre_gives_the_nearest_pair`, `L_deviation_is_the_block_size`,
`drift_over_the_returns_does_not_accumulate`.

## 7. What (U) gives M1, and what it does not

With (U) read out of GMPS plus (J-CA):

* a2's parts (a) and (b) hold: the nearest pair is `{0,1}` for all time, and
  `|q0 - q1| in [c1 L0^2, c2 L0^2]`, so `NOHIT(d)` holds for `d <= c1 L0^2`;
* a3's fixed-pair oscillatory orbit and a4's "every relatively open `W` meeting `X` holds both
  fates" rest on GMPS as a **published theorem** plus (A), (B) and (J-CA);
* c4's Theorem 3 (no open certificate near `cl(X)`) and c1-c1's real counterexample follow.

What (U) does **not** do:

* it decides no rational start. `Theta_U` is existential (the GMPS thresholds are printed "large
  enough" / "small enough"), `X` is a Cantor set, and no leaf shows a rational point of `X`;
* it says nothing about equal inner masses: GMPS need `m0 != m1` (the octupole `N3 ~ (m1 - m0)`,
  (35)); the equal-mass case is the separate second-order splitting estimate of b4/b5;
* the polar subcase `H` is excluded here, as the task requires.

## 8. This leaf supersedes the (U) part of `b4-m1-margin-local-08` and of the earlier revision

`b4-m1-margin-local-08-gmps-control` and `b4-o-oscillatory-real-gmps-control` treat the far-body
floor as a "read join" of GMPS. Section 2.2 shows it is not: the graph parameterisation fails at
`u = 0`, the closest approach. `b4-s2-tail-b4-algebraic-gmps-complete-source` reached the same
conclusion from the S2 side (its `J-PAR`); this leaf confirms it from the M1 side and reduces (U) to
that single estimate. Where `local-08` records having read the internal proofs of sections 7-12,
this leaf records only that it read the **statements** of those sections and the `u = 0` remark, and
that it did not read their internal proofs. Nothing here rests on an unread proof.
