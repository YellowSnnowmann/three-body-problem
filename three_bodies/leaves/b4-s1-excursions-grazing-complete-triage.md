# b4-s1-excursions-grazing-complete-triage: a complete triage of the S1 grazing band

Serves node S1 of `LEAF_B.md`, residual `s1-excursions-r11` (the grazing launch band outside the
spin margin) of `B-NONH-AUDIT.md` section 3. Program:
`b4-s1-excursions-grazing-complete-triage.chem.py`.

**Status: reduced, with the triage proved.** The blanket `sorry`
`grazing_launch_band_outside_the_spin_margin`, of
`s1-compact-launch-set-interval-validation.md` section 5, asked for one thing: a complete decision of
the launches that fail the S1 compact test. This file replaces it by an **exhaustive trichotomy** and
proves that the cover is complete and that two of the three branches are genuine certificates. The
third branch is shown to be **genuinely nonempty** (the order regress) and is mapped **exactly** to
the exact-tangency / P2-P3 equality interface. So the band sorry becomes two named interfaces and
nothing else:

- **(M)** the uniform launch margin that node M/S2 supplies (`|s0|^2 - g0(d) >= m > 0`,
  `eps0 <= -e < 0`) — the route 1 already written in the compact leaf section 5;
- **(c3)** the exact equality `min_t J = 0` — core problem c3 (`CORE-c3-p2.md`), open.

The strict branches (clear and hit) are discharged here as sound certificates. `undecided` is not
accepted as closure: at every finite order the third branch is nonempty, and it is not empty in the
limit either (it is the tangent set). This is **not** strict closure: the equality branch is an open
reduction, and the triage rests on two named analytic inputs.

## 0. Joins by reading, and sources

Sources, with what was actually read:

| Source | Read status | Used for |
| --- | --- | --- |
| `s1-compact-launch-set-interval-validation.md` | **read in full** | the launch test (section 2), the sorry and its two exits (section 5) |
| `s1-degenerate-torque-and-high-eccentricity.md` | **read in full** | the order regress (section 2), the three-valued verdict (section 5) |
| `b4-s1-excursions-next-order-and-regress.chem.py` | **read in full** | the `B_k` layer, the parity, the regress arithmetic |
| `b4-s1-excursions-sharp-drift-constants.md` | **read in full** | H3 and Corollary C, the sharp `S^(-3/2)` exponent |
| `b4-s1-excursions-window-admission.md` | **read in full** | the margin route (Theorem F), the one-window input |
| `b4-s1-excursions-failure-set.md` | **read in full** | UM/UM', O/P/T_d, the strict floor vs the turn margin |
| `b4-s1-excursions-parent-assembly.chem.py` | **read in full** | `grazing_trichotomy`, `band_has_no_strict_margin`, the J factorisation |
| `b4-s1-excursions-final-tail-p-interface.md` | **read in full** | the P2/P3 interface; `J_infinity = 0` iff `p_infinity = d` |
| `s1-far-gaps-and-pair-identity.md` | **read**: statement and section (b) | the corrected `d <= a` pair identity, the J factorisation |
| `CORE-c3-p2.md` | **read**: sections 1, 2, 4 | the equality is open; no interval test certifies it; no rational start decided |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `B-NONH-AUDIT.md` section 3 | **read** | the node, the status words, the residual index |
| `notes/87`, `notes/18`, `notes/16` | **quoted only, not read** | the constants of the next-order expansion; nothing here rests on them |
| GMPS, Chazy, McGehee | **not read** | not used |

Joins that no program checks (each is used at exactly the place named):

1. **J-next.** `J(w) = B_k(w) + e_k(w)` on the admitted set, with `|e_k(w)| <= C_k S^{-(k+1)/2}` and
   `B_k` explicit in the launch data through order `k`. This is note 87 sections 2-4 kept one order
   (the octupole, the `w^2` bending of `N`, the `1/R` and `1/Lambda` corrections, the averaging
   remainder), re-derived in `b4-s1-excursions-next-order-and-regress` and
   `b4-s1-excursions-sharp-drift-constants`. Hand input, not read from note 87 here. Program sorry
   `the_next_order_expansion_with_a_uniform_remainder`.
2. **J-conv.** The expansion converges on the admitted set: `C_k S^{-(k+1)/2} -> 0` as `k -> inf`.
   This is convergence, not merely asymptotic decay; it is the one place the triage uses more than
   finitely many orders. Program sorry `the_expansion_converges_on_the_admitted_set`.
3. **J-flow.** The flow is continuous and `J`, `g` are continuous on the phase space with `g > 0`, so
   a strict sign of `min_t J` is a strict floor / breach. This is the flow continuity J4 of
   `s1-degenerate-torque-and-high-eccentricity` section 2. Program sorry
   `the_flow_sign_is_continuous`.
4. **J-margin.** Node M/S2 supplies the uniform margin `m > 0`, `e > 0` on the launches it produces,
   independent of the trip index (M1 / ledger K). Consumed, not proved. Program sorry
   `the_margin_is_supplied_by_node_M`.
5. **J-limit.** The intersection over `k` of the undecided bands `{|x| <= c_k}` equals the tangent
   set `{min_t J = 0}`. The step "`|x| < eps` for every `eps > 0` implies `x = 0`" is order
   completeness. Program sorry `the_limit_of_the_undecided_bands_is_the_tangency_set`.
6. **J-pair.** The factorisation `J = (kappa/a)(p - d)(Q - d)` and the `d <= a` sign rule, from
   `s1-far-gaps-and-pair-identity` (the corrected branch). Scalar algebra checked in the program.

## 1. The launch test and the failing set

Fix the exact data, `G`, `d`, and a section `S >= S1`. With `M = m1 + m2`, `kappa = G M`, and the
quantities `rho, rho0, vm, jm` of `fact_what_is_left`, let `v* = sqrt(3K/S)`, and

    Delta_s   = 12 G m3 rho^2 v* / (K S),     Delta_eps = 12 G m3 rho vm v* / (K S),
    eps_bar   = eps0 + Delta_eps,             g(r)      = 2 kappa r + 2 eps_bar r^2.

These are the two drifts and the test curve of `s1-compact-launch-set-interval-validation.md`
section 2. The launch test has three parts at the section `S`:

- **T1 (local).** `E < 0`, every gap `>= d`, `r12 <= 2 rho0`, `R = S >= S1`, `R' >= 0`.
- **T2 (bound).** `eps_bar < 0` and `2 |eps_bar| d <= kappa`.
- **T3 (spin).** `|s0| > Delta_s` and `(|s0| - Delta_s)^2 > g(d)`.

A launch is **admitted** if T1, T2, T3 all hold; the one-trip theorem then keeps every gap `>= d`
on the whole excursion. The **compact test** is T2 together with T3. The **failing set** is

    G = { launches : T1 holds and (T2 or T3 fails) }.

`G` is exactly the grazing band. The two drifts fall like `S^(-3/2)`: `Delta_s^2 S^3 K = 432 (G m3)^2
rho^4` and `Delta_eps` the same way (compact leaf section 2; sharp exponent in
`b4-s1-excursions-sharp-drift-constants` section 9).

## 2. The three branches

Write `J = |s|^2 - kappa d(2 - d/a)` for the flow value and `J_0 = |s0|^2 - g_0(d)`,
`g_0(r) = 2 kappa r + 2 eps0 r^2`, for the launch value. Fix an order `k`, let `B_k` be the order-`k`
expansion of `J` (J-next) and `min_w B_k = x` the next-order minimum. Put

    c = C_k S^{-(k+1)/2} > 0.

The three branches are defined by the sign of `x` against `c`:

- **(I) margin.** `J_0 >= m > 0` and `eps0 <= -e < 0` for the node-M margins. Admitted, hence not
  in `G` (route 1 of the compact leaf section 5).
- **(II) strict clear.** `x > c`. The flow value is strictly positive (section 4).
- **(III) strict hit.** `x < -c`. The flow value is strictly negative at the minimiser (section 5).
- **(IV) undecided.** `|x| <= c`. The sign is not decided at order `k`; the band narrows and maps to
  the tangent set (section 6).

**Theorem (triage).** For every launch in `G`, exactly one of (II), (III), (IV) holds at each order
`k`, and the three cover `G`; branch (I) is the complement. Hence `G` is covered by (I) to (IV), with
no case discarded and no branch empty.

## 3. The trichotomy is exhaustive and disjoint (program, no sorry)

`the_triage_is_exhaustive`: for `x` real and `c > 0`, `x > c` or `x < -c` or `|x| <= c`. This holds
for every real, by the total order. `the_triage_branches_are_pairwise_disjoint`: no two of the three
hold at once. So the three form a partition of the real line, and the classification is a function of
`x`. This exhaustiveness is elementary and is not a dynamical statement; the content of the triage is
the **soundness** of branches (II) and (III) and the **emptiness question** for branch (IV), below.

## 4. Branch II, strict clear, is a sound certificate (program)

`a_strict_clear_forces_the_flow_positive`: `min_w B_k = mB > r` and `J >= mB - r` give `J > 0`,
where `r = C_k S^{-(k+1)/2}` is the uniform remainder (J-next). `a_positive_J_puts_the_pair_above_the_
floor`: `J = (kappa/a)(p - d)(Q - d) > 0` with `Q - d >= 0` gives `p - d > 0`, so on the leg
`r >= p > d`. That is the S1 floor output, reached with no integration and no sum over trips.
`the_strict_clear_gives_the_one_trip_floor` assembles the two chains into one statement. So a strict
clear at any order is a genuine, order-`k`, uniform certificate of the floor: branch (II) is
discharged.

## 5. Branch III, strict hit, is a sound certificate (program)

`a_strict_hit_forces_the_flow_negative`: `min_w B_k = mB < -r` and `min_t J <= mB + r` give
`min_t J < 0`. `a_negative_flow_value_is_a_breach`: `min_t J < 0` with the factorisation gives
`p - d < 0`, i.e. the osculating pericentre is inside the floor, a genuine breach somewhere on the
excursion. So a strict hit at any order is a genuine `hit` certificate: branch (III) is discharged.
By J-flow the breach is inherited by the true flow on a neighbourhood.

## 6. Branch IV, undecided, is nonempty and is the tangency (program + J-limit)

**Nonempty at every finite order (the regress).** `the_band_is_nonempty_on_a_rational_instance`: on
the exact instance `kappa = 1`, `|s0|^2 = 0`, `a0 = 1`, the function `f_k(d) = d^2 - 2d + m_k` is
strictly decreasing on `d < 1` (`f_k' = -2(1-d) < 0`); with `m_k = 1/2` and `eps = 1/100` the band
`{|f_k| <= eps}` contains `d = 3/10`, while `f_k` straddles zero across `[1/10, 9/10]`.
`the_band_does_not_shrink_to_empty_under_the_regress`: the next term shifts the `d`-independent
radial part `m_k -> m_{k+1}` but leaves the strictly decreasing `J_0(d) = d^2 - 2d` part fixed, so the
crossing and the band persist at every order. This is the regress of
`s1-degenerate-torque-and-high-eccentricity` section 2, exact and elementary. **So branch (IV) is
never empty**: there is no finite order `k` that closes the band, and `undecided` cannot be discarded.

**Narrowing.** `the_undecided_band_narrows_geometrically`: `c_{k+1} = y c_k` with `0 < y = S^{-1/2}
< 1` gives `c_{k+1} <= c_k`. The bands are nested and their widths shrink by the factor `y` each
order.

**Every strict value is decided at a finite order.** `a_strict_flow_value_is_decided_at_a_finite_
order`: if `min_t J = x0` with `x0 > 0`, then some order `k` has `r_k = C_k y^{k+1} < x0` (J-conv and
the Archimedean property), and the order-`k` test is strict, so the launch lies in branch (II) or
(III). **This is what makes the cover non-vacuous**: a launch escapes every finite order only if its
flow minimum is exactly zero.

**The leftover is exactly the tangent set.** `a_point_in_every_band_is_within_every_epsilon`: a point
in every band has `|x| <= c_k < eps` for every `eps > 0`, so `|x| = 0`. With J-limit, the
intersection over all orders of the undecided bands is the tangent set `{min_t J = 0}`. By J-flow
this is the set of launches whose flow touches the test curve tangentially — the exact-tangency
procedure, identified with the **P2/P3 equality interface** (`b4-s1-excursions-final-tail-p-interface`
section 5: `J_infinity = 0` iff `p_infinity = d`, the critical departure). Core problem c3
(`CORE-c3-p2.md`) records that this equality is decided iff a computable separation exists, that no
interval verifier can accept such a start, and that no rational start is decided either way. Branch
(IV) is therefore **handed to (c3)**, not closed here.

## 7. The margin route, branch I (program + J-margin)

`one_smallness_condition_makes_both_drifts_fall`: with `y = S^{-1/2}`, `Delta_s = C_s y^3` and
`Delta_eps = C_e y^3`, a single choice of `S` with `C_s y^3 < m` and `C_e y^3 < e` puts both drifts
below the node-M margins at once. `the_margin_route_shrinks_the_band_below_every_fixed_margin`: once
the margin `m > 0` holds, the drift band is below it for `y` small. The full closure — that T2 and T3
then hold at the clearance `d_adm = (1-theta) d` — is `b4-s1-excursions-window-admission.md`
section 6 (`a_small_deficit_at_d1_passes_the_spin_test_at_d_adm`), which this file cites and does not
redo. So a launch carrying the node-M margin is admitted for `S` large: it is not in `G`, which is
route 1 of the compact leaf section 5.

**One care point (from the compact leaf section 5).** `rho`, `vm` and `jm` do not depend on `S`, but
the launch state at the section `S` does. So the margin `m` must be stated at the section actually
used. This is why the margin route is an interface (M) on the set of launches M produces, not a free
choice of `S` for a fixed state.

## 8. The cover (program, `the_cover_after_the_limit`)

Every launch failing the compact test lies in exactly one of:

- **(I)** the margin branch — admitted, hence not in `G` (section 7);
- **(II)** strict clear — a genuine floor certificate (section 4);
- **(III)** strict hit — a genuine breach certificate (section 5);
- **(IV)** the exact tangency — handed to P2/P3 (section 6).

By the trichotomy (section 3) branches (II) to (IV) are exhaustive and disjoint on the strictly
nonzero part and the zero part; by section 6 a launch leaves (IV) at a finite order unless its flow
minimum is exactly zero; by the regress (IV) is not empty. So the cover is complete, no failing case
is discarded, and `undecided` is not treated as closure. The program proves the scalar content of
each branch and the exhaustiveness; the analytic inputs are the four named sorries (J-next, J-conv,
J-flow, J-limit) plus the consumed interface J-margin.

## 9. What is shown and what remains

**Shown (program):** the trichotomy and its disjointness; the strict-clear chain `x > r => J > 0 =>
p > d`; the strict-hit chain `x < -r => min J < 0 => p < d`; the single-smallness margin fall-off;
the rational nonemptiness of the band; the geometric narrowing; the finite decision of every strict
value; the squeeze to the tangent set.

**Named sorries (the analytic inputs):**

1. `the_limit_of_the_undecided_bands_is_the_tangency_set` — J-limit (order completeness + J-conv).
2. `the_next_order_expansion_with_a_uniform_remainder` — J-next (note 87 sections 2-4, one order).
3. `the_expansion_converges_on_the_admitted_set` — J-conv (convergence, not only asymptotics).
4. `the_flow_sign_is_continuous` — J-flow (continuity J4).
5. `the_margin_is_supplied_by_node_M` — J-margin (node M/S2, M1 / ledger K).

**Remains, as the two interfaces:**

- **(M)** the uniform margin of node M/S2 — an M1 / ledger-K obligation, consumed here.
- **(c3)** the exact equality `min_t J = 0` — core problem c3, open; no rational start decided.

**Corrections kept.** The band is a three-valued verdict (clear / hit / undecided), not a decision;
no finite order closes it (regress); `undecided` is a real, nonempty output; the strict floor is the
correct floor clause (`s1-excursions-failure-set`), and the turn margin alone does not decide the
band.

**Not claimed.** Nothing here decides a rational start; nothing closes S1, M, P2, P3 or c3; no float
run is used; nothing rests on note 87, which is quoted only through the leaves. J-conv is the honest
gap between an asymptotic expansion and a convergent one; if it fails, a launch undecided at every
order with `min J != 0` is possible, and branch (IV) would be larger than the tangent set.

## 10. Program and checks

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-grazing-complete-triage.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-grazing-complete-triage.chem.py
```

The first reports: `not finished (21 theorems; resting 5 on sorry, 14 on assumptions)` — the 14 on
assumptions rest only on their `given` hypotheses. `--sorries` lists exactly the five named above
(the four analytic inputs and J-limit). `--sorries` on `general_theorem.chem.py` was not run: no
file there changed. This file uses only chemlean; no proof rule was added, and none was weakened.

## Verdict

The `grazing_launch_band_outside_the_spin_margin` sorry is replaced by a **complete, proved
trichotomy**. Branches (II) clear and (III) hit are discharged as sound certificates with no
integration and no sum over trips. Branch (IV) undecided is proved nonempty at every finite order and
in the limit, and is mapped exactly to the tangent set `{min J = 0}` — the P2/P3 equality interface
(core c3). Branch (I) is the node-M margin. What remains is exactly (M) and (c3). Status **reduced**:
the cover is proved and the strict branches are done, but the equality branch is an open reduction,
so this is not strict closure.
