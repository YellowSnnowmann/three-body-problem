# b4-t-termination-parabolic-p-witness

The **P half** of T3 (node T/T3, group `t-termination`, kind new-math). This is the escalation of an
earlier leaf of the same name, which returned **reduced** by reducing T3-for-P to the decision of
`Sigma` on **rational section states** and to two open arithmetic questions `Q1`, `Q2`. That leaf's
central claim — that this is "exactly T3-for-P" — is **wrong**, and this leaf corrects it. The
correction is the new content: it is a precise obstruction, with an exact counterexample, to the
reduction the earlier leaf rests on.

Program: [b4-t-termination-parabolic-p-witness.chem.py](b4-t-termination-parabolic-p-witness.chem.py).
`uv run chemlean` gives `not finished (31 theorems; resting 25 on sorry, 1 on assumptions)`;
`--sorries` lists 22 open or quoted inputs. No theorem is false.

Residual ids covered: `t-termination-r12` (finite checking / L5'), `r20` (Q_P/Q_T), `r32` (the
barrier Q), `r33` (S-J1 / S-N16 / S-FAM / S-M), `r38` (Q1/Q2), `r55` (P semidecision), `r58` (no
open certificate).

## Status

**reduced**, with a **refutation** of the earlier leaf's reduction. T3-for-P is **not decided**; T3
is **not implied**. What changed against the earlier leaf:

1. **The reduction target is wrong (refuted).** The earlier leaf decides `Sigma` on *rational section
   states*. A rational start of kind P reaches the section at a real crossing time, and its crossing
   state need not be a rational section state (Section 3, from note 16 section 8 and `c3-p2-s2-l1`
   section 5, both read). So its statement (b) is not the right formalization of (a), and its
   "master equivalence" is unproved as stated.
2. **Its "empty case" is invalid (refuted).** The implication "`Sigma` misses the rationals `=>` P
   misses the rationals" is **false** (Section 4, exact model). The earlier leaf uses exactly this
   implication to claim the empty case is covered (its Section 8: "`v*` irrational ... then `Sigma`
   misses every rational - the empty case").
3. **The target is not a function of the section graph.** Two exact flows with the *same* section
   graph `v*(d)` (hence the same `Sigma` and the same earlier-leaf target `P*`) have different sets of
   rational kind-P starts (Section 5). So `P*` does not determine `P` on the rationals, and "`P*` is
   exactly T3-for-P" is not justified.
4. **The corrected reduction.** T3-for-P is decided by the flow saturation `W = U_t Phi_{-t}(Sigma)`
   on the rationals, not by `Sigma` (Section 6). Even the global form (the crossing data `(x0, k)`)
   needs a computable modulus of `v*` in `d` - hypothesis J6 of `c3-p2-s2-l1` section 5, which the
   earlier leaf omits.

Everything else - S-J1, S-N16, S-FAM, S-M, the barrier Q, Q_P, Q_T - is carried unchanged and stays a
named sorry (Section 7). Because every sub-question is still conditional, quoted or open,
**`strict_closed = false`**.

## 1. Setting, notation, and the earlier claim

`G = 1`, hit distance `d > 0`, rational masses and data. `X` is the promise: `E < 0`, NOHIT for all
`t >= 0`, no escape with positive limit speed. By the Chazy partition `X = B ⊔ P ⊔ O`; kind **P** is
the zero-speed escape: `R(t) -> infinity`, `R'(t) -> 0`. Fix a pair, `r = r_p`, `R = R_p`,
`a = P/e`, `h` a bound on the outer angular momentum, `b >= max(4a, 10 h^2/M, S0)`. On the section
`R = S >= S0`, with inner data `d` in note 16's compact family and outward speed `v`,

    Delta(d, S, v) = v - v*(d, S),   Sigma = {Delta = 0},

`v*` the single critical speed of note 16 (H16). The earlier leaf made three objects, and identified
the third with T3-for-P:

* (its `P`) the **phase points** of kind P, rational ones forming `P ∩ Q`, where `Q` is the rational
  starts - the countable set T3 is *defined* on (`LEAF_B.md` T3, `CORE-c4-t3.md` section 1: "a start
  `x` is a tuple of rationals");
* (its `Z_sec`) `Sigma ∩ {rational section states}` = `{(d, v) : d, v rational, v = v*(d)}`;
* (its `P*`) the sentence "for every rational section state, `v*` is irrational or a computable
  `phi` exists there".

Its Section 8 says: "By Theorem 3.1, `P*` is **exactly** T3-for-P; it is not weaker." And its Section
3, Theorem 3.1, states the equivalence of "P is r.e." with "`Z_sec` is decidable". Sections 2 to 5
below show parts of this are false.

## 2. The refutation, in one paragraph

Take two flows on `R^3 = (s, d, v)`, both with section `Pi = {s = 0}` and the *same* critical-speed
graph `v*(d) = d - w` with `w = sqrt 2`, so the *same* `Sigma ⊂ Pi`, the *same* `v*`, and the *same*
earlier-leaf target `P*`. In **model A** the flow is `Phi_t(s,d,v) = (s - t, d + w t, v)`; in **model
B**, `Phi_t(s,d,v) = (s - t, d + t, v)`. Say a start is *kind P* iff its forward orbit meets `Sigma`.
Then:

* In model A, `(s,d,v) = (1, 0, 0)` is rational and kind P: at `t = 1` it is at the section state
  `(0, w, 0)`, and `v*(w) = w - w = 0`, so that state is on `Sigma`. But `Sigma` meets **no** rational
  section state: `v = d - w` with `d, v` rational forces `w = d - v` rational, false.
* In model B, no rational start is kind P: the crossing condition is `v = (d + s) - w`, i.e.
  `w = d + s - v`, rational for a rational start, false.

So the two models share `v*` (and `Sigma`, and `P*`) and disagree on `P ∩ Q`. Hence: (i) "`Sigma` meets
no rational" does **not** imply "`P` meets no rational" (model A); and (ii) `P ∩ Q` is not a function of
the section graph, so the earlier leaf's `P*` - a sentence about `v*` on rational section states -
cannot be "exactly T3-for-P" (models A and B).

## 3. Why the crossing state is not a rational section state

This is the domain gap, and it is what makes Section 2 more than a model trick: in the real problem it
is *stated by the earlier leaves' own sources*.

* The section is `R = S`; a start is a full phase point. Its state when it *reaches* the section is
  `Phi_T(x0)` for a real crossing time `T`, a flow value. **Note 16 section 8 (read)** says so
  directly: "The coordinates of later crossings need not be rational, even from rational initial
  data." `LEAF_B.md` node P2 (read) agrees: at that crossing the state is "usually known only by
  approximation".
* `c3-p2-s2-l1-decidable-iff-computable-separation` (read, whole) separates the two objects by name:
  `D_sec` (its section 0) is **rational** section states, `(d, v)` with `d, v ∈ Q`; `D_glob` (its
  section 5) is the **crossing data** `(x0, k)`, a rational start with the `k`-th outward crossing. Its
  Theorem L1 is about `D_sec`; its Theorem L1-glob is about `D_glob`, and the leaf says the global
  equivalence is *proved only with* J6 (a computable modulus of continuity of `v*` in `d`), and "without
  it ... the equivalence of L1-glob fails to be proved, in both directions".
* `r2-g5-p2-rational-points-on-sigma` Correction 1 (read) makes the same point: "the crossing state of
  the orbit of a rational start at a later time ... is not rational in general", and a "no" for `Sigma*`
  does not give a "no" for the flow saturation `W`; "The converse of each is not shown."

So the earlier leaf's `Z_sec = Sigma ∩ (rational section states)` covers only the rational starts that
*lie on the section* (`s = 0`, `R = S` at `t = 0`), a codimension-one subcase of the rational starts.
Its "equivalence" with `P ∩ Q` needs the global crossing form and J6; as written it narrows the domain
silently and omits J6. The earlier leaf lists J6 nowhere (its J-master cites only `c3-p2-s2-l1`
Corollary C1, not L1-glob). This is an open join in the earlier leaf, not a technicality: Section 2's
model A shows the two domains really differ.

## 4. Model A: `Sigma` misses the rationals while `P` meets them

Write `w = sqrt 2`, a formal symbol with `w^2 = 2`. The program's checks:

* `the_mod_four_obstruction_for_sqrt_two` (proved): `a^2 - 2 b^2 = 0 mod 4` forces `a` and `b` even.
* `no_rational_square_is_two_up_to_height_120` (proved): no reduced `p/q` squares to `2` for `q <= 120`.
* `sqrt_two_is_not_rational`: the residue step plus the height check plus the schematic infinite
  descent (named sorry `the_descent_halves_a_primitive_solution`).
* `model_A_has_a_rational_start_of_kind_p` (proved, with `w` formal): the start `(1,0,0)` reaches the
  section at `(0, w, 0)`, and `v*(w) = w - w = 0`. The identities need no relation on `w`.
* `model_A_sigma_meets_no_rational_section_state`: `v = d - w` with `d, v` rational forces
  `(v - d)^2 = 2` with `v - d` rational, excluded by the irrationality of `w`.
* `sigma_missing_the_rationals_does_not_empty_p` = the conjunction of the last two. **This is the
  refutation of the earlier leaf's empty-case step.**

Exact, for the record: in model A the rational kind-P starts are exactly the line
`{(1, t, t) : t ∈ Q}` (`model_A_rational_kind_p_starts_are_the_line_v_equals_d`: the crossing
condition clears to `(v0 - d0)^2 = 2 (s0 - 1)^2`, and `p^2 = 2 r^2` has no nonzero integer solution, so
`s0 - 1 = 0` and then `v0 = d0`). In model B (`model_B_has_no_rational_start_of_kind_p`) the
corresponding equation `(v0 - d0 - s0)^2 = 2` has no rational solution, so `P ∩ Q = ∅`.

The models are models of the reduction's *logic* - a smooth flow with a section and a `C^\infty`
critical-speed graph - not three-body instances. What is being refuted is a general implication the
earlier leaf asserts ("`v*` irrational ... then `Sigma` misses every rational - the empty
case"), and a counterexample of the implication suffices. The *real* three-body instance of the same
phenomenon is note 16 section 8 (read): a rational start's crossing state is a flow value and need not
be rational. There the mechanism is a transcendental crossing time rather than an irrational flow
coefficient; that difference does not affect the implication, which only needs *that* the crossing
state be non-rational from rational data.

## 5. The section graph does not determine `P ∩ Q`

`the_section_graph_does_not_determine_the_rational_kind_p_starts` conjoins the three facts of Section
4. The point, stated exactly: `v*` is *identical* in models A and B (both `v*(d) = d - w`), so `Sigma`,
the section data, and the earlier leaf's `P*` are identical, yet `P ∩ Q = {(1,t,t)} ≠ ∅` in A and
`P ∩ Q = ∅` in B. Any sentence that is a function of the section graph alone therefore cannot decide
`P ∩ Q`: it is the same sentence in the two models, while the set T3 has to certify is different. The
earlier leaf's "`P*` is exactly T3-for-P" fails in this sense - both models satisfy `P*`, but they are
different T3-for-P *instances* (one has rational P starts to certify, the other none). What T3-for-P
needs beyond `v*` is the global recurrence: whether a rational *start* is carried onto `Sigma`.

**Not claimed.** Section 5 does **not** say T3-for-P is undecidable. Whether `P ∩ Q` is decidable is
open (Section 7). It says the earlier leaf's reduction, and any reduction to a property of `v*` alone,
is insufficient.

## 6. The corrected reduction

Define the flow saturation

    W = { x in X : Phi_t(x) in Sigma for some t >= 0 }

(the set of starts that ever reach the section's critical graph - the "`W`" of
`r2-g5-p2-rational-points-on-sigma` Correction 1 and the "stable set" reading of the earlier leaves).
Then, on the promise `X`:

* **Vacuity.** T3-for-P is vacuous iff `W ∩ Q = ∅`, not `Sigma ∩ Q = ∅`. `Sigma ∩ Q ⊆ W ∩ Q`, and the
  inclusion can be strict (model A: `Sigma ∩ Q = ∅`, `W ∩ Q = {(1,t,t)}`).
* **Program checks.** `a_rational_section_state_on_sigma_is_a_rational_kind_p_start` proves
  `Sigma ∩ Q ⊆ P ∩ Q` (a rational section state on `Sigma` is a rational start of kind P at `t = 0`,
  since `R = S` and `R' = v* >= 1/sqrt S > 0`). `model_A_flow_saturation_carries_a_rational_point_onto_sigma`
  and `the_corrected_vacuity_condition_is_on_the_flow_saturation` record the strict case.
  `the_crossing_d_coordinate_is_the_start_plus_flow_rate_times_time` shows the crossing `d`-coordinate
  is `d0 + (rate)·s0`, a flow value off the rationals when the rate is irrational.
* **The equivalence, repaired.** With a computable modulus of `v*` in `d` (J6 of `c3-p2-s2-l1`), its
  L1-glob gives: `Z_glob = {(x0, k) in D_glob : Delta_k(x0) = 0}` is decidable iff a computable
  `phi(x0, k) > 0` exists with `Delta_k != 0 => |Delta_k| >= phi`. This is the corrected
  "master equivalence", on the crossing data, and it names J6. Without J6 it fails (the same leaf's
  section 5, read). The program records J6 as the sorry
  `the_global_crossing_equivalence_needs_a_computable_modulus_of_v_star`.

So the corrected T3-for-P is **exactly**: decide `W` on the rational starts (or, equivalently and with
J6, decide `Z_glob` on the crossing data). This is a *strictly harder* target than the earlier leaf's
`Z_sec`: its domain is the whole rational start space, its image is the flow saturation, and it
includes the crossing structure. The earlier leaf's optimism ("the empty case would need only a field
arithmetic exclusion of `v* = rational`", and its `P*`) is precisely what Sections 4 and 5 refute.

## 7. Disposition of every named sub-question

Carried from the earlier leaf and the leaves it builds on. None of these is new here; each is checked
for consistency with the correction, and unchanged unless noted.

| Sub-question | Status | Where |
| --- | --- | --- |
| S-J1 `R'' <= -M/(4R^2)` on `G_b` | conditional, named sorry | note 5 section 4 **read** (the derivation `R'' <= -0.38 M/R^2 + l^2/R^3`, `l <= h`, `b >= 10 h^2/M`); hand proof |
| S-N16 (single `v*`, turn/fast dichotomy) | quoted, named sorry | note 16 **read**; hand proof under review |
| S-FAM (`C*_b`, `R > b` stays in the compact family) | named sorry | no program checks it |
| S-M (energy-level no-open-certificate) | reduced, named sorry | `r2-g9-t3-parabolic-sigma1` Remark 7.1 (read): needs a `C^1` `Delta` with nonzero gradient, or Q_P |
| barrier Q (`{L <= 0}`, Lie chain stops) | decided as L5' | `r2-g9-t3-parabolic-sigma1` Theorem E, Corollary E.1 (read); verified exact finite check is a named sorry (Hilbert basis) |
| Q_P (zero-speed escapes are `W^s` of parabolic infinity) | quoted, named sorry | McGehee / Robinson / Baldoma-Fontich-Martin, **quoted, not read** |
| Q_T (transversal sheets) | quoted, named sorry | Moeckel / Guardia-Martin-Paradela-Seara, **quoted, not read** |
| L5' (`V_x` of codim >= 2 through a rational P start) | reduced to Q1/Q2 | `r2-g9-t3-parabolic-witness-L5prime` (read); general finiteness principle **refuted** by Picard VI (`c4-t3-s2-l3`, header read) |
| Q1 (rational start of kind P) | open, **corrected** | on `W`, not `Sigma` (Section 6); named sorry `q1_the_flow_saturation_meets_the_rationals` |
| Q2 (`2 <= dim V_x <= n-3`) | open, named sorry | L5' R2 (read) |
| `Sigma ∩ Q` decided? | open, named sorry | `r2-g5-p2-rational-points-on-sigma` (read): C^1 structure and bracket cannot decide it |
| `phi` on the crossing data | open, named sorry | corrected target (Section 6); `c3-p2-s2-l1` L1-glob needs J6 |
| P semidecision (`TURN_s`, `FAST_s` halt exactly off `Sigma`) | conditional | `r2-g5-p2-open-searches-halt-off-sigma` (read): conditional on H16(a+), H16(c), J1, J2; the finite skeleton re-checked there |
| no open certificate at a `Sigma` point | conditional | `r2-g5-p2-no-open-certificate-for-equality` (read): the hand proof is complete; conditional on H16 (d), (e) |
| `O_3b` (finitely many orphans) | open, named sorry | `c4-t3-s2-l3` (header read) |
| P Zariski dense in the level | quoted base, named sorry | L5' Proposition 7 (read) |

## 8. Joins made by reading, and sources

Hand joins (no program checks them):

* **J-domain.** `c3-p2-s2-l1` sections 0 and 5 (read): `D_sec` (rational section states) vs `D_glob`
  (crossing data); L1-glob needs J6; without it the equivalence fails both directions. Used in
  Sections 3 and 6.
* **J-note16.** Note 16 sections 1 to 9 (read), in particular section 8: "later crossings need not be
  rational, even from rational initial data". Used in Section 3.
* **J-sigmaQ.** `r2-g5-p2-rational-points-on-sigma` Correction 1 and Propositions 2.1, 2.2 (read):
  the flow saturation, not `Sigma`, is the right set; the C^1 structure and bracket cannot decide
  `Sigma ∩ Q`. Used in Sections 3 and 6.
* **J-note5.** Note 5 section 4 (read, lines 275-291): the S-J1 derivation and the pair identification.
* **J-L5'.** `r2-g9-t3-parabolic-witness-L5prime` Theorems 1 to 6, Corollary 5.1, Proposition 7 (read):
  the smallest invariant variety, the window, the null set, Zariski density. Used only in Section 7.
* **J-t2.** `t2-finite-checkability-of-witnesses` sections 4, 5 (read): the witness formats and the
  box-and-variety dichotomy; a P witness forces `2 <= dim V_x <= n-3` under Q_P, Q_T.
* **J-sigma1.** `r2-g9-t3-parabolic-sigma1-via-limit-binary` Lemma 1, Theorems A to E (read):
  `C*_b = O_b ⊔ Z_b`, `Z_b` the boundary, Theorem E. Used only in Section 7.
* **J-nocert / J-search.** `r2-g5-p2-no-open-certificate-for-equality` and
  `r2-g5-p2-open-searches-halt-off-sigma` (read): the semidecision and the no-open-certificate result.
  Used only in Section 7.
* **J-picard.** `c4-t3-s2-l3` header and status (read): Picard VI refutes the general finiteness
  principle for L5'. Used only in Section 7.
* **J-H.** `LEAF_B.md` (read): H supplies a diameter bound through one energy interval and **does not
  supply S, T2 or T3**; the P branch does not depend on H. Stated, left to the H fleet.

Sources. **Read in this repo**: `LEAF_B.md`; `CONTINUE.md`; `three_bodies/leaves/README.md`;
`CORE-c4-t3.md`; note 5 (sections 2 to 4), note 16 (whole), note 15 (statement); the leaves named
above; and the earlier version of this leaf (both files). **Quoted, not read**, each a named sorry
where load-bearing: McGehee 1973; Robinson 1984; Baldoma, Fontich, Martin (Q_P); Moeckel 2007;
Guardia, Martin, Paradela, Seara 2022 (Q_T); Herman (ICM 1998); Pila-Wilkie; Julliard-Tosel. Nothing
rests on an unread source. No float is used; every number in the program is an exact Fraction or
integer.

## 9. Sorries (the program lists exactly these 22 sources)

| name | content | kind |
| --- | --- | --- |
| `the_descent_halves_a_primitive_solution` | infinite descent for `p^2 = 2 q^2` | hand step of the model exclusion |
| `sqrt_two_is_not_rational` | `w = sqrt 2` irrational (residue + height + descent) | model fact |
| `model_A_rational_kind_p_starts_are_the_line_v_equals_d` | model A: `P ∩ Q = {(1,t,t)}` | from the descent |
| `model_B_has_no_rational_start_of_kind_p` | model B: `P ∩ Q = ∅` | from the descent |
| `model_A_sigma_meets_no_rational_section_state` | model A: `Sigma ∩ Q = ∅` | from the descent |
| `the_global_crossing_equivalence_needs_a_computable_modulus_of_v_star` | **J6** (L1-glob) | open; omitted by the earlier leaf |
| `the_bound_on_R_double_prime_from_the_tides` | **S-J1** | note 5 section 4, read, hand proof |
| `the_turn_fast_dichotomy_at_every_section` | **S-N16** | note 16, hand proof under review |
| `orbits_in_the_closed_corridor_stay_in_the_compact_family` | **S-FAM** | no program checks it |
| `the_energy_level_no_open_certificate` | **S-M** | needs `C^1 Delta` gradient, or Q_P |
| `no_strict_lyapunov_barrier_certifies_a_zero_speed_escape` | Theorem E | boundary argument, hand |
| `an_invariant_variety_through_the_orbit_is_a_closed_condition` | Noetherian Lie chain | Hilbert basis |
| `h16_the_section_graph_and_c1_of_sigma` | H16 | open analytic input |
| `q_p_the_stable_manifold_is_the_zero_speed_escape_set` | **Q_P** | quoted, not read |
| `q_t_the_sheets_of_the_stable_manifold_march` | **Q_T** | quoted, not read |
| `q1_the_flow_saturation_meets_the_rationals` | **Q1** (on `W`, corrected) | open |
| `q2_every_rational_p_start_has_dim_V_x_at_most_n_minus_three` | **Q2** | open |
| `sigma_meets_the_rationals_or_meets_none` | `Sigma ∩ Q` | open |
| `a_computable_separation_phi_exists_on_the_crossing_data` | `phi` on crossing data | open (arithmetic core) |
| `every_rational_sigma_point_has_a_structural_certificate` | structural variety certificate | open |
| `the_three_body_level_has_finitely_many_orphans` | **O_3b** | open |
| `p_is_zariski_dense_in_the_level` | L5' Proposition 7 | quoted base |

The `1 on assumptions` is the `given(s0 > 0)` of
`the_crossing_d_coordinate_is_the_start_plus_flow_rate_times_time`.

## 10. What the program checks, exactly

`uv run chemlean three_bodies/leaves/b4-t-termination-parabolic-p-witness.chem.py` `->`
`not finished (31 theorems; resting 25 on sorry, 1 on assumptions)`. No theorem is false.
`uv run chemlean --sorries <same file>` lists the 22 sources in Section 9.
`uv run ruff format --check` and `uv run ruff check` on the file both pass.

Checked without sorry: the mod-4 residue obstruction; the height-120 search for `p^2 = 2 q^2`;
model A's rational kind-P start `(1,0,0) -> (0, w, 0)` with `v*(w) = 0`; the flow saturation carrying
that start onto `Sigma`; `Sigma ∩ Q ⊆ P ∩ Q` on a finite toy section; and the crossing-`d` formula
(the assumption). Every statement about the irrationality of `w` and the rational solutions it
forbids (`sqrt_two_is_not_rational`, the two models' start collections, `Sigma ∩ Q = ∅` in model A)
rests on the one schematic descent sorry. The remaining sorries are the carried analytic and quoted
inputs and open questions of Section 9 (S-J1, S-N16, S-FAM, S-M, Q_P, Q_T, H16, J6, Q1, Q2, `phi`,
`O_3b`, Zariski density, `Sigma ∩ Q`, the structural certificate). The program proves **no** three-body
dynamical fact.

## 11. Summary

* **Refuted.** The earlier leaf's "`P*` is exactly T3-for-P": its target is a function of the section
  graph `v*`, while T3-for-P is about `P ∩ Q`; two exact flows with the same `v*` have different
  `P ∩ Q`. Its "empty case": "`Sigma` misses the rationals" does not give "`P` misses the rationals".
* **Corrected.** The reduction target is the flow saturation `W` (equivalently the crossing data
  `Z_glob`), and the global equivalence additionally needs J6. T3-for-P is therefore strictly harder
  than the earlier leaf stated.
* **Unchanged, still open.** S-J1, S-N16, S-FAM, S-M, the barrier Q, Q_P, Q_T, Q1 (now on `W`), Q2,
  `Sigma ∩ Q`, the crossing `phi`, `O_3b`, and the Zariski density - all named sorries.
* **`strict_closed = false`.** No rational start is decided either way; T3 is not implied and no node
  closes. The single corrected gate for T3-for-P is: does the flow saturation `W` meet the rationals,
  and if so does every rational start in it carry a certificate. `Q1` in its corrected form is that
  first question.
