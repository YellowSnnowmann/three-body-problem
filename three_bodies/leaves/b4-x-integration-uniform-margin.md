# b4-x-integration-uniform-margin: one margin for all trips outside H, assembled

Group `x-integration` of the non-H fleet. Node M1 outside subtree H, and the cross-node
join that turns the separate non-H leaves into one statement. Covers inventory residuals
**x-integration-r10** (the H interface), **x-integration-r13** (ledger `K`: the uniform
margin), **x-integration-r52** (c1 drift), **x-integration-r53** (c2 M1), **x-integration-r56**
(no summable shortcut), **x-integration-r57** (`T_d`) and **x-integration-r82** (the t1
real-state induction).

Program: [b4-x-integration-uniform-margin.chem.py](b4-x-integration-uniform-margin.chem.py)
(13 theorems; resting 7 on named `sorry`, 3 on `given` hypotheses; `--sorries` lists the 7).

**Status: reduced. `strict_closed = false`.** The obligation is cut into named pieces. Four
of them are proved-conditional on quoted inputs: the per-start trichotomy, the H-free margin
certificate, the carry of one margin across pair changes (no sum of losses), and the
real-state invariant-set induction. Two are open mathematics: the equal-mass second-order
splitting `H6b`/`H6c`. Two are open source readings: the unequal-mass GMPS control `U` and
symbol `LS`. One open dynamical question stays: whether `T_d^exc` meets M1. **No H theorem
is assumed. No polar (isosceles) instance is used in the positive case.** No rational start
is decided, in either direction.

## Verdict in one place

| Piece | Where it stands | Residual |
| --- | --- | --- |
| Per-start trichotomy B / O / P (exhaustive, exclusive) | **proved** (elementary limsup/liminf) | r53 |
| H-free certificate: bounded diameter ⇔ compact forward-invariant `J` with common `u_*`, `j_*`, gap floor | **proved-conditional** (six quoted turn inputs) | r13, r52 |
| One margin across pair changes, without summing losses | **proved-conditional** (global-turn theorem) + **proved** impossibility of summation | r13 |
| `T_d`: rational points exist; no open certificate | **proved / proved-conditional** (`c1-a4`) | r57 |
| `T_d^exc` meets M1 | **open** (no rational M1 start exhibited or excluded) | r57 |
| Unequal inner masses: GMPS `U` and `LS` with effective thresholds | **open** (source sections unread) | r53 |
| Equal inner masses: second-order splitting `H6b`, ring modulation `H6c` | **open** (new mathematics) | r53 |
| Real-state invariant-set induction | **proved-conditional** (t1 Theorem A) | r82 |
| H interface (polar band excluded) | **stated**, left to the H fleet | r10 |

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [b4-m1-margin-positive-01-compact-trichotomy.md](b4-m1-margin-positive-01-compact-trichotomy.md) | **read in full.** The H-free direction (A), the margin equivalence, the six turn `sorry`s. |
| [b4-m1-margin-positive-08-global-turn-m2.md](b4-m1-margin-positive-08-global-turn-m2.md) | **read in full.** The global-turn theorem on all 195 levels: common margin ⇔ bounded turn radii ⇔ bounded diameter, inner pair free to change, no gate, no finite switch count. |
| [b4-m1-margin-negative-06-mechanism-dichotomy.md](b4-m1-margin-negative-06-mechanism-dichotomy.md) | **read in full.** No per-trip exponent bound yields a uniform margin for any `q`; the three mechanisms all reduce to a radius bound. |
| [b4-m1-margin-positive-09-tangency-mod.md](b4-m1-margin-positive-09-tangency-mod.md) | **read in full.** `T_d` contains an exact rational start; `T_d^exc` and M1 left open. |
| [m1o-no-summable-shortcut.md](m1o-no-summable-shortcut.md) | **read in full.** The abstract class; the divergent member; "no summability closes M1". |
| [m1o-reentry-same-pair-gap-floor.md](m1o-reentry-same-pair-gap-floor.md) | **read in full.** Re-entry loss is `S^(-3/2)`, not `S^(-2)`. |
| [t1-invariant-set-induction.md](t1-invariant-set-induction.md) | **read in full.** Theorem A; the four defects D1–D4; the Zeno warning. |
| [c1-a4-tangency-class-has-no-open-certificate.md](c1-a4-tangency-class-has-no-open-certificate.md) | **read in full.** Lemma S (scaling), Corollary 2 (no open certificate), `T_d` non-empty (Lagrange). |
| [c2-m1-c4-rescope-node-m1.md](c2-m1-c4-rescope-node-m1.md) | **read in full.** The per-start trichotomy, the interior dichotomy, the open-certificate bar. |
| [CORE-c1-drift.md](CORE-c1-drift.md), [CORE-c2-m1.md](CORE-c2-m1.md) | **read in full.** Both judges: c1 is B-certification plus the compact floor; c2 reduces to `U`, `LS` (unequal) and `H6b`, `H6c` (equal). |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` | read. |
| GMPS, arXiv:2207.14351, sections 1–4 (statements), sections 5, 7, 9–12 and Appendices A, B | **quoted, not read.** Every use is a named `sorry`. Nothing here rests on the wording. |
| Chazy partition, Liouville, Baire, ODE continuation | textbook, recalled, not read; named `sorry` where load-bearing. |

## 1. The obligation, exactly

Fix `G = 1`, rational masses, `E < 0`, hit distance `d > 0`, `NOHIT(d)` on `[0, inf)`. A
**turn** is `R' = 0`, `R'' <= 0`, `R >= S1` (`S1 = max(8 rho, 2C/K)`, `fact_what_is_left`);
the inner pair `{i,j}` is the nearest, the far body `k` sits at `R = |Y|` from the pair centre.
`u = E_pair - E` is the turn margin; `J = |s|^2 - 2 kappa d + kappa d^2/a` is the launch
margin, `kappa = m_i + m_j`. **M1 outside the polar band** means: the same `{i,j}` at every
turn `n >= n0`, `NOHIT(d)`, no positive-speed escape, and the start outside `Z_delta`.

The lemma asks for **one margin for all trips**: `S >= S_0`, `u_* > 0`, `j_* > 0`, depending
on the start but not on `n`, with `u_n >= u_*`, `J_n >= j_*` for every `n`, and a finite
checkable reason. Or a start where no such certificate exists. The judge's rescoping
(`CORE-c1-drift` §4.1) is adopted: this is **B-certification plus the compact floor**, not a
sum of per-trip drift losses.

## 2. Theorem 1 — the per-start trichotomy (proved)

With `ls = limsup_t S(t)`, `li = liminf_t S(t)`, exactly one of `B` (`ls < inf`),
`O` (`ls = inf`, `li < inf`), `P` (`li = inf`) holds. The four truth patterns of
(`ls < inf?`, `li < inf?`) are cut to three by `li <= ls`; `(ls finite, li infinite)` is
impossible; the remaining three are in bijection with `B, O, P`. No dynamics enters (it is
`c2-m1-c4` Theorem 1 and `b4-m1-margin-positive-01` `T6`). Program:
`the_trichotomy_is_exhaustive_and_exclusive`. [] **Proved, unconditional.**

This is the `r53` content at the assembly level: the correct statement is per start, not
per family. An all-orbit lemma is false (`CORE-c2-m1`): the GMPS set `X` holds both a
fixed-pair `B` point and a fixed-pair `OS+` point (`liminf u_n = 0`), so M1 is not an
all-orbit property.

## 3. Theorem 2 — the H-free certificate (proved-conditional)

**Theorem 2.** For a fixed-pair `NOHIT(d)` orbit with `E < 0`:

* **(A)** if `D := sup_t diam(t) < inf`, then `J = cl{phi_t(x)}` is compact and forward
  invariant, every gap on `J` is `>= d`, and at every turn `u >= c B_min / D`, `c = 275/686`;
* **(B)** conversely, if `u >= u_* > 0` at every turn and `RET` and `START` hold, then
  `R <= max(S1, R(0), P/e + B_max/u_*)` and `diam < inf`.

So, under `RET`, **bounded forward diameter is equivalent to a compact forward-invariant `J`
with a uniform gap floor and a uniform positive turn margin.** The forward direction (A)
imports no hypothesis beyond the diameter bound — in particular **H is not used**: the margin
is read off the turn sandwich with `D` as hypothesis (`b4-m1-margin-positive-01` §2). The
converse (B) is `RET` + `START`. This is `r13`/`r52`.

Program: `the_margin_numeric_core_is_H_free` (symbolic: `u R >= c B_min`, `R <= D`, `D > 0`
⇒ `u >= c B_min / D`). The statement rests on six quoted turn inputs, each a named `sorry`
here and in the source leaf: the sandwich `S1`, the turn hypotheses `S2`, Painlevé
continuation `S3`, "the trip maximum is at its turn" `S4`, the upper side `S5`
(`u <= B_k/(R-r)`), and the pair bound `S6` (`r <= P/e`). Two real-analysis facts underneath
`S1` (a Taylor remainder and a mean-value inequality) are hand-proved in the source leaf and
kept as `sorry` because chemlean has no rule for either; a new rule would be a chemlean pull
request, not made here.

## 4. Theorem 3 — one margin across pair changes, without summing (r13)

The lemma asks to "carry one margin across pair changes without summing losses". Two facts
settle the shape of the answer.

**(i) Summation cannot work (proved, `m1o-no-summable-shortcut`).** In the abstract class
`u_{n+1} = u_n + d_n`, `c R_n^-p <= |d_n| <= C R_n^-3`, the member `R_n^3 = n+1`,
`d_n = -C R_n^-3` has `sum |d_n| = inf`, so `u_n -> -inf` from any start. Hence a
summability argument closes M1 **iff** it also proves `sum R_n^-3 < inf` — a growth-rate
statement the notes do not give. Program: `per_trip_losses_sum_to_infinity_for_slow_returns`
(exact dyadic blocks, `N < 400`) with the universal step as the named `sorry`
`a_divergent_margin_member_is_realised_by_the_true_trip_map` (the realisability by the true
map `T0` is *not* claimed). This is `r56`.

**(ii) The carry must be a read at each turn, not a sum (`r13`).** Direction (A) of
Theorem 2 reads the *same* `D` at every turn: at turn `n` the far body `k_n` gives
`c B_{k_n} <= u_n R_n` with `B_{k_n} >= B_min`, and `R_n <= D`, so `u_n >= c B_min/D`
regardless of how many pair changes preceded. This is `b4-m1-margin-positive-08`
(global-turn theorem on all 195 levels, inner pair free to change, **no gate and no finite
switch count**), and it replaces the old `M2.FINITE_CHANGES` route on the path of D. Program:
`one_diameter_bound_gives_the_same_floor_on_consecutive_trips` (two turns, far bodies free,
one `D`, one common floor). It proves the "no summing" half is structural, not an estimate
(`m1o-no-summable-shortcut` §5 lists the candidates: an invariant circle, a Lyapunov
function, or monotonicity of the trip map).

## 5. Theorem 4 — `T_d`, and whether it meets M1 (r57)

Let `T_d` be the set of bounded global orbits with `mu(x) = inf_t min gap = d` (tangency, not
hit, not strict `B`). Two facts are in hand:

* **`T_d` has rational points.** `b4-m1-margin-positive-09` exhibits an exact rational start
  with a finite exact equality certificate `mu(x) = d`. This settles the "rational points of
  `T_d`" open item of `c1-a4` §5. (Only for the strict reading of hit: `c1-a4` §6 notes the
  non-emptiness of `T_d` under the `<=` reading is *not* decided.)
* **No open certificate at any point of `T_d`.** `c1-a4` Lemma S: `s_lam(q,v) = (lam q,
  lam^(-1/2) v)` gives `mu(s_lam x) = lam mu(x)`, so `lam < 1` hits and `lam > 1` is
  `B_strict` with floor `lam d`. Hence every neighbourhood of `x in T_d` holds starts of each
  of `{HIT, NOHIT, B_strict, T_d}`; no open (start-open) test is sound for any of them at
  `x`, and `T_d` has empty interior. Program: `tangency_scaling_puts_hit_below_and_bounded_above`
  (exact fractions). At a tangent point the only sound method is an **exact non-open
  certificate** — a closed identity (as in the P2 leaf), a conserved quantity fixing `mu`,
  or an explicit "undecided" output.

* **`T_d^exc` meets M1: OPEN.** The excursion part `T_d^exc` (gap tends to `d` along
  excursions, `CORE-c1-drift` §4.1) is what actually meets M1. No rational M1 start is
  exhibited in it and none is excluded. Named `sorry`
  `whether_the_excursion_part_of_T_d_meets_M1`.

## 6. Theorem 5 — the two source-dependent branches (open)

**(a) Unequal inner masses: GMPS `U` and `LS`, effective thresholds (OPEN).** The dictionary
`c2-m1-a2` writes the equal-mass counterexample in the repo's terms, **conditional on `U`
(uniform pair size and gap floor on all of `X`) and `LS` (large symbol ⇒ far apocentre)**.
Both are extractions from GMPS proofs that **no leaf read** (sections 5, 7, 9–12, Appendices
A, B). They are named `sorry` here (`gmps_uniform_control_U`, `gmps_large_symbol_ls`).
Moreover `c2-m1-a5` shows every GMPS threshold is *existential*, so **the regime test decides
no exact rational start**: no effective `Theta*` is printed. This is `r53`'s unequal-mass
half; it is a reading task, not new mathematics (`CORE-c2-m1` §6), and it is **not done**.

**(b) Equal inner masses: `H6b` and `H6c` (OPEN, new mathematics).** With `m_i = m_j`, the
odd harmonics vanish (`c2-m1-b1`), and the leading channel `c2-m1-b2` is *not* the ring
breaker. The one new piece is a **second-order splitting estimate**: the linear-in-`z` first
harmonic must be known to `o(Theta^(-3/2)) e^(-a)` and the power-law linear part to
`o(Theta^-6)` (`H6b`), and the two `Theta^-3` parts (which scale differently in `L0`) sum to
a nonzero ring modulation for at most one value of `nu^2 L0` (`H6c`). Neither is shown; both
are named `sorry` (`equal_mass_second_order_splitting_H6b`, `equal_mass_ring_modulation_H6c`).
`c2-m1-b4` and `c2-m1-b5` agree from two directions that this is the only new analysis; no
leaf found evidence that the equal-mass `(N)` is false.

## 7. Theorem 6 — the real-state invariant-set induction (r82)

`t1-invariant-set-induction` Theorem A: on `K` (a set of **real** states), `chi_K` decidable
at the rational start, floor `d` per trip, a least trip time or a final trip, margin
`u >= u_0` on `K`, and `Phi: K -> K`, the orbit exists for all `t >= 0`, `NOHIT` holds, stays
bounded, and either has a final bounded tail or returns to `K` infinitely often. Four defects
in the posed statement are corrected (D1: `chi_K` runs only at the rational start; D2: Zeno
needs `(b2)`, a least trip time; D3: a trip may be infinite; D4: the `O` case is excluded by
`(c)`, not covered). Program: `the_trips_cover_every_time` (`repeats`: `T_n >= n tau0`; the
`each` is what S/R must deliver for one trip). The induction itself, the floor and the
invariance are the named `sorries` `the_induction_over_real_states` and
`the_unseen_inputs_are_the_leaves` of the source leaf. So the induction is honest about its
inputs; here it is `r82`.

## 8. Cross-node completeness: the inventory (the group's job)

The audit `B-NONH-AUDIT.md` records 637 non-H residuals across eleven groups, coverage
complete. Read against this lemma, the omissions that block the non-H proof of D are:

| Gap | Group(s) | Status |
| --- | --- | --- |
| No assembly program joins any leaf into `general_theorem.chem.py` (the parent is still the sole direct `sorry`) | x-integration | **open**; this leaf and its siblings (`b4-x-integration-excursion-estimates`, `-zero-energy`, `b4-s1-excursions-parent-assembly`) are the first assemblies, none wired into the parent |
| GMPS `U`, `LS` (unequal pair) | m1-margin, o-oscillatory, s2-tail, t-termination | **open**, unread source (r53, r88) |
| Second-order splitting `H6b`/`H6c` (equal pair) | m1-margin | **open**, new mathematics (r53) |
| `T_d^exc` meets M1; rational points of the GMPS set `X` | m1-margin, r-return | **open** (r57) |
| Compact tail spin floor / `NB(d,S1)`, `Q_II` | s2-tail | **open** (r3–r5, r40) |
| P2 equality `Delta = 0`, `Z_Q` finite certificate | p-parabolic | **open** (`c3`) |
| T3 coverage / hardness; c4 Herman and Zariski-dense start | t-termination | **open** (`c4`) |
| `R`/`M0` bounded-diameter equivalence and `AP` at records | r-return | **open** (r1–r5, r21) |

The one structural omission the audit names and this leaf confirms: **the missing assembly
layer is larger than any missing leaf.** The per-node work is largely conditional; what does
not exist is the wiring that turns the conditionals into one proof of D. This leaf supplies
one such wire (M1 outside H) and finds it *cannot* be made unconditional: it terminates in
the four open pieces above.

## 9. Joins made by reading (no program checks them)

| Join | Statement | Source |
| --- | --- | --- |
| J-sand | turn sandwich `c B_k <= u R <= Cup B_k`, `c = 275/686` | `b4-m2-transfers-uniform-turn-sandwich` |
| J-hyp | turn hypotheses `R >= 8 r`, `R >= 2 h^2/(GM)` | `fact_what_is_left` |
| J-cont | Painlevé continuation and flow continuity | `for_ever_after` |
| J-max | the trip maximum is at its turn | `the_end_state` |
| J-chazy | `X = B ⊔ O ⊔ P` | `t3-necessary-semidecidability` |
| J-scale | flow scaling law `mu(s_lam x) = lam mu(x)` | `c1-a4` Lemma S |
| J-U, J-LS | GMPS uniform control and large-symbol excursion | GMPS, **quoted, not read** |
| J-H | H branch emits only `H_invariant_theorem` | `b4-a-admission-total-predicate-assembly` |

## 10. What is shown, and what is not

**Proved (unconditional).** The trichotomy (Theorem 1). The non-summability of per-trip
bounds (Theorem 3(i)). The `T_d` scaling law and the no-open-certificate corollary
(Theorem 4, modulo the quoted flow scaling). The induction bookkeeping (Theorem 6). All the
exact arithmetic in the program.

**Proved-conditional.** The H-free certificate equivalence (Theorem 2, on the six turn
inputs). The single-`D` carry across pair changes (Theorem 3(ii), on the global-turn theorem).
The real-state induction (Theorem 6, on `K`, `chi_K`, `Phi`).

**Not shown.** GMPS `U` and `LS` (unread source); `H6b`, `H6c` (new mathematics); whether
`T_d^exc` meets M1; the realisability of a divergent margin member by the true trip map; any
rational start's fate. **No node is closed; `D` is still open.**

This is a **reduction**, not closure. It follows the judges' rescoping: `K` is
B-certification plus the compact floor, and the unequal- and equal-mass branches are both
kept open, so a GMPS reading alone cannot be mistaken for closure.

## 11. Checks

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-uniform-margin.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-uniform-margin.chem.py
```

Exact result: the first prints the `@main` line and
`not finished (13 theorems; resting 7 on sorry, 3 on assumptions)`. `--sorries` lists
exactly seven: `a_divergent_margin_member_is_realised_by_the_true_trip_map`,
`whether_the_excursion_part_of_T_d_meets_M1`, `gmps_uniform_control_U`, `gmps_large_symbol_ls`,
`equal_mass_second_order_splitting_H6b`, `equal_mass_ring_modulation_H6c`,
`the_H_interface_is_left_to_the_H_fleet`. No float appears in any claim. Nothing here
modifies `general_theorem.chem.py` or chemlean. `ruff`, `pytest` and
`--sorries` on `general_theorem.chem.py` belong to the final judge.
