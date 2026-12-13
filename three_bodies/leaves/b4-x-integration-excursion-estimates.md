# b4-x-integration-excursion-estimates: the assembled S1 excursion estimates

Group x-integration. Covers the inventory residuals **x-integration-r29..r34** of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11 ("S1 DR; spin/energy drift; endpoint; compact launch;
tidal; averaging") as one assembly over the whole S1 family, together with the cross-node omission
inventory the group is asked for. Program:
[b4-x-integration-excursion-estimates.chem.py](b4-x-integration-excursion-estimates.chem.py).

**Status: proved-conditional (assembly).** The assembly is a proven implication: given the S1
inputs of section 3, every admitted launch is certified. The program has **no `sorry`** (27
theorems, all resting on their `given` hypotheses). It is **not strict closure**: three analytic
inputs (the tidal bound H1/H2, the averaging remainder H3, the one-period Volterra comparison) are
hand proofs in sibling leaves and enter here as hypotheses; the true-flow outer clock enters as a
`given` (its own read-only joins J1, J2). `strict_closed = false`.

## 1. What this leaf adds

The S1 excursion family was already broken into leaves (`b4-s1-excursions-dr-uniform`,
`…-sharp-drift-constants`, `…-jperi-and-launch`, `…-true-outer-clock`, `…-grazing-complete-triage`,
`…-fresh-common-margin`, `…-parent-assembly`, and the `s1-*` leaves). This leaf does the four things
no single leaf did:

1. **One theorem for the whole family.** `admitted_launch_excursion_certificate` (§3) is the
   conjunction of the parts: the DR loss bound, J-peri, the inner-gap floor, the re-entry
   hand-over, and the true-gap (not ellipse) step, for every admitted launch and the final leg.
2. **A true-flow constant correction.** `b4-s1-excursions-dr-uniform` and
   `…-sharp-drift-constants` carry the **Kepler-model** clock constant `I_3 <= (33/10) S^-3/2`;
   `b4-s1-excursions-true-outer-clock` proves the **true** constant `I_3 <= (28/sqrt(mt)) S^-3/2`.
   Since `28/sqrt(mt) >= 33/10` for `mt <= (280/33)^2` (§3, `true_flow_clock_constants`), the
   downstream constants `C_s`, `C_L` must use the true-flow value: the exponent `3/2` is unchanged,
   only the constant grows. This is the "true flow, not only its osculating ellipse" requirement.
3. **The exact band test.** The compact launch test is turned into a total decision on the band:
   `CLEAR` (margin `> Loss`), `HIT` (breach), or the exact degenerate case `J = 0` (§5). The
   degenerate case is a **rational** condition and is handed to P2; no finite Taylor order closes
   the band (the regress, §5).
4. **Feeds later trips without a sum.** The per-trip loss is exactly `C S^-3/2`, constant in the
   trip index; carrying the margin trip by trip fails after `j_1/L` trips (§7). The fresh-margin
   route uses no sum. This is the interface M1/S2 needs; it is *not* a proof of a uniform margin.

## 2. Sources, with read status

| Source | Read status | Used for |
| --- | --- | --- |
| `b4-s1-excursions-dr-uniform.md` sections 1-9 | **read in full** | DR statement, the radial clock, `Loss <= C_L y^3`, the threshold |
| `b4-s1-excursions-sharp-drift-constants.md` sections 1-11 | **read in full** | H3 (`7950`), Corollary C (`2.2e5`), two-sided `|s|` (`17000`), sharpness of `3/2` |
| `b4-s1-excursions-true-outer-clock.md` sections 1-8 | **read in full** | the **true-flow** clock constants `I_2, I_3, I_4, W`, energy-sign bootstrap, `h^2 ~ mS/2` overlap |
| `b4-s1-excursions-jperi-and-launch.md` sections 1-11 | **read in full** | J-peri (`C_T S^-3`), the launch margin, the `q_p < d` vacuity, START(S) |
| `b4-s1-excursions-grazing-complete-triage.md` sections 1-10 | **read in full** | the trichotomy (I)-(IV), the regress, the P2/P3 interface |
| `b4-s1-excursions-fresh-common-margin.md` sections 1-9 | **read in full** | the fresh-margin equivalence, "losses are never summed" |
| `b4-s1-excursions-parent-assembly.md` sections 1-12 | **read in full** | the S1 parent theorem, the grazing triage, the P2/P3 interface |
| `b4-s1-excursions-tangency-open-barrier.md` sections 1-10 | **read in full** | `int T_d = empty`, no open certificate at a point of `T_d` |
| `b4-s1-excursions-final-tail-p-interface.md` sections 1-7 | **read in full** | the final-leg TAIL, `J_infinity = 0` iff `p_infinity = d` |
| `s1-spin-and-energy-drift-whole-excursion.md` sections 0-7 | **read in full** | Lemma I, Theorems A and B, the averaging remainder H3 |
| `s1-compact-launch-set-interval-validation.md` sections 0-6 | **read in full** | the S1-margin test, `Delta_s`, `Delta_eps`, the grazing sorry |
| `r2-g1-drift-hyperbolic-and-no-return.md` sections 1-10 | **read in full** | zero-energy and hyperbolic outer arcs, TAIL |
| `CORE-c1-drift.md` sections 1-7 | **read in full** | the c1 verdict; a margin is bounded diameter plus a strict floor, not a drift estimate |
| `CORE-c3-p2.md` sections 1-7 | **read in full** | the `J = 0` / P2 equality is open; no interval test certifies it |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md` | **read** | the tree, the residual index, the status words |
| `notes/87`, `notes/18`, `notes/16`, `GMPS`, `Chazy`, `McGehee`, `Herman`, `BFM`, `Pila-Wilkie` | **not read here** | quoted only, through the leaves above; nothing below rests on their wording |

Joins no program checks (the program's header lists them): J-set, J-kepler, J-vec, J-ode, J-restart.
No float run is used; every number in the program is an exact rational or a `sqrt`.

## 3. The assembled theorem

**Setting.** `G = 1` absorbed into masses; inner pair `(1,2)`, far body `3`; `kappa = m_1 + m_2`;
`d > 0` the floor; `d <= a_lo <= a_hi`; the osculating pair axis `a`, eccentricity `e`,
pericentre `q_p = a(1-e)`, apocentre `Q = a(1+e)`; pair spin `s = q x u`; launch margin
`J = |s|^2 - 2 kappa d + kappa d^2/a`. Write `y = S^-1/2` (`S` the section radius).

**Admitted launch at `t0`.** `R(t0) = S`, `R'(t0) >= 0`, `R >= S` on the excursion, the pair `(1,2)`
nearest, `a in [a_lo, a_hi]`, `0 <= e <= 1 - eta`, `|h(t0)| <= h_max`.

**Input hypotheses.**

- **(H1/H2, tidal; sorry in the sibling).** `|T| <= C1 r/R^3`, `|Psi*| <= C4 r^2/R^3`,
  `|grad_Y Psi*| <= C5 r^2/R^4`, general masses.
- **(H3, averaging; sorry in the sibling).** Two-sided spin:
  `| |s(t)|^2 - |s0|^2 - 15 mu |s0| e0^2 G(t) | <= 7950 S^-5/2`, hence (with the sharpness lower
  bound) the net change `| |s|(t) - |s0| |` is of **exact** order `S^-3/2`, so no `S^-5/2` bound for
  the net change exists.
- **(TC, true outer clock; theorem in `b4-s1-excursions-true-outer-clock`).** For the true equation
  `Y'' = -mt N/R^2 + U`, `|U| <= C_U R^-4`: `I_3 = int R^-3 dt <= K_true S^-3/2` with
  `K_true = 28/sqrt(mt)`, uniform in `v0`, `h`, `E`, `B`, and the final leg. Its read-only joins J1
  (swept angle `<= 2 pi`) and J2 (ODE extension) are the only gaps.
- **(JP, J-peri; proved in `…-jperi-and-launch`, `q_p < d` vacuity proved).** One inner period after
  the launch, `min_t r <= q_p + eta(S)`, `eta = C_T S^-3`, `C_T` free of `B`, `v0`, `E`, `t`.
- **(VOL, one-period comparison; sorry in `…-jperi-and-launch`).** The Volterra/Gronwall comparison
  giving `eta`.

Let `Loss = 2 s_max ds + kappa d^2 da / a_lo^2` (`s_max = sqrt(kappa a_hi)`), and
`S_0 = max(S*, (4 C_L/j_*)^{2/3}, 2 a_hi + d, T_{JP})`, where `S*`, `C_L` are DR's and `T_{JP}`
is J-peri's threshold.

**Theorem (assembled certificate).** For every admitted launch with `S >= S_0`, at every `t` of the
excursion and the final leg:

1. **(DR)** `kappa |a(t) - a(t0)| <= C_a y^6` and `| |s|(t) - |s|(t0) | <= C_s y^3`, with
   `C_a = 2 a_hi^2 C_eps`, `C_s = 2 a_hi C1 K_true`, **free of the turn radius `B`**.
2. **(degradation)** `J(t) >= J(t0) - Loss`, and at every interior time `q_p(t) - d >= (J(t0) - Loss)/(2 kappa)`.
3. **(true gap)** `r(t) - d >= (J(t0) - Loss)/(2 kappa)`: the floor is on the **true** gap `r(t)`,
   not on the osculating `q_p(t)`.
4. **(re-entry)** `J(t1) >= 3 J(t0)/4 >= J(t0)/2`; the re-entry state is admitted afresh.

**Proof.** Every step is a program theorem (§8 lists them).

*Item 1.* `eps = -kappa/(2a)` gives the exact identity `kappa (a - a0) = 2 a a0 (eps - eps0)`
(`axis_drift_from_energy`); with `|eps - eps0| <= C_eps y^6` (Theorem A, `s1-spin`) and
`a, a0 <= a_hi` this is `da <= C_a y^6`. The spin bound is `| |s|(t) - |s|(t0) | <= C1 (2 a_hi) I_3`
(`spin_drift_from_the_clock`), and TC gives `I_3 <= K_true y^3`, so `ds <= C_s y^3`. Neither bound
contains `B` (`drift_is_uniform_in_the_turn_radius`): `I_3` depends only on `y`, `K_true`, `S`.

*Item 2.* `J = (kappa/a)(q_p-d)(Q-d)` (`J_factorisation`) and `d <= a` gives `Q - d >= 0`, so the
sign of `J` is the sign of `q_p - d` (`apo_factor_nonneg`). `Q - d <= 2a` and `q_p >= d` give
`J <= 2 kappa (q_p - d)` (`J_bounds_the_pericentre_gap`). The loss `Loss = 2 s_max ds + kappa d^2 da/a_lo^2`
with `ds <= C_s y^3`, `da <= C_a y^6 <= C_a y^3` (`y <= 1`) and `d^2/a_lo^2 <= 1` gives
`Loss <= (2 s_max C_s + kappa C_a) y^3 =: C_L y^3` (`loss_composition`). Then `S >= (4 C_L/j_*)^{2/3}`
is `T = S^{3/2} >= 4 C_L/j_*`, and `Loss <= C_L/T <= j_*/4` (`threshold_gives_a_quarter_margin`).
Since J-peri and DR give `J(t) >= J(t0) - Loss` on the excursion, item 2 follows
(`inner_gap_floor_over_the_excursion`).

*Item 3.* The position lies on its own osculating ellipse, so `r(t) >= q_p(t)` (J-kepler); with
item 2, `r(t) - d >= (J(t0) - Loss)/(2 kappa)` (`osculating_ellipse_floor`). This is the step that
replaces "osculating ellipse" by the true flow: the DR and J-peri bounds are bounds on the flow, and
the ellipse is used only for the passive inequality `r >= q_p`.

*Item 4.* At `t1`, `J(t1) >= J(t0) - Loss >= 3 J(t0)/4 >= J(t0)/2` (`reentry_margin`), and items 1-4
hold by continuity, so the launch test passes again.

**The true-flow constant correction.** `true_flow_clock_constants` proves `28 sqrt(10) >= 33 sqrt(mt)`
for `mt <= (280/33)^2`, i.e. `K_true = 28/sqrt(mt) >= 33/10`. Substituting `K_true` for `33/10` in
`C_s`, `C_L` (item 1, proof of item 2) keeps the exponent `3/2` and only enlarges the constant. The
Kepler-model leaves are therefore superseded by the true-flow constants, not contradicted.

## 4. Spin, energy, and the averaging remainder; outer arcs and the endpoint

- **Energy (Theorem A).** `|eps(t) - eps0| <= 270 S^-3 = 270 y^6` on the whole excursion and the
  final leg, free of `B`, `v0`, `E`, `t` (`s1-spin`; re-derived on the true flow in
  `b4-s1-excursions-true-outer-clock` §4.2, whose reduced-energy gain `S^-3` over the naive `S^-3/2`
  is what makes the exponent `3` in `da` unforced).
- **Spin (H3, Corollary C).** The net `| |s|` change is `S^-3/2` sharp (`sharp-drift-constants` §9);
  the residual after removing the secular `A(t)` is `S^-5/2` (`7950`). Corollary C replaces note 87's
  quartic by the true integral `G(t)` for every `v0` (`2.2e5`). Both are inputs (H3) here.
- **Outer arcs.** `r2-g1-drift-hyperbolic-and-no-return` proves the clock integrals for exact Kepler
  arcs with outer energy `>= 0` (zero-energy and hyperbolic), any `v0`, any `h`; the ill-posed
  bound near-circular no-return leg is excluded and routed to node R.
  `b4-s1-excursions-true-outer-clock` removes the Kepler restriction: case A (small `h`) uses only
  the radial clock (no energy sign), case B (`h^2 > mtS/16`) uses the swept angle; the two overlap on
  `[mtS/16, mtS/8]`, closing the `h^2 ~ mS/2` and `E ~ 0` bootstraps. So items 1-4 hold on the true
  flow for every energy sign.
- **Endpoint / TAIL.** `b4-s1-excursions-final-tail-p-interface` derives `T_tail(t) <= C_T int_t^inf R^-3 dt`,
  `T_tail(t0) <= C_L S^-3/2`, `T_tail(t) -> 0`, so item 4's re-entry becomes a genuine final leg with
  positive clearance when `J(t0) > Loss(t0)`. The zero-speed tail dominates the hyperbolic one.

## 5. The compact launch test and the band

The S1-margin test (`s1-compact-launch-set-interval-validation` §2) is: `T1` (local: `E<0`, all gaps
`>= d`, `r12 <= 2 rho0`, `R = S >= S1`, `R' >= 0`), `T2` (`eps_bar < 0`, `2|eps_bar| d <= kappa`),
`T3` (`|s0| > Delta_s`, `(|s0| - Delta_s)^2 > g(d)`), with `Delta_s, Delta_eps = O(S^-3/2)`. For an
exact rational launch state, `T1`-`T3` are finite rational comparisons with two square roots, which
chemlean settles by error bounds.

With the two-sided estimate `|J(t) - J(t0)| <= Loss` (H3), the band decision is total
(`two_sided_band_is_the_only_undecided_case`):

| Verdict | Condition | Certificate |
| --- | --- | --- |
| **CLEAR** | `J(t0) > Loss` | `J(t) > 0` for all `t`, gap floor item 3 (`strict_clear_forces_the_floor`) |
| **HIT** | `J(t0) < -Loss` | `min_t J(t) < 0`, a pericentre breach (`strict_hit_forces_a_breach`) |
| **DEGENERATE** | `|J(t0)| <= Loss` | the exact critical set `{J = 0}`, or the next order (§6) |

**The degenerate case is a rational test, not a limit.** At a launch, `J(t0)` is a rational function
of the exact state, so `J(t0) = 0` is exactly decidable (`J_zero_is_exactly_decidable`):
`J(t0) = 0` iff `s0^2 a0 = 2 kappa d a0 - kappa d^2`. The critical set `{J = 0}` is exactly
`{q_p = d}` (`J_zero_is_pericentre_at_the_floor`), the limiting periapse on the floor. **No finite
Taylor order closes the band**: at order `k` the residual band is `{ |J0| <= c_k }`, `c_k > 0` for
every finite `k` (`no_finite_order_closes_the_band_regress`), and only the limit `{J0 = 0}` remains —
the regress of `b4-s1-excursions-grazing-complete-triage` §6. The band `|J(t0)| <= Loss` with
`J(t0) != 0` is handed to the next order, and the exact `{J = 0}` case is handed to **P2/P3** (the
stable manifold of parabolic infinity; `J_infinity = 0` iff `p_infinity = d`,
`b4-s1-excursions-final-tail-p-interface` §5). `CORE-c3-p2.md` records that this equality is decided
iff a computable separation exists and that no interval verifier accepts it.

**No open certificate at the tangency.** `b4-s1-excursions-tangency-open-barrier` proves, by the
scaling law `s_lam(q,v) = (lam q, lam^{-1/2} v)` with `mu(s_lam x) = lam mu(x)`, that at any point of
`T_d` every neighbourhood contains HIT and `B_strict` starts: `int T_d = empty`, and no open test is
sound for HIT, NOHIT, `B_strict` or `T_d`. This is why the degenerate branch needs the *exact*
critical-set test, not an interval test.

## 6. J-peri from the actual osculating pericentre

Dropping the earlier `R >= S/2` hypothesis (`b4-s1-excursions-jperi-and-launch` §5, routes a and b),
the comparison is: over one inner period `[t0, t0 + T_in]`, with a strict floor `delta` on every pair
gap, the true gap reaches within `C_T S^-3` of the osculating pericentre,
`min_t r <= q_p + C_T S^-3` (`J_peri_is_an_upper_bound_on_the_period_minimum`). Therefore
`q_p >= d + delta - C_T S^-3 >= d + (3/4) delta` once `S >= (2 C_T/eps)^{1/3}`
(`comparison_error_below_half_delta`, `eta_positive_and_qp_above_d`). The launch margin then follows
from the exact two-factor identity:

`J(t0) = (kappa/a)(q_p - d)(Q - d) >= (3/4) kappa (1 - d/a_lo) delta > 0`,

the product of `q_p - d >= (3/4) delta` (`margin_product_bound`, `margin_delta_bound`) and
`(Q-d)/a >= 1 - d/a_lo` (`apocentre_factor_bound`). The `q_p < d` alternative is **vacuous** at the
corrected `S_0(delta)` (the floor forces `q_p > d`); the sharp two-factor form is recorded for the
complementary regime. `J` here is **osculating** and the floor **actual**, so the passage from one to
the other is exactly DR plus J-peri — the correction `CORE-c1-drift.md` §3 item 2 records.

## 7. Feeding later trips: no sum

The per-trip loss is `Loss = C_L y^3`, **constant in the trip index** `n` at a fixed section. A
certificate that carries the margin from trip to trip, `j_{n+1} >= j_n - Loss`, satisfies
`j_n <= j_1 - (n-1) Loss <= 0` once `n >= 1 + j_1/Loss` (`an_inherited_margin_runs_out`): a fixed `S`
fails after finitely many trips, and no divergent series is needed. The fresh-margin route
(`b4-s1-excursions-fresh-common-margin`) does **not** carry anything: clause (i-b) recomputes a fresh
`j_*` at every launch from the exit state of the previous compact phase, so the excursion gap
`d + j_*/(4 kappa)` has no trip index (`the_fresh_margin_has_no_sum`). This is the exact interface
that M1/S2 must supply — a uniform `j_*`, `a_lo`, `a_hi` at every launch — and this leaf does **not**
prove it. `CORE-c1-drift.md` §4.1: c1 is B-certification on M1 plus the c5 compact floor, not a
drift estimate.

## 8. Program and exact results

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-excursion-estimates.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-excursion-estimates.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-excursion-estimates.chem.py
```

Recorded exactly:

- `uv run chemlean`: `ok (27 theorems; resting 27 on assumptions)`.
- `--sorries`: the same; **no `sorry`**.
- `ruff check` and `ruff format --check`: pass.

The 27 theorems are the scalar content of sections 3-7: the `J` factorisation and the `q_p >= d`
sign rule; the pericentre-gap bound; the J-peri comparison and `eta > 0`; the two-factor margin
bounds; the true-flow `da`, `ds` bounds and the `K_true >= 33/10` correction; `Loss <= C_L y^3`; the
threshold and re-entry margin; the true-gap floor; the two-sided band trichotomy and its clear/hit
certificates; the exact `J = 0` test and `{J = 0} = {q_p = d}`; the regress; the non-summable
inherited margin and the fresh-margin no-sum; and the assembled certificate. All numbers are exact
rationals or `sqrt`.

## 9. Omissions detected in the other ten groups

Read from the indexes (`leaves/README.md`, `ROUND2.md`, `B-NONH-AUDIT.md`) and the relevant leaves.
Each is a real omission, not a status-header claim.

1. **The true-flow constant is not carried downstream.** `b4-s1-excursions-dr-uniform`,
   `…-sharp-drift-constants`, `…-parent-assembly` use the Kepler clock `I_3 <= (33/10) S^-3/2`; the
   true-flow `28/sqrt(mt)` is larger. The constants `C_s`, `C_L`, `S_0` must be re-taken from TC.
   Fixed here (§3).
2. **Tidal H1/H2 and averaging H3 are still `sorry`.** They are the sole analytic inputs of DR and
   the sharp spin bounds; no non-H leaf discharges them. They overlap the `note_87_section_2_tidal_bounds`
   and `kepler_zero_mean_primitive_bound` sorries of `…-sharp-drift-constants`.
3. **The compact-phase floor (i-c) is not an S1 statement.** `b4-s1-excursions-fresh-common-margin`
   §5 shows it is exactly the S2 input; S1 controls only the excursions, not the encounters between
   them.
4. **The grazing band is only reduced, never closed.** `…-grazing-complete-triage` (status **reduced**)
   hands branch (IV) to (M) and (c3); `…-tangency-open-barrier` rules out open certificates. No
   rational start of `T_d` is decided.
5. **The endpoint hand-over needs TAIL**, which is derived only for the Kepler arc and reduced to the
   true-arc sorry (`…-final-tail-p-interface` §6).
6. **No assembly program exists.** `B-NONH-AUDIT.md` §11 closing: the largest unowned obligation is
   the missing assembly layer joining the leaves into `general_theorem.chem.py`. This leaf assembles
   the S1 excursion sub-tree only.
7. **Stale invariants in the H interface.** Items 6 (H21) and 7 (Herman) of `CORE-c1-drift` are H
   obligations; this leaf states the exact S1↔H interface (none: S1 is outside the polar band; every
   positive instance is inside H and not shown to be in M1) but leaves them to the H fleet.
8. **`STATUS.md` integration claims are corrected or refuted** (`B-NONH-AUDIT.md` §11 refutations);
   the leaves, not the status headers, are the source.

## 10. What is not claimed

- No node closes. `S = S1 + S2` is open (§9 items 3, 6). `D` is open.
- No rational start is decided: the degenerate case `J = 0` is decided only when a rational start of
  kind P is exhibited (P2/P3, `CORE-c3-p2.md`).
- No uniform margin over all trips (M1); the per-trip loss is not summable (§7).
- Nothing here uses subtree H; the interface is stated, not crossed.
- No proof rule was added to chemlean and none was weakened.
