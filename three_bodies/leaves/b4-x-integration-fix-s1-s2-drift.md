# b4-x-integration-fix-s1-s2-drift: the S1/S2 drift node, corrected and integrated

Group **x-integration**, coverage-completion pass, **second pass of this leaf**. It covers the
inventory residuals **x-integration-r29 .. r41** of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11
(S1 DR; spin/energy drift; endpoint; compact launch; tidal; averaging; S2 tail; Q_II; the 183
ungated levels; the validated segment; the exit section and exit margin; infinite switches).

Program: [`b4-x-integration-fix-s1-s2-drift.chem.py`](b4-x-integration-fix-s1-s2-drift.chem.py).
`uv run chemlean` prints `not finished (55 theorems; resting 14 on sorry, 16 on assumptions)`;
`--sorries` lists exactly the 13 named steps of §6 plus the assembly that calls them; `ruff check`
and `ruff format --check` pass.

**Status: reduced. `strict_closed = false`.** This pass **does not repeat** the first pass of this
leaf. The first pass reduced the node to twelve named `sorry`s and claimed the S1/S2 "drift fix" as
a finished positive result, with the S2 tail reduced to a spin floor it called "equivalent to
`NB(d, S1)`". **Four of its steps are wrong**, and this pass corrects each one with an exact witness
checked in the program and a named owner leaf (§1, §2). It also records that the drift framing for
node S1 is superseded by the bounded-diameter reading of `CORE-c1-drift` §4.1. No theorem is
weakened, no bound widened, no case dropped, and no refutation is used as closure. No rational start
is decided and no tree node is closed.

## 1. What changed

| # | The first pass said | Why it is wrong | Owner leaf / witness |
| --- | --- | --- | --- |
| **C1** | spin drift `ds <= 6.6 C1 a_hi S^(-3/2)` | the spin force is `|s'| = |q x T| <= r |T| <= C1 r^2/R^3`, **two** powers of the pair radius; `C_s = 13.2 C1 a_hi^2` | `b4-s1-excursions-repair-dr-uniform` §2; §2.1 here |
| **C2** | "gap floor `<==>` spin floor: the two questions are one" | the inequality `ell^2 <= 2 mu K r` bounds `ell` **above** by `r`; it gives no floor, and `q=(1,0), v=(2,0)` has `r=1>0`, `q x v=0` | `b4-x-integration-s2-tail` §2, §4; §2.2 here |
| **C3** | H-jump "discharged" by the max-of-gaps section | the max is only **Lipschitz**: it has a **corner** where two gaps tie, so `sigma' != 0` is ill-posed there; H-jump for the **labelled** section is false in the worst case | `b4-s2-tail-exit-section-hjump`; §2.3 here |
| **C4** | "`Q_II` = kind O empty = statement P" and O = "stable manifold of parabolic infinity" | `Q_II` and P are **incomparable**; over the reals the kind-O set is a **Smale horseshoe**, not the parabolic-escape manifold | `b4-s2-tail-qii-rational` §2; §2.4 here |

Two more changes. **The drift framing is superseded.** For the parent `c1`, an additive carry of the
per-trip loss `C S^(-3/2)` cannot keep a uniform margin (`additive_carry_cannot_hold_a_uniform_margin`),
so node S1 is one-excursion certification, and `c1` is *bounded-diameter certification on M1*, not a
drift problem (`CORE-c1-drift` §4.1: "the drift framing is dead"). **Coverage is now owned.** Every
residual r29-r41 has a named owner leaf with a status (§3); this leaf no longer claims to supply
`r33`/`r38`/`r40` on its own.

## 2. The corrections, with witnesses

### 2.1 C1: the spin constant has two powers of the pair radius

`s = q x u`, so `s' = q x T` and `|s'| <= r |T|`. With the tidal bound H1, `|T| <= C1 r/R^3`, hence
`|s'| <= C1 r^2/R^3 = CF/R^3` with `CF = C1 r_+^2` and `r_+ <= 2 a_hi`; so `CF = 4 C1 a_hi^2`, and
the spin drift is `ds <= CF * I_3 <= 4 C1 a_hi^2 * (33/10) S^(-3/2) = 13.2 C1 a_hi^2 S^(-3/2)`. The
first pass used one power (`6.6 C1 a_hi`), valid only while `a_hi <= 1/2`. Programs:
`spin_force_is_quadratic_in_the_pair_radius`, `spin_drift_exponent_three_halves`. The exponent `3/2`
is unchanged; `5/2` for the raw `ds` is still false (program
`five_halves_is_false_and_three_halves_is_sharp`) and survives only as the H3 residual.

### 2.2 C2: the spin floor is sufficient, not equivalent

`a_floored_gap_does_not_force_a_spin_floor` machine-checks the counterexample: a pair with
`q = (1,0)`, `v = (2,0)` has `r = 1 > 0` and `q x v = 0`. The valid direction is one only: a spin
floor `|ell| >= sigma_0` gives the gap floor `d = sigma_0^2/(2 mu_max K)`
(`the_spin_floor_gives_the_gap_floor`, `the_spin_floor_formula_sample`). So the spin floor is a
**sufficient** certificate for `NB(d, S1)`, and refuting it would **not** refute `NB`. An exact
rational state in the region `{gmin >= d, R <= S1}` has zero nearest-pair spin
(`the_region_contains_a_zero_spin_nearest_pair_state`: masses `(1,1,1)`, bodies 1,2 at `(-1,0)`,
`(1,0)` at rest, body 3 at `(0,10)` with velocity `(1,0)`; `r12 = 2` is the least gap,
`ell_12 = 0`, `L = -10 != 0`), so **no function of the state** floors the spin. The missing
equivalence is the named dynamical statement **(CC)**: `the_spin_floor_converse_needs_the_collision_argument`.

### 2.3 C3: the exit section and H-jump

`the_largest_gap_is_continuous_across_a_switch` keeps the true half of the first pass's fix: the
largest-gap section does not jump at a label switch. But it is only Lipschitz:
`the_max_section_has_a_corner_at_a_gap_tie` shows `D = max(t, -t) = |t|` has one-sided difference
quotients `+1` and `-1` at the tie `t = 0` (a corner, not `C^1`), so the transversality predicate
`sigma' != 0` is ill-posed there. The **smooth** section is the sum of squared gaps (the inertia):
`the_smooth_sum_of_squares_section_has_no_corner` shows its one-sided quotients are `+2h` and `-2h`,
both `O(h) -> 0`, so the derivative exists. And H-jump for the **labelled** section is not a size
statement: `the_labelled_section_jump_ratio_is_unbounded` shows the collinear-family jump ratio
`rho(t) = 15/t + 4` exceeds every bound, while the generic ratio `(2h+1)/(h+2) < 2`. So H-jump is a
**finite decision**, not automatic; the smooth section supplies it identically
(`b4-s2-tail-exit-section-hjump`). `the_far_distance_and_the_diameter_differ_by_at_most_the_gap`
keeps the J-TOL tolerance; `the_exit_margin_lipschitz_constants_are_exact` keeps `A(x) := Sigma_A`
with `L_E^2 = 2`, `L_f = 60`.

### 2.4 C4: `Q_II` is not statement P; kind O is a horseshoe

`q_ii_and_statement_p_are_incomparable` machine-checks the logic on finite worlds of starts tagged
`(bounded, homographic)`: `Q_II` = "no unbounded start", `P` = "every bounded start is
homographic"; world `[(bounded, non-homographic)]` makes `P` false and `Q_II` true, and
`[(bounded, homographic), (unbounded)]` makes `P` true and `Q_II` false. So neither implies the
other (`b4-s2-tail-qii-rational` §2b: the first pass's "`Q_II` `<==>` P" is an overclaim).
`kind_o_and_final_departure_are_disjoint` records that the two predicates are exclusive;
`the_compact_tail_cannot_be_kind_o` records that on the compact tail kind O is impossible, so
`Q_II` is exactly "every no-hit no-departure Case-II orbit is a compact tail."
`the_averaged_quadrupole_is_axisymmetric` checks the exact phase average: the four quarter-turn
samples of `cos^2(phi - s)` average to `1/2` for `phi = 0` and `phi = 1/8` turn (`turn()` exact
arithmetic), so the averaged tidal potential is axisymmetric, the averaged outer energy is
conserved, and the leading secular drift vanishes. Over the reals the kind-O set is a Smale
horseshoe, not the parabolic-escape manifold (`b4-s2-tail-qii-rational` §2a, GMPS read).

## 3. Residual coverage (B-NONH-AUDIT section 11)

| Residual | Owner leaf (status) | This leaf |
| --- | --- | --- |
| r29 S1 DR | `b4-s1-excursions-repair-dr-uniform` (proved-conditional), `r2-g1-drift-pointwise-from-integrals` | §2 J-peri; DR exponents 3 / 3/2; C1 |
| r30 spin/energy drift | `b4-s1-excursions-repair-dr-uniform`, `s1-spin-and-energy-drift-whole-excursion` | §2.1; the H3 residual is `b4-s1-excursions-repair-h3-remainder` (no sorry) |
| r31 endpoint | `b4-s1-excursions-repair-true-arc-and-tail`, `s1-escape-and-return-endpoint-hypotheses` | loss `C_L S^(-3/2)`, fresh margin `3j/4`; `5/2` false |
| r32 compact launch / band | `s1-compact-launch-set-interval-validation`, `b4-s1-excursions-grazing-complete-triage` | launch-test scaling `S^(-3/2)`; three-valued band; the regress |
| r33 tidal 2/6/24 | `s1-tidal-force-and-potential-bounds-general`, `b4-s1-excursions-repair-source-inputs` | §4 constants exact, remainder factors `1/2*6`, `1/6*24` |
| r34 averaging remainder | `s1-averaging-remainder-many-revolutions`, `b4-s1-excursions-repair-h3-remainder` | `C S^(-5/2)` shape; zero-energy dominates hyperbolic |
| r35 S2 tail | `b4-x-integration-s2-tail`, `b4-s2-tail-spin-floor-all-time`, `b4-x-integration-tail-arithmetic` (reduced) | §2.2 the floor is one-directional; (CC) named |
| r36 Q_II | `b4-s2-tail-qii-rational` (reduced) | §2.4 horseshoe; `Q_II` not P; averaged drift zero |
| r37 the 183 levels | `s2-switch-gate-all-levels`, `b4-x-integration-s2-tail` §6 | pinch arithmetic; 183/195; turn-margin is a state function |
| r38 validated segment | `b4-s2-tail-validated-segment-and-enclosure` (proved-conditional) | named step (read-only) |
| r39 H-jump / exit section | `b4-s2-tail-exit-section-hjump` (proved-conditional) | §2.3 corner, smooth section, unbounded ratio |
| r40 exit margin + `A(x)` | `s2-exit-margin-lipschitz`, `b4-s2-tail-exit-section-hjump` | `A(x) := Sigma_A`; constants exact |
| r41 infinite switches | `m2-infinite-switches-time`, `b4-x-integration-s2-tail` §5-6 | isolation incl. tie case; linear count; accumulation at `t = infinity` |

The drift framing for the parent `c1` is superseded (`CORE-c1-drift` §4.1); the sibling
`b4-x-integration-s2-tail` reads this leaf's first pass in full and already supplies the C2 and C3
corrections; `b4-x-integration-excursion-estimates` is the S1 assembly. No residual is left without
an owner, and none is claimed closed.

## 4. The residue, as precise obstructions

1. **(CC)** (`the_spin_floor_converse_needs_the_collision_argument`). The converse "gap floor gives
   a spin floor" is **false** at the inequality level (§2.2); it needs a dynamical statement, "a
   zero-spin nearest pair at gap `>= d` forces a collision." Not proved anywhere in the tree.
2. **(T)** the all-time spin floor / `NB(d, S1)` (`spin_floor_or_NB_open`). **No state function**
   floors the nearest-pair spin (§2.2); the reflection submanifold `M` that swaps two equal-mass
   bodies is flow-invariant with `ell = 0` and `L = 0` on it, which refutes the **state** predicate
   exactly and the **orbit** predicate modulo a bounded-orbit-existence residual
   (`b4-s2-tail-spin-floor-all-time` §3-4). The single proved regime `|L| > Hc` is vacuous for the
   repo's own start `x0` (`L0^2 < Hc^2`).
3. **`Q_II`** (`q_ii_rational_open`). Not decided by the leg's finite order
   (`b4-r-return-q-ii-case-two`), nor by the averaged drift (zero, §2.4), nor by recomputing the
   averaged potential; the over-the-reals object is a Cantor set (a horseshoe), and `Q_II` is **not**
   statement P (§2.4). No tool decides whether a horseshoe meets `Q^n`.
4. **Statement P** (`statement_P_open`). `R(d, S1) ∩ Q^8 ⊆ H`; for masses with no rational
   homographic state this is the **emptiness** of the floored rational set, an exact finite test
   (`b4-x-integration-s2-tail` §7). Open in both directions.
5. **C3\*** (`class_K_barrier_needs_C3_star`): the class-K barrier, open.
6. **The grazing equality** (`grazing_equality_goes_to_node_P`): `min_t J = 0`, node P2/P3, open
   (`CORE-c3-p2`); no interval test certifies it.
7. **D3**, the quantitative transversality bound of the exit section, is not supplied by countability
   (§2.3); a verified interval lower bound at a finite exit suffices for one launch.
8. **The S1-feed** (`s1_turn_margin_feed_open`): the S1 drift leaves consume the turn margin `u*`.
   Reclassified as **internal to node S1** (`b4-s2-tail-cross-node-assembly` §8, J-INT); it does not
   gate the S2 assembly.
9. **H-jump for the labelled section** is a finite decision, not automatic (§2.3).

## 5. Sources, with read status

| Source | Status |
| --- | --- |
| `LEAF_B.md` (nodes S, S1, S2), `CONTINUE.md`, `B-NONH-AUDIT.md` §11 | **read** |
| `CORE-c1-drift.md` | **read in full**; `CORE-c5-s2tail.md` | **not read here**; the c5 verdict is quoted through `b4-x-integration-s2-tail` §1, §7 and the siblings |
| `b4-x-integration-s2-tail.md` (all), `b4-x-integration-excursion-estimates.md` (head), `b4-x-integration-s1-drift.md` (head), `b4-x-integration-reentry-launch.md` (head), `b4-x-integration-tail-arithmetic.md` (head) | **read** |
| `b4-s2-tail-qii-rational.md` (head, §2-§3), `b4-s2-tail-cross-node-assembly.md` (§8-§10), `b4-s2-tail-spin-floor-all-time.md` (§1-§6), `b4-s2-tail-exit-section-hjump.md` (head), `b4-s2-tail-validated-segment-and-enclosure.md` (head), `b4-s2-tail-c5-explicit-start.md` (head) | **read** |
| `b4-s1-excursions-repair-dr-uniform.md`, `-repair-h3-remainder.md`, `-repair-true-arc-and-tail.md`, `-grazing-complete-triage.md`, `-parent-assembly.md` | **read** (head and status) |
| `s1-tidal-force-and-potential-bounds-general`, `s1-spin-and-energy-drift-whole-excursion`, `s2-exit-margin-lipschitz`, `s2-switch-gate-all-levels`, `m2-infinite-switches-time`, `s2-validated-segment-floor`, `s2-transversal-exit-section`, `r2-g1-drift-*` | **quoted through** the leaves above, **not read here**; each enters as a named `sorry` |
| note 87, note 89, note 107, note 183/184, GMPS, Zhao, Fejoz, Herman, Moeckel, Pila-Wilkie, Chazy, McGehee | **quoted only, not read**; nothing here rests on their wording |

Joins made by reading, listed at the top of the program (each a named `sorry` where load-bearing):
**J-num** (Newton in Jacobi variables), **J-kepler** (`eps = -kappa/(2a)`, `|s|^2 = kappa a(1-e^2)`,
`r >= qp`), **J-instantiate** (chemlean does not link unknowns across theorems; the assembly calls
each part at the physical quantities by reading), **J-TOL** (`R` and `D` differ by at most the
smallest gap), **J-AN** (real analyticity off collisions), **J-LIO** (Liouville on the regular
level), **J-INT** (the S1 feed is internal to S1).

## 6. Named steps

`--sorries` lists exactly these 13, each `waiting for it: theorem 's1_s2_drift_fix_assembly'` (plus
the assembly itself): `h1_h2_tidal_bounds`, `h3_averaging_remainder_and_corollary_C`,
`true_outer_clock`, `tidal_taylor_remainder_step`, `grazing_equality_goes_to_node_P`,
`validated_segment_gronwall_and_interval_newton`, `exit_margin_mean_value_calculus`,
`the_spin_floor_converse_needs_the_collision_argument`, `spin_floor_or_NB_open`,
`q_ii_rational_open`, `s1_turn_margin_feed_open`, `statement_P_open`, `class_K_barrier_needs_C3_star`.
The first seven are **read-only** inputs with named owner leaves (§5); the last six are **open**
content (§4).

**The H interface.** The S1 isosceles instances and every positive result of the isosceles family
lie in the polar band, inside subtree H (the cone argument of `c2-m1-c2` §6). This leaf does not use,
cross or assume subtree H; the H dependency is stated and left to the H fleet: H supplies one route
to M1 (a diameter bound giving the turn margin), nothing to the floor, T2 or T3.

## 7. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-x-integration-fix-s1-s2-drift.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-fix-s1-s2-drift.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-fix-s1-s2-drift.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-fix-s1-s2-drift.chem.py
```

* `uv run chemlean`: prints `S1/S2 drift node corrected: one-way spin floor, H-jump obstruction,
  Q_II not P, no carry`, then `not finished (55 theorems; resting 14 on sorry, 16 on assumptions)`.
* `--sorries`: lists exactly the 13 named steps of §6, each waiting for `s1_s2_drift_fix_assembly`.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.

No float literal appears in the program; every number is an exact fraction or exact integer, and no
float run is used as proof. Full `pytest` and `--sorries` on `general_theorem.chem.py` were **not**
run: no file there was changed, and the full suite belongs to the final judge. This leaf writes only
its own two files, edits no other leaf, does not touch chemlean, and adds no proof rule.
