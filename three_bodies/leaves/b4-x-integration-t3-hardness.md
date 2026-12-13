# b4-x-integration-t3-hardness: the fork is a family-level question

Serves node T3 of [LEAF_B.md](../../LEAF_B.md) ("coverage of every remaining rational input"), in the
x-integration group; residual **r87** (hardness). Kind: impossibility.
Program: [b4-x-integration-t3-hardness.chem.py](b4-x-integration-t3-hardness.chem.py).

This is a **second pass**. The first pass reduced the fork to the c4-t3 "frame" (Herman / Zariski
density) and read off a *frame-internal* obstruction: the frame's only lower-bound step needs
`VAC ∧ Her`, `VAC` is the exact negation of the collapse alternative `H0(M_c)`, and `H0(M_c)` makes
the frame vacuous. That is correct but it is the reduction it cites, and it repeats it. This pass
keeps the frame **only as a read premise** and proves a different, format-free obstruction, at the
level of **quantifiers**: T3's failure cannot be witnessed by a single start or by any finite set of
starts, so it is a statement about **r.e. families**; every single-start hypothesis (the frame's
`VAC` included) is therefore structurally unable to decide it. That is *why* the frame's obstruction
is conditional, and it is the sharpest obstruction the leaves support. No horn is reached; no
`sorry` is discharged.

## Status

**reduced.** T3 is **not** proved and **not** refuted, for any class of rational starts. The fork as
posed asks for one of two things, and neither is in hand:

* the **hardness** horn: a total computable `f` from a known undecidable set into `X` that separates
  a kind (with `f(n)` in `X` for every `n`), or a direct proof that one of `B, P, O` is not
  `Sigma_1` rel `X`; and
* the **collapse** horn: three decidable relations complete and sound on `X`, i.e. a total decision
  method on `X`.

What this pass proves, by hand and as finite logic in the program (Theorems A to E, the frame's
trichotomy being Theorem D):

* **A. Finite triviality.** On every **finite** set of starts a complete sound decidable scheme
  exists. So `¬T3` is never witnessed by a finite set, and in particular never by a single start.
* **B. The fork is a family-level question.** `T3 ⟺ κ` computable on `X*`; a non-computable kind on an
  r.e. subfamily `W` gives `¬T3`; and a faithful reduction lands such a `W`. So hardness is a property
  of an r.e. **family** with a uniform separation failure (a *computably inseparable* pair of kinds),
  not of any finite table; and `EX` ("some rational `P` or `O` start exists") is necessary for `¬C`.
* **C. Single-start facts are not hardness witnesses.** The failure of one named format on finitely
  many starts, and the existence of one start of a given kind, each fail to imply `¬T3`.
* **D. The frame trichotomy and vacuity.** The first pass's `H0 / (VAC ∧ Her) / (VAC ∧ ¬Her)`
  trichotomy, exhaustive and disjoint, with `H0 ⟹ T3-BV` and `(VAC ∧ Her) ⟹ ¬T3-BV`. This is the
  task's "the obstruction may be vacuous", kept and re-checked.
* **E. Empty-kind freeness.** If a kind is empty on `X*` then every sound scheme covers it; so coverage
  is a burden only on the **nonempty** kinds. (Read; `b4-t-termination-parabolic-p-witness` section
  2(h).) Hence `¬EX ⟹ C`: the collapse horn can hold *vacuously*.

## Joins made by reading, and sources

Hand joins (no program checks them). **Read** = opened the file and read the statement in this
session; **via** = taken from a leaf that cites it.

* **J-T1.** `t3-necessary-semidecidability` Theorem 1, Corollary 2 (**read in full**): T3 iff a total
  decision method on `X` iff `B, P, O` each `Sigma_1` rel `X`. This is the collapse `C`, and it makes
  "T3" and "the kind function is computable on `X ∩ Q^N`" the same statement.
* **J-CR.** `r2-g9-t3-coverage-reduction` Theorems A, B, Propositions C, D (**via** `b4-a` and
  `b4-x-integration-t3-alternative`): complete+sound iff complete+exclusive; soundness off `X` is
  free; T3 forces each kind `Delta_1` rel `X`.
* **J-4a.** `b4-a-admission-t3-coverage-or-hardness` Theorems 1 to 6 (**read in full**): the fork is
  only T3 / not-T3 (T1, T5); an **undecidable** reduction kills T3 but a kind non-r.e. needs a
  `co-H` or `Sigma_2`-complete reduction (T2 to T4); the abstract frame is silent (T6).
* **J-V.** `b4-t-termination-b4-hardness-parent-verdict-and-fallback` V1, V4, V5, V9 (**read in
  full**): the verdict object; a faithful reduction transfers decidability; **on a finite promise T3
  always holds, each point getting its own witness** (V9 / section 9). Theorem A is the finite-logic
  core of that remark.
* **J-5.** `b4-a-admission-t3-semidecision` Theorem 5, Theorem 6 (**read in full**): its Theorem 5 is
  the **program-input** impossibility — an r.e. family of *computable reals* whose kind is not
  computable — and its Theorem 6 shows this does **not** transfer to rational starts. Theorem B(4)
  below reads that leaf's Theorem 5 as an instance of the family-level frame.
* **J-H.** `r2-g9-t3-hardness-or-collapse` Theorem A, Section 2, Theorem E (**read in full**): any
  undecidable reduction kills T3; `UM` open; robust schemes miss program points.
* **J-D.** `t3-rational-halting-reduction` Prop 1, Prop 3(a), Cor 2b (**read in full**): `(RED)` is
  exactly `UM` for `S = H`; `(EX)` "some rational O start exists" is **necessary** for `(RED)`;
  `(BND)` kills `(RED)`.
* **J-S3.** `c4-t3-s3-l1-collapse-off-strata` Theorem 5 (**read in full**): per stratum `W` with
  `Her(W)`, `T3-BV(W) ⟺ H0(W) ⟺` the dovetail is total on `D(W)`.
* **J-S1l3.** `c4-t3-s1-l3-herman-forces-proper-varieties` Theorem 3, Corollary 4 (**read**): under
  `Her` (and J1, J2') no BV certificate accepts a rational start with `V_x = M_full`.
* **J-S3l4.** `c4-t3-s3-l4-stable-proof-implies-not-herman` Theorem 4 (**read**): the codimension-two
  form for semialgebraic acceptance sets.
* **J-S1l4.** `c4-t3-s1-l4-herman-on-the-standard-strata` (**via** `c4-t3-s3-l1`, `b4-a` section 8):
  `Her` fails on the central, homographic and Sitnikov-type strata.
* **J-gap.** `c4-t3-s2-l4-standard-strata-exact` correction 1 (**via** `r2-g9-t3-rational-points-on-
  thin-sets` part D): a rational start with an irrational mutual distance is outside the lift frame.
* **J-EK.** `b4-t-termination-parabolic-p-witness` section 2(h) (**read**): "T3-for-P holds
  vacuously if `P ∩ Q = ∅`". Theorem E is its general form.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `CORE-c4-t3.md` | read |
| the eleven leaves named above | read (headers and the named statements in full) |
| `r2-g9-t3-hardness-or-collapse` program and `b4-x-integration-t3-alternative` | read (first pass) |
| Herman (ICM 1998), Julliard-Tosel, Moore 1990, Smith 2006, CMPA-Presas 2021, GMPS, Alekseev, Moeckel, Pila-Wilkie, Rogers, Sipser | **quoted, not read**; each enters only through a leaf's `sorry` |

Nothing below rests on an unread source; every dynamic or arithmetic input is a named `sorry`. No
float run is used; the program is exact and finite.

## 1. The statement, made exact

A start is a tuple of rationals (masses, positions, velocities). `G = 1`, hit distance `d > 0`. `X`
is the promise: `E < 0`, `NOHIT(d)` for all `t >= 0`, no escape with positive limit speed. Off `X` a
method may do anything. The start's **coordinates** are rational, so `X ⊆ Q^N`; a rational start may
still have an **irrational mutual distance** (e.g. `r_ij = sqrt 2`), and `X ∩ Q^N = X`. Write `X* = X`
for the input set. By J3 (Chazy trichotomy, `sorry`) `X = B ⊔ P ⊔ O`, with `B` the bounded kind, `P`
the escaping kind, `O` the rest.

**T3.** Three decidable relations `V_B, V_P, V_O` on (start, finite witness) that are **complete**
on `X` (every `x` of kind `K` has a `w`) and **sound** on `X` (if `x ∈ X` and `V_K(x,w)` then `x` has
kind `K`). By J-T1 and J-CR, T3 ⟺ there is a total decision method `f` on `X` ⟺ the kind function
`κ : X* → {B, P, O}` is computable ⟺ `B, P, O` each `Sigma_1` rel `X`. Write

* **C (collapse)** = T3 holds; **¬C (hardness)** = some of `B, P, O` is not `Sigma_1` rel `X`.

`C` and `¬C` exhaust (classical logic, no dynamics; J-4a T5). "T3 hardness-or-collapse" asks for a
witness of one horn. The task's own framing asks for the hardness horn in the form of a **reduction**
`f : N → X*`; by J-4a/T3 a reduction is **sufficient** for `¬C` and **not necessary** (the exact
witness for a kind being non-r.e. is a `co-H` or `Sigma_2`-complete reduction). Both remain open.

## 2. Theorem A: finite triviality, and why it matters

**Theorem A.** For every **finite** `F ⊆ Q^N` and every labelling of `F`, there are decidable
`V_B, V_P, V_O`, complete and sound on `F ∩ X`.

*Proof.* `F` is finite, so the table `x ↦ kind(x)` is decidable. The witness relation `V_K(x, w) :=
(x ∈ F ∧ kind(x) = K)` is decidable and depends on no `w`. Completeness: if `x ∈ F` has kind `K`
then `V_K(x, w)` holds for every `w`. Soundness: if `V_K(x, w)` holds then `kind(x) = K`. ∎
(Program: `a_finite_triviality_no_finite_hardness_witness` over every promise and labelling on six
points; `a2_single_start_is_always_certifiable` for the singleton case.)

**Consequence.** `¬T3` is **not** witnessed by any finite set of starts, and **in particular not by
any single start** — every start of `X` is trivially certified by the scheme supported on `{x}`. So
"no rational start has a decided kind" (the honest state of the tree, `CORE-c4-t3.md` section 4) is
**not** a step toward `¬C`: it is compatible with `C` and with `¬C` alike. The obstruction to `C`,
and the witness of `¬C`, must both be **infinite**, and the only finite descriptions of infinite
families available are **r.e.** families.

This is the finite-logic core of the remark in J-V ("on a finite promise T3 always holds, each point
getting its own witness"); made explicit here, it is the reason every *single-start* route to the
fork is empty.

## 3. Theorem B: the fork is a family-level question

**Theorem B.** (1) `T3 ⟺ κ` is computable on `X*`. (2) If `W ⊆ X*` is r.e. and `κ` is **not**
computable on `W`, then `¬T3`. (3) If `¬T3` is witnessed by a reduction `f` (total computable,
`f(n) ∈ X*` for all `n`, `n ∈ S ⟺ f(n)` has kind `K'`, `S` undecidable), then `W := f(N)` is r.e.
and `κ` is not computable on `W`. (4) The **program-input** impossibility of `b4-a` Theorem 5 is (3)
with the computable reals in place of `Q^N`; its rational version is exactly `UM`.

*Proof.* (1) is J-T1/J-CR restated (`κ` computable ⟺ a total decision method exists). (2): `κ`
computable on `X*` restricts to a computable function on `W ⊆ X*`. (3): `f` computable and total
makes `W = f(N)` r.e.; if `κ` were computable on `W`, then `n ↦ (κ(f(n)) = K')` would decide `S`
(J-4a T2), contradicting `S` undecidable. (4): J-5 Theorem 5 gives `M ↦ x(M)`, an r.e. family of
computable reals in `X` with `x(M) ∈ O ∩ X` iff `M` halts; the family is r.e. and its kind is not
computable, which is (3) with reals for rationals, and J-5 Theorem 6 shows the transfer to
rationals is not automatic. ∎ (Program: `b_non_separability_is_about_the_test_class`,
`c_faithful_reduction_exhibits_a_two_kind_family`; sorries `um_universal_machine_in_flow`,
`program_input_impossibility`, `element_obstruction`.)

**What this fixes.** `¬T3` is not a property of a start, a value, or a finite table: it is "the kind
function fails to be computable on some **r.e. family**". Equivalently, by (2), it is "some r.e.
family of rational starts carries a **computably inseparable** pair of kinds". This is the exact
sense in which the fork is a **uniformity** question. It also records the correct place of `EX`: by
(3) a hardness reduction lands an infinite family in `X*`; for a reduction into `B` the non-halting
images lie in `P ∪ O`, so `EX` ("some rational `P` or `O` start exists"; J-D Prop 3(a)) is
**necessary** for `¬C`, and `¬EX` therefore *suffices* for `C` (Theorem E).

## 4. Theorem C: single-start facts are not hardness witnesses

**Theorem C.** (i) A statement whose content is the failure of **one named decidable format** on
finitely many starts does not imply `¬T3`. (ii) A statement asserting the **existence of one start of a
given kind** does not imply `¬T3`.

*Proof.* (i) `¬T3` says **every** decidable scheme misses some start; the failure of one named format
on finitely many starts is compatible with another format (by Theorem A, the lookup scheme on those
starts, which is decidable) being complete and sound there. It constrains one format, not all. (ii)
Model: the promise `X' = {x₀}` consisting of that one start satisfies the statement, and by Theorem A
T3 holds on `X'`. So the statement is realized in a world where `T3` holds; it does not *force*
`¬T3`. ∎ (Program: Theorem A, `b_non_separability_is_about_the_test_class`.)

**Remark C1 (the frame, diagnosed, not refuted).** The c4-t3 frame's hypotheses are **single-stratum,
single-start** facts: `VAC(M_c)` ("a Zariski-dense rational start exists"), `H0(M_c)` ("none does"),
`Her(M_full)`. By J-S3 and J-S1l3 they yield at most the **conditional** statement J-S3/J-S1l3
(under `Her`, no **BV** certificate accepts a `D(W)`-start on the **lifted-rational** stratum) — a
statement about *one format on one stratum*, not a witness of `¬C`. This is the format-free reason the
first pass found the frame obstruction "conditional and possibly vacuous": the frame is a single-start
/ single-format hypothesis, while (Theorem B) a hardness witness must be an r.e. **family** with a
uniform separation failure. Remark C1 is a *diagnosis* supported by the read joins J-S3, J-S1l3; it
does not prove that `VAC` (or `Her`) is *consistent* with `C` in every model, which stays open.

## 5. Theorem D: the frame trichotomy, and the three named statements

Kept from the first pass and re-checked. Fix a rational level `c`, `M_c` = the level of all classical
integrals in the lift of t2, and for a `Q`-irreducible invariant stratum `W`: `D(W)` = the rational
starts with `V_x = W`; `H0(W)` = `X ∩ D(W)` empty; `VAC(W)` = its negation; `Her(W)` = `X ∩ W` has
empty interior in `W`; `T3-BV(W)` = every `x` in `X ∩ D(W)` has a sound box-and-variety certificate.

**Theorem D.** With the frame law of J-S3/J-S1l3 ("`Her(W)` and `VAC(W)` imply no certificate accepts
the `D(W)`-start"), the three cases `H0(W)` / `VAC(W) ∧ Her(W)` / `VAC(W) ∧ ¬Her(W)` are exhaustive
and pairwise disjoint; `H0(W) ⟹ T3-BV(W)` holds (vacuously), and `VAC(W) ∧ Her(W) ⟹ ¬T3-BV(W)`. There
is a frame-law instance with `T3-BV` holding, so the frame forces no lower bound by itself. (Program:
`d_frame_trichotomy_exhaustive_disjoint_and_vacuous`.)

The three named statements the task asks to make explicit:

1. **`H0(M_c)`** — no rational start of `X` is Zariski-dense in its level of all integrals. `C3` of
   `c4-t3-s3-l1`; the arithmetic core of `CORE-c4-t3.md` (4.2, 6). **Open.**
2. **Reduced Herman on `M_full`** — `Her(M_full)`: `X ∩ M_full` has empty interior in `M_full`. The
   hypothesis `H_A` of `c4-t3-s3-l4`, reached by `c4-t3-s1-l3`. A **variant**, not Herman's quoted
   energy-level question (an open set of the null `M_full` is energy-null). **Open.**
3. **Existence of a Zariski-dense rational start** — `VAC(M_c)`: some rational start of `X` has
   `V_x = M_full`. The proposed lemma `c4-t3-s2-l7` of `CORE-c4-t3.md` (6). **Open**; no such start
   is known and none is excluded.

**The task's "the obstruction may be vacuous".** Two independent vacuity modes, both real:

* the frame's, from Theorem D: if `H0(M_c)` holds, the frame's lower bound has an empty antecedent;
* the elementary one, Theorem E: if a kind is empty on `X*`, its coverage is free, so the collapse
  horn can hold for reasons that have nothing to do with the frame.

## 6. Theorem E: empty-kind freeness, and the real coverage burden

**Theorem E.** If a kind `K` is empty on `X*`, then `K` is `Sigma_1` rel `X` automatically (`K = X ∩
∅`), and every sound scheme covers it. Hence T3's coverage obligation bears only on the **nonempty**
kinds. (Program: `e_empty_kind_coverage_is_free`. Read join J-EK: `b4-t-termination-parabolic-p-
witness` section 2(h).)

**Consequences.**

* **`¬EX` suffices for the collapse.** If no rational start of `X` has kind `P` or `O` (`P ∩ Q^N = O ∩
  Q^N = ∅`), then on `X*` all starts are of kind `B`; the scheme `V_B ≡ true`, `V_P ≡ V_O ≡ false` is
  complete and sound on `X`, so **T3 holds**. So `C` is *implied* by `¬EX`. Combined with Theorem B(3)
  (`EX` is necessary for hardness), the fork's *elementary* gate is `EX`: `¬EX ⟹ C`, `¬C ⟹ EX`.
* **EX is not sufficient for hardness.** `EX` says one rational `P`/`O` start exists; `¬C` needs a
  whole r.e. family with a uniform separation failure (Theorem B). So `EX` decides the fork only in
  its negative direction.
* **The special strata can be vacuous.** `c4-t3-s1-l4` (via J-S1l4) puts `Her` false on the central,
  homographic and Sitnikov-type strata; there the frame is silent (Theorem D, case 3), and the
  collinear / mirror-isosceles strata never meet `X` at all, so on them coverage is free (Theorem E).

## 7. The two hardness routes, and their status

* **(H1) A reduction.** `UM`: a computable `M ↦ x_M` from Turing-machine codes to **rational** starts
  in `X` with `x_M ∈ B` iff `M` never halts. By J-4a T2/`t3-rational-halting-reduction` Prop 1 this
  kills T3. **Open.** The program-input family of J-5 Theorem 5 is the r.e.-family witness of
  Theorem B(4) in the computable-reals model; its rational version is exactly `UM`. By J-D Cor 2b,
  `(BND)` (a computable diameter modulus for bounded rational starts) would *refute* `UM`; `(BND)` is
  itself open.
* **(H2) Direct non-`Sigma_1`.** Prove some kind is not `Sigma_1` rel `X`. The exact witness is a
  `co-H` reduction (`Pi_1`-hardness) or a `Sigma_2`-complete reduction (J-4a T3). **Open.** By
  Theorem B(2) this too is a statement about an r.e. family, never a single start.

Neither route is reached, and `C` — the positive horn — is open for every rational start outside the
Kepler, homographic and Sitnikov-type strata (`CORE-c4-t3.md` 4.2). The honest picture: `C` is
gated above by the frame (`H0`/`VAC` + `Her`, format-relative to BV and lifted-rational starts) and
below by `¬EX`; `¬C` is gated by `UM` or a direct non-`Sigma_1` proof; all of `H0`, `VAC`, `Her`,
`EX`, `UM` are open, and no rational start has a decided kind.

## 8. What the frame leaves out (kept, since it bounds the frame)

1. **Most rational inputs.** The frame is for **lifted-rational** starts (`q, v, s = 1/r` rational).
   A rational start with an irrational mutual distance lifts to an irrational point (J-gap). The
   task's input set of rational starts is strictly larger than the lifted-rational starts.
2. **Format.** J-S3l4 reaches semialgebraic acceptance sets of codimension `<= 1`; analytic sets and
   infinite families of open conditions are not reached. By Theorem C(i) a per-start exact-algebraic
   certificate is a *different* (unnamed) format, so the frame's BV bar does not settle it.

## 9. Open statements (all named `sorry`s in the program)

1. `chazy_trichotomy_on_X` (J3); `t3_iff_each_kind_sigma1` (J-T1): textbook / read.
2. `h0_Mc` (`H0(M_c)`), `zariski_dense_rational_start_exists` (`VAC(M_c)`): the two sides of the frame
   gate, both open.
3. `reduced_herman_on_M_full` (`Her`), `herman_energy_level_question`: the variant and the quoted
   question.
4. `s1l3_obstruction_lower_bound`, `s3l1_frame_equivalence`, `her_fails_on_three_strata`: read
   conditionals.
5. `um_universal_machine_in_flow`, `element_obstruction`: the hardness routes (H1).
6. `ex_rational_p_or_o_start` (`EX`), `some_kind_not_sigma1`: the elementary gate and the direct
   hardness target (H2).
7. `program_input_impossibility`, `shift_embedding_gives_only_program_input_hardness`,
   `finite_data_cannot_hold_witness_bit`: the computable-real witness and its non-transfer.
8. `irrational_distance_starts_not_covered`: the coverage gap.

Inherited, kept open, not re-derived: A1, PB, `O_3b`, L5', N27, `(BND)`, `(MOD)`, IM-fin at Euler and
spatial levels, the direct Herman question, and the two textbook `sorry`s of the Chazy partition. No
`sorry` here stands for a step shown elsewhere in this file.

## 10. Checks run

* `uv run chemlean three_bodies/leaves/b4-x-integration-t3-hardness.chem.py`
  → `not finished (23 theorems; resting 17 on sorry)`. No theorem is false; the **six** finite-logic
  theorems (`a_finite_triviality_no_finite_hardness_witness`,
  `a2_single_start_is_always_certifiable`, `b_non_separability_is_about_the_test_class`,
  `c_faithful_reduction_exhibits_a_two_kind_family`,
  `d_frame_trichotomy_exhaustive_disjoint_and_vacuous`, `e_empty_kind_coverage_is_free`) have **no**
  `sorry`.
* `uv run chemlean --sorries …` → the seventeen names of section 9, in order.
* `uv run ruff check` and `uv run ruff format --check` on the program: pass.
* Not run (belongs to the group judge): `pytest`, `--sorries` on `general_theorem.chem.py`, and an
  independent second-agent sound check. No file outside this leaf changed; `general_theorem.chem.py`
  is untouched.

## 11. Verdict

**reduced.** T3 is undecided in both directions for every class of rational starts. This pass does not
repeat the frame reduction; it re-uses the frame as a read premise and proves a format-free
obstruction:

* **`¬C` is a family-level statement (Theorem B).** No single start and no finite set witnesses it
  (Theorem A); a hardness witness is an r.e. family with a uniform separation failure, and no
  single-format or single-start-of-a-given-kind fact supplies one (Theorem C, Remark C1). This is the
  format-free, quantifier-level reason the frame's obstruction is conditional and may be vacuous.
* **`C` is gated below by `¬EX` and above by the frame (Theorems B, D, E).** `¬EX ⟹ C` (empty-kind
  freeness); `¬C ⟹ EX` (a reduction lands rational `P`/`O` starts); the frame's `H0 / VAC ∧ Her`
  trichotomy is the required "the obstruction may be vacuous".
* The three named statements — `H0(M_c)`, reduced Herman on `M_full`, existence of a Zariski-dense
  rational start — are made explicit, and the frame's dependence on the **BV** format and the
  **lifted-rational** starts is recorded; the two hardness routes (`UM`; a direct non-`Sigma_1`
  proof) are both open. No `sorry` is discharged; the parent `D` is not decided.
