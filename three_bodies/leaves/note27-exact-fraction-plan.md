# Exact-fraction starts after note 27: planning note

## Status and boundary

This is a plan, not an attack or a proposed theorem. The two independent reviews
of note 27 found no fatal gap in its approximation-program result. That result
does **not** decide boundedness for exact rational starts. Note 27 section 6 in
fact makes every reduced launch parameter transcendental. The fraction case is a
different representation problem, not a routine extension of the coding step.

Progress must be measured by the rational-start parent and the core claims, not
by more interval or denominator micro-leaves.

## What the existing results supply

1. Note 27 gives a nested interval for every computable infinite return code,
   with uniform contraction and effective finite-time acceptance tests.
2. Its finite-word construction gives exact rational launches that realize any
   finite code and then escape. The rational point may change at every stage.
3. Note 28 gives many rational launches for one large trip, with denominator and
   bit-count bounds. It uses disjoint intervals and a pigeonhole count rather
   than an infinite intersection.
4. The exact-sign extension can answer every rational polynomial sign at the
   selected launch. It deliberately excludes every fractional launch. An exact
   rational decision procedure could identify a fraction by enumeration and
   equality, so the approximation-program hardness reduction cannot simply be
   restricted to fractions.
5. The upper-bound argument remains valid for rational inputs on the
   global-collision-free promise: boundedness is Sigma_2. The open issue is
   hardness or decidability, not membership.

## The precise obstruction

For an infinite code, the desired parameter is the unique point of a decreasing
sequence of closed intervals. Finite-stage pigeonhole arguments choose a rational
inside each stage separately. They do not show that the infinite intersection
contains a rational. A countable nested family can have a unique irrational or
transcendental limit, and the exact-sign construction arranges exactly that.

Consequently, improving denominator bounds at each finite stage cannot by itself
prove a rational-input hardness theorem. Any negative plan must impose a global
arithmetic condition on the limit or use a different encoding.

## Decision points before any new work

### Route A: try to prove decidability

Seek a finite certificate for every rational non-escaping start, or a separate
certificate distinguishing bounded from oscillatory motion. This would complete
the existing semidecision of escape with speed to spare. The certificate must
cover parabolic escape and thin invariant sets, not only robust open cases.

**First checkpoint:** state one universal certificate schema and prove its
completeness for a nontrivial rational family. If it already requires resolving
Herman-type questions or the full final-motion classification, report that
equivalence instead of subdividing it further.

### Route B: try to prove hardness with exact rational data

A new reduction must produce a fraction, not merely an approximation program.
Possible specifications to test on paper are:

- an algebraic launch curve on which the coded limit is rational by construction;
- finitely many rational parameters whose simultaneous arithmetic relations
  encode the predicate;
- a rational-input problem shown equivalent to a known arithmetic-hierarchy
  problem without passing through arbitrary computable reals.

Each is only a specification. None is asserted to exist. The dynamics must still
satisfy the no-hit and repeated-return promises, and the reduction must be
uniform in the integer input.

**First checkpoint:** give the exact rational encoding and one implication of the
reduction before estimating any return map. If the encoding needs a non-effective
choice of an infinite sequence of rational parameters, stop: that repeats the
approximation-program representation in another form.

### Route C: sharpen the boundary without claiming the parent

Classify decidable rational subfamilies by height, symmetry, invariant trapping,
or certified escape. Note 28's finite excursions belong here. This route can
clarify where the infinite-code obstruction begins, but it cannot be reported as
hardness for all rational starts.

**First checkpoint:** define the subfamily by an exactly decidable rational
condition and give a total decision procedure on it. Do not enlarge the claimed
scope after proving only a robust open subset.

## Required soundness tests for either main route

1. Write the input representation before the dynamics. Numerator and denominator
   are finite integers; equality of two fractions is decidable.
2. Distinguish an existential fixed physical system from a non-effective choice
   of launch data. Fixed rational constants may be hard-coded; the input-to-start
   map must be computable.
3. Check both directions of every proposed reduction and every case of the
   promise: collisions, finite-time singularities, permanent escape, bounded
   codes, and unbounded codes.
4. Do not infer a rational point from a denominator bound that grows with the
   number of stages.
5. Do not use exact polynomial signs as evidence for the fraction case. Note 27's
   transcendence argument is an explicit obstruction to that inference.
6. Keep Sigma_2 membership separate from Sigma_2 hardness. A finite-word escape
   construction supplies neither hardness nor a decision procedure.
7. Check equivalence to known open problems before splitting. If a step is
   equivalent to rational-start boundedness itself, or to a named open
   Herman/final-motion problem, stop and report the equivalence.
8. Require independent adversarial review of any claimed encoding or decision
   procedure before further decomposition.

## Recommended next decision

Do not launch a broad rational-return-code fan-out. First compare Routes A and B
at the level of their exact input encodings. Route B needs a genuinely new global
arithmetic idea; Route A needs a universal certificate for the non-robust cases.
Until one has passed its first checkpoint, the correct status remains:

> Boundedness for exact rational Newtonian three-body starts is open. Note 27
> classifies the approximation-program promise problem and supplies finite-word
> rational constructions, but does not settle the exact-fraction parent.

## Sources read

Read in full: notes 5, 27 and 28; `note27-adversarial-review-a.md`,
`note27-adversarial-review-b.md`, and `note27-literature-comparison.md`.
No outside paper is used for this plan. No script certifies an infinite-code
rational orbit.
