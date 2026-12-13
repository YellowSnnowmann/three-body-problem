# b4-x-integration-fix-t1-ledger-rows: the ledger shape, the no-Zeno assembly step, and the K mechanism

Group **x-integration**. Owns the inventory residuals **x-integration-r12** (L), **-r13** (K),
**-r14** (Rt), **-r15** (Z), **-r16** (E), **-r17** (W) and the audit's "t1 ledger; t1 induction"
(**-r81**, **-r82**) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11. Program:
[b4-x-integration-fix-t1-ledger-rows.chem.py](b4-x-integration-fix-t1-ledger-rows.chem.py)
(`uv run chemlean`: "not finished (32 theorems; resting 2 on sorry, 10 on assumptions)";
`--sorries` lists `the_weak_no_zeno_form_is_proved_for_the_real_flow_by_isolated_crossings` and
`the_six_rows_are_open_and_this_leaf_is_a_reduction_not_a_closure`; `ruff check` and
`ruff format --check` clean).

This file supersedes the earlier file of this name. It does **not** repeat
[b4-x-integration-ledger-rows](b4-x-integration-ledger-rows.md) (the K-Z-Rt collapse and the fate
split) or [b4-x-integration-t1-induction](b4-x-integration-t1-induction.md) (the presentation of
Theorem A). Its new content is the assembly step those two leaves leave unsupplied **(b2)**, and the
exact mechanism of row K.

## Status

**reduced**, `strict_closed = false`. The six rows L, K, Rt, Z, E, W are all OPEN in
[t1-hypothesis-ledger](t1-hypothesis-ledger.md); no row is proved on the true orbit and no rational
start is decided. What this leaf adds, exactly:

1. **The ledger shape and the two equivalences** (section 1), re-checked because the task asks for
   them: 40 rows, unique ids, every IMP row points back to an earlier settled row, 15 OPEN under the
   promise reading and 20 under the total reading, and "no row is only assumed" **is** the
   conjunction `L and K and Rt and Z and E and W` (promise) and `… and C` (total).
2. **The assembly step the six letters do not cover** (section 2): Theorem A needs a no-Zeno
   hypothesis `(b2)` that is **not a row** of the 40-row ledger, so the ledger statement does not by
   itself give T1. The Zeno model (`trip_times_that_halve_add_up_to_less_than_two`, checked) shows
   `(b2)` is independent of `(a)-(c)`. For the real flow the **weak per-orbit** form follows from
   real-analyticity (isolated section crossings) — a **join** J-AN, not an open row.
3. **The exact mechanism of row K** (section 3): a geometric per-trip loss `l_0 r^n` has the exact
   renormalised invariant `u_n - l_n/(1-r) = u_0 - l_0/(1-r)`, so a uniform margin exists **iff**
   the total loss `l_0/(1-r) < u_0`. Checked with `repeats`. This is the "non-summable invariant"
   the row names, and it is exactly what subtracting per-trip losses cannot be.
4. **One exact verdict or model impossibility for each of the six rows** (section 4): L (the
   next-launch pair is not a function of the re-entry pair; partial proof in the Theorem A regime),
   K (the sum route dies), Rt (the grid route is arithmetically dead), Z (no finite-prefix
   certificate), E (no open test equals the zero-speed surface), W (returns do not imply peaks).

K is the row whose mechanism the task sharpens ("a non-summable invariant/monotone quantity, NOT by
summing per-trip losses"). Section 3 proves that mechanism **at the level of the margin recursion**;
the true-flow loss values belong to the m1-margin leaves, and the pericentre floor that would give
K on the true orbit is the open c1/c2 core.

## What is new, and what is owed to the two superseded leaves

| Fact | Where it is proved |
| --- | --- |
| the 40-row shape, the two equivalences, the residual map | **here** (section 1) and `t1-hypothesis-ledger` |
| **the assembly needs `(b2)`; no row supplies it; the real flow supplies the weak form by analyticity** | **here only** (section 2) |
| **the exact renormalised margin of a geometric loss** | **here** (section 3); the true-flow loss is `b4-m1-margin-negative-05`, `m1o-no-summable-shortcut` |
| the K-Z-Rt collapse and the fate split | [b4-x-integration-ledger-rows](b4-x-integration-ledger-rows.md) sections 3, 7 — cited, not repeated |
| Theorem A on `(a),(b),(b2),(c),(d)` | [b4-x-integration-t1-induction](b4-x-integration-t1-induction.md) section 3 — cited, not repeated |

## Sources, and whether I read them

| Source | Status |
| --- | --- |
| `LEAF_B.md`, whole file | read |
| `t1-hypothesis-ledger.md`, `t1-invariant-set-induction.md`, whole files | read |
| `b4-x-integration-ledger-rows.md`, `b4-x-integration-t1-induction.md`, whole files | read |
| `B-NONH-AUDIT.md` section 11 (r1–r99) and the totals | read |
| `CORE-c1-drift.md`, `CORE-c2-m1.md`, `CORE-c3-p2.md`, whole files | read (verdicts and open joins) |
| `b4-m1-margin-a2-margin-iff-bounded-diameter.md`, `b4-m1-margin-negative-05.md` | headers read |
| `r2-g4-ledger-L4`, `r3-grid-approximation`, `m1o-reentry-same-pair-gap-floor` | headers read |
| `c3-p2-s2-l6` Theorem R; `the_end_state.chem.py` line 11 (NOHIT) | read |
| chemlean `docs/specs/language.md`, `every-case.md`, `each-n.md`, `sorry.md` | read |
| notes 16/108/132/178/179/182, GMPS, Herman, McGehee, BFM, Pila-Wilkie, Lindemann-Weierstrass | **not read**, quoted only (via `LEAF_B.md` / the leaves above); nothing here rests on them |

## Joins made by reading, not by any program

* **J-ROW.** Each row (id, status, node, group) is my reading of `LEAF_B.md`,
  `t1-hypothesis-ledger.md` and the audit. A status is a claim about the repo, not a theorem.
* **J-NOHIT.** `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.chem.py`
  line 11). It is itself a floor (Lemma U), so the floor rows are the clearance C, not a hypothesis.
* **J-ASSEMBLY.** The hypothesis list `(a, b, b2, c, d)` of Theorem A and which rows supply four of
  them is my reading of `t1-invariant-set-induction` sections 1–2 and `t1-hypothesis-ledger`
  section 5. The program checks the map's internal consistency; it does not prove the reading.
* **J-AN.** The flow of a smooth autonomous field is real-analytic away from collisions; the zeros of
  a nonzero real-analytic function are isolated. Together they give the weak no-Zeno form for the
  real flow. **Not proved here** (the one unshown step of section 2).
* **J-GLUE.** The group law of the autonomous flow and the identification of a concatenation of trips
  with the maximal flow (`t1-invariant-set-induction` section 3.2). Read, not proved.
* **J-L4.** `r2-g4-ledger-L4`: the re-entry box decides the **re-entry** pair, not the next launch's,
  which is the S2 conclusion. The Theorem A slack `w_0 = 2(1-c) a0 S` is quoted from it.
* **J-M1O.** `m1o-reentry-same-pair-gap-floor`: the re-entry loss is `C S^(-3/2)`. `b4-m1-margin-
  negative-05` and `m1o-no-summable-shortcut` own the true-flow loss; quoted, not re-proved.
* **J-R3.** `r3-grid-approximation` header: node R needs `(CH) C(H) < H`; the audit records the grid
  route dead at `C(H) > 2H + 5`. Quoted.
* **J-C3.** `CORE-c3-p2`: `Sigma = {Delta = 0}` has empty interior; no robust verifier accepts a P
  start (`c3-p2-s2-l6` Theorem R). Quoted.
* **J-Z / J-W.** `LEAF_B.md` lines 7–8: finite integration is evidence only up to its certified
  endpoint unless joined to a theorem about the future. The section-4 models are joined to the flow
  by this.
* **J-TRIP.** What a "trip" is (launch to next launch, or launch to re-entry) is fixed by
  `t1-invariant-set-induction` section 1; the Zeno and `(b2)` statements are about that `tau`.

## 1. The ledger shape, and the equivalence that is the T1 obligation over the printed rows

The ledger has 40 rows, one per hypothesis of a component of a composite verifier. A row is settled
if it is `CHK`, `LEAF`, `IMP`, `DOM`, `CON` or `DROP`; it is **only assumed** if it is `OPEN`. The
program re-checks the shape exactly:

* `the_ledger_has_forty_rows_with_unique_ids_and_every_component_has_a_row`;
* `in_both_readings_every_imp_row_points_back_to_an_earlier_settled_row` (no implication is
  circular, none leans on an `OPEN`, `CON` or `DROP` row);
* `the_promise_open_rows_are_the_declared_fifteen` (15) and
  `the_total_open_rows_are_those_fifteen_and_the_five_clearance_rows` (20);
* `the_six_letters_and_clearance_partition_the_twenty_open_rows` and
  `the_promise_open_rows_are_exactly_the_six_letters`.

Then the two equivalences the task asks for, as boolean identities over the data:

> **`the_ledger_statement_holds_in_the_promise_reading_iff_the_six_letters_hold`.** "No row is only
> assumed" (promise reading) is TRUE **iff** `L and K and Rt and Z and E and W`.
>
> **`the_ledger_statement_holds_in_the_total_reading_iff_the_six_letters_and_clearance_hold`.** "No
> row is only assumed" (total reading) is TRUE **iff** `… and C`.

*Proof.* "No row is only assumed" is "no row is `OPEN`". The promise-open rows are exactly the union
of the six classes, so "no row `OPEN`" is "no class has an `OPEN` row", i.e. the conjunction. The
total reading adds the five clearance rows, whose union is `C`. QED.

The equivalence is an equivalence **about the printed ledger**, and it is exact because the partitions
are. Section 2 shows it is not, by itself, the whole T1 obligation.

## 2. The assembly step the six letters do not cover: no Zeno

**The finding.** Theorem A of the induction ([t1-invariant-set-induction](t1-invariant-set-induction.md)
sections 3–4, restated as [b4-x-integration-t1-induction](b4-x-integration-t1-induction.md)) is proved
on **five** hypotheses `(a), (b), (b2), (c), (d)`. `(b2)` is: there is `tau0 > 0` with
`tau(y) >= tau0` for all `y in K` (no Zeno). The ledger is one row **per hypothesis of a component**
of a verifier; `(b2)` is a hypothesis of the **assembly** (Theorem A), not of a component, and none of
the 40 rows states it. The program records the map
(`the_assembly_hypothesis_b2_is_supplied_by_no_ledger_row`, join J-ASSEMBLY): four of the five
hypotheses are supplied by named rows, `(b2)` by none. So:

> the ledger statement (`no row only assumed` ⇔ the six letters with `C`) does **not** by itself give
> `S+`; the assembly adds `(b2)`.

**`(b2)` is needed, not cosmetic.** Without it the trips may cover only `[0, T*)`. The Zeno model is
exact: with `tau_n = 2^-n` the partial sums are `s_n = 2 - 2 h_n < 2` for every `n`, so all the safe
trips lie in `[0, 2)` and the hypotheses say nothing at `t >= 2`
(`trip_times_that_halve_add_up_to_less_than_two`, checked). The finite-`N` branch needs no `(b2)`
(`an_infinite_final_trip_stops_the_launch_sequence`); only the case of infinitely many trips does.

**The resolution: the real flow supplies the weak form.** Theorem A uses `(b2)` only along one orbit:
it needs the trip times of `x0` to sum to infinity, equivalently the launch times `t_k -> infinity`
(the **weak** form; `t1-invariant-set-induction` section 1 already allows it). For the real flow this
holds for free:

* while `NOHIT` holds, the orbit `t -> phi_t(x0)` is real-analytic in `t` (the field is smooth and the
  orbit stays a positive distance `d` from every collision), and so is `t -> R(phi_t(x0)) - S1`;
* the launch times are zeros of that function; if it were identically zero on an interval then
  `R == S1` there and there are no trips at all (the finite-`N` branch);
* the zeros of a nonzero real-analytic function are **isolated**, so no finite `T` carries infinitely
  many launches;
* if there are infinitely many launches they therefore tend to infinity, so the trip times diverge
  and the weak `(b2)` holds.

This is the named join **J-AN** (the isolated-zeros theorem is not proved in chemlean); the program
has it as the sorry `the_weak_no_zeno_form_is_proved_for_the_real_flow_by_isolated_crossings`.

**A correction to the interface.** `b4-x-integration-t1-induction` section 4 supplies `(b2)` from "a
least distance travelled per trip `/ v_max(d, E)`". That lower bound on the distance is **not
established** by the stated leaves: it would need a positive floor on the outward radial speed at the
launch, which the admitted set is not shown to carry, and a transversal crossing with arbitrarily
small outward speed has an arbitrarily small excursion above `S1`. The analyticity route replaces it
and needs no lower bound on the excursion.

**Redirect.** T1 is `(the six letters ∧ C) ∧ (J-GLUE) ∧ (J-AN)`. The last is a theorem about the real
flow (real-analyticity), **not** an open ledger row, so resolving it costs no seventh letter. The six
letters and `C` remain the whole open content of the ledger; the assembly's `(b2)` is a join.

## 3. Row K's mechanism: the exact renormalised invariant

Row K wants one margin `u_* > 0` for every trip, **not** by summing per-trip losses. Model one margin
by `u_{n+1} = u_n - loss_n`, `loss_n >= 0`. Two exact facts.

**The sum route dies.** If every trip loses at least a **fixed** `l > 0` (the re-entry loss is
`C S^(-3/2) >= C S1^(-3/2) > 0` on the admitted family, J-M1O), then `N` trips lose at least `N l`,
and for `N = u0/l + 1` the loss exceeds `u0`:

> `any_fixed_per_trip_loss_consumes_every_margin_in_finitely_many_trips` (checked): `(u0/l + 1) l > u0`.

The same divergence in the harmonic shape: `the_partial_harmonic_sums_pass_every_bound`.

**The mechanism that works: a renormalised invariant.** For a geometric loss `l_n = l_0 r^n`
(`0 <= r < 1`) the quantity `u_n - l_n/(1-r)` is **exactly invariant**:

> `the_renormalised_margin_is_kept_by_a_geometric_loss` (checked with `repeats`):
> `(1-r) u_n - l_n = (1-r) u_0 - l_0` for every `n`.

Hence `u_n = (u_0 - l_0/(1-r)) + l_n/(1-r)`, which is at least `u_0 - l_0/(1-r)`, so

> `a_summable_geometric_loss_leaves_a_positive_margin` and
> `a_positive_margin_floor_holds_at_every_trip` (checked): if the total loss `l_0/(1-r) < u_0` then
> `u_n > 0` for every trip, with floor `u_0 - l_0/(1-r)`.

So the margin criterion is exact: **a uniform margin exists iff the total per-trip loss is finite and
below the initial margin.** The renormalised margin `u_n - C l_n` (here `C = 1/(1-r)`) is the
non-summable invariant; a plain sum `u_0 - (l_0 + … + l_{n-1})` is not. This is the shape any
true-flow proof of K must take (`b4-m1-margin-negative-05`, `m1o-no-summable-shortcut` own the actual
loss values): the true re-entry loss is **not** summable on the admitted family (it is bounded below),
so K needs the margin to be **restored** by the excursion, or a positive pericentre floor — the c1/c2
core.

**Redirect.** K = "the total re-entry loss is finite and below `u_0`", or equivalently "the
renormalised margin `u_n - C l_n` has a positive floor", or the pericentre floor of c1/c2. It is not a
bound obtained by carrying `u_0 - sum of losses`.

## 4. The other five rows: exact obstruction and redirect

| Row | exact verdict or model | blocking step (redirect) |
| --- | --- | --- |
| L | `the_next_launch_pair_is_not_a_function_of_the_re_entry_pair` (two states, same re-entry pair `{a,b}`, next launches `{a,c}` and `{b,c}`); partial proof `in_the_theorem_a_regime_…_positive_slack` gives slack `> 4(1-c) a0 S` | the S2 pair-identity (`next_launch_pair_is_the_s2_conclusion`) and the return-enclosure completeness (J-L4) |
| Rt | `the_grid_route_condition_c_of_h_below_h_is_unavailable`: with only `C(H) > 2H+5`, `C(H) > H` for every `H >= 0`, so `(CH) C(H) < H` cannot be concluded | the note 132/178/182 hypotheses at every crossing with non-drifting constants; the equal-mass spatial case (note 179, J-R3) |
| Z | `a_finite_prefix_certificate_cannot_decide_row_Z`: two orbits agree at all 33 exact samples `k/4` of `[0,8]` and differ after `8` (one confined, one not) | an all-time invariant; a prefix search cannot do it (J-Z) |
| E | `no_open_test_equals_the_zero_speed_surface`: `Sigma` has empty interior, so an open test contains a point at distance `eps/2` off `Sigma` | an exact closed condition, or a proof `Sigma` has no rational point; no robust verifier accepts a P start (J-C3) |
| W | `infinite_returns_does_not_imply_unbounded_peaks`: a bounded-peak map (`x -> x`, peak `3/4`) and a divergent one (`x -> x+1`) both return at every step | a rational start with O2 (divergence) certified **separately** from O1 (returns) (J-W) |

K's two models are in section 3. The collapse of K, Rt, Z into one bounded-diameter obligation is
[b4-x-integration-ledger-rows](b4-x-integration-ledger-rows.md) section 3; this leaf does not repeat
it. So the open content is really four obligations `{L, (K,Rt,Z), E, W}`, and the task's "six letters"
is a ledger count, not a count of independent problems.

## 5. Coverage and attribution

`the_canonical_residual_map_assigns_r11_to_r17` records `r11 = C, r12 = L, r13 = K, r14 = Rt,
r15 = Z, r16 = E, r17 = W`; this leaf owns r12–r17 and, with this file, r81 (section 1) and r82
(section 2, whose unshown input `(b2)` it resolves as the join J-AN).
`the_six_letters_and_clearance_cover_every_open_row_of_t1` checks that the 15 promise-open rows and
the 20 total-open rows are exactly the six letters and `C`, so no ledger row is unowned.
`this_leaf_resolves_the_assembly_step_b2_and_gives_row_k_an_exact_mechanism` collects the two new
results.

## 6. What is shown, what is not

Shown in the program (exact arithmetic and finite bookkeeping, no float): the ledger shape and the two
equivalences (section 1); the `(b2)` map and the Zeno model (section 2); the renormalised-margin
invariant and the margin criteria (section 3); the per-row models (section 4); the residual map and
coverage (section 5). 32 theorems: 20 exact, 10 under a `given`, 2 the named sorries.

By hand (joins J-ROW, J-NOHIT, J-ASSEMBLY, J-AN, J-GLUE, J-L4, J-M1O, J-R3, J-C3, J-Z/J-W, J-TRIP):
the readings of `LEAF_B.md` and the sibling leaves; the join of each model to the flow; the
analyticity argument that supplies the weak `(b2)`; that the Theorem A regime slack is
`2(1-c) a0 S`.

Not shown: any of L, K, Rt, Z, E, W on the true orbit. No rational start is decided either way. The
one substantial unshown step is **J-AN** (real-analyticity ⇒ weak no-Zeno): it is not an open ledger
row and it is not proved in chemlean. The two sorries are `the_weak_no_zeno_form_…
_by_isolated_crossings` (J-AN) and `the_six_rows_are_open_and_this_leaf_is_a_reduction_not_a_closure`
(the honest status). No float run was made.

## 7. Checks

* `uv run chemlean three_bodies/leaves/b4-x-integration-fix-t1-ledger-rows.chem.py` —
  "not finished (32 theorems; resting 2 on sorry, 10 on assumptions)".
* `uv run chemlean --sorries …` — lists exactly `the_weak_no_zeno_form_is_proved_for_the_real_flow_
  by_isolated_crossings` and `the_six_rows_are_open_and_this_leaf_is_a_reduction_not_a_closure`.
* `uv run ruff check` and `uv run ruff format --check` on the program — clean.

Full ruff, pytest and `--sorries` on `general_theorem.chem.py` belong to the final judge. `LEAF_B.md`,
the README, `CONTINUE.md` and the older leaves were not edited. No commit was made.
