# b4-a-admission-total-m1-margin: a total admission procedure on M1+, and what it rests on

Serves node A admission, residual **a-admission-r17** (the c1-c4 margin procedure). Kind: reduction,
with three corrected sub-claims and one refuted sub-claim. Program:
[b4-a-admission-total-m1-margin.chem.py](b4-a-admission-total-m1-margin.chem.py)
(`uv run chemlean FILE`: 22 theorems, 10 resting on `sorry`; `--sorries` lists the 9 named steps,
the other 12 are exact finite checks of the logic and arithmetic).

## Status

**reduced.** The lemma as posed is not all true, and it is not a single new theorem: it is the
conjunction of four already-named open problems plus two local facts that are proved here. What is
proved:

1. The three-way output (B_strict / O / P) is **total and exclusive** on M1+, and the residual class
   T_d sits inside B (Theorem 1, from the r2-g9 partition; program checks the tautology).
2. The common turn margin with the strict floor is **exactly B_strict**, and it carries a uniform
   diameter bound (Theorem 2, the c1-a2 equivalence in its exact quantifiers; program checks the failure
   table and the monotone arithmetic).
3. The margin **sign** does not separate O from P; the separator is the global no-last-leg / turn-count
   property (Theorem 4; program checks a witness).
4. The abstract P1-P5 barrier statements hold **in their proper scope**: they are statements about
   abstract models, not about the flow (Theorem 3; program re-checks models A, B, C).

What is **not** proved here, and is named precisely:

* **TD**, exact tangency-floor equality. The closed-condition arithmetic (a1 to a4) decides TD only in
  the finite-attained algebraic case. For an infimum over infinite time, `mu = d` is a Pi_1 equality;
  c1-a4 shows no open test decides it, and by c3-p2-s2-l1 it is decidable iff a computable separation
  function exists. Reduced to the oracle **EQ** (section 3).
* **MOD**, a computable diameter bound on B_strict. Independent of the soft properties (model C); either
  a computable bound exists (then `u_*` is computed from it) or the start is proved outside B. Reduced
  to the dichotomy **MODD** (section 4).
* **P versus O** itself. Decided by the global P/O lemmas, not by the margin sign (section 5).
* The margin equivalence still rests on **J-a2** (DR exponent 3/2 and J-peri), the compact-phase floor
  (hard core c5), and the read joins below.

No float run is used. Every program number is an exact fraction.

## Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `c1-c4-margin-procedure-decides-B-on-M1.md` and its program | read in full. The template; its Theorems 1 to 7 are the frame I deepen at node A. |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` | read in full. Gives the corrected equivalence (i)_S <=> (ii) with START(S), RET(S), DR, J-peri, and the failure set. |
| `c1-a3-failure-set-is-O-P-or-tangency.md` | read in full. Gives Fact 2.1 (no last leg <=> not P), Fact 2.2 (B has a turn margin), Fact 2.3 (O has none), Theorem 1 (UM fails iff O, P, T_d). |
| `c1-a4-tangency-class-has-no-open-certificate.md` | read in full. Gives the dilation s_lam and "no open certificate at a point of T_d". |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` | header and section 1 read. Gives the sandwich `(275/686) B <= u R <= (345/343) B`. |
| `r2-g9-t3-chazy-partition.md` | Section 2 read. The B/O/P partition of `S(t)` is a truncation tautology. |
| `c3-p2-s2-l1-decidable-iff-computable-separation.md` | read in full. Theorem L1: equality decidable iff a computable separation function exists. |
| `CORE-c1-drift.md`, `CORE-c3-p2.md`, `B-NONH-AUDIT.md`, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md` | read. |

Joins that no program checks (named `sorry`s in the program):

* **J-r2g9.** The partition of `S(t) =` largest distance into B, O, P. Proved in r2-g9 Section 2;
  read, not re-proved.
* **J-a2.** The margin equivalence (c1-a2), resting on DR (exponent 3/2) and J-peri.
* **J-a4.** The dilation law and "no open certificate at T_d" (c1-a4).
* **J-closed.** The a1 to a4 closed-condition arithmetic, and its finite-attainment restriction.
* **J-eq.** c3-p2-s2-l1 Theorem L1 (equality iff separation function).
* **J-PO.** The global O/P decision.
* **J-hit.** `{mu < d}` is r.e. (general_theorem part 2).
* **J-class.** M1+ is closed under dilation by rational squares.
* **J-halt.** The halting problem is undecidable (Turing 1936), used only for the barriers.

Sources not read: GMPS, Chazy, Herman, Moser. They are quoted through the leaves above; nothing here
rests on their wording.

## 0. Setting and the statement, corrected

Masses `m_i > 0`, gravity `G > 0`, hit distance `d > 0`, `E < 0`. `S(t)` is the largest of the three
gaps, `g(t)` the least. Write `mu(x) = inf_{t >= 0} g(t)`.

* **B** `limsup S < inf`; **O** `limsup S = inf` and `liminf S < inf`; **P** `liminf S = inf`. These
  partition the continuous `S` (J-r2g9).
* **B_strict** bounded, global, `mu > d`. **T_d** bounded, global, `mu = d`. So `B = B_strict ∪ T_d`.
* **M1+** is the promise class of c1-c4: `E < 0`, no positive-speed escape, and the same inner pair at
  every turn that occurs before any hit. It contains the M1-hyp starts and the starts with finitely many
  turns (such as P). It is closed under dilation by rational squares (J-class).
* **UM** is the floor-augmented margin of c1-a2: for one `S >= S_0(j_*)`, `u >= u_*` at every far turn,
  `J >= j_*` at every launch, and every compact-phase gap `>= d + delta_c`. **UM'** is `u >= u_*` at
  turns and "no last leg", without the floor.

**The lemma as posed.** "Construct a per-start procedure that either certifies B_strict with a common
turn margin and a uniform diameter bound, certifies oscillation, or certifies a final parabolic leg."

Three corrections.

1. **The output is not a certificate of three disjoint facts; it is the fate.** By J-r2g9 every start
   is in exactly one of B, O, P, and B splits into B_strict and T_d. So the procedure's four possible
   outputs are B_strict, T_d, O, P. The task lists three because it folds T_d into "resolve TD". A
   procedure that outputs only three verdicts must output "B but not B_strict" for T_d; that is exactly
   TD.
2. **"Certify B_strict with a common margin" already carries the diameter bound.** By c1-a2 a common
   turn margin is equivalent to B_strict plus the compact floor, and the turn margin yields a diameter
   bound (section 2). So the two clauses are one clause, and the diameter bound is computed from the
   margin, not an independent output.
3. **The procedure's existence is not new.** A total function from M1+ to its four fates exists
   classically by the partition. The content is (a) whether it is computable, and (b) the two residues
   TD and MOD. By c1-c4 Theorem 2, on the no-hit part, computability of the B_strict-vs-rest split is
   exactly "B_strict and its complement are both r.e.".

**The corrected lemma.** On M1+ the total admission map `Adm : x -> {B_strict, T_d, O, P}` is total
and correct (Theorem 1). It is computable iff the four decision problems `dec(B_strict)`, TD, and the
global P/O decision are, with `dec(B_strict)` equivalent to UM-constructibility plus MOD (Theorems 2,
3, 4). The margin sign alone does not decide P against O (Theorem 5).

## 1. Theorem 1: the output is total and exclusive

Write a start by its five behavioural bits: `bounded`, `limsup_inf`, `liminf_inf`, `mu_gt_d`, and
`has_a_pos_turn` (some turn has `u >= eps > 0`). The bits obey `liminf <= limsup` of the extended-real
`S`: bounded forbids `limsup_inf` and `liminf_inf`; unbounded forces `limsup_inf`; `liminf_inf` forces
`limsup_inf` (program `consistent`).

**Theorem 1.** On every consistent start exactly one of B (`bounded`), O (`not bounded and not
liminf_inf`), P (`liminf_inf`) holds; and on B exactly one of B_strict (`mu_gt_d`) and T_d holds. So
`Adm` is total and its four outputs partition the class.

*Proof.* The three predicates are the three rows of the `limsup`/`liminf` disjunction of a
nonnegative extended-real function: finite, or infinite-with-finite-liminf, or both infinite. They are
mutually exclusive and exhaustive over the consistent bits. B splits into `mu > d` and `mu = d` by
trichotomy of `mu` against `d`. Program: `the_partition_is_total_and_exclusive`,
`every_consistent_start_has_one_fate` (all eight triples and both margin bits). QED.

Totality here is the classical totality of the partition, not computability. Computability is the
subject of the rest.

## 2. Theorem 2: the margin is exactly B_strict, and it carries the diameter bound

Encode the c1-a3 failure facts as behavioural predicates:

* `no_last_leg` (node R): holds iff not P (c1-a3 Fact 2.1).
* `turn_margin_pos`: some `eps > 0` with `u >= eps` at every far turn; holds iff B (c1-a3 Facts 2.2,
  2.3).
* `floor_strict`: `inf g > d`; holds iff B_strict (definition of T_d).

**Theorem 2a.** `UM = floor_strict ∧ no_last_leg ∧ turn_margin_pos` holds iff the fate is B_strict;
`UM' = no_last_leg ∧ turn_margin_pos` holds iff the fate is B_strict or T_d. Hence UM fails exactly on
O, P, T_d and UM' fails exactly on O, P; T_d keeps UM'. Program:
`um_holds_exactly_on_b_strict`, `the_failure_sets_are_as_c1_a3_states`.

*Proof.* Substitute the three facts. `turn_margin_pos = B`, `no_last_leg = ¬P`, and on B
`floor_strict = B_strict`. So `UM = B ∧ ¬P ∧ B_strict = B_strict` (B_strict implies B and ¬P). And
`UM' = B ∧ ¬P = B` since B implies ¬P. QED. The only non-soft input is **J-a2** in the backward
direction of the c1-a2 equivalence (the forward direction, B_strict => UM, is the one that needs DR and
J-peri).

**Theorem 2b.** A common turn margin `u_* > 0` carries a uniform diameter bound
`D_max <= P/e + B_max/u_*` (c1-a2 step 1), and a larger margin gives a smaller bound. The constants
`u_* = (275/686) B_min / D_max` and `j_* = kappa (delta/2)^2 / a_hi` are explicit and monotone in the
inputs. Program: `a_common_margin_carries_a_diameter_bound` (exact arithmetic, the sandwich constant
`275/686` from c2-m1-a1).

So "certify B_strict with a common margin and a uniform diameter bound" is a single output, and
`dec(B_strict)` is exactly "construct UM", hence exactly "construct MOD plus a computable bound"
(section 4).

## 3. TD: exact tangency-floor equality

`T_d = {bounded, global, mu = d}`. Two facts pin it down.

**Theorem 3a (no open certificate).** At a point `x` of T_d, the dilation `s_lam(q,v) = (lam q,
lam^(-1/2) v)` scales `mu` to `lam mu`; within `lam in (1 - 1/8, 1 + 1/8)` the starts `s_lam x` are
HIT (`lam < 1`), T_d (`lam = 1`) and B_strict (`lam > 1`). So no open test is sound for any of these at
`x`, and `int T_d = empty`. Program: `an_open_ball_at_a_point_of_Td_has_all_three_kinds` (J-a4).

**Theorem 3b (closed condition, finite-attained case is decidable).** The scaling identity of c1-a4
Section 6 writes T_d along the curve `{s_lam x}` as the zero set of `lam mu(x)/d - 1`. When `lam`,
`mu(x)`, `d` are rational and `mu(x)` is attained at a finite time (a minimising pericentre), this is an
exact rational equality, decided by the closed-condition arithmetic (a1 to a4). Program:
`td_membership_at_rational_data_is_a_closed_equality`.

**The gap, stated exactly.** For a general start, `mu(x)` is an infimum over infinite time, not a
finite algebraic expression. The equality `mu = d` is a **Pi_1** condition: its complement `{mu < d}`
is r.e. (J-hit), so `mu = d` is the limit of a decreasing search and is not decided by any finite open
test (3a). The closed-condition arithmetic decides only finite equalities. This is the residual:

> **EQ.** On M1+, the equality `mu(x) = d` (the tangency-floor condition) is decidable.

By c3-p2-s2-l1 Theorem L1 (J-eq), EQ is **equivalent** to: there is a computable separation function
`phi(x) > 0` on M1+ with `mu(x) != d` implying `|mu(x) - d| >= phi(x)`. So TD is exactly as hard as
its separation problem, the same shape as P2 equality (hard core c3).

**Correction (refuted sub-claim).** "Resolve TD by the closed-condition arithmetic" is **false in
general**: the arithmetic has no access to an infinite-time infimum, so it decides TD only in the
finite-attained algebraic case (3b). For the general case it is a reduction (EQ), not a resolution. The
dichotomy is:

> Either `T_d ∩ M1+ = empty` (then the empty program decides TD, with no proof needed), or `T_d ∩ M1+`
> is non-empty and TD is the separation problem EQ.

Both horns are open. c1-a4 shows T_d is non-empty in the flow (elliptic Lagrange orbits), but those
are not in M1+; whether T_d meets M1+ is not known.

## 4. MOD: a computable diameter bound, or the start is outside B

**MOD.** On B_strict inside M1+, `sup_t size(x,t)` has a computable upper bound, uniformly enough to
compute `u_* = c B_min / D_max` (c1-c4 section 5).

**Theorem 4a (dichotomy).** `dec(B_strict)` plus MOD reconstructs the explicit UM, by
`u_* = c B_min / D_max` (Theorem 2b). Without MOD, `dec(B_strict)` gives the answer but not the
numbers. So "certify B_strict with a common margin" is exactly `dec(B_strict) + MOD`. The alternative
resolution of MOD is a proof that the start is outside B (a semi-decision of the complement, which is
the global O/P/T_d side).

**Theorem 4b (MOD is not soft).** In model C, B_strict is decidable (`mu = 2 d lam > d` iff
`lam > 1/2`) but there is no computable bound on `sup size`: any `N(e) >= size(e, 1)` decides halting,
since `e` halts iff it halts within `N(e) - 1` steps. Program:
`model_C_dec_is_computable_and_size_has_no_computable_bound`. So MOD does not follow from the soft
properties, and not from `dec(B_strict)` alone.

## 5. P versus O: decided globally, not by the margin sign

**Theorem 5.** The margin sign does not separate P from O. There is an O start and a P start that
agree on every turn-margin predicate: both have `turn_margin_pos = False` (no uniform `eps`) and both
have a turn with `u >= eps`. They differ only in `no_last_leg` (equivalently, in whether the orbit
returns to the bounded region). Program: `the_margin_sign_does_not_separate_P_from_O`.

*Proof.* In O, `u_n -> 0` along turns (c1-a3 Fact 2.3), so `turn_margin_pos` fails; but O has
infinitely many turns, and each turn has some finite `u_n`, so `has_a_pos_turn` holds. In P there are
finitely many turns (c1-a3 Fact 2.1: P <=> not `no_last_leg`), so `turn_margin_pos` fails vacuously
while `has_a_pos_turn` can still hold at the finitely many turns. The two starts share both margin
predicates and differ in `no_last_leg`. QED.

**Consequence.** The O-vs-P decision is the global problem: O returns to a bounded region infinitely
often (peaks diverge, O1/O2), P does not (a final outward leg, whose tail is the P1/P3 clearance
problem). This is **J-PO**, read from the global P/O leaves. It cannot be replaced by the sign of the
margin at a turn. This is the precise sense in which "P versus O is still decided by the global P/O
lemmas, not by the margin sign alone."

## 6. Theorem 3': the P1-P5 barriers in their proper scope

The reduction uses the Newtonian flow only through five soft properties: **P1** scaling, **P2** `mu`
upper semicomputable, **P3** `sup size` lower semicomputable, **P4** the hit set r.e., **P5** margin
<=> B_strict.

**Theorem 6.** None of `dec(B_strict)`, TD, MOD follows from P1 to P5. Three abstract models satisfy
P1 to P5:

* **Model A**: `m_A = d + 2^{-k}` if the code halts at step `k`, else `d`; `mu = lam m_A`. B_strict at
  `lam = 1` holds iff the code halts, so `dec(B_strict)` decides halting.
* **Model B**: `m_B = d - 2^{-k}` if the code halts at `k`, else `d`. The algorithm `dec_B` is total and
  correct, so B_strict is decidable; but T_d at `lam = 1` holds iff the code never halts, so TD is
  undecidable.
* **Model C**: `mu = 2 d lam` (decidable), `size = lam (1 + k)` if halts else `lam`; MOD fails
  (Theorem 4b).

Programs: `model_A_...`, `model_B_...`, `model_C_...`, `the_soft_properties_decide_neither_c1_nor_TD_nor_MOD`.
The undecidability readings use J-halt; the finite tables check the reductions.

**Proper scope.** The models are abstract structures, not the flow, and the theorem is a barrier for
**soft arguments**, not a claim about the three-body problem. A proof or refutation of TD or MOD must
use a property of the Newtonian flow that model A (respectively C) lacks: for TD, a modulus for how fast
the floor `mu` approaches `d` is reached, which is the drift problem in another form; for MOD, a
symmetry-independent way to bound `size`. Whether the flow realises model A on rational starts is
exactly the Turing-embedding question **UM** of r2-g9, which is open. Nothing here asserts it.

## 7. Which hand joins remain

1. J-a2 (DR exponent 3/2 and J-peri; the compact-phase floor, hard core c5).
2. J-r2g9 (the partition), J-a4 (dilation and no open certificate at T_d).
3. J-closed (a1 to a4) and J-eq (c3-p2-s2-l1 L1), for the TD reduction EQ.
4. J-PO (the global O/P decision), J-hit, J-class, J-halt.
5. The model starts are tuples of bits, not the flow.

## 8. Check

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-total-m1-margin.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-total-m1-margin.chem.py
```

Both report: `not finished (22 theorems; resting 10 on sorry)`; `--sorries` lists the nine named
steps, J-a2, J-r2g9, J-a4, J-closed, J-eq, J-PO, J-hit, J-class, J-halt. `general_theorem.chem.py` was not touched,
so its `--sorries` list is unchanged (not re-run; the task defers full checks).
`ruff` and `pytest` were not run (deferred to the final judge).
