# r2-g9-t3: hardness or collapse of B, P, O on rational starts

Node g9-t3, kind impossibility. Status: **reduced**. Neither H (hardness) nor C (collapse) is
proved or refuted. Two precise smaller results are proved (Theorems A and E). The statement as
given is sharpened (section 1). Program: `r2-g9-t3-hardness-or-collapse.totum.py`. `--sorries` lists
three: `n27_program_hardness` (hypothesis, note 27), `H_rational_start_hardness_OPEN`,
`C_collapse_OPEN`. The last two are the open statements, kept as sorries on purpose.

## Joins made by reading, and sources

- J1. Hand join. Theorem 1 of `t3-necessary-semidecidability.md` (decision iff B, P, O each r.e.
  rel X), used only as: a decision method makes each of B, P, O decidable rel X (that file,
  section 4). Read. Its own joins J1 to J3 (flow computable, two-quantifier escape, Chazy
  trichotomy) are inherited and not needed below, except that Theorem A uses the trichotomy only
  through Theorem 1.
- J2. Hypothesis N27. Note 27 claims a computable map n to an approximation program for a real
  start y_n in X, with y_n in B iff n in S, S Sigma_2-complete. Header, sections 4 and 5 read,
  **not verified**. Theorem E rests on it. Theorem A does not.
- J3. The finite models in the program match the statements below by reading only.
- Sources, read status:
  - `t3-necessary-semidecidability.md` sections 4, 6: read.
  - `notes/5-is-there-a-method-for-every-start.md` section 4 (Theorem 6 table and its lower-bound
    proof): read. Its sentence "for rational starts we know no lower bound at all" is the
    starting point here.
  - `notes/27-b-return-codes.md`: header, sections 4 to 6 read. Nothing else in it.
  - Moore (1990), Smith (2006), Reif-Tygar-Yoshida, Cardona-Miranda-Peralta-Salas-Presas (2021):
    note 5 says it read only extracts of Moore, Smith and RTY, and sections 1 to 4 of CMPP. I did
    **not read any of them**. What I say about them below is from memory and from note 5's list,
    and nothing rests on it.
  - Tao: not read. I cannot tie "Tao 2017 for Euler" to any three-body statement. From memory
    his work is on finite-time blow-up for averaged Navier-Stokes and a proposed route to blow-up
    for fluid Euler. That is a PDE, not the Newtonian three-body flow. I treat it as not
    applicable and say so below.
  - Moser, Sitnikov, Alekseev, Xia, Gerver: not read. Named from memory only.
- Float runs: none.

## 1. The statement, made exact, and what it should say

Take X as in t3: rational masses, positions, velocities, E < 0, no hit, no escape with positive
limit speed. Masses are part of the input.

**Definition (reduction into X).** A set S of integers *reduces to B* if there is a computable
total f from integers to rational starts with f(n) in X for all n, and n in S iff f(n) in B.
Same for P and O.

The task asks for Sigma_2-hardness (or Pi_2-hardness) under such reductions. That is stronger
than what T3 needs. Two sharpenings, both proved:

**Theorem A.** Assume a decision method for kind on X exists. Then B, P and O are each decidable
rel X, so no undecidable set reduces to any of them. Hence: if *any* undecidable S reduces to
B, P or O, no decision method exists and the decision side of T3 fails. In particular
Sigma_1-hardness (S = the halting set) is enough. Sigma_2-hardness is not needed.

*Proof.* Theorem 1 gives B, P, O each Sigma_1 rel X. They partition X (J3 of t3), so each is the
complement in X of the union of the other two, a Sigma_1 set. So each is Pi_1, hence Delta_1
rel X. Let f reduce S to B. The test "f(n) in B" runs on f(n), which is in X, so it halts and is
correct. It decides S. So S is decidable. For P and O the same. ∎ (Checked as a finite model:
`decision_makes_B_delta1`.)

Remark A1. Sigma_2 hardness would be strictly stronger: it would put the set outside Sigma_1 and
outside Pi_1, so even the one-sided Theorem 1 route fails with no appeal to partitions. For the
decision question only undecidability matters.

Remark A2. The task's "Sigma_2- or Pi_2-hard with a decidable promise" matches X being a promise
set. Theorem A uses exactly that the reduction lands in X.

Remark A3 (correct reading of Section 4 of t3). The upper bounds are B in Sigma_2, P in Sigma_2
(with the two-quantifier escape test), O in Pi_2. So the *best possible* hardness is
Sigma_2-completeness of B or P, or Pi_2-completeness of O. The class of O is the complement of
(B union P) rel X.

## 2. Direction H: what is known, and why it does not reach rational starts

H: a computable map n to a rational start x_n in X, with x_n in B iff n in S, for an undecidable
S.

**What exists (program inputs).** Note 5 Theorem 6 and note 27 give such reductions when the
start is a *program* for a real number, not a rational. Note 5's reduction is two-symbol and rests
on a long unverified paper (Guardia-Martin-Paradela-Seara 2022, which note 5 lists as opened and
read in sections 1 and 6, with proofs "not checked"). Note 27's is infinite-symbol and proposes
Sigma_2 and Pi_2 completeness, resting on notes 23 to 26 (hand proofs, no outside paper). I did
not verify either. Both are *oracle-style*: the infinite code lives in the digits of the start,
and the flow only shifts along it.

**Why that does not give a rational start (a precise obstruction, hand).** A rational is a finite
object. In the reductions above, the real y_n is the limit of nested intervals chosen by a
search whose next step depends on whether a witness was found so far (note 27 section 4, stage
j uses "the least n <= j passing all tests t <= j"). The limit is computable but is a rational
only if the search stops committing. If it commits to a rational x at finite stage s, then x
fixes only the first s symbols (note 27 section 5: a finite word of symbols is followed by an
escaping tail). So **the bit that distinguishes "witness exists" from "no witness"
is never present in the finite data**. To read it off a finite rational the flow itself would have
to *run* the Pi_1 search for the witness, from a finite program. That means a fixed three-body
system with a *universal machine inside it*, driven by finite rational data, kept inside X
(bounded or controlled returns, no hit).

**The minimal missing statement.** Call it UM:

> There are fixed masses (or masses in a computable family) and a computable map from Turing
> machine descriptions M to rational starts x_M in X, such that the orbit of x_M is in B iff M
> never halts on blank tape (or never halts on input n).

UM is H for S the halting set (Pi_1-hard B). It is also nowhere in the sources I read. Note 5
states it as open ("every row might be decidable", "the question for exact fractions is still
open", note 27 first page).

**Why the known Turing-embedding results do not supply UM, as far as I can tell (from memory,
unread).**

1. Moore 1990 embeds Turing machines in a map or flow of Euclidean space by generalised shifts,
   with an explicitly constructed (piecewise analytic or piecewise linear) system, not the
   Newtonian three-body flow. Equal masses or otherwise: no gravitational statement.
2. Smith 2006 (as I recall) is about the N-body problem with a computability question stated
   for a particular constructed configuration with many bodies, not three. Note 5 lists it as
   read in extracts.
3. Cardona-Miranda-Peralta-Salas-Presas 2021 builds Turing-complete steady Euler flows on
   Riemannian manifolds (a fluid PDE, not the three-body ODE). Not applicable.
4. Tao: see the sources list. Not applicable.
5. Moser, Sitnikov, Alekseev, Guardia et al.: they prove symbolic dynamics, i.e. the flow on an
   invariant Cantor set is conjugate to a shift. A shift on infinitely many symbols is *not*
   a universal machine: it only has the tape as data. It gives program-input hardness (notes 5,
   27), not UM.
6. Xia (1992) and Gerver: non-collision singularities for five or more bodies. Not three-body,
   and the singularity, not boundedness, is the point. Not applicable.

So the **minimal hypothesis under which a Turing embedding is known for the three-body problem
is: none, in the sense of UM**. What is known (unverified here) is only the shift
embedding with a program or an oracle as input (notes 5, 27). That is the honest statement of
the gap, and it makes the answer "not covered" for equal masses and for general masses.

## 3. A consequence that is proved: no uniformly robust certificate scheme

This explains concretely *why* the program-input hardness and the open rational question
fit together without contradiction, and what T3 must avoid.

A *robust certificate scheme* is a r.e. family of triples (x, e, k): x a rational vector, e a
positive rational, k in {B, P, O}, such that every **real** start y in X with |y - x| < e has kind
k (soundness). It is *complete on rationals* if every rational x in X lies in some ball of the
family. Validated numerics, interval tests and the open-set certificates of the r2-g3, r2-g4
leaves are of this type. Let G be the union of the balls.

**Theorem E.** Assume N27 (or any family y_n of approximation programs for reals in X, with y_n in
B iff n in S, S undecidable). Let W = { n : y_n in G }. Then W is r.e., the set S intersect W
is decidable relative to W (both S intersect W and W minus S are r.e.), and W is not cofinite, so
there are infinitely many n with y_n not in G. In particular no robust scheme covers all the
points y_n.

*Proof.* Given n, the program for y_n supplies approximations. "y_n in the open ball
(x, e)" means |y_n - x| < e, a Sigma_1 condition on approximations. Search for a triple and a
ball. This halts exactly for n in W: W is r.e. If it halts with kind B, soundness and y_n in X give
y_n in B, so n in S. If it halts with kind P or O, y_n is not in B, so n not in S. So S intersect W
= { n in W : the first found triple has kind B }, and W minus S is the other branch; both r.e.
If W were cofinite, S would differ from a decidable set by finitely many points and be decidable,
contrary to S undecidable. So the complement of W is infinite. ∎ (Finite model:
`robust_scheme_leaves_program_points_uncovered`.)

**What it says for T3.** A T3 certificate scheme that is complete on rational starts, if it is
robust, has a union of balls G that contains every rational start of X yet misses, for any
choice, infinitely many of the computable points y_n of note 27. So its balls must shrink toward
those points faster than any computable modulus (otherwise the points would be covered). A *non-robust* scheme is not excluded: it may use exact arithmetic
(equality of radicals, a1 to a4) in an essential way. So T3 needs either shrinking radii with
no computable control near some computable starts, or exact-rational-only arguments. This is
conditional on N27 and is a statement about schemes, not about B itself.

## 4. Direction C: what a collapse would force

C: B, P, O each decidable rel X. By Theorem A that is exactly the existence of a decision method
(Theorem 1 says r.e. each is equivalent, so C, T3 on the decision side, and the existence of
a decision method are the same statement). So C is not an independent leaf: it **is** the
decision side of T3. What can be said:

1. C would give a finite certificate that a rational start is bounded forever, for every
   bounded rational start of X, and a finite certificate of unboundedness otherwise. Bounded
   starts include KAM-type orbits (Arnold, Fejoz: named from memory, unread; note 5 mentions the
   positive measure of bounded starts). So C needs an exact proof of boundedness at every rational
   start of a positive-measure Cantor-type set, and equally of every start in its complement
   that stays bounded. This is much more than validated numerics gives.
2. C is consistent with Theorem E: the balls shrink without a computable modulus.
3. C cannot be refuted by the abstract classes: t3 section 6 shows three decidable sets meet all
   abstract constraints.

I found no proof of C and no method for proving it.

## 5. Corrected statements

1. "Prove Sigma_2- or Pi_2-hardness" can be weakened to "prove any undecidability of B, P or
   O on X" (Theorem A). Hardness at Sigma_2 level is the best possible hardness, not the
   needed one.
2. "Moore 1990 style, Smith 1991, Tao 2017 for Euler": I cannot place a "Smith 1991" result; the
   Smith item in note 5 is 2006. The Tao reference is to fluid equations. Neither is a statement
   about rational three-body starts. I did not read them.
3. "Notes 5 and 27 give only program-input lower bounds": correct, and Section 2 explains why
   they cannot be moved to rationals without UM.

## 6. Remaining smaller statements

1. **UM** (section 2): rational starts x_M in X with x_M in B iff M never halts. Hardness.
2. **UM-escape**: the same for P: x_M in P iff M never halts, or for O. Each also kills T3.
3. **No-UM**: a proof that the rational starts of X lie in a decidable union of regions on which
   B is decided (collapse C). This needs a boundedness certificate for every bounded rational
   start.
4. Verify note 27 (hypothesis N27), so Theorem E is unconditional.
5. Whether the masses may be varied in the reduction. T3's X includes masses as inputs, so a
   reduction may vary them. No source uses that freedom for a Turing embedding.

## 7. Answer to the question as posed

Neither direction is closed. H needs a universal machine inside the flow driven by a finite
rational. C is equivalent to the decision side of T3. Both remain open here, and the known
results (Moore, Smith, Tao, symbolic dynamics) are not shown to cover rational three-body starts
with E < 0 and no escape. The proved content: Theorem A (undecidability is enough, Sigma_2
not needed), the obstruction of section 2 (finite data cannot hold the witness bit), Theorem E
(a robust certificate scheme must leave computable program starts uncovered, if N27 holds).
