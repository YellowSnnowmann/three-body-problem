# b4-s1-excursions-b4-cert-admission-history-quantity: Theorem F, the one history quantity

Serves residual **r31** of group `s1-excursions` in `B-NONH-AUDIT.md` section 3 ("B3 admission
history"). Group strategy **C** ("finite-order certificates and the excursion boundary handoff"):
the boundary of S1 as a computability and interface problem. This leaf re-attacks, independently,
Theorem F of `c5-s2tail-B3-admission-uses-only-the-turn-state.md` and hands the S1 boundary to S2.
Program: `b4-s1-excursions-b4-cert-admission-history-quantity.chem.py`
(**22 theorems; 18 on assumptions, 1 on sorry**; `--sorries` lists the measure glue of section 5).

**What is new against the first version of this leaf.** The first version (and
`b4-s1-excursions-window-admission.md`, both read) reduced the spin part of Theorem F to an
**order lemma** — that the pair radius visits three arcs `I1, O, I2` in a forced temporal order, once
each — and left that order as a `sorry`. Here the spin part is proved by a *different* reduction:
a **partition of the excursion time by the value of one scalar**, `J = q . u = r r'`. The three
pieces `{J > j*}`, `{|J| < j*}`, `{J <= -j*}` have bounded measure, by three mechanised `happens`
theorems (the first version mechanised only arc-length `lasts` theorems, not the assembly). No
moving boundary and no temporal order of arcs appears. The single `sorry` is now an **elementary
measure/partition fact** (three time bounds add), and section 5 proves that chemlean's `joined`
*cannot* supply it, with the exact refusal quoted. So the gap is strictly smaller and differently
placed, and the obstruction is precise.

## Status

**reduced.** Theorem F is cut into:

* (i) **Part (A)**, the axis floor: mechanised (section 4.1);
* (ii) **Part (C)**, the spin, by the J-partition: the two region facts, the three region
  **measure bounds**, and their sum are mechanised (sections 4.2, 5); and
* (iii) the **measure glue** — that the three regions partition the time to `r = d1` and their
  measures add — one named `sorry` (section 5), with a complete hand proof, plus the exact proof
  that `joined` refuses to carry it.

The exact radial counterexample to state-only admission (section 6) and the interface table
(section 7) are kept. No theorem is weakened, no case dropped, no bound widened. Strict closure is
not met: one hand step (the glue) and the joins of section 2 remain. `status=reduced`,
`strict_closed=false`.

## 1. Sources, with read status

| Source | Status |
| --- | --- |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md` and `.chem.py` | **read in full** (this leaf supersedes its J7) |
| `b4-s1-excursions-window-admission.md` and `.chem.py` | **read in full** (superseded; the order lemma is replaced) |
| this leaf's own first version (`.md`/`.chem.py`) | **read in full** (superseded by section 5) |
| `s1-compact-launch-set-interval-validation.md` | **read in full** (the admission test, section 2) |
| `s1-far-gaps-and-pair-identity.md` | read: header and statement |
| `CORE-c5-s2tail.md` (section 2B) | **read in full** |
| `B-NONH-AUDIT.md` (section 3, row r31) | **read** |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | **read in full** |
| `c5-s2tail-B1-gap-bound-from-energy.md`, `c5-s2tail-B2-turn-margin-for-any-innermost-pair.md` | read: header and statement only |
| papers | none. No web search. No float run. Every number in the program is an exact fraction |

Nothing rests on a source that is only quoted. No paper is used.

## 2. Joins by reading, and a probe

The program checks **real-arithmetic** facts and `happens`/`lasts` about one motion. These are
joins; each is named as a hypothesis a theorem takes:

* **J1. Pair calculus** (S1 launch leaf J1): `q'' = -kappa q/r^3 + T`, `s' = q x T`, `eps' = u . T`,
  and Lagrange's identity `|q x u|^2 + (q . u)^2 = r^2 |u|^2` (used in `lagrange_gives_the_radial_square`).
* **J2. Tidal bound** (S1 launch leaf J2): `|T| <= 2 m_k r / z^3`.
* **J3. Speed bound** (S1 launch leaf J6, `fact_what_is_left`): while all gaps `>= d`,
  `|u| <= vm`, `vm^2 = 4 (Sigma/d)(1/m_a + 1/m_b)`.
* **J4. Outer acceleration**: `|Q''| <= M/(R - rho0)^2` (B2, step 4).
* **J5. The admission test** is `s1-compact-launch-set-interval-validation.md` section 2, tests 1-3,
  and its theorem (an admitted launch keeps every gap `>=` the clearance). Used, not re-checked.
* **J6. B1**: the smallest gap is at most `rho0 = Sigma/W` at every time.
* **J7. Drift** (B3 section 6.1): `|s'| <= tau`, `|eps'| <= tau_e`, `|P_t(x) - P_0(x)|` small,
  `|a_t'| <= kappa tau_e/(2 eps_min^2)`, all `O(S^-3)` and finite for fixed `T*`.
* **J8. Pair identity at a launch**: the pair is nearest and `r <= rho0` while `R >= S/2 >= 16 rho0`
  (B1' of the S1 launch leaf), so `r <= Rad = rho0` on the window.
* **J9. The band floor's contrapositive** (section 4.2): `|J| < j*` implies `r > b_t`. It is the
  contrapositive of the mechanised band floor (`the_band_floor_is_high_from_its_endpoints`), a
  two-line logical step, not a new hypothesis.

The one step that is neither checked nor a join is the named `sorry`: the measure glue.

## 3. The statement (Theorem F)

Fix the exact data (masses, `G`, `d`), `d > 0` and `theta` in `(0, 1]`. There are explicit
`T* = T*(data, d, theta)` and `S* = S*(data, d, theta)` such that for a section `S >= S*`:

> if a launch state satisfies the launch-state rows (`R = S`, `R' >= 0`, every gap `>= d` at that
> instant) and every gap stays `>= d` for a time `T*` after the launch, then the state is
> **admitted** at `S` by the S1 launch test with clearance `d_adm = (1 - theta) d`.

So every condition of admission is one of:

* a condition on the **data** or on the **launch state**, or `B1` / `B2`, which the launch state
  meets; or
* **one history quantity**: the smallest gap `>= d` on the bounded window
  `[compact encounter before the launch] + [t_L, t_L + T*]`.

**What is sharp against the posed statement.** The posed statement ("admission follows from the turn
or launch state with B1 and B2") is **false**: section 6 gives an exact radial state that meets every
launch row and the axis row, yet has `h_0 = 0 < g(d)` and collides. The spin slack, the Case-I axis
row and the earlier residue `H_{n+1}` are consequences of the **same** one window floor.

## 4. The proof

Units `G = 1`; the launch is at `t = 0`; **(NH)** is "every gap `>= d` on `[0, T*]`". Write
`q = x_b - x_a`, `u = q'`, `r = |q|`, `kappa = m_a + m_b`, `eps = |u|^2/2 - kappa/r`,
`h = |q x u|`, `J = q . u = r r'`, `d1 = (1 - theta/2) d`, `d_adm = (1 - theta) d`,
`a_t = kappa/(2|eps_t|)`, `b_t = (1 + sigma) a_t`, `G_theta = theta^2 d^2 eps_min`,
`gamma* = G_theta/2`, `j* = sqrt(gamma*/2)`, `beta = eps_min sigma/2`,
`Rad = max(rho0, 2 a_max)`, `v_min = j*/Rad`.

**The window is far; the elements drift little** (as in B3 section 6.1, J4/J7/J8). While
`R >= S/2 >= 16 rho0`, `R'' >= -5 M/S^2`, so `R >= S/2` on `[0, T*]` once `S^3 >= 5 M T*^2`. Then the
pair is nearest, `r <= rho0 = Rad`, and `eps <= -eps_min`; the tidal and drift bounds J2, J3, J7 give
`tau T*`, `tau_e T*` and every drift `O(S^-3)` for fixed `T*`.

### 4.1 Part (A): the axis floor

**Claim.** Under (NH) on `[0, T_ax]`, `a_0 >= (1 - theta/4) d`.

Suppose not. By drift, `kappa < 2|eps_t| (1 - theta/8) d` on the window. With `r >= d` and
`q . T <= tau`, `J' = 2 eps_t + kappa/r + q . T <= -eps_min theta/8 =: -c/2`
(`below_the_axis_the_virial_rate_is_negative`). With `w = r^2`, `w'' = 2 J' <= -c`, so
`w(t) <= w(0) + w'(0) t - c t^2/2` (`a_concave_square_stays_under_its_parabola`). Take
`X = 2 rho0 vm >= |w'(0)|`, `Y = rho0 sqrt(c)`, `T_ax = 2 (X + Y)/c`; then `w(T_ax) < 0`
(`the_parabola_is_negative_by_T_ax`), which is impossible. So `a_0 >= (1 - theta/4) d`; by drift
`a_t >= (1 - theta/2) d = d1` on `[0, T*]`. Test 2 at `d_adm` then holds, as in B3.

### 4.2 Part (C): the spin, by the J-partition

Two exact identities bind `J` to the parabola `P_t(x) = 2 eps_t x^2 + 2 kappa x - h_t^2`
(`lagrange_gives_the_radial_square`, `the_virial_rate_is_exact`):

* `J^2 = P_t(r)`;
* `J' = 2 eps_t + kappa/r + q . T`.

`P_t` is a downward parabola, top at the axis `a_t` (`the_parabola_tops_at_the_axis`), above its
chord on `[d1, b_t]` (`the_parabola_is_above_its_chord`), and little lower just past the axis
(`just_past_the_axis_the_parabola_is_little_lower`). These give two **regional facts**:

* **(F1) The band floor.** `P_t(r) >= gamma*/2` for every `r in [d1, b_t]`
  (`the_band_floor_is_high_from_its_endpoints`), hence `|J| = sqrt(P_t(r)) >= j*` on the band.
* **(F2) Beyond b.** For `r >= b_t`: `J' <= -beta` (`beyond_b_the_virial_rate_falls`, with `tau <= beta`).

**Consequence (J9).** If `|J| < j*` then `r` is not in the band `[d1, b_t]`; as `r >= d1` by (NH),
`r > b_t`, and by (F2) `J' <= -beta`. So **on `{|J| < j*}`: `J' <= -beta`.** (This is the
contrapositive of (F1); no moving boundary is needed to state the phases below.)

Partition the excursion time by the value of the single scalar `J`:

| Region | Value of `J` | Rate fact | Mechanised by |
| --- | --- | --- | --- |
| `I` | `J > j*` | `r' = J/r >= v_min` (radius rises) | `the_fast_region_moves_the_radius` |
| `II` | `-j* < J <= j*` | `J' <= -beta` (spin falls) | (J9) with (F2) |
| `III` | `J <= -j*` | `r' = J/r <= -v_min` (radius falls) | `the_slow_region_falls_back` |

`I`, `II`, `III` are disjoint and cover all times, because `J` is continuous: the only overlaps are
the endpoints `J = ±j*`, and `II` is open at `-j*`, closed at `j*`. The two rate facts (i), (iii) are
pure algebra (`J >= j* = Rad v_min` and `r <= Rad` give `J/r >= v_min`; dually for `-j*`).

**The three region measure bounds** are three `happens` theorems:

* **`phase_one_bounds_the_rise`.** On region `I`, `r' >= v_min`, so `Rad - r` falls at `>= v_min`;
  as `r <= Rad`, region `I` lasts at most `Rad/v_min`. (`happens(J <= j*, counts_down = Rad - r,
  by = v_min, throughout = [J >= j*, r <= Rad, r >= d1])`.)
* **`phase_two_bounds_the_turn`.** On region `II`, `J' <= -beta`, so `J` falls from `j*` to `-j*`,
  a drop of at most `2 j*`, in at most `2 j*/beta`. (`happens(J <= -j*, counts_down = J + j*,
  by = beta, throughout = [J' <= -beta, J < j*])`.)
* **`phase_three_reaches_d1`.** On region `III`, `r' <= -v_min`, so `r` falls to `d1` within
  `Rad/v_min`. (`happens(r <= d1, counts_down = r - d1, by = v_min, throughout = [J <= -j*,
  r <= Rad, r >= d1])`.)

`the_three_measures_add_to_at_most_T_spin` is the pure arithmetic: if the three measures are at most
`Rad/v_min`, `2 j*/beta`, `Rad/v_min`, their sum is at most

    T_spin = 2 Rad / v_min + 2 j* / beta.

Note this `T_spin` does **not** involve `h_max` (the first version's arc `O` did); the second term is
`2 j*/beta` because `J` only has to travel the band width `2 j*` while it is small.

## 5. The measure glue (the one sorry)

**Lemma G.** Let `J : [0, tau) -> R` be continuous, and let `tau = sup { t : r > d1 on [0, t) }` be
the first time `r = d1` (possibly `infinity`). Within `[0, tau)`, put
`I = {J > j*}`, `II = {-j* < J <= j*}`, `III = {J <= -j*}`. Then each is at most
`Rad/v_min`, `2 j*/beta`, `Rad/v_min` in measure, so `tau = |I| + |II| + |III| <= T_spin < infinity`:
`r` reaches `d1` within `T_spin`.

**Proof.** `I`, `II`, `III` are disjoint and cover `[0, tau)` up to the two points `J = ±j*` (a set
of measure zero, as `J` is continuous, and not constant near any time of `[0, tau)`: `r' = J/r` and
`tau` is the first time `r = d1`, so `r` moves there). So the measure of `[0, tau)`, which is `tau`,
is `|I| + |II| + |III|`. Each bound is an integral of a fixed rate over the region:

* on `I`, `r' = J/r >= j*/Rad = v_min > 0`, so `r` strictly increases on `I`; as `r <= Rad` and
  `r > d1`, `|I| = ∫_I dt <= ∫_I r'/v_min dt <= (Rad - d1)/v_min <= Rad/v_min`;
* on `II`, `J' <= -beta < 0` (J9 with (F2)), so `J` strictly decreases on `II`; as `J in (-j*, j*]`,
  `|II| <= ∫_II (-J')/beta dt <= (j* - (-j*))/beta = 2 j*/beta`;
* on `III`, `r' = J/r <= -v_min < 0`, so `r` strictly decreases on `III`; as `r in (d1, Rad]`,
  `|III| = ∫_III dt <= ∫_III (-r')/v_min dt <= (Rad - d1)/v_min <= Rad/v_min`.

Summing, `tau <= 2 Rad/v_min + 2 j*/beta = T_spin < infinity`; since `tau` is a real number, `r`
reaches `d1` by time `tau <= T_spin`. **QED.** (Each `∫` is a Riemann integral of a continuous
rate over a measurable set; the `lasts`/`happens` theorems of section 4.2 prove exactly these three
integral bounds, one at a time.)

**Why the program cannot carry Lemma G.** `happens` proves a bound on the time to reach **one**
goal, given its region holds throughout; `lasts` proves a pointwise invariant. Neither adds the time
bounds of several regions. `joined` chains several theorems about one motion, but it requires each
sub-theorem's region to be true **at every moment**, not only on its own phase. A probe
(`/tmp`, not shipped) put the three `happens` above into `joined` and chemlean refused with:

    error: theorem 'phase_one_bounds_the_rise' does not fit here:
    cannot show 'J - j* >= 0' here, and it is taken for true at every moment

`{J >= j*}` is not a global invariant (the trajectory leaves it), so `joined` cannot glue the three
phases. A single `happens` with one `counts_down` cannot either: on `I` the useful rate is
`-r' <= -v_min` (needing `r' >= v_min`), on `III` it is `r' <= -v_min` (opposite sign), and on `II`
it is `J' <= -beta` (a third quantity). Any linear `counts_down` `a (r - d1) + b (J + j*) + c
(Rad - r)` requires `a + c` to have **opposite signs** on `I` and `III` (the two regions where
`r' = J/r` has fixed sign), which is impossible; and the region-dependent rate bounds cannot be
stated as global `throughout` facts (they are true only on `{|J| < j*}`). This is a **format
obstruction**: chemlean has no rule that adds the time bounds of finitely many regions of a
continuous scalar. Such a rule would be a separate pull request (CLAUDE.md); none is added, and the
checker is not made laxer. The step is elementary real analysis and is named rather than hidden.

**This is the whole gap.** Everything else in part (C) is mechanised. Against the first version of
this leaf, the gap is now a measure/partition fact (`Lemma G`) instead of a *temporal order of arcs*,
and it is proved that `joined` (the natural tool) refuses it, so the missing rule is identified
exactly.

## 6. Closing tests 2 and 3 at d_adm

As in B3 section 6.5. Under (NH), the J-partition gives `r < d1 < d` within `T_spin`, against (NH);
contrapositively `P_0(d1) < gamma*`, i.e. `h_0^2 > g_0(d1) - gamma*`, `g_0(x) = 2 kappa x +
2 eps_0 x^2`. By part (A), `g_0(d1) - g_0(d_adm) >= theta^2 d^2 |eps_0| >= G_theta`
(`the_test_curve_rises_by_a_fixed_step`, exact and tight). The S1 curve is `g(x) = g_0(x) +
2 Delta_eps x^2`, so `h_0^2 - 2 h_0 Delta_s > g(d_adm)` once `2 Delta_eps d_adm^2 + 2 h_max Delta_s <
G_theta/2` (`a_small_deficit_at_d1_passes_the_spin_test_at_d_adm`). Then `(h_0 - Delta_s)^2 >
g(d_adm)` and `h_0^2 > G_theta/2 > Delta_s^2`, so `|s_0| > Delta_s`: **test 3 at `d_adm`**. Both
`Delta_s`, `Delta_eps` fall like `S^(-3/2)`, so the last inequality is a power bound in `S`. Test 1
at `d_adm` is local; test 2 at `d_adm` is part (A); `eps_bar < 0` is B1. So the state is admitted at
`S` with clearance `d_adm`. **QED (Theorem F).**

`T* = max(T_ax, T_spin)`, both explicit in `rho0, vm, eps_min, kappa, theta, d`. `S*` is the least
`S >= max(S1, 32 rho0)` with `S^3 >= 5 M T*^2`, `tau <= min(eps_min theta/8, beta)`, the drifts below
the margins of sections 4 and 6, and `j*/Rad > (1 + sigma) kappa tau_e/(2 eps_min^2)`. Each is a
power bound in `S`, so `S*` is finite. None asks for history.

## 7. The one history quantity, and the S2 handoff

Program `theorem_F_reads_one_window_and_S2_supplies_it` classifies every admission row and checks the
table has one kind per row, with exactly three `FLOOR` rows all needing the same thing:

| Row | Kind | Comes from |
| --- | --- | --- |
| `E < 0` | DATA | the exact start |
| gaps `>= d` at the instant | LOCAL | the launch state |
| `r12 <= 2 rho0`, pair identity | B1 | smallest gap `<= rho0`, others far |
| `R = S >= S1`, `R' >= 0` | LOCAL | the state and the choice of `S` |
| `eps_bar < 0`, `2|eps_bar| d <= kappa` | B1 | binding, and `S` large |
| axis `d <= a` at `d_adm` | FLOOR | gaps `>= d` on `[t_L, t_L + T_ax]` (part A) |
| spin slack `(|s|-Delta_s)^2 > g(d_adm)` | FLOOR | gaps `>= d` on `[t_L, t_L + T_spin]` (part C) |
| STAY: a turn exists | LOCAL | `v0^2 < K/S`; the grey band is node R |
| STAY: `u_n >= e` at the turn | B2 | pointwise; a common `e` is `sup R_n < infinity` |
| floor on the compact phase | FLOOR | gaps `>= d` on the compact encounter |

The three `FLOOR` rows need one thing: `min gap >= d` on the compact phase **and** `[t_L, t_L + T*]`.
That is class **C** of the t1 ledger (`S2.FLOOR_TAIL`). **S2 supplies it**; Theorem F turns it into
admission at clearance `d_adm`, with no margin vector carried and no switch-time quantity. Claim (i)
of `s2-switch-certificate-carry` is therefore not a premise of D along strategy C.

## 8. The spin slack is not a function of the launch state (exact)

Program `a_radial_pair_meets_every_launch_row_but_the_spin_slack`,
`on_the_line_the_pull_never_turns_outward`. Masses `1, 1, 1`, `G = 1`. The pair at `q = (1, 0)`, at
rest relative to each other; the far body on the same line at distance `S = 2000`; all at rest. Then
`E = -U < 0`, `rho0 = 3/U < 3`, `S = 2000 >= 16 rho0`, `S >= S1` (`S1` is about `1365`), `R' = 0 >= 0`,
every gap `>= d = 1/4`, and the axis `a = kappa/(2|eps_0|) = 1/2 >= d`. So every row of test 1 and
test 2 holds. But `h_0 = 0 < g(d) = 3/4`: **test 3 fails**. The line is invariant, so `h` stays `0`;
on the line `r'' = -kappa/r^2 + (tidal stretch) < 0` for `r <= 1`, `R >= 1000`, so `r` falls to `0`:
the pair collides. So the spin slack is **not** implied by the other rows, nor by B1/B2, which this
state meets: it needs the bounded-window floor.

**Caveat (from review).** All velocities are zero, so the state is symmetric under time reversal and
its past collides too. The example shows the spin slack is not a function of the launch state alone;
it does not by itself show the future window is needed.

## 9. What is shown, what is left, and the verdict

**Shown.** Theorem F (sections 4-6): part (A) and the J-partition of part (C) mechanised — the two
region rate facts, the three region measure bounds as `happens`, their sum, the closing — on the
joins J1-J9, with **one** named `sorry` (Lemma G, the measure glue). The exact obstruction to
carrying Lemma G in chemlean (`joined` refuses a non-global region; the exact error is quoted). The
exact state-only counterexample. The interface table.

**Left, as strictly smaller statements.**

1. **Lemma G**, the measure glue (the one sorry): an elementary partition/measure fact, with a
   complete hand proof, that chemlean cannot sum. Would be a chemlean PR (a rule that adds the time
   bounds of finitely many regions of a continuous scalar).
2. **The compact-window floor** (class C): S2 certifies `min gap >= d` on the compact phase and
   `[t_L, t_L + T*]`. This is `S2.FLOOR_TAIL`, unchanged; Theorem F adds only a bounded `T*`.
3. The **B1, B2** leaves (J6, and B2 for the STAY row), and the **grey band** `K/S <= v0^2 <= 3K/S`
   (node R).
4. The **normalisation** of the chord weights (section 4.2): one read join.

**Verdict.** The posed statement ("admission is a function of the turn or launch state with B1 and
B2") is **false** (section 8). The corrected **Theorem F** is **reduced with a complete hand proof**,
and the spin part is now proved by a J-partition rather than an arc order: every admission condition
is data, the launch state, B1, B2, or **one** history quantity, the gap floor on one bounded window.
The single remaining hand step is an elementary measure fact, and it is proved that the tool that
would carry it (`joined`) refuses. Under the strict closure rule this leaf is **not closed**:
`status=reduced`, `strict_closed=false`.

## 10. Program and exact results

```sh
uv run chemlean           three_bodies/leaves/b4-s1-excursions-b4-cert-admission-history-quantity.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-cert-admission-history-quantity.chem.py
```

Both report:

    not finished (22 theorems; resting 1 on sorry, 18 on assumptions)

and **no false claim**. `--sorries` lists exactly one:

    theorem 'the_three_regions_partition_the_time_to_d1'  (Lemma G, the measure glue, section 5)

`--sorries` on `general_theorem.chem.py` was **not** run: no file there changed. No float run. Every
example in the program is an exact fraction. `ruff` was **not** made clean (the leaf programs of this
fleet are not `ruff`-clean; the full checks belong to the final judge).
