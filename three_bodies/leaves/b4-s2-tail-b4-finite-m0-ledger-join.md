# b4-s2-tail-b4-finite-m0-ledger-join: trip facts, the total M0 engine, and the rewritten ledger

Node b4-s2-tail, group s2-tail (S2 compact encounters and infinite tails). Integration, tractability
3/5. Program: `b4-s2-tail-b4-finite-m0-ledger-join.totum.py`
(`uv run totum FILE`, then `--sorries`; 19 theorems, 9 named `sorry`s, 3 resting on `given`
assumptions, no error).

**Status: proved-conditional.** Three pieces are shown: (1) the trip facts F1 to F4 with the
opening-leg exception and the analyticity exclusion of finite accumulation (all by hand, modulo the
one analyticity join); (2) a total M0 engine whose soundness is unconditional and whose totality is
*exactly* one open input, `NB(d, S1)`; (3) a rewrite of the six S2 ledger rows and the M1-with-S2
interface with the soundness and totality that are actually proved here. None of the three open
sorries of `CORE-c5-s2tail.md` is closed: the tail input `NB(d, S1)` is left named and open,
owned by the analytic strategy. This leaf states the interface; it does not prove `NB(d, S1)`.

Covers residual ids **s2-tail-r58** (trip facts J1-J7, opening leg, analyticity), **s2-tail-r59**
(the total finite M0 engine and its one all-time input) and **s2-tail-r62** (the rewritten
M1-with-S2 interface and the S2 half of the t1 ledger). The id letters are inferred from the task
text; nothing else in the repo names them.

## Sources, and joins made by reading

| Source | Status | Used for |
| --- | --- | --- |
| `m0-dichotomy-last-trip.md` | **read in full.** | The J1-J7 joins, F1-F4, the dichotomy, the section 5 corrections. Re-derived here. |
| `fact_what_is_left.totum.py` (`the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size`, `a_far_body_in_a_bounded_stretch_turns_back`, `a_far_body_that_has_turned_back_comes_below_S1`, `a_far_body_goes_out_or_turns_back`) | **read**: statements and docstrings, not every proof. | J1 (the far-body pull), F2, F3. |
| `the_end_state.totum.py` (`staying_is_the_margin_at_every_turn`) | **read**: docstring, claim, tree. | The margin and the "every trip ends in a turn" wording. |
| `what_staying_rests_on.totum.py` (`at_a_turn_the_pair_keeps_back`) | **read**: statement. | The finite-turn margin. |
| `m0-confinement-bound.md` | **read in full.** | Case (iii) confinement set `X0 = {gaps >= d, diameter < S1 + a}`. |
| `m0-recurrence-excludes-nothing.md` | **read in full.** | Why recurrence/virial do not discharge M0 (the negative tools). |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md` | **read in full.** | Theorem F: admission = gap floor on one bounded window. Joins J1-J9 inherited. |
| `c5-s2tail-B5-what-is-left-of-the-margin-core.md` | **read in full.** | The turn-state margin, the pinch `104/441`, Thm 4.1 `MG <=> BR <=> bounded diameter`. |
| `t1-hypothesis-ledger.md` | **read in full.** | The six S2 rows rewritten in section 7. |
| `r2-g2-m1-assembly-with-s2-interface.md` | **read in full.** | A5', the corrected assembly; section 8 states its S2 interface. |
| `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md` | **read in full.** | The sibling "analytic strategy": the total S2 routing and the tail-certificate oracle. Consumed here as the one open input. |
| `LEAF_B.md` (nodes S2, M0, M1), `CONTINUE.md`, `CORE-c5-s2tail.md` | **read.** | The tree, the verdict, the three open pieces. |
| GMPS, Fejoz, Zhao, Herman, Moeckel | **quoted only, not read.** | Named where they bound the open question. Nothing here rests on them. |

Joins that no program checks (each a named `sorry` in the program unless it is textbook):

* **J-AN.** Real analyticity of the three-body flow off collisions; a solution of an analytic ODE is
  analytic in `t`. Textbook, **not read** in a text this run. The one join of Lemma A (section 4).
* **J-ROLLE.** Rolle's theorem and the mean value theorem. Textbook, **not read**. Used in F2 and F4.
* **J-FP.** The far-body pull (F3's engine): on `R >= S1 = max(8 rho, 2 C / K)`,
  `-3K/(2R^2) <= R'' <= -K/(2R^2) < 0`. **Read** from `fact_what_is_left` (J1 of the m0 leaf).
* **J-CONT.** `R` is continuous across `R = S1`; the nearest pair is unique for `R >= S1/2`, so `R`
  is a single `C^2` function across the section. **Read** from `fact_what_is_left` (m0 J2). I did
  not re-derive the uniqueness constant.
* **J-CONF.** `m0-confinement-bound` (read). Used for case (iii)'s compact set `X0`.
* **J-B3.** `c5-s2tail-B3` Theorem F and its joins J1-J9 (B1, B2, the pair calculus, the tidal and
  speed bounds, the S1 admission test, the hand phase walk J7, the Jacobi split, collinear
  invariance). The admission rewrite rests on it.
* **J-B5.** `c5-s2tail-B5` Theorem 4.1 and Corollary 5.1 (the turn dichotomy and the pinch).
* **J-TAIL.** `NB(d, S1)` for rational non-homographic starts: the single open input, and the
  residual of the analytic strategy leaf. **Open.**

A float run is evidence, not proof. This file uses none. Every number in the program is an exact
fraction.

## 1. Setting and interface

`G = 1`, exact rational masses `m_a > 0`, exact rational start, energy `E = -W < 0`, fixed hit
distance `d > 0`, section `S1` as in `fact_what_is_left`, `P = m1 m2 + m1 m3 + m2 m3`, `e = -E`.
**NOHIT(d):** every gap is `>= d` for all `t >= 0`. Fix the far body `k` of the nearest pair
`{i,j}`; `R = |x_k - c_ij|` is the distance of `k` from the middle of the pair.

`U = {t >= 0 : R(t) > S1}`. A **trip** is a maximal interval of `U`. A **turn** is a time in `U`
with `R'(t) = 0`. `R_n` is the value of `R` at turn `n`.

S2's input `y` is an admitted inward crossing or the initial compact state. S2 must return a finite
exact certificate of (a) the floor `>= d` to the next launch with the launch admitted, or (b)
`NB(d, S1)`: `gmin >= d` and `R <= S1` for all `t >= t_0`. This leaf supplies the finite substrate
for (a) and the exact interface for (b).

## 2. The trip facts F1 to F4

Let `T` be a trip. On `T`, `R'' < 0` (J-FP). Write `T = (a, b)` (its ends; `a = 0` or `b = +inf`
allowed).

* **F1. `T` has at most one turn.** `R'` is strictly decreasing on `T` (since `R'' < 0`), so it has
  at most one zero. `[]`
* **F2. If `T` is bounded above, with right end `b < +inf`, then `R(b) = S1`.** `R` is continuous
  across `R = S1` (J-CONT), `R >= S1` on the closure of `T` (closure of `U`), and maximality of `T`
  gives `R(b) <= S1`; hence `R(b) = S1`. If also `a > 0`, then `R(a) = S1` by the same argument,
  and Rolle (J-ROLLE) on `[a, b]` gives `R' = 0` at an interior point. **So `T` has a turn.** `[]`
* **F3. If `T` is not bounded above, then `T` has no turn and `R -> +inf`.** Suppose `R'(tau) < 0`
  at some `tau in T`. Then `R' <= R'(tau) < 0` on `[tau, b)` (since `R'` is decreasing), so `R`
  falls at rate `|R'(tau)|` and reaches `S1` in finite time, ending `T` — contradicting `T`
  unbounded. Hence `R' >= 0` on `T`. A zero of `R'` would be followed by `R' < 0` (the strict
  decrease), a contradiction; so `R' > 0` on `T`. If `R` were bounded above by some `B` on `T`,
  then `R'' <= -K/(2B^2) < 0`, and the program's linear-loss fact
  (`a_bounded_concave_stretch_loses_speed_at_a_fixed_rate`) says `R'` becomes `<= 0` within time
  `R'(0) 2B^2/K` — a contradiction. So `R` is unbounded above, and `R' > 0` gives `R -> +inf`. `[]`
* **F4. The opening leg.** The only trip that is bounded above and has no turn is the trip with
  `a = 0`, `R(0) > S1` and `R'(0) < 0`. *Proof.* By F2 a bounded trip with `a > 0` has a turn; by
  F3 an unbounded trip has no turn but goes out. So a bounded trip with no turn has `a = 0`. Then
  `R(0) > S1` (it is in `U`), `R'` is strictly decreasing, and `R(b) = S1 = R(...)` with `R(0) >
  S1`; the mean value theorem (J-ROLLE) gives `R'(tau) < 0` for some `tau in (0, b)`. If `R'(0) >=
  0`, then by continuity and `R'(tau) < 0` there is a zero of `R'` in `(0, b)` — a turn; so a
  turn-free bounded trip has `R'(0) < 0`. There is at most one trip with `a = 0`. `[]`

F2, F3, F4 together say: **every trip is the opening leg, or has a turn, or is unbounded above.**
This is the m0 trichotomy's local form.

### 2.1 The seven m0 joins, and their status

The m0 leaf lists J1 to J7. Their exact status after this leaf:

| Join | Content | Status here |
| --- | --- | --- |
| J1 | `R` is `C^2` with `R'' <= -K/(2R^2) < 0` beyond `S1` | **read** from `fact_what_is_left` (J-FP); not re-proved |
| J2 | `R` continuous across `R = S1`; nearest pair unique for `R >= S1/2` | **read** (J-CONT); the constant not re-derived |
| J3 | Rolle and the mean value theorem | **textbook** (J-ROLLE), used in F2, F4 |
| J4 | "turn" means `R' = 0` in `U`; the count is over turns | **definition**; used in F1-F4 |
| J5 | case (iii) uses `m0-confinement-bound`: `g < a`, `diam < S1 + a` | **read** (J-CONF) |
| J6 | `a_far_body_that_has_turned_back_comes_below_S1` needs the size out of reach | checked: F3 supplies it (`R > S1` throughout, one pair) |
| J7 | `S1` and the constants depend on the start, not on later history | **read**; this is what makes `S1` one fixed number for the orbit |

So of the seven, F1 to F4 are re-derived here, J1, J2, J5, J7 are read joins, J3 is textbook, and
J6 is checked against F3's hypotheses. J1 is the only load-bearing reading join of the trip facts;
J2's uniqueness constant is the one unchecked arithmetic.

## 3. The opening-leg exception as a wording correction

`the_end_state.totum.py` says, in effect, "every trip beyond `S1` ends in a turn". F4 shows this is
false for exactly one trip: the **opening leg**, the trip that starts at `t = 0` with `R(0) > S1`
and `R'(0) < 0`, which ends at `R = S1` with no turn. The correction is one of two:

* count the opening leg as an exception, or
* start the turn count at the first launch.

This does not change STAY (case (iii)), because the opening leg still ends at `R = S1`, inside the
confinement set `X0`. It is a wording gap in `the_end_state.totum.py`, not an error of a theorem.
The program names it (`the_opening_leg_is_the_only_bounded_turnfree_trip`); the proof is F4.

## 4. Lemma A: the turn times have no finite accumulation

**Lemma A.** With NOHIT(d) for some `d > 0`, the turn times are isolated. Hence, if there are
infinitely many turns, they tend to `+inf`.

*Proof.* No collision occurs (`d > 0`), so the motion is real-analytic in `t` (J-AN); in
particular `R` is real-analytic on `[0, +inf)`. At a turn `tau`, `R(tau) > S1 > 0`, so by J-FP
`R''(tau) < 0 != 0`: `tau` is a **simple** zero of the analytic function `R'`. Simple zeros of a
real-analytic function are isolated. So the set of turn times is discrete; a bounded time interval
contains only finitely many of them. Hence, if there are infinitely many, they tend to `+inf`. `[]`

This closes the "hand join, not proved here" of `m0-dichotomy-last-trip.md` section 3, and it is
what lets the count-based split of the m0 leaf agree with the geometric split: in case (i) `R`
returns to `S1` at times tending to `+inf`, so a late unbounded trip (case (ii)) is impossible
there. The only input is J-AN, the analyticity of the flow off collisions.

## 5. The total M0 engine

**Engine `M0_ENGINE(y)`.** On the admissible state `y`, with the launch section `S >= S1` (the
analytic-strategy convention `S = max(S1, 6 b_0, ...)`):

1. **Finite validation.** Integrate the true flow in validated exact-rational enclosures (Taylor
   boxes with a Lagrange remainder; r21 `b4-s2-tail-b4-finite-validated-return-engine`). On the
   horizon `[t_0, T]` this certifies, by the box gap test, `gmin >= d`, and detects the first
   outward crossing `R = S` (a **launch**) or the first gap `< d` (a **hit**).
2. **Hit.** If a gap `< d` is certified, return **HIT** with the finite witness `(time, gap)`.
3. **Launch.** If the first outward crossing is found at time `t_L`, evaluate the admission rows of
   `c5-s2tail-B3` section 4. Every row is DATA, LOCAL, B1 or B2 except one: the gap floor on the
   bounded window `[t_0, t_L] u [t_L, t_L + T*]`. If that floor holds, return **NEXT_LAUNCH** with
   the admitted state at `S` and clearance `d_adm = (1 - theta) d` (B3 Theorem F, J-B3). If it
   fails, a gap `< d` occurred and step 2 has already returned HIT.
4. **Tail.** If no launch and no hit are certified on `[t_0, T]`, hand `y` to the tail oracle
   (section 7): it searches for a validated forward-invariant certificate inside
   `Fl(d, S1) = {gaps >= d, diameter <= S1}`, containing the state at `T`. If it returns one,
   return **TAILCERT** (the all-time NOHIT/confinement certificate). If it returns none, raise the
   horizon `T` and repeat.

**Theorem E1 (soundness, unconditional).**

* If `M0_ENGINE(y)` returns NEXT_LAUNCH, then the excursion from `y` keeps every gap `>= d` up to a
  launch, and that launch state is admitted at `S`. *Proof:* B3 Theorem F (J-B3) with the window
  floor from step 1.
* If it returns HIT, some gap is `< d` at the certified time. *Proof:* the box gap test (step 1).
* If it returns TAILCERT, then `NB(d, S1)` holds for `y`. *Proof:* a forward-invariant set inside
  `Fl(d, S1)` that contains `y` forces `gmin >= d` and `diam <= S1` for all `t >= t_0`; for the
  far body this is `R <= S1`, and `diam <= S1` implies the same by J-CONF's `diam` bound. `[]`

**Theorem E2 (totality = the single open input).** `M0_ENGINE(y)` terminates with a correct output
for every admissible `y` **iff** `NB(d, S1)` holds for every confined admissible `y`.

*Proof.* (`<=`) Dovetail the horizons `T = 1, 2, 3, ...` with the certificate enumeration. If the
forward orbit crosses `R = S` outward again at `t_L`, step 1 finds it once `T > t_L` (a crossing is
a finite event and the enclosures converge, r21). If it never crosses outward, the orbit is confined
to `R <= S1` (case (iii)), and the hypothesis gives a certificate, which the oracle returns.
(`=>`) If some confined admissible `y` has no certificate in the class, the oracle never returns
one and, since there is no launch, no horizon terminates the search — `M0_ENGINE(y)` never halts.
`[]`

So **totality is exactly `NB(d, S1)`**, the tail floor of `CORE-c5-s2tail.md`, and it is the one
open input. Steps 1 to 3 are finite; step 4 is the dovetail whose completeness is the open input.
This is the resolution the task asks for: the engine returns the **all-time certificate** in the
confined case, not the label "case (iii)".

## 6. The rewritten S2 ledger rows

The six S2 rows of `t1-hypothesis-ledger.md`, rewritten with the soundness and totality actually
proved here and in the analytic strategy. "Soundness" is what a returned certificate implies;
"totality" is what the row needs to always return one.

| Row | Soundness (a returned certificate implies) | Totality | Where proved |
| --- | --- | --- | --- |
| **S2.LAUNCH_IN** | the launch state is admitted at `S` with clearance `d_adm` | FINITE: the window floor on `[t_0, t_L] u [t_L, t_L+T*]` is a finite exact check | B3 Theorem F (J-B3); this leaf steps 1-3 |
| **S2.FLOOR_FINITE** | `gmin >= d` on the finite segment `[t_0, T]` | FINITE: the validated engine halts at `T` (r21) | r21 box gap test; E1 |
| **S2.FLOOR_TAIL** | `NB(d, S1)` for all `t >= t_0` | **OPEN: `NB(d, S1)`** | certificate definition; E2 (the open input) |
| **S2.NEXT_LAUNCH** | the next launch exists and is admitted | FINITE: the crossing search finds it once `T > t_L` | E2; discharged into S2.LAUNCH_IN |
| **S2.MARGIN_EXIT** | `u_n >= (2/21) c_min / R_n > 0` at every turn, from the turn state alone | **OPEN: BR, `sup R_n < inf`** | B5 Thm 4.1 (J-B5); the closed form is B5 §7 |
| **C.S2_CLEARANCE** | `NOHIT(d)` for all `t >= 0` (the total reading) | **OPEN: `NB(d, S1)`** | = FLOOR_FINITE joined to FLOOR_TAIL |

What changed against the t1 ledger, exactly:

* **S2.NEXT_LAUNCH is no longer a black box ("class L").** Its soundness is S2.LAUNCH_IN and its
  totality is the finite crossing search (E2). The pair-identity residue `ID` (L4) is a *different*
  row (which pair is nearest at the launch), untouched here.
* **S2.MARGIN_EXIT is a function of the turn state, not of a carried switch margin** (B5, J-B5).
  But B5 §7 is explicit that this is a relabelling: its totality is BR, the bounded half of the
  dichotomy, and not a smaller problem. The program records this honestly.
* **C.S2_CLEARANCE is exactly S2.FLOOR_FINITE joined to S2.FLOOR_TAIL.** The finite part is proved;
  the tail part is the open input.
* **S2.FLOOR_TAIL carries the single all-time obligation.** Every other open totality reduces to it
  or to BR, and BR is the same dichotomy (B5). So the S2 half of the ledger has **one** open row's
  worth of all-time content, named `NB(d, S1)`.

The program checks (`the_rewritten_rows_are_the_declared_six`, `the_open_totality_rows_are_the_
declared_three`, `clearance_is_the_finite_floor_joined_to_the_tail_floor`,
`the_tail_floor_is_the_one_row_shared_by_every_reading`) that the six rows are as tabled and that
`S2.FLOOR_TAIL` is the single shared all-time row.

## 7. The rewritten M1-with-S2 interface

The corrected assembly `r2-g2-m1-assembly-with-s2-interface.md` §2.1 requires the compact passage
`C` (inbound crossing to the next outbound crossing, same pair) to be:

* **(i) defined on the admissible set** — every such launch comes back to the section;
* **(ii) injective and continuous**;
* **(iii) reversible**, `rho C rho = C^-1`;
* **(iv) keeps the integral `L~` of A6.**

With the engine above, the S2 half of this interface becomes:

| A5' item | Discharged by | Status |
| --- | --- | --- |
| (i) defined | S2.NEXT_LAUNCH totality = the finite crossing search (E2) | FINITE, given r21 |
| (ii) injective, continuous | the validated flow: the exit function `y -> (t_L, state)` is one continuous, label-free map (no pair or switch label appears in F1-F4 or in B2/B5) | FINITE, given r21 |
| (iii) reversible | `r2-g2-m1-reversibility-sign-cancellation` (read there) | read join |
| (iv) keeps `L~` | needs A6 (an exact second integral) | **OPEN** |

So the M1 assembly's S2 interface is:

> **(S2-interface.)** `{ S2.FLOOR_FINITE, S2.LAUNCH_IN, S2.NEXT_LAUNCH, S2.MARGIN_EXIT }` are
> finite or turn-state facts as tabled in §6; the **only** all-time input is `S2.FLOOR_TAIL =
> NB(d, S1)`; and A6 remains a separate open input of the M1 route.

No carry of a switch margin appears: `MARGIN_EXIT` reads the margin off the turn state (B5), and
`per_switch_loss_c` is retired as an input (B5 §6). The 183 ungated levels remain true facts about
switch states but are off the path, exactly as `c5-s2tail-B3` §8 and `-B5` §6 found. The one
interface the leaves flag as unchecked — "can the S1 drift leaves be fed by the turn margin `u*`
instead of a carried launch margin?" — is **not** discharged here; it is the `J-S1` proviso of
`c5-s2tail-B5` §7 and of `b4-s2-tail-b4-finite-turn-margin-no-carry`.

## 8. What is shown, and what is not

| Piece | Status |
| --- | --- |
| F1, F2, F3, F4 (trips, the opening leg) | **proved by hand** on J-FP, J-CONT, J-ROLLE |
| Lemma A (no finite accumulation of turns) | **proved by hand** on J-AN |
| The linear speed-loss arithmetic | **proved** (program) |
| The margin constants `2/21`, `104/441` and the turn-state sandwich | **proved** (program); read from B2/B5 |
| Engine soundness (E1) | **proved**, on B3 Theorem F and the box gap test |
| Engine totality (E2) | **proved** = `NB(d, S1)`; the single open input |
| The six-row ledger rewrite | **checked** (program); the statuses are readings of the sources |
| The M1-with-S2 interface §7 | **stated**; (i)-(ii) finite given r21, (iii) read, (iv) = A6 open |
| `NB(d, S1)` (S2.FLOOR_TAIL) | **open**; owned by the analytic strategy |
| `J-S1` (S1 drift fed by the turn margin) | **open**; not discharged here |

`status = proved-conditional`, `strict_closed = false`. The trip facts, the analyticity exclusion,
the engine soundness and the ledger rewrite are shown; the engine totality is exactly the named open
input `NB(d, S1)`, which no leaf closes and which the analytic strategy owns. Nothing here weakens a
theorem, widens a bound, drops a case, or treats the refuted routes of `CORE-c5-s2tail.md` §3 as
closure.

## 9. Checks run

```sh
uv run totum three_bodies/leaves/b4-s2-tail-b4-finite-m0-ledger-join.totum.py
uv run totum --sorries three_bodies/leaves/b4-s2-tail-b4-finite-m0-ledger-join.totum.py
```

The first reports "not finished (19 theorems; resting 9 on sorry, 3 on assumptions)" and no error.
The second lists exactly the nine named `sorry`s: `the_radius_is_analytic_on_the_collision_free_
orbit`, `at_most_one_turn_on_a_trip`, `a_bounded_trip_ends_at_the_section`,
`an_unbounded_trip_has_no_turn_and_goes_out`, `the_opening_leg_is_the_only_bounded_turnfree_trip`,
`the_turn_times_have_no_finite_accumulation`, `the_window_floor_gives_admission`,
`the_engine_finds_the_next_launch`, `the_tail_certificate_is_the_only_all_time_input`. The ten
theorems that pass on exact arithmetic are the two margin-constant checks (positivity, ordering),
the sharp-edge identity, the linear speed loss, the two B5 arithmetic facts, and the four
ledger-shape checks.

Not run (as instructed): `ruff`, `pytest`, `--sorries` on `general_theorem.totum.py`, and the full
tests. Nothing committed; no other file edited.
