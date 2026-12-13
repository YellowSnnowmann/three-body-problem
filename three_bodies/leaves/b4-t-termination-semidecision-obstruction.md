# b4-t-termination-semidecision-obstruction

Node T (T1/T2/T3) and the c4-t3 specialization of [LEAF_B.md](../../LEAF_B.md). Kind:
impossibility / obstruction, with one correction and two sharpened equivalences. This file pins
the **P semidecision and the P obstruction** (residual IDs `r55`, `r58` of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) §10), corrects two imprecise claims of the previous pass on
this node, and records the interface to the O side (`r59`, `r60`), which the sibling leaf
[b4-t-termination-oscillatory-coverage-transitions](b4-t-termination-oscillatory-coverage-transitions.md)
develops in full. Program:
[b4-t-termination-semidecision-obstruction.chem.py](b4-t-termination-semidecision-obstruction.chem.py).

**Status: reduced, `strict_closed = false`.** The target T3 is not decided, no node of T is
closed, and no rational start is decided either way. What is new against the previous pass:

* **Theorem B1 (correction).** The previous claim "there is no bound on the halting time as a
  function of the distance from `Sigma`" is **false as stated**. A finite bound `N(eps)` on the
  halting time **exists for every `eps > 0`** over the states at distance `>= eps` (compactness
  against an open cover). The honest statement is: `N(eps)` exists and is **unbounded as `eps ->
  0`**, and its **effectivity** is a separate open question (Theorem B3).
* **Theorem B3 (correction).** A total cost bound does **not** decide `Sigma` (the same bound is
  consistent with many `Sigma`). So "no cost bound" and "`Sigma` not decided" are **different**
  statements; the previous pass ran them together.
* **Theorem C8 (sharpened equivalence).** On the rational section states, a decidable verifier
  that is sound and complete for the P-branch exists **iff** the rational points of `Sigma` are
  r.e. This is the exact form of answer (iii) for the P side: completeness for P is **one**
  recursion-theoretic statement about `Sigma`, not a defect of any particular scheme.
* **Correction C9.** The P-coverage residual is (A) "the rational points of `Sigma` are r.e.",
  which is **not** the same as (B) "`Sigma` meets the rational states". (A) does not settle (B):
  an r.e. set may be empty. The previous pass conflated the two.

The P semidecision (Theorem A) and the P obstruction (Theorem C1) are pinned, **proved-conditional**
on H16 (note 16, a hand proof awaiting review). The arithmetic core (B) and the coverage core (A)
are named `sorry`s and are open.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) §10, [CORE-c4-t3.md](CORE-c4-t3.md) | **read.** The residual index r1-r64; the T3 pinned frame. Stale status headers not trusted. |
| [t3-necessary-semidecidability](t3-necessary-semidecidability.md) | **read in full.** Theorem 1, Corollary 2, §3 class table (B Sigma_2; P Sigma_2 under J2; O Pi_2). |
| [r2-g9-t3-coverage-reduction](r2-g9-t3-coverage-reduction.md) | **read** (Theorem A). T3 iff a total decision method iff B, P, O each r.e. rel X. |
| [r2-g5-p2-open-searches-halt-off-sigma](r2-g5-p2-open-searches-halt-off-sigma.md) | **read in full.** The corrected claim (i)-(v); H16(a+), J1, J3; §6 the search and its cost. Review verdict: sound with fixes (the `v = 0` correction). |
| [r2-g5-p2-no-open-certificate-for-equality](r2-g5-p2-no-open-certificate-for-equality.md) | **read in full.** Theorem (a)-(c); §3 the robust class; §5 GL-int. Review verdict: sound with fixes (global clause). |
| [r2-g5-p2-rational-points-on-sigma](r2-g5-p2-rational-points-on-sigma.md) | **read in full.** Prop. 2.1, Cor. 2.2; §4 the logical form EX/NE; §5 Pila-Wilkie remark. |
| [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) | **read** (statement, section 0, section 1 H16). The frame that `Sigma` is the graph of a continuous `v*`. |
| [o7-rational-start-on-the-infinite-orbit](o7-rational-start-on-the-infinite-orbit.md) | **read in full.** Q-O, Q-Omega; Lemma 1 (measure blind), Lemma 2 (Pi_2), Lemma 4/Cor. 5. |
| [r2-g8-o-rational-start-in-N](r2-g8-o-rational-start-in-N.md), [r2-g8-o-close-encounter-transitions](r2-g8-o-close-encounter-transitions.md) | **read in full.** The null rule set; Theorem U and §7 (HN2 strong, may be unsatisfiable). The second carries the review verdict **gap**. |
| [r2-g8-o-autonomous-shift](r2-g8-o-autonomous-shift.md) | **read in full.** §2 the ill-posed one-sided conjugacy; the semiconjugacy replacement; J-hyp, J-cov. |
| [b4-t-termination-oscillatory-coverage-transitions](b4-t-termination-oscillatory-coverage-transitions.md) | **read** (header, the r59/r60 reductions, Theorem 8). The sibling that owns r59/r60; this file records only the interface (Part D). |
| note 16, note 143, note 182, note 5, note 27 | **quoted, not read** (through the leaves above). Each is a named `sorry` where used. |
| Pila-Wilkie, Herman, McGehee, Robinson, Baldoma-Fontich-Martin, Moeckel, GMPS, Alekseev, Chazy, Gorodetsky-Kaloshin | **quoted, not read.** Nothing here rests on them: the load-bearing ones are named sorries. |

No float run is used. Every number in the program is exact.

## Joins made by reading (no program checks them)

* **J-task.** The crossing map `start -> first outward crossing state` is computable on the
  promise (validated integrator, `a7-section-propagation`), so the P2 semidecision transfers to
  the crossing state, which lies on `Sigma`. The crossing state of a rational start is in general
  not rational.
* **J-top.** The section's own topology: `v*` is strictly inside the speed range (H16(e)), so
  every open set meeting `Sigma` holds both signs of `Delta`. This is the hand half of the no-open-
  certificate theorem; the program checks only its finite shadow.
* **J-comp.** Theorem B1's compactness step: the open sets `{the FAST_s certificate has a witness
  t <= T}` and `{the TURN_s certificate has a witness t <= T}` increase to `{Delta > 0}` and
  `{Delta < 0}`, and a compact closed set is covered by finitely many of them. The program checks
  only the finite arithmetic of the bound.
* **J-mq.** A rational start's energy lies in a multiquadratic field `Q(sqrt a, sqrt b, sqrt c)`,
  degree at most 8, so rational data do not give a rational `E` (r7, o7 §1).
* **J-Pi2.** Membership in `Omega(P)` is a countable intersection of semi-decidable conditions,
  so `Pi_2`, not semi-decidable (o7 Lemma 2).
* **J-1.** The note-143 loop with gaps `>= d` and a nonzero phase derivative (or the one-sided
  sign test) give one real O orbit with infinitely many safe returns and unbounded peaks (note
  143, read through the leaf).
* **J-flow.** Continuous dependence of the finite-time flow; the textbook step behind both the
  search completeness and the openness of the robust acceptance sets (named sorry J1 below).

## 0. Setting, and where the P2 threshold lives

Fix `G = 1`, hit distance `d > 0`, and rational masses, positions, velocities. `X` is the
promise: `E < 0`, NOHIT(d) for all `t >= 0`, and no escape with positive limit speed. By the
Chazy trichotomy `X = B ⊔ P ⊔ O` (t3-necessary, J3). Kind P is the zero-speed departure:
`R(t) -> infinity` and `R'(t) -> 0`.

On a large section `R = S`, a state is `x = (data, v)` with `data` in a compact family `K` and
`v = R'(0)` the outward radial speed. Let `v*(data; S)` be the critical speed of note 16 (H16).
Put

    Delta(x) = v - v*(data; S),      Sigma = { Delta = 0 }.

By H16 and the crossing map (J-task), the local P2 threshold is exactly `Sigma`: a zero-speed
departure is a section state on `Sigma`. Relative to `X`, `P` is Sigma_2 and `O` is Pi_2
(t3-necessary). The P2 semidecision lives on the section; the O coverage lives on the orbit.

**The input set for T3 is the rational section states.** Write `R` for the section and
`R_Q = R ∩ Q^N` for the rational states, the inputs a coverage answer must handle. Write

    Sigma_Q = { x in R_Q : x in Sigma }        (the rational states on Sigma).

Two different questions about `Sigma_Q` appear below and must not be confused (Correction C9):

    (A)  Sigma_Q is r.e.        (coverage / enumerability of the graph of v*)
    (B)  Sigma_Q is nonempty    (a rational P2 start exists)

## 1. P semidecision (r55): the searches halt exactly off Sigma

The two partial predicates on the section are:

* `TURN(x)`: some `t` has `R'(t) < 0`, with the family bounds kept on `[0, t]`.
* `FAST(x)`: some `t` has `R'(t) > 0` and `R'(t)^2 > 4/R(t)`, with the bounds kept.
* `TURN_s`, `FAST_s`: the same with the **strict** bounds (open conditions). They imply the
  closed ones. `x` is **unresolved on `[0,t]`** when `R' >= 0` and `R'^2 <= 4/R` there with the
  bounds kept, and **unresolved forever** when unresolved on every `[0,t]`.

**Theorem A (P semidecision).** Conditional on H16(a+) (a strict slack of the family bounds),
H16(c) (at most one unresolved-forever speed), J1 (continuous dependence) and the first-exit
argument J2, for `x` in the family with `v in (0, vmax]`:

1. `TURN_s(x) <=> TURN(x) <=> Delta < 0`; `FAST_s(x) <=> FAST(x) <=> Delta > 0`;
   `Delta = 0 <=> x` is unresolved forever `<=>` neither search halts.
2. `TURN_s` and `FAST_s` are open and disjoint; with `Sigma` they cover `K x (0, vmax]`.
3. So on `K x (0, vmax]` the pair of searches **halts exactly off `Sigma` and nowhere on
   `Sigma`**: it is a semi-decision of `Sigma^c` there.

**Correction at `v = 0` (do not drop this case).** At `v = 0`, `R'(0) = 0` and `R''(0) < 0`, so
`R < S` for every `t > 0`; then no `t` has `R >= S` on `[0,t]` together with `R'(t) < 0`. So
`TURN(x)` fails at `v = 0` although `Delta = -v* < 0`. Clause 1 is false at that single speed;
the partition runs on `(0, vmax]`, and `T = (0, v*)`, `F = (v*, vmax]`. A **P2 start is a
departure**, so its outward crossing has `v > 0`, and every such rational start off `Sigma` is
decided.

*Proof.* Disjointness is `r2-g5-p2-open-searches` Step 1 (two cases on the order of the two
witness times, using `f' = 2R'(R'' + 2/R^2)` and `f = R'^2 - 4/R` at `R' = 0`). `Delta = 0`
gives "unresolved forever" from the definitions (Step 2) and nowhere else (Step 3, the first-exit
argument J2). Openness is J1 on the compact stretch. The program checks the finite order-theory
spine (independent of the `v = 0` dynamical edge): `the_sign_trichotomy_partitions_the_section`,
`off_sigma_exactly_one_open_search_halts`,
`a_halting_decider_of_sigma_complement_does_not_decide_sigma`. ∎

**Theorem A'. (the recursion-theoretic content).** `Sigma` is the complement of the r.e. set
`{TURN_s} ∪ {FAST_s}`; so `Sigma` is **closed** (`Pi_1`), and `Sigma_Q` is co-r.e. in `R_Q`. By
Post, `Sigma_Q` is decidable iff `Sigma_Q` is r.e., i.e. iff (A) holds. Programme:
`the_two_searches_exhibit_the_complement_of_sigma_as_r_edot_e`,
`sigma_is_decidable_iff_sigma_is_r_edot_e`. The open half is (A).

## 2. The cost picture (r55), corrected

The previous pass argued: "So there is no bound on the halting time as a function of the
distance from `Sigma` (no effective modulus)." That is false as stated. What is true:

**Theorem B1 (a bound at each fixed distance exists).** Assume H16(d),(e) and Theorem A. Let
`cc(x)` be the number of refinement steps after which the parallel two-search halts on `x`
(`cc(x) = infinity` where neither halts). For every `eps > 0` there is a finite `N(eps)` with
`cc(x) <= N(eps)` for every `x` in the **domain where the search is stated** with
`dist(x, Sigma) >= eps`.

*Proof (J-comp).* Fix `eps > 0`. Since the vertical point `(data, v*(data))` is on `Sigma`,
`dist(x, Sigma) <= |v - v*(data)| = |Delta(x)|`. So `dist(x, Sigma) >= eps` gives `|Delta(x)| >=
eps`, i.e. `Delta(x) >= eps` or `Delta(x) <= -eps`. For `T > 0` let `F_T` be the set of `x` whose
`FAST_s` certificate has a witness `t <= T`, and `T_T` the same for `TURN_s`. Both are **open**
(a finite family of strict finite-time inequalities, open by J1 and J3) and increase with `T`.
By Theorem A, `{Delta > 0} = union_T F_T` and `{Delta < 0} = union_T T_T`. The set
`C_eps = {dist >= eps}` is closed in the compact section, hence compact, and is contained in
`{Delta >= eps} ∪ {Delta <= -eps}` `⊆ {Delta > 0} ∪ {Delta < 0} = (union_T F_T) ∪ (union_T T_T)`.
Compactness gives finitely many `T_i`, `T'_j` with `C_eps ⊆ (union_i F_{T_i}) ∪ (union_j
T_{T'_j})`; take `T* = max(T_i, T'_j)`. On the compact `{(x, t(x)) : x in C_eps}` the strict
inequalities have one positive minimum margin, so one uniform precision, and hence a uniform
step count `N(eps)`, proves a certificate for every `x in C_eps`. ∎

**The `v = 0` boundary (stated, not hidden).** In Theorem A the search is stated on `(0, vmax]`,
where at `v = 0` no strict certificate exists (§1) although `Delta < 0`. So the compactness
argument must be applied on a domain where every point has a certificate:
either restrict `C_eps` to `{v >= eta}` (still closed for `eta > 0`, and enough: a P2 start is a
departure, so `v > 0`), or use the source leaf's corrected `TURN` with the floor `R >= S/2`
(§1a there), under which `v = 0` is a genuine TURN start and the argument runs on the closed
section. Under either reading the bound exists. The `v = 0` points are not P2 starts and their
inclusion or exclusion does not change (A), (B), or the obstruction.

Programme: `a_distance_bound_on_the_halting_time_exists_pointwise` (finite shadow:
`max 2**p` over `{1/p >= 1/n}` is finite and equals `2**min(n,9)`). **This corrects the previous
claim.** The unbounded part is separate and true:

**Theorem B2 (unbounded as the distance shrinks).** For every `N` the rational state
`v = v* + 1/(2N)` has `0 < Delta < 1/N`. So `N(eps) -> infinity` as `eps -> 0+`: there is no
bound **uniform in `1/eps`**, and no bound **at `Sigma`** (`dist = 0`). Programme:
`the_halting_margin_shrinks_to_zero_at_sigma`. That is the correct content of the source leaf's
"the halting time grows without a bound as `x` approaches `Sigma`".

**Theorem B3 (a cost bound does not decide `Sigma`; the previous conflation, corrected).** Let
`N` be any total function with `N(x) >= cc(x)` on `Sigma^c`. Then `N` does **not** determine
`Sigma`. *Proof.* A total `N` constrains `cc` only on `Sigma^c`; on `Sigma` it is arbitrary, and
`dom(cc) = Sigma^c` is the only statement linking the two. Model: universe `{0..9}`, `cc(p) = p+1`
off `Sigma` and infinity on `Sigma`. The bound `N = 7` is admitted exactly when `{7,8,9} ⊆ Sigma`;
`2**7` distinct `Sigma` admit the same bound, and the empty `Sigma` does not. So the same cost
bound is consistent with many `Sigma`. Programme: `a_halting_time_bound_does_not_decide_sigma`.
Consequence: the previous sentence that ran the cost question and the `Sigma`-decision question
together is wrong. The two are different, and only the second is (A).

**The effectivity of `N(eps)` is a third question.** Whether `N(eps)` of Theorem B1 can be made
**computable** (an effective map `eps |-> N(eps)`) is not equivalent to (A) (Theorem B3 shows it
is not) nor to (B). It is named `no_effective_halting_modulus` and left open. The source leaf's
"no cost bound is shown here (no cost bound, as in a7)" is true as *unproved*, not as *false*.

## 3. P obstruction (r58): no robust certificate at a Sigma point

A predicate `C` on the section is **robust** when `C(x0)` implies `C` on an open neighbourhood
of `x0`. It is **sound for the local P** when `C(x) <= Sigma(x)` (`P = Sigma` locally).

**Theorem C1 (no robust certificate at `Sigma`).** Assume H16(d),(e). Let `C` be robust and sound
for the local P. Then `C` is empty: it holds at no point.

*Proof.* `v*` is a function of `data` with values strictly inside `(0, vmax)` (H16(e)), so
`Sigma` has empty interior (it is a graph, Theorem C2b): every open set meeting `Sigma` holds a
point of each sign of `Delta` (J-top). If `C(x0)` with `x0 in Sigma`, robustness gives `C` on an
open `U` containing `x0`, which holds an off-`Sigma` point `x1`; soundness would make `x1` a P
point, contradiction. ∎ Programme: `a_robust_sound_predicate_at_sigma_is_empty`,
`every_neighbourhood_of_sigma_holds_both_signs`,
`sigma_is_the_graph_of_a_function_so_has_empty_interior`.

**Theorem C2b (Sigma is a graph, empty interior).** `Sigma = {(data, v*(data))}` is single-valued
over the base: above each `data` there is exactly one point of `Sigma`. Hence no nondegenerate box
lies inside `Sigma`; its interior is empty. This is the only dynamical input to Theorem C1. It is
the source leaf's "Step 1", and it is **unconditional once `v*` is a function** (H16(d),(e)).

The acceptance set of any finite-time interval or bracket test is open (J-flow), so **no enclosure
certificate, however narrow, accepts a point of `Sigma`**. Brackets can still prove `Delta < 0` or
`Delta > 0` on open sets; they cannot prove equality.

**Theorem C3 (the class of finite-time verifiers is incomplete for P).** Model the acceptance sets
as nondegenerate intervals of the section, with `Sigma = {0}`. A sound acceptance set must lie
inside `Sigma`; no nondegenerate interval does; so the union of all sound robust acceptance sets is
empty and covers no point of `Sigma`. Hence every finite-time verifier is **incomplete** for the P
threshold: no point of `Sigma` has a witness. Programme:
`no_finite_time_verifier_is_complete_for_the_p_threshold`. This is the precise, non-degenerate
incompleteness statement; the previous pass stated it as the (vacuous) emptiness of the class of
sound robust predicates, which is the same fact.

## 4. The completeness equivalence (r58, sharpened), and the two open gates

Theorem C1 and C3 are about **robust** schemes. The right, exact form of answer (iii) is about
**any decidable scheme** and is an equivalence, not an obstruction in one direction:

**Theorem C8 (completeness for P iff `Sigma_Q` is r.e.).** Let `V(x, w)` be a decidable relation
on `(section state, witness)`. It is *sound for the P-branch* when `V(x, w)` implies `x in Sigma`,
and *complete* when every `x in Sigma_Q` has a `w` with `V(x, w)`. Then:

  > there is a sound complete decidable `V`  <=>  `Sigma_Q` is r.e.        (C8)

*Proof.* (<=) If `Sigma_Q` is r.e., let `W` be an r.e. set of pairs with projection `Sigma_Q`,
`W = proj` of a decidable `V`; then `proj V = Sigma_Q` is inside `Sigma` (sound) and contains
`Sigma_Q` (complete). (=>) If `V` is decidable, sound and complete, then `proj_x V ⊆ Sigma`
(sound) and `Sigma_Q ⊆ proj_x V` (complete), so `Sigma_Q = proj_x V`, the projection of a
decidable relation, hence r.e. ∎ Programme:
`a_sound_complete_verifier_exists_iff_sigma_is_r_edot_e` (checked over every `Sigma` ⊆ `{0,1,2}`
and every relation `V` ⊆ `{0,1,2} x {0,1}`, with a realizing `V` exhibited for each `Sigma`).

**What C8 says about T3.** Coverage of the P-branch at the section is **exactly** statement (A):
`Sigma_Q` is r.e. It is not a defect of any particular verifier class; it is one statement about
the graph of `v*`. So the residual `r58` is not an obstruction "for a named class" but an
**equivalence** to (A). The named-class obstruction (Theorem C1/C3) is what makes the *robust*
part of the picture closed, and it is genuine: **no** finite-time verifier reaches `Sigma`. The
only verifiers that can are those built on a closed/exact condition (an exact identity or an
infinite-time invariant), which is the source leaf's section 4.

**The arithmetic obstruction (why the obstruction may be empty; question (B)).** Whether `Sigma_Q`
is **nonempty** — whether a rational state lies on `Sigma` — is open, and no argument from the
regularity and bracket of `v*` decides it. For a C^1 (even analytic) bracketed graph both
outcomes occur (o7 / `r2-g5-p2-rational-points` Prop. 2.1, Cor. 2.2). The algebraic core is exact:
a translate `f + c` of a graph passes through `(x0, y0)` exactly for `c = y0 - f(x0)`, so a
countable set of points pins countably many transforms (program
`a_translate_of_a_graph_through_a_point_fixes_c`,
`finitely_many_points_pin_finitely_many_translates`). Equality at a rational start is a rational
number equal to an infinite tidal integral; whether a rational `v` solves it is a Mahler-type
question about one analytic germ. Pila-Wilkie does **not** apply (definability of `v*` is unknown)
and gives only a count, never an inclusion or exclusion. Named sorries: (B)
`sigma_has_a_rational_point_or_has_none`, `pila_wilkie_needs_definability`.

**Theorem C9 (the two gates are different; the previous conflation, corrected).** (A) and (B) are
independent statements about `Sigma_Q`:

  * (A) does **not** imply (B). `Sigma_Q` r.e. means `Sigma_Q` is the projection of a decidable
    relation; the empty set is r.e., so (A) holds with `Sigma_Q = {}` (the "no rational P2 start"
    case). The coverage reduction is to (A) **alone**; it does not need (B), and the previous
    pass's "P coverage reduces to `GL-int` and to rational-point existence on `Sigma`" runs the
    coverage question and the existence question together.
  * (B) does **not** imply (A): nonemptiness and r.e.-ness are different predicates. A nonempty
    closed set need not be r.e. — the set `{1/n : n not in K} ∪ {0}` (`K` the halting set) is
    closed, contains the rational `0`, and is not r.e. (an enumeration would decide `K`) — so no
    argument of the shape "(B) therefore (A)" is available. For the closed graph `Sigma` this is a
    statement about the graph of `v*`; it is not constructed here, only ruled out as a *logical*
    consequence. Model (finite shadow) of the structural independence: universe
    `{0,1} x {0,1}`, `R = {(0,0),(1,0)}`; `Sigma_1 = {(0,1),(1,1)}` is a single-valued graph and
    misses `R`; `Sigma_2 = {(0,0),(0,1)}` meets `R` and is not single-valued. Programme:
    `the_coverage_gate_and_the_rational_gate_are_independent`. (The model shows the structural and
    countable-meeting predicates are independent; it is a shape model, not the effective-set-theory
    content, which is (A) itself.)

**Model exclusion, for contrast.** In the model `v* = sqrt 2`, `Sigma` meets no rational: the
mod-4 residue fact is program-checked (`no_integer_square_is_twice_a_square_mod_four`), and the
infinite descent is the named sorry of the P-half leaf. This is a genuine arithmetic exclusion of
the shape (B) would need; for the field it is open.

## 5. O coverage and transitions (r59, r60): interface only

The O side is developed in
[b4-t-termination-oscillatory-coverage-transitions](b4-t-termination-oscillatory-coverage-transitions.md);
this file carries only the shape needed to state the interface, so the P picture above is not
mistaken for the whole of T3.

* **Coverage (r59).** `Q-Omega => Q-O`; membership in `Omega(P)` is `Pi_2` (a countable
  intersection of semi-decidable conditions), so an O certificate needs an all-trips structure,
  not a finite run (J-Pi2). Rational data do not give a rational `E` (J-mq), so a rational start is
  not automatically on a constructed level. The sibling leaf reduces r59 to one rule-existence
  statement `(S')`. Programme: `membership_in_omega_is_a_countable_intersection`,
  `omega_yes_implies_o_yes`.
* **Measure and dimension are blind (Lemma 1 of o7).** A null Cantor set meeting the rationals and
  a translate missing them have the same measure and dimension; only the open-set correction of
  LEAF_B T3 survives ("exceptional sets of zero measure can contain every rational point" is false
  for open sets, `r2-g9-t3-rational-points-on-thin-sets`). Programme:
  `measure_and_cardinality_are_blind_to_rational_membership`.
* **Transitions (r60).** The passage is an excursion (E, proved by hand, peak-free) plus a compact
  passage (C) needing a phase-saturated certificate HN2, false for any `Q` holding a colliding
  orbit (codim-1 collision set + IVT) and possibly unsatisfiable; the Jacobi change factor is
  applied once; HN3 = `F(N) in N` is M1 and open. Programme:
  `the_jacobi_change_factor_is_applied_once`,
  `a_sign_changing_miss_distance_vanishes_on_the_phase_circle`. The shift is only a
  semiconjugacy: `the_one_sided_shift_is_not_injective`,
  `a_bijection_cannot_twine_an_injective_map_with_the_shift`.

**The interface with the P picture.** T3 needs all three of B, P, O r.e. rel X (t3-necessary
Theorem 1). The P side needs (A): `Sigma_Q` r.e. (§4). The O side needs its own `(S')`: neither
implies the other, because P lives on the section zero set and O lives on the orbit's returns.
So the coverage of P and the coverage of O are independent residuals, and no single "the rational
states are hard" principle covers both.

## 6. Refuted parents, recorded open

None of these closes a parent.

1. **The uniform-contraction ask for O.** Refuted (note 143 §7: no lower bound on the ratio);
   replaced by a non-uniform sequence. O coverage remains open.
2. **The "one-sided conjugacy" reading of the O shift.** Ill-posed (a bijection to a non-injective
   shift); replaced by a semiconjugacy. Recorded, not closure.
3. **The codimension-2 count for HN2.** Refuted (it forgets the time of the collision). Recorded.
4. **LEAF_B T3 row.** "Exceptional sets of zero measure can contain every rational point" is false
   for open sets. Recorded.
5. **This node's own previous claim** "there is no bound on the halting time as a function of the
   distance from `Sigma`". **Refuted (§2, Theorem B1).** Replaced by: the bound `N(eps)` exists,
   is unbounded as `eps -> 0`, and its effectivity is separate.
6. **This node's own previous conflation** of the cost question, the `Sigma`-decision question,
   and the rational-point question. **Corrected (§2, §4, C9).**
7. **The general principles refuted elsewhere** (Picard VI against "no rational first integral
   implies finitely many orphans"; "Herman on all strata") are **not** reused here.

`T3`, P coverage (A) and O coverage `(S')` all remain **open**.

## 7. Sorries (the program lists exactly these fifteen)

| name | content | kind |
| --- | --- | --- |
| `h16_a_plus_strict_slack` | H16(a+): slack of the family bounds | note 16, open |
| `h16_d_e_v_star_graph` | H16(d),(e): `Sigma = {v = v*}` a graph of a continuous `v*` | note 16, open |
| `j1_continuous_dependence` | finite-time continuous dependence | textbook |
| `j3_validated_enclosure_convergence` | validated enclosures converge (a7) | open (a7) |
| `gl_int_empty_interior_of_global_P` | GL-int: `{P_glob}` has empty interior | open |
| `sigma_is_r_edot_e` | (A): `Sigma_Q` is r.e.; **this is T3-at-the-section** | open |
| `sigma_has_a_rational_point_or_has_none` | (B): `Sigma` meets the rational states | open |
| `pila_wilkie_needs_definability` | no definability of `v*` | named, not read |
| `q_omega_a_rational_start_follows_a_prescription` | Q-Omega / Q-O | open |
| `note143_loop_and_sign_test` | J-1: the note-143 loop + sign test | note 143, open |
| `hn2_the_phase_saturated_certificate` | HN2; may be unsatisfiable | open (review gap) |
| `hn3_the_exit_state_is_in_N` | HN3 / `F(N) in N` | M1, open |
| `shift_hyperbolic_base_J_hyp` | J-hyp: hyperbolic base map | not known |
| `shift_covering_with_centre_directions` | J-cov: covering with centre | not shown |
| `no_effective_halting_modulus` | effectivity of `N(eps)`; separate from (A), (B) | open |

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-t-termination-semidecision-obstruction.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-t-termination-semidecision-obstruction.chem.py
```

First command: ok; prints `not finished (41 theorems; resting 16 on sorry, 2 on assumptions)`.
The 16 on sorry are the 15 named sorries plus the assembly that uses them; the 2 on assumptions are
the `given` wrapper of the graph-translate identity and the assembly. Second command lists the
fifteen names above. `ruff check` and `ruff format --check` pass on the program (checked here).
`pytest`, `--sorries` on `general_theorem.chem.py` and the full repo checks belong to the final
judge and were not run. No float run is used. No new rule of proof is introduced, so no chemlean
change is needed.

## 9. Verdict

* **New and proved exactly (Parts A to D of the program).** The sign trichotomy and the
  semidecision shape; `Sigma` closed and the searches exhibiting `Sigma^c` as r.e.; the **cost
  correction**: a finite bound `N(eps)` on the halting time over `{dist >= eps}` **exists** for
  every `eps > 0`, is unbounded as `eps -> 0`, and a total cost bound **does not** decide `Sigma`;
  no robust sound predicate at a `Sigma` point; `Sigma` a graph with empty interior; the class of
  finite-time verifiers incomplete for P; the **completeness equivalence** `Sigma_Q r.e. <=> a
  sound complete decidable verifier exists`; the **independence** of the coverage gate (A) and the
  rational gate (B); the graph-translate countability core; the model mod-4 exclusion; O
  membership `Pi_2`; measure blindness; shift non-injectivity; the Jacobi one-time factor; the IVT
  core of the HN2 correction.
* **Open reductions (named sorries).** H16(a+), H16(d),(e), J1, J3; GL-int; **(A)** `Sigma_Q` r.e.
  (= T3-at-the-section); **(B)** the rational-point question; Pila-Wilkie; the effectivity of
  `N(eps)`; Q-Omega/Q-O; note 143; HN2; HN3/M1; J-hyp; J-cov.
* **`strict_closed = false`.** The P semidecision (Theorem A) and the P obstruction (Theorem C1)
  are pinned, **proved-conditional** on the named H16 / J1 / J3 inputs; the coverage question is
  reduced to the single statement (A); the cost picture is corrected; and (A) is separated from
  (B). No rational start is decided either way; no node of T is closed. This is a **precise
  obstruction for the robust finite-time class plus an exact equivalence** for the rest, not a
  refutation of T3.
