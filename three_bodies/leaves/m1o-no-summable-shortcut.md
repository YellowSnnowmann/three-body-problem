# m1o-no-summable-shortcut: no summability proof closes M1

Node M1 of `LEAF_B.md`, kind impossibility. Status: **proved-conditional**
(on the abstract reading in section 1, which is a join by reading).
Adversarial check: the main counterexample and the dichotomy hold. The section 4
argument was repaired. Theorem 1 of the program is a tautology at p = 3 and
checks nothing beyond arithmetic. The program uses n0 = 0 for the finite
sums, while the theorem in section 2 takes n0 >= 1; the n0 = 0 case is the
same divergent series.

## Joins by reading and sources

- Note 108 section 5 and note 109 were read in this task, not rechecked.
  I read the section 5 claim that W(S) is infinite on unbounded returns.
  I did not recheck its proof.
- The bounds below are the three kinds named in the task: an absolute
  per-trip bound C R^-3 on the energy change, a lower bound c R^-p on
  the least observable change, and constants uniform in the trip.
  That these are *all* the notes give for M1 is read, not checked.
- The "margin" u_n is taken abstract: a real number per trip with
  trip-wise change controlled by those energy bounds. How u_n is
  defined from the orbit is not used. This is the main join.
- Joined by reading (2026-12-17): the program's two inductions in
  `divergence_for_every_unbounded_growth_rate...` speak of states,
  not of indices. That the state after j steps is (N + j, the sum of
  1/n for n = N+1..N+j), and that each block step adds such a block
  at N = 2^k, is read.
- Joined by reading (2026-12-18), for section 4: the naming of the
  blocks, b_j, S_j and u at a block end; that each block end exists
  because the harmonic sums pass every bound (the theorem above, at
  the bound H_(N_(j-1)) + (2 |S_(j-1)| + C)/C, as H rises); that the
  states of the induction of section 4 are the block sums; and that a
  sequence bounded neither above nor below has limsup +infinity and
  liminf -infinity. The program's join 4 says each step.
- Hand joins: section 3 is by hand, and section 2 but for its
  universal dyadic step. The program
  `m1o-no-summable-shortcut.totum.py` checks exact finite sums, shows
  the dyadic block bound for every N and the divergence that follows,
  shows the oscillation of section 4, and has one named sorry.
- No outside source. A float is never used.

## 1. The class

Fix constants 0 < c <= C, an exponent p >= 3, and a sequence of
trip radii R_n >= 1 with R_n -> infinity (unbounded returns).

The class A(R, c, p, C) is every real sequence (u_n) with

    u_{n+1} = u_n + d_n,   c R_n^-p <= |d_n| <= C R_n^-3.        (1)

The upper bound is the per-trip bound of note 108. The lower bound
is note 109, taken per trip. The constants do not depend on n.
Nothing in notes 105 to 109 says how fast R_n grows or what the
sign of d_n is. The class leaves both free. This is the "arbitrary
perturbation within the error classes" of the task.

Take p = 3 and c = C below. The lower and upper bounds then
coincide, so the step is forced in size and only its sign is free.
For larger p the lower bound only gets weaker, so the class only
gets larger.

## 2. Theorem (counterexample)

Let x_n = R_n^3 = n + n0 for an integer n0 >= 1, that is
R_n = (n + n0)^(1/3), which tends to infinity. Let d_n = -C / x_n.
Then:

1. (1) holds for every n, with p = 3 and c = C.
2. sum |d_n| = C * sum 1/(n + n0) = infinity.
3. u_n -> -infinity for every starting margin u_0.
4. In particular, for u_0 > 0 the margin crosses 0 at a finite trip.

*Proof.* (1) is equality in both bounds, shown by the program
(`the_step_lies_in_the_error_class`). For (2), for n0 = 0 each
dyadic block gives sum_{n=N+1}^{2N} 1/n >= N * 1/(2N) = 1/2,
since each of the N terms is >= 1/(2N). Hence the partial sums
exceed k/2 after 2^k terms. For n0 >= 1, 1/(n+n0) >= 1/((1+n0) n),
so the same holds up to the factor 1/(1+n0). (3) follows from
u_n = u_0 - C * partial sum. (4) is (3). The universal-N step is
shown in the program (`divergence_for_every_unbounded_growth_rate...`,
totum 0.6.0) by induction on the terms: every state keeps
n S >= n - N, so the block sum at n = 2N is at least 1/2. A second
induction adds the blocks: H_(2^k) >= 1 + k/2, so H > B once k >= 2B.
The exact finite part (N < 300) and crossings from u_0 = 1, 2, 3 are
checked in the program too. []

So the hypotheses of notes 105 to 109 do not imply that the
margin stays positive, or even stays bounded below.

## 3. The dichotomy: exactly when the shortcut works

The counterexample uses only sum R_n^-3 = infinity. This is sharp.

**Claim.** For a fixed sequence R_n, every member of A with
u_0 > C * sum R_n^-3 has u_n > 0 for all n if the sum is finite.
If the sum is infinite, A contains a member with u_n -> -infinity
for every u_0 (take d_n = -C R_n^-3).

*Proof.* If the sum S is finite, |u_n - u_0| <= C S by (1) and the
triangle inequality. If it is infinite, d_n = -C R_n^-3 is in A
(it satisfies (1) with c = C, p = 3) and sums to -infinity. []

Hence a summability argument closes M1 **iff** it also proves
sum R_n^-3 < infinity (or a cousin with the actual constants).
That is a growth-rate statement for the return radii. Notes 105 to
109 give none. Example check: for x_n = n^2 the sum is below 2C
and u_0 = 2C stays positive (finite range only, in the program).

Note 108 section 5 is consistent with this. It says the
absolute work W(S) is infinite on unbounded returns, so the
sum of absolute per-visit work is *never* finite there. This is
a stronger obstruction: even a growth-rate argument must beat
the diverging work integral, not the per-trip R^-3 bound alone.
(I read the claim; I did not recheck it.) The relation between
W(S) and sum R_n^-3 is not used here.

## 4. Oscillating variant (checked since 2026-12-18, with join 4)

The sign of d_n is free, so the class also contains non-monotone
members. Take x_n = n (n0 = 0) and |d_n| = C/n. Build block ends
N_0 < N_1 < ... by recursion. Let N_0 = 1 and S_0 = 0. Given N_{j-1}
and the partial sum S_{j-1} = sum of eps_i b_i over i < j, choose
N_j so large that b_j = C * sum_{n=N_{j-1}+1}^{N_j} 1/n >= 2|S_{j-1}| + C.
This is possible because the harmonic sum diverges (section 2).
Put d_n = eps_j * C/n on block j, with eps_j = (-1)^j. Then
S_j = S_{j-1} + (-1)^j b_j. Since b_j >= 2|S_{j-1}| + C, the sign of
S_j is (-1)^j and |S_j| >= b_j - |S_{j-1}| >= |S_{j-1}| + C. So
|S_j| >= jC, with signs alternating. Inside block j the partial sums
move monotonically, so u_{N_j} = u_0 + S_j gives
limsup u_n = +infinity and liminf u_n = -infinity. Hence even a
"no net drift" hypothesis is not implied by the bounds. (An earlier
draft argued from increasing block sums alone. That does not
suffice: b_j increasing to infinity does not make an alternating
sum diverge. The recursion above replaces it.) (n = 1 comes before
block 1, so u_(N_j) = u_0 + d_1 + S_j, with d_1 = C or -C; a fixed
shift changes neither limit.)

The program checks this (`sign_pattern_with_unbounded_oscillation`).
An induction on pairs of blocks (`the_block_sums_alternate_and_grow`,
`repeats`) keeps S_(2m) >= 2 m C and S_(2m-1) <= -(2m-1) C when each
block sum is at least 2 |sum before it| + C. Two `for_each_n`
theorems then show that no X bounds u_0 + d_1 + S_(2m) from above, and
none bounds u_0 + d_1 + S_(2m-1) from below. That each block end
exists is the divergence of section 2.

## 5. Consequence for M1

**Corollary (informal).** No argument that uses only (i) the
absolute per-trip bound C R^-3, (ii) the lower bound c R^-p and
(iii) trip-uniform constants can prove that one common margin is
preserved through unboundedly many returns, unless it also
supplies a summable growth rate for the R_n.

What would escape the counterexample is a property that couples
the signs of d_n across trips. Candidates, all from LEAF_B.md:

- an invariant circle or torus of the averaged map T0 (leaf 4), which
  confines u_n regardless of the size of each step;
- a Lyapunov function for T0, so that d_n are not free;
- monotonicity of the trip map (leaf 4 and 5), which fixes the sign.

The class A knows none of these, so it cannot see them. The effort
for M1 belongs there.

## 6. What is not shown

- That the divergent member is realised by the actual averaged
  map T0. This is not claimed. Named sorry
  `a_real_orbit_realises_a_divergent_member`. The lemma says only that
  the stated bounds cannot rule it out. If T0 forbids it, the reason
  is structural, which is the point.
- That "unbounded returns" admit a return radius sequence with
  sum R_n^-3 = infinity. Notes 105 to 109 do not forbid it. A slow
  growth of the peaks, R_n^3 ~ n, is allowed by the abstract class.
  Whether the dynamics forces faster growth is a separate question
  (it bears on R of LEAF_B.md).
- Running `uv run totum --sorries` on the program lists one
  sorry (the realisability). The oscillation, the second until
  2026-12-18, is shown (section 4). The universal dyadic bound, the
  third until 2026-12-17, is shown for every N >= 1 (totum 0.6.0 and
  main).
