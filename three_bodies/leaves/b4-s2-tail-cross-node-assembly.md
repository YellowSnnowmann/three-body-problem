# b4-s2-tail-cross-node-assembly: the assembly is not a reduction

Node b4-s2-tail, group s2-tail (S2 compact encounters and infinite tails). Integration,
tractability 3/5. Program: `b4-s2-tail-cross-node-assembly.totum.py`
(`uv run totum FILE`, then `--sorries`).

**Status: refuted.** The lemma asks to "join the S2 certificates, the M1/M2 margins, R, O and P into
`general_theorem.totum.py` to discharge D". The first attempt answered with an implication
`D <= F and (B-verifier) and (P-verifier) and (O-verifier)` and called it a reduction. This leaf shows
that claim is false in three ways, and gives the corrected conditional:

* **Theorem A.** The first attempt's routing ("run F; if it does not settle `x`, hand `x` to the
  dovetail") is **not a finite method**. F diverges on every `x` in the residual `X0`, so the hand-off
  is never reached; the method halts exactly where F halts, a proper subset of the starts. The
  correct routing dovetails F and the kind-search. (Section 2.)
* **Theorem B.** The first attempt required the verifiers to be sound **only on `X0`** (the promise
  reading `S(V)`). That is not enough: a promise-sound verifier accepts a start that hits, and a
  dovetail of them answers STAY where the truth is HIT (`t1-hypothesis-ledger` Lemma 4, the Euler
  start). The assembly needs cleared verifiers, `S+(V) = S(V)` and `C(V)`. (Section 3.)
* **Theorem C.** The assembly is an **equivalence, not a reduction**. On `X0`, "a decision method
  exists" and "three sound-and-complete verifiers exist" are inter-derivable, so the assembly's
  premise is logically equal to its conclusion. No assembly can close D; the content of D is T3.
  (Section 4.)

The corrected assembly (Theorem D, section 5) is a genuine conditional: the dovetail of F and three
`S+`-verifiers is total on every exact start with `E <= 0` and sound. But it is the *same* obligation
as D, so it is a transfer, not progress. `status = refuted`, `strict_closed = false`.

Residual IDs covered: **s2-tail-r1** (parent D), **s2-tail-r2** (S2 node output (a)/(b)),
**s2-tail-r58** (r2-g2 assembly), **s2-tail-r59** (ledger S2 rows), **s2-tail-r60** (D cross-node
assembly), **s2-tail-r61** (S1 turn-margin feed).

This leaf does not edit `general_theorem.totum.py`, and it does not touch H or the r3/h4/CORE-H files.

## What is shown, and what is not

| Piece | Status |
| --- | --- |
| Routing partition exhaustive and exclusive | hand (Prop 1); sign logic only |
| **Theorem A:** the sequential routing is not a finite method | **proved** (hand, section 2; finite model checked) |
| **Theorem B:** promise-soundness is not enough | **proved** (hand, section 3; cites t1 Lemma 4; model checked) |
| **Theorem C:** the assembly is an equivalence | **proved** (hand, section 4; finite model checked) |
| **Theorem D:** the corrected assembly is total and sound | **proved by hand**, conditional on F and the three `S+`-verifiers |
| The six S2 ledger rows in both readings | recorded; open rows tabled (section 6) |
| The M1/S2 interface (A5') | stated; A5'(iv) = A6 open (section 7) |
| The S1 feed is internal to node S1 | stated (section 8) |
| The H interface (H supplies M1 only) | stated (section 9) |
| Every node premise (F, A, S1, S2, R, M0, M1, M2, P, O, T3, H) | named `sorry`, not discharged |

## Sources, and joins made by reading

| Source | Status |
| --- | --- |
| `LEAF_B.md` (tree, node rows, the H paragraph) | **read in full** |
| `CONTINUE.md`, `leaves/README.md`, `CORE-c5-s2tail.md` | **read in full** |
| `t1-hypothesis-ledger.md` (Lemma 4, the Euler start, the C/S+ correction) | **read in full** |
| `t2-dovetail-semidecision.md`, `t3-necessary-semidecidability.md` | **read in full** |
| `b4-s2-tail-b4-analytic-total-s2-and-parent-assembly.md` (the sibling assembly) | **read in full** |
| `b4-s2-tail-b4-finite-turn-margin-no-carry.md` (the J-S1 proviso, the state-function margin) | **read in full** |
| `r2-g2-m1-assembly-with-s2-interface.md` (A5', the corrected assembly) | **read in full** |
| `general_theorem.totum.py` (parts 1-4, the `sorry`) and `the_end_state.totum.py` (lines 1-80) | **read** |
| GMPS, Fejoz, Zhao, Herman, Moeckel, Chazy, Moser, Rogers/Sipser | **quoted only**, through the leaves named. Nothing here rests on them |

Joins that no program checks (each a named `sorry` in the program unless it is textbook):

* **J-ANSWER.** The method's output space is {HIT, STAY (B), PARTING (P), SWINGING (O)}: a hit is a
  final answer (`general_theorem` part 3, `the_end_state`), and on the residual the answer is the
  kind. Read from the `general_theorem` docstring parts 3-4 and `what_goes_on_for_ever_is_one_of_three_kinds`.
* **J-FHALT.** F halts exactly on the starts with a finite witness (`E >= 0` sign, a hit, a
  positive-speed escape) and does not halt on `X0`. Read from `general_theorem` parts 3-4: "it goes on
  for ever only if no two ever hit and no one leaves with speed to spare". Used by Theorem A.
* **J-DEF, J-TRICH.** The three outputs equal kinds 1/2/3 of `what_goes_on_for_ever_is_one_of_three_kinds`;
  the trichotomy `X0 = B ⊔ P ⊔ O` (J3 of `t3-necessary-semidecidability`). Read, not proved here.
* **J-T2.** `t2-dovetail-semidecision` Lemmas (i)-(iv): the dovetail halts on a present witness,
  validates finitely, and no branch waits for a failed search.
* **J-T1.** `t1-hypothesis-ledger` Lemma 4: `S(V)` is not enough, `S+(V) = S(V) and C(V)` is. The
  Euler start (masses 1,1,1 at -1,0,1, at rest, `d = 1/1000`, `E = -5/2`, hits before `t = 2`).
* **J-NODE.** Every node output, a reading of the leaf named for it (F, A, S1, S2, R, M0, M1, M2, P,
  O, T3, H).
* **J-INT.** The S1 feed (`J-S1`) is internal to node S1, not an assembly join (section 8).
* **J-B5, J-B4, J-B3, J-C4, J-r2g2.** The reductions consumed in sections 6-7: B3 Theorem F,
  B4/B5 (the dichotomy and the pinch), C4 Theorems 1-2 (under C3\*), the r2-g2 corrected assembly.

## 1. Setting and the node interface

`G = 1`, exact rational masses `m_a > 0`, exact rational start `x = (q, v)`, centre of mass at rest,
fixed rational hit distance `d > 0`, section `S1` as in `fact_what_is_left`.

* **NOHIT(x, d):** every gap is `>= d` for all `t >= 0`. This is a `Pi_1` statement.
* **X0** (the residual): `E(x) < 0`, NOHIT(x, d), and no body leaves with positive speed to spare.
  These are the starts D must still decide. `B`, `P`, `O` partition `X0` by the size behaviour
  (`Rbar = sup_t size`, `Rlow = liminf_t size`).
* **The target.** D is `what_is_left_is_open`: a finite calculation that, for every exact start with
  `E <= 0`, tells the fate. By `the_general_theorem` (parts 1-4, no `sorry`) the classification is
  proved; only the decision of the residual is open.

The non-H nodes are verifiers: F settles every start outside `X0` (a finite witness or a settled
energy sign); each of A, S1, S2, R, M0, M1, M2 supplies a piece of the kind-B certificate; P and O
supply the kind-P and kind-O certificates; T1/T2/T3 are soundness, finite validation and coverage.

## 2. Theorem A: the residual routing is not a sequential method

**Theorem A.** Let F be the method of `general_theorem` (parts 1-4), and let `Dov` be the dovetail of
the three kind verifiers. The method

    M_seq(x) = F(x) if F settles x, else Dov(x)

is **not** a finite method. Its halting set is `dom(F)`, the complement of `X0`, a proper subset of
the exact starts with `E <= 0`. The dovetail

    M_par(x) = run F and Dov in lockstep, stop when either halts

has halting set `dom(F) ∪ dom(Dov)`, which contains every such start.

*Proof.* By J-FHALT, F does not halt on any `x` in `X0`. The sequential rule must decide, for each
`x`, whether to use `F(x)` or `Dov(x)`; to take the second branch it must observe that F does not
halt on `x`, i.e. decide `x in X0`. Membership in `X0` is the conjunction of "no hit" and "no
positive-speed escape", each a `for all t` (`Pi_1`) statement (J-ANSWER); no finite computation
decides it, and no decision is known. Operationally, `M_seq` *waits for F*: on `X0` it runs F for
ever and never reaches `Dov`. So `M_seq` halts exactly on `dom(F)`, which is the complement of `X0`
in `{E <= 0}` — a proper subset. `M_par` runs both; on `X0`, `Dov` halts (given its verifiers) while F
does not, so `M_par` halts. ∎

**The first attempt's model hid this.** It represented F as a total function returning `None` off its
domain, and dispatched with `if f_answer(x) is None`. That treats "F does not settle x" as a
*decidable value*, which it is not. The program here models divergence by the **halting set**
(`dom(F) = set(F_SETTLED)`), composes the halting sets, and never tests them with an `if`.

**Program (Part 1).** `SEQ_HALTS = dom(F)` and `PAR_HALTS = dom(F) | dom(Dov)`. Checked: `SEQ_HALTS`
is a proper subset of the starts and its complement is exactly `X0`; `PAR_HALTS` is everything and
`PAR_ANSWERS` agrees with the truth on every start; `dom(F)` and `dom(Dov)` are disjoint, so the
dovetail never races two answers on one start; with all three verifiers exactly one halts on each
`X0` start; dropping any one verifier breaks totality on that kind's starts.

**Prop 1 (the routing partition).** For every real `x`, `Rlow <= Rbar`, so exactly one of (B)
`Rbar < infinity`; (O) `Rbar = infinity and Rlow < infinity`; (P) `Rbar = infinity and Rlow =
infinity` holds. Under J-TRICH this is the disjoint cover `X0 = B ⊔ P ⊔ O`. This is pure sign logic;
the program checks the pattern on a small grid including the infinities.

## 3. Theorem B: promise-soundness is not enough; clearance is needed

**Theorem B.** There is a start `x` with `E < 0` and a verifier `V` sound on `X0` in the sense of
`S(V)` such that a dovetail that accepts `V` answers a kind on `x` that is **not** the true fate of
`x`. Hence the assembly must require `S+(V) = S(V) and C(V)`, where `C(V)` is "accept implies
`x in X0`".

*Proof (t1-hypothesis-ledger Lemma 4, J-T1).* Take `V = V_BAD`, which accepts iff every place and
velocity lies on one line through the first two places (an exact rational cross-product test). Every
start `V_BAD` accepts is collinear with `E < 0`, hence collides
(`for_ever_cases.on_a_line_with_energy_below_zero_they_collide`), so its gap passes below `d` and it
is not in `X0`. Since `S(V)` speaks only of `x in X0`, `S(V_BAD)`
holds vacuously. But `V_BAD` also accepts the Euler start (masses 1,1,1 at -1,0,1, at rest, `d =
1/1000`): it is a central configuration with pull `5/4`, `E = -5/2`, and it hits before `t = 2`. A
dovetail that answers STAY there is wrong: the true fate is HIT. So `S(V)` alone is insufficient;
`C(V)` (here, `NOHIT`) is needed. ∎

**Consequence for the assembly.** The first attempt's hypothesis `H_B, H_P, H_O` read "an accepted
witness at `x in X0` implies the stated kind" — the promise reading. That hypothesis does not exclude
the answer STAY on a hitting start, so the first attempt's assembly is **unsound as stated**. The
corrected interface requires each verifier to be *cleared*: accepting proves `x in X0`. For the
concrete composites this clearance is the floor row of the ledger (node S is exactly NOHIT), which is
why the `t1` ledger carries the separate `C` obligation.

**Program (Part 2).** `HIT_START = 6` (truth HIT), `STAY_START = 0` (truth B). A promise verifier
accepts both (`PROMISE_ACCEPTS`); a cleared verifier accepts only the staying start
(`CLEARED_ACCEPTS`). Checked: the promise dovetail answers `"B"` on the hit start, where the truth is
`"HIT"`; `S(V)` still holds (its accept on `X0` is sound); the cleared verifier rejects the hit start.

## 4. Theorem C: the assembly is an equivalence, not a reduction

**Theorem C.** Assume F settles the complement of `X0` soundly (J-FHALT). Then the following are
equivalent:

1. there is a decision method for the kind on `X0` (a program, total on `X0`, that answers the kind);
2. there exist verifiers `V_B, V_P, V_O`, each sound and complete on `X0` for its own kind.

*Proof.*

* **(2) => (1)** is the dovetail (J-T2): run the three on growing witness lists; the partition says
  exactly one halts; the answer is the kind. (This is the first attempt's step.)
* **(1) => (2)** is the direction the first attempt did not state. Given a decision method `f` on
  `X0`, define `V_j(x, w)` to accept iff `f(x) = j` (ignore `w`). *Sound:* if `V_j` accepts then
  `f(x) = j`; `f` is correct on `X0`, so the kind of `x` is `j`. *Complete:* if the kind of `x` is
  `j` then `f(x) = j`, so `V_j` accepts the empty witness, and `f` halts on `X0` in finitely many
  operations. ∎

So `D|X0` and "(2)" are inter-derivable: the assembly's premise is logically **equal** to its
conclusion. The first attempt's implication `D <= F and H_B and H_P and H_O` is therefore a
tautology, not a reduction. **No assembly can close D**: the content of D is T3, and the assembly can
only transfer it. This is the precise obstruction to the "assembly layer" route, and it corrects the
first attempt's `status = reduced`: nothing is reduced.

**Program (Part 3).** From the model's truth (a decision method) the induced verifiers
`induced_accept(j, x) = (f(x) == j)` are checked sound and complete on `X0`; and the dovetail of
sound-and-complete verifiers is checked to be a decision method. Both directions on the finite model.

## 5. Theorem D: the corrected assembly, as a conditional

**Theorem D.** Assume

* **(J-F)** F settles every start outside `X0` soundly and in finitely many exact operations (parts
  1-3: the `E >= 0` sign; a hit; a positive-speed escape; and F3 for `E = 0`);
* **(H_B, H_P, H_O)** three verifiers, each **sound, cleared and complete** on `X0` for its own
  kind: `S(V_j)`, `C(V_j)` (Theorem B) and completeness (the `T3` half);
* **(J-TRICH)** `X0 = B ⊔ P ⊔ O`;
* **(J-T2)** the dovetail `Dov` of the three.

Then `M_par(x) = dovetail(F, Dov)` (Theorem A) is total on every exact start with `E <= 0` and its
answer is the true fate.

*Proof.* **Totality.** Let `x` have `E <= 0`. If `E = 0`, F halts with the `E = 0` classification
(F3, open). If a hit occurs, or a positive-speed escape occurs, F halts (J-F). Otherwise
`x in X0`; by completeness some `V_j` accepts in finitely many operations, so `Dov` halts (J-T2).
**Soundness.** If F halts, its answer is sound (J-F). If a verifier accepts, `C(V_j)` gives `x in X0`
and `S(V_j)` gives the kind; `J-TRICH` gives it is the true kind. The two halting domains are
disjoint: a hit, an escape, or `E >= 0` is not in `X0`, so no answer is in doubt (Theorem A, checked).
∎

**What this discharges.** T1 (soundness) is the clearance-and-soundness step, **given** the verifiers.
T2 (finite validation) is J-T2. T3 (coverage) is the completeness half of H_B/H_P/H_O, which is
`t3-necessary-semidecidability` Theorem 1 and the hard core c4. So Theorem D is the implication with
T1/T2 discharged and T3 **transferred**, not solved — and by Theorem C it cannot be otherwise.

## 6. The six S2 ledger rows, in both readings

From `t1-hypothesis-ledger.md` section 5 ("Promise" = the task's `S(V)`; "Total" = `S+(V)`) and the
b4 rewrite of `b4-s2-tail-b4-finite-m0-ledger-join.md` section 6 ("Totality" = whether a certificate
for that row must exist for every input, i.e. the all-time content).

| Row | Promise (t1) | Total (t1) | Totality (b4) | All-time content |
| --- | --- | --- | --- | --- |
| S2.LAUNCH_IN | IMP:S1.LAUNCH | IMP:S1.FLOOR_LEG | FINITE | window floor `[t_0,t_L] u [t_L,t_L+T*]` (B3 Thm F) |
| S2.JACOBI | LEAF | LEAF | FINITE | the Jacobi change map (no `sorry`) |
| S2.FLOOR_FINITE | DOM | LEAF | FINITE | the validated segment `[t_0,T]` (r21) |
| S2.FLOOR_TAIL | DOM | OPEN | **OPEN** | **`NB(d, S1)`** |
| S2.NEXT_LAUNCH | OPEN | OPEN | FINITE + ID | the crossing search; pair identity `ID` open |
| S2.MARGIN_EXIT | LEAF | LEAF | **OPEN** | **BR, `sup R_n < infinity`** |

* **LAUNCH_IN differs between readings.** Promise: implied by `S1.LAUNCH`; Total: implied by
  `S1.FLOOR_LEG` (Lemma U). Same row, different premise.
* **FLOOR_TAIL is open in both readings** in the sense that matters for T3: the certificate that must
  exist for every input is `NB(d, S1)`, a `Pi_1` statement, in both. The `t1` "DOM/OPEN" split is
  about the domain, not the certificate.
* **NEXT_LAUNCH is open in both readings** as the `t1` row (the pair identity is not proved); its
  existence half is a finite crossing search.

So the S2 half of the ledger has **one** open all-time row's worth of kind-B content: `S2.FLOOR_TAIL =
NB(d, S1)`, plus `S2.MARGIN_EXIT = BR`, plus the separate open row `ID`. The program records the six
rows as data and checks the open rows are exactly `{FLOOR_TAIL, MARGIN_EXIT}` plus `ID`.

## 7. The M1/S2 interface

The corrected M1 assembly (`r2-g2-m1-assembly-with-s2-interface` section 4) needs A1, A3', A4, A5' and
A6. A5' says the compact passage `C` (inbound crossing to the next outbound crossing, same pair) is
(i) defined on the admissible set, (ii) injective and continuous, (iii) reversible `rho C rho =
C^-1`, (iv) keeps the integral `L~` of A6. The S2 interface discharges it as follows.

| M1 needs | S2 supplies | Status |
| --- | --- | --- |
| next launch admitted | S2.NEXT_LAUNCH + S2.LAUNCH_IN (B3 Thm F) | FINITE, given r21 |
| pair identity at the launch | S2's `ID` row | **OPEN** (L4) |
| common margin | S2.MARGIN_EXIT = `BR` = `sup R_n < infinity` | **OPEN** (B4/B5) |
| A5'(i) defined | S2.NEXT_LAUNCH totality (crossing search) | FINITE, given r21 |
| A5'(ii) injective, continuous | the validated exit map (no pair/switch label enters F1-F4, B2/B5) | FINITE, given r21 |
| A5'(iii) reversible | `r2-g2-m1-reversibility-sign-cancellation` | read join |
| A5'(iv) keeps `L~` | needs **A6** (an exact second integral) | **OPEN** |

> **(S2-interface.)** `{S2.FLOOR_FINITE, S2.LAUNCH_IN, S2.NEXT_LAUNCH}` are finite facts given the
> validated return engine; the only all-time input is `S2.FLOOR_TAIL = NB(d, S1)`; the margin is
> `S2.MARGIN_EXIT = BR`, the same dichotomy; `ID` is a separate open row; A6 remains a separate open
> input.

No carried switch margin appears: `MARGIN_EXIT` reads the margin off the turn state
(`(2/21) c_min/R_n`, B5 section 5); `per_switch_loss_c` is retired as an input to D (B5 section 6).
This leaf only **states** the interface; it does not prove A6, `ID` or `BR`.

## 8. The S1 feed is internal to node S1 (J-INT)

The first attempt listed the S1 turn-margin feed `J-S1` as one of the assembly's open joins. It is
not an assembly join. The assembly consumes node S1's **output** — "the floor `>= d` for one exterior
excursion" — and whether S1 proves that floor via the turn margin `u*` or via a carried launch margin
is *internal to S1* (`b4-s2-tail-b4-finite-turn-margin-no-carry` sections 5-8; `J-S1` is its sorry,
not this leaf's). So `J-S1` does not gate the assembly. What the assembly needs from S1 is its
conclusion, named here as the sorry `S1_floor_for_one_excursion`. This is the sharpening of residual
**s2-tail-r61**: the carry is not needed for the S1 *launch margin* (it is fresh from the exit
state), and whether the S1 *drift leaves* are fed by `u*` is S1's own open join, off the assembly's
premise list.

## 9. The H interface

Stated exactly, so no outside-H theorem leans on H beyond its one job:

> **(H-interface.)** H supplies **one route to M1**: a uniform safe-prefix diameter bound
> `diam <= D_max` in the stated polar-band family, from which the turn margin
> `u_* = 104 B_min/(441 D_max) > 0` follows. H supplies **nothing** to S (the floor), T2 (finite
> validation) or T3 (coverage). Outside the polar band, and for equal inner masses, M1 itself is open.

S2(b) does **not** consume H: the kind-B certificate is `NB(d, S1)` and the margin is `BR`, both
H-free. This leaf states only the interface and assumes no H.

## 10. What is shown, what is not, and the residuals

**Shown by hand.** Prop 1 (the routing partition); Theorem A (the sequential routing is not a finite
method); Theorem B (promise-soundness is not enough, from t1 Lemma 4); Theorem C (the assembly is an
equivalence); Theorem D (the corrected assembly is total and sound, conditional). The ledger table,
the M1/S2 interface and the H interface are recordings, checked as data.

**By hand (joins).** J-ANSWER, J-FHALT, J-DEF, J-TRICH, J-T2, J-T1, J-NODE, J-INT, J-B5, J-B4, J-B3,
J-C4, J-r2g2.

**Not shown.**

* **s2-tail-r1** (parent D): the assembly is an equivalence (Theorem C), so it does not reduce D. Not
  closed; its content is T3 (c4) and, on the kind-B branch, `NB(d, S1)` (c5).
* **s2-tail-r2** (S2 node output): the routing into (a)/(b) is exhaustive; the content of (b) is
  `NB(d, S1)`, open.
* **s2-tail-r58** (r2-g2 assembly): the interface is stated in section 7; A6 and `BR` are open.
* **s2-tail-r59** (ledger S2 rows): recorded in section 6; `NB(d, S1)`, `BR`, `ID` are open.
* **s2-tail-r60** (D cross-node assembly): the corrected implication is Theorem D; every node premise
  is a named `sorry`, and by Theorem C the assembly cannot close D.
* **s2-tail-r61** (S1 turn-margin feed): reclassified as internal to node S1 (section 8, J-INT).

**Open, by name:** the three verifiers (T3, the hard core c4); `NB(d, S1)`; `Q_II` = `BR`; `ID`; A6;
C3\*; the pivot P. **Conditional, by name:** B3 Theorem F (J1-J9); C4 Theorems 1-2 (under C3\*); a7
and a1-a7, t1; r21.

No theorem is weakened, no bound widened, no case dropped, and no refuted route of `CORE-c5-s2tail.md`
section 3 is treated as closure. The first attempt's `status = reduced` is **corrected to refuted**:
the assembly is not a reduction.

## 11. Checks run

```sh
uv run totum three_bodies/leaves/b4-s2-tail-cross-node-assembly.totum.py
uv run totum --sorries three_bodies/leaves/b4-s2-tail-cross-node-assembly.totum.py
uv run ruff check three_bodies/leaves/b4-s2-tail-cross-node-assembly.totum.py
uv run ruff format --check three_bodies/leaves/b4-s2-tail-cross-node-assembly.totum.py
```

First command: `not finished (40 assertions, 23 theorems; resting 14 on sorry, 2 on assumptions)`, no
false step. The 14 on sorry are the 13 named `sorry` theorems below plus the assembly theorem that
waits on them; the 2 on assumptions are the routing theorem (a `given`) and the assembly.

Second command lists exactly these 13 named `sorry`s: `a1_radical_sign_independence_and_t1_sign_verifier`,
`F2_and_a7_finite_engine_convergence`, `f3_clearance_of_parabolic_orbits`, `S1_floor_for_one_excursion`,
`S2_floor_to_next_launch_and_the_all_time_tail`, `R_no_last_outward_leg`, `M0_confinement_bound`,
`M1_M2_common_margin`, `P_final_zero_speed_escape`, `O_unbounded_returns`, `T3_three_verifiers_exist`,
`is_kind_O_empty_in_case_II`, `C3_star_and_pivot_P`.

The 40 assertions are the exact arithmetic (`104/441 = 8/9 - 32/49`; `104/441 > 2/21 > 0`), the
routing sign pattern on a small grid with the infinities, the three finite models (Part 1: the
sequential routing is not total and fails exactly on `X0`, the dovetail is total and correct, the
domains are disjoint; Part 2: the promise dovetail answers `B` on the hit start, the cleared verifier
rejects it; Part 3: the induced verifiers are sound and complete and the dovetail returns a decision
method), and the ledger/interface data. No float enters any check; no float run is used. `ruff check`
and `ruff format --check` both pass. Not run (as instructed): `pytest`, `--sorries` on
`general_theorem.totum.py`, and the full tests. Nothing was committed; no other file was edited.
