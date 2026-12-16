# t3: what a decision method needs, and the arithmetical class of each kind

Node T3, kind reduction. Status: the necessity statement is proved (it is
pure recursion theory). The class bounds are proved conditional on three named
hypotheses. One part of the task statement is corrected (Section 5).

## Joins made by reading, and sources

- J1. Hand join. The size of the orbit at a rational time is a computable real,
  uniformly in the start, for starts in X. Standard for an analytic field on
  its interval of existence; X promises that interval is all of t >= 0. Not
  proved here. In the `.totum.py` it is the sorry `flow_computable_on_X`.
- J2. Hand join. Note 5, section 4, claim in the proof of Theorem 6: for E < 0,
  one body escapes iff there are a pair and a T with r <= a and R >= b for all
  t >= T. Used only for "P is Sigma_2". Sorry `escape_two_quantifiers`. I read
  the argument. I did not re-derive its constants.
- J3. Hypothesis. The Chazy trichotomy: X is the disjoint union of B, P, O.
  Sorry `chazy_trichotomy_on_X`. Taken from the task. Not proved here.
- J4. That the prefix strings in the `.totum.py` match the definitions in
  Section 3 is read, not machine-checked.
- Sources. notes/5-is-there-a-method-for-every-start.md: section 4 read (table
  of Theorem 6 and its upper-bound proof). Its lower bounds were skimmed, not
  checked. notes/27-b-return-codes.md: only the lines on Sigma_2 and Pi_2
  completeness for program inputs were read. Nothing rests on them. LEAF_B.md,
  T2 and T3 rows, read. Chazy's paper (1922) not read, cited from memory only.
  Textbook recursion theory (Post's theorem, dovetailing) used without proof.

## 1. Setting

A start is a tuple of rationals (masses, positions, velocities). X is the set
of starts with E < 0, no hit at any t >= 0, and no escape with positive limit
speed. X is a promise: a method may do anything on a start outside X.

Write size(x, t) for the largest pair distance at time t. Write B, P, O for
bounded, escaping (one body leaves, the rest stay a bound pair), and the
rest (size is unbounded but returns below some bound again and again).

- B = { x in X : there is R with size(x, t) <= R for all t >= 0 }.
- P = { x in X : size(x, t) tends to infinity }.
- O = { x in X : limsup size = infinity and liminf size < infinity }.

Hypothesis (J3): B, P, O partition X.

Remark. Inside X, "P" needs no extra clause about speed. If size tends to
infinity with E < 0, the leaving body has a limit speed (its radial equation
has R'' <= -M/(4R^2) late on, note 5). X rules out a positive limit. So the
limit is 0.

## 2. Necessity of three Sigma_1 sets

Say a set S of starts is *r.e. relative to X* if some r.e. set W of rational
tuples has W intersect X = S. Equivalently: some program halts on x in X
exactly when x is in S, and does anything outside X. Equivalently: S
intersect X = { x in X : there is w with V(x, w) } for a decidable V, a
finite-witness scheme ("Sigma_1 membership").

A *decision method for kind on X* is a program f, total on X, with
f(x) = the kind of x for every x in X.

**Theorem 1.** Assume J3. A decision method exists iff B, P and O are each
r.e. relative to X.

*Proof.* (=>) Given f, the program "run f(x); halt iff the answer is B" halts
on x in X exactly when x is in B. Likewise for P and O.

(<=) Let M_B, M_P, M_O halt on x in X exactly for B, P, O. For x in X, run
the three in lockstep, one step each in turn. The partition says exactly one
of them halts. Output its kind. This is total on X. It is correct because the
halting machine is the one for the kind of x. A halting machine of another
kind cannot exist on X since the sets are disjoint. ∎

**Corollary 2 (what T2 and T3 must give).** A verifier-with-witness scheme
(T2) for the kinds can exist only if each of B, P, O has Sigma_1 membership
relative to X. T3 is the demand that this be *complete* as well as sound, for
every kind:

- Sound on X: if a B-certificate checks for x in X, then x is in B.
- Complete on X: if x is in B, some B-certificate for x checks.

The same for P and O. So the set of starts having a B-certificate must
contain B exactly. Not a dense subset of B. A dense subset leaves starts in B
with no certificate, and then the dovetail does not halt on them. Outside X
there is no demand either way.

**Remark 3 (two is not enough).** The three sets are needed. If only B and P
are r.e. relative to X, then O = X minus (B union P) is co-r.e. relative to
X, and a start of O makes the dovetail run for ever. But any two of the
three being *decidable* relative to X is enough, since the third is then
the rest.

**Remark 4 (no uniformity needed).** The theorem asks only that the three
programs exist. It does not ask that anyone can find them. Nothing here
says T3 can be done effectively. The `.totum.py` checks a finite model of the
dovetail and of the converse (assertions `dovetail` and `decision_iff_three_semideciders`).

## 3. Classes from the definitions

Conventions. Sigma_n and Pi_n are classes of sets of rationals, relative to
the promise X: "S is Sigma_n rel X" means S = X intersect T for T in Sigma_n.
Time quantifiers range over rational t >= 0. Size is continuous in t, so
rational t see every exceedance. By J1, "size(x,t) <= R" is Pi_1 (for all n,
an approximation within 2^-n is at most R + 2^-n), and "size(x,t) > R" is
Sigma_1. Neither is decidable.

**B is Sigma_2 rel X.**
B: there is R (whole number) such that for all t, size(x,t) <= R. The inside
"for all t, size <= R" is Pi_1 (a for-all over a Pi_1 matrix). So B is
"there is R" over Pi_1: Sigma_2. ∎

**P is Pi_3 directly, and Sigma_2 under J2.**
Directly: for all R there is T such that for all t >= T, size >= R. The matrix
is closed, so Pi_1. For all t is Pi_1. There is T is Sigma_2. For all R is
Pi_3. Using the closed form "size >= R" is legitimate because R runs over all
whole numbers.

Under J2: P is "there are a pair and T such that for all t >= T, r <= a and
R >= b". The inside is closed (Pi_1), so P is Sigma_2. Here a, b are numbers
computed from the start (rational by note 5). In X, escape is the same as P
(Remark in Section 1). So P is Sigma_2 rel X. ∎ (Rests on J1, J2.)

**O is Pi_2 rel X, from the partition.**
O = X minus (B union P). B and P are Sigma_2 rel X, and Sigma_2 is closed
under union. The complement within X is Pi_2. ∎ (Rests on J1, J2, J3.)

*Direct definition, for comparison.* "limsup = infinity" is: for all R there is
t with size > R. That is Pi_2. "liminf < infinity" is: there is R such that for
all T there is t >= T with size < R. That is Sigma_3. So the two-clause
definition gives the intersection of a Pi_2 set and a Sigma_3 set. Since
Pi_2 is inside Sigma_3, O is Sigma_3 with no further input (and inside
Delta_4). What lowers O to Pi_2 is J2, not the partition by itself: with
P in Sigma_2, "not B and not P" is an intersection of two Pi_2 sets. This is
the same count as note 5's "oscillates is Pi_2".

Note on J3. With B, P, O defined by the size alone as in Section 1 (limsup
finite; liminf infinite; the rest), they partition X by logic, with no
dynamics. J3 is only needed to say that this P is the same as "one body
leaves and the rest stay a bound pair", which no step above uses. J2 does use
that size tending to infinity forces one body out (note 5, "only if" part).

Without J2 the unconditional bounds are: B in Sigma_2, P in Pi_3, O in
(Pi_2 and Sigma_3), so O is in Sigma_3 (hence inside Delta_4). All three need J1.

Summary table (all relative to X):

| Set | Direct from definition | With J2 and J3 |
| --- | --- | --- |
| B | Sigma_2 | Sigma_2 |
| P | Pi_3 | Sigma_2 |
| O | Pi_2 and Sigma_3 | Pi_2 |

Also: X itself. E < 0 is decidable. "No positive-speed escape" is the negation
of a Sigma_1 statement (note 5, Theorem 6 first row), so Pi_1. "No hit" is
Pi_1 if a hit has a finite witness (LEAF_B F2, read; not re-proved). So X
would be Pi_1, and the promise could be dropped at a cost of one extra Pi_1
conjunct. This is a side remark. Nothing above uses it.

These are *upper* bounds only. For rational starts no lower bound is known
(note 5, after Theorem 6, read). Note 5's lower bounds and note 27's
completeness results are for program inputs, not rational starts.

## 4. What a decision method forces

If a decision method exists, Theorem 1 puts B, P, O each in Sigma_1 rel X.
Since they partition X, each is also the complement in X of the union of the
other two, so each is Pi_1 rel X. Hence each is Delta_1 rel X: decidable on
the promise.

Concretely this collapses the table:

- B drops from Sigma_2 to Delta_1. "Stays within some R for all time" would
  have a finite proof both ways: a finite certificate of boundedness and a
  finite certificate of its failure.
- P drops from Sigma_2 (or Pi_3) to Delta_1.
- O drops from Pi_2 to Delta_1.

Contrapositive. If any one of B, P, O were Sigma_2-hard (or Pi_2-hard) rel X
under many-one reductions from a Sigma_2 set with a decidable promise, no
decision method would exist. No such hardness is known for rational starts.
Both the existence and the non-existence of a decision method are open.

## 5. Corrections to the statement as given

1. "Iff each of B, P, O is r.e." is true, but only with "r.e. relative to X"
   (Section 2): the programs may behave arbitrarily off X. Absolute r.e.-ness
   of B, P, O as subsets of all rational starts is a stronger demand, and it
   is sufficient but not shown necessary.
2. "O is Pi_2 or Sigma_3". Sharpened, not refuted: O is Pi_2 rel X, assuming
   J1 and J2 (J3 is a tautology for size-defined kinds). Since Pi_2 is inside
   Sigma_3, "O is Sigma_3" is also true, and it holds without J2 (O is
   an intersection of a Pi_2 and a Sigma_3 set). Pi_2 is the better bound.
   Without J2 the best bound here is Sigma_3.
3. "P is Sigma_2 or worse". Corrected: Pi_3 directly, Sigma_2 under J2.
4. "A decision method forces collapse of these to Delta_1 on rational
   starts." True, rel X. It is a collapse only relative to the promise.

## 6. The trichotomy gives no bound better than this

The honest statement. Using only (i) the three definitions, (ii) disjointness
and cover, and (iii) the classes of Section 3, no better upper class for the
three sets can be derived. Abstract reason: three sets on N with these
constraints can be arranged as follows.

- Take B Sigma_2-complete, P empty, O = N minus B. Then B in Sigma_2, P in
  Sigma_2, O in Pi_2, all constraints met, and B is not Sigma_1.
- Take P Sigma_2-complete, B empty, O = N minus P. Same.
- Take all three decidable. Constraints met.

So the abstract partition is consistent with the whole range from Delta_1 to
Sigma_2 and Pi_2. Anything stronger must use the dynamics. This is a
statement about the abstract constraints only. It does not say the actual
sets are hard.

Note that the partition did help once: it gave O as the complement of B and P, which with J2 is Pi_2.
That gain is already counted in Section 3.

## 7. Remaining obligations (smaller statements)

- J1: uniform computability of size(x,t) on X, from validated integration.
- J2: re-derive the two-quantifier escape test of note 5, with constants.
- J3: Chazy trichotomy for E < 0 and no positive-speed escape.
- (Open, not part of this lemma) Whether any of B, P, O is Sigma_2-hard on
  rational starts.

## 8. Use for T3

Any T3 attack must produce, for every kind, a Sigma_1 presentation that is
complete on X. In particular a "certificate exists for a dense set of B" is
not a partial result toward T3: it is a result about a different problem
(semi-decision of a dense subset). A certificate scheme that is complete on
B but sound only on part of X is not enough either: soundness is needed so
that the dovetail does not output a wrong kind.
