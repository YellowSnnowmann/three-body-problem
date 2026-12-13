# b4-x-integration-effective-t2-t3: T2 and T3 made finite and exact

Integration leaf for nodes **T2** and **T3** of [LEAF_B.md](../../LEAF_B.md) ("finite
enumeration and validation"; "coverage of every remaining rational input"). It covers the
x-integration inventory residual IDs **r83** (t2 dovetail), **r84** (t2 finite check / the
four encodings), **r85** (t3 necessity) and **r86** (coverage) of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 11. Group x-integration. Program:
[b4-x-integration-effective-t2-t3.chem.py](b4-x-integration-effective-t2-t3.chem.py)
(30 theorems; 23 rest on nothing but their own numbers, 6 are named `sorry`, 1 on a
`given`).

## Status

**reduced.** This leaf makes the T2 witness-checking and the T3 reduction **exact and
effective on paper**, checks their finite cores by program, and states the two genuinely
open halves (completeness on `X`, and the P-specific `Q1`) exactly. It closes no node.

This is the second pass on the stem. It makes **three corrections** to the earlier
reduction, each a real step rather than the same reduction again:

| # | Correction | Effect |
| --- | --- | --- |
| i | `J3` (trichotomy `X = B u P u O`) and `H_X` (pairwise disjointness) are **order theory**, not open dynamics. | two `sorry`s removed; `J3`/`H_X` become theorems (section 5) |
| ii | t2's `L5'` as quoted is **mis-quantified**: existence of one P witness is necessary (given `Q1`) but not sufficient for T3 for P. | the `L5'` `sorry` is replaced by the corrected statements `completeness_of_the_scheme_on_X` and `kind_p_has_a_rational_point` (section 8) |
| iii | the recursion-theory join "a step-bounded simulation is decidable" is an **elementary construction**, not a quoted paper. | the `universal_simulation` `sorry` is removed; a finite shadow is proved (section 9) |

| Part | Status here |
| --- | --- |
| T2 dovetail is a semi-decision | **proved** from `H_S` and one join (Theorem A) |
| T2 four finite encodings are total decidable exact tests | **assembled**; their soundness is read from `t2` (named `sorry`) (Theorem B) |
| T2 box-and-variety dichotomy | finite core **checked**; the dynamic theorem is read from `t2` (Theorem C) |
| T3 necessity, `J3`, `H_X` | **proved** (pure order and recursion theory) (Theorems D, J) |
| T3 coverage reduction | **proved** (Theorem E) |
| Effective thresholds, soundness side only | **proved** from a computable majorant; completeness needs no modulus (Theorem F) |
| step-bounded simulation is decidable | finite shadow **proved**; the general case is the same loop (section 9) |
| `L5'`/`Q1`, `Q_P`, `Q_T`, `H_O`, completeness | **open**, named `sorry` (section 10) |

`status = reduced`, `strict_closed = false`. No step is weakened, no case dropped, and no
refutation is treated as closure. The P and O existence statements are not decided.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J-rec.** A step-bounded simulation walks a finite transition table for `s` steps, so
  "machine `M` accepts `(x, w)` within `s` steps" is a computable, total test in
  `(M, x, w, s)`. `Sigma_1 = r.e.` by definition (an existential quantifier over a
  decidable relation). A set both r.e. and co-r.e. is decidable. These are the definitions
  and one elementary construction, **not a paper**. A finite shadow is proved in section 9.
* **J-sched.** The shortlex witness lists are finite, computable from `s`, and grow with
  `s` (every witness appears from some `s` on). Used by Theorem A. Elementary; not a
  citation.
* **J-order.** The size `s(t)` is a function `[0, infinity) -> [0, infinity)`, and
  `liminf <= limsup`. With `B = {limsup s < infinity}`, `P = {liminf s = infinity}`,
  `O = {limsup s = infinity, liminf s < infinity}`, the three are pairwise disjoint and
  cover. Pure order theory, no dynamics. Proved here (Theorem J) and read in
  `r2-g9-t3-chazy-partition` sections 2, 8 and `t3-necessary-semidecidability` section 3
  ("they partition `X` by logic, with no dynamics").
* **J-t2.** The soundness of the four encodings and the total cost of `V` are
  `t2-finite-checkability-of-witnesses` Theorems 1, 3, 4, 5, 6 and Prop. 4.1, read there
  and **not re-derived** here. Its own textbook steps (interval inclusion `J4`,
  Picard-Lindelof `J3`, Taylor remainder `J2`, the Metzler comparison `D3`) are the `sorry
  the_four_encodings_are_sound`.
* **J-dovetail.** With `H_S`, `t2-dovetail-semidecision` gives the semi-decision; its own
  hand joins are `J-rec` and `J-sched` above.
* **J-t3.** `t3-necessary-semidecidability` Theorem 1 and `r2-g9-t3-coverage-reduction`
  Theorems A, B and Propositions C, D, read. The finite models below reproduce their cores.
* **J-l5 (correction ii).** `r2-g9-t3-parabolic-witness-L5prime` sections 0(a) and 8,
  read: t2's `L5'` is mis-quantified; the T3 obligation for P is `Q1` (P has a rational
  point) together with "every rational P point is thin", not the existence of one witness.
* **J-class.** `t3-necessary-semidecidability` Section 3 (class bounds `B, P` in
  `Sigma_2`, `O` in `Pi_2` relative to `X`) is a read; used only to say what a decider
  forces (Theorem D sharpening).

Sources, with read status.

| Source | Status |
| --- | --- |
| `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md` | read |
| `B-NONH-AUDIT.md` section 11 (x-integration residuals r1..r99) | read |
| `t2-dovetail-semidecision`, `t2-finite-checkability-of-witnesses` (sections 0 to 8), `t3-necessary-semidecidability`, `r2-g9-t3-coverage-reduction`, `r2-g9-t3-effective-thresholds`, `r2-g9-t3-parabolic-witness-L5prime` | read in full |
| `r2-g9-t3-chazy-partition` (sections 2, 8) | read (the cover and disjointness are the case split) |
| `b4-x-integration-t3-alternative` (sections 1 to 8), `b4-x-integration-verifier-ledger` (head), `CORE-c4-t3.md` | read |
| Moore, *Interval Analysis*; Lohner (AWA); Neumaier; Prajna-Jadbabaie | **quoted, not read.** Each is the source of a textbook step folded into `the_four_encodings_are_sound`; nothing rests on their wording |
| McGehee 1973; Robinson 1984; Baldoma-Fontich-Martin; Moeckel 2007; Guardia-Martin-Paradela-Seara 2022 | **quoted, not read.** `Q_P` and `Q_T` are attributed to them; Theorems C's P part is conditional on `Q_P`, `Q_T` |
| Chazy 1922; Marchal-Saari 1976 | **quoted, not read.** Named only to say which classification `J3` matches; nothing rests on them |

No float run is used for any claim. Every number in the program is an exact `Fraction`, an
integer, or a prover identity.

## 1. Setting

A start `x` is a tuple of rationals: masses, positions, velocities. `G = 1`, hit distance
`d > 0`, energy `E(x) <= 0`. `size(x,t)` is the largest pair distance. The **promise set**

    X = { x : E < 0, NOHIT(x,d) for all t >= 0, no escape with positive limit speed }.

`B`, `P`, `O` are **defined by the limsup and liminf of `size`**:

    B = { x : limsup_t size(x,t) < infinity }        (bounded)
    P = { x : liminf_t size(x,t) = infinity }        (the size escapes)
    O = { x : limsup_t size(x,t) = infinity and liminf_t size(x,t) < infinity }  (returns)

This is the definition used by `t3-necessary-semidecidability` section 1 and
`CORE-c4-t3.md` section 1 ("`X = B ⊔ P ⊔ O` by the limsup and liminf of the size"). A
**verifier** is a machine `V(x, w)`; its accepted set is `A = { x : exists w, V(x,w) }`.
**T2** asks for total finite-witness verifiers; **T3** asks for `A_B, A_P, A_O` complete
and sound on `X`.

## 2. T2: the dovetail is a semi-decision (r83, Theorem A)

Fix `n` verifiers `V_1..V_n`, each tied to an answer `a_j in {B,P,O}`. `V_j(x,w) accepts`
means the machine halts in its accepting state. Write `t_j(x,w)` for the number of steps
until acceptance (`infinity` if it never accepts), and `|w|` for the code length of `w`.

`D(x)`: for `s = 1, 2, 3, ...`; for `j = 1..min(n,s)`; for each witness `w` with `|w| <= s`
in shortlex order; run `V_j(x,w)` for `s` steps; if it accepted, return `(j,w)` and stop.
Each stage does finitely many bounded runs, so each stage ends.

**Lemma 1.** `V_j(x,w)` is found at stage `s` iff `j <= s`, `|w| <= s` and `t_j(x,w) <= s`.
*Proof.* Stage `s` tests exactly those triples, for `s` steps. QED.

Define the **cost index** `c(j,w) = max(j, |w|, t_j(x,w))`, and `s* = min{c(j,w)}` over all
accepting pairs (`s* = infinity` if none).

**Theorem A.**
1. *Halting.* If some pair accepts then `D(x)` halts, at stage exactly `s*`, and returns an
   accepted pair. *Proof.* Stages `1..s*` end. By Lemma 1 no stage below `s*` finds
   anything and stage `s*` finds the pair of least cost index. QED.
2. *Correctness.* Assume **H_S** (acceptance of `(x,w)` by `V_j` implies `a_j` is a true
   answer for `x`) and **H_X** (`x` has at most one true answer). Then a returned pair
   `(j,w)` has `a_j` the true answer, and every accepted pair on `x` carries the same
   answer, so the answer does not depend on the scan order. *Proof.* By `H_S` every
   accepting `j` has `a_j` a true answer; by `H_X` there is at most one, so all agree. QED.
3. *Non-halting.* `D(x)` does not halt iff no `V_j` accepts on any `w`. *Proof.* Negate
   (1). QED.
4. *Non-total verifiers are allowed.* A looping run is cut off at `s` steps as "not
   accepting". QED.

The **runtime** claim "bounded by a computable function of the shortest witness length
alone" is **refuted**: `s*` also depends on the acceptance time `t`, and a verifier that
takes `T(x)` steps on the empty witness has shortest witness length `0` for every `x`. The
corrected statement: `D` halts at stage exactly `s*`, and the work is at most a computable
`F(s*, n, enumeration cost)`.

**What the program checks** (all `4**6 = 4096` tables of the shape `n = 2`, lengths
`0,1,1`, times `none,1,2,3`): halting iff some pair accepts; the halting stage is `s*`;
the returned pair is accepted; a looping `V_1` does not delay a succeeding `V_2`; `H_S` +
`H_X` force one returned answer; and a two-answer model without `H_X`.

## 3. T2: the four finite encodings as finite exact tests (r84, Theorem B)

A witness turns an infinite-time claim into a finite check by one of four encodings, each a
total predicate computed in finitely many exact rational operations.

* **D1, finite horizon.** A validated Taylor step: boxes `Y_0, Yhat, Y_1`, step `h`, order
  `N`. It checks (P) `Y_0 + [0,h] P(Yhat) ⊂ int(Yhat)` and (E) the Taylor box with the
  Lagrange remainder lies in `Y_1`. If both hold, the true solution of every `y0 in Y_0`
  exists on `[0,h]`, stays in `Yhat`, and `y(h) in Y_1`. *Proof (Theorem 1 of `t2`).* The
  escape time cannot be `< h`, since `y(T)` lies in the *interior* of `Yhat`, contradicting
  maximality; then Lagrange gives the output. QED. A chain is a list of steps, each
  starting from a box named in the witness, so no number accumulates in bit size.
* **D2, exact identities.** A rational polynomial `g` is a first integral if `L g = 0` and
  a Darboux polynomial if `L g = kappa g`. Both are single polynomial identities over `Q`,
  decidable by expansion. If `g(y0) = 0` then `g(y(t)) = 0` for all `t`. Proved in the
  program for the energy, the lift constraint and a one-row barrier.
* **D3, a vector barrier.** Polynomials `g_i` and `mu_ij, sigma_i` with `L g_i = -kappa_i
  g_i + sum_j mu_ij g_j + sigma_i`, `mu_ij (i != j)` and `sigma_i` certified non-negative
  (a sum of squares with a rational Gram matrix). If `g_i(x) >= 0` then `g_i(y(t)) >= 0`
  for all `t`, by the Metzler comparison `v = e^{ct} u`, `v' = Bv + e^{ct} sigma`, `B >= 0`.
* **D4, a closed graph of boxes.** Rational boxes `Z_1..Z_m`, a chain per box whose end box
  lies in `union Z_k`. Then every start stays in the union for all time, and the diameter
  is at most the largest box width.

Each encoding's check is a finite list of rational comparisons, interval products,
polynomial identity tests, exact `LDL^T` sums of squares, and box-union memberships.
`V(x,W)` parses `W`, rejects a malformed string, then runs the list: total, with the
explicit operation bound of `t2` Theorem 6. So "`V` accepts within `s` steps" is a total
decidable predicate of `(x,W,s)`, which is `J-rec`.

**What the program checks.** D1: the exact enclosure for the translation flow `y' = 1` and
the (P) condition on a grid. D2: the energy first integral, the Darboux lift constraint,
and a barrier identity, each for all states by the prover. D3: the Metzler step keeps
non-negativity on a finite grid. D4: a closed graph keeps the orbit in the union and bounds
the diameter, and an expanding chain leaves the union.

**Not shown here.** That the four encodings are *sound* is `t2`'s content, read and quoted
as the named `sorry` `the_four_encodings_are_sound`. This leaf checks the arithmetic, not
the analysis.

## 4. T2: the box-and-variety dichotomy (Theorem C)

Fix the accepted start `x`, answer `a`, the energy level `M`, and the answer set `A_a`
(starts with answer `a`, flow-invariant). Let the infinite-time part of a witness be stated
for **every point** of `T = Y n V0`, where `Y` is a rational box and `V0` is either `M` or a
real algebraic invariant variety given by Darboux identities in the witness.

**Theorem C (Theorem 5 of `t2`).** If such a witness accepts `x` with answer `a`, then (a)
`Phi_t^{-1}(T)` is contained in `A_a`, and (b) if `Y` is a full box with `Phi_t(x)` in its
interior, then `x` is in the interior of `A_a` relative to `V0`. *Proof.* The theorems the
witness uses are stated for every point of `T`, so every `y in T` has answer `a` on its
future; flow invariance gives `Phi_t^{-1}(y)` answer `a`. For (b), `V0` is invariant, so
`Phi_t^{-1}(int Y n V0)` is open in `V0` and contains `x`. QED.

**Consequences (read from `t2`).** Under `Q_P` (the parabolically escaping set is a real
analytic hypersurface) `A_P` has empty interior; under `Q_P` and `Q_T` no invariant
hypersurface carries an open piece of `A_P`. So a P witness needs an invariant variety of
codimension at least 2 in the stable manifold. Under the open `H_O` (empty interior of
`A_O`) the robust F_O format accepts nothing. These rest on the quoted `Q_P, Q_T` and open
`H_O`; none is decided here.

**What the program checks.** The finite core: with `Phi_t` a permutation of a four-point
universe and `A_a` flow-invariant, the preimage of any `T` inside `A_a` is inside `A_a`;
and on a line grid a full neighbourhood of `x` inside `Y` inside `A_a` puts `x` in the
interior.

## 5. T3: necessity, and `J3`/`H_X` as order theory (r85, Theorem D, Theorem J)

Say a set `S` of starts is **r.e. relative to `X`** if some r.e. `W` has `W n X = S`, i.e.
`S n X = { x in X : exists w, V(x,w) }` for a decidable `V`. A **decision method on `X`**
is a program `f`, total on `X`, with `f(x)` the kind of `x`.

**Theorem J (correction i; `J3` and `H_X`).** For every set of starts, the three kinds
`B = {limsup s < infinity}`, `P = {liminf s = infinity}`, `O = {limsup s = infinity,
liminf s < infinity}` are pairwise disjoint and cover. In particular `X = B u P u O`
(disjoint). *Proof.* `liminf s <= limsup s`. If `limsup s < infinity` then `liminf s <
infinity`, so `x` is in `B` and in no other. If `limsup s = infinity`: either `liminf s =
infinity` (in `P`, in no other) or `liminf s < infinity` (in `O`, in no other). Every case
falls in exactly one. QED.

So `J3` and `H_X` follow from the **definitions** with no dynamical input. They are not
open hypotheses. The only dynamic content sometimes labelled `J3` is the identification of
this `P` with "one body leaves a bound pair, with speed tending to 0"
(`r2-g9-t3-chazy-partition` sections 3 to 5), which the T2 and T3 reasoning does not use
(`t3-necessary-semidecidability` section 3). The program proves the case split and the
partition over every finite universe.

**Theorem D (Theorem 1 of `t3`, Theorem A of `r2-g9-t3`).** A decision method on `X` exists
iff `B, P, O` are each r.e. relative to `X`. *Proof.* (=>) the program "run `f(x)`; halt
iff the answer is `K`" halts on `x in X` exactly for `x in K`. (<=) run the three
semi-deciders in lockstep; the partition (Theorem J) says exactly one halts, and it is the
kind of `x`, so `f` is total and correct. QED. With `J3` now a theorem, `D` is
unconditional pure recursion theory.

*Sharpen.* Then each of `B, P, O` is also co-r.e. relative to `X` (complement of the union
of the other two), hence `Delta_1` relative to `X`: the class bounds of `t3` (`B, P` in
`Sigma_2`, `O` in `Pi_2`) collapse to `Delta_1`. No hardness is known, and both the
existence and the non-existence of a method are open.

*The input set is not the lifted one.* A rational start with an irrational mutual distance
has an irrational lift `s_ij = 1/r_ij`. `b4-x-integration-t3-alternative` (read) makes the
gap non-vacuous: a scheme complete and sound on lifted-rational starts need not be complete
on `X`. T3 is not settled by any frame proved only on lifted-rational starts.

**What the program checks.** Over every promise `X` of four points, every trichotomy of `X`
and every triple of accepted sets: a total correct decision method on `X` exists iff each
kind equals `X n A_K` (Theorem D) and the three kinds partition (Theorem J).

## 6. T3: the coverage reduction (r86, Theorem E)

**Theorem E (`r2-g9-t3` Theorems A, B, Propositions C, D).** For a scheme with accepted
sets `A_K`, and `K = X n A_K`:
1. *Complete + sound on `X`* is equivalent to *complete + exclusive on `X`*
   (`A_J n A_K n X` empty for `J != K`), and either is equivalent to `K = X n A_K` for all
   `K` (the three-`Sigma_1` condition of Theorem D).
2. Either gives the master dovetail on `X`: enumerate `(K, w)`, return the first kind whose
   `V_K(x,w)` holds; soundness on `X` makes the returned kind correct and the cover makes it
   total.
3. *Soundness off `X` is free*: only `A_K n X ⊆ K` is needed. The finite shadow (the
   halting toy universe) is checked.

*Proof.* (1) soundness with cover gives disjointness by two-valuedness of kinds; conversely
exclusion plus completeness forces the unique kind of `x`. (2) as in Theorem D. (3) as the
toy universe of `t3` Theorem B. QED.

**What the program checks.** Complete+sound iff complete+exclusive, either decides `X`; and
that soundness on `X` alone is strictly weaker than soundness everywhere.

## 7. Effective thresholds, soundness side only (Theorem F)

A soundness threshold `delta*(d)` is the infimum of `delta` for which the conclusion
`W(d,delta)` holds (`W` monotone in `delta`). The requirement splits.

* **Soundness side.** A soundness proof is a program exactly when its threshold has a
  computable majorant `rho(d) >= delta*(d)`. *Theorem 1 (`r2-g9-t3`).* `V(d, delta, n)` =
  "`rho` halts on `d` within `n` steps to a value at most `delta`" is decidable, implies
  `W(d,delta)` by monotonicity, and passes for `delta = rho(d)`. *Theorem 2.* A computable
  majorant exists iff an r.e. relation `R(d,delta) => W(d,delta)` has some passing `delta`
  for every `d`.
* **Completeness side.** Nothing beyond existence is needed. *Theorem 3.* If `V` is
  decidable and every `x in K` has a witness, then the least witness in a fixed order is a
  computable witness function. No modulus is required for `Sigma_1` membership.

The by-value effectivity of "compactness gives a constant" is `r2-g9-t3` Theorem 5 (read):
a constant that is the supremum of an explicit expression on a rational box has a decidable
certificate, a finite box cover. P and O still have no threshold-free route (`P2` needs its
hypothesis (H) and a finite certificate of equality; O needs `H_MOS` or `H_LAM`).

**What the program checks.** Over finite grids: a majorant gives a decidable sound test
(carrying its fuel `n`); the two notions of Theorem 2 coincide; and a decidable `V` with a
witness for every `x in K` gives a witness function with no modulus.

## 8. The corrected `L5'`: one witness is not completeness (correction ii)

The earlier leaf stated `L5'` as t2 does: "a rational start `x` of kind P on a real
algebraic invariant variety of codimension at least 2 in `W^s`", and used it as the
coverage obligation for P. `r2-g9-t3-parabolic-witness-L5prime` section 0(a) (read) shows
this is **mis-quantified**: that sentence is an *existence* question for one start, and it
is not what T3 for P needs.

**Theorem G (the mis-quantification).** Let `P` be a nonempty set of kind-P starts and `W`
the subset that has a witness. "Some P start has a witness" (t2's `L5'`) is `W nonempty`;
"T3 for P" (completeness) is `W = P`. Completeness implies existence; existence does not
imply completeness. *Proof.* `W = P` gives `W nonempty`; the program checks this over all
subsets of a three-point `P`, and exhibits a `W` with existence true and completeness false.
QED.

The correct statement (read from that leaf, sections 0(a), 8):

* T3 for P **fails** iff some rational `x` of kind P has `dim V_x >= n-2`. Equivalently, T3
  for P holds iff every rational P point is thin (`dim V_x <= n-3`, with a barrier on
  `V_x`). This is vacuously true if P has no rational point.
* **`Q1`** (kind P has a rational point) is the *prior* question, not a conjunct: if `Q1`
  holds, T3 for P is a real obligation and implies the existence of one P witness; if `Q1`
  fails, T3 for P is vacuous and `L5'` (in the sense "the P branch is nonempty") is false.
* So the earlier leaf's "without `L5'` T3 fails for P" is only right given `Q1`, and it is
  not the coverage obligation; "with `L5'` T3 for P holds" is false, since one witness is
  not all of P (Theorem G).

The finite model in the program exhibits the gap; the two open inputs are named `Q1` and
`completeness` (section 10). This leaf does not decide either.

## 9. A step-bounded simulation is decidable (correction iii)

The earlier leaf cited Rogers and Sipser, **quoted, not read**, for "a step-bounded
simulation is decidable". This is an elementary construction, not a paper: given a machine
`M` and input `(x, w)`, simulate for `s` steps by walking the finite transition table; the
predicate "accepts within `s` steps" is total and decidable because it is a loop of length
`s` over a finite table. `Sigma_1 = r.e.` is the definition of the two terms.

The program proves the finite shadow: over every two-state machine, start state, and fuel
`s <= 6`, the loop terminates, returns a definite answer, and a longer fuel never turns an
acceptance into a non-acceptance. The general case is the same loop for any machine. This
is recorded as the hand join `J-rec`, not as a `sorry`.

## 10. The open inputs, named exactly

Each is a named `sorry` in the program. None is a finite combinatorial fact.

1. **`H_S`.** `accept => NOHIT and not-esc and kind`, the T1 soundness join, reduced to
   `L, K, Rt, Z, E, W, C` in `b4-x-integration-verifier-ledger`. The interface to the T1
   (ledger) fleet; not owned here.
2. **`the_four_encodings_are_sound`.** `t2` Theorems 1, 3, 4 and the textbook steps `J2,
   J3, J4, L1, D3`. Read from `t2`, not re-derived.
3. **`Q_P, Q_T`.** Parabolic infinity; quoted (**not read**) from McGehee, Robinson,
   Baldoma-Fontich-Martin, Moeckel, GMPS.
4. **`H_O`.** Empty interior of `A_O`; open. If false, `A_O` has positive measure.
5. **`completeness_of_the_scheme_on_X`.** T3 coverage: every rational start of each kind
   has a witness. Neither proved nor refuted (`CORE-c4-t3.md`). For P it is the corrected
   statement of section 8.
6. **`kind_p_has_a_rational_point`** (`Q1`). Kind P has a rational start. Open; no
   arithmetic obstruction or measure argument decides it (Prop. 7, Lemma 8 of
   `r2-g9-t3-parabolic-witness-L5prime`).

## 11. What this gives the parent, and what is left

For node T it gives: T2's checking half is a total, finite, exact test, and the dovetail is
a sound semi-decision from `H_S`; T3's necessity and the coverage reduction are proved
**unconditionally** (the trichotomy `J3` and disjointness `H_X` are theorems), so a
decision method on `X` is exactly a scheme complete and sound on `X` for all three kinds;
effective thresholds are owed on the soundness side only; and the recursion-theory join is
an elementary construction, not a citation. So the uniform form of node T holds **once**
`H_S`, the four encodings' soundness and the textbook steps hold, and the method
**decides** `X` exactly when the open half (completeness, with `Q1` and the corrected `L5'`
for P) holds.

Left open, ranked by what blocks node T: (a) completeness on `X` — for P the prior `Q1`
followed by "every rational P point is thin", for O a non-robust witness under `H_O`, for B
existence off the Kepler and homographic strata; (b) `H_S` and the four encodings'
soundness. No step here is joined only by reading in a way that closes a node, and no node
closes.

## 12. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-x-integration-effective-t2-t3.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-x-integration-effective-t2-t3.chem.py
uv run chemlean --evidence three_bodies/leaves/b4-x-integration-effective-t2-t3.chem.py
uv run ruff check three_bodies/leaves/b4-x-integration-effective-t2-t3.chem.py
uv run ruff format --check three_bodies/leaves/b4-x-integration-effective-t2-t3.chem.py
```

Recorded exactly:

* `uv run chemlean`: `not finished (30 theorems; resting 6 on sorry, 1 on assumptions)`, no
  error. The 1 assumption is the `given (bar_x >= 0)` of the barrier identity. (Was 29
  theorems, 9 on `sorry`: the `H_X`, `J3` and recursion-theory sorries are removed, the
  mis-quantified `L5'` sorry is replaced by the corrected `completeness` and `Q1`, and the
  four new finite models are added.)
* `--sorries`: lists exactly the six named gaps of section 10.
* `--evidence`: 23 of the 30 theorems rest on nothing but their own numbers (the dovetail
  schedule and the `H_X` models, D1 to D4, the dichotomy, T3 necessity, coverage, the
  `J3`/`H_X` partition, the `L5'` gap model, the three threshold models, and the simulation
  shadow).
* `ruff check`: all checks passed. `ruff format --check`: already formatted.

Not run (as instructed): `pytest` and `--sorries` on `general_theorem.chem.py` (no file
there changed). No old leaf and no chemlean file was edited; only the two files of this
stem were written. Nothing is committed.
