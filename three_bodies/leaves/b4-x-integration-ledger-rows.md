# b4-x-integration-ledger-rows: the six non-clearance ledger rows L, K, Rt, Z, E, W

Group **x-integration**. Owns the inventory residuals **x-integration-r12** (L), **-r13** (K),
**-r14** (Rt), **-r15** (Z), **-r16** (E), **-r17** (W) and the audit's "t1 ledger; t1 induction"
(**-r81**, **-r82**) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11 ("clearance C; ledger L, K,
Rt, Z, E, W"). Program: [b4-x-integration-ledger-rows.chem.py](b4-x-integration-ledger-rows.chem.py)
(`uv run chemlean`: "not finished (24 theorems; resting 1 on sorry, 4 on assumptions)"; `--sorries`
lists the single status theorem of section 9; `ruff check` and `ruff format --check` clean).

This leaf **supersedes** the earlier `b4-x-integration-fix-t1-ledger-rows.*` (the fleet's coverage
fix, which repeated the same residuals r12–r17 plus r81/r82) and it **consolidates** its own earlier
version: one leaf now owns r12–r17, r81, r82. The verifier-ledger leaf still owns clearance **C**
(residual r11). New against both earlier files is the **K–Z–Rt collapse** (section 3): the three
STAY-side letters are three faces of one statement, so they are one obligation and not three.

## Status

**reduced.** The lemma asks for a proof of the six rows, or for a precise impossibility that
redirects the parent. No row is proved on the true orbit — all six are OPEN in
[t1-hypothesis-ledger](t1-hypothesis-ledger.md). What is proved here:

- the six letters own exactly the 15 promise-open rows, C the 5 more of the total reading, so the
  ledger statement **is** the conjunction of the six letters with C (section 2);
- **the collapse** (section 3): on the class where Rt holds (the turn sequence exists with the turn
  sandwich), `K ⇔ Z`, and `Rt` joins them, so the three STAY-side letters are one obligation,
  `sup R < ∞`. This is the parent assembly the group was asked for, and it is new;
- **one** robust-enclosure obstruction covers K, Rt and Z together (section 4; `r2-g4-ledger-K5`
  Proposition N, quoted);
- **L is not a STAY letter** (section 5): it is the launch layer shared by STAY (S2, M1) and PARTING
  (P1), and its next-launch pair is not a function of the re-entry pair — it is the S2 conclusion;
- a precise impossibility for **E** (no open test certifies equality; section 6) and for **W**
  (returns do not imply peaks; section 6);
- the six letters split by fate into three branch-problems plus the shared launch (section 7).

`strict_closed = false`: the six rows are open, and every model theorem is joined to the flow by
hand joins J-SANDWICH, J-CONC, J-VOL, J-L4, J-FATE, J-JZ, J-C3.

## Sources, and whether I read them

| Source | Status |
| --- | --- |
| `LEAF_B.md`, whole file | read |
| `t1-hypothesis-ledger.md`, whole file | read |
| `t1-invariant-set-induction.md`, whole file | read |
| `B-NONH-AUDIT.md` section 11 (r1–r99) and the totals | read |
| `ROUND2.md`, `CONTINUE.md`, `three_bodies/leaves/README.md` | read |
| `CORE-c1-drift.md`, `CORE-c2-m1.md`, `CORE-c3-p2.md`, whole files | read |
| `r2-g4-ledger-K5-invariant-set-closure-decidable.md`, whole file | read (Prop. N, Cor. N3) |
| `b4-x-integration-ledger-rows.md`, `-fix-t1-ledger-rows.md` (the superseded pair) | read |
| `m0-confinement-bound.md`, `m0-dichotomy-last-trip.md` | headers read (F1: R concave on a trip) |
| `p2-equality-is-stable-manifold.md`, `o1-rational-peak-obstruction.md`, `o6-peaks-diverge-along-cycle.md` | headers read |
| `b4-x-integration-uniform-margin.md`, `-reentry-launch.md`, `-compact-tail.md`, `-final-leg.md` | headers read (the overlap claims) |
| `c1-a1` (turn sandwich `275/686`, `345/343`), `r2-g4-ledger-K6` | **quoted only**, via CORE-c1-drift |
| `r2-g4-ledger-L4`, `-L1`, `c3-p2-s2-l6` Theorem R, `r2-g5-p2-no-open-certificate` | **quoted only** |
| notes 16/41/108/132/178/182/179, GMPS, Herman, McGehee, BFM, Pila-Wilkie, Chazy | **not read**, quoted only by `LEAF_B.md` and the `CORE-*`; nothing here rests on them |
| chemlean `docs/specs/language.md` | read |

## Joins made by reading, not by any program

* **J-ROW.** Every row (id, status, node, group) is my reading of `LEAF_B.md`,
  `t1-hypothesis-ledger.md` and the audit. A status is a claim about the repo, not a theorem.
* **J-NOHIT.** `NOHIT(x, d)` is `r12, r13, r23 >= d` for all `t >= 0` (`the_end_state.chem.py`
  line 11). Used only in the words of the row statements.
* **J-SANDWICH.** At every far turn `(275/686) B <= u_n R_n <= (345/343) B`. This is `a1`
  (proved-conditional) and `K6`; the constants are quoted, not re-derived. `u_n` is the turn margin
  `I(t_n) - E`, `R_n` the turn radius, `B` the pair binding.
* **J-CONC.** `sup_{t>=0} R(t)` is attained at the turns: `R` is concave with at most one turn on
  each trip (`m0-dichotomy-last-trip`, F1), and the segment before the first launch is compact. So
  `sup_t R(t) < ∞` iff the turn radii `R_n` are bounded.
* **J-VOL.** The first-return map of a Hamiltonian flow keeps volume (Liouville); a robust enclosure
  check needs its certified image strictly inside its box. The continuous statement is Proposition N
  of `r2-g4-ledger-K5` (read, quoted, not re-proved).
* **J-L4.** `r2-g4-ledger-L4`: the re-entry box decides the **re-entry** pair, not the next
  launch's, which is the S2 conclusion `next_launch_pair_is_the_s2_conclusion` (quoted).
* **J-FATE.** A start has exactly one fate among B, P, O (`general_theorem.chem.py`, the split of
  `fact_what_is_left.chem.py`); the three outputs are disjoint.
* **J-JZ.** `LEAF_B.md` lines 7–8: "finite integration, however long, is evidence only up to its
  certified endpoint unless joined to a theorem about the future."
* **J-C3.** `c3-p2-s2-l6` Theorem R: no robust verifier accepts a P start; `Sigma = {Delta = 0}` has
  empty interior (`r2-g5-p2-no-open-certificate-for-equality`). Quoted.

## 1. The six rows, exactly

The ledger of `t1-hypothesis-ledger.md` has 40 rows. The 15 OPEN rows of the promise reading are the
six obligations below; the total reading adds the 5 clearance rows, whose single obligation is C.

| Row | OWN rows | Exact statement | Blocking step |
| --- | --- | --- | --- |
| **L** | `S2.NEXT_LAUNCH`, `M1.REENTRY_LAUNCH`, `P1.LAUNCH` | From an admitted inward crossing of the true orbit of x, produce in finitely many exact steps a certificate that the next outward launch lies in the admitted set, **including the pair identity**. | The pair at the next launch (`next_launch_pair_is_the_s2_conclusion`, `r2-g4-ledger-L4`); completeness of the return enclosure (`r2-g4-ledger-L1`). |
| **K** | `M1.MARGIN_COMMON`, `M1.TRIP`, `M2.FINITE_CHANGES` | One `u_* > 0` and one constant set that bound every turn, for every trip index, across pair changes — **not** by summing per-trip losses. | A non-summable invariant / monotone quantity, or the c1/c2 core. |
| **Rt** | `R.TRIP`, `R.SPACE_EQUAL_MASS` | R's hypotheses (notes 132/178/182) at every later crossing, with constants that do not drift in the radius, including the equal-mass spatial case. | The grid route is dead (`r3-grid-approximation`, condition CH may fail); note-179 spatial case unaudited. |
| **Z** | `M0.RADIUS_ALL_TIME` | A finite exact check that no later passage beyond `S1` happens. | An all-time invariant — a prefix search cannot do it. |
| **E** | `P2.EQUALITY`, `P2.EXACT_STATE` | An exact test of equality at the critical speed, or another finite proof that one body departs with speed tending to 0. | An exact closed condition; no robust test can do it. |
| **W** | `O1.ITINERARY`, `O1.RETURNS`, `O2.PEAKS_UNBOUNDED`, `O3.TRANSITIONS` | A finite rule, checked on the rational x, that forces infinitely many returns **with unbounded peaks**. | A rational start with the divergence certified **separately** from the returns. |

## 2. The ledger is the conjunction of the six letters with C; the map and the overlaps

Checked in the program (`the_six_letters_own_the_fifteen_promise_open_rows_and_nothing_else`,
`the_ledger_statement_is_the_conjunction_of_the_six_letters_and_clearance`): the six classes are
pairwise disjoint, their union is exactly the 15 OPEN rows of the promise reading, and adding C gives
exactly the 20 OPEN rows of the total reading. Hence "no row is only assumed" is, word for word, the
conjunction `L and K and Rt and Z and E and W` (and, total reading, `… and C`).

The audit prints r11–r17 as one line with no letter attribution. This leaf supplies the map
(`the_canonical_residual_map_assigns_r11_to_r17`): `r11 = C, r12 = L, r13 = K, r14 = Rt, r15 = Z,
r16 = E, r17 = W`; coverage is complete (`the_canonical_residual_map_assigns_r11_to_r17`).
The overlap the earlier fleet carried — `reentry-launch` reading r12 as "c1 drift carry",
`compact-tail` reading r15 as "a ledger row", `final-leg` reading r14 as "ledger row Rt" — is
settled by the canonical map; nothing in those files is edited (headers read).

## 3. THE COLLAPSE: K, Rt and Z are one obligation, `sup R < ∞`

This is the parent assembly the group was asked for, and it is new: both earlier versions of this
leaf and the fix leaf read the six rows as independent.

On the class where **Rt** holds (the far-body turn radii `R_n` exist for every `n` and the turn
sandwich J-SANDWICH holds), let
`K` mean `∃ u_* > 0, ∀n: u_n ≥ u_*` (the margin letter) and let `Z` be `sup_{t≥0} R(t) < ∞` (the
radius letter, with a suitable `S1`). Then:

> **Theorem (the collapse).** `K ⇔ (sup_n R_n < ∞) ⇔ Z`. The three STAY-side letters K, Rt, Z are
> three faces of the single statement "the diameter is bounded", so they stand or fall together.

*Proof.* `(K ⇒ bounded radii)` From `u_n ≥ u_* > 0` and the sandwich upper bound `u_n R_n ≤ C_HI B`,
`R_n ≤ C_HI B / u_*` for every `n`, a finite bound. `(bounded radii ⇒ K)` From `R_n ≤ R_max` and the
sandwich lower bound `C_LO B ≤ u_n R_n`, `u_n ≥ C_LO B / R_max =: u_* > 0`. The round trip maps a
finite bound to a finite bound (it scales by `C_HI/C_LO > 0`), so finiteness is preserved. Finally
`sup_n R_n < ∞ ⇔ sup_{t≥0} R(t) < ∞` by J-CONC. QED.

The two inequalities are shown in the program for a **generic** turn (the unknowns quantify over the
index `n`), with the real constants `C_LO = 275/686`, `C_HI = 345/343`, `B = 1`:
`a_uniform_turn_margin_forces_a_uniform_turn_radius_bound`,
`a_uniform_turn_radius_bound_forces_a_uniform_turn_margin`. The two sides are exhibited exactly by
`a_vanishing_margin_family_has_unbounded_turn_radii_and_no_floor` (`R_n = n`, `u_n = C_LO/n`: the
sandwich holds, the radii are unbounded, the margins have no positive floor) and
`a_uniform_radius_family_has_a_positive_margin_floor` (`R_n ≡ R_max`, `u_n ≡ C_LO/R_max`).

**Redirect.** K and Z are not two problems, and neither is Rt: all three reduce to `sup R < ∞`,
which is exactly the conjunction "R and M" of `LEAF_B.md` (bounded diameter) and is hard core c1/c2.
So the fleet should not close K, Rt and Z on three separate tracks; a certificate for any one of the
three is a certificate of the bounded-diameter property.

## 4. One robust-enclosure obstruction covers the trio (J-VOL)

A robust certificate for `sup R < ∞` needs the certified image of its box strictly inside the box
(for Z the box holds the bounded orbit; for K the uniform margin; for Rt the radius bound). The
first-return map keeps volume (Liouville), a volume-keeping map of a finite set is a bijection, and
no bijection maps a set into a proper subset of itself
(`a_volume_preserving_finite_map_cannot_shrink_a_set_into_a_proper_subset`,
`one_robust_enclosure_obstruction_covers_the_three_stay_letters`). So **one** obstruction covers
K, Rt and Z: their finite certificate can pass only on a tail (a never-returning orbit), and on a
returning orbit the invariance must come from a tight analytic argument (a first integral, a
symmetry, an invariant manifold). The continuous statement is Proposition N of `r2-g4-ledger-K5`,
read and quoted. Joined by J-VOL.

## 5. Row L: the shared launch layer, not a STAY letter

L reads `S2.NEXT_LAUNCH` (STAY), `M1.REENTRY_LAUNCH` (STAY) and `P1.LAUNCH` (PARTING). So the launch
admission certificate is needed by both branches, and L is **not** one of the three STAY-side letters
of the collapse (`the_launch_letter_L_straddles_the_stay_and_parting_branches`). This is a correction
to the previous reading, which grouped L with the STAY rows.

The next-launch **pair** is not a function of the re-entry pair: the program exhibits two states with
the same re-entry nearest pair (label 1) whose next launches are pairs 2 and 3
(`the_next_launch_pair_is_not_a_function_of_the_re_entry_pair`). So the pair identity is the S2
conclusion `next_launch_pair_is_the_s2_conclusion`, not a box test (J-L4; `r2-g4-ledger-L4`, quoted).
**Redirect.** L needs the S2 pair-identity result and the completeness of the return enclosure
(`r2-g4-ledger-L1`, whose completeness is its named `sorry`), which are the open S2 pieces.

## 6. Row E (PARTING) and row W (SWINGING): the two non-STAY letters

**E.** An exact test of `Delta = 0` at the critical speed. A robust test whose accepted set has
nonempty interior contains a point with `Delta != 0` (radius `r = 1/1000` around `Delta = 0`
contains `r/2`; `an_open_test_of_the_zero_speed_surface_accepts_an_off_surface_point`). So no open
test certifies equality; the sharp form is `c3-p2-s2-l6` Theorem R (J-C3). **Redirect.** E needs an
exact closed condition, or a proof that `Sigma` has no rational point.

**W.** A finite rule forcing infinitely many returns **with unbounded peaks**. The program shows a
constant-peak return map (`x ↦ x`, peak `3/4`) and an expanding one (`x ↦ x + 1`) that both return
at every step, so O1 (returns) does not imply O2 (peaks diverge)
(`infinite_returns_does_not_imply_unbounded_peaks_in_the_model`). **Redirect.** W needs the
divergence O2 certified separately from the itinerary O1; O2 is the open O-side core.

## 7. The six letters split by fate: three branch-problems plus the shared launch

By J-FATE a start has exactly one fate among B, P, O, and the three outputs are disjoint. The
letters attach as `K, Rt, Z → B`, `E → P`, `W → O`
(`the_non_launch_letters_split_into_the_three_disjoint_fate_branches`); so a certificate sound for
one branch is silent about another (`a_sound_certificate_of_one_branch_is_silent_about_the_others`),
and only the B trio collapses. Combined with section 3, the six letters are not six independent
problems and not one: they are **three branch-problems** (`sup R < ∞` on B; an exact closed condition
on P; a separate divergence certificate on O) **joined by the shared launch L**. This is the assembly
that turns the separate leaves into the ledger.

## 8. What is shown, what is not

Shown in the program (exact arithmetic and finite bookkeeping, no float): the partition of the 15
promise-open rows and the 20 total-open rows into the six letters and C (section 2); the canonical
residual map and coverage (section 2); the collapse implications and the two exact families
(section 3); the volume bookkeeping (section 4); the launch-pair model and the branch split
(sections 5, 7); the two model impossibilities for E and W (section 6). 24 theorems: 19 exact, 4
under `given`, 1 the status `sorry`.

By hand (joins J-ROW, J-NOHIT, J-SANDWICH, J-CONC, J-VOL, J-L4, J-FATE, J-JZ, J-C3): the readings of
`LEAF_B.md` and the sibling leaves; the join of each model to the flow; the sandwich constants; that
`sup_t R(t)` is attained at turns; the reduction of K, Rt, Z to bounded diameter.

Not shown: any of L, K, Rt, Z, E, W on the true orbit. No rational start is decided either way. The
single `sorry` is the status theorem
`the_six_ledger_rows_are_open_and_this_leaf_is_a_reduction_not_a_closure`, which names the blocking
step of each row. No float run was made.

## 9. Checks

* `uv run chemlean three_bodies/leaves/b4-x-integration-ledger-rows.chem.py` —
  "not finished (24 theorems; resting 1 on sorry, 4 on assumptions)".
* `uv run chemlean --sorries three_bodies/leaves/b4-x-integration-ledger-rows.chem.py` —
  lists exactly `the_six_ledger_rows_are_open_and_this_leaf_is_a_reduction_not_a_closure`.
* `uv run ruff check` and `uv run ruff format --check` on the program — clean.

Full ruff, pytest and `--sorries` on `general_theorem.chem.py` belong to the final judge. `LEAF_B.md`,
the README, `CONTINUE.md` and the earlier leaves were not edited.
