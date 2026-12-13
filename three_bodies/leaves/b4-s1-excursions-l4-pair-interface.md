# b4-s1-excursions-l4-pair-interface: the re-entry box, the exhaustive routing, and the sole S2 interface

Group s1-excursions, residual `s1-excursions-r32` of `B-NONH-AUDIT.md` section 3 ("L4 pair
identity"). Program: `b4-s1-excursions-l4-pair-interface.chem.py` (8 assertions, 28 theorems;
resting 1 on `sorry`, 25 on assumptions; `--sorries` lists one, the S2 conclusion). This file
supersedes the interface half of `r2-g4-ledger-L4-reentry-pair-identity-handoff.md`, and states
the one external obligation (S2) that the next S1 excursion and the L4 handoff both wait on.

## Status

**Reduced.** Three things are proved by hand and by program, up to the scalar/vector joins below:

* the **re-entry box** test is sound for every rational box, complete for a strict minimum, and a
  tie is never certified;
* the **exhaustive three-way routing** `M1 / M2 / undecided` is sound, its three outcomes partition
  every box, `M1` and `M2` are mutually exclusive, and it handles exact ties;
* the **instantiation**: the S2 conclusion, once supplied, instantiates the next S1 excursion and
  the L4 handoff (a proven implication; the antecedent is the `sorry`).

The **sole external obligation** is the S2 conclusion `s2_next_launch_conclusion`: at the next
outward crossing the named pair `p*` is nearest, the Jacobi variables are correctly relabelled, and
the launch satisfies the admission rows. **It is not proved here,** and no estimate at the inbound
crossing gives it. This is exactly the separation `r2-g4-ledger-L4` section 1 draws.

## 0. Joins by reading, and sources

Joins no program checks (the `.chem.py` lists the same ones):

* **J1 Vectors are components.** Each scalar theorem in the program is about one component. That
  these are the gaps and Jacobi vectors of the lemma is read, as in
  `s1-far-gaps-and-pair-identity`.
* **J2 The s2 change map.** `s2-jacobi-change-map`: the map `(q,Y) -> (q',Y')` is the exact rational
  matrix `A = [[a,1],[b,-c]]` with `a = m_j/kappa`, `b = m_i M/(kappa kappa')`, `c = m_k/kappa'`;
  `det A = -1` and `A^T W' A = W`. It relabels the pair. The energy, angular momentum and masses are
  the same in both charts; the inner gap is renamed. The program checks the determinant and the
  `(1,2)` metric identity.
* **J3 The S1 admission test.** `s1-compact-launch-set-interval-validation` section 2: an admitted
  launch keeps every gap `>= d_adm` for the whole excursion. Used, not re-checked.
* **J4 Re-entry is an inward crossing.** `b4-s1-excursions-reentry-ck-shear` Lemma T: at re-entry
  `R = S` and `R' <= -rho < 0`, transverse. Used, not re-checked.
* **J5 Code against theorems.** `decide` and `route` compute exactly the intervals whose
  containment the theorems prove. I read the code against the cases; no program checks the match.

Sources:

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `leaves/ROUND2.md` | read |
| `leaves/B-NONH-AUDIT.md` sections 3 and 4 | read |
| `r2-g4-ledger-L4-reentry-pair-identity-handoff.md` | read in full |
| `c5-s2tail-B3-admission-uses-only-the-turn-state.md` sections 2-4 | read |
| `s1-compact-launch-set-interval-validation.md` | read in full |
| `s2-jacobi-change-map.md` | read in full |
| `s1-far-gaps-and-pair-identity.md` | read |
| `b4-s1-excursions-reentry-ck-shear.md` sections 1, 2, 9 | read |
| `b4-s1-excursions-window-admission.md` | read |
| notes 105, 107, 108 | **not read.** Nothing here rests on them |
| outside papers | none. No web search. No float run |

## 1. Setting

A launch of pair `L = (i,j)` has far body `k`; Jacobi variables `q = x_i - x_j`, `r = |q|`,
`Y = x_k - (pair centre)`, `R = |Y|`, section `R = S`. The three pair gaps are `r_L = r_ij` (the
launch pair), and `r_{o1} = r_{ik}`, `r_{o2} = r_{jk}` (the two others). At an **inward crossing**
(`R = S`, `R' < 0`) an enclosure `B` is a box of rational intervals for the three positions.

Write `r_p^2` for the true squared gap of pair `p`, and `[L_p, U_p]` for the computed rational
interval that contains it. The program carries the true squared gaps as symbols `rab2, rac2, rbc2`
and the interval ends as `Lac, Uab, ...`.

## 2. The re-entry box (proved, joins J1, J5)

The test is the one of `r2-g4-ledger-L4` section 2, now proved for every box.

**Box arithmetic.** For a pair `p`, each coordinate difference lies in `[lo, hi]` with
`lo = (lower end of a) - (upper end of b)` (`difference_interval_holds`). Its square lies in
`[lo^2, hi^2]` if `lo >= 0`; in `[hi^2, lo^2]` if `hi <= 0`; in `[0, max(lo^2, hi^2)]` otherwise
(`square_interval_*`, all three proved). Sum over the coordinates (`sum_interval_holds`). The result
is a pair of rationals `L_p <= r_p^2 <= U_p`, and no square root is taken. **Proved for every box.**

**Test.** For each pair put `mu_p = min over the other pairs o of L_o, minus U_p`. If `mu_p > 0`,
output `p` with margin `mu_p`; otherwise output "undecided".

* **Sound** (`certificate_is_sound`): if the true state is in `B` and `p` is output, then
  `r_p^2 + mu_p <= r_o^2` for both other pairs, so `r_p < r_o` (`squares_order_gives_gap_order`).
* **Complete for a strict minimum** (`a_strict_minimum_is_certified_when_the_enclosure_is_thin`):
  let `delta = min_o (r_o^2 - r_p^2) > 0`. If every interval has width `w` with `2w < delta`, then
  `p` is certified. The width is linear in the box
  (`square_interval_width_is_linear_in_the_box`).
* **A tie is never certified** (`a_tie_is_never_certified`): if the two smallest true gaps are
  equal, every box gives "undecided". No sound test can do better, since the two answers differ.

## 3. The exhaustive three-way routing, including exact ties (proved, join J5)

The handoff does not need the nearest pair; it needs to know whether the **launch pair `L`** is
still nearest. `route(B, L)` outputs one of three things:

* **M1** with margin `m`, if `L` is certified strictly nearest: `U_L + m <= L_o` for both `o`,
  `m > 0`.
* **M2** with a list of candidates, if some other pair `o` has `U_o < L_L`.
* **undecided**, otherwise.

**Soundness.**

* **M1** (`M1_certifies_the_launch_pair_strictly_nearest`): `U_L + m <= L_o`, containment, and
  `m > 0` give `r_L^2 + m <= r_o^2 < ...`: `r_L < r_o` for both `o`, so `L` is strictly nearest.
* **M2** (`M2_certifies_the_launch_pair_not_nearest`): `U_o < L_L` and `r_o^2 <= U_o`, `L_L <= r_L^2`
  give `r_o < r_L`: `L` is not nearest. The **candidates** are the pairs `p` with `L_p <= min U`.
  The true minimiser `o*` has `r_{o*}^2 <= r_p^2 <= U_p` for all `p`, hence `L_{o*} <= min U`; so
  `o*` is among the candidates. Each candidate goes to the M2 gate. (The program's M2 lemma is the
  soundness step; the candidate-list soundness is the same inequality.)

**Exhaustiveness.** `M1_and_M2_are_mutually_exclusive`: `m > 0` gives `U_o >= L_L` for both `o`, so
M2's strict side `U_o < L_L` is impossible. `the_routing_outcomes_partition_every_box`: on the
combinations not excluded by that lemma, exactly one of M1 / M2 / undecided holds.
`the_routing_is_a_three_way_split_of_the_true_orderings`: over the nine sign patterns of
`s1 = sign(r_L^2 - r_{o1}^2)`, `s2 = sign(r_L^2 - r_{o2}^2)`, exactly one outcome matches, so the
routing covers every ordering of the true gaps **including exact ties** (`s = 0`).

**Ties.** A tie of the two smallest gaps that does not involve `L` is routed: the program's runnable
examples show the state `(0,0,0), (1,0,0), (0,1,0)` with launch pair `12` giving
`route = ("M2", ["01", "02"])`, both tied pairs passed on as candidates. A tie that **does** involve
`L` is the only case where `route` can fail for every box:
`route_is_undecided_at_a_launch_pair_tie` proves that if `r_L^2 = r_{o1}^2 <= r_{o2}^2` then `M1`
fails (`L_{o1} <= U_L`) and `M2` fails (`U_{o1} >= L_L` and `U_{o2} >= L_L`). So the routing is
complete except at a launch-pair tie. This matches `r2-g4-ledger-L4` section 3.

## 4. The sole S2 conclusion (stated, not proved: the one sorry)

> **S2 conclusion.** Let the orbit launch the pair `L` and re-enter `R = S` inward. Then at the
> **next outward crossing** of `R = S`, after the compact phase:
>
> 1. the named pair `p*` is the nearest pair at that crossing;
> 2. the state in the Jacobi variables of `p*` is the s2 change-map image (J2) of the re-entry
>    variables: the relabelling is correct;
> 3. the launch satisfies the admission rows: `R = S`, `R' >= 0`, every gap `>= d`,
>    `r(p*) <= 2 rho0`, `E < 0`, `eps_bar < 0`, `2 |eps_bar| d <= kappa`, `|s0| > Delta_s`,
>    `(|s0| - Delta_s)^2 > g(d)`, and the bounded-window floor of Theorem F.

This is the program's `s2_next_launch_conclusion`, a `sorry`. It is node S2 (the infinite compact
tail, `CORE-c5-s2tail`) plus the H-jump hypothesis of `s2-transversal-exit-section`. It is **one**
obligation, not several: clauses 1-3 are what S2 must hand back. It is **not** a function of the
inbound enclosure.

## 5. Instantiation of the next S1 excursion (proved implication, joins J2, J3)

Clause 3 **is** the S1 admission test (`s1-compact-launch-set-interval-validation` section 2), read
in `p*`'s Jacobi variables. The program identifies them (`the_s2_launch_rows_are_the_s1_admission_test`):

* test 1 is clause 3's first five rows;
* test 2 is `eps_bar < 0`, `2 |eps_bar| d <= kappa`. `test_two_puts_d_below_the_turning_point`:
  this says `d <= kappa/(2 |eps_bar|)`, so `d` lies in the rising part of `g`.
* test 3 is the spin rows. `the_pair_is_pressed_above_d` is the S1 Step 6 scalar core: with
  `r <= d`, `eps_t <= eps_bar < 0`, test 2, and `|s|^2 = 2 eps_t r^2 + 2 kappa r`, one gets
  `|s|^2 <= g(d)`; combined with test 3 (`|s|^2 > g(d)`) this is a contradiction, so `r > d`. The
  two ingredients are `the_test_curve_is_monotone_up_to_d` and `the_spin_bound_uses_the_drifted_energy`.

The relabelling is harmless (`the_relabelling_preserves_the_admission_scalars`, J2): `A` is an exact
rational bijection with `det A = -1` and `A^T W' A = W`, carrying the energy and angular momentum;
the admission rows use only chart-independent quantities plus the new pair label. So a state admitted
in one chart is admitted in the other, pair renamed. Hence, by J3, **the S2 conclusion instantiates
the next S1 excursion**: the whole excursion keeps every gap `>= d_adm = (1-theta) d`.

The implication (`s2_conclusion_instantiates_the_next_s1_excursion`) is proven; its antecedent is
the `sorry`. The antecedent is **not** proved here.

## 6. Instantiation of the L4 handoff (proved implication, joins J2, J4)

Given clauses 1-2 (the named pair `p*` is nearest at the next outward crossing, variables
relabelled), the L4 handoff is re-entered: the next re-entry is an inward crossing `R = S` (J4,
used, not re-checked), so `route(., p*)` applies with launch pair `p*` and returns `M1` or `M2`
(`s2_conclusion_instantiates_the_l4_handoff`):

* a strictly nearest launch pair yields `M1` (`M1_certifies_the_launch_pair_strictly_nearest`);
* a changed pair yields `M2`, with the true minimiser among the candidates
  (`M2_certifies_the_launch_pair_not_nearest`);
* a launch-pair tie is undecided but still routed (`route_is_undecided_at_a_launch_pair_tie`).

So the L4 handoff of `r2-g4-ledger-L4` section 8 runs again at the next re-entry, with the launch
pair `p*` that S2 supplied. This is what makes the excursion chain: S1 (section 5) carries the
orbit out, and L4 (this section) picks up the next inward crossing. Both wait on the same one S2
conclusion.

## 7. Do not infer the next-launch pair from inbound estimates (remark)

The routing at the **inbound** crossing answers a question about that instant (which pair is nearest
there). It is not a decision function of the inbound state on the tie sets
(`the_inbound_routing_leaves_an_open_undecided_set`): at a launch-pair tie or a two-smallest-gap tie
it is "undecided" for every box. And in any case its subject is the inbound instant, not the next
launch. The next launch is a later instant, after the compact phase, whose pair can differ. That
dynamical separation is the reading join J2/J4, not proved here; it is exactly why clause 1 of the
S2 conclusion is a genuine external obligation and not reducible to `B`. The program's
`the_inbound_routing_leaves_an_open_undecided_set` records the two structural facts only.

## 8. What is not shown

1. **The S2 conclusion** (`s2_next_launch_conclusion`, the one `sorry`). It is node S2 plus the
   H-jump hypothesis. It is not reducible to the inbound enclosure (section 7).
2. **Hand joins J1 to J5** (section 0).
3. **A launch-pair tie on a rational start.** Whether a rational start can re-enter with `r_L`
   exactly equal to the smallest other gap is not shown, not refuted (as in `r2-g4-ledger-L4`
   section 9). It is the only case in which `route` fails for every box.
4. **A uniform `w_0`** outside regimes like Theorem A (not a concern of this leaf; the box test's
   completeness width is section 2).

## 9. Verdict

* The re-entry box is sound, complete for strict minima, and certifies no tie (section 2).
* The three-way routing is sound, exhaustive, mutually exclusive, and tie-aware (section 3).
* The S2 conclusion is the **sole** external obligation this interface leaves; it is *not* proved
  here (section 4).
* Given it, the next S1 excursion and the L4 handoff are instantiated by proven implications
  (sections 5, 6).

So the ambiguous handoff is removed: the pair identity at the next launch is a single named
obligation (S2), and the dispatch around it (box, routing, instantiation) is shown.

## 10. Checks

```sh
uv run chemlean three_bodies/leaves/b4-s1-excursions-l4-pair-interface.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-l4-pair-interface.chem.py
```

The first reports "not finished (8 assertions, 28 theorems; resting 2 on sorry, 25 on assumptions)"
and no false claim. `--sorries` lists one: `s2_next_launch_conclusion` (the S2 conclusion, section
4), with `whole_leaf` waiting for it. `uv run ruff check` and `ruff format --check` pass on the
program. `--sorries` on `general_theorem.chem.py` was not run: no file there changed. No float run.
