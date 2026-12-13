# Lemma c1-b4-isosceles-section-map-and-twist-near-escape (serves c1-drift, strategy B)

Status: **reduced** (second pass). Claims (1) and (2) are shown. Claim (3) as written is **ill-posed and
partly false**; the corrected form is in section 7. New in this pass, all exact (section 4.3 to 4.5):

- **Dichotomy for the domain of P.** `P` is defined on all of `D` when `kappa > 1/4` (Theorem A). For every
  `alpha > 0` and `0 < kappa < 1/4`, `P` is **undefined on a nonempty open subset of `D`** (Theorem B): those
  orbits escape hyperbolically and never return. This replaces the float evidence of the first pass.
- **An exact rational escape witness**: `alpha = 1/20`, `varpi = 1`, `(r, p_r, zeta, p_z) = (5/6, 0, 0, 1/6)`,
  `E = -271/3600`. Its orbit never returns to the section, `p_z >= 1/18` and `u <= -5/144` for all `t >= 0`.
- **Two explicit one-leg barriers** on `D`: points with `E - H_eff < 2 alpha/r+` make the half return, points
  with `E - H_eff > 2 alpha/r-` escape. The second is nonempty only for `alpha < 1/12`; the first covers `D`
  only in regime A (both checked).
- **A better route for strategy B in regime B** (L6): invariant circles near `dD`, the Euler orbit, where the
  margin `u` is automatically positive, instead of near escape, where the kick is not small.

Checks: `c1-b4-isosceles-section-map-and-twist-near-escape.chem.py`, 32 theorems, no failure, 4 `sorry`
(section 8). This lemma covers only the symmetric, measure-zero isosceles class. It is a partial verifier, not
a proof of D.

## Joins made by reading, and sources

Joins that no program checks:

- **J0.** The symmetric locus is flow invariant, and `Lz` is conserved. The rotation by pi about `L`
  maps solutions to solutions and fixes the initial data, so by uniqueness it fixes the solution. Hand.
- **J-P.** A map along the flow between transversal sections of one energy level preserves
  `dp_r ^ dr`. Hand proof in section 2. (First pass: named `sorry`; now written out.)
- **J-K.** Kepler's third law for the rectilinear orbit and the binary Kepler relations
  (`E_b = -1/(2a)`, `n = 1/(2 (J+v)^3)`). Textbook, used in 4.7 to 4.9. Hand.
- **J-r, J-C.** `r- <= r(t) <= r+` on every orbit of the level, and completeness of the flow. Section 1.
- **J-L.** The escape theorems use chemlean's `lasts` on the ODE with an abstract force `F`. The bound on
  `F` is proved apart (`far_force_bound`, `section_force_bound`), and is put in by reading. So is the step
  "`p_z >= s0 > 0` for all `t >= 0` gives `zeta -> infinity`". Section 4.3.
- **J-B.** Backward concavity: an orbit with `zeta > 0`, `zeta' > 0` at `t = 0` crossed `Sigma+` at some
  `t < 0`. Hand, section 4.3.
- **J-S.** Sturm comparison for `zeta'' = -(k/rho^3) zeta`. Standard. Section 4.4.
- **J-u.** The repo's `u` is read as `u = H_b - E`, `H_b` the energy of the pair alone. Same reading as
  `c1-b3` (read for this pass, header and section 1 only), whose turn margin is `u = B/s`.
- **J-map.** Dictionary to Hu et al. Inferred from quoted bounds only (section 5).
- **Not shown:** L2b, L3, L5, L6. Named `sorry`.

Sources:

| Source | Status |
| --- | --- |
| Hu, Liu, Ou, Salomao, Yu, "A symplectic dynamics approach to the spatial isosceles three-body problem", JEMS 2023 (arXiv 2204.05558 is the earlier version) | **abstract and a few quoted passages seen via search (condition (1.2), Definition 2.1, Theorem 2.3). NOT read.** Nothing rests on it. Used for orientation and one consistency check. |
| Hu, Liu, Ou, Qiao, Salomao, "ECH constraints and twist dynamics in the spatial isosceles three-body problem", arXiv 2602.24025 / Geom. Topol. 2026 | **abstract and one quoted passage only. NOT read.** The abstract says there are twist estimates near infinity for energies above the critical level. Nothing rests on it. |
| `r2-g2-m1-twist-nondegeneracy.md` | **read** (header, sections 1 to 3). Used as the template for the sign bookkeeping. Nothing from it is used as a premise. |
| `ROUND2.md`, `LEAF_B.md` | **read** (first pass). For the setting and the refuted routes. |
| `c1-b3-isosceles-u-margin-iff-z-bounded.md` | **read**, header and section 1. Its exact axis escape is a single start; Theorem B here gives an open set. |
| chemlean `docs/specs/language.md`, `every-case.md` | **read** (the `lasts` rule). |
| Chirikov, Vecheslavov, Kepler map | recalled, NOT read. Orientation only. |
| Moser twist theorem; Sturm comparison | textbook, recalled. L6 names Moser only as the target; J-S uses Sturm. |

Float runs (scratch, evidence only, nothing rests on them): DOP853, `rtol 1e-11` to `1e-12`. Section 6.

## 0. Setting, with my own normalisation

Units `G = 1`, `m1 = m2 = 1`, `m3 = alpha`. Bodies 1 and 2 at `(+-x, +-y, h)` with `r = |(x, y)|`.
Body 3 at `(0, 0, z3)`. Centre of mass at the origin gives `h = -alpha zeta/(2+alpha)`,
`z3 = 2 zeta/(2+alpha)`, `zeta = z3 - h` (checked, `kinetic_energy_of_the_height_motion`). With
`varpi = Lz` and `mu = 2 alpha/(2+alpha)`:

    H = p_r^2/4 + varpi^2/(4 r^2) + p_z^2/(2 mu) - 1/(2 r) - 2 alpha/rho,   rho^2 = r^2 + zeta^2.

Two degrees of freedom `(r, p_r, zeta, p_z)` at fixed `E < 0` and `varpi > 0`. The only scale invariant
parameters are `alpha` and `kappa = varpi^2 |E|`. Put `c = 1 + 4 alpha`, `k = 2 + alpha`.

- **Pair energy.** `H_b = p_r^2/4 + varpi^2/(4 r^2) - 1/(2 r)`. This is the Kepler energy of the
  relative motion of the pair (reduced mass 1/2, separation `2r`).
- **Margin.** `u = H_b - E` and `w = E - H_b = -u`.
- **Binary elements.** `E_b = -1/(2a)`, `a = 2 (J + varpi)^2`, `n = 1/(2 (J+varpi)^3)`,
  `1 - e^2 = 4 kappa_b` where `kappa_b = varpi^2 |E_b|`.

**Orientation of the names in the request.** The request writes the box as `(alpha, varpi^2 |E|)`. I read
`varpi` as `Lz` and `alpha` as `m3/m`. If the intended `alpha` is the inverse (J-map), only the labels
move. The request's `(r, p_r)` oscillation is the pair's radial oscillation. Its `w` is discussed in
section 4.

## 1. Claim (1): the section and its transversality (shown)

On `zeta = 0`, with `q = 1/r`:

    p_z^2/(2 mu) = E - H_eff(r, p_r),   H_eff = p_r^2/4 + varpi^2/(4 r^2) - c/(2 r)

(checked, `section_height_momentum_squared`). So

    D = {(r, p_r) : H_eff < E}    is the set where the section {zeta = 0, p_z > 0} exists.

- **Transversal on all of D.** `d(zeta)/dt = p_z/mu > 0` exactly there. It fails exactly on `dD`.
- **Shape.** In `q`, `E + c q/2 - varpi^2 q^2/4 = -(varpi^2/4)(q - q1)(q - q2)` with
  `varpi^2 q1,2 = c -+ d`, `d^2 = c^2 - 4 kappa` (checked, `section_profile_is_a_downward_parabola_in_q`).
  So `D` is nonempty iff **`kappa < c^2/4 = (1 + 4 alpha)^2/4`**. Then `D` is
  `{r- < r < r+, |p_r| < 2 sqrt(E + c/(2r) - varpi^2/(4 r^2))}`, an open topological disc.
- **Boundary.** `dD = {H_eff = E}` is one Kepler ellipse of coupling `c`. It is the orbit with
  `zeta = 0`, `p_z = 0` (third body at the midpoint of the pair, collinear; the Euler type orbit).
  It is invariant, so no other orbit touches `dD`.
- **Area.** The enclosed area is `2 pi J_e` with `J_e = c/(2 sqrt|E|) - varpi`. It is positive iff
  `kappa < c^2/4` (checked, `radial_action_of_the_euler_orbit_is_positive_exactly_on_the_box`). This agrees
  with the discriminant, as it must.

Where (1) is "used": on the open disc `D`. At `dD` it is false (tangency).

**J-r and J-C (hand, both regimes).** On the level `E = H_b + p_z^2/(2 mu) - 2 alpha/rho` and `rho >= r` give
`E >= H_b - 2 alpha/r >= H_eff(r, p_r) >= varpi^2/(4 r^2) - c/(2r)`. So `B(1/r) >= 0`, that is
`r- <= r(t) <= r+` at every time, on every orbit, in both regimes. There is no collision (`r >= r- > 0`,
`rho >= r`), the potential is bounded on the level, so speeds are bounded and the flow is complete.

## 2. Claim (2): the first return map and its area form (shown)

- **Area form.** Let `omega = dp_r ^ dr + dp_z ^ dzeta` and `X` the Hamiltonian vector field, so
  `i_X omega = -dH` (one sign convention). On the level `M = {H = E}`, `dH` vanishes on `TM`, so the
  restriction `omega_M` has `i_X omega_M = 0` and `L_X omega_M = d i_X omega_M = 0`. Let `Phi: U1 -> Sigma2` be
  "flow until the first hit", with hitting time `tau(x)` smooth (transversality). Then
  `d Phi(v) = d phi_tau(v) + (d tau(v)) X`. Since `omega_M` is flow invariant and kills `X`,
  `Phi^* omega_M = omega_M` on `Sigma1`. **This is J-P, shown.** On `zeta = 0` and on `p_z = 0` the form
  `omega` restricts to `dp_r ^ dr`. So `P`, `Q` and the apocentre maps preserve `dr ^ dp_r` (up to the
  global sign) wherever they are defined. `(r, p_r)` are global coordinates on the section.
- **Domain.** `P` is defined on the open subset of `D` of points whose orbit comes back. Smoothness
  follows from transversality and the implicit function theorem.
- **It is not defined on all of `D` in general.** Section 4 shows when it is and is not.

**P is a square.** The reflection `S: zeta -> -zeta, p_z -> -p_z` is a symmetry of `H`. It maps
`Sigma+ = {zeta = 0, p_z > 0}` to `Sigma- = {zeta = 0, p_z < 0}` and fixes `(r, p_r)`. Let `H1` be the flow
map from `Sigma+` to the next crossing of `zeta = 0` downward and `Q = S o H1`, also a self map of `D`
in the coordinates `(r, p_r)`. Then **`P = Q^2`**, and `Q` preserves `dr ^ dp_r` too. So the "single
autonomous map" has a square root. Statements about twist should be made for `Q`. (Float check in section 6.)
Check: the second half is `S H1 S` by the symmetry, so `P = S H1 S H1 = Q^2`, as `S` fixes `(r, p_r)`.

## 3. Regime A, `kappa > 1/4`: an exact barrier, and `P` is a global map on `D` (shown)

Assume `varpi > 0`, `1/4 < kappa < c^2/4`.

**Theorem A.**
(i) On every orbit of the level, for all time, `u = H_b - E >= |E| - 1/(4 varpi^2) > 0`.
(ii) `r- <= r <= r+` and `rho <= 2 alpha/u_min`. The level set is compact and the flow is complete.
(iii) Every orbit other than the Euler orbit crosses `Sigma+` infinitely often in both time directions.
`P` is a smooth, area preserving diffeomorphism of the open disc `D`, and `Q` likewise.

*Proof.*
(i) `varpi^2 q^2/4 - q/2 + 1/(4 varpi^2) = (varpi q - 1/varpi)^2/4 >= 0` (checked,
`pair_energy_floor_from_angular_momentum`). So `H_b >= -1/(4 varpi^2)` at every state, hence
`u >= u_min = |E| - 1/(4 varpi^2) = (4 varpi^2 |E| - 1)/(4 varpi^2) > 0` (checked,
`margin_is_positive_exactly_when_kappa_exceeds_one_quarter`).
(ii) `-2 alpha/rho >= -2 alpha/r`, so on the level `varpi^2/(4 r^2) - c/(2r) <= E`, which is `r` in `[r-, r+]`,
the same interval as `D`. Also `E >= H_b - 2 alpha/rho >= -1/(4 varpi^2) - 2 alpha/rho` gives
`2 alpha/rho >= u_min`. No collision: `r >= r- > 0`, and `rho >= r`.
(iii) Take an orbit that crosses `zeta = 0` upward at a point of `D`. The height force is
`mu zeta'' = -2 alpha zeta/rho^3`, negative for `zeta > 0` (checked, `height_force_pushes_toward_the_plane`).
Suppose `zeta > 0` for all `t >= t0`. Then `zeta` is concave, so `zeta' >= 0` (else `zeta -> -infinity`).
Then `zeta` is nondecreasing and `>= zeta1 > 0` for `t >= t0 + 1`, and `rho <= rho_max` gives
`zeta'' <= -2 alpha zeta1/(mu rho_max^3) < 0` uniformly. So `zeta' -> -infinity`, a contradiction. So it returns
to `zeta = 0`, with `zeta' <= 0`; `zeta' = 0` there would put it in the invariant plane `{zeta = p_z = 0}`
and, by uniqueness, the whole orbit, which is excluded. So it crosses downward. The mirror argument
(`zeta < 0` gives `zeta'' > 0`) returns it upward, with `p_z > 0` for the same reason. Bijectivity: the same
argument backward. `dD` is the invariant Euler orbit and is excluded. QED (modulo J0, J-P).

**Consequences.**
- In regime A the **u-margin needs no KAM and no drift argument.** It is the single inequality (i), from
  `E` and `varpi` alone, with the explicit constant `u_min`. The J-margin and the gap floor
  (`r >= r-`, `rho >= r-`) come from the same two integrals.
- Condition `kappa > 1/4` says `|E| > max over pair states of |H_b|`: the total energy is lower than
  the most bound pair with this angular momentum. A circular pair has `kappa_b = 1/4`; an eccentric one has
  `4 kappa_b = 1 - e^2 < 1`. So regime A means: the third body carries real binding energy by itself.
- In regime A, `w = E - H_b <= -u_min`. **`w` never approaches 0**, so claim (3) is empty there.
- The rational test is exact: `varpi^2` and `|E|` are algebraic numbers of known form, and `4 varpi^2 |E| > 1`
  is decidable (the repo's sign machinery).

## 4. Regime B, `0 < kappa < 1/4`, and what is wrong with claim (3)

Here `u >= 0` is not an integral. `H_b` can be below `E` somewhere on the level (`min H_b = -1/(4 varpi^2) < E`),
so z-escape is energetically allowed. `D` is still a disc, since `kappa < 1/4 < c^2/4`.

**4.1. "`w` at the crossing" is not small, and `w -> 0^-` is not a limit in the section chart.**
At `zeta = 0` the quantity `E - H_b(r, p_r) = p_z^2/(2 mu) - 2 alpha/r` is at least `-2 alpha/r`. Nothing
makes it near 0 at a crossing, and it is positive at some points of `D`. The z-motion is not Keplerian at
the crossing: the third body is at distance `r` from both bodies. The asymptotic energy `w` is a property of
the whole leg, not of the crossing state.

**4.2. The natural chart is the apocentre section (exact).** Let `Sigma_a = {p_z = 0, zeta > 0}`. It is
transversal (`zeta'' < 0`). Where `p_z = 0` the energy balance gives (checked,
`apocentre_energy_is_the_apocentre_height`)

    w = E - H_b(r, p_r) = -2 alpha / rho_a.

So `Sigma_a` is the set `{(r, p_r) : H_b > E and H_eff < E} = D ∩ {H_b > E}`, in the **same** coordinates
`(r, p_r)`, and `lambda` restricts to `p_r dr` again. In this chart `w` is a smooth function and
`w -> 0^-` is the explicit curve `Gamma = {H_b = E}` (apocentre height to infinity). The phase `phi` is the
pair's mean anomaly computed from `(r, p_r)` with `a = 1/(2|H_b|)`, `e^2 = 1 - 2 varpi^2/a`.

**4.3. Theorem B: in regime B, `P` is undefined on a nonempty open subset of `D` (shown).**
Let `alpha > 0`, `varpi > 0`, `0 < kappa < 1/4`. Write `y = 1/zeta`, `K = p_z^2/(2 mu)`, `pz' = F` with
`F rho^3 = -2 alpha zeta`, `zeta' = p_z/mu`.

*Step 1 (far escape, checked with `lasts`).* For `zeta > 0`, `rho >= zeta` gives `F >= -2 alpha y^2`
(`far_force_bound`). Then `e = K - 2 alpha y` never falls while `p_z > 0`, and if `e(0) >= e0 > 0` and
`s0^2 < 2 mu e0`, then `p_z > s0` for all `t >= 0` (`far_escape_energy_never_falls`). So
`zeta >= zeta(0) + s0 t/mu -> infinity` and `zeta` never returns to 0 (J-L).

*Step 2 (such states exist on the level).* In regime B, `min H_b = -1/(4 varpi^2) < E`
(`pair_can_sit_below_the_total_energy_exactly_in_regime_b`). Take a pair state with `h = H_b < E`, put
`g = E - h > 0`, take `zeta >= 2 alpha/g`, `p_z > 0` with `K = g + 2 alpha/rho`. Then `e(0) > 0`
(`far_start_height_covers_the_pull`, `far_start_has_positive_escape_energy`). The set
`U = {zeta > 0, p_z > 0, K - 2 alpha/zeta > 0}` is open in the level and nonempty.

*Step 3 (they came through the section; J-B, hand).* Take a state in `U` at `t = 0` and follow it backward.
If `zeta > 0` on all of `(-infinity, 0]`, then `zeta'' < 0` there, so `zeta'` is nonincreasing in `t`, and
`zeta'(t) >= zeta'(0) > 0` for `t < 0`; then `zeta(t) <= zeta(0) + zeta'(0) t -> -infinity`, a contradiction.
So there is a last zero `t* < 0`, with `zeta > 0` on `(t*, 0]`. There `zeta'(t*) >= 0`, and `zeta'(t*) = 0`
would put the orbit in the invariant plane `{zeta = p_z = 0}`, which it is not in. So the orbit crossed
`Sigma+` at `x = (r, p_r)(t*)`, in `D`, and after that it stays in `zeta > 0` forever. `P(x)` is undefined.

*Step 4 (open).* Flowing from `x` to the state in `U` takes time `-t*` with `zeta > 0` in between. By
continuity of the flow and transversality at `x`, every `x'` in `D` near `x` also has `zeta > 0` on
`(0, -t*]` and lands in the open set `U`. So the escape set of `D` contains an open neighbourhood of `x`.

*Consequence for the margin.* On these orbits, from `t = 0` on,
`u = 2 alpha/rho - K <= -e0 + 2 alpha (1/rho - 1/zeta) <= -e0`, as `rho >= zeta`: `u` stays negative. So in regime B **no uniform u-margin holds on all of `D`**, for an
open set of starts, and among them rational ones (4.4). These orbits are escapes, not bounded orbits; this
refutes nothing about bounded orbits, but it shows the margin must come from where the start is in `D`.

Together with Theorem A: **`P` is defined on all of `D` iff `kappa > 1/4`**, except the boundary value
`kappa = 1/4`, which is not decided here (`u >= 0` holds, with infimum 0; parabolic escape is not excluded).

**4.4. Two explicit one-leg barriers, and a rational escape witness (shown).**
Let `T = (r-^2 + zeta^2)^(-1/2)`. As `r >= r-` (J-r), `rho T >= 1` (`section_distance_beats_the_floor`) and
`F >= -2 alpha zeta T^3` for `zeta >= 0` (`section_force_bound`). Then `e_- = K - 2 alpha T` never falls while
`p_z > 0` and `zeta >= 0` (`section_escape_energy_never_falls`). At the crossing `T = 1/r-`.

- **Escape barrier.** `D_esc = {x in D : E - H_eff(x) > 2 alpha/r-}`. Every `x` in it escapes in its first leg,
  with `p_z > s0` for all time, and `u <= -e_-(0)` for all `t >= 0`
  (`escaping_orbit_has_negative_margin_for_all_time`, using `1/rho <= T`). Since
  `max_D (E - H_eff) = d^2/(4 varpi^2)` and `1/r- = (c + d)/varpi^2`, `D_esc` is nonempty iff
  `d^2 - 8 alpha d - 8 alpha c > 0`. That needs `alpha < 1/12` (`explicit_escape_region_needs_small_al`).
  For `alpha >= 1/12` Theorem B still holds, through the far set `U` instead.
- **Return barrier (J-S, hand).** `D_ret = {x in D : E - H_eff(x) < 2 alpha/r+}`. Let
  `e_+ = K - 2 alpha/sqrt(r+^2 + zeta^2)`. The same computation with `r+` in place of `r-` gives
  `d e_+/dt = 2 alpha zeta zeta' ((r+^2 + zeta^2)^(-3/2) - rho^(-3)) <= 0` while `zeta zeta' >= 0`. If
  `e_+(0) < 0`, then while rising `sqrt(r+^2 + zeta^2) <= R = 2 alpha/(-e_+(0))`, and after the top `zeta` only
  falls. So `rho <= R` while `zeta > 0`, and `zeta'' = -(k/rho^3) zeta` with `k = 2 + alpha` has
  `k/rho^3 >= k/R^3`. By Sturm, `zeta` has a zero in `(0, pi sqrt(R^3/k)]`, crossed downward (not in the
  invariant plane). So **`H1`, hence `Q`, is defined on `D_ret`**, with an explicit time bound.
  `D_ret` contains a collar of `dD` (where `E - H_eff -> 0`). It is all of `D` iff
  `d^2 + 8 alpha d - 8 alpha c < 0`, which forces `kappa > 1/4`
  (`global_half_return_barrier_only_in_regime_a`), as Theorem B requires.
- **Collar of `dD` (hand).** For `x` near `dD` the half return time is bounded and the orbit stays near the
  invariant Euler orbit, so `Q(x)` is near `dD`, in `D_ret` again. So `P = Q^2` is defined on a collar of `dD`.
  `P` is partial in regime B, with a nonempty open domain and a nonempty open complement.
- What is left is the band `2 alpha/r+ <= E - H_eff <= 2 alpha/r-` and later legs. That is **L2b**, and
  nothing in the c1-drift route needs its full answer.

**Rational witness** (all checked exactly). `alpha = 1/20`, `varpi = 1`, `(r, p_r, zeta, p_z) = (5/6, 0, 0, 1/6)`.
Then `c = 6/5`, `mu = 2/41`, `H_eff = -9/25`, `K = 41/144`, `E = -271/3600`, `kappa = 271/3600 < 1/4`.
`B(q) = E + 3q/5 - q^2/4 < 0` for all `q >= 5/2`, so `1/r- < 5/2` and `e_-(0) > 41/144 - 1/4 = 5/144`, and
`(1/18)^2 < 2 mu (5/144)`. So **for all `t >= 0`: `p_z >= 1/18`, `zeta >= 41 t/36`, the orbit never returns to
the section, and `u <= -5/144`.** (Float run, evidence only: at `t = 2000`, `zeta = 5205`, `min p_z = 0.127`,
`u = -0.165`, energy drift `1.5e-11`.)

**4.5. Where invariant circles can live in regime B (orientation for L6).** The escape set sits where
`E - H_eff` is large, toward the centre of `D`. The collar of `dD` returns. An invariant circle of `P` in `D`
saturates to an invariant 2-torus in the level. A circle `Gamma` near `dD` bounds, with `dD`, an annulus whose
saturation is a compact invariant solid torus around the Euler orbit. There `rho <= rho_max`, so at every turn
(`p_z = 0`) the margin is `u = 2 alpha/rho_a >= 2 alpha/rho_max` (4.2; this is `c1-b3`'s `u = B/s`), and close
to the Euler orbit even `u = 2 alpha/rho - K >= 2 alpha/r+ - o(1)` at all times. So **near `dD` the margin is
automatic** once a circle exists. That is a Moser twist problem at the binding orbit, a different mechanism
from the Kepler-map twist of claim (3). It is **L6**: (i) the Hill equation `zeta'' = -(2 + alpha) zeta/r(t)^3`
along the Euler orbit is elliptic (floats: mostly yes, section 6), (ii) the first Birkhoff twist coefficient
of `P` at `dD` is not zero, (iii) Moser's theorem. Neither (i) nor (ii) is shown.

**4.6. The form "`phi' = phi + tau(w) + O(1)`" is false as written.** Near escape the energy kick `f`
moves `w` to `w' = w + f(phi)`, and the phase advances by the leg time at the **new** energy. The honest
form is the Kepler map `phi' = phi + tau(w')`. Then the difference `tau(w') - tau(w)` is not `O(1)`:
for `w = -t^-2`, `w' = -t^-2/4` (`f = (3/4) t^-2 -> 0`) the difference is `7 C t^3`, unbounded (checked,
`tau_at_the_old_w_leaves_a_remainder_that_is_not_bounded`). So `+ O(1)` needs `f = O(|w|^(5/2))`, which is
the chaos border (4.8), not a uniform bound.

**4.7. The twist is nondegenerate in the right form, and exact in the decoupled model.** The unperturbed
leg is the rectilinear Kepler orbit in the field of mass `k` for the reduced mass `mu`. Its time to go up
and back to the plane is `T(w) = C |w|^(-3/2)`, `C = 2 pi alpha^(3/2)/sqrt(2 + alpha)` (J-K; float check:
`26.32` measured against `26.11` predicted at `w_a = -0.268`; `13.50` against `13.19` at `-0.423`).
With `t = |w|^(-1/2)`: `dT/dw = (3/2) C t^5` (checked, `leg_time_derivative_in_w`). The phase advance of the
pair over a leg is `tau(w) = n(J(w)) T(w)` with `dJ/dw = -1/n`, `dn/dJ = -3 a n^2`
(checked, `mean_motion_derivative_is_minus_three_a_n_squared`). Then

    dtau/dw = n C |w|^(-5/2) (3/2 + 3 a |w|)  >=  (3/2) n C |w|^(-5/2).

Both terms have the same sign, so there is **no cancellation at any `w`**, not only as `w -> 0^-`
(checked, `decoupled_twist_is_sign_definite_for_every_w`). On a compact box `n >= n_min > 0` and the
constant `c = (3/2) n_min C` is explicit. In the twist-map form the monotonicity is exact: `d phi'/d w =
tau'(w')` since `dw'/dw = 1` (kick first, then drift).

**4.8. Twist near escape does not give KAM near escape.** The kick has size `F`, set by the passage of the
third body through the pair's midplane at distance `r` from each body. The kick is of order `alpha` times a
function of the pair's eccentricity, with no exponential smallness (the passage time and the pair period are
both of order `r^(3/2)` for `alpha` of order one). The standard nonlinearity parameter is
`K(w) = |tau'(w)| F ~ F |w|^(-5/2)`. It exceeds 1 for `|w| < w_b ~ F^(2/5)`. Invariant circles of the
true map exist at best for `|w| > w_b`, not as `w -> 0^-`. There the near-escape region is a chaotic layer,
which is the Kepler-map picture (recalled, not read).

**Float evidence for the size of `F`** (one half map, apocentre chart, `E = -1`):

| alpha | kappa | w | e of the pair | observed `w' - w` over 8 phases |
| --- | --- | --- | --- | --- |
| 1 | 0.1 | -0.2 | 0.8 | `-0.81` to `-27` (huge, non perturbative) |
| 0.3 | 0.249 | -0.05 | 0.23 | `-0.06` to `-0.60` |

The kick is larger than `|w|` in both runs. This is a guess at the size, not a bound.

**4.9. Where the twist is a statement about the half map.** The kick happens at the midplane crossing,
in the middle of `Q`. In the apocentre chart the model gives

    d phi'/d w = (1/2) tau'(w) + (1/2) tau'(w') (1 + (1/2) f_phi tau'(w)),

which stays positive only while `|f_phi| tau'(w) / 2 < 1`, that is while `K` is below about 2. Monotone
twist is section dependent. After the kick (the section `zeta = 0`, or the post kick section) it is the
exact `tau'(w')` of 4.7. So the sign and the size of the twist depend on the chart, and the chart-free
statement is about the rotation number of invariant circles as a function of enclosed area. Hand
derivation in the model, not proved for the real flow.

## 5. Comparison with Hu et al. (quoted, not read)

From the snippets seen, their condition (1.2) is `1/2 < varpi^2 |h| < (1 + 4/alpha)^2/2`. Under J-map
(`alpha -> 1/alpha`, `kappa -> 2 kappa`) it is exactly my `1/4 < kappa < (1 + 4 alpha)^2/4`. So the lower
bound is my barrier threshold and the upper bound is my nonemptiness of `D`. Their condition says the energy
surface is a compact sphere like surface. Their Theorem 2.3 says the Euler orbit (`zeta = z = 0`) is the
binding of an open book with disc-like global surfaces of section, and a brake orbit adds a Hopf link
whose pages are annulus-like. My `D` is a disc whose boundary is that Euler orbit and my Theorem A gives
the global-section property directly. I **infer** that `D` is one of their pages. I did not check their page
definition. They also say "energies above the critical level" is the noncompact case with twist estimates
near infinity (abstract of the 2026 paper). That is my regime B, with the critical level at `kappa = 1/4`.
I did not read how they define the twist or what uniformity they get. **No claim here uses either paper.**
Annulus-like sections would be useful if one wanted to cut out a brake orbit; they are not needed for the
barrier.

## 6. Float evidence (guesses, not proofs)

At `alpha = 1`, `E = -1`, `kappa = 0.3` (regime A, `u_min = 0.1667`):

- Four starts in `D` all returned. Along each leg the observed minimum of `u` was `0.378`, `0.584`,
  `0.640`, `0.608`, all above `u_min`.
- The finite difference Jacobian of `P` had `det = 1.0000002`, `1.0000000`, `0.99999999`, `1.00000001`.
- Return times `7.9` to `12.5`.

At `alpha = 1`, `kappa = 0.1` (regime B): apocentre height `zeta_max = 7.443` against `2 alpha/|w_a| = 7.455`
and `4.694` against `4.729`, consistent with 4.2. The first return was not `T`, the rectilinear period,
but the sum of the two leg times, since the negative side leg has a different energy. This matches the
`P = Q^2` picture.

**Hill equation along the Euler orbit (for L6).** Monodromy `M` of `zeta'' = -(2 + alpha) zeta/r(t)^3` over
one period of the Euler orbit (`varpi = 1`). `det M = 1` to 6 digits in every run; elliptic iff `|tr M| < 2`.

| alpha \ kappa | 0.05 | 0.1 | 0.2 | 0.3 | 1.0 |
| --- | --- | --- | --- | --- | --- |
| 1/20 | -1.907 | 0.550 | 1.435 | -0.689 | (D empty) |
| 0.3 | 0.917 | 1.703 | -1.109 | -1.995 | 1.582 |
| 1 | -0.967 | **-2.0001** | -0.899 | 0.315 | 1.852 |
| 2 | -0.994 | 0.532 | 1.738 | 1.996 | 0.594 |

Mostly elliptic, with resonance tongues where `|tr M|` touches 2 (`alpha = 1`, `kappa = 0.1` is at or just past
the edge). So L6 (i) is a computable, parameter dependent condition, not a uniform fact. Guesses only.

## 7. The corrected claim and its reductions

**Corrected claim (1).** As stated, on `D`, with the explicit box condition `kappa < (1 + 4 alpha)^2/4`.
Proved (section 1).

**Corrected claim (2).** `P = Q^2`, both preserve `dr ^ dp_r` (J-P, shown in section 2). `P` is defined on all
of `D` **iff** `kappa > 1/4` (Theorem A and Theorem B; `kappa = 1/4` open). For `0 < kappa < 1/4`, `P` is
defined on a collar of `dD` (hand, 4.4) and undefined on a nonempty open set (Theorem B), which for
`alpha < 1/12` contains the explicit set `D_esc`. "The first-return map is defined there" is therefore true
only if "there" is read as a subset of `D` such as `D_ret ∩ Q^(-1)(D_ret)`.

**Corrected claim (3).** On a compact box `B` in `{alpha > 0, 0 < kappa < 1/4}`, in the apocentre chart
`(w, phi)`, the half map has the form `w' = w + f`, `phi' = phi + tau(w') + g`, with
`tau' >= c |w|^(-5/2)` and `f, g` small in `C^1` compared with `|w|^(-5/2)`. The part "`tau'` has the
sign and size `c |w|^(-5/2)`" is proved in the decoupled model (4.7). **The uniform `C^1` control of
`f, g` is open**, and is not true near `w = 0` on a box where `F > 0` (4.8). Instead one needs an
explicit border `w_b(B)` and the claim on `-w_max <= w <= -w_b`.

The reductions, none of them proved here:

- **L2b.** The exact domain of `P` in the middle band `2 alpha/r+ <= E - H_eff <= 2 alpha/r-` and over later
  legs. (First pass: "L2, escape set nonempty, float only". The nonemptiness and openness are now Theorem B.)
- **L3.** The Kepler map normal form of the half map with `C^1` remainders. Needs a `C^1` scattering
  estimate through the midplane at parabolic energy (a McGehee type blow up at infinity).
- **L5.** `F` and the border `w_b`. A bound `F <= F_max(alpha, e)` with a computable constant is
  the first estimate. Then the KAM theorem for twist maps (a posteriori, with `K < 1` margin) can be
  applied for `|w| > w_b` only.
- **L6 (new, the better target for strategy B).** Moser twist at the Euler binding orbit `dD`: ellipticity of
  the Hill monodromy (a validated 2 by 2 integration per parameter point) and a nonzero first Birkhoff twist
  coefficient. It gives invariant circles in every collar of `dD`, hence compact invariant solid tori and a
  margin `2 alpha/rho_max` at every turn, for starts inside them. It needs no control at parabolic energy.

## 8. What the `--sorries` run lists

`uv run chemlean --sorries` on the chem file lists four: `L2b`, `L6`, `L3`, `L5`. The other 28 theorems pass
(32 in all). J0 and J-P are no longer `sorry`: J-P is proved by hand in section 2 and J0 is a hand join.
The `lasts` proofs rest on the force bounds given `throughout`, which are proved as separate theorems (J-L).

## 9. Consequences for c1-drift

1. In the isosceles class with `kappa > 1/4`, the margin is uniform in the trip index, for every orbit,
   by one inequality from the integrals. Neither summing losses nor KAM is needed. Measure-zero class.
2. For `kappa < 1/4` there is **no margin uniform over all starts in `D`**: an open set of starts, rational
   ones included (exact witness in 4.4), escape with `u <= -const` for all time. Any margin must depend on
   where the start lies in `D`. This is a sharp statement of what strategy B can hope for in regime B.
3. Near escape, the twist is large but so is the kick (floats), so "twist near escape gives the margin" is not
   supported. The usable range for that route is `|w| > w_b` (L3, L5).
4. The better route is L6: invariant circles near the Euler orbit `dD`, where the margin at turns is
   automatic. It replaces parabolic-energy analysis by a Birkhoff normal form at one periodic orbit.
5. "A single autonomous map" survives (section 2), but `P` is the square of `Q`.
