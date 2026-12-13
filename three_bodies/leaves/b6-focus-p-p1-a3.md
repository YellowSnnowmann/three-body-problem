# b6-focus-p-p1-a3. Child P1: a certified outward crossing at which P2 and P3 can be checked

Independent Sonnet attempt 3/3 for the exact child P1 of node P. Parent P: *recognize a final
zero-speed escape by a certified last outward leg, an exact critical-speed equality (or another
zero-speed-departure proof), and a full tail clearance.* Child P1: *produce an outward crossing
whose full past since launch is certified and at which P2 and P3 are checkable.* The assigned
residuals are the validated-prefix completeness and the effective-section / critical-shot
analysis: Picard inclusion, interval extension and Newton, Taylor remainder, exponential
domination, Gronwall/MVT transport, persistence, cone improvement, shot existence, spin floor.

Program: [the checks](b6-focus-p-p1-a3.chem.py)
(`uv run chemlean FILE` prints `ok (12 theorems; resting 12 on assumptions)`; `--sorries` lists
nothing; `ruff check` and `ruff format --check` are clean).

**Status: proved-conditional.** The child is proved from the sibling leaves and the note 15/16
hand estimates, plus two new elementary lemmas proved here. `strict_closed = false`, because the
named inputs below are not machine-checked and several of them cannot be, in the present language:

- **New (proved here). Lemma S, the stabilization of the far body.** On a class-P start
  (`E < 0`, NOHIT(d), size `S -> infinity`) there is a *fixed* pair `p` and a fixed body `k`
  with `r_p <= C := A_sum/(-E)` for all late times and `R_k -> infinity`. This is the step the
  earlier P1 leaves take as given (they fix `p` or `k` and assume the pair stays bounded); it is
  now derived from the class-P cell. It uses only energy, NOHIT and the triangle inequality.
- **New (proved here). Lemma X, an adaptive transversal crossing.** The procedure need not
  commit to a level `S0` in advance and then worry about a tangency. It certifies a time step on
  which `R_k' > 0`, above the effective section, and takes any rational level `L` in the open
  range of that step. The crossing is transversal by construction, so the interval-Newton
  isolation of the prefix applies.
- **Assembled from the siblings.** The past is certified by
  [a2](b4-p-parabolic-a2-validated-prefix-soundness.md) (soundness) and
  [a3](b4-p-parabolic-a3-prefix-completeness.md) (completeness); the effective section and its
  constants by [a4](b4-p-parabolic-a4-effective-section-constants.md),
  [a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) and
  [a6](b4-p-parabolic-a6-section-size-lower-bound.md). The crossing state is admissible by
  [a1](b4-p-parabolic-a1-hypothesis-a-from-h16.md) Lemma A (energy gives `r <= a`) and note 16
  section 6 (the spin floor).
- **The exact blockers** are listed in section 7: the completeness of the reals (not a chemlean
  rule), the interval/Taylor facts, the moving-coefficient Gronwall and vector-budget rules, the
  note 15/16 estimates (HS, HT, HU), the outward-rounding implementation, and the analyticity /
  transversality joins. None is a defect in the argument below; each is an input the siblings
  already name.

## Joins made by reading (no program checks these)

- **J1. Class P.** `S(t) = max(r12, r13, r23)`, and P is `liminf S = infinity`, i.e. for every
  `M` there is `T` with `S(t) > M` for all `t >= T`. This is the cell of
  [r2-g9-t3-chazy-partition](r2-g9-t3-chazy-partition.md) and
  [b4-x-integration-fix-poq-assembly](b4-x-integration-fix-poq-assembly.md) section 1,
  **read**; the identification of `S` is read, not checked here.
- **J2. Energy.** `E = T - U`, `T >= 0`, `U = sum_{i<j} A_ij/r_ij > 0` (`A_ij = m_i m_j`,
  `G = 1`). Conservation and the sign are the textbook energy law; the p3 leaf's J-B split is
  [b4-a-admission-p3-limit-clearance-total](b4-a-admission-p3-limit-clearance-total.md), **read
  in full**.
- **J3. NOHIT and compactness.** `NOHIT(d)` is `r_ij(t) > d` for all `t` and all pairs. On a
  compact time interval the continuous gaps attain their minimum, which is `> d`, so a rational
  margin `delta` exists on every finite past. Read from
  [p1-certified-prefix](p1-certified-prefix.md) sections 2 and 4.
- **J4. Determinism and analyticity.** The flow on the floor region `{r_ij > d}` is real
  analytic, because the field is analytic there and bounded away from collision. Determinism is
  textbook ODE uniqueness. Used for the critical point / critical value argument of Lemma X and
  for the identification of the tail with the shot of the crossing data.
- **J5. The prefix.** Soundness and completeness of `CERT` are
  [a2](b4-p-parabolic-a2-validated-prefix-soundness.md) and
  [a3](b4-p-parabolic-a3-prefix-completeness.md), **read in full**. Their named inputs are J1 to
  J7 of a2/a3; not re-derived here.
- **J6. The effective section.** The threshold `S0`, the compact family and the `B` constant are
  [a1](b4-p-parabolic-a1-hypothesis-a-from-h16.md), [a4](b4-p-parabolic-a4-effective-section-constants.md),
  [a5](b4-p-parabolic-a5-section-admissibility-and-critical-shot.md) and
  [a6](b4-p-parabolic-a6-section-size-lower-bound.md), **read in full**. Note 16 says of itself
  "It needs review"; section 7 records what that costs.
- **J7. Note 15 exterior bounds and note 16 critical speed.** `r <= a`,
  `-2K/R^2 <= R'' <= -K/(2R^2)`, `|Y x V| <= H`, the compact family, the uniform spin floor, and
  the existence and uniqueness of `v*`. Notes [15](../notes/15-b-excursion.md) and
  [16](../notes/16-b-radial-graph.md) are **read in full** by me; their vector and compactness
  steps are hand proofs, not checked here.
- **J8. The MVT / IVT / Picard base.** A single fact, the completeness of the reals, derives
  IVT, MVT and Banach in [a2](b4-p-parabolic-a2-validated-prefix-soundness.md) section 7; the
  derivation is a hand proof.
- **J9. Outward rounding.** An implementation must compute with outward rounding or exact
  rationals. That any code does so is not checked by a program here.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `LEAF_B.md` rows P and P1 to P3 | **read** (these rows) |
| `B-NONH-AUDIT.md` section 8, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | **not read directly**; the residual labels are quoted from a2 to a6 |
| `b4-x-integration-p-node.md`, `b4-x-integration-fix-poq-assembly.md` | read in full |
| `b4-a-admission-p2-separation-certificate.md`, `b4-a-admission-p3-limit-clearance-total.md` | read in full |
| `p1-certified-prefix.md`, `p1-effective-section.md` | read in full |
| `p1-zero-speed-iff-gap-zero.md` | **not read directly**; used only through a1's statement |
| `b4-p-parabolic-a1` to `a6`: markdown | read in full |
| `b4-p-parabolic-a1.chem.py`, `a5.chem.py` | read (the scalar fragments used in section 4) |
| `r2-g10-textbook-validated-enclosure-width.md` | read in full |
| notes `15-b-excursion.md`, `16-b-radial-graph.md` | read in full |
| `r2-g10-textbook-interval-newton-crossing.md`, `r2-g10-textbook-taylor-remainder-force.md` | **not read directly**; used through a2/a3's statements |
| Moore, Lohner, Neumaier, Banach, Picard-Lindelof, Kustaanheimo-Stiefel, Levi-Civita, Guardia-Martin-Paradela-Seara | **not read**; nothing rests on them |
| A float run | not used as proof; no float number appears |

## 1. The child, stated exactly

Data: rational positive masses `m_i`, `G = 1`, a rational launch state `z0` whose total energy
satisfies `E = -W < 0`, a rational floor `d > 0` with `NOHIT(d)`, and no positive-speed escape
(`NOPOS`). The start lies in class P, so the size `S(t)` tends to infinity (J1). Write `R_k` for
the distance of body `k` from the barycentre of the other pair `p`, and `r_p` for that pair's
separation.

**Child P1.** Produce a time `t_c > 0`, a level `L = R_k(t_c)`, and a certificate for the past
`[0, t_c]`, such that

1. `R_k(t_c) = L`, `R_k'(t_c) > 0` (a transversal outward crossing), and `L >= S0`, the
   effective section of a4/a6;
2. the full past is certified: every gap `> d` on `[0, t_c]`, every outward and inward crossing
   of `R_k = L` isolated and counted, every periapse of every pair isolated and counted;
3. the crossing state is in the note-16 compact family at section `L`: its inner energy
   `eps_c` satisfies `n eps_c <= -W/2`, its pair separation `r_p(t_c) <= a := 2 m_1 m_2/W`,
   its pair spin `s_c >= sigma := n sqrt(kappa d)/4`, and its outer transverse data `|b| <= H`.

Then `P2` is checkable because the critical speed `v*(data; L)` is defined and computable on this
family (note 16 sections 1 to 5), and `P3` is checkable because the departure data satisfy its
`H1` to `H5` once `P2` supplies `Delta = 0` (the tail then has `R -> infinity`, `R' -> 0`, and
`r <= R/4`). This file supplies 1 and 2, and 3 up to the named inputs. It does **not** decide
`P2` or `P3`.

## 2. Lemma S: the far body stabilizes (new)

Let `A_sum = m_1 m_2 + m_1 m_3 + m_2 m_3` and `C = A_sum / W`. At every time of the orbit the
three distances are positive (NOHIT), so

    U = m_1 m_2/r_12 + m_1 m_3/r_13 + m_2 m_3/r_23 > 0,
    E = T - U,  T >= 0  =>  U >= W.                                  (2.1)

If all three distances exceeded `C`, then `U < A_sum/C = W`, contradicting (2.1). Hence **some
pair has `r_ij <= C` at every time** (program `the_energy_leaves_a_pair_inside_the_bound`).

Choose `T0` with `S(t) > 2C` for all `t >= T0`; it exists because `S(t) -> infinity` (J1).

**Claim.** There is a pair `p` such that `r_p(t) <= C` for all `t >= T0`, and the other two
distances exceed `C` and tend to infinity.

*Proof.* Fix `t >= T0`. Some pair has distance `<= C`. If a second pair also had distance
`<= C`, the two pairs share a body, and the triangle inequality puts the third distance at most
`2C` (program `two_small_pairs_leave_the_third_below_twice_the_bound`), contradicting
`S(t) > 2C` (program `a_size_above_twice_the_bound_has_at_most_one_small_pair`). So the bounded
pair is unique at each `t >= T0`. The conditions `r_p < C` and `r_q > C` (`q != p`) are open in
`t`; where `r_p = C` exactly, uniqueness and the existence of a bounded pair force the same `p`
in a neighbourhood. Thus the identity of the bounded pair is locally constant on the connected
interval `[T0, infinity)`, hence constant. Call it `p`. The two remaining distances then lie in
`(C, S]`, have maximum `S`, and differ by at most `r_p <= C` (the triangle inequality); since
`S -> infinity`, both tend to infinity. QED.

**Lemma S.** Let `k` be the third body. Then `R_k(t) -> infinity`. Indeed the offset of either
pair member from the barycentre is `< r_p`, so `R_k >= r_{ki} - r_p >= r_{ki} - C -> infinity`,
and `R_k <= r_{ki} + C`. (Programs `the_receding_distances_stay_within_the_bound_pair` and
`the_far_radius_reaches_any_section_level`.) This is the step the p-node and a1 take as given
("fix the bound pair"); it now follows from the class-P cell, `E < 0` and NOHIT. It also shows
the far body is fixed, not merely selected on a subsequence.

## 3. Lemma X: an adaptive transversal outward crossing (new)

Lemma S gives `R_k -> infinity`. The procedure does not need to guess a special level.

**Lemma X.** There is a certified time step `[t_n, t_{n+1}]` with `t_n >= T0`,
`R_k(t_n) >= S0` and `R_k' >= m > 0` on the step; for every rational `L` in the open interval
`(R_k(t_n), R_k(t_{n+1}))`, the first time `t_c` at which `R_k` reaches `L` is an outward,
transversal crossing: `R_k(t_c) = L`, `R_k'(t_c) >= m > 0`.

*Proof.* `R_k` is real analytic on `[0, infinity)` (J4, NOHIT). It is not locally constant, since
`R_k -> infinity`. If `R_k'(t) <= 0` for all sufficiently large `t`, then `R_k` is eventually
nonincreasing, contradicting `R_k -> infinity`; so there are arbitrarily large `t*` with
`R_k'(t*) > 0`. By continuity of `R_k'`, a neighbourhood of `t*` has `R_k' > 0`; taking `t*`
large enough that `R_k(t*) >= S0` gives the certified step, after refining `h` until the
enclosure of `R_k'` is strictly positive and the enclosure of `R_k` lies above `S0`. On the step
`R_k` is strictly increasing, so any level in its open image has a unique preimage `t_c` in the
step, and `R_k'(t_c) >= m > 0`. QED.

The two scalar facts are checked:
`a_transversal_outward_crossing_is_certified_by_a_positive_derivative` (`g' = 2 R_k R_k' >= 2 L m
> 0`, so `g = R_k^2 - L^2` is strictly increasing and the root is isolated) and
`the_level_crossing_is_an_outward_crossing`. This removes the tangency worry of the fixed-section
formulation: a level chosen *inside a certified increasing step* is transversal by construction.
A level crossing at an isolated critical value of `R_k` (where `R_k' = 0`) is never used.

The remaining worry is a *different* crossing of the same level `L` on the finite past. It is
also harmless: on any compact `[0, T]` the analytic function `R_k'` is not identically zero, so
its zero set is finite (an infinite set of isolated zeros would accumulate and force
`R_k' = 0` identically). Hence only finitely many levels in the image of the chosen step are
critical values. The procedure enumerates distinct rational levels in that image; after at most
`(#critical values + 1)` choices it has a level with no tangential crossing anywhere on `[0,T]`.
The periapse count is treated the same way, with `rho_ij'` in place of `R_k'`.

## 4. The crossing state is admissible

Fix the `L` and `t_c` of Lemma X, and make `L` large enough that `t_c >= T0`, `L >= S0` and
`L >= 4a`. The first two are the scalar
`the_level_can_be_chosen_above_the_launch_and_the_section`; the third is part of choosing `L`
large and gives P3's `H3`, `r <= R/4`.

**Energy radius.** `n eps = E - K_out + U_far` exactly, where `K_out >= 0` is the outer kinetic
energy and `U_far = m_3(m_1/r_{k1} + m_2/r_{k2}) >= 0` is the magnitude of the far potential
(J2 / p3 J-B). Since `r_p <= C` and `R_k -> infinity`, both far distances
`r_{ki}, r_{kj} >= R_k - C -> infinity`, so `U_far -> 0`; hence
`n eps_c <= E + U_far <= -W/2` for `t_c >= T0`. From `n eps_c = n(|u|^2/2 - kappa/r_p)` with the
kinetic part nonnegative, `n eps_c >= -A/r_p` (`A = m_1 m_2`), so `r_p(t_c) <= 2A/W = a` (program
`the_energy_bound_puts_the_pair_inside_the_radius`; this is a1 Lemma A).

**Spin floor.** Note 16 section 6 (HU): with `sigma = n sqrt(kappa d)/4` and `V` the energy
bound on the pair's radial speed, over the fixed window `T = 5 a^2 V / kappa` the pair stays
`r <= a` because `R >= S - V T >= S/2` and the note-15 threshold holds at `S/2`; the tidal spin
change is at most `sigma` and the radial tide at most `kappa/(4a^2)`, both `O(S^{-3})` times `T`.
If `s_c <= sigma`, then `s <= 2 sigma` on the window, so
`r'' <= (2 sigma)^2/(n^2 r^3) - kappa/r^2 + kappa/(4a^2) <= -kappa/(2a^2)`, and
`r'(T) <= r'(0) - 5V/2 < -V`, contradicting `|r'| <= V`. Hence `s_c > sigma`. The three scalar
cores are checked in a5 (`the_low_spin_centrifugal_term_is_a_quarter_of_the_kepler_term`,
`the_low_spin_radial_acceleration_is_at_most_minus_half_kappa_over_a_squared`,
`a_negative_radial_acceleration_over_T_caps_the_speed_drop`).

**Compact band.** The crossing energy lies in `[-kappa^2 n^2/(2 sigma^2), -W/(2n)]`: the lower
bound is the standard `eps >= -kappa^2/(2h^2)` with `h >= sigma/n` (program
`the_compact_energy_band_has_a_data_lower_bound`), the upper bound is the energy radius. So the
effective threshold `S0(eps_c, sigma)` of a4/a6 is evaluated on a fixed compact band and is
bounded; taking `L` above that bound makes the self-consistency `L >= S0(eps_c, sigma)` hold.
The outer angular momentum bound `|b| <= H` is a5's HR (Jacobi split + note 15). The four
conditions `d <= r_p <= a`, `s_c >= sigma`, `eps_c <= -w0` are exactly the compact family
(program `the_crossing_is_admissible_when_the_three_bounds_hold`).

Thus the crossing state is in the note-16 compact family at section `L`, so P2's `v*(.;L)` is
defined and computable (note 16 sections 1 to 5; the P2 fleet's H-Comp). P3's `H2` to `H4` hold
once P2 gives `Delta = 0`; `H1` is `E < 0`; `H5` is the classical solution on the tail, which is
note 16's critical-shot continuation. P3 is therefore checkable, not decided.

## 5. The certified past

Fix `T` rational with `T >= t_c`. NOHIT and compactness give a rational `delta > 0` with every
gap `>= d + delta` on `[0, T]` (J3). Every crossing of `R_k = L` on `[0,T]` is transversal
except possibly at isolated critical values; the crossing at `t_c` is transversal by Lemma X,
and the procedure can choose `L` avoiding the critical values, as in Lemma X. The periapses are
transversal by the same genericity or are reported as a failure of the run.

Now invoke the sibling leaves.

- **Soundness (a2).** Every `CERT` is correct: the Picard box test gives existence and
  uniqueness on each step and keeps every gap above `d`; the interval Newton gives a unique
  transversal root per listed interval; the periapse count is exact. a2 reduces the three
  textbook facts (Picard inclusion, IVT/MVT, Banach) to the single fact (P), the completeness of
  the reals, and proves the interval-Newton containment, halving and contraction with exact
  scalar cores.
- **Width (a3).** The corrected one-step recursion keeps the wrapping term `K h w`;
  `exp(Lam T) theta <= rho` with `Lam = L + D h^p + K rho` gives `w(X_n) <= rho` at every step,
  and `w(X_n) -> 0` as `h, rho, delta -> 0` and precision grows. The literal recurrence without
  the wrapping term is **false** (r2-g10's counterexample, read), so a3 uses the corrected form.
- **Completeness (a3 Theorem 3).** With the margin, `h = min(h*, R0/2, 1)`, then
  `rho = min(delta/32, c''/(2G_1), c'''/(2G_1), r/2)`, then `p` (above the analyticity radius
  `R0`), then the precision, `P1` returns `CERT`: floor on `[0,T]`, all crossings, all
  periapses, exact counts. The order of the choices is explicit; `R0` is the uniform
  analyticity radius of the field on the compact floor region.
- **Effective section (a4, a6).** `S0` is a computable maximum of nine numbers; `B` is
  polynomial in the data via the orbit chart (a6), not exponential (a4's crude Gronwall gives
  `B >= exp(4 pi kappa^2/h1^3)`, withdrawn as an artifact of the sub-estimate). The constants
  `L, C, Lambda, G_1, c, c'', c'''` exist and are finite on the compact floor region; their
  numerical values are not needed for existence.

So the full past `[0, t_c]` is certified, and by the same run extended to `T_tail` it is certified
to the end of P3's prefix. The step count is finite (`N <= T/h + 1`); no claim about its size is
made.

## 6. Assembly

**Theorem P1 (proved-conditional on the inputs of section 7).** Let `z0` be a rational launch
state with `E < 0`, `NOHIT(d)`, `NOPOS`, in the class-P cell. Then there exist a body `k`, a
level `L >= S0`, and a time `t_c > 0` such that:

1. `R_k(t_c) = L` and `R_k'(t_c) > 0` (Lemma X);
2. the validated prefix run to `t_c` returns `CERT`: every gap `> d` on `[0,t_c]`, every
   crossing and periapse isolated and counted (a2, a3, section 5);
3. the crossing state is in the note-16 compact family at section `L` (section 4);
4. hence P2's `v*(.;L)` is defined and computable, and P3's `H1` to `H5` hold for the critical
   shot, so P2 and P3 are checkable at `t_c`.

*Proof.* Lemma S gives the fixed far body `k` and `R_k -> infinity`. Lemma X gives the
transversal crossing and the level. Section 4 gives the compact-family membership; section 5
gives the `CERT`; note 16 sections 1 to 5 give `v*`; note 16 section 6 and p3's `H1` to `H5` give
P3's hypotheses once `P2` supplies `Delta = 0`. QED.

P1 uses **no** hypothesis A of P2: it never needs `Delta = 0`, a critical shot, or the tail
clearance. It only produces the crossing and the finite past. This matches
[b4-x-integration-p-node](b4-x-integration-p-node.md) Theorem A's reading: the certificate's
prefix is P1's output, and the tail is P3's. The hypothesis `NOPOS` is inherited from the cell
`Q` but is not used; the argument needs only `E < 0`, NOHIT and class P.

## 7. The precise blockers (why `strict_closed` is false)

Each blocker is an input the sibling leaves already name; none is a hole in the argument above.

1. **(P) The completeness of the reals.** a2 proves the Picard box inclusion, the interval
   Newton and Banach from the single fact that every bounded-above nonempty set of reals has a
   least upper bound. (P) is not a chemlean claim: it quantifies over subsets and asserts
   existence of a specific real, while chemlean's `show` proves quantifier-free comparisons by
   a certificate. a2 section 8 gives the exact obstruction, including the three witnesses that
   fail over `Q`. A chemlean completeness or fixed-point rule (a pull request to chemlean) would
   be needed to machine-check the prefix. Until then the prefix is `proved-conditional`.
2. **Interval analysis and Taylor facts.** The natural extension contains the range; its width is
   at most `Lambda` times the box width; the interval Newton operator contains the unique root
   and halves the width; the order-`p` Taylor remainder is bounded by `K_0/R_0^{p+1}` with a
   uniform analyticity radius `R_0`; `1 + x <= exp x`. These are a3's seven named `sorry`s. The
   literal width recurrence `exp(LT)(delta + C h^p T)` is **false** for the plain mean value form
   (r2-g10, read), so the corrected recursion with the wrapping term `K h w` is required, and
   `p` may be raised only after `h < R_0`.
3. **Moving-coefficient Gronwall and vector budgets.** a4's r8 needs a Gronwall rule with a
   coefficient `L(t) = 1 + 2 kappa/r(t)^3` that moves with the state, and r10 needs a
   comparison `|v(t)| <= int_0^t Q` for a six-vector `v` (Cauchy-Schwarz on the moving norm).
   a4 proves both by hand and shows exactly why chemlean's `gronwall` and `lasts` refuse them
   (a4 section 5). Two new chemlean rules would machine-check them.
4. **The note 15/16 hand estimates (HS, HT, HU).** The spin-loss rate on a turning leg, the
   transport/cone bound `D <= z/1000`, and the uniform tidal/spin-floor estimate are note 15 and
   note 16 sections 3 and 6. Note 16 says of itself "It needs review"; its section 6 uniform gap
   over all later crossings is still open in the note. **P1 uses only a single crossing and the
   forward window `T` of the spin floor**, not the uniform-gap statement. Still, HS/HT/HU are
   hand proofs under review, and a5 proves that each is load-bearing for its residual.
5. **The critical-speed existence and uniqueness.** `v*` and its defining behaviour are note 16
   sections 1 to 4, a hand proof under review. This is P2's interface, named here only because
   "P2 is checkable" presupposes `v*` is defined.
6. **Analyticity and transversality.** The flow is real analytic on the floor region, `R_k` is
   not locally constant, and its critical points are isolated, so the critical values are
   countable and Lemma X's increasing step exists. This is textbook but is a join (J4), not a
   program check. The procedure selects the step by a validated enclosure of `R_k'`; no bound on
   how long that search takes is given.
7. **Outward rounding.** The enclosure must round outward or be exact. No program here checks
   an implementation; this is a2's join 7 and a3's assumption on `eps`.
8. **The effective thresholds.** a6's polynomial `B` and `S0` rest on the classical closed-form
   Kepler orbit chart, the implicit function theorem and a hand chain-rule count; a4's
   exponential `B` is only an artifact. Either route leaves a hand/textbook step.

**What would close the child strictly.** Add the chemlean completeness/fixed-point rule (1); add
the moving-Gronwall and vector-budget rules (3); have a second agent check note 15/16 sections 3
and 6 (4) and note 16 sections 1 to 4 (5); implement the enclosure with outward rounding (7);
and record the analyticity/transversality joins (6) as reviewed lemmas. None of these changes the
statement of P1; all are inputs the sibling leaves already carry.

## 8. What the program checks, and the exact results

`uv run chemlean three_bodies/leaves/b6-focus-p-p1-a3.chem.py`:

```text
b6-focus-p-p1-a3.chem.py: ok (12 theorems; resting 12 on assumptions)
```

`uv run chemlean --sorries three_bodies/leaves/b6-focus-p-p1-a3.chem.py` prints the same line:
**no named `sorry`**. The twelve "on assumptions" are the `given(...)` hypotheses of the scalar
implications, which is how chemlean reports a conditional implication; they are not missing
steps. `ruff check` reports `All checks passed!`; `ruff format --check` reports
`1 file already formatted`.

The twelve checked scalar facts are:

- section 2: `the_energy_leaves_a_pair_inside_the_bound` (contrapositive of the energy bound
  `C = A_sum/W`), `two_small_pairs_leave_the_third_below_twice_the_bound`,
  `a_size_above_twice_the_bound_has_at_most_one_small_pair`,
  `the_receding_distances_stay_within_the_bound_pair`,
  `the_far_radius_reaches_any_section_level`, `the_two_far_distances_both_pass_the_level`,
  `the_level_can_be_chosen_above_the_launch_and_the_section`;
- section 4: `the_energy_bound_puts_the_pair_inside_the_radius`,
  `the_compact_energy_band_has_a_data_lower_bound`,
  `the_crossing_is_admissible_when_the_three_bounds_hold`;
- section 3: `a_transversal_outward_crossing_is_certified_by_a_positive_derivative`,
  `the_level_crossing_is_an_outward_crossing`.

Every check is exact rational or polynomial arithmetic (Fractions and `unknown` symbols). No
float is used, and no number here comes from a run.

## 9. What is shown, and what is not

**Shown (conditional on section 7's inputs).** Lemma S: on a class-P start the far body and the
bound pair stabilize, so a fixed `k` has `R_k -> infinity`. Lemma X: an adaptive certified
increasing step yields a transversal outward crossing at a level `L >= S0` of our choice. The
crossing state is in the note-16 compact family (energy radius `r <= a`, energy floor
`n eps <= -W/2`, spin floor `s >= sigma`, `|b| <= H`). The validated prefix certifies the full
past `[0, t_c]`. Therefore P2 and P3 are checkable at `t_c`.

**Not shown, and not claimed.** That a kind-P rational start exists; that any rational start is
decided; that `Delta = 0` at the crossing (P2); that the tail clears the floor (P3); any
numerical value of `S0`, `B`, `L`, `delta`, `h`, `N` or the running time; H16 or note 15/16;
the implementation of the enclosure; the later legs GL. No sibling leaf is edited; where a
sibling is sharper it is cited, not repeated. `general_theorem.chem.py` was not touched, so its
sole `sorry` (`what_is_left_is_open`) is unchanged.
