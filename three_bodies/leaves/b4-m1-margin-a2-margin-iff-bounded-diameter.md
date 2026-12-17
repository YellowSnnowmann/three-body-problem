# b4-m1-margin-a2: a uniform turn margin is exactly bounded diameter with a strict gap floor

Group `m1-margin`. Covers residuals **m1-margin-r2** (J-peri), **m1-margin-r8** (MOD, the
computable diameter bound) and **m1-margin-r26** (margin iff diameter) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6. Supersedes and joins
[c1-a2](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md),
[r2-g4-ledger-K3](r2-g4-ledger-K3-margin-from-diameter-bound.md) (A, B, F2 to F5),
[c2-m1-a1](c2-m1-a1-margin-iff-bounded-apocentres.md) (the sandwich),
[b4-m1-margin-local-05](b4-m1-margin-local-05-uniform-dr.md) (DR),
[b4-m1-margin-local-06](b4-m1-margin-local-06-periapsis-reentry.md) (J-peri),
[b4-m1-margin-positive-09](b4-m1-margin-positive-09-tangency-mod.md) (MOD) and
[b4-m1-margin-a3](b4-m1-margin-a3-per-start-trichotomy.md) (the per-start trichotomy). It edits
nothing else. Program: [b4-m1-margin-a2-margin-iff-bounded-diameter.totum.py](b4-m1-margin-a2-margin-iff-bounded-diameter.totum.py).

**Status: proved-conditional, with the statement corrected in section 1.** The equivalence
`(i)_S <=> (ii)` is proved in both directions under `START(S)`, `RET(S)`, `S >= S_0(j_*)`. It splits
into three pieces of unequal strength, and saying which needs what is the point of this version:

* **Theorem A is unconditional** (modulo the turn sandwich). "A uniform turn margin exists" iff
  "the diameter is bounded" is proved from the sandwich and the pointwise distance facts alone. It
  uses **no drift lemma and no launch margin**. This is the whole "one margin is a bounded diameter"
  (compactness) content.
* **Theorem B (the launch margin J)** is the only dynamical input at a launch, and it needs **one**
  analytic fact, the one-period osculating proximity. The previous version kept a second sorry,
  "the true anomaly passes a multiple of `2 pi`"; that is **not** independent of the proximity, it
  follows from Kepler periodicity, so it is removed (section 3).
* **Theorem C (the strict floor)** is the compact-phase clause `(i-c)`, which is separate and is the
  S2 obligation.

`strict_closed = false`: DR (since 2026-12-17 c1's theorem, resting on the two named sorries of
s1-tidal-force-and-potential-bounds-general (lines 193, 205), which c1's `calculus_segment_bounds`
calls), the one-period proximity (one sorry), the sandwich's three textbook
calculus facts, and the Kepler-periodicity hand join all stand. **MOD is not a step of the
equivalence** (section 5): the iff is a statement about real numbers, and it needs no computable
bound. The polar H subcase is excluded; the H interface is stated (section 6).

## Joins made by reading, and sources

**J-DR (2026-12-17).** The program's `DR_uniform_in_B` now calls `dr_uniform_in_B` of
[b4-m1-margin-c1-drift-uniform-in-b](b4-m1-margin-c1-drift-uniform-in-b.md), which states the DR
used here and proves it by hand, its scalar steps and its clock integral checked, up to the two
named sorries of s1-tidal-force-and-potential-bounds-general (lines 193, 205), which its
`calculus_segment_bounds` calls. The match, read: c1 asks of a launch `R = S`, `R' >= 0`, the
pair nearest, `a(t0)` in `[a_lo+da, a_hi-da]`, `e(t0) <= 1 - eta` and `|h(t0)| <= h_max`, with
`S >= S*`. A launch here has `J >= j_* > 0` and `d <= a <= a_hi`, so `1 - e^2 >= d/a` gives
`e(t0) <= 1 - eta`, `eta = 1 - sqrt(1 - d/a_hi)`; `h_max` comes from the conserved angular
momentum (c1 section 3); the shrunk interval and `S >= S*` go into the `S_0` assembly. c1's
conclusion is this DR: `| |s| - |s0| | <= C_s S^-3/2`, `|eps - eps0| <= C_e S^-3` (`I = eps`),
constants free of `B`, of the launch speed and of the duration, so of the number of inner
revolutions, and fixed by `|L|` through `h_max`, not by `|h|` at a launch. It needs no NOHIT.

| Source | Read status |
| --- | --- |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` and `.totum.py` | read in full. The corrected equivalence, `START(S)`, `RET(S)`, the failure set O/P/T_d. |
| `c1-a3-failure-set-is-O-P-or-tangency.md` | read in full. Its Fact 2.1 (no-last-leg iff not P), Fact 2.2 (turn margin in B, so on `T_d`), Fact 2.5 (the strict floor); UM' is its (b) plus (c), not the launch margin `J`. |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` | read in full. The turn sandwich `(275/686) B <= u R <= (345/343) B` at every far apocentre, and its three textbook sorries. |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` | read in full. F2 to F5 (pointwise facts), Claim A, Claim B. |
| `b4-m1-margin-local-05-uniform-dr.md` | read in full. The assembled DR: `|Delta s| <= C_s S^-3/2`, 4 named sorries. |
| `b4-m1-margin-local-06-periapsis-reentry.md` | read in full. Its Statement A, the passage sorry, the element-drift citation. |
| `b4-m1-margin-positive-09-tangency-mod.md` | read in full. MOD-1/MOD-2 (extraction from an exact invariant certificate), MOD-3 (essentiality), the rational-`T_d` points. |
| `b4-m1-margin-a3-per-start-trichotomy.md`, `b4-m1-margin-b9-j5-computability.md` | read in full. The per-start trichotomy and the DR-free margin join; the discontinuity of M1. |
| `c1-c4-margin-procedure-decides-B-on-M1.md` | read in full. MOD/TD, the model-C barrier, `u_* = c B_min/D_max`. |
| `CONTINUE.md`, `LEAF_B.md`, `leaves/README.md`, `B-NONH-AUDIT.md` section 6, `CORE-c1-drift.md`, `CORE-c2-m1.md` | read. |
| `b4-m1-margin-positive-01-...`, `b4-m2-transfers-uniform-turn-sandwich`, GMPS, FHL, Herman, Chazy | **not read directly.** The H-free sandwich and its calculus inputs are quoted through `c2-m1-a1` and `a3`; GMPS/Herman are quoted orientation only and nothing here rests on them. |
| Textbook Kepler (`r >= a(1-e)`, `|s|^2 = kappa a(1-e^2)`, the ellipse is `T`-periodic and attains its least distance at its pericentre), Volterra/Gronwall | recalled; the analytic steps are named `sorry`s (DR, proximity). |

No float run is used. Every program number is an exact fraction.

## 1. Setting and the corrected statement

`G = 1`. Masses `m_1, m_2, m_3 > 0`, `E < 0`, `e = -E`. `P = m_1 m_2 + m_1 m_3 + m_2 m_3`.
Far body `k`, nearest pair `{i, j}`; `B_k = m_k (M - m_k)`, `B_min = min_k B_k`, `B_max = max_k B_k`
(the pair may change between trips, so `B` takes at most three values; only `B_min`, `B_max` enter).
`kappa = m_i + m_j`, `a_hi = m_i m_j / e`. `R = |Y|` is the far-body distance to the pair centre,
`r` the pair gap. `S1 = 8P/e`. `diam = sup_t` of the largest pairwise distance, `inf gap = inf_t` of
the least pairwise distance.

**Definitions (J-def).** A *trip* is a maximal interval with `R > S`. Its *turn* is the maximum of
`R` on it, where `R' = 0` and `R'' <= 0`. A *launch* is an outward crossing `R = S`, `R' >= 0`. A
*compact phase* is a maximal interval with `R <= S`. `NOHIT(d)` means every gap is `>= d`. `M1`
means the nearest pair is `{i, j}` at every turn.

The margin at a far turn is `u = E_pair - E`. The launch margin is
`J = |s|^2 - 2 kappa d + kappa d^2/a` from the osculating elements `(a, e)`. Exactly
`J = (kappa/a)(q - d)(Q - d)` with `q = a(1-e)`, `Q = a(1+e)`.

**Hypothesis START(S).** `R(0) <= S`. **Hypothesis RET(S).** `R(t) <= S` at arbitrarily large
times (no final outward leg; every trip ends and has a turn).

For `S >= S_0(j_*)` write **(i)_S** for: (i-a) `u >= u_* > 0` at every far turn; (i-b)
`J >= j_* > 0` at every launch through `S`; (i-c) every gap on every compact phase is
`>= d + delta_c`, `delta_c > 0`. Let **(ii)** be `sup_t diam < infinity` and `inf_t gap > d`.

> **Lemma b4-m1-margin-a2.** Let the orbit have `E < 0`, `NOHIT(d)`, `M1`, `START(S)` and `RET(S)`.
>
> **A (turn margin iff diameter; DR-free).** `sup_t diam < infinity` iff there is `u_* > 0` with
> `u_n >= u_*` at every far turn. Explicitly a diameter `D` gives `u_* = (275/686) B_min/D`, and a
> margin `u_*` gives `diam <= S' + P/e` with `S' = max(S, R(0), P/e + B_max/u_*) < infinity`.
>
> **B (launch margin).** If in addition `(i-c)` holds and `inf gap > d`, then `(i-b)` holds for
> `S >= S_0(j_*)`, with `j_* = kappa (delta/2)^2/a_hi`, `delta = inf gap - d`.
>
> **C (the iff).** `(i-a)`, `(i-b)` (with DR) and `(i-c)` together give (ii); conversely (ii) gives
> (i-a) by A, (i-b) by B, and (i-c) trivially with `delta_c = delta`.

The three pieces are logically distinct and have different inputs. **A is the reformulation that
retires c1 as a drift problem**: the per-trip loss `C S^{-3/2}` is never summed, because the margin
is a function of the bound alone. **B is the only genuinely dynamical launch step.** **C is the
S2 compact floor.**

## 2. Theorem A: the turn margin is the diameter bound (unconditional modulo the sandwich)

Take `S >= S1 = 8P/e` with `RET(S)`.

**(a) A margin bounds the diameter.** Each trip has a turn (RET, J-def). At a turn, F5 gives
`u <= B_k/(R - r)` when `R > r`; with `u >= u_*`, `R - r <= B_max/u_*` (program:
`a_margin_bounds_the_turn_radius`). The nearest gap obeys `r <= P/e` (F3), so
`R <= P/e + B_max/u_*` (program: `a_margin_bounds_the_diameter`). The largest `R` on a trip is at
its turn (J-turn); off the trips `R <= S`; at `t = 0`, `R(0) <= S` (START). So `R <= S'` at all
times, `S' = max(S, R(0), P/e + B_max/u_*)`. Every gap is at most `R + r <= S' + P/e` (triangle,
F2), so `diam <= S' + P/e < infinity` (program: `a_common_margin_carries_the_diameter_bound`).

**(b) A diameter bound gives the margin.** At a far turn `R <= diam <= D` (F4: `R <= max(d_ik,d_jk)
<= diam`), and the sandwich gives `u >= (275/686) B_k/R >= (275/686) B_min/D` (program:
`a_bounded_orbit_gives_the_common_turn_margin`). No sum over trips, no loss estimate.

**(c) The two are reciprocal.** `u_* = c B_min/D` and `D = c B_min/u_*` are the same relation
(program: `the_two_sides_of_the_turn_margin_are_reciprocal`). So A holds.

**What A does and does not use.** It uses the sandwich (c2-m1-a1) and F2 to F5, and the two joins
(J-turn: `R` is largest at a turn; RET: every trip turns). It uses **no** DR, no J-peri, no launch
margin. The drift exponent `3/2` is nowhere in A. This corrects the impression, in the task's
framing and in the previous version, that the whole equivalence is a drift statement: the iff
between a uniform turn margin and bounded diameter is pure compactness, and only the launch margin
J (Theorem B) and the floor (Theorem C) are dynamical. The two named constants `275/686` (lower
sandwich) and `345/343` (upper, only positivity of the lower is used) are c2-m1-a1's.

## 3. Theorem B: the launch margin, and J-peri as one input

**(i-b) is osculating, the floor is actual.** `(ii)` gives an actual floor `inf gap = d + delta`,
`delta > 0`. To turn it into `J >= j_*` one needs the actual orbit to come near the osculating
pericentre `q0` of the launch, because `J = kappa(q0-d)(Q0-d)/a0`. This is J-peri, residual
**m1-margin-r2**.

**One input, not two.** The previous version named two analytic steps: the element drift (m1o
Theorem A) and the passage of the true anomaly (m1o Lemma PC). They are not independent. State the
single input:

> **One-period osculating proximity.** Let `t0` be a launch (`R = S`, `R' >= 0`), `T_in` the inner
> period, and suppose `R(t) >= S/2` and every pair gap is `>= d + delta` on `[t0, t0 + T_in]`. With
> osculating elements `(a0, e0)`, `q0 = a0(1-e0)`, `a0 <= a_hi`, and uniformly in the launch phase
> and in `e0`:
> (a) `min_{[t0,t0+T_in]} r <= q0 + eta`; (b) `q(t) >= q0 - eps` on the window; `eta, eps = O(S^{-3/2})`.

**Why the passage is not a second input.** Part (a) *is* the passage, in localised form. The frozen
osculating Kepler arc `q_K` (elements at `t0`, initial position and velocity of the true pair) is
`T_in`-periodic; its least distance is `q0`, attained in `[t0, t0+T_in]`. The tidal perturbation of
the pair at `R >= S/2` is `O(S^{-3})` (c2-m1-a1 3.3), so the true arc is within `eta` of `q_K`, and
`min r <= min|q_K| + eta = q0 + eta`. The only non-algebraic ingredient is that a Kepler ellipse is
periodic and attains its pericentre within one period; that is elementary and is the hand join
`kepler_ellipse_attains_its_pericentre_within_one_period` (program:
`the_passage_is_not_an_independent_step`, which checks the chain from that join: at the pericentre
time `t*` the actual gap is within `eta` of `q_K(t*) = q0`, so `min r <= r(t*) <= q0 + eta`). Part
(b) is the m1o one-period element drift
(`b4-m1-margin-local-06`, m1o Theorem A). So the analytic content is **one** input, `eta, eps =
O(S^{-3/2})`, with no `1/(1-e0)` factor.

**The algebra (all checked).** With `sigma = kappa(r + A.q)`, `-e r <= A.q <= e r`, the bracket
`q = sigma/(kappa(1+e)) <= r <= sigma/(kappa(1-e)) = Q` holds for all `t` (program:
`the_true_gap_lies_between_osculating_periapsis_and_apocentre`). With `|a - a0| <= Da`,
`|e - e0| <= De`, `a <= a_hi`, one-sided `q0 - q <= Da + a_hi De`, uniform in `e0` (program:
`from_element_drift_to_the_pericentre_floor`). Parts (a) and (b) together give
`q0 - eps <= min r <= q0 + eta`, i.e. `|min r - q0| <= eps0 := max(eta, eps)` (program:
`the_proximity_localises_the_periapsis`). The threshold `eps0 <= delta/2` holds once
`S >= S_0^A(delta) = (2 K_eps/delta)^{2/3}`, `K_eps` fixed by `(masses, E, a_hi)` (program:
`the_S_threshold_makes_the_drift_below_half_delta`).

**The floor becomes a fresh margin.** The floor gives `min r >= d + delta`; with
`min r <= q0 + eps0` and `eps0 <= delta/2`, `q0 >= d + delta/2`.
With `d + delta/2 <= q0 <= a0 <= a_hi` and `Q0 - d >= q0 - d`:
`J = kappa(q0-d)(Q0-d)/a0 >= kappa(q0-d)^2/a0 >= kappa(delta/2)^2/a_hi = j_*` (programs:
`the_launch_margin_factorisation`, `the_strict_floor_becomes_a_fresh_launch_margin`,
`the_floor_becomes_a_fresh_launch_margin`). **No eccentricity floor; no sum over trips:** each
launch carries a fresh `j_*` from the floor on the following period, and `S_0^A` does not grow with
the trip index.

**(i) => (ii) uses J only once per trip.** On a trip, `J <= 2 kappa (q - d)` for `d <= q <= a`, so
DR's one-trip bound `J(t) >= 3 j_*/4` gives `q - d >= 3 j_*/(8 kappa)`, hence the pair gap
`r >= q >= d + j_*/(4 kappa)` (program: `a_gap_above_d_gives_a_margin`). This is the one place DR
is used, and it is per trip: the losses of different trips are never added.

## 4. Theorem C: the floor, and T_d

`(i-c)` is the compact-phase floor. It is not implied by `(i-a)` and `(i-b)`: those are conditions
at far turns and at launch instants and, through DR, on trips above `S`, while the flow between a
re-entry and the next launch has all three bodies within `S`, where nothing proved controls the gap
beyond `NOHIT`. Without `(i-c)`, the proof of `(i) => (ii)` gives only `inf gap >= d`, not `> d`,
and it is **false** on `T_d = {bounded, global, inf gap = d}`: there the turn margin holds
(c1-a3 Fact 2.2) and every launch is followed by a turn (Fact 2.1), so UM' holds, while
`inf gap = d`. c1-a3 does not witness the launch margin `J >= j_* > 0` on `T_d` — its (b) is the
no-last-leg clause, not the launch margin — so this text claims only the turn margin there. The
failure table is exact (program:
`the_equivalence_holds_on_the_failure_table`): the floor-augmented margin holds exactly on
`B_strict`. `(i-c)` is the S2 compact-tail obligation and is named, not proved.

Theorem A alone says `(i-a) <=> bounded diameter`: the turn margin fails exactly on orbits of
unbounded diameter (the Chazy class O, and P where a turn margin is vacuous), and **does not fail**
on `T_d`, whose diameter is bounded; the strict floor is what fails on `T_d`. This matches
c1-a3's table: Fact 2.2 gives the turn margin in B (which contains `T_d`), Fact 2.5 gives the
floor.

## 5. MOD: the computable diameter bound, and why it is not a step of the iff

**MOD** (residual **m1-margin-r8**, c1-c4 section 5): on `B_strict` inside `M1`, `sup_t size(x,t)`
has an upper bound `D_max(x)` computable from `x`, so `u_* = c B_min/D_max` is computable.

**MOD is not needed for the equivalence.** `(i)_S <=> (ii)` is a statement about one orbit: `D`,
`u_*`, `delta`, `j_*` are real numbers, and both directions of Theorems A and B are valid without
any computable bound. MOD is needed only to turn the equivalence into a **finite certificate**.
This is why the previous version's fourth sorry (`MOD_is_the_computability_gap`) is not a missing
step of this lemma; it is removed from the equivalence and stated here as the separate obligation it
is.

**What MOD needs, and why a soft argument cannot give it.** MOD holds **given an exact invariant
certificate** `(J, code)`: a compact forward-invariant semialgebraic (or periodic-orbit) set
through `x0`, over which `D_max = sup_J diam` is computable (Tarski-Seidenberg for the semialgebraic
case; a `T`-periodic orbit otherwise). This is
[b4-m1-margin-positive-09](b4-m1-margin-positive-09-tangency-mod.md) Theorem MOD-1, and MOD-2 reads
`u_* = c B_min/D_max` off the sandwich. The certificate is **essential**: in c1-c4's model C,
`B_strict` is decidable yet no computable size bound exists — a bound `N(e) >= size(e,1)` would
decide halting (program: `the_countermodel_defeats_a_computable_size_bound`, the model's arithmetic;
halting undecidability is cited). So MOD is independent of c1-c4's soft properties P1 to P5 and needs
a genuine invariant, exactly the compactness certificate of node A/theorem A. MOD is **open for the
Newtonian flow**; it is not claimed here.

## 6. The interface to subtree H

`(ii)` has two parts: `sup diam < infinity` and `inf gap > d`. H (the polar band) covers only
high-spin unequal-polar orbits. The interface is exact:

* **H feeds `(ii) => (i)`.** If H certifies `sup diam <= D_max` and the floor `inf gap > d` on its
  band, Theorem A gives `u_* = (275/686) B_min/D_max` and Theorem B gives
  `j_* = kappa(delta/2)^2/a_hi` there. H's output is the input `D_max` of section 2(b) and the floor
  `delta` of section 3.
* **Outside the band, `(ii)` is a separate obligation.** `sup diam < infinity` and `inf gap > d`
  outside the polar band, for equal inner masses and planar orbits, are not supplied by H and are not
  supplied here. This is `CORE-c2-m1`'s problem (P)/(N), and it is left to the outside-H fleet. This
  lemma touches no H hypothesis, `Theta`, `Z_delta`, the isosceles family or the GMPS set.

Theorems A and B are H-independent.

## 7. What this does to c1

"A margin uniform in the trip index" has content in three parts, each with no sum over trips:
(a) **bounded diameter**, which is the whole turn-margin content and is DR-free (Theorem A);
(b) the **compact-phase floor** (Theorem C, the S2 obligation); (c) a **fresh `j_*` at each launch**,
which follows from (a), (b) and the one-period proximity (Theorem B). The per-trip loss `C S^{-3/2}`
limits only certificates that carry the margin from trip to trip, and Theorem A says carrying is
never needed: the margin is a function of the bound. So **c1 is not a separate drift problem**: the
turn-margin half is B-certification on `M1`, and the launch-margin half is one local dynamical input,
with the compact floor supplied by S2. This is CORE-c1-drift's recommendation, with the DR-free half
now split out and proved.

**Open, and where:** (1) `sup diam < infinity` and `inf gap > d` themselves; on the polar band this
is H's, outside it is `CORE-c2-m1`. (2) The compact-phase floor `(i-c)` = S2. (3) DR, exponent `3/2`
(`b4-m1-margin-local-05`, 4 sorries; since 2026-12-17 the program takes it from c1, one `sorry`).
(4) The one-period proximity (one sorry, section 3). (5) MOD, open for the flow, conditional on an
exact certificate in positive-09.

## 8. Sorries and joins, collected

Named `sorry` in the program (each stated in the .md): exactly two, both cited analytic inputs of
the launch margin (Theorem B):

1. `DR_uniform_in_B` — the one-excursion drift `|Delta s| <= C_s S^-3/2` (section 3;
   `r2-g1-drift-uniform-S-star`, assembled in `b4-m1-margin-local-05`). Since 2026-12-17 it is no
   `sorry` here: it calls c1's `dr_uniform_in_B` (J-DR), and `--sorries` lists in its place the
   two named sorries of s1-tidal-force-and-potential-bounds-general (lines 193, 205), which c1's
   `calculus_segment_bounds` calls.
2. `one_period_osculating_proximity` — the single one-period input: `min r <= q0 + eta` and
   `q(t) >= q0 - eps`, `O(S^{-3/2})` (section 3; unifies m1o Lemma PC and Theorem A).

The previous version's `the_one_period_element_drift_is_m1o_theorem_A` and
`passage_of_the_true_anomaly_within_one_period` are both subsumed by (2), and its
`MOD_is_the_computability_gap` is not a step of the equivalence (section 5): replaced by the
countermodel check.

Joins by reading, no program checks them: J-def; J-pair (F2 to F5); J-osc; J-sandwich (c2-m1-a1,
whose three textbook calculus facts — spectral theorem, Taylor remainder, mean value inequality —
are its own sorries); J-split (F1); J-turn (the largest `R` on a trip is at its turn, which
excludes the kink/pair-switch maximum of the M2 case, flagged as r2-g4-K3 join 3);
`kepler_ellipse_attains_its_pericentre_within_one_period` (existence of the pericentre time `t*`,
which the program then uses); the `S_0` assembly; and the instantiation
of the generic totum theorems at the named quantities (totum does not link unknowns across
theorems; the assembly joins them with `and`).

## 9. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run totum three_bodies/leaves/b4-m1-margin-a2-margin-iff-bounded-diameter.totum.py
uv run totum --sorries three_bodies/leaves/b4-m1-margin-a2-margin-iff-bounded-diameter.totum.py
```

Recorded results, exactly:

* `uv run totum` -> `not finished (4 assertions, 22 theorems; resting 2 on sorry, 15 on
  assumptions)`. No false claim. The 15 "on assumptions" rest on their `given` hypotheses, not on a
  `sorry`.
* 2026-12-17, totum 0.6.0: `not finished (4 assertions, 22 theorems; resting 2 on sorry, 16 on
  assumptions)`, about 22 s with c1 loaded; `--sorries` lists `one_period_osculating_proximity`
  and the two named sorries of s1-tidal-force-and-potential-bounds-general (lines 193, 205), which
  c1's `calculus_segment_bounds` calls and which wait for `DR_uniform_in_B`. Before:
* `uv run totum --sorries` lists exactly two named steps: `DR_uniform_in_B` (line 289) and
  `one_period_osculating_proximity` (line 303). No other theorem rests on one.
* `uv run ruff check` and `uv run ruff format --check`: pass on the program.

No float run; every number is an exact fraction. No node closes; `strict_closed = false`. This file
edits only its own two files, and touches no `h-*`, `r3-*`, `h4-*`, `CORE-H-*`, the main checkout, or
another worktree, and does not modify totum. `--sorries three_bodies/general_theorem.totum.py` was
not run: no file there was changed.
