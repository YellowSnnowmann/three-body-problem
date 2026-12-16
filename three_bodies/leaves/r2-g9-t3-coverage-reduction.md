# r2-g9-t3: what "a certificate for every start" means

Node g9-t3, kind reduction. Status: proved, conditional on the trichotomy
hypothesis (J3) and on the textbook step J5. Nothing about the dynamics is
proved here. Completeness is not shown for any kind: it is the open half.

## Joins made by reading, and sources

- J3. Hypothesis, hand join. The Chazy trichotomy: X = B u P u O, disjoint
  (r2-g9-t3-chazy-partition). Not proved here. In the `.totum.py` it is the
  sorry `chazy_trichotomy_on_X`.
- J5. Hand join. "There is w with V(x,w), V decidable" is the same as "a
  program halts on x exactly then" (run w = 0, 1, 2, ...). Textbook. Sorry
  `witness_search_is_semidecision`. The finite model uses accepted sets in
  place of witnesses.
- J6. Hand join. Rational tuples are coded by whole numbers by a fixed
  computable bijection, so "decidable V(x,w)" makes sense.
- Sources. three_bodies/leaves/t3-necessary-semidecidability.md, Theorem 1
  and Corollary 2: read. LEAF_B.md, T3 row: read. Textbook recursion theory
  (dovetailing, Sigma_1 = r.e.): quoted from memory, no text opened.
  Nothing rests on any paper.

## 1. Definitions

X is the promise set (rational tuples with E < 0, no hit for t >= 0, no
escape with positive limit speed). A method may do anything off X.

Assume J3: B, P, O are pairwise disjoint and their union is X.

A *certificate scheme* is three decidable relations V_B, V_P, V_O on
(start, witness). The *accepted set* of kind K is A_K = { x : there is w with
V_K(x,w) }. It is a subset of all rational tuples, off X as well.

- *Complete on X*, for K: every x in K is in A_K.
- *Sound on X*, for K: every x in A_K that is in X lies in K.
  (Not asked: any statement about x off X.)
- *T3* is: a scheme that is complete and sound on X for all three kinds.
- *Sigma_1 relative to X*, for a set K inside X: there is a decidable V with
  K = X n A, where A = { x : there is w V(x,w) }. This is the same as
  "complete and sound on X" for that one kind. It is the definition of
  T3 for one kind, restated.

## 2. The reduction

**Theorem A (T3 iff three Sigma_1 sets).** Assume J3. These are equivalent.

1. T3: a scheme complete and sound on X for B, P, O.
2. B, P and O are each Sigma_1 relative to X.
3. A decision method on X: a program f, total on X, with f(x) the kind of x
   for every x in X. Moreover f can be computed from V_B, V_P, V_O.

*Proof.* (1 <=> 2). By the definitions of Section 1: "Sigma_1 relative to X"
for K says K = X n A_K for a decidable V_K. That is complete and sound on X
for K, because K inside X gives K = X n A_K iff (K inside A_K and X n A_K
inside K).

(1 => 3). Enumerate pairs (K, w) in a fixed order. On x, return the kind K of
the first pair with V_K(x,w). Let x be in X. By cover, x is in some kind K0.
By completeness some V_K0(x,w) holds, so the search halts. By soundness the
first hit (K, w) with V_K(x,w) has x in K, since x in X. By disjointness, K =
K0. So f(x) is the kind of x.

(3 => 2). Given f, let V_K(x,w) say "f halts on x within w steps with answer
K". It is decidable. For x in X, f halts, so x in K iff f(x) = K iff there is
w with V_K(x,w). ∎ (uses J5, J6 for the search, and J3 in 1 => 3.)

This restates Theorem 1 of t3-necessary-semidecidability with its
hypotheses explicit: the cover is used for totality (a start in X halts), the
disjointness for correctness (a start in X does not halt with the wrong
kind), and nothing about points off X.

## 3. Soundness on X alone is enough

**Theorem B.** In Theorem A, soundness may be asked only for starts in X.
Asking soundness for all rational tuples is a strictly stronger demand and
T3 does not need it.

*Proof.* Theorem A used soundness only at x in X. For "strictly stronger":
code a toy universe by whole numbers, take X = evens u { 2n+1 : n not in H }
for H the halting set, B = X n odds, and the rest P. A scheme with A_B = odds
is complete and sound on X, since A_B n X = B. Soundness off X fails
(odd numbers 2n+1 with n in H are accepted but are not in B). Any set that is
sound everywhere has A_B inside B, and A_B = B would need B = { 2n+1 : n not in H }
to be r.e., which it is not. This shows the two demands differ for an abstract
promise. For the real X it is not known whether they differ. ∎

So the demand for absolute r.e.-ness of B, P, O (as subsets of all rational
tuples) is dropped. Theorem 1 of the old leaf already had this; it is stated
here as part of the definition of T3.

## 4. A certificate for one kind never accepts another kind on X

**Proposition C (exclusion).** Assume J3 and a scheme that is sound on X. If
x is in X, then at most one of A_B, A_P, A_O contains x. If the scheme is
also complete on X, exactly one does, and it is the kind of x.

*Proof.* If x in A_K and x in A_L, soundness gives x in K and x in L. With
K != L this contradicts disjointness. For "exactly one": x in X lies in some
kind K0 by cover, and completeness puts x in A_K0. ∎

**Proposition D (exclusion is enough for soundness).** Assume J3. Let a
scheme be complete on X for all three kinds. Then it is sound on X iff the
three accepted sets are pairwise disjoint on X, that is A_J n A_K n X is
empty for J != K.

*Proof.* (=>) is Proposition C. (<=) Let x in X n A_B. Cover puts x in a kind
K0. Completeness gives x in A_K0. Exclusion forces K0 = B. The same for
P and O. ∎

So, once completeness is in hand, soundness is a check that two schemes do
not both accept a start of X. It can be proved by showing, for each pair of
kinds, that a B-certificate and a P-certificate cannot hold together, which
is a statement about two finite proofs, not about the whole orbit.
(This is a reading of what Proposition D allows. It does not show that the
check is easier.)

## 5. What it fixes for the other leaves

The exact targets are:

- **T3, as a statement.** For every x in X there are a kind K and a witness w
  with V_K(x,w), where V_K is decidable, and x in X with V_K(x,w) implies x in
  K. No statement about x off X.
- **T3 is equivalent to a decision method on X** (Theorem A). So T3 forces
  each of B, P, O, which are Sigma_2, Sigma_2 (with J2) and Pi_2 relative
  to X (t3-necessary-semidecidability, Section 3), to be Delta_1 relative to
  X. No hardness is known. Both the existence and the non-existence of T3
  are open.
- **Soundness is a separate leaf from completeness.** Any soundness proof for
  a family of certificates stands without completeness. It is needed only on
  X, and by Proposition D it can be replaced by pairwise exclusion once
  completeness is shown.
- **Completeness is the only open half.** "A certificate exists for a dense
  set of B" is a different problem (t3-necessary-semidecidability, Section 8).
  The target is: every x in K, not a dense or full-measure part of K. An
  exceptional set of measure zero can hold every rational point (LEAF_B.md,
  T3 row, read), so measure arguments are not enough.
- **Partial schemes are partial.** If only B and P have schemes, an O start
  makes the dovetail run for ever, as the old leaf says (Remark 3). If two
  of the three kinds are decidable on X, the third is the rest.
- **The statement is uniform in nothing.** Theorem A says the programs exist.
  It does not say how to find V_K from anything. The machine f is computable
  from V_B, V_P, V_O.

## 6. Where the hypothesis is used, and what fails without it

- Without cover, a start of X with no kind makes the search above run for
  ever: Theorem A (1 => 3) fails. T3 as stated, with a kind for every x in X,
  is not even well posed then.
- Without disjointness, soundness does not give a unique answer: a start in
  two kinds could be accepted by two schemes and the dovetail would return the
  first, still a correct kind for it, but Proposition C fails. The statement
  "f(x) is the kind of x" is then ill-posed. So J3 as a partition is needed
  in both halves.
- J1 and J2 (computability of the flow, the two-quantifier escape test) are
  not used here. They are used only for the class bounds in the old leaf.

## 7. The finite model, and what is not shown

`r2-g9-t3-coverage-reduction.totum.py` runs a finite model. For every promise
X inside four points, every labelling of X by B, P, O, and every triple of
accepted sets (arbitrary off X), it checks:

- complete and sound on X iff complete and exclusive on X (Proposition D);
- either gives a dovetail that decides every start of X (Theorem A, 1 => 3);
- a decision method gives accepted sets that are complete and sound
  (Theorem A, 3 => 2).

The theorem `finite_model_of_coverage_reduction` passes. The checker lists
two sorries: `chazy_trichotomy_on_X` (J3) and `witness_search_is_semidecision`
(J5). Neither is an item a finite model could carry. The finite model is
evidence for the argument above, not a replacement for it. The hand proofs of
Sections 2 to 4 are short and use only the stated hypotheses.

## 8. Verdict

Proved (conditional on J3, with J5 and J6 textbook). The statement in the task
is well posed once "Sigma_1 relative to X" is defined as in Section 1. One
correction: "T3 iff each of B, P, O is Sigma_1 relative to X" is true but is,
for one kind, the definition of that kind's half of T3. The content is the
passage to the single decision method f (Theorem A, point 3), the
non-need for soundness off X (Theorem B), and exclusion (Propositions C and D).
The smaller open statements left are: J3 (Chazy partition), and completeness
of a scheme, for each kind, on all of X.
