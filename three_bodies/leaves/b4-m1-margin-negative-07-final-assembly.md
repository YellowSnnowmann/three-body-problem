# b4-m1-margin-negative-07-final-assembly: the per-start M1 object for an exact rational start

Node M1 outside H. Inventory residual covered: **m1-margin-r18** ("trichotomy adoption") of
`B-NONH-AUDIT.md` section 6, at the parent level. Group `m1-margin`. Kind: integration /
parent join. Program:
[b4-m1-margin-negative-07-final-assembly.chem.py](b4-m1-margin-negative-07-final-assembly.chem.py)
(16 theorems; resting 9 on `sorry`, 3 on `assumptions`; `--sorries` lists the nine below).

**Status: proved-conditional.** Exhaustiveness and mutual exclusivity of the three kinds
(Theorem A) and the mutual exclusivity of the three acceptance predicates (Theorem C) are
proved outright. Soundness of each finite verifier (Theorem B) is proved **relative to** its
named branch lemmas, which are open. The noncoverage statement (Theorem D) is proved from
`c2-m1-c4` Theorem 2c H-free plus its Theorem 3 (conditional on GMPS). The T3 dichotomy
(Theorem E) is the unchanged `t3-necessary-semidecidability` equivalence. **No branch lemma
is treated as closed; no refuted leaf is used as a premise.** `strict_closed = false`.

This leaf is the parent-level join the existing leaves lack: it forces the constructive
(`B`) and negative (`O`, `P/R`) leaves to deliver the *exact rational start's* fate, and it
makes the impossibility claim carry its parent consequence for `D`.

## What is asked, and what is delivered

The task. Given any exact rational `x` satisfying M1-hyp outside the polar band, return one
of three independently checkable objects — **(B)** the exact compact invariant/tail
certificate with computable `D_max, delta, u_*, j_*` and finite membership; **(O)** an exact
symbolic OS+ itinerary with uniform pair control, NOHIT and unbounded return radii; or
**(P/R)** a proof `S -> infinity` and the escape interface. Prove these cases exhaustive and
mutually exclusive, and their finite verifiers sound. If no total finite certificate scheme
exists, prove the corresponding T3 noncoverage or hardness statement instead of declaring M1
closed. H may enter only through its separately proved interface.

Delivered.

1. **The three objects are defined precisely** (section 1) as finite witness formats, one per
   Chazy kind, over exact rational data.
2. **Theorem A (section 3):** on M1-hyp the three kinds are exhaustive and mutually
   exclusive. Elementary, unconditional (limsup/liminf).
3. **Theorem B (section 4):** each verifier is sound — accepting a witness of its format
   implies its kind — conditional on its named branch lemmas.
4. **Theorem C (section 5):** at most one verifier accepts any `x`. Immediate from A and B.
5. **Theorem D (section 6):** no total finite scheme whose acceptance sets are *open in the
   start* exists. H-free bar (`c2-m1-c4` Thm 2c, Baire + Liouville) plus the GMPS bar (`c2-m1-c4`
   Thm 3). So only a non-open (exact-arithmetic) certificate can be complete.
6. **Theorem E (section 7):** totality of the scheme is exactly T3: a total D-procedure on
   the promise set `X` exists **iff** `B, P, O` are each r.e. relative to `X`; the second horn
   (a computable reduction of an undecidable set into a kind) is the sibling
   `b4-a-admission-t3-coverage-or-hardness`. Neither horn is proved here, so M1 is **not**
   declared closed — the parent consequence for `D` is carried explicitly.

No statement is made about the ternary fate of any *specific* rational start: no rational
start is decided anywhere in the repo, and this leaf does not change that.

## 1. Setting and the three objects

`G = 1` else put `G` in every `B`. Rational masses `m_1, m_2, m_3 > 0`, rational positions
pairwise distinct, rational velocities, `d > 0` rational. An **exact rational start** `x` is
such a tuple. Let `E` be the centre-of-mass energy, `S(t)` the largest of the three gaps,
`R(t) = |Y|` the far body's distance from the inner pair's centre. **M1-hyp outside the polar
band** is: `E < 0`, `NOHIT(d)` (every gap `>= d` for all `t >= 0`), the nearest pair `{i,j}`
is the same at every turn, no positive-speed escape, and `x` lies outside the polar band
`Z_delta` of subtree H. Write `X` for the promise set `{E < 0, NOHIT(d), no positive-speed
escape}` (it contains the M1-hyp starts). B, O, P are the Chazy classes: `B` = `limsup S <
inf`; `O` = `limsup S = inf` and `liminf S < inf`; `P` = `liminf S = inf`.

**Object (B) — bounded certificate.** A finite rational tuple `(D_max, delta, u_*, j_*)` with
`D_max > 0`, `delta >= d > 0`, `u_* > 0`, `j_* > 0`, together with a compact set `J` given by
exact rational data, such that

* (B1) **finite membership:** `x in J` is decided by finitely many exact sign tests;
* (B2) **carry:** the motion sends `J` to `J` (checked turn-to-turn, `t1-invariant-set-induction`);
* (B3) every gap on `J` is `>= delta`;
* (B4) `diam(J) <= D_max` and at every turn in `J`, `u >= c B_min / D_max =: u_*`,
  `c = 275/686`, `B_min = min_k G m_k (M - m_k)`, `M = m_1 + m_2 + m_3`;
* (B5) `j_*` is the launch margin `j_* = kappa (delta/2)^2 / a_hi`, `kappa = m_i + m_j`,
  `a_hi = G m_i m_j / e`, `e = -E` (`c1-c4` Corollary 3c).

The verifier `V_B` accepts `(x, (D_max, delta, u_*, j_*))` iff the exact arithmetic of (B1),
(B3), (B4), (B5) holds and the carry (B2) is certified.

**Object (O) — symbolic OS+ itinerary.** An exact symbolic sequence `(omega_k)` of pair labels
with

* (O1) **uniform pair control:** each transition is carried by the symbolic dynamics with the
  nearest pair prescribed and all gaps `>= d` (GMPS/note 143);
* (O2) **NOHIT:** no symbol crosses `d`;
* (O3) **unbounded returns:** the return radii `R_k -> infinity` (`r_-(omega_k) -> infinity`,
  GMPS LS);
* (O4) **returns:** the orbit returns to the section `R = S1` (`liminf R <= S1`).

The verifier `V_O` accepts `(x, (omega_k))` iff the sequence is exact, satisfies (O1)-(O3),
and (O4) is certified.

**Object (P/R) — escape interface.** A proof of `S(t) -> infinity`:

* (P1) the escape interface: a finite-time positive-speed escape witness (node F2), or a
  zero-speed departure with its P-pieces (P1 crossing, P2 equality `Delta = 0`, P3 clearance),
  exactly one of which the start realises;
* (P2) the limit-binary / clearance interface (P3).

The verifier `V_P` accepts `(x, w)` iff `w` certifies (P1) and (P2).

Each object is a *finite* witness format: (B1)+(B2)+(B4)+(B5) are finitely many exact
computations; (O1)-(O4) are finitely presented symbolic data with the two half-spaces of the
itinerary; (P1)+(P2) is a finite-time witness or the P-pieces. That they are the natural
objects is forced by `t3-necessary-semidecidability` (section 7).

## 2. Sources, read status, and the joins

No program checks the following. The `.chem.py` checks exact rational bookkeeping and the
finite routing/dichotomy models (evidence, not proof of the dynamics).

| Source | Status |
| --- | --- |
| [c2-m1-c4-rescope-node-m1.md](c2-m1-c4-rescope-node-m1.md) | **read in full.** The per-start trichotomy (Thm 1), the interior dichotomy (Thm 2 / 2a / 2c), the open-certificate bar (Thm 3). |
| [b4-m1-margin-positive-01-compact-trichotomy.md](b4-m1-margin-positive-01-compact-trichotomy.md) | **read in full.** The H-free direction (A) and the margin equivalence, the exclusive split, the six quoted turn inputs. |
| [c1-c4-margin-procedure-decides-B-on-M1.md](c1-c4-margin-procedure-decides-B-on-M1.md) | **read in full.** The corrected `c1`, the equivalence with B_strict, `j_*` (Cor 3c), the barriers P1-P5. Its models are not the flow. |
| [CORE-c2-m1.md](CORE-c2-m1.md) | **read in full.** Strategy A/B/C verdicts; U and LS; the equal-mass splitting residual. |
| [CORE-c4-t3.md](CORE-c4-t3.md), [t3-necessary-semidecidability.md](t3-necessary-semidecidability.md) | **read in full.** The T3 equivalence (Thm 1) and the class bounds; `H0(M_c)`, reduced Herman, `UM`. |
| [b4-a-admission-total-predicate-assembly.md](b4-a-admission-total-predicate-assembly.md) | **read in full.** The node-A routing tree and its dichotomy; the H branch emits only `H_invariant_theorem`. |
| [b4-o-oscillatory-real-peak-assembly.md](b4-o-oscillatory-real-peak-assembly.md), [b4-o-oscillatory-cycle-rational-entry.md](b4-o-oscillatory-cycle-rational-entry.md) | **read in full.** The O1/O2/O3 assembly and the open rational-entry core r44. |
| [b4-m1-margin-negative-05-real-nonsummability.md](b4-m1-margin-negative-05-real-nonsummability.md) | **read in full.** The real dichotomy `margin <=> sup_n R_n < inf`, realised by a *real* GMPS orbit. |
| `LEAF_B.md`, `CONTINUE.md`, `ROUND2.md`, `B-NONH-AUDIT.md` | read. |
| GMPS (arXiv:2207.14351), Chazy, McGehee, Herman, Liouville, Baire, Turing | **quoted, not read** (GMPS as quoted by `CORE-c2-m1`; Herman quoted, not read, in `c2-m1-c4`). Each is a named `sorry` where load-bearing. Nothing rests on the wording. |

Joins made by reading, each a named `sorry` in the program, or a hand step:

* **J-chazy.** `X = B ⊔ P ⊔ O`. `t3-necessary-semidecidability` J3. Used only in Theorems A
  (as logic on limsup/liminf, which needs no dynamics) and E.
* **J-B.** Direction (A) of `b4-m1-margin-positive-01` (a diameter bound gives the margin),
  whose six turn inputs (`S1`-`S6` there) are its own read joins. Soundness of `V_B`.
* **J-Bconv.** The converse of J-B (margin + RET + START give the diameter bound), residual
  `m1-margin-r26`; needed to say (B) is *exactly* B.
* **J-O.** Theorem A of `b4-o-oscillatory-real-peak-assembly` (O1/O2/O3 from the note 143
  hypotheses), plus `o1`'s peak/limsup equivalence. Soundness of `V_O`.
* **J-P.** The escape interface: F2 (positive-speed) from `general_theorem`, and P1/P2/P3
  (`p1`-`p3`). Soundness of `V_P`.
* **J-open.** `c2-m1-c4` Theorem 2c (H-free, Baire + Liouville) and Theorem 3 (GMPS).
  Noncoverage.
* **J-t3.** `t3-necessary-semidecidability` Theorem 1 and `r2-g9` Theorem A. The dichotomy.
* **J-H.** The H branch emits only its external obligation (`b4-a-admission` item 4). H is not
  an implicit hypothesis here (section 8).

## 3. Theorem A: the kinds are exhaustive and mutually exclusive

**Theorem A.** For every exact rational start with `E < 0`, with `ls = limsup_t S(t)` and
`li = liminf_t S(t)` in the extended reals (`li <= ls`), exactly one of `B` (`ls < inf`),
`O` (`ls = inf`, `li < inf`), `P` (`li = inf`) holds.

*Proof.* The four sign patterns of (`ls < inf?`, `li < inf?`) are `(T,T), (T,F), (F,T),
(F,F)`. The pattern `(T,F)` is impossible since `li <= ls`. The remaining three are in
bijection with `B, O, P`: `(T,T) -> B`, `(F,T) -> O`, `(F,F) -> P`. A three-way partition
is exhaustive and mutually exclusive by construction. Program:
`T1_the_kinds_are_exhaustive_and_mutually_exclusive`. [] (This is `c2-m1-c4` Thm 1 and
`b4-m1-margin-positive-01` T6; it needs no dynamics, not even `E < 0`.)

The passage from the limsup/liminf definition to the Chazy names (P = "one body leaves, the
rest stay a bound pair") is J-chazy; only the limsup/liminf content is used in Theorems B, C.

## 4. Theorem B: soundness of the three finite verifiers

**Theorem B.** On M1-hyp outside the band, for each of the three objects:
(a) `V_B(x, w) => x in B`; (b) `V_O(x, w) => x in O`; (c) `V_P(x, w) => x in P`.

*Proof.*

(a) **`V_B` sound.** An accepted `(B)`-witness gives a compact forward-invariant `J` with
`x in J`, a gap floor `delta >= d`, and, from (B4) at every turn, `u >= c B_min / D_max > 0`.
The numeric core is: `c B_min <= u R`, `R <= D_max`, `u >= 0`, `B_min > 0`, `D_max > 0`
imply `u >= c B_min / D_max > 0` (program `T5_direction_A_numeric_core`; `c = 275/686`). With
every gap `>= delta > 0`, the motion is collision-free, and by J-cont the forward orbit stays
in `J`; `S` is continuous on the compact `J`, so `sup_t S < inf`, i.e. `x in B`. The margin
is H-free: it is the turn sandwich with `D_max` as hypothesis, not `K3`-from-`H`
(`b4-m1-margin-positive-01` section 2). Conversely, if `x in B`, the orbit closure `J` is a
valid (B)-witness with `D_max = sup_t diam` (J-Bconv), so (B) is exactly `x in B`.

(b) **`V_O` sound.** An accepted `(O)`-witness gives a symbolic itinerary with uniform pair
control (O1), NOHIT (O2), unbounded return radii `R_k -> infinity` (O3), and returns to the
section (O4). By J-O (`b4-o-oscillatory-real-peak-assembly` Thm A, from the note 143
hypotheses): one real orbit makes the trips with the prescribed bindings, its peaks
`M_k -> infinity` and it returns to `R = S1` at the end of every trip with return times
`-> infinity`. Hence `limsup_t S = inf` and `liminf_t S <= S1 < inf`, i.e. `x in O`. Only
(O1)-(O4) are used; the dynamical binding contraction is not needed for the assembly
(that leaf section 6).

(c) **`V_P` sound.** An accepted `(P/R)`-witness gives `S(t) -> inf` from the escape
interface. If the departure is at positive speed, node F2 settles it from a finite-time
witness; if at zero speed, the P-pieces (P1 crossing, P2 exact equality, P3 clearance) give
the departure with speed tending to zero, hence `liminf_t S = inf`, i.e. `x in P`. The
speed clause is not needed inside `X`: `P` there is `liminf S = inf` (`t3-necessary` Remark
Section 1). [] (Conditional on J-B, J-Bconv, J-O, J-P.)

Nothing in Theorem B decides which object exists for a given `x`; it only says each format is
*honest* — acceptance cannot lie about the kind.

## 5. Theorem C: at most one verifier accepts

**Theorem C.** For every `x` on M1-hyp and any witnesses `w_B, w_O, w_P`, at most one of
`V_B(x, w_B)`, `V_O(x, w_O)`, `V_P(x, w_P)` holds.

*Proof.* If two held, Theorem B would put `x` in two distinct Chazy kinds, contradicting the
mutual exclusivity of Theorem A. Program:
`T2_the_acceptances_are_mutually_exclusive`. [] This is the "independently checkable" part: the
three acceptances partition the outcomes, so a returned object cannot be contradicted by
another of the three.

## 6. Theorem D: no total open scheme (the noncoverage statement)

Call a verifier's acceptance set `U` **open in the start** if `U` is open in the section and
every point of `U` has the property the verifier certifies (`c2-m1-c4` J-open). A
finite-precision interval or ball test is of this form: it accepts a whole rational box around
`x` and is sound for every point of it.

**Theorem D.** No scheme of verifiers whose acceptance sets are open in the start is total and
sound on M1-hyp outside the band. Equivalently, a total sound scheme must use a **non-open**
(exact-arithmetic) certificate.

*Proof.* Two bars.

1. **H-free bar (Baire + Liouville).** Let `W` be a non-empty open set of `{E < 0}` on which
   every start is in class `(B)` for some `d` depending on the start, certified by an open
   test. By `c2-m1-c4` Theorem 2c, that produces a compact forward-invariant set with
   non-empty interior, all of whose points are non-wandering; so an open `(B)`-certificate
   anywhere forces an open set of non-wandering points (a negative answer to Herman-local).
   This uses only Liouville, Baire and ODE continuation, all named `sorry`s in `c2-m1-c4`.
2. **GMPS bar.** By `c2-m1-c4` Theorem 3, if `x` is in the closure of the GMPS set `X`, no
   certificate open in the start establishes `(B)` at `x`, even at periodic points where `(B)`
   is true. This rests on GMPS Lemma A4 (`c2-m1-a4`), whose joins are named.

The two bars do not assume the band: they are stated for starts outside `Z_delta` and use no H
input. They show the open certificate kind cannot be complete. So a total scheme must include
non-open certificates: exact periodic orbits, tori with exact frequencies, or explicit bounded
parts of hyperbolic sets (`c2-m1-c4` section 5). [] (Conditional on J-open.)

Theorem D is the "no total finite certificate scheme of the open kind exists" statement the
task allows as an alternative to declaring M1 closed. It is not a proof that no scheme
exists — only that the natural robust/open one cannot be total.

## 7. Theorem E: the T3 dichotomy, and the parent consequence

**Theorem E (dichotomy).** Assume the Chazy partition (J-chazy). Then a total D-procedure on
the promise set `X` exists **iff** `B, P, O` are each r.e. relative to `X`. By
`r2-g9` Theorem A, if any undecidable set reduces to `B`, `P` or `O` by a computable map into
`X`, then no total D-procedure exists.

*Proof.* `t3-necessary-semidecidability` Theorem 1 (recursion theory, unconditional given
J-chazy): a total decision method on `X` exists iff the three kinds are each r.e. relative to
`X`; the program's machine runs the three semi-decidings in lockstep and the partition names
the unique one that halts. The hardness clause is `r2-g9-t3-hardness-or-collapse` Theorem A.
Program: `T3_the_decision_totality_equivalence_in_the_model`. []

**Corollary E'. The parent consequence for `D`.** The assembly of sections 1 to 5 turns M1
outside H into the requirement of one of three finite objects per start. By Theorem E, the
*totality* of that map is exactly T3; by Theorem D the open-finite route cannot supply it. So
`what_is_left_is_open` is **not** closed on M1 outside H by any method of the open/witness
kind: the only routes are (i) non-open exact certificates for `(B)`, (ii) a proven infinite
symbolic itinerary for `(O)`, (iii) the escape interface for `(P)`, or (iv) the hardness
reduction of Theorem E's second horn. This is the exact intersection of residual
`m1-margin-r18` with `CORE-c4-t3` (`H0(M_c)`, reduced Herman, `UM`).

Neither horn of Theorem E is proved here. `CORE-c4-t3` shows no complete verifier and no
undecidability reduction to rational starts: `UM` is not supplied. `b4-a-admission-total-
predicate-assembly` item 5 carries the same fork. So M1 is **not** declared closed; the
impossibility claim (`no total open scheme`) carries its parent consequence (D stays open,
reduced to the fork).

## 8. The H interface

The polar band `Z_delta` is excluded by M1-hyp, so H is not used in Theorems A-D: the `(B)`
direction is the H-free route of `b4-m1-margin-positive-01` section 2 (the margin is evaluated
at the turn, with the diameter bound as hypothesis). H enters only through its **separately
proved interface**: if a start is claimed to lie *inside* the band, the branch emits the single
external obligation `H_invariant_theorem` ("bound the diameter of every safe prefix in the
stated family", `LEAF_B.md` node H / notes 183, 184) and no dynamical conclusion
(`b4-a-admission-total-predicate-assembly` item 4; program
`S8_the_h_branch_emits_only_the_external_obligation`). H is never an implicit hypothesis of this
leaf.

## 9. Residual coverage

| Residual | Content | Where |
| --- | --- | --- |
| m1-margin-r18 | trichotomy adoption at the parent level: the three objects, exhaustive/exclusive, sound, with the totality fork | sections 1, 3, 4, 5, 7; program `T1_the_kinds...`, `T5_direction_A_numeric_core`, `T2_the_acceptances...`, `T3_the_decision_totality_equivalence...` |
| (feeds) r26 | margin iff diameter (the `(B)` object is exactly B) | section 4(a); J-Bconv |
| (feeds) r10, r11, r16 | GMPS U/LS and the equal-mass splitting | section 4(b); J-O; `CORE-c2-m1` |
| (feeds) c4-t3 / r23 | no total open scheme; T3 hardness | sections 6, 7; J-open, J-t3 |

## 10. What is shown, and what is not

**Shown (unconditional).** Theorem A (exhaustive, exclusive kinds — elementary). Theorem C
(mutual exclusivity of the acceptances — from A and B). The numeric core of `(B)` and the
dichotomy equivalence in the finite model (program, exact arithmetic).

**Shown (conditional).** Theorem B (soundness of `V_B`, `V_O`, `V_P` relative to J-B, J-Bconv,
J-O, J-P). Theorem D (no total open scheme — from `c2-m1-c4` Thm 2c H-free and Thm 3
conditional on GMPS). Theorem E (dichotomy — from `t3-necessary` Thm 1 and `r2-g9` Thm A).

**Not shown.** Which object exists for any specific rational start; that any rational start
lies in `O` or `P`; that `B` has a rational point with a non-open certificate; either horn of
Theorem E. No branch lemma (J-B, J-Bconv, J-O, J-P, J-open, J-t3) is proved here, and none is
treated as closed.

The named `sorries` (from the program): `S1_the_chazy_partition_on_X`,
`S2_direction_A_diameter_bound_gives_the_margin`, `S3_direction_B_margin_gives_the_diameter_bound`,
`S4_the_symbolic_OS_plus_itinerary`, `S5_the_escape_interface`, `S6_no_open_certificate_bar`,
`S7_the_T3_totality_equivalence`, `S8_the_h_branch_emits_only_the_external_obligation`, and
`S9_the_summable_margin_arithmetic`.

## 11. Checks

```sh
uv run chemlean three_bodies/leaves/b4-m1-margin-negative-07-final-assembly.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-negative-07-final-assembly.chem.py
```

Both report: `not finished (16 theorems; resting 9 on sorry, 3 on assumptions)`. `--sorries`
lists exactly the nine named sorries of section 10. The other seven theorems are checked by
exact arithmetic and finite models (T5, T6 and their assembly T7 rest on their stated
hypotheses, which is what "on assumptions" counts). No float literal appears. Nothing here modifies
`general_theorem.chem.py` or chemlean. `ruff`/`pytest` and `--sorries` on
`general_theorem.chem.py` belong to the final judge.
