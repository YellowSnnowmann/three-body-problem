# b4-r-return-negative-side: the negative instance for confinement, near an Euler start

Serves nodes **R** and **M0** of [LEAF_B.md](../../LEAF_B.md) (residual `r-return-r16`). Kind:
new-math (the negative side of `m0-recurrence-excludes-nothing`, an audit of Part B of
[b4-r-return-case-two-dichotomy](b4-r-return-case-two-dichotomy.md), and the bounded reading of
the recurrence question).

Files: this note and [`b4-r-return-negative-side.chem.py`](b4-r-return-negative-side.chem.py).

**Status: reduced.** Part (a) has one genuinely open step, stated exactly; two cheap escapes (the
homothetic Euler family, and the collinear `E = 0` slice) are **excluded**; the collinear `E < 0`
case near the rigid rotation is **not decided**. Part (b) is settled in
both the unbounded and the bounded readings, up to one caveat about collision orbits. The program
is sound: 29 theorems, **7 named `sorry`s**, no false claim (`--sorries`; a false variant is
refused). `status=proved` and `strict_closed=true` are **false**.

## 1. The lemma, and the exact form of "leaves R <= S1"

The named `sorry` `a_rational_start_that_is_not_confined_exists_next_to_a_confined_one` of
[m0-recurrence-excludes-nothing](m0-recurrence-excludes-nothing.md) asks for an exact rational
start that is **not** confined (`sup_t R = infinity`) next to a confined one. The confined starts
found there are the symmetric Euler rigid rotations (section 4 of that leaf). M0 of `LEAF_B.md` is
the `Pi_1` statement `NB(d, S1)`: for all `t`, every gap `>= d` and `R <= S1`. The negative
instance for M0 with no hit is an exact rational start with `sup_t R > S1` at least.

**Lemma b4-r-return-negative-side.**

* (a) Exhibit an exact rational start near an Euler start that provably leaves `R <= S1`.
* (b) Exhibit a rational start for which recurrence fails, or prove every rational start recurs.

The earlier draft split (a) into two alternatives ("prove the Euler unstable manifold is
unbounded" and "certify a finite-time reachability `R > S1`"). They are the same **kind** of
statement, a global nonlinear excursion, and the first is the stronger: exceeding the section once
already makes the start a negative instance for M0, while unboundedness makes it a non-confined
start in the parent's sense. Both need the same non-perturbative ingredient; section 4 states the
open core once.

## 2. Part (a): the section, and the exact excursion criterion

### 2.1 The section S1, exactly

For the equal-mass collinear Euler start at scale `a`, with the hit distance `d = 1/1000` of the
problem, the constants of `fact_what_is_left` give

    W = 5/(4a),  S_mass = 3,  rho = 24a/5,  K = 3,  L^2 = 5a,  mu12 = 1/2,  muf = 2/3,  Tbar = 3000,
    jm^2 = (2 L^2 + 4 mu12 rho^2 Tbar)/muf^2,   C = 6 K rho + jm^2,
    S1(a) = max(8 rho, 2 C / K) = (363/5) a + 207360 a^2.

Checked exactly (`the_section_size_is_this_quadratic_in_the_scale`,
`the_section_size_for_the_unit_euler_start_is_this_exact_fraction`, `S1(1) = 1037163/5`,
`the_section_size_for_the_m0_start_is_this_exact_integer`, `S1(5) = 5184363`). The quadratic term
`207360 a^2` comes from `rho^2 Tbar = (24a/5)^2 (3000)`: it is the crude bound, and it dominates
for order-one scales.

### 2.2 The criterion (new, exact)

A start at scale `a` has `R = a r` for its scale-invariant ratio `r = R/a`, and
`S1(a) = a (363/5 + 207360 a)`. Hence, for `a > 0`,

> **`R > S1(a)`  <=>  `r > 363/5 + 207360 a`.**   (`the_excursion_criterion_is_this_ratio_inequality`)

The threshold `363/5 + 207360 a` is increasing in `a`, so its infimum over scales is
**`363/5 = 72.6`** (`the_minimal_excursion_ratio_is_363_over_5`). Consequences, all exact:

* Any certified negative instance for M0 must reach an excursion ratio above `363/5`.
* The crude section is **not** a fatal obstruction at a small scale: for a ratio `r0` the violating
  scales are `a < (r0 - 363/5)/207360`. At `a = 1/1000` the threshold ratio is
  `363/5 + 2592/12500 = 910092/12500`, about `72.807` (`the_excursion_criterion_scale_window`).

So the target is exact, and modest at small scale: a ratio above `72.6`, not the `~10^5` that the
unit scale suggests. The earlier draft left this qualitative.

## 3. Part (a): the two cheap routes are excluded

### 3.1 The homothetic Euler family has no confined member

The one-parameter Euler family of *homothetic* starts (equal masses, half-spacing `a > 0`, radial
speed `lam = S'(0)`) has `I = 2a^2`, `U = 5/(2a)`, and energy

    E = (1/2) I lam^2 - U = a^2 lam^2 - 5/(2a),   kappa = U/I = 5/(4a^3),   E = 0 <=> lam^2 = 2 kappa.

(`the_homothetic_energy_is_this_and_the_dichotomy`.) Hence the exact dichotomy:

* `E >= 0` (`lam^2 >= 5/(2a^3)`): **escape**. The closed form `S(t)^(3/2) = 1 + (3/2) lam t` (a
  named join from [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md)) gives
  `S -> infinity`, so every gap and `R` tend to infinity; the start is safe and non-confined.
* `E < 0`: **total collision** at a finite time. The radial energy `E_rad = lam^2/2 - kappa < 0`
  turns the motion at `S_max = kappa/(-E_rad)`, then it falls to `S = 0`. So `sup_t R` is finite
  but the orbit **hits**.

Exact rational witnesses. At `E = 0`, for every rational `t > 0`: `a = 5t^2/2`, `lam = 2/(5t^3)`,
positions `(-5t^2/2, 0), (0,0), (5t^2/2, 0)`, velocities `(-1/t, 0), 0, (1/t, 0)`; then
`lam^2 = 5/(2a^3)` and `E = 0` exactly (`the_homothetic_e0_equal_mass_start_is_this_rational_escaping_one`,
`the_homothetic_e0_start_escapes`). At `E < 0`, take `a = 1`, `lam = 1`: `E = -3/2`,
`E_rad = -3/4`, `S_max = 5/3`, and `sup_t R = S_max * (3/2) = 5/2 < 3`
(`the_homothetic_e_neg_start_is_bounded_and_collides`).

> **Obstruction (new).** *Every member of the homothetic Euler family is either an escape or a
> collision. The family has no hit-free confined orbit, so it cannot supply the confined member of
> the required pair. With section 3.2 the collinear `E = 0` slice cannot supply it either. The
> collinear `E < 0` case near the rigid rotation is **not decided here** (section 3.2); if it is
> excluded too, the pair must be built from genuinely planar (angular momentum `L != 0`) orbits.*
> (`the_homothetic_family_has_no_hit_free_confined_member`.)

### 3.2 The collinear `E = 0` slice is excluded too

The sister leaf [b4-f-foundations-e0-gate-and-u2](b4-f-foundations-e0-gate-and-u2.md) (read in
full) proves the collinear `E = 0` dichotomy there (its C5 to C10): the Euler shape on the
collinear circle is a hyperbolic saddle, and **every collinear `E = 0` orbit with `r' > 0` off the
stable set ends in a binary collision of an adjacent pair at a finite time**; the only
non-colliding fate is the homothetic escape, on the codimension-one stable set. So in the
collinear `E = 0` slice there is no hit-free confined orbit near the Euler shape
(`the_collinear_slice_has_no_hit_free_confined_neighbour`, a read join). The required negative
instance therefore **cannot be built in the collinear `E = 0` slice**.

**Scope caveat (the source is the `E = 0` slice only).** It does not cover collinear `E < 0`
orbits near the Euler **rigid rotation** (the `m0` start, which has `E < 0`); the rigid rotation
is itself a collinear, hit-free, confined orbit. So this section excludes the `E = 0` collinear
route, not every collinear route. Whether a collinear `E < 0` start near the rigid rotation can
leave `R <= S1` is **not decided here**; the open core may be planar or collinear.

### 3.3 Why the local argument cannot reach the section

The instability proof gives only a rational start that leaves a fixed **ball** `U` about the
equilibrium (`a_rational_start_leaves_a_small_ball_near_euler`). The linearised flow certifies
growth only while the perturbation is small, i.e. an excursion ratio of order **one**; the required
ratio is above `363/5` (section 2.2). So "leaves `U`" does not give "leaves `R <= S1`", and no
argument using the linearisation (or any finite-order expansion at the equilibrium) can supply the
section. This is the honest content of the gap of Part B of `b4-r-return-case-two-dichotomy`,
restated in the exact ratio scale.

## 4. Part (a): the open core

> **Open (`the_negative_instance_needs_a_planar_escape`).** Prove the Euler **rigid rotation**'s
> unstable manifold is unbounded, i.e. contains a hierarchical escape, or certify an excursion
> ratio above `363/5 + 207360 a` for an exact rational start. The collinear `E = 0` route is
> excluded (section 3); the collinear `E < 0` case near the rigid rotation is **not decided**, so
> the escape may be planar or collinear, and if planar it must form a hierarchy in the plane.

Why no conserved quantity obstructs it. `E < 0`, the momentum (zero) and the spin `L` are the kept
numbers. None of them forbids an escape at `E < 0`: a body may leave at positive energy relative to
the remaining bound pair while the total `E` stays negative (`m2-frozen-reduces-to-M1` section 5 is
an exact such start, in the frozen Case II). So there is no conservation-law obstruction; the
question is genuinely dynamical.

Why a finite `reaches` certificate is not available. Chemlean's validator follows every motion of a
box with a bounded error, but the required time scale is out of range. Its own benchmark follows the
three bodies of the figure of eight for all `6.3259` units of time in about two minutes. The Euler
excursion needs an order-`10^3` time (section 4 evidence), over which a strongly hyperbolic orbit
(the in-plane exponent `lam* = sqrt((1+2 sqrt51)/4) ~ 1.955`) stretches the box by `e^{O(10^3)}`. A
direct `reaches` step to the section is therefore infeasible; a proof must use the hierarchical
structure of the tail (a bound pair plus a far leaver, as in the `m2` bootstrap), not a raw
integration.

**Float evidence (not proof).** A pure RK4 run (planar equal masses, `G = 1`) of the unit-scale
Euler start with a `10^-3` outward kick on the far body's `x`-velocity reaches `R` of order `10^2`
to `10^3` by `t ~ 3000`. The numbers are **step-sensitive** (the motion is chaotic), so they show
only the size, not a trajectory:

| step | `R(1000)` | `R(2000)` | `R(3000)` |
| --- | --- | --- | --- |
| `2 * 10^-3` | 24 | 358 | 647 |
| `1.5 * 10^-3` | 4 | 157 | 279 |
| `10^-3` | 47 | 206 | 274 |

The drift `|dE|` stays below `0.01` against `|E| = 1.25` for the `1.5 * 10^-3` step, but the spread
above is a factor of two and the orbit dips (`R` down to `4` at `t = 1000` in one run): it is not a
clean monotone escape. Some larger kicks (`3 * 10^-2`, `10^-1`) gave smaller maxima in a short
window. This is a float run: it does not certify any rational start, it does not settle escape
versus a large bounded excursion, and the spread shows it is not an enclosure.

### 4.1 Correction carried in

This leaf stands by the correction of the earlier draft to Part B of
`b4-r-return-case-two-dichotomy`: the local saddle argument gives only a start that leaves a small
ball, not a start with `R` above `S1`. The step to `S1` is not a local linear fact. The conclusion
is probably true (the float run), but it is unproved; no rational start is decided either way.

## 5. Part (b): the recurrence question

Two readings, both now settled (up to one caveat).

* **Unbounded reading — SETTLED.** An exact rational start with `sup_t R = infinity` that is
  non-recurrent. Two exact witnesses: (i) the `E = 0` homothetic Euler start of section 3.1
  (`the_homothetic_e0_equal_mass_start_is_this_rational_escaping_one`,
  `the_homothetic_unbounded_start_is_non_recurrent`); (ii) the `m2` section 5 start (read;
  `the_escaping_start_of_the_m2_leaf_is_nonconfined`). So "every rational start recurs" is **false**.
* **Bounded reading — SETTLED, permissive form.** There is an exact rational start with
  `sup_t R < infinity` that is non-recurrent: the `E < 0` homothetic Euler start (`a = 1`,
  `lam = 1`; `sup_t R = 5/2`). Its phase curve is simple until the total collision: the radial pair
  `(S, S')` runs out to `(S_max, 0) = (5/3, 0)` and back, so it returns through `S = 1` only once,
  with the opposite radial speed `-1`, and reaches the start phase-point only at `t = 0`
  (`the_homothetic_bounded_start_is_non_recurrent`,
  `recurrence_fails_for_the_homothetic_bounded_start`). **Caveat:** this witness ends in a total
  collision, so it is not admissible under the tree's NOHIT. The **hit-free** bounded reading
  therefore stays open (`the_bounded_hit_free_recurrence_alternative_is_open`): whether there is a
  hit-free rational start with `sup_t R < infinity` that is non-recurrent, or every such start
  recurs. A finite-measure argument cannot decide it (the exceptional null set may contain every
  rational start).

Part (b) does not settle part (a): none of the witnesses is near an Euler rigid rotation.

## 6. Joins made by reading, and sources

Joins that no program checks (the `sorry`s of the program):

* **J1.** The Euler characteristic polynomial `lam^2 (4 lam^2 + 5)^3 (16 lam^4 - 8 lam^2 - 203)/1024`.
  A computer-algebra (sympy) computation, not re-derived in chemlean.
* **J2.** The intermediate value theorem.
* **J3.** The first Lyapunov method: a positive-real-part eigenvalue gives a neighbourhood `U` and
  an open, dense set of starts that leave `U`. Textbook; same fact as the case-two-dichotomy leaf's
  `a_hyperbolic_periodic_orbit_has_nonconfined_nearby_starts`.
* **J4.** The closed form `S(t)^(3/2) = S0^(3/2)(1 + (3/2) mu t)` of the homothetic radial law, and
  the finite-time total collision for `E < 0`. Read from `f3-exact-homothetic-clearance`; the two
  secondary facts (escape cube law, `S_max = kappa/(-E_rad)`) are shown in the program.
* **J5.** The collinear `E = 0` dichotomy of `b4-f-foundations-e0-gate-and-u2` (its C5 to C10),
  read, not re-run.
* **J6.** The numbers of `m2-frozen-reduces-to-M1` section 5 and its bootstrap, read, not re-run.
* **J7.** The open core of part (a).

Sources, with read status:

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| [m0-recurrence-excludes-nothing](m0-recurrence-excludes-nothing.md) and its `.chem.py` | read |
| [b4-r-return-case-two-dichotomy](b4-r-return-case-two-dichotomy.md) and its `.chem.py` | read |
| [m2-frozen-reduces-to-M1](m2-frozen-reduces-to-M1.md) section 5 | read |
| [b4-f-foundations-e0-gate-and-u2](b4-f-foundations-e0-gate-and-u2.md), C.1 to C.5 | read in full |
| [f3-exact-homothetic-clearance](f3-exact-homothetic-clearance.md) | read in full |
| [b4-f-foundations-euler-clearance-and-u1](b4-f-foundations-euler-clearance-and-u1.md) | read in full |
| [r2-g7-f3-U1-stable-set-nowhere-dense](r2-g7-f3-U1-stable-set-nowhere-dense.md) | read |
| `three_bodies/fact_what_is_left.chem.py` (S1, rho, C, K, jm^2) | read |
| `three_bodies/the_end_state.chem.py` (S1, STAY, NOHIT) | read |
| `three_bodies/general_theorem.chem.py` (d = 1/1000) | read in part |
| `chemlean/examples/follow_an_orbit.chem.py` and `docs/specs/orbits.md` (the `reaches` limits) | read |
| Lyapunov instability; Fenichel; Hirsch-Pugh-Shub | **quoted, not read** (J3) |
| Routh / Wintner on homothetic motion | **quoted, not read** (J4) |
| Instability of the Euler orbit (any paper) | **not read**; the exponent is re-derived here |

No outside paper is used. Nothing rests on a source only quoted except the named textbook
`sorry`s J2, J3, J4. No float run is used as proof; the run in section 4 is marked as evidence.

## 7. Checks run

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-r-return-negative-side.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-negative-side.chem.py
```

Both report exactly:

    b4-r-return-negative-side: the negative instance for confinement near Euler
    ... : not finished (29 theorems; resting 10 on sorry, 10 on assumptions)

`--sorries` lists seven named steps: `intermediate_value_theorem`,
`the_euler_floquet_factor_is_the_reduced_quartic`, `first_lyapunov_method_and_the_unstable_cone`,
`the_collinear_slice_has_no_hit_free_confined_neighbour`,
`the_escaping_start_of_the_m2_leaf_is_nonconfined`,
`the_bounded_hit_free_recurrence_alternative_is_open`, `the_negative_instance_needs_a_planar_escape`.
**Soundness spot-check:** a deliberately false variant (`910092/12500` replaced by the wrong
`911967/12500`, and `363/5 < 72`) was refused, so the passing theorems are not vacuous. The
`--sorries` check on `three_bodies/general_theorem.chem.py` was **not** run: no file there was
changed and this leaf is not joined into it. Full-tree ruff/pytest belong to the final judge.

## 8. Status

**reduced.** Part (a): the section is `S1(a) = (363/5) a + 207360 a^2` and the criterion is the
exact ratio inequality `R/a > 363/5 + 207360 a` (infimum `363/5`); the homothetic Euler family and
the collinear `E = 0` slice are **excluded** as sources of the pair, so the open core is a
hierarchical escape (planar, or collinear `E < 0`, which the `E = 0` source does not decide),
stated exactly. No escape is proved; the float run is evidence only. Part (b):
settled in both the unbounded and the bounded readings (the bounded one via a colliding witness),
the hit-free bounded reading open. `strict_closed` is **false**: the open core and the named
`sorry`s remain. No theorem is weakened, no bound widened, no case dropped, and no refutation is
treated as closure of a parent.
