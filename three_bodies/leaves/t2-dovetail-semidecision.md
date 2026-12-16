# T2: the dovetailed search is a semi-decision

Serves node T2 of [LEAF_B.md](../../LEAF_B.md). Textbook computability, kind: standard.

## Joins made by reading, and sources

- Source: Rogers, *Theory of Recursive Functions and Effective Computability*; Sipser,
  *Introduction to the Theory of Computation* (enumerators, dovetailing). **Named, not read.**
  Nothing here rests on them. The proof below is self-contained.
- Read: only the T1, T2, T3 rows and the tree of LEAF_B.md. I did not read `general_theorem.totum.py`
  or the t1 or t3 leaves. What "answer", "sound" and "the three outputs" mean is taken from the task
  text and from LEAF_B.md (outputs B, P, O in Q).
- Hand joins (no program checks them):
  1. A step-bounded run "V_j(x,w) accepts within s steps" is a computable, total test in
     (j, x, w, s). This is a universal machine with a fuel counter. It is standard.
  2. For each s the list of witnesses of code length at most s is finite and computable from s,
     and the lists grow with s (every witness appears from some s on).
  3. Soundness S(V_j) is the statement from t1. It is a hypothesis (H_S) here.
  4. Disjointness of the answers on the domain is a hypothesis (H_X) here. See (iv). It is now
     shown in [b4-t-termination-finite-validation-dovetail](b4-t-termination-finite-validation-dovetail.md),
     Proposition P1, modulo its reading join J-kind.
- The totum file [t2-dovetail-semidecision.totum.py](t2-dovetail-semidecision.totum.py) checks the
  schedule arithmetic exhaustively on all 4096 tables of a small shape. It is not the general proof.
  It has no sorry of its own. It takes H_S, an open step, and H_X, a theorem, from
  `b4-t-termination-finite-validation-dovetail.totum.py`, whose H_S is the same hypothesis.

## Setting

Fix n verifiers V_1..V_n. A verifier is a machine on pairs (x, w). "V_j(x,w) accepts" means the
machine halts in the accepting state. Rejecting and looping are both "does not accept".
Write t_j(x,w) for the number of steps until acceptance, and t_j(x,w) = infinity if it does not accept.
Each V_j is tied to an answer a_j (one of the outputs). Let |w| be the code length of w.

D(x): for s = 1, 2, 3, ...; for j = 1..min(n, s); for each witness w with |w| <= s in a fixed
order (shortlex); run V_j(x,w) for s steps. If it accepted, return (j, w) and stop.

D is a program. Each stage s does finitely many step-bounded runs, so each stage ends.
The only way D fails to halt is to pass through every stage.

## Lemma 1 (when the stage finds a pair)

V_j(x,w) is found at stage s if and only if j <= s, |w| <= s and t_j(x,w) <= s.
Proof. Stage s tests exactly the triples with j <= min(n,s) and |w| <= s, for s steps. A run
accepts within s steps iff t_j(x,w) <= s. QED.

Define the cost index c(j,w) = max(j, |w|, t_j(x,w)) and s* = min of c over all pairs.
(s* = infinity if no pair accepts.) By Lemma 1, no stage below s* finds anything, and stage s*
finds some pair whose c equals s*.

## (i) Halting

Claim. If some V_j(x,w) accepts, D(x) halts and returns an accepted pair.
Proof. Then s* is a finite number. Stages 1..s* each end. At stage s* the pair with c = s* is
tested, so D returns at a stage at most s*. By Lemma 1 nothing is returned earlier than s*,
so D returns exactly at stage s*. A returned pair passed the test, so it accepts. QED.

The pair returned is the first one in scan order (j ascending, then w in shortlex) among those with
c(j,w) <= s*. Equivalently, among pairs with c = s*.

## (ii) Correctness when it halts

Claim. Assume every V_j that accepts on x is sound: acceptance of (x,w) by V_j implies a_j is the
true answer for x (hypothesis H_S, from t1). If D(x) halts and returns (j,w), then a_j is the true answer.
Proof. D halts only by returning a pair that the step-bounded test saw accept. That V_j accepts on
(x,w). By H_S, a_j is the true answer. QED.

Notes. (a) Soundness is needed only for the pair actually returned, but D cannot know which
that will be, so one assumes it for all V_j that accept on x. (b) It is the acceptance that must
be sound, not "V_j outputs a_j when it halts". A V_j that loops or rejects says nothing and
needs no property.

## (iii) Non-halting

Claim. D(x) does not halt iff no V_j accepts on any w.
Proof. If some pair accepts, D halts by (i). Conversely if D halts it returned an accepted pair
by (i). So halting iff some pair accepts. Negate. QED.

This is a semi-decision for "a certificate exists". It is a decision for the question
"which answer" only when every x has a certificate. That is T3, not shown here. D gives no
negative information: on an x without certificate it runs for ever and cannot say so. Hence
"no branch waits for a failed search" is true in this sense: a failed search of one V_j (loop,
reject, or no accepted witness) never delays another V_j' that has an accepting witness. D
waits only when every search fails.

## (iv) Uniqueness of the first-found answer

As stated, (iv) cannot be proved from computability alone. It needs a hypothesis.

Claim. Let H_X: on the domain (no hit, E < 0) the answers B, P, O are pairwise disjoint as
properties of x. Assume H_S. Then for every x in the domain, every accepted pair on x has
the same answer. In particular the pair D returns does not depend on the scan order for its answer,
and the output of D is a function of x only.
Proof. Let (j,w) and (j',w') both accept on x. By H_S, a_j and a_j' are true answers for x.
By H_X, x has at most one true answer, so a_j = a_j'. QED.

Remarks.
- D is deterministic, so it already gives one pair per x. What (iv) adds is that every possible
  scan order gives the same answer. Without H_X two sound verifiers might certify two true answers and
  the answer would depend on the order.
- H_X is a statement about the classification (LEAF_B.md, Q: "the alternatives are B, P and O"), not
  about D. I did not read its proof. It was here as H_X, in the totum sorry. The program now
  takes it from the sibling leaf's P1.
- If "true answer" is defined as the unique output of a classification theorem, H_X is part of
  that theorem. The mismatch to check is whether B, P, O are defined so that they exclude
  each other (bounded diameter, zero-speed escape, unbounded returns with finite liminf).
  Second-pass read of the docstring of `what_goes_on_for_ever_is_one_of_three_kinds`: kind 1
  (stays within some size) excludes kinds 2 and 3 (unbounded). Kinds 2 and 3 exclude each other
  only if "one leaves" in kind 2 means its distance tends to infinity, so that the size does not
  return below a fixed bound. The docstring says "leaves, and its speed tends to 0" and does not
  say the distance tends to infinity. So H_X is plausible but is a read, not a shown, join, and
  the docstring does not state it. The same read applies to P versus O in Q.
- Domain caveat. H_S and H_X are statements about x in the no-hit, E < 0 domain. D does not test
  membership of that domain. For an x outside it (a hit orbit, or E >= 0) acceptance by a V_j
  has no guaranteed meaning unless t1 soundness is unconditional. So (ii) and (iv) are claims
  for x in the domain only.

## Non-total verifiers are allowed

Claim. Lemmas (i), (ii), (iii) hold for any V_j, including ones that loop on some or all (x,w).
Proof. The only property of V_j used is that "accepts within s steps" is decidable, hand join 1.
It is decidable for any machine, total or not, since it is a bounded simulation. A looping run
is cut off at s steps and counted as not accepting at that stage. At a larger stage it may be run
longer, and if it accepts at time t it is found by stage max(j,|w|,t). If it never accepts it is
never found and does not harm other tests. QED.

What is **not** allowed: a V_j whose acceptance is defined by a limit that cannot be seen in finite
time (for example "accepts if it has not rejected by time infinity"). Acceptance must be a halting
event. This is the T2 requirement "check each returned witness in finitely many operations".

## Runtime bound: the claim as stated is false, and the corrected statement

The task says the runtime of D(x) is bounded by a computable function of the length of the
shortest accepted witness only. This is wrong in two ways.

1. The halting stage s* = min over accepting pairs of max(j, |w|, t_j(x,w)) depends on the
   acceptance time t as well as the witness length. A V that takes T(x) steps to accept the
   empty witness has shortest witness length 0 for every x, but D(x) takes at least T(x) steps.
   If T is any unbounded function (e.g. slow-growing computable), no function of the witness
   length alone bounds it. The totum file checks a two-point instance: same shortest witness,
   halting stages 1 and 3 (`runtime_is_not_a_function_of_witness_length_alone`).
2. The shortest witness need not be the one found first, and the verifier index j matters.

Corrected statement. Let c(x) = s* as defined above. Then D(x) halts at stage exactly c(x) when
c(x) < infinity. Work per stage s is at most

    W(s) = sum over j <= min(n,s) of E_j(s) * (s + O(1)) * overhead,

where E_j(s) is the number of witnesses of code length at most s (assumed finite, computable
from s, and the cost of listing them is added). Total work is at most the sum of W(s) for
s <= c(x). So the runtime is bounded by a computable function F of the triple
(c(x), n, the enumeration cost), in particular of c(x) and the machine descriptions. F is
increasing and computable as soon as the enumeration cost is.

Special cases.
- If every V_j is total with a computable time bound tau_j(|x|, |w|) when it accepts, then
  c(x) <= max(n, min over accepting (j,w) of max(|w|, tau_j(|x|,|w|))). Then the runtime is bounded
  by a computable function of |x| (the size of the input x) and the shortest accepted witness
  length. Both are needed.
- Dependence on x is real. For a computable bound in the witness length alone one needs a
  uniform time bound independent of x, which none of these verifiers is claimed to have.
- The cost is for the whole search. It says nothing about how large the shortest witness is as a
  function of x. The terms "ineffective thresholds" of T3 sit exactly there.

## What this gives for T2 and what remains

Given H_S (from t1), H_X, hand joins 1 and 2: for a fixed finite verifier list on the domain,
D is a semi-decision procedure. It halts with a correct, unique answer on every x that has an accepted
witness. It runs for ever on every x that has none.

To get a decision method on the whole domain one still needs T3: every x has an accepting
witness for some V_j in the list. Without T3 there is no finite run that says "no answer".
T2 does not supply T3 and does not pretend to.

## Status

- (i), (iii), the non-total statement: proved (modulo hand joins 1 and 2).
- (ii): proved, conditional on H_S.
- (iv): proved, conditional on H_S and H_X. H_X is shown in the sibling leaf (P1, modulo J-kind).
- Runtime claim "computable function of witness length only": **refuted**. Corrected form above.

## Sublemmas still open, named

- H_S: S(V_j) for every verifier in the list. It is the t1 leaf.
- H_X: closed by the sibling leaf's P1, modulo J-kind (that the prose kinds of
  `general_theorem.totum.py` are its three branches).
- Hand joins 1 and 2 (a universal step-bounded simulation; finite computable witness lists).
