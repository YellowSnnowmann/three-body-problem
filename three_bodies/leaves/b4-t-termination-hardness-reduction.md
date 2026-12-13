# b4-t-termination-hardness-reduction: the halting reduction, its inseparability, and why the lemma's dichotomy is not exhaustive

Serves node **T3** of [LEAF_B.md](../../LEAF_B.md) ("coverage of every remaining rational input"),
group `t-termination`. Inventory residual IDs covered: **r24** (the halting reduction RED) and
**r35** (UM versus no-UM). This is the second pass on this file; it keeps the frame the first pass
established (now recorded in the sibling leaf [b4-t-termination-hardness-reductions](b4-t-termination-hardness-reductions.md),
which supersedes the first pass's re-derivation) and adds two results that pass did not have, plus a
correction. Program: [b4-t-termination-hardness-reduction.chem.py](b4-t-termination-hardness-reduction.chem.py)
(16 theorems; 7 checked outright, 8 named `sorry`s, and the assembly resting on them).

The lemma asks for **UM** (a total computable map from machine codes to *rational* starts `x_M in X`
with `x_M in B` iff `M` never halts, or the escape form for `P`/`O`) or for **no-UM** (the rational
starts of `X` lie in a decidable union of regions on which the kind is decided).

## Status

**reduced, `strict_closed = false`.** Neither horn is reached: UM is not supplied and no-UM is not
proved. What this pass adds, each a theorem or a proof, not a restatement:

* **IN (the inseparability theorem) — new, proved.** Under RED the two r.e. images `f(H)` and
  `f(co-H)` are **recursively inseparable**: every decidable set that holds `f(H)` and misses
  `f(co-H)` pulls back to exactly `H`. So RED forces a two-sided condition on the pair
  `(f(H), f(co-H))` of r.e. families of rational starts, not merely the hardness of one kind. Two
  corollaries: no decidable set on the image carries the kind bit, and the MOD impossibility drops
  out in one line (Section 2).
* **The trichotomy — new, proved.** For the B-kind, (H) "B is `Pi_1`-hard", (C) "B is decidable
  rel `X n Q^N`", (M) "neither" are mutually exclusive, and all three are consistent with the
  proven data. The explicit witness for (M) is B with the m-degree of the halting set `K`. **So
  the lemma's "UM or no-UM" is not exhaustive**, and (H) is sufficient but not necessary to refute
  T3 while (C) is necessary but not sufficient for it (Section 3).
* **The corner the two horns miss.** The correct exhaustive statement is not the lemma's pair but
  the three-way split; the third branch is where the resolution of the fork must look, and it is
  neither UM nor no-UM (Section 3).

Kept from the first pass, compactly: RED is exactly a two-sided separation (Section 2, Proposition
R1); the transfer RED `=>` not-T3 (Proposition T); the calibration `B` `Sigma_1`-hard, `O`
`Pi_1`-hard (Section 2, Proposition C). The first pass's `FD` ("a finite rational cannot hold the
witness bit") is **corrected** (Section 5).

**T3 is not proved and not refuted; the parent `D` is not decided; `T` is not closed.** No float run
is used.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-T1.** `t3-necessary-semidecidability` Theorem 1, Corollary 2 (read in full): a decision method
  on `X` exists iff `B, P, O` are each `Sigma_1` rel `X`; then each is `Delta_1` rel `X`.
* **J-CR.** `r2-g9-t3-coverage-reduction` Theorems A, B (read in full): complete + sound iff
  complete + exclusive iff the dovetail decides; soundness off `X` is free.
* **J-HC.** `r2-g9-t3-hardness-or-collapse` Theorem A (read in full): any *undecidable* `S`
  reducing into a kind kills T3; `Sigma_1` hardness is enough. Section 2 (read): the finite-data
  obstruction; UM open. Theorem E (read): a robust scheme misses program points, conditional on
  N27.
* **J-T3r.** `t3-rational-halting-reduction` Props 1, 2, 3, Cor 2a, 2b (read): RED refutes every
  decision method; the real gap is EX and TAIL. Remarks 1, 2 (read): length and count are not
  obstructions. Remark 3 (read): the flow must be a machine, not a tape.
* **J-MOD.** `b4-t-termination-b4-hardness-finite-rational-universal-machine` Theorem 3 (read): no
  computably-modulated reduction exists, given J-F. Re-proved here as a corollary of IN.
* **J-CAP.** `b4-t-termination-lower-bounds` Theorem 1 (read): rel `X`, `B` and `P` are not
  `Pi_2`-hard and `O` is not `Sigma_2`-hard; Lemma 2 (read): `Sigma_2 != Pi_2`, proved by hand
  there.
* **J-FORK.** `b4-a-admission-t3-coverage-or-hardness` Theorems 1 to 6 (read in full): the exact
  fork calibration; the two levels of hardness; the abstract frame is silent.
* **J-TRI.** Chazy trichotomy `X = B u P u O` (`r2-g9-t3-chazy-partition`, read in status). Sorry
  `chazy_trichotomy_on_x`.
* **J-F.** `r2-g9-t3-flow-computable` (header, read): `size(x, t)` is a computable real uniformly
  on `X`. Sorry `flow_computable_on_x`.
* **J-C4.** `CORE-c4-t3.md` (read), `c4-t3-s3-l1-collapse-off-strata` Theorem 5 (read),
  `r2-g9-t3-rational-points-on-thin-sets` (read), `c4-t3-s3-l2` (status read): off the special
  strata, dovetail-total `<=>` `H0(M_c)` `<=>` T3-BV(W) per stratum with `Her(W)`; `H0(M_c)` is
  open; soft properties do not decide it.

Sources, read status. **Read:** the leaves above, `LEAF_B.md` (T/T1-T3 rows), `CONTINUE.md`,
`three_bodies/leaves/README.md`, `ROUND2.md` (g9-t3), `B-NONH-AUDIT.md` section 10, and the
first-pass leaves `b4-t-termination-hardness-reductions` (sibling), `b4-t-termination-lower-bounds`,
`b4-t-termination-b4-hardness-finite-rational-universal-machine`, `b4-a-admission-t3-coverage-or-hardness`,
`c4-t3-s3-l3-sitnikov-test-model`. **Quoted, not read:** Moore 1990, Smith 2006,
Cardona-Miranda-Peralta-Salas-Presas 2021, Tao 2017, Alekseev, Herman (ICM 1998), Julliard-Tosel,
GMPS 2022, Pila-Wilkie, and `notes/5`, `notes/27` (read by earlier leaves, not re-read here).
**Nothing below rests on an unread source**; every dynamic or arithmetic input is a named `sorry`.

## 1. The statement, made exact

A start is a tuple of rationals (masses, positions, velocities). `G = 1`, hit distance `d > 0`. `X`
is the promise: `E < 0`, `NOHIT(d)` for all `t >= 0`, no escape with positive limit speed. By J-TRI,
`X = B u P u O`, the sets of bounded size, size to infinity, and the rest.

`H` is the halting set, `K = H`. **RED:**

> There is a total computable `f` from Turing-machine codes to `X n Q^N` such that, for every `M`,
> `f(M) in B` iff `M` halts, and `f(M) in O` iff `M` does not halt.

Two demands the lemma leaves half implicit, kept here: `f` lands in `X` for every code; `f` is
**total and halts**, so `f(M)` is a finite object computed without waiting on `M` (J-T3r Remark 3).

**The lemma's two horns, made exact.** Fix the kind `B`. Write

* **(H)** `B` is `Pi_1`-hard rel `X`, i.e. `co-H <=_X B`; equivalently (Appendix A) **UM^B**, a
  total computable `M |-> x_M in X n Q^N` with `x_M in B` iff `M` never halts.
* **(C)** `B` is decidable rel `X n Q^N`; equivalently (**no-UM(B)**) the rational starts of `X`
  carry a total computable decision of `B` (Section 3, Part A).

## 2. Three proved frames: the two-sided form, the transfer, the inseparability

**Proposition R1 (two-sided form; from the sibling leaf).** For a total `f : N -> X n Q^N` the
following agree: (a) `f(n) in B <=> n in H` and `f(n) in O <=> n in co-H`; (b) `f^-1(B) = H` and
`f^-1(O) = co-H`; (c) `f^-1(B) = H` and `f^-1(P) = empty`. So RED is `f^-1(B) = H` and
`f^-1(P) = empty`. (Program: `the_reduction_is_exactly_a_two_sided_separation`; the O-side is not
free.)

**Proposition T (transfer).** If RED holds, T3 fails. *Proof.* A total decider `g` on `X` composed
with `f` gives `n in H <=> g(f(n)) = B`, a computable test for `H`. Contradiction. ∎

**Proposition C (calibration).** RED gives `H <=_m B` and `co-H <=_m O`. With J-CAP (`B in Sigma_2`
rel `X`, `O in Pi_2` rel `X`, `B` not `Pi_2`-hard, `O` not `Sigma_2`-hard) these are the exact
bottom levels; `O` `Pi_1`-hard sharpens "`O` is not `Sigma_1`". (From the sibling leaf.)

**Theorem IN (inseparability) — new.** Let RED hold through a total computable `f`. Then the two
r.e. sets `f(H)` and `f(co-H)` are disjoint and **recursively inseparable**: there is no decidable
`D` with `f(H)` inside `D` and `D` disjoint from `f(co-H)`.

*Proof.* Both are r.e. (images of r.e. sets under a total computable map). Disjoint: a common
element would be in both `B` and `O`. Suppose `D` is decidable, holds `f(H)`, misses `f(co-H)`. Let
`E = f^-1(D)`, decidable. If `n in H`, then `f(n) in f(H) <= D`, so `n in E`. If `n in co-H`, then
`f(n) in f(co-H)` is not in `D`, so `n` is not in `E`. Hence `H <= E <= H - co-H = H`, so `E = H`,
and `H` is decidable. Contradiction. ∎

*(Program: `a_separator_pulls_back_to_the_halting_set` — for every one of the 256 subsets of a
finite point set, a separator pulls back to exactly `H`.)*

**Corollary IN1 (no decidable kind-information on the image).** Under RED, `B n image(f)` is not
decidable; neither is `O n image(f)`. *Proof.* `B n image(f)` holds `f(H)` and misses `f(co-H) <= O`;
by IN it cannot be decidable. ∎

**Corollary IN2 (MOD; re-proves J-MOD).** No RED is *computably modulated*: no total computable
horizon `beta` and decidable `W` read the halting bit off the orbit segment `Phi_{[0, beta(M)]}(x_M)`.
*Proof.* Such a `W` composed with `f`, `beta` and the flow (computable at a rational time by J-F)
decides `H`. ∎ *(Program: `a_dominating_horizon_turns_the_read_into_a_decider`,
`a_short_horizon_misses_a_late_halt`.)*

**What IN says.** RED is not merely "a kind is hard": it forces the two *families* `f(H)`, `f(co-H)`
to be inseparable, so the halting bit cannot sit in any decidable predicate of the image. This is
the sharpest form of "the flow itself must run the machine", and it yields MOD without a separate
argument. It also shows the first pass's necessity list is not enough: `EX, EXC, NB` are all
statements about *one* kind or *one* family, and none of them says the two families are inseparable
(Program: `the_reduction_is_not_implied_by_its_shadows` — `EX, EXC, NB`, HALT-OPEN can all hold for
a map that is not RED).

## 3. The trichotomy: the lemma's dichotomy is not exhaustive

Fix the kind `B` and its m-degree `b` rel `X`. Define three properties:

* **(H)** `b` is `Pi_1`-hard.
* **(C)** `b` is decidable.
* **(M)** neither.

**(i) They are mutually exclusive and exhaustive. (H) and (C) cannot both hold** (else `co-H`
reduces to a decidable set, so `H` is decidable). **(M) is their complement.** So `(H) or (C)` is
exhaustive **only if (M) is empty**.

**(ii) (M) is not empty — the abstract witness.** Take the abstract frame `X = N`,
`B = K = {e : phi_e(e) down}`, `P = empty`, `O = co-K`. Then:

* `X = B u P u O` (a partition). `B, P in Sigma_2` and `O in Pi_2` (`B = K` is `Sigma_1 ⊆
  Sigma_2`; `P = empty`; `O = co-K` is `Pi_1 ⊆ Pi_2`). The cap holds: `B` is not `Pi_2`-hard (else
  `Tot`, `Pi_2`-complete, is `<=_m K` and would be r.e.); `P = empty` is not `Pi_2`-hard; `O =
  co-K` is not `Sigma_2`-hard (else `K <=_m co-K`, making `K` `Pi_1`, hence decidable). So the proven
  bounds and the cap all hold.
* `B = K` is **not** `Pi_1`-hard: if it were, `co-K <=_m K`, so `co-K` would be r.e., and with `K`
  r.e. `K` would be decidable. And `B = K` is not decidable. So `(M)` holds. ∎

**This supersedes the first pass**, which claimed the lemma's two routes are exhaustive and "each
horn is the negation of the other's conclusion". For the B-kind that is wrong: the named routes are
(H) and (C), and (M) is a third possibility, consistent with the proven data and non-empty
abstractly. The exact calibration:

* (H) (the lemma's UM) is **sufficient but not necessary** to refute T3: any undecidable reduction
  into a kind already kills T3 (J-HC Theorem A), and a `Pi_1`-hard `B` is only one way to have one.
* (C) (the lemma's no-UM) is **necessary but not sufficient** for T3: T3 needs all three kinds
  `Delta_1`, and (C) for `B` alone is compatible with not-T3 when, say, `O` fails to be `Sigma_1`.
* (M) is neither a way to refute T3 by a reduction nor a way to prove it. A resolver can find
  themselves in (M) holding neither route.

So the two named routes are not the whole resolution space of the lemma.

**(iii) The fork, exactly.** By J-T1 and J-FORK:

| Outcome | Statement |
| --- | --- |
| T3 | `B, P, O` each `Sigma_1` (equivalently `Delta_1`) rel `X`: a complete scheme exists |
| not-T3 | some kind is **not `Sigma_1`** rel `X` |
| (sufficient for not-T3) | some **undecidable** `S` reduces into a kind (J-HC Theorem A); `Sigma_2`/`Pi_2`-completeness is stronger than is needed |

T3 and not-T3 are exhaustive and exclusive, by classical logic. The lemma's two routes sit inside
them as one sufficient negative test (H) and one necessary positive test (C). Neither is the
exhaustive criterion, and the witness (M) shows the negative side can be reached without (H).

*(Program: `the_three_horns_are_mutually_exclusive` and `the_abstract_frame_admits_all_three_horns`
— a finite many-one degree picture in which `toppi1` witnesses (H), `dec` witnesses (C), and `top1`
witnesses (M), each satisfying `B in Sigma_2` and `B not Pi_2`-hard.)*

## 4. Why neither horn is reached

**(H) is open.** UM^B needs the Newtonian three-body flow to simulate an arbitrary machine from
finitely many rational bits. Four named obstructions, none a refutation:

* the reduction cannot be computably modulated (Corollary IN2), so it must use an unbounded,
  non-computable horizon;
* the known embeddings (J-HC Section 2, J-T3r Remark 3, `notes/5`, `notes/27`) are shift or
  oracle-tape embeddings: the machine code rides an infinite input tape, so they give program-input
  hardness, not a machine in the flow (Section 5);
* a successful UM would give a rational start in `O` (EX), which is open off the special strata;
* by IN it must exhibit two inseparable r.e. families of rational starts, which no known
  construction does.

**(C) is open.** no-UM(B) is `B` decidable rel `X n Q^N`. By J-C4, off the special strata the
dovetail that runs F1 and F2 is total on the rational starts of a stratum `W` with `Her(W)` **iff**
`H0(W)`, and `H0(M_c)` (no rational start of `X` has orbit closure equal to its level of integrals)
is open; on the special strata (central, homographic, Sitnikov-type) `Her` fails and open
certificates exist, but the recursion cannot be run over all strata (`c4-t3-s3-l1` section 4.1).

The lower-bound side and the existence side meet at one gate: by `b4-t-termination-lower-bounds`
Theorem 3, any hardness of `B` implies a rational start of `X` outside `B`, i.e. `EX`.

## 5. The named-class obstruction, and the corrected finite-data claim

**Theorem IN2 / MOD (Section 2).** The named class of *computably-modulated reductions* is empty,
unconditionally given J-F. It is a proper subclass of all templates; a non-modulated template is not
excluded, so this is an obstruction for a named class, not a lower bound on T3. It is the honest
replacement the lemma asks for in place of a general lower bound.

**The corrected `FD`.** The first pass wrote "a finite rational cannot hold the witness bit". That is
false as stated: a rational start is finite, but a finite rational **can** encode an arbitrary
machine code (`b4-t-termination-lower-bounds` section 5). What the known constructions actually do
is *transmit* an itinerary — the machine's program or oracle is the infinite input tape, and the
flow only *shifts* along it. The correct block is therefore:

> **no-embedding.** No known embedding makes the flow **compute**: a shift reads data; a universal
> machine runs it. RED needs the flow to run the machine from finite rational data.

This is a reading join (sorry `known_embeddings_are_oracle_tape`), not a proof. What IS proved here
is IN: RED forces the two images to be inseparable, which no shift embedding supplies.

**The known named-class obstructions, with exact status.**

| Class | Obstruction | Status |
| --- | --- | --- |
| computably-modulated reductions | empty (J-MOD; re-proved as IN2) | proved, given J-F |
| finite-prefix / itinerant-continuous verifiers | incomplete | proved, given GMPS Theorem 1.4 (`b4-t-termination-lower-bounds` Theorem 4) |
| robust (interval) schemes | miss infinitely many program points | proved-conditional on N27 (J-HC Theorem E) |
| semialgebraic verifiers on a Zariski-dense start | incomplete | proved-conditional on reduced Herman (`c4-t3-s1-l3` Theorem 3, `c4-t3-s3-l4`) |
| every reduction with all-robust targets | refutes Herman | proved-conditional (J-C4, `c4-t3-s1-l5`) |

## 6. What the program checks, and the sorries

`uv run chemlean three_bodies/leaves/b4-t-termination-hardness-reduction.chem.py` prints `not
finished (16 theorems; resting 9 on sorry)`. The 7 finite-model theorems with no `sorry`:

* `the_reduction_is_exactly_a_two_sided_separation` — R1.
* `a_separator_pulls_back_to_the_halting_set` — IN.
* `the_three_horns_are_mutually_exclusive`, `the_abstract_frame_admits_all_three_horns` — the
  trichotomy.
* `a_dominating_horizon_turns_the_read_into_a_decider`, `a_short_horizon_misses_a_late_halt` — MOD.
* `the_reduction_is_not_implied_by_its_shadows` — IN's sharpening of the necessity list.

`uv run chemlean --sorries ...` lists exactly eight, each standing for **every** case and naming its
source or open step:

1. `chazy_trichotomy_on_x` — J-TRI.
2. `flow_computable_on_x` — J-F.
3. `textbook_recursion_theory` — `K` undecidable; r.e. and co-r.e. implies decidable; `Tot`
   `Pi_2`-complete hence not r.e. (so `K` is not `Pi_1`-hard). Quoted from memory; no text opened.
4. `um_universal_machine_in_flow` — the (H) horn; open.
5. `no_um_collapse_on_a_decidable_cover` — the (C) horn; open.
6. `ex_some_rational_start_in_o` — EX; open.
7. `h0_Mc_and_zariski_gate` — the c4/H arithmetic interface; owned by the c4/H fleet.
8. `known_embeddings_are_oracle_tape` — the corrected `no-embedding` reading; sources quoted.

No `sorry` stands for a step shown elsewhere in this file. No `sorry` is replaced by a few cases. No
float literal appears; the program is exact integer, boolean and finite-set arithmetic. `ruff check`
and `ruff format --check` pass.

## 7. Appendix A. Two recursion-theory steps, proved

Both are elementary; they are written out so nothing rests on an unread text beyond "`K` is
undecidable".

**(A.1) `K` is not `Pi_1`-hard.** If every `Pi_1` set reduced to `K`, then `co-K` (which is `Pi_1`)
would satisfy `co-K <=_m K`, so `co-K` would be the pullback of the r.e. set `K` under a computable
map, hence r.e.; with `K` r.e. this makes `K` decidable. Contradiction. So `(M)` can be witnessed by
`B = K`. (This is step (ii) of Section 3.)

**(A.2) `UM^B <=> B` is `Pi_1`-hard.** `co-H` is `Pi_1`-complete. If `co-H <=_X B` through a total
computable `f` into `X`, then `M` never halts `<=> f(M) in B`, so `f` is UM^B. Conversely UM^B
gives `co-H <=_X B`. ∎

## 8. Sound check (mine, by reading; not a second agent)

The task asks for a second agent's sound check; I did not have one, so this is my own reading and
`strict_closed` stays false.

* **IN reviewed.** Every step: images r.e. (image of r.e. under total computable), disjoint (`B n O =
  empty`), the pullback `E = f^-1(D)` is decidable, `H <= E <= H`, so `E = H`. The one input is `K`
  undecidable. **No missing case.** The finite model exhausts all subsets of the point set.
* **Trichotomy reviewed.** (H) and (C) exclusive uses only the transfer of the reduction; (M) is a
  definition; the witness `B = K` uses (A.1) and `K` undecidable. The only inputs are J-CAP, J-T1,
  J-TRI. **Sound.**
* **MOD reviewed.** The composite is total computable; J-F is the only dynamic input. **Sound,
  conditional on J-F.**
* **Shadows reviewed.** The model is a finite instance; it shows `EX, EXC, NB`-shape and HALT-OPEN
  do not imply RED, matching IN. Honest about being a model of the *frame*, not the flow.

## 9. Refuted parents stay open

Each refuted general principle is recorded as **open**, not as closure: the general Herman
robustness principle (`c4-t3-s1-l5`) constrains where a hardness proof may land; the Picard VI
refutation (`c4-t3-s2-l3`) refutes a general D-variety route, not `H0(M_c)`; the count route
(`c4-t3-s3-l5`) shows no count decides `H0(M_c)`. **Forbidden moves** (recorded; none proves a lower
bound): reading the verdict off measure or Baire category; off the failure of robust formats; or off
computable-real hardness (`b4-t-termination-lower-bounds` section 5). The abstract frame does not
decide the fork.

## 10. Verdict

**reduced, `strict_closed = false`.** Neither horn is reached: UM is not supplied and no-UM is not
proved. New this pass: **IN** (RED forces the two r.e. images `f(H)`, `f(co-H)` to be recursively
inseparable, hence no decidable set on the image carries the kind bit, and MOD follows in one line);
the **trichotomy** (for the B-kind the three properties (H)/(C)/(M) are mutually exclusive and
exhaustive by definition, but (H) or (C) alone is not, since (M) is non-empty in the abstract frame
with the explicit witness `B = K`), which supersedes the first pass's claim that the lemma's UM or
no-UM routes are exhaustive and calibrates (H) as sufficient-but-not-necessary and (C) as
necessary-but-not-sufficient; and the correction of `FD` to the precise `no-embedding` reading. **T3 stays open; `T` is not closed; `D` is not decided.** The
exact false parent under a UM/RED is `what_is_left_is_open` / node `T` / node `D`, not
`the_general_theorem`.
