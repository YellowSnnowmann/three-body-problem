# b4-m1-margin-negative-04: does an open set of bounded orbits accumulate on the GMPS set X?

Node M1 outside H, residual `m1-margin-r9` ("X not a limit of int(B)") of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6. Serves the hard cores c1
([CORE-c1-drift.md](CORE-c1-drift.md)) and c2 ([CORE-c2-m1.md](CORE-c2-m1.md)).
Program: [the checks](b4-m1-margin-negative-04-herman-neighbourhood.chem.py)
(`uv run chemlean` then `--sorries`: 20 theorems; 10 rest on `sorry`, 7 named; 10 finite
point-set and arithmetic checks pass).

**Status: reduced. The statement is neither proved nor refuted.** The claim
`X cap cl(int B) = emptyset` is exactly the neighbourhood statement of c1-c5, and it is
equivalent (Theorem 4) to a local form of Herman's non-wandering question. I show: the
conditional chain that puts `int B` off the stable set `cl(W^s(X))` (Theorem 2); the exact
reduction to a statement about open bounded components (Theorems 1 and 3); and a **conditional
proof of the negative branch** from one geometric input, `J-PAR-inf` (Theorem 5). `J-PAR-inf`
is not established and may be false. No source read here decides the claim. No float is used.

* The implication "open certificate exists iff the start is in `int B`" and the equivalence of
  the neighbourhood statement with `X cap cl(int B) = emptyset` are point-set facts. They are
  re-proved here and checked on every topology of 4 points.
* **New here.** The negative branch `X cap cl(int B) = emptyset` is *reduced to a stronger,
  in-principle-source-provable input*: `J-PAR-inf` (off the stable set, near `X`, the far body
  escapes to infinity). `J-PAR-inf` is pointwise, the claim is open, so this is a genuine
  reduction and not a restatement (section 6).
* **New here.** The positive branch is *equivalent* to a local negative answer to Herman's
  question and to the existence of an open bounded component accumulating on `X` (section 5).
* **Not new.** The 2-degree-of-freedom counterexample that shows hyperbolicity alone is not
  enough is c1-c5 section 7, quoted (section 7).

## What was asked, and what is delivered

The task. Under the proved joins J-SEC, J-WIN and J-LS+, decide whether
`X cap cl(int B) = emptyset`. Either prove that no sequence of open bounded components outside
`cl(W^s(X))` accumulates on `X`, using the third degree of freedom or the parabolic structure
at infinity, or exhibit such a sequence and refute the neighbourhood no-open-certificate claim.
In the first case conclude `int B` misses `cl(W^s(X))` and no open certificate works on the
stated neighbourhood; in the second, build the open bounded certificate and record the local
negative answer to the non-wandering-interior alternative.

Delivered.

1. **Theorem 1 (equivalence).** `X cap cl(int B) = emptyset` is equivalent to "there is an open
   `R` containing `X` with `R cap int B = emptyset`", i.e. to "`B` has empty interior on the
   neighbourhood `R`". Point-set; checked on 355 topologies.
2. **Theorem 2 (conditional chain).** J-SEC + J-WIN + J-LS+ give `int B cap cl(W^s(X)) = emptyset`.
   So every open bounded set lies outside `cl(W^s(X))`; this is the `int B misses cl(W^s(X))`
   the task asks for on the impossibility side. Proof is c1-c5 Theorem 7, gone over here.
3. **Theorem 3 (reduction).** The claim is equivalent to: no sequence of open bounded sets
   `V_j`, each outside `cl(W^s(X))`, accumulates on `X`. By Baire each `V_j` lies in a closed
   forward-invariant `K_{n_j,m_j}`; at points of `X` with unbounded forward symbol the pairs
   `(n_j, m_j)` must be unbounded.
4. **Theorem 4 (two branches).** Negative branch: `X cap cl(int B) = emptyset`; then no open
   certificate works on the neighbourhood `R = L minus cl(int B)`. Positive branch: `X` meets
   `cl(int B)`; then an open bounded set accumulates on `X`, it is an open sound certificate,
   and (Prop 4) the non-wandering set has interior near `X`.
5. **Theorem 5 (conditional negative branch).** Under `J-PAR-inf` + `J-MEAGRE`, the negative
   branch holds. `J-PAR-inf` is the parabolic-at-infinity input; `J-MEAGRE` says `W^s(X)` has
   empty interior.
6. **What is not delivered.** A proof of `J-PAR-inf` or `J-MEAGRE`, or any source read that
   decides the claim, or any open bounded component accumulating on `X`. The claim stays open.

## Joins by reading, and sources

| Source | Status |
| --- | --- |
| [c1-c5](c1-c5-local-herman-implies-no-open-B-certificate-on-M1.md) | **read in full.** Its Theorem 6, Theorem 7, section 5 reduction and section 7 remark are the spine here. |
| [c2-m1-a4](c2-m1-a4-no-open-certificate-near-the-horseshoe.md) | **read in full.** Lemma A4, its four joins J-top/J-sym/J-G/J-S, and Corollary 5. |
| [c2-m1-c4](c2-m1-c4-rescope-node-m1.md) | **read in full.** The trichotomy and the interior dichotomy (Lemma 2a, Theorem 2c, Theorem 3). |
| [c1-c3](c1-c3-invariant-tori-cannot-trap-in-the-4D-section.md) | **read in full.** The section's dimension count and J-SEC. |
| [CORE-c2-m1.md](CORE-c2-m1.md), [CORE-c1-drift.md](CORE-c1-drift.md), [LEAF_B.md](../LEAF_B.md), [CONTINUE.md](../CONTINUE.md), [README.md](README.md), [ROUND2.md](ROUND2.md), B-NONH-AUDIT.md | read. The M1 rows and the c1/c2 verdicts. |
| GMPS, arXiv:2207.14351 | **quoted, not read.** Statements U and LS taken from `CORE-c2-m1` and a4; sections 5, 7, 9 to 12 **not read**. `J-PAR-inf` and `J-MEAGRE` are extractions from those unread sections. |
| Herman, *Some open problems in dynamical systems*, ICM 1998, section 7 | **quoted, not read here.** c1-c5 reports reading sections 6 to 7.3 and gives the wording; I did not read it. Nothing rests on its wording: the local conclusion is stated here in this repo's own words ("an open set of non-wandering points"). |
| Baldoma, Giralt, Guardia arXiv:2312.13819, Thm E | **search excerpt only** (via c1-c5). Used in section 7 as evidence; **nothing rests on it**. |
| Moser twist theorem; Liouville, Baire, Poincare recurrence, ODE continuation | textbook, **recalled, not read**. Named sorries. |

No float run is used. Joins that no program checks: J-SEC, J-WIN, J-LS+ (the three assumed),
`J-PAR-inf`, `J-MEAGRE`, J-Liouville, J-GMPS-density (the four named for the branches), and the
reading of "certificate" as an open set of bounded orbits.

## 1. Setting and words

Fix masses, `G`, an energy `E < 0`. `L` is the reduced section (fixed energy and angular
momentum, rotation divided out), a 4-manifold by the c1-c3 count; "open" means open in `L`.
`P` is the return map of `L` (or a power `P^M`); `X` is the GMPS invariant set, hyperbolic,
conjugate to `N^Z x T` (c2-m1-a4 section 2, statements read, proofs not).

* **B** is the set of starts with bounded forward diameter, `limsup S < infinity`. `B` is
  forward invariant: a time shift does not change a limsup.
* **A start in `B`** with the same inner pair at every turn, NOHIT and no positive-speed escape
  is a node-M1 start with a common margin (K6 Corollary E; the equivalence "bounded diameter iff
  margin" is `LEAF_B.md` section B). So `B`, restricted to that regime, is the set the margin
  lives on, and `int B` is the largest open set a sound open certificate can accept (c1-c5
  Theorem 1). I use only the forward invariance of `B` and that "bounded diameter" is its
  definition.
* **A sound open certificate** is an open set `U` accepted by a rule that is sound for every
  point of `U`; the largest one is `int B` (c1-c5 Theorem 1). This is the reading the c1/c2
  leaves use.
* **`W^s(X)`** is the union over `m >= 0` of `P^{-mM}(X+)`, `X+` = points of `L` whose forward
  `P^M`-orbit stays in the GMPS windows `Q_k`. `X` lies in `X+`, so `X` lies in `W^s(X)`.

## 2. Theorem 1: the neighbourhood statement, exactly (point-set)

**Theorem 1.** In any topological space, for sets `X` and `B`: there is an open `R` with
`X` inside `R` and `R cap int B = emptyset` **iff** `X cap cl(int B) = emptyset`. The same with
`cl(X)` in place of `X`.

*Proof.* If `X` misses `cl(int B)`, take `R = L minus cl(int B)`; it is open (the complement of a
closed set), contains `X`, and misses `int B`. Conversely, if an open `R` contains `X` and misses
`int B`, then `R` misses `cl(int B)` too: a point of `R` in `cl(int B)` would make `R` a
neighbourhood meeting `int B`. So `X`, inside `R`, misses `cl(int B)`. []
(Program: `a_neighbourhood_of_X_free_of_interior_iff_X_misses_the_closure_of_interior`, every
topology on 4 points and every `X`, `B`; the witness direction is
`the_complement_of_the_closure_is_a_witness_neighbourhood`; the `cl(X)` form is
`the_same_statement_with_the_closure_of_X`.)

**The gap to c1-c5 Theorem 5.** Theorem 5 of c1-c5 gives `cl(X) cap int B = emptyset`, i.e. no
point of `X` is **in** `int B`. Theorem 1 here is about `cl(int B)`: no point of `X` is a
**limit** of `int B`. These differ. A point can miss `int B` and still lie in `cl(int B)`
(program `a_point_can_miss_the_interior_and_still_touch_its_closure`). So the neighbourhood
statement is strictly stronger than what GMPS's horseshoe structure alone gave.

## 3. Theorem 2: `int B` misses the stable set of X (conditional on J-SEC, J-WIN, J-LS+)

**Theorem 2.** Assume J-SEC, J-WIN and J-LS+. Then `int B` misses `W^s(X)` and therefore
`cl(W^s(X))`.

*Proof.* This is c1-c5 Theorem 7; I go over it because the whole reduction rests on it.

1. **`int B` is forward invariant.** `P` is open (J-SEC) and `P(B)` lies in `B`. So `P(int B)`
   is an open set inside `B`, hence inside `int B`.
   (Program: `an_open_map_keeps_the_interior_of_a_forward_invariant_set`; every topology, all
   256 maps, every forward-invariant `G`.)
2. **A cylinder inside `V = int B`.** Suppose `y` is in `int B` with `P^{mM} y` in `X+`. By
   step 1, `z = P^{mM} y` lies in `V`, and `V cap X+` is open in `X+` and contains `z`. By J-WIN
   its image under `iota` is open in `N^N` and contains `s = iota(z)`, so it contains a cylinder
   over a word `s_0 ... s_n`.
3. **An unbounded sequence in the cylinder.** Let `t_k = s_k` for `k <= n` and `t_k = k` for
   `k > n`. Then `t` is in the cylinder, and for every bound `K` the index `n + K + 1` carries
   `n + K + 1 > K`. (Program: `every_cylinder_holds_an_unbounded_sequence`.) J-WIN (onto) and
   step 2 give `z'` in `V cap X+` with `iota(z') = t`.
4. **`z'` escapes.** `P^{kM} z'` lies in `Q_{t_k}`; by J-LS+ it reaches `R >= B_{t_k}` before
   its next return, and `B_{t_k} -> infinity`. So `limsup S = infinity` (the diameter is at
   least a fixed multiple of `R`, as in c2-m1-a4). Hence `z'` is not in `B`, contradicting
   `z'` in `V = int B`.
5. **Closure.** `int B` is open and misses `W^s(X)`, so it misses `cl(W^s(X))`.
   (Program: `an_open_set_missing_A_misses_the_closure_of_A`.) []

So **every open bounded set `V` lies in the complement of `cl(W^s(X))`**: an open `V` inside `B`
is inside `int B`, and `int B cap cl(W^s(X)) = emptyset`. This is the "`int B` misses
`cl(W^s(X))`" conclusion the task asks for on the impossibility side, and it is exactly the
constraint the task writes as "open bounded components **outside** `cl(W^s(X))`".

## 4. Theorem 3: the exact reduction of the open core

By Theorems 1 and 2, with J-SEC, J-WIN, J-LS+:

> `X cap cl(int B) = emptyset`  iff  **no sequence of nonempty open sets `V_j`, each with
> `V_j cap cl(W^s(X)) = emptyset` and `V_j` inside `B`, accumulates on `X`.**

A proof of the negative branch must show no such sequence exists; a refutation must exhibit one.

**The Baire refinement.** By c1-c5 Proposition 3 (Baire), each open `V_j` inside `B` contains an
open piece of one closed forward-invariant set

    K_{n,m} = { x : all gaps >= 1/m, and S(phi_t x) <= n for all t >= 0 }.

`K_{n,m}` is closed and forward invariant; its interior is non-wandering (c2-m1-c4 Lemma 2a,
Prop 4). Suppose the pairs `(n_j, m_j)` stayed bounded along an accumulating sequence. Passing to
a subsequence, all `V_j` lie in one fixed closed `K_{n,m}`, so the limit point `p` of `X` lies in
`K_{n,m}` and has bounded forward diameter, i.e. `p` in `B`. But `X` also contains points
with **unbounded forward symbol**, which are dense in `X` (c2-m1-a4) and have `liminf u_n = 0`,
hence are not in `B`. So the sequence must accumulate at such a point, which is in no `K_{n,m}`;
hence the pairs `(n_j, m_j)` must be **unbounded**.

(Program: `a_limit_of_a_finite_closed_cover_lies_in_one_member` — on any topology, a point of the
closure of a finite union of closed sets lies in one of them; this is the step "bounded pairs put
the limit in one `K_{n,m}`".) This narrows the picture — accumulating open bounded sets must
carry unbounded diameter bounds and gap floors — but it does not decide whether such a sequence
exists. That is the open core.

## 5. Theorem 4: the two branches, and what each gives

Exactly one of the following holds (program
`the_negative_and_positive_branches_are_complementary`; both branches are equivalent to the
corresponding open-neighbourhood statement, Theorem 1).

**Negative branch N: `X cap cl(int B) = emptyset`.** Then:
* `R = L minus cl(int B)` is an open set containing `X` and missing `int B`. It is the largest
  such; in particular `B` has empty interior on the open neighbourhood `R` of `X`.
* No open sound certificate accepts any start of `R` (c1-c5 Theorem 1 and Corollary 2): a start of
  `R` is not in `int B`, so no open set inside `B` contains it.
* So the neighbourhood no-open-certificate claim holds: summing per-trip slack, a renormalised
  margin on a box, robust enclosures — each accepts an open box inside `B`, and none works on `R`.

**Positive branch P: `X` meets `cl(int B)`.** Then there is a sequence of nonempty open sets
`V_j` inside `B`, off `cl(W^s(X))` (Theorem 2), accumulating on some `p` in `X`. Then:
* Each `V_j` is an open sound certificate: it is open and lies in `B` (c1-c5 Theorem 1).
* By Prop 4 (J-Liouville), `int B` lies in the non-wandering set `Omega`. So `Omega` has interior
  near `X`: it accumulates on `p` in `X`. This is a **local negative answer** to Herman's
  question, which asks whether `Omega` is nowhere dense in every energy level
  (`CORE-c2-m1`, section 2 strategy C; c2-m1-c4 Theorem 2c). Herman is quoted, not read here.

The two branches are the exhaustive split of "`X` meets `cl(int B)` or not". The task asks which
occurs; the answer is: **the negative branch is the expected one, the positive branch is a local
form of Herman's question, and neither is decided here.**

## 6. Theorem 5: a conditional proof of the negative branch (the parabolic route)

The task names two possible routes to the negative branch: the third degree of freedom, or the
parabolic structure at infinity. The third degree of freedom is used only *negatively* in c1-c5
section 7 (it says a 2-degree proof would be false). The parabolic structure at infinity is the
positive input below.

**J-PAR-inf (parabolic at infinity; NOT proved, NOT read).** There is an open neighbourhood `N`
of `X` such that every point of `N` outside `W^s(X)` has `limsup_t R(phi_t .) = infinity`.
Equivalently: the bounded orbits in `N` lie in `W^s(X)`.

**J-MEAGRE (NOT proved).** `W^s(X)` has empty interior in `L`: it is the union of the stable
manifolds over the horseshoe, a lamination of codimension at least one over a Cantor set.

**Theorem 5.** Under J-PAR-inf and J-MEAGRE, `X cap cl(int B) = emptyset`.

*Proof.* Suppose `p` is in `X cap cl(int B)`. Let `N` be the neighbourhood of J-PAR-inf; `N` is
open and contains `X`, so it contains `p`, and since `p` is in `cl(int B)`, `N cap int B` is a
nonempty open set `V` contained in `B` and in `N`. By J-PAR-inf every point of `V` outside
`W^s(X)` has unbounded forward orbit, hence is not in `B`. Since `V` is inside `B`, this forces
`V` inside `W^s(X)`. But `V` is nonempty and open, so `W^s(X)` has nonempty interior,
contradicting J-MEAGRE. []

**Why this is a genuine reduction and not a restatement.** J-PAR-inf is a **pointwise** statement
(every single point of `N` off `W^s(X)` escapes); the claim is an **open** statement (no open set
of bounded orbits accumulates). Pointwise-escape is strictly stronger, and it is the kind of
statement GMPS's construction (sections 9, 12: the windows are strips near the invariant manifolds
of infinity, with "the larger the symbol the closer the strip is to infinity") is built to give.
So Theorem 5 says: *the negative branch follows from reading the parabolic structure of GMPS's
construction; it does not follow from hyperbolicity, symplecticity and symbolic dynamics alone.*

**Why J-PAR-inf may be false.** A bounded orbit in `N` that is not asymptotic to `X` would refute
it. Such an orbit would be oscillatory: it comes in near `X` (so `R` large), and its future stays
bounded. Nothing in J-SEC, J-WIN, J-LS+ rules this out; the symbolic dynamics only see the part of
the orbit that stays in the windows. If the window system does not forward-trap the bounded orbits
near `X`, then J-PAR-inf fails and the negative branch must be found another way. Sections 9 and
12 of GMPS are exactly where this is settled, and they were not read.

## 7. Why hyperbolicity and symbolic dynamics alone cannot settle it (evidence)

This section is a hand remark, quoted from c1-c5 section 7. Nothing proved above rests on it.

1. **In 2 degrees of freedom the negative branch is false in a celestial model.** In a 2D section
   an elliptic periodic point with nonzero twist is surrounded by invariant curves (Moser twist,
   recalled, not read); each bounds an invariant open disc, and the disc lies in `int B` when the
   region is bounded. Baldoma-Giralt-Guardia, Thm E (statement seen in a search excerpt only, via
   c1-c5) treats a 2-degree-of-freedom model in which such elliptic orbits accumulate on a
   hyperbolic set. If that is right, `X cap cl(int B) != emptyset` there.
2. **So a proof of the negative branch needs structure absent from the 2D picture.** Candidates:
   the third degree of freedom (in the 4D section, invariant 2-tori do not separate — c1-c3), or
   the parabolic structure at infinity (`J-PAR-inf`).
3. **The distinguishing question.** In the 2D picture the bounded orbit set near the hyperbolic
   set has interior (the elliptic discs). The negative branch says that in the GMPS regime it does
   not: the only bounded orbits near `X` are asymptotic to `X`. `J-PAR-inf` is exactly this.
4. I know no source that proves `J-PAR-inf` near the GMPS set, or that rules it out.

## 8. What a refutation would look like

To refute the claim one exhibits a sequence of nonempty open sets `V_j` inside `B`, off
`cl(W^s(X))`, accumulating on `X`. By Theorem 2 such a sequence must lie outside `cl(W^s(X))`, and
by Theorem 3 its `(diameter, gap)` indices must be unbounded. Concretely the candidate is an open
set of oscillatory bounded orbits attached to `X` off its stable set — the analogue of the 2D
elliptic islands. Producing one would (i) contradict `J-PAR-inf`, and (ii) give an open sound
certificate accumulating on `X`, hence a local negative answer to Herman's question.

## 9. What this does not say

1. Nothing about rational starts. The claim is topological; a rational start in or near `X` is a
   separate question and is open.
2. It does not show `J-PAR-inf` or `J-MEAGRE`; both are named open inputs.
3. It does not decide the claim. The negative branch is proved only conditionally (Theorem 5).
4. Equal inner masses: GMPS needs `m0 != m1`, so `X` and its windows need an unequal pair; for an
   equal inner pair only Theorem 1's point-set equivalence and J-Liouville apply.
5. The polar band H is not treated.
6. No float, no interval test, no source read decides the claim.

## 10. Sorries, by name

From the program (`--sorries` lists these 7):

1. `the_return_map_is_open` — J-SEC (assumed proved by the task).
2. `forward_itinerary_is_open_onto_the_full_shift` — J-WIN (assumed proved).
3. `a_large_symbol_means_a_far_excursion` — J-LS+ (assumed proved).
4. `off_the_stable_set_bounded_orbits_do_not_persist_near_X` — `J-PAR-inf`, the parabolic input
   for Theorem 5. Not proved, GMPS sections 9, 12 unread; may be false.
5. `the_stable_set_of_X_has_empty_interior` — `J-MEAGRE`. Not proved.
6. `interior_of_B_is_nonwandering` — J-Liouville, for the positive branch (section 5).
7. `points_of_X_with_unbounded_symbol_are_dense_in_X` — J-GMPS-density, c2-m1-a4, for the
   unbounded-pairs step of Theorem 3.

Theorems waiting on these: `the_conditional_negative_branch`, `interior_of_B_misses_the_stable_set_of_X`,
`the_lemma`. The other 10 theorems are checked exactly by the program.

## 11. Where this sits

* For c1: it makes the impossibility side's open core exact. The statement "no open certificate
  works on a neighbourhood of `X`" is `X cap cl(int B) = emptyset` (Theorem 1), it is implied by
  `J-PAR-inf + J-MEAGRE` (Theorem 5), and its failure is a local answer to Herman (section 5).
* For c2: it agrees with c2-m1-a4 (no open certificate at a point of `cl(X)`) and c2-m1-c4
  (the per-start trichotomy) and adds the accumulation form. It does not move the node.
* The one task that would move it is reading GMPS sections 9 and 12 to decide `J-PAR-inf`: either
  the window system forward-traps the bounded orbits near `X` (then the negative branch, by
  Theorem 5), or it does not (then a refutation is possible, section 8). This is the same "read the
  unread GMPS sections" hub that `CORE-c2-m1` section 6 names.

## Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-negative-04-herman-neighbourhood.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-negative-04-herman-neighbourhood.chem.py
```

Both report: `not finished (20 theorems; resting 10 on sorry)`. `--sorries` lists the seven
sorries of section 10. The other ten theorems are exact finite checks. No float literal appears.
Nothing here modifies `general_theorem.chem.py` or chemlean.
