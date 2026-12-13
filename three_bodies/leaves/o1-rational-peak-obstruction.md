# O2 leaf: peaks of infinitely many returns against bounded diameter

Lemma o1-rational-peak-obstruction. Serves node O2 of LEAF_B.md
(kind: reduction). Status: **proved by hand**. One join is a read of
note 41 (J2). No chemlean file: the lemma is real analysis about a
continuous function. Nothing here needs the prover, so there is no
`sorry` to list.

## Sources and joins

- LEAF_B.md, section "B to the encounter problems". **Read.** Used: the
  claim that R and M together are equivalent to bounded diameter.
  This file proves the one-sided piece that O2 needs.
- [Note 41](../notes/41-b-matched-limits.md) sections 1 and 4. **Read.**
  Used: the definition of a visit, "other distances exceed R-a so no tie
  can terminate the visit", and the energy bound that the nearest gap
  is below a. Their proofs are note 41's. Not rechecked.
- the_end_state.chem.py (S1). **Quoted from LEAF_B.md only. Not
  opened.** Nothing rests on it except the name S1.
- [o2-visit-peak-time-lower-bound.md](o2-visit-peak-time-lower-bound.md)
  head only. **Read in part.** Not used in a proof here.
- Hand joins (no program checks them):
  - J1. Elementary: a continuous function on [0,T] is bounded and
    attains its maximum. The distance sandwich below uses the triangle
    inequality.
  - J2. A note 41 visit (strictly nearest pair fixed, R > S) is a
    connected interval that ends only at R = S. This is note 41's
    statement. Used only in Part C.
  - J3. The orbit exists and is C^1 for all t >= 0 when all gaps stay
    >= d. Standard ODE: the right side is smooth where gaps > 0 and a
    bounded gap floor stops blow-up.
- A float test of the sandwich |D - R| <= r on 200000 random mass and
  position triples found no violation (max of |D-R| - r was 0). It is
  evidence, not proof. The proof is in section 1. The test is not saved.

## Setting

Fix masses, G, energy E < 0, angular momentum L, floor d > 0. Take any
start whose orbit has all three gaps >= d for all t >= 0. By J3 it
exists for all t >= 0 and is continuous. **Rationality of the data is
not used anywhere.** The lemma holds for every real start. Rational
data matter only for how O1 and O2 are certified, not for what they
say.

Convention (added in review): "bounded" means bounded diameter D, that
is, bounded in the centre-of-mass frame. With nonzero total momentum the
absolute positions drift, and nothing here speaks of them.

Let D(t) be the diameter: the largest of the three gaps. It is
continuous and finite on every [0,T]. Hence it is bounded on every
compact time interval.

Let a > P/(-E) as in note 41, with P the sum of G m_i m_j over pairs.
The energy identity gives a nearest gap below a at every time. (Proof:
-E <= U <= P/g_min, where U is the potential and g_min the nearest gap.)

For a time t pick any nearest pair (i,j) with gap r < a. Let c be its
mass centre and k the third body. Put R(t) = |x_k - c|. When two pairs
tie, R depends on the pick. Every statement below holds for every pick.

## 1. Distance sandwich

**Claim 1.** |D(t) - R(t)| <= r < a.

Proof. c lies on the segment x_i x_j, so |c - x_i| <= r and
|c - x_j| <= r. Triangle inequality gives
R - r <= |x_k - x_i| <= R + r, and the same for j. So
D >= R - r. Also D = max(r, |x_k-x_i|, |x_k-x_j|) <= max(r, R + r) = R + r.
Both hold. QED.

So R and D have the same limsup, the same liminf and the same
boundedness. In particular "limsup R = infinity" means
"limsup D = infinity", for any choice of nearest pair at every time.

## 2. The three-way split

Put Lsup = limsup of D as t -> infinity and Linf = liminf.

**Theorem A (trichotomy).** Exactly one holds.

- (B) bounded: Lsup < infinity. Then D is bounded on [0,infinity)
  (Lsup finite plus bounded on compacts).
- (E) no more returns, unbounded: Linf = infinity. Then D -> infinity.
  For every S there is t0 with D > S on [t0, infinity). There are
  finitely many visits at every level S.
- (W) unbounded with returns: Linf < infinity = Lsup.

Proof. If Lsup < infinity, (B). Otherwise Lsup = infinity. Then either
Linf = infinity, (E), or Linf < infinity, (W). They exclude each
other by the values of Lsup and Linf. QED.

Notes on the split.

1. "Bounded with no more returns" is inside (B). A bounded orbit that
   stays above S forever is (B) for the split, not a fourth case. It is
   excluded from the lemma only by the return hypothesis of O1.
2. The cases (E) and (W) are not level dependent. The statement
   "returns to the section S" is level dependent. It reads: D <= S at
   arbitrarily large times. Call this Ret(S). If Linf < S then Ret(S).
   If Ret(S) then Linf <= S. If Ret(S1) then Ret(S) for all S >= S1.
3. Example that the level matters. D oscillating with minima 100 and
   peaks tending to infinity is (W). It has no returns to S = 50 and
   infinitely many to S = 150. The hypothesis of O1 is a statement at
   the actual S1 of the end state, large as in note 41.

## 3. Visits and peaks (the main lemma)

For S > 0 let U_S = {t >= 0 : D(t) > S}. It is open in [0,infinity).
A **visit** at level S is a connected component of U_S that is bounded.
Its closure is compact, D = S at a right end, and at a left end
unless it starts at t = 0. Write M_k for the maximum of D over the
closure of visit k. It exists by J1 and is finite.

**Lemma B (the exact formula).** Assume Ret(S). Then

1. Every component of U_S is a visit. (No component is unbounded,
   because D <= S at arbitrarily large times.)
2. sup over t >= 0 of D(t) equals max(S', sup_k M_k), where S' <= S
   is the supremum of D over {D <= S}. In particular
   sup D < infinity if and only if sup_k M_k < infinity.
3. The following are equivalent:
   (a) the orbit is unbounded;
   (b) Lsup = infinity;
   (c) sup_k M_k = infinity;
   (d) for every B and every T there is a visit whose maximum is
       attained at a time after T and is larger than B;
   (e) the orbit is in case (W). (Ret(S) rules out (E).)
4. If there are only finitely many visits, or if sup_k M_k < infinity,
   the orbit is bounded: case (B).

Proof.
1. A component of U_S is an interval. If it were unbounded it would
   contain [t1, infinity) and D > S there. That contradicts Ret(S).
2. Every t >= 0 is in {D <= S} or in some component of U_S, and every
   component is a visit by 1. Hence sup D = max(sup over {D<=S}, sup over
   visits) = max(S', sup_k M_k) with S' <= S.
3. (a) iff (b): D is bounded on compacts (J1). (a) iff sup D = infinity
   iff Lsup = infinity: if sup D = infinity, then for every T, D is
   bounded on [0,T], so D is large only at times beyond T.
   (a) iff (c): by 2, since S' <= S < infinity.
   (c) implies (d): given B and T, let B' = max(B, S, max of D on [0,T]).
   By (c) some visit has M_k > B'. Take a time t* in its closure with
   D(t*) = M_k. Then D(t*) > max of D on [0,T], so t* > T.
   (d) implies (c): trivial.
   (b) iff (e): Lsup = infinity and Ret(S) give Linf <= S < infinity,
   so (W) (Theorem A).
4. If sup_k M_k < infinity, then by 2 sup D < infinity. Finitely many
   visits give sup_k M_k finite as a maximum of finite numbers. QED.

Consequences for O2.

- **The vacuous case.** Infinitely many returns with sup_k M_k < infinity
  is exactly case (B). It is not a third kind of motion with a separate
  proof burden. O2 fails there, and the orbit is bounded. Its truth is
  the B alternative of the tree.
- **What O2 has to certify.** Given O1 (Ret(S1), which gives Ret(S) for
  S >= S1), O2 holds if and only if D is unbounded, if and only if
  limsup of the turn radii is infinity in the sense of (d): for every B
  there are visits with peaks above B at arbitrarily late times. No
  statement about a closure, a limit orbit or a stable set is
  needed.
- **A specific sequence.** O2 is implied by a computable witness:
  a rule j -> (visit k_j, a rational lower bound beta_j on M_{k_j}) with
  beta_j -> infinity. Conversely, if O2 holds, such a sequence exists
  (pick k_j with M_{k_j} > j). The orbit need not be given by an
  effective rule. For a rational start, O1's itinerary supplies one if
  it is a certificate.
- **Where an upper bound would be needed.** The converse direction (B)
  needs a bound on all peaks. This is the H and M side of the tree. It
  is not part of O2.

## 4. The statement as given, and its repair

The statement says: "if sup_k M_k < infinity the orbit is bounded; hence
O2 is equivalent to not bounded." It is true only under the return
hypothesis Ret(S) at the level used to define the visits.

**Counterexample without Ret(S).** Take an orbit in case (E). Then for
every S visits are finitely many, sup_k M_k is finite (a max of finitely
many numbers, or 0 for no visit), and the orbit is unbounded. So the
implication fails for case (E) unless the final leg is also counted as
a visit. This is exactly the point of the task: "peaks unbounded" and
"limsup R = infinity" are different on a non-returning tail. They agree
if and only if Ret(S).

**Corrected statement.** Fix S1 as above. Suppose Ret(S1), i.e. D <= S1
at arbitrarily large times (O1 gives it, because infinitely many returns
to the S1 section). Then for every S >= S1 the items (a) to (e) of
Lemma B are equivalent. In particular sup_k M_k < infinity implies
bounded, and O2 is equivalent to unbounded, to limsup R = infinity.
It does not need the data to be rational, the masses to be rational,
or the floor to be d (any positive floor with global existence gives
continuity, which is all that is used). It does use E < 0 for the bound
a of Claim 1.

## 5. Same in terms of note 41 visits (turn radii R)

Note 41 defines a visit with a fixed strictly nearest pair and R > S,
and its peak is the unique turn with R' = 0. Call these R-visits at
level S, with peaks M_k^R. Take S >= S1 + a and S >= 2a, with Ret(S1).

**Claim C.** (i) Every time t with D(t) > S + a lies in an R-visit.
(ii) Every R-visit at level S is bounded. (iii) sup_k M_k^R = infinity
if and only if sup D = infinity.

Proof.
(i) At such t take any nearest pair. R >= D - a > S >= 2a by Claim 1. Its
two other gaps are at least R - r > a > r (using r < a), so this pair
is strictly nearest. By J2 it lies in an R-visit.
(ii) By Ret(S1), D <= S1 at arbitrarily large times. There R <= D + a
<= S1 + a <= S, so R > S fails. A visit is an interval with R > S, so it
cannot contain those times, so it is bounded.
(iii) Each R-visit lies at times where R is larger than S, and R <= D + a
so M_k^R <= sup D + a. If sup D = infinity, take B and a time t with
D(t) > B + a + S. By (i) t is in an R-visit whose peak is at least
R(t) >= D(t) - a > B. So sup_k M_k^R > B. If sup D < infinity then
sup M_k^R <= sup D + a < infinity. QED.

So, with O1's returns, O2 asks exactly that the turn radii of the
R-visits (note 41) have limsup infinity, with times of the turns
tending to infinity as in Lemma B(d). (Added in review, the turn-time
claim: given B and T, take B > max of R on [0,T], then an R-visit with
M^R > B has its peak after T, as in the proof of (c) implies (d).) The constants differ from the D
peaks by at most a.

## 6. What this does not do

- It does not prove O1 (that returns happen) or O2 (that peaks grow). It
  shows O2 is the single statement "not bounded".
- It does not use v^2 <= 4/R. That bound of note 41 is not needed for
  the equivalence. It matters for Part C only through the existence of
  one maximum per visit (J2).
- It does not decide whether a rational start has infinite returns with
  bounded peaks. That is case (B) with Ret(S1) and is open as a
  separate alternative (the tree's B).
- Unbounded and bounded are not decided by any finite integration. The
  reduction moves the question to a growing subsequence, not to a
  finite check.

## 7. Status

**Proved** (by hand, J1 to J3 only), under Ret(S1) and the setting in
"Setting". Hypotheses used: E < 0, a gap floor d > 0 giving global
existence, and Ret(S1). The original statement is **ill-posed without
Ret(S1)**: false in case (E). Corrected statement in section 4.
