# b6-focus-p-p1: a certified outward crossing (child p1 of node P)

Child p1 of node P in [LEAF_B.md](../../LEAF_B.md): *produce an outward crossing whose entire
past since launch is certified and at which P2 and P3 can be checked.* This file judges the three
independent attempts (`b6-focus-p-p1-a1/a2/a3`), keeps what each proved, corrects what each
overclaims, and states the strongest sound route. The exact claim is not weakened.

**Status: reduced. `strict_closed = false`.** The construction is assembled and proved
conditional on named inputs, but two precise obstructions and the open equality core stop it:
a validated enclosure cannot certify the closed floor `r >= d` at its boundary, and the simple
periapse count fails at a degenerate periapse. Neither is a missing line; each needs a new rule
of proof or a new argument. Section 7 lists every blocker.

Program: [the checks](b6-focus-p-p1.chem.py). `uv run chemlean` prints
`ok (39 theorems; resting 31 on assumptions)`, `--sorries` lists no sorry, and ruff check and
format are clean. The checks are exact rational or polynomial arithmetic; no float.

## Joins made by reading (no program checks these)

* **J1.** The rigid rotation of the counterexample is the global solution: the initial velocity
  is `omega z x x_i`, the acceleration is `-omega^2 x_i`, and ODE uniqueness makes the rotation
  the solution. The program checks the pointwise identities only.
* **J2.** A scalar bound on a box is a vector bound applied one pair at a time, componentwise.
* **J3.** `NOHIT(x0, d)` is `r_ij >= d` for all `t >= 0`
  ([the_end_state.chem.py](../the_end_state.chem.py) line 11,
  [negative_energy_tree.chem.py](../negative_energy_tree.chem.py) line 9). The `CERT` floor is
  `r_ij > d` ([p1-certified-prefix](p1-certified-prefix.md) result 1). The `>=` / `>` gap is
  real. Attempt a3's J3 reads NOHIT as `> d` and is wrong.
* **J4.** Class P is `S = max r_ij -> infinity`. This is the cell of
  [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md) and
  [fix-poq-assembly](b4-x-integration-fix-poq-assembly.md), read.
* **J5.** The flow is real analytic on the floor region; `R_k` is not locally constant, so its
  critical points on a compact past are finite. Textbook, used by Lemma X.
* **J6.** Acceptance by a validated enclosure is open in the start: the per-step inequalities are
  strict and the flow is continuous in the start ([p2-separation-certificate](b4-a-admission-p2-separation-certificate.md)).
* **J7.** H16 is [note 16](../notes/16-b-radial-graph.md), a hand proof under review. HS, HT and
  HU are notes 15 and 16 sections 3 and 6, also hand proofs under review. They enter through the
  siblings.
* **J8.** The enclosure is computed with outward rounding, or exact rationals. That any code does
  so is not checked.
* **J9.** Picard-Lindelof, the intermediate value theorem, the mean value theorem and Gronwall are
  textbook. The sibling [b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md)
  derives the first three from the completeness of the reals.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `p1-certified-prefix.md`, `p1-effective-section.md`, `p1-zero-speed-iff-gap-zero.md` | read in full |
| `b4-p-parabolic-a1` to `a6` | read in full |
| `b4-x-integration-p-node.md`, `b4-a-admission-p3-limit-clearance-total.md` | read in full |
| `r2-g10-textbook-validated-enclosure-width.md` | read in full |
| `b6-focus-p-p1-a1/a2/a3.md` and their `.chem.py` | read in full |
| `the_end_state.chem.py`, `negative_energy_tree.chem.py` | headers read |
| notes 15, 16 | **not read here**; quoted through the siblings |
| McGehee, BFM, GMPS, Pila-Wilkie, Moore, Lohner, Neumaier | **quoted, not read**; nothing rests on them |

No float run is used as proof.

## 0. The child, its scope, and the verdict on the three attempts

The child is a sub-lemma of node P, whose cell is kind P: `E = -W < 0`, `NOHIT(d)`, no
positive-speed escape, and `S(t) -> infinity`. Write `R_k` for the distance of the far body `k`
to the barycentre of the other pair `p`, and `r_p` for that pair's separation. The child asks,
for a kind-P start, for a level `L` and a time `t_c` such that (E) `R_k(t_c) = L`, `R_k'(t_c) > 0`;
(C) a validated enclosure of the true orbit on `[0, t_c]` proves every gap above `d`, existence,
every crossing and every periapse; and (K) the crossing state is in the note-16 compact family,
so `v*` exists and the P2 and P3 tests are defined.

### Verdict on the attempts

**a1 — refuted the unconditional reading; its interval-width claim is not sound.** Its exact
rational collinear Euler relative equilibrium (masses `1, 3/4, 1`; positions `(-1,0,0)`,
`(0,0,0)`, `(1,0,0)`; velocities `(0,-1,0)`, `(0,0,0)`, `(0,1,0)`) is a genuine solution with
`E = -1`, `NOHIT` at any `d < 1`, and constant far radii `11/7, 0, 11/7`, all below 2. The
effective section has `S0 >= 100`, so no
outward crossing of `R_k = S` exists on this start. It is class **B**, so it refutes the child read as a theorem
about every rational start with `E <= 0`, but it lies outside P's kind-P cell and is not a
counterexample to P1 within P. This is a scope correction, not a weakening. Its Section 3.3 is
**not** a sound closure of the prefix width: it writes the plain mean-value recurrence
`w_{n+1} <= e^{Lh} w_n + C h^{p+1}` for an interval Jacobian enclosure. The sibling
[r2-g10](r2-g10-textbook-validated-enclosure-width.md) gives an exact one-step counterexample;
the missing term is the wrapping term `K h w`. a1's other scalar checks (Picard, interval Newton,
step count, the critical-shot endpoints) stand.

**a2 — correctly found the closed-floor obstruction; it does not close the child.** Its
Theorem B is sound: `NOHIT` is `g >= d`, the certificate proves `g > d`, acceptance by an
enclosure is open in the start, so a sound acceptance cannot meet the boundary `g = d`. This is a
real completeness obstruction in the present certificate language, not a missing citation. Its
zero-test observation is also sound: a positive-width enclosure of `Delta` cannot decide
`Delta = 0`. Its `eps0`-dependence discussion is superseded below by the direct far-potential
bound. Its residual B1 (closed floor) and the zero-test are kept.

**a3 — the strongest positive assembly; one reading is wrong and one gap is unaddressed.** It adds
two correct lemmas. Lemma S derives the fixed bound pair and far body from the class-P cell,
`E < 0`, `NOHIT` and the triangle inequality. Lemma X produces a transversal outward crossing by
choosing a level inside a certified increasing step, which removes the section-tangency worry.
Its Section 4 admissibility is sound once the far-potential bound is written explicitly. Two
errors remain: its J3 reads `NOHIT` as `> d`, so its positive margin is unjustified; and it says
the periapse count is treated "the same way" as the section crossing, which it is not. Periapses
are intrinsic and cannot be chosen away. A degenerate periapse (`rho' = rho'' = 0`) or a pair at
constant distance defeats the simple-root interval-Newton test. Attempt a3 therefore does not
close (C).

**Selection.** The canonical route keeps a3's Lemmas S and X and its admissibility, keeps a2's
closed-floor theorem and zero-test, keeps a1's counterexample as the scope correction, and uses
the corrected prefix of the siblings `b4-p-parabolic-a2/a3`. It does not use a1's width claim.

## 1. Lemma S: on a kind-P start the far body stabilises (proved)

Let `A_sum = m1 m2 + m1 m3 + m2 m3` and `C = A_sum / W`. At every time,

    U = m1 m2/r12 + m1 m3/r13 + m2 m3/r23 > 0,   E = T - U,   T >= 0,   so U >= W.

If all three distances exceeded `C`, then `U < A_sum/C = W`, a contradiction. Hence some pair has
`r_ij <= C` at every time (program `the_energy_leaves_a_pair_inside_the_bound`). Choose `T0` with
`S(t) > 2C` for all `t >= T0`; it exists because `S -> infinity`.

At any `t >= T0`, if two pairs had distance `<= C`, the two pairs share a body and the triangle
inequality puts the third distance at most `2C`
(`two_small_pairs_leave_the_third_below_twice_the_bound`), contradicting `S > 2C`
(`a_size_above_twice_the_bound_has_at_most_one_small_pair`). So the bounded pair is unique at each
time. The conditions `r_p < C` and `r_q > C` are open in time; where `r_p = C` exactly, uniqueness
forces the same pair in a neighbourhood. A locally constant integer on the connected interval
`[T0, infinity)` is constant. Call the pair `p`.

The two remaining distances lie in `(C, S]`, have maximum `S`, and differ by at most `r_p <= C`,
so the smaller is at least `S - C -> infinity`
(`the_receding_distances_stay_within_the_bound_pair`). Both tend to infinity. The third body `k`
is at distance between `r_{ki} - C` and `r_{ki} + C` from the pair barycentre, so `R_k -> infinity`
(`the_far_radius_reaches_any_section_level`). This is the step the earlier P1 leaves assumed
("fix the bound pair") and did not derive from the class-P cell.

## 2. Lemma X: an adaptive transversal outward crossing (proved modulo J5)

Lemma S gives `R_k -> infinity`. `R_k` is real analytic on `[0, infinity)` because the flow is
analytic on the floor region, which `NOHIT` keeps invariant (J5). It is not locally constant, since
it tends to infinity. If `R_k'(t) <= 0` for all large `t`, then `R_k` is eventually nonincreasing,
contradicting `R_k -> infinity`; so there are arbitrarily large `t*` with `R_k'(t*) > 0`. By
continuity of `R_k'`, a neighbourhood of `t*` has `R_k' > 0`. Take `t*` large enough that
`R_k(t*) >= S0`, and refine the step until the validated enclosure of `R_k'` is strictly positive
and the enclosure of `R_k` lies above `S0`.

For any rational level `L` in the open image `(R_k(t_n), R_k(t_{n+1}))`, the first time `t_c` at
which `R_k` reaches `L` has `R_k(t_c) = L` and `R_k'(t_c) >= m > 0`, so it is a transversal outward
crossing. On the step, `g = R_k^2 - L^2` has `g' = 2 R_k R_k' > 0` because `R_k > 0` and
`R_k' >= m > 0`, so it is strictly increasing and the root is isolated; past the level, where
`R_k >= L`, the stronger `g' >= 2 L m` holds (programs
`a_transversal_outward_crossing_is_certified_by_a_positive_derivative`,
`the_level_crossing_is_an_outward_crossing`). Other crossings of the same level on the compact
past are also transversal if `L` avoids the finitely many critical values of `R_k` there, which
the procedure can do because only finitely many levels in the step's image are critical.

Lemma X removes the **section** tangency of a3's B2. It does **not** remove intrinsic **periapse**
degeneracies; see blocker B2.

## 3. The crossing state is admissible (conditional on HU)

Fix `L` and `t_c` from Lemma X, with `L >= S0` and `L >= 4a`. On the fixed bound pair `p`, the two
far distances are at least `R_k - C`, so with `B_far = m3 m1 + m3 m2`,

    U_far = m3 m1/r_{k1} + m3 m2/r_{k2} <= B_far/(L - C)

(program `the_far_potential_is_at_most_the_constant_over_the_gap`). Choose
`L >= C + 2 B_far/W`; then `U_far <= W/2`
(`the_far_potential_drops_below_half_the_floor`). The exact Jacobi split
`n eps = E - K_out + U_far` with `E = -W` and `K_out >= 0` gives `n eps_c <= -W/2`.

From `n eps = n(|u|^2/2 - kappa/r_p)` with `n|u|^2/2 >= 0`, also `n eps >= -A/r_p` with
`A = G m1 m2`, so `r_p(t_c) <= 2A/W = a` (program
`the_energy_bound_puts_the_pair_inside_the_radius`; this is a1 Lemma A).

**Spin floor.** Note 16 section 6 (HU) gives `s_c > sigma = n sqrt(kappa d)/4` at the crossing:
if `s_c <= sigma`, the pair stays `r <= a` over a tidal window and the radial acceleration obeys
`r'' <= -kappa/(2a^2)` for long enough to force `|r'| > V`, a contradiction. The scalar chain is
checked (`the_spin_floor_chain_gives_the_inward_acceleration`); the dynamical window is HU.

**Compact band.** `eps_c >= -kappa^2 n^2/(2 sigma^2)` from the spin floor and
`eps_c <= -W/(2n)` from the energy, both independent of `L` (program
`the_compact_energy_band_has_a_data_lower_bound`). On this band the effective threshold
`S0(eps_c, sigma)` is bounded, and the effective-section radius `a_eff = 4A/(n|eps_c|)` is at
most `8A/W`, because `|eps_c| >= W/(2n)` (program
`the_crossing_major_axis_is_bounded_on_the_compact_band`). Choosing `L` above that bound makes
`L >= S0` self-consistent. The outer angular momentum is `|b| <= H` by HR (a5: Jacobi split plus
note 15). Hence the crossing state is in the note-16 compact family (program
`the_crossing_is_admissible_when_the_three_bounds_hold`), so P2's `v*` is defined and P3's
hypotheses are posed.

## 4. The certified past: what closes, and the closed-floor obstruction

**Soundness** is the sibling [b4-p-parabolic-a2](b4-p-parabolic-a2-validated-prefix-soundness.md):
Picard inclusion, the floor test, the interval-Newton isolation and the periapse count are sound.
Its named inputs are the completeness of the reals and textbook interval analysis, not H16.

**Completeness under a margin** is the sibling
[b4-p-parabolic-a3](b4-p-parabolic-a3-prefix-completeness.md). It uses the corrected width
recursion. The plain recurrence is false: for an interval Jacobian the one-step width carries a
positive wrapping term `K h w` (program `the_wrapping_term_cannot_be_dropped`), and
[r2-g10](r2-g10-textbook-validated-enclosure-width.md) gives an exact counterexample. With the
corrected recursion the width tends to zero as the step, width and rounding are refined, the
guard `exp(Lam T) theta <= rho` is machine-checked, and `CERT` is returned. The accumulation
algebra is checked (`the_guarded_recursion_keeps_the_bound`, `the_final_width_target`).

**The obstruction.** Completeness needs all gaps `>= d + delta` on `[0, t_c]` for some rational
`delta > 0`. `NOHIT` gives only `g >= d`, and `g = d` is consistent with it
(`the_closed_floor_does_not_give_the_strict_floor`, `a_positive_margin_is_not_a_consequence_of_no_hit`).
The minimum gap on the compact past is attained, so a margin exists exactly when that minimum is
strictly above `d`. If it equals `d`, there is no margin. Acceptance by a validated enclosure is
open in the start (J6), and soundness forces every accepted start to have `g > d`. Hence an open
acceptance that met the boundary would also accept a start with `g = d - eta/2 < d`, a hit
(programs `an_open_acceptance_that_meets_the_boundary_holds_a_violation`,
`no_open_acceptance_is_sound_and_meets_the_boundary`). So **no sound open certificate accepts a
kind-P start whose minimum gap on the past is exactly `d`.** This is a2's Theorem B, and it is
correct. It does not refute the mathematical existence of the crossing; it blocks the *open
certificate* at the boundary stratum. Closing it needs a new chemlean rule for closed inequalities
or exact boundary algebra (a pull request), which this leaf cannot supply.

**Periapse degeneracy.** `CERT` also returns an exact periapse count. A periapse is a simple root
of `rho_ij' = 2 q.v` with `rho_ij'' > 0`. If `rho_ij' = rho_ij'' = 0` (a degenerate periapse) or
if a pair keeps a constant distance (`rho_ij'` identically zero, as in the relative-equilibrium
start), the interval-Newton test for simple roots fails and the count is not produced. An
analytic function's derivative has finitely many roots on a compact past, but they need not be
simple. A genericity argument cannot choose the actual orbit's periapses. This is a second,
independent obstruction to (C). It is not in the assigned residual list, and a3's "treated the
same way" does not establish it.

## 5. P2 and P3 are well posed, not decided

The certificate supplies a positive-width enclosure of the crossing state, never an exact state
([p1-certified-prefix](p1-certified-prefix.md) section 5). Deciding `Delta = v - v* = 0` is a zero
test. A bracket `lo < 0 < hi` holds both signs (program
`an_enclosure_through_zero_holds_both_signs`). Without a computable separation
([c3-p2-s2-l1](c3-p2-s2-l1-decidable-iff-computable-separation.md)) the equality is not decidable,
and P3's equality face `rho_inf = d` is the same phenomenon. So "P2 and P3 are checkable" is true
only in the sense that the state is in the compact family and the tests are defined. It is false in
the sense that the certificate decides them. If the parent needs them decided at the crossing, P1
collapses into the open P2/P3 equality core.

## 6. What each attempt contributes

| Attempt | Kept | Corrected or dropped |
| --- | --- | --- |
| a1 | the exact relative-equilibrium counterexample; the scope correction; the Picard/Newton/step-count scalar checks; the critical-shot endpoint signs | the Section 3.3 width closure (plain recurrence, no wrapping term: false); the unconditional reading of the child (class B is outside P) |
| a2 | Theorem B (closed floor is not the strict floor; no sound open certificate meets the boundary); the zero-test obstruction; the conditional margin theorem | its "fatal" label applies to the *open certificate*, not to the existence of the crossing; its `eps0` tail-rate worry is bypassed for the crossing state by the direct `U_far` bound |
| a3 | Lemma S (far-body stabilisation); Lemma X (adaptive transversal crossing); the admissibility chain (energy radius, compact band, spin floor, `|b| <= H`) | J3 (`NOHIT` is `> d` is false); the claim that the periapse count is handled "the same way" as the section crossing (intrinsic degeneracies remain) |

## 7. The exact blockers

1. **B1 (closed floor; blocks strict completeness).** `NOHIT` is `r >= d`; `CERT` proves `r > d`.
   No sound open certificate accepts a kind-P start whose minimum gap on the past is exactly `d`
   (a2 Theorem B). Needs a chemlean rule for closed inequalities / exact boundary, or a stronger
   parent promise (a margin), which would weaken the claim and is not allowed.
2. **B2 (periapse transversality; blocks (C)).** Lemma X handles section tangency, not intrinsic
   degenerate periapses or a constant-distance pair. Needs a higher-order periapse test or a proof
   that the actual orbit's periapses are simple. This is not in the residual list.
3. **B3 (HS, note 15).** The spin-loss rate on a turning leg. Load-bearing for the spin half of
   persistence and for collision-freeness of the critical-shot family (a5 r11, r13). A hand proof
   under review.
4. **B4 (HT, note 16 section 3).** The transport bound `D <= z/1000`. Load-bearing for the cone
   improvement (a5 r12); no weaker hypothesis replaces it.
5. **B5 (HU, note 16 section 6).** The tidal window and the uniform spin floor. Load-bearing for
   the spin floor at the crossing (a5 r14) and hence for the compact family.
6. **B6 (H16, note 16 sections 1 to 4 and f).** Existence, uniqueness and continuity of `v*`.
   Needed for P2 to be well posed.
7. **B7 (P2/P3 equality).** A computable separation or a closed condition; not decidable from a
   positive-width enclosure.
8. **B8 (analytic infrastructure).** The completeness of the reals (not a chemlean rule), the
   interval/Taylor facts, the moving-coefficient Gronwall and vector-budget rules (a4 r8/r10), and
   outward rounding. These are the completeness input and the seven named textbook facts of the
   prefix sibling, plus the two of a4.

None of B1 to B8 is a missing line in the construction. B1 and B2 are obstructions in the present
certificate language; B3 to B6 are note 15/16 hand proofs under review; B7 is the P2/P3 core;
B8 is the analytic base. The child is therefore **reduced**, not proved.

## 8. Checks run

```sh
uv run chemlean three_bodies/leaves/b6-focus-p-p1.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-p-p1.chem.py
uv run ruff check three_bodies/leaves/b6-focus-p-p1.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-p-p1.chem.py
```

Results on 2026-12-13 in this worktree:

```text
b6-focus-p-p1: child P1 reduced; Lemmas S and X kept; closed-floor and transversality blockers named; no sorry.
three_bodies/leaves/b6-focus-p-p1.chem.py: ok (39 theorems; resting 31 on assumptions)
All checks passed!
1 file already formatted
```

`--sorries` lists no sorry. The 31 "on assumptions" are the `given(...)` hypotheses of the scalar
implications, not missing steps. `general_theorem.chem.py --sorries` did not complete within the
time budget; no file it depends on changed. `pytest` and whole-tree ruff were not run, per the
task's scope. No float is used.

## 9. What is shown, and what is not

**Shown, and exact.** The scope counterexample (a1) and the statement that it is class B. Lemma S,
the far-body stabilisation from the class-P cell. Lemma X, the adaptive transversal outward
crossing, which removes the section tangency. The explicit far-potential bound and the energy
radius `r_p <= a`, the compact energy band, the bounded effective threshold, and the spin-floor
scalar chain. The closed-floor obstruction (a2 Theorem B) and the zero-test obstruction. The
corrected width recursion and the fact that the plain recurrence is false. Every exact check is in
the program, no sorry.

**Not shown, and not claimed.** That the child holds with no sorry, no read join and no open
reduction. That a rational kind-P start exists. That any rational start is decided. HS, HT, HU,
H16, or `v*`. That the minimum gap at a boundary start is not exactly `d`. That the actual orbit's
periapses are simple. P2 equality, P3 clearance, or a computable separation. No sibling leaf is
edited; where a sibling is sharper it is cited, not repeated.
