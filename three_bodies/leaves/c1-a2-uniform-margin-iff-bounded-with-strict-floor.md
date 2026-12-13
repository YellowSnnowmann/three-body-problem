# c1-a2: a margin common to all trips is the same as a bounded orbit with a strict floor

Serves core problem c1-drift, strategy A. Program:
`c1-a2-uniform-margin-iff-bounded-with-strict-floor.chem.py` (`uv run chemlean FILE` says
"not finished": 15 theorems, 4 rest on `sorry`, 13 on assumptions; `--sorries` lists two).

**Status: proved-conditional, with a corrected statement (a fourth fault, the start `R(0) > S`, was found on review and is START(S) below).** The equivalence is true in the
corrected form of section 1. As posed it has three faults (section 2). Both directions rest on two
named `sorry`s (DR and J-peri) and on the hand joins below. The "no open certificate for T_d" part of
the strategy is **not proved**; section 6 says exactly what is and is not shown.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `r2-g4-ledger-K3-margin-from-diameter-bound.md` (A, B, F3, F5) | read in full |
| `r2-g4-ledger-K6-...md` (Thm S, Thm N, Cor. E) | header, conditions and joins read, not the whole file. Thm S is quoted as the sandwich. |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` | read in full. It is the file I use where the task says "c1-a1": **no file named c1-a1 exists in this repo.** It gives the sandwich `275/686 B/R <= u <= 345/343 B/R` with the Jacobi split as checked algebra. K6 has `0.484` in place of `275/686`. Only positivity of the constant is used. |
| `r2-g1-drift-uniform-S-star.md` and chem file (sections 1 to 4, `J`, items 1 to 5) | read in full. DR is its named `sorry`. |
| `m2-turn-margin-formula.md` | first 120 lines read. Only the split (F) is used. |
| `ROUND2.md` (g1-drift table, ranked list), `LEAF_B.md` | read |
| Kepler facts: `r >= a(1-e)`, `s^2 = kappa a (1-e^2)`, `E_pair = -G m_i m_j/(2a)` | textbook, recalled, not read |
| Chazy, GMPS, Poincare recurrence | **not read, not used for any claim.** Mentioned in section 6 as orientation only. |

Joins that no program checks:

1. **J-def.** A far turn is a time with `R' = 0`, `R'' <= 0`, `R >= S1 = 8P/e`. A trip is a maximal
   interval with `R > S`. Its turn is the maximum of `R` on it. NOHIT means every gap is `>= d`
   (the K3 convention). A launch is an outward crossing of `R = S`. A compact phase is a maximal
   interval with `R <= S`. If the whole orbit has `R <= S` it is one infinite compact phase.
2. **J-pair.** On a trip the pair `{i,j}` does not change. Proof: with `S > P/e + d`, the other two
   gaps are `>= R - r >= S - P/e > P/e >= r`, so `{i,j}` stays the nearest pair (F3: nearest gap
   `<= P/e`). By hand, section 3.
3. **J-sandwich.** At a far turn `c B_k/R <= u <= C B_k/R` (K6 Thm S, c2-m1-a1). Taken as `given`.
4. **J-split.** `E_pair <= E + cross` at every time with `R > r` (drop `-(f/2)|Y'|^2 <= 0` in the
   Jacobi split). Taken as `given`.
5. **J-osc.** `r(t) >= a(t)(1-e(t))` for the osculating ellipse of the pair at time `t`. Textbook.
6. **DR** (named `sorry` `DR_uniform_in_B`): over one excursion `a` and `|s|` move by `<= C S^-3/2`.
   Conditional in the r2-g1 leaves. Not re-derived.
7. **J-peri** (named `sorry` `actual_gap_reaches_the_osculating_periapsis`): within one inner period
   after a launch the actual pair gap comes within `eta(S) -> 0` of the osculating periapsis. A hand
   sketch is in section 4. Constants not computed.
8. The program checks arithmetic. It does not check that the unknowns of different theorems are the
   same numbers. The assembly `the_whole_equivalence_up_to_the_named_joins` joins the parts with `and`.
9. No float run. Nothing here is numerical evidence.

## 1. The statement, corrected

Setting as in K3. Masses positive, `E < 0`, `e = -E`, `P = m1m2 + m1m3 + m2m3`, `B_min`, `B_max` the
least and greatest of `B_k = G m_k (M - m_k)`, `kappa = G(m_i + m_j)`, `a_hi = G m_i m_j / e`.
`J = |s|^2 - 2 kappa d + kappa d^2/a` at a launch, from the osculating elements of the pair.
`S_0(j_*)` is the radius of `r2-g1-drift-uniform-S-star`: the largest of `S*` of DR,
`(4 C_L/j_*)^(2/3)`, `2 a_hi + d`, and the radius of section 3 below
(`S_0 >= 8P/e`, `S_0 >= P/e + d + delta_c`, `R - r >= 2 B_max/e` at `R >= S_0`, and `S_0 >= 2 V T_in`
for J-peri). Constants depend only on masses, `E`, `d`, `j_*`, `delta_c`.

**Hypothesis START(S).** `R(0) <= S`. (Added in the adversarial check.) The launch margin (i-b) is
stated at launches only. A start with `R(0) > S` is not a launch, so the first trip is controlled by
neither (i-b) nor (i-c). NOHIT allows a gap equal to `d` there, e.g. at `t = 0`, which gives
`inf gap = d` while (i) holds. So (i) => (ii) needs START(S), or `J(0) >= j_*` with DR applied to the
first trip from `t = 0` (not shown). Step 1 already used `R(0)` for the diameter only. (ii) => (i)
does not need START(S).

**Hypothesis RET(S).** `R(t) <= S` at arbitrarily large times. In words: no final outward leg beyond
`S`. It holds if the orbit has infinitely many launches through `S`, and it holds if `R` is bounded.
Then every trip ends and has a turn.

For `S >= S_0(j_*)` write **(i)_S** for:

* (i-a) `u >= u_* > 0` at every far turn;
* (i-b) `J >= j_* > 0` at every launch through `S`;
* (i-c) every gap on every compact phase is `>= d + delta_c`, `delta_c > 0`.

**Lemma c1-a2.** Let the orbit have `E < 0`, NOHIT, and the same inner pair on trips (M1).

1. **(i) => (ii).** If START(S), RET(S) and (i)_S hold for one `S >= S_0(j_*)`, then
   `sup_t diam <= S' + P/e` with `S' = max(S, R(0), P/e + B_max/u_*)`, and
   `inf_t gap >= d + m`, `m = min(delta_c, j_*/(4 kappa)) > 0`.
2. **(ii) => (i).** If `D = sup diam < infinity` and `inf_t gap = d + delta`, `delta > 0`, then there are
   `u_*, j_*, delta_c` and `S_0` such that (i)_S holds for **every** `S >= S_0`:
   `u_* = c B_min/D'` (`D' = D`, `c = 275/686`), `delta_c = delta`, `j_* = kappa (delta/2)^2/a_hi`.
   RET(S) holds for `S >= D` and for every `S` if there are infinitely many launches.
3. **The compact-phase clause (i-c) is not implied by (i-a) and (i-b)** (section 5).

Proved: items 1 and 2, modulo DR, J-peri and joins 1 to 7. Item 3 is a statement about what the
available theorems control, not a counterexample orbit.

## 2. What was wrong with the statement as posed

1. **`S` was an existential.** DR needs `S >= S_0(j_*)`, with `j_*` appearing in `S_0`. For small `S`
   the launch margin `J >= j_*` says nothing about the excursion: the loss `C_L S^-3/2` may exceed `j_*`.
   So (i) => (ii) is not available for an arbitrary `S`. Corrected: `S >= S_0(j_*)`, and in
   (ii) => (i) `j_*` is chosen first and `S` second.
2. **"Infinitely many launches" depends on `S`.** If `S >= sup R` there are no launches at all.
   The hypothesis used is RET(S). It is what excludes a last leg to infinity in (i) => (ii)
   (K3 B needs RETURN: a final outward leg has no turn, so `u >= u_*` is empty there).
   For a bounded orbit that stays beyond `S` forever (a distant bound third body) there are
   no launches but there are turns, and Thm S still gives `u >= c B/R` on them.
3. **`J` at launch is osculating, the floor in (ii) is actual.** (ii) => (i-b) is not a restatement.
   It needs DR and J-peri (section 4). (i-b) => floor on excursions needs DR (section 3).
4. **Constant.** K6 has `0.484`, c2-m1-a1 `275/686`. The proof needs only a positive constant.
5. **`c1-a1` is not in the repo.** I used `c2-m1-a1`.
6. **Strictness.** (ii) says `inf > d`. NOHIT only says every gap is `>= d`. The orbits with NOHIT,
   bounded diameter and `inf gap = d` are T_d (section 6). They are exactly what (i) loses.

## 3. (i) => (ii)

Take `S >= S_0(j_*)` with RET(S) and (i)_S.

**Step 1: turn radius and diameter (no sum over trips).** Each trip has a turn (RET, J-def). At it,
F5 gives `u <= B_k/(R - r)` and (i-a) gives `u >= u_*`, so `R - r <= B_max/u_*`. With `r = g <= P/e`
(F3): `R <= P/e + B_max/u_*`. The largest `R` on a trip is at its turn (K3 join 4). Off trips
`R <= S`. At `t = 0`, `R(0)` is in `S'`. So `R <= S'` at all times, and every gap is `<= S' + P/e`
(`d_ik, d_jk <= R + g`). Chem: `a_common_turn_margin_bounds_the_turn_radius`,
`a_radius_bound_gives_the_diameter_bound`.

**Step 2: the pair is fixed on a trip (J-pair)** and bound with bounded axis. For `R >= S >= S_0` and
`R - r >= 2B_max/e`: `E_pair <= E + cross <= -e + B_max/(R-r) <= -e/2`, so `a = G m_i m_j/(2|E_pair|) <= a_hi`.
Also `a >= q >= d` where `q = a(1-e)`. Chem: `beyond_S_the_pair_is_bound_with_a_bounded_axis`.

**Step 3: the gap on an excursion.** `J = kappa (q-d)(2a-q-d)/a` (chem: `J_is_a_periapsis_margin`).
Sign check, added: `J > 0` gives `q > d` only if `2a - q - d >= 0`, i.e. the osculating apocentre
`>= d`. That holds because the actual `r(t)` lies on the osculating ellipse (`r <= 2a - q`) and
NOHIT gives `r >= d`. Otherwise both factors could be negative (an ellipse inside radius `d`).
For `d <= q <= a`: `J <= 2 kappa (q - d)`. By the one-trip theorem of r2-g1-drift-uniform-S-star
(DR, loss `<= j_*/4` since `S >= (4C_L/j_*)^(2/3)`): at every `t` of the trip `J(t) >= 3 j_*/4`, so
`q(t) - d >= 3 j_*/(8 kappa)`. By J-osc `r(t) >= q(t)`. So the pair gap on the trip is
`>= d + j_*/(4 kappa)`. The two far gaps are `>= R - r >= S - P/e >= d + delta_c`.
Chem: `one_trip_keeps_the_gap_above_d_by_a_fixed_amount`, `the_far_gaps_on_an_excursion_clear_d`.
**This is the only place the launch margin is used, and it uses it on one trip at a time.**
The losses of different trips are never added: each launch carries a fresh `j_*` (that is (i-b)).

**Step 4: compact phases** are (i-c) by hypothesis. Nothing else controls them.

**Step 5.** Every time lies in a compact phase or in a trip that began at a launch (START(S) removes the initial partial trip). So every gap is `>= d + m`.
Chem: `the_floor_is_the_least_of_three_positive_numbers`. Together with step 1 this is (ii). []

## 4. (ii) => (i)

Let `D = sup diam`, `inf gap = d + delta`.

**(i-a).** At a far turn `R <= diam <= D` (F4), `r <= P/e <= R/8` (F3, `R >= S1`). The sandwich gives
`u >= c B_k/R >= c B_min/D = u_*`. Chem: `a_bounded_orbit_gives_the_common_turn_margin`. Needs J-sandwich (K6 Thm S / c2-m1-a1).
There is no sum over trips and no loss estimate.

**(i-c).** Trivial: `delta_c = delta`.

**(i-b).** Fix a launch at `t0`, `R = S >= S_0`. By step 2 `a <= a_hi`, so `a` lies in a fixed range.
Over `[t0, t0 + T_in]`, `T_in <= 2 pi sqrt(a_hi^3/kappa)`, the far body keeps `R >= S/2`
(its speed is bounded by a constant `V` from the energy: `motion <= cross + |E_pair| - e` and `|E_pair| <= G m_i m_j/(2d)`,
and `S >= 2 V T_in`). The tidal acceleration of the pair is `<= 4 G M alpha beta r/(R - rho r)^3`
(c2-m1-a1 3.3), so the relative motion stays within `C S^-3` of the Kepler ellipse of `t0`, and that ellipse reaches
`r = q(t0)` once per period. Hence some time in the window has `r <= q(t0) + eta(S)`. This is J-peri.
The floor says that actual gap is `>= d + delta`, so `q(t0) >= d + delta - eta`.
DR (the same `S >= S*`) gives `q(t0)` within `2 * dr` of the value used, so `q(t0) >= d + delta/2` once
`eta, dr <= delta/4`. Then, with `d + delta/2 <= q <= a <= a_hi`:
`2a - q - d >= a - d >= q - d`, so `J >= kappa (q-d)^2/a >= kappa (delta/2)^2/a_hi = j_*`.
Chem: `a_gap_above_d_gives_a_margin`, `the_strict_floor_to_the_launch_margin` (rests on the two sorries).
Here `S_0` is chosen with `eta(S_0), C S_0^-3/2 <= delta/4`. []

Both quantities `u_*` and `j_*` are explicit in `(masses, E, d, D, delta)`.

## 5. The compact-phase clause is not implied by the launch margins

State: (i-a) and (i-b) are conditions at far turns and at launch instants, and, through DR, on trips.
Every theorem that delivers them (K3, K6, c2-m1-a1, uniform-S-star) is proved for `R >= S` or at
a single instant. The compact phase is the flow between a re-entry and the next launch, with all
three bodies within `S`. No proved statement controls a gap there beyond NOHIT (`gap >= d`).

Consequences, all by reading:

* Without (i-c), step 5 gives only `inf gap >= d` on the compact phases, i.e. NOHIT. That is not (ii).
* The launch margin at the next launch is a number at one instant. It is a function of the exit state.
  It does not constrain how close a gap came to `d` during the encounter before it.
* So dropping (i-c) makes (i) => (ii) unprovable from what the repo has. Whether it is **false**
  needs an orbit in M1 with `u_n >= u_*`, `J_n >= j_*` and compact-phase gaps tending to `d` from above.
  I have none and I do not claim one. Such an orbit is exactly a member of T_d with excursion data uniform.
* The clause is the S2 compact-tail problem (ROUND2 hard core 5): a floor for the closest pair for all
  time. So (i-c) is the place where c1 reduces to S2. This is what strategy A predicted.

## 6. What this does to c1, and the failure set

**What it settles.** "A margin uniform in the trip index" has no content beyond three facts, each
without any sum over trips: (a) bounded diameter, by K3 and the sandwich; (b) a strict floor on
compact phases; (c) a fresh `j_*` at each launch, which follows from (a), (b) and DR. The per-trip loss
`C S^-3/2` of K1 limits only certificates that carry the margin from trip to trip. The equivalence says
that carrying is not needed: the margin is a function of the bound, not of the previous trip.
This closes "which mechanism" for c1. It does not prove the bound.

**What any certificate must deliver.** Under RET and M1, a certificate of c1 is a certificate of
`sup diam < infinity` and `inf gap > d`, i.e. of B with a floor. With NOHIT only, a certificate of
`sup diam < infinity` gives (i-a) and (i-b)-up-to-DR on trips but not (i-c).

**The failure set, exactly.** Among orbits with `E < 0`, M1 and NOHIT (gap `>= d`), (ii) fails iff one of:

* **O:** `sup diam = infinity` (then by K6 Cor. E `liminf u_n = 0` along turns, if there are turns);
* **P:** a final outward leg, which RET excludes (no turns, `u` unconstrained there);
* **T_d:** `sup diam < infinity`, NOHIT, and `inf gap = d`. By `strict_floor_is_nohit_at_a_larger_distance`,
  (ii) at `d` holds iff NOHIT holds at some `d' > d`. So T_d is the set where NOHIT holds at `d` and at no larger `d'`.

This split is a case analysis of (ii) and is proved (the O and P parts by K3 B; T_d by definition).

**Not proved: T_d admits no open certificate.** I did not show that every neighbourhood of a point of T_d
contains a start that hits `d` later, nor that T_d has empty interior. A route: for a bounded orbit in
the compact set `{gap >= d, diam <= D}`, `inf gap = d` is not attained in finite time (a finite window has a
positive minimum), so the near-`d` times go to infinity and the `omega`-limit contains a state `z` with `gap(z) = d`
and `gap` stationary along the flow at `z` (else nearby orbit points would hit). Making that into
"no open set of starts lies in T_d" needs a non-degeneracy hypothesis on the minimum (for instance
`gap'' > 0` at `z` and a transversality in the starts), or a recurrence argument. Neither is here.
It is stated as the one open sublemma:

> **c1-a2-T.** If `U` is open in the energy surface and every `x in U` is bounded with NOHIT(d), then
> some `x in U` has `inf gap > d` (equivalently T_d has empty interior), under a stated non-degeneracy.

Status: open. Until it is shown, "T_d has no open certificate" is a conjecture by analogy with Sigma in P2.
A finite-horizon open test cannot separate T_d from late hitters in any case: it sees only the window.

## 7. Summary

* Proved (modulo DR, J-peri, joins 1 to 7): the corrected equivalence (i)_S <=> (ii).
* Refuted as posed: the uncorrected quantifiers on `S`, the use of "infinitely many launches", the
  implicit claim that launch margins give the compact floor.
* Reduced: the compact-phase clause is the S2 tail. T_d no open certificate is the sublemma `c1-a2-T`.
* Not shown: DR; J-peri constants; the sandwich inputs (Jacobi split, tide, acceleration bound are
  textbook `sorry`s in K6 and c2-m1-a1); any orbit realising section 5's non-implication.
* `--sorries` on `general_theorem.chem.py` was not run (the task forbids the full checks).
