# b4-x-integration-s2-tail (second pass): the S2 infinite compact tail

Group **x-integration**. This leaf attacks the S2-tail lemma of the non-H fleet. Program:
[b4-x-integration-s2-tail.chem.py](b4-x-integration-s2-tail.chem.py)
(`uv run chemlean FILE`: "not finished (30 theorems; resting 10 on sorry)", no error;
`--sorries` lists the ten named steps of §9). No float enters any claim.

Residual ids covered: **x-integration-r35** (S2 tail), **-r36** (Q_II), **-r37** (183 ungated
levels), **-r39** (exit section / H-jump), **-r41** (infinite switches). The letters are read
from `B-NONH-AUDIT.md` §11 r35-r41.

**Status: reduced. `strict_closed = false`.** The first pass reduced S2 to the spin floor and
proved (I1), (I2) plus three interface fixes. **This pass does not repeat that reduction.** It
adds four things and corrects one:

1. **§2 Correction.** The reduction "NB ⟺ spin floor" is, as stated, only the implication
   spin-floor ⟹ NB. The converse is **false** at the level of the pointwise inequality that
   proves it (checked exactly). So the spin floor is a **sufficient** target, not the same
   question; a refutation of the spin floor would not refute S2(b).
2. **§4** an exact rational state, in the region, whose **nearest pair has spin exactly 0**; so no
   state function floors the spin (machine-checked).
3. **§5 Correction.** The switch-isolation lemma is made correct in the degenerate case where two
   gaps are **identically equal** (machine-checked case split).
4. **§7 Sharpening.** Statement P becomes, for masses with no rational homographic state, the
   statement that the **floored rational set is empty**; the test is a finite exact computation
   (done here for masses (1,2,3)).

The single open content remains the S2(b) floor (`NB(d,S1)`), equivalently Q_II / Q_drift /
Statement P; it is left named and is not weakened. No theorem is bent.

## 1. Setting and the exact obligation

`G = 1`, exact rational masses, an exact rational start, `E = -W < 0`, `L != 0`, `NOHIT(d)` (every
gap `>= d > 0` for all `t >= 0`), and a diameter bound (`R <= S1`, `R` the far distance of the
nearest pair). `NB(d,S1)(y)`: for all `t >= 0`, `gmin >= d` and `R <= S1`. S2(b) asks for a finite
certificate of `NB(d,S1)`, checkable in finitely many exact operations, for every rational `y` of
that fate.

`r2-g3-s2-tail-floor-invariant` Prop 1: on a forward orbit with `E` fixed, diameter `< S`, and no
collision, `(a)` `gmin(t) >= d > 0` for all `t >= 0` **iff** `(b)` the orbit closure lies in the
non-collision phase space (and is compact there). So the whole content of `NB` is: **the orbit does
not accumulate on the collision set.**

## 2. The reduction is one-directional (correction)

**Lemma 1 (valid; re-derived).** Let `{i,j}` be the kept pair with gap `r`, pair spin
`ell = mu (q x v)`, and `K = kappa + m_far (m_i + m_j) h` (`kappa = m_i m_j`, `h > 1` the
hysteresis/label factor, from the Jacobi split `E = E_pair + K_out + U_int` with `K_out >= 0`).
Then `ell^2 <= 2 mu K r`. Hence a **spin floor** `|ell| >= sigma_0` gives the **gap floor**
`r >= sigma_0^2/(2 mu K) = d`.

*Proof.* Lagrange's identity `|q x v|^2 <= r^2 |v|^2`; the split with `E < 0` gives
`(1/2) mu |v|^2 <= K/r`. Multiply. Program:
`the_spin_floor_gives_the_gap_floor`, `the_spin_floor_formula_sample`. QED

**Correction.** The first pass wrote "the gap floor gives a spin floor only through the same
inequality. The two questions are the same question." That converse is **not** a consequence of
Lemma 1: the inequality is an **upper** bound `ell^2 <= 2 mu K r` on the spin in terms of the gap,
so it can give no lower bound on `ell` from a gap floor. Explicitly, the state `q = (1,0)`,
`v = (2,0)` has `r = 1 > 0` and `q x v = 0` (program
`a_floored_gap_does_not_force_a_spin_floor`): a gap floor at `r >= d` coexists with zero spin. The
same holds in the whole chain (`r2-g3-s2-tail-floor-invariant` Lemma 2 and Corollary 3 are the
*same* direction: "no gap floor ⟹ spin → 0" is the contrapositive of "spin floor ⟹ gap floor").

**Corrected statement.** The spin floor is a **sufficient** condition for `NB(d,S1)`:

    |ell_P(t)| >= sqrt(2 mu_max K d) for all t   ⟹   NB(d,S1).

Consequences the parent must use:

* proving the spin floor **closes** S2(b);
* **refuting** the spin floor does **not** refute S2(b): `NB` can hold with a vanishing spin;
* the true necessary-and-sufficient form of `NB` is §1(b), the compactness statement (no
  accumulation on the collision set), not the spin floor.

**The converse, stated exactly.** To recover an equivalence one needs the extra step

> **(CC)** a zero-spin nearest pair at gap `>= d` forces a collision (the tide cannot deflect a
> radial pair so that it misses).

`(CC)` is neither proved by Lemma 1 nor anywhere in the tree; it is named
`the_converse_reduction_needs_the_collision_argument` and left open. It is plausible (an exactly
radial Kepler pair plunges to `r = 0`; the only escape is the tidal torque making `ell` nonzero
again) but it is a genuine dynamical statement, not the inequality. Until `(CC)` is proved, the
residual is `NB` **or** the spin floor, not `NB` iff the spin floor.

## 3. The spin floor is the hard content, and no soft route reaches it (kept, assembled)

On one binary period the spin torque is of order the tide; summed over periods the total variation
**diverges** whenever the spin sits near its floor (`m1o-no-summable-shortcut`,
`m1o-reentry-same-pair-gap-floor`: loss `C S^{-3/2}` per trip, constant in the trip index). No
**monotone** quantity helps: `m0-tail-spin-floor` Corollary B' proves a continuous certificate that
falls strictly along the flow on a set of positive measure cannot exist (it is a first integral
there). A **continuous explicit bound** `f(state)` is impossible where the start is a limit of
hitting starts (`m0-tail-spin-floor` Theorem E). A **robust (open) certificate** needs a floored
past (`s2-compact-tail-omega-limit` Theorem R, reassembled here as
`a_measure_preserving_forward_invariant_set_is_backward_invariant`). So every certificate class in
the non-H tree fails to reach the floor; the surviving object is a thin, non-semialgebraic
invariant set through the start (§7), which is the subtree-H interface.

## 4. The region has a zero-nearest-spin state (new, exact)

**Proposition 2.** The S2 region `{gmin >= d, R <= S1}` contains, for `d = 1`, `S1 = 11`, an exact
rational state whose **nearest pair has spin exactly 0**. Masses `(1,1,1)`: bodies 1,2 at
`(-1,0)`, `(1,0)` with zero velocity; body 3 at `(0,10)` with velocity `(1,0)`. Then `r12 = 2` is
the least gap (`r13^2 = r23^2 = 101 > 4`), the pair `{1,2}` has `v12 = 0` so `q12 x v12 = 0`, the
diameter is `sqrt(101) < 11`, and `L = -10 != 0`.

*Proof.* Exact arithmetic on squares (no square roots). Program
`the_region_contains_a_zero_spin_nearest_pair_state`. QED

So **no function of the state floors the nearest-pair spin** on the region. The floor, if it holds,
is an orbit property, confirming §3. (This complements W1 of `b4-m2-transfers-b5-spin-floor`, read
through `b4-r-return-spin-floor-nb`.)

## 5. Switch isolation, corrected for the degenerate case

The first pass (§7 there) argued that switch times are isolated because `r_ab - r_ac` is a
"nonzero analytic function". It did not handle the case where the difference is **identically
zero** on an interval. **Corrected Lemma 3.** On the compact tail, `NOHIT(d)` keeps the orbit off
collisions, so every gap is real analytic in `t` (J-AN); the difference `f = r_ab - r_ac` is real
analytic, and on any compact window one of two holds:

* `f` is not identically zero: its zeros are isolated and finite (a nonzero analytic function has
  finitely many zeros on a compact interval). Every nearest-pair switch is at a zero of `f`, so
  there are finitely many switches;
* `f` is identically zero on a subinterval: there `r_ab = r_ac`, the two gaps are equal, the
  nearest-pair label is a **tie**, and no **isolated** switch occurs inside that subinterval.
  Off the tie interval the first case applies.

Either way the number of switch times in any compact window is finite. Program:
`a_nonzero_polynomial_gap_difference_has_finitely_many_switches` (a nonzero cubic has at most
`3` sign changes on any grid) and `two_identically_equal_gaps_switch_no_isolated_time` (a block of
equal gaps adds no isolated switch). The conclusion of the first pass is unchanged; only its
assumption is removed.

## 6. The three interface fixes (kept, pointers)

* **(Sw) retirement (r37).** The margin D degrades to is the **turn** margin
  `u* = 104 B_min/(441 Sigma)` (B5 Theorem 4.1, `MG <=> BR <=> bounded diameter`), read off the
  turn radius `Sigma = sup R_n`, a **state function**; so the 183 ungated levels' fact `u_Q < 0`
  (a switch-state fact) is off D's path. Program: `the_turn_margin_pinch_arithmetic_holds`,
  `the_183_ungated_levels_are_most_of_the_195`,
  `a_turn_margin_does_not_depend_on_the_switch_history`. **Proviso (named, not discharged):** valid
  only if the S1 drift leaves can use the turn margin `u*` in place of a carried launch margin
  (B5 §7; J-B45). Not checked here.
* **H-jump (r39).** Take the exit section on `D =` the largest gap. `D` is continuous (max of
  continuous functions) and does not jump at a label switch; and by J-TOL it differs from the far
  distance `R` by at most the smallest gap `<= P/e`. Programs:
  `the_largest_gap_is_continuous_across_a_switch`,
  `the_far_distance_and_the_diameter_differ_by_at_most_the_gap`. The **quantitative** transversality
  bound (D3 of `s2-transversal-exit-section`) is not supplied by countability and stays open; a
  verified interval lower bound at a finite exit suffices for one launch.
* **Switch accumulation (r41).** Lemma 3 (isolated/finite per window) with the transit length
  `c = (h-1) d / V` of `m2-infinite-switches-time` gives `N(T) <= V T/((h-1) d)`, so infinitely
  many switches accumulate only at `t = infinity` and cannot refute the compact tail. Programs:
  `separated_times_in_a_window_are_at_most_linear`, `the_switch_count_grows_at_most_linearly`.

Per-launch exit-margin Lipschitz (r39, assembled): `s2-exit-margin-lipschitz` gives the box lemma
`mu_low > Lip_j w => mu > 0` with explicit constants
`L_E^2 = c_ab^2(n_ab^2 V_ab^2 + k_ab^2/d^4)`, `L_f = c_ab D V sqrt(D^2+V^2)/kappa_ab`,
`L_R = 1` (program `the_exit_margin_lipschitz_constants_are_exact`: `L_E^2 = 2`, `L_f = 60` at the
samples), on the one calculus `sorry` of that leaf.

## 7. Statement P sharpened: the rational-emptiness form (new)

Under C3\* (open), `c5-s2tail-C4` Theorems 1-2 give `Cert_K = R ∩ H`, so class-K completeness is
the pivot (**program** `the_pivot_equivalence_holds_on_every_finite_model`):

    Dec_K  ⟺  P,     P : R(d, S1) ∩ Q^8 ⊆ H,   H = the homographic set.

**Sharpening.** If the masses admit **no rational homographic state** — i.e. `H ∩ Q^8 = ∅` — then
`P` is no longer "find a homographic certificate"; it is the statement that the floored rational
set is **empty**:

    P  ⟺  R(d, S1) ∩ Q^8 = ∅    ⟺    every rational start with L != 0, E < 0 hits or launches.

*Proof.* `R ⊆ H` with `H = ∅` forces `R ∩ Q^8 = ∅`; conversely `R ∩ Q^8 = ∅ ⊆ H`. Program:
`with_no_homographic_rational_state_the_pivot_is_the_emptiness_of_the_floored_set`. QED

**The exact test for `H ∩ Q^8 = ∅`.** A rational homographic state is Euler (collinear) with a
rational ratio (`c5-s2tail-C4` Corollary 3: Lagrange states are never rational). So `H ∩ Q^8 = ∅`
**iff** none of the three collinear Euler quintics (one per middle body) has a rational root. For
masses `(1,2,3)` the three quintics are
`3x^5+8x^4+7x^3-10x^2-11x-4`, `3x^5+7x^4+5x^3-11x^2-13x-5`, `4x^5+9x^4+6x^3-9x^2-12x-5`,
and by the rational-root theorem none has a rational root (program
`masses_1_2_3_have_no_rational_euler_configuration`; the arithmetic was independently re-checked).
So for these masses `H ∩ Q^8 = ∅` and `P` is the emptiness of `R(d,S1) ∩ Q^8`.

**Redirect for the parent.** For masses with no rational homographic state (this exact test), S2(b)
does **not** require a homographic certificate. Class-K completeness is equivalent to the
**arithmetic emptiness** statement: no rational start is a compact tail. From the parent's side the
task is now exactly one of:

* prove every rational start with `L != 0`, `E < 0` hits or launches (then `R(Q) = ∅`, class K is
  vacuously complete, S2(b) is decided by the finite search of §1);
* or exhibit one rational compact-tail start: this **refutes P**, so class-K can never be complete,
  and the certificate must be a non-semialgebraic object (an analytic invariant torus or a stable
  manifold through an exact rational point; `c5-s2tail-C5` §5, `b4-r-return-spin-floor-nb`).

For general masses the same argument reads: `P` holds iff no rational compact-tail start is
non-homographic, so the whole pivot is decided by the answer to "is `R(d,S1) ∩ Q^8 ⊆ H`", a single
arithmetic question about the compact-tail set.

**What is not decided.** `P` itself, in both directions, and C3\*. No rational compact-tail start
is produced or excluded. Kind O is impossible on a compact tail (program
`the_compact_tail_cannot_be_kind_o`), so `Q_II` = whether every no-hit no-departure Case-II orbit
is a compact tail; over the reals this is very likely false (conditional on unread GMPS), but for
exact rational starts it is open and reaches no rational start.

## 8. Assembly, and detected omissions

| Residual | What this leaf supplies |
| --- | --- |
| r35 (S2 tail) | §2 (reduction direction corrected; `(CC)` named), §3 (no soft route), §4 (zero-spin state). |
| r36 (Q_II) | §7 (kind O impossible on the compact tail; `Q_II` = the compact-tail question). |
| r37 (183 ungated levels) | §6 ((Sw) retired as an interface input, proviso named). |
| r39 (exit section / H-jump) | §6 (H-jump discharged by a continuous section; D3 open). |
| r41 (infinite switches) | §5 (switch isolation corrected), §6 (linear count; accumulation at `t = infinity`). |

Cross-node inputs unchanged: `S1 & S2 => S` needs DR on the launch and this leaf's `NB(d,S1)`;
`R & M <=> bounded diameter` still goes through B5 and §7; the other implications are as in
`b4-x-integration-compact-tail` §8.

**Omissions detected in the other ten groups (from the indexes, checked against bodies).**

1. The **"spin floor = NB" equivalence is not proved anywhere** in the fleet — not here, not in
   `r2-g3-s2-tail-floor-invariant`, not in `CORE-c5-s2tail` §6 ("equivalent to NB"). Every file
   proves the same one direction. §2 supplies the correction and names `(CC)`.
2. The **switch-isolation lemma** was assumed nonzero in the first pass; §5 fixes it. No other leaf
   handles the tie case.
3. **No assembly program exists**: every leaf is standalone; the nine cross-node implications are
   prose (`B-NONH-AUDIT.md` closing). This leaf is prose plus finite models, not an import.
4. **Unread sources** naming the open question (GMPS §§5,7,9-12; Fejoz; Zhao; Herman; Moeckel;
   Pila-Wilkie) are all bound as `sorry`s; nothing here rests on them.

## 9. What is shown, and checks run

| Piece | Status |
| --- | --- |
| Lemma 1: spin floor ⟹ gap floor, formula `d = sigma_0^2/(2 mu_max K)` | **proved** (program + hand) |
| §2 correction: the converse fails at the inequality level | **proved** (`a_floored_gap_does_not_force_a_spin_floor`) |
| (N1) no floor from the integrals (Pythagorean family, `k = 1..40`) | **proved** (exact) |
| §4 a zero-nearest-spin state in the region | **proved** (exact) |
| (I2) a robust certificate needs a floored past | **proved** on J-LIO; counting core machine-checked |
| §5 switch isolation, including the tie case | **proved** on J-AN; two finite models |
| §6 (Sw), H-jump, switch accumulation | **proved** on J-AN, J-TOL, J-B45; D3 and the S1 feed **open** |
| §7 class-K pivot; `H ∩ Q^8 = ∅` for (1,2,3) | **proved** on J-C4; C3\* **open** |
| `(CC)` the converse reduction (gap floor ⟹ spin floor) | **open** (named `sorry`) |
| (T) spin floor / `NB(d,S1)` | **open** (named `sorry`) |
| (Q_II) kind O empty in Case II for rational starts | **open** (named `sorry`) |
| Statement P | **open** (named `sorry`) |

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-x-integration-s2-tail.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-s2-tail.chem.py
```

Both report: "not finished (30 theorems; resting 10 on sorry)", no error. The ten named steps are
`the_flow_is_analytic_off_collisions`, `liouville_keeps_the_level_measure`,
`the_far_body_pull_is_concave_beyond_the_section`, `the_turn_dichotomy_and_pinch_hold`,
`the_case_two_gmps_bootstrap`, `the_class_K_barrier_needs_C3_star`,
`the_converse_reduction_needs_the_collision_argument`, `the_spin_floor_for_all_time_is_open`,
`is_kind_O_empty_in_case_II_is_open`, `statement_P_is_open`. The twenty theorems that pass on exact
arithmetic or finite models are listed by name in the program. No float literal appears.

`status = reduced`, `strict_closed = false`. Nothing weakens a theorem, widens a bound, drops a
case, or treats a refutation as closure. `uv run ruff check` and `uv run ruff format --check` pass
on this file. Not run (as instructed): `pytest`, `--sorries` on `general_theorem.chem.py`.

## 10. Sources, and joins made by reading

| Source | Status | Used for |
| --- | --- | --- |
| `CORE-c5-s2tail.md` (all) | **read in full.** | §3 the open pieces; §7 Statement P. |
| `B-NONH-AUDIT.md` §4, §11 | **read.** | Residual ids r35-r41; "no assembly exists". |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | **read.** | The tree, the hard cores, "What remains ranked". |
| `s2-compact-tail-omega-limit.md` (all) | **read in full.** | Theorem R; Prop 1/2 of §1-4. |
| `r2-g3-s2-tail-floor-invariant.md` (all) | **read in full.** | Lemma 2, Corollary 3, Prop N1, Prop 5. |
| `m0-tail-spin-floor.md` (all) | **read in full.** | Theorem B, Corollary B', Theorem E, Lemma S. |
| `c5-s2tail-C4-...force-a-classical-family.md` (all) | **read in full.** | Theorem 1-2, Corollary 3, the Euler quintic. |
| `b4-r-return-spin-floor-nb.md`, `b4-r-return-case-two-dichotomy.md` (all) | **read in full.** | Theorem L; `Q_II = Q_drift`; W1. |
| `b4-x-integration-compact-tail.md`, `b4-x-integration-fix-s1-s2-drift.md` (all) | **read in full.** | The sibling integration; the coverage completion. |
| `s2-transversal-exit-section.md`, `s2-exit-margin-lipschitz.md`, `m2-infinite-switches-time.md` | **read.** | H-jump, (H-simple); Lipschitz; transit length. |
| `b4-r-return-q-ii-case-two.md` (head) | **read.** | The finite-order obstruction to Q_II. |
| GMPS (arXiv 2207.14351), Zhao, Fejoz, Herman, Moeckel, Pila-Wilkie, Meyer, Chazy, McGehee | **quoted only, not read.** | Named where they bound the open question. Nothing rests on them. |
| notes 107, 183, 184 | **not read.** | Subtree H; nothing here rests on them. |

Joins that no program checks (each a named `sorry`): **J-AN** (real analyticity off collisions and
finite zeros on compacts), **J-LIO** (Liouville invariance on the regular level; Theorem R),
**J-FP** (`R'' < 0` beyond `S1`, read from `fact_what_is_left`), **J-B45** (B4/B5 turn dichotomy and
pinch), **J-M2** (the note-107 gate and Case-II bootstrap), **J-C4** (C3\* and the class-K
barrier), **J-TOL** (the largest gap and the far distance differ by at most the smallest gap),
**(CC)** (the converse reduction). Textbook facts quoted, not read from a source: Painleve, the
1-D analytic Sard theorem, the mean value inequality, the analytic implicit function theorem.
