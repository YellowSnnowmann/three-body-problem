# b4-s2-tail-spin-floor-all-time

Group **s2-tail** (S2 compact encounters and infinite tails), node S2 / T. Kind: new math.
Covers inventory residuals **s2-tail-r3** (tail-floor invariant / spin floor) and
**s2-tail-r44** (omega-limit facts). Program:
`b4-s2-tail-spin-floor-all-time.chem.py` (`uv run chemlean FILE`, then `--sorries`).

**Status: reduced.** The lemma is the open core T of `CORE-c5-s2tail.md`: for a rational start
`y` with `E < 0`, no hit, no final departure and `R <= S1`, prove the nearest pair has an
all-time spin floor `|ell_P(t)| >= sigma_0 > 0` (the assignment states this "equivalently
`NB(d, S1)(y)`"; the proved direction is the converse `floor => NB`, Corollary 3, and section 4
corrects the reverse). It is **not
proved** here, and the rational non-symmetric form is neither proved nor refuted. What this pass
adds over the earlier one of the same leaf:

1. **Theorem M (new).** The reflection submanifold `M` that swaps two **equal-mass** bodies is
   flow-invariant, and on it the mirrored pair's spin is **identically 0** and the total angular
   momentum is **0** (sections 3-4). With an exact rational witness this **refutes the literal
   nearest-pair floor at the level of states**, so no state predicate `|ell_nearest| > 0` on the
   tail can serve as the certificate, and it is a **conditional orbit-level refutation** of the
   literal lemma (the one
   missing input is a classical existence statement, named as a residual).
2. **The threshold audit (new).** The single proved regime of the fleet (sibling
   `b4-m1-margin-c7`, `|L| > Hc`) is **vacuous for the repo's own hard-core start** `x0`: `x0`
   lies in the open complement `|L0|^2 < Hc^2` exactly (section 5). The positive machinery of the
   fleet needs `L != 0`; Theorem M lives exactly on an `L = 0` family, which is why that machinery
   cannot reach it.
3. The **sound direction** (spin floor `=>` gap floor `=> NB`), the **two-sign torque**, the
   **invariant-region / KAM structure**, and the two **refutation candidates** of the earlier pass,
   kept and compressed (sections 2, 6-7).

Nothing is weakened, no bound widened, no case dropped, and no refutation is treated as closure
of the parent. This leaf supersedes the earlier pass of the same file explicitly; it overwrites
no other leaf.

## Joins made by reading, and sources

Hand joins, no program checks them (each is a named `sorry` or `given`, or a read input):

| Join | Statement |
| --- | --- |
| **J1** | Lagrange identity `\|q x u\|^2 + (q.u)^2 = r^2 \|u\|^2`, so `ell^2 <= r^2 \|u\|^2`. Grid-checked in the program (Part 0); the identity for all data is by hand. |
| **J2** | Jacobi split of the pair energy: `E = mu eps + (1/2) mu3 \|Y'\|^2 - m_k m_i/r_ik - m_k m_j/r_jk`, with `mu = m_i m_j/(m_i+m_j)`, `mu3 = m_k(m_i+m_j)/M`. Standard; hand. |
| **J3** | Jacobi split of the total angular momentum `L = mu_in s + mu_out h` (`s = q x u`, `h = Y x V`). Hand; the sibling `b4-r-return-spin-floor-nb` states it, checked there at exact data. |
| **J4** | Reflection equivariance: with `m_2 = m_3`, the vector field is `sigma`-equivariant under the relabelling `2 <-> 3`, `sigma =` reflection in the `y` axis. Textbook; hand. It makes `M` flow-invariant (Theorem M). |
| **J5** | Liouville / region-type / class-K inputs: read from `m0-tail-spin-floor`, K5, C4. Named `sorry`s where used. |
| **J6** | Painleve: a three-body singularity is a collision. Textbook, **not read**; used only for finite windows. |

Sources, with read status (**read** = read in this worktree by me).

| Source | Status |
| --- | --- |
| `r2-g3-s2-tail-floor-invariant.md`, `m0-tail-spin-floor.md` (all) | **read.** Lemma 2, Corollary 3 (floor `<=>` spin floor), Theorem A (existence = NOHIT), Theorem B (region-type `J` forces a safe past), Corollary B', Theorem E, hypothesis (W), N1/Q1/Q2. |
| `b4-r-return-spin-floor-nb.md`, `b4-r-return-all-time-encounter-floor.md` (all) | **read.** The reduction, the state-level refutation of the equivalence, the osculating relation. |
| `b4-m1-margin-c7-compact-tail-spin-floor.md` (all) | **read and re-verified.** Theorem 2: `Hc = S1 sqrt(2 mu_out mu_s/d)`, floor `(\|L\|-Hc)/mu_in` for `\|L\| > Hc`; Theorem 3: the failure set `{ell_P = 0}` obeys `mu_out\|h\| <= Hc`. Its `Hc` is used in section 5. |
| `b4-s2-tail-c5-explicit-start.md` (all) | **read and re-verified.** Masses `(1, 1/2, 1/10)`, `L0 = 382637/483840`, `d = 1/2`, `S1 = 30`; Corollary 2.2 (`L0 != 0` rules out the collinear and mirror families). |
| `b4-s2-tail-b4-analytic-rational-anchored-tori.md`, `-spin-omega-and-w.md`, `-algebraic-fejoz-zhao-meyer.md` (all) | **read.** Theorem A (reversibility cannot anchor a non-collinear start), the omega-limit package, Statement R as a Diophantine condition. |
| `b4-s2-tail-over-reals-refutation.md`, `-invariant-region-forms.md`, `-p-reduction.md`, `b4-m2-transfers-b5-spin-floor.md` (all) | **read.** The real refutation, the invariant-region impossibility, the reduction to Statement P, the failure characterization. |
| `CORE-c5-s2tail.md`, `LEAF_B.md`, `CONTINUE.md`, `ROUND2.md`, `three_bodies/leaves/README.md` | **read.** The node, the residuals, the handoff. |
| Zhao (CPAM 68, 2015), Fejoz (JDE 183, 2002) | **quoted through** `b4-s2-tail-b4-algebraic-fejoz-zhao-meyer`, **not read here**; marked conditional. |
| Herman, GMPS, KAM, Nekhoroshev, Bruns, Sundman, Painleve, Liouville | **quoted only**, not read; nothing proved here rests on them. |

No float run is used. Every number the program checks is an exact rational. `G = 1`.

## 1. The lemma, and the hypothesis it is conditioned on

Exact rational masses `m_1, m_2, m_3 > 0`, an exact rational start `y`, centre of mass at rest,
energy `E < 0`, angular momentum `L`, a fixed hit distance `d > 0` and section `S1`. For a pair
`P = {i,j}` with third body `k`:

    q = x_i - x_j, u = v_i - v_j, r = |q|, kappa = m_i + m_j, mu = m_i m_j / kappa,
    ell_P = q x u  (the pair's specific spin, a scalar in the plane),  gmin = min(r_12, r_13, r_23),
    R = distance of the third body from the centre of the pair.

A **hit** is a time with a gap `< d`. `NOHIT(d)` is "every gap `>= d` for all `t >= 0`". The
**compact tail** is the case with `R(t) <= S1` for all large `t`, shifted so `t_0 = 0`; then

    NB(d, S1):  gmin(t) >= d  and  R(t) <= S1   for all t >= 0.

The words "no hit, no final departure and `R <= S1`" are a **case hypothesis** on the orbit's
fate, not something a certificate knows in advance: S2's job is to certify that fate (T2/T3), so
the lemma is the dynamical statement "the fate `NB` implies the spin floor".

## 2. The sound direction: a spin floor gives `NB` (proved, explicit constants)

Everything here is proved; the constants are explicit; the algebra is checked in the program
(Part 1).

**Theorem 1 (far-case cap).** Put `kappa_3 = m_k(m_i+m_j)`, `mu = m_i m_j/kappa`. On the tail
suppose the third body is beyond the pair, `min(r_ik, r_jk) >= R - gmin` and `R >= 2 gmin`. With
`E < 0`, `|u|^2 <= C/r` with `C = (2/mu)(m_i m_j + 2 kappa_3) > 0`, so by J1 `ell_P^2 <= C r`,
i.e. `r >= ell_P^2 / C`. *Proof:* from J2, `mu eps <= 2 kappa_3/gmin`, and `gmin = r`. Program:
`cap_and_lagrange_give_the_gap_floor`.

**Theorem 2 (sharp cap when `eps <= 0`).** If the osculating pair energy `eps <= 0` then
`|u|^2/2 <= kappa/r`, so `ell_P^2 <= 2 kappa r` and `r >= ell_P^2/(2 kappa)`. No far condition.

**Corollary 3 (the reduction).** If the nearest pair keeps `ell_P(t) >= sigma_0 > 0` for all
`t >= 0`, then `gmin(t) >= sigma_0^2/C` (Theorem 1) or `>= sigma_0^2/(2 kappa)` (Theorem 2) for
all `t`, which with `R <= S1` is `NB`. Program: `a_spin_floor_floors_the_gap`,
`the_kept_pair_floor_needs_the_hysteresis_factor`. So the spin floor is a **sufficient**
certificate for `NB`; this direction is stable and is why the lemma is phrased around the spin.
The **only** algebraic direction the pair gives is the reverse (`ell^2 <= 2 kappa d` when
`r <= d`): `the_converse_is_unavailable_by_algebra`. So "gap floor `=>` spin floor" is not an
identity; it is dynamical.

## 3. Theorem M: the mirror submanifold kills the nearest pair's spin

This is the new content of this pass. Let `m_2 = m_3 = m` (equal masses) and let `sigma` be the
reflection `(x, y) -> (-x, y)`, which fixes body 1 and swaps bodies 2 and 3. Define the
**mirror submanifold**

    M = { x_3 = sigma x_2,  v_3 = sigma v_2,  x_1, v_1 on the mirror line (the y axis) }.

**Theorem M.** (i) `M` is **flow-invariant** (J4). (ii) On `M`, `ell_23 = 0` **identically**: the
mirror pair's separation and relative velocity are both parallel to the mirror normal, the
`x`-axis. (iii) On `M` (centre of mass at rest), `L = 0` identically.

*Proof.* (i) is J4 (reflection equivariance with the relabelling `2 <-> 3`, a symmetry because
`m_2 = m_3`). (ii) `q_23 = x_2 - x_3 = (2h, 0)` and `u_23 = v_2 - v_3 = (2p, 0)` for reals
`h, p`, so `q_23 x u_23 = 0`. Program: `the_mirror_submanifold_kills_the_pair_spin` (symbolic
`show` and a rational grid). (iii) `L = m_1 (x_1 x v_1) + m (x_2 x v_2) + m (x_3 x v_3)
= m (h q - y_2 p) + m (-h q + y_2 p) = 0`, the two mirror terms cancelling exactly. Program:
`the_mirror_submanifold_has_zero_total_angular_momentum` (symbolic `show(L == 0)`); the
pointwise `sigma`-action on squared distances is grid-checked in
`the_mirror_symmetry_is_kept_by_the_flow_relation`. ∎

**When is the mirror pair the nearest pair?** `r_23 = 2|h| < r_12 = sqrt(h^2 + dy^2)` exactly when
`dy > sqrt(3) |h|` (`dy = y_2 - y_1`). Call such a state **tall**. At a tall state of `M` the
**nearest pair is `{2,3}` and its spin is `ell_23 = 0`**.

## 4. An exact rational tall mirror state, and what it refutes

**Witness (Part 3).** Masses `(1, 1, 1)`; exact rational data

    x_1 = (0, -8),  x_2 = (5, 4),  x_3 = (-5, 4),
    v_1 = (0, 0),   v_2 = (1/4, 0),  v_3 = (-1/4, 0).

Then `x_3 = sigma x_2`, `v_3 = sigma v_2`, so the state lies in `M`; centre of mass `0` and total
momentum `0`; `r_12 = r_13 = 13`, `r_23 = 10`, so `{2,3}` is the nearest pair (`10 < 13`) and the
state is **tall** (`dy = 12 > sqrt(3) * 5`); `ell_23 = 0` exactly; `T = 1/16`, `U = 33/130`,
`E = -199/1040 < 0`, and `L = 0`. Program:
`an_exact_rational_mirror_state_with_the_nearest_pair_spin_zero`.

**What is refuted, at the level of states (rigorous, exact).** The literal predicate "whenever
`E < 0`, `gmin >= d`, `R <= S1`, the nearest pair's spin is `> 0`" is **false**: the witness is a
rational state with all those properties and zero nearest-pair spin. Consequently a certificate
cannot be the state predicate "nearest-pair spin `> 0` at every tail state", and
the word "equivalently" in the lemma is wrong in the direction `NB => floor` (the true
implication is `floor => NB`, Corollary 3). This is the same
correction the earlier pass and the siblings `b4-r-return-spin-floor-nb` /
`b4-r-return-all-time-encounter-floor` reached; the mirror submanifold gives it a **flow-invariant**
home instead of a single state.

**What is refuted, at the level of orbits (conditional).** Because `M` is flow-invariant, the
orbit through the witness keeps `ell_23 = 0` for **all** `t`. If that orbit is bounded and
collision-free with `R <= S1` and no final departure, then it is a rational start satisfying every
hypothesis of the lemma whose nearest pair has spin `0` at `t = 0`, so the **literal all-time
floor is false** and the lemma is refuted as stated. The one missing input is that classical
existence statement:

> **Residual (mirror-orbit existence).** The orbit through the witness (equivalently, through a
> tall state of `M` on a negative energy level) is bounded, collision-free, with `R <= S1` for all
> large `t`. Not proved here; a standard bounded-orbit existence question.

This residual is **not** softened and nothing rests on an unread source; it is named. Note that if
`E < 0` alone forced boundedness the residual would be empty, but it does not (one body may still
escape at `E < 0`), so the residual is real. This is why the leaf is **not** `refuted`: the
statement refuted outright is the state predicate; the orbit predicate is refuted only modulo the
residual.

**The corrected statement.** The literal universal lemma is false as a state predicate and is
refuted at orbit level modulo the residual. The correct statement must either (a) require
`L != 0`, excluding the mirror (and collinear) families, or (b) be per-orbit. The fleet's positive
machinery already requires `L != 0`: the large-`L` regime of section 5 has `|L| > Hc > 0`, and
the class-K reduction (C4 Theorem 1) needs `L0 != 0`. The mirror submanifold is exactly an `L = 0`
family (Theorem M(iii)), which is why that machinery cannot cover it. Whether `L != 0` suffices
is the open core (section 7).

## 5. The threshold audit: the one proved regime misses the hard-core start

The fleet's single proved regime is `b4-m1-margin-c7` Theorem 2: with `Hc = S1 sqrt(2 mu_out mu_s / d)`,
`|L| > Hc` gives `|s| >= (|L| - Hc)/mu_in > 0` (state-wise). Here `mu_in = m_i m_j/(m_i+m_j)`,
`mu_out = m_k(m_i+m_j)/M`, `mu_s = m_i m_j + m_i m_k + m_j m_k`.

**Audit (Part 4).** For the repo's hard-core start `x0` (`b4-s2-tail-c5-explicit-start`): masses
`(1, 1/2, 1/10)`, fixed pair `{1,2}` (outer body 3), so `mu_out = m_3(m_1+m_2)/M = 3/32` and
`mu_s = 13/20`; `d = 1/2`, `S1 = 30`, `L0 = 382637/483840`. Then

    Hc^2 = 2 * S1^2 * mu_out * mu_s / d = 219.375,   L0^2 = 146411073769 / 234101145600 ~ 0.6254,

so `L0^2 < Hc^2` exactly: `x0` lies in the **open complement** of the proved regime, where
Theorem 2 is silent. Program:
`the_explicit_C5_start_lies_in_the_open_complement_of_the_proved_regime`. So the only positive
general result in the repo does not apply to the start the repo actually cares about; the
hard-core work is entirely in the complement, which is where the mirror obstruction (section 3)
also lives.

## 6. The invariant-region / KAM structure, and the residual open steps

The assigned strategy is to reach the floor by one global object for the true flow. Each classical
candidacy lands as follows (finite models in Part 6; impossibility inputs J5):

* **A Lyapunov function is impossible on positive measure.** `m0` Corollary B': a continuous
  non-increasing `B` on a compact forward-invariant set of positive Liouville measure is a first
  integral there. Finite model: `no_strictly_decreasing_certificate_on_a_recurrent_set`.
* **A region-type certificate forces a safe past and is not robust.** `m0` Theorem B: a closed
  forward-invariant `J` inside `{gmin >= d}` containing `x0` is invariant both ways. So a start
  that entered the tail after an earlier close pass admits no region-type certificate; and no
  **strict** enclosure (any validated box) exists, by K5 Proposition N. Finite models:
  `region_type_invariance_forces_equality`,
  `a_volume_keeping_map_cannot_shrink_a_set_strictly_inside_itself`.
* **No monotone function of the spin.** The tidal torque `d(ell_P)/dt = q x rel_tid` takes
  **both signs**: two mirror configurations give opposite torques, `A + B = 0`; a collinear
  passage has zero torque. Program: `the_tidal_torque_on_the_pair_takes_both_signs`,
  `a_collinear_configuration_has_zero_torque`. So `{|ell_P| >= sigma_0}` is not invariant, and
  Theorem M shows it fails outright on `M`.
* **No semialgebraic wall for a non-homographic start.** Under C3\* (J5, C4 Theorem 1), a class-K
  certificate exists for an `L0 != 0` start iff it is homographic.

Collecting these, every classical global object is either impossible or reduces to a
**non-semialgebraic invariant set through `y`** (an analytic torus, or the orbit closure given as a
finite object). That route has two named obligations, neither in the repo:

1. `an_a_posteriori_kam_theorem_for_the_three_body_flow_with_checked_constants` (3-DOF, flow
   form, checked constants; the repo has only the `n = 1` map form);
2. `a_true_torus_passes_through_the_prescribed_rational_point` (the **anchor**; reversibility is
   blocked for a non-collinear start with pairwise-distinct masses,
   `b4-s2-tail-b4-analytic-rational-anchored-tori` Theorem A).

The certificate half of S2(b) is thereby reduced, under C3\*, to **Statement P** of
`CORE-c5-s2tail` (*is every rational start with an all-time floor homographic?*); the dynamical
half is the floor itself, open.

## 7. The two refutation candidates, stated precisely

**(a) The rational form.** `statement_R_a_rational_bounded_orbit_with_liminf_gmin_zero`: an exact
rational start with `E < 0`, bounded, collisionless, and `liminf gmin = 0` (Statement R of
`c5-s2tail-A3`, equivalently N2 of `r2-g3`/`m0`). By `r2-g3` Corollary 3 such an orbit has
`|ell_P(t_n)| -> 0` and **would** refute the universal spin floor for rational starts. Reduced in
`b4-s2-tail-b4-algebraic-fejoz-zhao-meyer` section 5 to a Diophantine condition on a limit
frequency. **Undecided; no rational start constructed, none excluded.**

**(b) The real form only.** `zhao_and_fejoz_give_real_orbits_with_liminf_gmin_zero`: Zhao (CPAM
68, 2015, spatial, Thm 1.1) and Fejoz (JDE 183, 2002, planar, Thm 3.5) give positive-measure sets
of bounded collisionless orbits with `liminf gmin = 0` on each negative level. These are **real**
starts, refuting the universal form over the reals (no floor function `c(E, L, masses, S1)`
exists) but deciding **no** rational start. **Quoted, not read here**; conditional on those
statements. Note this does not overlap Theorem M: Zhao/Fejoz starts have `L != 0` generically,
while `M` is an `L = 0` family.

## 8. What is proved, conditional, and open

| Piece | Status |
| --- | --- |
| Theorem 1, Theorem 2, Corollary 3: spin floor `=>` gap floor `=> NB` (explicit constants) | **proved** (J1, J2) |
| Theorem M: `M` is flow-invariant; `ell_23 = 0` and `L = 0` on `M` | **proved** (J4) |
| The literal nearest-pair floor is **false at state level** (exact rational tall witness) | **proved**, exact |
| The literal lemma is **false at orbit level** through the witness | **conditional** on the mirror-orbit existence residual |
| Threshold audit: `x0` lies in the open complement of the proved `\|L\| > Hc` regime | **proved**, exact |
| The tidal torque takes both signs (no monotone spin certificate) | **proved**, exact |
| Invariant-region impossibility (no Lyapunov / region-type / robust enclosure / wall) | proved from J5 (read); finite models |
| The all-time spin floor for a **non-symmetric** rational start (the lemma) | **open** (core T) |
| Statement P (rational floored starts are homographic) | **open** |
| The analytic route: 3-DOF a-posteriori KAM + the rational anchor | **open** (both named) |
| Statement R / N2: a rational bounded orbit with `liminf gmin = 0` | **open** |
| Zhao / Fejoz: real bounded orbits with `liminf gmin = 0` | quoted, not read; conditional |

`status = reduced`, `strict_closed = false`. No second-agent sound check; five named `sorry`
steps remain; the hand joins J1-J6 are unproved by program.

## 9. The program: named `sorries`, and exact results

`--sorries` lists exactly five open steps:

* `the_all_time_spin_floor_for_a_rational_start` (the lemma / core T, non-symmetric rational form);
* `statement_P_rational_floored_starts_are_homographic` (the pivot of CORE-c5);
* `a_rational_point_on_an_anchored_invariant_torus` (the analytic route's anchor);
* `statement_R_a_rational_bounded_orbit_with_liminf_gmin_zero` (rational refutation, open);
* `zhao_and_fejoz_give_real_orbits_with_liminf_gmin_zero` (real refutation, quoted, not read).

Proved exactly by the program, resting on nothing but its own numbers: the Lagrange grid (Part 0),
the sound-direction algebra and the hysteresis-factor grid (Part 1), **Theorem M and the tall
witness (Parts 2-3)**, the threshold audit (Part 4), the two-sign torque and the collinear
zero-torque checks (Part 5), and the three finite models of section 6 (Part 6). The three
`given(...)`/`show(...)` theorems (Theorem 1, Corollary 3 and the converse-upper-bound) rest on their stated
assumptions. Exact commands and output:

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-s2-tail-spin-floor-all-time.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-spin-floor-all-time.chem.py
```

Output of both: prints `b4-s2-tail-spin-floor-all-time checked`, then

```text
three_bodies/leaves/b4-s2-tail-spin-floor-all-time.chem.py: not finished (20 theorems; resting 5 on sorry, 3 on assumptions)
```

No float literal appears; every numeric check is exact rational arithmetic. `ruff check` and
`ruff format --check` pass on the program. `pytest` and `--sorries` on `general_theorem.chem.py`
belong to the final judge and were not run: no file there changed. No other leaf was edited and
subtree H was not touched.

## 10. Verdict

The lemma is the open core T of the S2 tail. This pass adds two rigorous, exact pieces and one
conditional refutation: **Theorem M** (the equal-mass reflection submanifold is flow-invariant,
with `ell_23 = 0` and `L = 0` on it), which **refutes the literal nearest-pair floor at state
level** with an exact rational tall witness and **refutes the literal lemma at orbit level modulo
one named classical existence residual**; and the **threshold audit** showing the fleet's single
proved regime is vacuous for the repo's own hard-core start `x0`. The corrected statement must
require `L != 0` (excluding the mirror and collinear families), which is exactly what the fleet's
positive machinery already assumes; whether `L != 0` suffices is the open core, still reduced to
Statement P plus the two named obligations of the analytic route. No node is closed, no bound is
widened, and no timeout is used as proof.
