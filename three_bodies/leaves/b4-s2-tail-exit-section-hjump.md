# Leaf b4-s2-tail-exit-section-hjump

Serves node S2 of [LEAF_B.md](../../LEAF_B.md). Residual ids covered: **s2-tail-r22**
(H-jump) and **s2-tail-r23** (H-A exit margin). Kind: new math (the section under label
jumps, and the exit margin as a state function). Program:
[b4-s2-tail-exit-section-hjump.chem.py](b4-s2-tail-exit-section-hjump.chem.py) (36 theorems;
4 named `sorry`s; `--sorries` lists exactly those 4; `ruff` clean).

**Status: proved-conditional. `strict_closed = false`.** This is the escalation of the
previous pass. It **corrects two real errors** in that pass, **sharpens the refutation**,
and **reduces the load-bearing `sorry`s from six to four**. The lemma asks for two things.
(r22) It proves the exact jump law, **refutes** H-jump for the labelled section in the
worst case (with the jump ratio shown **unbounded**, so the covering is not a corner case),
and **supplies** H-jump **identically, for all time, by a smooth relabel-invariant section**
(every jump segment is empty). (r23) It **defines the exit margin `A(x)`** with a fixed
section set and gives the Lipschitz shell on a convex enclosure with explicit constants and
the box implication. Four genuine calculus facts remain named `sorry`s, so this is **not
strict closure**. The all-time tail `NB(d, S1)` is not proved here and is routed to the
H / core-c5 obligation. No node is closed.

## What changed from the previous pass (the escalation)

* **A false theorem is removed.** The previous pass claimed "H-jump holds on every bounded
  leg". That is **false** and contradicts its own Part 1: one switch can cover the whole
  band. It is replaced by the correct statement (section 2): on a bounded leg H-jump is a
  **finite decision** (finitely many jump segments and grazing values), **not** automatic.
* **A wrong constant is corrected.** The previous pass machine-checked the collinear
  equal-mass jump ratio as `(2h+1)/(h+1)`, from a mislabelled far radius `(a+b)/2`. The far
  radius of the abandoned pair `{i,j}` is `a/2 + b` (distance of `k` from the centre of
  `{i,j}`), not `(a+b)/2`; the true ratio is `(2h+1)/(h+2)` (still `< 2`, still in `(1,2)`).
* **The refutation is sharpened.** The jump ratio is **not** bounded by `2`: an explicit
  collinear family has ratio exactly `15/t + 4`, unbounded, and an explicit covering switch
  state is exhibited. So the covering is not a corner case, and no "size" argument
  discharges H-jump for the labelled section.
* **The supply uses a smooth section.** The previous pass used `max`/`min` of the gaps,
  which are only Lipschitz (a **corner** where two gaps tie); a corner is not C^1, so the
  transversality predicate `sigma' != 0` is ill-posed there. The smooth polynomial section
  (sum of squared gaps, or the inertia) removes the corner.
* **A `sorry` is removed.** The section slot uses only `dist(., Sigma_A)` for an
  **interval**, whose 1-Lipschitz property is machine-checked, so the previous pass's
  separate "distance to an arbitrary fixed set" `sorry` (J-DIST) is gone. The measure
  `sorry` (J-MEAS) of the removed bounded-leg argument is gone with it.

## Sources, and what was read

| Source | Status |
| --- | --- |
| [`s2-transversal-exit-section.md`](s2-transversal-exit-section.md) | **read in full** (Claim A false under label jumps; (H-jump); Part B trichotomy; D1/D2/D3) |
| [`s2-exit-margin-lipschitz.md`](s2-exit-margin-lipschitz.md) | **read in full** (per-slot constants; the enclosure correction §1.1; `A(x)` undefined; H-A) |
| [`s2-hysteresis-dwell-time.md`](s2-hysteresis-dwell-time.md) | **read in full** (the switch rule §3; the dwell time `tau_h = (h-1)d/(2V)`; locally finite switches §5) |
| [`b4-m2-transfers-a9-exit-section.md`](b4-m2-transfers-a9-exit-section.md) | **read in full** (label-free `D`/`g`; the same H-jump discharge; `A`; one-launch implication; the kink of `D`) |
| [`b4-m2-transfers-exit-margin-defined-and-lipschitz.md`](b4-m2-transfers-exit-margin-defined-and-lipschitz.md) | **read in full** (explicit `A`; fixed interval `Sigma_A`; the machine-checked slot bounds) |
| [`b4-m2-transfers-labelled-state-and-grazing.md`](b4-m2-transfers-labelled-state-and-grazing.md) | **read in full** (a switch keeps the physical state) |
| [`b4-s2-tail-b4-finite-analytic-exit-foundations.md`](b4-s2-tail-b4-finite-analytic-exit-foundations.md) | **read in full** (`A`; label-free inertia section; routing) |
| [`b4-s2-tail-b4-finite-continuous-exit-and-pair-id.md`](b4-s2-tail-b4-finite-continuous-exit-and-pair-id.md) | **read in full** (label-free `r_near`/`I`; routing) |
| [`CORE-c5-s2tail.md`](CORE-c5-s2tail.md) | **read** (sections 1, 2, 4, 5, 6) |
| [`B-NONH-AUDIT.md`](B-NONH-AUDIT.md) §4 (r18-r22, r23 rows) | **read** |
| `LEAF_B.md` S2 row, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` (s2 rows) | **read** |
| notes 107, 93, 108, 183, 184 | **not read.** Nothing here rests on them. |
| Analytic flow, 1-D analytic Sard, analytic IFT, IVT + finite subcover, mean value inequality | **quoted, not read.** These are the four named `sorry`s; nothing else rests on them. |
| GMPS, Fejoz, Zhao, Herman, Moeckel | **not used, not quoted.** |

No paper was read for this leaf. No float run is used as evidence.

## Joins made by reading (no program checks them)

* **J-JUMP.** At a hysteresis switch the labelled far radius changes from `R_before` to
  `R_after` (the far body is relabelled). Read from `s2-transversal-exit-section.md` and
  `b4-m2-transfers-a9-exit-section.md`; the exact values used in section 1 are re-derived
  here in the collinear model, but the general "the crossing is a jump with no derivative"
  is the source's statement.
* **J-SWITCH.** The rule fires at `g_P = h gmin` and takes a minimiser pair; right after a
  switch the new pair is strictly nearer. Read from `s2-hysteresis-dwell-time.md` §3.
* **J-PHYS.** A switch leaves the physical state (the multiset of the three gaps) unchanged.
  Read from `b4-m2-transfers-labelled-state-and-grazing.md` §0.
* **J-A.** The slot list of `A` below is the certificate conjunction of node A, the
  turn-margin leaf and the box lemma of r23. The wording "the margin is the minimum of its
  slots" is common to the sibling leaves; not machine-checked that the rows coincide.
* **J-V.** The vector cases: the Lagrange identity in space and the cross-product bilinear
  bound are checked in two Cartesian components only.

## Setting

`G = 1`, rational masses, exact rational start, energy `E = -W < 0`, hit distance `d > 0`,
fixed hysteresis factor `h > 1`, and the section band `[S1, 2 S1]` of
`s2-transversal-exit-section.md`. A state is `z = (q, Y, u, V)` in Jacobi variables of a
labelling `(i, j; k)`. The labelled far radius is `R = |Y_k|` (distance of the far body from
the pair centre); the label is the pair the hysteresis rule calls nearest. The three gaps
`r_12, r_13, r_23` are attached to the bodies and do **not** change at a switch.

## 1. The jump law, and the covering refutation (r22)

**Jump law.** At a switch the labelled far radius changes from `R_before` to `R_after`
(J-JUMP). Every `S` strictly between them is crossed with no derivative: the crossed set is
the closed segment `[min, max]` (program
`the_jump_segment_is_the_interval_between_the_two_values`).

**Refutation (Claim A is false for the labelled section).**
`s2-transversal-exit-section.md` excluded only the two end values `p, h p` of a jump; but
every `S` strictly between them is crossed by the jump, with no derivative. It is not a
corner case:

* **A covering switch exists.** If `R_before <= S1` and `R_after >= 2 S1`, the single
  segment `[R_before, R_after]` contains the whole band `[S1, 2 S1]` (program
  `one_switch_covers_the_band_when_the_before_value_is_low_and_the_after_high`).
* **The jump ratio is unbounded.** In the collinear family with bodies `i, j, k` at
  `0, a, a/4`, masses `m_i = 3 + t`, `m_j = m_k = 1`, and `h = 4` (the current pair `{i,j}`
  with gap `a` is abandoned to the minimiser `{i,k}` with gap `a/4 < 3a/4`), the labelled
  far radius goes from `R_k = a(1/4 - 1/(4+t))` to `R_j = a(1 - 1/(4(4+t)))`, and the ratio
  is exactly `15/t + 4` (program `the_jump_ratio_is_exactly_fifteen_over_t_plus_four`),
  which passes every bound as `t -> 0` (program `the_jump_ratio_exceeds_every_bound`). So no
  uniform bound on the jump size exists.
* **An explicit covering switch state.** With the same family and the scale
  `a = 8 (4+t) S1 / (15 + 4t)`, the value after is `R_j = 2 S1` and the value before is
  `R_k = 2 S1 t / (15 + 4t) <= S1` (program
  `a_switch_state_whose_jump_covers_the_band_exists`). The single segment `[R_k, R_j]`
  contains the whole band.

So H-jump is **not** a consequence of the switch rule alone: for the labelled section the
jump segments can cover the whole band, and the covering is forced by mass ratios, not by a
degenerate corner.

**The corrected collinear equal-mass ratio.** Equal masses, order `i(0), j(a), k(a+b)`, the
current pair `{i,j}` abandoned at `g_ij = a = h b`. The labelled far radius **before** is
`R_k = a/2 + b` (the distance of `k` from the centre of `{i,j}`, the midpoint of `i` and
`j`, **not** `(a+b)/2`); **after** the switch to `{j,k}` it is `R_i = a + b/2`. The ratio is
`R_i/R_k = (2h+1)/(h+2)`, strictly between `1` and `2` (program
`the_collinear_equal_mass_switch_ratio_is_below_two`). In this model one switch never covers
the band, which is why the covering above uses other mass ratios. (One Cartesian component;
the far-body formula is the equal-mass collinear case of the Jacobi radius.)

## 2. The bounded leg: a finite decision, not a theorem (r22)

**Finitely many switches.** `s2-hysteresis-dwell-time.md` proves consecutive switches are
separated by `tau_h = (h-1)d/(2V) > 0` (J-SWITCH), so on a leg `[0, T]` with `N` switches,
`t_N >= (N-1) tau_h`; `(N-1) tau <= T` gives `N <= 1 + T/tau` (program
`the_switch_count_on_a_bounded_leg_is_bounded`). A bounded leg therefore meets only finitely
many switches, hence carries only finitely many jump segments; the grazing critical values
are finitely many (J1/J2). So the bad set is a finite union of segments and points.

**The correct statement.** On a bounded leg, H-jump is the finite check "does the finite
union of jump segments (and grazing values) cover `[S1, 2 S1]`?". It is **decidable**, but it
is **not automatic**:

* **Sufficient base case.** A single bad segment `[lo, lo+w]` with `lo <= S1` and `w < S1`
  cannot reach `2 S1` (`lo + w < 2 S1`), so a good level exists (program
  `a_single_jump_segment_shorter_than_the_band_leaves_a_good_level`). For `N > 1` segments
  the same comparison is run over the finite list; that is an algorithm, not a new
  mathematical step (its finiteness comes from the dwell time and J1/J2).
* **The correction.** With one switch, the bad set is the single segment of the covering
  state, which **covers** the whole band (program
  `a_single_jump_can_cover_the_band_on_a_bounded_leg`). So the previous pass's claim
  "H-jump holds on every bounded leg" is false, and is withdrawn.

**What this does not give.** H-jump for the labelled section **for all time**. Over infinite
time the switches can be infinite (`s2-hysteresis-dwell-time.md` §5), and the union of
infinitely many jump segments can cover the band; the count argument does not close. That
all-time statement is what section 3 supplies — for a different section.

## 3. H-jump supplied identically by a smooth relabel-invariant section (r22)

**The criterion.** Let `sigma` be any continuous section function of the **physical state
alone** — relabel-invariant, so its value before a switch equals its value after it. By
J-PHYS a switch only changes which pair is called the current binary; the three gaps keep
their values, so `sigma` does not move: the jump segment `J_k` is **empty** (program
`a_relabel_invariant_section_has_an_empty_jump_segment`). Hence H-jump holds vacuously, for
every orbit and every `S`, at all times. This is the strongest possible form of the task's
alternative "show the jump intervals do not cover `[S1, 2 S1]`": the intervals are empty.

**Use a smooth section.** The largest gap `D = max(r_12, r_13, r_23)` and the smallest gap
`g = min(r_12, r_13, r_23)` are symmetric in the pair names, so a switch does not move them
(program `the_largest_gap_does_not_depend_on_the_pair_names`,
`the_smallest_gap_does_not_depend_on_the_pair_names`). But `D` and `g` are only Lipschitz:
where two gaps tie they have a **corner** (program
`the_max_section_has_a_corner_where_two_gaps_tie`: locally `max(g1,g2) = |h|`, slope `+1`
on one side and `-1` on the other). A corner is not C^1, so the transversality predicate
`sigma' != 0` is ill-posed there. The **sum of squared gaps** `sigma = r_12^2 + r_13^2 +
r_23^2` is a polynomial, hence smooth, and symmetric in the pair names (program
`the_sum_of_squared_gaps_does_not_depend_on_the_pair_names`). It is the same object as the
polar moment of inertia about the centre of mass (program
`the_inertia_is_the_mass_weighted_gap_sum`: `sum_a m_a x_a^2 = (1/M) sum_{a<b} m_a m_b
r_ab^2`), a natural overall-size function. This is the section used for the transversality
work; `D` may still be used for a Lipschitz-only box check.

## 4. The uniform transversality bound, valid across label switches (r22)

The task asks for a uniform transversality bound that survives label switches. Three facts
give it.

1. **The section value at a crossing is switch-free.** By section 3 the relabel-invariant
   section does not move at a switch, so a crossing of `{sigma = S}` is never a jump
   crossing.
2. **Grazing is a switch-free, exact polynomial state condition.** For a gap `r > 0`,
   `d_t(r^2) = 2 r r'`, a rational polynomial in the state; `r' = 0` exactly when it
   vanishes (program `grazing_of_a_gap_is_the_exact_polynomial_condition`,
   `a_zero_polynomial_rate_is_a_grazing_crossing`). Summing over the three gaps, the section
   rate `sigma'` is the sum of the three squared-gap rates (program
   `the_rate_of_a_squared_gap_is_the_bilinear_form`), again a polynomial in the state. So
   transversality is a predicate on the physical state, independent of the label branch.
3. **The bound is the finite minimum over the label chambers.** On a compact launch box the
   crossings in a bounded window lie in finitely many label chambers, each with its own
   positive lower bound `e_b > 0` for `|sigma'|` at its crossings; the uniform bound is
   `min_b e_b > 0` (program `the_uniform_bound_is_the_positive_minimum_over_the_finite_cover`).

Because `sigma` and its rate are switch-free (facts 1 and 2), the bound computed on any one
label chamber is valid regardless of switches elsewhere on the orbit. The compactness that
produces the finite cover and the positive minimum is the named sorry J3. This is the
"uniform transversality bound valid across label switches".

## 5. The exit margin A(x), and the Lipschitz shell on the enclosure (r23)

**Definition.** `s2-exit-margin-lipschitz.md` recorded that `A(x)` is undefined in the repo
(hypothesis H-A). Fix the admitted data (masses, `d`, band constants `S1 < S_hi`) and
thresholds. For `z` in one Jacobi labelling `(i, j; k)`:

    j_E(z)      = E_ij(z) - E - theta_E,      E_ij = (1/2) n_ij |u|^2 - m_i m_j/|q|
    j_f^{ab}(z) = |r_ab x v_ab|^2 / (2 kappa_ab) - theta_ab,   ab in {ij, ik, jk}
    j_R(z)      = dist(|Y_k(z)|, Sigma_A) - theta_R,          Sigma_A = [S1, S_hi] (fixed)
    A(z)        = min( j_E(z), j_f^{ij}(z), j_f^{ik}(z), j_f^{jk}(z), j_R(z) ).

`A(z) > 0` exactly when every slot is `> 0` (program `a_positive_margin_is_every_slot_positive`),
and one non-positive slot makes `A <= 0` (program `a_nonpositive_slot_makes_the_margin_nonpositive`).
So admission of a launch is the test `A(y) > 0`, and the exit margin at an exit state is `A`
of that state. The section set `Sigma_A` is **fixed and state-independent** (this is the
replacement for H-A); for the interval, `dist(., Sigma_A) = max(0, S1 - R, R - S_hi)` is
1-Lipschitz (program `the_distance_to_a_fixed_interval_is_one_lipschitz`, composed in
`the_section_slot_composes_to_one_lipschitz`). **Only the interval case is used**, so the
previous pass's separate general-set distance `sorry` is removed.

**Hypotheses on the convex enclosure `K`, not on the section `Sigma`.** `K` is convex,
centre `c`, radius `w` (`K` inside `B(c, w)`). `Sigma` (a level or a section) is not convex,
so a chord between two admitted states can leave it; a box is convex, so the mean value
chord stays inside (program `the_convex_enclosure_keeps_its_radius`). On `K`:

* **H-box.** every gap in `[d, Delta]`, `Delta = S_hi + c_0`.
* **H-vel.** `|v_ab| <= V_ab`; sufficient that `H <= 0` on `K`, giving `V_ab^2 <= 4P/(m_min d)`
  (program `the_velocity_ceiling_from_the_energy_sign`).
* **H-label.** the far body, hence the Jacobi triple and `R = |Y_k|`, is the same on all of
  `K` (program `the_label_chamber_keeps_the_chosen_label`: a positive margin
  `R_j - lam R_i >= ep > 0` keeps the label).

**Per-slot constants and the shell.** With `c_ab = sqrt(alpha^2 + beta^2) <= sqrt 2` the row
norm of the Jacobi change, and `Delta = S_hi + c_0`:

    L_E(ab) = c_ab sqrt( n_ab^2 V_ab^2 + k_ab^2 / d^4 )       (program the_energy_slot_gradient_bound)
    L_f(ab) = c_ab Delta V_ab sqrt(Delta^2 + V_ab^2) / kappa_ab  (the_spin_slot_gradient_bound + Lagrange)
    L_R     = 1                                               (section slot; L_D = 2 if the max gap D is used)

A minimum of slots each moving by at most `Lip w` moves by at most `Lip w` (program
`a_minimum_of_lipschitz_slots_is_lipschitz`), so `A` is `Lip_j`-Lipschitz with
`Lip_j = max_a L_a`. The exact constants are an algebraic function of `1/d`, `Delta`,
`1/m_min` and the masses (no dynamical input). **Box implication.** If `A(c) >= mu_low` at
the exact rational centre and `mu_low > Lip_j w`, then on all of `K`

    A(z) >= A(c) - Lip_j |z - c| >= mu_low - Lip_j w > 0

(program `the_margin_holds_on_the_whole_enclosure`, `the_one_launch_implication`). The loss
is exactly `Lip_j w`, charged over the enclosure, with no hidden constant. This is one
launch; it does not iterate.

## 6. What is proved, what is not, and the four named sorries

**Proved (hand proof on the named sorries; the algebra is machine-checked).**

* Section 1: the exact jump law; the **refutation** of H-jump for the labelled section,
  with the jump ratio **unbounded** and an explicit covering switch state; the corrected
  collinear ratio `(2h+1)/(h+2)`.
* Section 2: H-jump on a **bounded leg** is a finite decision, **not** a theorem; the
  previous pass's false claim is withdrawn.
* Section 3: H-jump holds **identically, all-time**, for a smooth relabel-invariant section
  (every jump segment empty); the corner of `max`/`min` and the smooth polynomial
  replacement.
* Section 4: the uniform transversality bound, valid across switches (switch-free value,
  switch-free grazing predicate, finite positive minimum).
* Section 5: `A(x)` defined; the per-slot constants; the box implication on the convex
  enclosure.

**Named `sorry`s (`--sorries` lists exactly these four).**

* `the_analytic_flow_and_finite_critical_values` — J1/J2: analytic flow
  (Cauchy-Kovalevskaya) and the identity theorem for zeros (finitely many critical values on
  a compact window). Textbook.
* `the_analytic_implicit_function_theorem_and_the_finite_cover` — J3: analytic IFT, IVT,
  finite subcover. Textbook.
* `the_gradient_formulas_and_mean_value_inequality` — J-MV: the three gradient formulas and
  the mean value inequality on the convex `K`. Textbook.
* `the_label_and_box_checks_are_finite` — J-BOX: H-box, H-vel and H-label reduce to finitely
  many exact rational inequalities on the box describing `K`. Textbook.

**The precise obstruction (why the labelled section cannot be salvaged in general).** For
the labelled far radius `R_far` the switch count is unbounded on an infinite horizon
(`s2-hysteresis-dwell-time.md` §5: the switch times are locally finite but may be infinite).
Whether the countable union of jump segments `J_k` covers `[S1, 2 S1]` is therefore not a
statement about finitely many objects unless a finite subfamily already covers; certifying
that it does **not** cover needs all-time information. H-jump for the labelled section is a
`Pi_1`-shaped hypothesis, not a finite certificate. The smooth relabel-invariant section
makes every `J_k` empty, so the hypothesis is **discharged rather than verified** — the
strongest form of the task's alternative. This is why the supply of H-jump is by a change of
section and not by a bound on the labelled jumps.

**Not proved and not claimed.**

* H-jump *all-time for the labelled section*: false in general (section 1). It is supplied
  only for a relabel-invariant section (section 3).
* A uniform transversality bound for a **family** of starts beyond the finite window (the
  lead leaf's D2/D3). Section 4 gives the finite cover; the all-time version is open.
* Any all-time tail `NB(d, S1)`, invariant circle, or contraction of the section return map.
* That `A > 0` holds for any specific rational start: `A` is a formula, and the one-launch
  implication is conditional on `mu_low > Lip_j w` at that start and on H-box/H-vel/H-label.
* Any iteration of the loss `Lip_j w` over many switches. The sum of independent error
  bounds can diverge; that is the separate switch-history obligation (core c1).

## 7. The H interface

This leaf has no H dependency and calls no H result proved. Where an outside-H S2 claim needs
an all-time floor inside the polar band, the exact interface is the sibling's: the
invariant-tail argument (H21-H5, core c5) must supply the all-time spin/gap floor (or the
equivalent bounded diameter). Given that, the finite engine here (the section with H-jump
discharged, the exit margin `A`, the box lemma) is what it consumes. The H leaves `h-*`,
`r3-*`, `h4-*`, `CORE-H-*` are not touched. The all-time tail `NB(d, S1)` is the open core,
left to the H / core-c5 work.

## 8. Checks run

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-s2-tail-exit-section-hjump.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s2-tail-exit-section-hjump.chem.py
uv run ruff check three_bodies/leaves/b4-s2-tail-exit-section-hjump.chem.py
uv run ruff format --check three_bodies/leaves/b4-s2-tail-exit-section-hjump.chem.py
```

`chemlean` reports:

    b4-s2-tail-exit-section-hjump: jump law corrected; covering refutation;
    unbounded jump ratio; H-jump on a bounded leg is a finite decision, not a theorem;
    H-jump supplied all-time by a smooth relabel-invariant section;
    A(x) Lipschitz shell (4 sorries)
    three_bodies/leaves/b4-s2-tail-exit-section-hjump.chem.py: not finished
    (36 theorems; resting 4 on sorry, 26 on assumptions)

`--sorries` lists exactly the four named in section 6. The 26 "on assumptions" are the
theorems stated under their `given` hypotheses, which is how a conditional identity is
written, not gaps. `ruff check` and `ruff format --check` pass. Full checks (`ruff`
repo-wide, `pytest`, `--sorries` on `general_theorem.chem.py`) belong to the final judge and
were not run here; no file there changed. No float run is used. No other file was edited.
Nothing was committed.
