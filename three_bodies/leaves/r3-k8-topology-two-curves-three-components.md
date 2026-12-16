# r3-k8-topology-two-curves-three-components: two disjoint essential curves cut the cylinder in three

Round 3 leaf of k8-topology. Kind: textbook. Program:
[r3-k8-topology-two-curves-three-components.totum.py](r3-k8-topology-two-curves-three-components.totum.py).
It serves the "region between two curves is connected and compact" step of
h42 `Claim` step 1, r2-g3-annulus-embedding-extends step 4, and h43 / G4
(r2-g4-annulus-topology, "missing idea").

**Verdict: proved-conditional.** The statement is true as written. No
Schoenflies, no classification, no disc. It rests on joins by reading, all
textbook, listed next. One thing differs from the task's route: the count of
components comes from **Mayer-Vietoris**, not Alexander duality. It needs
only the sphere Jordan curve theorem and H_1(S^2) = 0. Alexander duality is
given as the alternative.

## Joins by reading, and sources

- **J1. Single essential curve** (r3-k8-topology-essential-jordan-separates-
  cylinder, steps 1 to 7). For a Jordan curve C in A of non-zero degree:
  S minus C has exactly two components, **each with frontier C**, and 0 and
  inf lie in different ones. I **read that leaf in full** for this one. Its
  own sources (Hatcher 2B.1(a),(b); winding number) are quoted there, and I
  did **not** read them. Everything here rests on that leaf.
- **J2. Reduced Mayer-Vietoris.** Hatcher, *Algebraic Topology*, chapter 2,
  the Mayer-Vietoris sequence (about p. 149 to 150). For open U, V with
  U u V = X and U n V non-empty: ... -> H~_1(X) -> H~_0(U n V) -> H~_0(U) +
  H~_0(V) -> H~_0(X) -> 0 is exact. **Quoted from memory, not read.**
- **J3. Elementary facts.** H_1(S^2) = 0 and H~_0(S^2) = 0. An open subset
  of S^2 is locally path connected, so its components are its path
  components, and H~_0 is free abelian of rank (number of components) - 1.
  **Quoted, not read.**
- **J4 (alternative route only). Alexander duality.** Hatcher, Theorem 3.44
  in the task. **Not read, and the number is from memory**: I believe the
  statement "K compact, locally contractible, non-empty, proper in S^n gives
  H~_i(S^n - K) = H~^(n-i-1)(K)" is Proposition 3.46 in Hatcher, and that
  3.44 is the manifold version. **Nothing rests on J4.** Step 3 gives the
  same count without it.
- **Hand join H1** (the one the task names). The three components found
  here are the pieces "below", "between", "above" of step 1 of the
  single-curve leaf and of h42. That is steps 3 and 4 below, written out,
  but it is a reading of those leaves, not a program check.
- No float run is used.

If J1 to J3 are accepted, nothing else is joined by reading.

## Statement

A = R x S^1, coordinates (j, lambda). gamma, delta are disjoint Jordan
curves (images of injective loops) in A, each of non-zero degree (the task:
+1 or -1; signs may differ). K = gamma u delta. J0 = min j on K, J1 = max j
on K. Then:

1. A minus K has exactly three components.
2. One contains {j < J0}: call it U_lo. One contains {j > J1}: U_hi. The
   third, R, is non-empty, lies in {J0 <= j <= J1}, and is relatively
   compact in A.
3. The frontier of R in A is exactly K. The frontier of U_lo is one of the
   two curves, the frontier of U_hi is the other. So after naming, gamma is
   in the closure of U_lo and delta in the closure of U_hi, or the reverse.
   Moreover **delta is not in the closure of U_lo, and gamma not in that of
   U_hi.**

The statement is not ill-posed. The only trap: {j < J0} is inside U_lo but
is usually smaller. Also "which curve is the lower one" is not "which has
the smaller j": the curves may interleave in j. Here "lower" means the
curve on the frontier of U_lo.

## Proof

**Setup.** As in the single-curve leaf: A = S minus {0, inf}, S the Riemann
sphere, z = exp(j + 2 pi i lambda). H_t = {j > t} u {inf} and
L_t = {j < t} u {0} are open discs about inf and 0, connected. K is compact,
misses 0 and inf, misses H_{J1} and L_{J0}. Fr is the frontier in S.

**Step 1. Each curve alone.** By J1, S minus gamma = P u Q, two components,
both open, Fr P = Fr Q = gamma, and 0, inf are in different ones. Likewise
S minus delta = P' u Q', Fr P' = Fr Q' = delta, 0 and inf in different ones.

delta is connected and misses gamma, so it lies in one component of S minus
gamma. Name P and Q so that **delta is in P**. Likewise **gamma is in P'**.

**Step 2. Two components of S minus K, found by hand.** Q is open, connected,
and misses K (Q misses gamma, and delta is in P). Its closure in S is
Q u gamma (Fr Q = gamma). So the closure of Q inside S minus K is Q: Q is
open and closed in S minus K, and connected. So **Q is a component of
S minus K, with frontier gamma.** The same for Q' with frontier delta.
Q is not Q': their frontiers differ (gamma and delta are disjoint and
non-empty). Distinct components are disjoint, so Q n Q' is empty.

**Step 3. The count (this is where the homology goes).** Let X = S.
U = S minus gamma and V = S minus delta are open, U u V = S (a point on both
curves does not exist, as gamma n delta is empty), and U n V = S minus K is
non-empty. J2 and J3 give the exact sequence

    H~_1(S) = 0 -> H~_0(S minus K) -> H~_0(S minus gamma) + H~_0(S minus delta) -> H~_0(S) = 0.

So H~_0(S minus K) = Z + Z (each summand is Z: two components, rank 1),
rank 2, hence S minus K has **exactly 3 components**. (Program:
`mayer_vietoris_rank_gives_three_components`: c - 1 = 1 + 1 gives c = 3.)
*Alternative (J4):* H~_0(S minus K) = H^1(K) = Z + Z, the same rank, same
count (program `alexander_duality_rank_gives_three_components`).

By step 2, Q and Q' are two of the three. So exactly one more remains
(program `the_third_component_is_what_is_left`). Call it **M**. Then
M = S minus (Q u Q' u K). It is connected, open, non-empty. **This is the
only place where connectedness of the middle piece is used, and no disc
appears.**

**Step 4. Where 0 and inf lie.** By step 1, exactly one of 0, inf is in Q,
and exactly one is in Q'. Since Q n Q' is empty, no point is in both. So
either (0 in Q and inf in Q') or (inf in Q and 0 in Q'). Neither is in M.
Both are in S minus K, so 0 and inf lie in Q or Q'.

Take the case 0 in Q, inf in Q' (the other is the same with names
swapped). L_{J0} is connected, misses K, and holds 0, so it lies in the
component Q of S minus K. H_{J1} is connected, misses K, holds inf, so it is
in Q'. Define

    U_lo = Q minus {0},   U_hi = Q' minus {inf},   R = M.

**Step 5. The components of A minus K.** A minus K = (S minus K) minus
{0, inf} = (Q minus {0}) u (Q' minus {inf}) u M, since neither point is in M.
Each piece is open in A. Each is connected, by the puncture lemma (a
connected open subset of a surface minus one point stays connected; proved
in step 5 of the single-curve leaf). They are pairwise disjoint. So they are
exactly the three components. This is (1). {j < J0} is in U_lo (minus 0
from L_{J0}) and {j > J1} is in U_hi. This is the first part of (2).

**Step 6. R is relatively compact.** R = M lies in S minus K and misses 0
and inf. M is disjoint from L_{J0} (in Q) and from H_{J1} (in Q'). So every
point of M has j >= J0 and j <= J1: M is in {J0 <= j <= J1}. Its closure in
S is M u Fr M, and Fr M is in K (a point of the frontier outside K would lie
in a component of S minus K meeting M, so in M, so not on the frontier). So
the closure of M is in the compact set {J0 <= j <= J1} u K inside A, which
is compact in A. That is (2).

**Step 7. Frontiers.** Fr Q = gamma, Fr Q' = delta (step 2). The closure of
U_lo = Q minus {0} in S is the closure of Q, since Q is open in a surface
and Q minus a point is dense in Q. So it is Q u gamma. So gamma is in the
closure of U_lo, delta is not (delta misses Q u gamma). The same for U_hi
and delta. For M: Fr M is in K (step 6). Take p in gamma, and suppose p is
not in the closure of M. The set S minus (closure Q' u closure M) is open,
and it holds p, because p is not in closure Q' = Q' u delta (p is on gamma,
disjoint from delta, and Q' misses gamma) and not in closure M. Choose an
open neighbourhood N of p inside it. N misses delta, Q' and M. Then N minus
gamma lies in S minus (K u Q' u M) = Q. So N misses P. But p is in Fr P =
gamma (step 1), so N meets P. Contradiction. So gamma is in the closure of
M. The same, using P', gives delta in the closure of M. So the closure of M
is M u K, and **Fr M = K**. In A the same, since K is in A and M u K misses
0 and inf. That is (3). QED.

(If 0 is in Q' and inf in Q, swap the names of Q and Q' above. Then gamma is
in the closure of U_hi and delta in that of U_lo.)

## Checks

`uv run totum three_bodies/leaves/r3-k8-topology-two-curves-three-components.totum.py`
prints "not finished (5 theorems; resting 2 on sorry, 3 on assumptions)".
`--sorries` lists two named sorries:

- `jordan_curve_with_frontier_and_end_separation`: J1 (the single-curve
  leaf, steps 1 to 7, whose sources are quoted there);
- `mayer_vietoris_and_h0_of_open_sets`: J2 and J3.

The three scalar theorems check only counts (c - 1 = 2 gives c = 3, and 3 - 2 =
1). The topology is in the words above. `--sorries` on
`general_theorem.totum.py` was not run; no other file was edited.

## What this gives to the other leaves

- h42 `Claim` step 1 and r2-g3 step 4: R is connected, open in A, with
  frontier exactly K, inside {J0 <= j <= J1}, and closure compact. That is
  what they used a disc or Schoenflies for.
- h43 / G4: cl(R) = R u K is a compact connected set with interior R and
  topological boundary K. For an **oriented surface with boundary** one
  also needs K smooth (then the collar of r2-g4-annulus-topology, Lemma K,
  gives the surface structure: R lies on one side of each curve locally,
  since Fr M contains the curve and each curve has its two sides in
  different components of S minus curve). This leaf does not show that
  step. It only gives connectedness, compactness, frontier.
- What it does not give: that cl(R) is an annulus (that needs the
  classification or Schoenflies), an area, or a collar.
