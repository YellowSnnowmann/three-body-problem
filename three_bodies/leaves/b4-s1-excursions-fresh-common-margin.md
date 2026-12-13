# b4-s1-excursions-fresh-common-margin: one section radius and one fresh margin for all excursions

Serves node S1 (inner passages during an excursion) of `LEAF_B.md`, group `s1-excursions`.
Kind: reduction. Residuals covered: **s1-excursions-r11** (the grazing band) and
**s1-excursions-r24** (the inbound crossing and the summing of per-trip losses). Program:
`b4-s1-excursions-fresh-common-margin.chem.py` (`uv run chemlean FILE` prints `done` and reports
`not finished (20 theorems; resting 5 on sorry, 17 on assumptions)`; `--sorries` lists three).

**Status: proved-conditional, reduction.** The equivalence of section 1 is proved, in the
corrected `S >= S_0(j_*)` form, modulo three named `sorry`s (DR, J-peri, the one-period lemma) and
the hand joins of section 0. It is **not** strictly closed: DR and J-peri are the open analytic
inputs of node S1, and the compact-window floor is the S2 input (section 5). What the equivalence
settles is the mechanism of c1: a margin uniform in the trip index is **not** a drift estimate and
its per-trip losses are **never summed**; it is bounded diameter plus a strict floor, read off by
compactness. It does not prove the bound for any rational start.

The lemma is the S1-excursions form of `c1-a2-uniform-margin-iff-bounded-with-strict-floor`. The
two agree; this file fixes the excursions phrasing, the exact S2 input, and the failure routing, and
it records the consequence for the open `sorry` `per_trip_losses_combine_to_a_common_margin` of
`m1o-reentry-same-pair-gap-floor`.

## 0. Joins made by reading, and sources

Joins that no program checks (the `.chem.py` lists the same ones):

1. **J-def.** A **far turn** is a time with `R' = 0`, `R'' <= 0`, `R >= S1`. A **trip** is a
   maximal interval with `R > S`. A **launch** is an outward crossing of `R = S`. A **compact
   phase** is a maximal interval with `R <= S`; if the whole orbit has `R <= S` it is one infinite
   compact phase. `NOHIT(d)` means every gap is `>= d` on every prefix. `E < 0`, `e = -E`,
   `P = m1m2 + m1m3 + m2m3`, far body `k`, `B_k = G m_k (m_i + m_j)`, `B_min, B_max` the least and
   greatest of the `B_k`, `kappa = G(m_i + m_j)`.
2. **J-pair.** On a trip with `S > P/e + d` the nearest pair is `{i,j}`: the other two gaps are
   `>= R - r >= S - P/e > P/e >= r` (nearest gap `<= P/e`, F3). By hand, section 3. This is the
   same-pair fact M1 is about.
3. **J-sandwich.** At a far turn `c B_k/R <= u <= C B_k/R` (K6 Thm S; `c2-m1-a1` gives
   `c = 275/686`). Taken as `given`.
4. **J-split.** `E_pair <= E + cross` at every time with `R > r` (Jacobi split; drop
   `-(f/2)|Y'|^2 <= 0`). Taken as `given`.
5. **J-osc.** `r(t) >= a(t)(1 - e(t))` for the osculating ellipse of the pair. Textbook Kepler.
6. **DR** (named `sorry` `DR_uniform_in_B`): over one excursion `a` and `|s|` move by at most
   `C S^-3/2`, uniform in the turn radius, for `S >= S*`. Conditional in the `r2-g1` leaves. Not
   re-derived.
7. **J-peri** (named `sorry` `actual_gap_reaches_the_osculating_periapsis`): within one inner
   period after a launch the actual gap comes within `eta(S) -> 0` of the osculating periapsis. A
   hand sketch is in section 4; constants not computed.
8. **One-period lemma** (named `sorry` `one_period_lemma_gives_the_fresh_launch_margin`): the
   one-trip theorem of `r2-g1-drift-uniform-S-star`, conditional on DR.
9. **IF-set** (interface, section 6): the fresh-margin failure set is exactly `O`, `P` or `T_d`,
   from `b4-s1-excursions-failure-set`; its own three textbook `sorry`s (compactness, IVT, EVT) are
   not lightened here.
10. The program checks arithmetic only. It does not link the unknowns of different theorems; the
    assembly `the_whole_equivalence_up_to_the_named_joins` joins the parts with `and`. No float run;
    nothing here is numerical evidence.

| Source | Status |
| --- | --- |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` and its `.chem.py` | **read in full.** The equivalence, its corrected statement, and the failure set are the same; this file re-derives them in the excursions phrasing. |
| `CORE-c1-drift.md` sections 4.1-4.2 | **read.** The verdict: c1 is not a separate problem; it is B-certification on M1 plus the c5 compact floor. |
| `r2-g1-drift-uniform-S-star.md` | **read in full.** The one-trip theorem, item set (O1)-(O4), and the fact that inheriting the margin fails with one fixed `S`. |
| `b4-s1-excursions-failure-set.md` | **read.** Theorem F1 (UM fails iff `O`, `P`, `T_d`) and the omega-limit clause; used as IF-set. |
| `b4-s1-excursions-window-admission.md` | **read.** Theorem F and the three FLOOR rows; the compact-window floor is the S2 input (class C). |
| `b4-s1-excursions-final-tail-p-interface.md` | **read.** The final-leg TAIL, the loss `C_L S^-3/2`, and the P2/P3 interface at `J_infinity = 0`. |
| `b4-s1-excursions-sharp-drift-constants.md` | **read.** DR's exponent `3/2` sharp, and the constants `270, 7950, 17000`. |
| `m1o-reentry-same-pair-gap-floor.md` and its `.chem.py` | **read.** Its sublemma `per_trip_losses_combine_to_a_common_margin` (a `sorry`) is addressed in section 7. |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` (via K6/a2) | header and the sandwich read; the sandwich is a `given`. |
| Chazy, GMPS, Poincare, Arnold | **not read, not used for any claim.** |

## 1. The statement

Setting as above. **Hypothesis START(S):** `R(0) <= S` (the launch margin is stated at launches
only; a start with `R(0) > S` is not a launch, so its first trip is controlled by neither (i-b) nor
DR). **Hypothesis RET(S):** `R(t) <= S` at arbitrarily large times (no final outward leg beyond
`S`); it holds if there are infinitely many launches through `S`, and if `R` is bounded. Then every
trip ends and has a turn. **Hypothesis M1:** one pair `{i,j}` is the nearest pair on every trip.

For `S >= S_0(j_*)` write **(FM)_S** for the fresh common margin:

* **(i-a)** `u >= u_* > 0` at every far turn;
* **(i-b)** `J >= j_* > 0` at **every** launch through `S`, the same `j_*` for all launches, each
  obtained **fresh** from the one-period lemma (never inherited from the previous re-entry);
* **(i-c)** every gap on every compact phase is `>= d + delta_c`, `delta_c > 0` (the compact-window
  floor).

Write **(BS)** for bounded strict safety: `sup_t diam < infinity` and `inf_t gap = d + delta`,
`delta > 0`.

**Lemma b4-s1-excursions-fresh-common-margin.** Let the orbit have `E < 0`, `NOHIT(d)`, M1. Fix
`j_* > 0` and let `S_0(j_*)` be the largest of: `S*` of DR; `(4 C_L/j_*)^(2/3)`; `2 a_hi + d`;
and the radii the steps need (`S_0 >= 8P/e`, `S_0 >= P/e + d + delta_c`, `R - r >= 2 B_max/e` at
`R >= S_0`, and `S_0 >= 2 V T_in` for J-peri). Each constant depends only on
`(masses, E, d, j_*, delta_c)`, not on the trip index.

1. **(FM) => (BS).** If START(S), RET(S) and (FM)_S hold for one `S >= S_0(j_*)`, then
   `sup_t diam <= S' + P/e`, `S' = max(S, R(0), P/e + B_max/u_*)`, and `inf_t gap >= d + m`,
   `m = min(delta_c, j_*/(4 kappa)) > 0`.
2. **(BS) => (FM).** If (BS) holds, then there are `u_*, j_*, delta_c` and `S_0` such that (FM)_S
   holds for **every** `S >= S_0`: `u_* = c B_min/D` (`D = sup diam`), `delta_c = delta`,
   `j_* = kappa (delta/2)^2/a_hi`. RET(S) holds for `S >= D`, and for every `S` if there are
   infinitely many launches.
3. **(i-c) is not implied by (i-a) and (i-b)** (section 5). It is the S2 compact-window floor.

Proved: items 1 and 2, modulo DR, J-peri, the one-period lemma, and joins 1 to 9. Item 3 is a
statement about which theorems control what, not a counterexample orbit.

## 2. Why a fresh margin is not a sum of per-trip losses

`K1` (ledger) shows the per-trip margin loss is of exact order `S^-3/2`, constant in the trip index
`n`: on a fixed section the losses of successive trips do not shrink. So a chain that
**carries** the margin from trip to trip, `j_{n+1} >= j_n - L`, `L = C S^-3/2 > 0`, runs out:
`j_n <= j_1 - (n-1) L <= 0` once `(n-1) L >= j_1` (program: `an_inherited_margin_runs_out_...`;
`r2-g1-drift-uniform-S-star` 4a). No divergent series is even needed; a fixed `S` fails after
finitely many trips.

(FM) does not carry anything. Clause (i-b) gives a fresh `j_*` at **every** launch, and section 3
uses it on **one** excursion at a time, so the excursion gap `d + j_*/(4 kappa)` has no trip index
in it (program: `a_fresh_margin_at_every_launch_has_no_sum`). The per-trip loss bounds only the
certificates that carry the margin; the fresh-margin certificate does not. This is the sense in
which the losses are never summed.

## 3. (FM) => (BS)

Take `S >= S_0(j_*)` with START(S), RET(S) and (FM)_S.

**Step 1: turn radius and diameter (no sum over trips).** Each trip has a turn (RET, J-def). At it
F5 gives `u <= B_k/(R - r)` and (i-a) gives `u >= u_*`, so `R - r <= B_max/u_*`. With
`r = g <= P/e` (F3), `R <= P/e + B_max/u_*`; the largest `R` on a trip is at its turn. Off trips
`R <= S`, and `R(0) <= S`. So `R <= S'` at all times and every gap is `<= S' + P/e`. Program:
`a_common_turn_margin_bounds_the_turn_radius`, `a_radius_bound_gives_the_diameter_bound`.

**Step 2: the pair is fixed on a trip (J-pair) with bounded axis.** For `R >= S >= S_0` and
`R - r >= 2 B_max/e`: `E_pair <= E + cross <= -e + B_max/(R-r) <= -e/2`, so
`a = G m_i m_j/(2|E_pair|) <= a_hi = G m_i m_j/e`, and `a >= q >= d`. Program:
`beyond_S_the_pair_is_bound_with_a_bounded_axis`.

**Step 3: the gap on one excursion, by the one-period lemma and DR, on that excursion alone.**
`J = kappa (q - d)(2a - q - d)/a` (program: `J_is_a_periapsis_margin`). `J > 0` gives `q > d` only
if the osculating apocentre `>= d`, which holds because the actual `r(t)` lies on the osculating
ellipse and NOHIT gives `r >= d`. For `d <= q <= a`: `J <= 2 kappa (q - d)` (program:
`J_bounds_the_gap_above_d`). The **one-period lemma** says the trip launched with `J(t0) >= j_*`
keeps `J(t) >= 3 j_*/4` on the whole excursion, with constants free of the apogee `B`; this is DR
used **once**, on this trip. Then `q(t) - d >= 3 j_*/(8 kappa)`, and by J-osc `r(t) >= q(t)`, so
the pair gap on the trip is `>= d + j_*/(4 kappa)`. Program:
`one_trip_keeps_the_gap_above_d_by_a_fixed_amount`. The two far gaps are
`>= R - r >= S - P/e >= d + delta_c` (program: `the_far_gaps_on_an_excursion_clear_d`). **The
launch margin is used only here, on one trip; the losses of different trips are never added.**

**Step 4: compact phases are (i-c) by hypothesis.** Nothing else controls them (section 5).

**Step 5.** Every time lies in a compact phase or in a trip that began at a launch (START(S)
removes the initial partial trip). So every gap is `>= d + m`, `m = min(delta_c, j_*/(4 kappa)) > 0`
(program: `the_floor_is_the_least_of_three_positive_numbers`). With step 1 this is (BS). []

## 4. (BS) => (FM)

Let `D = sup diam`, `inf gap = d + delta`, `delta > 0`.

**(i-a).** At a far turn `R <= D` (F4) and `r <= P/e <= R/8` (F3, `R >= S1`), so the sandwich gives
`u >= c B_k/R >= c B_min/D = u_*`. Program: `a_bounded_orbit_gives_the_common_turn_margin`. No sum
over trips and no loss estimate. This is **uniform M**: one number `u_*` for every turn because `D`
bounds the radius at every turn.

**(i-c).** Trivial: `delta_c = delta`. The floor is exactly the strict compact-window floor.

**(i-b).** Fix a launch at `t0`, `R = S >= S_0`. By step 2 (of section 3) `a <= a_hi`, so over
`[t0, t0 + T_in]`, `T_in <= 2 pi sqrt(a_hi^3/kappa)`, the far body keeps `R >= S/2` (its speed is
bounded by a constant `V` from the energy, and `S >= 2 V T_in`). The tidal acceleration of the pair
is `<= 4 G M alpha beta r/(R - rho r)^3` (`c2-m1-a1` 3.3), so the relative motion stays within
`C S^-3` of the Kepler ellipse of `t0`, which reaches `r = q(t0)` once per period. Hence some time
in the window has `r <= q(t0) + eta(S)`: this is **J-peri**. The floor says that actual gap is
`>= d + delta`, so `q(t0) >= d + delta - eta`. **DR** (the same `S >= S*`) gives `q(t0)` within
`dr` of the value used, so `q(t0) >= d + delta/2` once `eta, dr <= delta/4`. Then with
`d + delta/2 <= q <= a <= a_hi`, `2a - q - d >= a - d >= q - d`, so
`J >= kappa (q-d)^2/a >= kappa (delta/2)^2/a_hi = j_*`. Program:
`a_gap_above_d_gives_a_margin`, `the_strict_floor_to_the_launch_margin`. Here `S_0` is chosen with
`eta(S_0), C S_0^-3/2 <= delta/4`. []

Both `u_*` and `j_*` are explicit in `(masses, E, d, D, delta)`. The `j_*` is **fresh at every
launch** (it is recomputed from the exit state of the previous compact phase, not inherited), which
is exactly clause (i-b).

## 5. The exact S2 input

Clauses (i-a) and (i-b) are conditions at far turns and launch instants; through DR they control a
trip. The compact phase is the flow between a re-entry and the next launch, with all three bodies
within `S`. The equivalence's **only** S2 input is clause (i-c):

> **(S2-input)** the **re-entry box** at `R = S` is carried to the **next outward launch** of the
> same pair `{i,j}` (M1 gives the pair; the carry is the compact phase), and every gap on that
> compact phase together with the window `[t_L, t_L + T*]` is `>= d + delta_c`.

Equivalently: `min gap >= d` on the compact phase and one inner period after the launch. This is
class C of the t1 ledger (`S2.FLOOR_TAIL`), and it is what `b4-s1-excursions-window-admission`
Theorem F turns into admission at clearance `d_adm = (1 - theta) d` with no margin vector carried
and no switch-time quantity. The pair identity across the compact phase is the S2 fact
`next_launch_pair_is_the_s2_conclusion` (`r2-g4-ledger-L4`); M1 is the hypothesis that names it
here, and the inbound crossing that begins the compact phase is the S2 obligation
`the_inbound_crossing_is_a_launch_of_the_next_trip` of `m1o-reentry-same-pair-gap-floor` (residual
**s1-excursions-r24**, first half).

Two consequences, by reading:

* Without (i-c), step 5 gives only `inf gap >= d` on compact phases, i.e. NOHIT, not (BS). The
  launch margin at the next launch is a number at one instant and does not constrain how close a gap
  came to `d` during the encounter before it.
* So (i-c) is exactly where the lemma reduces to S2 (ROUND2 hard core 5, the compact tail). The
  equivalence moves the open input; it does not remove it.

## 6. The grazing band and the failure routing (residual s1-excursions-r11)

**(BS) fails, under `E < 0`, M1, NOHIT(d), iff the orbit is in O, P or T_d** (`IF-set`,
`b4-s1-excursions-failure-set` Theorem F1):

* **O:** `sup diam = infinity`. Then by K6 Cor. E `liminf u_n = 0` along turns, so no `u_* > 0`.
* **P:** a final outward leg, which RET excludes (no turns; the launch margin is empty there).
* **T_d:** `sup diam < infinity`, NOHIT(d), and `inf gap = d`. The turn margin survives (4.2 of
  IF-set) but the strict floor does not: program `a_bare_floor_of_d_has_no_positive_grazing_margin`
  shows that for every `eps > 0` some gap is `< d + eps`.

The program checks that the three markers are the disjoint scalar alternatives
(`the_failure_alternatives_are_mutually_exclusive`); exhaustiveness is IF-set's.

**Grazing band (r11).** `T_d` is the grazing band: NOHIT holds at `d` and at no larger `d'`
(program `strict_floor_is_nohit_at_a_larger_distance`). Two facts, both by reading:

* **Uniform M supplies the margin when it exists.** Under (BS), the compact-window floor exists and
  `u_* = c B_min/D > 0`, `j_* = kappa (delta/2)^2/a_hi > 0`. This is the content of section 4:
  the turn sandwich (uniform M) and the floor together give the margin, and the floor is `delta`
  itself.
* **The band has no open certificate.** `c1-a4` (`b4-a-admission-launch-chain-grazing`,
  `no_open_test_decides_the_grazing_band`) shows via the flow scaling `s_lam(q,v) = (lam q,
  lam^{-1/2} v)` that at any point of `T_d`, `lam < 1` hits and `lam > 1` is bounded with strict
  floor `lam d`; so no open (interval) test is sound for HIT, NOHIT or `T_d` there, and `T_d` has
  empty interior. Rational points of `T_d` are not decided.

**Instead of summing losses.** When (BS) fails, the equivalence does **not** attempt to sum the
per-trip losses `C S^-3/2` over infinitely many trips; it routes to O, P or `T_d`, each of which is
a separate obligation (nodes O, P, and the S2 compact-tail / c5). This is the second half of
residual **s1-excursions-r24**.

## 7. What this does to `per_trip_losses_combine_to_a_common_margin`

That `sorry` (`m1o-reentry-same-pair-gap-floor` sections 3, 6, 9) asks for cancellation of the
per-trip spin drifts of exact order `S^-3/2`, so that a common margin survives infinitely many
trips. The equivalence says the cancellation is **not needed**:

* A margin uniform in the trip index has no content beyond three facts, each with no sum over trips:
  (a) bounded diameter, by K3 and the sandwich; (b) a strict floor on compact phases; (c) a fresh
  `j_*` at each launch, which follows from (a), (b) and DR. The per-trip loss `C S^-3/2` limits
  only certificates that **carry** the margin from trip to trip (section 2). The equivalence says
  carrying is not needed: the margin is a function of the bound, not of the previous trip.
* So `per_trip_losses_combine_to_a_common_margin` is **resolved by compactness**: under RET and M1,
  a certificate of c1 (with the compact floor) is exactly a certificate of `sup diam < infinity` and
  `inf gap > d`, i.e. of (BS). This is `CORE-c1-drift` section 4.1 ("the core changed its nature").

**Honest caveat.** This resolves *which mechanism*, not the bound. The open input is moved, not
removed: DR and J-peri stay named `sorry`s (section 4), and the compact floor stays the S2 input
(section 5). The equivalence does **not** produce a rational start with a certified uniform margin,
in either direction. That is the single most promising next step named in `CORE-c1-drift` section 6
(`c1-b7-nearly-circular-pair-traps-M1-starts`), which is not attempted here.

## 8. What is shown, what is joined, what is open

**Shown** (program, assumptions and the three named sorries): the equivalence of section 1, items 1
and 2; the fresh-margin/no-sum contrast (section 2); the failure routing and the grazing set
(section 6); the S2-input statement (section 5); the consequence for `per_trip_losses` (section 7).

**Named sorries** (three; `--sorries` lists exactly these): `DR_uniform_in_B` (join 6),
`actual_gap_reaches_the_osculating_periapsis` (join 7), and
`one_period_lemma_gives_the_fresh_launch_margin` (join 8).

**Joins made by reading** (section 0, joins 1-9): the definitions, the nearest-pair fact, the turn
sandwich, the Jacobi split, the osculating-ellipse fact, and the IF-set interface.

**Open** (outside this lemma): DR's constants and range; J-peri's constants; the compact-window
floor (S2, class C); whether `T_d` meets M1 and has rational points; whether any rational start is
provably in M1 with certified uniform margins. No node is closed; this file closes neither S1 nor D.

**Corrections to the statement as usually posed** (matching `c1-a2`): `S` is not an existential but
`S >= S_0(j_*)` with `j_*` chosen first; RET(S), not "infinitely many launches", is the hypothesis
that excludes a last leg; START(S) is needed for the first trip; `J` at launch is osculating and the
floor in (BS) is actual, so (BS) => (i-b) needs DR and J-peri; "a uniform margin" must be defined —
UM (with the floor) or UM' (turn margin, no last leg) — and only UM has `T_d` in its failure set.

## 9. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-fresh-common-margin.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-fresh-common-margin.chem.py
```

The first prints `done` and reports `not finished (20 theorems; resting 5 on sorry, 17 on
assumptions)` (the 5 are the three named sorries and the two theorems that use them). `--sorries`
lists exactly the three named in section 8. `--sorries` on `general_theorem.chem.py` was not run:
no file there was touched. No float run was made; nothing here is a numerical claim.
