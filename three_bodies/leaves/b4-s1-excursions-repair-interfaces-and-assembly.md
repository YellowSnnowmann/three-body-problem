# b4-s1-excursions-repair-interfaces-and-assembly

Group `s1-excursions`, node S1 of [`LEAF_B.md`](../../../LEAF_B.md). This is the integration leaf:
it **repairs the six S1/S2/L4/K1/F/P interfaces** of the assigned lemma (each made exact) and
**assembles the S1 parent theorem**, by composing the existing S1 leaves and naming the single
external obligation each interface leaves. Residuals covered: **s1-excursions-r1** (parent S1),
**-r10** (the P2/P3 equality interface), **-r24** (the inbound crossing and the per-trip losses),
**-r31** (B3 admission history), **-r32** (L4 pair identity), **-r33** (K1 per-trip loss),
**-r14** (the grazing band).

Program: [b4-s1-excursions-repair-interfaces-and-assembly.chem.py](b4-s1-excursions-repair-interfaces-and-assembly.chem.py)
(`uv run chemlean`: 56 theorems, no false claim; `--sorries` lists **8** named steps; `ruff` clean).

## Status

**Proved-conditional (integration leaf). `strict_closed = false`.** Six interface statements are
proved as **implications** on their scalar cores (machine-checked), each with its open input named.
The S1 parent theorem is the composition. It is **not** a closure: the analytic input **DR** and
the S2 conclusion are named `sorry`s, the grazing band is open, and H enters only as a hypothesis.
`S = S1 + S2` stays open.

**This supersedes the earlier `reduced` version of this leaf** and corrects four of its pieces
(sections (i), (ii), (iii), (iv) below): the earlier "fresh margin carries no trip index" was too
weak, the L4 deferral was asserted rather than obstructed, the K1 "no law" test was vacuous, and
the spin identity in Theorem F ignored its slack term. Each is now a machine-checked statement;
none changes the residual set.

## Setting and notation

`G = 1`. Pair `(i, j)`, far body `k`. `kappa = m_i + m_j`, `M0 = m_i + m_j + m_k`. `q = x_j - x_i`,
`u = q'`, `r = |q|`, `Y = x_k - (pair centre)`, `R = |Y|`, `N = Y/R`. Pair osculating elements
`eps = |u|^2/2 - kappa/r`, `a = -kappa/(2 eps)`, eccentricity `e`, `p = a(1-e)`, `Q = a(1+e)`,
spin `s = q x u`, and the launch margin

    J = |s|^2 - 2 kappa d + kappa d^2 / a = (kappa/a)(p - d)(Q - d).

A **launch** is an outward crossing `R = S`, `R' >= 0`; a **re-entry** is an inward crossing
`R = S`, `R' < 0`; a **compact phase** is a maximal interval with `R <= S`; an **excursion** runs
from a launch to the first re-entry. `d > 0` is the hit floor. The section is `S`.

## (ii) L4: the re-entry box, three-way routing, and the pair-identity deferral

Proved on the scalar core (`the_l4_interface`):

* **Box test.** For a pair, each coordinate difference lies in `[lo, hi] = [a_low - b_high, a_high -
  b_low]` (`difference_interval_holds`); its square in `[lo^2, hi^2]`, `[hi^2, lo^2]` or
  `[0, max]` by the sign of the difference (`square_interval_*`, all three proved); the sum over
  coordinates is bounded termwise (`sum_interval_holds`). The result is `L_p <= r_p^2 <= U_p`, **no
  square root**.
* **Sound** (`certificate_is_sound`): output `p` with `mu_p = min_o L_o - U_p > 0` gives
  `r_p^2 + mu_p <= r_o^2`, so `r_p < r_o`. **A tie is never certified** (`a_tie_is_never_certified`).
* **Three-way routing** `M1 / M2 / undecided`: **M1** certifies the launch pair `L` strictly nearest
  with margin `m`; **M2** certifies `L` not nearest (`U_o < L_L` for some other pair `o`);
  **undecided** otherwise. The outcomes **partition every box** and **split all nine sign patterns
  of the true gaps, including exact ties** (`the_routing_outcomes_partition_every_box`). A
  launch-pair tie is the only case `route` fails for every box
  (`route_is_undecided_at_a_launch_pair_tie`).

**The deferral is now a proved obstruction, not an assertion.** Two machine-checked facts:

1. **The box does not determine the pair** (`the_inbound_box_does_not_determine_the_nearest_pair`):
   the one box with each squared gap in `[1, 4]` contains the state `(1, 4, 4)` with `ab` strictly
   nearest and the state `(4, 1, 1)` with `ac` (and `bc`) strictly nearest. Both obey the same six
   interval ends, so **no function of the box ends gives the nearest pair**. The routing verdict
   reads only those ends (`the_routing_verdict_reads_only_the_box`), hence not the pair either.
2. **The undecided case is realised by a rational start**
   (`a_rational_tie_re_entry_start_is_realised`), the exact arithmetic of `r2-g4-ledger-L4` §6:
   masses `1, 1, 1`, `a = (-8, 0)`, `a' = (-2/5, -1/150)`, `b = (8, 0)`, `b' = (2/5, -1/150)`,
   `c = (0, 15)`, `c' = (0, 1/75)`. Then `r_ab^2 = 256 < 289 = r_ca^2 = r_cb^2` (margin 33),
   `R = 15`, `R' = 1/50 >= 0` (an outward launch), and `E = -10207/510000 < 0`. At the re-entry
   `r > 19`, so `3 r^2 > 4 S^2 = 900` and the two equal far gaps are the two smallest: the box is
   **undecided at every width**.

So the inbound instant alone need not give the nearest pair, and the next launch is a **later**
instant after the compact phase. **Pair identity is deferred to S2** (`s2_next_launch_and_pair_identity`).
The orbit-reaches-a-tie step is the source's hand comparison plus one validated `reaches` run
(join J6, read); only its arithmetic is checked here.

## (i) S2 interface: the inbound crossing is not a launch, and the losses are not summed

**The inbound crossing is not a launch** (`the_inbound_crossing_is_not_a_launch`): an admitted
launch needs `R' >= 0`, the re-entry has `R' <= -rho < 0`. So S2 must carry the re-entry box through
the compact phase to the **next outward crossing** (the exact separation of `r2-g4-ledger-L4` §1).

**Two corrections about the per-trip losses.** Each trip loses order `S^(-3/2)` (section (iii)).

* **A carried margin fails in finite time** (`carried_margin_hits_zero_in_finite_time`): if
  `j_{n+1} <= j_n - L` with `L > 0` then `j_n <= j_1 - (n-1)L`, and at `N = 1 + j_1/L` trips the
  margin is `<= 0`. This is **stronger** than the older "the sum diverges"
  (`per_trip_absolute_losses_diverge`): a fixed section fails after finitely many trips, no
  divergent series needed. It is the `r2-g1-drift-uniform-S-star` §4a fact.
* **A fresh margin needs a uniform floor** (`fresh_margins_without_a_uniform_floor_have_infimum_zero`):
  margins produced fresh at every launch, `j_n = 1/n > 0`, have `inf_n j_n = 0` — for every
  candidate common lower bound `m > 0` there is a trip with `j_n < m`. So **freshness alone does
  not make a common margin survive infinitely many trips**; it reduces to a **uniform lower bound**
  (bounded diameter plus a strict gap floor), which is exactly the S2/c5 compact floor. This
  corrects the earlier leaf, which implied freshness "disposes of" the sum: it moves the open
  input, it does not remove it (`b4-s1-excursions-fresh-common-margin` §2, §7; `CORE-c1-drift`
  §4.1).

**S2's exact hand-back** (the two `sorry`s `s2_next_launch_and_pair_identity`,
`s2_compact_window_floor`): at the next outward crossing (1) the named pair is nearest, (2) its
Jacobi variables are the s2 change-map image of the re-entry variables, (3) the launch satisfies
the admission rows; and every gap on the compact phase and `[t_L, t_L + T*]` is `>= d`. It is node
S2 (the c5 fleet, `CORE-c5-s2tail`) plus the H-jump hypothesis of `s2-transversal-exit-section`.

## (iii) K1: the per-trip margin loss on the true flow

Proved-conditional (`the_k1_interface`), constants re-checked as arithmetic:

* `|I - I'| <= 2 DI(rho) = O(rho^-3)` with constant `256 + 2048 = 2304`
  (`energy_drift_constant_adds_up`); `|A - A'| <= 2 De(rho) = O(rho^-3/2)` with constant
  `4*8*8*(16/3) = 4096/3` (`eccentricity_drift_constant_adds_up`).
* Margin loss `Loss = 2 s_max ds + kappa d^2 da/a_lo^2` with `ds = O(S^(-3/2))`, `da = O(S^(-3))`:
  `Loss <= (2 s_max C_s + kappa d^2 C_a/a_lo^2) S^(-3/2)` (`the_margin_loss_scales_like_S_three_halves`);
  **the spin term (order 3/2) governs**.
* **The sharp spin loss carries no turn radius** (`the_sharp_spin_loss_carries_no_turn_radius`):
  `Loss >= 1/(K T)` with `T = S^(3/2)`, `K = 4 sqrt(2 Gamma)`, for **every** `B >= 2 S`; the bound
  names no `B`.
* **No `O(B^-q)` law, corrected** (`no_apocentre_power_law_for_the_margin`): from `Loss >= c'/T`
  and a purported `Loss <= C/B^q` (`C > 0`, `q > 0`) one gets `c' B^q <= C T`, i.e.
  `B <= (C T/c')^(1/q)` — a **finite** bound. So no `O(B^-q)` law holds uniformly as `B -> infinity`.
  (The earlier leaf proved only the vacuous `1/S >= 1/B`.) The K1-sharp lower bound itself consumes
  lemma AV (the named `sorry` `k1_sharp_attainment_av_lemma`), and K1-zero (`m1o-reentry`
  Theorem B, `b4-s1-excursions-k1-true-loss` §4, read) gives an admitted excursion with exactly
  zero net drift, refuting every positive per-trip lower bound.

## (iv) Theorem F: admission is the launch state/data plus one history quantity

Proved-conditional (`the_theorem_F_interface`):

* **Test 2** `2 |eps_bar| d <= kappa` puts `d` at or below the turning point of `g`
  (`test_two_puts_d_below_the_turning_point`), where `g` is increasing
  (`the_test_curve_is_monotone_up_to_d`), in fact **strictly** dominant below `d` under the strict
  test 2 (`the_test_curve_is_strictly_dominated_below_d`).
* **The true spin identity** `|s|^2 + (q.u)^2 = 2 eps r^2 + 2 kappa r`
  (`spin_identity_forbids_the_slack_below_d`): with `(q.u)^2 >= 0`, `eps <= eps_bar < 0`,
  `0 <= r <= d` and test 2, one gets `|s|^2 <= g(r) <= g(d)`, so `r <= d` contradicts test 3
  `|s|^2 > g(d)`: **`r > d`** (`the_pair_is_pressed_above_d`). This **corrects** the earlier leaf,
  which assumed `|s|^2 = 2 eps r^2 + 2 kappa r` and dropped the `(q.u)^2` slack.
* **Clearance** `d_adm = (1 - theta) d`, `0 < theta < 1`: `0 < d_adm < d`
  (`admission_gap_shrinks_by_theta`). S2 supplies the gap floor on `[compact phase] + [t_L, t_L + T*]`
  (`s2_compact_window_floor`); Theorem F turns it into admission at clearance `d_adm`.
* **The state-only form is refuted** (`a_radial_pair_fails_the_spin_slack`): masses `1`, pair at
  distance `1` at rest, far body at `S = 2000` on the line. Then `kappa = 2`, `d = 1/4`,
  `eps_bar = -2`, `h_0 = 0 < g(d) = 3/4`, and test 3 fails. So admission **is not** a function of
  the launch state alone; the one history quantity is the bounded-window floor (B3 §6.7-8).

## (v) The final escape at `J_infinity = 0`: the handoff to P2/P3

Proved (`the_p2_p3_interface`): the exact factorisation `J a = kappa (p - d)(Q - d)`
(`J_factorisation`) with `Q > d` shows **`J = 0` iff `p = d`** (`J_zero_gives_pericentre_at_floor`):
the limiting osculating periapse sits exactly on the floor. At `J = 0` the gap `J/(2 kappa)` is
exactly `0`, **never positive** (`equality_case_has_no_strict_margin`), so S1's strict-margin
argument (`j_l > Loss` gives `r - d >= (j_l - Loss)/(2 kappa) > 0`, `final_leg_positive_clearance`)
**cannot** cover it. The exact handoff is to note 16's critical radial speed: **P2** certifies the
departure (radial speed equals the critical value, an exact equality), **P3** certifies the floor on
the whole tail including equality at the limiting periapse (`p2_p3_equal_periapse`).

## (vi) The S1 parent assembly

**The theorem** (`s1_parent_assembly`, `the_s1_excursion_floor`). For an admitted exterior launch at
`R = S`, `R' >= 0`, with data `(kappa, a_lo, a_hi, eta, h_max)`, margin `J(t0) >= j_l`, and
`S >= S_0` (the DR constant), DR degrades `J` by `Loss <= C_L S^(-3/2) < j_l`, so: every pair gap is
`>= d` on the whole excursion, the far gaps clear `d` (`S >= 2 a_hi + d`, `far_gaps_clear_d`), the
pair stays nearest (`S >= 4 a_hi`, `the_pair_stays_nearest`), the elements persist, and at re-entry
(`R = S`, `R' < 0`) the margin is admitted **afresh**. For the final leg (`t1 = infinity`) the same
holds with the tail integral, and the `J_infinity = 0` equality passes to P2/P3 (section (v)). The
composition is `s1-tidal -> s1-spin/H3 -> DR -> s1-compact`, with the vector/integral content read
from the cited leaves (join J-ISO for the isosceles class).

**Over the decidable isosceles class** (`the_isosceles_assembly`): the tie criterion is exact
(`isosceles_tie_is_below_the_third_gap_iff`: the two equal gaps are the two smallest iff
`R^2 <= 3 r^2/4`, by the identity `rho^2 - r^2 = R^2 - 3 r^2/4`), and the pair spin is conserved, so
`q_p > varpi^2` whenever `varpi^2 > d`, giving the **exact** margin
`J >= (kappa/a_hi)(varpi^2 - d)^2 = j_* > 0` (`isosceles_exact_J_margin`). This is the class on
which the parent is unconditional up to DR.

**The one-history admission.** Every admission row is `DATA`, `LOCAL` (launch state and choice of
`S`), `B1`, `B2` (the turn margin), or `FLOOR` (the bounded-window gap floor). Exactly the Case I /
boundary axis row, the spin row and the compact-phase row are `FLOOR`; they need **one** thing — the
gap floor on the compact phase and `[t_L, t_L + T*]`. So **S2 must supply one quantity**, and no
switch-time quantity enters (`c5-s2tail-B3` §6-8, read).

**`S = S1 + S2` remains open.** S2 must deliver a uniform `j_*` (equivalently the window floor that
the fresh margin needs), a uniform interval `[a_lo, a_hi]`, and the floor at **every** re-entry.
Until then, and while DR is a named `sorry`, the parent is `proved-conditional`, not closed.

## Residual coverage

| Residual | Interface | Where it stands here |
| --- | --- | --- |
| r1 (parent S1) | §(vi) | assembled as a proven implication; conditional on DR + S2 + H |
| r10 (P2/P3 equality) | §(v) | interface exact; equality case left to P2/P3 (`sorry`) |
| r24 (inbound crossing, per-trip losses) | §(i) | not-a-launch proved; carried margin fails in finite time; fresh margin needs a uniform floor |
| r31 (B3 admission history) | §(iv) | Theorem F composed; window floor is the one history quantity (`sorry`) |
| r32 (L4 pair identity) | §(ii) | box + routing proved; deferral now a machine-checked obstruction |
| r33 (K1 per-trip loss) | §(iii) | loss order and no-`O(B^-q)` proved; AV sharpness a `sorry` |
| r14 (grazing band) | §(i)/(vi) | no open certificate; hands to M (named `sorry`) |

## Sources, with read status

| Source | Status |
| --- | --- |
| `LEAF_B.md` (S1, S2 rows), `CONTINUE.md`, `B-NONH-AUDIT.md` §3, `leaves/ROUND2.md` (S1 lines, "What remains") | **read** |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | **read in full** (box, routing, ties, §1 separation, §6 exact start) |
| `r2-g4-ledger-K1-per-trip-margin-loss-true-flow.md` | **read in full** (constants, the sharp `S^(-3/2)`, no `O(R_n^-q)` law) |
| `b4-s1-excursions-fresh-common-margin.md` | **read in full** (§2, §7: the fresh-margin mechanism and its caveat) |
| `b4-s1-excursions-parent-assembly.md` and its `.chem.py` | **read in full** (the parallel S1 assembly) |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md` | **read** §6.7-8 and the row table; the exact radial state of §7 |
| `CORE-c1-drift.md`, `CORE-c5-s2tail.md` | **read** heads/§1 and `CORE-c1-drift` §1-2 |
| `b4-s1-excursions-repair-dr-uniform.md` | **read** head (§status, joins J1-J6) |
| `leaves/README.md` (S1/S2 rows) | **read** the S1/S2 lines only |
| `b4-s1-excursions-l4-pair-interface.md`, `-k1-true-loss.md`, `-window-admission.md`, `-final-tail-p-interface.md`, `m1o-reentry-same-pair-gap-floor.md`, `s1-escape-and-return-endpoint-hypotheses.md` | **not read here**; the prior version of this leaf read them. Their content enters only through a named `sorry`, a source marked read above, or the residual index. |
| `leaves/ROUND2.md` in full, `notes/16, 87, 89, 105, 107, 108, 109` | **not read here**; quoted only. Nothing here rests on their wording. |
| outside papers | **none**. No web search. No float run. |

## Joins no program checks

1. **J-set.** Newton in Jacobi variables `q'' = -kappa q/r^3 + T`, `Y'' + M0 N/R^2 = U`; the Jacobi
   gaps `x3 - x1 = Y + l1 q`, `x3 - x2 = Y - l2 q` (`s1-tidal` §1).
2. **J-kepler.** The position lies on its osculating ellipse: `r >= p`, `r <= Q`, `|s|^2 = kappa a(1-e^2)`.
   Textbook; not looked up.
3. **J-vec.** `Y.q >= -R r`, so `|Y + c q| >= R - c r` for `0 <= c < 1` (reverse triangle).
4. **J-int.** The clock integrals `int R^-3 dt <= c_S S^(-3/2)` and `int_t^inf dt/R^3 <= c_J R^(-3/2)`.
5. **J-ode.** The first-failure (continuation) argument and the DR constants.
6. **J-tie.** The `S = 15` rational tie start and its re-entry window (`r2-g4-ledger-L4` §5-6, by
   hand comparison plus one validated `reaches` run). Read, not re-proved here.
7. **J-ISO.** The isosceles mirror-field tangency gives invariance; the pair spin equals the total
   angular momentum there.
8. **J-instantiation.** chemlean does not link the unknowns of different theorems; the assembly
   calls each part with the physical quantities, by reading.

## Program and exact results

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-repair-interfaces-and-assembly.chem.py
```

    b4-s1-excursions-repair-interfaces-and-assembly: S1 assembled; eight open inputs named
    three_bodies/leaves/b4-s1-excursions-repair-interfaces-and-assembly.chem.py:
      not finished (56 theorems; resting 13 on sorry, 41 on assumptions)

(The program holds; no false theorem or assertion.)

`uv run chemlean --sorries ...` lists **8** named steps (13 theorems rest on a `sorry`: the 8 plus
the 5 assembly theorems that use them):

1. `s1_tidal_bounds_and_taylor_remainder` (r8);
2. `dr_one_excursion_uniform_in_B` (r2-r7; DR);
3. `k1_sharp_attainment_av_lemma` (r33; lemma AV);
4. `s2_next_launch_and_pair_identity` (r32/r24; the S2 conclusion);
5. `s2_compact_window_floor` (r31; Theorem F's window);
6. `p2_p3_equal_periapse` (r10; node P);
7. `grazing_tangency_decision` (r14; the band);
8. `diameter_bound_H` (H, as a hypothesis).

`uv run ruff check` and `ruff format --check` pass. No float is used; every example is an exact
rational. `--sorries` on `general_theorem.chem.py` was **not** run: no file there changed, and the
full suite belongs to the final judge.

## What is shown and what is left

**Shown** (machine-checked scalar core, up to the joins above): the L4 box test, its three-way
tie-aware routing, and the two obstructions that force the pair-identity deferral (one box carries
two nearest pairs; the exact rational tie re-entry); the not-a-launch fact, the finite-time failure
of a carried margin, and the uniform-floor obstruction to a fresh one; the K1 constants, the
`S`-not-`B` law, and the two-sided incompatibility that rules out every `O(B^-q)` law; Theorem F's
strict spin chain with the true identity, its clearance, and the state-only refutation; the
`J = 0 <=> p = d` handoff; the isosceles tie criterion and exact margin; and the S1 parent as the
composition.

**Left, as strictly smaller statements.** (1) **DR** uniform in `B` (r2-r7) and the tidal/Taylor
source (r8); (2) **S2**: the next-launch pair identity and the bounded-window floor (r32, r31, r24)
— the c5 fleet; (3) the **P2/P3** equality (r10); (4) the **grazing band** has no open certificate
(r14); (5) **H** as a hypothesis for the M1 common margin. None is closed here. Under the strict
rule (no `sorry`, no read-only join, no open reduction, every leaf second-checked) this leaf is
**not** closure: it is the repaired interface and the assembled reduction.
