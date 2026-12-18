# b4-t-termination: total finite validators, a dovetailed semidecision, and its obstruction

Serves nodes T2 and T3 of [LEAF_B.md](../../LEAF_B.md). Kind: computation (assembly).
Second pass; it supersedes the first pass on this stem.

It gives total verifiers `V(x, w)` for the formats `F_B`, `F_P`, `F_O` with explicit
operation bounds, and proves the dovetail `D(s)` is a semidecision that halts exactly
when some witness accepts, at stage `c(x) = min max(j, |w|, t_j(x, w))`. Two things move
past the first pass: **`H_X` is discharged** (the kinds are disjoint by definition, so it
is a theorem, not a hypothesis), and **Theorem V (totality with a bound) is separated
from soundness** (the first pass bundled them, and wrongly made totality rest on `L1`).
The leaf still closes nothing: the attribution of the answer to the true kind is `H_S`
(the t1 obligation), the substrate carries open pieces, and the decision needs T3
coverage, which is open.

Residuals covered: `t-termination-r10` (dovetail), `r11` (finite checking), `r22`
(L2/L6/L7; L3 delegated), `r31` (effective thresholds), `r57` (P1 prefix), `r62`
(T2/S2 validation), `r63` (a1–a6 substrate), `r64` (r2-g10 stack).

Program: [b4-t-termination-finite-validation-dovetail.totum.py](b4-t-termination-finite-validation-dovetail.totum.py).
It checks the dovetail schedule exhaustively on all `4^9` tables of a `3 x 3` shape, checks
the order-theoretic discharge of `H_X` on the `10` admissible `(liminf, limsup)` pairs,
and takes `H_S` from node T1: since 2026-12-17 it calls the theorems of T1's four leaves
(join `J-T1`, §10), so `H_S` rests on T1's named `sorry`s and the program has none of its own.

## 0. What changed from the first pass

1. **`H_X` is discharged.** The first pass kept `H_X` ("B, P, O are pairwise disjoint") as
   a hypothesis and said it was "plausible but not stated by the docstring". It is stated,
   and it is a theorem of the *definitions*: `B = {limsup size < infinity}`,
   `P = {liminf size = infinity}`, `O = {limsup = infinity, liminf < infinity}` are
   pairwise disjoint and cover, because `liminf <= limsup`. This is pure order theory, no
   dynamics; it is `b4-x-integration-effective-t2-t3.md` §5, Theorem J (read there), and it
   matches the split of `fact_what_is_left.the_split_is_by_plain_logic` (read). The
   independent reading that the docstring prose names the branches is kept as join `J-kind`.
   So the program's single `sorry` is `H_S`, not `H_S` and `H_X`.
2. **Theorem V is split.** The first pass wrote `Theorem V = totality + bound + sound`, and
   then said it "rests on L1, L2, L7". That is a category error: `L1`, `L2`, `L7` are for
   *soundness* (that an accepted witness encloses the true flow). Totality is bookkeeping.
   Here `Va` (halts), `Vb` (explicit bound) and `Vc` (sound) are stated and proved/obstructed
   separately. `Va` is unconditional modulo the hand lemma a1; `Vb` is conditional on a4's
   separation bound; `Vc` is `H_S`.
3. **The modulus is separated from the decision.** The first pass asked for "a dovetail
   modulus" and left it open without saying what it decides. §4 states the two distinct
   questions precisely: *decidability on `X`* is exactly coverage (T3), and a *modulus* is a
   computable bound on the halting stage, a strictly running-time question. Neither is
   supplied; both are located.

## 1. The claim of this leaf

Fix a finite list of verifiers `V_1, ..., V_n`. Each `V_j` is a machine on pairs `(x, w)`,
tied to one answer `a_j in {B, P, O}`. Write `t_j(x, w)` for the number of steps until
`V_j(x, w)` accepts, and `t_j(x, w) = infinity` if it never accepts. Let `|w|` be the code
length of `w`.

`D(x)`: for `s = 1, 2, 3, ...`; for `j = 1, ..., min(n, s)`; for each witness `w` with
`|w| <= s` in a fixed order (shortlex); run `V_j(x, w)` for `s` steps. If it accepted,
return `(j, w)` and stop.

Put `c(x) = min` over accepting pairs `(j, w)` of `max(j, |w|, t_j(x, w))`, with
`c(x) = infinity` if no pair accepts. The claims are:

1. **Totality (Theorem V, §3).** For each format `F in {F_B, F_P, F_O}` there is a verifier
   `V_F` that halts on every `(x, W)`; with an explicit operation count `Fop(|x|, |W|)`.
2. **Semidecision (Theorem D, §2).** `D(x)` halts iff some `V_j(x, w)` accepts, and it halts
   at stage exactly `c(x)` when `c(x) < infinity`. Under `H_S` the returned answer is the
   true kind; under `H_S` and the partition (`H_X`, §2) it is a function of `x` only.
3. **Runtime (§4).** The halting stage is `c(x) = min max(j, |w|, t_j(x, w))`, not a
   function of the witness length alone; total work is a computable
   `F(c(x), n, machine descriptions)`.

Formats are as in `t2-finite-checkability-of-witnesses.md` §4 (read): `F_B` a start box
with exact membership plus a closed graph (D4) or a vector barrier (D3); `F_P` a certified
prefix `P1` plus an exact equality part `P2` on an invariant variety plus a tail
certificate `P3`; `F_O` a finite chain to the first return plus a parametric contracting
family (D4') with a Jacobi change-of-pair map on each transition. This leaf uses them as
given and cites their status.

## 2. Theorem D: the dovetail, and the discharge of H_X

**Lemma 1.** `V_j(x, w)` is found at stage `s` iff `j <= s`, `|w| <= s` and
`t_j(x, w) <= s`. Proof. Stage `s` tests exactly the triples with `j <= min(n, s)` and
`|w| <= s`, for `s` steps, and a run accepts within `s` steps iff `t_j(x, w) <= s`. QED.

**Theorem D.**
(i) `D(x)` halts iff some `V_j(x, w)` accepts; the halting stage is exactly `c(x)`, and the
returned pair attains it.
(ii) Under `H_S` (every `V_j` that accepts on `x` is sound), a returned `(j, w)` has `a_j`
the true kind of `x`.
(iii) Under `H_S`, every accepted pair on `x` carries the same answer, so the output of `D`
is a function of `x` and does not depend on the scan order.

*Proof.* (i) Each stage does finitely many step-bounded runs, so each stage ends; `D` fails
to halt only by passing through every stage. If no pair accepts, every stage finds nothing
and `D` runs for ever. If some pair accepts, `c(x)` is finite; stages `1, ..., c(x)` each
end, and by Lemma 1 the pair attaining `c(x)` is tested at stage at most `c(x)`, so `D`
returns by stage `c(x)`; by Lemma 1 nothing is returned before stage `c(x)`. The returned
pair passed the step-bounded test, so it accepts. (ii) `D` returns only a pair the test saw
accept; by `H_S` its answer is true. (iii) If `(j, w)` and `(j', w')` both accept on `x`,
then by (ii) both `a_j` and `a_{j'}` are the true kind of `x`; by the partition (§2, P1)
`x` has exactly one kind, so `a_j = a_{j'}`. QED.

**Non-total verifiers are allowed.** The only property used is that "accepts within `s`
steps" is decidable (join `J1`), which holds for any machine: a looping run is cut off at
`s` steps and counted as not accepting at that stage, and if it ever accepts at time `t` it
is found by stage `max(j, |w|, t)`. What is not allowed is an acceptance defined by a limit
that cannot be seen in finite time ("accepts if it has not rejected by time infinity");
that is exactly the T2 requirement "check each returned witness in finitely many
operations". The program checks both `a_looping_verifier_does_not_block_a_later_one` and
`a_total_verifier_with_an_operation_bound_is_found_at_c`.

**Proposition P1 (`H_X`, discharged).** On the promise set `X` the three kinds are pairwise
disjoint and cover. Define, as `t3-necessary-semidecidability` §1 and `CORE-c4-t3.md` §1 do
(both read), the size `s(x, t)` as the largest pair distance, and

    B = { x : limsup_t s(x,t) < infinity },
    P = { x : liminf_t s(x,t) = infinity },
    O = { x : limsup_t s(x,t) = infinity  and  liminf_t s(x,t) < infinity }.

*Proof.* `liminf <= limsup`. If `limsup < infinity` then `liminf < infinity`, so `x` is in
`B` and in no other kind. If `limsup = infinity`: either `liminf = infinity` (in `P`, in no
other) or `liminf < infinity` (in `O`, in no other). Every `x` falls in exactly one. No
dynamics is used. QED.

This is `b4-x-integration-effective-t2-t3.md` §5, Theorem J (read). It is the same split as
`fact_what_is_left.the_split_is_by_plain_logic` (read): bounded / unbounded-and-finally-high
/ unbounded-and-infinitely-often-low, whose three branches are disjoint by the boolean
algebra of `(bounded, never_back) in {T, F}^2`. The program proves P1 on the order-theoretic
core: `LEVELS = {0, 1, 2, infinity}`, and for all `10` pairs `(liminf, limsup)` with
`liminf <= limsup` exactly one of the three predicates holds
(`the_three_kinds_are_pairwise_disjoint_and_cover`).

**Reading join `J-kind`.** The general theorem's prose names kind 2 "one leaves, and its
speed tends to 0" and kind 3 "one goes out farther than any size, and comes back below some
size each time". That these prose kinds are the `P` and `O` branches above is a *reading*
(read from `general_theorem.totum.py` and `fact_what_is_left.totum.py`). The disjointness P1
needs only the branches, so `H_X` is proved modulo `J-kind`. In the split, kind 2 also
carries "the other two stay within `2 rho0`", so the diameter tends to infinity in kind 2
and cannot come back below a fixed size infinitely often: `J-kind` is sharp, not a guess.

**Machine check of (iii).** The program checks that for a fixed start of unique kind `k`,
over every list of verifier labels in which every accepting verifier carries label `k`
(this is `H_S` at that `x`), the dovetail returns a pair labelled `k`
(`a_start_of_unique_kind_has_one_answer_over_all_accepting_verifiers`), and that two
accepting verifiers of different kinds contradict `H_S`
(`two_accepting_verifiers_of_different_kinds_break_soundness`).

## 3. Theorem V: total verifiers with explicit bounds

**Theorem V, stated in three parts.**

*(Va) Totality.* For each format, `V_F(x, W)` halts on every pair `(x, W)`, `W` any finite
string.

*(Vb) Explicit bound.* Its operation count is at most `Fop(|x|, |W|)`, `Fop` explicit.

*(Vc) Soundness.* If `V_F(x, W)` accepts then `a_F` is the true kind of `x`.

**Proof of (Va).** `V_F` first parses `W`; a string that does not parse is rejected. Then it
executes the finitely many checks of the format. Each check is a terminating finite
computation on the numbers read from `W`: rational comparisons terminate; interval products
are exact rational operations, so they terminate; a polynomial identity is a finite
expansion and comparison; an exact `LDL^T` is Gaussian elimination over `Q`; a box-union
membership is a sort of finitely many endpoints. The one non-obvious check is the
sign/zero test on a linear radical sum or a nested-radical tower (lemmas a2, a4): the exact
zero test is a finite rational computation (all merged coefficients, by a1), and if the
value is nonzero the interval refinement halts because a fixed nonzero real is eventually
excluded. So every run ends. QED, modulo lemma **a1** (hand proof; a program `sorry` only
because totum has no field theory), which is what makes the zero test finite.

**Proof of (Vb).** For the rational operations the counts are explicit and are read from
`W`: one validated Taylor step costs at most `n m p (N+2)^3` interval operations; a
polynomial identity of degree `D` costs at most `C(n+D, D)` monomial checks; an `LDL^T` of
size `r` costs `O(r^3)`; a box inclusion over `k` boxes costs `O(k log k)` comparisons per
coordinate. The sizes `n, m, p, N, D, r, k` are read from `W`, and each interval number is
read from `W`, so the bit size does not accumulate (`t2-finite-checkability-of-witnesses.md`
§1, Theorem 6, read). The product is `Fop`. The **gap** is the sign test: an explicit count
for it needs a lower bound on `|value|` for a nonzero value, that is a *separation* bound on
the algebraic/radical numbers involved. a4 proves the sign exact but records **no bit-size
bound**, so `Vb` is conditional on a4's separation bound. This is the honest reading of the
first pass's note "no bit-size bound" and it is the same quantity the Weil facts of §6
supply for the r3 grid.

**Proof of (Vc) = `H_S`.** Acceptance must imply the true kind. This is `t1`'s obligation,
and it rests on the analytic substrate: `L1` (Claim 1.1 the Taylor recurrence; Picard–
Lindelöf; the interval inclusion theorem), `L2` (the Theorem-2 tube constants `M, C, D` of
the three-body lift), `L7` (the repo's integrator is an instance of the §1 scheme); for the
`P` branch also `Q_P`, `Q_T` and the corrected `L5'`/`Q1`; for `O` also `H_O` or `H_MOS`/
`H_LAM`. None is shown here (`t2-finite-checkability-of-witnesses.md` §§1, 8, read;
`b4-x-integration-effective-t2-t3.md` §§3, 8, read). So `Vc` is a conditional, and it is
the entire content of the program's open step. In the program it is node T1's claim, "every
accepted certificate implies its stated answer", for the verifiers of this list, and it calls
T1's leaves (`J-T1`, §10).

**Correction of the first pass.** The first pass wrote "Theorem V ... rests on L1, L2, L7".
`Va` rests only on a1; `Vb` on the a4 separation bound; `L1, L2, L7` are `Vc`. Totality does
not depend on the analysis.

## 4. The corrected runtime, and the modulus

**Refuted claim.** "The runtime of `D(x)` is a computable function of the shortest accepted
witness length alone." False: `c(x)` also involves the acceptance time and the verifier
index. A `V_j` that takes `T(x)` steps to accept the empty witness has shortest witness
length `0` for every `x`, but `D(x)` takes at least `T(x)` steps; for any unbounded
computable `T` no function of the witness length alone bounds the stage. The program
checks the two-point instance `runtime_is_not_a_function_of_witness_length_alone` (same
shortest witness, stages 1 and 3) and pins the exact stage
`halting_stage_is_the_least_max_of_index_length_and_time`.

**Corrected statement.** `D(x)` halts at stage exactly `c(x) < infinity`. Work at stage `s`
is at most `W(s) = sum_{j <= min(n,s)} E_j(s) * (s + O(1)) * overhead`, where `E_j(s)` is
the number of witnesses of code length at most `s` (finite, computable from `s`, and growing
with it: join `J2`). Total work is at most `sum_{s <= c(x)} W(s)`, hence bounded by a
computable `F(c(x), n, the machine descriptions, the listing cost)`, increasing and
computable as soon as the listing cost is. `F` is a function of `c(x)`, not of `x` through
the witness length alone.

**Two distinct questions, kept apart.**

* *Decidability on `X`.* `D` decides `X` (halts on every `x in X` with the correct kind)
  **iff** every `x in X` has an accepted pair among the list, and `H_S` holds. Coverage is
  `T3`, not `T2`: `t2` does not supply it, and neither does this leaf. So `D` is a
  semidecision, and its decision question is exactly T3.
* *Modulus.* A **modulus** is a computable `M : X -> N` with `M(x) >= c(x)`. A modulus
  exists iff the halting stage of `D` on `X` is bounded by a computable function of `x`.
  With one, `D` run to fuel `M(x)` is a decision with a computable running-time bound; a
  modulus is a *running-time* refinement, strictly more than the bare decidability of `D`
  on `X`. No modulus is proved for any format (`r2-g9-t3-effective-thresholds.md` §§8, 9
  item 5, read). `D` gives no negative information: on an `x` without a certificate it runs
  for ever.

So the runtime is `F(c(x), machine descriptions)`, with `c(x)` data-dependent, and there is
no uniform bound. That is the sense in which T2 is a semidecision and not a decision.

## 5. The exact-input substrate a1–a6 at t = 0

Every verifier reads the exact start `x`. The `t = 0` tests are decided by these leaves
(read), each with its own hand proof:

| Lemma | Claim used here | Status | Open step carried in |
| --- | --- | --- | --- |
| [a1](a1-sqrt-independence.md) | positive rationals with pairwise non-square ratios have `Q`-independent square roots; the exact zero test, **including `E = 0`** | proved by hand | program `sorry` `sqrt_independence` (no field theory in totum) |
| [a2](a2-radical-sign-sound.md) | `radical_sign` is sound unconditionally and halts on a nonzero merged class | proved-conditional | rests on a1 |
| [a3](a3-multiquad-reduction.md) | `K = Q(r_12, r_13, r_23)` has degree `2^k`; the eight monomials **span**, and are a basis only at rank `k = 3` (`q_12 = 2, q_13 = 8` is a rank-2 counterexample to "basis") | proved-conditional | corrected; rests on a1, a2 |
| [a4](a4-sign-tower.md) | exact sign and zero of a nested-radical expression, degree at most `2^n` | proved-conditional | the tower induction is a named sorry; **no bit-size bound** (feeds `Vb`) |
| [a5](a5-kepler-state-table.md) | the exact `t = 0` table (`E`, `E_in`, `u`, `e^2`, `a`, apsides; `Rdot`'s sign rational) | proved-conditional, review gap | `v*` is a named sorry (**not shown algebraic**); the table's completeness for S/R/M/P is unread; the `eps >= 0` case is hand only |
| [a6](a6-parametric-family-qe.md) | membership in a parametric semialgebraic family, for exact rational/tower/algebraic points | proved-conditional | rests on **general Tarski-Seidenberg** (§6) as a named sorry |

`a1` with `E = 0` is the exact input test the `F` branch needs: by a1 the value
`E = sum c_s sqrt(s)` is zero iff every merged coefficient `c_s` vanishes, and the sign is
settled otherwise by rational brackets. That is `t1` Theorem 2, proved. So the initial sign
and the `E = 0` branch need nothing beyond a1–a4. The `a3` rank caveat matters because the
eight-monomial "basis" claim is false at rank 2; the span, not the basis, is what the
verifiers use. `a5`'s review gap does not block the dovetail: the dovetail only needs the
*tests* to be total, and `a5` gives each as an a2/a4 sign test; `v*` being non-algebraic is
recorded, not used.

## 6. The r2-g10 stack

The four textbook leaves the formats call (all read).

* **Tarski-Seidenberg beyond the toy: open.**
  [r2-g10-textbook-tarski-seidenberg-fragment](r2-g10-textbook-tarski-seidenberg-fragment.md)
  is **proved only for the a6 toy** (Lemma F: `exists c (c > 0 and c^2 <= x_1 and c <= x_2)`
  iff `x_1 > 0 and x_2 > 0`, a full hand proof over all reals). The general theorem stays
  the named `sorry` `tarski_seidenberg`; its proof needs Sturm/Sturm-Tarski root counting
  and a cylindrical decomposition. So **a6 is conditional on general Tarski-Seidenberg**,
  and the correction stands: the a6 toy never needed it, only general a6 does.
* **Interval Newton contraction on `N(X) cap X`: proved, corrected.**
  [r2-g10-textbook-interval-newton-crossing](r2-g10-textbook-interval-newton-crossing.md)
  refutes three claims and proves the corrected ones: `t* in N(X) cap X` (**not**
  `N(X) subset X`; exact counterexample `g = t + 9 t^3`, `X = [-1, 2]`); a linear
  contraction `width(N(X) cap X) <= width(X)/2` independent of `m/M`; and the quadratic
  `width(N(X)) <= (L/(2m)) width(X)^2`. The two `sorry`s are the mean value and intermediate
  value theorems. What P1/S2 must supply is `H2`: `g' >= m > 0` on the whole window, not at
  `t*` alone.
* **Validated enclosure width recursion: refuted, then corrected.**
  [r2-g10-textbook-validated-enclosure-width](r2-g10-textbook-validated-enclosure-width.md)
  refutes the literal `w_N <= exp(L T)(delta + N eps + C h^p T)` bound (an exact plane
  counterexample, one step, any order) and proves the corrected rate `L + D h^p + K rho`;
  `N eps -> 0` is necessary. This is what P1/S2 use for `eps_N -> 0`.
* **Weil height to degree `16 d_F`: reduced.** The rational and quadratic case is proved in
  [r2-g10-textbook-weil-height-facts](r2-g10-textbook-weil-height-facts.md), but the r3 grid
  needs degree up to `16 d_F`, so the special case does **not** cover it. The general
  algebraic facts stay one named `sorry` `general_algebraic_weil_facts` (product formula,
  Mahler-measure form of the height, independence of the field). This is the same
  separation-bound input as a4's missing bit-size bound in `Vb`: a lower bound on a nonzero
  algebraic value is a height statement.

## 7. P1 certified prefix and S2 transversal exit / launch propagation

* **P1 ([p1-certified-prefix](p1-certified-prefix.md)): gap.** Soundness of the certified
  prefix `CERT` is conditional on Picard–Lindelöf, Gronwall and interval Newton (named
  `sorry`s) and on correct directed rounding; completeness is only a hand sketch, because
  the Gronwall step for the interval algorithm itself is not shown, and `HIT` completeness
  is not claimed. `CERT` gives an exact finite past `[0, T]` with a floor `> d`, a certified
  count of passes, and an enclosure of each crossing state — never an exact state, so it
  cannot by itself prove P2 equality. The regularisation step independent of `d`, and the
  `delta^{3/2}` bounds, are **withdrawn**. There is **no step-count modulus**, so it gives
  the `F_P` format its finite chain but no bound on the chain's length.
* **S2 ([s2-transversal-exit-section](s2-transversal-exit-section.md)): gap.** Claim A is
  **wrong** as written (a label switch makes `R` jump, crossing every `S` strictly between
  the before and after values); it needs a new hypothesis **(H-jump)**. With that, the
  three-way dichotomy, the analytic exit map and its derivative formula hold under
  **(H-lab)** and **(H-simple)**. A single good `S` for a *family* of orbits (D2) and
  effectivity (D3) are open, named `uniform_transversality_bound_for_family_of_launches`.
  This is the launch propagation the `F_B` format needs and does not have.
* **a7 ([a7-section-propagation](a7-section-propagation.md)): reduced.** Reading (a) is
  false as stated; the exact version is Theorem 1 (integral saturation, semialgebraic by
  a6), expected empty for the floor/margin certificates. Reading (b) is Theorem 2,
  conditional on the validated-enclosure `sorry`. Boundary starts are open (`H-bd`).

None of these returns a certificate for the next launch from a set of states. For the
dovetail that is sound but not complete: `D` still halts on any `x` for which a P1/S2
witness is found, at stage `c(x)`.

## 8. Named constants, effective thresholds, and the dovetail modulus

**Constants** (from `t2-finite-checkability-of-witnesses.md` §8, read):

| Name | Meaning | Status |
| --- | --- | --- |
| L1 | Taylor recurrence, Picard–Lindelöf, interval inclusion | textbook sorries, feeds `Vc` |
| L2 | Theorem-2 constants `M, C, D` on the three-body tube `K` | open, feeds `Vc` |
| **L3** | a barrier or closed graph exists for the sets S, R, M need | **coverage; delegated** |
| L6 | uniform estimates as `b -> 0` for the O-format family (O1, O3) | open, feeds `Vc` |
| L7 | the repo's integrator is an instance of the §1 scheme | open, feeds `Vc` |
| L5' | a rational P start on a real algebraic invariant variety of codimension `>= 2` in `W^s` | open; corrected by `Q1` (§9) |
| Q_P, Q_T | parabolic-infinity stable set; transverse homoclinic | quoted, not read; feeds `Vc` |

**Effective thresholds** (from `r2-g9-t3-effective-thresholds.md` §7, read). H-AVG is
**discharged as effective** (the Kepler primitive `W` is a closed-form trigonometric
polynomial, so the constant is the sup of an explicit expression on a box; `C_W <= 196`
checked). The rest stand: **H-CLK** (effective clock order `p_eff`) PI; **H-EINF** (certified
`eta <= e_inf/2`) open; **H-MOS** (rational `e_0 > 0`, computable `m_bar(e) >= m(e)`) PI;
**H-LAM** (note-39 constant `C`) open; **H-CONV** (rationals `K, T0, S0`) open; **H-H**
(`S*(H)` computable) open; **H-H2** (certificate of P2's hypothesis `(H)`) open. Theorem 5
of that leaf makes explicit-expression compactness constants effective, and Theorem 2 shows
a soundness proof is a computable test exactly when its thresholds have computable
majorants. So the "yes" rows give a program; the PI/open rows do not.

**Dovetail modulus.** None is proved for any format (as in §4: `r2-g9-t3` §8). A time bound
for the dovetail needs a bound on the size of `w` in terms of `x`, which is a modulus, and
no modulus is proved. So `D` is a semidecision with **no uniform running-time bound**, its
runtime is `F(c(x), machine descriptions)` with `c(x)` data-dependent.

## 9. What this gives for T2 and T3, and the precise obstruction

Given `Va` (totality), `H_S` (`Vc`), the partition (P1) and the standard joins `J1`, `J2`:

* For a fixed finite verifier list, `D` is a semidecision. It halts with a correct, unique
  answer on every `x` that has an accepted witness, at stage exactly
  `c(x) = min max(j, |w|, t_j(x, w))`; it runs for ever on every `x` that has none. No branch
  waits for a failed search to terminate. (This is Theorem D, and it is unconditional except
  for `H_S`.)
* `D` gives no negative information. It does not supply T3.

**The obstruction, stated precisely.** `D` decides the kind on `X` **iff** every `x in X`
has an accepted witness for its kind. That is exactly T3 (`b4-x-integration-effective-t2-t3.md`
§6, Theorem E, and `r2-g9-t3-coverage-reduction` Theorem A, both read): a decision method on
`X` exists iff `B, P, O` are each `r.e.` relative to `X`; equivalently each is `Delta_1`
relative to `X`. By [CORE-c4-t3.md](CORE-c4-t3.md) (read) the coverage half is open and
reframed: for the planar problem at a non-Euler rational level, under reduced Herman on the
level of all integrals, no semialgebraic verifier accepts a rational start with
`V_x = M_full` through an acceptance set of codimension at most 1, and off the special strata
the core is the arithmetic statement `H0(M_c)` (no rational start of `X` has an orbit Zariski
dense in its level). The `P` obligation is `Q1` (kind `P` has a rational point) together with
"every rational `P` point is thin", not the existence of one witness
(`b4-x-integration-effective-t2-t3.md` §8, read). So **this leaf cannot be closed by any
refinement of the dovetail or the verifiers**: the missing step is coverage, which is T3 and
is open. `L3` (a barrier or closed graph for the sets S, R, M need) is the same obligation in
format terms and is delegated.

Two further honest readings of CORE-c4-t3 (hand, not a proof here): the obstruction may be
empty, because no rational start with `V_x = M_full` is known; and `X ∩ Q^N` includes starts
with irrational mutual distances, which the lifted-rational frame does not cover.

**What would close this leaf**, exactly: (a) `H_S` for every format (`Vc`), i.e. `L1, L2,
L7` and the `P`/`O` inputs; (b) coverage, i.e. T3; (c) for the effective runtime `Vb`, the a4
separation bound. None is supplied here. No node closes.

Honest one line: the dovetail and the totality of the verifiers are proved (totality modulo
the hand lemma a1), `H_X` is now a theorem, and both the answer's soundness (`H_S`) and the
coverage that would make `D` a decision remain open.

## 10. Joins and sorries collected

Hand joins (no program checks them): `J-T1` (2026-12-17: `H_S` is the claim of node T1 of
`LEAF_B.md` for the verifiers of this list, so `soundness_of_a_verifier_is_the_t1_obligation`
calls the theorems that T1's four leaves call in the tree, and rests on their named `sorry`s;
that the four leaves together give T1 is the join of `node_t1` in `tree/node_d.totum.py`;
note that `b4-t-termination-soundness-ledger` reads the classes of `t1-hypothesis-ledger` as
completeness, so `H_S` may rest on more than it needs, never on less); `J1` (step-bounded simulation is a computable total
predicate — an elementary fuel-counter loop, not a citation); `J2` (witness lists of code
length at most `s` are finite, computable from `s`, growing with `s`); `J3` (the general
dovetail proof; the program checks only the small-shape schedule); `J-kind` (the prose kinds
are the split/limsup-liminf branches); `J4` (`H_S` is a hypothesis here, the t1 obligation);
`J5` (source read status). Inherited and named in their leaves: a1's hand proof; a2's
reliance on a1; a3's span-vs-basis correction; a4's tower induction and missing bit-size
bound; a5's `v*` and table completeness; a6's Tarski-Seidenberg; the r2-g10 `sorry`s (MVT,
IVT, width recursion, Weil); P1's Picard/Gronwall/interval-Newton and its missing
completeness and modulus; S2's (H-jump), (H-lab), (H-simple) and the missing uniform
transversality bound; a7's validated-enclosure `sorry` and `H-bd`.

Sorries of the program: none of its own since 2026-12-17. `--sorries` lists the six of T1's
leaves, on which `soundness_of_a_verifier_is_the_t1_obligation` (`H_S`) rests (`J-T1`): one in
the soundness ledger, two in the sign and equality verifier, two in the hypothesis ledger, one
in the induction over trips. Before, it listed `H_S` alone as one `sorry`. `H_X` is no longer a `sorry`; it is proved as P1
(`the_three_kinds_are_pairwise_disjoint_and_cover`).

**Sources, and whether I read them.** Read in this session: `CONTINUE.md`; `LEAF_B.md`
(T rows); `three_bodies/leaves/README.md`; `ROUND2.md` (g9-t3 rows); `CORE-c4-t3.md`;
`t2-dovetail-semidecision.md`; `t2-finite-checkability-of-witnesses.md`;
`b4-x-integration-effective-t2-t3.md` (§§1–9); `r2-g9-t3-effective-thresholds.md` (head and
the threshold table); `r2-g9-t3-coverage-reduction.md` (headers);
`r2-g10-textbook-{tarski-seidenberg-fragment, validated-enclosure-width, weil-height-facts}.md`
(heads); `a5-kepler-state-table.md`; `a6-parametric-family-qe.md` and its program;
`fact_what_is_left.totum.py` (the split and the theorem docstrings); `general_theorem.totum.py`
(the T docstrings). **Quoted only, not read** (nothing here rests on them): Rogers and Sipser
(recursion theory — the program does not cite them); Tarski 1951, Collins 1975,
Bochnak–Coste–Roy (via a6); Bombieri–Gubler, Waldschmidt (via the Weil leaf); Moore, Lohner,
Neumaier, Tucker (via the r2-g10 leaves); McGehee, Robinson, Baldoma–Fontich–Martin,
Moeckel, Guardia–Martin–Paradela–Seara (via `Q_P`, `Q_T`); Chazy 1922, Marchal–Saari 1976
(via `fact_what_is_left`). Each quoted-only source supports a named `sorry` or a status word
read from a leaf that read it, and no step of this leaf rests on its wording.

## 11. Checks

```
cd -- "<worktree>" && uv run totum three_bodies/leaves/b4-t-termination-finite-validation-dovetail.totum.py
  -> dovetail checked on 9 keys, 4**9 acceptance tables; the three kinds partition 10 size pairs
  -> not finished (12 theorems; resting 1 on sorry)

uv run totum --sorries three_bodies/leaves/b4-t-termination-finite-validation-dovetail.totum.py
  -> not finished (12 theorems; resting 1 on sorry)
     theorem 'soundness_of_a_verifier_is_the_t1_obligation'
       to show: H_S from t1: acceptance of a witness by a format verifier implies the true kind

uv run ruff check        three_bodies/leaves/b4-t-termination-finite-validation-dovetail.totum.py  -> All checks passed!
uv run ruff format --check three_bodies/leaves/b4-t-termination-finite-validation-dovetail.totum.py  -> 1 file already formatted
```

The full test suite, `pytest` and `--sorries` on `general_theorem.totum.py` were not run
here; they belong to the final judge, and no file outside this leaf changed. No float run is
used for any claim.

2026-12-17 (`J-T1`), totum 0.6.0: `--sorries` gives `not finished (12 theorems; resting 1 on
sorry, 1 on assumptions)` and lists the six `sorry`s of T1's leaves, each waiting for
`soundness_of_a_verifier_is_the_t1_obligation`. The program now loads T1's four programs.
