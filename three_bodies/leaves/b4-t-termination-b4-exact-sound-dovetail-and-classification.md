# b4-t-termination-b4-exact-sound-dovetail-and-classification: the sound logical spine of T

Serves node **T** (T1, T2, T3) of [LEAF_B.md](../../LEAF_B.md), the integration residual IDs
**t-termination-r2, r10, r14, r16, r19, r27, r29, r30, r31** (B-NONH-AUDIT.md section 10). Kind:
integration of the exact-certificate language. Program:
[b4-t-termination-b4-exact-sound-dovetail-and-classification.chem.py](b4-t-termination-b4-exact-sound-dovetail-and-classification.chem.py)
(18 theorems: 11 checked, 1 rests on both sorry and assumptions, 6 are named sorry).

## Status

**reduced.** This leaf builds the sound logical spine: an exact certificate language, one total
checker whose acceptance implies both kind and all-time clearance, the dovetail, and the
equivalences between three `Sigma_1` kinds, coverage and one total decision method. The mechanical
substrate is proved (program T_a to T_h, no `sorry`). The classification, the P shape, the flow
computation, the real-state induction and the **coverage** (completeness) half are named `sorry`s
with owning leaves; they are **not** proved here. **T is not proved and not refuted.** The spine
closes no coverage case by itself, and the last three research lemmas of the task's positive route
(intrinsic orbit hulls, exact arithmetic over robust/boundary/parabolic/oscillatory inputs) are
**not** claimed to be reductions that already imply T3.

Proved here (hand; the program checks the finite models, no `sorry`):

* **T_a (S+ uniform).** Complete + cleared + sound on X ⟹ the dovetail decides X and no start
  off X is accepted. This is the uniform form of the T1 soundness condition.
* **T_b.** Soundness on X alone is **not** enough: a verifier sound on the promise still licenses
  an answer for a point off it. So `C(V)` is a real, separate obligation.
* **T_c.** Complete+sound ⟺ complete+exclusive ⟺ the dovetail decides X; a total decision method
  on X gives complete+sound accepted sets. (Three `Sigma_1` kinds / coverage / one method.)
* **T_d.** The dovetail halts iff some pair accepts; the returned pair is accepted at the least
  stage `max(j, |w|, t)`; the runtime is not a function of the witness length alone.
* **T_e.** A monotone threshold with a computable majorant has a decidable sound test, and over a
  finite grid "r.e. sound recogniser" ⟺ "computable majorant". The soundness side must be
  effective.
* **T_f.** The completeness side needs no modulus: a decidable `V` with a witness for every `x`
  in `K` has a computable witness function.
* **T_g.** Trip arithmetic: a least trip time covers all of time (`T_n >= n tau0`); the halving
  Zeno times leave the tail uncovered.
* **T_h.** The escape constants fit (tidal pull at `R >= 4a`, centrifugal absorption,
  `48/125 - 1/4 = 67/500`), reusing the checked algebra of `r2-g9-t3-escape-two-quantifier`.

Open, kept as named `sorry`s (each owned elsewhere): `chazy_trichotomy_on_X`,
`p_shape_two_quantifier_escape`, `flow_computable_on_X`, `the_real_state_trip_induction`,
`completeness_of_the_scheme_on_X`, `clearance_C_of_each_verifier`.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J3.** Chazy trichotomy `X = B ⊔ P ⊔ O`. Hypothesis here; proved (up to two textbook
  `sorry`s) in `r2-g9-t3-chazy-partition`.
* **J2/J5.** The two-quantifier escape shape of P, with `a = P0/e`, `b = 4a + 10 h2/M`. From
  `r2-g9-t3-escape-two-quantifier`, modulo its joins J1-J4.
* **J1.** `size(x,t)` is a computable real uniformly on X, so `size <= R` is `Pi_1` and
  `size > R` is `Sigma_1` rel X. From `r2-g9-t3-flow-computable` (six sorries).
* **J-T1.** `t3-necessary-semidecidability` Theorem 1, Corollary 2: a decision method on X exists
  iff B, P, O are each `Sigma_1` rel X. Read in full.
* **J-CR.** `r2-g9-t3-coverage-reduction` Theorems A, B, Propositions C, D: complete+sound iff
  complete+exclusive; soundness off X is free; a scheme gives one master dovetail. Read in full.
* **J-LEDGER.** `t1-hypothesis-ledger` Lemma U (NOHIT is the floor), Lemma 4 (`V_BAD`: `S(V)` too
  weak), and the definitions `S(V)`, `C(V)`, `S+(V)`. Read in full.
* **J-IND.** `t1-invariant-set-induction` Theorems A and B and the corrections D1-D4. Read in full.
* **J-T2C.** `t2-finite-checkability-of-witnesses` Theorem 6 (V is total with an explicit bound)
  and the box-and-variety dichotomy (Theorem 5). Read in full.
* **J-EFF.** `r2-g9-t3-effective-thresholds` Theorems 1, 2, 3 (soundness side effective;
  completeness side existence only). Status and sections 1 to 4 read.
* **J-REC.** Textbook recursion theory (`Sigma_1 = r.e.`, a set both r.e. and co-r.e. is
  decidable, `H` not decidable). Quoted from memory; no text opened.

| Source | Status |
| --- | --- |
| `r2-g9-t3-chazy-partition`, `-escape-two-quantifier`, `-coverage-reduction`, `-effective-thresholds`, `-flow-computable` | read |
| `t1-hypothesis-ledger`, `t1-invariant-set-induction`, `t2-dovetail-semidecision`, `t2-finite-checkability-of-witnesses`, `t3-necessary-semidecidability` | read |
| `LEAF_B.md` (T section), `ROUND2.md` (g9-t3), `B-NONH-AUDIT.md` (section 10), `CORE-c4-t3.md`, `leaves/README.md` | read |
| Chazy 1922, Alekseev 1976, Marchal-Saari 1976, Saari-Xia | **not read**, named only; nothing rests on them |
| Rogers, Sipser; Moore, Lohner, Neumaier; McGehee, Robinson, Baldoma-Fontich-Martin; Moeckel; Guardia-Martin-Paradela-Seara; Herman | **quoted, not read**; the dynamic inputs are named `sorry`s, not citations |

Nothing below rests on an unread source. No float run is used; the program is exact.

## 1. The certificate language, made exact

A start `x` is a tuple of rationals: masses, positions, velocities. `G = 1`, hit distance
`d > 0`. `size(x,t)` is the largest pair distance. The promise is

    X = { x : E < 0, NOHIT(d) for all t >= 0, no escape with positive limit speed },

and `D0` is the same set written as the domain of the soundness statement. By J3,
`X = B ⊔ P ⊔ O`.

A **certificate scheme** is three decidable relations `V_B, V_P, V_O` on (start, witness); its
accepted set for kind `K` is `A_K = { x : exists w, V_K(x,w) }`. Define

* **complete on X** for `K`: every `x` in `X` of kind `K` lies in `A_K`;
* **sound on X** for `K` (`S(V)`): `A_K ∩ X ⊆ K`;
* **cleared** for `K` (`C(V)`): `A_K ⊆ D0`, i.e. acceptance implies NOHIT and no positive-speed
  escape. Write `S+(V) = S(V) and C(V)`.

`S+(V)` is what T1 must supply (J-LEDGER, section 3): `S(V)` alone lets a sound verifier answer
for a start that hits (the `V_BAD` example). Section 4 states the exact form.

A verifier is **total** if it halts on every pair `(x, w)` with an explicit bound (J-T2C,
Theorem 6). A returned witness is checked in finitely many exact operations: rational
comparisons, interval products, polynomial identity checks, exact `LDL^T`, box inclusions.

## 2. Chazy partition and the detailed P shape

**The partition (J3).** For a collision-free orbit, `size` is continuous; `limsup size` and
`liminf size` are in `[0, inf]` with `liminf <= limsup`. The three cases — `limsup` finite (B),
`limsup` infinite and `liminf` finite (O), `liminf` infinite (P) — do not overlap and exhaust. So
`X = B ⊔ P ⊔ O` is logic on the function `size`; it uses no dynamics. The joins: J-A (`size` is
continuous, its limits are the class limits), J-B (a half line is connected, so a finite disjoint
closed cover has one member), J-C (Jacobi split `E = E_pair + h - c`), J-E (for three bodies the
only singularities are collisions, Painlevé). Proved in `r2-g9-t3-chazy-partition`, up to the two
textbook `sorry`s J-B and J-C. **Chazy's list is not used**; the two-class cover is a tautology.

**The P shape (J2/J5).** In P there are one fixed leaver `k` and one fixed bound pair `{i,j}`
with `r_ij <= a`, `R >= b` for all large `t`, where `a = P0/e` (`P0 = m1 m2 + m1 m3 + m2 m3`,
`0 < e <= |E|`) and `b = 4a + 10 h2/M`; the leaver's relative speed tends to `0` and
`E_pair -> E`. Conversely such a pair forces `size -> infinity`. The program checks the algebra
(T_h): the tidal pull `(R-a)/(R+a)^3 >= (48/125)/R^2` at `R >= 4a`, its monotonicity in the
offset, the centrifugal absorption `h2 <= (67/500) M R`, the split `48/125 - 1/4 = 67/500`, the
cover `some pair within a` and `two-pairs-within-a bound the size`, and `(x+y)^2 <= 2x^2 + 2y^2`.
The four joins J1 (Jacobi outer equation), J2 (conservation and splitting), J3 (closed cover;
concave positive function), J4 (flow computability) remain named `sorry`s. Proved (conditional)
in `r2-g9-t3-escape-two-quantifier`. **Marchal-Saari is not read**; the radial inequality is
derived directly. This is the `sorry` `p_shape_two_quantifier_escape` here.

The P shape is what makes P `Sigma_2` (J2) rather than `Pi_3`; that class is used only in
section 5's equivalence, not in the decision method.

## 3. The real-state trip induction, no-Zeno and final tail

The corrected induction (J-IND). `K` is a set of **real** launch states; `chi_K` is run **once**,
at the rational start `x0`; `Phi: K -> K` is a partial map (undefined on an infinite tail);
`tau: K -> (0, inf]`. Hypotheses: (a) `chi_K` decides the true set `K` at `x0`; (b) floor `>= d`
on each trip, and the next launch is `Phi(y)`; (b2) a least trip time `tau0 > 0`; (c) one margin
`u >= u0 > 0` and a nonincreasing diameter bound `D(u)` on `K`; (d) invariance `Phi(K) ⊆ K`.

**Theorem A (J-IND).** Under (a)-(d): the orbit of `x0` exists for all `t >= 0`, NOHIT holds for
all `t`, `size <= D(u0)` for all `t`, and either there is a final infinite trip in a bounded tail
or infinitely many trips each returning to `K`. Without (b2), the conclusions hold only on
`[0, T*)`, `T*` the supremum of launch times.

The program checks the two arithmetic facts (T_g): with `tau >= tau0`, `T_n >= n tau0`, so the
trips cover `[0, inf)`; and with `tau_n = 2^-n`, `sum = 2 - 2 h_n < 2`, so without (b2) the safe
trips can all lie in `[0, 2)` and say nothing about the tail. The four corrections D1-D4 of
J-IND are exactly: **D1** `Phi(x0)` need not be rational, and `chi_K` is not run on it; **D2**
(b2) is needed (the Zeno example); **D3** a final infinite tail makes `Phi` partial; **D4** the
O-case is excluded, not covered. This is the `sorry` `the_real_state_trip_induction` here. The
S, R, M leaves of LEAF_B.md supply (b), (b2), (c), (d); none is proved here.

## 4. One total checker: acceptance implies kind and clearance

The task asks for **one total checker whose acceptance implies both kind and all-time clearance**.
The exact content is `S+(V)` of section 1:

> for every rational `x` and witness `w`, if `V(x,w) = accept(k)` then `x in D0` (clearance)
> and `x` has kind `k` (soundness on the promise).

**Totality** is J-T2C Theorem 6: each `V` halts on every pair with an explicit operation bound,
so "accepted within `s` steps" is a decidable predicate and the dovetail only enumerates strings
by length.

**Why `C(V)` is needed.** The program's T_b is the finite shadow of J-LEDGER Lemma 4: over
`X = {0,1}` with kind `0 -> B`, `1 -> P`, put `A_B = {0, h}` with `h = 2` not in `X`. This is
complete and sound on `X` but not cleared, and the dovetail returns `B` on `h`, a point off the
promise. So `S(V)` does not license an answer off the promise; `C(V)` is a genuine separate
obligation. The program's T_a shows the positive direction: complete + cleared + sound ⟹ the
dovetail decides `X` and no start off `X` is accepted.

`C(V)` is mostly NOHIT (J-LEDGER, Remark after Lemma 4): if `V` proves NOHIT and kind `k` from
it, no positive-speed escape follows, so `C(V)` reduces to "accept implies NOHIT" once `S` holds
on `{E<0, NOHIT}`. Realising `C` for each verifier is the open input
`clearance_C_of_each_verifier` here (J-LEDGER class C).

## 5. Dovetail, exclusion, and the equivalence

**The dovetail (T2).** Fix `n` verifiers `V_1..V_n`, each tied to an answer. `D(x)`: for
`s = 1, 2, ...`, for `j <= min(n,s)`, for each witness `w` with `|w| <= s` in shortlex, run
`V_j(x,w)` for `s` steps; return the first acceptance. The program's T_d checks over all 4096
acceptance tables of a fixed small shape:

1. `D(x)` halts iff some pair accepts (halting iff acceptance);
2. the returned pair is accepted, at the least stage `c(j,w) = max(j, |w|, t_j(x,w))`;
3. the runtime is **not** a function of the witness length alone: the empty witness halts at
   stage 1 in one table and stage 3 in another.

Item 3 is the correction of `t2-dovetail-semidecision`: the halting stage depends on the
acceptance time `t` and the verifier index `j`, not only on `|w|`. The general statement is the
hand proof of `t2-dovetail-semidecision`; the program exhausts only the schedule arithmetic. The
task's "witness size and running time" is therefore the triple `(c(x), n, enumeration cost)`,
a computable function of it (J-T2C Theorem 6 supplies the totality that removes the fuel counter).

**Exclusion.** The program's T_c checks, over every promise `X`, labelling and accepted-set
triple, that complete+sound ⟺ complete+exclusive (J-CR Propositions C, D). So once completeness
is in hand, soundness on `X` is the check that a B-certificate and a P-certificate cannot both
hold on `X` — a statement about two finite proofs, not the whole orbit. **"at most one kind
accepts `x` on `X`" is exactly pairwise exclusion.**

**The equivalence.** The program's T_c also checks the finite shadow of: complete+sound ⟺ the
dovetail decides `X` ⟺ (a total decision method on `X` exists) and (a decision method gives
complete+sound sets). By J-T1 Theorem 1 and J-CR Theorem A, over the promise these are the same
statement:

    T3  <=>  one total decision method g: X -> {B,P,O}  <=>  B, P, O each Sigma_1 rel X
        <=>  complete+sound scheme  <=>  complete+exclusive scheme.

This is the recursion-theoretic spine. It is proved in J-T1 and J-CR (read); the program checks
its finite model. It discharges T2's dependence on T3 and T3's dependence on T2: the dovetail is
total on `X` iff coverage holds (section 6).

## 6. Computable soundness thresholds vs existential completeness

The task's "separate computable soundness thresholds from merely existential completeness data"
is exactly J-EFF Theorems 1 to 3.

* **Soundness side.** A threshold `delta*` is part of the code of `V`. If `V` tests
  `delta >= rho(d)` for a partial computable `rho` with `rho(d) >= delta*(d)`, the test is
  decidable and, by monotonicity of the conclusion `W(d, delta)` in `delta`, sound (J-EFF
  Theorem 1). If no computable majorant exists on the data set `Y`, then no verifier certifies
  the conclusion for every `d` in `Y`. So the soundness side **must** be effective.
* **Completeness side.** Nothing beyond existence. A decidable `V` with a witness for every `x`
  in `K` yields a computable witness function by first-witness search (J-EFF Theorem 3); a
  computable modulus is a separate statement (a time bound), not part of `Sigma_1` membership.

The program checks the finite shadow: T_e (monotone threshold; "r.e. sound recogniser" ⟺
"computable majorant" over a finite grid) and T_f (the first-witness search exists). The general
statements are the hand proofs of J-EFF. The label carried by a threshold in this repo is
**PI** (proof-ineffective), not "no": PI rows are open, not refuted (J-EFF Status item 1).

## 7. Assembly, and what blocks T

The spine is `T1 and T2 and T3 ⟹ T`, where:

| Component | Supplies | Where proved | Status here |
| --- | --- | --- | --- |
| T1 | `S+(V)` for each verifier: sound on X and cleared | T_a, T_b (T1); `clearance_C_of_each_verifier` | mechanical part proved; C open |
| T2 | the dovetail is a total checker; halting iff acceptance | T_d; `t2-dovetail-semidecision`; J-T2C Thm 6 | proved (schedule) |
| T3 | coverage: every `x` in `X` has an accepted witness for its kind | `completeness_of_the_scheme_on_X` | **open** |

The program's `T_spine_assembly` calls T_a to T_h and the six named `sorry`s. It is a reduction,
not a proof of T. **The spine closes no coverage case**: `D(x)` halts on `x` only if a
certificate exists, and existence is T3. On an `x` with no certificate the dovetail runs for
ever and cannot say so. This is the honest boundary recorded in `CORE-c4-t3.md` and
`r2-g9-t3-coverage-reduction`.

The task warns that the last three lemmas of the positive route (intrinsic invariant orbit hulls;
exact arithmetic on rational inputs covering robust, boundary, parabolic and oscillatory cases)
are research-level and must not be reported as reductions that already imply T3. They are **not**
claimed here: this leaf proves only the mechanical substrate and the equivalences, and keeps
coverage open. A complete certificate language is **not** built.

## 8. Open statements collected (all named `sorry` / read joins)

1. `chazy_trichotomy_on_X` (J3): `r2-g9-t3-chazy-partition`, two textbook `sorry`s (J-B, J-C).
2. `p_shape_two_quantifier_escape` (J2/J5): `r2-g9-t3-escape-two-quantifier`, joins J1-J4.
3. `flow_computable_on_X` (J1): `r2-g9-t3-flow-computable`, six `sorry`s.
4. `the_real_state_trip_induction` (A3): `t1-invariant-set-induction` Theorems A/B; needs S, R, M.
5. `completeness_of_the_scheme_on_X` (T3 coverage): **open**, the research core (`CORE-c4-t3.md`).
6. `clearance_C_of_each_verifier` (T1 class C): `t1-hypothesis-ledger`, open input.
7. Read joins not checked by any program: J-REC (recursion theory), J-CR, J-T1, J-LEDGER,
   J-IND, J-T2C, J-EFF (each read, quoted here).

Inherited and kept open, not re-derived: the two Chazy textbook `sorry`s, the six flow `sorry`s,
the four escape joins, Q_P/Q_T and L5' of `t2-finite-checkability`, and the coverage statements
A1, PB, `O_3b`, `H0(M_c)`.

## 9. What the program checks, exactly

    uv run chemlean three_bodies/leaves/b4-t-termination-b4-exact-sound-dovetail-and-classification.chem.py
    uv run chemlean --sorries three_bodies/leaves/b4-t-termination-b4-exact-sound-dovetail-and-classification.chem.py

`chemlean`: `not finished (18 theorems; resting 7 on sorry, 4 on assumptions)`. No theorem is
false. `--sorries` lists the six named gaps of section 8 (plus `T_spine_assembly`, which uses
them). The 11 `sorry`-free theorems are T_a, T_b, T_c, T_d, T_e, T_f, T_g (two), T_h (three).
`ruff check` and `ruff format --check` pass on the program. The program proves no three-body
dynamical fact; it verifies the finite combinatorial core of the certificate language, the
dovetail schedule, the threshold separation and the trip arithmetic.

## 10. Verdict

**reduced.** The sound logical spine is assembled and its mechanical substrate is proved: `S+`
uniform (T_a, T_b), the dovetail (T_d), pairwise exclusion and the three-`Sigma_1`/coverage/
decision-method equivalence (T_c), the threshold separation (T_e, T_f), the trip arithmetic
(T_g), and the escape constants (T_h). The classification, the P shape, the flow, the real-state
induction and coverage remain named `sorry`s with owning leaves. **T is undecided in both
directions.** The spine prevents a vacuous promise verifier (T_b) and a malformed dovetail
(T_d) from being mistaken for T, and it separates computable soundness thresholds from merely
existential completeness data (T_e, T_f); it does not decide T3, and its last three research
lemmas are not claimed.
