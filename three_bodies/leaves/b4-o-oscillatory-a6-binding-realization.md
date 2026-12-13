# b4-o-oscillatory-a6-binding-realization: the diagonal limit realizes the bindings

Lemma **b4-o-oscillatory-a6-binding-realization**. Group **o-oscillatory** (nodes O1, O2 of
[LEAF_B.md](../../LEAF_B.md)); the interface between O1's orbit and O2's divergence. Inventory
residuals **o-oscillatory-r19** (every binding interval realized) and **o-oscillatory-r20**
(the diagonal limit). Both ids are defined in this leaf and in
[b4-o-oscillatory-real-diagonal](b4-o-oscillatory-real-diagonal.md); they do not appear in a
separate inventory file. Kind: reconstruction of the note 143 diagonal step plus its exact
arithmetic. Program:
[b4-o-oscillatory-a6-binding-realization.chem.py](b4-o-oscillatory-a6-binding-realization.chem.py)
(9 theorems; `ok (9 theorems; resting 9 on assumptions)`; `--sorries` prints nothing). The
program checks the arithmetic of Parts A to E; the analysis (single orbit, fixed point,
diagonal extraction, the bounded-gap lemma) is proved by hand here.

Status: **proved-conditional.** The realization of every binding interval on **one** forward
orbit, the strict peak bound `M_i > T_i` carried through the limit, and the divergence
`M_i -> infinity` are shown from note 143's construction. Since the first pass this file adds
Part B: the **bounded-gap alternative `(BG)` is a theorem** for note 143's construction, not a
hypothesis, so the earlier version's extra input is gone and the `o8` case `(UG)` is seen not
to arise. Two things are still not closed and are stated exactly: (a) the note 143 hypotheses
themselves (existence of the matched edge sequence, strict clearance, the sign test) are
**read, not rechecked** — the read joins `J-fix`, `J-eq`, `J-clr` are note 143's and note 142's
proofs; (b) the phrase **"uniform margin"** has two readings, and the strong one is **false**
(Part E): no positive binding margin is uniform in the trip index `i` once the peaks diverge.
The reading the diagonal step needs — uniform in the diagonal index `k` — is proved.
`strict_closed = false`.

## Sources, and whether they were read

- [Note 143](../notes/143-b-infinite-matches.md), **read in full.** Used: section 1 (hypotheses
  and conclusion; the orbit is one real motion, unbounded and not escaping); section 3 (the
  recursion, the coordinate boxes, the closed binding intervals `I_i` inside `(0, b_i)`, "each
  `b_i` is restricted by just two adjacent passages and its own edge", "no uniformity in `i` is
  needed"); section 4 (the finite fixed point, the diagonal subsequence, "the bindings lie in
  the same compact interval bounded away from zero"); section 6 (the periodic-up-to-isometry
  cycle, and "the new infinite orbit need not be that orbit"); section 7 (the sign test, and
  "no lower bound on the ratio of successive small binding scales"). **Proofs read, not
  rechecked** (joins `J-fix`, `J-eq`).
- [Note 142](../notes/142-b-safe-matches.md), **read in full.** Used: section 1 (the `C^1`
  charts at the section); section 2 (`B_m ~ (4c/3m)^(2/3)`, `D B_m = o(1)`); section 3 (first
  variation of the minimum, `p*`); section 4 (`minimum gap >= d + c t`). **Not rechecked**
  (join `J-clr`).
- [Note 41](../notes/41-b-matched-limits.md), **read in full.** Used: section 1 (the compact
  set of section states, `S` large, the walk bound `v^2 <= 4/R`, the `R''` window
  `-2/R^2 <= v' <= -1/(2R^2)`, the visit and its one maximum); section 3 (the two complete
  motions matched at parabolic infinity). **Not rechecked** (join `J-force`).
- [Note 37](../notes/37-b-transit.md) section 2, **read** (through the cycle calculus). Used:
  the force bound `|W| <= C/R^4`.
- [Note 92](../notes/92-b-return-graph.md) section 1, **read in part.** Used: the infinite
  excursion edge and the unit gap `G_i >= 1`.
- Sibling leaves `o1-rational-peak-obstruction.md`, `o2-visit-peak-time-lower-bound.md`,
  `o6-peaks-diverge-along-cycle.md`, `o7-rational-start-on-the-infinite-orbit.md`,
  `o8-long-gap-and-tangent-histories.md`, `b4-o-oscillatory-cycle-calculus.md`,
  `b4-o-oscillatory-real-diagonal.md`, `b4-o-oscillatory-cycle-invariance.md`,
  `b4-o-oscillatory-c1-note143.md`, `b4-o-oscillatory-real-peak-assembly.md`, **read.** Used:
  the peak/limsup trichotomy (`o1` `Ret(S1)`, Theorem A); the visit duration bound (`o2`, cycle
  calculus §4); the binding/peak sandwich (`o6` Proposition 1, cycle calculus §2); the block
  limit structure theorem (`o8` Theorem A and its Lemma A0 upper bound); the hypothesis
  pinning of note 143 (`c1-note143` section 5: the hypotheses are `H-loop` and `H-N`, and are
  not the theorem's).
- Note 182, the notes 38/39 normalisation, Alekseev, Chazy, GMPS, Sitnikov: **named only,
  not opened.** Nothing here rests on them.

Joins made by reading, checked by no program (each is stated as an assumption in the program
or carried in this file):

- **J-fix.** The finite fixed point of note 143 section 4: a continuous self-map of the box
  `I_1 x ... x I_k` of trial bindings (built from the descending recursion) has a fixed point,
  by the barycentric-subdivision / Sperner argument given there. **Read; not rechecked.**
- **J-eq.** The implicit-function / `C^1`-extension block: the maps `(z_i, psi_i, theta_{i+1})
  = D_i(beta_i, beta_{i+1}, z_{i+1})` are `C^1` near the reference data (note 143 section 3),
  resting on the `C^1` section charts of note 142 sections 1-2. On this chart the passage time
  is a continuous (hence bounded) function of the section data, by continuous dependence and
  transversality (`J-ODE` / `J-cmp`), not by `J-eq` alone. **Read; not rechecked.**
- **J-cmp.** Arzelà-Ascoli plus diagonal extraction on a compact set, and "a closed condition
  passes to limits" (`o8` Theorem A (5)). **Standard; used, not re-derived.**
- **J-ODE.** The flow `Phi^t` is a continuous semigroup on compact time intervals, where all
  gaps are positive. **Standard; used, not re-derived.**
- **J-force.** The walk bound `v^2 <= 4/R` and the visit estimate `-2/R^2 <= R'' <=
  -1/(2R^2)`, via the cycle calculus, itself resting on the force bound `|W| <= C/R^4` of note
  37 section 2 and the smallness of note 41 section 1. **Read; not re-derived.**
- **J-clr.** The clearance input: note 143 section 1 (per-leg strict clearance) and note 142
  section 3 (first variation of the minimum). **Read; not rechecked.**
- **J-use.** The binding/peak sandwich `3/4 <= beta M <= 1` (cycle calculus Proposition 1, from
  `o6`/`o2`, itself resting on `J-force`).

No float run is used. Every number cited is exact or an explicit rational bound. Nothing rests
on a source that was not opened.

## Setting and the exact statement

Fix masses `m_i > 0`, gravity `G`, energy `E < 0`, angular momentum `L`, and a hit distance
`d > 0`. Take the section radius `S` of note 41 section 1 large: `S > 4a`, `S >` initial
diameter, `H^2/S + C/S^2 < 1/2`. Write `W = sqrt(S)` for the walk scale. Work in relative
Jacobi variables, `R = |Y|` the distance of the third body to the pair centre, `e = Y/R`,
`v = R'`, `h = Y x V`, `s = q x u`, `L = n s + f h`. A **visit** is a connected interval with a
fixed strictly nearest pair and `R > S`; it has one maximum, radius `M >= S`. The **binding** at
the maximum is `beta = 1/M - h^2/(2 M^2)` (`o6` J1), and the sandwich `3/4 <= beta M <= 1`
holds (`J-use`).

**A prescription** `P` is: a one-sided sequence of infinite edges `e_i` (note 92) with outgoing
and incoming states `p_i, q_i`; for each `i` a closed binding interval `I_i = [l_i, u_i]` with
`0 < l_i <= u_i < b_i`; a target `T_i = 3/(4 b_i)`; and the note 143 section 1 hypotheses
(per-leg strict clearance including the limiting pericentre, an actual finite passage `P_i` from
`q_i` to `p_{i+1}` in the prescribed transverse branch, and the nonzero-derivative condition of
section 2, or the weaker one-sided sign test of section 7).

**Lemma (exact claim of b4-o-oscillatory-a6-binding-realization).** Let `P` satisfy the note
143 hypotheses and let `b_i -> 0`. Then there is **one** real orbit `x(t)`, `t >= 0`, on the
level `(E, L)`, whose successive trips `i = 1, 2, ...` realize bindings `beta_i in I_i`, with
peaks `M_i > T_i` (so `M_i -> infinity`), whose intervening segments are actual passages in the
prescribed branches with the prescribed pairs, and such that

1. the orbit is a **single** forward orbit, its crossings are ordered in time and
   `alpha_i -> infinity` (Theorem B);
2. the **binding data are carried to the limit**: `beta_i in I_i` with the strict bound
   `beta_i <= u_i < b_i` and `beta_i >= l_i > 0` intact (Theorem C);
3. **no escape**: every trip returns to `R = S`, the peaks diverge (`limsup R = infinity`), and
   `liminf R <= S` (Theorems B, C);
4. per-index strict clearance `delta_i > d` on every limiting trip and passage; the
   **level-uniform** clearance `delta > d` is a separate question (Part E, the remark after
   Theorem D).

The phrase **"uniform margin"** in the task is made precise in Part E: the margin the diagonal
step needs is uniform in the diagonal index `k`, and that is what is proved; uniform in the trip
index `i` is false.

**Scope.** This leaf covers the strict-clearance prescription of note 143 sections 1-4 and 7. The
grazing variant of note 143 section 5 is deliberately not in scope: it is a separate hypothesis
choice about the passage transversality, not a case dropped from the claim proved here, and the
diagonal argument of Parts B-D does not use it.

## Part A. The prescription is realized at every finite length (note 143 sections 3-4)

For each `i`, note 143 section 3 chooses a compact coordinate box about the reference data and
an integer `m_i` so that `B_{m_i}` (note 142 (4)) on the whole box takes values in `I_i`, a
closed interval inside `(0, b_i)`. The phases `theta_i, psi_i` are variables; `theta_1 =
theta_1^0` fixes the rotation.

**Lemma F (finite realization; note 143 section 4, join `J-fix`).** For every `k` there is a
real solution `x_k` on `[0, tau_k]` mirroring the first `k` reference edges and passages, with
all gaps strictly above `d`, and with bindings `beta_i^{(k)} in I_i` for `i = 1, ..., k`.

*Proof.* For a length-`k` list fix the terminal data `z_k = z_k^0`, `psi_k = psi_k^0`, solve
the equations (1) of note 143 in descending order, and read off the continuous self-map of the
box `(beta_1, ..., beta_k) in I_1 x ... x I_k`; a fixed point exists by `J-fix`. Each solution
follows the physical equations through every join by `J-eq`. The clearance is note 143 section 1
and note 142 section 3 (`J-clr`). This is note 143's argument; quoted, not rechecked. `x_k` is
one orbit, not a concatenation of pieces. []

Remark. The crossings of `x_k` satisfy, exactly, `q_i^{(k)} = Phi^{D_i^{(k)}}(p_i^{(k)})` and
`p_{i+1}^{(k)} = Phi^{G_i^{(k)}}(q_i^{(k)})`, with `alpha_{i+1}^{(k)} = alpha_i^{(k)} +
D_i^{(k)} + G_i^{(k)}`. This exactness is what Part C turns into a single orbit in the limit.

## Part B. The bounded-gap alternative is a theorem (new)

The earlier version of this leaf assumed the bounded-gap alternative `(BG)` of `o8` Part C as
extra input, and sent the complementary case `(UG)` (some `G_i = infinity`) to `o8`. That
assumption is not needed. For note 143's own construction, `(BG)` holds per index, and the `(UG)`
case is impossible. The reason is that a note 143 edge sequence comes with **fixed finite
passages**, so both the trip durations and the passage durations are controlled.

**Lemma BG (bounded gaps per index).** For each fixed index `i` there is a constant `C_i <
infinity` with `D_i^{(k)} <= C_i` and `G_i^{(k)} <= C_i` for every `k > i`.

*Proof.* Two bounds.

- **Trip.** On trip `i` of `x_k` the binding lies in `I_i = [l_i, u_i]` with `l_i > 0`. The
  sandwich (`J-use`) gives `beta_i^{(k)} M_i^{(k)} <= 1`, so `M_i^{(k)} <= 1/l_i`. By the walk
  bound `v^2 <= 4/R` (`J-force`, note 41 (1)) the speed at `R = S` is at most `2/W`, and
  `|R''| >= 1/(2R^2) >= 1/(2 (M_i^{(k)})^2)` on the ascent (`J-force`), so the rise lasts at
  most `4 (M_i^{(k)})^2 / W <= 4/(l_i^2 W)`; doubling for the descent,
  `D_i^{(k)} <= 8/(l_i^2 W) =: C_i^{trip}`. **This bound depends on `i` only through `l_i`, and
  S, never on `k`.** Program lemmas `the_trip_duration_is_bounded_by_the_binding_floor` and
  `the_diagonal_index_does_not_move_the_trip_bound` are the exact arithmetic (the cleared form
  `D_i^{(k)} l_i^2 W <= 8`, with `W = sqrt(S)` the join `J-force`).
- **Passage.** The realized passage from `q_i^{(k)}` to `p_{i+1}^{(k)}` is the flow segment in
  the prescribed transverse branch whose section data solve note 143 (1). By continuous
  dependence and transversality of the flow (`J-ODE` / `J-cmp`) on the `C^1` chart (`J-eq`, note
  142 section 1, note 143 sections 2-3), the passage time is a continuous function of the
  section data, and those data range over the fixed compact box of note 143 section 3.
  So `G_i^{(k)} <= C_i^{gap} < infinity`. Note 92 gives the floor `G_i^{(k)} >= 1`, so
  `1 <= G_i^{(k)} <= C_i^{gap}`.

Both bounds hold at fixed `i` for every `k`. []

**Consequence (no `(UG)`, no missing case).** Along any diagonal subsequence `k_j -> infinity`
each sequence `D_i^{(k_j)}`, `G_i^{(k_j)}` is bounded by `C_i`, so its limit `D_i`, `G_i`
(extracted by `J-cmp`) is finite. Hence the `o8` `(UG)` alternative — some gap infinite, the
limit a bounded safe ray — **cannot occur** for a note 143 prescription, and the a6 lemma needs
no bounded-gap hypothesis. This removes the only case the earlier version left to `o8` and
turns the diagonal step of Part C into an unconditional one given the note 143 hypotheses.

## Part C. The diagonal limit is one forward orbit (r20)

The section states lie in a compact set: positions within `S + a` of the centre in the centre
frame and speeds below `V_0` (note 41 section 1), with finitely many pair labels. The bindings
lie in the compact `I_i`; the times are bounded per index by Lemma BG. Extract by `J-cmp`,
diagonally in `i`: a subsequence `k_j` such that for each fixed `i` the states
`p_i^{(k_j)}, q_i^{(k_j)}`, the numbers `beta_i^{(k_j)}`, and the times `D_i^{(k_j)},
G_i^{(k_j)}` all converge to finite limits (`Lemma BG`).

**Theorem B (single orbit).** Under Lemma F and Lemma BG there is a single solution `x` of the
equations of motion on `[0, infinity)` with `x(alpha_i) = p_i` and `x(omega_i) = q_i`, where
`alpha_1 = 0`, `omega_i = alpha_i + D_i`, `alpha_{i+1} = omega_i + G_i`. The crossings are
ordered in time and `alpha_i -> infinity`.

*Proof.* Let `x(t) = Phi^t(p_1)`, the orbit of the limit point `p_1`, defined for all `t >= 0`
by `J-ODE`. Induction on `i`.

- Base: `x(alpha_1) = p_1` by definition.
- Step: suppose `x(alpha_i) = p_i`. For each `k`, `q_i^{(k)} = Phi^{D_i^{(k)}}(p_i^{(k)})`
  exactly. Both sides converge (the left to `q_i`, the right by `J-ODE` to `Phi^{D_i}(p_i)`,
  using `D_i^{(k)} -> D_i` finite by Lemma BG), so `q_i = Phi^{D_i}(p_i) = x(omega_i)`.
  Likewise `p_{i+1}^{(k)} = Phi^{G_i^{(k)}}(q_i^{(k)})` gives `p_{i+1} = Phi^{G_i}(q_i) =
  x(alpha_{i+1})`.

Each limit crossing is reached from the previous by the actual flow for the finite time `G_i`,
so the sequence `(p_i, q_i)` is the orbit of one point, not a collection of independent limit
paths (this is the exact content of r20). The phase pinning `theta_1 = theta_1^0` (Part A)
removes the rotation ambiguity. Time ordering: `D_i > 0` and `G_i >= 1 > 0` (note 92), so
`alpha_{i+1} - alpha_i = D_i + G_i > 0`; and `alpha_i = sum_{j<i}(D_j + G_j) >= sum_{j<i} G_j
>= i - 1 -> infinity`, so the trips are ordered and fill the future. (The program lemma
`the_crossings_of_one_orbit_are_ordered` is this ordering arithmetic; the infinite ascent
needs only the floor `G_i >= 1`, not the divergence of the peaks.) []

## Part D. The binding data are carried to the limit (r19)

**Theorem C (interval and peak).** For every `i`, `beta_i in I_i` and `M_i > T_i`.

*Proof.* Each `beta_i^{(k)} in I_i` and `I_i` is closed, so the limit `beta_i =
lim_j beta_i^{(k_j)} in I_i` (a closed condition passes to limits, `J-cmp` / `o8` Theorem A
(5)). Since `I_i = [l_i, u_i]` with `u_i < b_i`, we have `l_i <= beta_i <= u_i < b_i`
**strictly**: the program lemma `a_realized_binding_keeps_a_strict_interval_margin` (this is
r19). The sandwich (`J-use`, cycle calculus Proposition 1) gives `4 beta_i M_i >= 3`, i.e.
`M_i >= 3/(4 beta_i) >= 3/(4 u_i)`. And `u_i < b_i` with `T_i = 3/(4 b_i)` gives
`4 u_i T_i < 4 b_i T_i = 3`, so `3/(4 u_i) > T_i`. Hence `M_i > T_i`
(`the_realized_binding_keeps_the_peak_above_its_target`). Both inequalities are strict, and they
survive the limit **exactly because** `I_i` is closed and sits strictly inside `(0, b_i)`.

*Peak divergence (O2).* By `the_peak_bound_diverges_with_the_binding_bound`, `M_i >= 3/(4 b_i)`;
with `b_i -> 0`, `M_i -> infinity`. Combined with the infinitely many returns of Theorem B,
`o1`'s trichotomy (`Ret(S1)`, Theorem A) gives `limsup R = infinity` and `liminf R <= S`: the
O2 conclusion, on the **same** orbit that realizes the bindings. []

*No escape.* Every trip returns to `R = S` (the crossings `alpha_i, omega_i` of Theorem B), so
`R` does not tend to infinity; with the diverging peaks, the orbit is unbounded and does not
escape. This is the "no escape" of the lemma.

## Part E. The two readings of "uniform margin"

The task says the diagonal step "is not written out with a uniform margin". The word *uniform*
admits two readings; only one is true, and they must not be confused.

**Reading 1 (uniform in the diagonal index `k`) — proved.** The interval `I_i` is chosen
**once**, before the subsequence `k_j -> infinity` (note 143 sections 3-4). So for fixed `i` the
bounds `beta_i^{(k)} <= u_i < b_i` and `beta_i^{(k)} >= l_i > 0`, and by Lemma BG also the
duration bound `D_i^{(k)} l_i^2 W <= 8`, hold with the **same** constants `u_i, l_i` for every
`k` (program lemmas `the_binding_margin_is_uniform_in_the_diagonal_index`,
`the_diagonal_index_does_not_move_the_trip_bound`). This is exactly the uniformity the limit
step needs: it is why the strict inequality `M_i > T_i` survives as a strict inequality in
Theorem C, rather than degrading to `M_i >= T_i`, and why the durations pass to finite limits in
Theorem B. Note 143 section 3 says this in words: "each `b_i` is restricted by just two adjacent
passages and its own edge. No uniformity in `i` is needed."

**Reading 2 (uniform in the trip index `i`) — false.** A single positive lower margin
`delta_beta > 0` with `beta_i >= delta_beta` for **all** `i` cannot exist once the peaks
diverge. The sandwich `3/4 <= beta_i M_i <= 1` gives `3/(4 M_i) <= beta_i <= 1/M_i`. As
`M_i -> infinity`, `beta_i -> 0`, so `inf_i beta_i = 0` (program lemma
`a_level_uniform_lower_margin_is_impossible`: `beta_i M_i <= 1`, `M_i >= Mstar`,
`Mstar >= 1/eps` give `beta_i <= eps`). This is not a defect of the construction; it is forced
by the divergence the O node demands. It agrees with Theorem A of
[b4-o-oscillatory-cycle-invariance](b4-o-oscillatory-cycle-invariance.md): every trapping rule
set accumulates on the parabolic boundary of the escape set, so `inf_N beta = 0` and no `N` is
compact or carries a level-uniform margin. Note 143 section 7 also says "there is no lower
bound on the ratio of successive small binding scales".

So the **binding** data are carried to the limit with a margin uniform in `k` (Reading 1), and
**not** with a margin uniform in `i` (Reading 2, impossible). The lemma is true in the sense the
diagonal step needs and false in the stronger sense; the two are separated here.

**Theorem D (per-index strict clearance).** For each fixed `i` the limit orbit is strictly clear
on trip `i` and on passage `i`: there is `delta_i > d` with every gap `>= delta_i` on the closure
of that trip and passage.

*Proof.* The boxes of note 143 section 3 are fixed for each index, with slack, before the
diagonal limit is taken. On trip `i` and passage `i` the coordinates lie in a fixed compact box
about the reference data, on which the clearance is at least `delta_i > d` by note 143 section 1
and note 142 section 3 (`J-clr`); "strictly clear" is an open condition on a compact time
interval, so it passes to the limit (`J-cmp`, `o8` Theorem A (5)). Since the box for index `i`
is fixed independently of `k`, the margin `delta_i` does not shrink as `k -> infinity`. []

Remark (clearance is a different margin). Reading 2 above is about the **binding**. The
analogous question for the **clearance** `delta_i > d` is the same shape: Theorem D gives one
`delta_i > d` per index, and a level-uniform `delta > d` is genuinely extra. This is the gap
found in [b4-o-oscillatory-real-diagonal](b4-o-oscillatory-real-diagonal.md) Part 5
(hypothesis `(U)`); it is not re-derived here. The one case where `(U)` holds for free — the
periodic-up-to-isometry cycle of note 143 section 6 — is where every edge is an isometry image
of one edge, so all margins are equal.

## Part F. Changes of pair (O3)

The prescription's edges `e_i` carry a pair label (which binary is the near pair), and note 143
allows the label to change from trip to trip. On each trip of `x_k` the pair is strictly nearest,
so the label is locally constant and takes one of finitely many values. Along the diagonal
subsequence the labels converge, and each limit trip of Theorem B has the corresponding limit
pair strictly nearest. So the limit orbit performs the **prescribed pair changes**: the
diagonal step carries the itinerary's pair sequence to the limit. This is the part of O3
("validate all compact transitions including changes of pair") that the note 143 route
supplies; the remaining O3 content is the transversality and sign test of the passages, which
are the open shared hypotheses of Part G.

## Part G. The exact obstruction to strict closure

The a6 step itself is now complete: Parts B to D prove, from note 143's construction, that the
diagonal limit is one orbit realizing every `I_i` with the strict margins, no escape, and the
prescribed pair changes. What blocks a **strict** closure (`strict_closed = true`) is not a gap
inside the diagonal step but two external inputs, and they are stated exactly so the parent
leaves can carry them.

- **The note 143 hypotheses are read, not rechecked.** `J-fix` (the finite fixed point), `J-eq`
  (the `C^1` chart) and `J-clr` (the strict clearance) are note 143's and note 142's own hand
  proofs; the passage-duration bound of Lemma BG uses `J-ODE` / `J-cmp` on the `J-eq` chart;
  `J-force` rests on note 37 section 2.
  A strict closure would need these re-derived inside chemlean, which this leaf does not do.
- **The prescription `P` itself is open.** The lemma is stated for a given `P` satisfying the
  note 143 hypotheses. Whether such a `P` exists on a level reachable from **rational** data is
  **not decided here**: it is `o5`'s `(E*)`/`(F*)`, `o7`'s `W2`, and the `H-loop`/`H-N` loop of
  [b4-o-oscillatory-real-notes143](b4-o-oscillatory-real-notes143.md) and
  [b4-o-oscillatory-c1-note143](b4-o-oscillatory-c1-note143.md) section 5. Note 143 section 6
  ("the new infinite orbit need not be that orbit") and `c1-note143` section 5 show that
  `H-loop` and `H-N` are genuinely extra conditions, not the theorem's hypotheses. This is the
  one open reduction: it is the existence of `P`, not the diagonal realization of a given `P`.
- **The level-uniform clearance `delta > d`** without `(U)` (Part E, Remark) is a third open
  item, inherited from `b4-o-oscillatory-real-diagonal` Part 5, and is not re-derived here.

**Claim E1 (conditional non-emptiness) — proved.** If a prescription `P` satisfies the note 143
hypotheses, then `Omega(P) != empty`; indeed `Omega(P)` contains the single orbit `x` of
Theorem B. *Proof.* For each `k`, Lemma F supplies `x_k`; Lemma BG makes the durations converge
per index; the diagonal extraction `J-cmp` supplies a convergent subsequence; the induction of
Theorem B exhibits the limit as the orbit of one point `p_1`, whose trips realize the `I_i` with
the prescribed pairs. So `Omega(P)` is non-empty. [] This **refutes** the reading of `o5`/`o7`
in which the diagonal limit might produce no orbit: given the hypotheses, it always produces
one, on a single orbit. (Note 143 section 4 states the conclusion exactly this way, "the
bindings lie in the same compact interval bounded away from zero"; the closedness of `I_i`, the
compactness of the section states, and Lemma BG are what make the limit non-empty and the
passages finite.)

**Claim E2 (existence of `P`) — open, left to the other leaves.** Whether some `P` exists on a
level reachable from **rational** data is not decided here. Note 143 section 6 ("the new
infinite orbit need not be that orbit") shows E1 does not yield the prescribed start. So this
leaf proves the diagonal step realizes the bindings **given** `P`; it does not produce `P`, and
it does not place a rational start on the orbit (that is `o7` Q-O / Q-Omega, and
`b4-a-admission-*`).

## What is shown, and what remains

Shown (by hand and exact arithmetic):

- **Lemma F** (Part A): for every `k` one orbit realizes the first `k` intervals `I_i` (note
  143 sections 3-4, join `J-fix`).
- **Lemma BG** (Part B, new): the trip and passage durations are bounded per index, uniformly in
  the diagonal index `k`; hence the `(BG)` alternative holds and the `o8` `(UG)` case does not
  arise. The earlier version's extra bounded-gap input is removed.
- **Theorem B** (Part C): the diagonal limit is a **single** forward orbit; its crossings are
  ordered and `alpha_i -> infinity` using only the unit gap. This is r20.
- **Theorem C** (Part D): in the limit `beta_i in I_i` with `beta_i <= u_i < b_i` and `beta_i >=
  l_i > 0` strict, and `M_i > T_i`, so `M_i -> infinity`; the orbit does not escape. This is
  r19 and O2's divergence on O1's orbit.
- **Theorem D** (Part E): per-index strict clearance `delta_i > d`.
- **Part F**: the limit orbit performs the prescribed changes of pair.
- **Claim E1** (Part G): given a note 143 prescription `P`, `Omega(P)` is non-empty and contains
  a single orbit.
- **Part E**: the "uniform margin" is uniform in the diagonal index `k` (proved) and not in the
  trip index `i` (impossible).

Not shown (the honest remainder):

- The note 143 hypotheses themselves (existence of the edge sequence, per-leg strict clearance,
  the sign test) — read joins `J-fix`, `J-eq`, `J-cmp`, `J-clr`, `J-force`. **Left open.**
- The existence of a prescription `P` on a rational level (`H-loop`, `H-N`, `o5`/`o7`). **Left
  open** (Claim E2).
- A level-uniform clearance `delta > d` without hypothesis `(U)`
  (`b4-o-oscillatory-real-diagonal` Part 5). **Left open.**

## Interface, and the H side

The O group is **outside** the polar-band subtree H. This leaf uses no H-side statement; the
interface it exposes is to O3 (`o8`, the transition validator, and Part F's pair changes) and to
the P group (`o8` Corollary B1 was the `(UG)` case, now seen not to arise on this route). Where
the O route meets the M1 margin problem (the same inner pair on consecutive trips, the
level-uniform margin), that is the boundary with H and is left to the separate H fleet; the
exact interface is hypothesis `(U)` here and the M1 rules in LEAF_B.md. Nothing in this leaf
depends on an unread source.

## Checks

```sh
uv run chemlean three_bodies/leaves/b4-o-oscillatory-a6-binding-realization.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-o-oscillatory-a6-binding-realization.chem.py
uv run ruff check three_bodies/leaves/b4-o-oscillatory-a6-binding-realization.chem.py
uv run ruff format --check three_bodies/leaves/b4-o-oscillatory-a6-binding-realization.chem.py
```

First command: `ok (9 theorems; resting 9 on assumptions)` plus the four `@main` print lines.
Second: same output, lists no `sorry` (the program has none). Ruff: `All checks passed!`.
Format: already formatted. Markdown is under 500 lines. Full checks (pytest, `--sorries` on
`general_theorem.chem.py`) belong to the final judge. No float run is used; every number is
exact.

**Status: proved-conditional.** Every step is shown except the read-only joins `J-fix`, `J-eq`,
`J-cmp`, `J-ODE`, `J-force`, `J-clr`, `J-use` (note 143/142/41/37/92 proofs read, not
rechecked), and the two open remainders of Part G (existence of `P`; level-uniform clearance
without `(U)`). Since the first pass, the `(BG)` input is discharged as Lemma BG, so the one
case previously sent to `o8` is closed. The strong reading of "uniform margin" is refuted
(Part E). No step is a new rule of proof, so no chemlean change is needed. `strict_closed =
false`.
