# c2-m1-c3: fixed-pair M1 is Sigma_2-hard on computable starts

Node M1 of [LEAF_B.md](../../LEAF_B.md), strategy C (structural impossibility), part (3).
Program: `c2-m1-c3-fixed-pair-m1-is-sigma2-complete-on-computable-starts.totum.py`.

## Status

**proved-conditional.** The recursion theory is shown in full by hand (section 3). The
dynamics rests on named joins (below). One join is new and is not in the GMPS paper:
the conjugacy must be computable (J5). Without J5 the lemma is not a consequence of GMPS.
`--sorries` lists seven: J1 to J6 and the guess lemma (hand proof in section 3).

Two corrections to the statement as given (section 6):

1. It says "inverse conjugacy computable". What the proof uses is the forward map h from
   symbols to points, given by nested boxes. The inverse is not needed.
2. "Complete" needs a promise reading. The starts x_e are computable by construction, so
   the reduction lands in a decidable-by-construction set of names. Hardness is proved;
   membership in Sigma_2 holds on that promise set and rests on J6.

## Joins made by reading, and sources

Joins no program checks:

- J1. GMPS Theorem 1.4 (Guardia, Martin, Paradela, Seara, arXiv:2207.14351 v1). For
  m0 != m1: a section Pi, M in N, and an invariant set X of P^M, homeomorphic to N^Z x T,
  with P^M on X conjugate to (w, th) -> (sigma w, th + f(w)), f continuous.
  **Statement read** (fetched text of v1, abstract and section 1.1). **Proof not read.**
  Note the T-factor is a skew circle, not a free parameter. Nothing below uses f.
- J2. Uniform control on X, for all t >= 0: the pair {0,1} is the nearest pair, all gaps
  are >= d0 > 0, E < 0. Not read. (Same join as c2-m1-a3 and c5-s2tail-A1.)
- J3. Symbol size. The turn radius R_n of the n-th excursion satisfies
  Psi(w_n) <= R_n <= Phi(max(w_{n-1}, w_n, w_{n+1})), with Psi(k) -> infinity, Phi
  finite and nondecreasing. Not read.
- J4. Margin on compacts. If every symbol is <= K, the orbit stays in a compact set of
  X where the margin u is positive and continuous, so some e_K > 0 is a common margin.
  Not read.
- J5. **New hypothesis.** The map (w, th) -> h(w, th) in X is computable on computable
  arguments, uniformly. Concretely: a computable family of rational boxes B_u indexed by
  finite words u, nested, with diam B_u <= C 2^-|u|, such that h(w, th) is the point in
  the intersection of the boxes cut out by w and th. This needs explicit constants in the
  GMPS proof (M, the size of the perturbation, the cone widths). The paper states
  existence only. I do not claim it is true, only that it is plausible by an effective
  rerun of the proof. If it fails, nothing below follows.
  Warning (adversarial check): X is not compact, since the symbols range over all of N. A
  bound diam B_u <= C 2^-|u| with C independent of the symbol size is strong, and a large
  symbol means a long excursion, so contraction may well depend on the symbols. What the
  proof needs is weaker: diam B_u <= g(|u|, max symbol in u) with g computable and
  g(n, n+1) -> 0. This is enough because w^e_n <= n + 1 (the counter steps by at most 1).
  Even this weaker form is a hypothesis, not read.
- J6. R_n(x) is computable from x and n on X, so "R_n <= K" is a Pi_1 statement. This is
  the flow-computable result `r2-g9-t3-flow-computable` (proved-conditional there) plus
  locating the n-th turn. Needed only for membership in Sigma_2.
- J7. The three standard facts of the arithmetic hierarchy used in section 6 (a Sigma_2
  predicate has the form exists-forall of a decidable matrix; the class is closed under
  bounded quantifiers on both sides). Textbook (Soare, Recursively Enumerable Sets and
  Degrees, ch. IV). Not opened. Nothing rests on the book beyond these names; the
  reduction itself is proved here.

Sources: GMPS v1 text (read only as above). `r2-g9-t3-hardness-or-collapse`,
`t3-necessary-semidecidability`, `r2-g9-t3-rational-points-on-thin-sets` (repo; read their
headers only, nothing here depends on their proofs except J6). Soare is named for J7 only and was not opened.

A float run is a guess and not a proof. No float is used.

## 1. Definitions

Fix rational masses m0 != m1, m2 > 0, so J1 to J4 hold at those masses. Write x = h(w, th)
for a point of X, and w_n for the symbol at step n of the forward orbit of P^M.

**M(x)** (this is "fixed-pair M1 with a common margin" as the task states it): the same pair
is nearest at every time, NOHIT(d) holds for some d > 0, and sup_n R_n(x) < infinity, with
one common margin e > 0 for all trips.

**Lemma c2-m1-c3** (precise form). Assume J1 to J5. For every Sigma_2 set A of N there is a
total computable g and, uniformly in e, computable starts x_e = h(w^e, 0) in X, such that

    e in A   iff   M(x_e).

Consequently the set {computable starts with M} is Sigma_2-hard as a promise problem (the
promise being "x is a name produced by g"), and no algorithm decides M on computable inputs.
Under J6 it is Sigma_2-complete on that promise.

## 2. On X, M is the same as bounded symbols

**Claim 2.1.** For x = h(w, th) in X: M(x) iff sup_n w_n < infinity (forward symbols).

*Proof.* By J2, "same pair" and NOHIT(d0) hold on all of X. So M(x) reduces to the radius and
the common margin.

(=>) Suppose sup w_n = infinity. Take any N. There is n with w_n large enough that
Psi(w_n) >= N (J3, Psi -> infinity), so R_n >= N. At a turn R_n u_n <= B (the join
`at_a_turn_the_pair_keeps_back` of c2-m1-a3). For any e > 0 take N with N e > B. Then
u_n < e. This is the checked theorem `unbounded_radii_leave_no_common_margin`. So no common
margin e > 0 exists, and sup R_n = infinity. Not M.

(<=) Suppose w_n <= k for all n >= 0. Then by J3 and Phi nondecreasing, R_n <= Phi(k) =: K
for all n. By J4 there is a common margin e_k > 0. By J2 same pair and NOHIT hold. So M. The
chain R <= Phi <= K is the checked theorem `a_small_symbol_gives_a_small_radius`. ∎

The forward orbit sees only the forward symbols w_n, n >= 0 (and the skew angle, which
does not enter J3 or J4). The past symbols fix the point but not the forward behaviour of
M. We set them to 1.

## 3. A computable bounded/unbounded counter that decides Sigma_2

**Lemma 3.1 (guess counter).** Let A be Sigma_2: e in A iff exists a, forall b, P(e, a, b),
with P decidable. For s >= 0 put

    a_s(e) = the least a <= s such that P(e, a, b) holds for every b <= s,

and a_s(e) = s + 1 if there is no such a. Put c(e, s) = number of t in 1..s with
a_t(e) != a_{t-1}(e). Then:

(a) c(e, s) is computable from (e, s), nondecreasing in s, and c(e, s+1) - c(e, s) is 0 or 1.
(b) If e in A then c(e, .) is bounded.
(c) If e not in A then c(e, s) -> infinity.

*Proof.* (a) a_s is computed by a finite search: at most (s+1)^2 evaluations of P. The
count adds 0 or 1 per stage by definition.

(b) Let a* be the least witness: P(e, a*, b) for all b, and for each a < a* there is b_a
with P(e, a, b_a) false. Let s0 = max(a*, max over a < a* of b_a). For s >= s0, a* <= s and
a* passes all b <= s, and each a < a* fails at b_a <= s. So a_s = a* for all s >= s0.
Hence a_s changes only at stages t <= s0, so c(e, s) <= s0.

(c) Suppose e not in A and c(e, .) is bounded. A nondecreasing integer sequence with steps
at most 1 that is bounded is constant from some stage on, so a_s = a' for all s >= s1, for
one value a'. The sentinel value s + 1 changes at every stage, so a' is not the sentinel
for any s >= s1 (indeed a' = s + 1 for one s only). So for s >= max(s1, a') we have
a' <= s and a' passes every b <= s. Since s is arbitrary, P(e, a', b) for all b. Then e in
A, contradiction. So c is unbounded, and being nondecreasing, c(e, s) -> infinity. ∎

The program runs this counter exactly in two models (a witness case where c stops at 3, and
a no-witness case where c(s) = s - 1). That is evidence for the hand proof, not the proof.

**Definition of the symbol sequence.** w^e_n = 1 + c(e, n) for n >= 0, and w^e_n = 1 for n < 0.
It is a computable sequence of positive integers, uniformly in e, nondecreasing for n >= 0,
unbounded iff e not in A. (Checked bits: `the_counter_symbol_is_at_least_the_count`,
`the_counter_symbol_is_bounded_by_the_final_count`.)

## 4. Proof of the lemma

Take A in Sigma_2, and P as in 3.1 (J7). Let x_e = h(w^e, 0). By J5, with w^e computable
uniformly in e, x_e is computable uniformly in e: a program computing x_e to 2^-k is built by
reading w^e up to the length m with C 2^-m small and outputting any point of the box B_u.
Each x_e lies in X by J1.

- e in A: by 3.1(b) the symbols are bounded by 1 + s0, so by Claim 2.1 (<=) M(x_e).
- e not in A: by 3.1(c) w^e_n -> infinity, so sup w_n = infinity and by Claim 2.1 (=>)
  not M(x_e).

So e in A iff M(x_e). Taking A undecidable (any c.e. non-recursive set is Sigma_2), a decision
procedure for M on computable inputs would decide A. Taking A Sigma_2-complete (for instance
A = {e : W_e finite}) shows M is not Pi_2, because the hierarchy is strict (J7). ∎

## 5. What the Sigma_2 shape adds, and one topological fact that needs no J5

**5.1 Upper bound.** M(x) iff exists K forall n (R_n(x) <= K) and the margin conditions of J2
to J4. For x on X with J6, "R_n(x) <= K" is Pi_1 in a name of x. So M is Sigma_2 on X
(exists then Pi_1 is Sigma_2). With 4, M is Sigma_2-complete on the promise set.

**5.2 Topological form (uses only J1 and J3, not J5).** Inside X ~ N^Z x T, M is the set
of points whose forward symbols are bounded. That set is a countable union of closed sets
{w_n <= K for all n >= 0}, each nowhere dense (any cylinder contains an unbounded
sequence). So M is meagre in X and its complement, the unbounded sequences, is a dense G_delta.
Both M and its complement are dense in X.

Consequence A. No procedure that reads finitely many digits of x can decide M at any point of
X, and none can even semi-decide M or its complement near any point of X: each finite
cylinder holds points of both kinds. So on **computable** inputs the failure is not an
accident of the reduction: M is not continuous anywhere on X. (This needs only the
topology, hence not J5. It is a statement about decision from approximations.)

Consequence B. For a Baire-generic start in X, M1 fails. That is the exact sense in which
"M1 holds on a thin set". It says nothing about open sets of phase space, because X is a
Cantor-type set, not open. It does not contradict c2-m1-a3, which finds orbits of both kinds
in X.

## 6. Corrections and what is left

**Correction 1 (inverse conjugacy).** The statement says "the inverse conjugacy is computable
on cylinder sets, as nested isolating boxes with explicit contraction give". Nested boxes
give the forward map h. The inverse map x -> (w, th) is not needed, and computable inverse is
a different, stronger hypothesis (it would let us read symbols off a name, which uses a
modulus on X not on symbols). The correct hypothesis is J5.

**Correction 2 (complete).** "Sigma_2-hard" is proved. "Sigma_2-complete" is a promise
statement, and needs J6. If one drops the promise and asks about all indices of programs, the
set of names of computable points is itself Pi_2, so completeness for that bigger set is not
claimed.

**Correction 3 (what the task says about starts.)** The x_e are computable, in X, and not
rational. We did not show that any x_e is rational, and the construction cannot: h(w^e, 0) is a
point of a Cantor-type set with a computable but non-periodic symbol sequence. A start
whose symbols are eventually periodic lies in the stable set of an invariant circle of P^M (a periodic
orbit only if the rotation is rational). Whether
such a point can be rational is the open question below.

**Rational starts (not covered).** For a rational start x, a procedure may use the exact
name. Two things then matter:

- whether x in X, or in the stable set W^s(X);
- if so, the symbol sequence of x, and whether sup w_n is finite.

If x in X has eventually periodic symbols, then M holds (a periodic symbol sequence is
bounded). If x in X has unbounded symbols its itinerary is a rational point's orbit under
a rational map, with no known structure. The question "do rational points lie in X union
W^s(X)" is exactly the open question of
[r2-g9-t3-rational-points-on-thin-sets](r2-g9-t3-rational-points-on-thin-sets.md) (S1 and S3
there). It is not settled here. Consequence A does not apply to rational inputs, since the
argument uses finitely many digits.

**What this does to node M1.** With 5.2 and Section 4: M1 for the fixed pair outside the
polar band is, on X, a Sigma_2 (and meagre) property, undecidable on computable starts and
discontinuous everywhere on X. No continuous-in-the-start certificate (an open set
containing a start and carrying a proof of M) exists inside X: every neighbourhood of a point
of X in X meets points where M fails (the unbounded symbols). This is the local negative
for any open-in-X certificate, matching strategy C part (1) in effect, and it shows a
per-start certificate is the only possible form for fixed-pair M1 off the band.

## 7. What is not shown

- That the GMPS set X is the whole story for fixed-pair orbits: points of the stable set
  W^s(X), or orbits not near X, may also have M. Not examined.
- J5. Without it only 5.2 survives. A route: a computer-assisted effective proof of the
  hyperbolic structure, as in Capinski, Gidea, Guardia, Martin, Zgliczynski for the restricted
  problem (named from memory, not read, nothing rests on it).
- Hardness for a single fixed non-trivial x-family at rational input. Open (section 6).
- The equal inner mass case m0 = m1. GMPS excludes it (J1 needs m0 != m1). The lemma says
  nothing there.
