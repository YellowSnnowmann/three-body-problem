# c4-t3-s1-l2: an open set of NOHIT states with a bounded return is non-wandering

Serves core problem c4-t3 (T3), strategy S1 (Herman reduction).
Program: `c4-t3-s1-l2-oscillatory-interior-is-nonwandering.chem.py` (`uv run chemlean FILE`,
then `--sorries`: 9 theorems, 7 rest on a named `sorry`; the 2 toy checks are exact and pass).

**Status: proved-conditional on Liouville's theorem, with a corrected proof route.**
**Review fix (adversarial check):** the Lemma and its proof stand. But section 0 defined P_d as
"all of X_d with size -> infinity", and with that reading (Z) below is FALSE: for E > 0 (and, for
E < 0, the hyperbolic-elliptic final motions) there are open sets of NOHIT(d) states that scatter
with positive limit speed, so mu(P_d) > 0. Corollary 4.3' was vacuous as written. Fixed in
sections 0 and 4: the corollary now lives in the promise set (no escape with positive limit
speed, as in `r2-g9-t3-chazy-partition`), where P_d is the parabolic-escape class and (Z) is
the open premise. Nothing else changes.
The lemma as written is true, and it is stronger than stated: the hypothesis "limsup size =
infinity" is not used. But the proof route in the task (first return map, Halmos, "almost every
point of U_R is recurrent") has a gap and is replaced. The corollary needs one more premise
(section 5). Every step is shown by hand except Liouville's theorem (textbook, named sorry).

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| Liouville's theorem for the 3-body flow on a regular energy level (J-L) | textbook, recalled, **not read**. Named `sorry`. |
| Level has no critical point, smooth positive measure (F1, F2) | hand, from `c2-m1-c1-...md` section 1 (**read**, in this repo). |
| Compact region {gap >= d, size <= R} (J-K); speed bound (J-S) | hand, section 1 below. |
| Borel-Cantelli, first half | proved inline in step 5. Nothing rests on a textbook. |
| Baire category theorem (used only for the d-free form, section 4) | textbook, **not read**. |
| Halmos, recurrence for partial maps | **quoted** in the task, **not read**. Not used: replaced (section 6). |
| t2 Theorem 7 (P has empty interior), Q_P, Q_T | **quoted** in the task, **not read** by me. Used only in the corollary, as a premise. |
| Herman ICM 1998, section 7.3 (the question) | **quoted** (read in snippets by `c2-m1-c1`), not read in full. Nothing rests on it but the name. |
| Time change of Herman's flow (J-T) | hand, `c2-m1-c1` section 6 (read); needs a bounded rate on {gap >= d}. Not rechecked for Herman's exact phi. |

No float run is used. Hand joins no program checks: J-L, J-R, J-K, J-S, J-T, the identification
of "size" (below), and the corollary's premise mu(P) = 0.

## 0. Setting

Spatial 3-body problem, G = 1, masses m1, m2, m3 > 0, centre of mass at 0, phase space P (no
collision, dimension 12), energy H, level N = H^-1(E) of dimension 11 for any E (F2). mu is the
Liouville measure on N. phi_t is the (partial) flow, T = phi_1.

* gap(y): least mutual distance. size(y): the **largest** mutual distance (diam). Any other
  size with "size <= R and gap >= d is bounded in P" works the same (for example the radius
  of the far body).
* NOHIT(d): phi_t(y) exists for all t >= 0 and gap(phi_t(y)) >= d for all t >= 0.
  X_d = set of y in N with NOHIT(d). It is forward invariant.
* O_d: y in X_d with limsup size = infinity and liminf size < infinity.
  B_d: y in X_d with limsup size < infinity. R_d: y in X_d with liminf size < infinity,
  so R_d = B_d union O_d. P_d: y in X_d with size -> infinity **and no escape with positive limit speed** (the promise of
  `r2-g9-t3-chazy-partition`). Without the promise, "size -> infinity" also holds on open sets of
  hyperbolic escapes, which are wandering and not covered by this leaf. From here X_d means
  NOHIT(d) states **in the promise set**, so X_d = R_d union P_d.
* Omega: y is non-wandering if for every neighbourhood W of y and every T0 there is t > T0 with
  phi_t(W) meeting W (phi_t defined on the part of W where it exists).

## 1. Facts

**(F1, F2) from c2-m1-c1.** mu has a smooth positive density in coordinates, so open sets have
positive measure and compact sets finite measure. N has no critical point (q . grad U = -U).

**(F3) Liouville (J-L, named sorry).** phi_t is a diffeomorphism from its open domain D_t onto
its image and keeps mu: mu(phi_t A) = mu(A) for Borel A in D_t.

**(J-K) Compactness.** K(R, d) = {y in N : gap >= d, size <= R} is compact. Positions are
bounded by R (centre of mass at 0). The kinetic term is E + U(q) <= E + C/d, with
C = m1 m2 + m1 m3 + m2 m3, so momenta are bounded. K(R, d) is closed in N and avoids collisions
(gap >= d), so it is a closed bounded set of a manifold, hence compact. So mu(K(R, d)) < infinity.

**(J-S) Unit step.** On gap >= d the speed of every body is at most
v(d) = sqrt(2 (E + C/d) / m_min) (kinetic energy bound as above). So along an orbit in X_d,
|size(phi_t y) - size(phi_s y)| <= c (t - s) with c = 2 v(d). Put c0 = c.

## 2. Statement

**Lemma.** Fix d > 0, E. Let U be open in N with U in R_d (so, in particular, U in O_d, or
U in B_d). Then U is in Omega.

The task asked for U in O_d. The proof below never uses limsup size = infinity, so it covers
the larger class. For U in B_d it is the same statement as `c4-t3-s1-l1` (presumably; not read).

**Sharper form (Lemma').** Fix d. Let x in N such that every neighbourhood W of x has
mu(W intersect R_d) > 0. Then x is in Omega. (Lemma follows: U open is in R_d, so
mu(W intersect R_d) = mu(W) > 0 for W in U, by F1.)

## 3. Proof of Lemma'

Suppose x is not in Omega. Then there are an open neighbourhood W of x and T0 (take T0 an
integer) such that phi_t(W intersect D_t) misses W for all t > T0. Shrink W: W is open, and we may
take W so that mu(W intersect R_d) > 0 (hypothesis holds for every neighbourhood).

**Step 1: W is forward complete, so T^n is defined on W intersect X_d.** Replace W by
W' = W intersect R_d (a subset of X_d, so phi_t is defined on it for all t >= 0). It is a
Borel set, since X_d is closed in N (a limit of NOHIT(d) points has an orbit with gap >= d as long
as it exists, and by the escape lemma it then exists for all t: gap >= d keeps it away from
collision, and there are no other singularities for n = 3, Painlevé; this is a hand join, stated
here and not needed if X_d is simply taken as a Borel set: it is Borel because it is a
countable intersection over integers n of the sets {y in D_n : gap(phi_s y) >= d, s in [0, n]},
each closed in D_n). R_d is a countable union of Borel sets (Step 2). So W' is Borel with
mu(W') > 0.

**Step 2: discretise.** For integer R >= 1 let
A_R = {y in X_d : T^n y in K(R, d) for infinitely many integers n >= 0}, a Borel set
(limsup of the Borel sets T^-n K(R, d)). If y is in R_d, then size(phi_t y) <= R for
arbitrarily large t, for some integer R. By J-S, size(T^n y) <= R + c for n = floor(t), and the
gap is >= d. So T^n y is in K(R + c, d) for infinitely many n (different t's far apart give
different n). Hence R_d is in the union over integer R of A_R, and
W' is in the union of the sets W' intersect A_R. Since mu(W') > 0, there is R with
mu(W' intersect A_R) > 0. Fix it, and write K = K(R, d), a compact set of finite measure (J-K).
(The constant c is absorbed by renaming R: define A_R with K(R + c, d) instead.)

**Step 3: the bounded multiplicity count.** For n >= 0 let
E_n = {y in W' : T^n y in K}. Then:

(a) T^n(E_n) is in K and mu(T^n E_n) = mu(E_n). (By F3: T^n is injective and keeps mu on its
domain, and W' is in the domain.)

(b) *Multiplicity.* Let z be in N. Let n < m be integers with z in T^n(W') and z in T^m(W'),
say z = T^n y = T^m y', y, y' in W'. By injectivity of T^n on its domain (the flow is
injective), y = T^(m-n) y'. So y' in W' and phi_(m-n)(y') in W'. If m - n > T0 this contradicts
the choice of W. So m - n <= T0. Therefore the integers n with z in T^n(W') lie in a window of
length T0, and there are at most T0 + 1 of them:

    sum over n of 1[z in T^n W'] <= T0 + 1.

(c) *Sum.* The sets T^n(E_n) are in K. Integrate (b) over K:

    sum over n of mu(E_n) = sum over n of mu(T^n E_n)
        <= integral over K of sum_n 1[z in T^n W'] dmu  <= (T0 + 1) mu(K) < infinity.

(`bounded_multiplicity_count_for_a_wandering_set` in the program checks the same inequality
exhaustively for all permutations, sets W and K on 6 points.)

**Step 4: Borel-Cantelli, shown.** Let L = the set of y in W' lying in infinitely many E_n.
For every N0, L is in the union over n >= N0 of E_n, so
mu(L) <= sum over n >= N0 of mu(E_n), which tends to 0 as N0 grows (tail of a convergent
series). So mu(L) = 0.

**Step 5: contradiction.** By Step 2, W' intersect A_R is in L: a point y of W' with T^n y in K
infinitely often is exactly a point in infinitely many E_n. So mu(W' intersect A_R) = 0. This
contradicts the choice of R. So x is in Omega. []

Where each hypothesis went: forward completeness (Step 1) puts W' in the domain of every T^n;
gap >= d gives compact K (J-K) and the unit step (J-S); liminf size < infinity gives infinitely
many visits to K; Liouville (F3) gives mu(T^n E_n) = mu(E_n); positive measure of W' (F1 plus the
hypothesis) is the only place measure is positive; wandering gives the multiplicity bound.
`limsup size = infinity` is not used, and nothing needs E < 0.

## 4. Consequences

**Corollary 4.1 (the statement as asked).** If U is open and U is in O_d, then U is in Omega,
so Omega contains an open set. Same for B_d and R_d. []

**Corollary 4.2 (d not fixed).** Let X = union over k of X_(1/k) (all states with NOHIT for
some d, that is "the BV-accepted states with a distance floor"). If U is open in X, then
U is in the union of the closed sets X_(1/k) (closed relative to N, section 3 Step 1, using
that the closure argument holds there). Baire (textbook, not read) gives k and an open V in U
with V in X_(1/k). Then apply the Lemma to V in place of U, if V is in R_(1/k). So: if
U open is in X intersect {liminf size < infinity}, then Omega has interior (inside U).

**Corollary 4.3 (the corollary the task asks for, as stated is not proved).** The task says: with
P of empty interior, under Herman, X has empty interior. This needs more than the Lemma, and
more than "P has empty interior". Let U be open and in X_d. Then
U = (U intersect R_d) union (U intersect P_d). Let S be the support in U of mu restricted to
R_d. By Lemma', S is in Omega. If S has interior, Omega has interior: contradicts Herman.
If S has empty interior in U, then V = U minus S is open and dense in U and
mu(V intersect R_d) = 0, so almost all of V lies in P_d. "P_d has empty interior" does **not**
contradict this: a set of full measure in V can have empty interior (the complement of a dense
null set). So one extra premise is needed:

> (Z) mu(P_d) = 0 for every d (the promise-set states whose size tends to infinity with NOHIT(d)
> form a null set of the level). **Without the promise (Z) is false**: hyperbolic escapes with
> gap >= d form open sets of positive measure.

With (Z), mu(U intersect R_d) = mu(U) > 0, so every point of U has every neighbourhood
meeting R_d in positive measure, so U is in Omega by Lemma'. So:

**Gap kept open:** the Baire step needs the sets X_d (now with the promise) to be closed or Borel
with the Baire property in N. Closedness was shown only for plain NOHIT(d); for the promise set
it is not shown. So the d-free conclusion "X has empty interior" is also conditional on that.

**Corollary 4.3'.** If (Z) holds and Omega has empty interior in N (Herman's question, for the
level N and for the flow in the time change of J-T), then X_d has empty interior for every d,
and by Baire X has empty interior. Without (Z), nothing is concluded about P.

Is (Z) known? Not by me. The set P is the set of final motions "parabolic escape to a binary"
inside the NOHIT(d) states. Measure zero of the parabolic final motions is a classical type of
claim (Chazy final motions; Alekseev; Marchal-Saari): I have **not read** these and rely on
nothing. I cannot confirm that it is a theorem, nor that it carries the distance floor. It is
marked an open premise.

**Reading for T3.** Under Herman (Omega nowhere dense in N) and (Z): every BV or O certificate
that is open (accepts a box of rational starts) is impossible, and every accepted
start lies in the complement of the interior of X (that is a closed nowhere dense set, a
union of lower-dimensional pieces). This is the same direction as `c2-m1-c1` section 7: no
open verifier. The new part is that O is covered, not only B.

## 5. Limits

1. **Interior only.** The Lemma says nothing on thin sets of positive measure (Cantor-type KAM
   sets): they are consistent with it (section 7 of `c2-m1-c1`).
2. **The level N, not a reduced level.** In a symplectic invariant subvariety (planar problem,
   a fixed-angular-momentum level, an isosceles set) the same proof gives nonwandering
   points relative to that subvariety only, provided Liouville holds there (the Liouville
   measure of the subsystem) and the gap/size compactness holds there. Herman's question for
   N is not then contradicted. That is why the polar band H, and symmetric families, are not
   excluded.
3. **Herman and the time change (J-T).** The Lemma is about the nonwandering set of the
   original flow. Herman's question is about a reparametrised complete flow. The same orbits
   carry the same returns; the time change preserves "t -> infinity" along an orbit that
   exists for all time provided the rate does not make total time finite, and `c2-m1-c1`
   section 6 (read) handles a rate bounded above and below on {gap >= d}. For orbits in O_d
   the size is unbounded along the orbit, so the rate on {gap >= d} must be bounded above
   there too; for the unbounded part I did not check Herman's exact phi. To avoid it, in
   Step 3 one can restrict returns to K and use only the discrete steps of the new flow; the
   unit step bound J-S then needs the rate bounded on K(R + c, d), which is compact. I believe this
   suffices, but Step 3 would need rewriting for the new flow, and this is a hand join, not
   checked.
4. **"Open in the section" is not open in N.** Same as `c2-m1-c1` section 4.

## 6. Why the suggested route fails, and what replaced it

The task's route: "U_R = points returning to K_R at arbitrarily large times. The first return
map to K_R is injective and measure preserving on a set of finite measure, so a.e. point of U_R
is recurrent (Halmos). Then density."

* The first return map to K_R is injective and keeps mu on its domain (images of the pieces
  {first return at time n} are disjoint by injectivity: if T^n y = T^m y' with n < m, then y' is
  in K_R at time m - n < m, so m is not its first return time). That part is true. Poincaré
  recurrence for it shows a.e. point of K_R **that returns** returns again. But a point of
  U_R lies outside K_R in general: it returns to K_R, not to itself, and nothing says it
  returns to a given neighbourhood W of it. The step "so a.e. point of U_R is recurrent" is
  not implied.
* Plain recurrence for finite sets is false in infinite measure: translation on Z, A = {0},
  never returns (checked in the program). N has infinite measure in the non-compact directions,
  and W maps into regions of N of large size. Finite measure of K alone gives only that K
  cannot absorb many disjoint copies of W's images.
* The replacement is Step 3: wandering of W gives overlap multiplicity at most T0 + 1; K has
  finite measure; so the mass of {y in W : T^n y in K} is summable in n; Borel-Cantelli kills
  the set of points that visit K infinitely often. No induced map, no Halmos.

## 7. Honest verdict on the leaf

* The lemma is **true**, with a hypothesis weaker than stated (liminf size < infinity, NOHIT(d),
  open set; limsup size not needed; E not needed). It is **proved-conditional on Liouville's
  theorem** (J-L, textbook, not read). All other steps are shown, with hand joins J-K, J-S, J-R.
* The stated corollary is **not implied** by the Lemma plus "P has empty interior". The
  corrected statement is Corollary 4.3': add (Z), mu(P_d) = 0, or accept the weaker
  conclusion "the support of mu on R_d has empty interior".
* The conditional obstruction for T3 is therefore: Herman (nowhere dense Omega on N) plus (Z)
  implies no open set of N lies in X.

## 8. Sorries, by name

1. `liouville_keeps_the_measure_of_the_level` (J-L). Textbook.
2. `the_compact_region_has_finite_measure` (J-K, J-R). Hand, section 1.
3. `a_unit_step_moves_size_by_a_constant` (J-S). Hand, section 1.
4. `borel_cantelli_first_half`. Shown in step 4; coded as a sorry.
5. `the_time_change_of_herman_keeps_the_conclusion` (J-T). Hand, section 5, item 3.
6. `the_parabolic_set_is_null` ((Z)). Open premise of the corollary only.
7. (`the_lemma` waits on 1 to 4.)
