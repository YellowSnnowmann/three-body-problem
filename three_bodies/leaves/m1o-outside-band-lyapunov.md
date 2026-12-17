# m1o-outside-band-lyapunov: common-margin transfer outside the polar band

Node M1 of `LEAF_B.md`, kind new-math. Status: **reduced**. The lemma as
stated is ill-posed, and its main inequality is false for the reading it
names. Two statements are proved here. The rest is cut down to two named
open statements, neither of which any repo file proves.

## Joins by reading and sources

- Read in this task: `LEAF_B.md`, `three_bodies/leaves/README.md`,
  `m1o-no-summable-shortcut.md` and its program, the head of
  `m1o-reentry-same-pair-gap-floor.md`.
- **Not opened:** notes 108, 180, 184, leaves 1 and 4 themselves (they are
  named in the task, but I have no file for "leaf 1" or "leaf 4" here).
  Everything I say about delta_n is taken from the task text and from
  `m1o-no-summable-shortcut.md`. I cannot say what the notes prove beyond that.
- **Quoted, not read:** KAM theorem for area-preserving twist maps, Nekhoroshev
  stability (Arnold; Poeschel 1993), Arnold diffusion in three degrees of
  freedom. Nothing below rests on them. They are used only to say what an open
  statement would need.
- HAND JOIN 1: the reading of eta_n as an absolute bound that depends on the
  trip only through R_max,n (section 2). This is the task's own wording.
- HAND JOIN 2: the dimension count of the planar trip map (section 4). It is
  the usual count for the reduced planar problem. I did not derive it from the
  repo's own definition of T.
- HAND JOIN 3: that the polar band Z_delta and the margin V are different
  conditions (section 1, item 3). Read from `LEAF_B.md`.
- The program checks exact finite arithmetic and Archimedes (`for_each_n`), and lists two `sorry`s.
- No float is used.

## 0. The statement

There is a compact forward-invariant K* in K minus Z_delta and m > 0 with
T(K*) in K*, V~(Tx) >= V~(x) - eta_n, sum eta_n <= m/2 whatever the number
of trips, hence V(x_n) >= u_min - m for all n. Equivalently the iterates stay
at distance at least delta from Z_delta.

## 1. What is wrong with the statement

1. **Two claims in one.** If K* is compact, T-invariant and V~ is continuous
   and positive on it, then V~ has a positive minimum m* on K*, and the margin
   holds for every n with no eta at all. So the eta clause adds nothing once K*
   exists. And if instead the eta clause is the content, K* is not used.
   The lemma asks for both, so it is M1 restated, as its "why" says. Existence
   of K* is the whole difficulty.
2. **eta_n cannot be the per-trip bound** (section 2, proved).
3. **"Equivalently" is not equivalent.** V is the margin u and the minimum gap.
   Z_delta is the polar band of H. LEAF_B.md says H is the high angular
   momentum, unequal pair case and that outside the band the general M1 is
   open. A margin bound and distance from Z_delta are different conditions.
   Neither is shown to imply the other. Only "K* disjoint from Z_delta" is
   stated, and it is an extra requirement on K*.
4. **"Hypothesis to check by hand" is a disjunction of two theorems,** not a
   check (sections 4 and 5).

## 2. Theorem A (proved): absolute per-trip bounds cannot give "any number of trips"

Reading (HAND JOIN 1): delta(R) = C R^-p is a non-increasing bound on the
per-trip loss, with p >= 3 from the notes (the task says "R_max,n <= B"), and
eta_n = delta(R_max,n).

**Claim.** Fix C > 0, B >= 1, m > 0. If an orbit has infinitely many trips with
1 <= R_max,n <= B, then sum_{n<=N} eta_n > m/2 for every large enough N.

*Proof.* On such a trip eta_n = C R^-p >= C B^-p =: e > 0. After N0 = floor(m/(2e)) + 1
such trips the partial sum is at least N0 e > m/2. Further terms are positive. []

The program checks the numbers for p = 3 on a grid (`bounded_trips_exhaust_any_eta_budget`). The universal case,
`budget_is_exhausted_for_every_budget`, is shown since 2026-12-17 for every C > 0, B >= 1, m > 0 with
`for_each_n` (Archimedes): 2^n e <= m/2 for each n would give e = C/B^3 <= 0. That a nonempty set of
whole numbers has a least member is read (join 0 of the program).

So the clause "sum eta_n <= m/2 unconditional on the number of trips" is
false for any orbit that stays bounded and keeps returning, and this is the
very case M1 is about. It can hold only if R_max,n -> infinity fast enough
(sum R^-3 finite), which is a growth-rate statement and which is excluded by
"R_max,n <= B". This extends `m1o-no-summable-shortcut.md` (its section 3)
to the exact form of the task.

**Normal form does not rescue it.** Replace delta by the remainder after a
normal form to order k: C_k R^-(k+1). Still a positive constant on R <= B. An
exponentially small remainder exp(-c R^a) is also a positive constant there.
Only a remainder that is zero on a set of orbits, or that shrinks along the
orbit, can be summable. Shrinking along the orbit is a property of the
orbit, not of R_max,n. So eta must be a function eta(x) of the state, vanishing
on an invariant set. That is the same as having the invariant set.

## 3. Proposition B (proved): the telescoping equivalence

For a real sequence a_n = V~(x_n) and m > 0 the following are equivalent:
(i) a_n >= a_0 - m for all n; (ii) every partial sum of the losses
l_n = max(0, a_n - a_{n+1}) minus the gains is at most m, i.e.
a_0 - a_N <= m for all N. (This is the definition, by telescoping.)

The lemma's sufficient condition, sum of |losses| <= m/2, is one way to get
(ii). It is not necessary. Gains may cancel losses. The sign coupling of the
steps is the only thing that can give (ii) when sum |d_n| diverges, as
`m1o-no-summable-shortcut.md` section 4 shows (alternating blocks give
limsup +inf and liminf -inf). So any proof must be about signs, that is, about
T0, not about sizes.

## 4. Open statement OS1: an invariant compact set exists (the KAM / twist route)

What would give K*: an invariant circle of T0 that persists for T.

- T is the return map to a section. For the planar problem (HAND JOIN 2) the
  relative phase space has dimension 8; quotient by rotation removes 2, the
  energy removes 1, the section removes 1: dimension 4 (program:
  `trip_map_phase_space_dimension`). An invariant 2-torus then has codimension 2
  and does **not** separate the space (`separation_needs_codimension_one`).
  A twist-map theorem for the annulus (dimension 2) does not apply. Orbits
  between tori can drift, which is Arnold diffusion. The known drift is slow
  (exponential), but "slow" gives finitely many trips, not all trips.
- Unless the secular dynamics has extra first integrals that bring the
  problem down to codimension one. The repo has the quadrupole secular
  classification (Theta a first integral). I did not check that this makes the
  trip map a twist map of an annulus, and the equal-mass circular leaf
  (`m1o-equal-mass-circular-launch`) is an unaudited hand sketch.
- Even then a twist condition would be needed, and the "second-order term in
  T0 repels from Z_delta" alternative is a separate claim about the sign of a
  coefficient, not stated anywhere I read.

Precise open statement. **OS1.** Exhibit a compact T-invariant set K* with
K* disjoint from Z_delta and V >= u_min - m on K*, such that K* has a
neighbourhood (or at least separates the region the orbit lives in). Not shown
here. Program sorry `invariant_circle_exists_in_the_trip_map`.

## 5. Open statement OS2: the given start lies on it

Even if OS1 holds, a KAM set has positive measure, not full measure. The
given initial data is an exact rational point. A measure-zero complement can
hold every rational point (the t3 leaves say this too). So a positive-measure
theorem does not decide membership of the actual input. The statement needed
is: **OS2.** The rational start x_0 belongs to the invariant set K*, decided by
an exact test. Program sorry `exact_start_lies_on_such_a_set`. Nothing in the
repo gives such a test.

## 6. Corrected statement (what to prove instead)

Replace the lemma by the following, which is well posed.

**Corrected M1-out.** Let F be a family of exact starts closed under T and
disjoint from the polar band. Then exactly one of:

- (a) there is a T-invariant compact K* in F with a positive minimum margin
  and the start in K* (this is OS1 and OS2), and then the margin holds with
  no eta; or
- (b) a state-dependent loss eta(x) with eta(T^n x_0) summable exists, with the
  sum bounded by m/2. By Theorem A, eta cannot be a function of R_max alone.

Statement (a) subsumes (b) in practice, because summability of a state loss
along one orbit comes from convergence of the orbit to an invariant set.
The leaves that supply the missing parts are the ones ranked 1 and 2 in
`README.md` (drift lemma DR and the structural closure of M1). I did not work
on those.

## 7. What is not shown

- That a real orbit has trips with R_max,n <= B infinitely often. Theorem A is
  about the case where it does; it is the typical bounded case but not
  proved here to be non-empty.
- Anything about the equal-mass case, where the octupole vanishes
  (`m1o-equal-mass-octupole-vanishing`: the lemma there is false as stated;
  hexadecapole survives).
- The dimension count in HAND JOIN 2. If the planar trip map reduces to a
  2-dimensional map for another reason, section 4 changes. I mark that open.
- That T0 has no hidden monotone quantity. That would be an OS1-type result and
  would go through a different route than KAM.

## 8. Status

**reduced.** The lemma as written is not provable: its eta clause is
contradicted by Theorem A in the bounded-return case, and its K* clause is M1.
Proved here: Theorem A and Proposition B. Open and precise: OS1, OS2.
