# b4-f-foundations-method-logic-core: the corrected ledger (r53), the dovetail (r54), and the decision-method necessity (r55)

Serves node **T** (T1, T2, T3) of [LEAF_B.md](../../LEAF_B.md), in the f-foundations group
(exact algebra and computability / validated computation). Covers the inventory residuals
**f-foundations-r53** (T method-logic ledger), **f-foundations-r54** (dovetail semi-decision) and
**f-foundations-r55** (decision-method necessity and class bounds) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md)
section 1. Program: [b4-f-foundations-method-logic-core.totum.py](b4-f-foundations-method-logic-core.totum.py)
(37 theorems; 4 rest on a named `sorry` — the three below plus the assembly that uses them; 6 rest
on a `given` hypothesis inside an every-case or case-split proof).

**Status: proved-conditional, `strict_closed = false`.** This is the second attack. It does not
repeat the first reduction: it **discharges two of the five named hypotheses of the first attempt
as theorems of pure logic.** The first attempt left `disjointness_H_X` (r54) and
`chazy_trichotomy_on_X` (r55) as named hypotheses. Both are, for the size classes on the domain,
consequences of a **size trichotomy** that is pure order theory — no Chazy, no dynamics, no source.
What is left conditional is now exactly: the soundness of the verifier list (the t1 ledger,
`H_S`), the computability of the flow (`J1`), the escape test (`J2`), and one reading `J7` of the
repo's kind names. Nothing touches subtree H.

## Joins made by reading, and sources

Hand joins (no program checks them):

* **J1 (ledger read).** The rows and their statuses are the reading of `t1-hypothesis-ledger.md` and
  of the headers and statements of the sibling leaves. The program checks only the shape: ids, IMP
  links, OPEN lists, the partition into classes, the counts. A status is a claim about the repo.
* **J2 (NOHIT, flow exists on X).** `NOHIT(x, d)` means `r_ij(t) >= d` for all `t >= 0`
  (`the_end_state.totum.py` line 11; `negative_energy_tree.totum.py` line 9). It is read as: the
  motion exists and every gap stays at least `d` at every `t >= 0`. So on X the size `s(x, t)` is a
  total nonnegative real function of `t`.
* **J3 (collinear hit).** Every collinear start with `E < 0` collides
  (`for_ever_cases.on_a_line_with_energy_below_zero_they_collide`; docstring read, proof not
  re-audited). Used only for `S(V_BAD)` in the general case; the Euler start is shown directly.
* **J4 (homothetic motion).** The Euler start moves homothetically until its first hit; `fact_a_motion_exists`,
  quoted. By hand.
* **J5 (recursion theory).** A set both r.e. and co-r.e. is decidable; `Sigma_1` = r.e.; `Pi_2` is
  inside `Sigma_3`; `negation` of a quantifier prefix flips `exists`/`forall`. Standard; the program
  checks the finite prefix algebra and the two r.e.-membership constructions.
* **J6 (universal simulation).** "`V_j(x,w)` accepts within `s` steps" is a decidable, total test
  in `(j, x, w, s)`, and the witnesses of code length at most `s` form a finite computable list.
  Standard.
* **J7 (kind names = size classes on X).** On X the repo's three kinds are the size classes `b`,
  `p`, `O` of section 2: kind 1 ("stay within some size for ever") is `b` and kind 3 ("out beyond
  any size, and back below some size each time") is `O` by their own words; kind 2 ("one leaves,
  and its speed tends to 0") equals `p`. The only non-definitional part is kind 2 = `p`: the
  far-body argument that "leaves" means distance tends to infinity (note 5 section 4, **read**;
  `fact_what_is_left` kind-2 split, read by statement only). Nothing rests on Chazy's paper
  (1922), which is **not read**.

| Source | Status |
| --- | --- |
| `t1-hypothesis-ledger.md`, `t2-dovetail-semidecision.md`, `t3-necessary-semidecidability.md` and programs | read in full |
| `LEAF_B.md` (T section), `leaves/README.md` (T), `B-NONH-AUDIT.md` (section 1), `CORE-c4-t3.md` | read |
| `note 5`, section 4 and its Theorem 6 (the escape two-quantifier claim) | **read** this time |
| `the_end_state.totum.py` line 11; `negative_energy_tree.totum.py` line 9 | read |
| `fact_what_is_left.totum.py`, `the_split_is_by_plain_logic`, `the_three_kinds_below_zero` | read by statement |
| `for_ever_cases.totum.py`, `fact_a_motion_exists` | docstring read, proof not |
| `r2-g9-t3-coverage-reduction`, `-chazy-partition`, `-escape-two-quantifier`, `-flow-computable` | read by header/statement only |
| Picard-Lindelof, Cauchy remainder (for J1); Rogers, Sipser (for J5); Chazy 1922 | **not read**, named only; nothing rests on them |

No float run is used. Every number in the program is an exact fraction.

## 0. The cluster statement

Let `x` be an exact rational start, `G = 1`, hit distance `d > 0`. The domain is

    X = { x : E < 0, NOHIT(d) for all t >= 0, no escape with positive limit speed }.

`B`, `P`, `O` are the bounded, escaping and oscillatory kinds. The three residuals are:

* **(a) r53.** The task's soundness statement `S(V)` is too weak; under the corrected `S+(V)` 20
  ledger rows are open, and "no row is only assumed" is equivalent to the conjunction of the seven
  obligations `L, K, Rt, Z, E, W, C`.
* **(b) r54.** The dovetailed search is a semi-decision, conditional on the soundness `H_S` and the
  disjointness `H_X` of the verifiers.
* **(c) r55.** A decision method on `X` exists iff `B`, `P`, `O` are each r.e. relative to `X`.
  Necessity is proved; the class bounds are conditional on `flow_computable_on_X`,
  `escape_two_quantifiers` and `chazy_trichotomy_on_X`.

**What this attack changes.** r54's `H_X` and r55's `chazy_trichotomy_on_X` are the *same* statement
(the three kinds partition the domain) seen from two sides, and for the size classes it is a theorem
of pure order theory (section 2). So both are discharged: r54 becomes conditional on `H_S` plus
the kind reading `J7` (Lemma T is proved for the size classes; `J7` is what identifies them with the
repo's kinds), and r55's *sufficiency* on the proved trichotomy; the necessity direction of r55 was
never conditional at all (section 4).

## 1. (a) r53: the corrected ledger

### 1.1 The task's `S(V)` is too weak

Write `S(V)`: for every `x` in the domain and every `w`, `V(x,w) = accept(k)` implies `x` has kind
`k`. Write `C(V)`: for every exact `x` with `E < 0`, `V(x,w) = accept(k)` implies `x` in the domain.
`S+(V) = S(V) and C(V)`.

**Lemma 4 (V_BAD).** There is a verifier `V_BAD` with `S(V_BAD)` true, and an exact rational start
`x` with `E < 0`, such that a method that runs `V_BAD` with the empty witness before it searches for
hits up to `t = 2` answers STAY on `x`, while `x` hits.

*Proof.* `V_BAD(x,w) = accept(STAY)` iff every place and every velocity is on the line through the
first two places (an exact rational cross-product test; it ignores `w`). Every start it accepts is
collinear with `E < 0`, so by J3 it collides and is not in the domain; so `S(V_BAD)` holds with
nothing to show. The Euler start is masses `1,1,1` at `-1,0,1` on one axis, at rest, `G = 1`,
`d = 1/1000`. The program checks exactly: squared gaps `1,4,1`, all above `d^2`; centre at origin and
at rest; `E = -5/2 < 0`; each acceleration is `-(5/4)` times the place (a central configuration with
pull `5/4`). By J4 the motion is homothetic, `x_i(t) = rho(t) x_i(0)`, `rho'' = -(5/4)/rho^2`,
`rho(0)=1`, `rho'(0)=0`. Energy gives `rho'^2 = 2 lambda (1/rho - 1) >= 2 lambda (1 - rho)` for
`0 < rho <= 1` (checked with `given`), so the fall time from `1` to any `r` is at most
`2/sqrt(2 lambda)`, whose square `8/5 < 4` (checked). So the smallest gap passes `d` before `t = 2`
and the Euler start hits. `V_BAD` accepts it, so a dovetailer that trusts `V_BAD`'s empty witness at
stage 0 answers STAY for a start that hits. ∎

So `S(V_j)` for every `j` does not give a right decision procedure; `C(V_j)` is needed as well.
Conversely, if `S+(V_j)` holds for every `j` and the hit and escape searches are sound, every answer
a dovetailer gives is true. `S+(V_j)` for every `j` is exactly what T1 must supply for D.

### 1.2 The ledger equivalence

The ledger has 40 rows. Under the task's `S(V)` (promise reading) 15 rows are OPEN; under the
corrected `S+(V)` (total reading) 20 rows are OPEN, the same 15 plus 5 clearance rows
`S1.TRUE_ORBIT, S2.FLOOR_TAIL, R.FLOOR_UNIFORM, M0.FLOOR_TAIL, P3.FLOOR_TAIL`. The program checks
both counts, that the seven classes `L, K, Rt, Z, E, W, C` of t1 section 6 are pairwise disjoint,
that their union is exactly the 20 OPEN rows, that the six non-`C` classes union to exactly the 15
promise-OPEN rows, and that every class is nonempty.

**Theorem (corrected ledger equivalence).** Under `S+(V)`, "no row is only assumed" is equivalent
to the conjunction of the seven obligations `L and K and Rt and Z and E and W and C`.

*Proof.* "No row is only assumed" means every OPEN row is discharged. Let `D` be any set of
discharged rows. The program checks that the union of the seven classes is exactly the OPEN set. So
`OPEN` is contained in `D` iff each class is contained in `D` — distributivity of a universal
quantifier over a finite union. Hence "every OPEN row discharged" iff every class is discharged,
i.e. iff all seven obligations hold. The identification of each class with its obligation is the
reading J1 of t1 section 6. ∎

The correction against the task is exact: the task's reading hides `C`, and `C` cannot be dropped
(Lemma 4).

## 2. The size trichotomy (NEW): r54's `H_X` and r55's `J3` are theorems

This is the part that is new against the first attempt. Fix a start `x` in the domain `X`. By J2,
`s(t) = s(x, t)`, the largest pair distance, is a total real function of `t >= 0`, and `s >= 0`.
Define four properties of `s`, and the kind `O`:

    b   :=  exists R, forall t:            s(t) <= R          bounded
    p   :=  forall R, exists T, forall t>=T: s(t) >= R        size tends to infinity
    o1  :=  forall R, exists t:            s(t) >  R          limsup = infinity
    o2  :=  exists R, forall T, exists t>=T: s(t) <  R        liminf < infinity
    O   :=  o1 and o2

**Lemma T (size trichotomy).** Exactly one of `b`, `p`, `O` holds. This needs only the order of the
reals; it uses no dynamics, no Chazy, and no unread source.

*Proof.*
(i) `o1 = not b`. Classically `not (exists R, forall t: s<=R)` is `forall R, exists t: not (s<=R)`;
   by the real-order trichotomy `not (s <= R)` is `s > R`. So `not b` is `o1`.
(ii) `o2 = not p`. Similarly `not (forall R, exists T, forall t>=T: s>=R)` is
   `exists R, forall T, exists t>=T: s<R`. So `not p` is `o2`.
(iii) `not (b and p)`. Suppose both. From `b` at its `R`, `s(t) <= R` for all `t`; from `p`
   instantiated at `R + 1`, there is `T` with `s(t) >= R + 1` for all `t >= T`. At `t = T` both
   hold: `R + 1 <= s(T) <= R`, i.e. `R + 1 <= R`, which is false. So `b` and `p` are not both true.
(iv) Exhaustive and disjoint. If `b`, then not `p` (iii) and not `O` (as `O` implies `not b` by
   (i)). If `p`, then not `b` and not `O` (as `O` implies `not p` by (ii)). Otherwise `not b` gives
   `o1` (i) and `not p` gives `o2` (ii), so `O`. So `b or p or O` is exhaustive, and the three are
   pairwise disjoint. ∎

The program checks exactly the non-propositional inputs. `a_real_is_at_most_R_or_above_R` proves the
matrix trichotomy `a <= R or a > R` (the input to (i) and (ii)); `a_number_at_most_R_is_below_R_plus_one`
proves `a <= R -> a < R+1`, and the successor `R < R+1` is checked in
`the_bounded_and_parting_size_kinds_are_not_both_true` (the inputs to (iii));
`the_three_size_kinds_are_exactly_one` checks the propositional partition
`sum([b, p, not b and not p]) == 1` over the assignments in which `b and p` does not hold; and
`the_size_trichotomy_partitions_the_domain` joins them.

**The two discharged hypotheses.** r54's `H_X` ("`B`, `P`, `O` are pairwise disjoint on the domain")
and r55's `chazy_trichotomy_on_X` ("`X` is the disjoint union of `B`, `P`, `O`") are both Lemma T
read through J7. So they are theorems, not hypotheses. The single reading J7 — that the repo's kind
2 is `p`, i.e. that "leaves" means the distance tends to infinity — is the same note-5 content that
`escape_two_quantifiers` (J2) already names; it is a reading, not a `sorry`.

*Remark (why the first attempt was over-cautious).* It treated `H_X` and `J3` as two independent
analytic hypotheses because "the repo's kind 2 does not state size -> infinity". Under the
size-class reading the trichotomy is pure logic, and the only dynamics in it is the one note-5 fact
already needed for the class bound of `P`. Chazy's classification adds no further content to the
*partition*; the physical identification of kind 2 with `p` is where note 5 enters.

## 3. (b) r54: the dovetailed search is a semi-decision

Fix `n` verifiers `V_1..V_n`, each tied to an answer. `D(x)`: for `s = 1, 2, 3, ...`, for
`j <= min(n, s)`, for each witness `w` with `|w| <= s` in shortlex, run `V_j(x,w)` for `s` steps;
return the first acceptance. `D` is a program; each stage ends.

The program checks, over all `4^6 = 4096` acceptance tables of a fixed small shape (2 verifiers, 3
witnesses, acceptance times in `{None,1,2,3}`), the schedule arithmetic:

1. `D(x)` halts iff some pair accepts.
2. The returned pair is accepted, at the least stage `c(j,w) = max(j, |w|, t_j(x,w))`.
3. A looping verifier does not block a later accepting one.
4. The runtime is **not** a function of the witness length alone (the empty witness halts at stage 1
   in one table and stage 3 in another). This corrects the task's claim.

**Theorem (semi-decision).** Assume `H_S` (each accepting verifier is sound on `X`). Then for a
fixed finite verifier list, `D` is a semi-decision: it halts with a correct, unique answer on every
`x` that has an accepted witness, and runs for ever on every `x` that has none.

*Proof.* If some pair accepts, `D` halts by (1). The returned pair is accepted (2), so by `H_S` its
answer is the true answer. Uniqueness: if two accepted pairs on the same `x` had different answers,
`H_S` would give two true answers, contradicting the proved disjointness of the three kinds (Lemma
T through J7); so the answer does not depend on the scan order. If no pair accepts, `D` never halts
by (1). ∎

Here is the whole improvement on the first attempt's r54: **the uniqueness of the answer no longer
needs `H_X` as a hypothesis** (Lemma T supplied it). The finite shadow of `H_S` alone is checked
(`soundness_and_disjointness_are_what_correctness_and_uniqueness_need`). `D` still gives no negative
information: on an `x` without a certificate it runs for ever.

## 4. (c) r55: a decision method exists iff `B`, `P`, `O` are each r.e.

`S` is *r.e. relative to `X`* if some r.e. set `W` has `W intersect X = S`; equivalently some
program halts on `x` in `X` exactly when `x` is in `S`. A *decision method for kind on `X`* is a
program `f`, total on `X`, with `f(x)` the kind of `x`.

**Theorem 1.** A decision method exists iff `B`, `P` and `O` are each r.e. relative to `X`.

*Proof.* (Necessity, unconditional.) Given `f`, the program "run `f(x)`; halt iff the answer is `K`"
halts on `x` in `X` exactly when `x` is in `K`. So each kind is r.e. relative to `X`. This uses only
that `f` is total on `X` into the three kinds: **no partition, no J1, no J2.** The program checks the
construction over all `3^4` total decision functions.
(Sufficiency.) Let `M_B, M_P, M_O` halt on `x` in `X` exactly for `B, P, O`. Run the three in
lockstep, one step each in turn. Lemma T (through J7) says X is partitioned by the three kinds, so
exactly one halts, and it is the one for the kind of `x`; output its kind. Total and correct on `X`.
The program checks this over all `3^4` partitions of a 4-point domain, all step delays `{1,2,3}` and
all scan orders. ∎

**Corollary 2.** A verifier-with-witness scheme can exist only if each of `B, P, O` has `Sigma_1`
membership relative to `X`; T3 is the demand that it be complete as well as sound.

**Remark 3.** Three sets are needed: with only `B` and `P`, an `O` start never halts (checked). Any
two being *decidable* relative to `X` is enough, since the third is the rest (checked). No uniformity
is asked.

### 4.1 The class bounds, and the `O` bound

With `size(x,t)` the largest pair distance and quantifiers over rational `t >= 0`, reading
"`size <= R`" as `Pi_1` and "`size > R`" as `Sigma_1` (needs `flow_computable_on_X`, J1), the
program checks the quantifier-prefix algebra:

| Set | Definition | Class | Needs |
| --- | --- | --- | --- |
| `B` | `exists R forall t [size <= R]` | `Sigma_2` | J1 |
| `P` direct | `forall R exists T forall t [size >= R]` | `Pi_3` | J1 |
| `P` under J2 | `exists pair, T forall t [r <= a, R >= b]` | `Sigma_2` | J1, J2 |
| `O` | `limsup = inf` and `liminf < inf` | `Sigma_3` direct; `Pi_2` under J2 | J1 (and J2 for `Pi_2`) |

**Correction of the first pass, and of t3 section 5 item 2.** `O = {limsup = inf} ∩ {liminf < inf}`
is the intersection of a `Pi_2` set (`limsup = inf`) and a `Sigma_3` set (`liminf < inf`). Both sit
inside `Sigma_3` (`Pi_2` is inside `Sigma_3`, J5) and `Sigma_3` is closed under finite intersection,
so the direct definition puts `O` in `Sigma_3` — **not** `Pi_2`. The first pass's claim that `Pi_2`
was available "directly, without the escape test" was a non-sequitur: `Pi_2 ⊆ Sigma_3` bounds the
intersection above by `Sigma_3`, not by `Pi_2` (it would need `Sigma_3 ⊆ Pi_2`, which is false). The
`Pi_2` bound for `O` needs J2, exactly as t3 says: with J2, `P` is `Sigma_2`, so `O = X` minus
`(B ∪ P)` is `Pi_2`. So t3's "without J2 the best bound is `Sigma_3`" is correct, and the first
pass's "too weak" was wrong. J2 is otherwise needed only to identify `P` with the two-quantifier
escape shape, i.e. for `P`'s upper bound, which is a side remark of r55 and is not used by the three
residuals.

These are upper bounds only. If a decision method exists, Theorem 1 puts each kind in `Sigma_1` and
`Pi_1` relative to `X`, hence `Delta_1` (checked). No hardness is known for rational starts, so both
the existence and the non-existence of a decision method are open.

## 5. Assembly, interfaces, and the precise obstruction

The method-logic core is `r53 and r54 and r55`:

| Residual | Supplies | Status now |
| --- | --- | --- |
| r53 | `S+(V)` needed (Lemma 4); 20 open rows; "no row only assumed" = the 7 obligations | proved, up to the ledger read J1 |
| r54 | the dovetail is a semi-decision; runtime correction | conditional on `H_S` and the reading `J7` (`H_X` discharged by Lemma T through `J7`) |
| r55 | necessity unconditional; sufficiency from Lemma T; class bounds | conditional on J1, and J2 for the `P` bound and the `O`-as-`Pi_2` bound (`chazy_trichotomy_on_X` discharged by Lemma T) |

**Interface to T3 (coverage).** The core does not supply coverage: `D` halts on `x` only if a
certificate exists, and existence for every input is T3, owned by the t3 leaves and `CORE-c4-t3.md`
and open. The core fixes the exact form coverage must take — complete + sound + cleared, each kind
`Sigma_1` relative to `X`. **Precise obstruction:** the three residuals cannot be closed
unconditionally, because (i) `H_S` = the conjunction of the seven obligations `L,K,Rt,Z,E,W,C`, which
is the open content of the tree, not this lemma; (ii) the class bounds need the analytic fact J1,
and J2 only for the sharper `P` bound and the `O`-as-`Pi_2` bound; (iii) completeness of the
verifiers is T3: for `P` it is the
c3 hard core (exact zero-speed equality), for `O` it is the c4/Herman hard core. None of these is a
logic gap; each is a named open node of `LEAF_B.md`.

**Interface to H.** None. This lemma is outside subtree H and uses no H result. Where M1's margin
(`K`) or the clearance `C` would be supplied by H, the interface is only the row name.

## 6. What is proved, conditional, open

Proved (program, no `sorry`): the ledger shape, counts and the seven-way partition; the exact
Euler-start counterexample to `S(V)` (up to J3, J4); the dovetail schedule (halting iff acceptance,
least stage, looping verifier, runtime correction); the finite shadow of `H_S`; **the size
trichotomy and the disjointness of `B, P, O`** (section 2, up to the real-order lemmas and the
reading J7); Theorem 1's two directions over all `3^4` finite models, with necessity unconditional;
Remarks 2 and 3; the quantifier-prefix algebra and the corrected `O` bound (`Sigma_3` direct, `Pi_2`
under J2).

Conditional (named `sorry`, three): `soundness_H_S` (the t1 ledger, classes `L,K,Rt,Z,E,W,C`);
`flow_computable_on_X` (J1, validated integration — Picard-Lindelof and Cauchy remainder, source
not read); `escape_two_quantifiers` (J2, note 5 section 4 Theorem 6, read). Hand joins J1-J7.

Discharged against the first attempt's five sorries: `disjointness_H_X` and `chazy_trichotomy_on_X`
are now theorems (Lemma T, reading J7). The plain-logic content of both is proved; the only
non-logic input they use is J7, which is the same note-5 fact already named as J2.

Open (not in this lemma): T3 coverage; the clearance `C`; hardness of `B, P, O` on rational starts;
the parent `what_is_left_is_open`.

## 7. Checks

    uv run totum three_bodies/leaves/b4-f-foundations-method-logic-core.totum.py
    uv run totum --sorries three_bodies/leaves/b4-f-foundations-method-logic-core.totum.py
    uv run ruff check --output-format=concise <file>
    uv run ruff format --check <file>

`totum`: `not finished (37 theorems; resting 4 on sorry, 6 on assumptions)`. `--sorries` lists
exactly three named gaps — `soundness_H_S`, `flow_computable_on_X`, `escape_two_quantifiers` — each
`waiting for it: theorem 'the_method_logic_core_assembles'`. `ruff check` passes; `ruff format
--check` says the file is already formatted. No float run. No theorem is false.

## 8. Verdict

**proved-conditional, `strict_closed = false`.** The advance over the first attempt: two of its five
named hypotheses are shown to be theorems of pure order theory for the size classes, so r54 is
conditional on `H_S` plus the kind reading `J7`, and r55's necessity is unconditional, with
sufficiency from the proved trichotomy; the class bounds are conditional on J1, and on J2 for the
`P` bound and the `O`-as-`Pi_2` bound. What remains conditional is exactly `H_S` (the ledger = the
open content of the tree), `flow_computable_on_X`, `escape_two_quantifiers`, and the reading J7. The parent
`what_is_left_is_open` stays open: coverage (T3) and clearance (`C`) are untouched here and are the
named obstructions.
