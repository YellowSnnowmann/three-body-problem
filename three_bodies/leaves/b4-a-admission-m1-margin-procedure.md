# b4-a-admission-m1-margin-procedure: the fate decomposition, and why MOD is not the decision

Serves node A admission, residual **a-admission-r17** (the c1-c4 margin procedure). Supersedes the
round-1 version of this leaf. The round-1 file proved the `(a)/(b)` procedure is Dec, proved the
explicit-constant branch is Dec ∧ MOD, refuted the posited `Dec ⟺ MOD` both ways, and left
`TD + MOD ⟹ Dec` *reduced* to the O/P boundedness separation J-PO. This round keeps all of that and
adds two results: the **fate decomposition** (which turns the reduction into a clean decision
transfer) and a **second refutation** (the parent `TD + MOD ⟹ Dec` is false, not merely open).
Program: [b4-a-admission-m1-margin-procedure.chem.py](b4-a-admission-m1-margin-procedure.chem.py)
(`uv run chemlean FILE`: 31 theorems; `--sorries` lists the named steps; the rest are exact finite
checks of the logic, the arithmetic, and four barrier models).

## Status

**reduced, now with two refutations.** What is proved here, up to the named joins:

1. **The fate decomposition (Thm 1).** On M1+, `B = B_strict ⊔ T_d ⊔ (B ∩ HIT)`: the bounded
   starts are exactly the strict-floor part, the tangency part, and the bounded hits. Hence
   `B_strict = B ∖ (T_d ∪ HIT)`, and under NOHIT `B = B_strict ⊔ T_d`.
2. **The decision transfer (Thm 2).** `J-PO ∧ TD ⟹ Dec`, constructively, and, **under NOHIT**,
   `J-PO ∧ Dec ⟹ TD`. So modulo boundedness and NOHIT the two decisions **coincide**: on the
   no-hit class, `J-PO ⟹ (Dec ⟺ TD)`. Off the no-hit class the coincidence fails: model B has
   `J-PO` and `Dec` but not `TD`, because a bounded hit lies in `B ∖ (B_strict ∪ T_d)`.
   This uses only J-a2 (the margin), J-hit, and the partition. **It uses no diameter bound.**
3. **The explicit branch (kept).** The `(a)` branch with explicit constants exists ⟺ `Dec ∧ MOD`
   (c1-c4 section 5). MOD is the extra input for the *numbers*, never for the decision.
4. **Refutation 1 (kept).** The posited `Dec ⟺ MOD` is **false both ways** (models A, C).
5. **Refutation 2 (new).** The parent implication `TD + MOD ⟹ Dec` is **false as stated**:
   model E has TD (T_d empty) and MOD (a computable diameter bound on B_strict), yet Dec fails,
   because B_strict at scale one is the halting set (J-halt).
6. **Independence (Thm 6).** J-PO, TD and MOD are each independent of one another and of the five
   soft properties P1 to P5 (models A, B, C, E).

**The one-line answer.** The ingredient the decision of B_strict needs is **boundedness (J-PO)**,
not the diameter bound. MOD decides nothing; it only supplies the `(a)` branch's numbers. The
parent phrase "TD plus a computable diameter bound (MOD)" names the wrong second input.

No float run. Every number is an exact fraction.

## Sources and read status

| Source | Status |
| --- | --- |
| `c1-c4-margin-procedure-decides-B-on-M1.md` and `.chem.py` | read in full. The template; its Theorems 1 to 7 are restated. |
| `b4-a-admission-m1-margin-procedure.md` and `.chem.py` (round 1) | read in full. Superseded here. |
| `c1-a2-uniform-margin-iff-bounded-with-strict-floor.md` | header, joins, section 1 read. The margin equivalence J-a2 and its floor. |
| `c1-a3-failure-set-is-O-P-or-tangency.md` | header, section 0 table, section 1 (definitions of B, O, P, T_d, NOHIT) read. Its failure set is used as a black box. |
| `CORE-c1-drift.md` | read in full. Section 4 fixes the reading "c1 = B_strict certification on M1". |
| `c2-m1-a1-margin-iff-bounded-apocentres.md` | header and section 1 read. The sandwich `(275/686) B_min <= u_* D_max <= (345/343) B_min`. |
| `c3-p2-s2-l1-decidable-iff-computable-separation.md` | sections 0 to 3 read. Theorem L1 (equality decidable iff a computable separation exists) is the TD reformulation. |
| `c2-m1-c3-...sigma2-complete...md`, `r2-g9-t3-hardness-or-collapse.md` | headers and section 0 read. Sigma_2-completeness holds on *computable* starts, not rational; used only to scope the frontier. |
| `LEAF_B.md`, `CONTINUE.md`, `ROUND2.md`, `three_bodies/leaves/README.md`, `B-NONH-AUDIT.md` (sections 1 to 4) | read. |
| c1-a4 full body, c1-c1, c1-c2, c1-c5, c2-m1-c3 full | **not opened this session**; used through c1-c4 and the round-1 leaf, which quote them. Listed as joins below. |
| GMPS, Chazy, Herman, Moser, Turing 1936 | quoted, not read. Nothing rests on their wording; J-halt is used only to read the barrier models. |

## Joins made by reading (no program checks them)

* **J-r2g9.** On a noncollision negative-energy orbit `S(t)` is continuous and B (`limsup S < inf`),
  O (`limsup inf`, `liminf < inf`), P (`S → inf`) partition it. `B = {bounded}`. (r2-g9, c1-a3
  section 1.) Used for the domain of every decision.
* **J-a2.** Under NOHIT, `E < 0`, M1: a common margin (turn margin, launch margin, and the floor
  `d + delta_c` on every compact phase) holds iff B_strict (c1-a2). So the margin search halts
  exactly on B_strict. Rests on DR (exponent 3/2) and J-peri.
* **J-hit.** `{mu < d}` is r.e. (general_theorem part 2). The hit branch of the dovetail.
* **J-scale / J-class.** `s_lam(q, v) = (lam q, lam^{-1/2} v)` scales `mu` to `lam mu` and keeps
  boundedness, `sign E`, the inner pair, and rationality for `lam` a rational square; M1+ is closed
  under it (c1-a4 section 2). Used by c1-c4 Theorem 3 (the floor from Dec).
* **J-const.** `S*(delta)` and the DR constants are explicit (r2-g1 bootstrap). Read by name; the
  one residual of the discharged "explicit constants" step.
* **J-eq.** c3-p2-s2-l1 Theorem L1: an equality `Delta = 0` is decidable iff a computable separation
  exists. Reformulates TD as a separation problem.
* **J-halt.** The halting problem is undecidable (Turing 1936). Used only to read models A, B, C, E.
* **J-model.** The four finite models match the algorithms by reading only; they are not the flow.

## 0. Setting and the exact claim

Rational masses, `G > 0`, hit distance `d > 0`, `E < 0`. `g(t)` the least gap, `S(t)` the greatest.
On **M1+** (`E < 0`, no positive-speed escape, same inner pair before any hit):

* `B = {limsup S < inf}` (bounded), `O = {limsup S = inf, liminf S < inf}`, `P = {S → inf}`;
  `M1+ = B ⊔ O ⊔ P` (J-r2g9). O and P are unbounded.
* **NOHIT(d)**: `g(t) >= d` for all `t >= 0`. Under NOHIT, `T_d = {x ∈ B : inf g = d}`,
  `B_strict = {x ∈ B : inf g > d}`, `HIT = {inf g < d}`.

Decision problems (total programs that may run the flow; the class promises are free, membership is
not):

* **Dec**: `yes` iff `x ∈ B_strict`. This is what a total correct `(a)/(b)` margin procedure computes.
* **J-PO**: decide `B` (`bounded`). The O/P "no return / no last leg" split.
* **TD**: `yes` iff `x ∈ T_d`.
* **MOD**: on B_strict, a computable upper bound of `sup_t size(x, t)`.

**The parent claim.** "TD plus a computable diameter bound (MOD) imply a decision of B_strict on
M1+", concluded as "B_strict admission is decided by the margin procedure iff the diameter bound is
computable". Section 4 refutes the implication; sections 1 to 3 give the correct statement.

## 1. Theorem 1: the fate decomposition

**Theorem 1.** On M1+:

(i) A bounded start is a bounded hit (`mu < d`), in `T_d` (`mu = d`), or in B_strict (`mu > d`),
    and exactly one holds. Hence `B = B_strict ⊔ T_d ⊔ (B ∩ HIT)`, and `B_strict = B ∖ (T_d ∪ HIT)`.
(ii) Under NOHIT (`mu >= d` everywhere), the bounded hit class is empty, so `B = B_strict ⊔ T_d`
    and `B_strict = B ∖ T_d`.

*Proof.* (i) is the three-way split of the rational `mu` against `d` on a bounded start, plus
`HIT = {mu < d}`. (ii) NOHIT gives `mu >= d` for every start, so the `mu < d` case is empty. The
program checks both on 238 starts (`bounded_starts_split_into_hit_td_strict`,
`b_strict_is_b_minus_td_minus_hit`, `on_no_hit_bounded_strict_is_b_minus_td`). QED.

This is the step the round-1 leaf did not isolate. It is pure logic on the leaves' own definitions
(c1-a3 section 1): it says the answer to the admission question is *boundedness* plus the position of
`mu` relative to `d`, and nothing else.

## 2. Theorem 2: boundedness plus TD decide B_strict

**Theorem 2 (decision transfer).** On M1+, assume J-PO, TD, J-a2 and J-hit.

(a) (`J-PO ∧ TD ⟹ Dec`.) `Dec` is computable: on a start `x`,
    1. if `¬J-PO(x)`, answer **no** (unbounded, so not B_strict);
    2. if `TD(x)`, answer **no** (`x ∈ T_d`);
    3. otherwise `x` is bounded and `mu(x) != d`; dovetail the margin search (halts iff `mu > d`
       by J-a2) and the hit search (halts iff `mu < d` by J-hit). Exactly one halts; answer **yes**
       on the margin, **no** on the hit.
(b) (`J-PO ∧ Dec ⟹ TD`.) Under NOHIT, `T_d = B ∖ B_strict`, so from J-PO and Dec,
    `TD(x) = J-PO(x) ∧ ¬Dec(x)`. Hence, modulo J-PO and NOHIT, `Dec ⟺ TD`. (With bounded hits
    allowed, `T_d = B ∖ (B_strict ∪ HIT)`; the hit search semidecides `HIT`, but a non-halting hit
    search does not certify `T_d`, so `J-PO` and `Dec` do not decide `T_d` off the no-hit class.
    Model B witnesses this: bounded everywhere (`J-PO` holds), `Dec` holds, `TD` fails.)

*Proof.* For (a), step 3 is reached only when `x` is bounded and `mu != d`, i.e. `mu > d` or
`mu < d`. Under NOHIT these are B_strict and HIT respectively; the two searches are r.e. and their
targets partition the reachable set, so exactly one halts and the answer is correct. Step 1 handles
O and P (unbounded; here `mu` may exceed `d` while the margin search never halts, which is exactly
why J-PO is needed before the dovetail). Step 2 handles `T_d`. For (b), `B = B_strict ⊔ T_d ⊔
(B ∩ HIT)` by Theorem 1; on the bounded starts where Dec is defined, a bounded hit has `mu < d` so
Dec says no, and `T_d` is the rest of `B ∖ B_strict` only after the hit class is removed — i.e.
under NOHIT, `T_d = B ∖ B_strict`. The program checks the procedure and the coincidence on the model
(`dec_follows_from_bounded_and_td`, `modulo_boundedness_dec_and_td_coincide`,
`on_the_no_hit_bounded_part_dec_iff_td`). QED.

**What this says.** On the no-hit class, the decision of B_strict is *the same decision* as the
decision of `T_d`, once boundedness is decided. The qualification is real: bounded hits make
`B ∖ B_strict` strictly larger than `T_d`, and model B is `J-PO` plus `Dec` without `TD`. The
round-1 leaf treated `TD + MOD ⟹ Dec` as the goal and J-PO as a residual;
the correct statement is `J-PO ∧ TD ⟹ Dec`, and MOD plays no part. The only dynamics input on the
margin side is J-a2; the only set-theoretic input is Theorem 1.

## 3. MOD is orthogonal: the explicit branch is Dec ∧ MOD

Kept from c1-c4 section 5 and the round-1 leaf. On B_strict, `Dec` gives the floor gap `delta` by
c1-c4 Theorem 3 (using J-scale), and `delta` gives `j_*` by J-const. The turn margin
`u_* = c B_min / D_max` (c1-a2, `c = 275/686`) needs a bound `D_max` on `sup size`: that is MOD. So:

**Theorem 3 (explicit branch).** The `(a)` branch carrying explicit `u_* > 0, j_* > 0, delta_c > 0`
exists iff `Dec ∧ MOD`. The interconversion `u_* = c B_min / D_max` and `D_max <= P/e + B_max/u_*`
is exact and monotone (the program's `a_margin_and_a_diameter_bound_are_interconvertible`,
`275/686` exact).

So MOD is the extra input for the *numbers* on the `(a)` branch. It is not an input to the
*decision*: Theorem 2 decides B_strict with no diameter bound at all. This is the precise reason the
posited "iff MOD" is off by one conjunct.

## 4. Refutation: TD + MOD do not imply Dec, and Dec is not MOD

Three abstract models satisfy P1 to P5 (scaling; `mu` upper semicomputable; `sup size` lower
semicomputable; hit set r.e.; margin ⟺ B_strict); a fourth, E, is added below. A start is
`(e, lam)`, `e` a program run as its halting time `k` (or never), `lam` a power `4^j`.

| Model | `mu` | bounded | Dec | TD | MOD |
| --- | --- | --- | --- | --- | --- |
| A | `lam (d + 2^{-k})` if halts, else `lam d` | always | **no** | no | **yes** |
| B | `lam (d - 2^{-k})` if halts, else `lam d` | always | **yes** | **no** | yes |
| C | `2 d lam` | always | **yes** | **yes** | **no** |
| E | `2 d 4^j` (e-free) | iff `e` halts | **no** | **yes** | **yes** |

**Theorem 4 (parent implication false).** `TD + MOD ⟹ Dec` is false: model E has TD and MOD but not
Dec.

*Proof.* Model E: `mu = 2 d 4^j` never equals `d` (else `4^j = 1/2`, impossible), so `T_d = ∅` and
TD is the constant "no" — a full TD oracle. `size = 4^j (1 + k)` if `e` halts, else unbounded; on
B_strict (`e` halts) the bound `4^j (1 + k)` is computable, so MOD holds. But `B_strict` at `j = 0`
is `{2 d > d} = ` the halting set; a Dec would decide halting, against J-halt. So Dec fails. Model E
obeys P1 to P5: the lower approximation `lb_E` rises to `sup size` (P3, as `lb_C` in c1-c4), `mu` is
exact (P2), the hit set is `{j <= -1}` (P4), and P1, P5 hold by construction. The program checks each
step (`model_E_td_is_empty`, `model_E_has_a_computable_size_bound_on_b_strict`,
`model_E_size_is_lower_semicomputable`, `model_E_b_strict_at_scale_one_is_the_halting_set`,
`model_E_obeys_the_soft_properties`, `td_plus_mod_do_not_imply_dec`). QED.

So a full tangency decision and a diameter bound together still do not decide B_strict. The missing
input is boundedness: in model E, `bounded ⟺ e halts` is itself undecidable, so J-PO fails, and by
Theorem 2 that is exactly what is missing.

**Theorem 5 (kept).** The posited `Dec ⟺ MOD` is false both ways. Model A has MOD (size `= lam`) but
no Dec; model C has Dec (`lam > 1/2`) but no MOD (a size bound decides halting). So MOD is neither
necessary nor sufficient for the decision.

**Theorem 6 (independence table).** With J-PO added to the table above (it holds in A, B, C and
fails in E), **none of J-PO, TD, MOD, and none of the implications between them, follows from P1 to
P5.** A trivial model (`mu = 2 d lam`, `size = lam`) has all three. The program checks the four
models (`the_four_models_give_the_independence_table`); the trivial model, and the J-PO status of
each model (constant in A, B, C; the halting set in E), are by construction (J-model).

**Scope.** These are statements about abstract models, not the flow. The barrier says any proof or
refutation of the admission on M1+ must use a property of the Newtonian flow that model E lacks: a
computable certificate of boundedness. Whether the flow realises model E on rational starts is the
Turing-embedding question UM of r2-g9, open.

## 5. The decoded frontier (the deep structural route)

The task asked to pin membership as decidable iff a computable separation exists, and the
obstruction exactly where it fails. Combining Theorems 1, 2 and 4:

* **Criterion.** B_strict membership is decidable **if** there is a decision of boundedness (J-PO)
  *and* a decision of the tangency set `T_d` (TD): `J-PO ∧ TD ⟹ Dec` (Theorem 2(a)). Conversely,
  **under NOHIT**, given J-PO a decision of B_strict gives a decision of `T_d` (Theorem 2(b)), so on
  the no-hit class **modulo boundedness the two decisions coincide**. Off the no-hit class the
  converse fails: model B has J-PO (bounded everywhere) and Dec, but TD fails (`T_d` at `lam = 1`
  is the non-halting set), the bounded hits enlarging `B ∖ B_strict` past `T_d`. So neither
  `J-PO ∧ Dec ⟹ TD` nor `Dec ⟹ J-PO ∧ TD` is a consequence of P1 to P5. In the r.e. reading,
  B_strict is r.e. (the margin, J-a2) and co-r.e. (the complement `O ∪ P ∪ T_d ∪ HIT` r.e.; a
  semidecision of each of `O ∪ P` (J-PO), `T_d` (TD) and HIT (J-hit) is *sufficient* for that, not
  necessary).
* **Obstruction 1 (boundedness).** `B = {limsup S < inf}` is `Σ_2` in general (r2-g9 section 4:
  `B` and `P` are `Σ_2`, `O` is `Π_2`); no finite witness. This is the J-PO (boundedness) problem,
  independent of P1 to P5 (model E). It is not a margin sign (c1-a3) and not given by MOD. (The
  further split of the complement into `O` and `P` is a separate problem, not decided by the margin
  sign.)
* **Obstruction 2 (the floor at d).** `T_d` is `{mu = d}`; by J-eq (c3-p2-s2-l1) it is decidable iff
  a computable separation for `|mu − d|` exists, and c1-a4 shows no open (interval) verifier can
  accept a `T_d` point. So the certificate must be exact.
* **Obstruction 3 (MOD).** The upper side of `sup size` is a `Π_1` test; nothing in Dec supplies it
  (model C), and it is not needed for the decision (model E, Theorem 2).

Each failure is pinned to its own model (A/C for Dec/MOD, E for TD+MOD, and the flow's own O/P
leaves for J-PO), not to arithmetic.

## 6. The nine program sorries: discharged or named

| # | Sorry | Status here |
| --- | --- | --- |
| 1 | `halting_problem_is_undecidable` (J-halt) | **named**; only to read models A/B/C/E as barriers. |
| 2 | `c1_a2_equivalence` (J-a2) | **named**; the only dynamics input to Theorem 2(a). |
| 3 | `dilation_law_in_the_flow` (J-scale) | **named**; used by c1-c4 Theorem 3 (Theorem 3 above). |
| 4 | `hit_search_is_semidecision` (J-hit) | **named**; the hit branch of the dovetail. |
| 5 | `m1plus_closed_under_dilation` (J-class) | **named**; by hand, pair order invariant. |
| 6 | `r2_g1_effective_S_star` (J-const) | **named**; the arithmetic of the old `explicit_constants_of_the_launch_margin` is discharged (`explicit_constants_are_a_finite_computation`), and this one join, the effective `S*(delta)`, remains. |
| 7 | `MOD_computable_diameter_bound_OPEN` | **open, named**; barrier model C. Needed only for the explicit constants (Theorem 3), never for the decision (Theorem 2). |
| 8 | `Td_decision_OPEN` | **open, named**; reduced to EQ (J-eq). Modulo boundedness it *is* the same as Dec (Theorem 2). |
| 9 | `global_PO_decision` (J-PO) | **open, named**; with TD it decides B_strict (Theorem 2). The missing input of the parent phrase. |

## 7. The corrected lemma, and the step it supplies to node A

**Lemma b4-a-admission-m1-margin-procedure (corrected).** On M1+:

1. The `(a)/(b)` margin procedure exists iff Dec iff B_strict and its complement are both r.e.
2. **J-PO ∧ TD ⟹ Dec, constructively** (Theorem 2(a)); and, under NOHIT, J-PO ∧ Dec ⟹ TD. On
   the no-hit class modulo boundedness, Dec and TD are the same decision; model B shows the NOHIT
   qualifier cannot be dropped.
3. The explicit-constant branch exists iff Dec ∧ MOD (Theorem 3).
4. **TD + MOD ⇏ Dec** (Theorem 4, model E). The parent phrase names the wrong second input; the
   decision needs boundedness (J-PO), and MOD decides nothing.
5. The posited `Dec ⟺ MOD` is false both ways (Theorem 5); J-PO, TD, MOD are pairwise independent of
   one another and of P1 to P5 (Theorem 6).

**Supplied to node A (r17).** Node A's "one terminating admission predicate" on M1+ factors as
**J-PO ∧ TD** for the decision, plus MOD for the explicit constants: `Dec = J-PO ∧ ¬TD` on the
no-hit class (Theorem 1), the hit search making it total. The margin sign does not separate P from O
(c1-a3), and none of J-PO, TD, MOD is a consequence of the five soft flow properties. This is the
exact residue: **B_strict admission is decidable if boundedness and the tangency class are (and,
on the no-hit class, modulo boundedness, the two decisions coincide); neither is known, and the
diameter bound is irrelevant to the decision.** Recorded as the residual, not closure of B on all
of M1.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-m1-margin-procedure.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-m1-margin-procedure.chem.py
```

`chemlean` reports `ok` then `not finished (31 theorems; resting 14 on sorry)`. `--sorries` lists the
nine named theorems above, each with its "to show" text and the theorems waiting on it.
`general_theorem.chem.py --sorries`, `ruff` and `pytest` were not run (the final judge owns the full
checks; this leaf writes only its two files).
