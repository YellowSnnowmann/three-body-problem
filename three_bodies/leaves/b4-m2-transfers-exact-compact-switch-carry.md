# b4-m2-transfers-exact-compact-switch-carry

Group m2-transfers, residual ids **m2-transfers-r17** (per-switch loss) and
**m2-transfers-r20** (certificate carry). Serves node M2 of [`LEAF_B.md`](../../LEAF_B.md),
and the interface of `s2-switch-certificate-carry` and
`r2-g3-s2-finite-segment-switch-budget`.

Program: `b4-m2-transfers-exact-compact-switch-carry.totum.py` (31 theorems, 5 named
`sorry`s, 17 resting on assumptions; `--sorries` lists the five).

**Status: proved-conditional, with the uniform-data-loss reading refuted.** The exact
per-switch jump is derived, and an exact gate state shows no loss `c(masses, E, L, gate)`
exists. The sharp history-dependent replacement is the exact accumulated exchange and a
direct segment-diameter floor `(2/21) c_min / S`, both checked. The innermost inputs are a
turn sandwich, the gate mechanics of note 107, the validated-launch leaf and the tail leaf,
all named below. No step is joined by reading except the listed hand joins. Not strict-closed
(named `sorry`s, listed joins).

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [`r2-g3-s2-finite-segment-switch-budget`](r2-g3-s2-finite-segment-switch-budget.md) | read in full. Its `N <= 1 + 2 V tau/((h-1)d)` and its `per_switch_loss_c` sorry are the starting point. |
| [`s2-switch-certificate-carry`](s2-switch-certificate-carry.md) | read in full. Theorem A, section 3 faults (i)-(iii), section 4 (additive loss fails), C1-C3. |
| [`m2-band-transfer`](m2-band-transfer.md) | read in full. Section 3 state example (re-checked here exactly); (C3) margin floor = radius ceiling. |
| [`m2-turn-margin-formula`](m2-turn-margin-formula.md) | read in full. The far-body form of the margin and the sandwich. |
| [`m2-gate-exact-decision`](m2-gate-exact-decision.md) | read in full. The gate table over 195 starts. |
| [`m2-infinite-switches-time`](m2-infinite-switches-time.md) | read in full. Dwell time, the count, DENS. |
| [`m2-frozen-reduces-to-M1`](m2-frozen-reduces-to-M1.md) | read in full. Case I/II, the refuted Case-II diameter bound. |
| [`s2-jacobi-change-map`](s2-jacobi-change-map.md) | read in full. Weighted-norm isometry (loss 1), Euclidean norm at most phi. |
| `b4-m2-transfers-uniform-turn-sandwich.totum.py` | read. The two turn sandwiches as checked algebra. |
| `b4-m2-transfers-section-and-kink-repair.totum.py` | read. The `(2/21) c_k / R` pinch and the section `S`. |
| `b4-m2-transfers-dwell-and-reentry-interface.totum.py` | read (header and Part A). Lagrange split, dwell time, count, speed constant. |
| [`CORE-c5-s2tail`](CORE-c5-s2tail.md) | read in full. `spin_floor_for_all_time`, `is_kind_O_empty_in_case_II`, (Sw). |
| [`LEAF_B.md`](../../LEAF_B.md), [`ROUND2.md`](ROUND2.md), [`README.md`](README.md), [`CONTINUE.md`](../../CONTINUE.md) | read. |
| `notes/107-b-handover-gate.md` | **quoted only** (through the leaves above). Not read here. Nothing rests on it except through a named `sorry`. |
| `notes/183`, `notes/184` (subtree H) | not read, not touched. |
| Outside papers | none used. |

## 0. Statement of the lemma, split

On a labelled orbit history between turns, with inner pair `P_n = {i,j}` and far body
`k_n`, the **margin** is `u_n = E_{P_n} - E`, a state function. A **switch** is a change
of `P` at a hysteresis time (rule of `s2-hysteresis-dwell-time`). The residual asks for the
per-switch quantity and the inter-switch carry that a compact-segment certificate needs, and
for one of three outcomes on each admitted compact segment.

The lemma is a disjunction: (I) a uniform `c` for the exact jump plus enclosure loss and a
separate inter-switch carry, giving `Nc` on the segment; or (II) no uniform `c`, plus the
sharp history-dependent replacement. **The answer is (II) for the data-only reading and (I)
for the segment reading**; the two are reconciled in section 3. Part A derives the
quantities; Part B the signed carry; Part C the decision; Part D the trichotomy; Part E
Theorem A and its corollary; Part F the routing.

## 1. Part A. The exact per-switch quantities

### A1. The exact jump. Proved.

On the crossing set `r_ij = r_ik = p` the two margins in the far-body form (`G = 1`,
`m2-turn-margin-formula` section 1) are

    u_ij = m_k (m_i/p + m_j/r_jk) - T_k,    u_ik = m_j (m_i/p + m_k/r_jk) - T_j,

with `T_k`, `T_j` the far kinetic energies. The `m_j m_k / r_jk` terms are identical and
cancel, giving the **exact identity** `(X)`:

    u_ij - u_ik = (m_k - m_j) m_i / p - (T_k - T_j).                     (X)

Chem `the_exact_per_switch_jump_identity` (linear identity, for all masses, `p`, `T`). Its
first term is fixed by the masses and the gap; its second is the difference of two far
kinetic energies, which the gate does not bound. For equal masses `(X)` is exactly
`T_j - T_k` (`on_equal_masses_the_jump_is_minus_the_far_kinetic_difference`).

### A2. No uniform data-function `c`. Refuted, at the level of a state.

`m2-band-transfer` section 3 exhibits one exact state with the gate and `r_ij = r_ik = 1`
where `u_ij > 0` and `u_ik < 0` (masses `(7/20, 21/100, 11/50)`, isosceles with
`r_jk = 400/10001`). The program re-checks every number exactly:

* `the_example_is_an_isoceles_gate_state`: `r_ij = r_ik = 1`, `r_jk = 400/10001 < 1`,
  `W > 0`, `K > max((A+B)^3, (A/2+B)^2 (4A+B))`;
* `no_data_function_per_switch_loss_exists`: `u_ij > 0 > u_ik`;
* `the_crossing_identity_holds_at_the_example`: `(X)` at the state.

**Consequence.** There is **no** function `c(masses, E, L, d, gate) > 0` with
`u_new >= c` at every safe gate crossing state: the same data give `u_ik < 0 < u_ij`. So
the residual `per_switch_loss_c` of `r2-g3-s2-finite-segment-switch-budget` is **not** a
data function. This is the state-level refutation; it is not yet shown to lie on a safe
orbit (J-orbit, section 6).

### A3. The enclosure-loss term.

The task also asks for the **enclosure loss** of re-expressing the state in the new Jacobi
chart. This depends on the norm (`s2-jacobi-change-map` section 5):

* **Weighted norm** `n|q|^2 + f|Y|^2`: the change map is an isometry (`A^T W' A = W`), so
  the loss per switch is **exactly 0**, hence the total enclosure loss over any number of
  switches is 0. Chem `the_weighted_norm_change_map_has_zero_enclosure_loss`.
* **Euclidean norm**: the width grows by at most `phi = (1+sqrt5)/2` per switch, so the
  `n`-th loss is `phi^{n-1}(phi-1) w`, which is **not constant**. Chem
  `the_euclidean_norm_gives_a_growing_enclosure_loss` (arithmetic with `phi^2 = phi + 1`).

So the enclosure loss has a uniform `c` (namely 0) **only** in the weighted norm; stated in
the Euclidean norm it is not a sum of equal losses. This is the second correction the task
text does not state. The weighted norm is the one a transfer certificate should use.

## 2. Part B. The inter-switch carry, signed

Between two switches the pair is fixed, and the margin is a state function: `u = E_P - E`.
Since `E` is conserved, `du/dt = dE_P/dt = q'.F_tide`, the **tide work**. Across a switch
`u` jumps by `(X)`. So over a labelled history `t_0 < t_1 < ... < t_N` of switches, with
`J_n` the jump `(X)` at `t_n` and `W_n` the tide work on the leg `(t_n, t_{n+1})`,

    u_N - u_0 = sum_n J_n + sum_n W_n.                                   (T)

Chem `the_accumulated_exchange_is_a_signed_telescoping_sum` (two steps; the general case is
the same telescope) and `the_carry_is_the_signed_sum_not_the_sum_of_absolute_values`.

**The `Nc` form is wrong.** `(T)` is a sum of **signed** terms. The absolute-value sum
`sum |J_n| + sum |W_n|` can diverge while `(T)` stays bounded: with alternating signs,
`c - c + c - c + ...` is 0 or `c` (bounded) while the absolute sum is `Nc`. Chem
`an_oscillating_signed_sum_is_bounded_while_the_absolute_sum_grows`. This is the exact form
of the failure in `s2-switch-certificate-carry` section 4: an additive loss `e - Nc` is not
what the orbit does. **The exact carry is `(T)`, not a sum of absolute losses.**

## 3. Part C. The decision: no data-`c`, but a segment floor

Two readings of "uniform `c`" must be separated.

* **Data reading (refuted, A2).** No `c(masses, E, L, d, gate)` bounds the jump, because a
  state with the same data has `u_ik < 0`.
* **Segment reading (holds).** On a **fixed compact segment** the state is bounded, so the
  jump `(X)` *is* bounded (its right side depends only on the segment's bounds) — no
  explicit constant is computed; what is used is the direct turn floor `(F)` below. This is
  the sharp history-dependent replacement: `c` is a function of the segment's own bounds, not
  of the data alone.

**The segment floor.** At every turn beyond the section (`R in [6 b_0, S]`) the pinch
(`b4-m2-transfers-section-and-kink-repair`, `G2`) gives `u R >= (2/21) c_k`, so

    u >= (2/21) c_k / R >= (2/21) c_min / S  =:  c_seg > 0,              (F)

with `c_min = min_k c_k` and `c_k = m_k (M - m_k)` (all `G = 1`). Chem
`a_radius_ceiling_gives_a_uniform_margin_on_the_segment` and
`the_compact_segment_carry_is_positive_and_uniform`. The two directions are also checked:
a uniform margin forces a radius ceiling (`a_uniform_margin_forces_a_radius_ceiling`,
`u R <= (345/343) B_max`), and a small margin forces a large radius
(`a_small_margin_forces_a_large_radius`).

So the "separate inter-switch carry" on a compact segment is the **constant `c_seg`** of
`(F)`. There is no summation: `(F)` is a direct floor, valid at every turn of the segment.
The `Nc` form is not needed and is not what the orbit gives.

**The oscillatory alternative.** The contrapositive of `(F)` is the sharp no-margin
statement: if the turn margins have infimum 0, then the turn radii are unbounded
(`u <= e` forces `R >= (2/21) c_min / e`, chem
`the_oscillatory_alternative_is_vanishing_margin_or_unbounded_radius`). So there are exactly
two alternatives on a bounded time window: a positive segment floor `(F)`, or turn radii
that grow without bound (kind O). This is "produce the oscillatory alternative rather than
declare a margin": the lemma produces `(F)` when the diameter is bounded, and kind O when it
is not.

## 4. Part D. The compact-segment trichotomy

On a compact segment (a time interval with gap floor `d > 0` and diameter `<= S`),
exactly one of the following holds, and the three are exhaustive:

1. **Validated next outward launch.** There is an outward crossing of `S_star` after the
   segment with the next admitted pair and a positive turn-radius ceiling. Supplied by
   `b4-m2-transfers-continuous-validated-sections` (separate leaf, named `sorry`
   `the_validated_next_outward_launch`).
2. **Hit.** Some gap reaches `d` within the segment. The gap is continuous and `d` is a
   fixed rational, so this is a finite check (`the_hit_case_is_decided_by_the_gap_floor`).
3. **Infinite compact tail.** No outward crossing beyond `S_star` for all later time; the
   orbit stays in the compact region for ever. This needs a tail certificate, a spin floor
   for all time (the `spin_floor_for_all_time` of `c5-s2tail` / `CONTINUE.md` c5), named
   `sorry` `the_infinite_compact_tail_certificate`.

Exhaustiveness: cases 2 and 3 split on whether some gap reaches `d`; cases 1 and 3 split on
whether an outward crossing beyond `S_star` exists (chem `the_trichotomy_excludes_the_boundary`:
a gap is `< d` or `>= d`, with no third case). Mutual exclusivity is by the parentheses.

**Finiteness on a compact segment.** Consecutive switches are at least
`tau_h = (h-1)d/(2V)` apart (`m2-infinite-switches-time` Lemma 1), so on `[0, T]` there are
at most `1 + 2VT/((h-1)d)` switches. Chem `the_switch_count_on_a_compact_segment_is_finite`
and `the_dwell_time_is_positive_for_every_hysteresis_above_one`. So on a compact segment the
labelled itinerary is a **finite word**; the infinite-word case is exactly the tail (case 3).

## 5. Part E. Theorem A and the seven-level corollary

**Theorem A (re-proof).** Fix a level with the gate of note 107 for the body `i` at some
`hg >= h`. On a safe prefix, no change of assignment between `ij` and `ik` happens at any
time `t_1 > 0`.

*Proof.* At a change `(S)` gives `r_ij = h r_ik`, `r_jk >= r_ik = p`. Since `h <= hg`,
`max(r_ij, r_ik) = h r_ik <= hg p`, so the state is in the gate band of body `i` (chem
`the_gate_band_contains_the_switch_state`). The gate gives `r_jk < t p` with `t < 1`. But
`(S)` gives `r_jk >= p`, and `t < 1` gives `t p < p`. Hence `p <= r_jk < t p < p`, a
contradiction. Equivalently, with `t <= 1`, `r_jk >= p > 0` forces `r_jk >= t p`, so the
strict gate inequality fails (chem `the_gate_forbids_the_shared_body_switch`). []

The step `r_jk >= p` uses the global-minimum rule (the new pair is a nearest of all three);
without it the gate does not contradict `(S)` (`s2-switch-certificate-carry` section 2).
Only `y < t < 1` is used, not the margin, the spins, `G0` or `eta`.

**Corollary (seven levels).** Any two pairs of bodies share exactly one body
(`every_pair_of_pairs_shares_exactly_one_body`). So on a level gated for **all three**
bodies, every pair-transition is excluded, and no change of binary ever occurs. The gate
table of `m2-gate-exact-decision` gives exactly these levels: **314, 341, 376, 1102, 1544,
1947, 1987** — seven of them. On these the far body is fixed by the initial rule and M2
reduces to M1 (same pair). Chem `the_routing_counts_of_blocked_transitions` and
`the_all_gated_levels_reduce_M2_to_M1`.

## 6. Part F. Routing the partly gated and ungated directions

Each level has three pair-transitions: `ij<->ik` (share `i`), `ij<->jk` (share `j`),
`ik<->jk` (share `k`). The gate for a body excludes the one transition sharing it.

* **All three gated (7 levels).** 3 of 3 transitions excluded; M2 reduces to M1.
* **One body gated (5 levels: 101, 551, 1059, 1320, 1561).** Exactly 1 transition excluded
  (the one sharing the gated body); the other **2 go through the compact-segment decision**
  of section 4. No additive-loss assumption is made for them.
* **Ungated (183 levels).** 0 excluded; all **3 transitions go through the decision**.

The counts: `7 + 5 = 12` starts with a gate, `12 + 183 = 195` in all (chem
`the_level_counts_add_up`). So every non-excluded direction is decided by section 4
(launch / hit / tail), and no direction assumes additivity of losses. The uniform-data-`c`
route of `r2-g3-s2-finite-segment-switch-budget` is not used for any of them: it is refuted
(A2) and replaced by the segment floor `(F)`.

## 7. Joins by reading, and named `sorry`s

**Joins made only by reading (no program checks these):**

* **J-sand.** The turn sandwich `0.74 w <= u <= 1.01 w` and `(2/21) c_k / R <= u`, from
  `m2-turn-margin-formula` / `b4-m2-transfers-uniform-turn-sandwich`, resting there on two
  textbook calculus lemmas (Taylor remainder, mean value) and the quoted turn hypotheses
  `R >= 8 r`, `R >= 2 h^2/(G M)` beyond `S1`.
* **J-gate.** The mechanics of note 107 sections 1 and 2 (the arithmetic test excludes the
  band `y in [t, 1+h]`). Note 107 quoted, not read here.
* **J-jacobi.** The Jacobi split of the energy, used through the far-body form of the margin
  (`m2-turn-margin-formula` section 1).
* **J-orbit.** The state of A2 is not shown to lie on a safe orbit with an earlier turn of
  margin `e`. A2 refutes a claim about states only. (This is `m2-band-transfer`'s J-orbit.)
* **J-table.** The gate table over the 195 starts is quoted from `m2-gate-exact-decision`,
  not recomputed here.

**Named `sorry`s in the program (5):**

1. `the_turn_sandwich_holds_at_every_turn_beyond_S1` (J-sand).
2. `the_gate_mechanics_of_note_107` (J-gate).
3. `the_validated_next_outward_launch` (section 4 case 1; leaf
   `b4-m2-transfers-continuous-validated-sections`).
4. `the_infinite_compact_tail_certificate` (section 4 case 3; `c5-s2tail` T).
5. `the_gate_first_principles_leaf` (the gate in from-first-principles form; leaf
   `b4-m2-transfers-gate-from-first-principles`).

**No float run.** All numbers are exact rationals.

## 8. Verdict

* The exact per-switch jump `(X)` is derived; the exact inter-switch carry is the signed
  telescoping `(T)`, not a sum of absolute losses.
* No data-function per-switch loss `c` exists (A2, exact gate state). The `per_switch_loss_c`
  of `r2-g3-s2-finite-segment-switch-budget` is refuted in that reading.
* The **sharp history-dependent replacement** is the segment floor `(F)`
  `c_seg = (2/21) c_min / S > 0`, valid at every turn of a fixed compact segment, plus the
  exact carry `(T)` between turns. The `the_margin_across_a_compact_segment_with_switches`
  sorry of `s2-switch-certificate-carry` is replaced by `(F)` + `(T)`.
* On each admitted compact segment, exactly one of launch / hit / tail holds (section 4);
  the launch and tail branches are the named separate leaves, the hit branch is a finite check.
* Theorem A and the seven-level corollary are re-proved on the note-107 mechanics.
* Partly gated and ungated directions are routed through the decision, with no additive-loss
  assumption.

**Status: proved-conditional.** Every algebraic step is shown; the innermost inputs are the
five named `sorry`s above (a turn sandwich, the gate mechanics, two separate leaves, and the
gate first-principles leaf). No step is joined by reading except the hand joins J-sand, J-gate,
J-jacobi, J-orbit, J-table. **Not strict-closed.**

## 9. Checks run

```sh
uv run totum three_bodies/leaves/b4-m2-transfers-exact-compact-switch-carry.totum.py
uv run totum --sorries three_bodies/leaves/b4-m2-transfers-exact-compact-switch-carry.totum.py
```

The first reports `ok`/`not finished` with **31 theorems, 5 resting on sorry, 17 on
assumptions**. The second lists exactly the five `sorry`s of section 7. No `general_theorem`
check and no full test suite were run (final judge's job).
