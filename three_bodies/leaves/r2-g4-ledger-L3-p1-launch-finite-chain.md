# L3: P1.LAUNCH is a finite chain of L1 and L2

Serves `g4-ledger`. Kind: reduction. Program:
`r2-g4-ledger-L3-p1-launch-finite-chain.chem.py` (5 theorems; 2 rest on
named sorries, 2 on `each` assumptions inside loop proofs).

## Status

**proved-conditional.** On two hypotheses, L1 and L2 (stated in
section 1, not shown here), P1.LAUNCH is checked on this exact x by a
finite chain. The induction is a hand proof (section 3). The chem file
shows only the bookkeeping. The statement needs three corrections to be
exact (section 2). It does not shrink class L as far as the task hoped
(section 5).

## Joins by reading, and sources

Joins made by reading, not checked by any program:

* J1. The induction on the chain (section 3) is by hand. The flow, the
  crossings and the admitted set are not modelled in chemlean.
* J2. "Entire past since launch" in the P1 row of `LEAF_B.md` means the
  orbit of x on `[0, t_k]`, from the exact start. I read it so. The row
  does not define "launch".
* J3. L1 and L2 are not in the repo as named statements. I define them
  in section 1 from the wording of class L in `t1-hypothesis-ledger.md`
  and from the task. They are assumptions of this lemma.
* J4. The witness is finite because it lists k boxes and k times. That
  is true by definition of the witness and of "last outward crossing at
  a finite time". Nothing is shown about the true orbit having such a
  crossing.
* J5. V_P is an abstract verifier. Its code is not in the repo. I fix
  only what accept(P) must entail (section 1).

| Source | Status |
| --- | --- |
| `LEAF_B.md`, P1 row and the P, O, termination table | read |
| `t1-hypothesis-ledger.md`, sections 5 and 6 (class L, rows P1.LAUNCH, S2.NEXT_LAUNCH, M1.REENTRY_LAUNCH) | read |
| `p1-certified-prefix.md`, header only (status, joins, sources) | read in part; its `CERT` is what L1 would be |
| `t1-hypothesis-ledger.chem.py` | not read; only its md |
| Moore, Lohner, Picard-Lindelof, Gronwall | not read, not used |

## 1. The statement, made precise

Fix x exact with E < 0. Let `X(t)` be the true orbit. Write `S` for the
outer sphere (the crossing section) and "outward crossing" for a time
where the orbit meets S going out.

**Witness w.** A number k >= 1, times `t_0 = 0 < t_1 < ... < t_k` given
as validated intervals `T_i`, and boxes `B_0, ..., B_k`. `B_0` is the
exact start x. `B_i` is a box meant to contain `X(t_i)`.

The intervals are strictly ordered: `sup T_{i-1} < inf T_i` for every
i, and the verifier checks this. Without it `t_i = t_{i-1}` is possible,
the same crossing is listed twice, (c) is vacuous on an empty interval,
and "exactly `t_1..t_i`" in Q(i) fails (the claim of admission would
still hold, but k would not count crossings).

**L1 (hypothesis).** For each i from 1 to k, V_P holds a validated
enclosure of the true flow from `B_{i-1}` to `B_i`. Its content:

* (a) for all t in `T_{i-1}` to `T_i`, `X(t)` lies in a stated tube;
* (b) there is a time `t_i` in `T_i` with `X(t_i)` in `B_i` and
  `X(t_i)` on S going out (existence, by the check, not assumed);
* (c) **next**: there is no outward crossing of S in the open interval
  `(t_{i-1}, t_i)`.

Item (c) is my addition. The task says "to the next outward crossing".
Without (c) the lemma is weaker (section 2, point 2).

**L2 (hypothesis).** For each i, `B_i` lies in the admitted set. That is
the exact test that the launch from `B_i` meets the hypotheses the
rows S1, S2, R, M need (for example, S1.LAUNCH).

**P1.LAUNCH on x (the claim).** Every launch of the true orbit on
`[0, t_k]` is admitted, and `X` on `[0, t_k]` is enclosed.

**V_P(x, w) = accept(P)** is taken to entail: for every i, L1 and L2 as
checked, and `B_k` feeds P2 and P3.

## 2. Three corrections to the statement

1. **"Admitted" must refer to the true orbit.** L1 must enclose the true
   flow, not an approximating orbit. This is the same point as in the
   class L text of the ledger. If an enclosure is of a nearby orbit, the
   claim is about that orbit, not x.
2. **"Every launch used" is only "every launch in the chain" unless
   L1(c) holds.** Take L1 without (c). Then an outward crossing may sit
   inside a tube and have no box and no L2 check. The chain then admits
   the launches `B_i`, and the claim "the entire past is admitted" is
   false as written: the skipped launch is in the past and unchecked.
   So (c) is needed for the claim as the row words it. With (c), the
   chain lists all launches. Without it, the lemma proves only: X is
   enclosed on `[0, t_k]` and the chain launches are admitted.
3. **The index k is not the trip count of x until (c) holds,** and even
   then only for outward crossings of S, not for trips in the sense of
   the M and S rows (which may count other events). I do not claim they
   agree.

## 3. Proof (by hand)

**Claim.** If V_P(x, w) = accept(P) with L1 and L2 as in section 1, then
for every i from 0 to k:

* `Q(i)`: `X` on `[0, t_i]` lies in the union of the tubes of steps
  1 to i; `X(t_i)` is in `B_i`; `B_0, ..., B_i` are admitted; and the
  outward crossings of `X` on `[0, t_i]` are exactly the `t_1, ..., t_i`
  (if `X` crosses outward at 0, count it as `t_0`; see J2).

*Base, i = 0.* `X(0) = x` in `B_0`, which is exact. `B_0` is admitted by
A.FAM (an exact test, ledger row A.FAM, CHK). Interval `[0, 0]` has only
the crossing at 0, if any.

*Step.* Assume `Q(i-1)`. L1(a) encloses `X` on `[t_{i-1}, t_i]`, and the
union with the tubes before it covers `[0, t_i]`. L1(b) puts `X(t_i)` in
`B_i` and says `t_i` is an outward crossing. L1(c) says there is none
strictly between. The old crossings were `t_1, ..., t_{i-1}`, so the new
list is `t_1, ..., t_i`. L2 admits `B_i`. This is `Q(i)`.

*End.* `Q(k)` is the claim. The only use of x being exact is `B_0`.
There is no use of any existence statement about the orbit beyond what
L1(b) checks. So the result is a **soundness** statement: accept
implies the claim. Nothing is said when V_P does not accept.

**The check is finite.** V_P does 2k tests (L1 and L2 at each step) plus
the P2 and P3 inputs at `B_k`. Each is a finite exact computation by the
hypotheses. So P1.LAUNCH is CHK on this x, with the ledger's meaning:
a check on this exact x is in the verifier.

**Does it need the orbit to have crossings?** No. If the orbit never
meets S going out, then L1(b) fails at some step and V_P rejects. If it
meets S but the enclosure is too coarse, L1 fails and V_P rejects.
Rejecting is not a claim that there is no crossing. This is the
direction of soundness: **accept only after the check**. The reverse
(completeness: if the orbit has k outward crossings, a chain exists) is
**not claimed** and may fail (section 4).

## 4. What is not claimed

* **Completeness.** If an outward crossing is tangent to S (radial speed
  0 there) then L1(b) cannot certify a transversal crossing by an
  enclosure. This is a boundary start; the ledger says exact equality
  tests are class E. No chain exists for it by this method, though the
  orbit has the crossing.
* **No bound on k in advance.** k is part of the witness. The size of the
  witness, and the work to check it, grow with k. Time does not bound k:
  trip times can shrink. The chem file shows `s_n < 2` for all n with
  `tau_n = 2^-n` (theorem
  `the_length_of_a_chain_is_not_bounded_by_the_time_it_reaches`), so a
  chain of any length can fit inside bounded time unless a least trip
  time holds. With a least trip time `tau0`, then `n <= e / tau0`
  (theorem `a_chain_with_a_least_trip_time_has_length_at_most_time_over_that_time`; the program
  shows `e >= n tau0`, and `n <= e / tau0` is one division by hand), but
  `tau0` is itself a hypothesis (the (b2) of the invariant-set leaf).
  For T2 (dovetailing by code length), a witness of any length k is one
  string, so each accepted x has some finite witness. That is all T2
  needs.
* **Existence for T3.** That every x of the branch has some accepting
  witness is T3. Not shown. The lemma neither helps nor hurts it.
* **B_k is not shown to be the last outward crossing.** The witness
  proves the past up to `t_k` and that `B_k` is admitted. It does not
  prove that no outward crossing follows `t_k`. P1 asks for the *last*
  outward leg; that part is Z/K or P2/P3, not this lemma. The lemma only
  gives the verified past of whichever crossing the witness ends at.
* **No claim for the infinite tail.** Everything after `t_k` is outside
  the witness (section 5).

## 5. What this does to class L

Class L in the ledger has three rows: S2.NEXT_LAUNCH, M1.REENTRY_LAUNCH,
P1.LAUNCH.

* **P1.LAUNCH** moves from OPEN to CHK **if** L1 (with (c)) and L2 hold
  as stated. The finite part is reduced to them. Corrected reading: it
  is a chain over the finite past only. So it is *conditional on L1 and
  L2*, which are themselves the content of S2.NEXT_LAUNCH at one step.
  I do not call the row discharged. I say it is reduced to L1 and L2
  with no further hypothesis (the induction needs nothing else).
* **S2.NEXT_LAUNCH and M1.REENTRY_LAUNCH** are the same one-step
  statement. If a finite witness suffices, they are discharged the same
  way. If they must hold for **all** trips of an orbit with infinitely
  many (STAY re-entries, SWINGING), no finite k covers them. Iteration of
  L1 and L2 gives each finite prefix, and the infinite claim is not a
  limit of the prefixes. It needs an invariant (class K, the induction of
  `t1-invariant-set-induction`), where one margin holds for all trips. So
  class L shrinks to: L1 and L2 at one step, plus the infinite cases
  which are K. This agrees with the task's hope that L is cut down to
  STAY and SWINGING, but the cut is made by K, not by L.
* **Direction.** P1.LAUNCH needs "accept implies claim". The ledger text
  "produce in finitely many exact steps a certificate that the next
  outward launch lies in the admitted set" is the soundness direction
  too. Whether a certificate exists is T3, not L.

## 6. What is shown, what is not

Shown (program): the bookkeeping of the chain (one launch admitted per
step, time moves forward, count equals witness length), the no-bound
example, and the least-trip-time bound.

By hand: Q(i) by induction (section 3), the three corrections of section 2.

Not shown: L1, L2 (hypotheses), that any x has an accepting witness
(T3), completeness (section 4), any statement past `t_k`, that the
chain index agrees with the M and S trip index (section 2, point 3).
`--sorries` lists exactly two: `the_chain_claim_on_real_orbits` and
`l1_and_l2_themselves`.
