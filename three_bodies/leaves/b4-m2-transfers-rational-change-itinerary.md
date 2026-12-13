# b4-m2-transfers-rational-change-itinerary: finite or infinite hysteresis changes on a rational start

Group `m2-transfers`. Residual ids **m2-transfers-r2** (M2 node; finite changes) and
**m2-transfers-r19** (finite changes on a rational level). Serves node M2 of
[LEAF_B.md](../../LEAF_B.md). Kind: new math, exact arithmetic. Program:
[b4-m2-transfers-rational-change-itinerary.chem.py](b4-m2-transfers-rational-change-itinerary.chem.py)
(21 theorems; `--sorries` lists 4, all named in section 9).

**Status: reduced.** The lemma is cut into the pieces that are exactly decidable and the pieces
that are open, and each open piece is stated exactly. Proved, with exact rational arithmetic and
no `sorry`: the `t = 0` change is a comparison of **squared** gaps (no square root is taken); a
held pair that is already a minimiser never changes at `t = 0`; at a change at `t > 0` the held gap
is **strictly** above the minimum (so the held pair is not nearest); the seven fully gated levels
have `N_ch <= 1`, from the gate contradiction on squared gaps; the switch surface is monotone in
`h`, so `N_ch` is nonincreasing in `h`; the dwell bound `t_{n+1} - t_n >= tau` and the count
`N_ch(T) <= 1 + T/tau`. Not proved: that the first change time is a rational function of the data;
that any rational start realises an infinite itinerary; and the a priori time bound that would make
`N_ch(x)` computable in the finite case. Nothing here closes node M2; `strict_closed = false`.

The claim as asked ("decide, for every rational start, whether the hysteresis changes are finite")
is **not decided here** and, section 6 shows, is **not decided by the standing hypotheses**. What is
new is the exact reduction: the `t = 0` and gated parts are decided; the ungated part is reduced to
one exact statement (section 6) whose two cases are the bound and kind O of node B.

## Joins made by reading, and sources

No program checks these. The `.chem.py` checks exact scalar algebra only.

| Join | What it is | Status |
| --- | --- | --- |
| **J-rule** | The hysteresis rule (global-minimum): change from `P` when `g_P = h gmin`; the new pair `Q` is any pair with `g_Q = gmin`; the `t = 0` change is the inequality `g_{P0}(0) >= h g_Q(0)`. Read from `s2-hysteresis-dwell-time` sections 2 and 3. | read |
| **J-gate** | Note 107 sections 1 and 2: in the band `max(r_ij, r_ik) <= hg p` one has `y = r_jk/p < t < 1`. Read via `s2-switch-certificate-carry` and `r2-g4-ledger-K4`; not re-derived. | read (note 107) |
| **J-census** | The 12 gated starts, 7 fully gated (314, 341, 376, 1102, 1544, 1947, 1987) and 5 partly gated (101, 551, 1059, 1320, 1561) with `h in (1, 1.002]`. Quoted from `b4-m2-transfers-independent-gate-census` section 5. | read |
| **J-dwell** | The dwell proof (speed bound `V`, Lipschitz gaps, the gap-difference step). Restated in section 6 from `s2-hysteresis-dwell-time` and `b4-m2-transfers-dwell-and-reentry-interface` Part A. | read |
| **J-exch** | The signed accumulated exchange `e_n = e_0 - S_n` and the criterion `inf e_n >= eps iff sup S_n <= e_0 - eps`, from `b4-m2-transfers-switch-density-and-accumulated-exchange` sections 1 and 2. | read |
| **J-far** | The far-set fact (beyond the section `S = max(S1, 6 b0, 2 b0/delta)` the nearest pair is locally constant), from `b4-m2-transfers-section-and-kink-repair` section 5. | read |
| **J-analytic** | Real analyticity of the flow on a NOHIT orbit, so a difference of two gaps has isolated zeros unless it vanishes identically. Standard. | hand |
| **J-sqrt** | Squaring is strictly increasing on `[0, infinity)`, so `g_P >= h gmin iff g_P^2 >= h^2 gmin^2` for the nonnegative gaps. Standard. | hand |

Sources.

| Source | Status |
| --- | --- |
| `three_bodies/leaves/r2-g4-ledger-K4-finite-pair-changes-or-summable-loss.md` | **read in full** |
| `three_bodies/leaves/t1-hypothesis-ledger.md` | **read in full** (row `M2.FINITE_CHANGES`) |
| `three_bodies/leaves/s2-switch-certificate-carry.md` | **read in full** |
| `three_bodies/leaves/s2-hysteresis-dwell-time.md` | **read** (via the two files above, which restate it) |
| `three_bodies/leaves/m2-infinite-switches-time.md` | **read in full** |
| `three_bodies/leaves/b4-m2-transfers-switch-density-and-accumulated-exchange.md` | **read in full** |
| `three_bodies/leaves/b4-m2-transfers-section-and-kink-repair.md` | **read in full** |
| `three_bodies/leaves/b4-m2-transfers-independent-gate-census.md`, `b4-m2-transfers-dwell-and-reentry-interface.md` | **read in full** |
| `LEAF_B.md`, `three_bodies/leaves/README.md`, `CONTINUE.md`, `B-NONH-AUDIT.md` | **read** |
| `three_bodies/notes/107-b-handover-gate.md` | **not opened.** Used only through the leaves (J-gate) |
| Chenciner-Montgomery (figure-eight), Simo initial data | **quoted from memory, not read.** Only as the refutation of the universal statement (section 6); no rational-start conclusion rests on it |

No outside paper is used. Nothing rests on a source only quoted. No float run is used.

## 0. The claim, and what "decide" means

The task asks: for every rational start `x` on each of the 183 ungated levels, and on the
non-excluded pair directions of the 5 partly gated levels, decide whether the **hysteresis** changes
of the nearest pair are finite; if finite give a computable `N_ch(x)`, the last change time and the
final pair; if infinite certify the infinite itinerary. Analyse **true** changes separately, include
exact ties and the `t = 0` change; on the 7 fully gated levels prove `N_ch <= 1`.

Three objects have to be kept apart (the K4 leaf already separates the first two):

* the **hysteresis** pair, the current binary of the rule (J-rule);
* the **true** nearest pair, the global argmin of the three gaps, which is not unique at a tie;
* the **settings** the ask distinguishes: fully gated (7 starts), partly gated (5 starts), ungated
  (183 starts).

`N_ch` is the number of change times; a change at `t = 0` counts.

## 1. Conventions

**Setting.** `G = 1`, masses `m_1, m_2, m_3 > 0`, a solution on `[0, infinity)` with energy
`E = -W < 0` in the centre-of-mass frame and all gaps `>= d > 0` (NOHIT). Then the motion is real
analytic (J-analytic). Write `gmin(t) = min(g_12, g_13, g_23)` and fix `h > 1`. Two squared gaps
`g_a^2, g_b^2` are rational at a rational time (a squared distance of rational points).

**The rule (J-rule).** The held pair `P` changes at the first `t >= t_prev` with `g_P(t) = h gmin(t)`;
the new pair is any pair `Q` with `g_Q(t) = gmin(t)`. At `t = 0` only the inequality
`g_{P0}(0) >= h gmin(0)` is known (K4 section 2).

**Ties.** If two pairs tie for the minimum at the change time, the rule names more than one `Q`.
To be deterministic, fix once and for all an order on the three pairs and let `Q` be the first
minimiser in that order. This is a convention, not a mathematical choice; it is what makes `N_ch(x)`
a function rather than a relation. The program's `an_exact_tie_for_the_minimum_is_decided_by_squared_gaps`
checks that an exact tie at `t = 0` is still decided by squared gaps.

**Grazing.** A time where `g_P = h gmin` but the comparison `g_P - h gmin` does not change sign is a
**graze** (a touch). Because the rule uses equality `= h gmin` (not strict), a graze is a change time.
The first zero of the analytic comparison is well defined whether or not the sign changes, so the
existence and count arguments below do not need a sign change (they use least zeros, not the
intermediate value theorem). This is the only place the K4 dwell proof's intermediate-value step is
repaired: it used a sign change, which can fail at a graze.

## 2. The `t = 0` change is decided exactly (proved)

**Proposition 1.** Let the three initial squared gaps be `A = g_{P0}(0)^2`, and the smallest be
`m = min(A, B, C)` (rational). Then a change fires at `t = 0` iff `A >= h^2 m`.

*Proof.* `gmin(0) = sqrt(min(A,B,C)) = sqrt(m)` because `sqrt` is increasing. The condition
`g_{P0}(0) >= h gmin(0)` is `sqrt(A) >= h sqrt(m)`; both sides are nonnegative, so by J-sqrt it is
equivalent to `A >= h^2 m`. [] Chem: `the_t_zero_change_reduces_to_a_rational_comparison`,
`concrete_start_with_a_change_at_zero`, `concrete_start_with_no_change_at_zero`.

No square root is taken: `A, B, C, h` are rational, so the decision is one exact rational
comparison. This closes the `t = 0` row of the ask completely.

**Proposition 2 (already-minimal held pair).** If the held pair is a minimiser, `A <= B` and
`A <= C`, then no change fires at `t = 0`: `A < h^2 A` for `h > 1`, `A > 0`. Chem:
`a_held_pair_already_minimal_does_not_change_at_zero`. []

So on any level, whether the very first change happens is decidable by exact arithmetic on the
rational start. Both `concrete_` theorems are exact rational starts `(0,0),(1,0),(0,5)` and
`(0,0),(1,0),(0,1)`.

## 3. True changes vs hysteresis changes (proved, separated)

**Proposition 3 (held pair is strictly not nearest at a change).** At a hysteresis change at
`t > 0`, `g_P(t) = h gmin(t)` with `h > 1` and `gmin(t) > 0`, so `g_P(t)^2 > gmin(t)^2`: the held
pair is **strictly** not a minimiser there. Chem:
`at_a_change_the_held_gap_squared_is_strictly_above_the_minimum_squared`. []

**Proposition 4 (a true change is a tie of the two smallest gaps).** A true nearest-pair change is a
time where the argmin set changes, i.e. where the two smallest gaps are equal. Equivalently the
comparison `g_a - g_b` has a zero there for the two competing pairs. Chem:
`at_a_true_change_the_two_smallest_gaps_are_equal`. []

**Proposition 5 (true changes are locally finite).** On a NOHIT orbit the function
`phi = (g_12 - g_13)(g_12 - g_23)(g_13 - g_23)` is real analytic (J-analytic). Its zero set is all
of `[0, infinity)` or a discrete set (J-analytic: zeros of a non-identically-zero analytic function
are isolated). Hence either two gaps are identically equal on the orbit, or the true change times
form a discrete set, finite in every compact interval.

*Proof.* The pair-distance functions are analytic where positive (J-analytic), so `phi` is analytic;
`phi = 0` is exactly a tie of two gaps, which contains every true change. An analytic function is
either identically zero or has isolated zeros. []

**Degenerate case.** Two gaps identically equal happens, e.g. on the isosceles family (two equal
masses, the third on the axis) where `g_{k1} = g_{k2}` for all time. Then the argmin can be two pairs
throughout, and the tie-break of section 1 is what makes the process deterministic. The fully
equilateral Lagrange motion (all three gaps equal) has the held pair always a minimiser, so `N_ch = 0`
there (Proposition 2 has `A = m` at every time); its data is irrational, so it is not a rational
start, but the statement is exact.

**Contrast.** True changes have no dwell bound (Proposition 5 gives local finiteness by analyticity,
but zeros of `phi` can accumulate at `infinity`, as `sin t` shows); hysteresis changes have the dwell
bound (section 6) but no analyticity exclusion, because the comparison `g_P - h gmin` is not
analytic at the kinks of `gmin`. This is the precise sense in which the two notions differ, and why
the ask's instruction to treat them separately is necessary.

**Reduction of the true-change count (J-far).** By the far-set fact, beyond the section
`S = max(S1, 6 b0, 2 b0/delta)` the nearest pair is locally constant, so there are no true changes
where `Rmax > S`. Combined with Proposition 5: true changes occur only in the compact region
`Rmax <= S`, and there are finitely many of them in any compact time interval. Hence the true-change
count is infinite iff the orbit re-enters `{Rmax <= S}` infinitely often and keeps tying. That is the
excursion count of nodes M0 and O, not a statement about the gate.

## 4. The seven fully gated levels: `N_ch <= 1` (proved-conditional on the gate)

**Proposition 6 (gate contradiction on squared gaps).** On a level with the gate for the body `i`
(J-gate), no hysteresis change between `ij` and `ik` happens at any `t > 0`.

*Proof.* At such a change at `t > 0`, with `p = r_ik`, the state is on the band edge: `r_ij = h p`
and `r_jk >= p` (the new pair is a global minimiser, J-rule). Since `h <= hg`, `max(r_ij, r_ik) =
h p <= hg p`, so the state is in the gate band. J-gate gives `r_jk < t p` with `t < 1`. Squaring,
`r_jk^2 < t^2 p^2 < p^2`. But `r_jk >= p` gives `r_jk^2 >= p^2`. Contradiction. [] Chem:
`under_the_gate_the_third_pair_squared_is_at_least_t_squared_p_squared`,
`the_gate_contradiction_is_exact`.

**Corollary (full gate).** On a fully gated level the gate holds for all three bodies. Every two
pairs share a body, so Proposition 6 forbids every change at `t > 0`. The only possible change is at
`t = 0` (Proposition 1). Hence `N_ch = 0` if no `t = 0` change fires and `N_ch = 1` otherwise:  **
`N_ch <= 1`, and both the decision and the final pair are computable from `x` by exact arithmetic**
(Proposition 1 decides the `t = 0` change; the final pair is the minimiser held after it).

This is the ask's "prove `N_ch <= 1` on the seven fully gated levels", re-derived from the gate on
squared gaps, conditional on J-gate and J-census. The 7 starts are 314, 341, 376, 1102, 1544, 1947,
1987 (J-census). Chem: `the_level_census_is_seven_plus_five_plus_one_eighty_three`.

## 5. The five partly gated levels

On a partly gated level the gate holds for one body `i` only (J-census). Proposition 6 forbids
changes between `ij` and `ik` at `t > 0`. The remaining changes are `jk <-> ij` and `jk <-> ik`
(they share the non-gated bodies `j` and `k`), and the gate says nothing about them (the band
hypothesis is not met at such a state, K4 section 3). So on a partly gated level the held pair
alternates `jk, {ij or ik}, jk, {ij or ik}, ...`, and the question is whether `jk` recurs finitely
often. This is the **same open statement** as the ungated case, section 6; the gate removes only the
`ij <-> ik` transitions. Chem: nothing to check here beyond Proposition 6 and the census.

## 6. The 183 ungated levels: the reduction

**F (the open statement).** For each rational start `x` of an ungated level with `E < 0` and NOHIT,
the hysteresis pair changes finitely often.

**Proposition 7 (F is not decided by the standing hypotheses).** From `E < 0`, NOHIT, positive
masses and the dwell bound alone, no conclusion about finiteness follows: both a finite and an
infinite schedule satisfy all of them with the same constants. Chem:
`the_standing_hypotheses_admit_a_finite_itinerary`,
`the_standing_hypotheses_admit_an_infinite_itinerary`.

*Proof.* The only general bound on the change times is the dwell bound `t_{n+1} - t_n >= tau > 0`
(section 7). The schedule `(0)` (one change) and the schedule `t_k = (k-1) tau` both satisfy it, and
the second is infinite. So the hypotheses admit both. [] This is the abstract-model argument of
`b4-m2-transfers-switch-density-and-accumulated-exchange` Proposition 7, restated for the count
rather than the density. It is not a density, nullness or stability statement.

**Corollary (the universal reading is false).** "`N_ch` is finite for every start with `E < 0`,
NOHIT, positive masses" is false: the figure-eight of Chenciner-Montgomery is a periodic planar orbit
with `E < 0` and no collision, and its nearest pair changes six times a period (quoted, not read;
K4 section 4). Its data is irrational, so this does **not** decide F for rational starts. It only
shows F cannot be proved from the standing hypotheses alone, which Proposition 7 already shows
without the orbit.

**Reduction of F.** By the dwell bound the change times are globally separated by `tau`, so infinite
changes means `t_n -> infinity` (no accumulation). Thus F is: does the held pair reach `h gmin`
only finitely often. Two exact reformulations:

1. **Trap form.** `N_ch < infinity` iff there is a time `T` and a pair `P` with `g_P(t) < h gmin(t)`
   for all `t >= T` with `P` held. The set `{g_P < h gmin}` is open; the orbit either eventually
   stays in one of them (finite) or keeps leaving (infinite).
2. **Signed exchange form (J-exch).** If the changes are infinite, write the launch margin
   `e_n = u_{P_n}(t_n)` and the signed losses; `e_n = e_0 - S_n`, and the margin survives every
   change iff `sup_n S_n <= e_0 - eps`. Chem (restated):
   `a_margin_floor_is_a_bound_on_the_signed_cumulative_loss`. The sum of absolute losses is neither
   necessary nor sufficient (J-exch section 3).

Neither form makes F smaller: form 1 is the tail question, form 2 is the same tail question in the
margin coordinates. So:

> **F is equivalent to the node B / S2 tail question.** F is decided the moment the orbit's tail is
> confined to a compact set (then finitely many changes, and `N_ch` is computable from a validated
> enclosure, section 8) or is shown to keep leaving every transient (then kind O, section 8).

This is exactly the "finite itineraries or a controlled compact return map; where those fail, the
oscillatory alternative" of the strategy note. The return map here is the itinerary map
(change time, held pair) -> (next change time, next held pair); it is well defined by J-dwell and
J-rule, and F is the statement that its orbit is eventually a fixed point rather than an infinite
orbit.

## 7. Monotonicity in `h`, and the count

**Proposition 8 (switch surface grows with `h`).** For `h1 <= h2` and `B > 0`, `A >= h2 B` implies
`A >= h1 B`: the `h2` switch surface contains the `h1` surface. Chem:
`the_switch_surface_grows_with_the_hysteresis`. []

**Corollary.** For a fixed held pair the first change time is nondecreasing in `h` and `N_ch` is
nonincreasing in `h`: `N_ch(h2) <= N_ch(h1)` for `h1 <= h2`. Chem (scalar model):
`a_larger_hysteresis_changes_no_later`. So the `N_ch <= 1` of section 4 holds for every
`h in (1, hg]`, and it suffices to prove it at the largest `h` of the level; the census's
`h in (1, 1.002]` is covered.

**Proposition 9 (dwell step and count).** Consecutive change times satisfy `t_{n+1} - t_n >= tau`,
`tau = (h-1) d / (2V)`, and hence `N_ch(T) <= 1 + T/tau`, `t_n >= (n-1) tau`. Chem:
`the_dwell_time_is_the_gap_change_over_twice_the_speed`,
`the_change_count_needs_the_previous_dwell_times`. Proof is J-dwell (restated). []

The bound grows with `T` and is not a bound on the total; it is the only general count bound, which
is why Proposition 7 holds.

## 8. The infinite case: bounded vs kind O (interface)

If F fails, the changes are infinite and `t_n -> infinity`. The ask then wants bounded versus kind O,
using the infinite-itinerary and accumulated-exchange lemmas. The exact object is form 2 of
section 6:

* **Bounded (kind B).** If `sup_n` turn radius `< infinity` (a diameter bound), the trap of form 1
  holds and the margin survives every change; `N_ch` is finite or the bounded orbit is periodic.
  This is node B (j7 of the exchange leaf; `m2-band-transfer` section 4 gives the constants).
* **Kind O.** If the peaks diverge, the orbit returns arbitrarily far; the accumulated exchange is
  then governed by the signed-partial-sum criterion (J-exch), and the per-trip bounds give no
  summable dominator (J-exch Proposition 5). This is node O1/O2.

Both cases are node B / S2, outside this leaf's scope; the interface is exact and is what a consumer
needs. The `h`-monotonicity of section 7 does not help here, because the infinite itinerary is the
`t_n -> infinity` regime.

## 9. The verdict, the sorries, and what is open

Proved exactly here (hand plus chem, no `sorry`): Propositions 1 to 9, with the exact-rational
theorems named in sections 2 to 7. The `t = 0` decision, the gated levels, the true/hysteresis
separation, and the `h`-monotonicity are complete.

Named `sorry`s (the genuinely open steps, all in the program and listed by `--sorries`):

* `the_gate_itself_is_note_107` — the gate mechanics (J-gate); read, not re-derived.
* `an_a_priori_bound_on_the_last_change_time` — in the finite case, a computable `N_ch(x)` and the
  last change time need a validated enclosure up to an a priori bound `T_last`, which is node B.
  Without it, `N_ch(x)` is not computable by exact arithmetic even when finite.
* `a_rational_start_realises_the_infinite_itinerary` — no rational start with infinitely many
  changes is exhibited (the figure-eight is irrational).
* `the_tail_decision_is_bounded_or_kind_O` — node B / S2.

**What is not proved, and why the status is reduced.** F (section 6) is open for the 183 ungated
levels and the non-excluded directions of the 5 partly gated levels; the finite case's computable
`N_ch(x)` needs the node B time bound; and the infinite case's bounded/kind-O split is node B / S2.
The lemma is a sharp reduction, not a closure.

**The one genuine impossibility.** `N_ch(x)` is **not** a rational function of the rational data:
the first change time is the least zero of `g_P - h gmin`, a transcendental quantity defined by the
flow, so no exact-rational formula exists; only validated enclosures (node B) can compute it. This is
why the ask's "give a computable `N_ch(x)`" cannot be met by arithmetic alone, and why the reduction
routes the finite case through node B.

## 10. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run ruff check three_bodies/leaves/b4-m2-transfers-rational-change-itinerary.chem.py
uv run ruff format --check three_bodies/leaves/b4-m2-transfers-rational-change-itinerary.chem.py
uv run chemlean three_bodies/leaves/b4-m2-transfers-rational-change-itinerary.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m2-transfers-rational-change-itinerary.chem.py
```

Results:

* ruff: `All checks passed!`; format: `1 file already formatted`.
* `chemlean`: `not finished (21 theorems; resting 4 on sorry, 13 on assumptions)`, exit 0.
* `--sorries` lists exactly the four named `sorry`s above (lines 256, 265, 273, 281). The 13
  "resting on assumptions" are the `given`-based theorems whose steps are the exact algebra of
  sections 2 to 7.
* No float run is used; every number in the program is an exact fraction.

**Strict closure: not reached.** `status = reduced`, `strict_closed = false`. No node closes. The
joins J-rule, J-gate, J-census, J-dwell, J-exch, J-far are named and bounded; the four `sorry`s are
the open pieces; F is open for the ungated and partly gated levels.
