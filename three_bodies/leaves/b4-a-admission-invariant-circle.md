# b4-a-admission-invariant-circle

Node A (admission), residual **a-admission-r19**, the certified invariant-circle route of core
`c1-drift`, strategy B (exact invariant objects in the equal-mass isosceles family). Kind: new math.

Program: `b4-a-admission-invariant-circle.chem.py`. `uv run chemlean` reports
`not finished (24 theorems; resting 3 on sorry, 19 on assumptions)`. The three resting on `sorry`
are the two named external theorems and the main theorem that waits for them; `--sorries` lists the
two gaps.

**Status: proved-conditional, corrected this round.** The trap (Theorem V') is shown up to the two
named external theorems and the hand joins J1–J5. This round makes three changes, the first a
correction:

1. **A correction.** The earlier draft of this leaf claimed the format is inapplicable to M1 in
   *both* arms of `Z_T` versus `S1`. That is false for the arm `Z_T >= S1`: there the trap still
   gives the *whole* trapped side a positive uniform turn margin, for every `Z_T >= 0`, and the
   start side is unaffected by the far (witness) side. The defect is isolated in section 1; the
   corrected statement is Theorem D (section 4).
2. **An exact criterion** that splits the two arms by an inequality the program checks: a turn at
   height `|zeta| >= S1` has margin `u <= 2 alpha/S1`, so a turn with `u > 2 alpha/S1` is strictly
   below the far section (Lemma 4.1), and a launch inside the trapped side forces `Z_T >= S1`
   (section 4). The implication runs one way only: a small margin does not by itself force
   `|zeta| >= S1`, since `rho >= S1` may hold with `r` large and `|zeta|` small.
3. **A precise obstruction** for `a-admission-r19` (section 6): the circle route to M1 is neither
   refuted nor resolved by the trap; it is exactly the demand for a *high* circle (`Z_T >= S1`) plus
   the H-owned polar-band M1 existence. The only region where circles are built (the Euler collar)
   sits strictly below threshold.

**No `Gamma` is constructed and none is certified for any start** (K1–K3, section 8). A proof that
*no* `Gamma` exists is neither given nor true in general (section 7). `strict_closed = false`.

## 1. What this round corrects, and why it matters

The earlier draft's section 4 ended with a "dichotomy, both arms leave M1 untouched": arm one,
`Z_T < S1`, decides no M1 start (correct); arm two, `Z_T >= S1`, was said to give "no M1 margin"
because "the format still gives no bound on the far side `W`, where all the large-`|zeta|` turns
are." That mixes the two sides of the torus.

- The **start** lies in the near side `A`. Theorem V' traps `A` for *every* `Z_T >= 0` and gives it
  the uniform margin `u >= u_* = 2 alpha/sqrt(r_+^2 + Z_T^2)`, which is positive for every finite
  `Z_T` (program: `the_uniform_margin_is_positive_for_every_height_bound`).
- The **witnesses** `y+`, `y-` lie in the far side `W`. Their unboundedness is irrelevant to the
  start's margin.

So in the `Z_T >= S1` arm the format *does* supply an M1 start (if one lies in `A`) with a compact
invariant set and a uniform positive margin. The arm is not "untouched"; it is **uninstantiated**:
no circle of height `Z_T >= S1` is certified. This is a strictly sharper and correct statement, and
it changes the obstruction (section 6) from "the format is aimed at the wrong orbits" to "the format
needs a circle above `S1`, and the only circles built sit below".

## 2. Sources, and joins made by reading

| Source | Status |
| --- | --- |
| `leaves/c1-b5-certified-invariant-circle-encloses-start.md`, `.chem.py` | **read in full** this round |
| `leaves/CORE-c1-drift.md` | **read in full** this round |
| `leaves/b4-a-admission-symmetric-circle-admission.md` | **read in full** this round |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/B-NONH-AUDIT.md` | **read** |
| `leaves/ROUND2.md` (status words, M1 section) | read in part |
| chemlean `docs/specs/language.md`, `every-case.md` | **read** |
| Figueras, Haro, Luque, arXiv:1601.00084, Thm 2.5 | **quoted, not read.** Named `sorry`. No constants transcribed. Nothing else rests on it. |
| Jordan curve theorem, Jordan-Brouwer / Alexander duality | **not looked up.** Named `sorry`. |
| Moser twist, Herman, Russmann | recalled, **not read.** Not used. |
| Hu, Liu, Ou, Salomao, Yu (JEMS 2023) | **quoted only** (through c1-b4/c1-b5). Nothing rests on it. |

Joins that no program checks:

- **J1 (the level is S^2 x R).** c1-b5 section 2, read. The program re-checks its algebra: `F_Z` is
  strictly convex in `q = 1/r`, a slice is nonempty at every height in regime B, the level is crossed
  with nonzero slope at each end, and `-2 alpha/rho` rises with `|zeta|` so the slices nest.
- **J2 (the swept torus).** c1-b5 section 3, read. The suspension `T` of an invariant Jordan curve
  `Gamma` of `P` is a compact, connected, embedded, orientable (torus) surface with
  `T meet Sigma+ = Gamma`. First-return plus transversality, by hand.
- **J3 (separation).** The named external theorem `jordan_brouwer_separation_of_the_swept_torus`: in
  `M = S^2 x R = S^3` minus two points (both off `T`), the torus `T` splits `M` into exactly two
  components `V`, `W`, `T` the frontier of each, the two local sides in different ones. This is the
  torus case of Jordan-Brouwer, equivalently `H~_0(M minus T) = H~^2(T) = Q` over the rationals.
- **J4 (completeness).** c1-b5 step 5: a solution that stays in a compact part of the domain off
  collisions exists for all time. Textbook ODE; by hand.
- **J5 (from c1-b4).** The Hamiltonian, the section `Sigma+`, the disc `D`, `r_- <= r <= r_+` at every
  state, and the concavity return argument of c1-b4 section 3(iii). Read through c1-b5; not rechecked.

Floats appear nowhere. The collar float table of c1-b5 section 7 is evidence only.

## 3. Setting and the two objects

Units `G = 1`, `m1 = m2 = 1`, `m3 = alpha > 0`, `mu = 2 alpha/(2 + alpha)`, `varpi = Lz > 0`,
`E < 0`, `kappa = varpi^2 |E|`, `rho^2 = r^2 + zeta^2`. Regime B means `kappa < 1/4`. Then

    H = p_r^2/4 + varpi^2/(4 r^2) + p_z^2/(2 mu) - 1/(2 r) - 2 alpha/rho,   M = {H = E},
    Sigma+ = {zeta = 0, p_z > 0},   D = {H_eff < E} in coordinates (r, p_r).

`P` is the first return to `Sigma+`, a partial map defined on `D_P ⊆ D`; by c1-b4 it is area
preserving. The boundary `dD` is the Euler orbit, where the section is tangent to the flow. The pair
energy is `H_b` and the margin is `u = H_b - E`.

**Hypothesis (G).** `Gamma ⊂ D_P` is a Jordan curve with `P(Gamma) = Gamma`.

**The swept torus.** `T = {Phi_t(g) : g in Gamma, 0 <= t <= tau(g)}`, with `tau(g) > 0` the return
time. `Z_T = max_T |zeta|`; the maximum exists because `T` is compact. On `Gamma` itself `zeta = 0`,
so `max_Gamma |zeta| = 0` is the wrong object: `Z` must be the maximum over `T`.

## 4. The trap (Theorem V'), and the corrected dichotomy (Theorem D)

**Theorem V'.** Assume regime B, (G), and let `A`, `B` be the two components of `D minus Gamma`.
Assume (Start) `x0` in `A`; (Witness+) `y+` in `B`, `t+ > 0`, `zeta(Phi_{t+}(y+)) > Z_T`;
(Witness-) `y-` in `B`, `t- > 0`, `zeta(Phi_{-t-}(y-)) < -Z_T`. Then the solution through `x0`
exists for all real `t`, satisfies `r_- <= r(t) <= r_+` and `|zeta(t)| <= Z_T`, and at every turn

    u = 2 alpha / rho >= u_* = 2 alpha / sqrt(r_+^2 + Z_T^2) > 0.         (2)

*Proof.* This is c1-b5 Theorem V, re-derived so the interface is exact. By J1, `M ≅ S^2 x R`. By J2,
`T` is a compact connected torus with `T meet Sigma+ = Gamma`. By J3 (named `sorry`),
`M minus T = V ⊔ W`, disjoint open connected, `T` the frontier of each, both flow-invariant. `A` and
`B` are connected and miss `T`, so each lies in `V` or `W`; by J3's local-sides clause (flow box at
`g in Gamma`), they lie in different ones: `A ⊆ V`, `B ⊆ W`. `M_{>Z_T} = M meet {zeta > Z_T}` is
connected (J1) and misses `T`, so lies in `V` or `W`; the orbit of `y+` lies in `W` and meets it at
`t+`, so `M_{>Z_T} ⊆ W`; likewise `M_{<-Z_T} ⊆ W`. Hence `V ⊆ {|zeta| <= Z_T}`. The orbit of `x0`
stays in `V`, compact and off collisions (J4), so it is global. At a turn `p_z = 0` gives
`u = H_b - E = 2 alpha/rho` (program: `margin_is_the_third_body_potential_at_a_turn`), and
`rho^2 = r^2 + zeta^2 <= r_+^2 + Z_T^2` gives (2) (program:
`height_bound_gives_the_uniform_margin_at_every_turn`). QED.

**Nothing in (2) uses `Z_T < S1`, or any relation of `Z_T` to the far section.** `u_*` is positive
for every `Z_T >= 0` and decreases as `Z_T` rises (program:
`the_uniform_margin_is_positive_for_every_height_bound`,
`a_smaller_height_bound_gives_a_larger_margin`). This is the corrected reading of section 1.

**Lemma 4.1 (turn criterion).** At a turn `p_z = 0`, `u = 2 alpha/rho`. If `u > 2 alpha/S1` then
`rho < S1`, and then `zeta^2 = rho^2 - r^2 < rho^2 < S1^2`: every turn whose margin exceeds
`2 alpha/S1` is strictly below the far section. Equivalently (contrapositive), a turn at height
`|zeta| >= S1` has turn margin `u <= 2 alpha/S1`. Program:
`a_high_turn_margin_keeps_turns_below_the_far_section` shows exactly this implication.

**Theorem D (dichotomy, corrected).** Assume Theorem V'.

- **(D1) `Z_T < S1`.** No point of `A` has `|zeta| = S1`, since `|zeta| <= Z_T < S1`. So no orbit
  through `A` meets the far section `R = S1`, hence none launches, hence no M1 start lies in `A`.
  (Program: `no_upward_launch_under_the_bound`, `no_downward_launch_under_the_bound`,
  `the_circle_format_decides_no_m1_start_below_the_threshold`.) This arm is fully decided and is the
  *only* arm the format alone settles.
- **(D2) `Z_T >= S1`.** The trap is unchanged. Every orbit through `A` still has `|zeta| <= Z_T` and
  `u >= u_* = 2 alpha/sqrt(r_+^2 + Z_T^2) > 0`. So the orbit through any point of `A` lies in the
  compact flow-invariant set `cl(V) ⊆ M meet {|zeta| <= Z_T}` and has a uniform positive turn margin.
  **If a launch happens (an orbit through `A` that reaches `|zeta| = S1`), then necessarily
  `Z_T >= S1`** (program:
  `a_launch_inside_the_trap_requires_the_height_bound_to_reach_the_far_section`), and the trap still
  bounds it. The far side `W` is unbounded and owes the start nothing (section 1).

**Consequence.** The format is not inapplicable to M1: in D2 it would deliver exactly what node M1
asks (a compact flow-invariant set carrying the orbit, and a uniform turn margin) to any M1 start in
`A`. What is missing is *not* a bound on `W`; it is a certified circle with `Z_T >= S1` and a start
in `A`. That is the precise obstruction of section 6.

## 5. The collar is below threshold, by exact arithmetic

c1-b5 places `Gamma` in the collar of the Euler orbit `dD` (c1-b4 section 4.5; c1-b5 sections 5, 7);
there `Z_T <= Z^`, the tube bound over the a-priori boxes of the thin annulus `N_eta`, of order the
collar width. At the exact instance `alpha = 1`, `varpi = 1/2`, `E = -4/5` (regime B: `kappa = 1/5 <
1/4`):

    S1 = 8 (1 + 2 alpha)/|E| = 8 * 3 * 5/4 = 30,   Z_T = 4/5,   4/5 < 30.       (3)

Program: `the_quoted_instance_is_regime_b`, `the_quoted_instance_far_section_radius`,
`the_quoted_collar_bound_is_below_the_far_section`. The comparison (3) is exact rational arithmetic.
That the collar's `Z_T` is of the order `4/5` is c1-b5's tube bound plus its float evidence
(c1-b5 section 7: `max |zeta|` between 0.29 and 0.80 for near-`dD` starts) — structural and
evidentiary, not proved for every collar circle (none is certified).

**Reading, corrected.** By (D1) the collar's trapped region decides **no** M1 start. By (D2) this is
not because the format cannot see a launch; it is because the collar sits below threshold. The
mechanism is Lemma 4.1: reaching `|zeta| = S1` needs a turn with margin `<= 2 alpha/S1 = 1/15` at the
quoted instance, while a turn near the outer edge of `dD` has margin `u = 2 alpha/rho ≈ 2 alpha/r+ ≈
0.65` (the Euler orbit `dD` lies at `zeta = 0`, `p_z = 0`, where `u = 2 alpha/r`), far above it. This
is the same fact as the float bound `Z_T <= 0.8 << 30 = S1`. So the collar is aimed at the wrong
*height*, and its orbits are the bounded, non-launching ones.

## 6. The precise obstruction for a-admission-r19

For the circle route to serve node M1 one needs a certified `Gamma` and a rational start `x0 in A`
that is M1, with `Z_T >= S1`. The trap then supplies `x0` with a compact flow-invariant set
containing its orbit and the uniform margin `u_*`. The obligation therefore splits into two
**independent open pieces**:

- **(HIRC) High invariant circle.** Build (with a certificate) a `P`-invariant Jordan curve `Gamma`
  with `Z_T >= S1`, or prove no such `Gamma` exists in the class. No construction does this: the
  collar is below threshold (section 5), and no circle of any height is certified (K3). By Theorem D
  this is the *only* quantitative condition that separates the useful arm from the useless one.
- **(H-PB) Polar-band M1 existence.** A rational start in `A` that launches infinitely often through
  `S1` with the same pair. This is the type-O / polar-band question of subtree H, stated as an
  interface and never assumed (`LEAF_B.md` H1–H5; `CORE-c1-drift` sections 4.3, 6).

The trap resolves neither. It is a *transport*: given (HIRC) and (H-PB) it converts them into the M1
margin. Hence the precise obstruction is: **the certified-circle route is neither refuted nor
resolved; it is exactly (HIRC) plus (H-PB).** In the only region where circles are built (the
collar), (HIRC) is unachieved — no circle there is certified, and (3) puts any collar circle far
below threshold — so the route is vacuous *there* — and the earlier draft's wording "the
format is aimed at the wrong orbits" is the correct *conclusion* but rested on a false *step* (the
claimed failure in the `Z_T >= S1` arm), now repaired.

## 7. Why non-existence of `Gamma` is not the answer

"Prove no such `Gamma` exists" is false in general and is not available. `P` is an area-preserving
map of the disc, reversible about `{p_r = 0}`; its circular-pair point `(r, p_r) = (varpi^2, 0)` is a
reversible fixed point of the half map `Q` (`P = Q^2`, c1-b4). Near an elliptic reversible fixed
point, KAM and Moser's twist theorem give a positive-measure Cantor set of invariant circles
accumulating on it. (This is a **guess** from the reduced Hamiltonian and the integrability of the
circular-Sitnikov limit; it is not a cited result and nothing rests on it. `CORE-c1-drift` section 6
makes the same guess.) So `Gamma` should exist for a non-empty set of parameters; what is open is
*certifying* one *and* making it high enough (`Z_T >= S1`). Non-existence of `Gamma` is the wrong
negative statement; the correct one is the no-decision verdict (D1) plus the obstruction (section 6).

## 8. The exact residue

Strict closure of `a-admission-r19` needs, in order:

- **KJB.** Jordan-Brouwer separation in `S^3` (J3), for the torus. Textbook (plane Jordan curve
  theorem plus Alexander duality); a named `sorry`. Re-proving it is a separate topology project; it
  is the exact interface. *(Unchanged from the earlier draft; no new reduction.)*
- **KJ.** The joins J1–J5 in more detail: J5 read through c1-b5 and not rechecked, continuity of
  `Theta^{-1}` at the poles, and the embedding of `T`. By hand; not program-checked.
- **K1.** Transcribe the FHL constants `C1`, `C2` (`n = 1`) for `P` (or `Q`). Closes the KAM step as
  a *quoted* theorem.
- **K2.** Complex validated enclosures of `P` and its first two derivatives on a complex strip about
  `N_eta`. Only KAM needs it.
- **K3.** A definite approximate circle `v0` in the collar and a run of (Approx), (Small), the tube,
  (Start), (Witness±). No run exists.
- **K6.** Whether a repo start lies in this class with `kappa < 1/4`. Not decided; nothing here helps
  the asymmetric starts.
- **HIRC (new).** A certified circle with `Z_T >= S1`, or a proof none exists (section 6). Without it
  the format decides no M1 start, by (D1).
- **H-PB.** The type-O / polar-band M1 existence (section 6); H-owned.

Given K1–K3 an instance exists and Theorem V' holds for it; by (D1) a *collar* instance still decides
no M1 start, and by (D2) a *high* instance (`Z_T >= S1`, HIRC) would supply the M1 margin for any M1
start in its near side.

## 9. The program and its checks

`uv run chemlean three_bodies/leaves/b4-a-admission-invariant-circle.chem.py` runs to the end:
`not finished (24 theorems; resting 3 on sorry, 19 on assumptions)`. `--sorries` lists two gaps,
`jordan_brouwer_separation_of_the_swept_torus` and `a_posteriori_kam_installs_an_invariant_circle`,
both waiting for `the_certified_invariant_circle_admission`.

Checked without `sorry`:

- J1 algebra: `third_body_term_has_slope_one_over_s_cubed`, `third_body_term_is_concave_in_q`,
  `radial_potential_is_strictly_convex_in_q`, `pair_part_has_floor_minus_one_over_four_w_squared`,
  `every_height_slice_is_nonempty_in_regime_b`,
  `convex_potential_crosses_the_level_with_nonzero_slope`, `raised_height_shrinks_the_slice_interval`.
- The trap logic and the dichotomy: `trapped_point_has_bounded_absolute_height`,
  `no_upward_launch_under_the_bound`, `no_downward_launch_under_the_bound`,
  `a_launch_reaches_the_far_section`,
  `a_launch_inside_the_trap_requires_the_height_bound_to_reach_the_far_section`,
  `the_circle_format_decides_no_m1_start_below_the_threshold`.
- The margin, including the new positivity and monotonicity: `margin_is_the_third_body_potential_at_a_turn`,
  `height_bound_gives_the_uniform_margin_at_every_turn`,
  `the_uniform_margin_is_positive_for_every_height_bound`,
  `a_smaller_height_bound_gives_a_larger_margin`,
  `a_high_turn_margin_keeps_turns_below_the_far_section`.
- The instance arithmetic: `the_quoted_instance_is_regime_b`,
  `the_quoted_instance_far_section_radius`, `the_quoted_collar_bound_is_below_the_far_section`.

The topology (J1–J4) is by hand. Program formatted with `uv run ruff format`;
`uv run ruff check` reports E501 in long docstring lines (as in the source leaf `c1-b5`) and five
pre-existing SIM300 notes in the `given` clauses carried over unchanged; no new non-E501 finding is
introduced. Full checks (ruff over the repo, pytest, `--sorries` on `general_theorem.chem.py`) belong
to the final judge. This leaf edits no other file and is not committed.

## 10. Residual a-admission-r19: what this changes

- **Corrected the earlier "both arms" claim.** The `Z_T >= S1` arm is not decided against the format;
  the trap gives the whole trapped side a positive uniform margin for every `Z_T >= 0` (Theorem D).
- **Exact split.** A launch inside the trapped side forces `Z_T >= S1`
  (`a_launch_inside_the_trap_requires_the_height_bound_to_reach_the_far_section`); a turn at height
  `|zeta| >= S1` has margin `<= 2 alpha/S1`, and a turn with margin `> 2 alpha/S1` is strictly below
  the far section (Lemma 4.1).
- **Precise obstruction.** `a-admission-r19` for M1 = (HIRC) a certified circle with `Z_T >= S1`,
  plus (H-PB) the H-owned polar-band M1 existence. The collar is far below threshold: no circle there
  is certified, and the structural collar bound `Z_T = 4/5 << 30 = S1` is exact arithmetic on a
  quoted estimate (the estimate itself is evidentiary, section 5).
- **No instance.** KJB, KJ, K1, K2, K3, K6, HIRC remain open; non-existence of `Gamma` is neither
  proved nor plausible (section 7).

This supersedes the earlier draft of *this* file for `a-admission-r19`. It changes nothing in
`b4-a-admission-symmetric-circle-admission`: that leaf's Consequence 2 already states the arm-two
reading correctly (a circle with `Z_T >= S1` "could in principle contain an M1 start", and "the format
does not exclude this; it also produces no such circle"), so the correction here aligns this file with
the sibling rather than altering it.
