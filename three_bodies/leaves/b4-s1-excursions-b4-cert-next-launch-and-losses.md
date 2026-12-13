# b4-s1-excursions-b4-cert-next-launch-and-losses: the next launch, the corrected K1-up, and the precise obstruction to summing the losses

Group `s1-excursions`, residuals **s1-excursions-r24** ("inbound crossing and summing per-trip
losses") and **s1-excursions-r33** ("K1 per-trip loss") of [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md)
section 3. Node S1/S2 interface of [`LEAF_B.md`](../../LEAF_B.md), Strategy C (finite-order
certificates and the excursion boundary handoff). Kind: **reduction, sharpened.**

Program: [`b4-s1-excursions-b4-cert-next-launch-and-losses.chem.py`](b4-s1-excursions-b4-cert-next-launch-and-losses.chem.py).
`uv run chemlean`: `not finished (18 theorems; resting 4 on sorry, 13 on assumptions)`, exit 0, no
false theorem. `--sorries` lists exactly **two** named steps (§6). `ruff` clean.

**Status: reduced. `strict_closed = false`.** This version supersedes the previous version of this
leaf, which had four named `sorry`s and overclaimed one of them. It does four things the previous
version did not:

1. it **corrects** the r33 statement (the "not `O(R_n^-q)`" claim splits; the energy-only half is
   false per excursion, §3);
2. it **discharges** the `note108_absolute_work_diverges` `sorry` — the obstruction needs only the
   constant per-trip bound, not note 108 (§4);
3. it **dissolves** the r24 "summing per-trip losses" half by routing it to the compactness route
   that `CORE-c1` says is the real one (a uniform margin is bounded diameter plus a strict floor),
   and states the exact S2 obligation in that form (§5);
4. it makes the **restore dichotomy** exact: a common margin forces the compact phase to restore the
   loss (the previous version stated only the failure direction).

The remaining named steps are two: the K1-up hand join on `m1o-reentry` Theorem A (**proved by hand
in [`b4-s1-excursions-k1-true-loss`](b4-s1-excursions-k1-true-loss.md) §2**, read), and the exact S2
compact obligation (**node S2**, the c5 fleet). Neither is a new open problem; both are inherited
interfaces.

## 0. What changed, and the joins by reading

Joins that no program checks (the `.chem.py` docstring lists the same ones):

* **J-two-instants.** A **launch** of the tree is an **outward** crossing of `R = S`, `R' >= 0`
  ([`b4-s1-excursions-fresh-common-margin`](b4-s1-excursions-fresh-common-margin.md) §0, join
  J-def). The **re-entry** is the first return to `R = S` with `R' <= -rho < 0`
  ([`b4-s1-excursions-b4-cert-launch-reentry-map-ck`](b4-s1-excursions-b4-cert-launch-reentry-map-ck.md),
  Lemma T). The two instants differ; the program checks the scalar signs only.
* **J-Theorem-A.** The K1-up drift bounds used on `J_rho = {R >= rho}` are the estimates of Theorem A
  of [`m1o-reentry-same-pair-gap-floor`](m1o-reentry-same-pair-gap-floor.md) restricted to `R >= rho`
  (its hand joins 1 and 2). Re-derived by hand in
  [`b4-s1-excursions-k1-true-loss`](b4-s1-excursions-k1-true-loss.md) §2. **The sole place a proof
  written elsewhere is relied on** (§3, §6, named step 1).
* **J-margin.** The margin `J = |s|^2 - 2 kappa d + kappa d^2/a` loses
  `Loss = 2 s_max ds + kappa d^2 da/a_lo^2`
  ([`s1-escape-and-return-endpoint-hypotheses`](s1-escape-and-return-endpoint-hypotheses.md) §3). The
  `da` term is the energy part, the `ds` term the spin part. Passing from `(I, e)` to `(a, |s|)` uses
  `|s|^2 = kappa a(1-e^2)` (hand). `C_L = 2 s_max C_s + kappa d^2 C_a/a_lo^2`
  ([`r2-g1-drift-uniform-S-star`](r2-g1-drift-uniform-S-star.md) eq (1)).
* **J-108.** note 108 §5 (read): the total **absolute** work `W(S)` over all visits outside `S` is
  **infinite for unbounded returns**, finite only for a final departure. It supports the divergence
  of the *absolute* per-trip work; it is **not needed** here (§4), because the obstruction uses only
  the constant per-trip **bound**. The energy itself telescopes, so it is the absolute work, not the
  net energy, that diverges.
* **J-S2.** The S2 obligation is the compact-window floor (class C) plus bounded diameter, from
  [`b4-s1-excursions-fresh-common-margin`](b4-s1-excursions-fresh-common-margin.md) §5 and
  [`c1-a2`](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md); the pair identity is
  `next_launch_pair_is_the_s2_conclusion`
  ([`b4-s1-excursions-b4-cert-pair-identity-l4`](b4-s1-excursions-b4-cert-pair-identity-l4.md) §6).
* **J-order.** chemlean does not link the unknowns of different theorems; the assemblies join their
  parts with `and`, by reading.

Sources, with what was actually read:

| Source | Status |
| --- | --- |
| `m1o-reentry-same-pair-gap-floor.md` §3, §5, §6, §8 (Theorem A, Theorem B, Lemma L, lemma AV, the next launch, the sublemmas) | **read in full** |
| `r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md` (all) | **read in full** |
| `b4-s1-excursions-k1-true-loss.md` (all) | **read in full** |
| `b4-s1-excursions-fresh-common-margin.md` (all) | **read in full** |
| `r2-g1-drift-uniform-S-star.md` §2, §4 (the one-trip theorem, (O1)-(O4)) | **read** |
| `CORE-c1-drift.md` §2A, §4.1 (the margin is compactness, not a sum of drifts) | **read** |
| `CORE-c5-s2tail.md` §1, §4, §6 (the S2 open question) | **read** |
| `b4-s1-excursions-parent-assembly.md` §5, §6, §8 (the grazing triage, S = S1 + S2 open) | **read** |
| `b4-s1-excursions-b4-cert-pair-identity-l4.md` §2, §3, §6 (re-entry box, routing, S2 conclusion) | **read** |
| `b4-s1-excursions-b4-cert-finite-order-regress.md` §0, §1 (r12, r13) | **read** (header and the statements) |
| `s1-escape-and-return-endpoint-hypotheses.md` §1, §3 (DR, the `Loss` formula) | **read** |
| `notes/108-b-tail-work.md` §5 (W(S) = infinity) | **read** (that section) |
| `B-NONH-AUDIT.md` §3, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | **read** |
| notes 87, 89, 105-107, 109, 183, 184; outside papers | **not read here.** Nothing here rests on them |

No float run is used in any claim.

## 1. The two instants: the inbound crossing is not a launch (r24, first half)

On an excursion of the pair `{i,j}` through the section `R = S` there are two crossings:

* the **inbound crossing** `t*` has `R(t*) = S` and, by Lemma T of the launch-to-re-entry leaf,
  `R'(t*) <= -rho < 0`. It is an **inward** crossing
  (`the_inbound_crossing_has_negative_radial_speed`).
* the **next launch** is the next **outward** crossing of `R = S`, after the compact phase (node S2).
  There `R' >= 0`.

So the inbound crossing is **not** a launch
(`an_inbound_crossing_is_not_an_outward_launch`): its radial speed is strictly below every launch's.
The launch-to-re-entry map `Phi` of the C^k leaf ends at `t*`; "`Phi` maps `K_ret` into the launches
of the next trip" does not follow, and no estimate at `R' < 0` reaches the later state. This is the
separation `m1o-reentry` §8 draws and
[`b4-s1-excursions-b4-cert-pair-identity-l4`](b4-s1-excursions-b4-cert-pair-identity-l4.md) §6 proves
for the box. This half is **proved** (join J-two-instants).

## 2. The corrected K1-up: the upper bound is set by the section S, not the apocentre R_n (r33)

`K1-up` (`r2-g4-ledger-K1` §3, finished in
[`b4-s1-excursions-k1-true-loss`](b4-s1-excursions-k1-true-loss.md) §2) bounds the drift on
`J_rho = {t : R(t) >= rho}`, for every `rho >= S`:

```
|I(t) - I(t')| <= 2 DI(rho),   DI(rho) = mu a0^2 rho^-3 (2304 + 16384 H_B M0^-1/2 rho^-1/2),
|A(t) - A(t')| <= 2 De(rho),   De(rho) = (4096 sqrt2 / 3) mu a0^{3/2} (kappa M0)^-1/2 rho^-3/2.
```

The constants depend on `(masses, a0, e0, H_B)` and on `rho`, the **lower** end of the observed
stretch. They do **not** depend on the turn radius `M` (the apocentre `R_n`) or on the trip index. At
re-entry `rho = S`. The margin `J = |s|^2 - 2 kappa d + kappa d^2/a` then loses
`Loss = 2 s_max ds + kappa d^2 da/a_lo^2` (join J-margin), with the two parts of different order:

* **Energy part** `kappa d^2 da/a_lo^2` with `da <= 2 DI(S)`: `<= C S^-3`, with
  `C = 2 kappa d^2 mu a0^2 (2304 + 16384 H_B M0^{-1/2} S^{-1/2})/a_lo^2`. The matched constants
  `2304 = 256 + 2048` and `16384` are checked (`energy_drift_constant_adds_up`), and the linear bound
  (`the_energy_part_of_the_margin_loss_is_bounded_by_C_S_minus_three`).
* **Spin part** `2 s_max ds` with `ds <= 2 De(S) = C S^{-3/2}`: it governs
  (`the_spin_part_governs_the_margin_loss`, `eccentricity_drift_constant_adds_up`: `4096/3`).

The analytic step — Theorem A's estimates restrict to `J_rho` with the same structure and no `M` — is
named step 1 (§6), a hand join on a source that was read and re-derived in
[`b4-s1-excursions-k1-true-loss`](b4-s1-excursions-k1-true-loss.md) §2. Nothing else in §2 is open.

## 3. The correction of r33: the "not O(R_n^-q)" claim splits, and the energy-only half is false

The lemma as worded says the margin "loses `C S^-3` (energy part), **not** `O(R_n^-q)` for any
`q > 0`". That runs together two statements of **different strength**, and the previous version of
this leaf proved the wrong one.

* **The upper bound.** K1-up gives `energy part <= C S^-3` with `C` **independent of `R_n`** (§2).
  This is the true content of "the loss is set by the section `S`": the best available upper bound
  does not improve as the apocentre grows. **Proved** (modulo named step 1).

* **Refuting the upper-bound form `C_q R_n^-q` for the MARGIN.** This needs a **lower** bound on the
  margin loss. On the spin side it holds: `K1-sharp` (Theorem B carried to every turn radius
  `B >= 2S`) gives `margin loss >= c' S^{-3/2}`, uniform in `B`, for a family. A proposed
  `C_q B^{-q} < c' S^{-3/2}` is then violated
  (`the_margin_does_not_decay_in_the_turn_radius`). So for the **margin**, `O(R_n^-q)` is refuted.
  This is the spin-side refutation, and it is a hand join on Theorem B (the previous version's
  `no_R_n_q_bound_for_the_energy_part` did not isolate this).

* **Refuting `C_q R_n^-q` for the ENERGY PART ALONE is false per excursion.** The previous version's
  `no_R_n_q_bound_for_the_energy_part` was proved **given** `da >= c S^-3`. That hypothesis does not
  hold: `K1-zero` ([`b4-s1-excursions-k1-true-loss`](b4-s1-excursions-k1-true-loss.md) §4) exhibits an
  admitted (symmetric) excursion with `da = 0` **exactly**, so no `c S^-3 <= da` holds
  (`a_positive_lower_bound_for_the_energy_part_is_false`). The correct energy statement is one-sided:
  `energy part <= C S^-3` uniformly in `R_n`, and its per-excursion size can be exactly `0`. The
  energy-only "no decay" claim is the sketch `energy_drift_boundary_term_refutation` of the k1 leaf
  (§3.1 there), **evidence**, not proved.

So r33 resolves as: the **upper bound** `C S^-3` (energy) / `C S^-3/2` (spin), set by the section, is
proved; the **non-decay** of the *margin* is proved via K1-sharp; the **non-decay of the energy part
alone** is refuted per excursion and open (sketch only) as an average. The previous version's
"proved" tag on the energy-only refutation was an overclaim. **No theorem is weakened:** the upper
bound is what the S1/S2 interface consumes.

## 4. The per-trip losses: constant in n, and the summing route obstructed (r24, second half)

The per-trip absolute loss bound is `L = C_L S^{-3/2}` (spin side; energy side `C S^-3`), a number set
by `S` and **constant in the trip index** `n` (`the_per_trip_loss_bound_is_constant_in_the_trip_index`,
join J-margin). Three consequences, all mechanised:

1. **The accumulated bound diverges.** For every proposed finite bound `K` and every positive
   per-trip floor `L`, some `N` has `N L > K` (`the_accumulated_bound_is_unbounded`, Archimedean).
2. **A carried margin runs out in finite time.** If the only thing known is `J_{n+1} <= J_n - L` with
   `L > 0` fixed, then `J_n <= J_1 - (n-1)L <= 0` once `(n-1)L >= J_1`
   (`a_carried_margin_runs_out_finitely_many_trips`). The concrete instance `S = 900`
   (`S^{3/2} = 27000`), `C_L = 1`, `j_1 = 1` fails first at `n = 27001`
   (`a_constant_per_trip_bound_has_a_divergent_sum`).
3. **The obstruction is infinitary.** Any **finite** number of trips leaves a positive margin:
   if `N L < J_1` then `J_1 - N L > 0` (`a_finite_number_of_trips_leaves_a_positive_margin`). So no
   finite prefix of trips shows the margin dying, and no finite prefix proves it survives. This is
   the finite-prefix face of note 108 §5 (**read**): "the observations do not distinguish a finite
   number of large excursions from an infinite number based on a finite prefix".

**Note 108 is discharged.** The previous version named `note108_absolute_work_diverges` as a `sorry`.
It is not load-bearing: the obstruction to a carried margin is the **constant** per-trip **bound**
(item 1), a scalar fact, not the divergence of the physical absolute work. note 108 §5 (read) gives
`W(S) = infinity` for unbounded returns, which is **consistent with** and *supports* the picture, but
the leaf's conclusion stands without it. The `sorry` is removed. (note 108 is about the *absolute*
work; the net energy telescopes and is bounded — the margin is one-sided, which is why the absolute
loss is what matters.)

So the summation route to a common margin is closed **before any growth rate enters**: the available
bound is constant in `n`, its sum diverges, and the true loss has no positive floor (K1-zero, §3). The
per-trip estimates of K1 are used on **one** excursion at a time. `CORE-c1-drift` §2A puts the same
thing: "the per-trip loss `C S^-3/2` limits only certificates that carry the margin from trip to
trip, and none needs to".

## 5. The exact S2 obligation, and the restore dichotomy

**The restore dichotomy (new; makes §4 exact).** Write `J_n` for the launch margin of trip `n` and
`L = Loss(S) > 0`. The S1 side gives `J(re-entry) >= J_n - L`. If the compact phase is
margin-non-increasing — `J_{n+1} <= J_n - L` — then for `n` large enough `J_n < j_*` for **any**
`j_* > 0` (`if_the_margin_survives_the_compact_phase_restores_it`). **Contrapositive:** a common
margin `j_* > 0` for all `n` forces the compact phase to **raise** the margin by at least `L` at the
bottom of its range. This is obligation (O4) of
[`r2-g1-drift-uniform-S-star`](r2-g1-drift-uniform-S-star.md) §4, made exact. The lemma's phrase "the
spin drifts must **cancel or be controlled**" is therefore **incomplete**: the third and operative
route is that the compact phase **restores** the loss, which the S1 side cannot see. This is exactly
the `CORE-c1` verdict (§2A, §4.1): "a margin uniform in `n` is not a drift estimate. It is bounded
diameter plus a strict gap floor, read off by compactness ... with no sum over trips."

**The exact S2 obligation (deferred; named step 2).** The inbound crossing is not a launch (§1). The
compact phase must serve the **re-entry box** `B_re` (a closed set depending only on the data `B`:
`R = S`, `R' < 0`, `|I - I0| <= DI`, `|A - A0| <= De`, `|s - s0| <= De_s`, `h <= H_B`, transversality)
to the **next outward crossing** of `R = S` so that:

> (i) the same nearest pair `{i,j}` is nearest there (M1);
> (ii) the state in `{i,j}`'s Jacobi variables is the s2 change-map image of the re-entry variables;
> (iii) **a uniform compact-window floor**: every gap on the compact phase, and on the window one
> inner period after the launch, is `>= d + delta_c`, `delta_c > 0` (class C of the t1 ledger);
> (iv) **bounded diameter** `B_max < infinity` over all trips.

Then the **fresh launch margin** `J >= j_* > 0` follows for one `j_*` over all trips, by
[`c1-a2`](c1-a2-uniform-margin-iff-bounded-with-strict-floor.md) and the one-period lemma
(`r2-g1-drift-uniform-S-star` §2). This is `the_S2_compact_floor_and_the_next_launch` (named step 2).
It is the **conjunction** of three existing obligations:

* the pair identity (i), (ii): `next_launch_pair_is_the_s2_conclusion`
  ([`b4-s1-excursions-b4-cert-pair-identity-l4`](b4-s1-excursions-b4-cert-pair-identity-l4.md) §6);
* the compact-window floor (iii): `b4-s1-excursions-fresh-common-margin` §5 (S2-input), class C of
  [`b4-s1-excursions-window-admission`](b4-s1-excursions-window-admission.md);
* the all-time part (iv) plus the c5 core: `CORE-c5-s2tail` (the one open question `P`).

**This replaces the previous version's vague "one common margin"** with an obligation S2 can be asked
to meet, and it names *why* a common margin is a compactness fact rather than a carried one. By
[`r2-g1-drift-uniform-S-star`](r2-g1-drift-uniform-S-star.md) §4 the fresh `j_*` must be produced at
**every** launch (O1)-(O4); the re-entry margin the excursion produces is at most `3 j_l/4 < j_l`,
strictly below the launch margin. **None of this is proved here.**

## 6. The named steps, and what is left

**Named steps** (`--sorries` lists exactly these two):

1. `k1_up_upper_bound_read_from_theorem_A` — the K1-up **upper** bound on `J_rho` (hand join on
   `m1o-reentry` Theorem A, hand joins 1 and 2). **Proved by hand** in
   [`b4-s1-excursions-k1-true-loss`](b4-s1-excursions-k1-true-loss.md) §2 (read); a `sorry` only
   because chemlean cannot check the analysis.
2. `the_S2_compact_floor_and_the_next_launch` — the S2 compact obligation (§5). **Open**, node S2 /
   `CORE-c5-s2tail`.

The previous version's other two `sorry`s are gone: `note108_absolute_work_diverges` is discharged
(§4), and `per_trip_spin_drifts_cancel_or_are_controlled` is **dissolved** — the correct obligation is
the compact phase restoring the loss via compactness (§5), which is step 2. The "cancel or be
controlled" framing of r24 is superseded.

**Residual IDs, resolved (stated, not closed).**

* **r24** ("inbound crossing and summing per-trip losses"): the inbound crossing is not a launch
  (§1, proved); the summing route is obstructed and *dissolved* (§4, §5 — a uniform margin is
  bounded diameter plus a strict floor, not a carried sum). The remaining obligation is the exact S2
  compact obligation (§5, named step 2).
* **r33** ("K1 per-trip loss"): the corrected K1-up **upper** bound (energy `C S^-3`, spin
  `C S^-3/2`, set by `S`) is proved (modulo step 1); the margin non-decay is proved via K1-sharp; the
  energy-only non-decay is **refuted per excursion** and open as an average (§3).

**What is left, each strictly smaller.**

1. `k1_up_upper_bound_read_from_theorem_A`: the restriction of Theorem A to `J_rho` (elementary
   calculus on the source's integrals; the constants here are its arithmetic). Already proved by hand
   in the k1 leaf, §2.
2. `the_S2_compact_floor_and_the_next_launch`: the compact phase with the same pair, a uniform
   compact-window floor and bounded diameter; node S2, `CORE-c5-s2tail`.
3. The energy-only non-decay: the averaging sketch `energy_drift_boundary_term_refutation` (k1 leaf
   §3.1), evidence only.

**Why this is not a finite-order certificate (Strategy C).** The “handoff” from re-entry to the next
launch is **not** decidable by a finite-order expansion of the re-entry state: the compact phase is a
genuine unbounded-time flow through a close encounter, and the finite-order regress
([`b4-s1-excursions-b4-cert-finite-order-regress`](b4-s1-excursions-b4-cert-finite-order-regress.md),
r12/r13) shows that **no finite order** closes the grazing band — the undecided set is a band of width
`O(S^{-(k+1)/2})` in `d` at every order `k`. Combined with §4 (the obstruction is infinitary), this
locates the obstruction precisely: the next-launch margin is a `Pi_1` (all-`n`) property, certified — if
at all — by a compactness/Pi_1 argument, not by a finite-order one. This matches `CORE-c5` §4 ("the open
part of S2 is now one question: is a `Pi_1` statement certifiable at all?").

## 7. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-cert-next-launch-and-losses.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-cert-next-launch-and-losses.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-cert-next-launch-and-losses.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-cert-next-launch-and-losses.chem.py
```

Results:

* `chemlean`: `b4-s1-excursions-b4-cert-next-launch-and-losses checked`, then
  `not finished (18 theorems; resting 4 on sorry, 13 on assumptions)`, exit 0. No false theorem or
  assertion. The 4 "on sorry" are the two named steps of §6 plus the two assemblies that use them;
  the 13 "on assumptions" are the conditional scalar theorems that take their hypotheses as `given`.
* `--sorries`: lists exactly the two named steps of §6; both wait for
  `the_next_launch_and_losses_reduction` and `whole_leaf`.
* `ruff check`: `All checks passed!`; `ruff format --check`: `1 file already formatted`.
* `--sorries` on `general_theorem.chem.py` was **not** run: no chemlean file and no old leaf was
  edited, and the full suite belongs to the final judge. No float run is used. No other file was
  edited. Nothing was committed.
