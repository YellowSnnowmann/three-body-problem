# b4-t-termination-eff-witness-verifiers: total verifiers with explicit bounds, and L5'

Serves node **T** (T1/T2/T3) of [LEAF_B.md](../../LEAF_B.md) and the group `t-termination`
residual IDs **r11** (finite checking: a total verifier with an explicit operation bound) and
**r12** (the parabolic sublemma **L5'**) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 10
("r10-r13: dovetail; finite checking; L5'; coverage"). Kind: computation. Program:
[b4-t-termination-eff-witness-verifiers.chem.py](b4-t-termination-eff-witness-verifiers.chem.py)
(`uv run chemlean`: 39 theorems; **25 rest on nothing but their own numbers**, 14 on `sorry`;
`--sorries` lists the 14).

## Status

**reduced.** Two deliverables, two outcomes, neither is closure.

1. **r11, the total verifier with an explicit bound — proved-conditional.** For each of the
   three formats `F_B`, `F_P`, `F_O` I give a verifier `V_K(x, w)` that is total (halts on
   every pair, accepting or not) with an explicit operation bound `F_K(x, w)`, whose
   acceptance is sound by `t2` Theorems 1, 3, 4 and the encodings `D2` to `D4'`, and which
   accepts `x` with answer `a` only when `x` is in the interior of the answer set `A_a`
   **relative to an invariant variety `V0` through `x`** (t2 Theorem 5). This is the exact
   content of `t2` Theorems 5 and 6, restated per format with the bound pinned down; its
   finite core is machine-checked here (program Parts A, B, C).
2. **r12, L5' — not decided; sharpened by a new obstruction.** L5' is not settled in either
   direction. This pass keeps the first pass's reduction and **adds a new, sharper
   obstruction** (Program Part E, section 2): the exclusion method of `t2` Theorem 7
   provably cannot reach a thin witness (Theorem O1), and **every standard invariant stratum
   is excluded by a small list of filters except two** (Theorem O2). The two survivors are
   closed exactly by a per-row Q_T (Theorem O3). So a witness of L5' must be a **non-standard
   invariant variety** (an orphan or a proper invariant subvariety), where the tree has no
   theorem: `status = reduced`, `strict_closed = false`.

**What this pass adds over the first.** (i) The exclusion of Theorem 7 is shown to be an
exclusion of a *hypersurface* and nothing thinner — its dimension (n-2) lies strictly above
the L5' window (max n-3), so Q_P and Q_T alone exclude no thin witness. The first pass left
this implicit. (ii) The standard-strata filter: the first pass's Remark 3.1 was a hand remark
that missed the Sitnikov-type stratum and rejected the planar stratum for a reason the
definition does not support (a witness needs `V_x` in `W^s` only *near* `x`, not globally, so
the planar level is not excluded that way). The filter here is a table with a
machine-checked verdict. (iii) The verdict that a witness must be non-standard.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1.** `t2-finite-checkability-of-witnesses` Theorems 1, 3, 4, 5, 6, Proposition 4.1 and
  sections 1, 3, 4, 5, 5.1, 6, 8, **read in full**. The soundness of the four encodings
  `D1` to `D4'`, the totality bound and the box-and-variety dichotomy are taken as written;
  `t2` in turn rests on its own joins `J2` to `J4`.
* **J2.** `r2-g9-t3-parabolic-witness-L5prime` Theorems 1 to 6, Proposition 7, Corollaries
  2.1 and 5.1, Remarks 4.1 and 5.2, sections 0, 5, 7, 8, **read in full**. The smallest
  invariant variety `V_x`, its rational generators, the dimension window (Corollary 5.1),
  the necessary condition `N(x)` (Theorem 4), the real null set (Theorem 6) and the Zariski
  density of P (Prop 7) are taken as written, on the quoted `Q_P`, `Q_T`.
* **J3.** `b4-x-integration-effective-t2-t3` sections 2 to 4, **read in full**. The dovetail
  schedule, the corrected runtime (`s* = max(j, |w|, t)`), the four finite encodings and the
  finite core of the dichotomy are the same statements; I reproduce their finite cores and
  do not re-derive the analysis.
* **J4.** `r2-g9-t3-parabolic-sigma1-via-limit-binary` sections 4 to 6, **read**. Theorems B
  and E fix the *shape* a P witness must have: an invariant algebraic variety, which is L5'.
* **J5.** `c4-t3-s1-l4-herman-on-the-standard-strata` Theorems 1, 2, 4, 5 and the tables of
  sections 2 and 7, **read in full**. This is the source of the stratum filter of Theorem
  O2: the collinear and the two mirror isosceles strata meet no point of X; the Sitnikov-type
  stratum has an open band of bounded (kind B) orbits; the central and homographic strata are
  Kepler-like with all X-points of kind B; the reduced-degree-of-freedom counts give the
  codimensions. The planar and spatial levels are the open rows there.
* **J6.** `CORE-c4-t3.md`, **read**. Section 4.3's three reasons the c4 obstruction may be
  empty, and its proposed `c4-t3-s2-l7`, are where the existence a witness needs is left.
* **J7.** The dimension convention (as in `r2-g9-t3-parabolic-witness-L5prime` section 0(b)):
  `M` is the level of **all** classical integrals of `x` (energy, momentum, centre of mass,
  angular momentum), an invariant real algebraic set defined over `Q`, and `dim M = n-1` for
  the lifted ambient dimension `n`. I use this convention throughout and keep it in mind: it
  is the L5' leaf's, and it differs from the reduced-degree-of-freedom counts of J5 by a
  fixed offset, which does not change any codimension the filter reads.
* **J8.** The three-body field becomes polynomial in the lift `s_ij = 1/r_ij` (J1 of t2); the
  checks of `V_K` are exact over `Q`. From `t2` join J1 (planar case checked there), the
  three-body case by reading.

Sources, with read status.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (T rows); `leaves/README.md`; `CONTINUE.md`; `B-NONH-AUDIT.md` section 10 | read |
| `t2-finite-checkability-of-witnesses.md` (whole); `t2-dovetail-semidecision.md` (head) | read |
| `r2-g9-t3-parabolic-witness-L5prime.md` (whole); `r2-g9-t3-parabolic-sigma1-via-limit-binary.md` (whole) | read |
| `b4-x-integration-effective-t2-t3.md` (whole); `CORE-c4-t3.md` (whole); `c4-t3-s1-l4` (whole) | read |
| `b4-t-termination-b4-exact-complete-bounded-certificates.md`, `b4-t-termination-b4-exact-parabolic-finite-witness.md` (whole), `b4-t-termination-b4-exact-sound-dovetail-and-classification.md` (head) | read |
| `c4-t3-s2-l3-codimension-two-strata.md` (head), `b4-t-termination-b4-hardness-rational-thin-set-decision.chem.py` (head) | read in part; used only for the orphan remark (section 3) |
| `c4-t3-s2-l2`, `c4-t3-s2-l6`, `c4-t3-s3-l3` | **not read**; quoted through the read leaves. Nothing here rests on them. |
| McGehee 1973; Robinson 1984; Baldoma-Fontich-Martin; Moeckel 2007; Guardia-Martin-Paradela-Seara 2022; Bruns; Painleve; Jouanolou; Alekseev; Sitnikov | **quoted, not read**. `Q_P`, `Q_T` and the row Q_T of Theorem O3 are attributed to them; the results rest on the statements as the read leaves give them. |
| Moore, *Interval Analysis*; Lohner; Neumaier | **quoted, not read**. The source of the textbook joins `L1`, `L2` in `t2`. |

No float run is used. Every number in the program is an exact integer, or a prover identity.

## 0. Setting, and the two deliverables corrected

A start `x` is a tuple of rationals (masses, positions, velocities); `G = 1`, hit distance
`d > 0`. Lift to the polynomial field of J8. The promise set is `X = {E < 0, NOHIT(d) for all
t >= 0, no escape with positive limit speed}`, and `X = B ⊔ P ⊔ O` by the `limsup` and
`liminf` of the diameter (`r2-g9-t3-chazy-partition`, quoted). A **format** is a fixed field
layout for a finite witness string `w`; `V_K(x, w)` is the checker for format `K in {B, P,
O}`, with accepted set `A_K = {x : exists w, V_K(x, w)}`. **T2** asks for total finite-witness
verifiers; **T3** asks for `A_B, A_P, A_O` complete and sound on `X`.

* **Deliverable 1 (r11).** For each of `F_B, F_P, F_O`, a total `V_K` with an explicit
  operation bound, sound by Theorems 1, 3, 4 and `D2` to `D4'`, accepting only starts in the
  relative interior of `A_a` inside an invariant variety through `x`. *Correction (C1):* a
  verifier cannot be claimed to **find** a witness; totality is for the **checker**, and
  existence of a witness for a given `x` is T3, not r11. I state and prove only totality,
  soundness and the acceptance dichotomy.
* **Deliverable 2 (r12).** Settle L5'. *Correction (C2, from `t2` and L5' section 0):* L5'
  as `t2` writes it is mis-quantified. The task's **existence form** (there is *some* pair
  `(x, V_x)`) is weaker than the **universal form** that T3 for P actually needs (every
  rational P-start has one). The task asks for the existence form; I settle neither, and
  state both exactly (Theorem L3).

## 1. The total verifier per format, with an explicit operation bound (r11)

The checker for each format is a fixed finite sequence of exact rational operations: it
parses `w` (rejecting a malformed string), then runs the listed checks. Every check has a
fixed finite operation count, read from the sizes carried in `w`. From `t2` section 1 and 6
(join J1):

* one validated Taylor step (encoding `D1`) costs at most `n m p (N+2)^3` interval products
  (program `the_cauchy_product_cost_is_below_the_cubic_step_bound`);
* one polynomial identity (encoding `D2`, and a Darboux identity) costs at most `binom(n+D,
  D)` monomials (program `the_identity_check_counts_every_monomial`);
* one sum-of-squares check (encoding `D3`) costs `O(r^3)` rational operations for an `r x r`
  exact LDL^T;
* one box-in-a-union test (encoding `D4`) costs `O(k log k)` comparisons per coordinate for
  `k` boxes;
* the bit size of every intermediate number is at most `3N + 4` times the largest bit size in
  `w`, because each operation reads only numbers from `w` (program
  `the_bit_size_factor_is_linear_and_at_least_one`).

**Theorem V1 (totality and the bound).** For each `K in {B, P, O}`, `V_K(x, w)` halts on
every pair `(x, w)`, and its number of rational operations is at most

    F_K(x, w) = (3 N + 4) * [ S_chains * n m p (N+2)^3 + S_id * binom(n+D, D)
                              + S_ldl * r^3 + S_union * csort(k) ],

where the seven sizes `n, m, p, N, D, r, k` and the four multiplicities `S_*` are read off
`w`, and `csort(k) = k * ceil(log2 k)`. `F_K` is a positive integer for every admissible `w`
and is nondecreasing in each size (program
`the_per_format_bounds_are_total_positive_and_monotone`,
`each_of_the_three_formats_has_a_total_explicit_bound`). The three formats read the fields:

| Format | Blocks whose sizes enter `F_K` | Answer |
| --- | --- | --- |
| `F_B` | start box; per-excursion chains (`D1`); a barrier (`D3`) and/or one closed graph (`D4`); floor and diameter comparisons | B |
| `F_P` | a certified prefix chain (`D1`); the exact part (`D2`, degree `D`); a tail barrier (`D3`) on `Omega_out` | P |
| `F_O` | chain to the section; the parametric family with rational-function bounds; per-transition chains (`D1`); the change-of-pair maps | O |

*Proof of V1.* Parse `w`; reject if it does not parse (finitely many reads). Then execute
the format's check list in order. Each check is one of the four encodings, with the cost
above; the format has finitely many checks because the block multiplicities `S_*` are read
from `w` and `w` is finite. The bracket in `F_K` bounds the whole run. Because each operation
reads only numbers written in `w`, no bit size accumulates; the factor `3N + 4` bounds the
largest. So `V_K` is total and bounded by `F_K`. Program Part A checks the exact arithmetic of
every factor. QED (from `t2` Theorem 6, join J1).

**Theorem V2 (soundness).** If `V_K(x, w)` accepts, then, given the named `L1` (Taylor
recurrence, Picard-Lindelof, interval inclusion) and `J8`, `x` has kind `K`.

*Proof.* Each accepted block is one of the sound encodings of `t2`: `D1` encloses the true
flow on its horizon (Theorem 1); `D2` propagates an exact identity for all time; `D3` keeps a
vector barrier forward invariant (Theorem 3, the Metzler comparison `D3`); `D4` and `D4'`
bound the diameter or force the peak divergence (Theorem 4). The witness names a start set
`T = Y ∩ V0` and states its infinite-time data **for every point of `T`**, so the conclusion
holds for the whole future of `x`. Combining the blocks gives kind `K`. QED (join J1).

**Corollary V2.1 (one answer per start).** By V2 the accepted set of `V_K` lies in the answer
set of kind `K`; since `B, P, O` partition `X`, the three accepted sets are pairwise disjoint
on `X`, and an accepted start has exactly one kind (program
`each_format_carries_one_answer_and_the_answers_are_disjoint`). This is the soundness input
`H_S` of the dovetail.

**Theorem V3 (box-and-variety dichotomy; `t2` Theorem 5).** Let `V` accept `x` with answer
`a`, and suppose every infinite-time part of `w` is discharged by `D1` to `D4'`, each stated
for **every point** of a set `T = Y ∩ V0` with `Y` a rational box and `V0` either all of `M`
or a real algebraic invariant variety given by Darboux identities in `w`, with `Phi_t(x) in
T` for some checked time `t`. Then (a) `Phi_t^{-1}(T) ⊆ A_a`; and (b) if `Y` is a full box
with `Phi_t(x)` in its interior, then `x` is in the interior of `A_a` **relative to `V0`**
(the whole level if `V0 = M`).

*Proof.* (a) The encodings `D1` to `D4'` and `D2` are stated for every point of their box or
variety, and the data of `w` do not depend on which point is used; so every `y in T` has
answer `a` on its future, and `A_a` is flow-invariant, so `Phi_t^{-1}(y)` has answer `a`.
(b) `V0` is invariant, so `Phi_t` maps `V0` to `V0` near `x`, and `Phi_t^{-1}(int Y ∩ V0)` is
open in `V0` and contains `x`. QED (join J1).

Program Part B checks the finite core with the relative clause explicit: exhaustively over
every bijection of a 4-point universe and every invariant `A`, `V0` and box `Y`, a uniform
witness set `T = Y ∩ V0 ⊆ A` has `Phi^{-1}(T) ⊆ A`
(`the_preimage_of_a_uniform_witness_set_lies_in_the_answer_set`); the same statement holds
for each of the three format names (`the_dichotomy_is_the_same_statement_for_all_three_formats`);
and `acceptance_is_relative_interior_inside_the_answered_variety` exhibits the proper-variety
case: with `A = V0 = {0,1}` and `Y` the whole universe, `x = 0` is `V0`-interior in `A` but
**not** ambient-interior, so "relative to `V0`" is not the ambient interior.

**Corollary V3.1 (echo of `t2` Corollary 5.1; the P gate).** If `A_a` has empty interior in
`M`, then any accepted witness for `a` uses a **proper** invariant variety `V0` through `x`,
and `A_a` contains a nonempty set open in `V0`. Under `Q_P`, `A_P` has empty interior (t2
Theorem 8); under `Q_P, Q_T`, no invariant hypersurface of `M` carries an open piece of `A_P`
(t2 Theorem 7). So a P witness forces `2 <= dim V0 <= n-3` with a relative neighbourhood in
`W^s`. This is the gate to L5'.

**The dovetail and its corrected runtime.** The verifier is total, so "`V_K` accepts within
`s` steps" is a total decidable predicate of `(x, w, s)` (program
`acceptance_within_bounded_steps_is_a_total_decidable_test`). Dovetailing the three verifiers
over witnesses in shortlex order halts at stage exactly the least cost index
`s* = min max(j, |w|, t_j(x, w))` and returns an accepted pair (program
`the_dovetail_halts_at_the_least_cost_index`). The runtime is **not** a function of the
shortest witness length alone, because `t_j(x, w)` enters (program
`the_runtime_is_not_the_witness_length_alone`; the refutation is
`b4-x-integration-effective-t2-t3` Theorem A, join J3).

## 2. L5', the new obstruction (r12)

This is the pass-2 addition. The first pass reduced L5' and stopped; here I pin it to the
standard invariant strata and show that the exclusion method cannot decide it.

### 2.1 The method of Theorem 7 needs a hypersurface (E1)

**Theorem O1 (the exclusion reaches only a hypersurface).** Under `Q_P` and `Q_T`, the only
invariant variety `V0` that `t2` Theorem 7 excludes is a **hypersurface**: its dimension is
`n-2`, in a level `M` of dimension `n-1`. A thin witness has dimension in the window
`2 <= d <= n-3`, and `n-3 < n-2`. So the excluded dimension lies strictly above the window,
and `Q_P`, `Q_T` alone exclude **no** thin witness.

*Proof.* Theorem 7 (t2, join J1) runs: if a relatively open `U ⊆ V0` lies in `A_P`, then by
`Q_P` the set `A_P` is a countable union of the closed pieces `Phi_{-k}(K_j)`, so by Baire
some `U ∩ Phi_{-k}(K_j)` has an open (in `V0`) piece `U'`. The piece `U'` lies in the sheet
`Phi_{-k}(W_loc)`, of dimension `n-2`. An open piece of `V0` is `d`-dimensional, so it sits
in the sheet only when `d <= n-2`; and the next step — invariance of domain turning `U'`
open in both `V0` and the sheet, hence `V0` equal to the sheet near `U'`, contradicting the
`Q_T` sheets — **needs `d = n-2`**. For `d <= n-3` the Baire step gives only a lower-dimension
`U'` inside the sheet, and no contradiction follows. QED (join J1).

Program: `the_excluded_witness_variety_is_a_hypersurface_above_the_window` checks `n-3 < n-2`
for `n` up to 400; `the_baire_step_of_theorem_seven_is_available_only_for_a_hypersurface`
checks that no window dimension `d` with `2 <= d <= n-3` equals the sheet dimension `n-2`.
So the first pass's "the converse needs the open barrier certificate" is now the exact
dimension statement: the method is **provably silent** on codimension at least two.

### 2.2 The standard-strata filter (E2)

A **thin witness** is an invariant `Q`-defined variety `V0` through a rational P-start `x`
with `2 <= dim V0 <= n-3` and `V0` near `x` inside `W^s`. Such a `V0` must (i) meet `X`,
(ii) carry a **P-point** `x`, and (iii) have codimension at least two in `M`. The standard
invariant strata of the three-body problem are those of `c4-t3-s1-l4` (join J5). Their
`X`-content there gives:

| Stratum | meets `X` | carries a P-point | codim in `M` | reason |
| --- | --- | --- | --- | --- |
| collinear | no | no | 2 | s1-l4 Thm 1: every `E < 0` orbit collides |
| mirror isosceles (ii) | no | no | 2 | s1-l4 Thm 2: collision |
| pair-axis isosceles (iv) | no | no | 2 | s1-l4 Thm 2: collision |
| central | yes | **no** | 3 | s1-l4 Thm 5: Kepler, all `X`-points kind B |
| homographic | yes | **no** | 3 | s1-l4 Thm 5: Kepler, all `X`-points kind B |
| Sitnikov-type (iii) | yes | yes | 2 | s1-l4 Thm 4: an open band of kind-B orbits; parabolic escapes of the third body give P-points (has_P kept conservatively true) |
| planar level | yes | yes | 2 | s1-l4 section 2; the surviving row |
| spatial level | yes | yes | 0 | it is `M` itself |

**Theorem O2 (the filter).** No collinear start, no mirror-isosceles or pair-axis-isosceles
start, lies in `X` (join J5); the central and homographic strata carry no P-point on `X`
(join J5); the spatial level has codimension 0. Hence none of those six rows is a thin
witness, and the only standard rows left are the **Sitnikov-type stratum** and the **planar
level**.

*Proof.* A thin witness needs a P-point and codimension at least two. The first three rows
have no point of `X` at all, so no P-point (s1-l4 Theorems 1, 2). The central and homographic
rows have `X`-points, but all of them are of kind B (bounded; the zero-angular-momentum case
collides), so no P-point (s1-l4 Theorem 5). The spatial level is `M` (codimension 0). The
Sitnikov-type stratum and the planar level meet `X`, have codimension two, and carry P-points
(the Sitnikov stratum by the third body's parabolic escapes, kept conservatively; the planar
level by its planar P-orbits), so neither is excluded by these three filters. QED (join J5).

Program: `a_stratum_that_meets_no_point_of_x_is_not_a_witness`,
`a_stratum_with_no_p_point_is_not_a_witness`, `the_spatial_level_is_not_thin`, and
`only_the_sitnikov_stratum_and_the_planar_level_survive_the_filters` (the survivor list is
exactly `["planar_level", "sitnikov_type"]`).

**Theorem O3 (the conditional closure, and what a witness must be).** Assume `Q_T` holds
inside the two surviving rows — that is, the Sitnikov-type stratum's own parabolic infinity
has transverse homoclinics (quoted/plausible: the elliptic Sitnikov problem is chaotic), and
the same `Q_T` read in the planar problem. Then by Theorem 7 applied one level down, neither
surviving row carries an open P-piece, so **no standard stratum is a thin witness**. Hence an
L5' witness, if it exists, is a **non-standard invariant variety**: an orphan (a proper
invariant variety not among the standard strata) or a proper invariant subvariety that no
standard row supplies.

*Proof.* The two surviving rows each have (by the assumption) their own `Q_P`/`Q_T`, so
Theorem 7 runs inside the row and rules out an open P-piece; a thin witness would need one.
With O2, every standard row is excluded. QED (joins J1, J5; the row `Q_T` is the named sorry
`q_t_inside_the_surviving_rows`).

Program: `under_q_t_inside_the_surviving_rows_no_standard_stratum_is_a_witness` (the survivor
list is empty) and `no_standard_stratum_reaches_a_thin_witness_once_the_survivors_are_closed`.

**Why this is the precise obstruction.** The tree's algebraic classification of invariant
varieties (`c4-t3-s2-l3`, read in part) shows the general finiteness principle for orphans is
**false** (Picard VI has infinitely many invariant curves in no invariant surface), and the
existence of orphans in the three-body field (its `O_3b`) is **open**. O2 and O3 say a thin
witness cannot be any standard stratum, so it must be exactly such a non-standard object.
So L5' is **not decidable from the standard algebraic classification**: it is at least as
hard as `O_3b`. This is the new, sharp form of the first pass's Remark 3.1, which used a
hand list that missed the Sitnikov row and the dimension of the levels.

## 3. L5': the reduction, the window, and why it stays open (r12)

**Statement (the task's existence form, L5'∃).** Is there a rational start `x` of kind `P`
and a `Q`-defined real algebraic invariant variety `V_x` of codimension at least 2 in `M`
(`2 <= dim V_x <= n-3`, `dim M = n-1`), with `V_x` near `x` inside the stable manifold `W^s`
of parabolic infinity?

**Statement (the universal form, L5'∀, what T3 for P needs).** For **every** rational start
`x` of kind `P`, there is such a `V_x`.

**Theorem L1 (the dimension window).** In a level of dimension `n-1`, the admissible
dimensions of a witness variety are `{d : 2 <= d <= n-3}`. The window is nonempty exactly
when `n >= 5`, and its size is `max(0, n-4)`.

*Proof.* `d <= n-3` is codimension at least 2; `d >= 2` is L5' Theorem 5 (a kind-P orbit is
never an algebraic curve). Counting integers from `2` to `n-3` gives `max(0, n-4)`. Program
`the_dimension_window_is_nonempty_exactly_when_n_at_least_five`,
`the_window_has_n_minus_four_admissible_dimensions`. QED (join J2).

**Theorem L2 (necessary condition `N(x)`; L5' Theorem 4).** Assume `Q_P`, `Q_T`. Let `x` be
a rational start of kind `P`. If some witness of the covered formats is accepted for `x`,
then (N1) `dim V_x <= n-3`, and (N2) there is a neighbourhood `U` of `x` in `V_x` with `U ⊆
A_P`.

*Proof.* By V3(b), the witness gives a `Q`-defined invariant `V0` through `x` with `x` in the
relative interior of `A_P` in `V0`. By Corollary V3.1, `V0` is proper and is not a
hypersurface carrying an open piece of `A_P`, so `dim V0 <= n-3`. `V_x ⊆ V0` (L5' Theorem
1(c)), so `dim V_x <= n-3`, giving (N1); intersecting `V0`'s relative neighbourhood with
`V_x` gives (N2). QED (joins J1, J2).

**Theorem L3 (reduction of L5').** Assume `Q_P`, `Q_T`, `J3` (`W^s ⊆ kind P`) and the
dimension facts. Then L5'∃ holds iff **Q1** (`P ∩ Q^N` is nonempty) and **Q2** (some rational
`x in P` has `2 <= dim V_x <= n-3` and `V_x` near `x` inside `W^s`) both hold; and L5'∀ holds
iff Q1 holds and Q2 holds for every rational `x in P`.

*Proof.* If `x in P` has an accepted witness, `x in W^s` (J3), and by L2 `V_x` is thin and
`V_x` near `x` is in `W^s`; so `x` is a Q2 point, and Q1 holds. Conversely a rational `x in
P` with a thin `V_x` inside `W^s` satisfies `N(x)`; L5'∃ is the disjunction over rational `x
in P`, i.e. Q1 and Q2, and L5'∀ is Q1 and Q2 for all rational `x in P`. Program
`l5prime_splits_into_q1_and_q2` checks the two factors. QED (joins J1, J2).

**Theorem L4 (soft data cannot decide; L5' Lemma 8).** Let `Γ` be a real analytic hypersurface
of `R^n`. Then (i) for almost every translation `tau`, `Γ + tau` has no rational point, and
(ii) the set of `tau` for which `Γ + tau` has a rational point is dense. Hence no argument
using only that `W^s` is a null, closed, nowhere-dense or meagre set decides whether `W^s`
meets `Q^N`.

*Proof (L5' Lemma 8, join J2).* (i) The bad `tau` form the countable union `∪_{q in Q^n}
(q - Γ)` of null sets. (ii) Every `tau = q - g` with `q` rational and `g in Γ` is bad, and
these are dense. QED. Program `soft_data_cannot_decide_the_rational_question` models the
point.

**Why L5' stays open, in the light of O1 to O3.** Three independent facts of L5' section 5,
restated, plus the new filter:

1. **`V_x` is a finite object for every rational `x`** (L5' Theorem 3): the missing thing is
   never the finiteness of the invariant variety, only its **dimension**.
2. **Real starts with a witness are null in `W^s`** (L5' Theorem 6): they form a countable
   union of algebraic sets of dimension at most `n-3` inside a stable manifold of dimension
   `n-2`. This settles L5'∀ for **real** starts (it is false). But rational starts are
   countable, and a null set may contain all of `P ∩ Q^N`, or none (L4).
3. **P is Zariski dense in `M`** (L5' Prop 7): no nontrivial polynomial equation holds on
   every start of kind P, so the f3-style arithmetic-exclusion route cannot be built from
   the predicate `P`.
4. **The new filter (O2, O3).** A thin witness is not any standard stratum; it must be a
   non-standard invariant variety (an orphan), whose existence in the three-body field is
   open (`O_3b`).

**Remark 3.1 (the conditional negative route, not used).** If the lifted Bruns-Painleve
theorem holds (every algebraic first integral is a function of the classical ones; **quoted,
not read**), then for `x` outside a proper algebraic invariant set the orbit ideal is the
ideal of `M`, so `V_x = M` and `dim V_x = n-1 > n-3`; the rational P-starts that could carry
a thin `V_x` then lie in the countable union of proper invariant algebraic sets of codimension
at least 2 (L5' Theorem 2, Remark 5.2). L5' then asks whether `W^s` meets that thin union.
This does **not** decide L5', because the union is exactly the Q2 locus (so it restates the
problem on a quoted base). It is the algebraic face of O3.

**Remark 3.2 (what a witness needs).** By Remark 4.1 of L5', `N2` forces a **family** of
kind-P orbits of dimension at least `dim V_x - 1 >= 1`, all lying on one algebraic variety.
An isolated rational P-orbit with nothing algebraic around it has no witness. So L5' is a
statement about the **arithmetic of the three-body flow** (which rational starts have a thin
orbit closure inside `W^s`), not about box sizes or runtimes; this is why the whole `r11`
machinery cannot touch it.

## 4. Per-residual outcome

* **r11 (finite checking).** Proved-conditional. `V_K` is total with the explicit bound `F_K`
  (V1), sound (V2), and accepts only in the relative interior of `A_a` inside an invariant
  variety through `x` (V3); the dovetail and its corrected runtime are stated. The finite core
  is machine-checked (program Parts A, B, C). It rests on `L1`, `L2`, `D3`, `L3` and the
  quoted `Q_P`, `Q_T`.
* **r12 (L5').** Reduced, with a **new precise obstruction**. L5' is not decided, in either
  direction. It is exactly Q1 and Q2 (L3); the window and the necessary condition are exact
  (L1, L2); the exclusion method is provably silent on codimension at least two (O1); no
  standard stratum is a thin witness (O2), and the two survivors close only under a per-row
  `Q_T` (O3), leaving a non-standard variety; soft data cannot decide it (L4). The conditional
  negative (Remark 3.1) uses a quoted base and restates the problem.
* **Nothing joins to `general_theorem.chem.py`; no node is closed.** T3 completeness on `X`
  (`completeness_of_the_scheme_on_x`) is untouched.

## 5. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-t-termination-eff-witness-verifiers.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-eff-witness-verifiers.chem.py
uv run ruff check three_bodies/leaves/b4-t-termination-eff-witness-verifiers.chem.py
uv run ruff format --check three_bodies/leaves/b4-t-termination-eff-witness-verifiers.chem.py
```

Recorded exactly:

* `uv run chemlean`: prints `effective witness-verifier core checked`, then `not finished
  (39 theorems; resting 14 on sorry)`; no error, no false theorem. The 25 non-`sorry`
  theorems are Parts A to E: the bound arithmetic, the dichotomy core, the dovetail, the
  window, and the new E1/E2 checks.
* `--sorries` lists exactly 14 named gaps: `Q_P`, `Q_T`, the row `Q_T`
  (`q_t_inside_the_surviving_rows`), `J3`, `J4`, `J5`, `L1`, `L2`, `D3`, `L3`, `H_O`,
  L5'(∃), L5'(∀) and `completeness_of_the_scheme_on_x`.
* `ruff check`: all checks passed. `ruff format --check`: already formatted.

Not run here (belong to the final judge): `pytest` and `--sorries` on
`general_theorem.chem.py` (no file there was changed). No old leaf and no chemlean file was
edited; only the two files of this stem were written. Nothing is committed.
