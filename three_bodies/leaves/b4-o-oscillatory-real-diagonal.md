# b4-o-oscillatory-real-diagonal: one real orbit realizes every selected binding interval

The O group of `LEAF_B.md` (rows O1, O2, O3). Covers the inventory residuals
**o-oscillatory-r19** and **o-oscillatory-r20** (the single-orbit and diagonal-limit step behind
O1/O2). Program: `b4-o-oscillatory-real-diagonal.chem.py`. `uv run chemlean` on it prints
`ok (6 theorems; resting 6 on assumptions)`; `uv run chemlean --sorries` on it prints nothing (no
`sorry`). It checks only the strictness arithmetic of Parts 3 to 5; the analysis is by hand here.

Status: **proved-conditional.** The single-orbit diagonal limit (Theorem B), the interval and peak
strictness (Theorem C) and per-index strict clearance (Theorem D) are shown. The *uniform* clearance
`delta > d` (Theorem E) is shown **only under the extra hypothesis (U)** that the chosen prescription
has a common positive clearance; note 143 section 1 alone gives only per-index strictness, and (U) is
strictly stronger. That is the one honest gap and it is stated precisely in Part 5.
`strict_closed = false`.

## Sources, and joins made by reading

Read in full for this leaf:

- [note 143](../notes/143-b-infinite-matches.md), **read in full.** Used: section 1 (hypotheses and
  conclusion), section 3 (the recursion, the closed intervals `I_i`, the boxes), section 4 (the finite
  fixed point and the diagonal subsequence), section 7 (the sign test and "no lower bound on the ratio
  of successive binding scales"). Its proofs are note 143's; not rechecked.
- [note 142](../notes/142-b-safe-matches.md), **read in full.** Used: section 1 (the `C^1` charts at
  the section), section 2 (`B_m ~ (4c/3m)^(2/3)`, `D B_m = o(1)`), section 3 (first variation of the
  minimum, `p*`), section 4 (`minimum gap >= d + c t`). Not rechecked.
- [note 41](../notes/41-b-matched-limits.md), **read in full.** Used: section 1 (compacts, `S` large,
  the visit estimate), section 3 (the two complete motions and matching `Z`). Not rechecked.
- `o1-rational-peak-obstruction.md`, `o6-peaks-diverge-along-cycle.md`,
  `o7-rational-start-on-the-infinite-orbit.md`, `o8-long-gap-and-tangent-histories.md`,
  `b4-o-oscillatory-cycle-calculus.md`, **read in full.** `o1` gives the peak/limsup equivalence
  (`Ret(S1)`); `o6` gives the binding/peak sandwich and the divergence-along-cycle step; `o8` gives the
  block-limit structure theorem (its Theorem A is the general diagonal extraction); the cycle calculus
  gives the visit estimate, the sandwich and the non-Zeno time bound used below.

Quoted, not opened here (nothing rests on them beyond what the leaves above already rest on):

- notes 38, 39 (binding/`B_m` normalisation) and note 37 section 2 (force bound `|W| <= C/R^4`): used
  through `o6` and `b4-o-oscillatory-cycle-calculus`, both of which read them.
- note 92 (return graph): used through `o8` and note 143.
- note 182: named only, not used.

Joins made by reading, named, no program checks them:

- **J-fix.** The finite fixed point of note 143 section 4 (a continuous self-map of a box has a fixed
  point; the Sperner/barycentric argument is given there). Read; not rechecked.
- **J-eq.** The implicit-function / `C^1`-extension block: the maps `(z_i,psi_i,theta_{i+1}) =
  D_i(beta_i,beta_{i+1},z_{i+1})` are `C^1` near the reference data (note 143 section 3), resting on
  the `C^1` section charts of note 142 sections 1-2. Read; not rechecked.
- **J-cmp.** Arzela-Ascoli plus diagonal extraction on a compact set (the `o8` Theorem A mechanism).
  Standard; used, not re-derived.
- **J-ODE.** The flow `Phi^t` is a continuous semigroup on compact time intervals and has the group
  property, where all gaps are positive. Standard; used, not re-derived.
- **J-force.** The visit estimate `-2/R^2 <= R'' <= -1/(2 R^2)` (via the cycle calculus, itself
  resting on note 37 section 2). Read; not re-derived.
- **J-clr.** The clearance input: note 143 section 1 (per-leg strict clearance) and note 142 section 3
  (first variation of the minimum). Read; not rechecked.
- **J-div.** Non-Zeno: from `D_i >= (pi/2) M_i^(3/2) - 2 C0` (cycle calculus) and `M_i -> infinity`,
  `sum_i D_i = infinity`, so the crossing times have no finite accumulation point.

No float run is used. Every number cited is exact or an explicit rational bound.

## Setting and the exact statement

Fix masses `m_i > 0`, gravity `G`, energy `E < 0`, angular momentum `L` (scalar in the plane, vector
in space), and a hit distance `d > 0`. Take the section radius `S` of note 41 section 1 large:
`S > 4a`, `S > initial diameter`, `H^2/S + C/S^2 < 1/2`. Work in relative Jacobi variables, `R = |Y|`
the distance of the third body to the pair centre, `e = Y/R`, `v = R'`, `h = Y x V`, `s = q x u`,
`L = n s + f h`. A **visit** is a connected interval with a fixed strictly nearest pair and `R > S`
(note 41); it has one maximum, radius `M`. The **binding** at the maximum is
`beta = 1/M - h^2/(2 M^2)`, and the cycle calculus gives the sandwich `3/4 <= beta M <= 1`.

**A prescription** `P` is: a one-sided sequence of infinite edges `e_i` (note 92) with outgoing and
incoming states `p_i, q_i`; for each `i` a closed binding interval `I_i = [l_i, u_i]` with
`0 < l_i <= u_i < b_i`; a target `T_i = 3/(4 b_i)`; and the note 143 section 1 hypotheses (per-leg
strict clearance, an actual finite passage `P_i` from `q_i` to `p_{i+1}` in the prescribed transverse
branch, and the nonzero-derivative condition of section 2, or the weaker sign test of section 7).

**Lemma (b4-o-oscillatory-real-diagonal, exact claim).** Let `P` satisfy the note 143 hypotheses, and
let `b_i -> 0`. Then there is a single real orbit `x(t)`, `t >= 0`, on the level `(E, L)`, whose
successive trips realize bindings `beta_i in I_i`, with peaks `M_i > T_i` (so `M_i -> infinity`),
whose intervening segments are actual passages in the prescribed branches, and such that
* the orbit is a single forward orbit (one solution, not a union of unrelated limit pieces): Part 3,
  and its crossings are ordered in time and `t_i -> infinity`: Part 3;
* each trip and passage is strictly clear, gaps `>= delta_i > d`: Part 4 (Theorem D);
* with the extra hypothesis (U) below, gaps `>= delta > d` for one `delta` at all times: Part 5
  (Theorem E).

## Part 1. The prescription is realized at each finite length (note 143 sections 3-4)

For each `i`, note 143 section 3 chooses a compact coordinate box about the reference data and an
integer `m_i` so that `B_{m_i}` (note 142 (4)) on the whole box takes values in `I_i`, a closed
interval inside `(0, b_i)`. The phases `theta_i, psi_i` are variables; the first phase is pinned,
`theta_1 = theta_1^0`, which fixes the rotation of the orbit.

**Lemma F (finite fixed point; note 143 section 4).** For every `k` there is a real solution `x_k`
on `[0, tau_k]` mirroring the first `k` reference edges and passages, with all gaps strictly above
`d`, and with bindings `beta_i^{(k)} in I_i` for `i = 1, ..., k`.

*Proof.* For a length-`k` list, fix the terminal data `z_k = z_k^0`, `psi_k = psi_k^0` and solve the
equations (1) of note 143 in descending order, then read off the continuous self-map of the box of
trial bindings `(beta_1, ..., beta_k) in I_1 x ... x I_k`; a fixed point exists by J-fix. Each
solution follows the physical equations through every join by note 142 (J-eq). The clearance is note
143 section 1 and note 142 section 3 (J-clr). This is note 143's argument; it is quoted, not
rechecked. `x_k` is one orbit, not a concatenation of separate pieces. []

Remark. `x_k` is a genuine orbit: its crossings satisfy, exactly,
`q_i^{(k)} = Phi^{D_i^{(k)}}(p_i^{(k)})` and `p_{i+1}^{(k)} = Phi^{G_i^{(k)}}(q_i^{(k)})`, and the
crossing times satisfy `alpha_{i+1}^{(k)} = alpha_i^{(k)} + D_i^{(k)} + G_i^{(k)}`. This exactness is
what Part 3 turns into a single orbit in the limit.

## Part 2. The diagonal extraction (the data converge)

The section states lie in a compact set: positions within `S + a` of the centre in the centre frame and
speeds below `V_0` (note 41 section 1), with finitely many pair labels. The bindings lie in the
compact `I_i`; the times in `[1, infinity]` (`G_i >= 1` by note 92; `D_i > 0`). Extract by J-cmp,
diagonally in `i`: a subsequence `k_j` such that for each fixed `i` the states `p_i^{(k_j)},
q_i^{(k_j)}`, the numbers `beta_i^{(k_j)}`, and the times `D_i^{(k_j)}, G_i^{(k_j)}` all converge.

**Bounded-gap choice (BG).** Choose the subsequence so that for every fixed `i` the limits `D_i, G_i`
are finite. This is possible exactly when, along the subsequence, `D_i^{(k)}` and `G_i^{(k)}` are
bounded for each fixed `i` (the `(BG)` alternative of `o8` Part C). The complementary case `(UG)`
(some `G_i = infinity`) is the `o8` case (b): the limit at that side is a bounded safe ray, not an
oscillatory return, and is handled by the P-type statement, not here. So the lemma below is stated in
the lossless form "`(BG)` per index"; the loss of a bare bounded-gap hypothesis is exactly `o8` Part C.

## Part 3. The limit is one forward orbit (Theorem B)

**Theorem B.** Under Lemma F and (BG), there is a single solution `x` of the equations of motion on
`[0, infinity)` with `x(alpha_i) = p_i` and `x(omega_i) = q_i`, where
`alpha_1 = 0`, `omega_i = alpha_i + D_i`, `alpha_{i+1} = omega_i + G_i`. In particular the crossings
are the crossings of one orbit, ordered in time, and `alpha_i -> infinity`.

*Proof.* Let `x(t) = Phi^t(p_1)`, the orbit of the limit point `p_1`, defined for all `t >= 0` by
J-ODE. We prove by induction that `x(alpha_i) = p_i` and `x(omega_i) = q_i`.

- Base, `i = 1`: `alpha_1 = 0` gives `x(alpha_1) = p_1` by definition.
- Step. Suppose `x(alpha_i) = p_i`. For each `k`, `q_i^{(k)} = Phi^{D_i^{(k)}}(p_i^{(k)})` exactly.
  Both sides converge (the left to `q_i`, the right by J-ODE to `Phi^{D_i}(p_i)`, using `D_i^{(k)} ->
  D_i` finite), so `q_i = Phi^{D_i}(p_i) = x(alpha_i + D_i) = x(omega_i)`. Likewise
  `p_{i+1}^{(k)} = Phi^{G_i^{(k)}}(q_i^{(k)})` gives `p_{i+1} = Phi^{G_i}(q_i) = x(omega_i + G_i) =
  x(alpha_{i+1})`.

This is a genuine single orbit: each limit crossing is reached from the previous one by the actual
flow for the finite time `G_i`, so the sequence `(p_i, q_i)` is the orbit of one point, not a
collection of independent limit paths. The phase pinning `theta_1 = theta_1^0` (Part 1) removes the
rotation ambiguity, so `x` is determined, not a family.

Time ordering. `D_i > 0` and `G_i >= 1 > 0`, so `alpha_{i+1} - alpha_i = D_i + G_i > 0`. By J-div the
durations satisfy `D_i >= (pi/2) M_i^(3/2) - 2 C0`; since `M_i > T_i = 3/(4 b_i) -> infinity`
(Theorem C below), `D_i -> infinity`, so `alpha_i -> infinity`. The trips are ordered and fill the
future. []

Remark. The relation `p_{i+1} = Phi^{G_i}(q_i)` is the precise sense in which "the limit is one orbit,
not unrelated limit paths": without it (the `(UG)` case) the two sides are only matched at infinity
(`o8` Corollary B1) and no finite passage joins them. The matrix facts of Part 3 (`beta_i in [l_i,u_i]`
strictly inside, positive durations, increasing crossings) are the program lemmas
`a_closed_interval_strictly_inside_is_strictly_below_the_bound` and `strictly_ordered_crossing_times`.

## Part 4. The limiting trip keeps its strict data (Theorem C, Theorem D)

**Theorem C (interval and peak).** For every `i`, `beta_i in I_i` and `M_i > T_i`.

*Proof.* Each `beta_i^{(k)} in I_i` and `I_i` is closed, so the limit `beta_i = lim_j beta_i^{(k_j)}
in I_i` (`o8` Theorem A (5); a closed condition passes to limits). Since `I_i = [l_i, u_i]` with
`u_i < b_i`, we have `beta_i <= u_i < b_i` strictly. The binding/peak sandwich (cycle calculus, `o6`
Proposition 1) gives `4 beta_i M_i >= 3`, i.e. `M_i >= 3/(4 beta_i) >= 3/(4 u_i)`. And `u_i < b_i`
with `T_i = 3/(4 b_i)` gives `4 u_i T_i < 4 b_i T_i = 3`, so `3/(4 u_i) > T_i`. Hence
`M_i > T_i`. Both inequalities are strict, and they survive the limit exactly because `I_i` is closed
and sits strictly inside `(0, b_i)`. With `b_i -> 0`, `T_i -> infinity`, so `M_i -> infinity`. The
program lemmas `the_rule_forces_the_interval_top_below_the_binding_bound`,
`a_small_binding_keeps_the_peak_strictly_above_the_target` and
`the_peak_bound_is_monotone_in_the_binding_bound` are the arithmetic of this step. []

*Peak divergence (O2).* By the program lemma `the_peak_bound_is_monotone_in_the_binding_bound`,
`M_i >= 3/(4 b_i)`; with `b_i <= b_1/i` say, `M_i -> infinity`. Combined with `o1`'s trichotomy
(`Ret(S1)` from the infinitely many returns) this gives `limsup R = infinity`: the O2 conclusion.

**Theorem D (per-index strict clearance).** For each fixed `i`, the limit orbit is strictly clear on
trip `i` and on passage `i`: there is `delta_i > d` with every gap `>= delta_i` on the closure of that
trip and passage.

*Proof.* The boxes of note 143 section 3 are fixed for each index, with slack, before the diagonal
limit is taken. On trip `i` and passage `i` the coordinates lie in a fixed compact box about the
reference data, on which the clearance is at least `delta_i > d` by note 143 section 1 and note 142
section 3 (J-clr); "strictly clear" is an open condition on a compact time interval, so it passes to
the limit (J-cmp, `o8` Theorem A (5)). Since the box for index `i` is fixed independently of `k`, the
margin `delta_i` does not shrink as `k -> infinity`. []

## Part 5. Uniform clearance and the one honest gap (Theorem E)

Theorem D gives one margin `delta_i > d` per index. A single margin for all times is a stronger
statement.

**Hypothesis (U).** The prescription `P` has a **common positive clearance**: there is `eta > 0` such
that every reference edge and every reference passage of `P`, including each limiting binary
pericentre, has all gaps at least `d + eta`.

**Theorem E.** Under (U) the limit orbit of Theorem B has all gaps `>= d + eta/2 > d` for all
`t >= 0`; that is, a uniform `delta = d + eta/2 > d` on every limiting leg and passage.

*Proof.* With (U) the boxes of note 143 section 3 can be shrunk, by continuity of the passage maps
(J-eq) and the first-variation estimate of note 142 section 3, so that every finite approximant `x_k`
and every reference leg is clear by at least `d + eta/2`. The limit `x` is the uniform limit of the
`x_k` on each compact time interval (J-ODE), and `gap >= d + eta/2` is a closed condition, so it
passes to `x` (`o8` Theorem A (5)). Since the bound is independent of the time interval, it holds on
all of `[0, infinity)`. []

**The gap, stated exactly.** Note 143 section 1 requires only *per-index* strict clearance: for each
`i` the limiting binary pericentre of edge `i` is strictly above `d`, but nothing forces the margins
`delta_i = d + eta_i` to have `inf_i eta_i > 0`. Note 143 section 7 says explicitly that there is "no
lower bound on the ratio of successive small binding scales", and note 142 section 4 gives only
`minimum gap >= d + c t` on the finite trips approaching an edge with limiting pericentre `d` — a
margin that tends to `0` as `t -> 0`. Hence (U) is **not** implied by the note 143 section 1
hypotheses, and the diagonal machinery of Parts 2-3 cannot manufacture it: the limit `x` of orbits
with margins `delta_k = d + eta_k -> d` has `inf_t gap(t) >= d`, possibly `= d`. So the *uniform*
`delta > d` is genuinely extra.

Sufficient condition for (U), making Theorem E unconditional on a special class: the periodic-up-to-
isometry cycle of note 143 section 6. There the edges are images `g^i(e_0)` of one edge `e_0` under an
isometry `g` preserving `L` and the level; an isometry preserves all body distances, so every edge has
the *same* clearance `eta = clearance(e_0) > 0`, and all passages are images of one. Then (U) holds
with this `eta`, and Theorem E gives a uniform `delta > d`. This is the "selected matched-limit cycle"
route named in the strategy: it is exactly the case where the uniform clearance question is settled by
symmetry rather than by a bound on the margins.

## Part 6. What is shown, and what remains

Shown:

- **Theorem B.** The diagonal limit is a single forward orbit; its crossings are ordered in time and
  `t_i -> infinity`. This is the "single-orbit, diagonal-limit" content the residuals r19/r20 ask for,
  and it is exactly `o8`'s Theorem A chain relation, here tied to the note 143 fixed-point boxes so
  that the binding intervals are controlled.
- **Theorem C.** In the limit, `beta_i in I_i` (closedness) and `M_i > T_i` (strictness from `I_i`
  strictly inside `(0, b_i)`); `M_i -> infinity` as `b_i -> 0`. This supplies O2's divergence given
  O1's returns.
- **Theorem D.** Per-index strict clearance `delta_i > d` on every limiting leg and passage.
- **Theorem E.** Uniform `delta > d` under (U); and the isometry-cycle case gives (U) for free.

Not shown, and left open (this is the gap):

- **The uniform clearance `delta > d` without (U).** Part 5 shows it needs the extra hypothesis (U);
  note 143 section 1 alone gives only `inf_i delta_i >= d`. To close it one must prove that the chosen
  prescription's margins are bounded below — e.g. construct the edge sequence from a single cycle
  (isometry route, done above) or from a compact family with a common clearance — or show that no
  oscillatory orbit of this kind has a uniform clearance. Not decided here.
- **The rational start (O3).** This leaf constructs a real orbit at the prescription's level `(E, L)`;
  it does not place a rational start on it. That is `o7` Q-O / Q-Omega and `b4-a-admission-*`, still
  open. The energy of a rational start is usually irrational (`o7` section 1), so the level is not
  free.
- **The passage rule validation (O3).** This leaf uses the note 143 hypotheses as given; checking them
  for a concrete start (transversality, the sign test, pair changes) is the O3 side
  (`r2-g8-o-close-encounter-transitions`, review gap HN2).

Interface. This leaf uses no H-side statement; the O group is outside H. Where O depends on the
`(UG)`/P-type alternative, it is left to the P group (`o8` Corollary B1); where it needs
transversality it is left to O3.

**Status: proved-conditional.** Shown up to the read joins J-fix, J-eq, J-cmp, J-ODE, J-force, J-clr,
J-div, and conditional on (U) for the uniform clearance. No `sorry`; the program has none. The one
open reduction is the uniform clearance without (U), stated in Part 5. `strict_closed = false`.
