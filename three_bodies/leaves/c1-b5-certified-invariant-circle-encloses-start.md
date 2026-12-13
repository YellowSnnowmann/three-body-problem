# c1-b5-certified-invariant-circle-encloses-start

Core problem c1-drift, strategy B (exact invariant objects in the symmetric 2-degree-of-freedom family).
Status: **reduced.** This is the round 3 rewrite. It replaces the earlier draft of this leaf.

Program: `c1-b5-certified-invariant-circle-encloses-start.chem.py`. It reports 17 theorems, 3 resting on
`sorry` and 15 on assumptions. The `sorry`s are the KAM step and the Jordan-Brouwer separation theorem, plus
the main theorem that waits for both.

**What is new in this round.** `c1-b4` now exists, so the setting is concrete. With it, the trapping step
can be done in the 3-dimensional energy level, not in the section. Theorem V (section 4) shows this. An
invariant circle `Gamma` of the section map, plus two escape witnesses on the far side of `Gamma`, bounds
`|zeta|` for all time by `Z_T = max |zeta|` over the invariant torus above `Gamma`. The proof does not need
area preservation. It needs no cover of the region inside the circle, so the tangency circle at the edge of
the section does no harm. It also needs no estimate per trip. Three corrections in the earlier draft (old
1.2, 1.3 and 1.4) are withdrawn. The KAM existence step is still a named `sorry`.

## Joins made by reading, and sources

Joins that no program checks:

- **J1 (M is S^2 x R, section 2).** The explicit map `Theta`, by hand. The program checks the algebra it rests
  on. That algebra is convexity in `q`, a nonempty slice at every height, and a nonzero slope at the ends.
- **J2 (the torus, section 3).** The suspension of `Gamma` is a compact, embedded, invariant surface `T` with
  `T meet Sigma+ = Gamma`. By hand, from the first-return property and transversality.
- **J3 (local sides, section 4 step 3).** A flow-box chart at a point of `Gamma`, by hand.
- **J4 (completeness, section 4 step 5).** A solution that stays in a compact part of the domain exists for
  all time. Textbook ODE fact, used without proof.
- **J5 (from c1-b4, read this round).** The Hamiltonian, the section `Sigma+`, the disc `D`, `r` in
  `[r-, r+]` at every state, `u = H_b - E`, and the return argument of its section 3 (iii). Its own joins J0
  and J-P are not rechecked here.
- **J6 (from the earlier draft of this leaf).** Lemma B (graph and inside test), Lemma C (golden mean) and
  the `n = 1` specialisation of FHL. The arithmetic of B and C is rerun in the program. The specialisation
  is by hand and was not rechecked this round.

Named `sorry`s:

- `jordan_brouwer_separation_in_s3`. The Jordan curve theorem, and Jordan-Brouwer for a compact connected
  smooth surface in `S^3`. Textbook. Not looked up.
- `a_posteriori_kam_theorem_for_exact_symplectic_annulus_maps_n_equals_1`. FHL Theorem 2.5 with `n = 1`.

Sources.

| Source | Status |
| --- | --- |
| Figueras, Haro, Luque, *Rigorous computer-assisted application of KAM theory: a modern approach*, arXiv:1601.00084, Thm 2.5 | The statement was read by the earlier draft of this leaf. **I did not re-read it this round. Proof not checked. Constants not transcribed.** It enters only as the named `sorry`. |
| Moser twist theorem, Herman, Russmann | recalled, **not read**. Not used. |
| Hu, Liu, Ou, Salomao, Yu (JEMS 2023), and Hu et al. 2026 | **quoted only**, through `c1-b4` section 5. Nothing rests on them. |
| `leaves/c1-b4-isosceles-section-map-and-twist-near-escape.md` | **read in full** |
| `leaves/c1-b3-isosceles-u-margin-iff-z-bounded.md` | read in part (header, section headings, theorem of section 5) |
| `leaves/c1-b2-isosceles-exact-gap-floor-from-integrals.md` | read the header only. `j_*` is not defined there, and it is not touched here. |
| `leaves/r2-g8-o-validated-flow.md` | Theorem S statement and section 7 read |
| earlier draft of this leaf (`.md`, `.chem.py`) | read in full |
| chemlean `docs/specs/language.md`, `every-case.md`, `sorry.md` | read |

Floats appear only in section 7. They are evidence, never proof.

## 0. Verdict

1. **Theorem V (trapping in the energy level) is shown,** up to the two named `sorry`s and the joins J1 to
   J4. If `Gamma` is an invariant Jordan curve of `P` in `Sigma+`, and two certified orbit segments start on the
   far side of `Gamma` and pass above `Z_T` and below `-Z_T`, then every orbit from the near side has
   `|zeta(t)| <= Z_T` for all real `t`. It is complete, and it returns to `Sigma+` for every `n` in `Z`. It
   also has the margin `u >= 2 alpha / sqrt(r+^2 + Z_T^2)` at every turn. These bounds do not depend on `n`.
2. **The task's `Z(Gamma)` is right in spirit, but only for the torus.** On `Gamma` itself `zeta = 0`, so
   "max over `Gamma`" read literally gives 0 and is false. The right object is `T`, the torus swept by the
   flow from `Gamma` over one return. The earlier claim that the maximum must be taken over a solid swept
   region (old 1.3) is **withdrawn**. In 3 dimensions the topology gives a maximum principle for `zeta`
   (section 4 step 4).
3. **"The component without the escape end" is right as worded,** once the escape end is made checkable. It
   means the side of `Gamma` with no escape witness. The earlier objection (old 1.2 (a)) is **withdrawn**. The
   region next to the tangency circle `dD` needs no cover, because nothing is evaluated there.
4. **The existence half is still a named `sorry`** (FHL, `n = 1`). Its complex-strip inputs (K2) are not
   available from the real validated flow.
5. **No instance has been certified.** Float runs (section 7) suggest a collar of invariant circles next to
   the Euler orbit `dD` in regime B. That is evidence, not proof.
6. **Scope.** The class is symmetric and has measure zero. In regime A (`kappa > 1/4`), `c1-b4` Theorem A
   already gives everything, with no circle. This leaf matters only in regime B. It does not touch the
   asymmetric rational starts of D.

## 1. Setting (from c1-b4, join J5)

Units `G = 1`, `m1 = m2 = 1`, `m3 = alpha > 0`, `mu = 2 alpha/(2 + alpha)`, `varpi = Lz > 0`, `E < 0`,
`kappa = varpi^2 |E|`, `c = 1 + 4 alpha`. Then

    H = p_r^2/4 + varpi^2/(4 r^2) + p_z^2/(2 mu) - 1/(2 r) - 2 alpha/rho,   rho^2 = r^2 + zeta^2.

`M = {H = E}`. `Sigma+ = {zeta = 0, p_z > 0}`. In the coordinates `(r, p_r)` it is the open disc
`D = {H_eff < E}`. The boundary `dD` is the Euler orbit, where the section is tangent to the flow. `P` is the
first return to `Sigma+`. It is a partial map on an open set `D_P` inside `D`. The pair energy is `H_b`, and
the margin is `u = H_b - E`. **Regime B** means `kappa < 1/4`. There `u >= 0` is not an integral, and escape
of the third body along the axis is possible. At every state, `r- <= r <= r+` (c1-b4 Theorem A (ii)). That
proof does not use `kappa`.

## 2. The energy level is S^2 x R, with zeta as the line coordinate

Put `q = 1/r` and `s = sqrt(1 + Z^2 q^2)`. On the height slice `zeta = Z`,

    p_r^2/4 + p_z^2/(2 mu) = E - F_Z(q),   F_Z(q) = varpi^2 q^2/4 - q/2 - 2 alpha q/s.

**Lemma 2.1.** In regime B, for every `Z`:
(a) `F_Z` is strictly convex on `q > 0`.
(b) `F_Z(1/varpi^2) < E`, `F_Z(0) = 0 > E`, and `F_Z -> infinity` as `q -> infinity`.
(c) So `{F_Z <= E} = [q_a(Z), q_b(Z)]` with `0 < q_a < q_b`, and `F_Z'` is not 0 at either end.
(d) `F_Z >= F_0`, so `[q_a(Z), q_b(Z)]` lies inside `[q_a(0), q_b(0)] = [1/r+, 1/r-]`.

*Proof.* (a) `d/dq (q/s) = 1/s^3` and `d/dq (1/s^3) = -3 Z^2 q/s^5`. So
`F_Z'' = varpi^2/2 + 6 alpha Z^2 q/s^5 > 0` (`third_body_term_has_slope_one_over_s_cubed`,
`..._curvature_...`, `radial_potential_is_strictly_convex_in_q`).
(b) The pair part is `-1/(4 varpi^2)` at `q = 1/varpi^2` (`pair_part_has_floor_...`). Then
`-1/(4 varpi^2) - 2 alpha h < E` when `varpi^2 |E| < 1/4` and `h > 0` (`every_height_slice_is_nonempty_in_regime_b`).
(c) A strictly convex function that is below `E` somewhere and above it at both ends has a sublevel set that
is one interval. At an end `q1`, convexity gives `F(q*) >= E + F'(q1)(q* - q1)`. Here `q*` is any point with
`F(q*) < E`, so `F'(q1)(q* - q1) < 0` (`convex_potential_crosses_the_level_with_nonzero_slope`).
(d) `-2 alpha/rho` rises with `|zeta|` at fixed `r` (`rising_height_raises_the_third_body_potential`). QED.

`q_a`, `q_b` are analytic in `Z`, by the implicit function theorem and (c).

**Proposition 2.2 (join J1).** The map

    Theta(q, p_r, zeta, p_z) = ( sigma, sqrt(1 - sigma^2) * (p_r/2, p_z/sqrt(2 mu)) / sqrt(E - F_zeta(q)), zeta ),
    sigma = (2 q - q_a(zeta) - q_b(zeta)) / (q_b(zeta) - q_a(zeta)),

with the middle entry set to 0 at `sigma = +-1`, is a homeomorphism from `M` onto `S^2 x R`. It keeps `zeta`.

*Proof.* On `M` the vector `(p_r/2, p_z/sqrt(2 mu))` has length `sqrt(E - F)`. So the first two entries form a
point of the unit sphere, and the map is a bijection on each slice. It is continuous at `sigma = +-1`
because the middle entry has length `sqrt(1 - sigma^2)`. The inverse multiplies by
`sqrt(E - F)/sqrt(1 - sigma^2)`. Both `E - F` and `1 - sigma^2` vanish to first order at the ends (Lemma 2.1
(c)), so this ratio extends continuously and positively there. QED.

**Corollary 2.3.** For every `c >= 0` the sets `M_{>c} = M meet {zeta > c}` and `M_{<-c}` are connected. Each
set `M meet {|zeta| <= c}` is compact. On `M`, `r >= r- > 0` and `rho >= r`, so the field is analytic there.

## 3. The invariant torus over Gamma (join J2)

**Hypothesis (G).** `Gamma` is a Jordan curve in `D`, with `Gamma` inside `D_P` and `P(Gamma) = Gamma`.

Let `T = {Phi_t(g) : g in Gamma, 0 <= t <= tau(g)}`.

**Lemma 3.1.** `T` is a compact connected surface, analytically embedded in `M` when `Gamma` is analytic. It
is invariant under the flow, it meets `Sigma+` exactly in `Gamma`, and it is transverse to `Sigma+` along
`Gamma`.

*Proof.* `T` is the image of the mapping torus of `P|Gamma` under `(g, t) -> Phi_t(g)`. The map is injective
modulo the gluing `(g, tau(g)) ~ (P g, 0)`. If two points of it agree, their orbits agree. A point
`Phi_t(g)` with `0 < t < tau(g)` is not in `Sigma+`, by the definition of first return. So the two times
agree. It is an immersion, because the flow vector is transverse to `Sigma+` and so not tangent to `Gamma`.
Invariance follows from `P(Gamma) = Gamma`. A compact injective immersion is an embedding. QED.

A point off `T` has its whole orbit off `T`, since `T` is invariant.

## 4. Theorem V

**Theorem V.** Assume regime B, (G), and set `Z_T = max_T |zeta|`. Let `A` and `B` be the two components of
`D minus Gamma` (Jordan curve theorem in the open disc `D`, which is homeomorphic to `R^2`). Assume:

- (Start) `x0` is in `A`.
- (Witness+) there are `y+` in `B` and `t+ > 0` with `zeta(Phi_{t+}(y+)) > Z_T`.
- (Witness-) there are `y-` in `B` and `t- > 0` with `zeta(Phi_{-t-}(y-)) < -Z_T`.

Then the solution through `x0` exists for all `t` in `R`. It has `|zeta(t)| <= Z_T` and
`r- <= r(t) <= r+`. At every turn (`p_z = 0`) it has

    u = 2 alpha / rho  >=  u_* := 2 alpha / sqrt(r+^2 + Z_T^2) > 0.

It meets `Sigma+` infinitely often in both directions of time, and every `P^n(x0)`, for `n` in `Z`, lies in
`A`.

*Proof.*
1. By Proposition 2.2, `M` is homeomorphic to `S^2 x R`, that is `S^3` minus two points. By Lemma 3.1 and
   Jordan-Brouwer (named `sorry`), `M minus T = V union W`. The two sets are disjoint, open and connected,
   and `T` is the frontier of each. Both are invariant under the flow.
2. `A` and `B` miss `T`, because `T meet Sigma+ = Gamma`. They are connected. So each lies in `V` or in `W`.
3. **`A` and `B` lie on different sides (J3).** Take `g` in `Gamma` and a flow box `U` at `g`, with
   coordinates `(t, a, b)`. In it the flow lines are the `t`-lines, `Sigma+` is `{t = 0}`, and
   `Gamma = {t = 0, b = h(a)}`. Then `T meet U = {b = h(a)}`, because `T` is a union of flow lines through
   `Gamma`. So `U minus T` has two sides, `b > h(a)` and `b < h(a)`. By Jordan-Brouwer they lie in different
   components of `M minus T`. Their traces on `{t = 0}` are the two local sides of `Gamma` in `D`. By the
   Jordan curve theorem, one of these is in `A` and the other in `B`. So, naming them, `A` is in `V` and `B`
   is in `W`.
4. **The ends are in W (the maximum principle for zeta).** `M_{>Z_T}` is connected (Corollary 2.3) and misses
   `T`. So it lies in `V` or in `W`. The orbit of `y+` lies in `W`, and it meets `M_{>Z_T}` at time `t+`. So
   `M_{>Z_T}` lies in `W`. In the same way `M_{<-Z_T}` lies in `W`, using `y-`. Hence `V` lies in
   `{|zeta| <= Z_T}`.
5. **Completeness (J4).** The orbit of `x0` stays in `V`. That set is inside the compact set
   `M meet {|zeta| <= Z_T}`, which avoids collisions (Corollary 2.3). So the solution is global.
6. **Margin.** From `E = H_b + p_z^2/(2 mu) - 2 alpha/rho`, at a turn `u = 2 alpha/rho`. Also
   `rho^2 = r^2 + zeta^2 <= r+^2 + Z_T^2` (`margin_is_the_third_body_potential_at_a_turn`,
   `height_bound_gives_an_explicit_margin_at_every_turn`).
7. **Returns.** `x0` has `p_z > 0`, so it is not in the invariant plane `zeta = p_z = 0`. `rho` is bounded
   along the orbit. So the concavity argument of c1-b4 section 3 (iii) applies, and it uses only bounded
   `rho`. The orbit crosses `Sigma+` infinitely often both ways. Each crossing lies in
   `V meet Sigma+ = A`, since `B` lies in `W`. QED.

**What each hypothesis does, and what fails without it.**

- Without (Witness+), `V` may contain the upper end. For example, `Gamma` may surround an escaping region with
  `x0` inside it. Then nothing bounds `zeta`. One witness per end is needed, because the ends are different.
  A single witness bounds only one sign of `zeta`.
- (Witness-) can be derived from (Witness+) under a symmetry. The map `SR : (r, p_r, zeta, p_z, t) -> (r, -p_r,
  -zeta, p_z, -t)` is a symmetry of the flow. It maps `Sigma+` to itself by `(r, p_r) -> (r, -p_r)` and turns
  `P` into `P^-1`. Suppose `Gamma` is symmetric under `p_r -> -p_r` and `y+` has `p_r = 0`. Then `SR T = T`,
  and `y- = y+` works. This is a remark only. Nothing above uses it.
- Theorem V does not use area preservation, a twist, or a rotation number. Those enter only through the
  existence of `Gamma` (section 5).
- It does not use Theorem A of the earlier draft, or a cover of `A`. The region `A` may touch the tangency
  circle `dD`, and no validated box ever goes there.

## 5. Making the hypotheses finite checks

**(G) by KAM.** This is Theorem K, the named `sorry`. Use FHL Theorem 2.5 with `n = 1`, for `F` equal to `P`
(or the half map `Q` of c1-b4, since `P = Q^2` and a `Q`-invariant circle is `P`-invariant) in an exact
symplectic polar chart `Psi(theta, I)` of `D`, centred at a point of `B`. An approximate graph `I = v0(theta)`
gives the true circle as a graph `I = V(theta)` with `|V - v0| <= eta`. Here
`eta = C2 ||E||_rho / (gamma^2 rho^(2 tau))`, under the smallness condition and `eta < rho_inf`. The graph
property is Lemma B (a) of the earlier draft (`cauchy_slope_keeps_the_angle_map_increasing`). The
Diophantine constant comes from Lemma C: the golden mean is `(4/11, 1)`-Diophantine
(`golden_diophantine_step`). The twist hypothesis is `|<T>^-1| < sigma_T`, not a pointwise twist bound
(earlier draft 1.6, still valid).

**(Start), (Witness) placement.** The chart is centred in `B`, so `A` is the outer side. (Start) is the test
`I0 > max_{window} v0 + eta` (`outside_test_is_sound`). A witness `y = Psi(theta1, I1)` is in `B` if
`I1 < min_{window} v0 - eta` (`inside_test_is_sound`). The window has half width `eta`. These are rational
inequalities on the data of `v0`.

**Z_T by a thin tube.** `Gamma` lies in the closed annulus `N_eta = Psi{|I - v0(theta)| <= eta}`. Cover
`N_eta` by boxes and run the chain of Theorem S (`r2-g8-o-validated-flow`) from each box to its return. This
also checks that `N_eta` lies in `D_P`. Then `T` lies in the union of the a-priori boxes, so
`Z_T <= Z^ := max sup |zeta|` over those boxes. The cover is of a thin annulus away from `dD`, where the
section is transversal (E2 of Theorem S holds). Replace `Z_T` by `Z^` in (Witness+-) and in `u_*`. That is
sound, since every step of section 4 only uses `Z_T <= Z^`.

**(Witness+-) by one validated orbit segment each.** Run a Theorem S chain from a rational `y+` (and backward
from `y-`). Stop at a node whose enclosure has `zeta > Z^` (or `< -Z^`). Real arithmetic is enough. No
complex strip is needed. A stronger optional form: once `zeta > 0`, `zeta' > 0` and
`zeta'^2/2 > (2 alpha/mu)/zeta`, the orbit escapes. This holds because `mu zeta'' >= -2 alpha/zeta^2` (from
`rho >= zeta`) makes `zeta'^2/2 - (2 alpha/mu)/zeta` non-decreasing while `zeta' > 0`. It is not needed.

**The complex strip (K2).** Only the KAM step needs complex enclosures, namely `||DF||`, `||D^2 F||` and
`||E||_rho` on a strip. Theorem V and the witnesses do not.

## 6. The corrected statement

**Theorem M' (conditional on Theorem K and Jordan-Brouwer).** In regime B, suppose the data
`(Psi, v0, omega, gamma, tau, rho, rho_inf)` pass:

- (Approx) and (Small) of Theorem K,
- the tube check giving `N_eta` inside `D_P` and `Z^`,
- (Start) for the rational start `x0`, and
- (Witness+-).

Then:

    sup_{t in R} |zeta(t)| <= Z^,   r in [r-, r+],
    u_n >= 2 alpha / sqrt(r+^2 + Z^2) at every turn n.

The orbit returns for all `n` in `Z`. The bound on `zeta` is also a diameter bound, by c1-b3. The floor on
`j`, and the floors on the gaps, come from c1-b2 (`r >= r- > 0`). They are not touched here.

This is the answer to c1-drift for this class and this mechanism. The margin is uniform in `n` because the
orbit lies in a fixed compact invariant set. No loss is summed. The per-trip loss `C S^-3/2` of K1 is
irrelevant here.

Compared with the task text:

- (i) `Z(Gamma)` must be the maximum over the torus `T`, not over `Gamma`, where `zeta = 0`.
- (ii) "The escape end" must be certified by the two witnesses. It is a hypothesis, not a given.
- (iii) Area preservation and the Jordan curve theorem are not the mechanism. The mechanism is the
  invariance of `T`, separation in `M = S^2 x R`, and connected height slices. Area enters only through KAM.

## 7. Float evidence (guesses, not proofs)

Scratch script, not in the repo. DOP853 with `rtol 1e-11`. Parameters `alpha = 1`, `E = -1`, `kappa = 0.2`
(regime B). Starts `(r0, p_r = 0)` on `Sigma+`, where `D` meets the line `p_r = 0` in `0.0202 < r < 2.4798`.
"Left" means `|zeta|` reached 100. That is not a proof of escape.

| r0 | returns followed | max abs zeta | outcome |
| --- | --- | --- | --- |
| 2.47 | 150 | 0.29 | stayed |
| 2.45 | 150 | 0.51 | stayed |
| 2.40 | 150 | 0.80 | stayed |
| 2.30 | 3 | 100 | left |
| 2.17 | 15 | 100 | left |
| 1.25 | 105 | 100 | left, after staying below 5.9 for the first 40 returns |
| 0.33, 0.64, 0.94, 1.56, 1.86 | 7 to 37 | 100 | left |

Reading, as a guess: near the Euler orbit `dD` there seems to be a collar of invariant circles. These are
the circles of the picture "x0 in the collar `A`, witnesses inside `B`", and Theorem V is written for exactly
this case. The start `r0 = 1.25` warns that a long bounded float run is not evidence of a circle (stickiness).
The collar is thin, of order `0.1` in `r` at these parameters.

## 8. What is left, as strictly smaller statements

- **K1 (FHL constants).** Transcribe `C1`, `C2` (FHL eqs. 27, 52 to 65, 70 to 73) for `n = 1`. That closes
  Theorem K as a quoted theorem. Re-proving Lemma 2.8 makes it a proved one. Unchanged from the earlier
  draft.
- **K2 (complex validated flow).** Enclosures of `P` (or `Q`) and its first two derivatives on a complex
  strip about `N_eta`. Only the KAM step needs this.
- **K3 (instance).** Choose `alpha`, `E`, `varpi` rational in regime B and a chart. Find a float `v0` in the
  collar near `dD` (section 7). Then run (Approx), (Small), the tube, (Start) and (Witness+-). A natural first
  `v0` comes from the normal form of `P` near the Euler orbit. Its vertical stability at the chosen
  parameters is a separate small check, and none was made. **No run exists.**
- **KJB.** Jordan-Brouwer in `S^3` and the plane Jordan curve theorem. Textbook. The named `sorry`.
- **KJ (joins).** J1 to J3 written out in more detail, in particular the continuity of `Theta^-1` at the
  poles.
- **K6 (use for D).** Whether a repo start lies in this class, and with `kappa < 1/4`. Not decided here.
  Nothing here helps the asymmetric starts.

Closed since the earlier draft:

- old K5 (exactness and flux) is not needed by Theorem V. It is still needed inside KAM, as a hypothesis on
  `F`.
- old "Cover" of the closed region is replaced by the cover of the thin annulus `N_eta`.
- old 1.3 counter-sketch is withdrawn, because the 3-dimensional argument removes it.

## 9. What the program checks

`uv run chemlean three_bodies/leaves/c1-b5-certified-invariant-circle-encloses-start.chem.py` reports
`not finished (17 theorems; resting 3 on sorry, 15 on assumptions)`. `--sorries` lists two gaps:
`jordan_brouwer_separation_in_s3` and `a_posteriori_kam_theorem_for_exact_symplectic_annulus_maps_n_equals_1`.
Both wait for `theorem_v_height_and_margin_uniform_in_the_trip_index`.

Checked without `sorry`:

- Section 2: convexity in `q`, nonempty slices in regime B, a nonzero slope at the level, and slices that
  rise with height.
- Section 4 step 6: the margin at a turn and its explicit floor.
- Section 5: the inside and outside tests, the Cauchy slope, and the golden-mean constant.

The topology (J1 to J4) is by hand. The full test suite, ruff, and `--sorries` on `general_theorem.chem.py`
were not run, as instructed. This leaf edits no other file. Nothing is committed.
